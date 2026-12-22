"""Übersetzungsfahrplan im Takt des Daf Yomi und der Buchreihe „Ilan Chai“ (ein Band je Wochenabschnitt).

Regeln (Mario, 21.12.2026):
  * Zählung ab Bekhorot 30 (Band Lech Lecha 5787; Noach 5787 endet mit Bekhorot 29).
  * Alles läuft synchron mit dem Daf Yomi: erst wenn eine Masechet mit ALLEN Übersetzungen fertig ist,
    geht es zur nächsten Masechet.
  * Werke: Raschi (Bavli), Bartenura (Mischna, wo das Lehrhaus sie zeigt), Pnei Moshe und Korban HaEdah
    (Jeruschalmi derselben Masechet).
  * Innerhalb einer Masechet in der Reihenfolge, in der der Daf Yomi die Kapitel erreicht; je Kapitel
    Raschi → Bartenura → Pnei Moshe → Korban HaEdah.

Nur lesend, offline, kein Teil des Website-Builds:
    python3 reader/lehrhaus/fahrplan.py                 schreibt FAHRPLAN.md, FAHRPLAN_WOCHEN.md, fahrplan.json
    python3 reader/lehrhaus/fahrplan.py --next          nur die nächste Lieferung
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from datetime import date, timedelta
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lehrhaus import rashi  # noqa: E402
from lehrhaus import yerushalmi as y  # noqa: E402

HERE = Path(__file__).resolve().parent
READER = HERE.parent
ROOT = READER.parent
OUT = HERE / "translations"
START = ("bekhorot", 30)                  # erste Daf der Zählung
START_BAND = date(2026, 10, 18)           # Sonntag der Woche Lech Lecha 5787
CYCLES = {14: date(2020, 1, 5), 15: date(2027, 6, 8)}
CAP_COMMENTS, CAP_UNITS = 600, 6          # Größe einer Lieferung
WORK_ORDER = ("rashi", "bartenura", "penei-moshe", "korban-haedah")
WORK_NAME = {"rashi": "Raschi", "bartenura": "Bartenura", "penei-moshe": "Pnei Moshe", "korban-haedah": "Korban HaEdah"}
PARSHIOT = ["Bereshit", "Noach", "Lech Lecha", "Vayera", "Chayei Sara", "Toldot", "Vayetzei", "Vayishlach", "Vayeshev",
            "Miketz", "Vayigash", "Vayechi", "Shemot", "Vaera", "Bo", "Beshalach", "Yitro", "Mishpatim", "Terumah",
            "Tetzaveh", "Ki Tisa", "Vayakhel", "Pekudei", "Vayikra", "Tzav", "Shemini", "Tazria", "Metzora", "Acharei Mot",
            "Kedoshim", "Emor", "Behar", "Bechukotai", "Bamidbar", "Nasso", "Behaalotcha", "Shelach", "Korach", "Chukat",
            "Balak", "Pinchas", "Matot", "Masei", "Devarim", "Vaetchanan", "Eikev", "Reeh", "Shoftim", "Ki Tetzei",
            "Ki Tavo", "Nitzavim", "Vayelech", "Haazinu", "Vezot Haberacha"]
# Pnei Moshe zu Traktaten ohne Korban HaEdah: Text noch nicht lokal (Zählung Sefaria, Piotrków 1898–1900, 21.12.2026).
PM_ONLY = {"berakhot": 2066, "niddah": 600, "bava-kamma": 1537, "bava-metzia": 1402, "bava-batra": 1495,
           "avodah-zarah": 1720, "horayot": 706}
# Bartenura: Kinnim und Middot zeigt das Lehrhaus bereits; Tamid hat keinen Raschi, bei Sefaria aber
# Bartenura „On Your Way“ (210, gemeinfrei) mit Englisch von R. Robert Alpert (209, CC-BY).
BARTENURA = {"kinnim": "done", "middot": "done", "tamid": (210, 209)}
NO_RASHI = {"shekalim", "kinnim", "tamid", "middot"}


def bartenura_done(tid: str) -> bool:
    """Tamid: done once reader/talmud/bartenura/tamid.json.gz exists and every comment has English."""
    if tid != "tamid":
        return False
    from lehrhaus import tamid_bartenura
    return bool(tamid_bartenura.load()) and not tamid_bartenura.check()


def tractates() -> list[dict]:
    return json.loads((READER / "data" / "tractates.json").read_text(encoding="utf-8"))["tractates"]


def daf_on(day: date) -> tuple[int, str, int]:
    """(Zyklus, Masechet, Daf) des Daf Yomi an einem Tag."""
    cycle = max(c for c, s in CYCLES.items() if s <= day)
    n = (day - CYCLES[cycle]).days
    for t in tractates():
        if n < t["days"]:
            return cycle, t["id"], t["first_daf"] + n
        n -= t["days"]
    raise ValueError(day)


def band_name(sunday: date) -> tuple[str, str]:
    """Band = Wochenabschnitt des Schabbats am Ende der Woche (Diaspora), mit hebräischem Jahr."""
    from pyluach import dates, parshios
    shabbat = sunday + timedelta(days=6)
    g = dates.GregorianDate(shabbat.year, shabbat.month, shabbat.day)
    h = g.to_heb()
    found = parshios.getparsha(g, israel=False)
    en = "-".join(PARSHIOT[i] for i in found) if found else None
    he = parshios.getparsha_string(g, israel=False, hebrew=True)
    if not en:
        en = "Shabbat " + (h.festival(israel=False) or "Chol HaMoed")
        he = "שבת " + (h.festival(israel=False, hebrew=True) or "חול המועד")
    return f"{en} {h.year}", he


# ------------------------------------------------------------------ Kapitel ↔ Dafim
def perek_start(tid: str) -> dict[int, int]:
    """Erste Bavli-Daf je Mischna-Kapitel (aus den Mischna-Verknüpfungen des lokalen Bavli-Texts)."""
    path = READER / "talmud" / "data" / f"{tid}.json.gz"
    first: dict[int, int] = {}
    if path.exists():
        with gzip.open(path, "rt", encoding="utf-8") as f:
            data = json.load(f)
        for daf in sorted(data["dafim"], key=int):
            for amud in ("a", "b"):
                for row in data["dafim"][daf].get(amud, {}).get("yerushalmi", []):
                    try:
                        p = int(row["mishnah"].rsplit(" ", 1)[1].split(":")[0])
                    except (KeyError, ValueError, IndexError):
                        continue
                    first.setdefault(p, int(daf))
    return first


def deadline(tid: str, perek: int, starts: dict[int, int], t: dict) -> int:
    """Daf, an der der Daf Yomi das Kapitel erreicht (bei fehlender Verknüpfung: vorheriges Kapitel)."""
    known = [p for p in starts if p <= perek]
    return starts[max(known)] if known else t["first_daf"]


# ------------------------------------------------------------------ Arbeitseinheiten
def units_for(tid: str, t: dict) -> list[dict]:
    """Alle Einheiten einer Masechet mit Stand: Raschi-Teile, Bartenura, Pnei-Moshe- und Korban-HaEdah-Teile."""
    units = []
    starts = perek_start(tid)
    if tid not in NO_RASHI:
        cache = rashi.load_cache(tid)
        if cache:
            shown = rashi.visible(tid, cache)
            for n, s, e in rashi.plan(tid, cache):
                rows = list(rashi.comments(cache, s, e))
                own = [cid for cid, _, sef, _ in rows if not sef]
                done = sum(1 for cid in own if cid in shown)
                perek = max((p for p, d in starts.items() if d <= s), default=0)
                units.append({"work": "rashi", "masechet": tid, "label": f"Teil {n} (Daf {s}–{e})", "daf": s,
                              "perek": perek, "total": len(own), "open": len(own) - done})
    if tid in BARTENURA and BARTENURA[tid] != "done" and not bartenura_done(tid):
        total, english = BARTENURA[tid]
        units.append({"work": "bartenura", "masechet": tid, "label": "Einbau ins Lehrhaus (Hebräisch + Englisch Alpert, CC-BY)",
                      "daf": t["first_daf"], "perek": None, "total": total, "open": total - english, "integration": True})
    if tid in y.YERUSHALMI or (tid in y.PENEI_MOSHE_ONLY and y.load_cache(tid)):
        cache = y.load_cache(tid)
        for work in ("penei-moshe", "korban-haedah"):
            if tid == "shekalim":
                continue           # fertig (eigene Werkzeuge)
            shown = y.collect(tid, cache, work)["shown"]
            for p in y.plan(cache, work):
                done = sum(1 for cid in p["ids"] if cid in shown)
                units.append({"work": work, "masechet": tid, "label": f"Perek {p['perek']} Teil {p['teil']}",
                              "file": f"{work}/{tid}/{y.part_name(p['perek'], p['teil'])}", "perek": p["perek"],
                              "daf": deadline(tid, p["perek"], starts, t), "total": len(p["ids"]), "open": len(p["ids"]) - done})
    elif tid in PM_ONLY:
        units.append({"work": "penei-moshe", "masechet": tid, "label": "ganzer Jeruschalmi (Text zuerst lokal anlegen)",
                      "daf": t["first_daf"], "perek": None, "total": PM_ONLY[tid], "open": PM_ONLY[tid], "needs_text": True})
    # je Kapitel (in der Reihenfolge, in der der Daf Yomi es erreicht): Raschi → Bartenura → Pnei Moshe → Korban HaEdah
    order = {w: i for i, w in enumerate(WORK_ORDER)}
    reach = {p: deadline(tid, p, starts, t) for p in {u["perek"] or 0 for u in units}}
    units.sort(key=lambda u: (reach[u["perek"] or 0] if u["perek"] else u["daf"], u["perek"] or 0, order[u["work"]], u["daf"]))
    return units


def sequence():
    """Masechtot ab Bekhorot 30 in Daf-Yomi-Reihenfolge bis zum Ende von Zyklus 15."""
    ts = tractates()
    ids = [t["id"] for t in ts]
    out = [(14, t) for t in ts[ids.index(START[0]):]] + [(15, t) for t in ts]
    return out


def calendar_of(cycle: int, tid: str):
    """Erster und letzter Tag einer Masechet in einem Zyklus."""
    n = sum(t["days"] for t in tractates()[:[t["id"] for t in tractates()].index(tid)])
    t = next(t for t in tractates() if t["id"] == tid)
    first = CYCLES[cycle] + timedelta(days=n)
    return first, first + timedelta(days=t["days"] - 1)


def build():
    masechtot, deliveries, seen = [], [], set()
    for cycle, t in sequence():
        tid = t["id"]
        first, last = calendar_of(cycle, tid)
        if cycle == 14 and tid == START[0]:
            first = first + timedelta(days=START[1] - t["first_daf"])
        units = [] if tid in seen else units_for(tid, t)
        seen.add(tid)
        open_units = [u for u in units if u["open"] or u.get("integration")]
        masechtot.append({"cycle": cycle, "masechet": tid, "en": t["en"], "he": t["he"], "first": first.isoformat(),
                          "last": last.isoformat(), "units": units,
                          "open": sum(u["open"] for u in units), "complete": not open_units})
        chunk = []
        for u in open_units:
            if chunk and (len(chunk) >= CAP_UNITS or sum(x["open"] for x in chunk) + u["open"] > CAP_COMMENTS
                          or u.get("integration") or u.get("needs_text") or chunk[0].get("integration") or chunk[0].get("needs_text")):
                deliveries.append(chunk)
                chunk = []
            chunk.append(u)
        if chunk:
            deliveries.append(chunk)
    return masechtot, deliveries


def weeks(masechtot, until: date):
    first_open = {}
    for m in masechtot:
        for u in m["units"]:
            if u["open"] or u.get("integration"):
                cyc = m["cycle"]
                day = date.fromisoformat(m["first"]) + timedelta(days=max(0, u["daf"] - next(
                    t for t in tractates() if t["id"] == m["masechet"])["first_daf"]))
                if cyc == 14 and m["masechet"] == START[0]:
                    day = date.fromisoformat(m["first"]) + timedelta(days=max(0, u["daf"] - START[1]))
                first_open.setdefault(day, []).append(u)
    rows, sunday, cumulative = [], START_BAND, 0
    while sunday <= until:
        days = [sunday + timedelta(days=i) for i in range(7)]
        dafim = [daf_on(d) for d in days]
        due = [u for d in days for u in first_open.get(d, [])]
        cumulative += sum(u["open"] for u in due)
        span = []
        for _, tid, daf in dafim:
            name = next(t["en"] for t in tractates() if t["id"] == tid)
            if span and span[-1][0] == name:
                span[-1][2] = daf
            else:
                span.append([name, daf, daf])
        rows.append({"band": band_name(sunday)[0], "sunday": sunday.isoformat(), "shabbat": (sunday + timedelta(days=6)).isoformat(),
                     "dafim": " · ".join(f"{n} {a}" + (f"–{b}" if b != a else "") for n, a, b in span),
                     "due": due, "due_open": sum(u["open"] for u in due), "cumulative": cumulative})
        sunday += timedelta(days=7)
    return rows


def fmt(n: int) -> str:
    return f"{n:,}".replace(",", ".")


def write(masechtot, deliveries, rows, today: str):
    current = next((m for m in masechtot if not m["complete"]), None)
    total_open = sum(m["open"] for m in masechtot)
    peak = max(((r["cumulative"] / (i + 1), r["band"]) for i, r in enumerate(rows) if r["cumulative"]), default=(0, ""))
    lines = [
        "# Übersetzungsfahrplan · Raschi, Bartenura, Pnei Moshe, Korban HaEdah",
        "",
        f"Stand {today} · erzeugt mit `python3 reader/lehrhaus/fahrplan.py` aus Kalender, lokalen Texten und den Übersetzungsordnern im Repository. "
        "Bei jedem Aufruf neu, also immer mit dem aktuellen Stand.",
        "",
        "## Regeln",
        "",
        "1. **Takt:** Daf Yomi und Buchreihe *Ilan Chai* (ein Band je Wochenabschnitt, Woche Sonntag–Schabbat). "
        "Zählung ab **Bekhorot 30 = Band Lech Lecha 5787** (Noach 5787 endete mit Bekhorot 29).",
        "2. **Synchron:** Eine Masechet wird mit **allen** Übersetzungen abgeschlossen, bevor die nächste beginnt.",
        "3. **Innerhalb einer Masechet:** Kapitel in der Reihenfolge, in der der Daf Yomi sie erreicht; je Kapitel "
        "Raschi → Bartenura → Pnei Moshe → Korban HaEdah.",
        "4. **Welche Werke:** Raschi zum Bavli; Bartenura dort, wo das Lehrhaus die Mischna ohne Gemara-Kommentar zeigt "
        "(Kinnim, Middot, neu Tamid); Pnei Moshe und Korban HaEdah zum Jeruschalmi derselben Masechet "
        "(Korban HaEdah gibt es nur zu Moed, Naschim, Sanhedrin, Schewuot, Makkot).",
        "5. **Beit HaMikdasch:** Die Behandlung bleibt wie im Prompt (Pflicht-Erläuterungen, Einführungen zu Kern-Halachot); "
        "nur die Reihenfolge folgt jetzt dem Daf Yomi statt dem Tempel-Schwerpunkt.",
        "6. **Sefaria zuerst:** Vorhandenes Englisch bei Sefaria bleibt (Raschi-Community, Bartenura Alpert); übersetzt wird nur, was fehlt.",
        "",
        "## Stand",
        "",
        f"- Offen insgesamt: **{fmt(total_open)}** Kommentare in {len(deliveries)} Lieferungen (je höchstens {CAP_COMMENTS} Kommentare bzw. {CAP_UNITS} Teile).",
        f"- Aktuelle Masechet: **{current['en']}** ({current['he']}), Zyklus {current['cycle']}, Daf Yomi {current['first']} bis {current['last']}." if current else "- Alles fertig.",
        f"- Nötiges Durchschnittstempo, damit jeder Band rechtzeitig vollständig ist: **{fmt(round(peak[0]))} Kommentare je Band** (engste Stelle bis {peak[1]}).",
        "",
        "## Masechtot in Reihenfolge",
        "",
        "| # | Zyklus | Masechet | Daf Yomi | Raschi | Bartenura | Pnei Moshe | Korban HaEdah | offen | Stand |",
        "|---:|---:|---|---|---|---|---|---|---:|---|",
    ]

    def cell(m, work):
        us = [u for u in m["units"] if u["work"] == work]
        if not us:
            if work == "rashi" and m["masechet"] in NO_RASHI:
                return "–"
            if work in ("penei-moshe", "korban-haedah") and m["masechet"] == "shekalim":
                return "✓ fertig"
            if work == "bartenura" and (BARTENURA.get(m["masechet"]) == "done" or bartenura_done(m["masechet"])):
                return "✓ fertig"
            return "–"
        total = sum(u["total"] for u in us)
        open_ = sum(u["open"] for u in us)
        if any(u.get("integration") for u in us):
            return f"Einbau ({fmt(total - open_)} EN Sefaria)"
        if any(u.get("needs_text") for u in us):
            return f"{fmt(open_)} offen · Text anlegen"
        return "✓ fertig" if not open_ else f"{fmt(total - open_)} / {fmt(total)}"
    for i, m in enumerate(masechtot, 1):
        if m["cycle"] == 15 and m["masechet"] in {x["masechet"] for x in masechtot if x["cycle"] == 14}:
            status = "✓ (in Zyklus 14 erledigt)" if m["complete"] else "offen"
        else:
            status = "✓" if m["complete"] else ("**jetzt**" if m is current else "")
        lines.append(f"| {i} | {m['cycle']} | {m['en']} | {m['first']} – {m['last']} | {cell(m, 'rashi')} | {cell(m, 'bartenura')} | "
                     f"{cell(m, 'penei-moshe')} | {cell(m, 'korban-haedah')} | {fmt(m['open'])} | {status} |")
    lines += ["", "## Lieferungen", "",
              "„mach weiter“ = nächste Zeile. Teile mit Dateinamen stehen in `fahrplan.json`.", "",
              "| Lief. | Masechet | Werk | Teile | Kommentare | fällig ab Daf |", "|---:|---|---|---|---:|---|"]
    for n, chunk in enumerate(deliveries, 1):
        works = sorted({u["work"] for u in chunk}, key=WORK_ORDER.index)
        m = chunk[0]["masechet"]
        name = next(t["en"] for t in tractates() if t["id"] == m)
        labels = "; ".join(f"{WORK_NAME[u['work']]} {u['label']}" for u in chunk)
        lines.append(f"| {n:03d} | {name} | {' + '.join(WORK_NAME[w] for w in works)} | {labels} | {fmt(sum(u['open'] for u in chunk))} | {name} {min(u['daf'] for u in chunk)} |")
    (OUT / "FAHRPLAN.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    w = ["# Wochenplan · Bände der Reihe *Ilan Chai* und Daf Yomi", "",
         f"Stand {today}. Je Band: Dafim der Woche (Sonntag–Schabbat, Diaspora-Lesung) und was spätestens für diesen Band fertig sein muss. "
         "„kumuliert“ = alles, was bis einschließlich dieses Bandes übersetzt sein muss.", "",
         "| Band | Woche | Dafim | neu fällig | kumuliert | Stand |", "|---|---|---|---|---:|---|"]
    for r in rows:
        due = {}
        for u in r["due"]:
            due.setdefault(WORK_NAME[u["work"]], 0)
            due[WORK_NAME[u["work"]]] += u["open"] or 0
        text = ", ".join(f"{k} {fmt(v)}" for k, v in due.items()) or "–"
        if any(u.get("integration") for u in r["due"]):
            text += " · Tamid-Bartenura einbauen"
        if any(u.get("needs_text") for u in r["due"]):
            text += " · Jeruschalmi-Text anlegen"
        w.append(f"| {r['band']} | {r['sunday']} – {r['shabbat']} | {r['dafim']} | {text} | {fmt(r['cumulative'])} | {'✓' if not r['cumulative'] else 'offen'} |")
    (OUT / "FAHRPLAN_WOCHEN.md").write_text("\n".join(w) + "\n", encoding="utf-8")
    (OUT / "fahrplan.json").write_text(json.dumps({
        "stand": today, "start": {"masechet": START[0], "daf": START[1], "band": rows[0]["band"] if rows else ""},
        "masechtot": [{k: v for k, v in m.items() if k != "units"} for m in masechtot],
        "deliveries": [{"n": n, "units": [{k: u[k] for k in ("work", "masechet", "label", "open") if k in u} | ({"file": u["file"]} if "file" in u else {}) for u in chunk]}
                       for n, chunk in enumerate(deliveries, 1)],
        "weeks": [{k: v for k, v in r.items() if k != "due"} for r in rows],
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--next", action="store_true")
    ap.add_argument("--today", default=date.today().isoformat())
    a = ap.parse_args(argv)
    masechtot, deliveries = build()
    if a.next:
        chunk = deliveries[0] if deliveries else []
        for u in chunk:
            print(WORK_NAME[u["work"]], u["masechet"], u["label"], u.get("file", ""), u["open"])
        return 0
    last = max(date.fromisoformat(m["last"]) for m in masechtot if m["open"] or m["complete"] is False) \
        if any(not m["complete"] for m in masechtot) else date.fromisoformat(masechtot[-1]["last"])
    write(masechtot, deliveries, weeks(masechtot, last), a.today)
    print(f"{len(deliveries)} Lieferungen, offen {sum(m['open'] for m in masechtot)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
