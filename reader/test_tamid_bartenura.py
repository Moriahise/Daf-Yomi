"""Bartenura on Mishnah Tamid in the Daf Yomi Lehrhaus (lehrhaus/tamid_bartenura.py)."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lehrhaus import tamid_bartenura as tb  # noqa: E402
from lehrhaus.rashi import fingerprint  # noqa: E402
import learn_pages  # noqa: E402


class TamidBartenura(unittest.TestCase):
    def setUp(self):
        self.data = tb.load()
        self.caches = learn_pages.load_caches()

    def test_local_text_and_licences(self):
        self.assertEqual(len(self.data["comments"]), 210)
        self.assertEqual(self.data["credits"]["bartenura"]["license"], "Public Domain")
        self.assertEqual(self.data["credits"]["bartenura_en"]["license"], "CC-BY")
        self.assertEqual(tb.check(), [])

    def test_every_comment_is_shown_once_on_the_tamid_dafim(self):
        seen = 0
        for daf in range(27, 34):
            record = learn_pages.daf_record(self.caches["tamid"], daf)
            for amud, rows in record.get("bartenura", {}).items():
                self.assertEqual(len(rows), len(record["en"][amud]))
                for n, comments in enumerate(rows):
                    self.assertEqual(len(comments), len(record["bartenura_en"][amud][n]))
                    self.assertTrue(all(record["bartenura_en"][amud][n]))
                    if comments:
                        self.assertTrue(record["bartenura_ref"][amud][n].startswith("Bartenura on Mishnah Tamid "))
                    seen += len(comments)
            self.assertIn("bartenura_en", record["credits"])
        self.assertEqual(seen, 210)

    def test_other_tractates_are_unchanged(self):
        for tid, daf in (("bekhorot", 30), ("niddah", 2), ("berakhot", 2)):
            record = learn_pages.daf_record(self.caches[tid], daf)
            self.assertFalse(any(k.startswith("bartenura") for k in record))
            self.assertNotIn("bartenura_en", record["credits"])

    def test_sefaria_first_and_beit_midrash_only_for_the_gap(self):
        en = tb.english(self.data)
        self.assertEqual(sum(1 for _, by in en.values() if by == "b"), 1)
        self.assertEqual(en["7:3:11"][1], "b")
        self.assertTrue(en["1:1:1"][0].startswith('<b><span lang="he" dir="rtl">'))

    def test_approval_corrections_and_revocation(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = Path(tmp)
            shutil.copy(tb.STORE / "beit-midrash.json", store / "beit-midrash.json")
            own = json.loads((store / "beit-midrash.json").read_text())
            own["approval"] = {}
            (store / "beit-midrash.json").write_text(json.dumps(own, ensure_ascii=False))
            self.assertNotIn("7:3:11", tb.english(self.data, store))           # no approval, nothing own
            he = self.data["comments"]["1:1:2"]["he"]
            fixes = {"comments": {"1:1:1": {"status": "revoked"},
                                  "1:1:2": {"en": "<b>Corrected</b> – text.", "h": fingerprint(he)}}}
            (store / "korrekturen.json").write_text(json.dumps(fixes))
            en = tb.english(self.data, store)
            self.assertNotIn("1:1:1", en)
            self.assertEqual(en["1:1:2"], ("<b>Corrected</b> – text.", "b"))

    def test_download(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(tb.export(Path(tmp)), 1)
            data = json.loads((Path(tmp) / "downloads" / "bartenura" / "tamid.json").read_text())
            self.assertEqual(len(data["comments"]), 210)
            self.assertEqual({r["source"] for r in data["comments"]}, {"sefaria-alpert", "beit-midrash"})
            self.assertTrue((Path(tmp) / "downloads" / "bartenura" / "tamid.zip").exists())

    def test_no_network_in_the_build_module(self):
        text = (HERE / "lehrhaus" / "tamid_bartenura.py").read_text()
        for word in ("urllib", "requests", "socket", "http.client"):
            self.assertNotIn(word, text)


if __name__ == "__main__":
    unittest.main()
