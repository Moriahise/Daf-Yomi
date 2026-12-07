# Raschi auf Englisch · Beit Midrash

Englische Übersetzung von Raschi zum Bavli für das geführte Lernen („Begin learning · בואו נלמד“). Alles liegt hier im Repo. Weder der Browser noch der Build noch das Werkzeug laden etwas von Sefaria.

- **Hebräisch:** Raschi, Vilna-Ausgabe (gemeinfrei), aus dem lokalen Cache `reader/talmud/data/`
- **Englisch:** Beit-Midrash-Übersetzung (KI-gestützt, Claude), freigegeben von Mario, **CC0**
- **Vorrang:** Wo Sefaria schon eine Community-Übersetzung hat, bleibt diese (`"policy": "sefaria-first"` in `approval.json`).

## Ordner

| Datei | Inhalt |
|---|---|
| `approval.json` | stehende Freigabe, Lizenz, Vorrang Sefaria |
| `<masechet>/teil-NN-<von>-<bis>.json` | ein Teil = 2 Dafim; jeder Kommentar mit Hebräisch (`he`), Englisch (`en`) und Fingerabdruck (`h`) |
| `<masechet>.en.json` | Hauptdatei für Korrekturen und Rücknahmen; hat Vorrang vor den Teilen |

Die Kommentar-ID folgt Sefaria: `Rashi_on_Arakhin.20a.3.1` → `20a:3:1`. Hat sich das Hebräische im Cache geändert, wird die Übersetzung dieses Kommentars nicht angezeigt; `rashi.py check` meldet ihn.

## Hochladen (ohne Kommandozeile)

1. Auf GitHub **Moriahise/Daf-Yomi** öffnen, Branch `main`.
2. In den Ordner `reader/lehrhaus/translations/rashi/` gehen und dort in den Ordner der Masechet, z. B. `arakhin/`.
   Gibt es den Masechet-Ordner noch nicht: im Ordner `rashi/` auf **Add file → Upload files** und die Teil-Dateien zusammen mit ihrem Ordner aus dem entpackten ZIP hineinziehen (den Ordner `arakhin` selbst ziehen, nicht nur die Dateien).
3. **Add file → Upload files**, die Datei(en) `teil-….json` hineinziehen.
4. Unten **Commit directly to the main branch** lassen und **Commit changes** klicken.
5. Unter **Actions** läuft „Publish Daf Yomi“ (etwa 5–10 Minuten). Ist er grün, steht das Englisch im Lehrhaus und in den Downloads.

Eine Teil-Datei wird nie ersetzt. Korrekturen gehören in `<masechet>.en.json`:

```json
{"comments": {
  "20a:3:1": {"en": "<b>…</b> – korrigierter Text"},
  "20b:5:2": {"status": "revoked"}
}}
```

## Downloads auf der Website

Nach dem Build unter `https://moriahise.github.io/Daf-Yomi/downloads/rashi/`:

- `<masechet>.json`: jeder Raschi-Kommentar der Masechet mit `id`, `he`, `en` und Quelle
- `<masechet>.zip` und `rashi-en-all.zip`, dazu `index.json`

Die Raschi-Quellenzeile im Lehrhaus verlinkt das ZIP der Masechet.

## Werkzeug

```
python3 reader/lehrhaus/rashi.py status
python3 reader/lehrhaus/rashi.py todo arakhin
python3 reader/lehrhaus/rashi.py prefill arakhin 20 > w.tsv     # Arbeitsblatt eines Teils
python3 reader/lehrhaus/rashi.py make arakhin 20 w.tsv           # prüft und schreibt den Teil
python3 reader/lehrhaus/rashi.py check
python3 reader/lehrhaus/rashi.py bundle arakhin --teile 10 11 12 --out lieferung.zip
python3 -m unittest discover -s reader -p 'test_rashi.py'
```

Übersetzungsrichtlinien und Reihenfolge: `RASHI_AGENT.md` im Projekt „Daf Yomi“.
