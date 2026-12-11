r"""
Local storage and schema validation for AULA F87 Studio profiles, macro library,
and UI preferences. Stored in %LOCALAPPDATA%\AulaF87Studio\state.json.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import threading
import time
import uuid
from pathlib import Path
from typing import Any

from keymap_data import BUILTIN_PROFILES

HEX8_RE = re.compile(r"^[0-9a-fA-F]{8}$")
VALID_HW_MODES = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21}


def _default_data_dir() -> Path:
    base = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    path = Path(base) / "AulaF87Studio"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _clamp_int(val: Any, lo: int, hi: int, name: str) -> int:
    try:
        iv = int(val)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Geçersiz sayısal alan ({name}): {val!r}") from exc
    if iv < lo or iv > hi:
        raise ValueError(f"Alan aralık dışında ({name}): {iv} (beklenen {lo}..{hi})")
    return iv


def _validate_rgb(rgb: Any, label: str) -> list[int]:
    if not isinstance(rgb, (list, tuple)) or len(rgb) != 3:
        raise ValueError(f"Geçersiz RGB değeri ({label}): 3 elemanlı liste bekleniyor.")
    return [_clamp_int(rgb[i], 0, 255, f"{label}[{i}]") for i in range(3)]


def validate_macro(macro: Any) -> dict[str, Any]:
    if not isinstance(macro, dict):
        raise ValueError("Makro nesnesi geçersiz.")
    mid = str(macro.get("id") or f"macro-{uuid.uuid4().hex[:8]}")[:48]
    name = str(macro.get("name") or "Yeni Makro").strip()[:28] or "Yeni Makro"
    raw_actions = macro.get("actions")
    if raw_actions is None:
        raw_actions = []
    if not isinstance(raw_actions, list):
        raise ValueError("Makro adımları liste olmalıdır.")
    if len(raw_actions) > 1000:
        raise ValueError("Tek makroda en fazla 1000 adım olabilir.")

    clean_actions: list[dict[str, Any]] = []
    for idx, act in enumerate(raw_actions):
        if not isinstance(act, dict):
            raise ValueError(f"Makro adımı #{idx + 1} geçersiz.")
        atype = act.get("type", "key")
        if atype not in ("key", "mouse"):
            raise ValueError(f"Geçersiz makro adım türü: {atype!r}")
        code = _clamp_int(act.get("code", 0), 0, 255, f"action[{idx}].code")
        down = bool(act.get("down", True))
        delay = _clamp_int(act.get("delay", 20), 0, 0xFFFFF, f"action[{idx}].delay")
        clean_actions.append({"type": atype, "code": code, "down": down, "delay": delay})

    return {"id": mid, "name": name, "actions": clean_actions}


def validate_matrix(matrix: Any, label: str) -> dict[str, str]:
    if not isinstance(matrix, dict):
        raise ValueError(f"{label} sözlük (object) olmalıdır.")
    out: dict[str, str] = {}
    for k, v in matrix.items():
        mat = _clamp_int(k, 0, 125, f"{label}.key")
        if not isinstance(v, str) or not HEX8_RE.match(v.strip()):
            raise ValueError(f"Geçersiz tuş kodu ({label}[{mat}]): {v!r}")
        out[str(mat)] = v.strip().lower()
    return out


def validate_per_key(per_key: Any) -> dict[str, list[int]]:
    if not isinstance(per_key, dict):
        raise ValueError("Tuş bazlı RGB haritası nesne olmalıdır.")
    out: dict[str, list[int]] = {}
    for k, v in per_key.items():
        mat = _clamp_int(k, 0, 125, "per_key.mat")
        out[str(mat)] = _validate_rgb(v, f"per_key[{mat}]")
    return out


def validate_settings(settings: Any) -> dict[str, int]:
    if not isinstance(settings, dict):
        raise ValueError("Donanım ayarları nesne olmalıdır.")
    out: dict[str, int] = {}
    if "debounce" in settings and settings["debounce"] is not None:
        out["debounce"] = _clamp_int(settings["debounce"], 1, 4, "settings.debounce")
    if "tap" in settings and settings["tap"] is not None:
        out["tap"] = _clamp_int(settings["tap"], 0, 255, "settings.tap")
    if "sleep" in settings and settings["sleep"] is not None:
        out["sleep"] = _clamp_int(settings["sleep"], 0, 255, "settings.sleep")
    return out


def validate_lighting(lighting: Any) -> dict[str, Any]:
    if not isinstance(lighting, dict):
        raise ValueError("Aydınlatma nesnesi geçersiz.")
    out: dict[str, Any] = {}
    if "active_hw" in lighting and lighting["active_hw"] is not None:
        hw = _clamp_int(lighting["active_hw"], 0, 21, "lighting.active_hw")
        if hw not in VALID_HW_MODES:
            raise ValueError(f"Desteklenmeyen ışık modu: {hw}")
        out["active_hw"] = hw
    if "game_group" in lighting and lighting["game_group"] is not None:
        out["game_group"] = _clamp_int(lighting["game_group"], 0, 4, "lighting.game_group")
    if "settings" in lighting and lighting["settings"] is not None:
        out["settings"] = validate_settings(lighting["settings"])
    if "modes" in lighting and lighting["modes"] is not None:
        if not isinstance(lighting["modes"], dict):
            raise ValueError("lighting.modes nesne olmalıdır.")
        clean_modes: dict[str, Any] = {}
        for hw_str, mdata in lighting["modes"].items():
            hw = _clamp_int(hw_str, 0, 21, "lighting.modes.key")
            if hw not in VALID_HW_MODES or not isinstance(mdata, dict):
                raise ValueError(f"Geçersiz ışık modu girdisi: {hw_str!r}")
            entry: dict[str, Any] = {"hw": hw}
            if "brightness" in mdata and mdata["brightness"] is not None:
                entry["brightness"] = _clamp_int(mdata["brightness"], 0, 4, f"modes[{hw}].brightness")
            if "speed" in mdata and mdata["speed"] is not None:
                entry["speed"] = _clamp_int(mdata["speed"], 0, 4, f"modes[{hw}].speed")
            if "colorful" in mdata and mdata["colorful"] is not None:
                entry["colorful"] = bool(mdata["colorful"])
            if "color_slot" in mdata and mdata["color_slot"] is not None:
                entry["color_slot"] = _clamp_int(mdata["color_slot"], 0, 6, f"modes[{hw}].color_slot")
            if "palette" in mdata and mdata["palette"] is not None:
                if not isinstance(mdata["palette"], list) or len(mdata["palette"]) > 7:
                    raise ValueError(f"Geçersiz renk paleti (modes[{hw}]).")
                entry["palette"] = [_validate_rgb(c, f"modes[{hw}].palette[{i}]") for i, c in enumerate(mdata["palette"])]
            clean_modes[str(hw)] = entry
        out["modes"] = clean_modes
    return out


def validate_profile(profile: Any) -> dict[str, Any]:
    if not isinstance(profile, dict):
        raise ValueError("Profil verisi JSON nesnesi olmalıdır.")
    name = str(profile.get("name") or "").strip()[:40]
    if not name:
        raise ValueError("Profil adı boş olamaz.")

    has_payload = any(
        profile.get(k) is not None
        for k in ("lighting", "per_key", "matrix_l0", "matrix_l1", "settings", "macros")
    )
    if not has_payload:
        raise ValueError("Profil en az bir ayar bölümü (aydınlatma, tuş haritası veya makro) içermelidir.")

    pid = str(profile.get("id") or f"prof-{uuid.uuid4().hex[:8]}")[:48]
    clean: dict[str, Any] = {
        "id": pid,
        "name": name,
        "updated_at": time.strftime("%Y-%m-%d %H:%M"),
        "lighting": validate_lighting(profile["lighting"]) if profile.get("lighting") is not None else None,
        "per_key": validate_per_key(profile["per_key"]) if profile.get("per_key") is not None else None,
        "matrix_l0": validate_matrix(profile["matrix_l0"], "matrix_l0") if profile.get("matrix_l0") is not None else None,
        "matrix_l1": validate_matrix(profile["matrix_l1"], "matrix_l1") if profile.get("matrix_l1") is not None else None,
        "settings": validate_settings(profile["settings"]) if profile.get("settings") is not None else None,
        "macros": [validate_macro(m) for m in profile["macros"]] if isinstance(profile.get("macros"), list) else None,
    }
    return clean


class StudioStore:
    def __init__(self, path: Path | None = None) -> None:
        self._lock = threading.RLock()
        self._path = path or (_default_data_dir() / "state.json")
        self.last_backup_path: Path | None = None
        self._state = self._load()

    def _default_state(self) -> dict[str, Any]:
        return {
            "prefs": {
                "lang": "tr",
                "keycap_layout": "tr",
                "auto_apply": True,
            },
            "scene_names": [
                "Oyun",
                "Kodlama",
                "Gece",
                "Tasarım",
                "Özel",
            ],
            "auto_switch": {
                "enabled": False,
                "locked": False,
                "default_profile_id": None,
                "rules": [],
            },
            "macros": [
                {
                    "id": "macro-sample-gg",
                    "name": "Hızlı GG",
                    "actions": [
                        {"type": "key", "code": 0x28, "down": True, "delay": 25},
                        {"type": "key", "code": 0x28, "down": False, "delay": 30},
                        {"type": "key", "code": 0x0A, "down": True, "delay": 20},
                        {"type": "key", "code": 0x0A, "down": False, "delay": 25},
                        {"type": "key", "code": 0x0A, "down": True, "delay": 20},
                        {"type": "key", "code": 0x0A, "down": False, "delay": 25},
                        {"type": "key", "code": 0x28, "down": True, "delay": 25},
                        {"type": "key", "code": 0x28, "down": False, "delay": 20},
                    ],
                }
            ],
            "profiles": [],
        }

    def _load(self) -> dict[str, Any]:
        if not self._path.exists():
            data = self._default_state()
            self._save_unlocked(data)
            return data
        try:
            with self._path.open("r", encoding="utf-8") as f:
                loaded = json.load(f)
            if not isinstance(loaded, dict):
                raise ValueError("Kök JSON nesne değil.")
            base = self._default_state()
            if isinstance(loaded.get("prefs"), dict):
                for k in ("lang", "keycap_layout", "auto_apply"):
                    if k in loaded["prefs"]:
                        base["prefs"][k] = loaded["prefs"][k]
            if isinstance(loaded.get("macros"), list):
                base["macros"] = loaded["macros"]
            if isinstance(loaded.get("profiles"), list):
                base["profiles"] = loaded["profiles"]
            if isinstance(loaded.get("scene_names"), list) and len(loaded["scene_names"]) == 5:
                base["scene_names"] = [str(x)[:24] or f"Sahne {i+1}" for i, x in enumerate(loaded["scene_names"])]
            if isinstance(loaded.get("auto_switch"), dict):
                asw = loaded["auto_switch"]
                base["auto_switch"]["enabled"] = bool(asw.get("enabled", False))
                base["auto_switch"]["locked"] = bool(asw.get("locked", False))
                base["auto_switch"]["default_profile_id"] = asw.get("default_profile_id")
                if isinstance(asw.get("rules"), list):
                    base["auto_switch"]["rules"] = asw["rules"]
            return base
        except Exception:
            # Preserve corrupt state file as timestamped backup instead of silently overwriting
            try:
                stamp = time.strftime("%Y%m%d-%H%M%S")
                backup = self._path.with_name(f"{self._path.name}.corrupt.{stamp}")
                shutil.copy2(self._path, backup)
                self.last_backup_path = backup
            except Exception:
                pass
            data = self._default_state()
            self._save_unlocked(data)
            return data

    def _save_unlocked(self, data: dict[str, Any]) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self._path.with_suffix(".tmp")
        with tmp.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        tmp.replace(self._path)

    def get_all(self) -> dict[str, Any]:
        with self._lock:
            return json.loads(json.dumps(self._state))

    def update_prefs(self, patch: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(patch, dict):
            raise ValueError("Tercih verisi geçersiz.")
        with self._lock:
            if "lang" in patch and patch["lang"] in ("tr", "en"):
                self._state["prefs"]["lang"] = patch["lang"]
            if "keycap_layout" in patch and patch["keycap_layout"] in ("tr", "en"):
                self._state["prefs"]["keycap_layout"] = patch["keycap_layout"]
            if "auto_apply" in patch:
                self._state["prefs"]["auto_apply"] = bool(patch["auto_apply"])
            self._save_unlocked(self._state)
            return dict(self._state["prefs"])

    def list_macros(self) -> list[dict[str, Any]]:
        with self._lock:
            return json.loads(json.dumps(self._state["macros"]))

    def replace_macros(self, macros: list[dict[str, Any]]) -> list[dict[str, Any]]:
        validated = [validate_macro(m) for m in macros]
        with self._lock:
            self._state["macros"] = validated
            self._save_unlocked(self._state)
            return json.loads(json.dumps(self._state["macros"]))

    def upsert_macro(self, macro: dict[str, Any]) -> dict[str, Any]:
        clean = validate_macro(macro)
        with self._lock:
            macros = self._state["macros"]
            for i, existing in enumerate(macros):
                if existing["id"] == clean["id"]:
                    macros[i] = clean
                    break
            else:
                macros.append(clean)
            self._save_unlocked(self._state)
            return clean

    def delete_macro(self, mid: str) -> bool:
        with self._lock:
            before = len(self._state["macros"])
            self._state["macros"] = [m for m in self._state["macros"] if m["id"] != mid]
            changed = len(self._state["macros"]) != before
            if changed:
                self._save_unlocked(self._state)
            return changed

    def list_profiles(self) -> list[dict[str, Any]]:
        with self._lock:
            return json.loads(json.dumps(self._state["profiles"]))

    def upsert_profile(self, profile: dict[str, Any]) -> dict[str, Any]:
        clean = validate_profile(profile)
        with self._lock:
            profs = self._state["profiles"]
            for i, existing in enumerate(profs):
                if existing["id"] == clean["id"]:
                    profs[i] = clean
                    break
            else:
                profs.append(clean)
            self._save_unlocked(self._state)
            return clean

    def get_profile(self, pid: str) -> dict[str, Any] | None:
        with self._lock:
            for p in self._state["profiles"]:
                if p["id"] == pid:
                    return json.loads(json.dumps(p))
        for bp in BUILTIN_PROFILES:
            if bp["id"] == pid:
                return json.loads(json.dumps(bp))
        return None

    def get_scene_names(self) -> list[str]:
        with self._lock:
            return list(self._state["scene_names"])

    def update_scene_names(self, names: Any) -> list[str]:
        if not isinstance(names, list) or len(names) != 5:
            raise ValueError("scene_names 5 elemanlı liste olmalıdır.")
        clean = [str(n or f"Sahne {i+1}").strip()[:24] or f"Sahne {i+1}" for i, n in enumerate(names)]
        with self._lock:
            self._state["scene_names"] = clean
            self._save_unlocked(self._state)
            return list(clean)

    def get_auto_switch(self) -> dict[str, Any]:
        with self._lock:
            return json.loads(json.dumps(self._state["auto_switch"]))

    def update_auto_switch(self, patch: Any) -> dict[str, Any]:
        if not isinstance(patch, dict):
            raise ValueError("auto_switch nesne olmalıdır.")
        with self._lock:
            cur = self._state["auto_switch"]
            if "enabled" in patch:
                cur["enabled"] = bool(patch["enabled"])
            if "locked" in patch:
                cur["locked"] = bool(patch["locked"])
            if "default_profile_id" in patch:
                dpid = patch["default_profile_id"]
                cur["default_profile_id"] = str(dpid)[:48] if dpid else None
            if "rules" in patch:
                raw_rules = patch["rules"]
                if not isinstance(raw_rules, list):
                    raise ValueError("rules liste olmalıdır.")
                clean_rules: list[dict[str, Any]] = []
                for r in raw_rules[:50]:
                    if not isinstance(r, dict):
                        continue
                    exe = str(r.get("exe") or "").strip()[:80]
                    pid = str(r.get("profile_id") or "").strip()[:48]
                    if not exe or not pid:
                        continue
                    clean_rules.append({
                        "id": str(r.get("id") or f"rule-{uuid.uuid4().hex[:8]}")[:48],
                        "exe": exe,
                        "profile_id": pid,
                        "lighting_only": bool(r.get("lighting_only", True)),
                        "enabled": bool(r.get("enabled", True)),
                    })
                cur["rules"] = clean_rules
            self._save_unlocked(self._state)
            return json.loads(json.dumps(cur))

    def delete_profile(self, pid: str) -> bool:
        with self._lock:
            before = len(self._state["profiles"])
            self._state["profiles"] = [p for p in self._state["profiles"] if p["id"] != pid]
            changed = len(self._state["profiles"]) != before
            if changed:
                self._save_unlocked(self._state)
            return changed
