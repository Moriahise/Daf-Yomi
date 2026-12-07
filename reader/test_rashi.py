"""Rashi in English (reader/lehrhaus/translations/rashi): parts, display rules, downloads, no network."""
import gzip
import json
import re
import socket
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lehrhaus import rashi as R  # noqa: E402
import learn_pages  # noqa: E402

HERE = Path(__file__).resolve().parent


def offline(test):
    """Every network connection fails while the test runs."""
    def wrapped(self):
        def refuse(*args, **kwargs):
            raise AssertionError("network access attempted")
        with mock.patch.object(socket, "create_connection", refuse), mock.patch.object(socket.socket, "connect", refuse):
            return test(self)
    wrapped.__name__ = test.__name__
    return wrapped


class PlanTests(unittest.TestCase):
    def test_parts_are_two_dafim_and_the_last_takes_an_odd_daf(self):
        plan = R.plan("arakhin")
        self.assertEqual(plan[0], (1, 2, 3))
        self.assertEqual(plan[9], (10, 20, 21))
        self.assertEqual(plan[-1], (16, 32, 34))
        self.assertEqual(R.part_for("arakhin", 25), (12, 24, 25))
        self.assertEqual(R.part_name(10, 20, 21), "teil-10-20-21.json")

    def test_ids_follow_sefaria(self):
        cache = R.load_cache("arakhin")
        rows = {cid: he for cid, he, _, _ in R.comments(cache, 20, 20)}
        self.assertTrue(rows["20a:3:1"].startswith("אמדוהו מאליו"))
        self.assertEqual(R.fingerprint(rows["20a:3:1"]), "aaf57bb9")


class StoredPartsTests(unittest.TestCase):
    @offline
    def test_every_uploaded_part_matches_the_text_cache(self):
        self.assertEqual(R.check(), [])

    def test_approval_is_recorded(self):
        standing = R.approval()
        self.assertEqual((standing["by"], standing["license"], standing["policy"]), ("Mario", "CC0", "sefaria-first"))


class DisplayTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = Path(self.tmp.name)
        (self.store / "approval.json").write_text(json.dumps({"by": "Mario", "license": "CC0", "policy": "sefaria-first"}))
        self.cache = R.load_cache("arakhin")
        R._SHOWN.clear()

    def tearDown(self):
        self.tmp.cleanup()
        R._SHOWN.clear()

    def worksheet(self, start, english=lambda cid, he: "<b>Lemma</b> – " + "word " * max(1, len(he.split()))):
        lines = [f"{cid}\t{english(cid, he)}" for cid, he, en, _ in R.comments(self.cache, *R.part_for("arakhin", start)[1:]) if not en]
        path = self.store / "w.tsv"
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path

    @offline
    def test_make_writes_a_complete_part_and_never_overwrites(self):
        target = R.make("arakhin", 20, self.worksheet(20), store=self.store, cache=self.cache, today="2026-12-07")
        self.assertEqual(target.name, "teil-10-20-21.json")
        part = json.loads(target.read_text())
        self.assertEqual((part["masechet"], part["teil"], part["range"]), ("arakhin", 10, "20-21"))
        self.assertEqual(part["comments"]["20a:3:1"]["h"], "aaf57bb9")
        self.assertTrue(part["comments"]["20a:3:1"]["he"].startswith("אמדוהו"))
        with self.assertRaises(FileExistsError):
            R.make("arakhin", 20, self.worksheet(20), store=self.store, cache=self.cache)

    def test_make_rejects_gaps_hebrew_and_foreign_tags(self):
        path = self.worksheet(20)
        lines = path.read_text().splitlines()
        path.write_text("\n".join(lines[1:]) + "\n")
        with self.assertRaisesRegex(ValueError, "missing 20a:1:1"):
            R.make("arakhin", 20, path, store=self.store, cache=self.cache)
        self.worksheet(20, lambda cid, he: "<b>x</b> – עברית" if cid == "20a:1:1" else "<b>x</b> – y")
        with self.assertRaisesRegex(ValueError, "Hebrew outside"):
            R.make("arakhin", 20, self.store / "w.tsv", store=self.store, cache=self.cache)
        self.worksheet(20, lambda cid, he: '<a href="x">x</a>' if cid == "20a:1:1" else "<b>x</b> – y")
        with self.assertRaisesRegex(ValueError, "tag not allowed"):
            R.make("arakhin", 20, self.store / "w.tsv", store=self.store, cache=self.cache)

    def test_translation_fills_only_gaps_and_marks_its_source(self):
        R.make("arakhin", 32, self.worksheet(32), store=self.store, cache=self.cache, today="2026-12-07")
        with mock.patch.object(R, "STORE", self.store):
            record = learn_pages.daf_record(self.cache, 33)
        english, by = record["rashi_en"], record["rashi_en_by"]
        marks = [m for amud in by.values() for row in amud for m in row]
        self.assertEqual(marks.count("s"), 4)                  # Sefaria's four comments on 33 stay
        self.assertGreater(marks.count("b"), 40)
        self.assertNotIn("", marks)
        sefaria = self.cache["dafim"]["33"]
        for amud, rows in by.items():
            for s, row in enumerate(rows):
                for c, mark in enumerate(row):
                    if mark == "s":
                        self.assertEqual(english[amud][s][c], sefaria[amud]["rashi_en"][s][c])
        self.assertEqual(record["credits"]["rashi_bm"]["license"], "CC0")
        self.assertEqual(record["credits"]["rashi_bm"]["source"], "../../downloads/rashi/arakhin.zip")

    def test_changed_hebrew_revocation_and_missing_approval_hide_a_translation(self):
        R.make("arakhin", 20, self.worksheet(20), store=self.store, cache=self.cache, today="2026-12-07")
        (self.store / "arakhin.en.json").write_text(json.dumps({"comments": {"20a:4:1": {"status": "revoked"}}}))
        changed = json.loads(json.dumps(self.cache))
        changed["dafim"]["20"]["a"]["rashi"][0][0] = "נוסח אחר לגמרי - פירוש"
        shown = R.visible("arakhin", changed, self.store)
        self.assertNotIn("20a:1:1", shown)                    # Hebrew changed
        self.assertNotIn("20a:4:1", shown)                    # revoked in the main file
        self.assertIn("20a:3:1", shown)
        (self.store / "approval.json").unlink()
        self.assertEqual(R.visible("arakhin", self.cache, self.store), {})

    def test_without_translations_the_record_is_unchanged(self):
        empty = Path(self.tmp.name) / "empty"
        empty.mkdir()
        before = {"credits": self.cache["credits"]}
        for amud, data in self.cache["dafim"]["21"].items():
            for key in ("en", "rashi", "rashi_en", "rashbam", "rashbam_en", "tosafot", "tosafot_en", "yerushalmi"):
                if key in data:
                    before.setdefault(key, {})[amud] = data[key]
        with mock.patch.object(R, "STORE", empty):
            self.assertEqual(learn_pages.daf_record(self.cache, 21), before)

    @offline
    def test_downloads_are_local_complete_and_stable(self):
        R.make("arakhin", 20, self.worksheet(20), store=self.store, cache=self.cache, today="2026-12-07")
        out = Path(self.tmp.name) / "site"
        self.assertEqual(R.export(out, self.store, {"arakhin": self.cache}), 1)
        data = json.loads((out / "downloads/rashi/arakhin.json").read_text())
        self.assertEqual(len(data["comments"]), sum(1 for _ in R.comments(self.cache, 0, 10 ** 4)))
        row = next(c for c in data["comments"] if c["id"] == "20a:3:1")
        self.assertEqual(row["source"], "beit-midrash")
        self.assertTrue(row["he"].startswith("אמדוהו"))
        first = (out / "downloads/rashi/arakhin.zip").read_bytes()
        R.export(out, self.store, {"arakhin": self.cache})
        self.assertEqual((out / "downloads/rashi/arakhin.zip").read_bytes(), first)
        with zipfile.ZipFile(out / "downloads/rashi/rashi-en-all.zip") as z:
            self.assertEqual(z.namelist(), ["rashi/arakhin.json"])

    @offline
    def test_bundle_keeps_the_upload_folders(self):
        R.make("arakhin", 20, self.worksheet(20), store=self.store, cache=self.cache, today="2026-12-07")
        out = R.bundle("arakhin", [10], Path(self.tmp.name) / "l.zip", store=self.store)
        with zipfile.ZipFile(out) as z:
            self.assertEqual(z.namelist(), ["rashi/arakhin/teil-10-20-21.json"])


class LocalOnlyTests(unittest.TestCase):
    def test_guided_learning_loads_nothing_from_other_sites(self):
        for name in learn_pages.FILES:
            code = (learn_pages.ASSETS / name).read_text(encoding="utf-8")
            self.assertNotRegex(code, r"sefaria\.org/api|googleapis", name)
            for call in re.findall(r"fetch\(([^,)]*)", code):
                self.assertNotRegex(call, r"https?:", name)

    def test_the_tool_imports_no_network_library(self):
        code = (HERE / "lehrhaus" / "rashi.py").read_text(encoding="utf-8")
        self.assertNotRegex(code, r"(?m)^\s*(import|from)\s+(urllib|http|requests|socket)", "rashi.py")


if __name__ == "__main__":
    unittest.main()
