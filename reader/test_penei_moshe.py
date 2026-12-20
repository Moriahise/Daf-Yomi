"""Penei Moshe on Yerushalmi Shekalim in English (reader/lehrhaus/translations/penei-moshe): parts, display, downloads, no network."""
import json
import socket
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lehrhaus import penei_moshe as P  # noqa: E402
import learn_pages  # noqa: E402

HERE = Path(__file__).resolve().parent
PUBLISHED = HERE.parent / "site" / "shiur"


def offline(test):
    def wrapped(self):
        def refuse(*args, **kwargs):
            raise AssertionError("network access attempted")
        with mock.patch.object(socket, "create_connection", refuse), mock.patch.object(socket.socket, "connect", refuse):
            return test(self)
    wrapped.__name__ = test.__name__
    return wrapped


class StoredPartsTests(unittest.TestCase):
    @offline
    def test_every_uploaded_part_matches_the_text_cache(self):
        self.assertEqual(P.check(), [])

    def test_approval_is_recorded(self):
        standing = P.approval()
        self.assertEqual((standing["by"], standing["license"]), ("Mario", "CC0"))

    def test_ids_follow_the_sefaria_sections(self):
        cache = P.load_cache("shekalim")
        rows = P.comments(cache, 1)
        self.assertEqual(rows[0][0], "1:1:1:1")
        self.assertIn("משמיעין על השקלים", rows[0][1])
        self.assertEqual(P.chapters(cache), list(range(1, 9)))


class WorkTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = Path(self.tmp.name)
        (self.store / "approval.json").write_text(json.dumps({"by": "Mario", "license": "CC0"}))
        self.cache = P.load_cache("shekalim")
        P._SHOWN.clear()

    def tearDown(self):
        self.tmp.cleanup()
        P._SHOWN.clear()

    def worksheet(self, chapter, english=lambda cid, he: "<b>Lemma</b> – " + "word " * max(1, len(he.split()))):
        lines = [f"{cid}\t{english(cid, he)}" for cid, he, _ in P.comments(self.cache, chapter)]
        path = self.store / "w.tsv"
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path

    @offline
    def test_make_writes_a_complete_part_and_never_overwrites(self):
        target = P.make("shekalim", 8, self.worksheet(8), store=self.store, cache=self.cache, today="2026-12-20")
        self.assertEqual(target.name, "perek-08.json")
        part = json.loads(target.read_text())
        self.assertEqual((part["work"], part["masechet"], part["perek"]), ("penei-moshe", "shekalim", 8))
        self.assertEqual(len(part["comments"]), len(P.comments(self.cache, 8)))
        with self.assertRaises(FileExistsError):
            P.make("shekalim", 8, self.worksheet(8), store=self.store, cache=self.cache)
        self.assertEqual(P.check(self.store), [])

    def test_make_rejects_gaps_and_hebrew(self):
        path = self.worksheet(8)
        first = P.comments(self.cache, 8)[0][0]
        path.write_text("\n".join(path.read_text().splitlines()[1:]) + "\n")
        with self.assertRaisesRegex(ValueError, f"missing {first}"):
            P.make("shekalim", 8, path, store=self.store, cache=self.cache)
        self.worksheet(8, lambda cid, he: "<b>x</b> – עברית" if cid == first else "<b>x</b> – y")
        with self.assertRaisesRegex(ValueError, "Hebrew outside"):
            P.make("shekalim", 8, self.store / "w.tsv", store=self.store, cache=self.cache)

    def test_changed_hebrew_and_revocation_hide_a_translation(self):
        P.make("shekalim", 8, self.worksheet(8), store=self.store, cache=self.cache, today="2026-12-20")
        ids = [cid for cid, _, _ in P.comments(self.cache, 8)]
        (self.store / "shekalim.en.json").write_text(json.dumps({"comments": {ids[1]: {"status": "revoked"}}}))
        changed = json.loads(json.dumps(self.cache))
        section, n = ids[0].rsplit(":", 1)
        changed["sections"][section]["comments"]["penei-moshe"][int(n) - 1] = "נוסח אחר"
        shown = P.visible("shekalim", changed, self.store)
        self.assertNotIn(ids[0], shown)
        self.assertNotIn(ids[1], shown)
        self.assertIn(ids[2], shown)
        (self.store / "approval.json").unlink()
        self.assertEqual(P.visible("shekalim", self.cache, self.store), {})

    def test_special_record_carries_the_english_beside_the_hebrew(self):
        sheets = sorted(PUBLISHED.glob("cycle-*-shekalim-22/sources/index.html"))
        if not sheets:
            self.skipTest("no published Shekalim 22 source sheet")
        empty = self.store / "empty"
        empty.mkdir()
        with mock.patch.object(P, "STORE", empty):
            before = learn_pages.special_record(self.cache, sheets[-1])
        self.assertFalse(any("penei-moshe" in row.get("commentsEn", {}) for rows in before["passages"].values() for row in rows))
        self.assertNotIn("penei-moshe_bm", before["credits"])
        P.make("shekalim", 8, self.worksheet(8), store=self.store, cache=self.cache, today="2026-12-20")
        P._SHOWN.clear()
        with mock.patch.object(P, "STORE", self.store):
            record = learn_pages.special_record(self.cache, sheets[-1])
        rows = [row for rows in record["passages"].values() for row in rows if row["comments"].get("penei-moshe")]
        self.assertTrue(rows)
        for row in rows:
            self.assertEqual(len(row["commentsEn"]["penei-moshe"]), len(row["comments"]["penei-moshe"]))
        self.assertEqual(record["credits"]["penei-moshe_bm"]["source"], "../../downloads/penei-moshe/shekalim.zip")

    @offline
    def test_downloads_and_bundle(self):
        P.make("shekalim", 8, self.worksheet(8), store=self.store, cache=self.cache, today="2026-12-20")
        out = self.store / "site"
        self.assertEqual(P.export(out, self.store, {"shekalim": self.cache}), 1)
        data = json.loads((out / "downloads/penei-moshe/shekalim.json").read_text())
        self.assertEqual(len(data["comments"]), len(P.comments(self.cache)))
        first = (out / "downloads/penei-moshe/shekalim.zip").read_bytes()
        P.export(out, self.store, {"shekalim": self.cache})
        self.assertEqual((out / "downloads/penei-moshe/shekalim.zip").read_bytes(), first)
        with zipfile.ZipFile(P.bundle("shekalim", [8], self.store / "l.zip", store=self.store)) as z:
            self.assertEqual(z.namelist(), ["penei-moshe/shekalim/perek-08.json"])

    def test_the_tool_imports_no_network_library(self):
        code = (HERE / "lehrhaus" / "penei_moshe.py").read_text(encoding="utf-8")
        self.assertNotRegex(code, r"(?m)^\s*(import|from)\s+(urllib|http|requests|socket)")


if __name__ == "__main__":
    unittest.main()
