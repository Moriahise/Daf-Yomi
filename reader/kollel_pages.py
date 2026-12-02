"""Place the cached Kollel Iyun Hadaf study aids into each published shiur.

Reads reader/kollel/data/*.json only (no network). The complete material is
written into the HTML; reader/kollel/assets/kollel.js turns it into a side panel.
"""
from __future__ import annotations

import json
import re
import shutil
from html import escape
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
DATA = HERE / "kollel" / "data"
ASSETS = HERE / "kollel" / "assets"
SLUG = re.compile(r"cycle-(\d+)-([a-z0-9-]+)-(\d+)")
SMALL = {"a", "an", "and", "as", "at", "by", "for", "from", "in", "of", "on", "or", "the", "to", "with", "is", "be", "if", "does", "not", "vs"}
HEBREW_DIGITS = [(400, "ת"), (300, "ש"), (200, "ר"), (100, "ק"), (90, "צ"), (80, "פ"), (70, "ע"), (60, "ס"), (50, "נ"), (40, "מ"), (30, "ל"), (20, "כ"), (10, "י"), (9, "ט"), (8, "ח"), (7, "ז"), (6, "ו"), (5, "ה"), (4, "ד"), (3, "ג"), (2, "ב"), (1, "א")]


def bi(en, he):
    return f'<span class="l-en" lang="en" dir="ltr">{escape(en)}</span><span class="l-he" lang="he" dir="rtl">{escape(he)}</span>'


def gematria(number):
    out, rest = "", number
    for value, letter in HEBREW_DIGITS:
        while rest >= value:
            if rest in (15, 16):
                return out + ("טו" if rest == 15 else "טז")
            out, rest = out + letter, rest - value
    return out


def title_case(text):
    if not text or text != text.upper():
        return text
    words = text.lower().split(" ")
    result = []
    for i, word in enumerate(words):
        core = word.lstrip("\"'(“")
        lead = word[: len(word) - len(core)]
        if i and core in SMALL:
            result.append(word)
        else:
            result.append(lead + core[:1].upper() + core[1:])
    return " ".join(result)


def load_all():
    caches = {}
    for path in sorted(DATA.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        caches[data["tractate"]] = data
    return caches


def link_resolver(caches, published, slug_for):
    """Insight cross-references become links to this reader when it has that daf."""
    folders = {}
    for tid, data in caches.items():
        url = data.get("templates", {}).get("insights")
        if url:
            folders[urlparse(url).path.split("/")[1]] = tid

    def resolve(href):
        parsed = urlparse(href)
        match = re.fullmatch(r"/([a-z_]+)/insites/[a-z]+-dt-(\d+)\.htm", parsed.path)
        if parsed.netloc.endswith("dafyomi.co.il") and match:
            tid, daf = folders.get(match.group(1)), int(match.group(2))
            slug = slug_for(tid, daf) if tid else None
            if slug and slug in published and str(daf) in caches[tid]["dafim"]:
                anchor = "#kollel-i-" + parsed.fragment if parsed.fragment.isdigit() else "#kollel"
                return "../" + slug + "/" + anchor
        return href

    return resolve


def rewrite_links(html, resolve):
    return re.sub(r'href="([^"]+)"', lambda m: 'href="' + escape(resolve(m.group(1).replace("&amp;", "&")), quote=True) + '"', html)


def internal(html):
    """Links that now stay inside the reader must not open a new tab."""
    return re.sub(r'(href="\.\./[^"]+")\s+rel="noopener" target="_blank"', r"\1", html)


def panel(tid, daf, record, labels, resolve):
    insights, charts, chidon = record.get("insights"), record.get("charts"), record.get("chidon")
    sources = record.get("sources", {})
    name_en, name_he = labels
    tabs, panes, toc = [], [], []

    if insights:
        items, used = [], set()
        for i, item in enumerate(insights["items"]):
            anchor = f"kollel-i-{item['n'] or i + 1}"
            if anchor in used:  # the source occasionally repeats a number
                anchor = f"kollel-i-{i + 1}-{len(used)}"
            used.add(anchor)
            title = title_case(item["title"]) or "Introduction"
            blocks = "".join(f'<p class="kollel-{b["level"]}">{internal(rewrite_links(b["html"], resolve))}</p>' for b in item["blocks"])
            items.append(
                f'<details class="kollel-item" id="{anchor}"{" open" if i == 0 else ""}>'
                f'<summary><span class="kollel-no">{escape(item["n"])}</span><span class="kollel-title">{escape(title)}</span>'
                f'<span class="kollel-amud">{daf}{item["amud"]}</span></summary><div class="kollel-text">{blocks}</div></details>')
            toc.append(f'<a class="kollel-toc l-en" lang="en" dir="ltr" href="#{anchor}" data-kollel-tab="insights">'
                       f'<span class="kollel-amud">{daf}{item["amud"]}</span> {escape(title)}</a>')
        panes.append(
            f'<section class="kollel-pane" id="kollel-insights" data-pane="insights" lang="en" dir="ltr">'
            f'<h3 class="kollel-pane-title">Insights into the Daily Daf</h3>'
            f'<div class="kollel-tools"><button type="button" data-kollel-expand hidden>Open all</button>'
            f'<a href="{escape(sources["insights"]["url"], quote=True)}" rel="noopener" target="_blank">Original ↗</a></div>'
            + "".join(items) + "</section>")
        tabs.append(("insights", "Insights", "עיון (אנגלית)", len(insights["items"])))

    if charts:
        panes.append(
            f'<section class="kollel-pane" id="kollel-charts" data-pane="charts" lang="he" dir="rtl">'
            f'<h3 class="kollel-pane-title">טבלאות בעברית</h3>'
            f'<div class="kollel-tools"><a href="{escape(sources["charts"]["url"], quote=True)}" rel="noopener" target="_blank">למקור ↗</a></div>'
            f'<div class="kollel-charts">{internal(rewrite_links(charts["html"], resolve))}</div></section>')
        tabs.append(("charts", "Hebrew charts", "טבלאות", charts["html"].count("<table")))
        toc.append(f'<a class="kollel-toc l-he" lang="he" dir="rtl" href="#kollel-charts" data-kollel-tab="charts">טבלאות בעברית</a>')

    if chidon:
        questions = "".join(
            f'<li data-q="{tid}-{escape(q["n"], quote=True)}"><button type="button" class="kollel-check" aria-pressed="false" '
            f'aria-label="ידעתי · I knew this" hidden>✓</button><span class="kollel-qn">{escape(q["n"])}.</span> '
            f'<span class="kollel-q">{internal(rewrite_links(q["html"], resolve))}</span>'
            + (f' <span class="kollel-ref">({escape(q["ref"])})</span>' if q["ref"] else "") + "</li>"
            for q in chidon["questions"])
        panes.append(
            f'<section class="kollel-pane" id="kollel-chidon" data-pane="chidon" lang="he" dir="rtl">'
            f'<h3 class="kollel-pane-title">חידונים על הדף</h3>'
            f'<p class="kollel-hint" hidden>סמנו ✓ שאלה שידעתם; הסימון נשמר בדפדפן. <span lang="en" dir="ltr">Tick what you knew; it is kept in this browser.</span></p>'
            f'<ol class="kollel-quiz">{questions}</ol>'
            f'<div class="kollel-tools"><span class="kollel-score" hidden></span><button type="button" data-kollel-reset hidden>איפוס</button>'
            f'<a href="{escape(sources["chidon"]["url"], quote=True)}" rel="noopener" target="_blank">למקור ↗</a></div></section>')
        tabs.append(("chidon", "Review questions", "חידון", len(chidon["questions"])))
        toc.append(f'<a class="kollel-toc l-he" lang="he" dir="rtl" href="#kollel-chidon" data-kollel-tab="chidon">חידונים על הדף ({len(chidon["questions"])})</a>')

    more = []
    if "yosefdas" in sources:
        more.append(f'<a href="{escape(sources["yosefdas"]["url"], quote=True)}" rel="noopener" target="_blank" lang="he" dir="rtl">יוסף דעת · PDF ↗</a>')
    more.append(f'<a href="https://dafyomi.co.il/new_daflinks.php?gid={escape(record.get("gid", ""))}&amp;daf={daf}" rel="noopener" target="_blank">'
                + bi("All Kollel material for this daf ↗", "כל החומר של הכולל לדף ↗") + "</a>" if record.get("gid") else "")
    more.append('<a href="https://www.dafyomi.co.il/askollel.htm" rel="noopener" target="_blank">' + bi("Ask the Kollel ↗", "שאל את הכולל ↗") + "</a>")

    if not panes:
        return None, None, 0
    dedication = (insights or charts or chidon or {}).get("dedication", "")
    tab_buttons = "".join(
        f'<a class="kollel-tab" role="tab" href="#kollel-{key}" data-kollel-tab="{key}" aria-selected="false">'
        f'{bi(en, he)} <span class="kollel-count">{count}</span></a>'
        for key, en, he, count in tabs)
    total = sum(t[3] for t in tabs if t[0] == "insights") or sum(t[3] for t in tabs)
    markup = (
        f'<section class="kollel" id="kollel" aria-labelledby="kollel-heading" data-kollel="{tid}-{daf}">'
        f'<header class="kollel-head"><p class="eyebrow">Kollel Iyun Hadaf · <span lang="he" dir="rtl">כולל עיון הדף</span></p>'
        f'<h2 id="kollel-heading">{bi("Study aids · " + name_en + " " + str(daf), "עזרי לימוד · " + name_he + " דף " + gematria(daf))}</h2>'
        f'<div class="kollel-controls"><button type="button" data-kollel-pin aria-pressed="false" hidden title="Pin beside the text · הצמדה לצד הטקסט">'
        f'{bi("Pin", "הצמד")}</button><button type="button" data-kollel-close hidden aria-label="Close · סגירה">×</button></div>'
        f'<nav class="kollel-tabs" role="tablist" aria-label="Kollel Iyun Hadaf">{tab_buttons}</nav></header>'
        f'<div class="kollel-body">{"".join(panes)}'
        f'<footer class="kollel-credit"><p>Prepared by Kollel Iyun Hadaf of Yerushalayim · Rosh Kollel: Rabbi Mordecai Kornfeld · '
        f'<a href="mailto:daf@dafyomi.co.il">daf@dafyomi.co.il</a> · <a href="https://dafyomi.co.il/" rel="noopener" target="_blank">dafyomi.co.il</a></p>'
        + (f'<p class="kollel-dedication">{escape(dedication)}</p>' if dedication else "")
        + f'<p class="kollel-more">{" ".join(m for m in more if m)}</p></footer></div></section>')
    toc_markup = ('<p class="eyebrow kollel-toc-head">' + bi("Kollel Iyun Hadaf", "כולל עיון הדף") + "</p>" + "".join(toc))
    return markup, toc_markup, total


def add_kollel(output, editions, caches=None):
    """Inject panels into output/shiur/*; copy assets. Returns the number of enriched pages."""
    caches = load_all() if caches is None else caches
    if not caches:
        return 0
    tractates = {t["id"]: t for t in json.loads((HERE / "data/tractates.json").read_text())["tractates"]}
    published = {row["id"] for row in editions}
    by_daf = {}
    for slug in sorted(published):
        match = SLUG.fullmatch(slug)
        if match:
            by_daf.setdefault((match.group(2), int(match.group(3))), slug)
    resolve = link_resolver(caches, published, lambda tid, daf: by_daf.get((tid, daf)))
    from kollel import GID
    shutil.copyfile(ASSETS / "kollel.css", output / "assets/kollel.css")
    shutil.copyfile(ASSETS / "kollel.js", output / "assets/kollel.js")
    enriched = 0
    for slug in sorted(published):
        match = SLUG.fullmatch(slug)
        if not match:
            continue
        tid, daf = match.group(2), int(match.group(3))
        record = caches.get(tid, {}).get("dafim", {}).get(str(daf))
        if not record:
            continue
        record = {**record, "gid": str(GID.get(tid, ""))}
        entry = tractates[tid]
        markup, toc, count = panel(tid, daf, record, (entry["en"], entry["he"]), resolve)
        if not markup:
            continue
        page = output / "shiur" / slug / "index.html"
        html = page.read_text()
        for needle in ("</head>", '<div class="reading-actions">', '<aside class="contents">', "</main>"):
            if html.count(needle) != 1:
                raise ValueError(f"Cannot place study aids in {slug}: {needle}")
        html = html.replace("</head>", '<link rel="stylesheet" href="../../assets/kollel.css"><script defer src="../../assets/kollel.js"></script></head>')
        html = html.replace('<div class="reading-actions">',
                            '<div class="reading-actions"><a class="kollel-open" href="#kollel" data-kollel-open>'
                            + bi("Insights", "עיון הדף") + f' <span class="kollel-count">{count}</span></a>')
        start = html.index('<aside class="contents">')
        end = html.index("</aside>", start)
        html = html[:end] + toc + html[end:]
        html = html.replace("</main>", markup + "</main>")
        page.write_text(html)
        enriched += 1
    return enriched
