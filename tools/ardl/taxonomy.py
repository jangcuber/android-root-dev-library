"""Category taxonomy, license classes and Korean/English synonym dictionary.

The synonym dictionary drives Korean natural-language search: Korean words are
mapped to English search terms that appear in code, READMEs and feature records.
Extend freely — the search engine picks changes up without reindexing.
"""
from __future__ import annotations

import re

# category id -> (Korean name, English name, keyword regex over description/topics/name)
CATEGORIES: dict[str, tuple[str, str, str]] = {
    "root-solution": ("루팅 솔루션", "Root solutions (Magisk/KernelSU/APatch)",
                      r"\b(magisk|kernelsu|ksu|apatch|superuser|su binary|zygisk|root manager)\b"),
    "xposed-framework": ("Xposed 프레임워크", "Xposed frameworks & hook libraries",
                         r"\b(lsposed|xposed framework|libxposed|xposedbridge|lsplant|edxposed|yukihook|ezxhelper|dexkit|hook (api|framework|library)|art hook)\b"),
    "shizuku-binder": ("Shizuku·Binder·AIDL", "Shizuku, Binder & AIDL",
                       r"\b(shizuku|sui|binder|aidl|hidden ?api|refine)\b"),
    "systemui": ("SystemUI", "SystemUI customization",
                 r"\b(systemui|system ui|status ?bar|statusbar|quick ?settings|qs tile|qs panel|notification shade|clock|battery icon|icon pack|monet|theme)\b"),
    "statusbar-qs": ("상태 표시줄·빠른 설정", "Status bar & quick settings",
                     r"\b(status ?bar|quick ?settings|qs tile|tile|network traffic|clock)\b"),
    "navbar-gesture": ("내비게이션 바·제스처", "Navigation bar & gestures",
                       r"\b(nav(igation)? ?bar|gesture|pill|back gesture|swipe|edge|one.?handed|back tap|taptap)\b"),
    "input-keys": ("물리 버튼·입력", "Hardware keys & input remapping",
                   r"\b(volume key|volume button|button|key ?mapper|remap|keyevent|key event|power button|long ?press|double ?tap|torch|flashlight|fingerprint gesture)\b"),
    "display": ("화면·주사율", "Display, refresh rate & DPI",
                r"\b(refresh rate|hz|dpi|density|resolution|display|screen|brightness|dark mode|force dark|night|color)\b"),
    "window-multitask": ("플로팅 윈도우·멀티태스킹", "Floating windows & multitasking",
                         r"\b(freeform|floating window|multi.?window|split.?screen|picture.?in.?picture|pip|taskbar|bubble|small window)\b"),
    "launcher-recents": ("런처·최근 앱", "Launcher & recents",
                         r"\b(launcher|recents|quickstep|quickswitch|home screen|app drawer|icon)\b"),
    "notification-lock": ("알림·잠금 화면", "Notifications & lock screen",
                          r"\b(notification|lock ?screen|keyguard|heads.?up|smartspace|aod|always.?on|ambient)\b"),
    "aod-widget": ("AOD·위젯", "AOD & widgets", r"\b(aod|always.?on display|widget|smartspace|ambient)\b"),
    "battery-charging": ("배터리·충전", "Battery & charging",
                         r"\b(battery|charg(e|ing)|doze|wakelock|power saving|idle|standby)\b"),
    "performance": ("CPU·GPU·성능", "CPU, GPU, memory & performance",
                    r"\b(cpu|gpu|governor|kernel manager|frequency|thermal|perf(ormance)?|memory|zram|swap|lmk|scheduler|uperf|tweak)\b"),
    "audio-media": ("오디오·미디어", "Audio & media",
                    r"\b(audio|sound|volume|equalizer|dsp|viper|jamesdsp|music|media|codec|bluetooth audio|ldac)\b"),
    "app-management": ("앱 관리·백업", "App management, freezing & backup",
                       r"\b(app manager|freeze|freezer|disable app|uninstall|debloat|backup|restore|apk|installer|app ops|appops|permission manager|package)\b"),
    "files": ("파일 관리", "File management", r"\b(file manager|files|storage|sdcard|explorer)\b"),
    "network": ("네트워크·방화벽", "Network & firewall",
                r"\b(firewall|iptables|vpn|dns|hosts|adblock|ad ?block|network|wifi|tethering|hotspot|proxy|tor|pcap)\b"),
    "automation": ("자동화", "Automation & per-app profiles",
                   r"\b(automation|automate|tasker|macro|trigger|profile|per.?app|app.?specific|routine)\b"),
    "terminal-shell": ("터미널·셸", "Terminal, shell & JNI",
                       r"\b(terminal|shell|termux|busybox|toybox|jni|native|adb)\b"),
    "privacy-security": ("개인정보·보안", "Privacy & security",
                         r"\b(privacy|permission|hide|fake location|flag_secure|screenshot|clipboard|tracker|sandbox|isolation)\b"),
    "vendor-samsung": ("삼성 One UI", "Samsung One UI", r"\b(samsung|one ?ui|galaxy|knox|tw[a-z]*)\b"),
    "vendor-xiaomi": ("샤오미 HyperOS/MIUI", "Xiaomi HyperOS / MIUI", r"\b(xiaomi|miui|hyperos|redmi|poco)\b"),
    "vendor-oplus": ("OxygenOS/ColorOS", "OnePlus OxygenOS / OPPO ColorOS", r"\b(oneplus|oxygen ?os|coloros|oppo|realme|oplus)\b"),
    "vendor-pixel-aosp": ("Pixel·AOSP", "Pixel & AOSP", r"\b(pixel|aosp|stock android|google)\b"),
    "custom-rom": ("커스텀 ROM", "Custom ROM features", r"\b(lineage(os)?|crdroid|custom rom|evolution ?x|pixel ?experience|rom)\b"),
    "module-dev": ("모듈 개발 도구", "Module/dev templates & tooling",
                   r"\b(template|module template|sample|example|webui|mmrl|module manager|installer script|customize\.sh)\b"),
    "theming": ("테마·아이콘", "Theming, icons & fonts",
                r"\b(theme|theming|icon|font|overlay|rro|monet|material you|wallpaper|color)\b"),
    "camera-sensors": ("카메라·센서", "Camera & sensors", r"\b(camera|gcam|sensor|nfc|gps|location)\b"),
}

LICENSE_CLASS = {
    "MIT": "permissive", "Apache-2.0": "permissive", "BSD-2-Clause": "permissive",
    "BSD-3-Clause": "permissive", "ISC": "permissive", "Unlicense": "permissive", "0BSD": "permissive",
    "Zlib": "permissive", "WTFPL": "permissive", "CC0-1.0": "permissive", "BSL-1.0": "permissive",
    "LGPL-2.1": "weak-copyleft", "LGPL-3.0": "weak-copyleft", "MPL-2.0": "weak-copyleft",
    "EPL-2.0": "weak-copyleft", "EUPL-1.2": "weak-copyleft",
    "GPL-2.0": "copyleft", "GPL-3.0": "copyleft", "AGPL-3.0": "copyleft",
}


def license_class(spdx: str | None) -> str:
    if not spdx or spdx in ("NOASSERTION", "NONE"):
        return "unknown"
    if spdx.startswith("CC-BY-NC") or spdx.startswith("CC-BY-ND"):
        return "restricted"
    return LICENSE_CLASS.get(spdx, "other")


_SPDX_RX = re.compile(r"\b((?:A|L)?GPL-[23]\.0(?:-only|-or-later)?|Apache-2\.0|MIT|BSD-[23]-Clause|0BSD|MPL-2\.0|"
                      r"Unlicense|ISC|EPL-2\.0|CC0-1\.0|WTFPL)\b")
_CAVEAT_RX = re.compile(r"all rights reserved|proprietary|unclear|no license|none \(no", re.I)


def note_license_class(note: str | None, fallback: str | None = None) -> str:
    """Licence class from a free-text licence note (first SPDX id wins, conservative on caveats)."""
    if note:
        if re.search(r"derived from .*GPL", note, re.I):
            return "copyleft"
        if _CAVEAT_RX.search(note) and not re.match(r"\s*(?:A|L)?GPL", note):
            return "unknown"
        m = _SPDX_RX.search(note)
        if m:
            spdx = m.group(1)
            spdx = {"GPL-3.0": "GPL-3.0", "GPL-2.0": "GPL-2.0", "AGPL-3.0": "AGPL-3.0", "LGPL-3.0": "LGPL-3.0"}.get(spdx, spdx)
            base = re.sub(r"-(only|or-later)$", "", spdx)
            c = LICENSE_CLASS.get(spdx) or LICENSE_CLASS.get(base) or LICENSE_CLASS.get(base + "-only")
            if c:
                return c
    return fallback or "unknown"


# Vendor / ROM aliases for --vendor and for vendor lists inside feature records
VENDOR_ALIASES = {
    "samsung": "samsung", "oneui": "samsung", "one ui": "samsung", "one-ui": "samsung", "galaxy": "samsung",
    "xiaomi": "xiaomi", "miui": "xiaomi", "hyperos": "xiaomi", "redmi": "xiaomi", "poco": "xiaomi",
    "oneplus": "oplus", "oplus": "oplus", "oxygenos": "oplus", "coloros": "oplus", "oppo": "oplus",
    "realme": "oplus", "realmeui": "oplus",
    "pixel": "pixel", "google": "pixel", "aosp": "aosp", "aosp-based": "aosp",
    "lineage": "lineageos", "lineageos": "lineageos", "crdroid": "crdroid",
    "motorola": "motorola", "sony": "sony", "asus": "asus", "huawei": "huawei", "honor": "huawei",
}


def norm_vendor(v: str | None) -> str:
    v = (v or "").strip().lower()
    if v in VENDOR_ALIASES:
        return VENDOR_ALIASES[v]
    for k, n in VENDOR_ALIASES.items():
        if k in v:
            return n
    return v


def categorize(text: str) -> list[str]:
    t = text.lower()
    return [cid for cid, (_, _, rx) in CATEGORIES.items() if re.search(rx, t)]


# Korean -> English search expansion. Keys are matched as substrings of the
# normalized Korean query (so "볼륨버튼을" still hits "볼륨" and "버튼").
KO_EN: dict[str, list[str]] = {
    "볼륨": ["volume"], "음량": ["volume"], "버튼": ["button", "key", "keyevent"], "키": ["key", "keyevent"],
    "전원": ["power"], "파워": ["power"], "홈버튼": ["home", "key"], "물리": ["hardware", "key"],
    "길게": ["long", "longpress", "long press"], "롱프레스": ["longpress", "long press"],
    "두번": ["double", "double tap"], "더블": ["double"], "탭": ["tap"], "누르": ["press"], "눌러": ["press"],
    "리매핑": ["remap", "keymap"], "매핑": ["map", "remap"], "재할당": ["remap"], "단축키": ["shortcut"],
    "손전등": ["flashlight", "torch"], "플래시": ["flashlight", "torch"], "토치": ["torch"],
    "상태표시줄": ["statusbar", "status bar"], "상태바": ["statusbar", "status bar"], "스테이터스바": ["statusbar"],
    "빠른설정": ["quick settings", "qs", "tile"], "퀵설정": ["quick settings", "qs", "tile"], "타일": ["tile", "TileService"],
    "알림": ["notification"], "알림창": ["notification shade", "notification panel"], "헤즈업": ["heads up"],
    "잠금화면": ["lockscreen", "keyguard"], "잠금": ["lock", "keyguard"], "락스크린": ["lockscreen"],
    "시계": ["clock"], "날짜": ["date"], "초단위": ["seconds"], "배터리": ["battery"], "충전": ["charging", "charge"],
    "충전제한": ["charge limit", "charging control"], "배터리보호": ["battery protect", "charge limit"],
    "절전": ["power saving", "doze", "battery saver"], "도즈": ["doze"], "웨이크락": ["wakelock"],
    "아이콘": ["icon"], "네트워크속도": ["network traffic", "net speed"], "데이터속도": ["network traffic"],
    "내비게이션": ["navigation", "navbar"], "네비게이션": ["navigation", "navbar"], "내비바": ["navbar"],
    "제스처": ["gesture"], "스와이프": ["swipe"], "뒤로가기": ["back", "back gesture"], "한손": ["one handed"],
    "뒷면": ["back tap"], "후면": ["back tap"], "터치": ["touch"], "입력": ["input"], "흔들": ["shake"],
    "화면": ["screen", "display"], "주사율": ["refresh rate", "hz"], "해상도": ["resolution"],
    "밀도": ["density", "dpi"], "디피아이": ["dpi"], "밝기": ["brightness"], "다크모드": ["dark mode", "force dark"],
    "강제다크": ["force dark"], "회전": ["rotation"], "화면꺼짐": ["screen off"], "화면켜짐": ["screen on", "wake"],
    "캡처": ["screenshot"], "스크린샷": ["screenshot"], "녹화": ["screen record"], "보안플래그": ["flag_secure"],
    "플로팅": ["floating", "freeform"], "창모드": ["freeform", "window"], "자유형": ["freeform"],
    "멀티윈도우": ["multi window", "split screen"], "분할화면": ["split screen"], "화면분할": ["split screen"],
    "작업표시줄": ["taskbar"], "태스크바": ["taskbar"], "pip": ["picture in picture"],
    "런처": ["launcher"], "홈화면": ["home screen", "launcher"], "최근앱": ["recents", "recent apps"],
    "최근": ["recents"], "앱서랍": ["app drawer"], "위젯": ["widget"], "aod": ["aod", "always on display", "ambient"],
    "올웨이즈온": ["always on display", "aod"], "스마트스페이스": ["smartspace"],
    "cpu": ["cpu"], "gpu": ["gpu"], "클럭": ["frequency", "clock"], "주파수": ["frequency"], "거버너": ["governor"],
    "성능": ["performance"], "발열": ["thermal"], "메모리": ["memory", "ram"], "램": ["ram", "memory"],
    "스왑": ["swap", "zram"], "커널": ["kernel"],
    "오디오": ["audio"], "소리": ["sound", "audio"], "이퀄라이저": ["equalizer", "eq"], "음향": ["audio", "dsp"],
    "미디어": ["media"], "음악": ["music", "media"], "블루투스": ["bluetooth"], "코덱": ["codec"],
    "앱": ["app", "package"], "어플": ["app"], "앱관리": ["app manager"], "동결": ["freeze"], "얼리기": ["freeze"],
    "프리징": ["freeze"], "비활성화": ["disable"], "삭제": ["uninstall", "delete"], "블로트": ["debloat"],
    "백업": ["backup"], "복원": ["restore"], "설치": ["install", "installer"], "권한": ["permission", "appops"],
    "앱별": ["per app", "per-app", "app specific", "profile"], "앱마다": ["per app"], "프로필": ["profile"],
    "파일": ["file"], "파일관리자": ["file manager"], "저장소": ["storage"],
    "네트워크": ["network"], "방화벽": ["firewall", "iptables"], "광고차단": ["adblock", "hosts"],
    "와이파이": ["wifi"], "테더링": ["tethering", "hotspot"], "핫스팟": ["hotspot"], "dns": ["dns"], "vpn": ["vpn"],
    "자동화": ["automation", "automate", "trigger"], "트리거": ["trigger"], "매크로": ["macro"], "예약": ["schedule"],
    "루팅": ["root"], "루트": ["root", "su"], "매지스크": ["magisk"], "마지스크": ["magisk"], "모듈": ["module"],
    "커널수": ["kernelsu"], "엑스포즈드": ["xposed"], "엘에스포즈드": ["lsposed"], "후킹": ["hook"], "훅": ["hook"],
    "시즈쿠": ["shizuku"], "쉘": ["shell"], "셸": ["shell"], "명령": ["command", "exec"], "터미널": ["terminal"],
    "바인더": ["binder"], "숨김": ["hide", "hidden"], "히든api": ["hidden api"],
    "설정": ["settings"], "시스템설정": ["system settings", "Settings.System", "Settings.Global"],
    "오버레이": ["overlay", "TYPE_APPLICATION_OVERLAY"], "테마": ["theme"], "폰트": ["font"], "글꼴": ["font"],
    "색상": ["color", "monet"], "모넷": ["monet"], "배경화면": ["wallpaper"],
    "삼성": ["samsung", "oneui"], "원유아이": ["oneui"], "갤럭시": ["samsung", "galaxy"],
    "샤오미": ["xiaomi", "miui", "hyperos"], "하이퍼os": ["hyperos"], "미유아이": ["miui"],
    "원플러스": ["oneplus", "oxygenos"], "옥시전": ["oxygenos"], "컬러os": ["coloros"], "픽셀": ["pixel"],
    "리니지": ["lineageos", "lineage"], "커스텀롬": ["custom rom"], "롬": ["rom"],
    "진동": ["vibration", "haptic"], "햅틱": ["haptic"], "카메라": ["camera"], "센서": ["sensor"],
    "지문": ["fingerprint"], "얼굴인식": ["face unlock"], "nfc": ["nfc"], "위치": ["location", "gps"],
    "클립보드": ["clipboard"], "키보드": ["keyboard", "ime"], "로그": ["log", "logcat"],
    "부팅": ["boot", "BOOT_COMPLETED"], "재부팅": ["reboot"], "부트루프": ["bootloop"], "복구": ["recovery", "rescue"],
    "안전모드": ["safe mode"], "접근성": ["accessibility", "AccessibilityService"],
    "이벤트": ["event", "broadcast"], "감지": ["detect", "listener", "observer"], "통화": ["call", "telephony"],
    "전화": ["phone", "call"], "문자": ["sms"], "웹ui": ["webui"], "웹뷰": ["webview"],
    "개발자옵션": ["developer options"],
    # gaps found by the independent blind review (reports/independent_review.md)
    "상단바": ["statusbar", "status bar"], "숨기": ["hide", "hidden"], "숨김": ["hide", "hidden"],
    "숨겨진": ["hidden"], "없애": ["hide", "remove", "disable"], "제거": ["remove", "uninstall"],
    "슬라이더": ["slider"], "핸들": ["handle", "pill", "gesture handle"], "제스처바": ["gesture handle", "pill"],
    "멈추": ["stop", "limit"], "크기": ["size", "scale", "resize"], "고정": ["pin", "fixed", "lock"],
    "제한": ["limit", "restrict"], "강제": ["force", "forced"], "인터넷": ["internet", "network", "firewall"],
    "차단": ["block", "blocker", "firewall"], "위에": ["overlay", "on top"], "떠있": ["floating", "overlay"],
    "띄우": ["floating", "overlay", "show"], "창": ["window"], "메서드": ["method"], "메소드": ["method"],
    "반환값": ["return value", "result"], "리턴": ["return", "result"], "녹음": ["record", "recorder", "recording"],
    "통화녹음": ["call recording", "call recorder"], "프라이빗": ["private"], "개인": ["private"],
    "데이터": ["data", "mobile data"], "모바일데이터": ["mobile data"], "와이파이": ["wifi"],
    "밝기": ["brightness"], "아이콘": ["icon"], "배터리아이콘": ["battery icon", "battery style"],
    "헤드업": ["heads up"], "팝업": ["popup", "heads up"], "자동": ["auto", "automatic"], "선언": ["declare", "declaration"], "스코프": ["scope"],
    "범위": ["scope"], "적용범위": ["scope"], "난독화": ["obfuscation", "obfuscated", "dexkit"],
    "에뮬레이터": ["emulator"], "파일관리": ["file manager"], "원격": ["remote"], "시스템리스": ["systemless"],
    "호스트": ["hosts"], "광고": ["ad", "adblock"], "프로퍼티": ["prop", "property", "resetprop"],
    "셀리눅스": ["selinux", "sepolicy"], "세폴리시": ["sepolicy"], "웹": ["web", "webui"],
    "설치스크립트": ["installer", "customize.sh"], "부팅스크립트": ["boot script", "service.sh"], "애니메이션": ["animation"], "전환": ["transition"],
}

# English synonym groups (bidirectional expansion)
EN_SYN: list[set[str]] = [
    {"statusbar", "status bar", "status_bar"}, {"navbar", "navigation bar", "nav bar"},
    {"qs", "quick settings", "quicksettings", "tile", "tileservice"},
    {"longpress", "long press", "long-press", "long_press"}, {"keyevent", "key event", "keycode"},
    {"lockscreen", "lock screen", "keyguard"}, {"aod", "always on display", "ambient display", "doze"},
    {"freeform", "floating window", "multi window"}, {"recents", "recent apps", "overview", "quickstep"},
    {"remap", "keymap", "key mapper", "button mapper"}, {"refresh rate", "hz", "fps", "peak refresh"},
    {"dpi", "density", "smallest width"}, {"flashlight", "torch"}, {"freeze", "disable", "suspend", "hide app"},
    {"charge limit", "charging control", "battery idle"}, {"hosts", "adblock", "ad block"},
    {"firewall", "iptables", "nftables"}, {"shell", "su", "exec", "command"},
    {"hook", "xposed", "lsposed", "findAndHookMethod", "hookMethod"},
]
