# Pnei Moshe auf Englisch · Beit Midrash

Englische Übersetzung von Pnei Moshe zum Jeruschalmi Schekalim für das geführte Lernen („Begin learning · בואו נלמד“). Daf Yomi lernt Schekalim aus dem Jeruschalmi, darum gibt es dort keinen Raschi; Pnei Moshe ist der Kommentar, den das Lehrhaus zeigt. Alles liegt hier im Repo. Weder der Browser noch der Build noch das Werkzeug laden etwas von Sefaria.

- **Hebräisch:** Pnei Moshe, Ausgabe Piotrków 1898–1900 (gemeinfrei), aus dem lokalen Cache `reader/talmud/special/shekalim.json.gz`
- **Englisch:** Beit-Midrash-Übersetzung (KI-gestützt, Claude), freigegeben von Mario, **CC0**
- Sefaria hat zu Pnei Moshe kein Englisch; jede Übersetzung hier füllt also eine Lücke.

## Ordner

| Datei | Inhalt |
|---|---|
| `approval.json` | stehende Freigabe, Lizenz |
| `shekalim/perek-NN.json` | ein Teil = ein Kapitel; jeder Kommentar mit Hebräisch (`he`), Englisch (`en`) und Fingerabdruck (`h`) |
| `shekalim.en.json` | Hauptdatei für Korrekturen und Rücknahmen; hat Vorrang vor den Teilen |

Die Kommentar-ID ist der Sefaria-Abschnitt des Jeruschalmi und die Stelle darin: Pnei Moshe zu Schekalim 1:1:2, zweiter Kommentar → `1:1:2:2`. Hat sich das Hebräische im Cache geändert, wird die Übersetzung dieses Kommentars nicht angezeigt; `penei_moshe.py check` meldet ihn.

## Hochladen (ohne Kommandozeile)

1. Auf GitHub **Moriahise/Daf-Yomi** öffnen, Branch `main`.
2. Beim ersten Mal: **Add file → Create new file**, als Namen `reader/lehrhaus/translations/penei-moshe/shekalim/.keep` eingeben, speichern.
3. In den Ordner `reader/lehrhaus/translations/penei-moshe/shekalim/` gehen, **Add file → Upload files**, die Datei(en) `perek-….json` hineinziehen.
4. **Commit changes**. Der Workflow „Publish Daf Yomi“ baut; danach steht das Englisch im Lehrhaus und in den Downloads.

Eine Teil-Datei wird nie ersetzt. Korrekturen gehören in `shekalim.en.json`:

```json
{"comments": {
  "1:1:2:1": {"en": "<b>…</b> – korrigierter Text"},
  "1:1:3:2": {"status": "revoked"}
}}
```

## Downloads auf der Website

Nach dem Build unter `downloads/penei-moshe/shekalim.json` und `shekalim.zip`.

## Werkzeug

```
python3 reader/lehrhaus/penei_moshe.py status
python3 reader/lehrhaus/penei_moshe.py prefill shekalim 1 > w.tsv
python3 reader/lehrhaus/penei_moshe.py make shekalim 1 w.tsv
python3 reader/lehrhaus/penei_moshe.py check
python3 reader/lehrhaus/penei_moshe.py bundle shekalim --perakim 1 2 --out lieferung.zip
```
