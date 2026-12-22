"""Korban HaEdah and Penei Moshe on the Jerusalem Talmud in English, for 21 tractates (Shekalim, already
translated, stays with penei_moshe.py and korban_haedah.py). An addition; nothing existing is changed.

How it runs by itself: a finished translation is only placed in its folder

    reader/lehrhaus/translations/<work>/<masechet>/perek-NN-teil-KK.json   (the filled template)
    reader/lehrhaus/translations/<work>/<masechet>/perek-NN-teil-KK.tsv    (or the filled worksheet)

and the next website build checks it comment by comment and shows what passes: on the Yerushalmi pages
(reader/yerushalmi_pages.py), in the public downloads downloads/<work>/<masechet>.zip, and in the
check report yerushalmi/check/. A file that does not pass is reported and skipped; it never stops the build.

Rules (all offline, from reader/talmud/yerushalmi/<masechet>.json.gz):
  * id = Sefaria section of the Yerushalmi and the place of the comment there: "<perek>:<halakhah>:<segment>:<n>"
  * an English text is shown only if the Hebrew it translates is unchanged (fingerprint "h", or for a
    worksheet the "stand" of its template), the markup is allowed, and the standing approval
    reader/lehrhaus/translations/yerushalmi.json covers work and tractate
  * Beit HaMikdash (lehrhaus/mikdash.py): a comment that names the Temple needs an English "note"
    (if the approval says mikdash_note_required); a core halakhah gets an introduction ("halakhot")
  * corrections and revocations: reader/lehrhaus/translations/<work>/<masechet>.en.json, as for Shekalim

    python3 reader/lehrhaus/yerushalmi.py status [--work korban-haedah]
    python3 reader/lehrhaus/yerushalmi.py plan yoma                       portions (Teile) of a tractate
    python3 reader/lehrhaus/yerushalmi.py templates out.zip [--work …] [--masechet …]
    python3 reader/lehrhaus/yerushalmi.py template yoma 1 2 [--work …] [--dir out]   one portion
    python3 reader/lehrhaus/yerushalmi.py make yoma 1 2 worksheet.tsv [--work …] [--date …]   TSV -> JSON part
    python3 reader/lehrhaus/yerushalmi.py check                          what the build would show or skip
    python3 reader/lehrhaus/yerushalmi.py bundle yoma out.zip [--work …]
    python3 reader/lehrhaus/yerushalmi.py export _site                    public downloads (also run by the build)
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lehrhaus import mikdash  # noqa: E402
from lehrhaus.penei_moshe import problems  # noqa: E402
from lehrhaus.rashi import ALLOWED_TAGS, HEBREW, _zip, clean, fingerprint  # noqa: E402

HERE = Path(__file__).resolve().parent
READER = HERE.parent
CACHE = READER / "talmud" / "yerushalmi"
STORE = HERE / "translations"
APPROVAL = "yerushalmi.json"
ID = re.compile(r"^(\d+):(\d+):(\d+):(\d+)$")
HAL = re.compile(r"^(\d+):(\d+)$")
PART = re.compile(r"^perek-(\d{2})-teil-(\d{2})\.(json|tsv)$")
TSV_HEAD = re.compile(r"^#\s*vorlage\s+(\S+)\s+(\S+)\s+perek-(\d{2})\s+teil-(\d{2})\s+stand\s+([0-9a-f]{8})")
CAP, CAP_KERN = 120, 60            # comments per portion; smaller where the Temple is the subject


@dataclass(frozen=True)
class Work:
    key: str
    name: str
    he: str


WORKS = {"korban-haedah": Work("korban-haedah", "Korban HaEdah", "קרבן העדה"),
         "penei-moshe": Work("penei-moshe", "Penei Moshe", "פני משה")}


# reader id -> (Sefaria name, seder). Korban HaEdah explains these 22 tractates; Shekalim is handled elsewhere.
YERUSHALMI = {
    "shabbat": ("Shabbat", "moed"), "eruvin": ("Eruvin", "moed"), "pesachim": ("Pesachim", "moed"),
    "yoma": ("Yoma", "moed"), "shekalim": ("Shekalim", "moed"), "sukkah": ("Sukkah", "moed"),
    "rosh-hashanah": ("Rosh Hashanah", "moed"), "beitzah": ("Beitzah", "moed"), "taanit": ("Taanit", "moed"),
    "megillah": ("Megillah", "moed"), "chagigah": ("Chagigah", "moed"), "moed-katan": ("Moed Katan", "moed"),
    "yevamot": ("Yevamot", "nashim"), "sotah": ("Sotah", "nashim"), "ketubot": ("Ketubot", "nashim"),
    "nedarim": ("Nedarim", "nashim"), "nazir": ("Nazir", "nashim"), "gittin": ("Gittin", "nashim"),
    "kiddushin": ("Kiddushin", "nashim"),
    "sanhedrin": ("Sanhedrin", "nezikin"), "shevuot": ("Shevuot", "nezikin"), "makkot": ("Makkot", "nezikin"),
}
_MEMO: dict = {}


# Tractates whose Yerushalmi has Penei Moshe but no Korban HaEdah (added with the Daf Yomi schedule,
# reader/lehrhaus/fahrplan.py). Same files and rules; the Korban HaEdah plan of these is simply empty.
PENEI_MOSHE_ONLY = {
    "berakhot": ("Berakhot", "zeraim"), "niddah": ("Niddah", "taharot"),
    "bava-kamma": ("Bava Kamma", "nezikin"), "bava-metzia": ("Bava Metzia", "nezikin"),
    "bava-batra": ("Bava Batra", "nezikin"), "avodah-zarah": ("Avodah Zarah", "nezikin"), "horayot": ("Horayot", "nezikin"),
}


def tractates() -> list[str]:
    return [t for t in YERUSHALMI if t != "shekalim"]


def all_tractates() -> list[str]:
    """The 21 Korban HaEdah tractates and the Penei-Moshe-only tractates whose text is local."""
    return tractates() + [t for t in PENEI_MOSHE_ONLY if (CACHE / f"{t}.json.gz").exists()]


def load_cache(tid: str, folder: Path | None = None):
    path = (folder or CACHE) / f"{tid}.json.gz"
    if not path.exists():
        return None
    with gzip.open(path, "rt", encoding="utf-8") as file:
        return json.load(file)


def _memo(cache, name, make):
    key = (id(cache), cache.get("tractate"), len(cache.get("sections", {})), name)
    if key not in _MEMO:
        _MEMO[key] = make()
    return _MEMO[key]


def key_of(ref: str):
    return tuple(int(x) for x in ref.split(":"))


# ------------------------------------------------------------------ comments and portions
def comments(cache, work: str, perek: int | None = None) -> list[tuple[str, str]]:
    rows = _memo(cache, ("comments", work), lambda: _comments(cache, work))
    return rows if perek is None else [r for r in rows if int(r[0].split(":")[0]) == perek]


def classes_of(cache) -> dict:
    return _memo(cache, "classes", lambda: mikdash.classify(cache))


def _comments(cache, work: str) -> list[tuple[str, str]]:
    rows = []
    for ref, sec in cache["sections"].items():
        for n, he in enumerate(sec.get("comments", {}).get(work, []), 1):
            rows.append((f"{ref}:{n}", he))
    rows.sort(key=lambda r: key_of(r[0]))
    return rows


def requirements(cache, work: str):
    """(classes per halakhah, ids that need a Beit HaMikdash note, halakhot that need an introduction)."""
    return _memo(cache, ("requirements", work), lambda: _requirements(cache, work))


def _requirements(cache, work: str):
    classes = classes_of(cache)
    tid = cache["tractate"]
    notes = {cid for cid, he in comments(cache, work) if mikdash.strong(he, tid)}
    has = {":".join(cid.split(":")[:2]) for cid, _ in comments(cache, work)}
    # Assign each core introduction once. Makkot 3:2 and 3:3 have only Penei Moshe.
    if work == "penei-moshe":
        has -= {cid.rsplit(":", 2)[0] for cid, _ in comments(cache, "korban-haedah")}
    intros = {h for h, v in classes.items() if v["tier"] == "kern" and h in has}
    return classes, notes, intros


def plan(cache, work: str) -> list[dict]:
    """Portions: consecutive halakhot of one chapter, at most CAP comments (CAP_KERN with a core halakhah).
    A halakhah larger than the cap is split at section boundaries. Deterministic for a given cache."""
    return _memo(cache, ("plan", work), lambda: _plan(cache, work))


def _plan(cache, work: str) -> list[dict]:
    classes = classes_of(cache)
    by_perek: dict[int, list] = {}
    for cid, he in comments(cache, work):
        p, h, s, _ = key_of(cid)
        by_perek.setdefault(p, []).append((f"{p}:{h}", f"{p}:{h}:{s}", cid))
    portions = []
    for perek, rows in sorted(by_perek.items()):
        # units = whole halakhot, or sections where a halakhah alone exceeds its cap
        halakhot: dict[str, list] = {}
        for hal, sec, cid in rows:
            halakhot.setdefault(hal, []).append((sec, cid))
        units = []
        for hal, items in halakhot.items():
            cap = CAP_KERN if classes.get(hal, {}).get("tier") == "kern" else CAP
            if len(items) <= cap:
                units.append((hal, [c for _, c in items], cap))
                continue
            chunk, current = [], None
            for sec, cid in items:
                if chunk and sec != current and len(chunk) >= cap * 0.5:
                    units.append((hal, chunk, cap))
                    chunk = []
                chunk.append(cid)
                current = sec
            units.append((hal, chunk, cap))
        teil, ids, hals, cap = [], [], [], CAP
        for hal, chunk, unit_cap in units:
            new_cap = min(cap, unit_cap)
            if ids and len(ids) + len(chunk) > new_cap:
                teil.append((ids, hals))
                ids, hals, new_cap = [], [], unit_cap
            ids += chunk
            if hal not in hals:
                hals.append(hal)
            cap = new_cap
        if ids:
            teil.append((ids, hals))
        for k, (ids, hals) in enumerate(teil, 1):
            portions.append({"perek": perek, "teil": k, "ids": ids, "halakhot": hals})
    return portions


def first_of_halakhah(cache, work: str) -> dict[str, str]:
    def make():
        first = {}
        for cid, _ in comments(cache, work):
            first.setdefault(":".join(cid.split(":")[:2]), cid)
        return first
    return _memo(cache, ("first", work), make)


def part_name(perek: int, teil: int, ext: str = "json") -> str:
    return f"perek-{perek:02d}-teil-{teil:02d}.{ext}"


def stand(cache, work: str, ids: list[str]) -> str:
    he = dict(comments(cache, work))
    blob = "|".join(f"{cid}:{fingerprint(he.get(cid, ''))}" for cid in ids)
    return hashlib.sha1(blob.encode()).hexdigest()[:8]


def find_portion(cache, work: str, perek: int, teil: int) -> dict | None:
    return next((p for p in plan(cache, work) if (p["perek"], p["teil"]) == (perek, teil)), None)


# ------------------------------------------------------------------ templates (Vorlagen)
def template(cache, work: str, portion: dict, today: str | None = None) -> dict:
    tid = cache["tractate"]
    classes, notes, intros = requirements(cache, work)
    he = dict(comments(cache, work))
    credit = cache["credits"].get(work, {})
    entries = {}
    for cid in portion["ids"]:
        tier = mikdash.tier_of(classes, cid)
        entries[cid] = {"he": he[cid], "h": fingerprint(he[cid]), "temple": tier,
                        "note_required": cid in notes, "en": "", "note": ""}
    first = first_of_halakhah(cache, work)
    hal = {h: {"temple": "kern", "note_required": True, "note": ""}
           for h in portion["halakhot"] if h in intros and first[h] in portion["ids"]}
    return {
        "work": work, "masechet": tid, "perek": portion["perek"], "teil": portion["teil"],
        "template": {"stand": stand(cache, work, portion["ids"]), "created": today or date.today().isoformat(),
                     "halakhot": portion["halakhot"], "comments": len(portion["ids"]),
                     "temple_notes": sum(e["note_required"] for e in entries.values()),
                     "temple_intros": len(hal)},
        "translator": "", "date": "",
        "source": {"title": f"{WORKS[work].name} on {cache['source']}", "version": credit.get("title", ""),
                   "license": credit.get("license", "")},
        "halakhot": hal, "comments": entries, "review": {},
    }


def worksheet(cache, work: str, portion: dict) -> str:
    """The TSV alternative to the JSON template: one line per comment."""
    t = template(cache, work, portion)
    tid = cache["tractate"]
    lines = [f"# vorlage {work} {tid} perek-{portion['perek']:02d} teil-{portion['teil']:02d} stand {t['template']['stand']}",
             "# ID<TAB>English   ·   @ID<TAB>Beit HaMikdash note   ·   @@perek:halakhah<TAB>introduction   ·   !ID<TAB>review reason",
             "# Keep the first line unchanged. Lines starting with # are ignored. Context: the .kontext.md file of this portion."]
    for h, v in t["halakhot"].items():
        lines.append(f"@@{h}\t")
    for cid, e in t["comments"].items():
        lines.append(f"{cid}\t")
        if e["note_required"]:
            lines.append(f"@{cid}\t")
    return "\n".join(lines) + "\n"


def context(cache, work: str, portion: dict) -> str:
    """Readable context of one portion: Yerushalmi Hebrew and English, the comments, Temple markers."""
    tid = cache["tractate"]
    other = "penei-moshe" if work == "korban-haedah" else "korban-haedah"
    t = template(cache, work, portion)
    classes = classes_of(cache)
    w = WORKS[work]
    out = [f"# {w.name} ({w.he}) · {cache['source']} · Perek {portion['perek']} · Teil {portion['teil']}",
           "",
           f"Datei zum Ausfüllen: `{part_name(portion['perek'], portion['teil'])}` (oder `.tsv`). "
           f"Stand der Vorlage: `{t['template']['stand']}`. {len(portion['ids'])} Kommentare, "
           f"davon {t['template']['temple_notes']} mit Pflicht-Erläuterung zum Beit HaMikdash, "
           f"{t['template']['temple_intros']} Halacha-Einführung(en).",
           "",
           f"Yerushalmi English: {cache['credits'].get('en', {}).get('title', '')} (CC-BY), only as context.",
           ""]
    wanted = set(portion["ids"])
    headed = set()
    for ref, sec in cache["sections"].items():
        mine = [f"{ref}:{n}" for n in range(1, len(sec.get("comments", {}).get(work, [])) + 1)]
        if not wanted.intersection(mine):
            continue
        hal = ":".join(ref.split(":")[:2])
        tier = classes.get(hal, {}).get("tier", "")
        badge = {"kern": " · **BEIT HAMIKDASH – KERN**", "bezug": " · Beit HaMikdash – Bezug"}.get(tier, "")
        if hal not in headed:
            headed.add(hal)
            out += [f"## Halacha {hal}{badge}", ""]
            if hal in t["halakhot"]:
                out += [f"→ Einführung zum Beit HaMikdash erforderlich: `@@{hal}` (JSON: `halakhot.{hal}.note`)", ""]
        out += [f"### {ref}{badge}", "", f"<div dir=\"rtl\" lang=\"he\">{clean(sec.get('he', ''))}</div>", "",
                f"> {clean(sec.get('en', ''))}", ""]
        others = sec.get("comments", {}).get(other, [])
        if others:
            out += [f"<details><summary>{WORKS[other].name} (Kontext)</summary>", "",
                    *[f"<div dir=\"rtl\" lang=\"he\">{clean(c)}</div>" for c in others], "", "</details>", ""]
        for cid in mine:
            if cid not in wanted:
                continue
            e = t["comments"][cid]
            mark = " · ⚑ **Erläuterung Beit HaMikdash erforderlich** (" + ", ".join(dict.fromkeys(mikdash.strong(e["he"], tid))) + ")" if e["note_required"] else ""
            out += [f"- `{cid}`{mark}", "", f"  <div dir=\"rtl\" lang=\"he\">{e['he']}</div>", ""]
    return "\n".join(out) + "\n"


def templates(out: Path, works: list[str] | None = None, tids: list[str] | None = None, today: str | None = None) -> dict:
    """ZIP with, per portion: the JSON template, the TSV worksheet and the context file."""
    entries, summary = [], {}
    for work in works or list(WORKS):
        for tid in tids or all_tractates():
            cache = load_cache(tid)
            if not cache:
                continue
            for portion in plan(cache, work):
                base = f"{work}/{tid}/" + part_name(portion["perek"], portion["teil"], "")[:-1]
                data = template(cache, work, portion, today)
                entries.append((base + ".json", (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode()))
                entries.append((base + ".tsv", worksheet(cache, work, portion).encode()))
                entries.append((base + ".kontext.md", context(cache, work, portion).encode()))
                s = summary.setdefault(work, {}).setdefault(tid, [0, 0])
                s[0] += 1
                s[1] += len(portion["ids"])
    out.write_bytes(_zip(entries))
    return summary


# ------------------------------------------------------------------ reading translations
def parse_tsv(text: str):
    head, en, notes, intros, review, errors = None, {}, {}, {}, {}, []
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        if line.startswith("#"):
            if head is None and (m := TSV_HEAD.match(line)):
                head = m.groups()
            continue
        key, tab, value = line.partition("\t")
        key, value = key.strip(), value.strip()
        if not tab:
            errors.append(f"line {number}: no tab")
            continue
        if key.startswith("@@"):
            target = intros
            key = key[2:]
        elif key.startswith("@"):
            target, key = notes, key[1:]
        elif key.startswith("!"):
            target, key = review, key[1:]
        else:
            target = en
        if key in target and value:
            errors.append(f"line {number}: {key} twice")
        if value:
            target[key] = value
    return head, en, notes, intros, review, errors


def note_problems(text: str) -> list[str]:
    found = []
    if re.search(r"<[^>]*>", ALLOWED_TAGS.sub("", text)):
        found.append("tag not allowed in note")
    if HEBREW.search(re.sub(r'<span lang="he" dir="rtl">.*?</span>', "", text)):
        found.append("Hebrew outside <span lang=\"he\"> in note")
    if text.count("<b>") != text.count("</b>") or text.count("<i>") != text.count("</i>"):
        found.append("unbalanced tags in note")
    return found


def read_part(path: Path, cache, work: str) -> tuple[dict, dict, list[str]]:
    """One file of a folder -> (entries id -> {en, note, translator, date, part}, intros, problems)."""
    tid = cache["tractate"]
    name = path.name
    m = PART.match(name)
    if not m:
        return {}, {}, [f"{name}: name must be perek-NN-teil-KK.json or .tsv"]
    perek, teil, ext = int(m.group(1)), int(m.group(2)), m.group(3)
    portion = find_portion(cache, work, perek, teil)
    if not portion:
        return {}, {}, [f"{name}: unknown portion"]
    he = dict(comments(cache, work))
    found, entries, intros = [], {}, {}
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        return {}, {}, [f"{name}: cannot read ({error})"]
    if ext == "json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError as error:
            return {}, {}, [f"{name}: not valid JSON ({error.msg}, line {error.lineno})"]
        if not isinstance(data, dict) or not all(isinstance(data.get(k, {}), dict) for k in ("comments", "halakhot")):
            return {}, {}, [f"{name}: expected an object with comment and halakhah maps"]
        if (data.get("work"), data.get("masechet"), data.get("perek"), data.get("teil")) != (work, tid, perek, teil):
            return {}, {}, [f"{name}: work/masechet/perek/teil in the file do not match its folder and name"]
        translator, day = str(data.get("translator") or ""), str(data.get("date") or "")
        rows, raw_intros = [], {}
        for cid, e in data.get("comments", {}).items():
            if not isinstance(e, dict):
                found.append(f"{name}: {cid} invalid comment object")
                continue
            rows.append((cid, e.get("en", ""), e.get("note", ""), e.get("h"), e.get("he")))
        for hal, e in data.get("halakhot", {}).items():
            if not isinstance(e, dict):
                found.append(f"{name}: {hal} invalid introduction object")
                continue
            raw_intros[hal] = e.get("note", "")
    else:
        head, en, notes, raw_intros, _, errors = parse_tsv(text)
        found += [f"{name}: {e}" for e in errors]
        if not head or head[:4] != (work, tid, f"{perek:02d}", f"{teil:02d}"):
            return {}, {}, found + [f"{name}: first line must be the '# vorlage {work} {tid} perek-{perek:02d} teil-{teil:02d} stand …' line of its template"]
        if stand(cache, work, portion["ids"]) != head[4]:
            return {}, {}, found + [f"{name}: the Hebrew of this portion changed since the template (stand {head[4]}); make a new template"]
        translator, day = "", ""
        for line in text.splitlines():
            if line.lower().startswith("# translator:"):
                translator = line.split(":", 1)[1].strip()
            if line.lower().startswith("# date:"):
                day = line.split(":", 1)[1].strip()
        rows = [(cid, value, notes.get(cid, ""), fingerprint(he[cid]) if cid in he else None, he.get(cid)) for cid, value in en.items()]
        found += [f"{name}: note for {cid} without English" for cid in notes if cid not in en]
    for cid, english, note, h, hebrew in rows:
        if not isinstance(english, str) or not isinstance(note, str) or (hebrew is not None and not isinstance(hebrew, str)):
            found.append(f"{name}: {cid} invalid text field")
            continue
        if not english:
            continue
        note = note.strip()
        if not ID.match(cid) or cid.split(":")[0] != str(perek):
            found.append(f"{name}: {cid} is not in perek {perek}")
        elif cid not in he:
            found.append(f"{name}: {cid} is not in the text cache")
        elif cid not in portion["ids"]:
            found.append(f"{name}: {cid} not in this portion")
        elif h != fingerprint(he[cid]) or (hebrew is not None and fingerprint(hebrew) != h):
            found.append(f"{name}: {cid} Hebrew changed since the template (not shown)")
        elif p := problems(he[cid], english) + (note_problems(note) if note else []):
            found += [f"{name}: {cid}: {x}" for x in p]
        else:
            entries[cid] = {"en": english, "note": note, "translator": translator, "date": day, "part": name}
    for h, note in raw_intros.items():
        if not isinstance(note, str):
            found.append(f"{name}: {h} invalid introduction text")
            continue
        if not clean(note):
            continue
        if not HAL.match(h) or h not in portion["halakhot"]:
            found.append(f"{name}: introduction {h} is not in this portion")
        elif p := note_problems(note):
            found += [f"{name}: introduction {h}: {x}" for x in p]
        else:
            intros[h] = {"note": note, "translator": translator, "part": name}
    return entries, intros, found


def approval(store: Path | None = None) -> dict | None:
    path = (store or STORE) / APPROVAL
    try:
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None
    except json.JSONDecodeError:
        return None


def covered(policy: dict | None, work: str, tid: str) -> bool:
    if not isinstance(policy, dict) or not isinstance(policy.get("works"), list) or not isinstance(policy.get("revoked", []), list):
        return False
    if work not in policy["works"] or tid in policy.get("revoked", []):
        return False
    scope = policy.get("tractates", "all")
    return scope == "all" or (isinstance(scope, list) and tid in scope)


def collect(tid: str, cache, work: str, store: Path | None = None) -> dict:
    """Everything the build needs for one tractate and work."""
    store = store or STORE
    folder = store / work / tid
    entries, intros, found, files = {}, {}, [], []
    if folder.is_dir():
        for path in sorted(folder.iterdir()):
            if path.name.startswith(".") or path.suffix in (".md",) or path.name == ".keep":
                continue
            files.append(path.name)
            e, i, f = read_part(path, cache, work)
            for cid, value in e.items():
                if cid in entries:
                    found.append(f"{path.name}: {cid} already in {entries[cid]['part']} (first file kept)")
                else:
                    entries[cid] = value
            for h, value in i.items():
                intros.setdefault(h, value)
            found += f
    main = store / work / f"{tid}.en.json"
    if main.exists():
        he = dict(comments(cache, work))
        files.append(main.name)
        try:
            data = json.loads(main.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or not isinstance(data.get("comments"), dict):
                raise ValueError("expected a comments object")
            fixes = data["comments"]
        except (OSError, ValueError) as error:
            fixes = {}
            found.append(f"{main.name}: not valid JSON ({error})")
        for cid, fix in fixes.items():
            if not isinstance(fix, dict):
                found.append(f"{main.name}: {cid} invalid correction object")
                continue
            prev = entries.get(cid, {})
            note = fix.get("note", prev.get("note", ""))
            translator = fix.get("translator", prev.get("translator", ""))
            if fix.get("status") == "revoked":
                entries.pop(cid, None)
            elif (cid in he and isinstance(fix.get("en"), str) and fix.get("h") == fingerprint(he[cid])
                  and not problems(he[cid], fix["en"]) and isinstance(note, str) and not note_problems(note)
                  and isinstance(translator, str)):
                entries[cid] = {**prev, "en": fix["en"], "note": note.strip(), "part": main.name, "translator": translator}
            else:
                found.append(f"{main.name}: {cid} correction not applied (Hebrew changed, markup or id)")
    policy = approval(store)
    _, notes, need_intro = requirements(cache, work)
    held = []
    if isinstance(policy, dict) and policy.get("mikdash_note_required", True):
        held = sorted((cid for cid in entries if cid in notes and not clean(entries[cid].get("note", "")).strip()), key=key_of)
    shown = {} if not covered(policy, work, tid) else {cid: v for cid, v in entries.items() if cid not in held}
    return {"files": files, "entries": entries, "shown": shown, "held": held,
            "intros": intros if covered(policy, work, tid) else {}, "problems": found,
            "missing_intros": sorted((h for h in need_intro if h not in intros and any(c.startswith(h + ":") for c in shown)), key=key_of),
            "approved": covered(policy, work, tid), "total": len(comments(cache, work))}


# ------------------------------------------------------------------ CLI helpers
def make(tid: str, work: str, perek: int, teil: int, sheet: Path, store: Path | None = None, cache=None,
         today: str | None = None, translator: str = "Claude (Anthropic), AI-assisted translation", force: bool = False) -> Path:
    """A filled worksheet -> the JSON part (same checks as the build; every comment must be present)."""
    store = store or STORE
    cache = cache or load_cache(tid)
    portion = find_portion(cache, work, perek, teil)
    if not portion:
        raise ValueError(f"No portion perek {perek} teil {teil} for {work} on {tid}")
    entries, intros, found = read_part(sheet if PART.match(sheet.name) else _renamed(sheet, perek, teil), cache, work)
    head, en, notes, raw_intros, review, _ = parse_tsv(sheet.read_text(encoding="utf-8"))
    missing = [cid for cid in portion["ids"] if cid not in en]
    found += [f"missing {cid}" for cid in missing]
    need = template(cache, work, portion)
    found += [f"Beit HaMikdash note missing @{cid}" for cid, e in need["comments"].items() if e["note_required"] and not notes.get(cid)]
    found += [f"introduction missing @@{h}" for h in need["halakhot"] if not raw_intros.get(h)]
    found += [f"not in this portion {cid}" for cid in en if cid not in portion["ids"]]
    if found:
        raise ValueError("\n".join(found))
    data = template(cache, work, portion, today)
    data["translator"], data["date"] = translator, today or date.today().isoformat()
    for cid, e in data["comments"].items():
        e["en"], e["note"] = entries[cid]["en"], entries[cid].get("note", "")
    for h in data["halakhot"]:
        data["halakhot"][h]["note"] = intros.get(h, {}).get("note", "")
    if review:
        data["review"] = review
    target = store / work / tid / part_name(perek, teil)
    if target.exists() and not force:
        raise FileExistsError(f"{target.name} exists; use {tid}.en.json for corrections")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return target


def _renamed(sheet: Path, perek: int, teil: int) -> Path:
    import tempfile
    folder = Path(tempfile.mkdtemp())
    target = folder / part_name(perek, teil, "tsv")
    target.write_bytes(sheet.read_bytes())
    return target


def check(store: Path | None = None, works: list[str] | None = None) -> dict:
    report = {}
    for work in works or list(WORKS):
        for tid in all_tractates():
            if not ((store or STORE) / work / tid).is_dir() and not ((store or STORE) / work / f"{tid}.en.json").exists():
                continue
            cache = load_cache(tid)
            if cache:
                report[(work, tid)] = collect(tid, cache, work, store)
    return report


def status(store: Path | None = None, works: list[str] | None = None):
    rows = []
    for work in works or list(WORKS):
        for tid in all_tractates():
            cache = load_cache(tid)
            if not cache:
                continue
            c = collect(tid, cache, work, store)
            portions = plan(cache, work)
            done = sum(all(cid in c["shown"] for cid in part["ids"]) for part in portions)
            rows.append((work, tid, done, len(portions), len(c["shown"]), c["total"], len(c["held"]), len(c["problems"])))
    return rows


def downloads(tid: str, cache, work: str, store: Path | None = None) -> dict | None:
    c = collect(tid, cache, work, store)
    if not c["shown"]:
        return None
    policy = approval(store) or {}
    classes = classes_of(cache)
    out = []
    for cid, he in comments(cache, work):
        row = {"id": cid, "he": clean(he)}
        tier = mikdash.tier_of(classes, cid)
        if tier:
            row["temple"] = tier
        if cid in c["shown"]:
            e = c["shown"][cid]
            row.update(en=e["en"], source="beit-midrash", part=e["part"])
            if e.get("note"):
                row["note"] = e["note"]
        out.append(row)
    translators = sorted({e["translator"] for e in c["shown"].values() if e.get("translator")})
    return {"work": f"{WORKS[work].name} on {cache['source']}", "masechet": tid,
            "hebrew": {"edition": cache["credits"].get(work, {}).get("title", ""), "license": "Public Domain"},
            "english": {"beit-midrash": {"title": "Beit Midrash translation (AI-assisted)", "translators": translators,
                                         **({"approved_by": policy["by"]} if policy.get("by") else {}),
                                         **({"license": policy["license"]} if policy.get("license") else {})}},
            "introductions": {h: v["note"] for h, v in sorted(c["intros"].items(), key=lambda kv: key_of(kv[0]))},
            "comments": out}


def export(output: Path, store: Path | None = None, caches: dict | None = None) -> int:
    """downloads/<work>/<masechet>.zip for every tractate with shown English. Only the ZIP (it holds the JSON):
    the website has a size limit (reader/build.py READER_BYTE_LIMIT)."""
    count = 0
    for work in WORKS:
        for tid in all_tractates():
            cache = (caches or {}).get(tid) or load_cache(tid)
            data = downloads(tid, cache, work, store) if cache else None
            if not data:
                continue
            target = output / "downloads" / work
            target.mkdir(parents=True, exist_ok=True)
            blob = (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
            (target / f"{tid}.zip").write_bytes(_zip([(f"{work}/{tid}.json", blob)]))
            count += 1
    return count


def remove(output: Path) -> None:
    """Take the downloads written by export() out again (used when the site would exceed its size limit)."""
    for work in WORKS:
        for tid in all_tractates():
            (output / "downloads" / work / f"{tid}.zip").unlink(missing_ok=True)


def bundle(tid: str, work: str, out: Path, store: Path | None = None) -> Path:
    folder = (store or STORE) / work / tid
    files = sorted(p for p in folder.glob("perek-*") if PART.match(p.name)) if folder.is_dir() else []
    if not files:
        raise ValueError("No parts to bundle")
    out.write_bytes(_zip([(f"reader/lehrhaus/translations/{work}/{tid}/{p.name}", p.read_bytes()) for p in files]))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("status"); p.add_argument("--work", choices=list(WORKS))
    p = sub.add_parser("plan"); p.add_argument("masechet"); p.add_argument("--work", choices=list(WORKS), default="korban-haedah")
    p = sub.add_parser("templates"); p.add_argument("out", type=Path); p.add_argument("--work", choices=list(WORKS), nargs="*")
    p.add_argument("--masechet", nargs="*"); p.add_argument("--date")
    p = sub.add_parser("template"); p.add_argument("masechet"); p.add_argument("perek", type=int); p.add_argument("teil", type=int)
    p.add_argument("--work", choices=list(WORKS), default="korban-haedah"); p.add_argument("--dir", type=Path, default=Path("."))
    p = sub.add_parser("make"); p.add_argument("masechet"); p.add_argument("perek", type=int); p.add_argument("teil", type=int)
    p.add_argument("worksheet", type=Path); p.add_argument("--work", choices=list(WORKS), default="korban-haedah")
    p.add_argument("--date"); p.add_argument("--translator", default="Claude (Anthropic), AI-assisted translation")
    p.add_argument("--force", action="store_true")
    sub.add_parser("check")
    p = sub.add_parser("bundle"); p.add_argument("masechet"); p.add_argument("out", type=Path)
    p.add_argument("--work", choices=list(WORKS), default="korban-haedah")
    p = sub.add_parser("export"); p.add_argument("output", type=Path)
    a = ap.parse_args(argv)
    if a.cmd == "status":
        print(f"{'work':14} {'masechet':14} {'teile':>9} {'shown':>7} {'comments':>9} {'held':>5} {'issues':>6}")
        for work, tid, done, total, shown, count, held, issues in status(works=[a.work] if a.work else None):
            print(f"{work:14} {tid:14} {done:>4}/{total:<4} {shown:>7} {count:>9} {held:>5} {issues:>6}")
    elif a.cmd == "plan":
        cache = load_cache(a.masechet)
        classes, notes, intros = requirements(cache, a.work)
        for p in plan(cache, a.work):
            kern = [h for h in p["halakhot"] if classes.get(h, {}).get("tier") == "kern"]
            print(f"{part_name(p['perek'], p['teil']):24} {len(p['ids']):4} comments  halakhot {p['halakhot'][0]}–{p['halakhot'][-1]}"
                  f"  notes {sum(c in notes for c in p['ids']):3}" + (f"  KERN {','.join(kern)}" if kern else ""))
    elif a.cmd == "templates":
        summary = templates(a.out, a.work, a.masechet, a.date)
        for work, rows in summary.items():
            print(work, sum(v[0] for v in rows.values()), "portions,", sum(v[1] for v in rows.values()), "comments")
    elif a.cmd == "template":
        cache = load_cache(a.masechet)
        portion = find_portion(cache, a.work, a.perek, a.teil)
        if not portion:
            raise SystemExit("no such portion")
        a.dir.mkdir(parents=True, exist_ok=True)
        base = a.dir / part_name(a.perek, a.teil, "")[:-1]
        Path(str(base) + ".json").write_text(json.dumps(template(cache, a.work, portion), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        Path(str(base) + ".tsv").write_text(worksheet(cache, a.work, portion), encoding="utf-8")
        Path(str(base) + ".kontext.md").write_text(context(cache, a.work, portion), encoding="utf-8")
        print(base)
    elif a.cmd == "make":
        print(make(a.masechet, a.work, a.perek, a.teil, a.worksheet, today=a.date, translator=a.translator, force=a.force))
    elif a.cmd == "check":
        report = check()
        bad = 0
        for (work, tid), c in report.items():
            print(f"{work} {tid}: {len(c['shown'])} shown, {len(c['held'])} held (Beit HaMikdash note missing), {len(c['problems'])} problems")
            for line in c["problems"] + [f"held: {x}" for x in c["held"]] + [f"introduction missing: {h}" for h in c["missing_intros"]]:
                print("   ", line)
            bad += len(c["problems"])
        print("all files pass" if not bad else f"{bad} problems")
        return 1 if bad else 0
    elif a.cmd == "bundle":
        print(bundle(a.masechet, a.work, a.out))
    elif a.cmd == "export":
        print(export(a.output), "downloads")
    return 0


if __name__ == "__main__":
    sys.exit(main())
