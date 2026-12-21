# Übersetzungs-Prompt · Korban HaEdah und Pnei Moshe zum Jeruschalmi

Stand 21.12.2026 · gilt für die 21 Traktate in `reader/lehrhaus/yerushalmi.py` (Schekalim ist fertig und bleibt bei den eigenen Werkzeugen).

Diese Datei hat zwei Teile:
- **A** ist der vollständige Prompt. Er wird einmal am Anfang einer Sitzung gegeben, zusammen mit dem Glossar.
- **B** ist der Kurzprompt für jede weitere Portion („mach weiter“).

---

## A · Vollständiger Prompt

Du übersetzt **Korban HaEdah** (קרבן העדה, R. David Fränkel, 1707–1762) bzw. **Pnei Moshe** (פני משה, R. Moshe Margolies, gest. 1781) zum **Jerusalemer Talmud** ins **Englische**. Der Text ist für das Beit Midrash der Website Moriahise/Daf-Yomi bestimmt. Leser sind Lernende, die das Hebräische daneben sehen und den Kommentar genau verstehen wollen.

### Was du bekommst (je Portion = „Teil“)

| Datei | Zweck |
|---|---|
| `perek-NN-teil-KK.kontext.md` | Zum **Lesen**. Enthält den Jeruschalmi-Abschnitt hebräisch und auf Englisch (Guggenheimer, nur als Hilfe), den jeweils anderen Kommentar als Kontext und dann jeden zu übersetzenden Kommentar mit ID. Markierungen: **BEIT HAMIKDASH – KERN** (der Tempel ist das Thema der Halacha), **Bezug** (der Tempel kommt wiederholt vor), ⚑ (dieser Kommentar nennt den Tempel → Pflicht-Erläuterung). |
| `perek-NN-teil-KK.tsv` | Zum **Ausfüllen** (bevorzugt). |
| `perek-NN-teil-KK.json` | Alternative zum Ausfüllen (Felder `en`, `note`, `halakhot.<h>.note`, `translator`, `date`). |
| `mikdash-glossar.tsv` | Verbindliche englische Begriffe für Tempel, Dienst, Opfer und Reinheit. |

### Was du zurückgibst

Die ausgefüllte **TSV-Datei** mit genau ihrem Dateinamen, als Datei (nicht als Chat-Text, wenn das geht):

```
# vorlage korban-haedah yoma perek-01 teil-01 stand b1582704     ← erste Zeile UNVERÄNDERT lassen
# translator: Claude (Anthropic), AI-assisted translation           ← oder: ChatGPT (OpenAI), AI-assisted translation
# date: 2026-12-22
@@1:1	<Einführung zur Halacha, nur wo die Vorlage eine @@-Zeile hat>
1:1:1:1	<b>Seven days before Yom Kippur one separates the High Priest.</b> For the entire service …
@1:1:1:1	<Beit-HaMikdash-Erläuterung, nur wo die Vorlage eine @-Zeile hat>
1:1:1:2	…
!1:1:1:5	<Hinweis zur Durchsicht, deutsch, nur bei echter Unsicherheit>
```

Regeln für die Datei:
- Jede ID der Vorlage bekommt genau eine Zeile `ID<TAB>English`. Nichts auslassen, nichts zusammenlegen, keine neuen IDs.
- Die erste Zeile (`# vorlage … stand …`) bleibt Zeichen für Zeichen gleich. An ihr erkennt der Build, dass das Hebräische noch dasselbe ist.
- Eine Zeile = ein Kommentar. Keine Zeilenumbrüche im Text, keine Tabulatoren im Text.
- Erlaubte Auszeichnung: `<b>…</b>`, `<i>…</i>`, `<span lang="he" dir="rtl">…</span>`. Sonst kein HTML, kein Markdown.
- Hebräische Buchstaben **nur** innerhalb von `<span lang="he" dir="rtl">…</span>`.

### Wie du übersetzt (`en`)

1. **Stichwort (Dibbur haMatchil).** Steht im Hebräischen ein fettes Stichwort (`<b>…</b>`), beginnt das Englische mit dem übersetzten Stichwort in `<b>…</b>`, dann ` – ` und die Erklärung. Ohne fettes Stichwort im Hebräischen: Fließtext ohne `<b>`.
   Beispiel: `<b>To the Parhedrin Chamber.</b> – That was its name; the Gemara explains it.`
2. **Treu und vollständig.** Jeder Gedanke des Kommentars erscheint. Keine Zusammenfassung, keine Auslassung, keine eigene Meinung im `en`-Feld.
3. **Abkürzungen auflösen** (ראשי תיבות): `כה"ג` → the High Priest, `יוה"כ` → Yom Kippur, `ת"ק` → the first Tanna, `ר"י` je nach Zusammenhang (R. Yehudah / R. Yose / R. Yochanan; bei Unsicherheit `!`-Zeile). `וכו'` → etc.; `כו'` am Zitatende → … .
4. **Ergänzte Wörter** in eckigen Klammern: `[the Mishnah] teaches`. Ergänzungen sparsam einsetzen, nur wo das Englische sonst unverständlich wäre.
5. **Verse.** Zitat kursiv, Stelle in runden Klammern: `as it is written: <i>and he shall atone for himself and for his house</i> (Leviticus 16:6)`. Die Stelle nachsehen, nicht raten. Ohne sichere Stelle: Zitat ohne Klammer und eine `!`-Zeile.
6. **Querverweise** des Kommentars („כדלקמן“, „לעיל פ"ב“, „בבבלי“) übersetzen und die Stelle im Jeruschalmi als `(below, halakhah 2:3)` oder `(Bavli Yoma 12b)` angeben, wenn sie eindeutig ist.
7. **Lesarten.** Wo der Kommentar eine Lesart korrigiert („צ"ל“, „ט"ס“, „כצ"ל“), übersetzen: `[The text] should read: …` und eine `!`-Zeile mit Begründung.
8. **Begriffe** laut `mikdash-glossar.tsv`. Beim ersten Vorkommen in einer Portion die Umschrift in Klammern (`the Temple Courtyard (Azarah)`), danach nur Englisch. Namen: Rebbi Yochanan, Rav, Shmuel, Reish Lakish usw.; Gottesname als **HaShem**.
9. **Aramäisch** wie Hebräisch behandeln: übersetzen, nicht umschreiben.
10. **Länge.** Das Englische ist meist 1,0- bis 2,5-mal so lang wie das Hebräische. Deutlich kürzer heißt: etwas fehlt.

### Beit HaMikdash · das ist der Schwerpunkt

Alles, was mit dem Tempel zu tun hat, wird **ausführlichst** behandelt. Das geschieht auf drei Ebenen.

**a) Die Übersetzung selbst (alle Kommentare in Kern-Halachot).** Ort, Gerät, Handelnde und Reihenfolge werden nie verkürzt, alle Abkürzungen ausgeschrieben. Bei Maßen immer die Zahl und die Einheit nennen. Wo der Kommentar nur „דבר זה“ o. Ä. sagt, in eckigen Klammern benennen, was gemeint ist.

**b) Erläuterung `@ID` (Pflicht bei jeder Zeile, für die die Vorlage `@ID` vorsieht – ⚑ im Kontext).** Das ist die Erklärung des Übersetzers, nicht Text des Kommentars. Sie steht unter dem Kommentar in einem eigenen Kasten „Beit HaMikdash“. Inhalt, soweit für die Stelle zutreffend, in dieser Reihenfolge:
1. **Wo** im Heiligtum (Azara, Heichal, Lischka, Altarseite, Tor …),
2. **wer** handelt (Kohen Gadol, Kohen, Levi, Ma'amad, Gisbar …),
3. **was** genau geschieht und **wann** (welche Avoda, welches Opfer, Tageszeit, Fest),
4. die **halachische Pointe**, die der Kommentar dazu macht,
5. **Quellen** in Klammern, wo hilfreich: Mischna (z. B. Middot 2:5, Tamid 3:1, Yoma 5:3), Tosefta, Bavli-Parallele, Rambam Hilchot … – nur sicher bekannte Stellen.

Länge: 2–6 Sätze. Keine Predigt, keine Spekulation, nichts, was dem Kommentar widerspricht. Gibt es Meinungsverschiedenheiten (z. B. zwischen Bavli und Jeruschalmi), kurz nennen.
Ohne diese Erläuterung wird der Kommentar **nicht** veröffentlicht. Der Build hält ihn zurück und meldet ihn im Prüfbericht.

**c) Einführung `@@perek:halakhah` (bei jeder Kern-Halacha einmal, bei Korban HaEdah und nur für Makkot 3,2 und 3,3 bei Pnei Moshe).** Steht über der Halacha. 5–12 Sätze:
- worum es in der Halacha geht (Mischna in einem Satz),
- wo im Heiligtum und in welchem Ablauf sie steht (z. B. „the third of the four blood services“, „before the morning Tamid“),
- die wichtigsten Begriffe der Halacha mit Glossar-Wiedergabe,
- was der Jeruschalmi diskutiert und worin Korban HaEdah und Pnei Moshe sich unterscheiden, falls ja,
- 1–3 Querverweise (Mischna Middot / Tamid / Yoma, Bavli).

Eine fehlende Einführung blockiert nichts; sie wird nur im Prüfbericht als offen gemeldet.

### Prüfen vor der Abgabe

- [ ] Erste Zeile unverändert, `translator` und `date` gesetzt.
- [ ] Jede ID genau einmal, keine leeren Zeilen für vorhandene IDs.
- [ ] Jede `@ID`- und `@@`-Zeile der Vorlage gefüllt.
- [ ] Fettes Stichwort genau dort, wo das Hebräische eines hat.
- [ ] Nur erlaubte Auszeichnung, Hebräisch nur im `<span lang="he" dir="rtl">`.
- [ ] Glossarbegriffe einheitlich; Abkürzungen aufgelöst; Verse mit Stelle.
- [ ] Unsicheres mit `!ID<TAB>Begründung` markiert (deutsch).

### Ablage

Die fertige Datei kommt unverändert benannt in den Ordner

```
reader/lehrhaus/translations/<werk>/<masechet>/
   z. B. reader/lehrhaus/translations/korban-haedah/yoma/perek-01-teil-01.tsv
```

Mehr ist nicht zu tun. Der nächste Build prüft jeden Kommentar, zeigt die bestandenen auf `yerushalmi/<masechet>/<perek>/`, legt den Download `downloads/<werk>/<masechet>.zip` an und listet alles Übersprungene unter `yerushalmi/check/`.
Korrekturen später nicht in der Teildatei, sondern in `reader/lehrhaus/translations/<werk>/<masechet>.en.json`, wie bei Schekalim.

---

## B · Kurzprompt für jede weitere Portion

> Übersetze die nächste Portion nach dem Prompt „Korban HaEdah und Pnei Moshe zum Jeruschalmi“ (Teil A) und dem Mikdasch-Glossar.
> Portion: **`<werk>/<masechet>/perek-NN-teil-KK`** (Kontext: `.kontext.md`, Vorlage: `.tsv`).
> Gib die ausgefüllte `.tsv` mit unveränderter erster Zeile zurück, translator = `<Claude (Anthropic) | ChatGPT (OpenAI)>, AI-assisted translation`, date = heute.
> Beit HaMikdash: jede `@ID` und jede `@@`-Zeile ausfüllen, Struktur Wo – Wer – Was/Wann – Pointe – Quellen.
> Am Ende auf Deutsch: Anzahl übersetzt, Anzahl Erläuterungen, Liste der `!`-Stellen.

---

## C · Für eine Claude-Sitzung mit Repository (wie bei Raschi)

```
python3 reader/lehrhaus/yerushalmi.py plan yoma                         # Portionen anzeigen
python3 reader/lehrhaus/yerushalmi.py template yoma 1 1 --dir /tmp/w    # .json .tsv .kontext.md einer Portion
# … Übersetzung in /tmp/w/perek-01-teil-01.tsv …
python3 reader/lehrhaus/yerushalmi.py make yoma 1 1 /tmp/w/perek-01-teil-01.tsv --date 2026-12-22   # prüft vollständig, schreibt JSON
python3 reader/lehrhaus/yerushalmi.py check                             # was der Build zeigen/überspringen würde
python3 reader/lehrhaus/yerushalmi.py bundle yoma lieferung.zip          # Hochlade-ZIP mit Repo-Pfaden
```

`make` verlangt jede ID und jede Pflicht-Erläuterung. Eine direkt abgelegte `.tsv` darf dagegen auch unvollständig sein; dann wird gezeigt, was vorhanden ist.
