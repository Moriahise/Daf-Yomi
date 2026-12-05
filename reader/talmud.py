"""Store, per Masechet, what the guided learning adds to the source sheet: the English Gemara,
Rashi (Rashbam where he continues Rashi), Tosafot, and for every Mishnah the Talmud Yerushalmi
on the same Mishnah with Penei Moshe.

    python reader/talmud.py status
    python reader/talmud.py fetch arakhin            # one Masechet (or several)
    python reader/talmud.py fetch all
    python reader/talmud.py fetch current            # today's and the next Masechet
    python reader/talmud.py fetch all --keep-yerushalmi   # refresh Bavli texts, keep the stored Yerushalmi

Sources (see reader/talmud/README.md for the licences):
  Bavli, Rashi, Tosafot, Rashbam   Sefaria export bucket (gs://sefaria-export), merged per Masechet
  Mishnah links, Yerushalmi        Sefaria API (a few calls per Mishnah)

Result: reader/talmud/data/<masechet>.json.gz. The website build reads only these files.
The Hebrew Gemara itself is already on every source sheet and is not stored twice.
"""
from __future__ import annotations

import gzip
import json
import re
import sys
import time
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
OUT = HERE / "talmud" / "data"
SPECIAL_OUT = HERE / "talmud" / "special"
TRACTATES = json.loads((HERE / "data" / "tractates.json").read_text(encoding="utf-8"))["tractates"]
BUCKET = "https://storage.googleapis.com/sefaria-export/"
LISTING = "https://storage.googleapis.com/storage/v1/b/sefaria-export/o"
API = "https://www.sefaria.org/api/"
UA = {"User-Agent": "Daf-Yomi reader (github.com/Moriahise/Daf-Yomi)"}
ENGLISH = "William Davidson Edition - English"
VILNA = "Vilna Edition"
YERUSHALMI_EN = "The Jerusalem Talmud, translation and commentary by Heinrich W. Guggenheimer. Berlin, De Gruyter, 1999-2015"
YERUSHALMI_HE = "The Jerusalem Talmud, edition by Heinrich W. Guggenheimer. Berlin, De Gruyter, 1999-2015"
PENEI_MOSHE = "Piotrków, 1898-1900"
YERUSHALMI_SEGMENTS = 3          # opening of the Yerushalmi's discussion after the Mishnah
KEEP = {"b", "i", "strong", "em", "br", "sup", "sub"}


def write_cache(path, record):
    """Keep the previous cache until a complete replacement is on disk."""
    data = json.dumps(record, ensure_ascii=False, separators=(",", ":")).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, suffix=".tmp", delete=False) as file:
        temporary = Path(file.name)
    try:
        temporary.write_bytes(gzip.compress(data, compresslevel=9, mtime=0))
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def get(url, binary=False):
    for attempt in range(4):
        try:
            with urlopen(Request(url, headers=UA), timeout=120) as response:
                data = response.read()
            return data if binary else json.loads(data)
        except HTTPError as error:
            if error.code in (400, 404):
                return None
            if attempt == 3:
                raise
        except OSError:
            if attempt == 3:
                raise
        time.sleep(2 + attempt * 3)


def api(path):
    time.sleep(0.25)
    return get(API + path)


def strip_footnotes(text):
    """Remove <i class="footnote">…</i> including any <i> nested inside it."""
    out, i = [], 0
    while True:
        start = text.find('<i class="footnote">', i)
        if start < 0:
            return "".join(out) + text[i:]
        out.append(text[i:start])
        depth, j = 0, start
        for tag in re.finditer(r"<(/?)i\b[^>]*>", text[start:]):
            depth += -1 if tag.group(1) else 1
            if depth == 0:
                j = start + tag.end()
                break
        else:
            j = len(text)
        i = j


def clean(text):
    """Keep simple emphasis only; drop footnotes and every other tag."""
    if not isinstance(text, str):
        return ""
    text = strip_footnotes(re.sub(r'<sup class="footnote-marker">.*?</sup>', "", text, flags=re.S))
    text = re.sub(r"</?([a-zA-Z0-9]+)[^>]*>", lambda m: m.group(0) if m.group(1).lower() in KEEP and not re.search(r"\s", m.group(0)[1:-1].strip("/")) else "", text)
    return re.sub(r"\s+", " ", text).strip()


def flat(value):
    if isinstance(value, list):
        return [x for item in value for x in flat(item)]
    text = clean(value)
    return [text] if text else []


_inventory = None


def inventory():
    """All export files of the Bavli and Yerushalmi with their sizes (paged GCS listing)."""
    global _inventory
    if _inventory is None:
        _inventory = {}
        for prefix in ("json/Talmud/Bavli/", "json/Talmud/Yerushalmi/"):
            token = None
            while True:
                url = f"{LISTING}?prefix={quote(prefix)}&maxResults=1000&fields=items(name,size),nextPageToken" + (f"&pageToken={quote(token)}" if token else "")
                page = get(url)
                for item in page.get("items", []):
                    _inventory[item["name"]] = int(item["size"])
                token = page.get("nextPageToken")
                if not token:
                    break
    return _inventory


def export_file(title, language, version):
    """Path in the export for e.g. ('Rashi on Arakhin', 'Hebrew', 'Vilna Edition'); None when absent."""
    suffix = f"/{title}/{language}/{version}.json"
    found = [name for name in inventory() if name.endswith(suffix) and "/Bavli/" in name]
    return found[0] if found else None


def load_export(title, language, version):
    path = export_file(title, language, version)
    if not path:
        return None, None
    data = get(BUCKET + quote(path))
    return data["text"], {"title": data.get("versionTitle", version), "source": data.get("versionSource") or "https://www.sefaria.org/",
                          "license": data.get("license") or "Public Domain"}


def amud_index(daf, amud):
    return (daf - 1) * 2 + (amud == "b")


def tractate_dafim(t):
    """(daf, amud) pairs of a Masechet in reading order, Tamid/Middot/Kinnim included."""
    pairs = []
    for daf in range(t["first_daf"], t["last_daf"] + 1):
        pairs += [(daf, "a"), (daf, "b")]
    return pairs


def mishnah_links(sefaria, daf, amud):
    """Mishnayot of this Masechet that begin in this amud, by Sefaria's links: [(segment, 'Mishnah X c:m')]."""
    ref = f"{sefaria.replace(' ', '_')}.{daf}{amud}"
    links = api(f"links/{quote(ref)}?with_text=0") or []
    out = []
    for link in links:
        # Spelling may differ (Bavli "Taanit", Mishnah "Ta'anit"); the link type identifies the Mishnah itself.
        if link.get("category") != "Mishnah" or not link["ref"].startswith("Mishnah "):
            continue
        anchor = re.match(rf"{re.escape(sefaria)} {daf}{amud}:(\d+)", link["anchorRef"])
        if anchor and link.get("type") == "mishnah in talmud":
            out.append((int(anchor.group(1)), link["ref"]))
    seen, result = set(), []
    for segment, mishnah in sorted(out):
        if mishnah not in seen:
            seen.add(mishnah)
            result.append((segment, mishnah))
    return result


def yerushalmi_for(sefaria, mishnah):
    """The Yerushalmi halakhah on this Mishnah: its opening discussion and Penei Moshe on it."""
    first = re.sub(r"-\d+$", "", mishnah)          # "Mishnah Megillah 1:1-2" → its first Mishnah
    links = api(f"links/{quote(first.replace(' ', '_'))}?with_text=0") or []
    prefix = f"Jerusalem Talmud {sefaria} "
    targets = [l["ref"] for l in links if l["ref"].startswith(prefix) and re.fullmatch(r"\d+:\d+:\d+", l["ref"][len(prefix):])]
    if not targets:
        return None
    targets.sort(key=lambda r: (int(r.split(":")[-1]) != 1, r))
    chapter, halakhah, _ = targets[0][len(prefix):].split(":")
    base = f"Jerusalem Talmud {sefaria} {chapter}:{halakhah}"
    span = f"{base}:2-{1 + YERUSHALMI_SEGMENTS}"
    data = api(f"v3/texts/{quote(span)}?version={quote('hebrew|' + YERUSHALMI_HE)}&version={quote('english|' + YERUSHALMI_EN)}")
    if not data:
        return None
    texts = {v["language"]: v["text"] for v in data.get("versions", [])}
    he = [clean(x) for x in texts.get("he", [])]
    en = [clean(x) for x in texts.get("en", [])]
    if not any(he):
        return None
    pm = api(f"v3/texts/{quote('Penei Moshe on ' + span)}?version={quote('hebrew|' + PENEI_MOSHE)}")
    notes = []
    for v in (pm or {}).get("versions", []):
        if v["language"] == "he":
            notes = [[clean(c) for c in seg if clean(c)] if isinstance(seg, list) else flat(seg) for seg in v["text"]]
    return {"ref": f"{base}:2-{1 + len(he)}", "he": he, "en": en, "penei_moshe": notes[:len(he)]}


def fetch(t, log=print, reuse=False):
    sefaria = t["sefaria"]
    english, en_credit = load_export(sefaria, "English", ENGLISH)
    if english is None:
        raise ValueError(f"No English Gemara for {sefaria}")
    voices, english_voices, credits = {}, {}, {"en": en_credit}
    for key, title in (("rashi", f"Rashi on {sefaria}"), ("tosafot", f"Tosafot on {sefaria}"), ("rashbam", f"Rashbam on {sefaria}")):
        # The Vilna file is sometimes a fragment (Rosh Hashanah); then the merged text is the complete one.
        sizes = {v: inventory().get(export_file(title, "Hebrew", v) or "", 0) for v in (VILNA, "merged")}
        version = VILNA if sizes[VILNA] >= 0.5 * sizes["merged"] else "merged"
        text, credit = load_export(title, "Hebrew", version)
        if text is not None:
            voices[key], credits[key] = text, credit
            # English where a free translation exists (Sefaria Community Translation, CC0), comment by comment.
            translated, en_voice_credit = load_export(title, "English", "merged")
            if translated is not None and inventory().get(export_file(title, "English", "merged"), 0) > 2000:
                english_voices[key] = translated
                credits[key + "_en"] = en_voice_credit
    has_yerushalmi = any(f"/Jerusalem Talmud {sefaria}/Hebrew/" in name for name in inventory())
    dafim = {}
    for daf, amud in tractate_dafim(t):
        i = amud_index(daf, amud)
        segments = english[i] if i < len(english) else []
        if not segments:
            continue
        entry = {"en": [clean(s) for s in segments]}
        for key, text in voices.items():
            rows = text[i] if i < len(text) else []
            comments = [[clean(c) for c in (row if isinstance(row, list) else [row]) if clean(c)] for row in rows]
            if any(comments):
                entry[key] = comments
                english_rows = english_voices.get(key)
                if english_rows and i < len(english_rows):
                    aligned = []
                    for k, row in enumerate(english_rows[i]):
                        items = [clean(c) for c in (row if isinstance(row, list) else [row])]
                        hebrew = comments[k] if k < len(comments) else []
                        # Only where the translation lines up comment for comment with the Hebrew.
                        aligned.append(items if len(items) == len(hebrew) and any(items) else [""] * len(hebrew))
                    aligned += [[""] * len(c) for c in comments[len(aligned):]]
                    if any(x for row in aligned for x in row):
                        entry[key + "_en"] = aligned[:len(comments)]
        dafim.setdefault(str(daf), {})[amud] = entry
    yerushalmi = 0
    path = OUT / f"{t['id']}.json.gz"
    if reuse and path.exists():           # keep the Yerushalmi already fetched (the slow part)
        with gzip.open(path, "rt", encoding="utf-8") as file:
            old = json.load(file)
        for daf, amudim in old["dafim"].items():
            for amud, data in amudim.items():
                if "yerushalmi" in data and amud in dafim.get(daf, {}):
                    dafim[daf][amud]["yerushalmi"] = data["yerushalmi"]
                    yerushalmi += len(data["yerushalmi"])
        for key in ("yerushalmi", "penei_moshe"):
            if key in old["credits"]:
                credits[key] = old["credits"][key]
        has_yerushalmi = False
    if has_yerushalmi:
        for daf, amud in tractate_dafim(t):
            entry = dafim.get(str(daf), {}).get(amud)
            if not entry or not any("MISHNA" in s for s in entry["en"]):
                continue
            found = []
            for segment, mishnah in mishnah_links(sefaria, daf, amud):
                parallel = yerushalmi_for(sefaria, mishnah)
                if parallel:
                    found.append({"segment": segment, "mishnah": mishnah, **parallel})
            if found:
                entry["yerushalmi"] = found
                yerushalmi += len(found)
        credits["yerushalmi"] = {"title": YERUSHALMI_HE + " / " + YERUSHALMI_EN, "source": "https://www.sefaria.org/texts/Talmud/Yerushalmi", "license": "CC-BY"}
        credits["penei_moshe"] = {"title": "Penei Moshe, " + PENEI_MOSHE, "source": "https://www.sefaria.org/texts/Talmud/Yerushalmi/Commentary/Penei%20Moshe", "license": "Public Domain"}
    record = {"tractate": t["id"], "sefaria": sefaria, "fetched": date.today().isoformat(), "credits": credits, "dafim": dafim}
    write_cache(path, record)
    log(f"{t['id']}: {len(dafim)} dafim · voices {sorted(voices)} · Yerushalmi on {yerushalmi} Mishnayot · {path.stat().st_size // 1024} KB")


def status():
    for t in TRACTATES:
        path = OUT / f"{t['id']}.json.gz"
        if not path.exists():
            special = SPECIAL_OUT / path.name
            if special.exists():
                with gzip.open(special, "rt", encoding="utf-8") as file:
                    data = json.load(file)
                print(f"{t['id']:15} {len(data['sections']):4} passages · {data['source']}")
            else:
                print(f"{t['id']:15} –")
            continue
        with gzip.open(path, "rt", encoding="utf-8") as file:
            data = json.load(file)
        amudim = [a for d in data["dafim"].values() for a in d.values()]
        print(f"{t['id']:15} {len(data['dafim']):4} dafim · Rashi {sum('rashi' in a for a in amudim):4} · Tosafot {sum('tosafot' in a for a in amudim):4}"
              f" · Rashbam {sum('rashbam' in a for a in amudim):3} · Yerushalmi {sum(len(a.get('yerushalmi', [])) for a in amudim):4} · {path.stat().st_size // 1024} KB")


def current():
    sys.path.insert(0, str(HERE))
    import daf_calendar
    from zoneinfo import ZoneInfo
    from datetime import datetime
    today = datetime.now(ZoneInfo("Asia/Jerusalem")).date()
    ids = [e["id"] for e in daf_calendar.reader_tractates(today)][:2]
    return [t for t in TRACTATES if t["id"] in ids]


def main(argv):
    if not argv or argv[0] == "status":
        return status()
    if argv[0] != "fetch":
        raise SystemExit(__doc__)
    names = [a for a in argv[1:] if a != "--keep-yerushalmi"]
    reuse = "--keep-yerushalmi" in argv
    if names == ["all"]:
        chosen = TRACTATES
    elif names == ["current"]:
        chosen = current()
    else:
        chosen = [t for t in TRACTATES if t["id"] in names]
        if len(chosen) != len(names):
            raise SystemExit("Unknown Masechet: " + " ".join(sorted(set(names) - {t['id'] for t in chosen})))
    for t in chosen:
        if t["id"] in {"shekalim", "kinnim", "middot"}:
            print(f"{t['id']}: refresh with python3 reader/talmud_special.py", flush=True)
            continue
        fetch(t, log=lambda text: print(text, flush=True), reuse=reuse)


if __name__ == "__main__":
    main(sys.argv[1:])
