"""Guided learning ("Begin learning · בואו נלמד") on every published shiur.

Reads the committed text caches (no network) and writes, per daf,
data/learn/<shiur>.json.gz: the English Gemara, Rashi (Rashbam), Tosafot and the Yerushalmi on each
Mishnah with Penei Moshe. The Hebrew Gemara stays on the source sheet; the guiding question, the
shiur's sections and the Kollel Iyun Hadaf material are read from the page itself.
reader/learn/assets/learn.js opens it all as a guided session over the page; the page is unchanged
apart from the start button and two asset links.
"""
from __future__ import annotations

import gzip
import json
import re
import shutil
from difflib import SequenceMatcher
from html import escape, unescape
from pathlib import Path
from urllib.parse import unquote, urlsplit

from lehrhaus import bartenura
from lehrhaus import korban_haedah
from lehrhaus import penei_moshe as penei_moshe_translations
from lehrhaus import rashi as rashi_translations
from lehrhaus import tamid_bartenura
from portraits import Document

HERE = Path(__file__).resolve().parent
DATA = HERE / "talmud" / "data"
SPECIAL = HERE / "talmud" / "special"
ASSETS = HERE / "learn" / "assets"
FILES = ("learn.css", "learn-voices.js", "learn.js")
SLUG = re.compile(r"cycle-(\d+)-([a-z0-9-]+)-(\d+)")
NEEDLES = ("</head>", '<div class="reading-actions">', '<div class="guiding-question">')
KINNIM_SPLITS = {"2:3", "3:1", "3:5", "3:6"}
# In the source-sheet folio assignment these five ranges stop before the last
# Sefaria section. The links include that section for orientation.
SHEKALIM_BOUNDARIES = {
    "2.1.4-3.1", "2.3.1-4.1", "4.1.1-2.1", "4.3.2-4.1", "4.4.9-5.1.3",
}


def bi(en, he):
    return f'<span class="l-en" lang="en" dir="ltr">{escape(en)}</span><span class="l-he" lang="he" dir="rtl">{escape(he)}</span>'


def load_caches():
    caches = {}
    for path in sorted([*DATA.glob("*.json.gz"), *SPECIAL.glob("*.json.gz")]):
        with gzip.open(path, "rt", encoding="utf-8") as file:
            data = json.load(file)
        caches[data["tractate"]] = data
    return caches


def daf_record(cache, daf):
    """The data file of one daf: per amud, lists aligned with Sefaria's segments."""
    entry = cache["dafim"].get(str(daf))
    if not entry:
        return None
    record = {"credits": cache["credits"]}
    for amud, data in entry.items():
        for key in ("en", "rashi", "rashi_en", "rashbam", "rashbam_en", "tosafot", "tosafot_en", "yerushalmi"):
            if key in data:
                record.setdefault(key, {})[amud] = data[key]
    if "en" not in record:
        return None
    if "rashi" in record:
        # English Rashi from the Beit Midrash translation (reader/lehrhaus/translations/rashi), only where
        # Sefaria has none and the Hebrew is unchanged; without a translation the record stays as it was.
        rashi_translations.apply(record, cache["tractate"], daf, cache)
    if cache["tractate"] == tamid_bartenura.TID:
        # Tamid has no Rashi: Bartenura on the Mishnah (reader/talmud/bartenura/tamid.json.gz) on its passages.
        tamid_bartenura.apply(record, daf)
    return record


def source_range(address):
    parts = address.split("-", 1)
    start = tuple(int(part) for part in parts[0].split("."))
    if len(parts) == 1:
        return start, start
    end = tuple(int(part) for part in parts[1].split("."))
    return start, (*start[:len(start) - len(end)], *end)


def special_record(cache, sheet):
    """Keep the original Hebrew per amud, and attach source text by chapter and passage."""
    doc = Document(sheet.read_text(encoding="utf-8"))
    sections = cache["sections"]
    indexes = sorted((tuple(map(int, key.split(":"))), key) for key in sections)
    title = cache["source"].replace(" ", "_") + "."
    parts = []
    for article in (n for n in doc.nodes if n.tag == "article" and n.has("source")):
        links = (urlsplit(n.attrs.get("href", "")) for n in doc.nodes
                 if article.opening_end <= n.start < article.closing_start and n.tag == "a")
        address = next((unquote(url.path).removeprefix("/").removeprefix(title) for url in links
                        if url.netloc == "www.sefaria.org" and unquote(url.path).startswith("/" + title)), None)
        if not address:
            continue
        start, end = source_range(address)
        keys = [key for position, key in indexes if start <= position <= end]
        quote = next(node for node in article.children if node.tag == "blockquote")
        lines = [unescape(line).strip() for line in doc.text[quote.opening_end:quote.closing_start].splitlines()
                 if line.strip()]
        if cache["tractate"] == "shekalim" and address in SHEKALIM_BOUNDARIES and len(keys) == len(lines) + 1:
            keys.pop()
        if len(keys) != len(lines):
            raise ValueError(f"{sheet.parent.parent.name}: {address} has {len(lines)} Hebrew lines but {len(keys)} references")
        rows = []
        for ref, he in zip(keys, lines):
            row = sections[ref]
            partial = cache["tractate"] == "kinnim" and ref in KINNIM_SPLITS
            if edition := row.get("editionHe"):
                # The printed daf can end mid-paragraph in Sefaria's edition.
                # Mark a translation of the larger paragraph as context.
                current = "".join(letter for letter in he if "א" <= letter <= "ת")
                partial = SequenceMatcher(None, current, edition, autojunk=False).ratio() < 0.82
            rows.append({"ref": ref, "he": he, "en": "" if partial else row["en"],
                         "contextEn": row["en"] if partial else "", "comments": row["comments"]})
        parts.append(rows)
    if not parts or len(parts) > 2:
        raise ValueError(f"Unexpected amudim in {sheet.parent.parent.name}: {len(parts)}")
    record = {"special": cache["tractate"], "source": cache["source"], "credits": cache["credits"],
              "passages": dict(zip("ab", parts))}
    if cache["tractate"] in penei_moshe_translations.TRACTATES:
        # English Penei Moshe from the Beit Midrash translation (reader/lehrhaus/translations/penei-moshe),
        # only where the Hebrew is unchanged; without a translation the record stays as it was.
        penei_moshe_translations.apply(record, cache)
        korban_haedah.apply(record, cache)
    elif cache["tractate"] in bartenura.TRACTATES:
        bartenura.apply(record, cache)
    return record


def button(slug, daf, tractate, last, following, css_class=""):
    attributes = {
        "data-lh-start": "", "data-lh-slug": slug, "data-lh-daf": str(daf),
        "data-lh-data": f"../../data/learn/{slug}.json.gz",
        "data-lh-tractate-en": tractate["en"], "data-lh-tractate-he": tractate["he"],
        "data-lh-last": "1" if last else "0", "data-lh-next": f"../{following}/" if following else "",
    }
    markup = " ".join(f'{key}="{escape(value, quote=True)}"' if value else key for key, value in attributes.items())
    return (f'<button type="button" class="lh-start{css_class}" {markup} hidden>'
            + bi("Begin learning ▸", "◂ בואו נלמד") + "</button>")


def add_learning(output, editions, caches=None):
    """Write data files, place start buttons, copy assets. Returns the number of pages."""
    caches = load_caches() if caches is None else caches
    if not caches:
        return 0
    tractates = json.loads((HERE / "data" / "tractates.json").read_text(encoding="utf-8"))["tractates"]
    by_id = {t["id"]: t for t in tractates}
    order = [t["id"] for t in tractates]
    published = {row["id"] for row in editions}
    by_daf = {}
    for slug in sorted(published):
        match = SLUG.fullmatch(slug)
        if match:
            by_daf.setdefault((match.group(2), int(match.group(3))), []).append(slug)

    def following(cycle, tid, daf):
        def find(key):
            choices = by_daf.get(key, [])
            return next((slug for slug in choices if slug.startswith(f"cycle-{cycle}-")), choices[-1] if choices else None)

        if match := find((tid, daf + 1)):
            return match
        position = order.index(tid)
        if daf >= by_id[tid]["last_daf"] and position + 1 < len(order):
            nxt = by_id[order[position + 1]]
            return find((nxt["id"], nxt["first_daf"]))
        return None

    target = output / "data" / "learn"
    target.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        shutil.copyfile(ASSETS / name, output / "assets" / name)
    pages = 0
    for slug in sorted(published):
        match = SLUG.fullmatch(slug)
        if not match:
            continue
        cycle, tid, daf = match.group(1), match.group(2), int(match.group(3))
        cache = caches.get(tid)
        page = output / "shiur" / slug / "index.html"
        sheet = page.parent / "sources" / "index.html"
        if not cache or not page.exists() or not sheet.exists():
            continue
        html = page.read_text()
        if any(html.count(needle) != 1 for needle in NEEDLES):
            continue          # an unusual page keeps exactly what it had
        record = special_record(cache, sheet) if "sections" in cache else daf_record(cache, daf)
        if not record:
            continue
        blob = json.dumps(record, ensure_ascii=False, separators=(",", ":")).encode()
        (target / f"{slug}.json.gz").write_bytes(gzip.compress(blob, compresslevel=9, mtime=0))
        tractate = by_id[tid]
        last = daf >= tractate["last_daf"]
        nxt = following(cycle, tid, daf)
        html = html.replace("</head>", '<link rel="stylesheet" href="../../assets/learn.css"><script defer src="../../assets/learn-voices.js"></script>'
                            '<script defer src="../../assets/learn.js"></script></head>')
        html = html.replace('<div class="reading-actions">', '<div class="reading-actions">' + button(slug, daf, tractate, last, nxt))
        main_anchor = '<div class="guiding-question">'
        essence_anchor = '<section class="lesson-section ben-yehoyada">'
        if tid in ("niddah", "berakhot", "shabbat", "eruvin", "pesachim", "shekalim", "yoma", "sukkah", "beitzah", "rosh-hashanah", "taanit", "megillah", "moed-katan") and essence_anchor in html:
            main_anchor = essence_anchor
        html = html.replace(main_anchor, button(slug, daf, tractate, last, nxt, " lh-start-main") + main_anchor)
        page.write_text(html)
        pages += 1
    return pages
