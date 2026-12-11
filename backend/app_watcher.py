"""
Zero-dependency Win32 Foreground Application Watcher for AULA F87 Studio.
Detects the active Windows process (e.g., Code.exe, VALORANT-Win64-Shipping.exe)
and automatically switches the keyboard profile with debouncing and safe fallback.
"""

from __future__ import annotations

import ctypes
from ctypes import wintypes
import os
import threading
import time
from pathlib import Path
from typing import Any, Callable

user32 = ctypes.WinDLL("user32.dll")
kernel32 = ctypes.WinDLL("kernel32.dll")

PROCESS_QUERY_LIMITED_INFORMATION = 0x1000

user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
user32.GetWindowThreadProcessId.restype = wintypes.DWORD
user32.GetWindowTextLengthW.argtypes = [wintypes.HWND]
user32.GetWindowTextLengthW.restype = ctypes.c_int
user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
user32.GetWindowTextW.restype = ctypes.c_int
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsWindowVisible.restype = wintypes.BOOL

WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
user32.EnumWindows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
user32.EnumWindows.restype = wintypes.BOOL

kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.QueryFullProcessImageNameW.argtypes = [
    wintypes.HANDLE,
    wintypes.DWORD,
    wintypes.LPWSTR,
    ctypes.POINTER(wintypes.DWORD),
]
kernel32.QueryFullProcessImageNameW.restype = wintypes.BOOL


def _pid_to_exe(pid: int) -> str | None:
    if not pid:
        return None
    h = kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h:
        return None
    try:
        buf_len = wintypes.DWORD(512)
        buf = ctypes.create_unicode_buffer(512)
        if kernel32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(buf_len)):
            return Path(buf.value).name
        return None
    finally:
        kernel32.CloseHandle(h)


def _hwnd_title(hwnd: int) -> str:
    n = user32.GetWindowTextLengthW(hwnd)
    if n <= 0:
        return ""
    buf = ctypes.create_unicode_buffer(n + 1)
    user32.GetWindowTextW(hwnd, buf, n + 1)
    return buf.value.strip()


def get_foreground_app() -> dict[str, str]:
    """Return {'exe': 'Code.exe', 'title': '...'} for the active foreground window."""
    hwnd = user32.GetForegroundWindow()
    if not hwnd:
        return {"exe": "", "title": ""}
    pid = wintypes.DWORD(0)
    user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    exe = _pid_to_exe(int(pid.value)) or ""
    title = _hwnd_title(hwnd)
    return {"exe": exe, "title": title}


def list_running_apps() -> list[dict[str, str]]:
    """List distinct visible desktop window processes for the rule picker dropdown."""
    seen: dict[str, str] = {}
    my_pid = os.getpid()

    def _cb(hwnd: int, _lparam: int) -> bool:
        if not user32.IsWindowVisible(hwnd):
            return True
        title = _hwnd_title(hwnd)
        if not title:
            return True
        pid = wintypes.DWORD(0)
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if int(pid.value) == my_pid:
            return True
        exe = _pid_to_exe(int(pid.value))
        if not exe:
            return True
        low = exe.lower()
        if low in ("textinputhost.exe", "applicationframehost.exe", "shellexperiencehost.exe", "searchhost.exe"):
            return True
        if low not in seen:
            seen[low] = f"{exe}::{title[:48]}"
        return True

    cb = WNDENUMPROC(_cb)
    user32.EnumWindows(cb, 0)
    out = []
    for val in seen.values():
        exe, title = val.split("::", 1)
        out.append({"exe": exe, "title": title})
    out.sort(key=lambda item: item["exe"].lower())
    return out


class AppProfileWatcher:
    """Background foreground app monitor that applies matching keyboard profiles cleanly."""

    def __init__(
        self,
        get_config: Callable[[], dict[str, Any]],
        get_profile_by_id: Callable[[str], dict[str, Any] | None],
        apply_profile_fn: Callable[[dict[str, Any], bool], None],
        log_fn: Callable[[str, str], None],
    ) -> None:
        self._get_config = get_config
        self._get_profile = get_profile_by_id
        self._apply_profile = apply_profile_fn
        self._log = log_fn

        self._lock = threading.RLock()
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

        self._current_exe: str = ""
        self._current_title: str = ""
        self._active_profile_id: str | None = None
        self._active_rule_exe: str | None = None
        self._last_error: str | None = None

        # Debounce tracking
        self._candidate_key: tuple[str | None, bool, str | None] | None = None
        self._candidate_since: float = 0.0

    def start(self) -> None:
        with self._lock:
            if self._thread and self._thread.is_alive():
                return
            self._stop.clear()
            self._thread = threading.Thread(target=self._loop, name="AulaAppWatcher", daemon=True)
            self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=1.5)
        self._thread = None

    def get_status(self) -> dict[str, Any]:
        with self._lock:
            cfg = self._get_config()
            return {
                "enabled": bool(cfg.get("enabled", False)),
                "locked": bool(cfg.get("locked", False)),
                "default_profile_id": cfg.get("default_profile_id"),
                "current_exe": self._current_exe,
                "current_title": self._current_title,
                "active_profile_id": self._active_profile_id,
                "active_rule_exe": self._active_rule_exe,
                "last_error": self._last_error,
            }

    def reset_active(self) -> None:
        with self._lock:
            self._active_profile_id = None
            self._active_rule_exe = None
            self._candidate_key = None

    def _loop(self) -> None:
        while not self._stop.wait(0.6):
            try:
                fg = get_foreground_app()
                exe = fg["exe"]
                title = fg["title"]
                with self._lock:
                    self._current_exe = exe
                    self._current_title = title

                cfg = self._get_config()
                if not cfg.get("enabled") or cfg.get("locked"):
                    self._candidate_key = None
                    continue

                if not exe:
                    continue

                # Ignore our own Studio browser window so switching to Studio doesn't bounce profiles
                if "aula f87 studio" in title.lower():
                    continue

                rules = cfg.get("rules") or []
                matched_pid: str | None = None
                matched_lighting_only = True
                matched_exe: str | None = None

                low_exe = exe.lower()
                for r in rules:
                    if not r.get("enabled", True):
                        continue
                    r_exe = str(r.get("exe") or "").strip().lower()
                    if r_exe and (r_exe == low_exe or (r_exe.endswith(".exe") and r_exe == low_exe) or (not r_exe.endswith(".exe") and f"{r_exe}.exe" == low_exe)):
                        matched_pid = r.get("profile_id")
                        matched_lighting_only = bool(r.get("lighting_only", True))
                        matched_exe = r.get("exe")
                        break

                if matched_pid is None and cfg.get("default_profile_id"):
                    matched_pid = cfg.get("default_profile_id")
                    matched_lighting_only = True
                    matched_exe = "(Varsayılan)"

                if not matched_pid or matched_pid == self._active_profile_id:
                    self._candidate_key = None
                    continue

                cand = (matched_pid, matched_lighting_only, matched_exe)
                now = time.monotonic()
                if cand != self._candidate_key:
                    self._candidate_key = cand
                    self._candidate_since = now
                    continue

                # Debounce 1.2s before triggering hardware switch
                if now - self._candidate_since < 1.2:
                    continue

                profile = self._get_profile(matched_pid)
                if not profile:
                    self._candidate_key = None
                    continue

                try:
                    self._apply_profile(profile, matched_lighting_only)
                    with self._lock:
                        self._active_profile_id = matched_pid
                        self._active_rule_exe = matched_exe
                        self._last_error = None
                    self._log(
                        "info",
                        f"Oto-Profil: {exe} -> '{profile['name']}' ({'hızlı ışık' if matched_lighting_only else 'tam profil'})",
                    )
                except Exception as exc:
                    with self._lock:
                        self._last_error = str(exc)
                    # Back off slightly before retrying on error (e.g. keyboard sleeping)
                    self._candidate_since = now + 4.0
            except Exception:
                time.sleep(1.0)
