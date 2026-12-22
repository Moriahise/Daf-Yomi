"""The Jerusalem Talmud with Korban HaEdah and Penei Moshe as reading pages: yerushalmi/ on the website.

An addition. It writes only new files (yerushalmi/**, assets/yerushalmi.css) and changes no existing page.
It reads only committed files: reader/talmud/yerushalmi/*.json.gz (Hebrew, Guggenheimer English, both
commentaries in Hebrew) and the translations in reader/lehrhaus/translations (see lehrhaus/yerushalmi.py).
A translation placed in its folder appears here with the next build; nothing else has to be done.

  yerushalmi/                      overview of the 22 tractates (and the Penei-Moshe-only tractates made local)
  yerushalmi/mikdash/              Beit HaMikdash index: every halakhah where the Temple is the subject
  yerushalmi/check/                which translation files were shown, held back or skipped, and why
  yerushalmi/<masechet>/           chapters of a tractate
  yerushalmi/<masechet>/<perek>/   the chapter: a small page and data.json.gz (Yerushalmi, Korban HaEdah,
                                   Penei Moshe, English where present), shown by assets/yerushalmi.js.
                                   The data is compressed because the site has a size limit (build.py).
"""
from __future__ import annotations

import gzip
import json
import re
import shutil
from html import escape
from pathlib import Path

from lehrhaus import korban_haedah, mikdash
from lehrhaus import penei_moshe as penei_moshe_shekalim
from lehrhaus import yerushalmi as y

HERE = Path(__file__).resolve().parent
ASSET_DIR = HERE / "yerushalmi_assets"
ASSETS = ("yerushalmi.css", "yerushalmi.js")
ORDERS = {"zeraim": ("Seder Zeraim", "סדר זרעים"), "moed": ("Seder Moed", "סדר מועד"), "nashim": ("Seder Nashim", "סדר נשים"),
          "nezikin": ("Seder Nezikin", "סדר נזיקין"), "taharot": ("Seder Taharot", "סדר טהרות")}
WORK_ORDER = ("korban-haedah", "penei-moshe")
HEBREW_NUMBERS = "א ב ג ד ה ו ז ח ט י יא יב יג יד טו טז יז יח יט כ כא כב כג כד".split()
_SAFE = re.compile(r"&lt;(/?)(b|i|strong|em|sup|sub)&gt;|&lt;br\s*/?&gt;|&lt;span lang=&quot;he&quot; dir=&quot;rtl&quot;&gt;|&lt;/span&gt;")


def bi(en, he, tag="span"):
    return (f'<{tag} class="l-en" lang="en" dir="ltr">{escape(en)}</{tag}>'
            f'<{tag} class="l-he" lang="he" dir="rtl">{escape(he)}</{tag}>')


def safe(html: str) -> str:
    """Escape everything except a few inline tags without attributes (and the Hebrew span)."""
    raw = re.sub(r"<(/?)(b|i|strong|em|sup|sub)\s[^>]*>", r"<\1\2>", html or "")
    raw = re.sub(r"<(?!/?(?:b|i|strong|em|sup|sub)>|br\s*/?>|span lang=\"he\" dir=\"rtl\">|/span>)[^>]*>", "", raw)
    text = escape(raw, quote=True)

    def keep(m):
        raw = m.group(0)
        if raw.startswith("&lt;br"):
            return "<br>"
        if raw.startswith("&lt;span"):
            return '<span lang="he" dir="rtl">'
        if raw == "&lt;/span&gt;":
            return "</span>"
        return f"<{m.group(1)}{m.group(2)}>"
    out = _SAFE.sub(keep, text)
    # balance: drop a closing tag without its opening tag, close what is still open
    result, stack = [], []
    for token in re.split(r"(<[^>]+>)", out):
        m = re.fullmatch(r"<(/?)(b|i|strong|em|sup|sub|span)(?: [^>]*)?>", token)
        if not m:
            result.append(token)
        elif not m.group(1):
            stack.append(m.group(2))
            result.append(token)
        elif m.group(2) in stack:
            while stack:
                tag = stack.pop()
                result.append(f"</{tag}>")
                if tag == m.group(2):
                    break
    result += [f"</{tag}>" for tag in reversed(stack)]
    return "".join(result)


def letters_he(n: int) -> str:
    return HEBREW_NUMBERS[n - 1] if 1 <= n <= len(HEBREW_NUMBERS) else str(n)


class Frame:
    """Head, header and footer of the site, taken from the built about page (same look, same language buttons)."""

    def __init__(self, output: Path):
        page = (output / "about" / "index.html").read_text(encoding="utf-8")
        self.head = page[:page.index("</head>")]
        self.header = page[page.index('<a class="skip"'):page.index("</header>") + len("</header>")]
        self.footer = page[page.index('<footer class="site-footer">'):page.index("</footer>") + len("</footer>")]

    def page(self, depth: int, title_en: str, title_he: str, body: str, noindex: bool = False, script: bool = False) -> str:
        prefix = "../" * depth

        def fix(markup):
            return re.sub(r'(href|src)="\.\./', lambda m: f'{m.group(1)}="{prefix}', markup)
        head = fix(self.head)
        head = re.sub(r"<title>.*?</title>", f"<title>{escape(title_en)} · {escape(title_he)} · Daf Yomi</title>", head, flags=re.S)
        head += f'<link rel="stylesheet" href="{prefix}assets/yerushalmi.css">'
        if script:
            head += f'<script defer src="{prefix}assets/yerushalmi.js"></script>'
        if noindex:
            head += '<meta name="robots" content="noindex">'
        header = fix(self.header).replace("</nav>", f'<a href="{prefix}yerushalmi/">{bi("Yerushalmi", "ירושלמי")}</a></nav>', 1)
        return f"{head}</head><body>\n{header}\n<main id=\"main\" class=\"about-main yer-main\">{body}</main>\n{fix(self.footer)}\n</body></html>\n"


def names():
    data = json.loads((HERE / "data" / "tractates.json").read_text(encoding="utf-8"))["tractates"]
    return {t["id"]: (t["en"], t["he"]) for t in data}


# ------------------------------------------------------------------ data per tractate
def gather(store: Path | None = None, caches: dict | None = None) -> dict:
    """tid -> {"cache", "classes", "works": {work: {"shown": {id: {en, note}}, "intros", "credit"}}}."""
    result = {}
    # The 22 Korban HaEdah tractates, then the Penei-Moshe-only tractates whose text is local (fahrplan.py).
    extra = [t for t in y.PENEI_MOSHE_ONLY if (caches is None and (y.CACHE / f"{t}.json.gz").exists()) or (caches and t in caches)]
    for tid in [*y.YERUSHALMI, *extra]:
        cache = (caches or {}).get(tid) or y.load_cache(tid)
        if not cache:
            continue
        works = {}
        for work in WORK_ORDER:
            if tid == "shekalim":
                # Shekalim stays with the existing tools (reader/lehrhaus/penei_moshe.py, korban_haedah.py).
                special = penei_moshe_shekalim.load_cache("shekalim")
                tool = korban_haedah if work == "korban-haedah" else penei_moshe_shekalim
                shown = tool.visible("shekalim", special) if special else {}
                works[work] = {"shown": {k: {"en": v, "note": ""} for k, v in shown.items()}, "intros": {}, "held": [],
                               "problems": [], "files": [], "translators": sorted({_shekalim_translator(work)}) if shown else []}
            else:
                c = y.collect(tid, cache, work, store)
                works[work] = {**c, "translators": sorted({e["translator"] for e in c["shown"].values() if e.get("translator")})}
        tally = {}
        for work in WORK_ORDER:
            shown = works[work]["shown"]
            t = {"all": [0, 0]}
            for cid, _ in y.comments(cache, work):
                p, h = cid.split(":")[:2]
                for key in ("all", int(p), f"{p}:{h}"):
                    row = t.setdefault(key, [0, 0])
                    row[0] += cid in shown
                    row[1] += 1
            tally[work] = t
        flagged = {w: y.requirements(cache, w)[1] if tid != "shekalim" else
                   {cid for cid, he in y.comments(cache, w) if mikdash.strong(he, tid)} for w in WORK_ORDER}
        result[tid] = {"cache": cache, "classes": y.classes_of(cache), "works": works, "tally": tally, "flagged": flagged}
    return result


def _shekalim_translator(work):
    return "ChatGPT (OpenAI), AI-assisted translation" if work == "korban-haedah" else "Claude (Anthropic), AI-assisted translation"


def counts(entry, work, perek=None):
    return tuple(entry["tally"][work].get("all" if perek is None else perek, [0, 0]))


def perakim(cache):
    return sorted({int(k.split(":")[0]) for k, s in cache["sections"].items() if s.get("he") or s.get("comments")})


# ------------------------------------------------------------------ pages
def progress(shown, total):
    pct = 0 if not total else round(100 * shown / total)
    return (f'<span class="yer-progress" title="{shown} / {total}"><span class="yer-bar yer-p{pct // 5 * 5}"></span></span>'
            f'<span class="yer-count">{shown:,} / {total:,}</span>')


def work_label(work):
    w = y.WORKS[work]
    return bi(w.name, w.he)


def index_page(data, tnames, output) -> str:
    groups = {}
    for tid, entry in data.items():
        groups.setdefault(entry["cache"].get("order") or {**y.YERUSHALMI, **y.PENEI_MOSHE_ONLY}[tid][1], []).append(tid)
    cards = []
    for order, (en, he) in ORDERS.items():
        items = []
        for tid in groups.get(order, []):
            entry = data[tid]
            ten, the = tnames.get(tid, (tid, tid))
            kern = sum(1 for v in entry["classes"].values() if v["tier"] == "kern")
            rows = "".join(f'<div class="yer-row">{work_label(w)} {progress(*counts(entry, w))}</div>' for w in WORK_ORDER if counts(entry, w)[1])
            items.append(f'<a class="yer-card" href="{tid}/"><h3>{bi(ten, the)}</h3>'
                         f'<div class="yer-small">{len(perakim(entry["cache"]))} {bi("chapters", "פרקים")}'
                         + (f' · <span class="yer-temple">{kern} {bi("Temple halakhot", "הלכות המקדש")}</span>' if kern else "")
                         + f"</div>{rows}</a>")
        if items:  # an order appears only once one of its tractates is on hand
            cards.append(f'<section class="yer-order"><h2>{bi(en, he)}</h2><div class="yer-grid">{"".join(items)}</div></section>')
    kh = sum(counts(e, "korban-haedah")[0] for e in data.values()), sum(counts(e, "korban-haedah")[1] for e in data.values())
    pm = sum(counts(e, "penei-moshe")[0] for e in data.values()), sum(counts(e, "penei-moshe")[1] for e in data.values())
    return (f'<div class="eyebrow">{bi("Talmud Yerushalmi · Beit Midrash", "תלמוד ירושלמי · בית המדרש")}</div>'
            f'<h1>{bi("The Jerusalem Talmud with Korban HaEdah and Penei Moshe", "תלמוד ירושלמי עם קרבן העדה ופני משה")}</h1>'
            f'<p class="yer-lead">{bi("The 22 tractates that Korban HaEdah explains (all of Moed and Nashim, Sanhedrin, Shevuot and Makkot) and, in step with the Daf Yomi, tractates with Penei Moshe alone. Hebrew text, the English of Guggenheimer, both commentaries in Hebrew, and the Beit Midrash English as it is completed.", "עשרים ושתיים המסכתות שקרבן העדה מפרש עליהן (כל סדר מועד וסדר נשים, סנהדרין, שבועות ומכות), ובקצב הדף היומי גם מסכתות עם פני משה בלבד. הטקסט העברי, התרגום האנגלי של גוגנהיימר, שני המפרשים בעברית, ותרגום בית המדרש לאנגלית כפי שהוא מושלם.", "span")}</p>'
            f'<div class="yer-summary"><div>{work_label("korban-haedah")} {progress(*kh)}</div><div>{work_label("penei-moshe")} {progress(*pm)}</div>'
            f'<a class="yer-link" href="mikdash/">{bi("Beit HaMikdash index →", "מפתח בית המקדש ←")}</a>'
            f'<a class="yer-link" href="check/">{bi("Translation check report", "דוח בדיקת התרגומים")}</a></div>'
            + "".join(cards))


def tractate_page(tid, entry, tnames, output) -> str:
    ten, the = tnames.get(tid, (tid, tid))
    cache = entry["cache"]
    rows = []
    for p in perakim(cache):
        hals = sorted({":".join(k.split(":")[:2]) for k in cache["sections"] if int(k.split(":")[0]) == p}, key=y.key_of)
        kern = [h for h in hals if entry["classes"].get(h, {}).get("tier") == "kern"]
        works = "".join(f'<div class="yer-row">{work_label(w)} {progress(*counts(entry, w, p))}</div>' for w in WORK_ORDER if counts(entry, w)[1])
        rows.append(f'<a class="yer-card" href="{p}/"><h3>{bi(f"Chapter {p}", f"פרק {letters_he(p)}")}</h3>'
                    f'<div class="yer-small">{len(hals)} {bi("halakhot", "הלכות")}'
                    + (f' · <span class="yer-temple">{len(kern)} {bi("Temple halakhot", "הלכות המקדש")}</span>' if kern else "")
                    + f"</div>{works}</a>")
    return (f'<div class="eyebrow"><a href="../">{bi("Yerushalmi", "ירושלמי")}</a></div>'
            f'<h1>{bi(ten, the)}</h1>'
            f'<div class="yer-summary">' + "".join(f'<div>{work_label(w)} {progress(*counts(entry, w))}</div>' for w in WORK_ORDER if counts(entry, w)[1])
            + downloads_links(tid, output, 2) + '</div>'
            f'<div class="yer-grid">{"".join(rows)}</div>' + credits(entry, output, 2, tid))


def downloads_links(tid, output, depth):
    links = []
    for w in WORK_ORDER:
        if (output / "downloads" / w / f"{tid}.zip").exists():
            links.append(f'<a class="yer-link" href="{"../" * depth}downloads/{w}/{tid}.zip">{bi(y.WORKS[w].name + " English · ZIP", y.WORKS[w].he + " באנגלית · ZIP")}</a>')
    return "".join(links)


def credits(entry, output, depth, tid):
    cache = entry["cache"]
    c = cache["credits"]
    lines = [f'Hebrew Yerushalmi: {escape(c.get("he", {}).get("title", ""))} ({escape(c.get("he", {}).get("license", ""))})',
             f'English Yerushalmi: {escape(c.get("en", {}).get("title", ""))} ({escape(c.get("en", {}).get("license", ""))})']
    for w in WORK_ORDER:
        lines.append(f'{y.WORKS[w].name} (Hebrew): {escape(c.get(w, {}).get("title", ""))} ({escape(c.get(w, {}).get("license", ""))})')
        tr = entry["works"][w]["translators"]
        if tr or entry["works"][w]["shown"]:
            if tid == "shekalim":
                policy = penei_moshe_shekalim.approval((korban_haedah if w == "korban-haedah" else penei_moshe_shekalim).STORE) or {}
            else:
                policy = y.approval() or {}
            lines.append(f'{y.WORKS[w].name} (English): Beit Midrash translation, AI-assisted'
                         + (f' · {escape("; ".join(tr))}' if tr else "")
                         + (f' · approved by {escape(policy["by"])}' if policy.get("by") else "")
                         + (f' · {escape(policy["license"])}' if policy.get("license") else ""))
    lines.append("Beit HaMikdash notes and introductions are the translator's explanations, not part of the commentary.")
    return '<footer class="yer-credits">' + "<br>".join(lines) + "</footer>"


def chapter_data(tid, perek, entry) -> dict:
    """What yerushalmi.js renders: sanitized HTML strings in compact arrays."""
    cache, classes = entry["cache"], entry["classes"]
    sections = [(k, sec) for k, sec in cache["sections"].items() if int(k.split(":")[0]) == perek]
    halakhot, seen = [], set()
    for ref, _ in sections:
        hal = ":".join(ref.split(":")[:2])
        if hal in seen:
            continue
        seen.add(hal)
        intros = {w: safe(entry["works"][w]["intros"][hal]["note"]) for w in WORK_ORDER if hal in entry["works"][w]["intros"]}
        halakhot.append([hal, classes.get(hal, {}).get("tier", ""), letters_he(int(hal.split(":")[1])), intros])
    rows = []
    for ref, sec in sections:
        notes = {}
        for w in WORK_ORDER:
            items = []
            shown = entry["works"][w]["shown"]
            for n, he in enumerate(sec.get("comments", {}).get(w, []), 1):
                cid = f"{ref}:{n}"
                e = shown.get(cid)
                items.append([safe(he), safe(e["en"]) if e else "", safe(e["note"]) if e and e.get("note") else "",
                              1 if cid in entry["flagged"][w] else 0])
            if items:
                notes[w] = items
        rows.append([ref, safe(sec.get("he", "")), safe(sec.get("en", "")), notes])
    return {"tractate": tid, "perek": perek,
            "works": [[w, y.WORKS[w].name, y.WORKS[w].he, "kh" if w == "korban-haedah" else "pm"] for w in WORK_ORDER],
            "halakhot": halakhot, "sections": rows}


def chapter_page(tid, perek, entry, tnames, output, nav) -> str:
    ten, the = tnames.get(tid, (tid, tid))
    classes = entry["classes"]
    hals = sorted({":".join(k.split(":")[:2]) for k in entry["cache"]["sections"] if int(k.split(":")[0]) == perek}, key=y.key_of)
    toc = []
    for hal in hals:
        tier = classes.get(hal, {}).get("tier", "")
        mark = {"kern": " ◆", "bezug": " ◇"}.get(tier, "")
        toc.append(f'<a href="#h-{hal.replace(":", "-")}" class="yer-t-{tier or "none"}">{escape(hal)}{mark}</a>')
    prev_link, next_link = nav
    pager = ('<nav class="yer-pager">'
             + (f'<a href="../{prev_link}/">{bi("← Chapter " + str(prev_link), "→ פרק " + letters_he(prev_link))}</a>' if prev_link else "<span></span>")
             + f'<a href="../">{bi(ten, the)}</a>'
             + (f'<a href="../{next_link}/">{bi("Chapter " + str(next_link) + " →", "פרק " + letters_he(next_link) + " ←")}</a>' if next_link else "<span></span>")
             + "</nav>")
    meta = " · ".join(f'{work_label(w)} {progress(*counts(entry, w, perek))}' for w in WORK_ORDER if counts(entry, w)[1])
    return (f'<div class="eyebrow"><a href="../../">{bi("Yerushalmi", "ירושלמי")}</a> · <a href="../">{bi(ten, the)}</a></div>'
            f'<h1>{bi(f"{ten} · Chapter {perek}", f"{the} · פרק {letters_he(perek)}")}</h1>'
            f'<div class="yer-summary">{meta}</div>{pager}'
            f'<nav class="yer-toc" aria-label="Halakhot">{"".join(toc)}</nav>'
            f'<p class="yer-legend">{bi("◆ the Temple is the subject · ◇ related · a marked comment names the Temple", "◆ המקדש עיקר הנושא · ◇ נוגע לעניין · פירוש מסומן מזכיר את המקדש")}</p>'
            f'<div id="yer-app" class="yer-app" data-src="data.json.gz"><p class="yer-loading">'
            + bi("Loading the text …", "הטקסט נטען …") + '</p><noscript><p>'
            + bi("This chapter is shown with JavaScript.", "פרק זה מוצג באמצעות JavaScript.")
            + "</p></noscript></div>" + pager + credits(entry, output, 3, tid))


def mikdash_page(data, tnames) -> str:
    blocks = []
    total_kern = 0
    for tid, entry in data.items():
        ten, the = tnames.get(tid, (tid, tid))
        kern = [h for h, v in entry["classes"].items() if v["tier"] == "kern"]
        rel = [h for h, v in entry["classes"].items() if v["tier"] == "bezug"]
        if not kern and not rel:
            continue
        total_kern += len(kern)

        def link(h):
            p = h.split(":")[0]
            shown = sum(counts_hal(entry, w, h)[0] for w in WORK_ORDER)
            total = sum(counts_hal(entry, w, h)[1] for w in WORK_ORDER)
            return f'<a href="../{tid}/{p}/#h-{h.replace(":", "-")}">{escape(h)}<small>{shown}/{total}</small></a>'
        blocks.append(f'<section class="yer-order"><h2>{bi(ten, the)}</h2>'
                      + (f'<div class="yer-mk"><strong>{bi("The Temple is the subject", "המקדש עיקר הנושא")}</strong>{"".join(link(h) for h in kern)}</div>' if kern else "")
                      + (f'<details class="yer-mk"><summary>{bi(f"Related ({len(rel)})", f"נוגע לעניין ({len(rel)})")}</summary>{"".join(link(h) for h in rel)}</details>' if rel else "")
                      + "</section>")
    return (f'<div class="eyebrow"><a href="../">{bi("Yerushalmi", "ירושלמי")}</a></div>'
            f'<h1>{bi("Beit HaMikdash in the Yerushalmi", "בית המקדש בתלמוד ירושלמי")}</h1>'
            f'<p class="yer-lead">{bi(f"{total_kern} halakhot whose subject is the Temple, its service, its staff and its offerings, and the halakhot that touch on it. Numbers: comments with English / all comments of both commentaries.", f"{total_kern} הלכות שעיקרן המקדש, עבודתו, משרתיו וקרבנותיו, וההלכות הנוגעות בו. המספרים: פירושים מתורגמים / כל הפירושים של שני המפרשים.")}</p>'
            + "".join(blocks))


def counts_hal(entry, work, hal):
    return tuple(entry["tally"][work].get(hal, [0, 0]))


def check_page(data) -> str:
    rows = []
    for tid, entry in data.items():
        for w in WORK_ORDER:
            c = entry["works"][w]
            if tid == "shekalim" or not (c["files"] or c["problems"] or c["held"]):
                continue
            issues = c["problems"] + [f"held back, Beit HaMikdash note missing: {x}" for x in c["held"]] \
                + [f"introduction missing (shown anyway): {h}" for h in c.get("missing_intros", [])]
            rows.append(f'<section class="yer-check"><h2>{escape(y.WORKS[w].name)} · {escape(tid)}</h2>'
                        f'<p>{len(c["files"])} files · {len(c["shown"])} comments shown · {len(c["held"])} held back · {len(c["problems"])} problems'
                        + ("" if c["approved"] else " · <strong>not covered by reader/lehrhaus/translations/yerushalmi.json</strong>") + "</p>"
                        + (f'<ul>{"".join(f"<li>{escape(x)}</li>" for x in issues)}</ul>' if issues else "") + "</section>")
    return (f'<div class="eyebrow"><a href="../">{bi("Yerushalmi", "ירושלמי")}</a></div>'
            f'<h1>{bi("Translation check report", "דוח בדיקת התרגומים")}</h1>'
            '<p class="yer-lead">Every file in reader/lehrhaus/translations/&lt;work&gt;/&lt;masechet&gt;/ is checked comment by comment at each build. '
            'What passes is shown; everything else is listed here and skipped. Shekalim is checked by its own tools.</p>'
            + ("".join(rows) or "<p>No translation files yet.</p>"))


def write(path: Path, html: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8")


def remove(output: Path) -> None:
    """Take every file of this module out of the output again."""
    shutil.rmtree(output / "yerushalmi", ignore_errors=True)
    for name in ASSETS:
        (output / "assets" / name).unlink(missing_ok=True)
    y.remove(output)


def size(output: Path) -> int:
    return sum(p.stat().st_size for p in output.rglob("*") if p.is_file())


def add_yerushalmi(output: Path, store: Path | None = None, caches: dict | None = None) -> int:
    """Write the Yerushalmi pages and their stylesheet; returns the number of pages (0 without caches)."""
    data = gather(store, caches)
    if not data or not (output / "about" / "index.html").exists():
        return 0
    frame = Frame(output)
    tnames = names()
    for name in ASSETS:
        shutil.copyfile(ASSET_DIR / name, output / "assets" / name)
    root = output / "yerushalmi"
    pages = 0
    write(root / "index.html", frame.page(1, "Yerushalmi", "ירושלמי", index_page(data, tnames, output)))
    write(root / "mikdash" / "index.html", frame.page(2, "Beit HaMikdash in the Yerushalmi", "בית המקדש בירושלמי", mikdash_page(data, tnames)))
    write(root / "check" / "index.html", frame.page(2, "Translation check", "בדיקת תרגומים", check_page(data), noindex=True))
    pages += 3
    for tid, entry in data.items():
        ten, the = tnames.get(tid, (tid, tid))
        write(root / tid / "index.html", frame.page(2, f"{ten} · Yerushalmi", f"{the} · ירושלמי", tractate_page(tid, entry, tnames, output)))
        pages += 1
        chapters = perakim(entry["cache"])
        for i, p in enumerate(chapters):
            nav = (chapters[i - 1] if i else None, chapters[i + 1] if i + 1 < len(chapters) else None)
            folder = root / tid / str(p)
            write(folder / "index.html",
                  frame.page(3, f"{ten} {p} · Yerushalmi", f"{the} {letters_he(p)} · ירושלמי", chapter_page(tid, p, entry, tnames, output, nav),
                             script=True))
            blob = json.dumps(chapter_data(tid, p, entry), ensure_ascii=False, separators=(",", ":")).encode()
            (folder / "data.json.gz").write_bytes(gzip.compress(blob, compresslevel=9, mtime=0))
            pages += 1
    return pages
