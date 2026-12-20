"""Penei Moshe on Yerushalmi Shekalim in English for the Beit Midrash, stored and served locally.

Daf Yomi learns Shekalim from the Jerusalem Talmud, so it has no Rashi. Its commentary in the guided
learning is Penei Moshe (with Korban HaEdah), from reader/talmud/special/shekalim.json.gz. This module
gives both commentaries (via korban_haedah.py) the same treatment as reader/lehrhaus/rashi.py: parts that are only uploaded, a
fingerprint of the Hebrew, a standing approval, public downloads, and no network at any point.

Layout (reader/lehrhaus/translations/penei-moshe/):
  approval.json                         standing approval, licence
  <masechet>.en.json                    main file: corrections and revocations (wins over the parts)
  <masechet>/perek-NN.json              one part = one chapter

A comment's id is the Sefaria section of the Yerushalmi and its place there: Penei Moshe on
Jerusalem Talmud Shekalim 1:1:2, second comment -> "1:1:2:2".

  python3 reader/lehrhaus/penei_moshe.py status
  python3 reader/lehrhaus/penei_moshe.py prefill shekalim 1            worksheet for chapter 1
  python3 reader/lehrhaus/penei_moshe.py make shekalim 1 worksheet.tsv  checks it and writes the part
  python3 reader/lehrhaus/penei_moshe.py check
  python3 reader/lehrhaus/penei_moshe.py bundle shekalim --perakim 1 2 --out lieferung.zip [--complete]
  python3 reader/lehrhaus/penei_moshe.py export _site                   public downloads (also run by the build)
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lehrhaus.rashi import ALLOWED_TAGS, HEBREW, TRANSLATOR, _zip, clean, fingerprint, ratio, read_worksheet  # noqa: E402

HERE = Path(__file__).resolve().parent
READER = HERE.parent
SPECIAL = READER / "talmud" / "special"
STORE = HERE / "translations" / "penei-moshe"
WORK = "penei-moshe"
TRACTATES = ("shekalim",)
CREDIT = "Beit Midrash translation (AI-assisted, Claude)"
ID = re.compile(r"^(\d+):(\d+):(\d+):(\d+)$")
PEREK = re.compile(r"^perek-(\d{2})\.json$")
_SHOWN: dict = {}


@dataclass(frozen=True)
class Commentary:
    key: str
    name: str
    translator: str
    credit: str

    def folder(self):
        return STORE if self.key == WORK else HERE / "translations" / self.key


PENEI = Commentary(WORK, "Penei Moshe", TRANSLATOR, CREDIT)


def order_key(cid: str):
    return tuple(int(x) for x in ID.match(cid).groups())


def load_cache(tid: str, folder: Path | None = None):
    path = (folder or SPECIAL) / f"{tid}.json.gz"
    if not path.exists():
        return None
    with gzip.open(path, "rt", encoding="utf-8") as file:
        return json.load(file)


def comments(cache, chapter: int | None = None, *, work=PENEI):
    """[(id, Hebrew, English of the Yerushalmi section)] in order, for one chapter or all."""
    rows = []
    keys = sorted(cache["sections"], key=lambda k: tuple(int(x) for x in k.split(":")))
    for key in keys:
        if chapter is not None and int(key.split(":")[0]) != chapter:
            continue
        section = cache["sections"][key]
        for c, he in enumerate(section.get("comments", {}).get(work.key, [])):
            rows.append((f"{key}:{c + 1}", he, section.get("en", "")))
    return rows


def chapters(cache, *, work=PENEI) -> list[int]:
    return sorted({int(cid.split(":")[0]) for cid, _, _ in comments(cache, work=work)})


def part_name(chapter: int) -> str:
    return f"perek-{chapter:02d}.json"


# ------------------------------------------------------------------ store
def approval(store: Path | None = None):
    path = (store or STORE) / "approval.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def parts(tid: str, store: Path | None = None) -> list[Path]:
    folder = (store or STORE) / tid
    return sorted(folder.glob("perek-*.json")) if folder.is_dir() else []


def load(tid: str, store: Path | None = None) -> dict:
    store = store or STORE
    merged = {}
    for file in parts(tid, store):
        part = json.loads(file.read_text(encoding="utf-8"))
        for cid, entry in part["comments"].items():
            merged[cid] = {**entry, "status": "approved", "part": file.name, "date": part["date"]}
    main = store / f"{tid}.en.json"
    if main.exists():
        for cid, entry in json.loads(main.read_text(encoding="utf-8")).get("comments", {}).items():
            merged[cid] = {**merged.get(cid, {}), **entry, "part": f"{tid}.en.json"}
    return merged


def visible(tid: str, cache, store: Path | None = None, *, work=PENEI) -> dict[str, str]:
    """id -> English that may be shown: approved and the Hebrew unchanged."""
    store = store or work.folder()
    policy = approval(store)
    if not policy or not cache or policy.get("work", WORK) != work.key:
        return {}
    allowed = policy.get("chapters", {}).get(tid)
    if work != PENEI and not allowed:
        return {}
    known = {cid: he for cid, he, _ in comments(cache, work=work)}
    return {cid: entry["en"] for cid, entry in load(tid, store).items()
            if entry.get("status") == "approved" and entry.get("en") and cid in known
            and (allowed is None or int(cid.split(":")[0]) in allowed)
            and not problems(known[cid], entry["en"])
            and fingerprint(known[cid]) == entry.get("h")}


def apply(record: dict, cache, store: Path | None = None, *, work=PENEI) -> int:
    """Add commentsEn to the passages of one special record (Shekalim) and the credit line."""
    tid = cache["tractate"]
    store = store or work.folder()
    key = (work.key, tid, str(store), id(cache))
    if key not in _SHOWN:
        _SHOWN[key] = visible(tid, cache, store, work=work)
    shown = _SHOWN[key]
    added = 0
    for rows in record.get("passages", {}).values():
        for row in rows:
            notes = row.get("comments", {}).get(work.key, [])
            english = [shown.get(f"{row['ref']}:{c + 1}", "") for c in range(len(notes))]
            if any(english) and work.key not in row.get("commentsEn", {}):
                row.setdefault("commentsEn", {})[work.key] = english
                added += sum(1 for e in english if e)
    if added:
        standing = approval(store)
        record["credits"] = {**record["credits"], f"{work.key}_bm": {
            "title": work.credit + (f" · approved by {standing['by']}" if standing.get("by") else ""),
            **({"license": standing["license"]} if standing.get("license") else {}),
            "source": f"../../downloads/{work.key}/{tid}.zip"}}
    return added


# ------------------------------------------------------------------ checking a translation
def problems(he: str, en: str) -> list[str]:
    if not en.strip():
        return ["empty"]
    found = []
    if re.search(r"<[^>]*>", ALLOWED_TAGS.sub("", en)):
        found.append("tag not allowed")
    if HEBREW.search(re.sub(r'<span lang="he" dir="rtl">.*?</span>', "", en)):
        found.append("Hebrew outside <span lang=\"he\">")
    if en.count("<b>") != en.count("</b>") or en.count("<i>") != en.count("</i>"):
        found.append("unbalanced tags")
    if "<b>" in he and "<b>" not in en:
        found.append("lemma not bold")
    return found


def make(tid: str, chapter: int, worksheet: Path, store: Path | None = None, cache=None, today: str | None = None,
         force: bool = False, *, work=PENEI) -> Path:
    store = store or work.folder()
    cache = cache or load_cache(tid)
    wanted = comments(cache, chapter, work=work)
    if not wanted:
        raise ValueError(f"No {work.key} in {tid} chapter {chapter}")
    english, review = read_worksheet(worksheet)
    expected = {cid for cid, _, _ in wanted}
    errors = [f"missing {c}" for c in sorted(expected - set(english), key=order_key)]
    errors += [f"not in this part {c}" for c in english if c not in expected]
    errors += [f"review for unknown id {c}" for c in review if c not in expected]
    entries, warnings = {}, []
    for cid, he, _ in wanted:
        en = english.get(cid, "")
        if cid in english:
            errors += [f"{cid}: {p}" for p in problems(he, en)]
        r = ratio(he, en)
        if en and not 0.8 <= r <= 4.0:
            warnings.append(f"{cid}: length ratio {r:.1f}")
        entries[cid] = {"he": he, "en": en, "h": fingerprint(he)}
    if errors:
        raise ValueError("\n".join(errors))
    target = store / tid / part_name(chapter)
    if target.exists() and not force:
        raise FileExistsError(f"{target.name} exists; parts are never overwritten (use the main file for corrections)")
    cred = cache["credits"].get(work.key, {})
    part = {"work": work.key, "masechet": tid, "perek": chapter, "translator": work.translator,
            "date": today or date.today().isoformat(),
            "source": {"title": f"{work.name} on {cache['source']}", "version": cred.get("title", ""),
                       "license": cred.get("license", "")},
            "comments": entries}
    if review:
        part["review"] = review
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(part, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for w in warnings:
        print("note:", w, file=sys.stderr)
    return target


def check(store: Path | None = None, cache_folder: Path | None = None, *, work=PENEI) -> list[str]:
    store = store or work.folder()
    found = []
    for tid in TRACTATES:
        files = parts(tid, store)
        if not files:
            continue
        cache = load_cache(tid, cache_folder)
        if not cache:
            found.append(f"{tid}: no text cache")
            continue
        known = {cid: he for cid, he, _ in comments(cache, work=work)}
        for file in files:
            part = json.loads(file.read_text(encoding="utf-8"))
            chapter = int(PEREK.match(file.name).group(1)) if PEREK.match(file.name) else None
            if chapter is None or (part.get("work"), part.get("masechet"), part.get("perek")) != (work.key, tid, chapter):
                found.append(f"{tid}/{file.name}: header does not match the file name")
                continue
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", part.get("date", "")) or not part.get("translator"):
                found.append(f"{tid}/{file.name}: date or translator missing")
            for cid, entry in part["comments"].items():
                if not ID.match(cid) or int(cid.split(":")[0]) != chapter:
                    found.append(f"{tid}/{file.name}: {cid} outside the part")
                elif cid not in known:
                    found.append(f"{tid}/{file.name}: {cid} not in the text cache")
                elif fingerprint(known[cid]) != entry.get("h") or fingerprint(entry.get("he", "")) != entry.get("h"):
                    found.append(f"{tid}/{file.name}: {cid} Hebrew changed (not shown)")
                else:
                    found += [f"{tid}/{file.name}: {cid}: {p}" for p in problems(entry["he"], entry["en"])]
    return found


# ------------------------------------------------------------------ worksheets, status, downloads
def prefill(tid: str, chapter: int, cache=None, *, work=PENEI) -> str:
    cache = cache or load_cache(tid)
    lines = [f"# {work.name} on {cache['source']} chapter {chapter} · {part_name(chapter)}",
             "# One line per comment: ID<TAB>English. Lines starting with # are context. !ID<TAB>reason marks a place for review."]
    section = None
    for cid, he, yerushalmi in comments(cache, chapter, work=work):
        sec = cid.rsplit(":", 1)[0]
        if sec != section:
            section = sec
            lines += ["", f"# ── {sec} · Yerushalmi: {clean(yerushalmi)}"]
        lines.append(f"# {cid} {he}")
        lines.append(f"{cid}\t")
    return "\n".join(lines) + "\n"


def status(store: Path | None = None, *, work=PENEI):
    store = store or work.folder()
    rows = []
    for tid in TRACTATES:
        cache = load_cache(tid)
        if not cache:
            continue
        done = {f.name for f in parts(tid, store)}
        plan = chapters(cache, work=work)
        rows.append((tid, sum(part_name(c) in done for c in plan), len(plan),
                     len(visible(tid, cache, store, work=work)), len(comments(cache, work=work))))
    return rows


def downloads(tid: str, cache, store: Path | None = None, *, work=PENEI) -> dict | None:
    store = store or work.folder()
    shown = visible(tid, cache, store, work=work)
    if not shown:
        return None
    entries = load(tid, store)
    standing = approval(store)
    out = []
    for cid, he, _ in comments(cache, work=work):
        row = {"id": cid, "he": clean(he)}
        if cid in shown:
            row.update(en=shown[cid], source="beit-midrash", part=entries[cid].get("part", ""))
        out.append(row)
    return {"work": f"{work.name} on {cache['source']}", "masechet": tid,
            "hebrew": {"edition": cache["credits"].get(work.key, {}).get("title", ""), "license": "Public Domain"},
            "english": {"beit-midrash": {"title": work.credit,
                                         **({"approved_by": standing["by"]} if standing.get("by") else {}),
                                         **({"license": standing["license"]} if standing.get("license") else {})}},
            "comments": out}


def export(output: Path, store: Path | None = None, caches: dict | None = None, *, work=PENEI) -> int:
    """Public downloads: downloads/<work>/<masechet>.json and .zip."""
    target = output / "downloads" / work.key
    count = 0
    for tid in TRACTATES:
        cache = (caches or {}).get(tid) or load_cache(tid)
        data = downloads(tid, cache, store, work=work) if cache else None
        if not data:
            continue
        target.mkdir(parents=True, exist_ok=True)
        blob = (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        (target / f"{tid}.json").write_bytes(blob)
        (target / f"{tid}.zip").write_bytes(_zip([(f"{work.key}/{tid}.json", blob)]))
        count += 1
    return count


def bundle(tid: str, numbers: list[int] | None, out: Path, store: Path | None = None, complete: bool = False, *, work=PENEI) -> Path:
    store = store or work.folder()
    files = [f for f in parts(tid, store) if numbers is None or int(PEREK.match(f.name).group(1)) in numbers]
    if not files:
        raise ValueError("No parts to bundle")
    entries = [(f"{work.key}/{tid}/{f.name}", f.read_bytes()) for f in files]
    if complete:
        data = downloads(tid, load_cache(tid), store, work=work)
        if data:
            entries.append((f"{tid}.{work.key}.en.json", (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode()))
    out.write_bytes(_zip(entries))
    return out


def main(argv=None, *, work=PENEI):
    ap = argparse.ArgumentParser(description=__doc__ if work == PENEI else work.name + " on Yerushalmi Shekalim", formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    p = sub.add_parser("prefill"); p.add_argument("masechet"); p.add_argument("perek", type=int)
    p = sub.add_parser("make"); p.add_argument("masechet"); p.add_argument("perek", type=int); p.add_argument("worksheet", type=Path)
    p.add_argument("--date"); p.add_argument("--force", action="store_true")
    sub.add_parser("check")
    p = sub.add_parser("bundle"); p.add_argument("masechet"); p.add_argument("--perakim", type=int, nargs="*")
    p.add_argument("--out", type=Path, required=True); p.add_argument("--complete", action="store_true")
    p = sub.add_parser("export"); p.add_argument("output", type=Path)
    a = ap.parse_args(argv)
    if a.cmd == "status":
        print(f"{'masechet':16} {'perakim':>9} {'shown':>7} {'comments':>9}")
        for tid, done, total, shown, count in status(work=work):
            print(f"{tid:16} {done:>4}/{total:<4} {shown:>7} {count:>9}")
    elif a.cmd == "prefill":
        sys.stdout.write(prefill(a.masechet, a.perek, work=work))
    elif a.cmd == "make":
        print(make(a.masechet, a.perek, a.worksheet, today=a.date, force=a.force, work=work))
    elif a.cmd == "check":
        found = check(work=work)
        print("\n".join(found) or "all parts match the text cache")
        return 1 if found else 0
    elif a.cmd == "bundle":
        print(bundle(a.masechet, a.perakim, a.out, complete=a.complete, work=work))
    elif a.cmd == "export":
        print(export(a.output, work=work), "masechtot")
    return 0


if __name__ == "__main__":
    sys.exit(main())
