"""Where the Yerushalmi and its commentaries speak about the Beit HaMikdash.

Used by reader/lehrhaus/yerushalmi.py (templates, checks) and reader/yerushalmi_pages.py (markers,
the Beit HaMikdash index). Deterministic and offline: it reads only the Hebrew in the local cache.

Two levels:
  halakhah   "kern"   the Temple is the subject: a curated core chapter, or a dense halakhah
             "bezug"  the Temple is a recurring topic in the halakhah
             ""       otherwise
  comment    True     the comment itself names the Temple, its parts, vessels, service, staff or
                      offerings (STRONG below). Such a comment needs a Beit HaMikdash note in English.

The curated core chapters were set by reading the chapter headings and checked against the density
measure (weighted term hits per 1,000 Hebrew letters of the Yerushalmi and both commentaries).
"""
from __future__ import annotations

import re
from collections import defaultdict

# Whole chapters whose subject is the Temple and its service.
CORE_CHAPTERS = {
    "yoma": {1, 2, 3, 4, 5, 6, 7},          # Yom Kippur service of the Kohen Gadol
    "pesachim": {5, 6, 7, 8, 9},            # Tamid, slaughter, roasting, eating of the Pesach, Pesach Sheni
    "sukkah": {4, 5},                       # Aravah, water libation, Simchat Beit HaShoevah, mishmarot
    "taanit": {4},                          # Ma'amadot, priestly blessing, wood offering, the 9th of Av
    "chagigah": {1, 3},                     # Re'iyah and Chagigah offerings; purity of sancta
    "sotah": {1, 2, 3, 7},                  # Sotah rite at the Nikanor gate; Hakhel and the Kohen Gadol's reading
    "shevuot": {1, 2},                      # Impurity of the Temple and its sancta, the offering oleh ve-yored
    "rosh-hashanah": {4},                   # Shofar in the Temple and after its destruction
}
# Tractates in which the density measure is not used (the word korban is a vow formula there).
NO_DENSITY = {"nedarim"}
KERN, BEZUG = 15.0, 7.0                     # thresholds of the density measure

P = r"(?<![א-ת])(?:[והבלמשכ]{0,3})"          # Hebrew prefixes before a term
STRONG = [
    r"בית המקדש", r"מקדש וקדשיו", r"טומאת מקדש", r"ביאת מקדש", r"קדושת המקדש", r"בנין המקדש",
    r"עזר(?:ה|ת|ות)", r"היכל", r"מזבח", r"כהן גדול", r"כהונה גדולה",
    # כה"ג is mostly כהאי גוונא ("in such a case") in the commentaries; Kohen Gadol only where the context shows it
    r'(?:של|להיות|נעשה|שנעשה|ממנין|יוחנן|ישמעאל|שמעון|יהושע|פנחס|אלעזר|אהרן|עלי|יהוידע|מכנסי|בגדי|בגדים של|פר|שעיר|חביתי) כה["״]ג',
    r'כה["״]ג (?:ביוה["״]כ|ביה["״]כ|ביום הכפורים|נכנס|עובד|מקריב|שמת|שעבר|ששימש|משמש|באלמנה|אלמנה|קורא|מכפר|לפני ולפנים|לבית קדש הקדשים|לבית קו?דש ה?קו?דשים)', r"כהן משיח", r"מרובה בגדים",
    r"קו?דש ה?קו?דשים", r"לפני ולפנים", r"לשכ(?:ה|ת)", r"הר הבית", r"קטורת", r"לחם הפנים", r"שתי הלחם",
    r"העומר", r"מנורה", r"פרוכת", r"כפורת", r"תמידין", r"תמיד של", r"קרבן תמיד", r"התמיד",
    r"מוספין", r"מוספי", r"נסכים", r"ניסוך", r"נסכי", r"זריקת ה?דם", r"שירי ה?דם", r"מתן ה?דם", r"הזא(?:ה|ות)",
    r"הקטר(?:ה|ת)", r"מקטיר", r"אימורי(?:ן|ם)?", r"משמרות", r"אנשי משמר", r"משמר כהונה",
    r"אנשי מעמד", r"מעמדות", r"דוכן", r"עזאזל", r"שעיר המשתלח", r"בית השואבה", r"ניסוך המים",
    r"מים המרים", r"עגלה ערופה", r"משוח מלחמה", r"בכורים", r"לשכת הגזית", r"סנהדרי גדולה",
    r"עולת ראייה", r"עולות ראייה", r"שלמי חגיגה", r"קרבן חגיגה", r"בגדי כהונה", r"בגדי זהב", r"בגדי לבן",
    r"אורים ותומים", r"ציץ", r"אפוד", r"חושן", r"מחצית השקל", r"תרומת הלשכה", r"שקלי הקדש",
    r"קרבן פסח", r"פסח שני", r"שחיטת הפסח", r"שוחטין את הפסח", r"השוחט את הפסח", r"אכילת הפסח",
    r"צליית הפסח", r"הלוים", r"הלויים", r"לויים", r"שחוטי חוץ", r"הבמות", r"היתר במות", r"איסור במות", r"במת (?:יחיד|ציבור)", r"בית עולמים", r"מליק(?:ה|ת)",
    r"קרבנות ציבור", r"קרבן ציבור", r"שיר של יום", r"פר יום הכיפורים", r"פר העלם",
]
WEAK = [  # counted for the density of a halakhah only
    (2, r"קרבן|קרבנות"), (2, r"עול(?:ה|ת)(?![א-ת])|עולות"), (2, r"שלמים"), (2, r"חטאת"), (2, r"אשם"),
    (2, r"מנח(?:ה|ת)(?![א-ת])"), (2, r"כהנים|הכהן"), (2, r"ירושלים|ירושלם"), (2, r"שחיט(?:ה|ת)"),
    (2, r"פסח(?![א-ת])"), (2, r"הקדש"), (2, r"טבול יום|מחוסר כפורים"), (1, r"תרומה"),
]
# "המקדש"/"במקדש" alone is the Temple in Moed and Nezikin; in Nashim it is mostly "who betroths".
BARE = r"(?:ב|ל|מן ה|שב|ו?ה)מקדש(?! את| אשה| בכסף| בשטר| בביאה| בפרוטה| בתנאי| שתי| בחלקו| בקדשים| אחות| במלוה)"
NASHIM = {"yevamot", "sotah", "ketubot", "nedarim", "nazir", "gittin", "kiddushin"}
_STRONG = re.compile(P + "(?:" + "|".join(STRONG) + ")(?![א-ת])")
_STRONG_BARE = re.compile(P + "(?:" + "|".join(STRONG + [BARE]) + ")(?![א-ת])")
_WEAK = [(w, re.compile(P + "(?:" + p + ")")) for w, p in WEAK]


def letters(text: str) -> str:
    """Hebrew letters, spaces and the gershayim only (no markup, no vowels)."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>|[^א-ת \"״]", " ", text or "")).strip()


def _rx(tid):
    return _STRONG if tid in NASHIM else _STRONG_BARE


def strong(text: str, tid: str | None = None) -> list[str]:
    """The Temple terms named in a text (empty if none)."""
    return [m.group(0).strip() for m in _rx(tid).finditer(letters(text))]


def density(text: str, tid: str | None = None) -> tuple[int, int]:
    t = letters(text)
    score = 3 * len(_rx(tid).findall(t)) + sum(w * len(rx.findall(t)) for w, rx in _WEAK)
    return score, len(t.replace(" ", "").replace('"', "").replace("״", ""))


def _halakhot(cache):
    tid = cache["tractate"]
    out = defaultdict(lambda: [0, 0])
    for key, sec in cache["sections"].items():
        perek, halakhah, _ = key.split(":")
        text = " ".join([sec.get("he", "")] + [c for notes in sec.get("comments", {}).values() for c in notes])
        s, n = density(text, tid)
        out[f"{perek}:{halakhah}"][0] += s
        out[f"{perek}:{halakhah}"][1] += n
    return out


def classify(cache) -> dict[str, dict]:
    """halakhah ("3:2") -> {"tier": "kern"|"bezug"|"", "density": float}."""
    tid = cache["tractate"]
    result = {}
    core = CORE_CHAPTERS.get(tid, set())
    for hal, (s, n) in sorted(_halakhot(cache).items(), key=lambda kv: tuple(map(int, kv[0].split(":")))):
        d = round(1000 * s / n, 1) if n else 0.0
        tier = ""
        if int(hal.split(":")[0]) in core:
            tier = "kern"
        elif tid not in NO_DENSITY:
            tier = "kern" if d >= KERN else "bezug" if d >= BEZUG else ""
        result[hal] = {"tier": tier, "density": d}
    return result


def tier_of(classes: dict, cid: str) -> str:
    perek, halakhah = cid.split(":")[:2]
    return classes.get(f"{perek}:{halakhah}", {}).get("tier", "")
