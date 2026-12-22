"""Übersetzungsfahrplan (lehrhaus/fahrplan.py): Kalender-Anker und Reihenfolge. Nicht Teil des Website-Builds."""
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lehrhaus import fahrplan  # noqa: E402


class Fahrplan(unittest.TestCase):
    def test_calendar_anchors(self):
        self.assertEqual(fahrplan.daf_on(date(2026, 10, 17)), (14, "bekhorot", 29))   # Ende Band Noach 5787
        self.assertEqual(fahrplan.daf_on(date(2026, 10, 18)), (14, "bekhorot", 30))   # Beginn Band Lech Lecha 5787
        self.assertEqual(fahrplan.daf_on(date(2026, 12, 21)), (14, "arakhin", 34))
        self.assertEqual(fahrplan.daf_on(date(2027, 6, 8)), (15, "berakhot", 2))
        self.assertEqual(fahrplan.band_name(date(2026, 10, 18))[0], "Lech Lecha 5787")
        self.assertEqual(fahrplan.band_name(date(2026, 10, 11))[0], "Noach 5787")

    def test_order_is_synchronous(self):
        masechtot, deliveries = fahrplan.build()
        self.assertEqual((masechtot[0]["masechet"], masechtot[0]["first"]), ("bekhorot", "2026-10-18"))
        order = [m["masechet"] for m in masechtot]
        seen = []
        for chunk in deliveries:
            self.assertEqual(len({u["masechet"] for u in chunk}), 1)          # eine Lieferung = eine Masechet
            m = chunk[0]["masechet"]
            if not seen or seen[-1] != m:
                self.assertNotIn(m, seen)                                     # keine Masechet wird wieder aufgenommen
                seen.append(m)
        self.assertEqual(seen, [m for m in dict.fromkeys(order) if m in seen])


if __name__ == "__main__":
    unittest.main()
