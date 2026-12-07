"""Rashi in English for the Beit Midrash (guided learning), stored and served locally.

Everything here works on files in the repository only and never opens a network connection.

Layout (reader/lehrhaus/translations/rashi/):
  approval.json                     standing approval, licence and display policy
  <masechet>.en.json                main file: corrections and revocations (wins over the parts)
  <masechet>/teil-NN-<from>-<to>.json   one part = two dafim, uploaded on its own

A comment's id follows Sefaria: Rashi_on_Arakhin.20a.3.1 -> "20a:3:1" (amud, Gemara segment, comment).
Each entry carries the Hebrew ("he") and a fingerprint ("h"); a translation whose Hebrew no longer
matches the text cache is not shown.

  python3 reader/lehrhaus/rashi.py status
  python3 reader/lehrhaus/rashi.py todo arakhin
  python3 reader/lehrhaus/rashi.py prefill arakhin 20 [21]          worksheet for one part
  python3 reader/lehrhaus/rashi.py make arakhin 20 worksheet.tsv    checks it and writes the part
  python3 reader/lehrhaus/rashi.py check
  python3 reader/lehrhaus/rashi.py bundle arakhin --teile 10 11 12 --out lieferung.zip
  python3 reader/lehrhaus/rashi.py export _site                     public downloads (also run by the build)
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import re
import sys
import zipfile
from datetime import date
from html import unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
READER = HERE.parent
CACHE = READER / "talmud" / "data"
STORE = HERE / "translations" / "rashi"
TRACTATES = READER / "data" / "tractates.json"
TRANSLATOR = "Claude (Anthropic), AI-assisted translation"
CREDIT = "Beit Midrash translation (AI-assisted, Claude)"
ALLOWED_TAGS = re.compile(r"</?(?:b|i)>|<span lang=\"he\" dir=\"rtl\">|</span>")
HEBREW = re.compile(r"[֐-׿]")
ID = re.compile(r"^(\d+)([ab]):(\d+):(\d+)$")
TEIL = re.compile(r"^teil-(\d{2,3})-(\d+)-(\d+)\.json$")
ZIP_TIME = (2026, 1, 1, 0, 0, 0)
_SHOWN: dict = {}             # per build: what each masechet may show


# ------------------------------------------------------------------ basics
def fingerprint(he: str) -> str:
    letters = "".join(ch for ch in unescape(he) if "א" <= ch <= "ת")
    return hashlib.sha1(letters.encode("utf-8")).hexdigest()[:8]


def order_key(cid: str):
    daf, amud, seg, n = ID.match(cid).groups()
    return int(daf), amud, int(seg), int(n)


def tractates():
    return {t["id"]: t for t in json.loads(TRACTATES.read_text(encoding="utf-8"))["tractates"]}


def load_cache(tid: str, folder: Path | None = None):
    path = (folder or CACHE) / f"{tid}.json.gz"
    if not path.exists():
        return None
    with gzip.open(path, "rt", encoding="utf-8") as file:
        return json.load(file)


def rashi_dafim(cache) -> list[int]:
    return sorted(int(d) for d, amudim in cache["dafim"].items()
                  if any(any(row) for a in amudim.values() for row in a.get("rashi", [])))


def plan(tid: str, cache=None) -> list[tuple[int, int, int]]:
    """Fixed parts of two dafim from the first daf; the last part takes an odd daf left over."""
    cache = cache or load_cache(tid)
    dafim = rashi_dafim(cache) if cache else []
    if not dafim:
        return []
    first = tractates()[tid]["first_daf"]
    last = dafim[-1]
    parts = []
    for start in range(first, last + 1, 2):
        end = min(start + 1, last)
        if start == last and parts:            # one daf left over: joins the previous part
            n, s, _ = parts.pop()
            parts.append((n, s, last))
        else:
            parts.append(((start - first) // 2 + 1, start, end))
    return [p for p in parts if any(p[1] <= d <= p[2] for d in dafim)]


def part_for(tid: str, daf: int, cache=None):
    return next((p for p in plan(tid, cache) if p[1] <= daf <= p[2]), None)


def part_name(n: int, start: int, end: int) -> str:
    return f"teil-{n:02d}-{start}-{end}.json"


def clean(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", unescape(html or ""))).strip()


def comments(cache, start: int, end: int):
    """[(id, Hebrew, Sefaria English or "", Gemara English of the segment)] in order."""
    rows = []
    for daf in range(start, end + 1):
        for amud in ("a", "b"):
            data = cache["dafim"].get(str(daf), {}).get(amud)
            if not data:
                continue
            english = data.get("rashi_en", [])
            for s, row in enumerate(data.get("rashi", [])):
                for c, he in enumerate(row):
                    en = english[s][c] if s < len(english) and c < len(english[s]) else ""
                    gemara = data["en"][s] if s < len(data["en"]) else ""
                    rows.append((f"{daf}{amud}:{s + 1}:{c + 1}", he, en, gemara))
    return rows


# ------------------------------------------------------------------ store
def approval(store: Path | None = None):
    path = (store or STORE) / "approval.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def parts(tid: str, store: Path | None = None) -> list[Path]:
    folder = (store or STORE) / tid
    return sorted((p for p in folder.glob("teil-*.json")), key=lambda p: int(TEIL.match(p.name).group(1))) if folder.is_dir() else []


def load(tid: str, store: Path | None = None) -> dict:
    """All entries of a masechet: parts first, then the main file on top."""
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


def visible(tid: str, cache, store: Path | None = None) -> dict[str, str]:
    """id -> English that may be shown: approved, Hebrew unchanged, and no Sefaria English there."""
    standing = approval(store)
    if not standing or not cache:
        return {}
    shown = {}
    for cid, entry in load(tid, store).items():
        if entry.get("status") == "revoked" or not entry.get("en"):
            continue
        m = ID.match(cid)
        if not m:
            continue
        daf, amud, seg, n = m.groups()
        data = cache["dafim"].get(daf, {}).get(amud, {})
        rows = data.get("rashi", [])
        s, c = int(seg) - 1, int(n) - 1
        if s >= len(rows) or c >= len(rows[s]) or fingerprint(rows[s][c]) != entry.get("h"):
            continue
        sefaria = data.get("rashi_en", [])
        if standing.get("policy", "sefaria-first") == "sefaria-first" and s < len(sefaria) and c < len(sefaria[s]) and sefaria[s][c]:
            continue
        shown[cid] = entry["en"]
    return shown


def apply(record: dict, tid: str, daf: int, cache, store: Path | None = None) -> int:
    """Fill rashi_en of one daf record from the store and mark each comment's source (s / b)."""
    key = (tid, str(store or STORE), id(cache))
    if key not in _SHOWN:
        _SHOWN[key] = visible(tid, cache, store)
    shown = _SHOWN[key]
    added = 0
    # copies, never the lists of the shared text cache
    record["rashi_en"] = {amud: [list(r) for r in rows] for amud, rows in record.get("rashi_en", {}).items()}
    for amud, rows in record.get("rashi", {}).items():
        english = record["rashi_en"].setdefault(amud, [[""] * len(r) for r in rows])
        english += [[""] * len(r) for r in rows[len(english):]]
        by = []
        for s, row in enumerate(rows):
            english[s] = (english[s] + [""] * len(row))[:len(row)]
            marks = []
            for c in range(len(row)):
                cid = f"{daf}{amud}:{s + 1}:{c + 1}"
                if english[s][c]:
                    marks.append("s")
                elif cid in shown:
                    english[s][c] = shown[cid]
                    marks.append("b")
                    added += 1
                else:
                    marks.append("")
            by.append(marks)
        record.setdefault("rashi_en_by", {})[amud] = by
    if added:
        standing = approval(store)
        record["credits"] = {**record["credits"], "rashi_bm": {
            "title": f"{CREDIT} · approved by {standing['by']}", "license": standing.get("license", "CC0"),
            "source": f"../../downloads/rashi/{tid}.zip"}}
    if not any(m for marks in record.get("rashi_en_by", {}).values() for row in marks for m in row):
        record.pop("rashi_en", None)
        record.pop("rashi_en_by", None)
    return added


# ------------------------------------------------------------------ checking a translation
def problems(cid: str, he: str, en: str) -> list[str]:
    found = []
    if not en.strip():
        return ["empty"]
    rest = ALLOWED_TAGS.sub("", en)
    if re.search(r"<[^>]*>", rest):
        found.append("tag not allowed")
    outside = re.sub(r'<span lang="he" dir="rtl">.*?</span>', "", en)
    if HEBREW.search(outside):
        found.append("Hebrew outside <span lang=\"he\">")
    if en.count("<b>") != en.count("</b>") or en.count("<i>") != en.count("</i>"):
        found.append("unbalanced tags")
    if " - " in he[:120] and not en.lstrip().startswith("<b>"):
        found.append("lemma not bold")
    return found


def ratio(he: str, en: str) -> float:
    return len(clean(en).split()) / max(1, len(clean(he).split()))


def read_worksheet(path: Path):
    english, review = {}, {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        key, _, text = line.partition("\t")
        if key.startswith("!"):
            review[key[1:].strip()] = text.strip()
        else:
            if key.strip() in english:
                raise ValueError(f"{key} appears twice")
            english[key.strip()] = text.strip()
    return english, review


def make(tid: str, daf: int, worksheet: Path, store: Path | None = None, cache=None, today: str | None = None,
         force: bool = False) -> Path:
    store = store or STORE
    cache = cache or load_cache(tid)
    n, start, end = part_for(tid, daf, cache) or (None, None, None)
    if n is None:
        raise ValueError(f"No Rashi part for {tid} {daf}")
    english, review = read_worksheet(worksheet)
    wanted = [(cid, he) for cid, he, en, _ in comments(cache, start, end) if not en]
    expected = {cid for cid, _ in wanted}
    missing = [cid for cid in expected if cid not in english]
    extra = [cid for cid in english if cid not in expected]
    errors = [f"missing {c}" for c in sorted(missing, key=order_key)] + [f"not in this part {c}" for c in extra]
    entries, warnings = {}, []
    for cid, he in wanted:
        en = english.get(cid, "")
        errors += [f"{cid}: {p}" for p in problems(cid, he, en)] if cid in english else []
        r = ratio(he, en)
        if en and not 0.8 <= r <= 4.0:
            warnings.append(f"{cid}: length ratio {r:.1f}")
        entries[cid] = {"he": he, "en": en, "h": fingerprint(he)}
    unknown = [c for c in review if c not in expected]
    errors += [f"review for unknown id {c}" for c in unknown]
    if errors:
        raise ValueError("\n".join(errors))
    target = store / tid / part_name(n, start, end)
    if target.exists() and not force:
        raise FileExistsError(f"{target.name} exists; parts are never overwritten (use the main file for corrections)")
    cred = cache["credits"].get("rashi", {})
    part = {"work": "rashi", "masechet": tid, "teil": n, "range": f"{start}-{end}", "translator": TRANSLATOR,
            "date": today or date.today().isoformat(),
            "source": {"title": f"Rashi on {cache['sefaria']}", "version": cred.get("title", ""), "fetched": cache.get("fetched", "")},
            "comments": entries}
    if review:
        part["review"] = review
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(part, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for w in warnings:
        print("note:", w, file=sys.stderr)
    return target


def check(store: Path | None = None, cache_folder: Path | None = None) -> list[str]:
    store = store or STORE
    found = []
    folders = sorted(p for p in store.iterdir() if p.is_dir()) if store.is_dir() else []
    for folder in folders:
        tid = folder.name
        cache = load_cache(tid, cache_folder)
        if not cache:
            found.append(f"{tid}: no text cache")
            continue
        known = {cid: he for cid, he, _, _ in comments(cache, 0, 10 ** 4)}
        layout = {part_name(*p): p for p in plan(tid, cache)}
        for file in parts(tid, store):
            part = json.loads(file.read_text(encoding="utf-8"))
            if file.name not in layout:
                found.append(f"{tid}/{file.name}: name does not match the part plan")
                continue
            n, start, end = layout[file.name]
            if (part.get("work"), part.get("masechet"), part.get("teil"), part.get("range")) != ("rashi", tid, n, f"{start}-{end}"):
                found.append(f"{tid}/{file.name}: header does not match the file name")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", part.get("date", "")) or not part.get("translator"):
                found.append(f"{tid}/{file.name}: date or translator missing")
            for cid, entry in part["comments"].items():
                m = ID.match(cid)
                if not m or not start <= int(m.group(1)) <= end:
                    found.append(f"{tid}/{file.name}: {cid} outside the part")
                elif cid not in known:
                    found.append(f"{tid}/{file.name}: {cid} not in the text cache")
                elif fingerprint(known[cid]) != entry.get("h") or fingerprint(entry.get("he", "")) != entry.get("h"):
                    found.append(f"{tid}/{file.name}: {cid} Hebrew changed (not shown)")
                else:
                    found += [f"{tid}/{file.name}: {cid}: {p}" for p in problems(cid, entry["he"], entry["en"])]
    return found


# ------------------------------------------------------------------ worksheets, status, downloads
def prefill(tid: str, start: int, end: int | None = None, cache=None) -> str:
    cache = cache or load_cache(tid)
    n, s, e = part_for(tid, start, cache)
    lines = [f"# Rashi on {cache['sefaria']} {s}-{e} · {part_name(n, s, e)}",
             "# One line per comment: ID<TAB>English. Lines starting with # are context. !ID<TAB>reason marks a place for review."]
    segment = None
    for cid, he, en, gemara in comments(cache, s, e):
        seg = cid.rsplit(":", 1)[0]
        if seg != segment:
            segment = seg
            lines += ["", f"# ── {seg} · Gemara: {clean(gemara)}"]
        lines.append(f"# {cid} {he}")
        lines.append(f"#   (Sefaria English exists, not translated: {clean(en)})" if en else f"{cid}\t")
    return "\n".join(lines) + "\n"


def status(store: Path | None = None):
    rows = []
    for tid, t in tractates().items():
        cache = load_cache(tid)
        if not cache:
            continue
        p = plan(tid, cache)
        if not p:
            continue
        done = {f.name for f in parts(tid, store)}
        total = sum(1 for _ in comments(cache, 0, 10 ** 4))
        shown = len(visible(tid, cache, store))
        rows.append((tid, sum(part_name(*x) in done for x in p), len(p), shown, total))
    return rows


def downloads(tid: str, cache, store: Path | None = None) -> dict | None:
    """Every Rashi comment of a masechet with the English shown in the Beit Midrash."""
    shown = visible(tid, cache, store)
    entries = load(tid, store)
    if not shown:
        return None
    standing = approval(store)
    out = []
    for cid, he, sefaria, _ in comments(cache, 0, 10 ** 4):
        row = {"id": cid, "he": clean(he)}
        if cid in shown:
            row.update(en=shown[cid], source="beit-midrash", part=entries[cid].get("part", ""))
        elif sefaria:
            row.update(en=sefaria, source="sefaria-community")
        out.append(row)
    return {"work": f"Rashi on {cache['sefaria']}", "masechet": tid,
            "hebrew": {"edition": cache["credits"].get("rashi", {}).get("title", ""), "license": "Public Domain"},
            "english": {"beit-midrash": {"title": CREDIT, "approved_by": standing["by"], "license": standing.get("license", "CC0")},
                        "sefaria-community": cache["credits"].get("rashi_en", {})},
            "comments": out}


def _zip(entries: list[tuple[str, bytes]]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in entries:
            info = zipfile.ZipInfo(name, ZIP_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
    return buffer.getvalue()


def export(output: Path, store: Path | None = None, caches: dict | None = None) -> int:
    """Public downloads: downloads/rashi/<masechet>.json and .zip, rashi-en-all.zip, index.json."""
    target = output / "downloads" / "rashi"
    everything, index = [], []
    for tid in tractates():
        cache = (caches or {}).get(tid) or load_cache(tid)
        if not cache or "dafim" not in cache:
            continue
        data = downloads(tid, cache, store)
        if not data:
            continue
        target.mkdir(parents=True, exist_ok=True)
        blob = (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
        (target / f"{tid}.json").write_bytes(blob)
        (target / f"{tid}.zip").write_bytes(_zip([(f"rashi/{tid}.json", blob)]))
        everything.append((f"rashi/{tid}.json", blob))
        index.append({"masechet": tid, "comments": len(data["comments"]),
                      "beit_midrash": sum(1 for c in data["comments"] if c.get("source") == "beit-midrash")})
    if everything:
        (target / "rashi-en-all.zip").write_bytes(_zip(everything))
        (target / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return len(everything)


def bundle(tid: str, numbers: list[int] | None, out: Path, store: Path | None = None, complete: bool = False) -> Path:
    store = store or STORE
    files = [f for f in parts(tid, store) if numbers is None or int(TEIL.match(f.name).group(1)) in numbers]
    if not files:
        raise ValueError("No parts to bundle")
    entries = [(f"rashi/{tid}/{f.name}", f.read_bytes()) for f in files]
    if complete:
        data = downloads(tid, load_cache(tid), store)
        if data:
            entries.append((f"{tid}.rashi.en.json", (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode()))
    out.write_bytes(_zip(entries))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    p = sub.add_parser("todo"); p.add_argument("masechet")
    p = sub.add_parser("prefill"); p.add_argument("masechet"); p.add_argument("daf", type=int); p.add_argument("end", type=int, nargs="?")
    p = sub.add_parser("make"); p.add_argument("masechet"); p.add_argument("daf", type=int); p.add_argument("worksheet", type=Path)
    p.add_argument("--date"); p.add_argument("--force", action="store_true")
    sub.add_parser("check")
    p = sub.add_parser("bundle"); p.add_argument("masechet"); p.add_argument("--teile", type=int, nargs="*")
    p.add_argument("--out", type=Path, required=True); p.add_argument("--complete", action="store_true")
    p = sub.add_parser("export"); p.add_argument("output", type=Path)
    a = ap.parse_args(argv)
    if a.cmd == "status":
        print(f"{'masechet':16} {'parts':>9} {'shown':>7} {'comments':>9}")
        for tid, done, total, shown, comments_ in status():
            print(f"{tid:16} {done:>4}/{total:<4} {shown:>7} {comments_:>9}")
    elif a.cmd == "todo":
        done = {f.name for f in parts(a.masechet)}
        for n, s, e in plan(a.masechet):
            if part_name(n, s, e) not in done:
                print(f"{part_name(n, s, e)}  (dafim {s}-{e})")
    elif a.cmd == "prefill":
        sys.stdout.write(prefill(a.masechet, a.daf, a.end))
    elif a.cmd == "make":
        print(make(a.masechet, a.daf, a.worksheet, today=a.date, force=a.force))
    elif a.cmd == "check":
        found = check()
        print("\n".join(found) or "all parts match the text cache")
        return 1 if found else 0
    elif a.cmd == "bundle":
        print(bundle(a.masechet, a.teile, a.out, complete=a.complete))
    elif a.cmd == "export":
        print(export(a.output), "masechtot")
    return 0


if __name__ == "__main__":
    sys.exit(main())
