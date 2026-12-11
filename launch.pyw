"""
Desktop App Launcher for AULA F87 Studio.
Works identically both from source (`python launch.pyw`) and as a standalone
PyInstaller executable (`AulaF87Studio.exe`).
Starts the local HID backend server and opens the UI in a clean dedicated app window
(Edge/Chrome/Brave --app mode), automatically exiting when the window closes.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser
from pathlib import Path

if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    ROOT_DIR = Path(sys._MEIPASS)
else:
    ROOT_DIR = Path(__file__).resolve().parent

BACKEND_DIR = ROOT_DIR / "backend"
if BACKEND_DIR.is_dir() and str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from server import start_server


def find_app_browser() -> str | None:
    candidates = [
        Path(os.environ.get("PROGRAMFILES(X86)", "")) / "Microsoft/Edge/Application/msedge.exe",
        Path(os.environ.get("PROGRAMFILES", "")) / "Microsoft/Edge/Application/msedge.exe",
        Path(os.environ.get("PROGRAMFILES", "")) / "Google/Chrome/Application/chrome.exe",
        Path(os.environ.get("PROGRAMFILES(X86)", "")) / "Google/Chrome/Application/chrome.exe",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe",
        Path(os.environ.get("LOCALAPPDATA", "")) / "BraveSoftware/Brave-Browser/Application/brave.exe",
    ]
    for p in candidates:
        if p.is_file():
            return str(p)
    for cmd in ("msedge", "chrome", "brave"):
        found = shutil.which(cmd)
        if found:
            return found
    return None


def main() -> None:
    self_test = "--self-test" in sys.argv
    httpd, port, ctx = start_server()
    url = f"http://127.0.0.1:{port}/"
    server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    server_thread.start()

    try:
        if self_test:
            with urllib.request.urlopen(f"{url}api/bootstrap", timeout=5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                if resp.status != 200 or len(data.get("keys", [])) != 88:
                    sys.exit(2)
            with urllib.request.urlopen(url, timeout=5) as resp:
                if resp.status != 200 or b"AULA F87 Studio" not in resp.read():
                    sys.exit(3)
            return

        browser = find_app_browser()
        if browser:
            profile_dir = (
                Path(os.environ.get("LOCALAPPDATA") or os.path.expanduser("~"))
                / "AulaF87Studio"
                / "webview_profile"
            )
            profile_dir.mkdir(parents=True, exist_ok=True)
            proc = subprocess.Popen([
                browser,
                f"--app={url}",
                f"--user-data-dir={profile_dir}",
                "--window-size=1360,900",
                "--disable-features=TranslateUI",
            ])
            proc.wait()
            # Give any in-flight save request a brief moment to finish
            time.sleep(0.2)
        else:
            webbrowser.open(url)
            while True:
                time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        httpd.shutdown()
        httpd.server_close()
        ctx.close()


if __name__ == "__main__":
    main()
