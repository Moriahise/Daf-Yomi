"""Bartenura on Mishnah Tamid in the Daf Yomi Lehrhaus of Tamid (Tamid has no Rashi).

An addition for Tamid only. Reads reader/talmud/bartenura/tamid.json.gz (written once by
reader/talmud_tamid_bartenura.py; Hebrew "On Your Way", Public Domain; English R. Robert Alpert 2020,
CC-BY, from Sefaria) and the Beit Midrash translation of the comments that have no English there:
reader/lehrhaus/translations/bartenura/tamid/beit-midrash.json (standing approval inside the file).
Corrections or revocations: reader/lehrhaus/translations/bartenura/tamid/korrekturen.json
    {"comments": {"7:3:11": {"status": "revoked"} | {"en": "…", "h": "<fingerprint>"}}}

For each daf the record gains, per amud and aligned with the English Gemara passages:
    bartenura, bartenura_en, bartenura_en_by ("s" Sefaria/Alpert, "b" Beit Midrash), bartenura_ref
and the credits bartenura, bartenura_en and (with Beit Midrash English) bartenura_bm.
Nothing else in the record changes; other tractates are not touched.

    python3 reader/lehrhaus/tamid_bartenura.py status | check | export _site
"""
from __future__ import annotations

import gzip
import json
import re
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lehrhaus.penei_moshe import problems  # noqa: E402
from lehrhaus.rashi import _zip, clean, fingerprint  # noqa: E402

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "talmud" / "bartenura" / "tamid.json.gz"
STORE = HERE / "translations" / "bartenura" / "tamid"
TID = "tamid"
WORK = "bartenura"
LEMMA = re.compile(r"^([\u0590-\u05FF][\u0590-\u05FF\s\"'.,:;־]*?)(\s*\([^)\]]*[)\]])?\s*[–-]\s*")


def load(path: Path | None = None):
    path = path or DATA
    if not path.exists():
        return None
    with gzip.open(path, "rt", encoding="utf-8") as file:
        return json.load(file)


def order(cid: str):
    return tuple(int(x) for x in cid.split(":"))


def _read(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    except json.JSONDecodeError:
        return {}


def alpert(text: str) -> str:
    """Alpert's English begins with the Hebrew lemma: set it as the lemma (Hebrew span, bold). Wording unchanged."""
    return LEMMA.sub(lambda m: f'<b><span lang="he" dir="rtl">{m.group(1).strip()}</span>{m.group(2) or ""}</b> – ', text, count=1)


def english(data, store: Path | None = None) -> dict[str, tuple[str, str]]:
    """id -> (English, "s" | "b"): Sefaria (Alpert) first, the Beit Midrash translation only where Sefaria has none."""
    store = store or STORE
    own = _read(store / "beit-midrash.json")
    approved = bool(own.get("approval", {}).get("by"))
    fixes = _read(store / "korrekturen.json").get("comments", {})
    out = {}
    for cid, c in data["comments"].items():
        he = c["he"]
        if c.get("en"):
            out[cid] = (alpert(c["en"]), "s")
        elif approved and (e := own.get("comments", {}).get(cid)) and e.get("h") == fingerprint(he) and not problems(he, e.get("en", "")):
            out[cid] = (e["en"], "b")
        fix = fixes.get(cid, {})
        if fix.get("status") == "revoked":
            out.pop(cid, None)
        elif fix.get("en") and fix.get("h") == fingerprint(he) and not problems(he, fix["en"]):
            out[cid] = (fix["en"], "b")
    return out


def apply(record: dict, daf: int, data=None, store: Path | None = None) -> int:
    """Attach Bartenura to the Gemara passages of one Tamid daf. Returns the number of comments attached."""
    data = data if data is not None else load()
    if not data or "en" not in record:
        return 0
    en = english(data, store)
    count, beit = 0, False
    for cid in sorted(data["comments"], key=order):
        c = data["comments"][cid]
        n = int(c["segment"].split(":")[1])
        amud = c["segment"].split(":")[0][-1]
        if int(c["segment"].split(":")[0][:-1]) != daf or amud not in record["en"]:
            continue
        size = len(record["en"][amud])
        if not 1 <= n <= size:
            continue
        for key, empty in (("bartenura", []), ("bartenura_en", []), ("bartenura_en_by", []), ("bartenura_ref", None)):
            record.setdefault(key, {}).setdefault(amud, [list(empty) if empty is not None else None for _ in range(size)])
        text, by = en.get(cid, ("", ""))
        record["bartenura"][amud][n - 1].append(c["he"])
        record["bartenura_en"][amud][n - 1].append(text)
        record["bartenura_en_by"][amud][n - 1].append(by)
        if record["bartenura_ref"][amud][n - 1] is None:
            p, m, _ = cid.split(":")
            record["bartenura_ref"][amud][n - 1] = f"Bartenura on Mishnah Tamid {p}:{m}"
        beit = beit or by == "b"
        count += 1
    if count:
        credits = {WORK: data["credits"][WORK], WORK + "_en": data["credits"][WORK + "_en"]}
        if beit:
            own = _read((store or STORE) / "beit-midrash.json")
            credits[WORK + "_bm"] = {"title": "Beit Midrash translation (AI-assisted, Claude)",
                                     "license": own.get("approval", {}).get("license", ""),
                                     "source": f"../../downloads/{WORK}/{TID}.zip"}
        record["credits"] = {**record["credits"], **credits}
    return count


def downloads(data=None, store: Path | None = None) -> dict | None:
    data = data if data is not None else load()
    if not data:
        return None
    en = english(data, store)
    own = _read((store or STORE) / "beit-midrash.json")
    rows = []
    for cid in sorted(data["comments"], key=order):
        c = data["comments"][cid]
        row = {"id": cid, "he": clean(c["he"]), "daf": c["segment"]}
        if cid in en:
            row.update(en=en[cid][0], source="sefaria-alpert" if en[cid][1] == "s" else "beit-midrash")
        rows.append(row)
    return {"work": "Bartenura on Mishnah Tamid", "masechet": TID,
            "hebrew": {"edition": data["credits"][WORK]["title"], "license": data["credits"][WORK]["license"],
                       "source": data["credits"][WORK]["source"]},
            "english": {"sefaria-alpert": {"title": "Bartenura on Mishnah, trans. by Rabbi Robert Alpert, 2020",
                                           "license": data["credits"][WORK + "_en"]["license"]},
                        "beit-midrash": {"title": "Beit Midrash translation (AI-assisted, Claude)",
                                         **{k: v for k, v in own.get("approval", {}).items() if k in ("by", "on", "license")}}},
            "comments": rows}


def export(output: Path, store: Path | None = None) -> int:
    """downloads/bartenura/tamid.json and .zip (beside Kinnim and Middot)."""
    data = downloads(store=store)
    if not data:
        return 0
    target = output / "downloads" / WORK
    target.mkdir(parents=True, exist_ok=True)
    blob = (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode()
    (target / f"{TID}.json").write_bytes(blob)
    (target / f"{TID}.zip").write_bytes(_zip([(f"{WORK}/{TID}.json", blob)]))
    return 1


def check(store: Path | None = None) -> list[str]:
    data = load()
    if not data:
        return ["reader/talmud/bartenura/tamid.json.gz missing"]
    en = english(data, store)
    issues = [f"{cid}: no English" for cid in sorted(data["comments"], key=order) if cid not in en]
    own = _read((store or STORE) / "beit-midrash.json")
    for cid, e in own.get("comments", {}).items():
        c = data["comments"].get(cid)
        if not c or e.get("h") != fingerprint(c["he"]) or problems(c["he"], e.get("en", "")):
            issues.append(f"{cid}: Beit Midrash entry does not match the Hebrew or has invalid markup")
    return issues


def main(argv=None):
    argv = argv or sys.argv[1:]
    if not argv or argv[0] not in ("status", "check", "export"):
        print(__doc__)
        return 2
    if argv[0] == "status":
        data = load()
        en = english(data)
        print(f"Bartenura Tamid: {len(data['comments'])} comments, {sum(1 for v in en.values() if v[1] == 's')} English Sefaria (Alpert), "
              f"{sum(1 for v in en.values() if v[1] == 'b')} Beit Midrash, {len(data['comments']) - len(en)} without English")
        return 0
    if argv[0] == "check":
        issues = check()
        print("\n".join(issues) or "all comments have English")
        return 1 if issues else 0
    print(export(Path(argv[1])), "downloads")
    return 0


if __name__ == "__main__":
    sys.exit(main())
