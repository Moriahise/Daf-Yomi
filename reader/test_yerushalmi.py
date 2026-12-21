"""Korban HaEdah and Penei Moshe on the Yerushalmi (lehrhaus/yerushalmi.py, lehrhaus/mikdash.py, yerushalmi_pages.py).

Every test works on temporary folders; none depends on translations placed later, so a faulty upload can
never stop the website build (the build itself reports and skips such files)."""
import gzip
import io
import json
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
from contextlib import redirect_stderr
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lehrhaus import mikdash  # noqa: E402
from lehrhaus import penei_moshe  # noqa: E402
from lehrhaus import yerushalmi as y  # noqa: E402
from lehrhaus.rashi import fingerprint  # noqa: E402
import yerushalmi_pages  # noqa: E402

ROOT = HERE.parent
WORK = "korban-haedah"


def approval(store, **extra):
    data = {"by": "Mario", "on": "2026-12-21", "license": "CC0", "works": [WORK, "penei-moshe"], "tractates": "all",
            "mikdash_note_required": True, **extra}
    (store / y.APPROVAL).write_text(json.dumps(data), encoding="utf-8")


def filled(cache, portion, notes=True, intro=True):
    data = y.template(cache, WORK, portion, "2026-12-21")
    data["translator"], data["date"] = "Test", "2026-12-21"
    for e in data["comments"].values():
        e["en"] = ("<b>Lemma</b> – text." if "<b>" in e["he"] else "Text.")
        if notes and e["note_required"]:
            e["note"] = 'The <span lang="he" dir="rtl">מזבח</span> stood in the court.'
    for h in data["halakhot"].values():
        h["note"] = "Introduction." if intro else ""
    return data


class Caches(unittest.TestCase):
    def test_all_22_tractates_are_local_and_complete(self):
        self.assertEqual(len(y.YERUSHALMI), 22)
        for tid in y.YERUSHALMI:
            cache = y.load_cache(tid)
            self.assertIsNotNone(cache, tid)
            self.assertEqual(cache["tractate"], tid)
            self.assertTrue(y.comments(cache, WORK), tid)
            self.assertEqual(set(cache["credits"]), {"he", "en", "penei-moshe", "korban-haedah"})

    def test_shekalim_has_the_same_ids_and_hebrew_as_the_existing_cache(self):
        new, old = y.load_cache("shekalim"), penei_moshe.load_cache("shekalim")
        for work in (WORK, "penei-moshe"):
            a = {cid: fingerprint(he) for cid, he in y.comments(new, work)}
            b = {cid: fingerprint(he) for cid, he, _ in penei_moshe.comments(old, work=penei_moshe.Commentary(work, "", "", ""))}
            self.assertEqual(a, b, work)

    def test_shekalim_is_left_to_the_existing_tools(self):
        self.assertNotIn("shekalim", y.tractates())
        self.assertEqual(len(y.tractates()), 21)


class Mikdash(unittest.TestCase):
    def test_terms(self):
        self.assertTrue(mikdash.strong("ובזמן שבית המקדש קיים", "sukkah"))
        self.assertTrue(mikdash.strong('מזמינין כהן אחר להיות כה"ג תחתיו', "yoma"))
        self.assertFalse(mikdash.strong('סנהדרי קטנה של כ"ג', "sanhedrin"))
        self.assertTrue(mikdash.strong("והיה מקטיר על גבי המזבח", "pesachim"))
        self.assertTrue(mikdash.strong("נכנס במקדש", "shevuot"))
        self.assertFalse(mikdash.strong("המקדש את האשה בכסף", "kiddushin"))
        self.assertFalse(mikdash.strong("במקדש בקדשים חיים", "kiddushin"))
        self.assertFalse(mikdash.strong("דברים אמורים במות האב", "ketubot"))

    def test_core_introduction_is_assigned_once_even_without_korban_haedah(self):
        cache = y.load_cache("makkot")
        self.assertEqual(y.requirements(cache, WORK)[2], set())
        portion = y.find_portion(cache, "penei-moshe", 3, 1)
        data = y.template(cache, "penei-moshe", portion)
        self.assertEqual(set(data["halakhot"]), {"3:2", "3:3"})
        self.assertEqual(y.requirements(y.load_cache("yoma"), "penei-moshe")[2], set())

    def test_core_chapters_and_no_density_for_nedarim(self):
        yoma = mikdash.classify(y.load_cache("yoma"))
        self.assertTrue(all(v["tier"] == "kern" for h, v in yoma.items() if int(h.split(":")[0]) <= 7))
        nedarim = mikdash.classify(y.load_cache("nedarim"))
        self.assertFalse(any(v["tier"] for v in nedarim.values()))


class Portions(unittest.TestCase):
    def test_every_comment_is_in_exactly_one_portion_within_the_caps(self):
        for tid in ("yoma", "makkot"):
            cache = y.load_cache(tid)
            for work in y.WORKS:
                portions = y.plan(cache, work)
                ids = [cid for p in portions for cid in p["ids"]]
                self.assertEqual(ids, [cid for cid, _ in y.comments(cache, work)])
                for p in portions:
                    self.assertLessEqual(len(p["ids"]), y.CAP)
                    self.assertTrue(all(int(c.split(":")[0]) == p["perek"] for c in p["ids"]))

    def test_template_worksheet_and_context(self):
        cache = y.load_cache("yoma")
        portion = y.find_portion(cache, WORK, 1, 1)
        data = y.template(cache, WORK, portion, "2026-12-21")
        self.assertEqual((data["work"], data["masechet"], data["perek"], data["teil"]), (WORK, "yoma", 1, 1))
        self.assertEqual(list(data["comments"]), portion["ids"])
        self.assertIn("1:1", data["halakhot"])
        self.assertTrue(any(e["note_required"] for e in data["comments"].values()))
        sheet = y.worksheet(cache, WORK, portion)
        self.assertTrue(sheet.startswith(f"# vorlage {WORK} yoma perek-01 teil-01 stand {data['template']['stand']}"))
        self.assertIn("BEIT HAMIKDASH", y.context(cache, WORK, portion))


class Reading(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = Path(self.tmp.name)
        self.cache = y.load_cache("yoma")
        self.folder = self.store / WORK / "yoma"
        self.folder.mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def put_json(self, perek, teil, data):
        (self.folder / y.part_name(perek, teil)).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    def test_nothing_is_shown_without_the_standing_approval(self):
        portion = y.find_portion(self.cache, WORK, 1, 1)
        self.put_json(1, 1, filled(self.cache, portion))
        self.assertEqual(y.collect("yoma", self.cache, WORK, self.store)["shown"], {})
        approval(self.store, revoked=["yoma"])
        self.assertEqual(y.collect("yoma", self.cache, WORK, self.store)["shown"], {})
        approval(self.store)
        self.assertEqual(len(y.collect("yoma", self.cache, WORK, self.store)["shown"]), len(portion["ids"]))

    def test_json_part_checks_each_comment(self):
        approval(self.store)
        portion = y.find_portion(self.cache, WORK, 1, 2)
        data = filled(self.cache, portion)
        ids = list(data["comments"])
        data["comments"][ids[0]]["en"] = "<u>x</u>"
        data["comments"][ids[1]]["h"] = "00000000"
        flagged = next(c for c, e in data["comments"].items() if e["note_required"] and c not in ids[:2])
        data["comments"][flagged]["note"] = ""
        self.put_json(1, 2, data)
        (self.folder / "wrong.json").write_text("{}", encoding="utf-8")
        result = y.collect("yoma", self.cache, WORK, self.store)
        self.assertEqual(len(result["shown"]), len(ids) - 3)
        self.assertEqual(result["held"], [flagged])
        text = "\n".join(result["problems"])
        self.assertIn("tag not allowed", text)
        self.assertIn("Hebrew changed", text)
        self.assertIn("wrong.json", text)

    def test_header_must_match_folder_and_name(self):
        approval(self.store)
        data = filled(self.cache, y.find_portion(self.cache, WORK, 1, 1))
        data["masechet"] = "sukkah"
        self.put_json(1, 1, data)
        result = y.collect("yoma", self.cache, WORK, self.store)
        self.assertEqual(result["shown"], {})
        self.assertIn("do not match", result["problems"][0])

    def test_tsv_worksheet_dropped_in_directly(self):
        approval(self.store)
        portion = y.find_portion(self.cache, WORK, 2, 1)
        lines = ["# translator: Test"]
        for line in y.worksheet(self.cache, WORK, portion).splitlines():
            key, _, _ = line.partition("\t")
            if line.startswith("#"):
                lines.append(line)
            elif key.startswith("@@"):
                lines.append(f"{key}\tIntroduction.")
            elif key.startswith("@"):
                lines.append(f"{key}\tNote.")
            else:
                he = dict(y.comments(self.cache, WORK))[key]
                lines.append(f"{key}\t" + ("<b>Lemma</b> – text." if "<b>" in he else "Text."))
        (self.folder / y.part_name(2, 1, "tsv")).write_text("\n".join(lines) + "\n", encoding="utf-8")
        result = y.collect("yoma", self.cache, WORK, self.store)
        self.assertEqual(result["problems"], [])
        self.assertEqual(len(result["shown"]), len(portion["ids"]))
        self.assertTrue(result["intros"])
        self.assertEqual({e["translator"] for e in result["shown"].values()}, {"Test"})

    def test_tsv_with_an_old_stand_is_skipped(self):
        approval(self.store)
        portion = y.find_portion(self.cache, WORK, 2, 1)
        first, rest = y.worksheet(self.cache, WORK, portion).split("\n", 1)
        first = first[:-8] + "deadbeef"
        (self.folder / y.part_name(2, 1, "tsv")).write_text(first + "\n" + rest.replace("\t\n", "\tText.\n"), encoding="utf-8")
        result = y.collect("yoma", self.cache, WORK, self.store)
        self.assertEqual(result["shown"], {})
        self.assertIn("changed since the template", result["problems"][0])

    def test_corrections_and_revocations(self):
        approval(self.store)
        portion = y.find_portion(self.cache, WORK, 1, 1)
        self.put_json(1, 1, filled(self.cache, portion))
        first, second = portion["ids"][:2]
        he = dict(y.comments(self.cache, WORK))
        fixes = {"comments": {first: {"status": "revoked"},
                              second: {"en": "<b>Lemma</b> – corrected." if "<b>" in he[second] else "Corrected.",
                                       "h": fingerprint(he[second]), "note": "Note."}}}
        (self.store / WORK / "yoma.en.json").write_text(json.dumps(fixes), encoding="utf-8")
        shown = y.collect("yoma", self.cache, WORK, self.store)["shown"]
        self.assertNotIn(first, shown)
        self.assertIn("orrected", shown[second]["en"])

    def test_bad_rows_and_wrong_portions_do_not_hide_good_neighbors(self):
        approval(self.store)
        part = y.find_portion(self.cache, WORK, 1, 1)
        data = filled(self.cache, part)
        first, second = part["ids"][:2]
        data["comments"][first] = None
        data["comments"][second]["en"] = ["invalid"]
        other = filled(self.cache, y.find_portion(self.cache, WORK, 1, 2))
        cid = next(iter(other["comments"]))
        data["comments"][cid] = other["comments"][cid]
        self.put_json(1, 1, data)
        self.put_json(1, 2, [])
        result = y.collect("yoma", self.cache, WORK, self.store)
        self.assertEqual(set(result["shown"]), set(part["ids"][2:]))
        self.assertEqual(len(result["problems"]), 4)
        self.assertIn("not in this portion", str(result["problems"]))

    def test_tsv_cannot_use_an_id_outside_its_fingerprinted_part(self):
        approval(self.store)
        part = y.find_portion(self.cache, WORK, 1, 1)
        other = y.find_portion(self.cache, WORK, 1, 2)["ids"][0]
        sheet = y.worksheet(self.cache, WORK, part)
        (self.folder / y.part_name(1, 1, "tsv")).write_text(sheet + other + "\t<b>Test</b>\n")
        result = y.collect("yoma", self.cache, WORK, self.store)
        self.assertNotIn(other, result["shown"])
        self.assertIn("not in this portion", str(result["problems"]))

    def test_required_note_cannot_be_empty_or_bypassed_by_correction(self):
        approval(self.store)
        part = y.find_portion(self.cache, WORK, 1, 1)
        data = filled(self.cache, part)
        cid, entry = next((c, e) for c, e in data["comments"].items() if e["note_required"])
        entry["note"] = " <b> </b> "
        self.put_json(1, 1, data)
        fix = {"comments": {cid: {**entry, "note": "<script>invalid</script>"}}}
        (self.store / WORK / "yoma.en.json").write_text(json.dumps(fix))
        result = y.collect("yoma", self.cache, WORK, self.store)
        self.assertIn(cid, result["held"])
        self.assertNotIn(cid, result["shown"])
        self.assertIn("correction not applied", str(result["problems"]))

    def test_make_writes_a_complete_part_and_never_overwrites(self):
        approval(self.store)
        portion = y.find_portion(self.cache, WORK, 1, 1)
        he = dict(y.comments(self.cache, WORK))
        sheet = self.store / "sheet.tsv"
        lines = []
        for line in y.worksheet(self.cache, WORK, portion).splitlines():
            key = line.partition("\t")[0]
            if line.startswith("#"):
                lines.append(line)
            elif key.startswith("@"):
                lines.append(f"{key}\tNote.")
            else:
                lines.append(f"{key}\t" + ("<b>Lemma</b> – text." if "<b>" in he[key] else "Text."))
        sheet.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            y.make("yoma", WORK, 1, 1, sheet, self.store, self.cache)
        sheet.write_text("\n".join(lines) + "\n", encoding="utf-8")
        target = y.make("yoma", WORK, 1, 1, sheet, self.store, self.cache, today="2026-12-21")
        self.assertEqual(json.loads(target.read_text())["perek"], 1)
        with self.assertRaises(FileExistsError):
            y.make("yoma", WORK, 1, 1, sheet, self.store, self.cache)

    def test_downloads_are_one_zip_per_tractate(self):
        approval(self.store)
        self.put_json(1, 1, filled(self.cache, y.find_portion(self.cache, WORK, 1, 1)))
        out = self.store / "_site"
        self.assertEqual(y.export(out, self.store, {"yoma": self.cache}), 1)
        files = sorted(p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file())
        self.assertEqual(files, [f"downloads/{WORK}/yoma.zip"])
        with zipfile.ZipFile(io.BytesIO((out / files[0]).read_bytes())) as z:
            data = json.loads(z.read(f"{WORK}/yoma.json"))
        self.assertEqual(data["english"]["beit-midrash"]["license"], "CC0")
        self.assertTrue(any(row.get("note") for row in data["comments"]))
        y.remove(out)
        self.assertFalse((out / files[0]).exists())


class Pages(unittest.TestCase):
    def test_pages_data_and_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            store, out = Path(tmp) / "store", Path(tmp) / "site"
            (store / WORK / "yoma").mkdir(parents=True)
            approval(store)
            cache = y.load_cache("yoma")
            data = filled(cache, y.find_portion(cache, WORK, 1, 1))
            (store / WORK / "yoma" / y.part_name(1, 1)).write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            for name in ("index.html", "about/index.html", "sources/index.html", "tractates/index.html"):
                (out / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / "site" / name, out / name)
            shutil.copytree(ROOT / "site" / "assets", out / "assets")
            caches = {tid: y.load_cache(tid) for tid in ("yoma", "makkot")}
            original = dict(y.YERUSHALMI)
            try:
                for tid in list(y.YERUSHALMI):
                    if tid not in caches:
                        del y.YERUSHALMI[tid]
                pages = yerushalmi_pages.add_yerushalmi(out, store, caches)
            finally:
                y.YERUSHALMI.clear()
                y.YERUSHALMI.update(original)
            self.assertEqual(pages, 3 + 2 + 8 + 3)
            from urllib.parse import unquote, urlparse
            from portraits import Document
            for page in (out / "yerushalmi").rglob("*.html"):
                doc = Document(page.read_text())
                ids = [n.attrs["id"] for n in doc.nodes if "id" in n.attrs]
                self.assertEqual(len(ids), len(set(ids)), page)
                for node in doc.nodes:
                    for attr in ("href", "src"):
                        url = urlparse(node.attrs.get(attr, ""))
                        if url.path and not url.scheme and not url.netloc:
                            target = (page.parent / unquote(url.path)).resolve()
                            self.assertTrue(target.is_file() or (target / "index.html").is_file(), f"{page}: {url.path}")
            chapter = (out / "yerushalmi" / "yoma" / "1" / "index.html").read_text()
            self.assertIn('data-src="data.json.gz"', chapter)
            self.assertIn("assets/yerushalmi.js", chapter)
            record = json.loads(gzip.decompress((out / "yerushalmi" / "yoma" / "1" / "data.json.gz").read_bytes()))
            comments = [c for row in record["sections"] for c in row[3].get(WORK, [])]
            self.assertEqual(sum(1 for c in comments if c[1]), len(data["comments"]))
            self.assertTrue(any(c[2] for c in comments))
            self.assertTrue(any(h[3] for h in record["halakhot"]))
            self.assertIn("Temple", (out / "yerushalmi" / "mikdash" / "index.html").read_text())
            yerushalmi_pages.remove(out)
            self.assertFalse((out / "yerushalmi").exists() or (out / "assets" / "yerushalmi.js").exists())

    def test_sanitizer(self):
        self.assertEqual(yerushalmi_pages.safe("<strong>a</strong> </i>b"), "<strong>a</strong> b")
        self.assertEqual(yerushalmi_pages.safe('<script>x</script><b onclick="1">k</b>'), "x<b>k</b>")
        self.assertEqual(yerushalmi_pages.safe('a<span lang="he" dir="rtl">מ</span>'), 'a<span lang="he" dir="rtl">מ</span>')


class BuildIsolation(unittest.TestCase):
    def test_navigation_and_downloads_are_rolled_back_on_failure(self):
        import build
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "assets").mkdir()
            script = out / "assets/site.js"
            script.write_bytes(b"// original")
            target = out / "downloads" / WORK
            target.mkdir(parents=True)
            (target / "shekalim.zip").write_bytes(b"unchanged")

            def generate(output):
                (output / "yerushalmi").mkdir()
                (output / "yerushalmi/index.html").write_text('<a href="missing/">test</a>')
                (target / "yoma.zip").write_bytes(b"test")
                return 1

            for limit, reason in [(900_000_000, "Missing reader asset"), (5_000_001, "within 5 MB")]:
                with self.subTest(limit=limit), patch.object(build, "READER_BYTE_LIMIT", limit), \
                     patch.object(y, "export", return_value=1), \
                     patch.object(yerushalmi_pages, "add_yerushalmi", generate), redirect_stderr(io.StringIO()) as log:
                    self.assertEqual(build.build_yerushalmi(out), (0, 0))
                    self.assertIn(reason, log.getvalue())
                    self.assertFalse((out / "yerushalmi").exists())
                    self.assertFalse((target / "yoma.zip").exists())
                    self.assertEqual((target / "shekalim.zip").read_bytes(), b"unchanged")
                    self.assertEqual(script.read_bytes(), b"// original")

    def test_base_validation_is_never_suppressed(self):
        import build
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "assets").mkdir()
            (out / "assets/site.js").write_bytes(b"// original")
            (out / "index.html").write_text('<a href="missing/">test</a>')
            with patch.object(y, "export", side_effect=ValueError("test")), redirect_stderr(io.StringIO()):
                with self.assertRaisesRegex(ValueError, "Missing reader asset"):
                    build.build_yerushalmi(out)


class Offline(unittest.TestCase):
    def test_no_network_in_the_build_modules(self):
        for path in (HERE / "lehrhaus" / "yerushalmi.py", HERE / "lehrhaus" / "mikdash.py", HERE / "yerushalmi_pages.py",
                     HERE / "yerushalmi_assets" / "yerushalmi.js"):
            text = path.read_text(encoding="utf-8")
            for word in ("urllib", "requests", "http.client", "socket", "sefaria.org"):
                self.assertNotIn(word, text, f"{path.name}: {word}")


if __name__ == "__main__":
    unittest.main()
