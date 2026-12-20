"""Kollel Iyun Hadaf aids: parsing works offline and pages gain the panel only from the cache."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import kollel

from build import ROOT
from kollel import parse_chidon, parse_insights
from kollel_pages import add_kollel, gematria, title_case

INSIGHTS = """<html><body><div class="headerdedication">Dedicated</div><div id="content">
<div id="1" class="subject"><span class="nm">1)</span> THE REIGN OF SHMUEL</div>
<div class="reg"><span>QUESTION:</span> Text <b>RASHI</b> <a href="../../sanhedrin/insites/sn-dt-014.htm#2">link</a><script>x</script></div>
<div class="bbbline">15b----15b</div>
<div id="2" class="subject"><span class="nm">2)</span> THE "TZIBUR" DOES NOT DIE</div>
<div id="2a" class="reg1" style="color:red"><span class="nm">(a)</span> One</div>
</div></body></html>"""
CHIDON = """<div id="content"><div class="perekline"><p>פרק</p></div>
<div id="d14" class="qaline"><p><span class="nm">א.</span> שאלה? <span class="dafref">(יד.)</span></p></div>
<div id="d15" class="qaline"><p><span class="nm">ב.</span> שאלה ב? <span class="dafref">(טו.)</span></p></div>
<div class="qaline"><p><span class="nm">ג.</span> שאלה ג? <span class="dafref">(טו:)</span></p></div></div>"""


class KollelTests(unittest.TestCase):
    def test_insights_are_sanitised_and_split_by_amud(self):
        data = parse_insights(INSIGHTS, "https://dafyomi.co.il/temurah/insites/tm-dt-015.htm")
        first, second = data["items"]
        self.assertEqual((first["n"], first["amud"], second["amud"]), ("1", "a", "b"))
        html = first["blocks"][0]["html"]
        self.assertNotIn("script", html)
        self.assertIn('href="https://dafyomi.co.il/sanhedrin/insites/sn-dt-014.htm#2"', html)
        self.assertIn('<span class="nm">QUESTION:</span>', html)
        self.assertNotIn("style", second["blocks"][0]["html"])
        self.assertEqual(second["blocks"][0]["level"], "reg1")

    def test_chidon_questions_follow_their_daf_anchor(self):
        data = parse_chidon(CHIDON, "https://dafyomi.co.il/x/chidon/x-cd-alla.htm")
        self.assertEqual([q["n"] for q in data["dafim"]["15"]], ["ב", "ג"])
        self.assertEqual(data["dafim"]["15"][1]["ref"], "טו:")

    def test_hebrew_chart_decoding_preserves_niqqud_and_legacy_pages(self):
        url = "https://dafyomi.co.il/kinim/hebcharts/ml-tl-023.htm"
        html = '<div id="content"><p class="textline">קינים דף כג.</p><table><tr><td>תָּמִיד</td></tr></table></div>'
        for charset, codec in (("windows-1255", "cp1255"), ("ISO-8859-8", "cp1255"), ("UTF-8", "utf-8-sig")):
            body = (f'<meta charset="{charset}">' + html).encode(codec)
            with self.subTest(charset=charset), patch.object(kollel, "urlopen") as request:
                request.return_value.__enter__.return_value.read.return_value = body
                parsed = kollel.parse_charts(kollel.get(url, 0), url)
                self.assertIn("קינים דף כג.", parsed["html"])
                self.assertIn("<td>תָּמִיד</td>", parsed["html"])

    def test_damaged_chart_refresh_preserves_previous_chart_and_source(self):
        url = "https://dafyomi.co.il/kinim/hebcharts/ml-tl-023.htm"
        source = {"url": url, "sha256": "previous"}
        chart = {"html": "<p>קינים דף כג.</p>", "dedication": ""}
        old = {"dafim": {"23": {"charts": chart, "sources": {"charts": source}}}}
        damaged = '<div id="content"><p>\ufffd\ufffd</p></div>'
        with patch.object(kollel, "load", return_value=old), patch.object(kollel, "save"), \
                patch.object(kollel, "discover", return_value={"charts": url}), \
                patch.object(kollel, "get", return_value=damaged):
            result = kollel.fetch("kinnim", [23], refresh=True, log=lambda _: None)["dafim"]["23"]
        self.assertIn("Invalid character encoding", result["errors"][0])
        self.assertEqual(result["charts"], chart)
        self.assertEqual(result["sources"]["charts"], source)

    def test_cached_chart_bodies_contain_no_replacement_characters(self):
        for path in kollel.DATA.glob("*.json"):
            for daf, record in json.loads(path.read_text(encoding="utf-8"))["dafim"].items():
                if "charts" in record:
                    if "\ufffd" in record["charts"]["html"]:
                        self.fail(f"Damaged Hebrew chart in {path.stem} {daf}")

    def test_labels(self):
        self.assertEqual(gematria(15), "טו")
        self.assertEqual(gematria(116), "קטז")
        self.assertEqual(title_case('THE SECOND SIN OF THE "SLAV"'), 'The Second Sin of the "Slav"')

    def test_only_cached_dafim_gain_a_panel(self):
        slug = "cycle-14-arakhin-15"
        record = {"sources": {"insights": {"url": "https://dafyomi.co.il/erchin/insites/er-dt-015.htm"}},
                  "insights": {"dedication": "", "items": [{"n": "1", "title": "A", "amud": "a", "blocks": [{"level": "reg", "html": "x"}]}]}}
        caches = {"arakhin": {"tractate": "arakhin", "templates": {}, "dafim": {"15": record}}}
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            (out / "assets").mkdir()
            for name in (slug, "cycle-14-arakhin-16"):
                (out / "shiur" / name).mkdir(parents=True)
                (out / "shiur" / name / "index.html").write_bytes((ROOT / "site/shiur" / name / "index.html").read_bytes())
            editions = [{"id": slug}, {"id": "cycle-14-arakhin-16"}]
            self.assertEqual(add_kollel(out, editions, caches), 1)
            page = (out / "shiur" / slug / "index.html").read_text()
            self.assertEqual(page.count('id="kollel"'), 1)
            self.assertIn('href="#kollel-i-1"', page)
            self.assertIn("kollel.js", page)
            self.assertNotIn("kollel", (out / "shiur/cycle-14-arakhin-16/index.html").read_text())


if __name__ == "__main__":
    unittest.main()
