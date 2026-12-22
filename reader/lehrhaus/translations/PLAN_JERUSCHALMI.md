# Plan · Korban HaEdah und Pnei Moshe zum Jeruschalmi

> **Ersetzt am 21.12.2026:** Die Reihenfolge folgt jetzt dem Daf Yomi ab Bekhorot 30 (Buchreihe *Ilan Chai*), siehe `FAHRPLAN.md`. Die Tempel-Regeln (Erläuterungen, Einführungen) gelten unverändert.

**Stand 21.12.2026** · Moriahise/Daf-Yomi · vorbereitet auf Basis von `main` @ `5c90fed`

## 1 · Auftrag

- Korban HaEdah zu allen Traktaten, die er erklärt, ins Englische übersetzen und lokal verfügbar machen.
- Die Vorbereitung so anlegen, dass danach nur noch Übersetzungsdateien in Ordner gelegt werden und alles Weitere von selbst läuft.
- Alles, was mit dem Beit HaMikdasch zu tun hat, wird ausführlichst behandelt.
- Nur Ergänzungen: Bestehendes wird nicht verändert und nicht gefährdet.

## 2 · Ausgangslage (geprüft)

- **Umfang:** Sefaria führt Korban HaEdah zu genau **22 Traktaten**:
  - alle 12 von Moed,
  - alle 7 von Naschim,
  - Sanhedrin, Schewuot und Makkot.

  Das deckt sich mit der Liste. Bava Kamma, Bava Mezia, Bava Batra, Avoda Sara und Horajot sowie Seraim und Nidda haben nur Pnei Moshe.
- **Schekalim ist fertig:** Korban HaEdah 1.379 und Pnei Moshe 892 Kommentare. Es bleibt unverändert bei den bisherigen Werkzeugen.
- **Offen:** 21 Traktate.

| Werk | Traktate | Kommentare | Teile | davon Mikdasch-Kern |
|---|---:|---:|---:|---:|
| Korban HaEdah | 21 | **42.908** | 607 | 191 Teile · 7.799 Kommentare |
| Pnei Moshe (dieselben 21) | 21 | 34.405 | 488 | 146 Teile · 6.143 Kommentare |

- **Jeruschalmi im Lehrhaus bisher:** Er erscheint nur als Parallelstelle zu einer Bavli-Mischna (drei Abschnitte, mit Pnei Moshe auf Hebräisch). Eigene Seiten gab es nur für Schekalim, weil es im Daf-Yomi-Zyklus liegt.
- **Website-Größe:**
  - 353,9 MB von 400 MB (`READER_BYTE_LIMIT` in `reader/build.py`) bei einem Build vom 21.12.2026,
  - Zuwachs durch die täglichen Seiten etwa 40 MB pro Jahr.

## 3 · Was vorbereitet ist

Das Paket ergänzt den Build in `reader/build.py`. Abschnitt 10 dokumentiert die anschließende Integration in den aktuellen Stand.

| Datei | Aufgabe |
|---|---|
| `reader/talmud/yerushalmi/<22>.json.gz` (8 MB) | Lokale Texte: Jeruschalmi hebräisch (Guggenheimer), englisch (Guggenheimer, CC-BY), Pnei Moshe und Korban HaEdah (Piotrków 1898–1900, gemeinfrei). Für Schekalim sind IDs und Prüfsummen identisch mit dem bisherigen Cache. |
| `reader/talmud_yerushalmi.py` | Lädt die Texte einmalig von Sefaria (Lizenzprüfung wie `talmud_special.py`). Der Build lädt nie etwas. |
| `reader/lehrhaus/mikdash.py` | Einstufung Beit HaMikdash (Abschnitt 5) |
| `reader/lehrhaus/yerushalmi.py` | Portionen, Vorlagen, Einlesen von JSON und TSV, Prüfung, Freigabe, Korrekturen, Downloads, Befehle |
| `reader/yerushalmi_pages.py`, `reader/yerushalmi_assets/yerushalmi.css`, `.js` | Neue Leseseiten `yerushalmi/` |
| `reader/lehrhaus/translations/yerushalmi.json` | Stehende Freigabe (Mario, 21.12.2026, CC0, beide Werke, alle 21 Traktate) |
| `reader/lehrhaus/translations/<werk>/<masechet>/LIESMICH.md` | 42 Zielordner zum Ablegen (der Build ignoriert die Datei) |
| `PROMPT_JERUSCHALMI.md`, `mikdash-glossar.tsv`, `REIHENFOLGE_JERUSCHALMI.md`, `JERUSCHALMI.md`, dieser Plan | Anleitung, Begriffe, Reihenfolge, Ordnerbeschreibung |
| `reader/test_yerushalmi.py` | 18 Tests mit Wegwerf-Ordnern |
| `reader/build.py` | Ergänzter Block nach den bisherigen Exporten: Downloads und Seiten. Gekapselt: Bei einem Fehler oder Platzmangel werden die neuen Dateien entfernt, es gibt eine Warnung, und der Rest wird wie bisher veröffentlicht. |

Die Leseseiten:
- `yerushalmi/` – Übersicht der 22 Traktate mit Fortschritt je Werk,
- `yerushalmi/mikdash/` – Verzeichnis aller Kern- und Bezug-Halachot (224 Kern-Halachot mit Schekalim), mit Links,
- `yerushalmi/<masechet>/` – Kapitel des Traktats,
- `yerushalmi/<masechet>/<perek>/` – das Kapitel:
  - Halacha für Halacha der hebräische Jeruschalmi und das Englische,
  - darunter Korban HaEdah und Pnei Moshe, jeweils hebräisch mit Englisch, sobald es vorliegt,
  - Mikdasch-Markierungen, Erläuterungen und Einführungen,
- `yerushalmi/check/` – Prüfbericht.

Die Seiten benutzen Kopf, Navigation, EN/עב/Parallel und Fußzeile der bestehenden Website. Den Text laden sie als `data.json.gz`, so kommen sie mit 10,4 MB aus statt 56 MB als statisches HTML.

## 4 · Wie es von allein läuft

```
Übersetzer füllt  perek-NN-teil-KK.tsv  (oder .json)
        │  ablegen in reader/lehrhaus/translations/<werk>/<masechet>/
        ▼
Push auf main  →  GitHub Actions: Tests → Build
        │  lehrhaus/yerushalmi.py prüft jede Zeile:
        │    ID vorhanden · Hebräisch unverändert (h bzw. stand) · Auszeichnung · Stichwort fett
        │    Freigabe yerushalmi.json · Pflicht-Erläuterung Beit HaMikdash vorhanden
        ▼
gezeigt:      yerushalmi/<masechet>/<perek>/  +  downloads/<werk>/<masechet>.zip
übersprungen: yerushalmi/check/  (mit Grund; der Build läuft weiter)
```

- **Teildateien:**
  - Unvollständige Dateien sind erlaubt; gezeigt wird, was besteht.
  - Doppelte IDs werden gemeldet, gezeigt wird die erste.
  - Teildateien werden nie überschrieben.
- **Korrektur oder Rücknahme:** in `<werk>/<masechet>.en.json`, wie bei Schekalim.
- **Stoppen:** einen Traktat in `revoked` eintragen oder ein Werk aus `works` entfernen.
- **Tests:** Sie hängen nie von abgelegten Übersetzungen ab. Eine fehlerhafte Datei kann deshalb die Veröffentlichung der übrigen Website nicht verhindern.

## 5 · Beit HaMikdash · Einstufung und Behandlung

**Einstufung** (`lehrhaus/mikdash.py`, deterministisch, nur aus dem Hebräischen):

1. **Kern-Halacha:** Der Tempel ist das Thema. Das gilt aus zwei Gründen:
   - **Kuratierte Kernkapitel:**
     - Joma 1–7,
     - Pessachim 5–9,
     - Sukka 4–5,
     - Taanit 4,
     - Chagiga 1 und 3,
     - Sota 1–3 und 7,
     - Schewuot 1–2,
     - Rosch haSchana 4.
   - **Dichte des Tempelvokabulars:** Eine Halacha zählt als Kern, wenn Jeruschalmi und beide Kommentare zusammen mindestens 15 Punkte je 1.000 Buchstaben erreichen. Dazu kommen damit:
     - Pessachim 2:3, Eruwin 10:11, Sukka 3:11, Beiza 2:4, Taanit 2:10–11, Megilla 1:10–11 und 2:6, Chagiga 2:3–4,
     - Jewamot 11:5, Sota 8:1, Nasir 2:6, 4:4, 5:1, 6:6–8, 6:10–11, 8:1–2, Kidduschin 2:7, Makkot 3:2–3.
   - **Ergebnis:** 209 Kern-Halachot in den 21 Traktaten (224 mit Schekalim).
2. **Bezug-Halacha:** 7 bis unter 15 Punkte. Der Tempel kommt wiederholt vor.
3. **⚑ Kommentar:**
   - Der Kommentar selbst nennt Tempel, Teile, Geräte, Dienst, Personal oder Opfer (rund 110 Fachbegriffe).
   - Gemessen an der Stichprobe gibt es zwei Ausschlüsse: „המקדש“ in Naschim (meist „wer verlobt“) und „korban“ als Gelübdeformel in Nedarim.
   - Ergebnis: 1.946 Kommentare bei Korban HaEdah und 2.018 bei Pnei Moshe.

**Behandlung auf drei Ebenen** (verbindlich im Prompt):

| Ebene | Wo | Inhalt | Wirkung im Build |
|---|---|---|---|
| a) Übersetzung | jeder Kommentar in Kern-Halachot | nichts verkürzen; Ort, Gerät, Person, Reihenfolge, Maße ausschreiben; Begriffe laut Glossar | normale Prüfung |
| b) Erläuterung `@ID` | jeder ⚑-Kommentar (1.946) | 2–6 Sätze: Wo – Wer – Was/Wann – halachische Pointe – Quellen (Middot, Tamid, Joma, Tosefta, Bavli, Rambam) | **Pflicht:** ohne sie wird der Kommentar zurückgehalten |
| c) Einführung `@@perek:halakhah` | 207 bei Korban HaEdah und 2 bei Pnei Moshe (Makkot 3,2 und 3,3) | 5–12 Sätze Überblick: Thema, Ort im Ablauf, Begriffe, Diskussion, Querverweise | wird gemeldet, blockiert nicht |

Erläuterungen und Einführungen sind als Erklärung des Übersetzers gekennzeichnet, nicht als Text des Kommentars.

## 6 · Reihenfolge (verbindlich, `REIHENFOLGE_JERUSCHALMI.md`)

| Phase | Inhalt | Korban HaEdah |
|---|---|---|
| **1 · Mikdasch-Kern** | alle Teile mit Kern-Halacha: Joma → Pessachim → Schewuot → Sukka → Chagiga → Sota → Taanit → Rosch haSchana → Megilla → Nasir → Eruwin 10 → Beiza 2 → Kidduschin 2 → Jewamot 11 | 54 Lieferungen à 4 Teile (Lieferungen 001–054) |
| **2 · Moed (Rest)** | Schabbat, Eruwin, Pessachim, Joma, Sukka, Rosch haSchana, Beiza, Taanit, Megilla, Chagiga, Moed Katan | 40 Lieferungen à 5 Teile |
| **3 · Naschim und Nesikin (Rest)** | Sota, Nasir, Schewuot, Sanhedrin, Makkot, Kidduschin, Jewamot, Ketubot, Gittin, Nedarim | 50 Lieferungen à 5 Teile |
| **4 · Pnei Moshe** | dieselbe Ordnung | 122 Lieferungen (nach Entscheidung, Punkt 10) |

„mach weiter“ bedeutet jeweils die nächste offene Lieferung der Tabelle. Eine Lieferung bleibt innerhalb eines Traktats.

## 7 · Ablauf je Lieferung

**A · In einer Claude-Sitzung mit Repository** (wie bei Raschi):
1. `git fetch origin main` und auf Marios aktuellem Stand arbeiten.
2. Je Teil `yerushalmi.py template <masechet> <perek> <teil> --dir /tmp/w` aufrufen, die `.kontext.md` lesen und die `.tsv` ausfüllen (Prompt Teil A).
3. `yerushalmi.py make …` aufrufen. Das prüft vollständig: jede ID, jede Pflicht-Erläuterung, jede Einführung, die Auszeichnung. Danach entsteht die JSON-Datei.
4. `yerushalmi.py check` aufrufen und die Tests laufen lassen.
5. Liefer-ZIP mit Repo-Pfaden erstellen, dazu die deutsche Antwort mit **Stand / Hochladen / Inhalt / Zur Durchsicht**.

**B · Mit ChatGPT oder einem anderen Übersetzer:** Je Teil die `.kontext.md` und die `.tsv` aus dem Vorlagen-ZIP und den Kurzprompt (Teil B) geben. Die zurückgegebene `.tsv` direkt in den Ordner legen. Den Prüfbericht `yerushalmi/check/` nach dem Build ansehen.

**Hochladen (beide Wege):** Auf GitHub zu `reader/lehrhaus/translations/korban-haedah/<masechet>/` gehen, dann **Add file → Upload files**, die Dateien hineinziehen und **Commit changes** klicken.

## 8 · Qualitätssicherung

- **Automatisch bei jedem Build:**
  - Vollständigkeit je Datei, ID-Zuordnung,
  - Prüfsumme des Hebräischen,
  - erlaubte Auszeichnung, Stichwort fett,
  - Freigabe,
  - Pflicht-Erläuterung zum Tempel,
  - Prüfbericht.
- **Vor dem Hochladen** (Weg A): `make` lehnt jede unvollständige Portion ab.
- **Inhaltlich:**
  - `!ID`-Hinweise (deutsch) bei Lesarten, Abkürzungen mit mehreren Auflösungen, unsicheren Versstellen und Fremdwörtern.
  - In jeder Antwort steht die Liste „Zur Durchsicht“.
  - Stichproben sind besonders in Phase 1 sinnvoll: Reihenfolge der Avodot in Joma, Blutgaben in Pessachim 5, Maße.
- **Einheitlichkeit:** `mikdash-glossar.tsv` ist verbindlich. Neue Begriffe werden dort ergänzt, nicht im Text erfunden.
- **Kennzeichnung:**
  - KI-gestützte Übersetzung; der Übersetzer steht in jeder Datei (`translator`) und in der Quellenzeile.
  - Erläuterungen sind als solche ausgewiesen.
  - Eine menschliche Fachprüfung ist nicht vermerkt.

## 9 · Vergleich der ursprünglichen Vorbereitung vor dem Einbau (21.12.2026)

- **Builds:** Zwei vollständige Builds mit demselben Datum, einmal `main` @ `5c90fed`, einmal mit der Vorbereitung.
  - Alle **8.262** bisherigen Ausgabedateien sind **bytegleich**, darunter alle **5.425** HTML-Seiten, alle Lerndatensätze und alle Downloads.
  - Neu sind 389 Dateien, ausschließlich unter `yerushalmi/` sowie `assets/yerushalmi.css` und `.js`.
- **Tests:** Alle 68 Tests bestehen (50 bisherige, 18 neue).
- **Browser:** Chromium-Test der Seiten ohne Konsolenfehler, in EN und Parallel.
- **Bestehende Dateien:**
  - Keine Änderung an `site/`, den Bavli-Caches, Schekalim/Kinnim/Middot, Raschi, Pnei Moshe und Korban HaEdah zu Schekalim, Bartenura, Kollel, Chavruta und den Workflows.
  - `build.py` ist nur ergänzt.
- **Schutz vor Fehlern und Platzmangel:** Wirft der neue Teil einen Fehler oder käme die Website näher als 5 MB an `READER_BYTE_LIMIT`, entfernt der Build alle neuen Dateien wieder, meldet eine Warnung und veröffentlicht den Rest wie bisher.

## 10 · Integration am 21.12.2026

- Die Integration basiert auf `main` bei `f484c82`. Die Vorlagen-ZIPs bleiben außerhalb des Repositorys. Diese Integration erstellt keine Übersetzungen.
- Die bestätigte stehende Freigabe in `yerushalmi.json` gilt für beide Werke in den 21 neuen Traktaten. Schekalim behält seine eigenen Regeln. Die Freigabe regelt das Veröffentlichen eingereichter Texte. Die Beauftragung von Phase 4 bleibt offen.
- Das interne Limit beträgt 900 MB. Bei weniger als 5 MB Reserve entfällt der neue Bereich für diesen Build. Der bestehende Reader wird separat weiter geprüft.
- Der Build ergänzt die Hauptnavigation über `assets/site.js`, sobald der neue Bereich erfolgreich gebaut ist. Die bisherigen HTML-Dateien bleiben unverändert.
- Die Einstufung in Abschnitt 5 bleibt erhalten. In Makkot 3,2 und 3,3 gibt es nur Pnei Moshe. Die zwei Einführungen dafür sind in dessen Lieferung 043 vorgesehen. Die erste Phase für Korban HaEdah umfasst weiterhin 54 Lieferungen.
- Die Anzeige in den Jeruschalmi-Parallelen der Bavli-Lernseiten bleibt eine eigene, offene Entscheidung.

## 11 · Abnahme je Phase

- `yerushalmi.py check`: keine Probleme, keine zurückgehaltenen Kommentare, keine fehlenden Einführungen in der Phase.
- `yerushalmi/check/` nach dem Build ohne Einträge für die Lieferung.
- Fortschritt auf `yerushalmi/` und `yerushalmi/mikdash/` entspricht der Reihenfolge.
- Am Ende eines Traktats: `downloads/korban-haedah/<masechet>.zip` enthält alle Kommentare mit Englisch.
