"""
AULA F87 TK hardware layout, keycode tables, lighting modes, and protocol constants.
Derived directly from OemDrv.exe and Dev/kb/1/KB.ini.
"""

# USB VID/PID constants from KB.ini
VID_WIRED = 0x258A
PID_WIRED = 0x010C
VID_WIRELESS = 0x3554
PID_WIRELESS = 0xFA09

MATRIX_LEN = 126  # 0x7E slots per layer (4 bytes each = 504 bytes)
RGB_PLANAR_LEN = MATRIX_LEN * 3  # 378 bytes (R[126], G[126], B[126])
LED_CFG_LEN = 128
RGB_TAB_LEN = 512  # 420 bytes (20 * 21) padded to 512 with 5A A5 at 510..511

# Lighting effects from KB.ini (LedOpt1..LedOpt20)
# idx = 0..18 maps to Cfg[0x3A + idx*2] (brightness) and Cfg[0x3A + idx*2 + 1] ((speed<<4) | color_nibble)
# hw = value written to Cfg[0x0A] and offset hw*21 in rgbTab
# rainbow_only=True means firmware expects color_nibble=7 even though UI hides the rainbow toggle
LIGHTING_MODES = [
    {"idx": 0,  "hw": 1,  "id": "fixed_on",         "tr": "Sabit Işık",        "en": "Static",           "has_speed": False, "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 1,  "hw": 2,  "id": "respire",          "tr": "Nefes Alma",        "en": "Breathing",        "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 2,  "hw": 3,  "id": "rainbow",          "tr": "Gökkuşağı",         "en": "Rainbow",          "has_speed": True,  "has_light": True,  "has_rainbow": False, "has_color": False, "rainbow_only": True},
    {"idx": 3,  "hw": 4,  "id": "flash_away",       "tr": "Anında Sönme",      "en": "Flash Away",       "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 4,  "hw": 5,  "id": "raindrops",        "tr": "Yağmur Damlaları",  "en": "Raindrops",        "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 5,  "hw": 6,  "id": "rainbow_wheel",    "tr": "Gökkuşağı Çarkı",   "en": "Rainbow Wheel",    "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 6,  "hw": 7,  "id": "ripples",          "tr": "Işık Dalgası",      "en": "Ripples Shining",  "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 7,  "hw": 8,  "id": "stars_twinkle",    "tr": "Yıldız Parıltısı",  "en": "Stars Twinkle",    "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 8,  "hw": 9,  "id": "shadow",           "tr": "Gölge Kaybolma",    "en": "Shadow Disappear", "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 9,  "hw": 10, "id": "retro_snake",      "tr": "Retro Yılan",       "en": "Retro Snake",      "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 10, "hw": 11, "id": "neon_stream",      "tr": "Neon Akışı",        "en": "Neon Stream",      "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 11, "hw": 12, "id": "reaction",         "tr": "Tuş Tepkisi",       "en": "Reaction",         "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 12, "hw": 13, "id": "sine_wave",        "tr": "Sinüs Dalgası",     "en": "Sine Wave",        "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 13, "hw": 14, "id": "retinue_scan",     "tr": "Tarama Işığı",      "en": "Retinue Scan",     "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 14, "hw": 15, "id": "windmill",         "tr": "Yel Değirmeni",     "en": "Rotating Windmill","has_speed": True,  "has_light": True,  "has_rainbow": False, "has_color": False, "rainbow_only": True},
    {"idx": 15, "hw": 16, "id": "waterfall",        "tr": "Renkli Şelale",     "en": "Colorful Waterfall","has_speed": True, "has_light": True,  "has_rainbow": False, "has_color": False, "rainbow_only": True},
    {"idx": 16, "hw": 17, "id": "blossoming",       "tr": "Çiçek Açma",        "en": "Blossoming",       "has_speed": True,  "has_light": True,  "has_rainbow": False, "has_color": False, "rainbow_only": True},
    {"idx": 17, "hw": 18, "id": "rotating_storm",   "tr": "Dönen Fırtına",     "en": "Rotating Storm",   "has_speed": True,  "has_light": True,  "has_rainbow": True,  "has_color": True,  "rainbow_only": False},
    {"idx": 18, "hw": 21, "id": "self_define",      "tr": "Tuş Bazlı Özel",    "en": "Per-Key Custom",   "has_speed": False, "has_light": True,  "has_rainbow": False, "has_color": False, "rainbow_only": False},
    {"idx": 19, "hw": 0,  "id": "off",              "tr": "Kapalı",            "en": "Off",              "has_speed": False, "has_light": False, "has_rainbow": False, "has_color": False, "rainbow_only": False},
]

HW_TO_MODE = {m["hw"]: m for m in LIGHTING_MODES}

# Sleep timeout options (value stored in Cfg[0x18] = seconds / 30)
SLEEP_OPTIONS = [
    {"value": 0,  "seconds": 0,    "tr": "Kapalı (Hiçbir Zaman)", "en": "Off (Never)"},
    {"value": 1,  "seconds": 30,   "tr": "30 Saniye",             "en": "30 Seconds"},
    {"value": 2,  "seconds": 60,   "tr": "1 Dakika",              "en": "1 Minute"},
    {"value": 3,  "seconds": 90,   "tr": "1.5 Dakika",            "en": "1.5 Minutes"},
    {"value": 4,  "seconds": 120,  "tr": "2 Dakika",              "en": "2 Minutes"},
    {"value": 6,  "seconds": 180,  "tr": "3 Dakika",              "en": "3 Minutes"},
    {"value": 8,  "seconds": 240,  "tr": "4 Dakika",              "en": "4 Minutes"},
    {"value": 10, "seconds": 300,  "tr": "5 Dakika",              "en": "5 Minutes"},
    {"value": 20, "seconds": 600,  "tr": "10 Dakika",             "en": "10 Minutes"},
    {"value": 30, "seconds": 900,  "tr": "15 Dakika",             "en": "15 Minutes"},
    {"value": 40, "seconds": 1200, "tr": "20 Dakika",             "en": "20 Minutes"},
]

# Debounce stages from ShowDebounce=0x04000101 (values 1..4)
DEBOUNCE_OPTIONS = [
    {"value": 1, "tr": "Aşama 1 (En Hızlı / Oyun)", "en": "Stage 1 (Fastest / Gaming)"},
    {"value": 2, "tr": "Aşama 2 (Dengeli)",         "en": "Stage 2 (Balanced)"},
    {"value": 3, "tr": "Aşama 3 (Kararlı)",         "en": "Stage 3 (Stable)"},
    {"value": 4, "tr": "Aşama 4 (Maks. Filtre)",    "en": "Stage 4 (Max Filter)"},
]

# Verified factory 7-color palette per effect (observed directly from live AULA F87 TK GetLedRgbTab)
DEFAULT_PALETTE = [
    [255, 0, 0],
    [0, 255, 0],
    [0, 0, 255],
    [255, 255, 0],
    [255, 0, 255],
    [0, 255, 255],
    [255, 255, 255],
]

# Exact 88-key AULA F87 TK (ISO Turkish Q / TKL) physical key layout
# Grid coordinates (x, y, w, h) in standard 1u keycap units, plus exact hardware matrix index from KB.ini.
# Note: K44 (Enter) is ISO L-shaped enter; we mark isoEnter=True for visual rendering.
KEYS = [
    # Row 0: Function row (y=0)
    {"id": "K1",  "mat": 0,   "x": 0,     "y": 0,    "w": 1,    "h": 1, "tr": "ESC",   "en": "ESC",   "hid": 0x29, "default_hw": "00000029", "fn1_hw": "07000004"},
    {"id": "K2",  "mat": 12,  "x": 2,     "y": 0,    "w": 1,    "h": 1, "tr": "F1",    "en": "F1",    "hid": 0x3A, "default_hw": "0000003a", "fn1_hw": "02000070"},
    {"id": "K3",  "mat": 18,  "x": 3,     "y": 0,    "w": 1,    "h": 1, "tr": "F2",    "en": "F2",    "hid": 0x3B, "default_hw": "0000003b", "fn1_hw": "0200006f"},
    {"id": "K4",  "mat": 24,  "x": 4,     "y": 0,    "w": 1,    "h": 1, "tr": "F3",    "en": "F3",    "hid": 0x3C, "default_hw": "0000003c", "fn1_hw": "0004002b"},
    {"id": "K5",  "mat": 30,  "x": 5,     "y": 0,    "w": 1,    "h": 1, "tr": "F4",    "en": "F4",    "hid": 0x3D, "default_hw": "0000003d", "fn1_hw": "00040029"},
    {"id": "K6",  "mat": 36,  "x": 6.5,   "y": 0,    "w": 1,    "h": 1, "tr": "F5",    "en": "F5",    "hid": 0x3E, "default_hw": "0000003e", "fn1_hw": "08030200"},
    {"id": "K7",  "mat": 42,  "x": 7.5,   "y": 0,    "w": 1,    "h": 1, "tr": "F6",    "en": "F6",    "hid": 0x3F, "default_hw": "0000003f", "fn1_hw": "08030100"},
    {"id": "K8",  "mat": 48,  "x": 8.5,   "y": 0,    "w": 1,    "h": 1, "tr": "F7",    "en": "F7",    "hid": 0x40, "default_hw": "00000040", "fn1_hw": "020000b6"},
    {"id": "K9",  "mat": 54,  "x": 9.5,   "y": 0,    "w": 1,    "h": 1, "tr": "F8",    "en": "F8",    "hid": 0x41, "default_hw": "00000041", "fn1_hw": "020000cd"},
    {"id": "K10", "mat": 60,  "x": 11,    "y": 0,    "w": 1,    "h": 1, "tr": "F9",    "en": "F9",    "hid": 0x42, "default_hw": "00000042", "fn1_hw": "020000b5"},
    {"id": "K11", "mat": 66,  "x": 12,    "y": 0,    "w": 1,    "h": 1, "tr": "F10",   "en": "F10",   "hid": 0x43, "default_hw": "00000043", "fn1_hw": "020000e2"},
    {"id": "K12", "mat": 72,  "x": 13,    "y": 0,    "w": 1,    "h": 1, "tr": "F11",   "en": "F11",   "hid": 0x44, "default_hw": "00000044", "fn1_hw": "020000ea"},
    {"id": "K13", "mat": 78,  "x": 14,    "y": 0,    "w": 1,    "h": 1, "tr": "F12",   "en": "F12",   "hid": 0x45, "default_hw": "00000045", "fn1_hw": "020000e9"},
    {"id": "K28", "mat": 84,  "x": 15.25, "y": 0,    "w": 1,    "h": 1, "tr": "PrtSc", "en": "PrtSc", "hid": 0x46, "default_hw": "00000046", "fn1_hw": "00000000"},
    {"id": "K29", "mat": 90,  "x": 16.25, "y": 0,    "w": 1,    "h": 1, "tr": "ScrLk", "en": "ScrLk", "hid": 0x47, "default_hw": "00000047", "fn1_hw": "00000000"},
    {"id": "K30", "mat": 96,  "x": 17.25, "y": 0,    "w": 1,    "h": 1, "tr": "Pause", "en": "Pause", "hid": 0x48, "default_hw": "00000048", "fn1_hw": "00000000"},

    # Row 1: Number row (y=1.25)
    {"id": "K14", "mat": 1,   "x": 0,     "y": 1.25, "w": 1,    "h": 1, "tr": '"',     "en": "`",     "hid": 0x35, "default_hw": "00000035", "fn1_hw": "07000008"},
    {"id": "K15", "mat": 7,   "x": 1,     "y": 1.25, "w": 1,    "h": 1, "tr": "1",     "en": "1",     "hid": 0x1E, "default_hw": "0000001e", "fn1_hw": "07000005"},
    {"id": "K16", "mat": 13,  "x": 2,     "y": 1.25, "w": 1,    "h": 1, "tr": "2",     "en": "2",     "hid": 0x1F, "default_hw": "0000001f", "fn1_hw": "07000006"},
    {"id": "K17", "mat": 19,  "x": 3,     "y": 1.25, "w": 1,    "h": 1, "tr": "3",     "en": "3",     "hid": 0x20, "default_hw": "00000020", "fn1_hw": "07000007"},
    {"id": "K18", "mat": 25,  "x": 4,     "y": 1.25, "w": 1,    "h": 1, "tr": "4",     "en": "4",     "hid": 0x21, "default_hw": "00000021", "fn1_hw": "00000000"},
    {"id": "K19", "mat": 31,  "x": 5,     "y": 1.25, "w": 1,    "h": 1, "tr": "5",     "en": "5",     "hid": 0x22, "default_hw": "00000022", "fn1_hw": "00000000"},
    {"id": "K20", "mat": 37,  "x": 6,     "y": 1.25, "w": 1,    "h": 1, "tr": "6",     "en": "6",     "hid": 0x23, "default_hw": "00000023", "fn1_hw": "00000000"},
    {"id": "K21", "mat": 43,  "x": 7,     "y": 1.25, "w": 1,    "h": 1, "tr": "7",     "en": "7",     "hid": 0x24, "default_hw": "00000024", "fn1_hw": "00000000"},
    {"id": "K22", "mat": 49,  "x": 8,     "y": 1.25, "w": 1,    "h": 1, "tr": "8",     "en": "8",     "hid": 0x25, "default_hw": "00000025", "fn1_hw": "00000000"},
    {"id": "K23", "mat": 55,  "x": 9,     "y": 1.25, "w": 1,    "h": 1, "tr": "9",     "en": "9",     "hid": 0x26, "default_hw": "00000026", "fn1_hw": "00000000"},
    {"id": "K24", "mat": 61,  "x": 10,    "y": 1.25, "w": 1,    "h": 1, "tr": "0",     "en": "0",     "hid": 0x27, "default_hw": "00000027", "fn1_hw": "00000000"},
    {"id": "K25", "mat": 67,  "x": 11,    "y": 1.25, "w": 1,    "h": 1, "tr": "*",     "en": "-",     "hid": 0x2D, "default_hw": "0000002d", "fn1_hw": "00000000"},
    {"id": "K26", "mat": 73,  "x": 12,    "y": 1.25, "w": 1,    "h": 1, "tr": "-",     "en": "=",     "hid": 0x2E, "default_hw": "0000002e", "fn1_hw": "00000000"},
    {"id": "K27", "mat": 79,  "x": 13,    "y": 1.25, "w": 2,    "h": 1, "tr": "⌫",     "en": "Bksp",  "hid": 0x2A, "default_hw": "0000002a", "fn1_hw": "00000000"},
    {"id": "K46", "mat": 85,  "x": 15.25, "y": 1.25, "w": 1,    "h": 1, "tr": "Ins",   "en": "Ins",   "hid": 0x49, "default_hw": "00000049", "fn1_hw": "08000000"},
    {"id": "K47", "mat": 91,  "x": 16.25, "y": 1.25, "w": 1,    "h": 1, "tr": "Home",  "en": "Home",  "hid": 0x4A, "default_hw": "0000004a", "fn1_hw": "00000000"},
    {"id": "K48", "mat": 97,  "x": 17.25, "y": 1.25, "w": 1,    "h": 1, "tr": "PgUp",  "en": "PgUp",  "hid": 0x4B, "default_hw": "0000004b", "fn1_hw": "00000000"},

    # Row 2: QWERTY row (y=2.25)
    {"id": "K31", "mat": 2,   "x": 0,     "y": 2.25, "w": 1.5,  "h": 1, "tr": "Tab",   "en": "Tab",   "hid": 0x2B, "default_hw": "0000002b", "fn1_hw": "00000000"},
    {"id": "K32", "mat": 8,   "x": 1.5,   "y": 2.25, "w": 1,    "h": 1, "tr": "Q",     "en": "Q",     "hid": 0x14, "default_hw": "00000014", "fn1_hw": "07000019"},
    {"id": "K33", "mat": 14,  "x": 2.5,   "y": 2.25, "w": 1,    "h": 1, "tr": "W",     "en": "W",     "hid": 0x1A, "default_hw": "0000001a", "fn1_hw": "07000018"},
    {"id": "K34", "mat": 20,  "x": 3.5,   "y": 2.25, "w": 1,    "h": 1, "tr": "E",     "en": "E",     "hid": 0x08, "default_hw": "00000008", "fn1_hw": "0700001a"},
    {"id": "K35", "mat": 26,  "x": 4.5,   "y": 2.25, "w": 1,    "h": 1, "tr": "R",     "en": "R",     "hid": 0x15, "default_hw": "00000015", "fn1_hw": "0700001b"},
    {"id": "K36", "mat": 32,  "x": 5.5,   "y": 2.25, "w": 1,    "h": 1, "tr": "T",     "en": "T",     "hid": 0x17, "default_hw": "00000017", "fn1_hw": "00000000"},
    {"id": "K37", "mat": 38,  "x": 6.5,   "y": 2.25, "w": 1,    "h": 1, "tr": "Y",     "en": "Y",     "hid": 0x1C, "default_hw": "0000001c", "fn1_hw": "00000000"},
    {"id": "K38", "mat": 44,  "x": 7.5,   "y": 2.25, "w": 1,    "h": 1, "tr": "U",     "en": "U",     "hid": 0x18, "default_hw": "00000018", "fn1_hw": "00000000"},
    {"id": "K39", "mat": 50,  "x": 8.5,   "y": 2.25, "w": 1,    "h": 1, "tr": "I",     "en": "I",     "hid": 0x0C, "default_hw": "0000000c", "fn1_hw": "00000000"},
    {"id": "K40", "mat": 56,  "x": 9.5,   "y": 2.25, "w": 1,    "h": 1, "tr": "O",     "en": "O",     "hid": 0x12, "default_hw": "00000012", "fn1_hw": "00000000"},
    {"id": "K41", "mat": 62,  "x": 10.5,  "y": 2.25, "w": 1,    "h": 1, "tr": "P",     "en": "P",     "hid": 0x13, "default_hw": "00000013", "fn1_hw": "00000000"},
    {"id": "K42", "mat": 68,  "x": 11.5,  "y": 2.25, "w": 1,    "h": 1, "tr": "Ğ",     "en": "[",     "hid": 0x2F, "default_hw": "0000002f", "fn1_hw": "00000000"},
    {"id": "K43", "mat": 74,  "x": 12.5,  "y": 2.25, "w": 1,    "h": 1, "tr": "Ü",     "en": "]",     "hid": 0x30, "default_hw": "00000030", "fn1_hw": "00000000"},
    {"id": "K44", "mat": 81,  "x": 13.5,  "y": 2.25, "w": 1.5,  "h": 2, "tr": "Enter", "en": "Enter", "hid": 0x28, "default_hw": "00000028", "fn1_hw": "00000000", "iso_enter": True},
    {"id": "K45", "mat": 86,  "x": 15.25, "y": 2.25, "w": 1,    "h": 1, "tr": "Del",   "en": "Del",   "hid": 0x4C, "default_hw": "0000004c", "fn1_hw": "08020000"},
    {"id": "K62", "mat": 92,  "x": 16.25, "y": 2.25, "w": 1,    "h": 1, "tr": "End",   "en": "End",   "hid": 0x4D, "default_hw": "0000004d", "fn1_hw": "00000000"},
    {"id": "K63", "mat": 98,  "x": 17.25, "y": 2.25, "w": 1,    "h": 1, "tr": "PgDn",  "en": "PgDn",  "hid": 0x4E, "default_hw": "0000004e", "fn1_hw": "00000000"},

    # Row 3: ASDF row (y=3.25)
    {"id": "K49", "mat": 3,   "x": 0,     "y": 3.25, "w": 1.75, "h": 1, "tr": "Caps",  "en": "Caps",  "hid": 0x39, "default_hw": "00000039", "fn1_hw": "00000000"},
    {"id": "K50", "mat": 9,   "x": 1.75,  "y": 3.25, "w": 1,    "h": 1, "tr": "A",     "en": "A",     "hid": 0x04, "default_hw": "00000004", "fn1_hw": "00000000"},
    {"id": "K51", "mat": 15,  "x": 2.75,  "y": 3.25, "w": 1,    "h": 1, "tr": "S",     "en": "S",     "hid": 0x16, "default_hw": "00000016", "fn1_hw": "00000000"},
    {"id": "K52", "mat": 21,  "x": 3.75,  "y": 3.25, "w": 1,    "h": 1, "tr": "D",     "en": "D",     "hid": 0x07, "default_hw": "00000007", "fn1_hw": "00000000"},
    {"id": "K53", "mat": 27,  "x": 4.75,  "y": 3.25, "w": 1,    "h": 1, "tr": "F",     "en": "F",     "hid": 0x09, "default_hw": "00000009", "fn1_hw": "00000000"},
    {"id": "K54", "mat": 33,  "x": 5.75,  "y": 3.25, "w": 1,    "h": 1, "tr": "G",     "en": "G",     "hid": 0x0A, "default_hw": "0000000a", "fn1_hw": "0700000a"},
    {"id": "K55", "mat": 39,  "x": 6.75,  "y": 3.25, "w": 1,    "h": 1, "tr": "H",     "en": "H",     "hid": 0x0B, "default_hw": "0000000b", "fn1_hw": "00000000"},
    {"id": "K56", "mat": 45,  "x": 7.75,  "y": 3.25, "w": 1,    "h": 1, "tr": "J",     "en": "J",     "hid": 0x0D, "default_hw": "0000000d", "fn1_hw": "00000000"},
    {"id": "K57", "mat": 51,  "x": 8.75,  "y": 3.25, "w": 1,    "h": 1, "tr": "K",     "en": "K",     "hid": 0x0E, "default_hw": "0000000e", "fn1_hw": "00000000"},
    {"id": "K58", "mat": 57,  "x": 9.75,  "y": 3.25, "w": 1,    "h": 1, "tr": "L",     "en": "L",     "hid": 0x0F, "default_hw": "0000000f", "fn1_hw": "00000000"},
    {"id": "K59", "mat": 63,  "x": 10.75, "y": 3.25, "w": 1,    "h": 1, "tr": "Ş",     "en": ";",     "hid": 0x33, "default_hw": "00000033", "fn1_hw": "00000000"},
    {"id": "K60", "mat": 69,  "x": 11.75, "y": 3.25, "w": 1,    "h": 1, "tr": "İ",     "en": "'",     "hid": 0x34, "default_hw": "00000034", "fn1_hw": "00000000"},
    {"id": "K61", "mat": 75,  "x": 12.75, "y": 3.25, "w": 1,    "h": 1, "tr": ",",     "en": "\\",    "hid": 0x31, "default_hw": "00000031", "fn1_hw": "00000000"},

    # Row 4: ZXCV row (y=4.25) — ISO Left Shift + >< (K88)
    {"id": "K64", "mat": 4,   "x": 0,     "y": 4.25, "w": 1.25, "h": 1, "tr": "Shift", "en": "Shift", "hid": 0xE1, "default_hw": "00020000", "fn1_hw": "08000002"},
    {"id": "K88", "mat": 76,  "x": 1.25,  "y": 4.25, "w": 1,    "h": 1, "tr": "< >",   "en": "< >",   "hid": 0x64, "default_hw": "00000064", "fn1_hw": "00000000"},
    {"id": "K65", "mat": 10,  "x": 2.25,  "y": 4.25, "w": 1,    "h": 1, "tr": "Z",     "en": "Z",     "hid": 0x1D, "default_hw": "0000001d", "fn1_hw": "08020002"},
    {"id": "K66", "mat": 16,  "x": 3.25,  "y": 4.25, "w": 1,    "h": 1, "tr": "X",     "en": "X",     "hid": 0x1B, "default_hw": "0000001b", "fn1_hw": "00000000"},
    {"id": "K67", "mat": 22,  "x": 4.25,  "y": 4.25, "w": 1,    "h": 1, "tr": "C",     "en": "C",     "hid": 0x06, "default_hw": "00000006", "fn1_hw": "00000000"},
    {"id": "K68", "mat": 28,  "x": 5.25,  "y": 4.25, "w": 1,    "h": 1, "tr": "V",     "en": "V",     "hid": 0x19, "default_hw": "00000019", "fn1_hw": "00000000"},
    {"id": "K69", "mat": 34,  "x": 6.25,  "y": 4.25, "w": 1,    "h": 1, "tr": "B",     "en": "B",     "hid": 0x05, "default_hw": "00000005", "fn1_hw": "0700000c"},
    {"id": "K70", "mat": 40,  "x": 7.25,  "y": 4.25, "w": 1,    "h": 1, "tr": "N",     "en": "N",     "hid": 0x11, "default_hw": "00000011", "fn1_hw": "00000000"},
    {"id": "K71", "mat": 46,  "x": 8.25,  "y": 4.25, "w": 1,    "h": 1, "tr": "M",     "en": "M",     "hid": 0x10, "default_hw": "00000010", "fn1_hw": "00000000"},
    {"id": "K72", "mat": 52,  "x": 9.25,  "y": 4.25, "w": 1,    "h": 1, "tr": "Ö",     "en": ",",     "hid": 0x36, "default_hw": "00000036", "fn1_hw": "00000000"},
    {"id": "K73", "mat": 58,  "x": 10.25, "y": 4.25, "w": 1,    "h": 1, "tr": "Ç",     "en": ".",     "hid": 0x37, "default_hw": "00000037", "fn1_hw": "00000000"},
    {"id": "K74", "mat": 64,  "x": 11.25, "y": 4.25, "w": 1,    "h": 1, "tr": ".",     "en": "/",     "hid": 0x38, "default_hw": "00000038", "fn1_hw": "08020001"},
    {"id": "K75", "mat": 82,  "x": 12.25, "y": 4.25, "w": 2.75, "h": 1, "tr": "Shift", "en": "Shift", "hid": 0xE5, "default_hw": "00200000", "fn1_hw": "08000001"},
    {"id": "K76", "mat": 94,  "x": 16.25, "y": 4.25, "w": 1,    "h": 1, "tr": "▲",     "en": "▲",     "hid": 0x52, "default_hw": "00000052", "fn1_hw": "08030100"},

    # Row 5: Bottom row (y=5.25)
    {"id": "K78", "mat": 5,   "x": 0,     "y": 5.25, "w": 1.25, "h": 1, "tr": "Ctrl",  "en": "Ctrl",  "hid": 0xE0, "default_hw": "00010000", "fn1_hw": "08040002"},
    {"id": "K79", "mat": 11,  "x": 1.25,  "y": 5.25, "w": 1.25, "h": 1, "tr": "Win",   "en": "Win",   "hid": 0xE3, "default_hw": "00080000", "fn1_hw": "07000001"},
    {"id": "K80", "mat": 17,  "x": 2.5,   "y": 5.25, "w": 1.25, "h": 1, "tr": "Alt",   "en": "Alt",   "hid": 0xE2, "default_hw": "00040000", "fn1_hw": "00000000"},
    {"id": "K81", "mat": 35,  "x": 3.75,  "y": 5.25, "w": 6.25, "h": 1, "tr": "Space", "en": "Space", "hid": 0x2C, "default_hw": "0000002c", "fn1_hw": "00000000"},
    {"id": "K82", "mat": 53,  "x": 10,    "y": 5.25, "w": 1.25, "h": 1, "tr": "AltGr", "en": "RAlt",  "hid": 0xE6, "default_hw": "00400000", "fn1_hw": "00000000"},
    {"id": "K83", "mat": 59,  "x": 11.25, "y": 5.25, "w": 1.25, "h": 1, "tr": "FN",    "en": "FN",    "hid": 0x00, "default_hw": "0d000000", "fn1_hw": "08030001"},
    {"id": "K84", "mat": 65,  "x": 12.5,  "y": 5.25, "w": 1.25, "h": 1, "tr": "Menu",  "en": "Menu",  "hid": 0x65, "default_hw": "00000065", "fn1_hw": "00000000"},
    {"id": "K77", "mat": 83,  "x": 13.75, "y": 5.25, "w": 1.25, "h": 1, "tr": "Ctrl",  "en": "RCtrl", "hid": 0xE4, "default_hw": "00100000", "fn1_hw": "08040001"},
    {"id": "K85", "mat": 89,  "x": 15.25, "y": 5.25, "w": 1,    "h": 1, "tr": "◀",     "en": "◀",     "hid": 0x50, "default_hw": "00000050", "fn1_hw": "08040200"},
    {"id": "K86", "mat": 95,  "x": 16.25, "y": 5.25, "w": 1,    "h": 1, "tr": "▼",     "en": "▼",     "hid": 0x51, "default_hw": "00000051", "fn1_hw": "08030200"},
    {"id": "K87", "mat": 101, "x": 17.25, "y": 5.25, "w": 1,    "h": 1, "tr": "▶",     "en": "▶",     "hid": 0x4F, "default_hw": "0000004f", "fn1_hw": "08040100"},
]

MAT_TO_KEY = {k["mat"]: k for k in KEYS}

# HID Usage (Keyboard Page 0x07) -> Human readable name
HID_KEY_NAMES = {
    0x04: "A", 0x05: "B", 0x06: "C", 0x07: "D", 0x08: "E", 0x09: "F", 0x0A: "G",
    0x0B: "H", 0x0C: "I", 0x0D: "J", 0x0E: "K", 0x0F: "L", 0x10: "M", 0x11: "N",
    0x12: "O", 0x13: "P", 0x14: "Q", 0x15: "R", 0x16: "S", 0x17: "T", 0x18: "U",
    0x19: "V", 0x1A: "W", 0x1B: "X", 0x1C: "Y", 0x1D: "Z",
    0x1E: "1", 0x1F: "2", 0x20: "3", 0x21: "4", 0x22: "5",
    0x23: "6", 0x24: "7", 0x25: "8", 0x26: "9", 0x27: "0",
    0x28: "Enter", 0x29: "Esc", 0x2A: "Backspace", 0x2B: "Tab", 0x2C: "Space",
    0x2D: "-", 0x2E: "=", 0x2F: "[ / Ğ", 0x30: "] / Ü", 0x31: "\\ / ,",
    0x33: "; / Ş", 0x34: "' / İ", 0x35: "` / \"", 0x36: ", / Ö", 0x37: ". / Ç", 0x38: "/ / .",
    0x39: "CapsLock",
    0x3A: "F1", 0x3B: "F2", 0x3C: "F3", 0x3D: "F4", 0x3E: "F5", 0x3F: "F6",
    0x40: "F7", 0x41: "F8", 0x42: "F9", 0x43: "F10", 0x44: "F11", 0x45: "F12",
    0x46: "PrtSc", 0x47: "ScrLk", 0x48: "Pause", 0x49: "Insert", 0x4A: "Home",
    0x4B: "PgUp", 0x4C: "Delete", 0x4D: "End", 0x4E: "PgDn",
    0x4F: "Right", 0x50: "Left", 0x51: "Down", 0x52: "Up",
    0x53: "NumLock", 0x54: "Num /", 0x55: "Num *", 0x56: "Num -", 0x57: "Num +", 0x58: "Num Enter",
    0x59: "Num 1", 0x5A: "Num 2", 0x5B: "Num 3", 0x5C: "Num 4", 0x5D: "Num 5",
    0x5E: "Num 6", 0x5F: "Num 7", 0x60: "Num 8", 0x61: "Num 9", 0x62: "Num 0", 0x63: "Num .",
    0x64: "< >", 0x65: "Menu",
    0xE0: "LCtrl", 0xE1: "LShift", 0xE2: "LAlt", 0xE3: "LWin",
    0xE4: "RCtrl", 0xE5: "RShift", 0xE6: "RAlt", 0xE7: "RWin",
}

MOD_BITS = [
    (0x01, "Ctrl"),
    (0x02, "Shift"),
    (0x04, "Alt"),
    (0x08, "Win"),
    (0x10, "RCtrl"),
    (0x20, "RShift"),
    (0x40, "RAlt"),
    (0x80, "RWin"),
]

# Predefined non-keyboard actions (exact 4-byte hex payloads from keyinfo_to_hardware_code)
SPECIAL_ACTIONS = {
    "multimedia": [
        {"hw": "020000cd", "tr": "Oynat / Duraklat",   "en": "Play / Pause"},
        {"hw": "020000b7", "tr": "Durdur",             "en": "Stop"},
        {"hw": "020000b6", "tr": "Önceki Parça",       "en": "Previous Track"},
        {"hw": "020000b5", "tr": "Sonraki Parça",      "en": "Next Track"},
        {"hw": "020000e9", "tr": "Ses Artır (+)",      "en": "Volume Up"},
        {"hw": "020000ea", "tr": "Ses Azalt (-)",      "en": "Volume Down"},
        {"hw": "020000e2", "tr": "Sesi Kapat (Mute)",  "en": "Mute"},
        {"hw": "0200006f", "tr": "Ekran Parlaklık +",  "en": "Brightness +"},
        {"hw": "02000070", "tr": "Ekran Parlaklık -",  "en": "Brightness -"},
        {"hw": "02000183", "tr": "Medya Oynatıcı",     "en": "Media Player"},
        {"hw": "0200018a", "tr": "E-posta",            "en": "Email"},
        {"hw": "02000192", "tr": "Hesap Makinesi",     "en": "Calculator"},
        {"hw": "02000194", "tr": "Bilgisayarım",       "en": "My Computer"},
        {"hw": "02000223", "tr": "Tarayıcı Ana Sayfa", "en": "Browser Home"},
        {"hw": "02000221", "tr": "Arama",              "en": "Search"},
        {"hw": "02000224", "tr": "Tarayıcı Geri",      "en": "Browser Back"},
        {"hw": "02000225", "tr": "Tarayıcı İleri",     "en": "Browser Forward"},
        {"hw": "02000227", "tr": "Yenile",             "en": "Refresh"},
    ],
    "mouse": [
        {"hw": "01010100", "tr": "Sol Tık",            "en": "Left Click"},
        {"hw": "01020100", "tr": "Sağ Tık",            "en": "Right Click"},
        {"hw": "01030100", "tr": "Orta Tık",           "en": "Middle Click"},
        {"hw": "01040100", "tr": "Fare Geri",          "en": "Mouse Back"},
        {"hw": "01050100", "tr": "Fare İleri",         "en": "Mouse Forward"},
        {"hw": "01010232", "tr": "Çift Tık",           "en": "Double Click"},
        {"hw": "01010332", "tr": "Üçlü Tık",           "en": "Triple Click"},
        {"hw": "01080000", "tr": "Yukarı Kaydır",      "en": "Scroll Up"},
        {"hw": "01090000", "tr": "Aşağı Kaydır",       "en": "Scroll Down"},
    ],
    "system": [
        {"hw": "0004003d", "tr": "Pencereyi Kapat (Alt+F4)",    "en": "Close Window (Alt+F4)"},
        {"hw": "0008000f", "tr": "Bilgisayarı Kilitle (Win+L)", "en": "Lock PC (Win+L)"},
        {"hw": "00080015", "tr": "Çalıştır (Win+R)",            "en": "Run (Win+R)"},
        {"hw": "00080007", "tr": "Masaüstünü Göster (Win+D)",   "en": "Show Desktop (Win+D)"},
        {"hw": "00030029", "tr": "Görev Yöneticisi (Ctrl+Shift+Esc)", "en": "Task Manager (Ctrl+Shift+Esc)"},
        {"hw": "0001001d", "tr": "Geri Al (Ctrl+Z)",            "en": "Undo (Ctrl+Z)"},
        {"hw": "00010016", "tr": "Kaydet (Ctrl+S)",             "en": "Save (Ctrl+S)"},
        {"hw": "0001002e", "tr": "Yakınlaştır (Ctrl+=)",        "en": "Zoom In (Ctrl+=)"},
        {"hw": "0001002d", "tr": "Uzaklaştır (Ctrl+-)",         "en": "Zoom Out (Ctrl+-)"},
        {"hw": "07000001", "tr": "Win Tuşunu Kilitle",          "en": "Lock Win Key"},
        {"hw": "07000002", "tr": "Klavyeyi Kilitle",            "en": "Lock Keyboard"},
        {"hw": "0d000000", "tr": "FN Katman Tuşu",              "en": "FN Layer Key"},
        {"hw": "00000000", "tr": "Tuşu Devre Dışı Bırak",       "en": "Disable Key"},
    ],
    "keyboard_hw": [
        {"hw": "08000000", "tr": "Işık Efekti Değiştir",  "en": "Next RGB Effect"},
        {"hw": "08020000", "tr": "Işık Rengi Değiştir",   "en": "Next RGB Color"},
        {"hw": "08030100", "tr": "Parlaklık Artır",       "en": "RGB Brightness +"},
        {"hw": "08030200", "tr": "Parlaklık Azalt",       "en": "RGB Brightness -"},
        {"hw": "08040100", "tr": "Efekt Hızı Artır",      "en": "RGB Speed +"},
        {"hw": "08040200", "tr": "Efekt Hızı Azalt",      "en": "RGB Speed -"},
        {"hw": "07000004", "tr": "Fabrika Ayarları",      "en": "Factory Reset"},
        {"hw": "07000005", "tr": "Bluetooth 1",           "en": "Bluetooth 1"},
        {"hw": "07000006", "tr": "Bluetooth 2",           "en": "Bluetooth 2"},
        {"hw": "07000007", "tr": "Bluetooth 3",           "en": "Bluetooth 3"},
        {"hw": "07000008", "tr": "2.4G Kablosuz Mod",     "en": "2.4G Wireless"},
        {"hw": "0700000c", "tr": "Pil Durumu Göster",     "en": "Show Battery"},
        {"hw": "07000018", "tr": "Windows Modu",          "en": "Windows Mode"},
        {"hw": "07000019", "tr": "Android Modu",          "en": "Android Mode"},
        {"hw": "0700001a", "tr": "Mac Modu",              "en": "Mac Mode"},
        {"hw": "0700001b", "tr": "iOS Modu",              "en": "iOS Mode"},
    ],
}

HW_LOOKUP = {}
for _cat, _items in SPECIAL_ACTIONS.items():
    for _it in _items:
        if _it["hw"] not in HW_LOOKUP:
            HW_LOOKUP[_it["hw"]] = {**_it, "category": _cat}


def describe_hw_code(hw_hex: str, lang: str = "tr", macro_names: list | None = None) -> str:
    """Convert a 4-byte hardware matrix code (8-char lowercase hex) into a human-readable label."""
    hw_hex = hw_hex.lower().zfill(8)
    if hw_hex == "00000000":
        return "Devre Dışı" if lang == "tr" else "Disabled"
    if hw_hex in HW_LOOKUP:
        return HW_LOOKUP[hw_hex][lang]

    b0 = int(hw_hex[0:2], 16)
    b1 = int(hw_hex[2:4], 16)
    b2 = int(hw_hex[4:6], 16)
    b3 = int(hw_hex[6:8], 16)

    if b0 == 0x00:
        parts = [name for bit, name in MOD_BITS if b1 & bit]
        if b3:
            parts.append(HID_KEY_NAMES.get(b3, f"0x{b3:02X}"))
        if b2:
            parts.append(HID_KEY_NAMES.get(b2, f"0x{b2:02X}"))
        return "+".join(parts) if parts else ("Devre Dışı" if lang == "tr" else "Disabled")

    if b0 == 0x03:
        m_idx = b3
        m_name = None
        if macro_names and 0 <= m_idx < len(macro_names):
            m_name = macro_names[m_idx]
        prefix = "Makro" if lang == "tr" else "Macro"
        return f"{prefix}: {m_name}" if m_name else f"{prefix} #{m_idx + 1}"

    if b0 == 0x0D:
        return "FN" if b1 == 0 else f"FN{b1 + 1}"

    return f"HW:{hw_hex.upper()}"


def _build_gaming_per_key() -> dict[str, list[int]]:
    wasd = {"K33", "K50", "K51", "K52"}
    arrows = {"K76", "K85", "K86", "K87"}
    nums = {"K15", "K16", "K17", "K18", "K19", "K20"}
    action_mods = {"K64", "K78", "K81", "K31", "K35"}  # Shift, Ctrl, Space, Tab, R
    out: dict[str, list[int]] = {}
    for k in KEYS:
        kid = k["id"]
        mat = str(k["mat"])
        if kid in wasd:
            out[mat] = [255, 25, 65]        # Crimson WASD
        elif kid == "K1":
            out[mat] = [255, 165, 0]        # Amber Esc
        elif kid in action_mods:
            out[mat] = [30, 130, 255]       # Electric blue movement/reload keys
        elif kid in nums:
            out[mat] = [170, 80, 255]       # Violet weapon slots 1-6
        elif kid in arrows:
            out[mat] = [0, 225, 255]        # Cyan arrows
        else:
            out[mat] = [12, 16, 36]         # Deep midnight ambient
    return out


def _build_coding_per_key() -> dict[str, list[int]]:
    symbols = {"K25", "K26", "K42", "K43", "K60", "K61", "K62", "K72", "K73", "K74", "K88", "K14"}
    nav = {"K28", "K29", "K30", "K46", "K47", "K48", "K76", "K85", "K86", "K87"}
    mods = {"K1", "K27", "K31", "K49", "K63", "K64", "K75", "K77", "K78", "K79", "K80", "K81", "K82", "K83", "K84"}
    out: dict[str, list[int]] = {}
    for k in KEYS:
        kid = k["id"]
        mat = str(k["mat"])
        if kid in symbols:
            out[mat] = [16, 235, 165]       # Emerald code brackets & punctuation
        elif kid in nav:
            out[mat] = [34, 211, 238]       # Cyan navigation & arrows
        elif k["y"] == 0 and k["x"] >= 1.5 and k["x"] < 15:
            out[mat] = [168, 85, 247]       # Soft purple F1-F12 debug keys
        elif kid in mods:
            out[mat] = [99, 102, 241]       # Indigo modifiers & Enter/Tab
        else:
            out[mat] = [165, 218, 255]      # Crisp ice-blue alphas & numbers
    return out


def _build_night_palette() -> list[list[int]]:
    pal = [list(c) for c in DEFAULT_PALETTE]
    pal[0] = [255, 138, 42]  # Warm amber eye-care glow in slot 0
    return pal


# Curated built-in smart modes combining custom RGB/lighting, debounce sensitivity, and wireless sleep
BUILTIN_PROFILES = [
    {
        "id": "builtin-gaming",
        "name": "Oyun (FPS)",
        "tr": "Oyun (FPS)",
        "en": "Gaming (FPS)",
        "desc_tr": "WASD vurgulu RGB, en hızlı tepki (Aşama 1), 10 dk uyku",
        "desc_en": "WASD spotlight RGB, ultra-fast debounce (Stage 1), 10m sleep",
        "specs_tr": "Aşama 1 · 10 dk · FPS RGB",
        "specs_en": "Stage 1 · 10m · FPS RGB",
        "icon": "🎮",
        "accent": "#ef4444",
        "lighting": {
            "active_hw": 21,
            "game_group": 0,
            "modes": {
                "21": {"hw": 21, "brightness": 4},
            },
            "settings": {"debounce": 1, "sleep": 20},
        },
        "per_key": _build_gaming_per_key(),
        "settings": {"debounce": 1, "sleep": 20},
    },
    {
        "id": "builtin-coding",
        "name": "Kodlama",
        "tr": "Kodlama",
        "en": "Coding",
        "desc_tr": "Kod sembolleri & navigasyon vurgulu RGB, dengeli tepki, 5 dk uyku",
        "desc_en": "Syntax symbols & nav spotlight RGB, balanced debounce, 5m sleep",
        "specs_tr": "Aşama 2 · 5 dk · Dev RGB",
        "specs_en": "Stage 2 · 5m · Dev RGB",
        "icon": "💻",
        "accent": "#22d3ee",
        "lighting": {
            "active_hw": 21,
            "game_group": 1,
            "modes": {
                "21": {"hw": 21, "brightness": 3},
            },
            "settings": {"debounce": 2, "sleep": 10},
        },
        "per_key": _build_coding_per_key(),
        "settings": {"debounce": 2, "sleep": 10},
    },
    {
        "id": "builtin-night",
        "name": "Gece",
        "tr": "Gece",
        "en": "Night",
        "desc_tr": "Göz yormayan sıcak kehribar %25 ışık, konforlu tepki, 2 dk uyku",
        "desc_en": "Eye-care warm amber 25% glow, comfortable debounce, 2m sleep",
        "specs_tr": "Aşama 3 · 2 dk · %25 Amber",
        "specs_en": "Stage 3 · 2m · 25% Amber",
        "icon": "🌙",
        "accent": "#f59e0b",
        "lighting": {
            "active_hw": 1,
            "modes": {
                "1": {
                    "hw": 1,
                    "brightness": 1,
                    "speed": 2,
                    "colorful": False,
                    "color_slot": 0,
                    "palette": _build_night_palette(),
                },
            },
            "settings": {"debounce": 3, "sleep": 4},
        },
        "per_key": None,
        "settings": {"debounce": 3, "sleep": 4},
    },
    {
        "id": "builtin-eco",
        "name": "Pil Tasarrufu",
        "tr": "Pil Tasarrufu",
        "en": "Eco Battery",
        "desc_tr": "Işıklar kapalı, 1 dk hızlı uyku ile maksimum 2.4G pil ömrü",
        "desc_en": "LEDs off with 1m sleep timer for maximum 2.4G battery life",
        "specs_tr": "Aşama 2 · 1 dk · Işık Kapalı",
        "specs_en": "Stage 2 · 1m · LEDs Off",
        "icon": "⚡",
        "accent": "#10b981",
        "lighting": {
            "active_hw": 0,
            "settings": {"debounce": 2, "sleep": 2},
        },
        "per_key": None,
        "settings": {"debounce": 2, "sleep": 2},
    },
    {
        "id": "builtin-studio",
        "name": "Stüdyo RGB",
        "tr": "Stüdyo RGB",
        "en": "Studio RGB",
        "desc_tr": "Canlı %100 Gökkuşağı akışı, dengeli tepki, 5 dk uyku",
        "desc_en": "Vibrant 100% Rainbow flow, balanced debounce, 5m sleep",
        "specs_tr": "Aşama 2 · 5 dk · Gökkuşağı",
        "specs_en": "Stage 2 · 5m · Rainbow",
        "icon": "🌈",
        "accent": "#a855f7",
        "lighting": {
            "active_hw": 3,
            "modes": {
                "3": {"hw": 3, "brightness": 4, "speed": 3, "colorful": True},
            },
            "settings": {"debounce": 2, "sleep": 10},
        },
        "per_key": None,
        "settings": {"debounce": 2, "sleep": 10},
    },
]

