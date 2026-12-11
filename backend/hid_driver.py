"""
Native Windows HID driver for AULA F87 TK (both 2.4G Wireless CDev3632 and Wired USB CDevG5KB).
Zero third-party dependencies — uses Win32 hid.dll, setupapi.dll, and kernel32.dll via ctypes.
Protocol reverse-engineered from OemDrv.exe and verified against live hardware.
"""

from __future__ import annotations

import ctypes
from ctypes import wintypes
import queue
import re
import struct
import threading
import time
from collections import deque
from typing import Any

from keymap_data import (
    DEFAULT_PALETTE,
    HW_TO_MODE,
    LED_CFG_LEN,
    LIGHTING_MODES,
    MATRIX_LEN,
    PID_WIRED,
    PID_WIRELESS,
    RGB_PLANAR_LEN,
    RGB_TAB_LEN,
    VID_WIRED,
    VID_WIRELESS,
)

# Win32 DLL bindings
setupapi = ctypes.WinDLL("setupapi.dll")
hid = ctypes.WinDLL("hid.dll")
kernel32 = ctypes.WinDLL("kernel32.dll")


class GUID(ctypes.Structure):
    _fields_ = [
        ("Data1", wintypes.DWORD),
        ("Data2", wintypes.WORD),
        ("Data3", wintypes.WORD),
        ("Data4", ctypes.c_ubyte * 8),
    ]


class SP_DEVICE_INTERFACE_DATA(ctypes.Structure):
    _fields_ = [
        ("cbSize", wintypes.DWORD),
        ("InterfaceClassGuid", GUID),
        ("Flags", wintypes.DWORD),
        ("Reserved", ctypes.POINTER(ctypes.c_ulong)),
    ]


class HIDD_ATTRIBUTES(ctypes.Structure):
    _fields_ = [
        ("Size", wintypes.DWORD),
        ("VendorID", wintypes.USHORT),
        ("ProductID", wintypes.USHORT),
        ("VersionNumber", wintypes.USHORT),
    ]


class HIDP_CAPS(ctypes.Structure):
    _fields_ = [
        ("Usage", wintypes.USHORT),
        ("UsagePage", wintypes.USHORT),
        ("InputReportByteLength", wintypes.USHORT),
        ("OutputReportByteLength", wintypes.USHORT),
        ("FeatureReportByteLength", wintypes.USHORT),
        ("Reserved", wintypes.USHORT * 17),
        ("NumberLinkCollectionNodes", wintypes.USHORT),
        ("NumberInputButtonCaps", wintypes.USHORT),
        ("NumberInputValueCaps", wintypes.USHORT),
        ("NumberInputDataIndices", wintypes.USHORT),
        ("NumberOutputButtonCaps", wintypes.USHORT),
        ("NumberOutputValueCaps", wintypes.USHORT),
        ("NumberOutputDataIndices", wintypes.USHORT),
        ("NumberFeatureButtonCaps", wintypes.USHORT),
        ("NumberFeatureValueCaps", wintypes.USHORT),
        ("NumberFeatureDataIndices", wintypes.USHORT),
    ]


class OVERLAPPED(ctypes.Structure):
    _fields_ = [
        ("Internal", ctypes.c_void_p),
        ("InternalHigh", ctypes.c_void_p),
        ("Offset", wintypes.DWORD),
        ("OffsetHigh", wintypes.DWORD),
        ("hEvent", wintypes.HANDLE),
    ]


hid.HidD_GetHidGuid.argtypes = [ctypes.POINTER(GUID)]
hid.HidD_GetAttributes.argtypes = [wintypes.HANDLE, ctypes.POINTER(HIDD_ATTRIBUTES)]
hid.HidD_GetAttributes.restype = wintypes.BOOLEAN
hid.HidD_GetPreparsedData.argtypes = [wintypes.HANDLE, ctypes.POINTER(ctypes.c_void_p)]
hid.HidD_GetPreparsedData.restype = wintypes.BOOLEAN
hid.HidD_FreePreparsedData.argtypes = [ctypes.c_void_p]
hid.HidP_GetCaps.argtypes = [ctypes.c_void_p, ctypes.POINTER(HIDP_CAPS)]
hid.HidD_SetFeature.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.ULONG]
hid.HidD_SetFeature.restype = wintypes.BOOLEAN
hid.HidD_GetFeature.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.ULONG]
hid.HidD_GetFeature.restype = wintypes.BOOLEAN

setupapi.SetupDiGetClassDevsW.argtypes = [ctypes.POINTER(GUID), wintypes.LPCWSTR, wintypes.HWND, wintypes.DWORD]
setupapi.SetupDiGetClassDevsW.restype = ctypes.c_void_p
setupapi.SetupDiEnumDeviceInterfaces.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(GUID), wintypes.DWORD, ctypes.POINTER(SP_DEVICE_INTERFACE_DATA)]
setupapi.SetupDiGetDeviceInterfaceDetailW.argtypes = [ctypes.c_void_p, ctypes.POINTER(SP_DEVICE_INTERFACE_DATA), ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), ctypes.c_void_p]
setupapi.SetupDiDestroyDeviceInfoList.argtypes = [ctypes.c_void_p]

kernel32.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
kernel32.CreateFileW.restype = wintypes.HANDLE
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.ReadFile.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), ctypes.POINTER(OVERLAPPED)]
kernel32.ReadFile.restype = wintypes.BOOL
kernel32.WriteFile.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), ctypes.POINTER(OVERLAPPED)]
kernel32.WriteFile.restype = wintypes.BOOL
kernel32.CreateEventW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.BOOL, wintypes.LPCWSTR]
kernel32.CreateEventW.restype = wintypes.HANDLE
kernel32.SetEvent.argtypes = [wintypes.HANDLE]
kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
kernel32.WaitForSingleObject.restype = wintypes.DWORD
kernel32.WaitForMultipleObjects.argtypes = [wintypes.DWORD, ctypes.POINTER(wintypes.HANDLE), wintypes.BOOL, wintypes.DWORD]
kernel32.WaitForMultipleObjects.restype = wintypes.DWORD
kernel32.CancelIoEx.argtypes = [wintypes.HANDLE, ctypes.POINTER(OVERLAPPED)]
kernel32.CancelIoEx.restype = wintypes.BOOL
kernel32.GetOverlappedResult.argtypes = [wintypes.HANDLE, ctypes.POINTER(OVERLAPPED), ctypes.POINTER(wintypes.DWORD), wintypes.BOOL]
kernel32.GetOverlappedResult.restype = wintypes.BOOL
kernel32.GetLastError.restype = wintypes.DWORD

INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value
GENERIC_READ = 0x80000000
GENERIC_WRITE = 0x40000000
FILE_SHARE_READ = 1
FILE_SHARE_WRITE = 2
OPEN_EXISTING = 3
FILE_FLAG_OVERLAPPED = 0x40000000
ERROR_IO_PENDING = 997
ERROR_DEVICE_NOT_CONNECTED = 1167
ERROR_INVALID_HANDLE = 6
WAIT_OBJECT_0 = 0
WAIT_TIMEOUT = 258

HEX8_RE = re.compile(r"^[0-9a-fA-F]{8}$")
WIRELESS_RGB_READ_LEN = 490  # Firmware 0x49 returns 35 * 14 = 490 bytes (includes Psd at 483..489)
WIRELESS_MAX_MACRO_BYTES = 8192  # 4-bit subcommand (0..15) * 512 bytes
WIRED_MAX_MACRO_BYTES = 0x2800   # 10 KiB


class AulaHidError(RuntimeError):
    pass


class AulaF87Driver:
    """Thread-safe dual-mode HID controller for AULA F87 TK."""

    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._handle: int | None = None
        self._mode: str | None = None  # "wired" | "wireless"
        self._path: str | None = None
        self._fw_version: int = 0
        self._vid: int = 0
        self._pid: int = 0
        self._logs: deque[dict[str, Any]] = deque(maxlen=150)

        # Wireless 3632 background reader thread & queue (mirrors OemDrv ServiceThread_3632)
        self._rx_queue: queue.Queue[bytes] = queue.Queue(maxsize=256)
        self._reader_thread: threading.Thread | None = None
        self._stop_event: int | None = None
        self._reader_dead: bool = False

    def _log(self, level: str, msg: str) -> None:
        self._logs.append({
            "ts": time.strftime("%H:%M:%S"),
            "level": level,
            "msg": msg,
        })

    def get_logs(self) -> list[dict[str, Any]]:
        return list(self._logs)

    @staticmethod
    def enumerate_devices() -> list[dict[str, Any]]:
        """Enumerate connected AULA F87 TK wired and 2.4G wireless HID endpoints."""
        guid = GUID()
        hid.HidD_GetHidGuid(ctypes.byref(guid))
        dev_info = setupapi.SetupDiGetClassDevsW(ctypes.byref(guid), None, None, 0x12)
        if not dev_info or dev_info == INVALID_HANDLE_VALUE:
            return []

        found: list[dict[str, Any]] = []
        try:
            idx = 0
            detail_cb = 8 if ctypes.sizeof(ctypes.c_void_p) == 8 else 6
            while True:
                iface = SP_DEVICE_INTERFACE_DATA()
                iface.cbSize = ctypes.sizeof(iface)
                if not setupapi.SetupDiEnumDeviceInterfaces(dev_info, None, ctypes.byref(guid), idx, ctypes.byref(iface)):
                    break
                idx += 1
                req = wintypes.DWORD(0)
                setupapi.SetupDiGetDeviceInterfaceDetailW(dev_info, ctypes.byref(iface), None, 0, ctypes.byref(req), None)
                if req.value == 0:
                    continue
                buf = ctypes.create_string_buffer(req.value)
                ctypes.cast(buf, ctypes.POINTER(wintypes.DWORD))[0] = detail_cb
                if not setupapi.SetupDiGetDeviceInterfaceDetailW(dev_info, ctypes.byref(iface), buf, req.value, None, None):
                    continue
                path = ctypes.wstring_at(ctypes.addressof(buf) + 4)
                pl = path.lower()
                if "3554" not in pl and "258a" not in pl:
                    continue

                h = kernel32.CreateFileW(path, 0, FILE_SHARE_READ | FILE_SHARE_WRITE, None, OPEN_EXISTING, 0, None)
                if h == INVALID_HANDLE_VALUE:
                    continue
                try:
                    attrs = HIDD_ATTRIBUTES()
                    attrs.Size = ctypes.sizeof(attrs)
                    if not hid.HidD_GetAttributes(h, ctypes.byref(attrs)):
                        continue
                    pp = ctypes.c_void_p()
                    caps = HIDP_CAPS()
                    if hid.HidD_GetPreparsedData(h, ctypes.byref(pp)):
                        hid.HidP_GetCaps(pp, ctypes.byref(caps))
                        hid.HidD_FreePreparsedData(pp)

                    # Wired G5KB interface: VID=258A, PID=010C, UP=FF00, U=0001, Feat=520
                    if (
                        attrs.VendorID == VID_WIRED
                        and attrs.ProductID == PID_WIRED
                        and caps.UsagePage == 0xFF00
                        and caps.Usage == 0x0001
                        and caps.FeatureReportByteLength == 520
                    ):
                        found.append({
                            "mode": "wired",
                            "path": path,
                            "vid": attrs.VendorID,
                            "pid": attrs.ProductID,
                            "version": attrs.VersionNumber,
                        })
                    # Wireless 3632 dongle interface: VID=3554, PID=FA09, UP=FF02, U=0002, In=20, Out=20
                    elif (
                        attrs.VendorID == VID_WIRELESS
                        and attrs.ProductID == PID_WIRELESS
                        and caps.UsagePage == 0xFF02
                        and caps.Usage == 0x0002
                        and caps.InputReportByteLength == 20
                        and caps.OutputReportByteLength == 20
                    ):
                        found.append({
                            "mode": "wireless",
                            "path": path,
                            "vid": attrs.VendorID,
                            "pid": attrs.ProductID,
                            "version": attrs.VersionNumber,
                        })
                finally:
                    kernel32.CloseHandle(h)
        finally:
            setupapi.SetupDiDestroyDeviceInfoList(dev_info)

        # Prefer wired if both plugged in
        found.sort(key=lambda d: 0 if d["mode"] == "wired" else 1)
        return found

    def _stop_reader(self) -> None:
        if self._stop_event is not None:
            try:
                kernel32.SetEvent(self._stop_event)
            except Exception:
                pass
        if self._handle is not None:
            try:
                kernel32.CancelIoEx(self._handle, None)
            except Exception:
                pass
        if self._reader_thread is not None and self._reader_thread.is_alive():
            self._reader_thread.join(timeout=1.0)
        self._reader_thread = None
        if self._stop_event is not None:
            try:
                kernel32.CloseHandle(self._stop_event)
            except Exception:
                pass
            self._stop_event = None
        self._flush_rx_queue()

    def _flush_rx_queue(self) -> None:
        while True:
            try:
                self._rx_queue.get_nowait()
            except queue.Empty:
                break

    def _start_wireless_reader(self, handle: int) -> None:
        self._stop_reader()
        self._reader_dead = False
        self._stop_event = kernel32.CreateEventW(None, True, False, None)
        self._reader_thread = threading.Thread(
            target=self._wireless_reader_loop,
            args=(handle, self._stop_event),
            name="Aula3632Reader",
            daemon=True,
        )
        self._reader_thread.start()

    def _wireless_reader_loop(self, handle: int, stop_event: int) -> None:
        io_event = kernel32.CreateEventW(None, False, False, None)
        wait_handles = (wintypes.HANDLE * 2)(io_event, stop_event)
        try:
            while True:
                buf = ctypes.create_string_buffer(20)
                ov = OVERLAPPED()
                ov.hEvent = io_event
                read_n = wintypes.DWORD(0)

                ok = kernel32.ReadFile(handle, buf, 20, ctypes.byref(read_n), ctypes.byref(ov))
                if not ok:
                    err = kernel32.GetLastError()
                    if err == ERROR_IO_PENDING:
                        res = kernel32.WaitForMultipleObjects(2, wait_handles, False, 0xFFFFFFFF)
                        if res == WAIT_OBJECT_0 + 1:
                            kernel32.CancelIoEx(handle, ctypes.byref(ov))
                            kernel32.GetOverlappedResult(handle, ctypes.byref(ov), ctypes.byref(read_n), True)
                            break
                        if res != WAIT_OBJECT_0:
                            continue
                        if not kernel32.GetOverlappedResult(handle, ctypes.byref(ov), ctypes.byref(read_n), True):
                            gerr = kernel32.GetLastError()
                            if gerr in (ERROR_DEVICE_NOT_CONNECTED, ERROR_INVALID_HANDLE):
                                self._reader_dead = True
                                break
                            continue
                    elif err in (ERROR_DEVICE_NOT_CONNECTED, ERROR_INVALID_HANDLE):
                        self._reader_dead = True
                        break
                    else:
                        time.sleep(0.05)
                        continue

                if read_n.value != 20:
                    continue
                raw = bytes(buf[:20])
                if raw[0] != 0x13:
                    continue
                if (sum(raw[:19]) & 0xFF) != raw[19]:
                    continue
                try:
                    self._rx_queue.put_nowait(raw)
                except queue.Full:
                    try:
                        self._rx_queue.get_nowait()
                    except queue.Empty:
                        pass
                    try:
                        self._rx_queue.put_nowait(raw)
                    except queue.Full:
                        pass
        finally:
            kernel32.CloseHandle(io_event)

    def close(self) -> None:
        with self._lock:
            self._stop_reader()
            if self._handle is not None:
                try:
                    kernel32.CloseHandle(self._handle)
                except Exception:
                    pass
                self._handle = None
                self._mode = None
                self._path = None

    def _invalidate_handle(self, reason: str) -> None:
        self._log("warn", f"HID bağlantısı sıfırlanıyor: {reason}")
        self.close()

    def ensure_connected(self) -> dict[str, Any]:
        """Connect (or verify existing connection) to AULA F87 TK."""
        with self._lock:
            devs = self.enumerate_devices()
            if not devs:
                self.close()
                raise AulaHidError("Klavye bulunamadı. USB kablosu veya 2.4G alıcıyı kontrol edin.")

            chosen = devs[0]
            if self._handle is not None and self._path == chosen["path"]:
                if self._mode == "wireless" and (self._reader_dead or not self._reader_thread or not self._reader_thread.is_alive()):
                    self._invalidate_handle("Kablosuz okuyucu iş parçacığı durdu")
                else:
                    # Verify handle is still valid on Windows
                    attrs = HIDD_ATTRIBUTES()
                    attrs.Size = ctypes.sizeof(attrs)
                    if hid.HidD_GetAttributes(self._handle, ctypes.byref(attrs)):
                        return chosen
                    self._invalidate_handle("HID tanıtıcısı geçersiz")

            self.close()
            flags = FILE_FLAG_OVERLAPPED if chosen["mode"] == "wireless" else 0
            h = kernel32.CreateFileW(
                chosen["path"],
                GENERIC_READ | GENERIC_WRITE,
                FILE_SHARE_READ | FILE_SHARE_WRITE,
                None,
                OPEN_EXISTING,
                flags,
                None,
            )
            if h == INVALID_HANDLE_VALUE:
                err = kernel32.GetLastError()
                raise AulaHidError(f"HID cihazı açılamadı (Win32 hata {err}).")

            self._handle = h
            self._mode = chosen["mode"]
            self._path = chosen["path"]
            self._vid = chosen["vid"]
            self._pid = chosen["pid"]
            self._fw_version = chosen["version"]
            if self._mode == "wireless":
                self._start_wireless_reader(h)
            self._log("info", f"Bağlandı: {self._mode.upper()} ({self._vid:04X}:{self._pid:04X}, FW 0x{self._fw_version:04X})")
            return chosen

    # ------------------------------------------------------------------
    # Low-level Wireless 3632 transport (Report ID 0x13, 20-byte packets)
    # ------------------------------------------------------------------
    def _write_20(self, pkt: bytes, timeout_ms: int = 800) -> None:
        assert self._handle is not None
        if len(pkt) != 20:
            raise ValueError("3632 paketi 20 byte olmalıdır.")
        for attempt in range(3):
            ev = kernel32.CreateEventW(None, False, False, None)
            ov = OVERLAPPED()
            ov.hEvent = ev
            written = wintypes.DWORD(0)
            try:
                ok = kernel32.WriteFile(self._handle, pkt, 20, ctypes.byref(written), ctypes.byref(ov))
                if ok:
                    if written.value != 20:
                        raise AulaHidError(f"Eksik kablosuz yazma: {written.value}/20 byte.")
                    return
                err = kernel32.GetLastError()
                if err == ERROR_IO_PENDING:
                    res = kernel32.WaitForSingleObject(ev, timeout_ms)
                    if res == WAIT_OBJECT_0:
                        if not kernel32.GetOverlappedResult(self._handle, ctypes.byref(ov), ctypes.byref(written), True):
                            gerr = kernel32.GetLastError()
                            if gerr in (ERROR_DEVICE_NOT_CONNECTED, ERROR_INVALID_HANDLE):
                                self._invalidate_handle(f"WriteFile bağlantısı koptu ({gerr})")
                            raise AulaHidError(f"Kablosuz yazma tamamlanamadı (Win32 {gerr}).")
                        if written.value != 20:
                            raise AulaHidError(f"Eksik kablosuz yazma: {written.value}/20 byte.")
                        return
                    kernel32.CancelIoEx(self._handle, ctypes.byref(ov))
                    kernel32.GetOverlappedResult(self._handle, ctypes.byref(ov), ctypes.byref(written), True)
                    if attempt < 2:
                        time.sleep(0.02)
                        continue
                    raise AulaHidError("Kablosuz yazma zaman aşımı.")
                if err in (ERROR_DEVICE_NOT_CONNECTED, ERROR_INVALID_HANDLE):
                    self._invalidate_handle(f"WriteFile hatası ({err})")
                raise AulaHidError(f"Kablosuz WriteFile hatası: {err}")
            finally:
                kernel32.CloseHandle(ev)

    def _read_rx_packet(self, timeout_s: float = 1.5) -> bytes:
        try:
            return self._rx_queue.get(timeout=timeout_s)
        except queue.Empty as exc:
            raise TimeoutError("Kablosuz okuma zaman aşımı.") from exc

    @staticmethod
    def _build_3632_pkt(cmd: int, total: int, index: int, sub: int, payload: bytes = b"") -> bytes:
        pkt = bytearray(20)
        pkt[0] = 0x13
        pkt[1] = cmd & 0xFF
        pkt[2] = total & 0xFF
        pkt[3] = index & 0xFF
        plen = len(payload)
        pkt[4] = ((sub & 0x0F) << 4) | (plen & 0x0F)
        if plen:
            pkt[5 : 5 + plen] = payload
        pkt[19] = sum(pkt[:19]) & 0xFF
        return bytes(pkt)

    def _3632_read(self, cmd: int, sub: int = 0, expected_len: int = 1, retries: int = 4) -> bytes:
        """Send a 3632 read command and require EVERY packet 0..total-1 + exact length."""
        req = self._build_3632_pkt(cmd, 1, 0, sub, b"")
        last_err: Exception | None = None
        for attempt in range(retries):
            try:
                self._flush_rx_queue()
                self._write_20(req)
                chunks: dict[int, bytes] = {}
                total_pkts: int | None = None
                deadline = time.monotonic() + max(2.2, (expected_len / 14.0) * 0.12 + 1.5)

                while time.monotonic() < deadline:
                    rem = max(0.05, min(1.0, deadline - time.monotonic()))
                    raw = self._read_rx_packet(rem)
                    rcmd = raw[1] & 0x7F
                    if rcmd != (cmd & 0x7F):
                        continue
                    if raw[1] & 0x80:
                        raise AulaHidError(f"Cihaz CRC hatası bildirdi (cmd=0x{cmd:02X})")
                    total = raw[2] & 0x7F
                    if total == 0:
                        continue
                    pidx = raw[3]
                    if pidx >= total:
                        continue
                    plen = min(raw[4] & 0x0F, 14)
                    if total_pkts is None:
                        total_pkts = total
                    elif total_pkts != total:
                        raise AulaHidError(f"Paket sayısı tutarsız ({total_pkts} vs {total})")
                    if pidx not in chunks:
                        chunks[pidx] = raw[5 : 5 + plen]
                    if len(chunks) == total_pkts:
                        break

                if total_pkts is None or len(chunks) != total_pkts:
                    got = len(chunks)
                    raise TimeoutError(f"Eksik paket alındı ({got}/{total_pkts or '?'} paket).")

                # Ensure contiguous indices 0..total_pkts-1
                if any(i not in chunks for i in range(total_pkts)):
                    raise AulaHidError("Paket sırası eksik.")

                out = b"".join(chunks[i] for i in range(total_pkts))
                if expected_len and len(out) < expected_len:
                    raise AulaHidError(f"Eksik veri uzunluğu ({len(out)} < {expected_len} byte).")
                return out[:expected_len] if expected_len else out
            except Exception as exc:
                last_err = exc
                time.sleep(0.08)
        raise AulaHidError(f"3632 okuma başarısız (cmd=0x{cmd:02X}): {last_err}")

    def _3632_write(self, cmd: int, sub: int, data: bytes, wait_ack: bool = True, delay_s: float = 0.015) -> None:
        """Send a multi-packet 3632 write command with strict per-packet ACK verification."""
        if not (0 <= sub <= 0x0F):
            raise AulaHidError(f"Geçersiz kablosuz alt komut indeksi: {sub}")
        total = max(1, (len(data) + 13) // 14)
        for pidx in range(total):
            chunk = data[pidx * 14 : (pidx + 1) * 14]
            pkt = self._build_3632_pkt(cmd, total, pidx, sub, chunk)
            acked = False
            last_err: Exception | None = None

            for attempt in range(5):
                if delay_s:
                    time.sleep(delay_s)
                if wait_ack:
                    self._flush_rx_queue()
                self._write_20(pkt)
                if not wait_ack or (cmd & 0x80) or cmd == 0x06:
                    acked = True
                    break

                deadline = time.monotonic() + 1.8
                try:
                    while time.monotonic() < deadline:
                        rem = max(0.05, min(0.8, deadline - time.monotonic()))
                        raw = self._read_rx_packet(rem)
                        # Match command FIRST before checking CRC bit (Finding #5)
                        if (raw[1] & 0x7F) != (cmd & 0x7F):
                            continue
                        if (raw[2] & 0x80) or (raw[1] & 0x80):
                            raise AulaHidError(f"Paket CRC hatası (cmd=0x{cmd:02X}, pkt={pidx})")
                        if raw[3] == pidx:
                            acked = True
                            break
                    if acked:
                        break
                    last_err = TimeoutError(f"ACK alınamadı (cmd=0x{cmd:02X}, pkt={pidx})")
                except Exception as exc:
                    last_err = exc
                time.sleep(0.05)

            if not acked:
                raise AulaHidError(f"3632 yazma onaylanmadı (cmd=0x{cmd:02X}, pkt={pidx}/{total}): {last_err}")

    def _check_wireless_online(self) -> bool:
        if self._mode != "wireless":
            return True
        try:
            on_b = self._3632_read(0x07, 0, 1, retries=2)
            return bool(on_b and on_b[0] == 1)
        except Exception:
            return False

    # ------------------------------------------------------------------
    # Low-level Wired G5KB transport (Report ID 0x06, 520-byte Feature)
    # ------------------------------------------------------------------
    def _g5kb_access(self, oper: int, cmd: int, sub: int, data: bytes | bytearray, total_len: int, delay_s: float = 0.02) -> bytes:
        assert self._handle is not None
        report_id = 0x06  # Fw=24
        n_pages = max(1, (total_len + 511) // 512)
        out = bytearray()
        offset = 0
        for page in range(n_pages):
            chunk_len = min(512, total_len - offset)
            time.sleep(delay_s)
            buf = bytearray(520)
            buf[0] = report_id
            buf[1] = cmd & 0xFF
            buf[2] = sub & 0xFF
            buf[3] = 0x00
            buf[4] = n_pages & 0xFF
            buf[5] = page & 0xFF
            buf[6] = chunk_len & 0xFF
            buf[7] = (chunk_len >> 8) & 0xFF
            if oper == 1 and data:
                buf[8 : 8 + chunk_len] = data[offset : offset + chunk_len]

            ok = False
            last_err = 0
            for _ in range(3):
                c_buf = ctypes.create_string_buffer(bytes(buf), 520)
                if hid.HidD_SetFeature(self._handle, c_buf, 520):
                    ok = True
                    break
                last_err = kernel32.GetLastError()
                time.sleep(0.07)
            if not ok:
                if last_err in (ERROR_DEVICE_NOT_CONNECTED, ERROR_INVALID_HANDLE):
                    self._invalidate_handle(f"SetFeature koptu ({last_err})")
                raise AulaHidError(f"Wired SetFeature hatası (cmd=0x{cmd:02X}, err={last_err})")

            if oper == 2:
                time.sleep(delay_s)
                r_buf = ctypes.create_string_buffer(520)
                r_buf[0] = bytes([report_id])
                if not hid.HidD_GetFeature(self._handle, r_buf, 520):
                    gerr = kernel32.GetLastError()
                    if gerr in (ERROR_DEVICE_NOT_CONNECTED, ERROR_INVALID_HANDLE):
                        self._invalidate_handle(f"GetFeature koptu ({gerr})")
                    raise AulaHidError(f"Wired GetFeature hatası (cmd=0x{cmd:02X}, err={gerr})")
                out.extend(bytes(r_buf[:520])[8 : 8 + chunk_len])

            offset += chunk_len
        return bytes(out)

    # ------------------------------------------------------------------
    # High-level Hardware Operations (Unified Wired + Wireless)
    # ------------------------------------------------------------------
    def get_status(self) -> dict[str, Any]:
        with self._lock:
            try:
                self.ensure_connected()
            except AulaHidError as exc:
                return {
                    "connected": False,
                    "online": False,
                    "mode": None,
                    "error": str(exc),
                }

            online = True
            battery = None
            charging = False
            charge_full = False
            if self._mode == "wireless":
                online = self._check_wireless_online()
                if online:
                    try:
                        pwr = self._3632_read(0x4A, 0, 2, retries=2)
                        if len(pwr) >= 2:
                            battery, charging, charge_full = self._decode_power_bytes(pwr[0], pwr[1])
                    except Exception:
                        pass
            else:
                # Actively probe wired handle so unplugged/stalled state is detected
                try:
                    pwr = self._g5kb_access(2, 0x87, 0x02, b"", 2)
                    if len(pwr) >= 2:
                        battery, charging, charge_full = self._decode_power_bytes(pwr[0], pwr[1])
                except Exception:
                    try:
                        self.read_led_cfg_raw()
                    except Exception:
                        online = False

            return {
                "connected": True,
                "online": online,
                "mode": self._mode,
                "model": "AULA F87 TK",
                "vid": f"0x{self._vid:04X}",
                "pid": f"0x{self._pid:04X}",
                "fw_version": f"0x{self._fw_version:04X}",
                "battery": battery,
                "charging": charging,
                "charge_full": charge_full,
            }

    @staticmethod
    def _decode_power_bytes(level_byte: int, flags_byte: int) -> tuple[int, bool, bool]:
        """Decode OEM ReadPower (level, flags) bytes into (battery_pct, charging, charge_full)."""
        usb_power = (flags_byte & 0xF0) != 0
        low_nibble = flags_byte & 0x0F
        charging = usb_power and (low_nibble == 0)
        charge_full = usb_power and (low_nibble != 0)
        pct = 100 if charge_full else min(100, max(0, int(level_byte)))
        return pct, charging, charge_full

    def read_led_cfg_raw(self) -> bytearray:
        with self._lock:
            self.ensure_connected()
            for _ in range(4):
                if self._mode == "wireless":
                    raw = self._3632_read(0x44, 0, LED_CFG_LEN)
                else:
                    raw = self._g5kb_access(2, 0x84, 0, b"", LED_CFG_LEN)
                if len(raw) == LED_CFG_LEN and raw[0x7E] == 0x5A and raw[0x7F] == 0xA5:
                    return bytearray(raw)
                time.sleep(0.08)
            raise AulaHidError("Klavye LED yapılandırma bloğu doğrulanamadı (5A A5 bulunamadı).")

    def write_led_cfg_raw(self, cfg: bytearray) -> None:
        with self._lock:
            self.ensure_connected()
            if len(cfg) != LED_CFG_LEN:
                raise ValueError("LED cfg 128 byte olmalıdır.")
            cfg[0x7E] = 0x5A
            cfg[0x7F] = 0xA5
            if self._mode == "wireless":
                self._3632_write(0x04, 0, bytes(cfg))
            else:
                self._g5kb_access(1, 0x04, 0, cfg, LED_CFG_LEN)
            self._log("info", f"LED/Sistem yapılandırması yazıldı (hw_mode={cfg[0x0A]}, debounce={cfg[0x03]}, sleep={cfg[0x18]})")

    def read_rgb_tab_raw(self) -> bytearray:
        with self._lock:
            self.ensure_connected()
            if self._mode == "wireless":
                raw = self._3632_read(0x49, 0, WIRELESS_RGB_READ_LEN)
            else:
                raw = self._g5kb_access(2, 0x89, 0, b"", RGB_TAB_LEN)
            buf = bytearray(RGB_TAB_LEN)
            buf[: len(raw)] = raw
            return buf

    def write_rgb_tab_raw(self, tab: bytearray) -> None:
        with self._lock:
            self.ensure_connected()
            if len(tab) != RGB_TAB_LEN:
                raise ValueError("RGB tablosu 512 byte olmalıdır.")
            buf = bytearray(tab)
            buf[0x1FE] = 0x5A
            buf[0x1FF] = 0xA5
            if self._mode == "wireless":
                self._3632_write(0x09, 0, bytes(buf))
            else:
                self._g5kb_access(1, 0x09, 0, buf, RGB_TAB_LEN)
            self._log("info", "RGB renk paleti tablosu (SetLedRgbTab) yazıldı.")

    @staticmethod
    def _parse_lighting_state(cfg: bytearray, rgb_tab: bytearray | None) -> dict[str, Any]:
        active_hw = int(cfg[0x0A])
        if cfg[0x09] == 1:
            active_hw = 21  # Self-define

        modes_state: dict[str, Any] = {}
        for m in LIGHTING_MODES:
            idx = m["idx"]
            hw = m["hw"]
            if idx < 19:
                brightness = min(4, max(0, int(cfg[0x3A + idx * 2])))
                sc = int(cfg[0x3A + idx * 2 + 1])
                speed = min(4, max(0, (sc >> 4) & 0x0F))
                raw_nibble = sc & 0x0F
                if m.get("rainbow_only"):
                    colorful = True
                    color_slot = 0
                else:
                    colorful = raw_nibble == 7
                    color_slot = 0 if colorful else min(6, raw_nibble)
            else:
                brightness = 0
                speed = 0
                colorful = False
                color_slot = 0

            palette = None
            if rgb_tab is not None and 1 <= hw <= 18:
                base = hw * 21
                palette = [
                    [int(rgb_tab[base + slot * 3]), int(rgb_tab[base + slot * 3 + 1]), int(rgb_tab[base + slot * 3 + 2])]
                    for slot in range(7)
                ]
            elif rgb_tab is not None:
                palette = [list(c) for c in DEFAULT_PALETTE]

            entry: dict[str, Any] = {
                "hw": hw,
                "brightness": brightness,
                "speed": speed,
                "colorful": colorful,
                "color_slot": color_slot,
            }
            if palette is not None:
                entry["palette"] = palette
            modes_state[str(hw)] = entry

        return {
            "active_hw": active_hw,
            "game_group": max(0, min(4, int(cfg[0x0B]) - 0x20)),
            "modes": modes_state,
            "settings": {
                "debounce": max(1, min(4, int(cfg[0x03]) or 1)),
                "tap": int(cfg[0x16]),
                "sleep": int(cfg[0x18]),
            },
        }

    def read_lighting_and_settings(self) -> dict[str, Any]:
        """Read live lighting mode, per-mode speed/brightness/rainbow/color_slot/palette, debounce, tap, and sleep."""
        with self._lock:
            cfg = self.read_led_cfg_raw()
            rgb_tab = self.read_rgb_tab_raw()
            return self._parse_lighting_state(cfg, rgb_tab)

    def apply_lighting_and_settings(
        self,
        active_hw: int | None = None,
        modes_patch: dict[str, Any] | None = None,
        write_palette: bool = False,
        settings: dict[str, Any] | None = None,
        game_group: int | None = None,
    ) -> dict[str, Any]:
        """
        OEM-aligned read-modify-write for LED cfg and RGB palette table:
        1. Verify wireless online before writing.
        2. Read BOTH cfg and (if needed) rgb_tab BEFORE any writes.
        3. Patch ONLY explicitly provided fields, preserving factory nibbles (7 for rainbow-only modes)
           and rgb_tab metadata bytes [420..509].
        4. Write rgb_tab (0x09) -> settle 80ms -> write cfg (0x04) -> settle 40ms.
        """
        with self._lock:
            self.ensure_connected()
            if self._mode == "wireless" and not self._check_wireless_online():
                raise AulaHidError("Klavye uyku modunda veya yanıt vermiyor. Bir tuşa basıp tekrar deneyin.")

            cfg = self.read_led_cfg_raw()
            rgb_tab: bytearray | None = None
            if write_palette and modes_patch:
                rgb_tab = self.read_rgb_tab_raw()
                for hw_str, mdata in modes_patch.items():
                    hw = int(hw_str)
                    pal = mdata.get("palette")
                    if 1 <= hw <= 18 and isinstance(pal, list) and len(pal) > 0:
                        base = hw * 21
                        for slot in range(min(7, len(pal))):
                            rgb = pal[slot]
                            rgb_tab[base + slot * 3] = max(0, min(255, int(rgb[0])))
                            rgb_tab[base + slot * 3 + 1] = max(0, min(255, int(rgb[1])))
                            rgb_tab[base + slot * 3 + 2] = max(0, min(255, int(rgb[2])))

            cfg[0x38] = 0xFF
            cfg[0x39] = 0xFF

            if active_hw is not None:
                hw_val = int(active_hw)
                if hw_val not in HW_TO_MODE:
                    raise ValueError(f"Geçersiz ışık modu: {hw_val}")
                cfg[0x09] = 1 if hw_val == 21 else 0
                cfg[0x0A] = hw_val & 0xFF

            if game_group is not None:
                cfg[0x0B] = (0x20 + max(0, min(4, int(game_group)))) & 0xFF

            if modes_patch:
                for hw_str, mdata in modes_patch.items():
                    hw = int(hw_str)
                    m_info = HW_TO_MODE.get(hw)
                    if not m_info or m_info["idx"] >= 19 or not isinstance(mdata, dict):
                        continue
                    idx = m_info["idx"]
                    cur_bri = int(cfg[0x3A + idx * 2])
                    cur_sc = int(cfg[0x3A + idx * 2 + 1])
                    cur_speed = (cur_sc >> 4) & 0x0F
                    cur_nibble = cur_sc & 0x0F

                    brightness = min(4, max(0, int(mdata["brightness"]))) if ("brightness" in mdata and m_info["has_light"]) else cur_bri
                    speed = min(4, max(0, int(mdata["speed"]))) if ("speed" in mdata and m_info["has_speed"]) else cur_speed

                    if m_info.get("rainbow_only"):
                        # Rainbow / Windmill / Waterfall / Blossoming require firmware nibble 7
                        nibble = 7
                    elif not m_info["has_rainbow"] and not m_info["has_color"]:
                        nibble = cur_nibble
                    else:
                        if "colorful" in mdata:
                            is_colorful = bool(mdata["colorful"])
                        else:
                            is_colorful = cur_nibble == 7

                        if is_colorful:
                            nibble = 7
                        else:
                            slot = int(mdata.get("color_slot", 0 if cur_nibble == 7 else cur_nibble))
                            nibble = max(0, min(6, slot))

                    cfg[0x3A + idx * 2] = brightness
                    cfg[0x3A + idx * 2 + 1] = ((speed & 0x0F) << 4) | (nibble & 0x0F)

            if settings:
                if "debounce" in settings:
                    cfg[0x03] = max(1, min(4, int(settings["debounce"])))
                if "tap" in settings:
                    cfg[0x16] = int(settings["tap"]) & 0xFF
                if "sleep" in settings:
                    cfg[0x18] = max(0, min(255, int(settings["sleep"])))

            if rgb_tab is not None:
                self.write_rgb_tab_raw(rgb_tab)
                time.sleep(0.08)

            self.write_led_cfg_raw(cfg)
            time.sleep(0.04)

            return self._parse_lighting_state(cfg, rgb_tab)

    def read_per_key_rgb(self, group: int = 0) -> dict[str, list[int]]:
        """Read 378-byte planar R/G/B per-key custom colors (GetGame 0x42 / 0x86)."""
        with self._lock:
            self.ensure_connected()
            if self._mode == "wireless":
                raw = self._3632_read(0x42, group, RGB_PLANAR_LEN)
            else:
                raw = self._g5kb_access(2, 0x86, group, b"", RGB_PLANAR_LEN)
            if len(raw) != RGB_PLANAR_LEN:
                raise AulaHidError(f"Tuş bazlı RGB eksik okundu ({len(raw)}/{RGB_PLANAR_LEN} byte).")
            colors: dict[str, list[int]] = {}
            for mat in range(MATRIX_LEN):
                colors[str(mat)] = [int(raw[mat]), int(raw[MATRIX_LEN + mat]), int(raw[MATRIX_LEN * 2 + mat])]
            return colors

    def write_per_key_rgb(
        self,
        colors: dict[str, list[int]],
        group: int = 0,
        activate_mode: bool = True,
        merge: bool = True,
        allow_empty: bool = False,
    ) -> None:
        """Write 378-byte planar R/G/B per-key custom colors (SetGame 0x02 / 0x06)."""
        with self._lock:
            self.ensure_connected()
            if not colors and not allow_empty:
                raise ValueError("Boş tuş renk haritası gönderilemez.")
            if self._mode == "wireless" and not self._check_wireless_online():
                raise AulaHidError("Klavye uyku modunda veya yanıt vermiyor.")

            if merge and len(colors) < 88:
                existing = self.read_per_key_rgb(group)
                buf = bytearray(RGB_PLANAR_LEN)
                for mat_str, rgb in existing.items():
                    mat = int(mat_str)
                    if 0 <= mat < MATRIX_LEN:
                        buf[mat] = int(rgb[0]) & 0xFF
                        buf[MATRIX_LEN + mat] = int(rgb[1]) & 0xFF
                        buf[MATRIX_LEN * 2 + mat] = int(rgb[2]) & 0xFF
            else:
                buf = bytearray(RGB_PLANAR_LEN)

            for mat_str, rgb in colors.items():
                mat = int(mat_str)
                if 0 <= mat < MATRIX_LEN and isinstance(rgb, (list, tuple)) and len(rgb) >= 3:
                    buf[mat] = max(0, min(255, int(rgb[0])))
                    buf[MATRIX_LEN + mat] = max(0, min(255, int(rgb[1])))
                    buf[MATRIX_LEN * 2 + mat] = max(0, min(255, int(rgb[2])))

            if self._mode == "wireless":
                self._3632_write(0x02, group, bytes(buf))
            else:
                self._g5kb_access(1, 0x06, group, buf, RGB_PLANAR_LEN)
            self._log("info", f"Tuş bazlı RGB (SetGame group={group}) yazıldı.")

            if activate_mode:
                time.sleep(0.06)
                cfg = self.read_led_cfg_raw()
                cfg[0x09] = 1
                cfg[0x0A] = 21
                cfg[0x0B] = (0x20 + max(0, min(4, int(group)))) & 0xFF
                self.write_led_cfg_raw(cfg)

    def read_matrix(self, layer: int = 0) -> dict[str, str]:
        """Read 504-byte key matrix (126 * 4 bytes) for Layer 0 (Default) or Layer 1 (FN1)."""
        with self._lock:
            self.ensure_connected()
            total_bytes = MATRIX_LEN * 4
            if self._mode == "wireless":
                raw = self._3632_read(0x41, layer, total_bytes)
            else:
                raw = self._g5kb_access(2, 0x83, layer, b"", total_bytes)
            if len(raw) != total_bytes:
                raise AulaHidError(f"Tuş matrisi eksik okundu ({len(raw)}/{total_bytes} byte).")
            return {str(mat): raw[mat * 4 : (mat + 1) * 4].hex() for mat in range(MATRIX_LEN)}

    @staticmethod
    def _validate_matrix_map(mapping: dict[str, str]) -> list[tuple[int, bytes]]:
        validated: list[tuple[int, bytes]] = []
        for mat_str, hw_hex in mapping.items():
            mat = int(mat_str)
            if not (0 <= mat < MATRIX_LEN - 1):
                continue
            if not isinstance(hw_hex, str) or not HEX8_RE.match(hw_hex.strip()):
                raise ValueError(f"Geçersiz tuş kodu (mat={mat}): {hw_hex!r}")
            validated.append((mat, bytes.fromhex(hw_hex.strip())))
        return validated

    def write_matrix(self, layer: int, mapping: dict[str, str]) -> None:
        """Write 504-byte key matrix for Layer 0 (Default) or Layer 1 (FN1)."""
        with self._lock:
            self.ensure_connected()
            if layer not in (0, 1):
                raise ValueError("Katman 0 veya 1 olmalıdır.")
            entries = self._validate_matrix_map(mapping)
            if self._mode == "wireless" and not self._check_wireless_online():
                raise AulaHidError("Klavye uyku modunda veya yanıt vermiyor.")

            total_bytes = MATRIX_LEN * 4
            if self._mode == "wireless":
                raw = self._3632_read(0x41, layer, total_bytes)
            else:
                raw = self._g5kb_access(2, 0x83, layer, b"", total_bytes)
            if len(raw) != total_bytes:
                raise AulaHidError("Mevcut tuş matrisi doğrulanamadığı için yazma iptal edildi.")
            buf = bytearray(raw)

            for mat, code_bytes in entries:
                buf[mat * 4 : (mat + 1) * 4] = code_bytes

            # CRC marker at last 4 bytes (FillMatrix 0x49b241: 00 00 5A A5)
            buf[total_bytes - 4 : total_bytes] = b"\x00\x00\x5a\xa5"

            if self._mode == "wireless":
                self._3632_write(0x01, layer, bytes(buf))
            else:
                self._g5kb_access(1, 0x03, layer, buf, total_bytes)
            self._log("info", f"Tuş matrisi yazıldı (layer={layer}).")

    def write_matrix_and_macros(self, layer: int, mapping: dict[str, str], macros: list[dict[str, Any]] | None = None) -> None:
        """Atomically upload macros (if requested) and write key matrix under one lock."""
        with self._lock:
            self._validate_matrix_map(mapping)
            if macros:
                self.write_macros(macros)
                time.sleep(0.06)
            self.write_matrix(layer, mapping)

    @staticmethod
    def compile_macros(macros: list[dict[str, Any]]) -> bytes:
        """Compile macro list into exact OemDrv StMacro_To_HdMacro binary blob."""
        if not macros:
            return b""
        encoded_records: list[bytes] = []
        for m in macros:
            name = (m.get("name") or "Macro")[:28]
            name_bytes = name.encode("utf-16le")
            rec = bytearray()
            rec.append(len(name_bytes) & 0xFF)
            rec.extend(name_bytes)
            for act in m.get("actions", []):
                atype = act.get("type", "key")  # "key" | "mouse"
                down = bool(act.get("down", True))
                delay = max(0, min(0xFFFFF, int(act.get("delay", 10))))
                code = int(act.get("code", 0)) & 0xFF

                if atype == "mouse":
                    hw_type = 2
                elif 0xE0 <= code <= 0xE7:
                    hw_type = 1
                else:
                    hw_type = 0

                b0 = ((hw_type & 0x07) << 4) | ((delay >> 16) & 0x0F)
                if down and hw_type in (0, 1, 2):
                    b0 |= 0x80
                b1 = (delay >> 8) & 0xFF
                b2 = delay & 0xFF
                rec.extend((b0, b1, b2, code))
            encoded_records.append(bytes(rec))

        table_len = len(encoded_records) * 4
        header = bytearray()
        body = bytearray()
        cursor = table_len
        for rec in encoded_records:
            header.extend(struct.pack("<HH", cursor, len(rec)))
            body.extend(rec)
            cursor += len(rec)
        return bytes(header + body)

    def write_macros(self, macros: list[dict[str, Any]]) -> int:
        """Upload compiled macro table to keyboard flash (0x03 in 512-byte chunks / 0x05 wired)."""
        with self._lock:
            self.ensure_connected()
            blob = self.compile_macros(macros)
            if not blob:
                return 0
            limit = WIRELESS_MAX_MACRO_BYTES if self._mode == "wireless" else WIRED_MAX_MACRO_BYTES
            if len(blob) > limit:
                raise AulaHidError(f"Makro verisi cihaz belleğini ({limit} byte) aşıyor.")
            if self._mode == "wireless" and not self._check_wireless_online():
                raise AulaHidError("Klavye uyku modunda veya yanıt vermiyor.")

            if self._mode == "wireless":
                n_chunks = (len(blob) + 511) // 512
                for cidx in range(n_chunks):
                    chunk = blob[cidx * 512 : (cidx + 1) * 512]
                    self._3632_write(0x03, cidx, chunk, wait_ack=True, delay_s=0.015)
                    time.sleep(0.1)
            else:
                self._g5kb_access(1, 0x05, 0, blob, len(blob))
            self._log("info", f"{len(macros)} makro cihaza yazıldı ({len(blob)} byte).")
            return len(blob)

    def full_sync(self) -> dict[str, Any]:
        """Atomically read full keyboard state under one lock."""
        with self._lock:
            st = self.get_status()
            if not st["connected"] or not st["online"]:
                raise AulaHidError("Cihaz bağlı değil veya uyku modunda.")
            lighting = self.read_lighting_and_settings()
            group = lighting.get("game_group", 0)
            per_key = self.read_per_key_rgb(group)
            mat0 = self.read_matrix(0)
            mat1 = self.read_matrix(1)
            return {
                "status": st,
                "lighting": lighting,
                "per_key": per_key,
                "matrix_l0": mat0,
                "matrix_l1": mat1,
            }

    def apply_profile(self, profile: dict[str, Any]) -> dict[str, Any]:
        """Atomically validate and apply a complete profile (macros -> matrices -> per-key -> lighting/settings)."""
        with self._lock:
            self.ensure_connected()
            if self._mode == "wireless" and not self._check_wireless_online():
                raise AulaHidError("Klavye uyku modunda veya yanıt vermiyor.")

            # Validate before touching hardware
            mat0 = profile.get("matrix_l0")
            mat1 = profile.get("matrix_l1")
            if mat0:
                self._validate_matrix_map(mat0)
            if mat1:
                self._validate_matrix_map(mat1)

            macros = profile.get("macros")
            if macros:
                self.write_macros(macros)
                time.sleep(0.06)

            if mat0:
                self.write_matrix(0, mat0)
                time.sleep(0.05)
            if mat1:
                self.write_matrix(1, mat1)
                time.sleep(0.05)

            lighting = profile.get("lighting") or {}
            group = int(lighting.get("game_group", 0))
            per_key = profile.get("per_key")
            if per_key:
                # Write per-key colors FIRST without prematurely toggling mode
                self.write_per_key_rgb(per_key, group=group, activate_mode=False, merge=False, allow_empty=True)
                time.sleep(0.06)

            if lighting or profile.get("settings"):
                modes_patch = lighting.get("modes")
                has_palette = isinstance(modes_patch, dict) and any(
                    isinstance(m, dict) and bool(m.get("palette"))
                    for m in modes_patch.values()
                )
                self.apply_lighting_and_settings(
                    active_hw=lighting.get("active_hw"),
                    modes_patch=modes_patch,
                    write_palette=has_palette,
                    settings=profile.get("settings") or lighting.get("settings"),
                    game_group=group if ("game_group" in lighting or per_key) else None,
                )

            return self.full_sync()

    def factory_reset(self) -> None:
        """Send hardware factory reset command."""
        with self._lock:
            self.ensure_connected()
            if self._mode == "wireless":
                pkt = self._build_3632_pkt(0x06, 1, 0, 0, b"")
                self._write_20(pkt)
            else:
                self._g5kb_access(1, 0x11, 0, b"\x00", 1)
            self._log("warn", "Fabrika ayarlarına sıfırlama komutu gönderildi.")
            time.sleep(0.7)
