"""
Automated test suite for AULA F87 Studio.
Covers keymap invariants, profile schema validation & corrupt-file backup,
HID protocol state machine (mocked hardware), and local HTTP security guards.
"""

from __future__ import annotations

import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backend"))

from hid_driver import (
    AulaF87Driver,
    AulaHidError,
    LED_CFG_LEN,
    RGB_TAB_LEN,
    WIRELESS_MAX_MACRO_BYTES,
)
from keymap_data import BUILTIN_PROFILES, DEFAULT_PALETTE, HW_TO_MODE, KEYS, LIGHTING_MODES, SPECIAL_ACTIONS
from profiles import StudioStore, validate_matrix, validate_profile
from server import start_server


def _http_json(
    base_url: str,
    method: str,
    path: str,
    body: dict | None = None,
    extra_headers: dict[str, str] | None = None,
) -> tuple[int, dict]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Content-Type": "application/json"}
    if extra_headers:
        headers.update(extra_headers)
    req = urllib.request.Request(f"{base_url}{path}", data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        with exc:
            return exc.code, json.loads(exc.read().decode("utf-8"))


class TestKeymapAndProfiles(unittest.TestCase):
    def test_keymap_invariants(self) -> None:
        self.assertEqual(len(KEYS), 88)
        rainbow_hws = {m["hw"] for m in LIGHTING_MODES if m.get("rainbow_only")}
        self.assertEqual(rainbow_hws, {3, 15, 16, 17})
        self.assertEqual(len(DEFAULT_PALETTE), 7)
        sys_actions = {a["en"]: a["hw"] for a in SPECIAL_ACTIONS["system"]}
        self.assertEqual(sys_actions["Task Manager (Ctrl+Shift+Esc)"], "00030029")

    def test_corrupt_state_backup_and_persistence(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "state.json"
            p.write_text("{corrupt json!!!", encoding="utf-8")
            store = StudioStore(path=p)
            self.assertIsNotNone(store.last_backup_path)
            self.assertTrue(store.last_backup_path.exists())
            self.assertEqual(store.last_backup_path.read_text(encoding="utf-8"), "{corrupt json!!!")

            names = store.update_scene_names(["FPS", "Dev", "Night", "Edit", "Chill"])
            self.assertEqual(names, ["FPS", "Dev", "Night", "Edit", "Chill"])

            asw = store.update_auto_switch({
                "enabled": True,
                "locked": False,
                "default_profile_id": "prof-1",
                "rules": [{"exe": "Code.exe", "profile_id": "prof-2", "lighting_only": True, "enabled": True}],
            })
            self.assertTrue(asw["enabled"])
            self.assertEqual(len(asw["rules"]), 1)

            reloaded = StudioStore(path=p)
            self.assertEqual(reloaded.get_scene_names(), ["FPS", "Dev", "Night", "Edit", "Chill"])
            self.assertEqual(reloaded.get_auto_switch()["rules"][0]["exe"], "Code.exe")

    def test_builtin_profiles_valid_and_lookup(self) -> None:
        self.assertEqual(len(BUILTIN_PROFILES), 5)
        ids = {p["id"] for p in BUILTIN_PROFILES}
        self.assertIn("builtin-gaming", ids)
        self.assertIn("builtin-coding", ids)
        self.assertIn("builtin-night", ids)
        for bp in BUILTIN_PROFILES:
            cleaned = validate_profile(bp)
            self.assertEqual(cleaned["id"], bp["id"])
        with tempfile.TemporaryDirectory() as td:
            store = StudioStore(path=Path(td) / "state.json")
            gaming = store.get_profile("builtin-gaming")
            self.assertIsNotNone(gaming)
            self.assertEqual(gaming["settings"]["debounce"], 1)
            self.assertEqual(gaming["settings"]["sleep"], 20)
            self.assertEqual(len(gaming["per_key"]), 88)

    def test_schema_validation(self) -> None:
        bad_profiles = [
            {},
            {"name": ""},
            {"name": "NoPayload"},
            {"name": "BadMode", "lighting": {"active_hw": 99}},
            {"name": "BadHex", "matrix_l0": {"0": "ZZZZZZZZ"}},
            {"name": "BadRgb", "per_key": {"0": [300, 0, 0]}},
        ]
        for bad in bad_profiles:
            with self.assertRaises(ValueError):
                validate_profile(bad)

        with self.assertRaises(ValueError):
            validate_matrix({"0": "0000"}, "matrix_l0")


class TestHidProtocolStateMachine(unittest.TestCase):
    def test_lighting_nibble_and_psd_preservation(self) -> None:
        drv = AulaF87Driver()
        drv._mode = "wireless"
        drv._handle = 12345

        sim_cfg = bytearray(LED_CFG_LEN)
        sim_cfg[0x03] = 2
        sim_cfg[0x0A] = 1
        sim_cfg[0x0B] = 0x20
        sim_cfg[0x18] = 2
        sim_cfg[0x38] = 0xFF
        sim_cfg[0x39] = 0xFF
        for idx in range(19):
            sim_cfg[0x3A + idx * 2] = 4
            sim_cfg[0x3A + idx * 2 + 1] = 0x37
        sim_cfg[0x7E] = 0x5A
        sim_cfg[0x7F] = 0xA5

        sim_rgb = bytearray(RGB_TAB_LEN)
        sim_psd = bytes([0x03, 0x00, 0x00, 0x00, 0x03, 0x66, 0x01])
        sim_rgb[483:490] = sim_psd
        sim_rgb[0x1FE] = 0x5A
        sim_rgb[0x1FF] = 0xA5

        write_order: list[str] = []
        drv.ensure_connected = lambda: {"mode": "wireless"}  # type: ignore[method-assign]
        drv._check_wireless_online = lambda: True  # type: ignore[method-assign]
        drv.read_led_cfg_raw = lambda: bytearray(sim_cfg)  # type: ignore[method-assign]
        drv.read_rgb_tab_raw = lambda: bytearray(sim_rgb)  # type: ignore[method-assign]

        def mock_write_cfg(cfg: bytearray) -> None:
            sim_cfg[:] = cfg
            write_order.append(f"cfg:{cfg[0x0A]}")

        def mock_write_rgb(tab: bytearray) -> None:
            sim_rgb[:] = tab
            write_order.append("rgb")

        drv.write_led_cfg_raw = mock_write_cfg  # type: ignore[method-assign]
        drv.write_rgb_tab_raw = mock_write_rgb  # type: ignore[method-assign]

        # Rainbow mode MUST force nibble 7 even if colorful=False is passed
        res = drv.apply_lighting_and_settings(
            active_hw=3,
            modes_patch={"3": {"colorful": False, "color_slot": 2, "brightness": 4, "speed": 4}},
            write_palette=False,
        )
        r_idx = HW_TO_MODE[3]["idx"]
        self.assertEqual(sim_cfg[0x0A], 3)
        self.assertEqual(sim_cfg[0x3A + r_idx * 2 + 1], 0x47)
        self.assertTrue(res["modes"]["3"]["colorful"])

        # OFF -> Windmill preserves brightness & nibble 7
        drv.apply_lighting_and_settings(active_hw=0)
        drv.apply_lighting_and_settings(active_hw=15)
        wm_idx = HW_TO_MODE[15]["idx"]
        self.assertEqual(sim_cfg[0x3A + wm_idx * 2], 4)
        self.assertEqual(sim_cfg[0x3A + wm_idx * 2 + 1] & 0x0F, 7)

        # Palette write must write rgb_tab BEFORE cfg and preserve Psd bytes [483..489]
        write_order.clear()
        new_pal = [list(c) for c in DEFAULT_PALETTE]
        new_pal[4] = [12, 34, 56]
        drv.apply_lighting_and_settings(
            active_hw=1,
            modes_patch={"1": {"colorful": False, "color_slot": 4, "palette": new_pal}},
            write_palette=True,
        )
        self.assertEqual(write_order, ["rgb", "cfg:1"])
        self.assertEqual(bytes(sim_rgb[483:490]), sim_psd)

    def test_power_byte_decoding(self) -> None:
        # Discharging on battery
        self.assertEqual(AulaF87Driver._decode_power_bytes(37, 0x00), (37, False, False))
        # Actively charging over USB (high nibble != 0, low nibble == 0)
        self.assertEqual(AulaF87Driver._decode_power_bytes(39, 0x10), (39, True, False))
        # Fully charged over USB (high nibble != 0, low nibble != 0)
        self.assertEqual(AulaF87Driver._decode_power_bytes(39, 0x11), (100, False, True))

    def test_macro_compiler_and_wireless_limit(self) -> None:
        blob = AulaF87Driver.compile_macros([{
            "name": "Click",
            "actions": [
                {"type": "mouse", "code": 1, "down": True, "delay": 25},
                {"type": "mouse", "code": 1, "down": False, "delay": 25},
            ],
        }])
        act_offset = 4 + 1 + len("Click") * 2
        self.assertEqual(blob[act_offset], 0xA0)
        self.assertEqual(blob[act_offset + 3], 1)
        self.assertEqual(blob[act_offset + 4], 0x20)

        drv = AulaF87Driver()
        drv._mode = "wireless"
        drv._handle = 12345
        drv.ensure_connected = lambda: {"mode": "wireless"}  # type: ignore[method-assign]
        huge = [{"name": "Big", "actions": [{"type": "key", "code": 4, "down": True, "delay": 10}] * 2100}]
        self.assertGreater(len(AulaF87Driver.compile_macros(huge)), WIRELESS_MAX_MACRO_BYTES)
        with self.assertRaises(AulaHidError):
            drv.write_macros(huge)

    def test_3632_incomplete_read_and_missing_ack_fail(self) -> None:
        drv = AulaF87Driver()
        drv._handle = 12345
        drv._mode = "wireless"
        drv._write_20 = lambda pkt, timeout_ms=800: None  # type: ignore[method-assign]
        drv._rx_queue.put_nowait(AulaF87Driver._build_3632_pkt(0x44, 2, 1, 0, b"\xAA" * 14))

        def pop_or_timeout(timeout_s: float = 1.5) -> bytes:
            if drv._rx_queue.empty():
                raise TimeoutError("timeout")
            return drv._rx_queue.get_nowait()

        drv._read_rx_packet = pop_or_timeout  # type: ignore[method-assign]
        with self.assertRaises(AulaHidError):
            drv._3632_read(0x44, 0, 28, retries=1)

        with self.assertRaises(AulaHidError):
            drv._3632_write(0x04, 0, b"\x01", wait_ack=True, delay_s=0)


class TestLocalHttpServerSecurity(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.httpd, cls.port, cls.ctx = start_server(0)
        cls.base_url = f"http://127.0.0.1:{cls.port}"
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.httpd.shutdown()
        cls.httpd.server_close()
        cls.ctx.close()

    def test_bootstrap_and_validation(self) -> None:
        code, boot = _http_json(self.base_url, "GET", "/api/bootstrap")
        self.assertEqual(code, 200)
        self.assertEqual(len(boot["keys"]), 88)
        self.assertEqual(len(boot["scene_names"]), 5)

        code, _ = _http_json(self.base_url, "POST", "/api/device/matrix", {"layer": 0, "mapping": {"0": "BAD"}})
        self.assertEqual(code, 400)

        code, _ = _http_json(self.base_url, "POST", "/api/scenes", {"scene_names": ["TooShort"]})
        self.assertEqual(code, 400)

    def test_dns_rebinding_and_csrf_blocked(self) -> None:
        code, _ = _http_json(
            self.base_url,
            "GET",
            "/api/bootstrap",
            extra_headers={"Host": "evil.example.com"},
        )
        self.assertEqual(code, 403)

        code, _ = _http_json(
            self.base_url,
            "POST",
            "/api/prefs",
            body={"lang": "en"},
            extra_headers={"Origin": "https://evil.example.com"},
        )
        self.assertEqual(code, 403)

        code, _ = _http_json(
            self.base_url,
            "POST",
            "/api/prefs",
            body={"lang": "en"},
            extra_headers={"Sec-Fetch-Site": "cross-site"},
        )
        self.assertEqual(code, 403)


if __name__ == "__main__":
    unittest.main()
