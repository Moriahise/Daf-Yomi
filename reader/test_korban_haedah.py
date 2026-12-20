"""Korban HaEdah shares the chapter implementation, with independent data and credits."""
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from lehrhaus import korban_haedah as K, penei_moshe as P


class KorbanHaEdahTests(unittest.TestCase):
    def setUp(self):
        self.cache = P.load_cache("shekalim")

    def test_chapters_and_public_downloads(self):
        self.assertEqual(K.check(), [])
        self.assertEqual(K.status(), [("shekalim", 8, 8, 1379, 1379)])
        self.assertEqual([len(K.comments(self.cache, n)) for n in range(1, 9)],
                         [196, 186, 155, 226, 187, 208, 148, 73])
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            self.assertEqual(K.export(out), 1)
            target = out / "downloads" / K.WORK / "shekalim"
            raw = target.with_suffix(".json").read_bytes()
            data = json.loads(raw)
            self.assertTrue(data["work"].startswith("Korban HaEdah on "))
            self.assertEqual(data["english"]["beit-midrash"], {"title": K.COMMENTARY.credit})
            self.assertEqual([(x["id"], x["he"]) for x in data["comments"]],
                             [(cid, P.clean(he)) for cid, he, _ in K.comments(self.cache)])
            self.assertEqual({x["id"]: x["en"] for x in data["comments"]},
                             K.visible("shekalim", self.cache))
            with zipfile.ZipFile(target.with_suffix(".zip")) as z:
                self.assertEqual(z.read("korban-haedah/shekalim.json"), raw)
            with zipfile.ZipFile(K.bundle("shekalim", [8], out / "parts.zip", complete=True)) as z:
                self.assertEqual(z.read("shekalim.korban-haedah.en.json"), raw)
                self.assertIn("korban-haedah/shekalim/perek-08.json", z.namelist())

    def test_separate_permissions_corrections_and_hebrew(self):
        tid = "shekalim"
        with tempfile.TemporaryDirectory() as tmp:
            store = Path(tmp)
            chapter = K.STORE / tid / "perek-01.json"
            (store / tid).mkdir()
            (store / tid / chapter.name).write_bytes(chapter.read_bytes())
            policy = store / "approval.json"
            for rule in ({}, {"work": K.WORK}, {"work": K.WORK, "chapters": {tid: [2]}},
                         P.approval()):
                policy.write_text(json.dumps(rule))
                self.assertFalse(K.visible(tid, self.cache, store))
            policy.write_text(json.dumps({"work": K.WORK, "chapters": {tid: [1]}}))
            ids = list(K.visible(tid, self.cache, store))
            self.assertEqual(len(ids), 196)
            (store / "shekalim.en.json").write_text(json.dumps({"comments": {
                ids[0]: {"status": "revoked"}, ids[1]: {"en": "<b>Correction</b>"},
                ids[2]: {"en": "<script>unsafe</script>"}}}))
            ref, index = ids[3].rsplit(":", 1)
            self.cache["sections"][ref]["comments"][K.WORK][int(index) - 1] += " שינוי"
            updated = K.visible(tid, self.cache, store)
            self.assertEqual(updated[ids[1]], "<b>Correction</b>")
            self.assertEqual(set(ids) - set(updated), {ids[0], ids[2], ids[3]})
            self.assertEqual(len(P.visible(tid, self.cache)), 892)

    def test_does_not_replace_preexisting_translation(self):
        cid, he, _ = K.comments(self.cache)[0]
        row = {"ref": cid.rsplit(":", 1)[0], "comments": {K.WORK: [he]},
               "commentsEn": {K.WORK: ["Existing English"]}}
        record = {"passages": {"a": [row]}, "credits": {}}
        self.assertEqual(K.apply(record, self.cache), 0)
        self.assertEqual(row["commentsEn"][K.WORK], ["Existing English"])
        self.assertEqual(record["credits"], {})
