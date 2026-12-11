# AULA F87 Studio

> A modern, zero-dependency, open-source Windows desktop controller for the **AULA F87 TK** mechanical keyboard — built as a clean, fast replacement for the stock vendor utility.

[![CI](https://github.com/furkaneroglu/aula-f87-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/furkaneroglu/aula-f87-studio/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-6366f1.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-22d3ee.svg)](https://www.python.org/)
[![Dependencies: Zero](https://img.shields.io/badge/Dependencies-Zero-10b981.svg)](#architecture)

---

## Highlights

- **Interactive 88-Key ISO Visual Keyboard** — Live 60 FPS RGB simulator with instant **TR-Q / US** keycap legend toggle and **Turkish / English** UI localization.
- **1-Click Quick Hardware Modes** — Built-in **Gaming (FPS)**, **Coding**, **Night**, **Eco Battery**, and **Studio RGB** profiles right below the keyboard that switch custom Per-Key/lighting colors, debounce actuation sensitivity (Stage 1–3), and wireless sleep timer in one click (and can also be bound directly to apps in Auto-Switch).
- **Full Onboard Lighting Engine** — All 20 hardware effects with brightness, speed, multi-color/rainbow toggle, 7-slot per-effect color palette, and serialized write queuing.
- **5-Scene Onboard RGB Deck + Design Studio** — Unlock all **5 onboard flash Per-Key RGB slots (`S1–S5`)**, paint with **Brush / Eyedropper / Eraser / Mirror Symmetry**, **Undo/Redo (`Ctrl+Z`/`Ctrl+Y`)**, **1-click Zone Paint** (`WASD`, `F1–F12`, `1–0`, Arrows, Modifiers, Alphas), **2-color Spatial Gradient Generator**, and 6 curated themes.
- **Dual-Layer Keymap Remapper** — Remap **Layer 0 (Default)** and **Layer 1 (FN1)** with key capture (left/right modifier aware), combos, multimedia, mouse, system, keyboard hardware controls, and macros.
- **Macro Studio** — Live keystroke recorder (repeat-filtered + auto key-release), **Text-to-Macro** generator (TR-Q & US), **Mouse Left/Right Click** steps, step reordering, delay humanizer (`±20%`), and live hardware flash byte meter (`8 KiB` wireless / `10 KiB` wired).
- **Smart App Auto-Profile Switcher** — Native Win32 foreground window monitor that automatically switches your keyboard profile when you launch or focus specific apps or games (e.g., `Code.exe`, `cs2.exe`), with debouncing, fallback profile, and manual lock.
- **Keyboard Test Lab** — Live **NKRO rollover counter**, **switch chatter detector (`<45 ms`)**, **typing heatmap**, live keystroke timing stream, and an **FN1 Cheat-Sheet** overlay.
- **Spotlight Command Palette (`Ctrl+K`)** — Fuzzy-search effects, brightness presets, RGB scenes, saved profiles, and tabs in Turkish or English.
- **Dual-Mode Native Windows HID** — Talks directly to both the **2.4G Wireless Dongle** and **Wired USB** interfaces using pure Win32 `ctypes` (`hid.dll`, `setupapi.dll`, `kernel32.dll`) — **no `pip install` needed**.

---

## Supported Hardware

| Connection Mode | VID | PID | HID Usage Page / Usage | Report Protocol |
| :--- | :---: | :---: | :---: | :--- |
| **2.4G Wireless Dongle** | `0x3554` | `0xFA09` | `0xFF02` / `0x0002` | 20-byte Input/Output, Report ID `0x13` (8-bit checksum) |
| **Wired USB** | `0x258A` | `0x010C` | `0xFF00` / `0x0001` | 520-byte Feature reports, Report ID `0x06` |

> **Hardware Safety Note:** Always close the official AULA vendor software before running AULA F87 Studio so both apps do not contend for the same HID interface.

---

## Quick Start (Windows)

### Option 1: Standalone `.exe` (No Python Needed)
1. Download **`AulaF87Studio.exe`** from the [Releases](https://github.com/furkaneroglu/aula-f87-studio/releases) page.
2. Double-click **`AulaF87Studio.exe`** — it starts the local HID bridge and opens the app in a dedicated window automatically.

### Option 2: Run from Source (Python 3.10+, Zero Dependencies)
1. Clone this repository:
   ```powershell
   git clone https://github.com/furkaneroglu/aula-f87-studio.git
   cd aula-f87-studio
   ```
2. Double-click **`Start Aula F87 Studio.bat`** or run:
   ```powershell
   python launch.pyw
   ```

### Build `.exe` Yourself
```powershell
pip install pyinstaller
python build_exe.py
```
This generates `AulaF87Studio.exe` (and `dist/AulaF87Studio.exe`) with the embedded icon, backend, and frontend.

The local bridge binds strictly to `127.0.0.1` (with `Host`, `Origin`, and `Sec-Fetch-Site` validation to prevent DNS rebinding and cross-origin CSRF) and shuts down automatically when you close the app window.

Local profiles, macros, scene names, and auto-switch rules are stored in `%LOCALAPPDATA%\AulaF87Studio\state.json`.

---

## Keyboard Shortcuts

| Shortcut | Context | Action |
| :--- | :--- | :--- |
| `Ctrl + K` | Global | Open Spotlight Command Palette |
| `Ctrl + Z` / `Ctrl + Y` | Per-Key RGB tab | Undo / Redo paint changes |
| `Esc` | Any modal | Close dialog safely |

---

## Architecture

```text
aula-f87-studio/
├── launch.pyw                  # Desktop launcher (starts local server + Chromium --app window)
├── Start Aula F87 Studio.bat   # One-click Windows launcher (auto-detects pythonw/pyw/python)
├── backend/
│   ├── hid_driver.py           # Native Win32 HID driver (2.4G CDev3632 + Wired CDevG5KB)
│   ├── keymap_data.py          # 88-key ISO geometry, HID codes, 20 lighting modes & factory palette
│   ├── app_watcher.py          # Native Win32 foreground process monitor for Smart App Profiles
│   ├── profiles.py             # Local JSON store with strict schema validation & corrupt backup
│   └── server.py               # ThreadingHTTPServer (127.0.0.1 only) + REST API + static UI
├── frontend/
│   ├── index.html              # Single-page Studio layout
│   ├── styles.css              # Glassmorphic dark studio theme & sculpted 3D keycaps
│   └── app.js                  # Serialized write queue, 60fps RGB simulator, Design Studio, Test Lab
└── tests/
    └── test_studio.py          # Unit, mocked-protocol & HTTP security test suite
```

### Running Tests

```powershell
python -W error -m unittest discover -s tests -v
node --check frontend/app.js
```

---

## Disclaimer

This is an independent open-source project created by reverse-engineering the HID communication protocol of the AULA F87 TK keyboard. It is **not affiliated with, endorsed by, or supported by AULA / Tarantula**, and redistributes no proprietary vendor files or binaries. Use at your own risk.

## License

Released under the [MIT License](LICENSE).
