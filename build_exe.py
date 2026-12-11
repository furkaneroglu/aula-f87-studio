"""
Build standalone Windows executable (`AulaF87Studio.exe`) using PyInstaller.
Generates a crisp multi-resolution custom `.ico` icon using only the Python stdlib,
bundles `backend/` and `frontend/`, and copies the final exe to the project root & `dist/`.
"""

from __future__ import annotations

import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS_DIR = ROOT / "assets"
ICON_PATH = ASSETS_DIR / "aula-f87-studio.ico"


def _png_chunk(tag: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)


def _render_icon_png(size: int) -> bytes:
    """Render a sleek dark-studio rounded keyboard icon as RGBA PNG bytes."""
    rows = bytearray()
    for y in range(size):
        rows.append(0)  # PNG filter type 0
        ny = (y + 0.5) / size
        for x in range(size):
            nx = (x + 0.5) / size

            # Rounded square mask (radius 0.24)
            rx = max(0.0, abs(nx - 0.5) - 0.26)
            ry = max(0.0, abs(ny - 0.5) - 0.26)
            dist = (rx * rx + ry * ry) ** 0.5
            if dist > 0.24:
                rows.extend((0, 0, 0, 0))
                continue

            # Subtle dark gradient background (#0d101b -> #15192b)
            r = int(13 + nx * 10 + ny * 8)
            g = int(16 + nx * 11 + ny * 9)
            b = int(27 + nx * 18 + ny * 14)
            a = 255

            # Outer subtle indigo/cyan border
            if dist > 0.215:
                t = (nx + ny) * 0.5
                r = int(99 * (1 - t) + 34 * t)
                g = int(102 * (1 - t) + 211 * t)
                b = int(241 * (1 - t) + 238 * t)

            # Keyboard frame outline (x: 0.14..0.86, y: 0.27..0.73)
            in_frame = 0.14 <= nx <= 0.86 and 0.27 <= ny <= 0.73
            in_inner = 0.195 <= nx <= 0.805 and 0.325 <= ny <= 0.675
            if in_frame and not in_inner:
                t = (nx - 0.14) / 0.72
                r = int(110 * (1 - t) + 34 * t)
                g = int(115 * (1 - t) + 211 * t)
                b = int(248 * (1 - t) + 238 * t)

            # Keycaps row 1 (4 glowing keys)
            if 0.37 <= ny <= 0.48:
                for idx, (x0, x1) in enumerate([(0.24, 0.34), (0.38, 0.48), (0.52, 0.62), (0.66, 0.76)]):
                    if x0 <= nx <= x1:
                        cols = [(129, 140, 248), (96, 165, 250), (56, 189, 248), (34, 211, 238)]
                        r, g, b = cols[idx]
                        break

            # Spacebar row (gradient bar)
            if 0.54 <= ny <= 0.63 and 0.28 <= nx <= 0.72:
                t = (nx - 0.28) / 0.44
                r = int(99 * (1 - t) + 34 * t)
                g = int(102 * (1 - t) + 211 * t)
                b = int(241 * (1 - t) + 238 * t)

            rows.extend((r, g, b, a))

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(rows), 9)
    return b"\x89PNG\r\n\x1a\n" + _png_chunk(b"IHDR", ihdr) + _png_chunk(b"IDAT", idat) + _png_chunk(b"IEND", b"")


def build_ico(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    sizes = [16, 32, 48, 64, 256]
    pngs = [_render_icon_png(s) for s in sizes]
    header = struct.pack("<HHH", 0, 1, len(sizes))
    offset = 6 + 16 * len(sizes)
    entries = bytearray()
    for s, blob in zip(sizes, pngs):
        w = 0 if s == 256 else s
        h = 0 if s == 256 else s
        entries.extend(struct.pack("<BBBBHHII", w, h, 0, 0, 1, 32, len(blob), offset))
        offset += len(blob)
    path.write_bytes(header + bytes(entries) + b"".join(pngs))


def main() -> None:
    print("Generating custom icon...")
    build_ico(ICON_PATH)

    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--clean",
        "--onefile",
        "--windowed",
        "--name",
        "AulaF87Studio",
        "--icon",
        str(ICON_PATH),
        "--paths",
        str(ROOT / "backend"),
        "--add-data",
        f"{ROOT / 'frontend'};frontend",
        "--hidden-import",
        "app_watcher",
        "--hidden-import",
        "hid_driver",
        "--hidden-import",
        "keymap_data",
        "--hidden-import",
        "profiles",
        "--hidden-import",
        "server",
        str(ROOT / "launch.pyw"),
    ]
    print("Building AulaF87Studio.exe via PyInstaller...")
    subprocess.run(cmd, cwd=ROOT, check=True)

    built = ROOT / "dist" / "AulaF87Studio.exe"
    target = ROOT / "AulaF87Studio.exe"
    size_mb = built.stat().st_size / (1024 * 1024)
    try:
        shutil.copy2(built, target)
        print(f"Built successfully: {target} ({size_mb:.2f} MB)")
    except PermissionError:
        print(f"Built successfully: {built} ({size_mb:.2f} MB) — root copy skipped because AulaF87Studio.exe is currently running.")


if __name__ == "__main__":
    main()
