"""Local copies of the Jerusalem Talmud with Penei Moshe and Korban HaEdah, for the 22 tractates
that Korban HaEdah explains (all of Moed and Nashim, Sanhedrin, Shevuot and Makkot).

This is an addition. It does not touch reader/talmud/data (Bavli) or reader/talmud/special
(Shekalim, Kinnim, Middot for the Daf Yomi pages). The website build reads only the committed files
written here; it never contacts Sefaria.

    python3 reader/talmud_yerushalmi.py status
    python3 reader/talmud_yerushalmi.py fetch yoma sukkah      # one or more tractates
    python3 reader/talmud_yerushalmi.py fetch all

Result: reader/talmud/yerushalmi/<tractate>.json.gz with
    {"tractate", "source", "order", "credits": {"he", "en", "penei-moshe", "korban-haedah"},
     "sections": {"<perek>:<halakhah>:<segment>": {"he", "en", "comments": {"penei-moshe": [...], "korban-haedah": [...]}}}}
The section and comment layout is the one of reader/talmud/special/shekalim.json.gz, so a comment id is
"<perek>:<halakhah>:<segment>:<n>" exactly as in reader/lehrhaus/translations/<work>/shekalim.
"""
from __future__ import annotations

import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from talmud import PENEI_MOSHE, YERUSHALMI_EN, YERUSHALMI_HE, clean, flat, write_cache
from talmud_special import edition, lookup, segments

HERE = Path(__file__).resolve().parent
OUT = HERE / "talmud" / "yerushalmi"
from lehrhaus.yerushalmi import PENEI_MOSHE_ONLY, YERUSHALMI, load_cache  # noqa: E402

TRACTATES = {**YERUSHALMI, **PENEI_MOSHE_ONLY}
WORKS = {"penei-moshe": "Penei Moshe on Jerusalem Talmud {}", "korban-haedah": "Korban HaEdah on Jerusalem Talmud {}"}


def load(tid: str, folder: Path | None = None):
    return load_cache(tid, folder or OUT)


def fetch(tid: str):
    name, seder = TRACTATES[tid]
    title = f"Jerusalem Talmud {name}"
    with ThreadPoolExecutor(max_workers=4) as pool:
        he = pool.submit(edition, title, "hebrew", YERUSHALMI_HE)
        en = pool.submit(edition, title, "english", YERUSHALMI_EN)
        wanted = {k: v for k, v in WORKS.items() if not (tid in PENEI_MOSHE_ONLY and k == "korban-haedah")}
        works = {key: pool.submit(edition, pattern.format(name), "hebrew", PENEI_MOSHE) for key, pattern in wanted.items()}
        (hebrew, he_credit), (english, en_credit) = he.result(), en.result()
        commentaries = {key: job.result() for key, job in works.items()}
    rows, counts = {}, dict.fromkeys(commentaries, 0)
    for path, text in segments(hebrew, 3):
        comments = {}
        for key, (tree, _) in commentaries.items():
            items = flat(lookup(tree, path))
            if items:
                comments[key] = items
                counts[key] += len(items)
        rows[":".join(map(str, path))] = {"he": text, "en": clean(lookup(english, path)), "comments": comments}
    # Comments on a segment that has no Hebrew base text are kept too, so no comment is lost.
    for key, (tree, _) in commentaries.items():
        for path, _ in segments(tree, 3):
            ref = ":".join(map(str, path))
            if ref not in rows:
                items = flat(lookup(tree, path))
                if items:
                    rows[ref] = {"he": "", "en": clean(lookup(english, path)), "comments": {key: items}}
                    counts[key] += len(items)
            elif key not in rows[ref]["comments"]:
                items = flat(lookup(tree, path))
                if items:
                    rows[ref]["comments"][key] = items
                    counts[key] += len(items)
    if not rows or not counts["korban-haedah" if "korban-haedah" in counts else "penei-moshe"]:
        raise ValueError(f"Incomplete Yerushalmi cache for {tid}: {len(rows)} segments, {counts}")
    ordered = dict(sorted(rows.items(), key=lambda kv: tuple(int(x) for x in kv[0].split(":"))))
    payload = {"tractate": tid, "source": title, "order": seder,
               "credits": {"he": he_credit, "en": en_credit, **{k: c for k, (_, c) in commentaries.items()}},
               "sections": ordered}
    return payload, counts


def status():
    print(f"{'tractate':15} {'perakim':>7} {'sections':>8} {'penei-moshe':>11} {'korban-haedah':>13} {'KB':>6}")
    for tid in TRACTATES:
        cache = load(tid)
        if not cache:
            print(f"{tid:15} {'–':>7}")
            continue
        counts = {k: sum(len(s["comments"].get(k, [])) for s in cache["sections"].values()) for k in WORKS}
        perakim = len({k.split(":")[0] for k in cache["sections"]})
        size = (OUT / f"{tid}.json.gz").stat().st_size // 1024
        print(f"{tid:15} {perakim:>7} {len(cache['sections']):>8} {counts['penei-moshe']:>11} {counts['korban-haedah']:>13} {size:>6}")


def main(argv):
    if len(argv) < 2 or argv[1] not in ("fetch", "status"):
        print(__doc__)
        return 2
    if argv[1] == "status":
        status()
        return 0
    names = list(TRACTATES) if argv[2:] == ["all"] else argv[2:]
    for tid in names:
        if tid not in TRACTATES:
            raise SystemExit(f"Unknown tractate {tid}; known: {' '.join(TRACTATES)}")
        payload, counts = fetch(tid)
        write_cache(OUT / f"{tid}.json.gz", payload)
        print(f"{tid}: {len(payload['sections'])} sections, {counts}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
