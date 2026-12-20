"""Kollel Iyun Hadaf study aids (dafyomi.co.il), cached once per masechet.

English:  Insights into the Daily Daf          (<folder>/insites/<code>-dt-NNN.htm)
Hebrew:   טבלאות בעברית                        (<folder>/hebcharts/<code>-tl-NNN.htm)
          חידונים על הדף  (one page/masechet)   (<folder>/chidon/<code>-cd-alla.htm, anchors #dN)
          יוסף דעת  (PDF, linked, not copied)   (<folder>/yosefdas/<xxxx>-yd-NNN.pdf)

The website build never contacts dafyomi.co.il.  This tool fills the cache in
reader/kollel/data/<tractate>.json; the build reads only that cache.

    python reader/kollel.py fetch arakhin             # whole masechet, resumes
    python reader/kollel.py fetch arakhin --daf 15    # one daf
    python reader/kollel.py fetch arakhin --refresh   # reload what is cached
    python reader/kollel.py fetch current             # today's masechet and the next one
    python reader/kollel.py status                    # coverage of every masechet

Kollel Iyun Hadaf permits printing and redistribution provided its header and
footer accompany the material; the reader therefore shows the Kollel header,
the daf dedication and a link to the original page with every entry.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timezone
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
DATA = HERE / "kollel" / "data"
ASSETS = HERE / "kollel" / "assets"
BASE = "https://dafyomi.co.il/"
AGENT = "Daf-Yomi reader cache (https://moriahise.github.io/Daf-Yomi/)"
SCHEMA = 1

# Reader tractate id -> dafyomi.co.il gemara id (gid). URL patterns are discovered
# from the site's own per-daf link page, never guessed.
GID = {
    "berakhot": 1, "shabbat": 2, "eruvin": 3, "pesachim": 4, "shekalim": 5, "yoma": 6,
    "sukkah": 7, "beitzah": 8, "rosh-hashanah": 9, "taanit": 10, "megillah": 11,
    "moed-katan": 12, "chagigah": 13, "yevamot": 14, "ketubot": 15, "nedarim": 16,
    "nazir": 17, "sotah": 18, "gittin": 19, "kiddushin": 20, "bava-kamma": 21,
    "bava-metzia": 22, "bava-batra": 23, "sanhedrin": 24, "makkot": 25, "shevuot": 26,
    "avodah-zarah": 27, "horayot": 30, "zevachim": 31, "menachot": 32, "chullin": 33,
    "bekhorot": 34, "arakhin": 35, "temurah": 36, "keritot": 37, "meilah": 38,
    "tamid": 39, "kinnim": 40, "middot": 41, "niddah": 42,
}
KINDS = {"insights": "insites", "charts": "hebcharts", "chidon": "chidon", "yosefdas": "yosefdas"}
HEBREW_NUMERALS = dict(zip("אבגדהוזחטיכלמנסעפצקרשת", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400]))
HEBREW_NUMERALS.update({"ך": 20, "ם": 40, "ן": 50, "ף": 80, "ץ": 90})


def tractates():
    return json.loads((HERE / "data/tractates.json").read_text())["tractates"]


def tractate(tid):
    found = next((t for t in tractates() if t["id"] == tid), None)
    if not found or tid not in GID:
        raise SystemExit("Unknown masechet: " + tid + "\nKnown: " + ", ".join(GID))
    return found


# ---------------------------------------------------------------- network
_last = [0.0]


def get(url, delay):
    """Polite GET: one request at a time, a pause between requests, three tries."""
    for attempt in range(3):
        wait = _last[0] + delay - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.monotonic()
        try:
            with urlopen(Request(url, headers={"User-Agent": AGENT}), timeout=30) as response:
                body = response.read(2_000_000)
            head = body[:2000].lower()
            if b"windows-1255" in head or b"iso-8859-8" in head:
                return body.decode("cp1255", errors="replace")  # older Kollel pages
            return body.decode("utf-8-sig", errors="replace")
        except HTTPError as error:
            if error.code == 404:
                return None
            if attempt == 2:
                raise
        except (URLError, OSError):  # includes resets and timeouts
            if attempt == 2:
                raise
        time.sleep(2 ** (attempt + 1))


def discover(tid, delay):
    """Read the site's own link page for a few dafim and turn it into URL templates.

    One daf is not enough: a daf without, say, Hebrew charts has no link to them."""
    entry = tractate(tid)
    first, last = entry["first_daf"], entry["last_daf"]
    samples = list(dict.fromkeys([min(first + 1, last), (first + last) // 2, last, first]))
    templates = {}
    for daf in samples:
        page = get(f"{BASE}new_daflinks.php?gid={GID[tid]}&daf={daf}", delay) or ""
        for kind, folder in KINDS.items():
            if kind in templates:
                continue
            match = re.search(r'href="/?([a-z_]+/' + folder + r'/[^"#?]+)', page)
            if not match:
                continue
            path = match.group(1)
            if kind == "chidon":
                templates[kind] = BASE + path
            elif f"{daf:03d}" in path:
                templates[kind] = BASE + path.replace(f"{daf:03d}", "{daf:03d}")
        if len(templates) == len(KINDS):
            break
    return templates


# ---------------------------------------------------------------- a small tree
VOID = {"br", "img", "hr", "meta", "link", "input", "col", "wbr"}
AUTO_CLOSE = {"p": {"p", "div", "table", "ul", "ol"}, "td": {"td", "tr"}, "tr": {"tr"}, "li": {"li"}}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent")

    def __init__(self, tag, attrs=None, parent=None):
        self.tag, self.attrs, self.children, self.parent = tag, dict(attrs or {}), [], parent

    def classes(self):
        return set((self.attrs.get("class") or "").split())

    def walk(self):
        for child in self.children:
            if isinstance(child, Node):
                yield child
                yield from child.walk()

    def find(self, test):
        return next((n for n in self.walk() if test(n)), None)

    def text(self):
        return "".join(c if isinstance(c, str) else c.text() for c in self.children)


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = self.current = Node("#root")

    def handle_starttag(self, tag, attrs):
        closing = AUTO_CLOSE.get(self.current.tag)
        if closing and tag in closing:
            self.current = self.current.parent or self.root
        node = Node(tag, [(k, v or "") for k, v in attrs], self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.current.children.append(Node(tag, [(k, v or "") for k, v in attrs], self.current))

    def handle_endtag(self, tag):
        node = self.current
        while node is not self.root and node.tag != tag:
            node = node.parent
        if node is not self.root:
            self.current = node.parent

    def handle_data(self, data):
        self.current.children.append(data)


def tree(markup):
    builder = TreeBuilder()
    builder.feed(markup)
    builder.close()
    return builder.root


# ---------------------------------------------------------------- sanitising
INLINE = {"b", "strong", "i", "em", "u", "sup", "sub", "br", "span", "a", "small"}
TABLE = {"table", "thead", "tbody", "tr", "td", "th", "p", "div"}
KEEP_CLASS = {"nm", "dafref", "nc", "firstcell", "firstrow", "firstcol", "textline",
              "masechtalabel", "footnoteline", "tabletext"}


def render(node, page_url, allowed, links):
    """Re-emit only safe tags; no styles, no scripts, absolute or rewritten links."""
    out = []
    for child in node.children:
        if isinstance(child, str):
            out.append(escape(child, quote=False))
            continue
        tag = child.tag
        if tag in {"script", "style", "iframe", "object", "form", "input"}:
            continue
        if tag == "img":
            # The reader's Content-Security-Policy allows only local images.
            src = urljoin(page_url, child.attrs.get("src", ""))
            out.append(f'<a class="kollel-image" href="{escape(src, quote=True)}" rel="noopener" target="_blank">[▣]</a>')
            continue
        inner = render(child, page_url, allowed, links)
        if tag not in allowed:
            out.append(inner)
            continue
        attrs = []
        cls = " ".join(sorted(child.classes() & KEEP_CLASS))
        if cls:
            attrs.append(f' class="{cls}"')
        if tag in {"td", "th"}:
            for key in ("colspan", "rowspan"):
                if child.attrs.get(key, "").isdigit():
                    attrs.append(f' {key}="{child.attrs[key]}"')
        if tag == "a":
            href = child.attrs.get("href", "")
            if href.startswith("#") or not href:
                out.append(inner)  # footnote anchors inside a fragment: keep the text
                continue
            target = links(urljoin(page_url, href))
            attrs.append(f' href="{escape(target, quote=True)}"')
            if target.startswith("http"):
                attrs.append(' rel="noopener" target="_blank"')
        if tag == "span" and not cls:
            out.append(inner)
            continue
        if tag == "br":
            out.append("<br>")
            continue
        out.append(f"<{tag}{''.join(attrs)}>{inner}</{tag}>")
    return "".join(out)


def keep_link(url):
    return url


def clean_text(value):
    return re.sub(r"\s+", " ", value).strip()


def content_root(root):
    return root.find(lambda n: n.attrs.get("id") == "content")


def header_meta(root):
    dedication = root.find(lambda n: "headerdedication" in n.classes())
    box = root.find(lambda n: "dedicationbox" in n.classes())
    return {
        "dedication": clean_text((dedication.text() if dedication else "") + " " + (box.text() if box else "")),
    }


# ---------------------------------------------------------------- parsers
def legacy_insights(root, url):
    """Older pages (e.g. Midos): <p class=subjectafdaf>, <p class=reg|regans>, no #content."""
    items, amud = [], "a"
    for node in root.walk():
        cls = node.classes()
        if node.tag != "p" or not cls:
            continue
        if "resourcelinks" in cls:
            break
        if any(c.startswith("bbb") for c in cls):
            amud = "b"
        elif any(c.startswith("subject") for c in cls):
            number = node.find(lambda n: "num" in n.classes())
            label = clean_text(number.text()) if number else ""
            title = clean_text(node.text())
            if label and title.startswith(label):
                title = title[len(label):].strip()
            items.append({"n": label.rstrip(")") or str(len(items) + 1), "title": title, "amud": amud, "blocks": []})
        elif any(c.startswith("reg") for c in cls) and items:
            for span in node.walk():
                if span.tag == "span" and span.classes() & {"regtype", "regtypeans"}:
                    span.attrs["class"] = "nm"
            html = render(node, url, INLINE, keep_link).strip()
            if html:
                level = "reg1" if "reg1" in cls else "reg"
                items[-1]["blocks"].append({"level": level, "html": html})
    if not items:
        raise ValueError("No insights found in " + url)
    return {**header_meta(root), "items": items}


def parse_insights(markup, url):
    root = tree(markup)
    content = content_root(root)
    if content is None:
        return legacy_insights(root, url)
    items, amud = [], "a"
    for node in content.children:
        if not isinstance(node, Node) or node.tag != "div":
            continue
        cls = node.classes()
        if "bbbline" in cls:
            amud = "b"
            continue
        if "subject" in cls:
            number = node.find(lambda n: "nm" in n.classes())
            title = clean_text(node.text())
            label = clean_text(number.text()) if number else ""
            if label and title.startswith(label):
                title = title[len(label):].strip()
            items.append({"n": label.rstrip(")") or str(len(items) + 1), "title": title, "amud": amud, "blocks": []})
            continue
        if not items:
            items.append({"n": "", "title": "", "amud": amud, "blocks": []})
        level = next((c for c in ("reg2", "reg1", "reg", "regoneword") if c in cls), "reg")
        # Section labels (QUESTION:, ANSWER:, OPINIONS:) are bare spans; mark them.
        for span in node.children:
            if isinstance(span, Node) and span.tag == "span" and not span.classes() and clean_text(span.text()).endswith(":"):
                span.attrs["class"] = "nm"
        html = render(node, url, INLINE, keep_link).strip()
        if html:
            items[-1]["blocks"].append({"level": level, "html": html})
    if not items:
        raise ValueError("No insights found in " + url)
    return {**header_meta(root), "items": items}


def parse_charts(markup, url):
    root = tree(markup)
    content = content_root(root)
    if content is None:
        return None  # older masechtot keep their Hebrew charts as PDF only
    html = render(content, url, INLINE | TABLE, keep_link)
    html = re.sub(r"(\s*\n){2,}", "\n", html).strip()
    # Some legacy headers mix UTF-8 and Windows-1255. Check the actual chart
    # after extracting it, not unrelated bytes elsewhere on the source page.
    if "\ufffd" in html:
        raise ValueError("Invalid character encoding in Hebrew chart: " + url)
    return {**header_meta(root), "html": html} if clean_text(content.text()) else None


def hebrew_number(text):
    return sum(HEBREW_NUMERALS.get(ch, 0) for ch in text)


def parse_chidon(markup, url):
    """Split the masechet's question page into dafim using its #dN anchors."""
    root = tree(markup)
    content = content_root(root)
    if content is None:
        raise ValueError("No #content in " + url)
    by_daf, current, perek = {}, None, ""
    for node in content.children:
        if not isinstance(node, Node):
            continue
        cls = node.classes()
        if "perekline" in cls:
            perek = clean_text(node.text())
            continue
        if "qaline" not in cls:
            continue
        anchor = node.attrs.get("id", "")
        if re.fullmatch(r"d\d+", anchor):
            current = int(anchor[1:])
        if current is None:
            continue
        number = node.find(lambda n: "nm" in n.classes())
        ref = node.find(lambda n: "dafref" in n.classes())
        label = clean_text(number.text()) if number else ""
        if number:
            number.parent.children.remove(number)
        if ref:
            ref.parent.children.remove(ref)
        by_daf.setdefault(current, []).append({
            "n": label.rstrip("."),
            "html": render(node, url, INLINE, keep_link).strip(),
            "ref": clean_text(ref.text()).strip("()") if ref else "",
            "perek": perek,
        })
    return {**header_meta(root), "dafim": {str(k): v for k, v in by_daf.items()}}


# ---------------------------------------------------------------- cache
def cache_path(tid):
    return DATA / f"{tid}.json"


def load(tid):
    path = cache_path(tid)
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"schema": SCHEMA, "tractate": tid, "source": "Kollel Iyun Hadaf · dafyomi.co.il", "templates": {}, "dafim": {}}


def save(tid, data):
    DATA.mkdir(parents=True, exist_ok=True)
    tmp = cache_path(tid).with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    tmp.replace(cache_path(tid))


def now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def fetch(tid, dafim=None, refresh=False, delay=1.2, log=print):
    entry = tractate(tid)
    data = load(tid)
    if refresh or not data["templates"]:
        data["templates"] = discover(tid, delay)
        log(f"{tid}: sources found → {', '.join(sorted(data['templates'])) or 'none'}")
    templates = data["templates"]
    wanted = dafim or range(entry["first_daf"], entry["last_daf"] + 1)

    chidon = None
    if "chidon" in templates and (refresh or any(str(d) not in data["dafim"] for d in wanted)):
        page = get(templates["chidon"], delay)
        try:
            chidon = parse_chidon(page, templates["chidon"]) if page else None
        except ValueError as error:
            log(f"{tid}: chidon skipped ({error})")

    for daf in wanted:
        key = str(daf)
        if key in data["dafim"] and not refresh:
            continue
        record = {"fetched": now(), "sources": {}}
        for kind, parser in (("insights", parse_insights), ("charts", parse_charts)):
            if kind not in templates:
                continue
            url = templates[kind].format(daf=daf)
            page = get(url, delay)
            if page is None:
                continue
            try:
                parsed = parser(page, url)
            except ValueError as error:  # one odd page must not stop a whole masechet
                log(f"{tid} {daf}: {kind} skipped ({error})")
                record.setdefault("errors", []).append(f"{kind}: {error}")
                previous = data["dafim"].get(key, {})
                if kind == "charts" and previous.get("charts"):
                    record["charts"] = previous["charts"]
                    record["sources"]["charts"] = previous["sources"]["charts"]
                continue
            if parsed:
                record[kind] = parsed
                record["sources"][kind] = {"url": url, "sha256": hashlib.sha256(page.encode()).hexdigest()}
        if chidon and chidon["dafim"].get(key):
            record["chidon"] = {"dedication": chidon["dedication"], "questions": chidon["dafim"][key]}
            record["sources"]["chidon"] = {"url": templates["chidon"] + f"?daf={daf}#d{daf}"}
        if "yosefdas" in templates:
            record["sources"]["yosefdas"] = {"url": templates["yosefdas"].format(daf=daf)}
        data["dafim"][key] = record
        save(tid, data)
        found = [k for k in ("insights", "charts", "chidon") if k in record]
        log(f"{tid} {daf}: {', '.join(found) or '—'}")
    data["updated"] = now()
    save(tid, data)
    return data


def status():
    rows = []
    for entry in tractates():
        tid = entry["id"]
        data = load(tid) if cache_path(tid).exists() else {"dafim": {}}
        total = entry["days"]
        got = data["dafim"]
        count = lambda kind: sum(kind in r for r in got.values())
        rows.append((tid, total, len(got), count("insights"), count("charts"), count("chidon")))
    print(f"{'masechet':16} {'dafim':>5} {'cached':>6} {'insights':>8} {'charts':>6} {'chidon':>6}")
    for row in rows:
        if row[2] or "--all" in sys.argv:
            print(f"{row[0]:16} {row[1]:5} {row[2]:6} {row[3]:8} {row[4]:6} {row[5]:6}")
    done = sum(r[2] >= r[1] for r in rows)
    print(f"\n{done}/{len(rows)} masechtot complete")


def current_tractates(days_ahead=21):
    """The masechet learned today (Jerusalem) and whatever begins within three weeks."""
    from datetime import timedelta
    from zoneinfo import ZoneInfo
    sys.path.insert(0, str(HERE))
    import daf_calendar
    today = datetime.now(ZoneInfo("Asia/Jerusalem")).date()
    seen = []
    for offset in range(days_ahead + 1):
        tid = daf_calendar.learning_day(today + timedelta(days=offset))["tractate_id"]
        if tid not in seen:
            seen.append(tid)
    return seen


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    f = sub.add_parser("fetch", help="cache one or more masechtot")
    f.add_argument("tractates", nargs="+", help="reader ids, e.g. arakhin temurah; 'current' or 'all'")
    f.add_argument("--daf", type=int, action="append", help="only these dafim")
    f.add_argument("--refresh", action="store_true", help="reload dafim already cached")
    f.add_argument("--delay", type=float, default=1.2, help="seconds between requests (default 1.2)")
    s = sub.add_parser("status", help="show cache coverage")
    s.add_argument("--all", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "status":
        status()
        return
    ids = []
    for name in args.tractates:
        if name == "all":
            ids += list(GID)
        elif name == "current":
            ids += current_tractates()
        else:
            ids.append(name.strip().lower())
    ids = list(dict.fromkeys(ids))
    print("Masechtot:", ", ".join(ids))
    for tid in ids:
        fetch(tid, args.daf, args.refresh, args.delay)


if __name__ == "__main__":
    main()
