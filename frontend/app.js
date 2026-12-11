/* AULA F87 Studio — Frontend Controller, RGB Design Studio, Test Lab & Command Palette */

const I18N = {
  tr: {
    subtitle: "Donanım Kontrolü",
    nav_controls: "KONTROL",
    tab_lighting: "Aydınlatma",
    tab_perkey: "Tuş Bazlı RGB",
    tab_keymap: "Tuş Atama",
    tab_macros: "Makrolar",
    tab_lab: "Test Lab",
    tab_settings: "Ayarlar",
    effects_title: "Işık Efektleri",
    effects_desc: "20 donanım efektinden birini seçin",
    light_controls_title: "Efekt Ayarları",
    light_controls_desc: "Parlaklık, hız ve renk paleti",
    auto_apply: "Anında Uygula",
    brightness: "Parlaklık",
    speed: "Efekt Hızı",
    rainbow_mode: "Çok Renkli (Gökkuşağı)",
    rainbow_desc: "Kapalıysa seçili sabit rengi kullanır",
    color_palette: "Renk Paleti (7 Yuva)",
    apply_to_kb: "Klavyeye Uygula",
    scene_deck_title: "5 Donanım RGB Sahnesi (Onboard Deck)",
    scene_deck_desc: "Klavye belleğindeki 5 özel aydınlatma yuvası arasında anında geçiş yapın",
    rename_scene: "Sahneyi Adlandır",
    activate_scene: "Bu Sahneyi Aktifleştir",
    perkey_tools_title: "Boyama Araçları",
    perkey_tools_desc: "Yukarıdaki klavyede tuşlara tıklayın veya sürükleyin",
    tool_brush: "Fırça",
    tool_picker: "Damlalık",
    tool_eraser: "Silgi",
    tool_mirror: "Simetri",
    tool_fill: "Tümünü Boya",
    tool_clear: "Temizle",
    brush_color: "Fırça Rengi",
    zone_paint_title: "Hızlı Bölge Boyama",
    zone_arrows: "Oklar",
    zone_mods: "Modlar",
    zone_alphas: "Harfler",
    gradient_title: "Gradyan Oluşturucu",
    apply_gradient: "Uygula",
    apply_perkey: "Tuş Renklerini Klavyeye Kaydet",
    presets_title: "Hazır Temalar",
    presets_desc: "Tek tıkla estetik tuş düzeni uygula",
    selected_key_title: "Seçili Tuş",
    selected_key_hint: "Düzenlemek için yukarıdan bir tuşa tıklayın",
    keymap_pick_prompt: "Yeniden atamak istediğiniz tuşu klavyeden seçin",
    current_binding: "Mevcut Atama",
    reset_key: "Varsayılana Dön",
    cat_key: "Tuş / Kombinasyon",
    cat_media: "Multimedya",
    cat_mouse: "Fare",
    cat_system: "Sistem",
    cat_kbhw: "Klavye",
    cat_macro: "Makro",
    press_to_capture: "Yakalamak için buraya tıklayın ve bir tuşa basın",
    assign_btn: "Ata",
    select_macro: "Makro",
    macro_play_mode: "Çalışma Modu",
    macro_mode_times: "Belirli sayıda tekrarla",
    macro_mode_hold: "Tuş basılıyken tekrarla",
    macro_mode_toggle: "Herhangi bir tuşa basana kadar",
    repeat_count: "Tekrar Sayısı",
    assign_macro_btn: "Makroyu Tuşa Ata",
    keymap_changes_title: "Katman Özeti",
    keymap_changes_desc: "Değişiklikleri tek seferde klavyeye yazın",
    reset_layer: "Katmanı Sıfırla",
    save_keymap: "Tuş Haritasını Kaydet",
    macro_list_title: "Makro Kütüphanesi",
    macro_list_desc: "Kaydedilen makroları yönetin",
    new_macro: "Yeni",
    upload_macros: "Tüm Makroları Klavyeye Yaz",
    start_record: "Kayda Başla",
    stop_record: "Kaydı Durdur",
    save: "Kaydet",
    delete: "Sil",
    add_key_step: "Tuş Ekle",
    add_mouse_l: "Sol Tık",
    add_mouse_r: "Sağ Tık",
    text_to_macro: "Metinden Oluştur",
    normalize_delays: "20ms Yap",
    humanize_delays: "Doğallaştır (±20%)",
    clear_steps: "Temizle",
    lab_mode_live: "Canlı Test",
    lab_mode_heatmap: "Isı Haritası",
    lab_mode_fn: "FN1 Rehberi",
    lab_stats_title: "Klavye Sağlık & NKRO Testi",
    lab_stats_desc: "Klavyenizde tuşlara basın; basış, rollover ve çift basma (chatter) canlı ölçülür",
    reset_lab: "Testi Sıfırla",
    kpi_total: "Toplam Basış",
    kpi_nkro: "Maks. Eşzamanlı (NKRO)",
    kpi_tested: "Test Edilen Tuş",
    kpi_chatter: "Chatter Şüphesi (<45ms)",
    no_chatter: "Henüz çift basma (switch chatter) tespit edilmedi.",
    lab_stream_title: "Canlı Tuş Olay Akışı",
    lab_stream_desc: "Basılı kalma süresi ve ardışık tuş aralığı (ms)",
    hw_settings_title: "Donanım Ayarları",
    hw_settings_desc: "Tepki süresi ve kablosuz güç yönetimi",
    debounce_title: "Tuş Tepki Süresi (Debounce)",
    debounce_desc: "Düşük aşama daha hızlı oyun tepkisi verir",
    sleep_title: "Kablosuz Uyku Süresi",
    sleep_desc: "Boşta kalınca 2.4G uyku moduna geçiş süresi",
    save_settings: "Ayarları Klavyeye Kaydet",
    factory_reset: "Fabrika Ayarlarına Sıfırla",
    profiles_title: "Yerel Profiller",
    profiles_desc: "Aydınlatma, tuş atamaları, makrolar ve ayarları saklayın",
    save_profile: "Mevcut Durumu Kaydet",
    import: "İçe Aktar",
    watcher_title: "Akıllı Uygulama Profilleri (Otomatik Geçiş)",
    watcher_desc: "Ön plandaki oyun veya uygulamaya göre klavye profilini otomatik değiştirin",
    watcher_enable: "Otomatik Geçiş",
    watcher_lock: "Kilitle",
    watcher_fg: "Ön Plan Uygulaması:",
    watcher_default: "Varsayılan Profil:",
    rule_fast_light: "Hızlı Işık",
    add_rule: "Kural Ekle",
    no_rules: "Henüz uygulama kuralı yok. Önce bir profil kaydedin, ardından yukarıdan uygulama bağlayın.",
    diag_title: "HID Bağlantı Günlüğü",
    diag_desc: "AULA F87 TK (3554:FA09 Kablosuz / 258A:010C Kablolu) gerçek zamanlı iletişim",
    refresh: "Yenile",
    conn_wireless: "2.4G Kablosuz",
    conn_wired: "USB Kablolu",
    conn_sleep: "Uyku Modunda",
    conn_offline: "Bağlı Değil",
    stage_lighting: "Canlı RGB Önizleme",
    stage_lighting_hint: "Efekt seçin, parlaklık ve renkleri anında kontrol edin (Ctrl+K ile hızlı ara)",
    stage_perkey: "Tuş Boyama & 5 Sahne Stüdyosu",
    stage_perkey_hint: "Tuşları boyayın, simetri/gradyan kullanın veya 5 donanım sahnesi arasında geçiş yapın",
    stage_keymap: "Tuş Atama Modu",
    stage_keymap_hint: "Görevini değiştirmek istediğiniz tuşa tıklayın",
    stage_macros: "Makro Stüdyosu",
    stage_macros_hint: "Makro kaydedin, metinden oluşturun veya fare tıklaması ekleyin",
    stage_lab: "Klavye Test Laboratuvarı",
    stage_lab_hint: "Tuşlara basarak NKRO, chatter, ısı haritası ve FN1 kısayollarını inceleyin",
    stage_settings: "Ayarlar & Akıllı Profiller",
    stage_settings_hint: "Donanım ayarları, yerel profiller ve uygulama bazlı otomatik geçiş",
    no_modifications: "Bu katmanda fabrika varsayılanından farklı tuş yok.",
    no_profiles: "Henüz kayıtlı profil yok. Mevcut klavye ayarlarınızı kaydedin.",
    no_macro_steps: "Henüz adım yok. 'Kayda Başla'ya tıklayın veya 'Metinden Oluştur'u deneyin.",
    sync_required: "Önce klavyeye bağlanın ve senkronize edin.",
    quick_modes_label: "Hızlı Modlar",
  },
  en: {
    subtitle: "Hardware Control",
    nav_controls: "CONTROLS",
    tab_lighting: "Lighting",
    tab_perkey: "Per-Key RGB",
    tab_keymap: "Keymap",
    tab_macros: "Macros",
    tab_lab: "Test Lab",
    tab_settings: "Settings",
    effects_title: "Lighting Effects",
    effects_desc: "Choose from 20 onboard hardware effects",
    light_controls_title: "Effect Controls",
    light_controls_desc: "Brightness, speed and color palette",
    auto_apply: "Auto-Apply",
    brightness: "Brightness",
    speed: "Speed",
    rainbow_mode: "Multi-Color (Rainbow)",
    rainbow_desc: "Turn off to use the selected solid color",
    color_palette: "Color Palette (7 Slots)",
    apply_to_kb: "Apply to Keyboard",
    scene_deck_title: "5 Onboard RGB Scenes (Hardware Deck)",
    scene_deck_desc: "Instantly switch between all 5 onboard per-key lighting slots in keyboard flash",
    rename_scene: "Rename Scene",
    activate_scene: "Activate This Scene",
    perkey_tools_title: "Paint Tools",
    perkey_tools_desc: "Click or drag across keys on the keyboard above",
    tool_brush: "Brush",
    tool_picker: "Eyedropper",
    tool_eraser: "Eraser",
    tool_mirror: "Mirror",
    tool_fill: "Fill All",
    tool_clear: "Clear",
    brush_color: "Brush Color",
    zone_paint_title: "Quick Zone Paint",
    zone_arrows: "Arrows",
    zone_mods: "Modifiers",
    zone_alphas: "Alphas",
    gradient_title: "Spatial Gradient Studio",
    apply_gradient: "Apply",
    apply_perkey: "Save Per-Key Colors to Keyboard",
    presets_title: "Curated Themes",
    presets_desc: "Apply a full per-key look in one click",
    selected_key_title: "Selected Key",
    selected_key_hint: "Click any key on the keyboard above to edit",
    keymap_pick_prompt: "Select a key on the keyboard to remap it",
    current_binding: "Current Binding",
    reset_key: "Reset Key",
    cat_key: "Key / Combo",
    cat_media: "Multimedia",
    cat_mouse: "Mouse",
    cat_system: "System",
    cat_kbhw: "Keyboard",
    cat_macro: "Macro",
    press_to_capture: "Click here and press any key to capture",
    assign_btn: "Assign",
    select_macro: "Macro",
    macro_play_mode: "Playback Mode",
    macro_mode_times: "Repeat N times",
    macro_mode_hold: "Repeat while held",
    macro_mode_toggle: "Repeat until any key pressed",
    repeat_count: "Repeat Count",
    assign_macro_btn: "Assign Macro to Key",
    keymap_changes_title: "Layer Summary",
    keymap_changes_desc: "Write all remaps to onboard memory at once",
    reset_layer: "Reset Layer",
    save_keymap: "Save Keymap to Keyboard",
    macro_list_title: "Macro Library",
    macro_list_desc: "Create and manage hardware macros",
    new_macro: "New",
    upload_macros: "Upload All Macros to Keyboard",
    start_record: "Start Recording",
    stop_record: "Stop Recording",
    save: "Save",
    delete: "Delete",
    add_key_step: "Add Key",
    add_mouse_l: "Left Click",
    add_mouse_r: "Right Click",
    text_to_macro: "Text to Macro",
    normalize_delays: "Set 20ms",
    humanize_delays: "Humanize (±20%)",
    clear_steps: "Clear",
    lab_mode_live: "Live Test",
    lab_mode_heatmap: "Heatmap",
    lab_mode_fn: "FN1 Cheat-Sheet",
    lab_stats_title: "Keyboard Health & NKRO Tester",
    lab_stats_desc: "Type on your keyboard to test rollover, hold timing, and switch chatter live",
    reset_lab: "Reset Lab",
    kpi_total: "Total Presses",
    kpi_nkro: "Peak Simultaneous (NKRO)",
    kpi_tested: "Keys Tested",
    kpi_chatter: "Chatter Suspects (<45ms)",
    no_chatter: "No switch chatter detected so far.",
    lab_stream_title: "Live Keystroke Stream",
    lab_stream_desc: "Hold duration and inter-key bounce timing (ms)",
    hw_settings_title: "Hardware Settings",
    hw_settings_desc: "Key response time and wireless power management",
    debounce_title: "Debounce Stage",
    debounce_desc: "Lower stage gives faster gaming actuation",
    sleep_title: "Wireless Sleep Timeout",
    sleep_desc: "Idle time before entering 2.4G sleep mode",
    save_settings: "Save Settings to Keyboard",
    factory_reset: "Factory Reset Keyboard",
    profiles_title: "Local Profiles",
    profiles_desc: "Store lighting, keymaps, macros and settings snapshots",
    save_profile: "Save Current State",
    import: "Import",
    watcher_title: "Smart App Auto-Profile Switcher",
    watcher_desc: "Automatically switch keyboard profiles when you launch or focus specific apps/games",
    watcher_enable: "Auto-Switch",
    watcher_lock: "Lock",
    watcher_fg: "Foreground App:",
    watcher_default: "Fallback Profile:",
    rule_fast_light: "Fast Lighting",
    add_rule: "Add Rule",
    no_rules: "No app rules yet. Save a profile first, then bind an application above.",
    diag_title: "HID Connection Log",
    diag_desc: "Real-time AULA F87 TK (3554:FA09 Wireless / 258A:010C Wired) link",
    refresh: "Refresh",
    conn_wireless: "2.4G Wireless",
    conn_wired: "USB Wired",
    conn_sleep: "Sleeping",
    conn_offline: "Disconnected",
    stage_lighting: "Live RGB Preview",
    stage_lighting_hint: "Pick an effect and tune brightness, speed, and color live (Press Ctrl+K to search)",
    stage_perkey: "Per-Key Paint & 5-Scene Deck",
    stage_perkey_hint: "Paint keys, use mirror/gradient tools, or switch between 5 onboard flash scenes",
    stage_keymap: "Key Remap Mode",
    stage_keymap_hint: "Click any key to change its function or FN1 shortcut",
    stage_macros: "Macro Studio",
    stage_macros_hint: "Record sequences, generate from text, or insert mouse clicks",
    stage_lab: "Keyboard Test Lab",
    stage_lab_hint: "Type to inspect live NKRO, switch chatter, heatmap, and FN1 shortcuts",
    stage_settings: "Settings & Smart Profiles",
    stage_settings_hint: "Hardware settings, local profiles, and automatic per-app profile switching",
    no_modifications: "All keys on this layer match factory defaults.",
    no_profiles: "No saved profiles yet. Save your current keyboard setup.",
    no_macro_steps: "No steps yet. Click 'Start Recording' or try 'Text to Macro'.",
    sync_required: "Please connect and sync the keyboard first.",
    quick_modes_label: "Quick Modes",
  },
};

const QUICK_SWATCHES = [
  "#ff0055", "#ff5500", "#ffb800", "#10b981", "#00f5d4",
  "#22d3ee", "#3b82f6", "#6366f1", "#a855f7", "#ffffff",
];

const FACTORY_DEFAULT_PALETTE = [
  [255, 0, 0],
  [0, 255, 0],
  [0, 0, 255],
  [255, 255, 0],
  [255, 0, 255],
  [0, 255, 255],
  [255, 255, 255],
];

// Browser KeyboardEvent.code -> USB HID Usage ID
const DOM_CODE_TO_HID = {
  KeyA: 0x04, KeyB: 0x05, KeyC: 0x06, KeyD: 0x07, KeyE: 0x08, KeyF: 0x09, KeyG: 0x0A,
  KeyH: 0x0B, KeyI: 0x0C, KeyJ: 0x0D, KeyK: 0x0E, KeyL: 0x0F, KeyM: 0x10, KeyN: 0x11,
  KeyO: 0x12, KeyP: 0x13, KeyQ: 0x14, KeyR: 0x15, KeyS: 0x16, KeyT: 0x17, KeyU: 0x18,
  KeyV: 0x19, KeyW: 0x1A, KeyX: 0x1B, KeyY: 0x1C, KeyZ: 0x1D,
  Digit1: 0x1E, Digit2: 0x1F, Digit3: 0x20, Digit4: 0x21, Digit5: 0x22,
  Digit6: 0x23, Digit7: 0x24, Digit8: 0x25, Digit9: 0x26, Digit0: 0x27,
  Enter: 0x28, Escape: 0x29, Backspace: 0x2A, Tab: 0x2B, Space: 0x2C,
  Minus: 0x2D, Equal: 0x2E, BracketLeft: 0x2F, BracketRight: 0x30, Backslash: 0x31,
  Semicolon: 0x33, Quote: 0x34, Backquote: 0x35, Comma: 0x36, Period: 0x37, Slash: 0x38,
  CapsLock: 0x39,
  F1: 0x3A, F2: 0x3B, F3: 0x3C, F4: 0x3D, F5: 0x3E, F6: 0x3F,
  F7: 0x40, F8: 0x41, F9: 0x42, F10: 0x43, F11: 0x44, F12: 0x45,
  PrintScreen: 0x46, ScrollLock: 0x47, Pause: 0x48, Insert: 0x49, Home: 0x4A,
  PageUp: 0x4B, Delete: 0x4C, End: 0x4D, PageDown: 0x4E,
  ArrowRight: 0x4F, ArrowLeft: 0x50, ArrowDown: 0x51, ArrowUp: 0x52,
  NumLock: 0x53, NumpadDivide: 0x54, NumpadMultiply: 0x55, NumpadSubtract: 0x56,
  NumpadAdd: 0x57, NumpadEnter: 0x58,
  Numpad1: 0x59, Numpad2: 0x5A, Numpad3: 0x5B, Numpad4: 0x5C, Numpad5: 0x5D,
  Numpad6: 0x5E, Numpad7: 0x5F, Numpad8: 0x60, Numpad9: 0x61, Numpad0: 0x62, NumpadDecimal: 0x63,
  IntlBackslash: 0x64, ContextMenu: 0x65,
  ControlLeft: 0xE0, ShiftLeft: 0xE1, AltLeft: 0xE2, MetaLeft: 0xE3,
  ControlRight: 0xE4, ShiftRight: 0xE5, AltRight: 0xE6, MetaRight: 0xE7,
};

const MOD_CODE_TO_BIT = {
  ControlLeft: 0x01,
  ShiftLeft: 0x02,
  AltLeft: 0x04,
  MetaLeft: 0x08,
  ControlRight: 0x10,
  ShiftRight: 0x20,
  AltRight: 0x40,
  MetaRight: 0x80,
};

const MOUSE_CODE_LABELS = {
  1: { tr: "Sol Tık", en: "Left Click" },
  2: { tr: "Sağ Tık", en: "Right Click" },
  3: { tr: "Orta Tık", en: "Middle Click" },
};

const state = {
  lang: "tr",
  keycapLayout: "tr",
  autoApply: true,
  activeTab: "lighting",
  keys: [],
  hidToKey: new Map(), // hid -> key object
  lightingModes: [],
  defaultPalette: FACTORY_DEFAULT_PALETTE.map((c) => [...c]),
  sleepOptions: [],
  debounceOptions: [],
  specialActions: {},
  hidKeyNames: {},
  hwLookup: {},
  macroLimits: { wireless: 8192, wired: 10240 },
  status: { connected: false, online: false },
  hasSynced: false,
  syncing: false,
  deviceSig: null,
  dirty: {
    perkey: false,
    matrix0: false,
    matrix1: false,
    macros: false,
  },
  lighting: {
    active_hw: 1,
    game_group: 0,
    modes: {},
    settings: { debounce: 1, tap: 0, sleep: 4 },
  },
  selectedPaletteSlot: 0,
  // Five-Scene RGB Deck & Design Studio
  sceneNames: ["Oyun", "Kodlama", "Gece", "Tasarım", "Özel"],
  activeSceneGroup: 0,
  sceneCache: {}, // group -> { mat: [r,g,b] }
  perKey: {},
  perKeyUndo: [],
  perKeyRedo: [],
  paintTool: "brush",
  mirrorPaint: false,
  brushColor: [255, 90, 31],
  isPainting: false,
  // Keymap
  activeLayer: 0,
  matrix: { 0: {}, 1: {} },
  selectedMat: null,
  activeBindCat: "key",
  heldCaptureMods: new Set(),
  // Macros
  macros: [],
  selectedMacroId: null,
  recording: false,
  heldMacroKeys: new Set(),
  lastRecordTs: 0,
  // Profiles & Smart App Watcher
  profiles: [],
  builtinModes: [],
  activeBuiltinModeId: null,
  applyingBuiltinMode: false,
  autoSwitch: { enabled: false, locked: false, default_profile_id: null, rules: [] },
  watcherStatus: { current_exe: "", active_rule_exe: null, enabled: false, locked: false },
  runningApps: [],
  // Test Lab
  lab: {
    mode: "live", // "live" | "heatmap" | "fn"
    pressedMats: new Set(),
    testedMats: new Set(),
    counts: new Map(),
    downTs: new Map(),
    upTs: new Map(),
    chatter: new Map(), // mat -> { count, minMs, label }
    maxNkro: 0,
    totalPresses: 0,
    events: [],
  },
  // Command Palette
  cmdItems: [],
  cmdSelectedIdx: 0,
  // DOM & Animation
  keyEls: new Map(),
  rippleCenter: null,
  rippleTime: 0,
  // Serialized lighting write queue
  lq: {
    timer: null,
    inFlight: false,
    dirtyActiveHw: null,
    dirtyModePatches: {},
    dirtyPaletteHws: new Set(),
    dirtySettings: null,
    dirtyGameGroup: null,
    notifyOnFlush: false,
    seq: 0,
  },
};

const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => Array.from(document.querySelectorAll(sel));

function createEl(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null) node.textContent = String(text);
  return node;
}

function t(key) {
  return (I18N[state.lang] && I18N[state.lang][key]) || I18N.tr[key] || key;
}

function rgbToHex([r, g, b]) {
  return "#" + [r, g, b].map((v) => Math.max(0, Math.min(255, v | 0)).toString(16).padStart(2, "0")).join("");
}

function hexToRgb(hex) {
  const clean = hex.replace("#", "");
  return [
    parseInt(clean.slice(0, 2), 16) || 0,
    parseInt(clean.slice(2, 4), 16) || 0,
    parseInt(clean.slice(4, 6), 16) || 0,
  ];
}

function hslToRgb(h, s, l) {
  h = ((h % 360) + 360) % 360;
  const c = (1 - Math.abs(2 * l - 1)) * s;
  const x = c * (1 - Math.abs(((h / 60) % 2) - 1));
  const m = l - c / 2;
  let r = 0, g = 0, b = 0;
  if (h < 60) [r, g, b] = [c, x, 0];
  else if (h < 120) [r, g, b] = [x, c, 0];
  else if (h < 180) [r, g, b] = [0, c, x];
  else if (h < 240) [r, g, b] = [0, x, c];
  else if (h < 300) [r, g, b] = [x, 0, c];
  else [r, g, b] = [c, 0, x];
  return [Math.round((r + m) * 255), Math.round((g + m) * 255), Math.round((b + m) * 255)];
}

function cloneDefaultPalette() {
  return state.defaultPalette.map((c) => [...c]);
}

function clonePerKey(map) {
  const out = {};
  for (const [k, v] of Object.entries(map || {})) {
    out[k] = [v[0], v[1], v[2]];
  }
  return out;
}

function toast(msg, kind = "info") {
  const el = createEl("div", `toast ${kind}`, msg);
  $("#toastStack").appendChild(el);
  setTimeout(() => {
    el.style.opacity = "0";
    el.style.transform = "translateY(8px)";
    el.style.transition = "all 0.2s ease";
    setTimeout(() => el.remove(), 220);
  }, 3200);
}

async function api(url, opts = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...opts,
  });
  let data = {};
  try {
    data = await res.json();
  } catch {
    // Non-JSON error body
  }
  if (!res.ok) {
    throw new Error(data.error || `HTTP ${res.status}`);
  }
  return data;
}

function syncSlider(el) {
  if (!el) return;
  el.style.setProperty("--attr-min", el.min || "0");
  el.style.setProperty("--attr-max", el.max || "100");
  el.style.setProperty("--control-value", el.value);
}

function attachLightDismissFallback(dialog) {
  if (!dialog || "closedBy" in HTMLDialogElement.prototype) return;
  dialog.addEventListener("click", (event) => {
    if (event.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    const isContent =
      rect.top <= event.clientY &&
      event.clientY <= rect.top + rect.height &&
      rect.left <= event.clientX &&
      event.clientX <= rect.left + rect.width;
    if (!isContent) dialog.close();
  });
}

function createModeSvg(modeId) {
  const ns = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(ns, "svg");
  svg.setAttribute("viewBox", "0 0 16 16");
  svg.setAttribute("fill", "none");
  svg.setAttribute("stroke", "currentColor");
  svg.setAttribute("stroke-width", "1.5");
  svg.setAttribute("stroke-linecap", "round");
  svg.setAttribute("stroke-linejoin", "round");

  const add = (tag, attrs) => {
    const el = document.createElementNS(ns, tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
    svg.appendChild(el);
  };

  if (modeId === "builtin-gaming") {
    // Precision crosshair
    add("circle", { cx: "8", cy: "8", r: "4.5" });
    add("path", { d: "M8 1.5v2.5M8 12v2.5M1.5 8h2.5M12 8h2.5" });
  } else if (modeId === "builtin-coding") {
    // Code brackets </>
    add("path", { d: "M5.5 4.5L2 8l3.5 3.5M10.5 4.5L14 8l-3.5 3.5M9 3.5L7 12.5" });
  } else if (modeId === "builtin-night") {
    // Crescent moon
    add("path", { d: "M12.5 10.2A5 5 0 0 1 5.8 3.5a5 5 0 1 0 6.7 6.7z" });
  } else if (modeId === "builtin-eco") {
    // Power / battery bolt
    add("path", { d: "M9 1.5L3.5 9h4l-.5 5.5L12.5 7h-4L9 1.5z" });
  } else {
    // Studio spectrum bars
    add("path", { d: "M3 12V6M6.3 12V3.5M9.7 12V5M13 12V7.5" });
  }
  return svg;
}

function guardSynced() {
  if (!state.hasSynced || !state.status.online) {
    toast(t("sync_required"), "err");
    return false;
  }
  return true;
}

// ------------------------------------------------------------------
// Safe Modal Dialogs (Esc/cancel/close leak-free)
// ------------------------------------------------------------------
function showConfirm(title, message) {
  return new Promise((resolve) => {
    const dlg = $("#confirmDialog");
    const okBtn = $("#confirmOk");
    const cancelBtn = $("#confirmCancel");
    $("#confirmTitle").textContent = title;
    $("#confirmMessage").textContent = message;

    let done = false;
    const finish = (val) => {
      if (done) return;
      done = true;
      okBtn.removeEventListener("click", onOk);
      cancelBtn.removeEventListener("click", onCancel);
      dlg.removeEventListener("cancel", onDialogCancel);
      dlg.removeEventListener("close", onDialogClose);
      if (dlg.open) dlg.close();
      resolve(val);
    };
    const onOk = () => finish(true);
    const onCancel = () => finish(false);
    const onDialogCancel = (e) => {
      e.preventDefault();
      finish(false);
    };
    const onDialogClose = () => finish(false);

    okBtn.addEventListener("click", onOk);
    cancelBtn.addEventListener("click", onCancel);
    dlg.addEventListener("cancel", onDialogCancel);
    dlg.addEventListener("close", onDialogClose);
    dlg.showModal();
  });
}

function showPrompt(title, defaultValue = "", maxLen = 40) {
  return new Promise((resolve) => {
    const dlg = $("#promptDialog");
    const inp = $("#promptInput");
    const okBtn = $("#promptOk");
    const cancelBtn = $("#promptCancel");
    $("#promptTitle").textContent = title;
    inp.maxLength = maxLen;
    inp.value = defaultValue;

    let done = false;
    const finish = (val) => {
      if (done) return;
      done = true;
      okBtn.removeEventListener("click", onOk);
      cancelBtn.removeEventListener("click", onCancel);
      inp.removeEventListener("keydown", onKey);
      dlg.removeEventListener("cancel", onDialogCancel);
      dlg.removeEventListener("close", onDialogClose);
      if (dlg.open) dlg.close();
      resolve(val);
    };
    const onOk = () => finish(inp.value.trim() || null);
    const onCancel = () => finish(null);
    const onKey = (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        onOk();
      }
    };
    const onDialogCancel = (e) => {
      e.preventDefault();
      finish(null);
    };
    const onDialogClose = () => finish(null);

    okBtn.addEventListener("click", onOk);
    cancelBtn.addEventListener("click", onCancel);
    inp.addEventListener("keydown", onKey);
    dlg.addEventListener("cancel", onDialogCancel);
    dlg.addEventListener("close", onDialogClose);
    dlg.showModal();
    inp.focus();
    inp.select();
  });
}

// ------------------------------------------------------------------
// Navigation Helper & Localization
// ------------------------------------------------------------------
function switchTab(tab) {
  if (state.recording && tab !== "macros") {
    stopMacroRecording();
  }
  state.activeTab = tab;
  $$(".nav-item").forEach((b) => {
    const isAct = b.dataset.tab === tab;
    b.classList.toggle("active", isAct);
    b.setAttribute("aria-selected", String(isAct));
  });
  $$(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === `panel-${tab}`));
  updateStageHeader();
  renderKeyboardLabels();
  if (tab === "settings") {
    refreshWatcherPanel();
  }
  if (tab === "perkey") {
    renderSceneDeck();
  }
  if (tab === "lab") {
    renderLabStats();
  }
}

function applyTranslations() {
  $$("[data-i18n]").forEach((el) => {
    const k = el.getAttribute("data-i18n");
    if (k) el.textContent = t(k);
  });
  $("#langTr").classList.toggle("active", state.lang === "tr");
  $("#langEn").classList.toggle("active", state.lang === "en");
  $("#layoutTr").classList.toggle("active", state.keycapLayout === "tr");
  $("#layoutEn").classList.toggle("active", state.keycapLayout === "en");
  $("#recordBtnLabel").textContent = state.recording ? t("stop_record") : t("start_record");
  updateStageHeader();
  renderStatus();
  renderEffectsGrid();
  renderSceneDeck();
  renderSettingsSelects();
  renderPerKeyPresets();
  renderKeyboardLabels();
  renderKeymapInspector();
  renderModifiedKeysList();
  renderProfiles();
  renderQuickModes();
  renderMacroList();
  renderWatcherPanel();
  renderLabStats();
}

function updateStageHeader() {
  const tab = state.activeTab;
  $("#stageContextBadge").textContent = t(`stage_${tab}`);
  $("#stageHint").textContent = t(`stage_${tab}_hint`);
  $("#layerSwitchWrap").style.display = tab === "keymap" ? "inline-flex" : "none";
  $("#labModeSwitchWrap").style.display = tab === "lab" ? "inline-flex" : "none";
}

// ------------------------------------------------------------------
// Interactive 88-Key Visual Keyboard Builder
// ------------------------------------------------------------------
const UNIT = 43; // px per 1u (fits cleanly inside workbench viewport)
const GAP = 4;

function buildKeyboard() {
  const grid = $("#keyboardGrid");
  grid.replaceChildren();
  state.keyEls.clear();
  state.hidToKey.clear();

  let maxX = 0, maxY = 0;
  for (const k of state.keys) {
    maxX = Math.max(maxX, k.x + k.w);
    maxY = Math.max(maxY, k.y + k.h);
    if (k.hid) state.hidToKey.set(k.hid, k);
  }
  grid.style.width = `${Math.round(maxX * UNIT + 16)}px`;
  grid.style.height = `${Math.round(maxY * UNIT + 16)}px`;

  for (const k of state.keys) {
    const el = document.createElement("button");
    el.type = "button";
    el.className = "keycap";
    el.dataset.mat = String(k.mat);
    el.style.left = `${Math.round(8 + k.x * UNIT)}px`;
    el.style.top = `${Math.round(8 + k.y * UNIT)}px`;
    el.style.width = `${Math.round(k.w * UNIT - GAP)}px`;
    el.style.height = `${Math.round(k.h * UNIT - GAP)}px`;

    if (k.iso_enter) {
      el.style.clipPath = "polygon(0 0, 100% 0, 100% 100%, 18% 100%, 18% 50%, 0 50%)";
    }

    el.appendChild(createEl("span", "key-mod-dot"));
    el.appendChild(createEl("span", "key-legend"));
    el.appendChild(createEl("span", "key-sub"));

    el.addEventListener("mousedown", (e) => {
      e.preventDefault();
      onKeyInteract(k, true);
    });
    el.addEventListener("mouseenter", () => {
      if (state.isPainting && state.activeTab === "perkey") {
        applyPaintTool(k.mat);
      }
    });

    grid.appendChild(el);
    state.keyEls.set(k.mat, el);
  }

  window.addEventListener("mouseup", () => {
    state.isPainting = false;
  });

  renderKeyboardLabels();
}

function describeHwCode(hwHex) {
  if (!hwHex) return "—";
  hwHex = hwHex.toLowerCase().padStart(8, "0");
  if (hwHex === "00000000") return state.lang === "tr" ? "Kapalı" : "Off";
  if (state.hwLookup[hwHex]) return state.hwLookup[hwHex][state.lang];

  const b0 = parseInt(hwHex.slice(0, 2), 16);
  const b1 = parseInt(hwHex.slice(2, 4), 16);
  const b2 = parseInt(hwHex.slice(4, 6), 16);
  const b3 = parseInt(hwHex.slice(6, 8), 16);

  if (b0 === 0x00) {
    const mods = [];
    if (b1 & 0x01) mods.push("Ctrl");
    if (b1 & 0x02) mods.push("Shift");
    if (b1 & 0x04) mods.push("Alt");
    if (b1 & 0x08) mods.push("Win");
    if (b1 & 0x10) mods.push("RCtrl");
    if (b1 & 0x20) mods.push("RShift");
    if (b1 & 0x40) mods.push("RAlt");
    if (b1 & 0x80) mods.push("RWin");
    if (b3) mods.push(state.hidKeyNames[String(b3)] || `0x${b3.toString(16).toUpperCase()}`);
    if (b2) mods.push(state.hidKeyNames[String(b2)] || `0x${b2.toString(16).toUpperCase()}`);
    return mods.join("+") || "—";
  }
  if (b0 === 0x03) {
    const m = state.macros[b3];
    return m ? `M:${m.name}` : `Macro #${b3 + 1}`;
  }
  if (b0 === 0x0D) return b1 === 0 ? "FN" : `FN${b1 + 1}`;
  return hwHex.toUpperCase();
}

function renderKeyboardLabels() {
  const showFnCheat = state.activeTab === "lab" && state.lab.mode === "fn";
  for (const k of state.keys) {
    const el = state.keyEls.get(k.mat);
    if (!el) continue;
    const legend = el.querySelector(".key-legend");
    const sub = el.querySelector(".key-sub");
    legend.textContent = k[state.keycapLayout] || k.en;

    const defHw = (state.activeLayer === 0 ? k.default_hw : k.fn1_hw).toLowerCase();
    const curHw = (state.matrix[state.activeLayer][String(k.mat)] || defHw).toLowerCase();
    const isMod = curHw !== defHw;

    el.classList.toggle("modified", state.activeTab === "keymap" && isMod);
    el.classList.toggle("selected", state.activeTab === "keymap" && state.selectedMat === k.mat);
    el.classList.toggle("pressed-live", state.activeTab === "lab" && state.lab.pressedMats.has(k.mat));
    el.classList.toggle("tested-ok", state.activeTab === "lab" && state.lab.mode === "live" && state.lab.testedMats.has(k.mat));

    if (showFnCheat) {
      const fnHw = (state.matrix[1][String(k.mat)] || k.fn1_hw || "00000000").toLowerCase();
      sub.textContent = fnHw !== "00000000" ? describeHwCode(fnHw) : "";
    } else if (state.activeTab === "keymap") {
      if (state.activeLayer === 1 && curHw !== "00000000") {
        sub.textContent = describeHwCode(curHw);
      } else if (isMod) {
        sub.textContent = describeHwCode(curHw);
      } else {
        sub.textContent = "";
      }
    } else if (state.activeTab === "lab" && state.lab.mode === "heatmap") {
      const cnt = state.lab.counts.get(k.mat) || 0;
      sub.textContent = cnt > 0 ? `${cnt}x` : "";
    } else {
      sub.textContent = "";
    }
  }
}

function onKeyInteract(k, isMouseDown) {
  if (state.activeTab === "lighting") {
    state.rippleCenter = { x: k.x + k.w / 2, y: k.y + k.h / 2 };
    state.rippleTime = performance.now();
    return;
  }
  if (state.activeTab === "perkey") {
    if (isMouseDown) {
      if (state.paintTool === "brush" || state.paintTool === "eraser") {
        pushPerKeyUndo();
      }
      state.isPainting = true;
    }
    applyPaintTool(k.mat);
    return;
  }
  if (state.activeTab === "keymap") {
    state.selectedMat = k.mat;
    renderKeyboardLabels();
    renderKeymapInspector();
  }
}

// ------------------------------------------------------------------
// Lighting State Helpers & Real-time 60fps RGB Canvas Simulator
// ------------------------------------------------------------------
function getModeMeta(hw) {
  return state.lightingModes.find((m) => m.hw === hw) || state.lightingModes[0] || {
    hw,
    idx: 0,
    has_light: true,
    has_speed: true,
    has_color: true,
    has_rainbow: true,
    rainbow_only: false,
  };
}

function getModeData(hw) {
  const key = String(hw);
  if (!state.lighting.modes) state.lighting.modes = {};
  let md = state.lighting.modes[key];
  if (!md) {
    const meta = getModeMeta(hw);
    md = {
      hw,
      brightness: hw === 0 ? 0 : 4,
      speed: 3,
      colorful: Boolean(meta.rainbow_only || meta.has_rainbow),
      color_slot: 0,
      palette: cloneDefaultPalette(),
    };
    state.lighting.modes[key] = md;
  }
  if (!Array.isArray(md.palette) || md.palette.length < 7) {
    const base = cloneDefaultPalette();
    if (Array.isArray(md.palette)) {
      for (let i = 0; i < Math.min(7, md.palette.length); i++) {
        if (Array.isArray(md.palette[i]) && md.palette[i].length === 3) {
          base[i] = [...md.palette[i]];
        }
      }
    }
    md.palette = base;
  }
  if (md.color_slot === undefined || md.color_slot === null) {
    md.color_slot = 0;
  }
  return md;
}

function getActiveModeData() {
  return getModeData(state.lighting.active_hw);
}

function mergeLightingState(incoming) {
  if (!incoming || typeof incoming !== "object") return;
  if (incoming.active_hw !== undefined) state.lighting.active_hw = incoming.active_hw;
  if (incoming.game_group !== undefined) state.lighting.game_group = incoming.game_group;
  if (incoming.settings) {
    state.lighting.settings = { ...(state.lighting.settings || {}), ...incoming.settings };
  }
  if (incoming.modes && typeof incoming.modes === "object") {
    if (!state.lighting.modes) state.lighting.modes = {};
    for (const [k, m] of Object.entries(incoming.modes)) {
      const prev = state.lighting.modes[k] || {};
      state.lighting.modes[k] = {
        ...prev,
        ...m,
        palette: Array.isArray(m.palette) ? m.palette : (prev.palette || cloneDefaultPalette()),
      };
    }
  }
}

function heatmapColor(ratio) {
  if (ratio <= 0) return [0, 0, 0];
  // 0 -> deep blue (230), 0.4 -> cyan (185), 0.7 -> amber (40), 1.0 -> magenta/red (335)
  const hue = ratio < 0.5 ? 230 - ratio * 110 : 120 - (ratio - 0.5) * 260;
  return hslToRgb(hue, 0.92, 0.54);
}

function startRgbLoop() {
  const tick = (now) => {
    const isLab = state.activeTab === "lab";
    const showPerKey = !isLab && (state.activeTab === "perkey" || state.lighting.active_hw === 21);
    const hw = state.lighting.active_hw;
    const meta = getModeMeta(hw);
    const md = getActiveModeData();
    const rawBri = md.brightness ?? 4;
    const bri = hw === 0 && !showPerKey ? 0 : rawBri / 4;
    const spd = 0.45 + (md.speed ?? 2) * 0.42;
    const tSec = (now * 0.001) * spd;
    const activeSlot = Math.max(0, Math.min(6, md.color_slot ?? state.selectedPaletteSlot ?? 0));
    const baseColor = (md.palette && md.palette[activeSlot]) || [255, 0, 0];
    const isColorful = Boolean(meta.rainbow_only || md.colorful);
    const selfBri = (getModeData(21).brightness ?? 4) / 4;

    let maxHeat = 1;
    if (isLab && state.lab.mode === "heatmap") {
      for (const c of state.lab.counts.values()) {
        if (c > maxHeat) maxHeat = c;
      }
    }

    for (const k of state.keys) {
      const el = state.keyEls.get(k.mat);
      if (!el) continue;
      let rgb = [0, 0, 0];

      if (isLab) {
        if (state.lab.mode === "fn") {
          const fnHw = (state.matrix[1][String(k.mat)] || k.fn1_hw || "00000000").toLowerCase();
          if (k.id === "K83") rgb = [168, 85, 247]; // FN key itself
          else if (fnHw !== "00000000") rgb = [34, 211, 238];
          else rgb = [0, 0, 0];
        } else if (state.lab.mode === "heatmap") {
          const c = state.lab.counts.get(k.mat) || 0;
          rgb = c > 0 ? heatmapColor(c / maxHeat) : [0, 0, 0];
        } else {
          // Live tester mode
          if (state.lab.pressedMats.has(k.mat)) {
            rgb = [34, 211, 238];
          } else if (state.lab.chatter.has(k.mat)) {
            const pulse = 0.55 + 0.45 * Math.sin(now * 0.01);
            rgb = [Math.round(239 * pulse), Math.round(68 * pulse), Math.round(68 * pulse)];
          } else if (state.lab.testedMats.has(k.mat)) {
            rgb = [16, 185, 129];
          } else {
            rgb = [0, 0, 0];
          }
        }
      } else if (showPerKey) {
        const raw = state.perKey[String(k.mat)] || [0, 0, 0];
        const scale = state.activeTab === "perkey" ? 1 : selfBri;
        rgb = [Math.round(raw[0] * scale), Math.round(raw[1] * scale), Math.round(raw[2] * scale)];
      } else if (hw === 0 || bri <= 0) {
        rgb = [0, 0, 0];
      } else {
        const nx = (k.x + k.w * 0.5) / 18.25;
        const ny = (k.y + k.h * 0.5) / 6.25;
        let factor = 1;
        let col = isColorful ? hslToRgb((nx * 240 + tSec * 75) % 360, 0.9, 0.56) : baseColor;

        switch (hw) {
          case 1:
            col = isColorful ? hslToRgb(nx * 320, 0.88, 0.55) : baseColor;
            break;
          case 2:
            factor = 0.15 + 0.85 * (0.5 + 0.5 * Math.sin(tSec * 2.2));
            col = isColorful ? hslToRgb((tSec * 40) % 360, 0.9, 0.55) : baseColor;
            break;
          case 3:
            col = hslToRgb((nx * 360 - tSec * 90) % 360, 0.92, 0.55);
            break;
          case 5:
          case 8: {
            const seed = (k.mat * 37.3) % 100;
            const pulse = Math.pow(0.5 + 0.5 * Math.sin(tSec * 2.8 + seed), 4);
            factor = 0.08 + 0.92 * pulse;
            if (isColorful) col = hslToRgb((seed * 7 + tSec * 30) % 360, 0.92, 0.58);
            break;
          }
          case 6:
          case 18: {
            const ang = Math.atan2(ny - 0.5, nx - 0.5) * (180 / Math.PI);
            if (isColorful) {
              col = hslToRgb((ang + tSec * 120) % 360, 0.9, 0.55);
            } else {
              const sweep = 0.5 + 0.5 * Math.sin(((ang + tSec * 140) * Math.PI) / 180);
              factor = 0.2 + 0.8 * sweep;
              col = baseColor;
            }
            break;
          }
          case 15: {
            const ang = Math.atan2(ny - 0.5, nx - 0.5) * (180 / Math.PI);
            col = hslToRgb((ang + tSec * 120) % 360, 0.9, 0.55);
            break;
          }
          case 7:
          case 4:
          case 12: {
            if (state.rippleCenter) {
              const dt = (now - state.rippleTime) * 0.001;
              const dist = Math.hypot(k.x - state.rippleCenter.x, k.y - state.rippleCenter.y);
              const wave = Math.max(0, 1 - Math.abs(dist - dt * 14) * 0.55) * Math.max(0, 1 - dt * 0.55);
              factor = 0.12 + 0.88 * wave;
            } else {
              const dist = Math.hypot(nx - 0.5, ny - 0.5);
              factor = 0.25 + 0.75 * (0.5 + 0.5 * Math.sin(dist * 12 - tSec * 4));
            }
            break;
          }
          case 13: {
            const waveY = 0.5 + 0.35 * Math.sin(nx * 6 - tSec * 3.5);
            factor = Math.max(0.12, 1 - Math.abs(ny - waveY) * 2.2);
            break;
          }
          case 16:
            col = hslToRgb((ny * 260 - tSec * 110) % 360, 0.92, 0.55);
            break;
          case 17: {
            const dist = Math.hypot(nx - 0.5, ny - 0.5);
            col = hslToRgb((dist * 340 - tSec * 100) % 360, 0.9, 0.56);
            break;
          }
          default:
            col = isColorful
              ? hslToRgb(((nx + ny * 0.5) * 280 - tSec * 85) % 360, 0.9, 0.55)
              : baseColor;
            factor = 0.3 + 0.7 * (0.5 + 0.5 * Math.sin(nx * 8 - tSec * 3.2));
            break;
        }
        const scale = factor * bri;
        rgb = [Math.round(col[0] * scale), Math.round(col[1] * scale), Math.round(col[2] * scale)];
      }

      const sum = rgb[0] + rgb[1] + rgb[2];
      if (sum > 18) {
        el.style.setProperty("--key-glow", `rgba(${rgb[0]},${rgb[1]},${rgb[2]},0.62)`);
        el.style.setProperty("--key-tint", `rgba(${rgb[0]},${rgb[1]},${rgb[2]},0.28)`);
        el.style.setProperty("--key-text", `rgb(${Math.min(255, rgb[0] + 115)},${Math.min(255, rgb[1] + 115)},${Math.min(255, rgb[2] + 115)})`);
      } else {
        el.style.setProperty("--key-glow", "transparent");
        el.style.setProperty("--key-tint", "transparent");
        el.style.setProperty("--key-text", "#7e879e");
      }
    }
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

// ------------------------------------------------------------------
// Status & Device Sync
// ------------------------------------------------------------------
function renderStatus() {
  const st = state.status;
  const dot = $("#statusDot");
  const txt = $("#statusText");
  const fw = $("#fwText");
  const batChip = $("#batteryChip");

  dot.className = "status-dot";
  if (!st.connected) {
    dot.classList.add("offline");
    txt.textContent = t("conn_offline");
    fw.textContent = "AULA F87 TK";
    batChip.classList.add("hidden");
  } else if (!st.online) {
    dot.classList.add("sleep");
    txt.textContent = t("conn_sleep");
    fw.textContent = st.fw_version || "—";
    batChip.classList.add("hidden");
  } else {
    dot.classList.add("online");
    txt.textContent = st.mode === "wired" ? t("conn_wired") : t("conn_wireless");
    fw.textContent = `${st.vid}:${st.pid} · FW ${st.fw_version}`;
    if (st.battery !== null && st.battery !== undefined) {
      batChip.classList.remove("hidden");
      const fill = $("#batteryFill");
      if (st.charging) {
        $("#batteryText").textContent = state.lang === "tr" ? "Şarj" : "Charging";
        fill.classList.add("charging");
        fill.style.width = "100%";
        batChip.title = state.lang === "tr"
          ? `USB şarjı aktif (son ölçüm: %${st.battery} — klavye donanımı şarj sırasında canlı % güncellemez, tam dolunca %100 gösterir)`
          : `USB charging active (last reading: ${st.battery}% — keyboard firmware freezes live % while charging and reports 100% when full)`;
      } else if (st.charge_full) {
        $("#batteryText").textContent = "100%";
        fill.classList.remove("charging");
        fill.style.width = "100%";
        fill.style.background = "var(--ok)";
        batChip.title = state.lang === "tr" ? "Pil tam dolu (%100)" : "Battery fully charged (100%)";
      } else {
        $("#batteryText").textContent = `${st.battery}%`;
        fill.classList.remove("charging");
        fill.style.width = `${st.battery}%`;
        fill.style.background = st.battery <= 20 ? "var(--danger)" : st.battery <= 45 ? "var(--warn)" : "var(--ok)";
        batChip.title = state.lang === "tr" ? `Pil seviyesi: %${st.battery}` : `Battery level: ${st.battery}%`;
      }
    } else {
      batChip.classList.add("hidden");
    }
  }

  // Update Auto-Switch badge in stage toolbar
  const badge = $("#autoSwitchBadge");
  const ws = state.watcherStatus;
  if (ws && ws.enabled && !ws.locked) {
    badge.classList.remove("hidden");
    badge.textContent = ws.active_rule_exe
      ? `${state.lang === "tr" ? "Oto" : "Auto"}: ${ws.active_rule_exe}`
      : (state.lang === "tr" ? "Oto-Profil Aktif" : "Auto-Profile On");
  } else {
    badge.classList.add("hidden");
  }
  updateMacroByteMeter();
}

function renderLogs(logs) {
  if (!logs) return;
  const box = $("#logConsole");
  box.replaceChildren();
  if (!logs.length) {
    const line = createEl("div", "log-line");
    line.appendChild(createEl("span", "log-ts", "—"));
    line.appendChild(createEl("span", "", state.lang === "tr" ? "Henüz günlük kaydı yok." : "No log entries yet."));
    box.appendChild(line);
    return;
  }
  const safeLevels = new Set(["info", "warn", "err"]);
  for (const l of logs.slice().reverse()) {
    const line = createEl("div", "log-line");
    line.appendChild(createEl("span", "log-ts", `[${l.ts || ""}]`));
    const lvl = safeLevels.has(l.level) ? l.level : "info";
    line.appendChild(createEl("span", `log-lvl-${lvl}`, l.msg || ""));
    box.appendChild(line);
  }
}

function getDeviceSignature(st) {
  if (!st || !st.connected || !st.online) return null;
  return `${st.mode}|${st.vid}|${st.pid}|${st.fw_version}`;
}

async function pollStatus() {
  try {
    const st = await api("/api/status");
    const wasOnline = state.status.online;
    const prevSig = state.deviceSig;
    const nextSig = getDeviceSignature(st);
    state.status = st;
    if (st.watcher) {
      state.watcherStatus = st.watcher;
      updateWatcherLiveLabels();
    }
    renderStatus();
    renderLogs(st.logs);
    if ((!wasOnline && st.online) || (st.online && prevSig && nextSig !== prevSig)) {
      await syncFromDevice(true, { preserveDirty: state.hasSynced });
    }
  } catch {
    state.status = { connected: false, online: false };
    renderStatus();
  }
}

function hasPendingLightingChanges() {
  const lq = state.lq;
  return (
    lq.dirtyActiveHw !== null ||
    Object.keys(lq.dirtyModePatches).length > 0 ||
    lq.dirtyPaletteHws.size > 0 ||
    lq.dirtySettings !== null ||
    lq.dirtyGameGroup !== null
  );
}

async function syncFromDevice(silent = false, { preserveDirty = false } = {}) {
  if (state.syncing) return;
  state.syncing = true;
  const btn = $("#btnSync");
  btn.classList.add("spinning");
  try {
    const data = await api("/api/device/sync");
    state.status = data.status;
    state.deviceSig = getDeviceSignature(data.status);
    state.hasSynced = true;
    if (data.watcher) state.watcherStatus = data.watcher;

    if (!preserveDirty || (!state.lq.inFlight && !hasPendingLightingChanges())) {
      state.lighting = data.lighting;
      const activeMd = getActiveModeData();
      state.selectedPaletteSlot = activeMd.color_slot ?? 0;
      state.activeSceneGroup = data.lighting?.game_group ?? 0;
    }
    if (!preserveDirty || !state.dirty.perkey) {
      state.perKey = data.per_key || {};
      state.sceneCache[state.activeSceneGroup] = clonePerKey(state.perKey);
      if (!preserveDirty) state.dirty.perkey = false;
    }
    if (!preserveDirty || !state.dirty.matrix0) {
      state.matrix[0] = data.matrix_l0 || {};
      if (!preserveDirty) state.dirty.matrix0 = false;
    }
    if (!preserveDirty || !state.dirty.matrix1) {
      state.matrix[1] = data.matrix_l1 || {};
      if (!preserveDirty) state.dirty.matrix1 = false;
    }

    renderStatus();
    renderLogs(data.logs);
    renderLightingPanel();
    renderSceneDeck();
    renderQuickModes();
    renderSettingsSelects();
    renderKeyboardLabels();
    renderKeymapInspector();
    renderModifiedKeysList();
    if (!silent) toast(state.lang === "tr" ? "Klavye durumu senkronize edildi." : "Synced from keyboard.", "ok");
  } catch (err) {
    if (!silent) toast(err.message, "err");
  } finally {
    state.syncing = false;
    btn.classList.remove("spinning");
  }
}

// ------------------------------------------------------------------
// TAB 1: Lighting Controls & Serialized Write Queue
// ------------------------------------------------------------------
function renderEffectsGrid() {
  const grid = $("#effectsGrid");
  grid.replaceChildren();
  const activeHw = state.lighting.active_hw;

  for (const m of state.lightingModes) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = `effect-card ${m.hw === activeHw ? "active" : ""}`;

    btn.appendChild(createEl("span", "effect-dot"));
    btn.appendChild(createEl("span", "effect-name", m[state.lang]));

    btn.addEventListener("click", () => {
      selectLightingEffect(m.hw);
    });
    grid.appendChild(btn);
  }

  const cur = state.lightingModes.find((m) => m.hw === activeHw);
  $("#activeEffectLabel").textContent = cur ? cur[state.lang] : "—";
}

function selectLightingEffect(hw, { forceFlush = false, notify = false } = {}) {
  state.activeBuiltinModeId = null;
  state.lighting.active_hw = hw;
  const nextMd = getActiveModeData();
  state.selectedPaletteSlot = nextMd.color_slot ?? 0;
  renderLightingPanel();
  renderQuickModes();
  queueLightingPatch({ active_hw: hw }, { debounceMs: 140, forceFlush, notify });
}

function renderLightingPanel() {
  renderEffectsGrid();
  const hw = state.lighting.active_hw;
  const meta = getModeMeta(hw);
  const md = getActiveModeData();

  $("#grpBrightness").classList.toggle("disabled", !meta.has_light);
  $("#grpSpeed").classList.toggle("disabled", !meta.has_speed);
  $("#grpColorful").classList.toggle("disabled", !meta.has_rainbow || Boolean(meta.rainbow_only));
  $("#grpPalette").classList.toggle("disabled", !meta.has_color || Boolean(meta.rainbow_only));

  const briVal = md.brightness ?? 4;
  $("#sliderBrightness").value = String(briVal);
  syncSlider($("#sliderBrightness"));
  $("#valBrightness").textContent = `${Math.round((briVal / 4) * 100)}%`;

  const spdVal = md.speed ?? 3;
  $("#sliderSpeed").value = String(spdVal);
  syncSlider($("#sliderSpeed"));
  $("#valSpeed").textContent = String(spdVal + 1);

  $("#chkColorful").checked = Boolean(meta.rainbow_only || md.colorful);

  const activeSlot = Math.max(0, Math.min(6, state.selectedPaletteSlot ?? md.color_slot ?? 0));
  state.selectedPaletteSlot = activeSlot;

  const bar = $("#paletteBar");
  bar.replaceChildren();
  const pal = md.palette || cloneDefaultPalette();
  for (let i = 0; i < 7; i++) {
    const col = pal[i] || state.defaultPalette[i] || [255, 255, 255];
    const slot = document.createElement("button");
    slot.type = "button";
    slot.className = `palette-slot ${i === activeSlot ? "active" : ""}`;
    slot.style.background = rgbToHex(col);
    slot.title = `#${i + 1} ${rgbToHex(col).toUpperCase()}`;
    slot.addEventListener("click", () => {
      state.selectedPaletteSlot = i;
      md.color_slot = i;
      if (!meta.rainbow_only) {
        md.colorful = false;
      }
      renderLightingPanel();
      if (!meta.rainbow_only && meta.has_color) {
        queueLightingPatch(
          { active_hw: hw, modePatch: { [String(hw)]: { colorful: false, color_slot: i } } },
          { debounceMs: 140 }
        );
      }
    });
    bar.appendChild(slot);
  }

  const selCol = pal[activeSlot] || [255, 0, 0];
  const hex = rgbToHex(selCol);
  $("#mainColorPicker").value = hex;
  $("#valColorHex").textContent = hex.toUpperCase();
}

function cancelLightingDebounce() {
  if (state.lq.timer !== null) {
    clearTimeout(state.lq.timer);
    state.lq.timer = null;
  }
}

function queueLightingPatch(patch, { debounceMs = 220, forceFlush = false, notify = false } = {}) {
  const lq = state.lq;
  lq.seq += 1;

  if (patch.active_hw !== undefined) {
    lq.dirtyActiveHw = patch.active_hw;
  }
  if (patch.modePatch) {
    for (const [hwStr, fields] of Object.entries(patch.modePatch)) {
      lq.dirtyModePatches[hwStr] = { ...(lq.dirtyModePatches[hwStr] || {}), ...fields };
    }
  }
  if (patch.paletteHw !== undefined && patch.paletteHw !== null) {
    lq.dirtyPaletteHws.add(Number(patch.paletteHw));
  }
  if (patch.settings) {
    lq.dirtySettings = { ...(lq.dirtySettings || {}), ...patch.settings };
  }
  if (patch.game_group !== undefined) {
    lq.dirtyGameGroup = patch.game_group;
  }
  if (notify) {
    lq.notifyOnFlush = true;
  }

  if (forceFlush) {
    cancelLightingDebounce();
    flushLightingQueue();
    return;
  }

  if (!state.autoApply) return;
  cancelLightingDebounce();
  lq.timer = setTimeout(() => {
    lq.timer = null;
    flushLightingQueue();
  }, debounceMs);
}

async function flushLightingQueue() {
  const lq = state.lq;
  if (lq.inFlight) return;
  if (!hasPendingLightingChanges()) return;

  const shouldNotify = lq.notifyOnFlush;
  if (!state.hasSynced || !state.status.online) {
    lq.notifyOnFlush = false;
    if (shouldNotify) toast(t("sync_required"), "err");
    return;
  }

  const payload = {};
  if (lq.dirtyActiveHw !== null) {
    payload.active_hw = lq.dirtyActiveHw;
    lq.dirtyActiveHw = null;
  }
  if (Object.keys(lq.dirtyModePatches).length > 0) {
    payload.modes = lq.dirtyModePatches;
    lq.dirtyModePatches = {};
  }
  if (lq.dirtyPaletteHws.size > 0) {
    payload.write_palette = true;
    if (!payload.modes) payload.modes = {};
    for (const hw of lq.dirtyPaletteHws) {
      const key = String(hw);
      const md = getModeData(hw);
      payload.modes[key] = {
        ...(payload.modes[key] || {}),
        palette: md.palette.map((c) => [...c]),
      };
    }
    lq.dirtyPaletteHws.clear();
  } else {
    payload.write_palette = false;
  }
  if (lq.dirtySettings !== null) {
    payload.settings = lq.dirtySettings;
    lq.dirtySettings = null;
  }
  if (lq.dirtyGameGroup !== null) {
    payload.game_group = lq.dirtyGameGroup;
    lq.dirtyGameGroup = null;
  }
  lq.notifyOnFlush = false;

  const reqSeq = lq.seq;
  lq.inFlight = true;
  try {
    const res = await api("/api/device/lighting", {
      method: "POST",
      body: JSON.stringify(payload),
    });
    if (res.lighting && reqSeq === lq.seq) {
      mergeLightingState(res.lighting);
      renderLightingPanel();
      renderSettingsSelects();
    }
    renderLogs(res.logs);
    if (shouldNotify) {
      toast(
        payload.settings && payload.active_hw === undefined && !payload.modes
          ? (state.lang === "tr" ? "Donanım ayarları kaydedildi!" : "Hardware settings saved!")
          : (state.lang === "tr" ? "Aydınlatma klavyeye uygulandı!" : "Lighting applied!"),
        "ok"
      );
    }
  } catch (err) {
    toast(err.message, "err");
  } finally {
    lq.inFlight = false;
    if (hasPendingLightingChanges() && (state.autoApply || lq.notifyOnFlush)) {
      cancelLightingDebounce();
      lq.timer = setTimeout(() => {
        lq.timer = null;
        flushLightingQueue();
      }, 60);
    }
  }
}

// ------------------------------------------------------------------
// TAB 2: Five-Scene RGB Deck & Design Studio
// ------------------------------------------------------------------
function buildSceneStripGradient(colorMap) {
  if (!colorMap || !state.keys.length) return "linear-gradient(90deg, #1f2437, #2b324a)";
  const buckets = Array.from({ length: 6 }, () => [0, 0, 0, 0]);
  for (const k of state.keys) {
    const rgb = colorMap[String(k.mat)];
    if (!rgb || (rgb[0] + rgb[1] + rgb[2] < 10)) continue;
    const b = Math.min(5, Math.floor((k.x / 18.25) * 6));
    buckets[b][0] += rgb[0];
    buckets[b][1] += rgb[1];
    buckets[b][2] += rgb[2];
    buckets[b][3] += 1;
  }
  const stops = buckets.map((b) => (b[3] > 0 ? rgbToHex([b[0] / b[3], b[1] / b[3], b[2] / b[3]]) : "#1a1e2d"));
  return `linear-gradient(90deg, ${stops.join(", ")})`;
}

function renderSceneDeck() {
  const grid = $("#sceneDeckGrid");
  if (!grid) return;
  grid.replaceChildren();
  state.sceneCache[state.activeSceneGroup] = clonePerKey(state.perKey);

  for (let g = 0; g < 5; g++) {
    const card = document.createElement("button");
    card.type = "button";
    card.className = `scene-card ${g === state.activeSceneGroup ? "active" : ""}`;

    const top = createEl("div", "scene-card-top");
    top.appendChild(createEl("span", "scene-slot-badge", `S${g + 1}`));
    if (state.lighting.active_hw === 21 && (state.lighting.game_group ?? 0) === g) {
      top.appendChild(createEl("span", "scene-slot-badge", state.lang === "tr" ? "AKTİF" : "LIVE"));
    }
    card.appendChild(top);
    card.appendChild(createEl("div", "scene-name", state.sceneNames[g] || `Sahne ${g + 1}`));

    const strip = createEl("div", "scene-strip");
    strip.style.background = buildSceneStripGradient(state.sceneCache[g]);
    card.appendChild(strip);

    card.addEventListener("click", () => selectSceneGroup(g));
    grid.appendChild(card);
  }

  const label = $("#btnApplyPerKeyLabel");
  if (label) {
    const sName = state.sceneNames[state.activeSceneGroup] || `S${state.activeSceneGroup + 1}`;
    label.textContent = state.lang === "tr"
      ? `Sahne ${state.activeSceneGroup + 1} (${sName}) → Klavyeye Kaydet`
      : `Save Scene ${state.activeSceneGroup + 1} (${sName}) to Keyboard`;
  }
}

async function selectSceneGroup(group, { activateOnDevice = false } = {}) {
  state.sceneCache[state.activeSceneGroup] = clonePerKey(state.perKey);
  state.activeSceneGroup = group;
  state.perKeyUndo = [];
  state.perKeyRedo = [];
  updatePerKeyUndoButtons();

  if (activateOnDevice && state.hasSynced && state.status.online) {
    try {
      const res = await api("/api/device/perkey/activate", {
        method: "POST",
        body: JSON.stringify({ group }),
      });
      if (res.lighting) mergeLightingState(res.lighting);
      if (res.colors) {
        state.perKey = res.colors;
        state.sceneCache[group] = clonePerKey(res.colors);
      }
      state.dirty.perkey = false;
      renderLightingPanel();
      renderSceneDeck();
      renderLogs(res.logs);
      toast(
        state.lang === "tr"
          ? `Sahne ${group + 1} (${state.sceneNames[group]}) aktifleştirildi!`
          : `Scene ${group + 1} (${state.sceneNames[group]}) activated!`,
        "ok"
      );
      return;
    } catch (err) {
      toast(err.message, "err");
    }
  }

  if (state.sceneCache[group]) {
    state.perKey = clonePerKey(state.sceneCache[group]);
    renderSceneDeck();
  } else if (state.hasSynced && state.status.online) {
    try {
      const res = await api(`/api/device/perkey?group=${group}`);
      state.perKey = res.colors || {};
      state.sceneCache[group] = clonePerKey(state.perKey);
      renderSceneDeck();
      renderLogs(res.logs);
    } catch (err) {
      toast(err.message, "err");
    }
  } else {
    state.perKey = {};
    renderSceneDeck();
  }
}

function pushPerKeyUndo() {
  state.perKeyUndo.push(clonePerKey(state.perKey));
  if (state.perKeyUndo.length > 30) state.perKeyUndo.shift();
  state.perKeyRedo = [];
  updatePerKeyUndoButtons();
}

function updatePerKeyUndoButtons() {
  const u = $("#btnPerKeyUndo");
  const r = $("#btnPerKeyRedo");
  if (u) u.disabled = state.perKeyUndo.length === 0;
  if (r) r.disabled = state.perKeyRedo.length === 0;
}

function undoPerKey() {
  if (!state.perKeyUndo.length) return;
  state.perKeyRedo.push(clonePerKey(state.perKey));
  state.perKey = state.perKeyUndo.pop();
  state.dirty.perkey = true;
  updatePerKeyUndoButtons();
  renderSceneDeck();
}

function redoPerKey() {
  if (!state.perKeyRedo.length) return;
  state.perKeyUndo.push(clonePerKey(state.perKey));
  state.perKey = state.perKeyRedo.pop();
  state.dirty.perkey = true;
  updatePerKeyUndoButtons();
  renderSceneDeck();
}

function findMirrorKeyMat(mat) {
  const k = state.keys.find((x) => x.mat === mat);
  if (!k) return null;
  const centerX = k.x + k.w * 0.5;
  // Mirror across the main alpha/chassis center (7.5u)
  const targetX = 15.0 - centerX;
  let best = null;
  let bestDist = 1.6;
  for (const other of state.keys) {
    if (other.mat === mat) continue;
    if (Math.abs(other.y - k.y) > 0.35) continue;
    const ox = other.x + other.w * 0.5;
    const dist = Math.abs(ox - targetX);
    if (dist < bestDist) {
      bestDist = dist;
      best = other.mat;
    }
  }
  return best;
}

const PERKEY_PRESETS = [
  {
    id: "fps",
    tr: "FPS / WASD",
    en: "FPS / WASD",
    desc_tr: "WASD, Esc, Oklar ve sayı sırası vurgulu",
    desc_en: "Highlighted WASD, Esc, Arrows & number row",
    grad: "linear-gradient(90deg, #ef4444, #f59e0b, #22d3ee)",
    build: (keys) => {
      const out = {};
      const wasd = new Set(["K33", "K50", "K51", "K52"]);
      const arrows = new Set(["K76", "K85", "K86", "K87"]);
      const nums = new Set(["K15", "K16", "K17", "K18", "K19"]);
      for (const k of keys) {
        if (wasd.has(k.id)) out[k.mat] = [255, 35, 70];
        else if (k.id === "K1") out[k.mat] = [255, 160, 0];
        else if (arrows.has(k.id)) out[k.mat] = [0, 220, 255];
        else if (nums.has(k.id)) out[k.mat] = [160, 90, 255];
        else if (k.id === "K81" || k.id === "K64" || k.id === "K78") out[k.mat] = [30, 120, 255];
        else out[k.mat] = [14, 18, 35];
      }
      return out;
    },
  },
  {
    id: "cyberpunk",
    tr: "Cyberpunk Neon",
    en: "Cyberpunk Neon",
    desc_tr: "Camgöbeği → Macenta yatay geçiş",
    desc_en: "Cyan to Magenta horizontal gradient",
    grad: "linear-gradient(90deg, #22d3ee, #6366f1, #ec4899)",
    build: (keys) => {
      const out = {};
      for (const k of keys) {
        const p = k.x / 18.25;
        out[k.mat] = [
          Math.round(34 + p * 215),
          Math.round(211 * (1 - p) + 40 * p),
          Math.round(238 * (1 - p) + 165 * p),
        ];
      }
      return out;
    },
  },
  {
    id: "sunset",
    tr: "Gün Batımı",
    en: "Warm Sunset",
    desc_tr: "Altın, mercan ve derin mor tonları",
    desc_en: "Amber, coral and deep violet",
    grad: "linear-gradient(90deg, #f59e0b, #f43f5e, #7c3aed)",
    build: (keys) => {
      const out = {};
      for (const k of keys) {
        const p = k.x / 18.25;
        out[k.mat] = hslToRgb(35 - p * 95, 0.95, 0.52);
      }
      return out;
    },
  },
  {
    id: "aurora",
    tr: "Kuzey Işıkları",
    en: "Aurora Borealis",
    desc_tr: "Zümrüt yeşili, turkuaz ve safir",
    desc_en: "Emerald, turquoise and sapphire",
    grad: "linear-gradient(90deg, #10b981, #06b6d4, #6366f1)",
    build: (keys) => {
      const out = {};
      for (const k of keys) {
        const p = (k.x / 18.25) * 0.75 + (k.y / 6.25) * 0.25;
        out[k.mat] = hslToRgb(145 + p * 115, 0.9, 0.5);
      }
      return out;
    },
  },
  {
    id: "ice",
    tr: "Buz Beyazı",
    en: "Arctic Ice",
    desc_tr: "Minimalist çalışma masası aydınlatması",
    desc_en: "Minimalist clean desk glow",
    grad: "linear-gradient(90deg, #e0f2fe, #7dd3fc, #bae6fd)",
    build: (keys) => {
      const out = {};
      for (const k of keys) {
        out[k.mat] = k.y === 0 || k.x > 15 ? [90, 190, 255] : [200, 232, 255];
      }
      return out;
    },
  },
  {
    id: "moba",
    tr: "MOBA (QWER)",
    en: "MOBA (QWER)",
    desc_tr: "QWER, DF, 1-6 yetenek ve eşya tuşları",
    desc_en: "QWER, DF, 1-6 abilities & items",
    grad: "linear-gradient(90deg, #a855f7, #38bdf8, #10b981)",
    build: (keys) => {
      const out = {};
      const qwer = new Set(["K32", "K33", "K34", "K35"]);
      const df = new Set(["K52", "K53"]);
      const items = new Set(["K15", "K16", "K17", "K18", "K19", "K20"]);
      for (const k of keys) {
        if (qwer.has(k.id)) out[k.mat] = [180, 70, 255];
        else if (df.has(k.id)) out[k.mat] = [255, 200, 0];
        else if (items.has(k.id)) out[k.mat] = [0, 230, 160];
        else if (k.id === "K81" || k.id === "K69") out[k.mat] = [40, 170, 255];
        else out[k.mat] = [0, 0, 0];
      }
      return out;
    },
  },
];

function applyPaintTool(mat) {
  const key = String(mat);
  if (state.paintTool === "brush") {
    state.perKey[key] = [...state.brushColor];
    if (state.mirrorPaint) {
      const m2 = findMirrorKeyMat(mat);
      if (m2 !== null) state.perKey[String(m2)] = [...state.brushColor];
    }
    state.dirty.perkey = true;
    renderSceneDeck();
  } else if (state.paintTool === "eraser") {
    state.perKey[key] = [0, 0, 0];
    if (state.mirrorPaint) {
      const m2 = findMirrorKeyMat(mat);
      if (m2 !== null) state.perKey[String(m2)] = [0, 0, 0];
    }
    state.dirty.perkey = true;
    renderSceneDeck();
  } else if (state.paintTool === "eyedropper") {
    const picked = state.perKey[key] || [0, 0, 0];
    state.brushColor = [...picked];
    const hex = rgbToHex(picked);
    $("#perkeyColorPicker").value = hex;
    $("#perkeyHex").textContent = hex.toUpperCase();
    state.paintTool = "brush";
    $$(".tool-btn[data-tool]").forEach((b) => b.classList.toggle("active", b.dataset.tool === "brush"));
  }
}

function paintZone(zone) {
  pushPerKeyUndo();
  const wasd = new Set(["K33", "K50", "K51", "K52"]);
  const arrows = new Set(["K76", "K85", "K86", "K87"]);
  const mods = new Set(["K1", "K27", "K31", "K49", "K64", "K75", "K78", "K79", "K80", "K81", "K82", "K83", "K84", "K77", "K63"]);
  for (const k of state.keys) {
    let match = false;
    if (zone === "wasd") match = wasd.has(k.id);
    else if (zone === "frow") match = k.y === 0 && k.x >= 1.5 && k.x < 15;
    else if (zone === "nums") match = Math.abs(k.y - 1.25) < 0.1 && k.x >= 1 && k.x <= 10.5;
    else if (zone === "arrows") match = arrows.has(k.id);
    else if (zone === "mods") match = mods.has(k.id);
    else if (zone === "alphas") match = k.hid >= 0x04 && k.hid <= 0x1D;
    if (match) state.perKey[String(k.mat)] = [...state.brushColor];
  }
  state.dirty.perkey = true;
  renderSceneDeck();
}

function applySpatialGradient() {
  pushPerKeyUndo();
  const colA = hexToRgb($("#gradColorA").value);
  const colB = hexToRgb($("#gradColorB").value);
  const deg = parseInt($("#sliderGradAngle").value, 10) || 0;
  const rad = (deg * Math.PI) / 180;
  const dx = Math.cos(rad);
  const dy = Math.sin(rad);

  const projs = state.keys.map((k) => ((k.x + k.w * 0.5) / 18.25 - 0.5) * dx + ((k.y + k.h * 0.5) / 6.25 - 0.5) * dy);
  const minP = Math.min(...projs);
  const maxP = Math.max(...projs);
  const span = Math.max(0.001, maxP - minP);

  state.keys.forEach((k, idx) => {
    const p = (projs[idx] - minP) / span;
    state.perKey[String(k.mat)] = [
      Math.round(colA[0] + (colB[0] - colA[0]) * p),
      Math.round(colA[1] + (colB[1] - colA[1]) * p),
      Math.round(colA[2] + (colB[2] - colA[2]) * p),
    ];
  });
  state.dirty.perkey = true;
  renderSceneDeck();
}

function renderPerKeyPresets() {
  const grid = $("#perkeyPresets");
  grid.replaceChildren();
  for (const p of PERKEY_PRESETS) {
    const card = document.createElement("button");
    card.type = "button";
    card.className = "preset-card";
    const preview = createEl("div", "preset-preview");
    preview.style.background = p.grad;
    card.appendChild(preview);
    card.appendChild(createEl("div", "preset-title", p[state.lang]));
    card.appendChild(createEl("div", "preset-desc", p[`desc_${state.lang}`]));

    card.addEventListener("click", () => {
      pushPerKeyUndo();
      const map = p.build(state.keys);
      state.perKey = {};
      for (const [m, rgb] of Object.entries(map)) state.perKey[String(m)] = rgb;
      state.dirty.perkey = true;
      renderSceneDeck();
      toast(`${p[state.lang]} ${state.lang === "tr" ? "önizlendi — kaydetmek için uygula" : "previewed — click Save"}`, "info");
    });
    grid.appendChild(card);
  }
}

// ------------------------------------------------------------------
// TAB 3: Keymap Editor
// ------------------------------------------------------------------
function renderKeymapInspector() {
  const empty = $("#keymapInspectorEmpty");
  const body = $("#keymapInspectorBody");
  if (state.selectedMat === null) {
    empty.classList.remove("hidden");
    body.classList.add("hidden");
    $("#selectedKeyBadge").textContent = "—";
    return;
  }
  const k = state.keys.find((x) => x.mat === state.selectedMat);
  if (!k) return;

  empty.classList.add("hidden");
  body.classList.remove("hidden");
  $("#selectedKeyBadge").textContent = `${k[state.keycapLayout]} · #${k.mat}`;

  const defHw = (state.activeLayer === 0 ? k.default_hw : k.fn1_hw).toLowerCase();
  const curHw = (state.matrix[state.activeLayer][String(k.mat)] || defHw).toLowerCase();
  $("#currentBindingLabel").textContent = describeHwCode(curHw);

  const selM = $("#selectBindMacro");
  selM.replaceChildren();
  if (state.macros.length) {
    state.macros.forEach((m, idx) => {
      const opt = document.createElement("option");
      opt.value = String(idx);
      opt.textContent = m.name;
      selM.appendChild(opt);
    });
  } else {
    const opt = document.createElement("option");
    opt.value = "";
    opt.textContent = `(${state.lang === "tr" ? "Makro yok" : "No macros"})`;
    selM.appendChild(opt);
  }

  renderBindCategoryPane();
}

function renderBindCategoryPane() {
  const cat = state.activeBindCat;
  $$("#bindCategoryTabs .subtab").forEach((b) => b.classList.toggle("active", b.dataset.cat === cat));
  $("#bindPane-key").classList.toggle("active", cat === "key");
  $("#bindPane-macro").classList.toggle("active", cat === "macro");
  const isActionList = !["key", "macro"].includes(cat);
  $("#bindPane-actions").classList.toggle("active", isActionList);

  if (isActionList) {
    const list = state.specialActions[cat] || [];
    const grid = $("#actionListGrid");
    grid.replaceChildren();
    for (const item of list) {
      const btn = createEl("button", "action-item", item[state.lang]);
      btn.type = "button";
      btn.addEventListener("click", () => assignHwToSelectedKey(item.hw));
      grid.appendChild(btn);
    }
  }
}

function markLayerDirty(layer) {
  if (layer === 0) state.dirty.matrix0 = true;
  else state.dirty.matrix1 = true;
}

function assignHwToSelectedKey(hwHex) {
  if (state.selectedMat === null) return;
  state.matrix[state.activeLayer][String(state.selectedMat)] = hwHex.toLowerCase().padStart(8, "0");
  markLayerDirty(state.activeLayer);
  renderKeyboardLabels();
  renderKeymapInspector();
  renderModifiedKeysList();
}

function renderModifiedKeysList() {
  const list = $("#modifiedKeysList");
  list.replaceChildren();
  const mods = [];
  for (const k of state.keys) {
    const defHw = (state.activeLayer === 0 ? k.default_hw : k.fn1_hw).toLowerCase();
    const curHw = (state.matrix[state.activeLayer][String(k.mat)] || defHw).toLowerCase();
    if (curHw !== defHw) {
      mods.push({ k, curHw });
    }
  }

  if (!mods.length) {
    const empty = createEl("div", "empty-state", t("no_modifications"));
    empty.style.padding = "24px 12px";
    list.appendChild(empty);
    return;
  }

  for (const { k, curHw } of mods) {
    const row = createEl("div", "mod-entry");
    const left = document.createElement("div");
    left.appendChild(createEl("span", "mod-entry-key", k[state.keycapLayout]));
    left.appendChild(createEl("span", "mod-entry-arrow", " → "));
    left.appendChild(createEl("span", "", describeHwCode(curHw)));
    row.appendChild(left);

    const delBtn = createEl("button", "step-del", "✕");
    delBtn.type = "button";
    delBtn.title = state.lang === "tr" ? "Sıfırla" : "Reset";
    delBtn.addEventListener("click", () => {
      const defHw = (state.activeLayer === 0 ? k.default_hw : k.fn1_hw).toLowerCase();
      state.matrix[state.activeLayer][String(k.mat)] = defHw;
      markLayerDirty(state.activeLayer);
      renderKeyboardLabels();
      renderKeymapInspector();
      renderModifiedKeysList();
    });
    row.appendChild(delBtn);
    list.appendChild(row);
  }
}

// ------------------------------------------------------------------
// TAB 4: Macro Studio (Text-to-Macro, Mouse Actions, Byte Meter, Reorder)
// ------------------------------------------------------------------
function getSelectedMacro() {
  return state.macros.find((m) => m.id === state.selectedMacroId) || null;
}

function estimateMacroBytes(macros) {
  if (!macros || !macros.length) return 0;
  let total = macros.length * 4;
  for (const m of macros) {
    const nameLen = Math.min(28, (m.name || "Macro").length);
    total += 1 + nameLen * 2 + (m.actions ? m.actions.length : 0) * 4;
  }
  return total;
}

function updateMacroByteMeter() {
  const meter = $("#macroByteMeter");
  if (!meter) return;
  const used = estimateMacroBytes(state.macros);
  const limit = state.status.mode === "wired" ? state.macroLimits.wired : state.macroLimits.wireless;
  meter.textContent = `${used} / ${limit} B`;
  meter.classList.toggle("warn", used > limit * 0.8 && used <= limit);
  meter.classList.toggle("danger", used > limit);
}

function charToHidStep(ch, layout) {
  if (ch === " ") return { code: 0x2C, shift: false };
  if (ch === "\n") return { code: 0x28, shift: false };
  if (ch === "\t") return { code: 0x2B, shift: false };
  const low = ch.toLowerCase();
  if (low >= "a" && low <= "z") {
    return { code: 0x04 + (low.charCodeAt(0) - 97), shift: ch !== low };
  }
  if (ch >= "1" && ch <= "9") return { code: 0x1E + (ch.charCodeAt(0) - 49), shift: false };
  if (ch === "0") return { code: 0x27, shift: false };

  if (layout === "tr") {
    const trMap = {
      "ğ": [0x2F, false], "Ğ": [0x2F, true],
      "ü": [0x30, false], "Ü": [0x30, true],
      "ş": [0x33, false], "Ş": [0x33, true],
      "i": [0x34, false], "İ": [0x34, true],
      "ı": [0x0C, false], "I": [0x0C, true],
      "ö": [0x36, false], "Ö": [0x36, true],
      "ç": [0x37, false], "Ç": [0x37, true],
      ".": [0x38, false], ":": [0x38, true],
      ",": [0x31, false], ";": [0x31, true],
      "-": [0x2E, false], "_": [0x2E, true],
      "*": [0x2D, false], "?": [0x2D, true],
      "!": [0x1E, true], "/": [0x24, true], "(": [0x25, true], ")": [0x26, true], "=": [0x27, true],
    };
    if (trMap[ch]) return { code: trMap[ch][0], shift: trMap[ch][1] };
  } else {
    const usMap = {
      "-": [0x2D, false], "_": [0x2D, true], "=": [0x2E, false], "+": [0x2E, true],
      "[": [0x2F, false], "{": [0x2F, true], "]": [0x30, false], "}": [0x30, true],
      "\\": [0x31, false], "|": [0x31, true], ";": [0x33, false], ":": [0x33, true],
      "'": [0x34, false], "\"": [0x34, true], ",": [0x36, false], "<": [0x36, true],
      ".": [0x37, false], ">": [0x37, true], "/": [0x38, false], "?": [0x38, true],
      "!": [0x1E, true], "@": [0x1F, true], "#": [0x20, true], "$": [0x21, true],
      "%": [0x22, true], "^": [0x23, true], "&": [0x24, true], "*": [0x25, true],
      "(": [0x26, true], ")": [0x27, true],
    };
    if (usMap[ch]) return { code: usMap[ch][0], shift: usMap[ch][1] };
  }
  return null;
}

function generateActionsFromText(text) {
  const out = [];
  for (const ch of text) {
    const mapped = charToHidStep(ch, state.keycapLayout);
    if (!mapped) continue;
    if (mapped.shift) out.push({ type: "key", code: 0xE1, down: true, delay: 15 });
    out.push({ type: "key", code: mapped.code, down: true, delay: 20 });
    out.push({ type: "key", code: mapped.code, down: false, delay: 22 });
    if (mapped.shift) out.push({ type: "key", code: 0xE1, down: false, delay: 15 });
  }
  return out;
}

function stopMacroRecording() {
  if (!state.recording) return;
  const m = getSelectedMacro();
  if (m && state.heldMacroKeys.size > 0) {
    for (const hid of state.heldMacroKeys) {
      m.actions.push({ type: "key", code: hid, down: false, delay: 20 });
    }
  }
  state.heldMacroKeys.clear();
  state.recording = false;
  $("#btnRecordMacro").classList.remove("recording");
  $("#recordBtnLabel").textContent = t("start_record");
  renderMacroList();
}

function renderMacroList() {
  const list = $("#macroList");
  list.replaceChildren();
  updateMacroByteMeter();
  if (!state.macros.length) {
    const empty = createEl("div", "empty-state", state.lang === "tr" ? "Makro yok" : "No macros");
    empty.style.padding = "20px";
    list.appendChild(empty);
    renderMacroEditor();
    return;
  }
  if (!state.selectedMacroId || !getSelectedMacro()) {
    state.selectedMacroId = state.macros[0].id;
  }
  for (const m of state.macros) {
    const item = createEl("div", `list-item ${m.id === state.selectedMacroId ? "active" : ""}`);
    item.dataset.macroId = m.id;
    const wrap = document.createElement("div");
    wrap.appendChild(createEl("div", "list-item-title", m.name));
    wrap.appendChild(createEl("div", "list-item-sub", `${(m.actions || []).length} ${state.lang === "tr" ? "adım" : "steps"}`));
    item.appendChild(wrap);
    item.addEventListener("click", () => {
      if (state.recording) stopMacroRecording();
      state.selectedMacroId = m.id;
      renderMacroList();
    });
    list.appendChild(item);
  }
  renderMacroEditor();
}

function renderMacroEditor() {
  const m = getSelectedMacro();
  const box = $("#macroStepsList");
  box.replaceChildren();
  updateMacroByteMeter();
  if (!m) {
    $("#macroNameInput").value = "";
    box.appendChild(createEl("div", "empty-state", t("no_macro_steps")));
    return;
  }
  if (document.activeElement !== $("#macroNameInput")) {
    $("#macroNameInput").value = m.name;
  }
  const actions = m.actions || [];
  if (!actions.length) {
    box.appendChild(createEl("div", "empty-state", t("no_macro_steps")));
    return;
  }

  actions.forEach((act, idx) => {
    const row = createEl("div", "macro-step");
    const keyName = act.type === "mouse"
      ? (MOUSE_CODE_LABELS[act.code]?.[state.lang] || `Mouse 0x${Number(act.code).toString(16)}`)
      : (state.hidKeyNames[String(act.code)] || `0x${Number(act.code).toString(16).toUpperCase()}`);

    row.appendChild(createEl("span", "step-idx", `#${idx + 1}`));

    const dirEl = createEl("span", `step-dir ${act.down ? "down" : "up"}`, act.down ? (state.lang === "tr" ? "↓ BAS" : "↓ DOWN") : (state.lang === "tr" ? "↑ BIRAK" : "↑ UP"));
    dirEl.addEventListener("click", () => {
      act.down = !act.down;
      state.dirty.macros = true;
      renderMacroEditor();
    });
    row.appendChild(dirEl);

    row.appendChild(createEl("span", "mono", keyName));

    const delayWrap = createEl("div", "step-delay-wrap");
    const delayInput = document.createElement("input");
    delayInput.type = "number";
    delayInput.className = "step-delay-input";
    delayInput.min = "0";
    delayInput.max = "60000";
    delayInput.value = String(act.delay ?? 20);
    delayInput.addEventListener("change", (e) => {
      act.delay = Math.max(0, Math.min(60000, parseInt(e.target.value, 10) || 0));
      state.dirty.macros = true;
    });
    delayWrap.appendChild(delayInput);
    const msLabel = createEl("span", "", "ms");
    msLabel.style.color = "var(--text-dim)";
    msLabel.style.fontSize = "11px";
    delayWrap.appendChild(msLabel);
    row.appendChild(delayWrap);

    const moveWrap = createEl("div", "step-move-wrap");
    const upBtn = createEl("button", "step-move-btn", "▲");
    upBtn.type = "button";
    upBtn.disabled = idx === 0;
    upBtn.addEventListener("click", () => {
      if (idx <= 0) return;
      [m.actions[idx - 1], m.actions[idx]] = [m.actions[idx], m.actions[idx - 1]];
      state.dirty.macros = true;
      renderMacroEditor();
    });
    const dnBtn = createEl("button", "step-move-btn", "▼");
    dnBtn.type = "button";
    dnBtn.disabled = idx === actions.length - 1;
    dnBtn.addEventListener("click", () => {
      if (idx >= m.actions.length - 1) return;
      [m.actions[idx + 1], m.actions[idx]] = [m.actions[idx], m.actions[idx + 1]];
      state.dirty.macros = true;
      renderMacroEditor();
    });
    moveWrap.appendChild(upBtn);
    moveWrap.appendChild(dnBtn);
    row.appendChild(moveWrap);

    const delBtn = createEl("button", "step-del", "✕");
    delBtn.type = "button";
    delBtn.title = t("delete");
    delBtn.addEventListener("click", () => {
      m.actions.splice(idx, 1);
      state.dirty.macros = true;
      renderMacroList();
    });
    row.appendChild(delBtn);

    box.appendChild(row);
  });
}

function findAffectedMacroKeys(deletedIdx) {
  const affected = [];
  for (const layer of [0, 1]) {
    const map = state.matrix[layer] || {};
    for (const [matStr, hw] of Object.entries(map)) {
      if (typeof hw === "string" && hw.toLowerCase().startsWith("03") && hw.length === 8) {
        const refIdx = parseInt(hw.slice(6, 8), 16);
        if (refIdx >= deletedIdx) {
          const k = state.keys.find((x) => String(x.mat) === matStr);
          affected.push(`L${layer}:${k ? k[state.keycapLayout] : `#${matStr}`}`);
        }
      }
    }
  }
  return affected;
}

// ------------------------------------------------------------------
// TAB 5: Keyboard Test Lab (NKRO, Chatter, Heatmap, FN1 Guide)
// ------------------------------------------------------------------
function handleLabKeyEvent(e, isDown) {
  // Update Caps/Scroll chassis LEDs globally
  if (typeof e.getModifierState === "function") {
    $("#ledCaps")?.classList.toggle("active", e.getModifierState("CapsLock"));
    $("#ledScroll")?.classList.toggle("active", e.getModifierState("ScrollLock"));
  }

  if (state.activeTab !== "lab") return;
  if ($("#commandPaletteDialog").open || $("#confirmDialog").open || $("#promptDialog").open) return;

  const hid = DOM_CODE_TO_HID[e.code];
  if (!hid) return;
  const k = state.hidToKey.get(hid);
  if (!k) return;

  e.preventDefault();
  const now = performance.now();
  const lab = state.lab;
  const label = k[state.keycapLayout] || k.en;

  if (isDown) {
    if (e.repeat) return;
    lab.pressedMats.add(k.mat);
    lab.testedMats.add(k.mat);
    lab.totalPresses += 1;
    lab.counts.set(k.mat, (lab.counts.get(k.mat) || 0) + 1);
    lab.downTs.set(k.mat, now);
    if (lab.pressedMats.size > lab.maxNkro) {
      lab.maxNkro = lab.pressedMats.size;
    }

    const lastUp = lab.upTs.get(k.mat);
    let bounceMs = null;
    let isChatter = false;
    if (lastUp !== undefined) {
      bounceMs = Math.round(now - lastUp);
      if (bounceMs > 0 && bounceMs < 45) {
        isChatter = true;
        const prev = lab.chatter.get(k.mat) || { count: 0, minMs: bounceMs, label };
        prev.count += 1;
        prev.minMs = Math.min(prev.minMs, bounceMs);
        prev.label = label;
        lab.chatter.set(k.mat, prev);
      }
    }

    lab.events.unshift({
      ts: new Date().toLocaleTimeString(),
      dir: "DOWN",
      label,
      hid: `0x${hid.toString(16).toUpperCase().padStart(2, "0")}`,
      ms: bounceMs,
      chatter: isChatter,
    });
    if (lab.events.length > 35) lab.events.pop();
  } else {
    lab.pressedMats.delete(k.mat);
    lab.upTs.set(k.mat, now);
    const downAt = lab.downTs.get(k.mat);
    const holdMs = downAt !== undefined ? Math.round(now - downAt) : null;
    lab.events.unshift({
      ts: new Date().toLocaleTimeString(),
      dir: "UP",
      label,
      hid: `0x${hid.toString(16).toUpperCase().padStart(2, "0")}`,
      ms: holdMs,
      chatter: false,
    });
    if (lab.events.length > 35) lab.events.pop();
  }

  renderKeyboardLabels();
  renderLabStats();
}

function renderLabStats() {
  const lab = state.lab;
  $("#labTotalPresses").textContent = String(lab.totalPresses);
  $("#labMaxNkro").textContent = String(lab.maxNkro);
  $("#labUniqueKeys").textContent = `${lab.testedMats.size} / ${state.keys.length || 88}`;
  const chatterTotal = Array.from(lab.chatter.values()).reduce((acc, x) => acc + x.count, 0);
  const cEl = $("#labChatterCount");
  cEl.textContent = String(chatterTotal);
  cEl.classList.toggle("danger", chatterTotal > 0);

  const cBox = $("#labChatterList");
  cBox.replaceChildren();
  if (lab.chatter.size === 0) {
    cBox.appendChild(createEl("span", "muted-note", t("no_chatter")));
  } else {
    for (const item of lab.chatter.values()) {
      cBox.appendChild(createEl("span", "chatter-badge", `${item.label}: ${item.count}x (min ${item.minMs}ms)`));
    }
  }

  const stream = $("#labEventStream");
  stream.replaceChildren();
  if (!lab.events.length) {
    const line = createEl("div", "log-line");
    line.appendChild(createEl("span", "log-ts", "—"));
    line.appendChild(createEl("span", "", state.lang === "tr" ? "Test etmek için klavyede herhangi bir tuşa basın…" : "Press any key on your keyboard to begin testing…"));
    stream.appendChild(line);
    return;
  }
  for (const ev of lab.events) {
    const line = createEl("div", "log-line");
    line.appendChild(createEl("span", "log-ts", `[${ev.ts}]`));
    const cls = ev.chatter ? "log-lvl-error" : ev.dir === "DOWN" ? "log-lvl-info" : "log-lvl-warn";
    const extra = ev.dir === "UP" && ev.ms !== null
      ? ` · ${state.lang === "tr" ? "basılı" : "hold"} ${ev.ms}ms`
      : ev.chatter
      ? ` · [CHATTER ${ev.ms}ms]`
      : "";
    line.appendChild(createEl("span", cls, `${ev.dir.padEnd(4)} ${ev.label} (${ev.hid})${extra}`));
    stream.appendChild(line);
  }
}

function resetLab() {
  state.lab.pressedMats.clear();
  state.lab.testedMats.clear();
  state.lab.counts.clear();
  state.lab.downTs.clear();
  state.lab.upTs.clear();
  state.lab.chatter.clear();
  state.lab.maxNkro = 0;
  state.lab.totalPresses = 0;
  state.lab.events = [];
  renderKeyboardLabels();
  renderLabStats();
}

// ------------------------------------------------------------------
// TAB 6: Settings, Profiles & Smart App Auto-Profile Switcher
// ------------------------------------------------------------------
function renderSettingsSelects() {
  const deb = $("#selectDebounce");
  deb.replaceChildren();
  for (const o of state.debounceOptions) {
    const opt = document.createElement("option");
    opt.value = String(o.value);
    opt.textContent = o[state.lang];
    deb.appendChild(opt);
  }
  deb.value = String(state.lighting.settings?.debounce ?? 1);

  const slp = $("#selectSleep");
  slp.replaceChildren();
  for (const o of state.sleepOptions) {
    const opt = document.createElement("option");
    opt.value = String(o.value);
    opt.textContent = o[state.lang];
    slp.appendChild(opt);
  }
  const curSleep = state.lighting.settings?.sleep ?? 4;
  if (!state.sleepOptions.some((o) => o.value === curSleep)) {
    const opt = document.createElement("option");
    opt.value = String(curSleep);
    opt.textContent = `${curSleep * 30}s`;
    slp.appendChild(opt);
  }
  slp.value = String(curSleep);
}

function renderProfiles() {
  const list = $("#profileList");
  list.replaceChildren();
  if (!state.profiles.length) {
    const empty = createEl("div", "empty-state", t("no_profiles"));
    empty.style.padding = "24px";
    list.appendChild(empty);
    renderWatcherProfileDropdowns();
    return;
  }
  for (const p of state.profiles) {
    const row = createEl("div", "list-item");

    const info = document.createElement("div");
    info.appendChild(createEl("div", "list-item-title", p.name));
    info.appendChild(createEl("div", "list-item-sub", p.updated_at || ""));
    row.appendChild(info);

    const actions = createEl("div", "list-item-actions");
    const btnLoad = createEl("button", "btn btn-secondary btn-sm", state.lang === "tr" ? "Uygula" : "Apply");
    btnLoad.type = "button";
    btnLoad.addEventListener("click", (e) => {
      e.stopPropagation();
      applyProfileToDevice(p);
    });

    const btnExp = createEl("button", "btn btn-ghost btn-sm", state.lang === "tr" ? "Dışa Aktar" : "Export");
    btnExp.type = "button";
    btnExp.addEventListener("click", (e) => {
      e.stopPropagation();
      const blob = new Blob([JSON.stringify(p, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `${p.name.replace(/[^a-zA-Z0-9_-]/g, "_")}.aula-profile.json`;
      a.click();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
    });

    const btnDel = createEl("button", "btn btn-danger-ghost btn-sm", "✕");
    btnDel.type = "button";
    btnDel.addEventListener("click", async (e) => {
      e.stopPropagation();
      try {
        const res = await api(`/api/profiles/${encodeURIComponent(p.id)}`, { method: "DELETE" });
        state.profiles = res.profiles || [];
        renderProfiles();
        toast(state.lang === "tr" ? "Profil silindi." : "Profile deleted.", "info");
      } catch (err) {
        toast(err.message, "err");
      }
    });

    actions.appendChild(btnLoad);
    actions.appendChild(btnExp);
    actions.appendChild(btnDel);
    row.appendChild(actions);
    list.appendChild(row);
  }
  renderWatcherProfileDropdowns();
}

function updateWatcherLiveLabels() {
  const ws = state.watcherStatus || {};
  const exeEl = $("#watcherCurrentExe");
  if (exeEl) exeEl.textContent = ws.current_exe || "—";
  const pill = $("#watcherActiveRulePill");
  if (pill) {
    if (ws.active_rule_exe) {
      pill.classList.remove("hidden");
      pill.textContent = `${state.lang === "tr" ? "Aktif Kural" : "Active"}: ${ws.active_rule_exe}`;
    } else {
      pill.classList.add("hidden");
    }
  }
}

function renderQuickModes() {
  const strip = $("#quickModesStrip");
  if (!strip) return;
  strip.replaceChildren();

  for (const mode of state.builtinModes) {
    const btn = document.createElement("button");
    btn.type = "button";
    const isAct = state.activeBuiltinModeId === mode.id;
    btn.className = `quick-mode-btn ${isAct ? "active" : ""} ${state.applyingBuiltinMode ? "busy" : ""}`;
    btn.style.setProperty("--mode-accent", mode.accent || "#ff5a1f");
    btn.title = mode[`desc_${state.lang}`] || mode.name;

    const iconWrap = createEl("span", "quick-mode-icon");
    iconWrap.appendChild(createModeSvg(mode.id));
    btn.appendChild(iconWrap);
    const meta = createEl("div", "quick-mode-meta");
    meta.appendChild(createEl("span", "quick-mode-name", mode[state.lang] || mode.name));
    meta.appendChild(createEl("span", "quick-mode-specs", mode[`specs_${state.lang}`] || ""));
    btn.appendChild(meta);

    btn.addEventListener("click", () => applyBuiltinMode(mode));
    strip.appendChild(btn);
  }
}

async function applyBuiltinMode(mode) {
  if (state.applyingBuiltinMode) return;
  if (!guardSynced()) return;
  cancelLightingDebounce();
  state.applyingBuiltinMode = true;
  renderQuickModes();
  try {
    const res = await api("/api/device/apply-profile", {
      method: "POST",
      body: JSON.stringify(mode),
    });
    state.activeBuiltinModeId = mode.id;
    if (res.status) state.status = res.status;
    if (res.lighting) state.lighting = res.lighting;
    if (res.per_key) {
      state.perKey = res.per_key;
      state.activeSceneGroup = res.lighting?.game_group ?? 0;
      state.sceneCache[state.activeSceneGroup] = clonePerKey(res.per_key);
    }
    state.dirty.perkey = false;
    state.selectedPaletteSlot = getActiveModeData().color_slot ?? 0;

    renderStatus();
    renderLogs(res.logs);
    renderLightingPanel();
    renderSceneDeck();
    renderSettingsSelects();
    toast(
      `${mode[state.lang] || mode.name} ${state.lang === "tr" ? "aktif" : "activated"} (${mode[`specs_${state.lang}`] || ""})`,
      "ok"
    );
  } catch (err) {
    toast(err.message, "err");
    await syncFromDevice(true);
  } finally {
    state.applyingBuiltinMode = false;
    renderQuickModes();
  }
}

function renderWatcherProfileDropdowns() {
  const defSel = $("#selectWatcherDefault");
  const ruleSel = $("#selectRuleProfile");
  if (!defSel || !ruleSel) return;

  const populateOptions = (sel, includeNone) => {
    sel.replaceChildren();
    if (includeNone) {
      const noneOpt = document.createElement("option");
      noneOpt.value = "";
      noneOpt.textContent = state.lang === "tr" ? "(Yok — Değiştirme)" : "(None — Keep current)";
      sel.appendChild(noneOpt);
    }
    if (state.builtinModes.length) {
      const grp = document.createElement("optgroup");
      grp.label = state.lang === "tr" ? "Hazır Modlar" : "Built-in Modes";
      for (const bm of state.builtinModes) {
        const opt = document.createElement("option");
        opt.value = bm.id;
        opt.textContent = bm[state.lang] || bm.name;
        grp.appendChild(opt);
      }
      sel.appendChild(grp);
    }
    if (state.profiles.length) {
      const grp = document.createElement("optgroup");
      grp.label = state.lang === "tr" ? "Yerel Profiller" : "Custom Profiles";
      for (const p of state.profiles) {
        const opt = document.createElement("option");
        opt.value = p.id;
        opt.textContent = p.name;
        grp.appendChild(opt);
      }
      sel.appendChild(grp);
    }
  };

  populateOptions(defSel, true);
  populateOptions(ruleSel, false);
  defSel.value = state.autoSwitch.default_profile_id || "";
}

function renderWatcherRunningApps() {
  const sel = $("#selectRunningApp");
  if (!sel) return;
  sel.replaceChildren();
  const placeholder = document.createElement("option");
  placeholder.value = "";
  placeholder.textContent = state.lang === "tr" ? "Çalışan uygulamadan seç…" : "Pick running app…";
  sel.appendChild(placeholder);
  for (const app of state.runningApps) {
    const opt = document.createElement("option");
    opt.value = app.exe;
    opt.textContent = `${app.exe} — ${app.title.slice(0, 26)}`;
    sel.appendChild(opt);
  }
}

function renderWatcherPanel() {
  const chkEn = $("#chkWatcherEnabled");
  const chkLk = $("#chkWatcherLocked");
  if (chkEn) chkEn.checked = Boolean(state.autoSwitch.enabled);
  if (chkLk) chkLk.checked = Boolean(state.autoSwitch.locked);
  updateWatcherLiveLabels();
  renderWatcherProfileDropdowns();
  renderWatcherRunningApps();

  const list = $("#appRuleList");
  if (!list) return;
  list.replaceChildren();
  const rules = state.autoSwitch.rules || [];
  if (!rules.length) {
    const empty = createEl("div", "empty-state", t("no_rules"));
    empty.style.padding = "18px";
    list.appendChild(empty);
    return;
  }

  for (const r of rules) {
    const prof = state.profiles.find((p) => p.id === r.profile_id)
      || state.builtinModes.find((b) => b.id === r.profile_id);
    const profLabel = prof ? (prof[state.lang] || prof.name) : r.profile_id;
    const row = createEl("div", "list-item");
    const info = document.createElement("div");
    info.appendChild(createEl("div", "list-item-title mono", r.exe));
    const modeTag = r.lighting_only
      ? (state.lang === "tr" ? "Hızlı Işık" : "Fast Lighting")
      : (state.lang === "tr" ? "Tam Profil" : "Full Profile");
    info.appendChild(createEl("div", "list-item-sub", `→ ${profLabel} · ${modeTag}`));
    row.appendChild(info);

    const actions = createEl("div", "list-item-actions");
    const btnToggle = createEl(
      "button",
      `btn btn-sm ${r.enabled ? "btn-secondary" : "btn-ghost"}`,
      r.enabled ? (state.lang === "tr" ? "Aktif" : "On") : (state.lang === "tr" ? "Pasif" : "Off")
    );
    btnToggle.type = "button";
    btnToggle.addEventListener("click", async () => {
      r.enabled = !r.enabled;
      await saveWatcherConfig({ rules: state.autoSwitch.rules });
    });

    const btnDel = createEl("button", "btn btn-danger-ghost btn-sm", "✕");
    btnDel.type = "button";
    btnDel.addEventListener("click", async () => {
      const next = state.autoSwitch.rules.filter((x) => x.id !== r.id);
      await saveWatcherConfig({ rules: next });
    });

    actions.appendChild(btnToggle);
    actions.appendChild(btnDel);
    row.appendChild(actions);
    list.appendChild(row);
  }
}

async function refreshWatcherPanel() {
  try {
    const res = await api("/api/watcher/status");
    if (res.watcher) state.watcherStatus = res.watcher;
    if (res.auto_switch) state.autoSwitch = res.auto_switch;
    if (Array.isArray(res.running_apps)) state.runningApps = res.running_apps;
    renderWatcherPanel();
    renderStatus();
  } catch {
    // Ignore background poll error
  }
}

async function saveWatcherConfig(patch) {
  try {
    const res = await api("/api/watcher/config", {
      method: "POST",
      body: JSON.stringify(patch),
    });
    if (res.auto_switch) state.autoSwitch = res.auto_switch;
    if (res.watcher) state.watcherStatus = res.watcher;
    renderWatcherPanel();
    renderStatus();
  } catch (err) {
    toast(err.message, "err");
  }
}

async function applyProfileToDevice(p) {
  if (!guardSynced()) return;
  cancelLightingDebounce();
  try {
    const res = await api("/api/device/apply-profile", {
      method: "POST",
      body: JSON.stringify(p),
    });
    if (res.status) state.status = res.status;
    if (res.lighting) state.lighting = res.lighting;
    if (res.per_key) {
      state.perKey = res.per_key;
      state.activeSceneGroup = res.lighting?.game_group ?? 0;
      state.sceneCache[state.activeSceneGroup] = clonePerKey(res.per_key);
    }
    if (res.matrix_l0) state.matrix[0] = res.matrix_l0;
    if (res.matrix_l1) state.matrix[1] = res.matrix_l1;
    if (Array.isArray(res.macros)) state.macros = res.macros;
    state.dirty.perkey = false;
    state.dirty.matrix0 = false;
    state.dirty.matrix1 = false;
    state.dirty.macros = false;
    state.selectedPaletteSlot = getActiveModeData().color_slot ?? 0;

    renderStatus();
    renderLogs(res.logs);
    renderLightingPanel();
    renderSceneDeck();
    renderSettingsSelects();
    renderKeyboardLabels();
    renderKeymapInspector();
    renderModifiedKeysList();
    renderMacroList();
    toast(`${p.name} ${state.lang === "tr" ? "klavyeye uygulandı!" : "applied to keyboard!"}`, "ok");
  } catch (err) {
    toast(err.message, "err");
    await syncFromDevice(true);
  }
}

// ------------------------------------------------------------------
// Spotlight Command Palette (Ctrl+K)
// ------------------------------------------------------------------
function buildCommandRegistry() {
  const cmds = [];
  const isTr = state.lang === "tr";

  // 0. Built-in Quick Modes (Gaming, Coding, Night, Eco, Studio)
  for (const bm of state.builtinModes) {
    cmds.push({
      title: `${isTr ? "Mod" : "Mode"}: ${bm[state.lang] || bm.name} — ${bm[`specs_${state.lang}`] || ""}`,
      keywords: `mode mod profil profile ${bm.tr} ${bm.en} ${bm.desc_tr} ${bm.desc_en} fps dev gaming coding oyun kodlama gece eco`,
      cat: isTr ? "Hızlı Mod" : "Quick Mode",
      run: () => applyBuiltinMode(bm),
    });
  }

  // 1. Lighting effects
  for (const m of state.lightingModes) {
    cmds.push({
      title: `${isTr ? "Efekt" : "Effect"}: ${m[state.lang]}`,
      keywords: `${m.tr} ${m.en} light effect isik efekt rgb`,
      cat: isTr ? "Efekt" : "Effect",
      run: () => {
        switchTab("lighting");
        selectLightingEffect(m.hw, { forceFlush: true, notify: true });
      },
    });
  }

  // 2. Quick Brightness presets
  const briPresets = [
    { val: 0, tr: "Parlaklık %0 (Karanlık)", en: "Brightness 0% (Dark)" },
    { val: 1, tr: "Gece Modu (Parlaklık %25)", en: "Night Mode (Brightness 25%)" },
    { val: 2, tr: "Parlaklık %50", en: "Brightness 50%" },
    { val: 4, tr: "Maksimum Parlaklık (%100)", en: "Max Brightness (100%)" },
  ];
  for (const bp of briPresets) {
    cmds.push({
      title: bp[state.lang],
      keywords: `${bp.tr} ${bp.en} night gece parlaklik brightness`,
      cat: isTr ? "Hızlı" : "Quick",
      run: () => {
        const hw = state.lighting.active_hw;
        const md = getActiveModeData();
        md.brightness = bp.val;
        renderLightingPanel();
        queueLightingPatch({ active_hw: hw, modePatch: { [String(hw)]: { brightness: bp.val } } }, { forceFlush: true, notify: true });
      },
    });
  }

  // 3. Five-Scene RGB Deck
  for (let g = 0; g < 5; g++) {
    const sName = state.sceneNames[g] || `S${g + 1}`;
    cmds.push({
      title: `${isTr ? "RGB Sahne" : "RGB Scene"} ${g + 1}: ${sName}`,
      keywords: `scene sahne slot ${g + 1} ${sName} perkey`,
      cat: "Deck",
      run: () => {
        switchTab("perkey");
        selectSceneGroup(g, { activateOnDevice: true });
      },
    });
  }

  // 4. Saved Profiles
  for (const p of state.profiles) {
    cmds.push({
      title: `${isTr ? "Profil Uygula" : "Apply Profile"}: ${p.name}`,
      keywords: `profile profil ${p.name}`,
      cat: isTr ? "Profil" : "Profile",
      run: () => applyProfileToDevice(p),
    });
  }

  // 5. Tabs & System actions
  const tabDefs = [
    ["lighting", "tab_lighting", "aydınlatma lighting rgb"],
    ["perkey", "tab_perkey", "tuş bazlı perkey paint boya sahne"],
    ["keymap", "tab_keymap", "tuş atama keymap remap fn"],
    ["macros", "tab_macros", "makro macro record"],
    ["lab", "tab_lab", "test lab nkro chatter heatmap fn1"],
    ["settings", "tab_settings", "ayarlar settings profile watcher"],
  ];
  for (const [id, i18nKey, kw] of tabDefs) {
    cmds.push({
      title: `${isTr ? "Sekmeye Git" : "Go to"}: ${t(i18nKey)}`,
      keywords: kw,
      cat: isTr ? "Gezinme" : "Navigate",
      run: () => switchTab(id),
    });
  }

  cmds.push({
    title: isTr ? "Klavyeden Oku / Yenile (Sync)" : "Sync from Keyboard",
    keywords: "sync refresh oku yenile",
    cat: isTr ? "Sistem" : "System",
    run: () => syncFromDevice(false, { preserveDirty: false }),
  });

  cmds.push({
    title: state.autoSwitch.enabled
      ? (isTr ? "Akıllı Oto-Profili Kapat" : "Disable Smart Auto-Profile")
      : (isTr ? "Akıllı Oto-Profili Aç" : "Enable Smart Auto-Profile"),
    keywords: "auto profile watcher otomatik gecis",
    cat: isTr ? "Sistem" : "System",
    run: () => saveWatcherConfig({ enabled: !state.autoSwitch.enabled }),
  });

  return cmds;
}

function openCommandPalette() {
  const dlg = $("#commandPaletteDialog");
  const inp = $("#cmdSearchInput");
  inp.placeholder = state.lang === "tr"
    ? "Komut, efekt, sahne veya profil ara… (Esc ile kapat)"
    : "Search commands, effects, scenes or profiles… (Esc to close)";
  inp.value = "";
  state.cmdSelectedIdx = 0;
  renderCommandResults("");
  if (!dlg.open) dlg.showModal();
  inp.focus();
}

function renderCommandResults(query) {
  const q = query.trim().toLowerCase();
  const all = buildCommandRegistry();
  const filtered = q
    ? all.filter((c) => `${c.title} ${c.keywords}`.toLowerCase().includes(q))
    : all.slice(0, 14);

  state.cmdItems = filtered.slice(0, 18);
  state.cmdSelectedIdx = Math.min(state.cmdSelectedIdx, Math.max(0, state.cmdItems.length - 1));

  const box = $("#cmdResultsList");
  box.replaceChildren();
  if (!state.cmdItems.length) {
    box.appendChild(createEl("div", "empty-state", state.lang === "tr" ? "Eşleşen komut bulunamadı." : "No matching commands."));
    return;
  }

  state.cmdItems.forEach((cmd, idx) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = `cmd-item ${idx === state.cmdSelectedIdx ? "selected" : ""}`;
    btn.appendChild(createEl("span", "cmd-item-title", cmd.title));
    btn.appendChild(createEl("span", "cmd-item-cat", cmd.cat));
    btn.addEventListener("click", () => {
      $("#commandPaletteDialog").close();
      cmd.run();
    });
    box.appendChild(btn);
  });
}

// ------------------------------------------------------------------
// Event Wiring & Bootstrap
// ------------------------------------------------------------------
function initSwatches() {
  const build = (container, onPick) => {
    container.replaceChildren();
    for (const hex of QUICK_SWATCHES) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "swatch";
      b.style.background = hex;
      b.addEventListener("click", () => onPick(hex));
      container.appendChild(b);
    }
  };
  build($("#quickSwatches"), (hex) => {
    const hw = state.lighting.active_hw;
    const meta = getModeMeta(hw);
    if (meta.rainbow_only || !meta.has_color) return;
    const md = getActiveModeData();
    const slot = state.selectedPaletteSlot;
    md.palette[slot] = hexToRgb(hex);
    md.color_slot = slot;
    md.colorful = false;
    renderLightingPanel();
    queueLightingPatch(
      {
        active_hw: hw,
        modePatch: { [String(hw)]: { colorful: false, color_slot: slot } },
        paletteHw: hw,
      },
      { debounceMs: 220 }
    );
  });
  build($("#perkeySwatches"), (hex) => {
    state.brushColor = hexToRgb(hex);
    $("#perkeyColorPicker").value = hex;
    $("#perkeyHex").textContent = hex.toUpperCase();
  });
}

function wireEvents() {
  // Navigation tabs
  $$(".nav-item").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });

  // Light-dismiss fallback for browsers without native <dialog closedby="any">
  attachLightDismissFallback($("#commandPaletteDialog"));
  attachLightDismissFallback($("#confirmDialog"));
  attachLightDismissFallback($("#promptDialog"));

  // Command Palette trigger + Ctrl+K global shortcut
  $("#btnCommandPalette").addEventListener("click", openCommandPalette);
  $("#cmdSearchInput").addEventListener("input", (e) => {
    state.cmdSelectedIdx = 0;
    renderCommandResults(e.target.value);
  });
  $("#cmdSearchInput").addEventListener("keydown", (e) => {
    if (e.key === "ArrowDown") {
      e.preventDefault();
      if (state.cmdItems.length) {
        state.cmdSelectedIdx = (state.cmdSelectedIdx + 1) % state.cmdItems.length;
        renderCommandResults(e.target.value);
      }
    } else if (e.key === "ArrowUp") {
      e.preventDefault();
      if (state.cmdItems.length) {
        state.cmdSelectedIdx = (state.cmdSelectedIdx - 1 + state.cmdItems.length) % state.cmdItems.length;
        renderCommandResults(e.target.value);
      }
    } else if (e.key === "Enter") {
      e.preventDefault();
      const chosen = state.cmdItems[state.cmdSelectedIdx];
      if (chosen) {
        $("#commandPaletteDialog").close();
        chosen.run();
      }
    }
  });
  // (Dialog light-dismiss handled declaratively via closedby="any" + attachLightDismissFallback)

  window.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k" && !state.recording && document.activeElement !== $("#keyCaptureBox")) {
      e.preventDefault();
      openCommandPalette();
      return;
    }
    if (state.activeTab === "perkey" && !["INPUT", "TEXTAREA", "SELECT"].includes(document.activeElement?.tagName)) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "z") {
        e.preventDefault();
        undoPerKey();
        return;
      }
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "y") {
        e.preventDefault();
        redoPerKey();
        return;
      }
    }
    handleLabKeyEvent(e, true);
  });

  window.addEventListener("keyup", (e) => {
    handleLabKeyEvent(e, false);
  });

  // Language & Keycap layout
  $("#langTr").addEventListener("click", () => { state.lang = "tr"; applyTranslations(); api("/api/prefs", { method: "POST", body: JSON.stringify({ lang: "tr" }) }).catch(() => {}); });
  $("#langEn").addEventListener("click", () => { state.lang = "en"; applyTranslations(); api("/api/prefs", { method: "POST", body: JSON.stringify({ lang: "en" }) }).catch(() => {}); });
  $("#layoutTr").addEventListener("click", () => { state.keycapLayout = "tr"; applyTranslations(); api("/api/prefs", { method: "POST", body: JSON.stringify({ keycap_layout: "tr" }) }).catch(() => {}); });
  $("#layoutEn").addEventListener("click", () => { state.keycapLayout = "en"; applyTranslations(); api("/api/prefs", { method: "POST", body: JSON.stringify({ keycap_layout: "en" }) }).catch(() => {}); });
  $("#btnSync").addEventListener("click", () => syncFromDevice(false, { preserveDirty: false }));

  // Lighting controls
  $("#chkAutoApply").addEventListener("change", (e) => {
    state.autoApply = e.target.checked;
    if (!state.autoApply) cancelLightingDebounce();
    api("/api/prefs", { method: "POST", body: JSON.stringify({ auto_apply: state.autoApply }) }).catch(() => {});
  });

  $("#sliderBrightness").addEventListener("input", (e) => {
    syncSlider(e.target);
    const hw = state.lighting.active_hw;
    const md = getActiveModeData();
    const val = parseInt(e.target.value, 10);
    md.brightness = val;
    $("#valBrightness").textContent = `${Math.round((val / 4) * 100)}%`;
    queueLightingPatch({ active_hw: hw, modePatch: { [String(hw)]: { brightness: val } } }, { debounceMs: 200 });
  });

  $("#sliderSpeed").addEventListener("input", (e) => {
    syncSlider(e.target);
    const hw = state.lighting.active_hw;
    const md = getActiveModeData();
    const val = parseInt(e.target.value, 10);
    md.speed = val;
    $("#valSpeed").textContent = String(val + 1);
    queueLightingPatch({ active_hw: hw, modePatch: { [String(hw)]: { speed: val } } }, { debounceMs: 200 });
  });

  $("#chkColorful").addEventListener("change", (e) => {
    const hw = state.lighting.active_hw;
    const meta = getModeMeta(hw);
    if (meta.rainbow_only || !meta.has_rainbow) return;
    const md = getActiveModeData();
    md.colorful = e.target.checked;
    const patch = md.colorful
      ? { colorful: true }
      : { colorful: false, color_slot: md.color_slot ?? state.selectedPaletteSlot ?? 0 };
    queueLightingPatch({ active_hw: hw, modePatch: { [String(hw)]: patch } }, { debounceMs: 140 });
  });

  $("#mainColorPicker").addEventListener("input", (e) => {
    const hw = state.lighting.active_hw;
    const meta = getModeMeta(hw);
    if (meta.rainbow_only || !meta.has_color) return;
    const md = getActiveModeData();
    const slot = state.selectedPaletteSlot;
    md.palette[slot] = hexToRgb(e.target.value);
    md.color_slot = slot;
    md.colorful = false;
    $("#chkColorful").checked = false;
    $("#valColorHex").textContent = e.target.value.toUpperCase();
    renderLightingPanel();
    queueLightingPatch(
      { active_hw: hw, modePatch: { [String(hw)]: { colorful: false, color_slot: slot } }, paletteHw: hw },
      { debounceMs: 280 }
    );
  });

  $("#btnApplyLighting").addEventListener("click", () => {
    if (!guardSynced()) return;
    const hw = state.lighting.active_hw;
    const meta = getModeMeta(hw);
    const md = getActiveModeData();
    const modePatch = {};
    if (meta.has_light) modePatch.brightness = md.brightness ?? 4;
    if (meta.has_speed) modePatch.speed = md.speed ?? 3;
    if (meta.has_rainbow && !meta.rainbow_only) modePatch.colorful = Boolean(md.colorful);
    if (meta.has_color && !meta.rainbow_only) modePatch.color_slot = md.color_slot ?? state.selectedPaletteSlot ?? 0;

    queueLightingPatch(
      {
        active_hw: hw,
        modePatch: Object.keys(modePatch).length ? { [String(hw)]: modePatch } : undefined,
        paletteHw: meta.has_color && !meta.rainbow_only ? hw : undefined,
      },
      { forceFlush: true, notify: true }
    );
  });

  // Per-Key RGB Deck & Design Studio
  $("#btnRenameScene").addEventListener("click", async () => {
    const cur = state.sceneNames[state.activeSceneGroup] || `Sahne ${state.activeSceneGroup + 1}`;
    const next = await showPrompt(
      state.lang === "tr" ? `Sahne ${state.activeSceneGroup + 1} Adı` : `Scene ${state.activeSceneGroup + 1} Name`,
      cur,
      24
    );
    if (!next) return;
    const updated = [...state.sceneNames];
    updated[state.activeSceneGroup] = next;
    try {
      const res = await api("/api/scenes", { method: "POST", body: JSON.stringify({ scene_names: updated }) });
      state.sceneNames = res.scene_names;
      renderSceneDeck();
      toast(state.lang === "tr" ? "Sahne adı kaydedildi." : "Scene renamed.", "ok");
    } catch (err) {
      toast(err.message, "err");
    }
  });

  $("#btnActivateScene").addEventListener("click", () => {
    if (!guardSynced()) return;
    selectSceneGroup(state.activeSceneGroup, { activateOnDevice: true });
  });

  $("#btnPerKeyUndo").addEventListener("click", undoPerKey);
  $("#btnPerKeyRedo").addEventListener("click", redoPerKey);
  $("#btnPerKeyMirror").addEventListener("click", () => {
    state.mirrorPaint = !state.mirrorPaint;
    $("#btnPerKeyMirror").classList.toggle("active", state.mirrorPaint);
  });

  $$(".tool-btn[data-tool]").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.paintTool = btn.dataset.tool;
      $$(".tool-btn[data-tool]").forEach((b) => b.classList.toggle("active", b === btn));
    });
  });
  $("#perkeyColorPicker").addEventListener("input", (e) => {
    state.brushColor = hexToRgb(e.target.value);
    $("#perkeyHex").textContent = e.target.value.toUpperCase();
  });
  $("#btnPerKeyFillAll").addEventListener("click", () => {
    pushPerKeyUndo();
    for (const k of state.keys) state.perKey[String(k.mat)] = [...state.brushColor];
    state.dirty.perkey = true;
    renderSceneDeck();
  });
  $("#btnPerKeyClear").addEventListener("click", () => {
    pushPerKeyUndo();
    for (const k of state.keys) state.perKey[String(k.mat)] = [0, 0, 0];
    state.dirty.perkey = true;
    renderSceneDeck();
  });

  $$("#zonePaintChips .zone-chip").forEach((chip) => {
    chip.addEventListener("click", () => paintZone(chip.dataset.zone));
  });
  $("#sliderGradAngle").addEventListener("input", (e) => {
    syncSlider(e.target);
    $("#valGradAngle").textContent = `${e.target.value}°`;
  });
  $("#btnApplyGradient").addEventListener("click", applySpatialGradient);

  $("#btnApplyPerKey").addEventListener("click", async () => {
    if (!guardSynced()) return;
    try {
      const group = state.activeSceneGroup;
      const res = await api("/api/device/perkey", {
        method: "POST",
        body: JSON.stringify({
          colors: state.perKey,
          group,
          activate: true,
          merge: false,
          allow_empty: true,
        }),
      });
      state.lighting.active_hw = 21;
      state.lighting.game_group = group;
      state.sceneCache[group] = clonePerKey(state.perKey);
      state.dirty.perkey = false;
      renderLightingPanel();
      renderSceneDeck();
      renderLogs(res.logs);
      toast(
        state.lang === "tr"
          ? `Sahne ${group + 1} (${state.sceneNames[group]}) klavyeye kaydedildi!`
          : `Scene ${group + 1} (${state.sceneNames[group]}) saved!`,
        "ok"
      );
    } catch (err) {
      toast(err.message, "err");
    }
  });

  // Keymap layer switcher & categories
  $$("#layerSwitchWrap .seg-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.activeLayer = parseInt(btn.dataset.layer, 10);
      $$("#layerSwitchWrap .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
      renderKeyboardLabels();
      renderKeymapInspector();
      renderModifiedKeysList();
    });
  });

  $$("#bindCategoryTabs .subtab").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.activeBindCat = btn.dataset.cat;
      renderBindCategoryPane();
    });
  });

  window.addEventListener("keydown", (e) => {
    if (MOD_CODE_TO_BIT[e.code]) state.heldCaptureMods.add(e.code);
  });
  window.addEventListener("keyup", (e) => {
    if (MOD_CODE_TO_BIT[e.code]) state.heldCaptureMods.delete(e.code);
  });
  window.addEventListener("blur", () => {
    state.heldCaptureMods.clear();
    state.lab.pressedMats.clear();
  });

  $("#keyCaptureBox").addEventListener("keydown", (e) => {
    e.preventDefault();
    e.stopPropagation();
    const hid = DOM_CODE_TO_HID[e.code];
    if (!hid) return;

    let mod = 0;
    for (const code of state.heldCaptureMods) {
      if (code !== e.code && MOD_CODE_TO_BIT[code]) mod |= MOD_CODE_TO_BIT[code];
    }
    if (mod === 0) {
      if (e.ctrlKey && hid !== 0xE0 && hid !== 0xE4) mod |= 0x01;
      if (e.shiftKey && hid !== 0xE1 && hid !== 0xE5) mod |= 0x02;
      if (e.altKey && hid !== 0xE2 && hid !== 0xE6) mod |= 0x04;
      if (e.metaKey && hid !== 0xE3 && hid !== 0xE7) mod |= 0x08;
    }

    let hw;
    if (hid >= 0xE0 && hid <= 0xE7) {
      const bit = 1 << (hid - 0xE0);
      hw = `00${(mod | bit).toString(16).padStart(2, "0")}0000`;
    } else {
      hw = `00${mod.toString(16).padStart(2, "0")}00${hid.toString(16).padStart(2, "0")}`;
    }
    $("#capturePreview").textContent = describeHwCode(hw);
    assignHwToSelectedKey(hw);
  });

  $("#btnAssignCombo").addEventListener("click", () => {
    let mod = 0;
    $$(".mod-chk:checked").forEach((c) => { mod |= parseInt(c.value, 10); });
    const hid = parseInt($("#selectHidKey").value, 10) || 0;
    const hw = `00${mod.toString(16).padStart(2, "0")}00${hid.toString(16).padStart(2, "0")}`;
    assignHwToSelectedKey(hw);
  });

  $("#selectMacroMode").addEventListener("change", (e) => {
    $("#macroRepeatRow").style.display = e.target.value === "1" ? "flex" : "none";
  });

  $("#btnAssignMacro").addEventListener("click", () => {
    const idx = parseInt($("#selectBindMacro").value, 10);
    if (Number.isNaN(idx)) return;
    const mode = parseInt($("#selectMacroMode").value, 10) || 1;
    const rep = mode === 1 ? Math.max(1, Math.min(255, parseInt($("#inputMacroRepeats").value, 10) || 1)) : 1;
    const hw = `03${mode.toString(16).padStart(2, "0")}${rep.toString(16).padStart(2, "0")}${idx.toString(16).padStart(2, "0")}`;
    assignHwToSelectedKey(hw);
  });

  $("#btnResetSingleKey").addEventListener("click", () => {
    if (state.selectedMat === null) return;
    const k = state.keys.find((x) => x.mat === state.selectedMat);
    if (!k) return;
    assignHwToSelectedKey(state.activeLayer === 0 ? k.default_hw : k.fn1_hw);
  });

  $("#btnResetLayer").addEventListener("click", () => {
    for (const k of state.keys) {
      state.matrix[state.activeLayer][String(k.mat)] = (state.activeLayer === 0 ? k.default_hw : k.fn1_hw).toLowerCase();
    }
    markLayerDirty(state.activeLayer);
    renderKeyboardLabels();
    renderKeymapInspector();
    renderModifiedKeysList();
  });

  $("#btnApplyMatrix").addEventListener("click", async () => {
    if (!guardSynced()) return;
    try {
      const layer = state.activeLayer;
      const mapping = state.matrix[layer];
      const hasMacro = Object.values(mapping).some((v) => v && v.startsWith("03"));
      const res = await api("/api/device/matrix", {
        method: "POST",
        body: JSON.stringify({ layer, mapping, sync_macros: hasMacro }),
      });
      if (layer === 0) state.dirty.matrix0 = false;
      else state.dirty.matrix1 = false;
      renderLogs(res.logs);
      toast(state.lang === "tr" ? "Tuş haritası klavyeye kaydedildi!" : "Keymap saved to keyboard!", "ok");
    } catch (err) {
      toast(err.message, "err");
    }
  });

  // Macros
  $("#macroNameInput").addEventListener("input", (e) => {
    const m = getSelectedMacro();
    if (!m) return;
    m.name = e.target.value;
    state.dirty.macros = true;
    const item = $(`#macroList .list-item[data-macro-id="${CSS.escape(m.id)}"] .list-item-title`);
    if (item) item.textContent = m.name || "Makro";
    updateMacroByteMeter();
  });

  $("#btnNewMacro").addEventListener("click", async () => {
    if (state.recording) stopMacroRecording();
    const name = await showPrompt(state.lang === "tr" ? "Yeni Makro Adı" : "New Macro Name", `Makro ${state.macros.length + 1}`, 28);
    if (!name) return;
    try {
      const res = await api("/api/macros", { method: "POST", body: JSON.stringify({ name, actions: [] }) });
      state.macros = res.macros;
      state.selectedMacroId = res.macro.id;
      renderMacroList();
    } catch (err) {
      toast(err.message, "err");
    }
  });

  $("#btnSaveMacro").addEventListener("click", async () => {
    const m = getSelectedMacro();
    if (!m) return;
    if (state.recording) stopMacroRecording();
    m.name = $("#macroNameInput").value.trim() || "Makro";
    try {
      const res = await api("/api/macros", { method: "POST", body: JSON.stringify(m) });
      state.macros = res.macros;
      state.dirty.macros = false;
      renderMacroList();
      renderKeymapInspector();
      toast(state.lang === "tr" ? "Makro kaydedildi." : "Macro saved.", "ok");
    } catch (err) {
      toast(err.message, "err");
    }
  });

  $("#btnDeleteMacro").addEventListener("click", async () => {
    const m = getSelectedMacro();
    if (!m) return;
    if (state.recording) stopMacroRecording();
    const delIdx = state.macros.findIndex((x) => x.id === m.id);
    const affected = findAffectedMacroKeys(delIdx);
    const warnMsg = affected.length
      ? (state.lang === "tr"
        ? `"${m.name}" silinecek. Dikkat: Şu tuşlar bu veya sonraki makrolara bağlı (${affected.join(", ")}). Silme sonrası tuş haritasını güncellemeniz gerekebilir.`
        : `Delete "${m.name}"? Warning: These keys reference this or later macros (${affected.join(", ")}). You may need to update your keymap.`)
      : `${m.name}?`;

    const ok = await showConfirm(t("delete"), warnMsg);
    if (!ok) return;
    try {
      const res = await api(`/api/macros/${encodeURIComponent(m.id)}`, { method: "DELETE" });
      state.macros = res.macros;
      state.selectedMacroId = state.macros[0]?.id || null;
      renderMacroList();
      renderKeyboardLabels();
      renderKeymapInspector();
      renderModifiedKeysList();
    } catch (err) {
      toast(err.message, "err");
    }
  });

  $("#btnRecordMacro").addEventListener("click", () => {
    const m = getSelectedMacro();
    if (!m) return;
    if (state.recording) {
      stopMacroRecording();
    } else {
      state.recording = true;
      state.heldMacroKeys.clear();
      state.lastRecordTs = performance.now();
      $("#btnRecordMacro").classList.add("recording");
      $("#recordBtnLabel").textContent = t("stop_record");
    }
  });

  window.addEventListener("keydown", (e) => {
    if (!state.recording || state.activeTab !== "macros") return;
    const m = getSelectedMacro();
    if (!m) return;
    e.preventDefault();
    if (e.repeat) return;
    const hid = DOM_CODE_TO_HID[e.code];
    if (!hid) return;
    const now = performance.now();
    const delay = Math.min(5000, Math.round(now - state.lastRecordTs));
    state.lastRecordTs = now;
    if (m.actions.length > 0) m.actions[m.actions.length - 1].delay = Math.max(10, delay);
    m.actions.push({ type: "key", code: hid, down: true, delay: 20 });
    state.heldMacroKeys.add(hid);
    state.dirty.macros = true;
    renderMacroList();
  });

  window.addEventListener("keyup", (e) => {
    if (!state.recording || state.activeTab !== "macros") return;
    const m = getSelectedMacro();
    if (!m) return;
    e.preventDefault();
    const hid = DOM_CODE_TO_HID[e.code];
    if (!hid) return;
    const now = performance.now();
    const delay = Math.min(5000, Math.round(now - state.lastRecordTs));
    state.lastRecordTs = now;
    if (m.actions.length > 0) m.actions[m.actions.length - 1].delay = Math.max(10, delay);
    m.actions.push({ type: "key", code: hid, down: false, delay: 20 });
    state.heldMacroKeys.delete(hid);
    state.dirty.macros = true;
    renderMacroList();
  });

  $("#btnAddMacroKey").addEventListener("click", () => {
    const m = getSelectedMacro();
    if (!m) return;
    const hid = parseInt($("#selectMacroAddKey").value, 10) || 0x04;
    m.actions.push({ type: "key", code: hid, down: true, delay: 20 });
    m.actions.push({ type: "key", code: hid, down: false, delay: 20 });
    state.dirty.macros = true;
    renderMacroList();
  });

  $("#btnAddMacroMouseL").addEventListener("click", () => {
    const m = getSelectedMacro();
    if (!m) return;
    m.actions.push({ type: "mouse", code: 1, down: true, delay: 25 });
    m.actions.push({ type: "mouse", code: 1, down: false, delay: 25 });
    state.dirty.macros = true;
    renderMacroList();
  });

  $("#btnAddMacroMouseR").addEventListener("click", () => {
    const m = getSelectedMacro();
    if (!m) return;
    m.actions.push({ type: "mouse", code: 2, down: true, delay: 25 });
    m.actions.push({ type: "mouse", code: 2, down: false, delay: 25 });
    state.dirty.macros = true;
    renderMacroList();
  });

  $("#btnTextToMacro").addEventListener("click", async () => {
    const m = getSelectedMacro();
    if (!m) return;
    const text = await showPrompt(
      state.lang === "tr" ? "Makroya Dönüştürülecek Metin" : "Text to Convert to Macro",
      "gg wp",
      80
    );
    if (!text) return;
    const generated = generateActionsFromText(text);
    if (!generated.length) {
      toast(state.lang === "tr" ? "Dönüştürülebilir karakter bulunamadı." : "No convertible characters found.", "err");
      return;
    }
    m.actions.push(...generated);
    state.dirty.macros = true;
    renderMacroList();
    toast(`${generated.length} ${state.lang === "tr" ? "adım eklendi." : "steps generated."}`, "ok");
  });

  $("#btnNormalizeDelays").addEventListener("click", () => {
    const m = getSelectedMacro();
    if (!m) return;
    m.actions.forEach((a) => { a.delay = 20; });
    state.dirty.macros = true;
    renderMacroEditor();
  });

  $("#btnHumanizeDelays").addEventListener("click", () => {
    const m = getSelectedMacro();
    if (!m) return;
    m.actions.forEach((a) => {
      const base = Math.max(18, a.delay || 25);
      const jitter = 0.8 + Math.random() * 0.4;
      a.delay = Math.max(12, Math.round(base * jitter));
    });
    state.dirty.macros = true;
    renderMacroEditor();
    toast(state.lang === "tr" ? "Gecikmeler doğallaştırıldı (±20%)." : "Delays humanized (±20%).", "info");
  });

  $("#btnClearMacroSteps").addEventListener("click", () => {
    const m = getSelectedMacro();
    if (!m) return;
    if (state.recording) stopMacroRecording();
    m.actions = [];
    state.dirty.macros = true;
    renderMacroList();
  });

  $("#btnUploadMacros").addEventListener("click", async () => {
    if (!guardSynced()) return;
    if (state.recording) stopMacroRecording();
    try {
      const m = getSelectedMacro();
      if (m) {
        m.name = $("#macroNameInput").value.trim() || m.name;
        const saved = await api("/api/macros", { method: "POST", body: JSON.stringify(m) });
        state.macros = saved.macros;
      }
      const res = await api("/api/device/macros", { method: "POST", body: JSON.stringify({ macros: state.macros }) });
      state.dirty.macros = false;
      renderLogs(res.logs);
      toast(`${state.macros.length} makro (${res.bytes} byte) klavyeye yazıldı!`, "ok");
    } catch (err) {
      toast(err.message, "err");
    }
  });

  // Test Lab controls
  $$("#labModeSwitchWrap .seg-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.lab.mode = btn.dataset.labmode;
      $$("#labModeSwitchWrap .seg-btn").forEach((b) => b.classList.toggle("active", b === btn));
      renderKeyboardLabels();
    });
  });
  $("#btnResetLab").addEventListener("click", resetLab);

  // Settings, Profiles & Smart App Watcher
  $("#btnApplySettings").addEventListener("click", () => {
    if (!guardSynced()) return;
    const debounce = parseInt($("#selectDebounce").value, 10);
    const sleep = parseInt($("#selectSleep").value, 10);
    queueLightingPatch({ settings: { debounce, sleep } }, { forceFlush: true, notify: true });
  });

  $("#btnFactoryReset").addEventListener("click", async () => {
    if (!guardSynced()) return;
    const ok = await showConfirm(
      t("factory_reset"),
      state.lang === "tr"
        ? "Klavyedeki tüm ışık, tuş atama ve makro ayarları fabrika varsayılanına dönecek. Emin misiniz?"
        : "All lighting, keymap and macro settings on the keyboard will be restored to factory defaults. Continue?"
    );
    if (!ok) return;
    cancelLightingDebounce();
    try {
      const res = await api("/api/device/reset", { method: "POST", body: "{}" });
      renderLogs(res.logs);
      toast(state.lang === "tr" ? "Fabrika ayarlarına sıfırlandı!" : "Factory reset complete!", "ok");
      setTimeout(() => syncFromDevice(true, { preserveDirty: false }), 800);
    } catch (err) {
      toast(err.message, "err");
    }
  });

  $("#btnSaveCurrentProfile").addEventListener("click", async () => {
    const name = await showPrompt(
      state.lang === "tr" ? "Profil Adı" : "Profile Name",
      `Profil ${state.profiles.length + 1}`,
      40
    );
    if (!name) return;
    try {
      const res = await api("/api/profiles", {
        method: "POST",
        body: JSON.stringify({
          name,
          lighting: state.lighting,
          per_key: state.perKey,
          matrix_l0: state.matrix[0],
          matrix_l1: state.matrix[1],
          settings: state.lighting.settings,
          macros: state.macros,
        }),
      });
      state.profiles = res.profiles;
      renderProfiles();
      toast(state.lang === "tr" ? "Profil kaydedildi!" : "Profile saved!", "ok");
    } catch (err) {
      toast(err.message, "err");
    }
  });

  $("#btnImportProfile").addEventListener("click", () => $("#importProfileFile").click());
  $("#importProfileFile").addEventListener("change", async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    try {
      const parsed = JSON.parse(await file.text());
      delete parsed.id;
      const res = await api("/api/profiles", { method: "POST", body: JSON.stringify(parsed) });
      state.profiles = res.profiles;
      renderProfiles();
      toast(state.lang === "tr" ? "Profil içe aktarıldı!" : "Profile imported!", "ok");
    } catch (err) {
      toast(err.message || (state.lang === "tr" ? "Geçersiz profil dosyası." : "Invalid profile file."), "err");
    }
    e.target.value = "";
  });

  // Smart App Watcher wiring
  $("#chkWatcherEnabled").addEventListener("change", (e) => saveWatcherConfig({ enabled: e.target.checked }));
  $("#chkWatcherLocked").addEventListener("change", (e) => saveWatcherConfig({ locked: e.target.checked }));
  $("#selectWatcherDefault").addEventListener("change", (e) => saveWatcherConfig({ default_profile_id: e.target.value || null }));
  $("#btnRefreshApps").addEventListener("click", refreshWatcherPanel);
  $("#selectRunningApp").addEventListener("change", (e) => {
    if (e.target.value) $("#inputRuleExe").value = e.target.value;
  });
  $("#btnAddAppRule").addEventListener("click", async () => {
    const exe = $("#inputRuleExe").value.trim();
    const profile_id = $("#selectRuleProfile").value;
    const lighting_only = $("#chkRuleLightingOnly").checked;
    if (!exe) {
      toast(state.lang === "tr" ? "Uygulama (.exe) adı girin veya listeden seçin." : "Enter or pick an application (.exe).", "err");
      return;
    }
    if (!profile_id) {
      toast(state.lang === "tr" ? "Önce bir profil kaydedin." : "Save a profile first.", "err");
      return;
    }
    const rules = [...(state.autoSwitch.rules || []), { exe, profile_id, lighting_only, enabled: true }];
    await saveWatcherConfig({ rules });
    $("#inputRuleExe").value = "";
    toast(`${exe} ${state.lang === "tr" ? "kuralı eklendi!" : "rule added!"}`, "ok");
  });

  $("#btnRefreshLogs").addEventListener("click", pollStatus);
}

function populateHidSelect(selectEl, defaultCode = null) {
  selectEl.replaceChildren();
  const entries = Object.entries(state.hidKeyNames).sort((a, b) => Number(a[0]) - Number(b[0]));
  for (const [code, label] of entries) {
    const opt = document.createElement("option");
    opt.value = code;
    opt.textContent = label;
    selectEl.appendChild(opt);
  }
  if (defaultCode !== null) {
    selectEl.value = String(defaultCode);
  }
}

async function bootstrap() {
  const data = await api("/api/bootstrap");
  state.keys = data.keys;
  state.lightingModes = data.lighting_modes;
  if (Array.isArray(data.default_palette) && data.default_palette.length === 7) {
    state.defaultPalette = data.default_palette.map((c) => [...c]);
  }
  if (Array.isArray(data.scene_names) && data.scene_names.length === 5) {
    state.sceneNames = data.scene_names;
  }
  if (data.auto_switch) state.autoSwitch = data.auto_switch;
  if (data.macro_limits) state.macroLimits = data.macro_limits;
  state.sleepOptions = data.sleep_options;
  state.debounceOptions = data.debounce_options;
  state.specialActions = data.special_actions;
  state.hidKeyNames = data.hid_key_names;
  state.macros = data.macros || [];
  state.profiles = data.profiles || [];
  state.builtinModes = data.builtin_modes || [];
  state.lang = data.prefs?.lang || "tr";
  state.keycapLayout = data.prefs?.keycap_layout || "tr";
  state.autoApply = data.prefs?.auto_apply ?? true;
  $("#chkAutoApply").checked = state.autoApply;

  for (const items of Object.values(state.specialActions)) {
    for (const it of items) {
      if (!state.hwLookup[it.hw]) state.hwLookup[it.hw] = it;
    }
  }

  populateHidSelect($("#selectHidKey"), 0x04);
  populateHidSelect($("#selectMacroAddKey"), 0x04);

  for (const k of state.keys) {
    state.matrix[0][String(k.mat)] = k.default_hw;
    state.matrix[1][String(k.mat)] = k.fn1_hw;
  }

  buildKeyboard();
  initSwatches();
  wireEvents();
  $$('input[type="range"]').forEach(syncSlider);
  applyTranslations();
  renderMacroList();
  renderSceneDeck();
  renderQuickModes();
  renderLabStats();
  startRgbLoop();

  await syncFromDevice(true, { preserveDirty: false });
  setInterval(pollStatus, 6000);
}

bootstrap().catch((err) => {
  toast(`Başlatma hatası: ${err.message}`, "err");
});
