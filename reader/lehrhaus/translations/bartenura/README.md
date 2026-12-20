# Bartenura zu Kinnim und Middot

Im Lehrhaus ergänzt die englische Übersetzung den hebräischen Kommentar von Rabbi Ovadia von Bartenura. Der hebräische Text stammt aus den lokalen Dateien unter `reader/talmud/special/`, Ausgabe „On Your Way“ (Public Domain). Die Übersetzung wurde mit ChatGPT aus diesen Texten erstellt. Es ist keine gesonderte menschliche Prüfung oder Lizenz für die englische Fassung vermerkt.

| Traktat | Kapitel | Kommentare | Lehrhaus |
| --- | ---: | ---: | --- |
| Kinnim | 1–3 | 69 | Daf 23–25. Kapitel 1 steht als Einführung im Startdialog von Daf 23, da das Quellenblatt mit 2,1 einsetzt. |
| Middot | 1–5 | 185 | Daf 34–37. Zu 5,2 enthält die lokale Ausgabe keinen Kommentar. |

## Pflege

Die ID enthält Kapitel, Mischna und laufende Nummer des Kommentars. Jede Kapiteldatei bewahrt den hebräischen Wortlaut, den Fingerabdruck und die Übersetzung. Die Anzeige vergleicht Wortlaut und Fingerabdruck. Nur die in `approval.json` aufgeführten Kapitel sind zur Veröffentlichung vorgesehen. Für neue Kapitel ist eine eigene Entscheidung erforderlich.

Bestehende Kapitel bleiben erhalten. Für eine Berichtigung oder Rücknahme legt man im selben Ordner wie diese Anleitung eine Datei `kinnim.en.json` oder `middot.en.json` an. Das folgende Beispiel zeigt die Struktur.

```json
{"comments": {
  "1:1:1": {"en": "<b>Lemma.</b> – Corrected translation."},
  "1:1:2": {"status": "revoked"}
}}
```

## Lokale Befehle ab Projektwurzel

```sh
python3 reader/lehrhaus/bartenura.py status
python3 reader/lehrhaus/bartenura.py check
python3 reader/lehrhaus/bartenura.py prefill kinnim 1 > worksheet.tsv
python3 reader/lehrhaus/bartenura.py bundle middot --perakim 1 2 --out middot-parts.zip
python3 reader/lehrhaus/bartenura.py export _site
```

Für ein neues, noch fehlendes Kapitel schreibt `make TRAKTAT KAPITEL worksheet.tsv` nach Prüfung eine neue Datei. Das Arbeitsblatt hat pro Zeile eine ID, ein Tabulatorzeichen und den englischen Text. Die Website bietet je Traktat JSON und ZIP unter `downloads/bartenura/` an. Zur Laufzeit werden keine externen Übersetzungen geladen.
