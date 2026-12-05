"""Guided learning ("Begin learning"): stored texts, data files and placement on shiur pages."""
import gzip
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import learn_pages  # noqa: E402
from talmud import write_cache  # noqa: E402

HERE = Path(__file__).resolve().parent
TRACTATES = json.loads((HERE / "data" / "tractates.json").read_text(encoding="utf-8"))["tractates"]

PAGE = """<!doctype html><html><head><title>x</title></head><body><main><div class="reading-top"><div class="reading-actions"><a href="./sources/">Source sheet</a></div></div>
<div class="lesson-body"><div class="guiding-question"><p class="l-en">Why?</p></div></div></main></body></html>"""


class StoredTextsTests(unittest.TestCase):
    def test_every_bavli_masechet_is_stored_with_english_rashi_and_tosafot(self):
        caches = learn_pages.load_caches()
        for t in TRACTATES:
            if t["sefaria"].startswith("Jerusalem Talmud") or t["id"] in ("kinnim", "middot"):
                continue                     # Shekalim is learned from the Yerushalmi; Kinnim and Middot are Mishnah only
            self.assertTrue(t["id"] in caches, t["id"])
            dafim = caches[t["id"]]["dafim"]
            self.assertGreaterEqual(len(dafim), (t["last_daf"] - t["first_daf"] + 1) * 0.9, t["id"])
            amudim = [a for d in dafim.values() for a in d.values()]
            self.assertTrue(all(a["en"] for a in amudim), t["id"])
            if t["id"] not in ("tamid", "middot", "kinnim"):
                self.assertTrue(any("rashi" in a or "rashbam" in a for a in amudim), t["id"])
            credits = caches[t["id"]]["credits"]
            self.assertTrue(all(c["license"] in {"Public Domain", "CC-BY", "CC-BY-NC", "CC0", "CC-BY-SA"} for c in credits.values()))

    def test_yerushalmi_accompanies_mishnayot_where_it_exists(self):
        caches = learn_pages.load_caches()
        berakhot = caches["berakhot"]["dafim"]["2"]["a"]
        self.assertTrue(berakhot["yerushalmi"])
        first = berakhot["yerushalmi"][0]
        self.assertEqual(first["mishnah"], "Mishnah Berakhot 1:1")
        self.assertTrue(first["he"] and first["en"])
        self.assertNotIn('class="footnote"', json.dumps(first, ensure_ascii=False))
        self.assertFalse(any("yerushalmi" in a for d in caches["arakhin"]["dafim"].values() for a in d.values()))

    def test_shekalim_kinnim_and_middot_align_with_published_source_sheets(self):
        caches = learn_pages.load_caches()
        published = HERE.parent / "site" / "shiur"
        checks = {"shekalim": (2, 22, {"penei-moshe", "korban-haedah"}),
                  "kinnim": (23, 25, {"bartenura", "rambam"}),
                  "middot": (34, 37, {"bartenura", "rambam"})}
        for tractate, (first, last, expected) in checks.items():
            observed = set()
            for daf in range(first, last + 1):
                paths = sorted(published.glob(f"cycle-*-{tractate}-{daf}/sources/index.html"))
                self.assertTrue(paths, (tractate, daf))
                for path in paths:
                    record = learn_pages.special_record(caches[tractate], path)
                    for passages in record["passages"].values():
                        self.assertTrue(passages)
                        for item in passages:
                            self.assertTrue(item["he"] and (item["en"] or item["contextEn"]))
                            self.assertFalse(item["en"] and item["contextEn"])
                            observed.update(item["comments"])
            self.assertEqual(observed, expected)

    def test_boundary_and_split_mishnah_keep_their_source_reference(self):
        caches = learn_pages.load_caches()
        published = HERE.parent / "site" / "shiur"
        shekalim = learn_pages.special_record(caches["shekalim"], published / "cycle-15-shekalim-6/sources/index.html")
        self.assertNotEqual(shekalim["passages"]["a"][-1]["ref"], "2:4:1")
        self.assertEqual(shekalim["passages"]["b"][0]["ref"], "2:4:1")
        kinnim = learn_pages.special_record(caches["kinnim"], published / "cycle-14-kinnim-23/sources/index.html")
        left, right = kinnim["passages"]["a"][-1], kinnim["passages"]["b"][0]
        self.assertEqual(left["ref"], "2:3")
        self.assertEqual(right["ref"], left["ref"])
        self.assertNotEqual(left["he"], right["he"])
        self.assertEqual(left["contextEn"], right["contextEn"])
        self.assertFalse(left["en"] or right["en"])

    def test_cache_error_preserves_previous_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "cache.json.gz"
            write_cache(path, {"complete": True})
            previous = path.read_bytes()
            with self.assertRaises(TypeError):
                write_cache(path, {"unserializable": object()})
            self.assertEqual(path.read_bytes(), previous)


class PlacementTests(unittest.TestCase):
    def test_pages_gain_only_the_button_assets_and_a_data_file(self):
        caches = {"arakhin": learn_pages.load_caches()["arakhin"]}
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder)
            (out / "assets").mkdir()
            for slug in ("cycle-14-arakhin-18", "cycle-14-arakhin-19"):
                page = out / "shiur" / slug
                (page / "sources").mkdir(parents=True)
                (page / "index.html").write_text(PAGE)
                (page / "sources" / "index.html").write_text("<html></html>")
            odd = out / "shiur" / "cycle-14-arakhin-20"
            (odd / "sources").mkdir(parents=True)
            (odd / "index.html").write_text("<html><head></head><body>no lesson markup</body></html>")
            (odd / "sources" / "index.html").write_text("<html></html>")
            editions = [{"id": s} for s in ("cycle-14-arakhin-18", "cycle-14-arakhin-19", "cycle-14-arakhin-20")]
            self.assertEqual(learn_pages.add_learning(out, editions, caches), 2)
            html = (out / "shiur/cycle-14-arakhin-18/index.html").read_text()
            self.assertEqual(html.count("data-lh-start"), 2)
            self.assertIn('data-lh-next="../cycle-14-arakhin-19/"', html)
            self.assertIn('data-lh-data="../../data/learn/cycle-14-arakhin-18.json.gz"', html)
            self.assertIn('href="../../assets/learn.css"', html)
            stripped = html.replace('<link rel="stylesheet" href="../../assets/learn.css"><script defer src="../../assets/learn-voices.js"></script><script defer src="../../assets/learn.js"></script>', "")
            import re
            stripped = re.sub(r'<button type="button" class="lh-start[^"]*"[^>]*>.*?</button>', "", stripped)
            self.assertEqual(stripped, PAGE)
            self.assertEqual((odd / "index.html").read_text(), "<html><head></head><body>no lesson markup</body></html>")
            with gzip.open(out / "data/learn/cycle-14-arakhin-18.json.gz", "rt", encoding="utf-8") as file:
                record = json.load(file)
            self.assertEqual(set(record["en"]), {"a", "b"})
            self.assertIn("rashi", record)
            for name in learn_pages.FILES:
                self.assertTrue((out / "assets" / name).is_file())

    def test_scripts_are_valid_and_carry_the_prayers(self):
        voices = (learn_pages.ASSETS / "learn-voices.js").read_text(encoding="utf-8")
        for role in ("chavruta", "rav", "rosh", "chacham", "yoetz"):
            self.assertIn(f"{role}: {{ en:", voices)
        for words in ("שֶׁלֹּא יֶאֱרַע דְּבַר תַּקָּלָה", "מוֹדֶה אֲנִי לְפָנֶיךָ", "הַדְרָן עֲלָךְ"):
            self.assertIn(words, voices)
        node = shutil.which("node")
        if node:
            for name in ("learn.js", "learn-voices.js"):
                subprocess.run([node, "--check", str(learn_pages.ASSETS / name)], check=True)


if __name__ == "__main__":
    unittest.main()
