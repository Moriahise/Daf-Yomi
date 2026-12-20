"""End-to-end coverage and preservation of the special tractates in guided learning."""
import copy
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import learn_pages
from lehrhaus import bartenura as B, penei_moshe as P, korban_haedah as K

SHEETS = Path(__file__).resolve().parents[1] / "site" / "shiur"
CASES = ((P, "shekalim", 2, 22, 892), (K, "shekalim", 2, 22, 1379), (B, "kinnim", 23, 25, 69), (B, "middot", 34, 37, 185))


class TranslationTests(unittest.TestCase):
    def test_all_published_dafim_preserve_every_other_field(self):
        for module, tid, first, last, total in CASES:
            cache = P.load_cache(tid)
            original = copy.deepcopy(cache)
            shown = module.visible(tid, cache)
            self.assertEqual(len(shown), total)
            seen = set()
            for daf in range(first, last + 1):
                paths = list(SHEETS.glob(f"cycle-*-{tid}-{daf}/sources/index.html"))
                self.assertTrue(paths)
                for path in paths:
                    with patch.object(module, "apply", return_value=0):
                        before = learn_pages.special_record(cache, path)
                    after = learn_pages.special_record(cache, path)
                    credit = after["credits"].pop(module.WORK + "_bm")
                    self.assertEqual(credit["source"], f"../../downloads/{module.WORK}/{tid}.zip")
                    if tid == "kinnim" and daf == 23:
                        intro = after.pop("bartenuraIntro")
                        self.assertEqual(list(intro), ["1:1", "1:2", "1:3", "1:4"])
                        for ref, notes in intro.items():
                            for i, note in enumerate(notes, 1):
                                cid = f"{ref}:{i}"
                                self.assertEqual(note["he"], cache["sections"][ref]["comments"]["bartenura"][i-1])
                                self.assertEqual(note["en"], shown[cid])
                                seen.add(cid)
                    for rows in after["passages"].values():
                        for row in rows:
                            notes = row["comments"].get(module.WORK, [])
                            if not notes:
                                continue
                            ids = [f"{row['ref']}:{i}" for i in range(1, len(notes) + 1)]
                            self.assertEqual(row["commentsEn"].pop(module.WORK), [shown[c] for c in ids])
                            if not row["commentsEn"]:
                                del row["commentsEn"]
                            seen.update(ids)
                    self.assertEqual(before, after)
            self.assertEqual(seen, set(shown))
            self.assertEqual(original, cache)

    def test_bartenura_chapters_and_downloads(self):
        self.assertEqual(B.check(), [])
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            self.assertEqual(B.export(out), 2)
            for tid in B.TRACTATES:
                cache = P.load_cache(tid)
                path = out / "downloads" / B.WORK / tid
                raw = path.with_suffix(".json").read_bytes()
                with zipfile.ZipFile(path.with_suffix(".zip")) as z:
                    self.assertEqual(z.read(f"bartenura/{tid}.json"), raw)
                data = json.loads(raw)
                self.assertEqual([x["id"] for x in data["comments"]], list(dict(B.comments(cache))))
                self.assertEqual({x["id"]: x["en"] for x in data["comments"]}, B.visible(tid, cache))
                self.assertNotIn("approved_by", data["english"]["beit-midrash"])

    def test_bartenura_requires_permission_and_matching_source(self):
        tid = "kinnim"
        cache = P.load_cache(tid)
        with tempfile.TemporaryDirectory() as tmp:
            store = Path(tmp)
            worksheet = store / "w.tsv"
            rows = dict(B.comments(cache, 1))
            cid = next(iter(rows))
            worksheet.write_text("".join(f"{key}\t<b>Test</b>\n" for key in rows))
            B.make(tid, 1, worksheet, store)
            with self.assertRaises(FileExistsError):
                B.make(tid, 1, worksheet, store)
            self.assertFalse(B.visible(tid, cache, store))
            (store / "approval.json").write_text(json.dumps({"work": B.WORK, "chapters": {tid: [1]}}))
            self.assertEqual(B.visible(tid, cache, store)[cid], "<b>Test</b>")
            for change in ({"status": "revoked"}, {"en": "<script>unsafe</script>"}):
                (store / "kinnim.en.json").write_text(json.dumps({"comments": {cid: change}}))
                self.assertNotIn(cid, B.visible(tid, cache, store))
            (store / "kinnim.en.json").write_text(json.dumps({"comments": {cid: {"en": "<b>Correction</b>"}}}))
            self.assertEqual(B.visible(tid, cache, store)[cid], "<b>Correction</b>")
            cache["sections"]["1:1"]["comments"][B.WORK][0] += " שינוי"
            self.assertNotIn(cid, B.visible(tid, cache, store))
