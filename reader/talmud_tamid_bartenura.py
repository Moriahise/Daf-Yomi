"""Bartenura on Mishnah Tamid for the Daf Yomi pages of Tamid (one-time local copy; the build never fetches).

Tamid has no Rashi. The Lehrhaus shows Bartenura on each Gemara passage of Tamid 27–33 that carries
the Mishnah it explains, like Rashi elsewhere.

    python3 reader/talmud_tamid_bartenura.py        writes reader/talmud/bartenura/tamid.json.gz

Sources (Sefaria, licence checked as in talmud_special.py):
  Hebrew   Bartenura on Mishnah Tamid, "On Your Way" (Public Domain)
  English  Bartenura on Mishnah, trans. Rabbi Robert Alpert, 2020 (CC-BY)
Placement: each Mishnah is anchored at the first Tamid passage that Sefaria links to it (in Mishnah order,
never going back); inside the window up to the next Mishnah, a comment goes to the first passage that
contains its lemma (the Hebrew Gemara of the published source sheets), otherwise to the anchor.
Mishnah 1:1–1:2 is printed on 25b–26a, which have no Daf Yomi page; its comments land where the Gemara
on 27a–28a discusses them.
"""
from __future__ import annotations

import json
import re
import sys
from html import unescape
from pathlib import Path
from urllib.parse import quote

from talmud import api, write_cache
from talmud_special import edition

HERE = Path(__file__).resolve().parent
OUT = HERE / "talmud" / "bartenura" / "tamid.json.gz"
SITE = HERE.parent / "site" / "shiur"
HEBREW = ("Bartenura on Mishnah Tamid", "On Your Way")
ENGLISH = ("Bartenura on Mishnah Tamid", "Bartenura on Mishnah, trans. by Rabbi Robert Alpert, 2020")
FINALS = str.maketrans("ךםןףץ", "כמנפצ")


def letters(text: str) -> str:
    text = re.sub(r"[\u0591-\u05C7]", "", re.sub(r"<[^>]+>", " ", text or ""))
    return re.sub(r"\s+", " ", re.sub(r"[^א-ת ]", " ", text)).strip().translate(FINALS)


def segment_key(ref: str):
    daf, n = ref.split(":")
    return int(daf[:-1]), daf[-1], int(n)


def sheet_lines(first=26, last=33) -> dict[str, str]:
    """Hebrew Gemara per Sefaria passage from the published source sheets (as learn.js reads them)."""
    lines = {}
    for daf in range(first, last + 1):
        path = next(iter(sorted(SITE.glob(f"cycle-*-tamid-{daf}/sources/index.html"))), None)
        if not path:
            continue
        for article in re.finditer(r'<article class="source"[^>]*>(.*?)</article>', path.read_text(encoding="utf-8"), re.S):
            inner = article.group(1)
            head = re.search(r'<h3><span class="l-en\s*"[^>]*>(.*?)</span>', inner)
            m = re.search(r"(\d+)([ab])(?::(\d+)(?:-(\d+))?)?$", unescape(head.group(1)).strip()) if head else None
            quote_ = re.search(r"<blockquote[^>]*>(.*?)</blockquote>", inner, re.S)
            if not m or int(m.group(1)) != daf or not quote_:
                continue
            rows = [unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in quote_.group(1).split("\n")]
            for k, text in enumerate([x for x in rows if x]):
                lines[f"{daf}{m.group(2)}:{int(m.group(3) or 1) + k}"] = text
    return lines


def links(hebrew) -> dict[str, list[str]]:
    out = {}
    for p, chapter in enumerate(hebrew, 1):
        for m in range(1, len(chapter) + 1):
            rows = api(f"links/Mishnah_Tamid.{p}.{m}?with_text=0") or []
            out[f"{p}:{m}"] = [r["ref"] for r in rows if r.get("category") == "Talmud" and r["ref"].startswith("Tamid ")]
    return out


def place(hebrew, lines, linked) -> dict[str, str]:
    segs = sorted(lines, key=segment_key)
    index = {s: i for i, s in enumerate(segs)}
    text = [f" {letters(lines[s])} " for s in segs]

    def start(ref):
        r = ref.replace("Tamid ", "").split("-")[0]
        return index.get(r if ":" in r else r + ":1")
    order = sorted(linked, key=lambda k: tuple(map(int, k.split(":"))))
    anchors, previous = {}, 0
    for mk in order:
        starts = sorted(s for s in (start(r) for r in linked[mk]) if s is not None)
        anchors[mk] = next((s for s in starts if s >= previous), previous)
        previous = anchors[mk]
    placed = {}
    for j, mk in enumerate(order):
        low = anchors[mk]
        high = max(anchors[order[j + 1]] if j + 1 < len(order) else len(segs), low + 1)
        p, m = map(int, mk.split(":"))
        current = low
        for c, comment in enumerate(hebrew[p - 1][m - 1], 1):
            lemma = re.search(r"<b>(.*?)</b>", comment)
            words = letters(lemma.group(1) if lemma else comment).split()
            for n in (4, 3, 2, 1):
                if len(words) < n:
                    continue
                variants = {" " + " ".join(words[:n]) + " ",
                            " " + " ".join(w[1:] if w.startswith("ו") and len(w) > 2 else w for w in words[:n]) + " "}
                hit = next((i for i in range(current, high) if any(v in text[i] for v in variants)), None)
                if hit is not None:
                    current = hit
                    break
            placed[f"{mk}:{c}"] = segs[current]
    return placed


def main():
    he, he_credit = edition(HEBREW[0], "hebrew", HEBREW[1])
    en, en_credit = edition(ENGLISH[0], "english", ENGLISH[1])
    lines = sheet_lines()
    placed = place(he, lines, links(he))
    comments = {}
    for p, chapter in enumerate(he, 1):
        for m, mishnah in enumerate(chapter, 1):
            for c, text in enumerate(mishnah, 1):
                try:
                    english = en[p - 1][m - 1][c - 1] or ""
                except IndexError:
                    english = ""
                comments[f"{p}:{m}:{c}"] = {"he": text, "en": english, "segment": placed[f"{p}:{m}:{c}"]}
    payload = {"tractate": "tamid", "work": "bartenura", "source": "Mishnah Tamid",
               "credits": {"bartenura": {**he_credit, "source": "https://www.sefaria.org/" + quote(HEBREW[0].replace(" ", "_"))},
                           "bartenura_en": {**en_credit, "title": "English: Rabbi Robert Alpert, 2020 (Sefaria)"}},
               "comments": comments}
    write_cache(OUT, payload)
    print(f"{len(comments)} comments, {sum(1 for c in comments.values() if c['en'])} with English, "
          f"{len({c['segment'] for c in comments.values()})} passages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
