"""
Local HTTP + JSON API server for AULA F87 Studio.
Binds strictly to 127.0.0.1 and serves the modern frontend + HID hardware bridge.
"""

from __future__ import annotations

import json
import mimetypes
import socket
import sys
import threading
import traceback
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

BACKEND_DIR = Path(__file__).resolve().parent
if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    ROOT_DIR = Path(sys._MEIPASS)
else:
    ROOT_DIR = BACKEND_DIR.parent
FRONTEND_DIR = ROOT_DIR / "frontend"

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app_watcher import AppProfileWatcher, list_running_apps
from hid_driver import (
    AulaF87Driver,
    AulaHidError,
    WIRED_MAX_MACRO_BYTES,
    WIRELESS_MAX_MACRO_BYTES,
)
from keymap_data import (
    BUILTIN_PROFILES,
    DEBOUNCE_OPTIONS,
    DEFAULT_PALETTE,
    HID_KEY_NAMES,
    KEYS,
    LIGHTING_MODES,
    SLEEP_OPTIONS,
    SPECIAL_ACTIONS,
)
from profiles import StudioStore, validate_macro, validate_matrix, validate_per_key, validate_profile


class StudioContext:
    def __init__(self) -> None:
        self.driver = AulaF87Driver()
        self.store = StudioStore()
        self.server: ThreadingHTTPServer | None = None
        self.watcher = AppProfileWatcher(
            get_config=self.store.get_auto_switch,
            get_profile_by_id=self.store.get_profile,
            apply_profile_fn=self._watcher_apply_profile,
            log_fn=self.driver._log,
        )
        self.watcher.start()

    def _watcher_apply_profile(self, profile: dict[str, Any], lighting_only: bool) -> None:
        if lighting_only:
            lighting = profile.get("lighting") or {}
            group = lighting.get("game_group")
            active_hw = lighting.get("active_hw")
            per_key = profile.get("per_key")
            if active_hw == 21 and per_key:
                self.driver.write_per_key_rgb(
                    per_key,
                    group=int(group or 0),
                    activate_mode=False,
                    merge=False,
                    allow_empty=True,
                )
            if lighting or profile.get("settings"):
                modes_patch = lighting.get("modes")
                has_palette = isinstance(modes_patch, dict) and any(
                    isinstance(m, dict) and bool(m.get("palette"))
                    for m in modes_patch.values()
                )
                self.driver.apply_lighting_and_settings(
                    active_hw=active_hw,
                    modes_patch=modes_patch,
                    write_palette=has_palette,
                    settings=profile.get("settings") or lighting.get("settings"),
                    game_group=int(group) if group is not None else None,
                )
        else:
            self.driver.apply_profile(profile)
            if isinstance(profile.get("macros"), list):
                self.store.replace_macros(profile["macros"])

    def close(self) -> None:
        self.watcher.stop()
        self.driver.close()


def make_handler(ctx: StudioContext):
    class StudioHandler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, format: str, *args: Any) -> None:
            # Keep terminal output quiet unless debugging
            pass

        def _allowed_hosts(self) -> set[str]:
            port = ctx.server.server_port if ctx.server else None
            hosts = {"127.0.0.1", "localhost"}
            if port:
                hosts.add(f"127.0.0.1:{port}")
                hosts.add(f"localhost:{port}")
            return hosts

        def _drain_unread_body(self) -> None:
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if 0 < length <= 65536:
                    self.rfile.read(length)
            except Exception:
                pass

        def _check_local_origin(self, require_same_origin: bool = False) -> bool:
            """Prevent DNS rebinding and cross-origin CSRF against the local HID bridge."""
            host = (self.headers.get("Host") or "").strip().lower()
            if host and host not in self._allowed_hosts():
                if self.command == "POST":
                    self._drain_unread_body()
                self._send_json({"ok": False, "error": "Forbidden host header."}, 403)
                return False

            if require_same_origin:
                origin = (self.headers.get("Origin") or "").strip().lower()
                if origin:
                    allowed_origins = {f"http://{h}" for h in self._allowed_hosts()}
                    if origin not in allowed_origins:
                        self._drain_unread_body()
                        self._send_json({"ok": False, "error": "Cross-origin request blocked."}, 403)
                        return False
                sec_site = (self.headers.get("Sec-Fetch-Site") or "").strip().lower()
                if sec_site and sec_site not in ("same-origin", "none"):
                    self._drain_unread_body()
                    self._send_json({"ok": False, "error": "Cross-site request blocked."}, 403)
                    return False
            return True

        def _send_security_headers(self) -> None:
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")

        def _send_json(self, payload: Any, status: int = 200) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self._send_security_headers()
            self.end_headers()
            self.wfile.write(body)

        def _read_json(self) -> dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0:
                return {}
            if length > 2 * 1024 * 1024:
                raise ValueError("İstek gövdesi çok büyük.")
            raw = self.rfile.read(length)
            parsed = json.loads(raw.decode("utf-8"))
            if not isinstance(parsed, dict):
                raise ValueError("JSON gövdesi nesne olmalıdır.")
            return parsed

        def _serve_static(self, rel_path: str) -> None:
            if not rel_path or rel_path == "/":
                rel_path = "index.html"
            clean = Path(unquote(rel_path.lstrip("/")))
            frontend_root = FRONTEND_DIR.resolve()
            target = (frontend_root / clean).resolve()
            if not target.is_relative_to(frontend_root) or not target.is_file():
                self.send_error(HTTPStatus.NOT_FOUND, "Not found")
                return
            mime, _ = mimetypes.guess_type(str(target))
            if target.suffix == ".js":
                mime = "application/javascript; charset=utf-8"
            elif target.suffix == ".css":
                mime = "text/css; charset=utf-8"
            elif target.suffix == ".html":
                mime = "text/html; charset=utf-8"
            elif target.suffix == ".svg":
                mime = "image/svg+xml"
            data = target.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", mime or "application/octet-stream")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self._send_security_headers()
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self) -> None:
            if not self._check_local_origin(require_same_origin=False):
                return
            parsed = urlparse(self.path)
            path = parsed.path
            qs = parse_qs(parsed.query)
            try:
                if path == "/api/bootstrap":
                    saved = ctx.store.get_all()
                    self._send_json({
                        "keys": KEYS,
                        "lighting_modes": LIGHTING_MODES,
                        "default_palette": DEFAULT_PALETTE,
                        "sleep_options": SLEEP_OPTIONS,
                        "debounce_options": DEBOUNCE_OPTIONS,
                        "special_actions": SPECIAL_ACTIONS,
                        "hid_key_names": {str(k): v for k, v in HID_KEY_NAMES.items()},
                        "prefs": saved["prefs"],
                        "scene_names": saved["scene_names"],
                        "auto_switch": saved["auto_switch"],
                        "macros": saved["macros"],
                        "profiles": saved["profiles"],
                        "builtin_modes": BUILTIN_PROFILES,
                        "macro_limits": {
                            "wireless": WIRELESS_MAX_MACRO_BYTES,
                            "wired": WIRED_MAX_MACRO_BYTES,
                        },
                    })
                    return

                if path == "/api/status":
                    st = ctx.driver.get_status()
                    st["logs"] = ctx.driver.get_logs()
                    st["watcher"] = ctx.watcher.get_status()
                    self._send_json(st)
                    return

                if path == "/api/device/sync":
                    sync_data = ctx.driver.full_sync()
                    sync_data["ok"] = True
                    sync_data["logs"] = ctx.driver.get_logs()
                    sync_data["watcher"] = ctx.watcher.get_status()
                    self._send_json(sync_data)
                    return

                if path == "/api/device/perkey":
                    group_str = (qs.get("group") or ["0"])[0]
                    group = int(group_str)
                    if not (0 <= group <= 4):
                        raise ValueError("Sahne grubu 0..4 arasında olmalıdır.")
                    colors = ctx.driver.read_per_key_rgb(group)
                    self._send_json({"ok": True, "group": group, "colors": colors, "logs": ctx.driver.get_logs()})
                    return

                if path == "/api/watcher/status":
                    self._send_json({
                        "ok": True,
                        "watcher": ctx.watcher.get_status(),
                        "auto_switch": ctx.store.get_auto_switch(),
                        "running_apps": list_running_apps(),
                    })
                    return

                if path == "/api/profiles":
                    self._send_json({"ok": True, "profiles": ctx.store.list_profiles()})
                    return

                if path == "/api/macros":
                    self._send_json({"ok": True, "macros": ctx.store.list_macros()})
                    return

                self._serve_static(path)
            except ValueError as exc:
                self._send_json({"ok": False, "error": str(exc)}, 400)
            except AulaHidError as exc:
                self._send_json({"ok": False, "error": str(exc)}, 503)
            except Exception as exc:
                if sys.stderr:
                    traceback.print_exc()
                self._send_json({"ok": False, "error": str(exc)}, 500)

        def do_POST(self) -> None:
            if not self._check_local_origin(require_same_origin=True):
                return
            parsed = urlparse(self.path)
            path = parsed.path
            try:
                body = self._read_json()

                if path == "/api/device/lighting":
                    game_group = int(body["game_group"]) if body.get("game_group") is not None else None
                    res = ctx.driver.apply_lighting_and_settings(
                        active_hw=body.get("active_hw"),
                        modes_patch=body.get("modes"),
                        write_palette=bool(body.get("write_palette", False)),
                        settings=body.get("settings"),
                        game_group=game_group,
                    )
                    self._send_json({"ok": True, "lighting": res, "logs": ctx.driver.get_logs()})
                    return

                if path == "/api/device/perkey":
                    colors = validate_per_key(body.get("colors") or {})
                    group = int(body.get("group", 0))
                    if not (0 <= group <= 4):
                        raise ValueError("Sahne grubu 0..4 arasında olmalıdır.")
                    activate = bool(body.get("activate", True))
                    merge = bool(body.get("merge", True))
                    allow_empty = bool(body.get("allow_empty", False))
                    ctx.driver.write_per_key_rgb(
                        colors,
                        group=group,
                        activate_mode=activate,
                        merge=merge,
                        allow_empty=allow_empty,
                    )
                    self._send_json({"ok": True, "group": group, "logs": ctx.driver.get_logs()})
                    return

                if path == "/api/device/perkey/activate":
                    group = int(body.get("group", 0))
                    if not (0 <= group <= 4):
                        raise ValueError("Sahne grubu 0..4 arasında olmalıdır.")
                    res = ctx.driver.apply_lighting_and_settings(active_hw=21, game_group=group)
                    colors = ctx.driver.read_per_key_rgb(group)
                    self._send_json({
                        "ok": True,
                        "group": group,
                        "lighting": res,
                        "colors": colors,
                        "logs": ctx.driver.get_logs(),
                    })
                    return

                if path == "/api/device/matrix":
                    layer = int(body.get("layer", 0))
                    mapping = validate_matrix(body.get("mapping") or {}, f"matrix_l{layer}")
                    macros = ctx.store.list_macros() if body.get("sync_macros") else None
                    ctx.driver.write_matrix_and_macros(layer, mapping, macros=macros)
                    self._send_json({"ok": True, "logs": ctx.driver.get_logs()})
                    return

                if path == "/api/device/macros":
                    raw_macros = body.get("macros")
                    if raw_macros is None:
                        macros = ctx.store.list_macros()
                    else:
                        if not isinstance(raw_macros, list):
                            raise ValueError("macros liste olmalıdır.")
                        macros = [validate_macro(m) for m in raw_macros]
                    written = ctx.driver.write_macros(macros)
                    self._send_json({"ok": True, "bytes": written, "logs": ctx.driver.get_logs()})
                    return

                if path == "/api/device/apply-profile":
                    profile = validate_profile(body)
                    sync_data = ctx.driver.apply_profile(profile)
                    if isinstance(profile.get("macros"), list):
                        ctx.store.replace_macros(profile["macros"])
                    sync_data["ok"] = True
                    sync_data["macros"] = ctx.store.list_macros()
                    sync_data["logs"] = ctx.driver.get_logs()
                    self._send_json(sync_data)
                    return

                if path == "/api/device/reset":
                    ctx.driver.factory_reset()
                    self._send_json({"ok": True, "logs": ctx.driver.get_logs()})
                    return

                if path == "/api/scenes":
                    names = ctx.store.update_scene_names(body.get("scene_names"))
                    self._send_json({"ok": True, "scene_names": names})
                    return

                if path == "/api/watcher/config":
                    updated = ctx.store.update_auto_switch(body)
                    ctx.watcher.reset_active()
                    self._send_json({
                        "ok": True,
                        "auto_switch": updated,
                        "watcher": ctx.watcher.get_status(),
                    })
                    return

                if path == "/api/profiles":
                    saved = ctx.store.upsert_profile(body)
                    self._send_json({"ok": True, "profile": saved, "profiles": ctx.store.list_profiles()})
                    return

                if path == "/api/macros":
                    saved = ctx.store.upsert_macro(body)
                    self._send_json({"ok": True, "macro": saved, "macros": ctx.store.list_macros()})
                    return

                if path == "/api/prefs":
                    prefs = ctx.store.update_prefs(body)
                    self._send_json({"ok": True, "prefs": prefs})
                    return

                if path == "/api/shutdown":
                    self._send_json({"ok": True})
                    if ctx.server:
                        threading.Thread(target=ctx.server.shutdown, daemon=True).start()
                    return

                self._send_json({"ok": False, "error": "Bilinmeyen uç nokta."}, 404)
            except (ValueError, json.JSONDecodeError) as exc:
                self._send_json({"ok": False, "error": str(exc)}, 400)
            except AulaHidError as exc:
                self._send_json({"ok": False, "error": str(exc)}, 503)
            except Exception as exc:
                if sys.stderr:
                    traceback.print_exc()
                self._send_json({"ok": False, "error": str(exc)}, 500)

        def do_DELETE(self) -> None:
            if not self._check_local_origin(require_same_origin=True):
                return
            parsed = urlparse(self.path)
            path = parsed.path
            try:
                if path.startswith("/api/profiles/"):
                    pid = unquote(path[len("/api/profiles/") :])
                    ok = ctx.store.delete_profile(pid)
                    self._send_json({"ok": ok, "profiles": ctx.store.list_profiles()})
                    return

                if path.startswith("/api/macros/"):
                    mid = unquote(path[len("/api/macros/") :])
                    ok = ctx.store.delete_macro(mid)
                    self._send_json({"ok": ok, "macros": ctx.store.list_macros()})
                    return

                self._send_json({"ok": False, "error": "Bilinmeyen uç nokta."}, 404)
            except Exception as exc:
                self._send_json({"ok": False, "error": str(exc)}, 500)

    return StudioHandler


def find_free_port(preferred: int = 8787) -> int:
    for port in (preferred, *range(8788, 8810)):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def start_server(port: int | None = None) -> tuple[ThreadingHTTPServer, int, StudioContext]:
    chosen_port = port or find_free_port(8787)
    ctx = StudioContext()
    httpd = ThreadingHTTPServer(("127.0.0.1", chosen_port), make_handler(ctx))
    ctx.server = httpd
    return httpd, chosen_port, ctx


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else find_free_port(8787)
    httpd, actual_port, ctx = start_server(port)
    print(f"AULA F87 Studio running at http://127.0.0.1:{actual_port}", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        ctx.close()
        httpd.server_close()


if __name__ == "__main__":
    main()
