# Geführtes Lernen · „Begin learning · בואו נלמד“

Auf den veröffentlichten Shiur-Seiten steht „Begin learning“ oben bei „Source sheet“ und über der Leitfrage. Ohne JavaScript bleiben die Buttons verborgen. Die Seite `…/shiur/<id>/#lehrhaus` öffnet das Lernen direkt.

## Ablauf

1. **Auswahl:** ganzer Daf, Amud A, Amud B oder nur Chazara (Schiur-Abschnitte, Tabellen, Wiederholungsfragen). Dazu der Lehrer und die Optionen (Vorlesen, automatisch weiter, Jeruschalmi, Kollel-Material). „Weiter, wo ihr aufgehört habt“ und „Den zuletzt gelernten Daf öffnen“ erscheinen, sobald es einen Lernstand gibt.
2. **Beginn:** Begrüßung, dann das Gebet beim Eintritt ins Lehrhaus (Berachot 28b) und die Leitfrage des Schiurs.
3. **Gemara Abschnitt für Abschnitt:**
   - Die Abschnitte des Schiurs werden automatisch der passenden Gemara-Stelle zugeordnet (Wortvergleich, Reihenfolge bleibt erhalten) und dort als Überblick eingeleitet.
   - Der Lehrer kündigt jeden Gemara-Abschnitt passend an: Mischna, Kuschja, Teruz, Baraita, Ma'ase, Raja, Einwand. Die Art erkennt er am Anfang des Textes.
   - Soweit vorhanden, folgen Raschi (bzw. Raschbam) und Tosafot. Das Stichwort (Dibbur haMatchil) wird in der Gemara markiert. Wenn Tosafot sich auf Raschi beziehen („הקונטרס“), stellt der Lehrer das als Gespräch vor.
   - Bei vorhandener Parallelstelle folgt der Jeruschalmi auf dieselbe Mischna mit Pnei Moshe. Tamid verwendet die Gemara und das verfügbare Kollel-Material.
   - Die Kollel-Insights und -Tabellen erscheinen an der Gemara-Stelle, zu der sie gehören.
4. **Am Ende:**
   - Zusammenfassung und Rückkehr zur Leitfrage
   - Wiederholungsfragen des Kollel („ידעתי ✓“ setzt dasselbe Häkchen wie im Kollel-Panel; „Zeig mir, wo“ springt zur Gemara-Stelle, die die Frage beantwortet)
   - Notizen, Hinweise zum Weiterlernen und der Dank an den Kollel mit Widmung
   - beim letzten Daf einer Masechet das Hadran, dann die Hodaah beim Verlassen des Lehrhauses
   - danach „Nächster Daf“

**Eingreifen:** Lernende können jederzeit
- ein Wort der Gemara antippen (der Lehrer sagt, wer dazu etwas sagt),
- einen Kommentar-Chip antippen,
- eine Frage stellen („Ask the teacher“; gesucht wird in Gemara, Raschi, Tosafot, Jeruschalmi, Insights und Schiur, auch mit Stellenangabe wie `18a:3` oder `יח: ג`),
- eine Notiz speichern, zu einem Abschnitt springen oder etwas wiederholen lassen.

Ein Klick auf „Kollel Iyun Hadaf · Insights“ schließt das Lernen und öffnet das Kollel-Panel genau an dieser Stelle.

**Fünf Lehrer:**

| Lehrer | Art |
|---|---|
| Chavruta | fragt mit |
| Rav | erklärt, Raschi an jeder Stelle |
| Rosch Jeschiwa | Kuschjot, Tosafot, Vergleiche |
| Talmid Chacham | Wortlaut, Jeruschalmi, Pnei Moshe, Tabellen |
| Jo'ez | was der Daf für das eigene Leben sagt |

Die Rolle bestimmt Ton und Häufigkeit der Fragen und wie oft Raschi, Tosafot und Jeruschalmi von selbst zu Wort kommen. Alle anderen bleiben als Chips erreichbar.

**Immer verschieden, aber ähnlich:** Jeder Satz hat mehrere englische und hebräische Fassungen (`reader/learn/assets/learn-voices.js`). Ein Zufallsgenerator mit Startwert aus Daf, Einheit, Datum und Rolle wählt Fassungen und Kommentare aus und wiederholt dieselbe Formulierung nicht sofort.

**Vorlesen** nutzt die Sprachausgabe des Browsers: Englisch und Hebräisch, Tempo einstellbar, auf Wunsch automatisch weiter. Ob es eine hebräische Stimme gibt, hängt vom Gerät ab. Der Gottesname wird „HaSchem“ gelesen, „גמ׳/מתני׳“ als „Gemara/Matnitin“.

**Speicherung.** Einstellungen, Fortschritt, erledigte Einheiten (✓), Notizen und Fragen bleiben im Browser (`localStorage`, Schlüssel `dafyomi.lehrhaus`). Unter „Learning backup“ lassen sie sich als JSON sichern und wiederherstellen. Der Import prüft die Datei zuerst und ersetzt nach Bestätigung den gespeicherten Lehrhaus-Stand.

## Schekalim, Kinnim und Middot

Im **Chavruta-Modus** lest ihr abwechselnd vor, formuliert den Fall und prüft eure Erklärung anhand der Kommentare. **Bekiut** zeigt dieselben Texte in kürzerer Folge und lässt die Übung eingeklappt. Quellenverweise nutzen Kapitel und Halacha bzw. Kapitel und Mischna, unabhängig von der Daf-Zählung. Geteilte Passagen behalten den Wortlaut ihres Quellenblatts. Eine Übersetzung des ganzen Sefaria-Abschnitts ist bei geteilten Passagen eigens gekennzeichnet.

- **Schekalim 2–22.** Lernt den Jeruschalmi direkt, mit Penei Moshe und Korban HaEdah. Die Aufgaben verfolgen Termine, Zuständigkeiten und Geldflüsse, etwa die öffentlichen Maßnahmen am 1. und 15. Adar. [Jerusalem Talmud Shekalim 1:1](https://www.sefaria.org/Jerusalem_Talmud_Shekalim.1.1)
- **Kinnim 23–25.** Lernt die Mischna mit Bartenura und Rambam. Falltabellen machen sichtbar, wem die Vögel gehören, wie sie zugeordnet sind und wie viele im jeweiligen Mischna-Fall gültig bleiben. [Mischna Kinnim 2:2](https://www.sefaria.org/Mishnah_Kinnim.2.2)
- **Middot 34–37.** Lernt die Mischna mit Bartenura und Rambam. Ein schematischer Torplan und Aufgaben zu Grundrissen, Himmelsrichtungen und Maßketten helfen, die Angaben der Mischna nachzuzeichnen. [Mischna Middot 1:3](https://www.sefaria.org/Mishnah_Middot.1.3)

## Daten

| Was | Woher | Lizenz | Gespeichert |
|---|---|---|---|
| Gemara hebräisch (vokalisiert) | schon auf jedem Quellenblatt | wie dort angegeben | nicht doppelt |
| Gemara englisch | Sefaria-Export, *William Davidson Edition – English* (Koren/Steinsaltz) | CC-BY-NC | `reader/talmud/data/<masechet>.json.gz` |
| Raschi, Tosafot, Raschbam | Sefaria-Export, *Vilna Edition* | gemeinfrei | ebenda |
| Jeruschalmi zur Mischna (Anfang der Sugja, 3 Abschnitte) | Sefaria-API, Guggenheimer-Ausgabe hebr./engl. | CC-BY | ebenda |
| Pnei Moshe dazu | Sefaria-API, Piotrków 1898–1900 | gemeinfrei | ebenda |
| Schekalim | Sefaria-API, Guggenheimer auf Englisch, Penei Moshe und Korban HaEdah Piotrków 1898–1900 | CC-BY bzw. gemeinfrei | `reader/talmud/special/shekalim.json.gz` |
| Kinnim und Middot | Sefaria-API, *Mishnah Yomit* von Joshua Kulp, Bartenura *On Your Way* und Rambam *Vilna Edition* | CC-BY bzw. gemeinfrei | `reader/talmud/special/<masechet>.json.gz` |
| Leitfrage, Schiur-Abschnitte, Kollel-Insights, טבלאות, חידון | aus der Shiur-Seite selbst | wie dort | – |

Die Zuordnung Gemara → Mischna nutzt Sefarias Verknüpfungen vom Typ „mishnah in talmud“, die Zuordnung Mischna → Jeruschalmi-Halacha deren Verknüpfungen zum Jerusalem Talmud. Raschi und Tosafot liegen bei Sefaria Segment für Segment neben der Gemara; die Zeilen des Quellenblatts entsprechen denselben Segmenten.

Der Build (`reader/learn_pages.py`, aufgerufen aus `reader/build.py`) liest nur diesen Cache und schreibt pro Daf `data/learn/<shiur>.json.gz` (im Schnitt rund 12 KB). Der Browser entpackt die Datei selbst, falls GitHub Pages sie nicht schon entpackt liefert. Dafür braucht er `DecompressionStream`, den alle aktuellen Browser haben. Shiur-Seiten ohne Daten oder mit ungewöhnlichem Aufbau bleiben unverändert.

## Befehle

```
python reader/talmud.py status                 # Abdeckung aller Masechtot
python reader/talmud.py fetch arakhin          # eine oder mehrere Masechtot neu laden
python reader/talmud.py fetch current          # laufende und nächste Masechet
python reader/talmud.py fetch all
python reader/talmud_special.py               # Schekalim, Kinnim und Middot aktualisieren
python -m unittest discover -s reader -p 'test_*.py' -q
```

Der Export-Teil (Gemara, Raschi, Tosafot) dauert pro Masechet Sekunden. Der Jeruschalmi braucht einige Abfragen pro Mischna, eine große Masechet also einige Minuten.
