"""Refresh the licensed Sefaria editions used for Shekalim, Kinnim and Middot.

Run `python3 reader/talmud_special.py` from the repository. The website build
uses only committed data, and refreshes write each cache atomically.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

from talmud import PENEI_MOSHE, SPECIAL_OUT, YERUSHALMI_EN, YERUSHALMI_HE, api, clean, flat, write_cache

DATA = SPECIAL_OUT
PRIMARY = {
    "shekalim": ("Jerusalem Talmud Shekalim", YERUSHALMI_EN, {
        "penei-moshe": ("Penei Moshe on Jerusalem Talmud Shekalim", PENEI_MOSHE),
        "korban-haedah": ("Korban HaEdah on Jerusalem Talmud Shekalim", PENEI_MOSHE),
    }),
    "kinnim": ("Mishnah Kinnim", "Mishnah Yomit by Dr. Joshua Kulp", {
        "bartenura": ("Bartenura on Mishnah Kinnim", "On Your Way"),
        "rambam": ("Rambam on Mishnah Kinnim", "Vilna edition"),
    }),
    "middot": ("Mishnah Middot", "Mishnah Yomit by Dr. Joshua Kulp", {
        "bartenura": ("Bartenura on Mishnah Middot", "On Your Way"),
        "rambam": ("Rambam on Mishnah Middot", "Vilna Edition"),
    }),
}
LICENSES = {"Public Domain", "CC-BY"}


def edition(title, language, version):
    key = quote(language + "|" + version)
    response = api(f"v3/texts/{quote(title, safe='')}?version={key}") or {}
    data = next((v for v in response.get("versions", []) if v.get("versionTitle") == version), None)
    if not data or data.get("license") not in LICENSES or not data.get("text"):
        raise ValueError(f"Missing licensed edition: {title} ({version})")
    url = "https://www.sefaria.org/" + quote(title.replace(" ", "_"))
    return data["text"], {"title": version, "source": url, "license": data["license"]}


def lookup(tree, path):
    for i in path:
        if not isinstance(tree, list) or not 1 <= i <= len(tree):
            return []
        tree = tree[i - 1]
    return tree


def segments(tree, depth, path=()):
    if len(path) == depth:
        if clean(tree):
            yield path, clean(tree)
        return
    if isinstance(tree, list):
        for i, sub in enumerate(tree, 1):
            yield from segments(sub, depth, (*path, i))


def fetch(tractate):
    title, version, works = PRIMARY[tractate]
    depth = 3 if tractate == "shekalim" else 2
    with ThreadPoolExecutor(max_workers=3) as pool:
        base = pool.submit(edition, title, "english", version)
        voices = {key: pool.submit(edition, name, "hebrew", ver) for key, (name, ver) in works.items()}
        hebrew = pool.submit(edition, title, "hebrew", YERUSHALMI_HE) if tractate == "shekalim" else None
        text, credit = base.result()
        commentaries = {key: result.result() for key, result in voices.items()}
        comparable = hebrew.result()[0] if hebrew else []
    rows = {}
    counts = dict.fromkeys(works, 0)
    for path, en in segments(text, depth):
        comments = {}
        for key, (tree, _) in commentaries.items():
            items = flat(lookup(tree, path))
            if items:
                comments[key] = items
                counts[key] += len(items)
        row = {"en": en, "comments": comments}
        if comparable:
            row["editionHe"] = "".join(letter for letter in clean(lookup(comparable, path)) if "א" <= letter <= "ת")
        rows[":".join(map(str, path))] = row
    if not rows or not all(counts.values()):
        raise ValueError(f"Incomplete source cache for {tractate}: {len(rows)} segments, {counts}")
    payload = {"tractate": tractate, "source": title,
               "credits": {"en": credit, **{k: c for k, (_, c) in commentaries.items()}}, "sections": rows}
    return payload, counts


def main():
    for tractate in PRIMARY:
        payload, counts = fetch(tractate)
        output = DATA / f"{tractate}.json.gz"
        write_cache(output, payload)
        print(f"{tractate}: {len(payload['sections'])} passages, {counts}", flush=True)


if __name__ == "__main__":
    main()
