# Jeruschalmi · Korban HaEdah und Pnei Moshe auf Englisch

Seit dem 21.12.2026 vorbereitet für die 21 Traktate, die Korban HaEdah erklärt, außer Schekalim (das ist fertig und bleibt bei `penei_moshe.py` und `korban_haedah.py`):
Schabbat, Eruwin, Pessachim, Joma, Sukka, Rosch haSchana, Beiza, Taanit, Megilla, Chagiga, Moed Katan, Jewamot, Sota, Ketubot, Nedarim, Nasir, Gittin, Kidduschin, Sanhedrin, Schewuot, Makkot.

## So läuft es von allein

1. Eine fertige Übersetzung (ausgefüllte Vorlage `.tsv` oder `.json`) kommt mit unverändertem Namen in ihren Ordner:
   `reader/lehrhaus/translations/korban-haedah/<masechet>/perek-NN-teil-KK.tsv` (bzw. `penei-moshe/…`).
2. Der nächste Build (jeder Push auf `main`, sonst alle drei Stunden) prüft jeden Kommentar und zeigt, was besteht:
   - auf `yerushalmi/<masechet>/<perek>/` neben dem Hebräischen,
   - im Download `downloads/<werk>/<masechet>.zip`,
   - im Prüfbericht `yerushalmi/check/` (was gezeigt, zurückgehalten oder übersprungen wurde und warum).
3. Was nicht besteht, wird übersprungen und gemeldet. Es hält den Build nie an.

## Prüfregeln je Kommentar

- Die ID gehört genau zum angegebenen Kapitel und Teil im lokalen Text (`reader/talmud/yerushalmi/<masechet>.json.gz`).
- Das Hebräische ist unverändert: Prüfsumme `h` in der JSON-Datei bzw. `stand` in der ersten Zeile der TSV-Datei.
- Auszeichnung nur `<b>`, `<i>`, `<span lang="he" dir="rtl">`; Hebräisch nur in diesem Span; fettes Stichwort, wo das Hebräische eines hat.
- Die Freigabe `yerushalmi.json` umfasst Werk und Traktat.
- **Beit HaMikdash:** Nennt ein Kommentar den Tempel (⚑ in der Vorlage), braucht er eine englische Erläuterung `note`. Fehlt sie, wird er zurückgehalten (`mikdash_note_required`). Für Kern-Halachot gibt es zusätzlich eine Einführung. Fehlt sie, wird das nur gemeldet.

## Freigabe, Korrektur, Rücknahme

- `yerushalmi.json`: stehende Freigabe von Mario vom 21.12.2026 für beide Werke und alle 21 Traktate, Lizenz CC0.
  - Ein Traktat stoppen: Namen in `revoked` eintragen.
  - Ein Werk stoppen: aus `works` entfernen.
- Korrektur oder Rücknahme einzelner Kommentare: `reader/lehrhaus/translations/<werk>/<masechet>.en.json`, Aufbau wie bei Schekalim:
  `{"comments": {"1:1:1:1": {"en": "…", "note": "…", "h": "<Prüfsumme>"}, "1:1:1:2": {"status": "revoked"}}}`
- Teildateien werden nie überschrieben. Eine zweite Datei mit derselben ID wird gemeldet, gezeigt wird die erste.

## Dateien

| Pfad | Inhalt |
|---|---|
| `reader/talmud/yerushalmi/*.json.gz` | Hebräischer Jeruschalmi (Guggenheimer), Englisch (Guggenheimer, CC-BY), Pnei Moshe und Korban HaEdah (Piotrków 1898–1900, gemeinfrei); einmalig von Sefaria geladen mit `reader/talmud_yerushalmi.py` |
| `reader/lehrhaus/yerushalmi.py` | Portionen, Vorlagen, Prüfung, Downloads, Befehle |
| `reader/lehrhaus/mikdash.py` | Einstufung Beit HaMikdash (Kern, Bezug, ⚑) |
| `reader/yerushalmi_pages.py`, `reader/yerushalmi_assets/` | Leseseiten unter `yerushalmi/` |
| `PROMPT_JERUSCHALMI.md`, `mikdash-glossar.tsv` | Übersetzungs-Prompt und verbindliche Begriffe |

## Befehle

```
python3 reader/lehrhaus/yerushalmi.py status
python3 reader/lehrhaus/yerushalmi.py plan yoma
python3 reader/lehrhaus/yerushalmi.py templates vorlagen.zip --work korban-haedah
python3 reader/lehrhaus/yerushalmi.py template yoma 1 1 --dir /tmp/w
python3 reader/lehrhaus/yerushalmi.py make yoma 1 1 /tmp/w/perek-01-teil-01.tsv --date 2026-12-22
python3 reader/lehrhaus/yerushalmi.py check
python3 reader/talmud_yerushalmi.py status
```

## Größe

Die Seiten laden ihren Text als komprimierte Datei (`data.json.gz`), damit die Website unter `READER_BYTE_LIMIT` (900 MB, `reader/build.py`) bleibt. Käme die Website mit dem Jeruschalmi näher als 5 MB an diese Grenze, lässt der Build den Jeruschalmi mit einer Warnung weg und veröffentlicht alles andere wie bisher.


## Navigation und Einführungen

Der Build ergänzt die Hauptnavigation über die erzeugte Datei `assets/site.js`. Bei einem Ausfall des Zusatzes bleibt das bisherige Skript unverändert. Für die neu vorbereiteten Traktate gehören 207 Einführungen zu Korban HaEdah. Für Makkot 3,2 und 3,3 enthält der Bestand nur Pnei Moshe. Für diese beiden Einführungen gibt es dort die Felder `@@3:2` und `@@3:3` in Kapitel 3, Teil 1. Ältere TSV-Vorlagen können um diese Zeilen ergänzt oder neu erzeugt werden. Der direkte Import meldet fehlende Einführungen, sobald Kommentare dazu veröffentlicht werden.
