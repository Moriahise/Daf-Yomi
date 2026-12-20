"""Bartenura on Mishnah Kinnim and Middot. Local chapter files and bilingual downloads.

Run python reader/lehrhaus/bartenura.py with status, check, prefill, make, export or bundle.
IDs are chapter:mishnah:comment, independent of the printed daf boundaries.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lehrhaus import penei_moshe as chapters
from lehrhaus.rashi import _zip, clean, fingerprint, read_worksheet

WORK = "bartenura"
STORE = Path(__file__).resolve().parent / "translations" / WORK
TRACTATES = ("kinnim", "middot")
CREDIT = "Beit Midrash translation (AI-assisted, ChatGPT)"


def comments(cache, chapter=None):
    for ref in sorted(cache["sections"], key=lambda s: tuple(map(int, s.split(":")))):
        if chapter is None or int(ref.split(":")[0]) == chapter:
            for n, he in enumerate(cache["sections"][ref]["comments"].get(WORK, []), 1):
                yield f"{ref}:{n}", he


def make(tid, chapter, worksheet, store=None):
    cache = chapters.load_cache(tid)
    texts, review = read_worksheet(worksheet)
    wanted = dict(comments(cache, chapter))
    if not wanted or wanted.keys() != texts.keys() or review.keys() - wanted.keys():
        raise ValueError(f"{tid} {chapter}: worksheet must match the complete chapter")
    entries = {}
    for cid, he in wanted.items():
        if errors := chapters.problems(he, texts[cid]):
            raise ValueError(f"{cid}: {errors}")
        entries[cid] = {"he": he, "en": texts[cid], "h": fingerprint(he)}
    source = cache["credits"][WORK]
    part = {"work": WORK, "masechet": tid, "perek": chapter, "translator": CREDIT,
            "date": date.today().isoformat(),
            "source": {"title": f"Bartenura on {cache['source']}", "version": source["title"],
                       "license": source["license"]}, "comments": entries}
    if review:
        part["review"] = review
    path = (store or STORE) / tid / chapters.part_name(chapter)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as file:
        file.write(json.dumps(part, ensure_ascii=False, indent=1) + "\n")
    return path


def published(tid, store):
    policy = chapters.approval(store)
    if not policy or policy.get("work") != WORK:
        return set()
    return {chapters.part_name(n) for n in policy.get("chapters", {}).get(tid, [])}


def visible(tid, cache, store=None):
    """Only listed chapters, with unchanged Hebrew. Corrections can withdraw an individual note."""
    store = store or STORE
    allowed = published(tid, store)
    if not allowed or tid != cache["tractate"]:
        return {}
    entries = chapters.load(tid, store)
    shown = {}
    for cid, he in comments(cache):
        e = entries.get(cid, {})
        if (chapters.part_name(int(cid.split(":")[0])) in allowed
                and e.get("status") == "approved" and e.get("he") == he
                and e.get("h") == fingerprint(he) and not chapters.problems(he, e.get("en", ""))):
            shown[cid] = e["en"]
    return shown


def check(store=None):
    store = store or STORE
    issues = []
    for tid in TRACTATES:
        cache = chapters.load_cache(tid)
        files = chapters.parts(tid, store)
        for missing in published(tid, store) - {p.name for p in files}:
            issues.append(f"{tid}/{missing}: missing chapter")
        for path in files:
            part = json.loads(path.read_text(encoding="utf-8"))
            n = part["perek"]
            wanted = dict(comments(cache, n))
            if (not wanted or path.name != chapters.part_name(n) or part["work"] != WORK
                    or part["masechet"] != tid or list(part["comments"]) != list(wanted)
                    or not part["translator"] or not part["date"]):
                issues.append(f"{path.name}: wrong header, missing or unordered IDs")
                continue
            for cid, he in wanted.items():
                e = part["comments"][cid]
                if e["he"] != he or e["h"] != fingerprint(he) or chapters.problems(he, e["en"]):
                    issues.append(f"{tid}/{cid}: changed Hebrew or invalid English")
        for cid, e in chapters.load(tid, store).items():
            if e["part"] == f"{tid}.en.json" and (cid not in dict(comments(cache))
                    or e.get("status") not in {"approved", "revoked"}
                    or (e["status"] == "approved" and cid not in visible(tid, cache, store))):
                issues.append(f"{tid}/{cid}: invalid correction")
    return issues


def apply(record, cache, store=None):
    tid = cache["tractate"]
    shown = visible(tid, cache, store)
    count = 0
    for rows in record["passages"].values():
        for row in rows:
            notes = row["comments"].get(WORK, [])
            en = [shown.get(f"{row['ref']}:{i}", "") for i in range(1, len(notes) + 1)]
            if any(en) and WORK not in row.get("commentsEn", {}):
                row.setdefault("commentsEn", {})[WORK] = en
                count += sum(map(bool, en))
    # The first published Kinnim sheet begins at 2:1. Keep the introductory
    # chapter outside the numbered passages so bookmarks and amudim stay put.
    if tid == "kinnim" and record["passages"]["a"][0]["ref"] == "2:1":
        intro = {}
        for cid, he in comments(cache, 1):
            if cid in shown:
                intro.setdefault(cid.rsplit(":", 1)[0], []).append({"he": he, "en": shown[cid]})
        if intro:
            record["bartenuraIntro"] = intro
            count += sum(map(len, intro.values()))
    if count:
        record["credits"] = {**record["credits"], WORK + "_bm": {
            "title": CREDIT, "source": f"../../downloads/{WORK}/{tid}.zip"}}
    return count


def downloads(tid, cache, store=None):
    shown = visible(tid, cache, store)
    if not shown:
        return None
    entries = chapters.load(tid, store or STORE)
    rows = []
    for cid, he in comments(cache):
        row = {"id": cid, "he": clean(he)}
        if cid in shown:
            row.update(en=shown[cid], source="beit-midrash", part=entries[cid]["part"])
        rows.append(row)
    source = cache["credits"][WORK]
    return {"work": f"Bartenura on {cache['source']}", "masechet": tid,
            "hebrew": {"edition": source["title"], "license": source["license"], "source": source["source"]},
            "english": {"beit-midrash": {"title": CREDIT}}, "comments": rows}


def export(output, store=None):
    target = output / "downloads" / WORK
    count = 0
    for tid in TRACTATES:
        if data := downloads(tid, chapters.load_cache(tid), store):
            target.mkdir(parents=True, exist_ok=True)
            blob = (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode()
            (target / f"{tid}.json").write_bytes(blob)
            (target / f"{tid}.zip").write_bytes(_zip([(f"{WORK}/{tid}.json", blob)]))
            count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)
    commands.add_parser("status")
    commands.add_parser("check")
    commands.add_parser("export").add_argument("output", type=Path)
    for name in ("prefill", "make", "bundle"):
        sub = commands.add_parser(name)
        sub.add_argument("tid", choices=TRACTATES)
        if name == "bundle":
            sub.add_argument("--out", type=Path, required=True)
            sub.add_argument("--perakim", type=int, nargs="+")
        else:
            sub.add_argument("chapter", type=int)
            if name == "make":
                sub.add_argument("worksheet", type=Path)
    args = parser.parse_args()
    if args.cmd == "status":
        for tid in TRACTATES:
            cache = chapters.load_cache(tid)
            print(tid, len(visible(tid, cache)), "/", len(dict(comments(cache))))
    elif args.cmd == "check":
        issues = check()
        print("\n".join(issues) or "all parts match the text cache")
        return int(bool(issues))
    elif args.cmd == "prefill":
        for cid, he in comments(chapters.load_cache(args.tid), args.chapter):
            print(f"# {cid} {he}\n{cid}\t")
    elif args.cmd == "make":
        print(make(args.tid, args.chapter, args.worksheet))
    elif args.cmd == "bundle":
        files = [(f"{WORK}/{args.tid}/{p.name}", p.read_bytes()) for p in chapters.parts(args.tid, STORE)
                 if not args.perakim or p.name in {chapters.part_name(n) for n in args.perakim}]
        if not files:
            parser.error("No chapters selected")
        args.out.write_bytes(_zip(files))
    elif args.cmd == "export":
        print(export(args.output), "masechtot")


if __name__ == "__main__":
    sys.exit(main())
