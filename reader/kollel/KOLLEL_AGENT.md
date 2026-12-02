# Anweisung: Kollel-Iyun-Hadaf-Material pro Masechet abarbeiten

Auslöser sind Prompts wie „Lade die Insights für Temura“, „Arbeite Keritot ab“, „Hol die laufende Masechet“ oder „Aktualisiere Arakhin 15“. Lies diese Anweisung ganz, bevor du lädst.

## 1. Was geladen wird

| Baustein | Sprache | Quelle (dafyomi.co.il) | Im Reader |
|---|---|---|---|
| Insights into the Daily Daf | EN | `<ordner>/insites/<kürzel>-dt-NNN.htm` | Reiter „Insights“, Einträge im Inhaltsverzeichnis |
| טבלאות בעברית | HE | `<ordner>/hebcharts/<kürzel>-tl-NNN.htm` | Reiter „טבלאות“ |
| חידונים על הדף | HE | `<ordner>/chidon/<kürzel>-cd-alla.htm` (eine Seite pro Masechet, Anker `#dN`) | Reiter „חידון“ mit ✓-Selbstkontrolle |
| יוסף דעת | HE | `<ordner>/yosefdas/<xxxx>-yd-NNN.pdf` | nur Link (PDF wird nicht kopiert) |

Ordner und Kürzel **nicht raten**: `reader/kollel.py` liest sie aus der Linkseite der Kollel-Website (`new_daflinks.php?gid=…`) und speichert sie im Cache unter `templates`.

## 2. Wo es gespeichert wird

`reader/kollel/data/<masechet>.json` — ein Eintrag pro Daf, mit Abrufdatum, Quell-URL und SHA-256 der Originalseite. Bereits vorhandene Dafim werden **nicht** erneut geladen. Der Website-Build (`reader/build.py`) liest nur diesen Cache und ruft dafyomi.co.il nie auf.

Masechet-IDs sind die Reader-IDs aus `reader/data/tractates.json`: `berakhot shabbat eruvin pesachim shekalim yoma sukkah beitzah rosh-hashanah taanit megillah moed-katan chagigah yevamot ketubot nedarim nazir sotah gittin kiddushin bava-kamma bava-metzia bava-batra sanhedrin makkot shevuot avodah-zarah horayot zevachim menachot chullin bekhorot arakhin temurah keritot meilah tamid middot kinnim niddah`

Umgangsnamen zuordnen: Erchin/Arachin → `arakhin`, Temura → `temurah`, Kerisus/Kritot → `keritot`, Bechoros → `bekhorot`, Nidah → `niddah`, Chulin → `chullin`, Me'ilah → `meilah` usw.

## 3. Befehle

```
python reader/kollel.py status                      # Abdeckung aller Masechtot
python reader/kollel.py fetch temurah               # ganze Masechet, setzt nach Abbruch fort
python reader/kollel.py fetch arakhin --daf 15      # einzelner Daf (mehrfach angebbar)
python reader/kollel.py fetch current               # heutige + innerhalb von 3 Wochen beginnende Masechet
python reader/kollel.py fetch keritot --refresh     # vorhandene Dafim neu laden
```

Ohne Netz aus der Shell: GitHub-Workflow **„Kollel Iyun Hadaf cache“** → *Run workflow* → Feld `masechtot` (z. B. `temurah keritot`, `current`, `all`). Er committet den Cache und startet danach den Publish-Workflow. Sonntags läuft er automatisch mit `current`.

## 4. Vorgehen bei einem Prompt

1. Masechet(en) auf Reader-IDs abbilden; bei Unklarheit `status` zeigen.
2. `fetch` ausführen (Abstand 1,2 s zwischen Anfragen, nichts parallelisieren).
3. `status` zeigen und Auffälligkeiten melden: Dafim ohne Insights, Kinnim/Middot ohne Gemara-Material, 404-Seiten.
4. Stichprobe: einen Daf im Build öffnen (`python reader/build.py`, dann `_site/shiur/<id>/`).
5. Ergebnis melden: welche Masechet, wie viele Dafim mit Insights / טבלאות / חידון, Größe der JSON-Datei.

## 5. Rechte und Zuschreibung

Kollel Iyun Hadaf erlaubt Ausdruck und Weitergabe, solange Kopf- und Fußzeile des Kollel mitgehen. Der Reader zeigt deshalb bei jedem Daf: Kollel-Name, Rosh Kollel, Kontakt, die Widmung des Daf und den Link zur Originalseite. Diese Angaben nie entfernen. Bilder aus den טבלאות werden nicht kopiert, sondern verlinkt.
