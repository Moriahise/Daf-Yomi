# Übersetzungsfahrplan · Raschi, Bartenura, Pnei Moshe, Korban HaEdah

Stand 2026-12-22 · erzeugt mit `python3 reader/lehrhaus/fahrplan.py` aus Kalender, lokalen Texten und den Übersetzungsordnern im Repository. Bei jedem Aufruf neu, also immer mit dem aktuellen Stand.

## Regeln

1. **Takt:** Daf Yomi und Buchreihe *Ilan Chai* (ein Band je Wochenabschnitt, Woche Sonntag–Schabbat). Zählung ab **Bekhorot 30 = Band Lech Lecha 5787** (Noach 5787 endete mit Bekhorot 29).
2. **Synchron:** Eine Masechet wird mit **allen** Übersetzungen abgeschlossen, bevor die nächste beginnt.
3. **Innerhalb einer Masechet:** Kapitel in der Reihenfolge, in der der Daf Yomi sie erreicht; je Kapitel Raschi → Bartenura → Pnei Moshe → Korban HaEdah.
4. **Welche Werke:** Raschi zum Bavli; Bartenura dort, wo das Lehrhaus die Mischna ohne Gemara-Kommentar zeigt (Kinnim, Middot, neu Tamid); Pnei Moshe und Korban HaEdah zum Jeruschalmi derselben Masechet (Korban HaEdah gibt es nur zu Moed, Naschim, Sanhedrin, Schewuot, Makkot).
5. **Beit HaMikdasch:** Die Behandlung bleibt wie im Prompt (Pflicht-Erläuterungen, Einführungen zu Kern-Halachot); nur die Reihenfolge folgt jetzt dem Daf Yomi statt dem Tempel-Schwerpunkt.
6. **Sefaria zuerst:** Vorhandenes Englisch bei Sefaria bleibt (Raschi-Community, Bartenura Alpert); übersetzt wird nur, was fehlt.

## Stand

- Offen insgesamt: **163.400** Kommentare in 355 Lieferungen (je höchstens 600 Kommentare bzw. 6 Teile).
- Aktuelle Masechet: **Niddah** (נדה), Zyklus 14, Daf Yomi 2027-03-28 bis 2027-06-07.
- Nötiges Durchschnittstempo, damit jeder Band rechtzeitig vollständig ist: **462 Kommentare je Band** (engste Stelle bis Shabbat Pesach 5791).

## Masechtot in Reihenfolge

| # | Zyklus | Masechet | Daf Yomi | Raschi | Bartenura | Pnei Moshe | Korban HaEdah | offen | Stand |
|---:|---:|---|---|---|---|---|---|---:|---|
| 1 | 14 | Bekhorot | 2026-10-18 – 2026-11-18 | ✓ fertig | – | – | – | 0 | ✓ |
| 2 | 14 | Arakhin | 2026-11-19 – 2026-12-21 | ✓ fertig | – | – | – | 0 | ✓ |
| 3 | 14 | Temurah | 2026-12-22 – 2027-01-23 | ✓ fertig | – | – | – | 0 | ✓ |
| 4 | 14 | Keritot | 2027-01-24 – 2027-02-19 | ✓ fertig | – | – | – | 0 | ✓ |
| 5 | 14 | Meilah | 2027-02-20 – 2027-03-12 | ✓ fertig | – | – | – | 0 | ✓ |
| 6 | 14 | Kinnim | 2027-03-13 – 2027-03-15 | – | ✓ fertig | – | – | 0 | ✓ |
| 7 | 14 | Tamid | 2027-03-16 – 2027-03-23 | – | ✓ fertig | – | – | 0 | ✓ |
| 8 | 14 | Middot | 2027-03-24 – 2027-03-27 | – | ✓ fertig | – | – | 0 | ✓ |
| 9 | 14 | Niddah | 2027-03-28 – 2027-06-07 | ✓ fertig | – | 600 offen · Text anlegen | – | 600 | **jetzt** |
| 10 | 15 | Berakhot | 2027-06-08 – 2027-08-09 | ✓ fertig | – | 2.066 offen · Text anlegen | – | 2.066 |  |
| 11 | 15 | Shabbat | 2027-08-10 – 2028-01-12 | ✓ fertig | – | 0 / 3.446 | 0 / 4.957 | 8.403 |  |
| 12 | 15 | Eruvin | 2028-01-13 – 2028-04-25 | ✓ fertig | – | 0 / 1.945 | 0 / 2.714 | 4.659 |  |
| 13 | 15 | Pesachim | 2028-04-26 – 2028-08-23 | ✓ fertig | – | 0 / 2.311 | 0 / 3.177 | 5.488 |  |
| 14 | 15 | Shekalim | 2028-08-24 – 2028-09-13 | – | – | ✓ fertig | ✓ fertig | 0 | ✓ |
| 15 | 15 | Yoma | 2028-09-14 – 2028-12-09 | ✓ fertig | – | 0 / 1.494 | 0 / 1.966 | 3.460 |  |
| 16 | 15 | Sukkah | 2028-12-10 – 2029-02-02 | 201 / 2.559 | – | 0 / 776 | 0 / 1.202 | 4.336 |  |
| 17 | 15 | Beitzah | 2029-02-03 – 2029-03-13 | 0 / 2.050 | – | 0 / 781 | 0 / 1.107 | 3.938 |  |
| 18 | 15 | Rosh Hashanah | 2029-03-14 – 2029-04-16 | 0 / 1.245 | – | 0 / 669 | 0 / 962 | 2.876 |  |
| 19 | 15 | Taanit | 2029-04-17 – 2029-05-16 | 0 / 1.528 | – | 0 / 807 | 0 / 1.425 | 3.760 |  |
| 20 | 15 | Megillah | 2029-05-17 – 2029-06-16 | 0 / 1.124 | – | 0 / 1.050 | 0 / 1.664 | 3.838 |  |
| 21 | 15 | Moed Katan | 2029-06-17 – 2029-07-14 | 0 / 1.358 | – | 0 / 640 | 0 / 997 | 2.995 |  |
| 22 | 15 | Chagigah | 2029-07-15 – 2029-08-09 | 0 / 921 | – | 0 / 581 | 0 / 1.066 | 2.568 |  |
| 23 | 15 | Yevamot | 2029-08-10 – 2029-12-08 | 0 / 5.074 | – | 0 / 3.762 | 0 / 3.629 | 12.465 |  |
| 24 | 15 | Ketubot | 2029-12-09 – 2030-03-29 | 0 / 4.860 | – | 0 / 2.894 | 0 / 3.294 | 11.048 |  |
| 25 | 15 | Nedarim | 2030-03-30 – 2030-06-27 | 0 / 2.529 | – | 0 / 1.520 | 0 / 1.709 | 5.758 |  |
| 26 | 15 | Nazir | 2030-06-28 – 2030-08-31 | 0 / 1.729 | – | 0 / 1.721 | 0 / 1.790 | 5.240 |  |
| 27 | 15 | Sotah | 2030-09-01 – 2030-10-18 | 0 / 2.235 | – | 0 / 2.139 | 0 / 2.341 | 6.715 |  |
| 28 | 15 | Gittin | 2030-10-19 – 2031-01-15 | 0 / 4.485 | – | 0 / 1.999 | 0 / 2.116 | 8.600 |  |
| 29 | 15 | Kiddushin | 2031-01-16 – 2031-04-06 | 0 / 3.604 | – | 0 / 1.562 | 0 / 2.300 | 7.466 |  |
| 30 | 15 | Bava Kamma | 2031-04-07 – 2031-08-02 | 0 / 4.462 | – | 1.537 offen · Text anlegen | – | 5.999 |  |
| 31 | 15 | Bava Metzia | 2031-08-03 – 2031-11-28 | 0 / 5.633 | – | 1.402 offen · Text anlegen | – | 7.035 |  |
| 32 | 15 | Bava Batra | 2031-11-29 – 2032-05-21 | 0 / 1.104 | – | 1.495 offen · Text anlegen | – | 2.599 |  |
| 33 | 15 | Sanhedrin | 2032-05-22 – 2032-09-10 | 0 / 6.098 | – | 0 / 2.480 | 0 / 3.153 | 11.731 |  |
| 34 | 15 | Makkot | 2032-09-11 – 2032-10-03 | 0 / 806 | – | 0 / 334 | 0 / 307 | 1.447 |  |
| 35 | 15 | Shevuot | 2032-10-04 – 2032-11-20 | 0 / 1.785 | – | 0 / 1.494 | 0 / 1.032 | 4.311 |  |
| 36 | 15 | Avodah Zarah | 2032-11-21 – 2033-02-03 | 0 / 3.140 | – | 1.720 offen · Text anlegen | – | 4.860 |  |
| 37 | 15 | Horayot | 2033-02-04 – 2033-02-16 | 0 / 672 | – | 706 offen · Text anlegen | – | 1.378 |  |
| 38 | 15 | Zevachim | 2033-02-17 – 2033-06-15 | 0 / 5.395 | – | – | – | 5.395 |  |
| 39 | 15 | Menachot | 2033-06-16 – 2033-10-02 | 0 / 4.988 | – | – | – | 4.988 |  |
| 40 | 15 | Chullin | 2033-10-03 – 2034-02-20 | 0 / 7.378 | – | – | – | 7.378 |  |
| 41 | 15 | Bekhorot | 2034-02-21 – 2034-04-21 | – | – | – | – | 0 | ✓ (in Zyklus 14 erledigt) |
| 42 | 15 | Arakhin | 2034-04-22 – 2034-05-24 | – | – | – | – | 0 | ✓ (in Zyklus 14 erledigt) |
| 43 | 15 | Temurah | 2034-05-25 – 2034-06-26 | – | – | – | – | 0 | ✓ (in Zyklus 14 erledigt) |
| 44 | 15 | Keritot | 2034-06-27 – 2034-07-23 | – | – | – | – | 0 | ✓ (in Zyklus 14 erledigt) |
| 45 | 15 | Meilah | 2034-07-24 – 2034-08-13 | – | – | – | – | 0 | ✓ (in Zyklus 14 erledigt) |
| 46 | 15 | Kinnim | 2034-08-14 – 2034-08-16 | – | ✓ fertig | – | – | 0 | ✓ (in Zyklus 14 erledigt) |
| 47 | 15 | Tamid | 2034-08-17 – 2034-08-24 | – | ✓ fertig | – | – | 0 | ✓ (in Zyklus 14 erledigt) |
| 48 | 15 | Middot | 2034-08-25 – 2034-08-28 | – | ✓ fertig | – | – | 0 | ✓ (in Zyklus 14 erledigt) |
| 49 | 15 | Niddah | 2034-08-29 – 2034-11-08 | – | – | – | – | 0 | ✓ (in Zyklus 14 erledigt) |

## Lieferungen

„mach weiter“ = nächste Zeile. Teile mit Dateinamen stehen in `fahrplan.json`.

| Lief. | Masechet | Werk | Teile | Kommentare | fällig ab Daf |
|---:|---|---|---|---:|---|
| 001 | Niddah | Pnei Moshe | Pnei Moshe ganzer Jeruschalmi (Text zuerst lokal anlegen) | 600 | Niddah 2 |
| 002 | Berakhot | Pnei Moshe | Pnei Moshe ganzer Jeruschalmi (Text zuerst lokal anlegen) | 2.066 | Berakhot 2 |
| 003 | Shabbat | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4; Pnei Moshe Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 1 | 549 | Shabbat 2 |
| 004 | Shabbat | Korban HaEdah | Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 6; Korban HaEdah Perek 1 Teil 7 | 531 | Shabbat 2 |
| 005 | Shabbat | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 8; Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2 | 516 | Shabbat 2 |
| 006 | Shabbat | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 4; Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Pnei Moshe Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 1 | 538 | Shabbat 20 |
| 007 | Shabbat | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 4; Pnei Moshe Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2 | 527 | Shabbat 36 |
| 008 | Shabbat | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 2; Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2; Pnei Moshe Perek 6 Teil 3 | 523 | Shabbat 51 |
| 009 | Shabbat | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 3; Korban HaEdah Perek 6 Teil 4; Korban HaEdah Perek 6 Teil 5; Pnei Moshe Perek 7 Teil 1 | 563 | Shabbat 57 |
| 010 | Shabbat | Pnei Moshe | Pnei Moshe Perek 7 Teil 2; Pnei Moshe Perek 7 Teil 3; Pnei Moshe Perek 7 Teil 4; Pnei Moshe Perek 7 Teil 5; Pnei Moshe Perek 7 Teil 6; Pnei Moshe Perek 7 Teil 7 | 382 | Shabbat 67 |
| 011 | Shabbat | Korban HaEdah | Korban HaEdah Perek 7 Teil 1; Korban HaEdah Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 3; Korban HaEdah Perek 7 Teil 4; Korban HaEdah Perek 7 Teil 5; Korban HaEdah Perek 7 Teil 6 | 400 | Shabbat 67 |
| 012 | Shabbat | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 7 Teil 7; Korban HaEdah Perek 7 Teil 8; Korban HaEdah Perek 7 Teil 9; Korban HaEdah Perek 7 Teil 10; Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2 | 453 | Shabbat 67 |
| 013 | Shabbat | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 8 Teil 1; Korban HaEdah Perek 8 Teil 2; Pnei Moshe Perek 9 Teil 1; Pnei Moshe Perek 9 Teil 2; Korban HaEdah Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 2 | 539 | Shabbat 76 |
| 014 | Shabbat | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 9 Teil 3; Pnei Moshe Perek 10 Teil 1; Korban HaEdah Perek 10 Teil 1; Korban HaEdah Perek 10 Teil 2; Pnei Moshe Perek 11 Teil 1; Korban HaEdah Perek 11 Teil 1 | 457 | Shabbat 82 |
| 015 | Shabbat | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 11 Teil 2; Pnei Moshe Perek 12 Teil 1; Pnei Moshe Perek 12 Teil 2; Korban HaEdah Perek 12 Teil 1; Korban HaEdah Perek 12 Teil 2; Korban HaEdah Perek 12 Teil 3 | 381 | Shabbat 96 |
| 016 | Shabbat | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 13 Teil 1; Korban HaEdah Perek 13 Teil 1; Korban HaEdah Perek 13 Teil 2; Pnei Moshe Perek 14 Teil 1; Pnei Moshe Perek 14 Teil 2; Korban HaEdah Perek 14 Teil 1 | 486 | Shabbat 105 |
| 017 | Shabbat | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 14 Teil 2; Pnei Moshe Perek 15 Teil 1; Korban HaEdah Perek 15 Teil 1; Pnei Moshe Perek 16 Teil 1; Korban HaEdah Perek 16 Teil 1; Korban HaEdah Perek 16 Teil 2 | 562 | Shabbat 107 |
| 018 | Shabbat | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 17 Teil 1; Korban HaEdah Perek 17 Teil 1; Korban HaEdah Perek 17 Teil 2; Pnei Moshe Perek 18 Teil 1; Korban HaEdah Perek 18 Teil 1; Pnei Moshe Perek 19 Teil 1 | 517 | Shabbat 122 |
| 019 | Shabbat | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 19 Teil 2; Korban HaEdah Perek 19 Teil 1; Korban HaEdah Perek 19 Teil 2; Pnei Moshe Perek 20 Teil 1; Korban HaEdah Perek 20 Teil 1; Pnei Moshe Perek 21 Teil 1 | 401 | Shabbat 130 |
| 020 | Shabbat | Pnei Moshe | Pnei Moshe Perek 22 Teil 1; Pnei Moshe Perek 23 Teil 1; Pnei Moshe Perek 24 Teil 1 | 78 | Shabbat 137 |
| 021 | Eruvin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2 | 507 | Eruvin 2 |
| 022 | Eruvin | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 6; Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2 | 521 | Eruvin 2 |
| 023 | Eruvin | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Pnei Moshe Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 1 | 525 | Eruvin 17 |
| 024 | Eruvin | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 4; Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 1 | 513 | Eruvin 26 |
| 025 | Eruvin | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 4 Teil 2; Pnei Moshe Perek 5 Teil 1; Pnei Moshe Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 3 | 519 | Eruvin 41 |
| 026 | Eruvin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 3 | 517 | Eruvin 61 |
| 027 | Eruvin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 7 Teil 1; Pnei Moshe Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 1; Korban HaEdah Perek 7 Teil 2; Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2 | 544 | Eruvin 76 |
| 028 | Eruvin | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 8 Teil 1; Korban HaEdah Perek 8 Teil 2; Korban HaEdah Perek 8 Teil 3; Pnei Moshe Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 2 | 457 | Eruvin 82 |
| 029 | Eruvin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 10 Teil 1; Pnei Moshe Perek 10 Teil 2; Pnei Moshe Perek 10 Teil 3; Korban HaEdah Perek 10 Teil 1; Korban HaEdah Perek 10 Teil 2; Korban HaEdah Perek 10 Teil 3 | 490 | Eruvin 95 |
| 030 | Eruvin | Korban HaEdah | Korban HaEdah Perek 10 Teil 4 | 66 | Eruvin 95 |
| 031 | Pesachim | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3 | 546 | Pesachim 2 |
| 032 | Pesachim | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5; Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Pnei Moshe Perek 2 Teil 4 | 408 | Pesachim 2 |
| 033 | Pesachim | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 4; Korban HaEdah Perek 2 Teil 5; Pnei Moshe Perek 3 Teil 1 | 525 | Pesachim 21 |
| 034 | Pesachim | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2 | 518 | Pesachim 42 |
| 035 | Pesachim | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3; Pnei Moshe Perek 5 Teil 1; Pnei Moshe Perek 5 Teil 2; Pnei Moshe Perek 5 Teil 3 | 444 | Pesachim 50 |
| 036 | Pesachim | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 5 Teil 4; Pnei Moshe Perek 5 Teil 5; Pnei Moshe Perek 5 Teil 6; Korban HaEdah Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 3 | 267 | Pesachim 58 |
| 037 | Pesachim | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 5 Teil 4; Korban HaEdah Perek 5 Teil 5; Korban HaEdah Perek 5 Teil 6; Korban HaEdah Perek 5 Teil 7; Korban HaEdah Perek 5 Teil 8; Pnei Moshe Perek 6 Teil 1 | 264 | Pesachim 58 |
| 038 | Pesachim | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 6 Teil 2; Pnei Moshe Perek 6 Teil 3; Pnei Moshe Perek 6 Teil 4; Pnei Moshe Perek 6 Teil 5; Korban HaEdah Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 2 | 219 | Pesachim 65 |
| 039 | Pesachim | Korban HaEdah | Korban HaEdah Perek 6 Teil 3; Korban HaEdah Perek 6 Teil 4; Korban HaEdah Perek 6 Teil 5; Korban HaEdah Perek 6 Teil 6; Korban HaEdah Perek 6 Teil 7; Korban HaEdah Perek 6 Teil 8 | 231 | Pesachim 65 |
| 040 | Pesachim | Pnei Moshe | Pnei Moshe Perek 7 Teil 1; Pnei Moshe Perek 7 Teil 2; Pnei Moshe Perek 7 Teil 3; Pnei Moshe Perek 7 Teil 4; Pnei Moshe Perek 7 Teil 5; Pnei Moshe Perek 7 Teil 6 | 255 | Pesachim 74 |
| 041 | Pesachim | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 7 Teil 7; Pnei Moshe Perek 7 Teil 8; Pnei Moshe Perek 7 Teil 9; Korban HaEdah Perek 7 Teil 1; Korban HaEdah Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 3 | 316 | Pesachim 74 |
| 042 | Pesachim | Korban HaEdah | Korban HaEdah Perek 7 Teil 4; Korban HaEdah Perek 7 Teil 5; Korban HaEdah Perek 7 Teil 6; Korban HaEdah Perek 7 Teil 7; Korban HaEdah Perek 7 Teil 8; Korban HaEdah Perek 7 Teil 9 | 287 | Pesachim 74 |
| 043 | Pesachim | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 7 Teil 10; Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2; Pnei Moshe Perek 8 Teil 3; Pnei Moshe Perek 8 Teil 4; Korban HaEdah Perek 8 Teil 1 | 291 | Pesachim 74 |
| 044 | Pesachim | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 8 Teil 2; Korban HaEdah Perek 8 Teil 3; Korban HaEdah Perek 8 Teil 4; Korban HaEdah Perek 8 Teil 5; Korban HaEdah Perek 8 Teil 6; Pnei Moshe Perek 9 Teil 1 | 279 | Pesachim 87 |
| 045 | Pesachim | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 9 Teil 2; Pnei Moshe Perek 9 Teil 3; Pnei Moshe Perek 9 Teil 4; Korban HaEdah Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 2; Korban HaEdah Perek 9 Teil 3 | 229 | Pesachim 92 |
| 046 | Pesachim | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 9 Teil 4; Korban HaEdah Perek 9 Teil 5; Pnei Moshe Perek 10 Teil 1; Korban HaEdah Perek 10 Teil 1; Korban HaEdah Perek 10 Teil 2 | 409 | Pesachim 92 |
| 047 | Yoma | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4; Pnei Moshe Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 1 | 269 | Yoma 2 |
| 048 | Yoma | Korban HaEdah | Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 6; Korban HaEdah Perek 1 Teil 7 | 250 | Yoma 2 |
| 049 | Yoma | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 8; Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Pnei Moshe Perek 2 Teil 4; Pnei Moshe Perek 2 Teil 5 | 262 | Yoma 2 |
| 050 | Yoma | Korban HaEdah | Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 4; Korban HaEdah Perek 2 Teil 5; Korban HaEdah Perek 2 Teil 6 | 246 | Yoma 22 |
| 051 | Yoma | Pnei Moshe | Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Pnei Moshe Perek 3 Teil 3; Pnei Moshe Perek 3 Teil 4; Pnei Moshe Perek 3 Teil 5; Pnei Moshe Perek 3 Teil 6 | 228 | Yoma 28 |
| 052 | Yoma | Korban HaEdah | Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 4; Korban HaEdah Perek 3 Teil 5; Korban HaEdah Perek 3 Teil 6 | 233 | Yoma 28 |
| 053 | Yoma | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 3 Teil 7; Korban HaEdah Perek 3 Teil 8; Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Pnei Moshe Perek 4 Teil 3; Pnei Moshe Perek 4 Teil 4 | 255 | Yoma 28 |
| 054 | Yoma | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 4; Korban HaEdah Perek 4 Teil 5; Pnei Moshe Perek 5 Teil 1 | 258 | Yoma 39 |
| 055 | Yoma | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 5 Teil 2; Pnei Moshe Perek 5 Teil 3; Pnei Moshe Perek 5 Teil 4; Pnei Moshe Perek 5 Teil 5; Pnei Moshe Perek 5 Teil 6; Korban HaEdah Perek 5 Teil 1 | 277 | Yoma 47 |
| 056 | Yoma | Korban HaEdah | Korban HaEdah Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 3; Korban HaEdah Perek 5 Teil 4; Korban HaEdah Perek 5 Teil 5; Korban HaEdah Perek 5 Teil 6; Korban HaEdah Perek 5 Teil 7 | 265 | Yoma 47 |
| 057 | Yoma | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2; Pnei Moshe Perek 6 Teil 3; Korban HaEdah Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 3 | 261 | Yoma 62 |
| 058 | Yoma | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 6 Teil 4; Korban HaEdah Perek 6 Teil 5; Pnei Moshe Perek 7 Teil 1; Pnei Moshe Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 1; Korban HaEdah Perek 7 Teil 2 | 223 | Yoma 62 |
| 059 | Yoma | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 7 Teil 3; Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2; Korban HaEdah Perek 8 Teil 1; Korban HaEdah Perek 8 Teil 2 | 433 | Yoma 68 |
| 060 | Sukkah | Raschi | Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13); Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19) | 547 | Sukkah 8 |
| 061 | Sukkah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4 | 552 | Sukkah 2 |
| 062 | Sukkah | Raschi + Pnei Moshe | Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Pnei Moshe Perek 2 Teil 1 | 580 | Sukkah 20 |
| 063 | Sukkah | Raschi + Korban HaEdah | Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37) | 525 | Sukkah 20 |
| 064 | Sukkah | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Pnei Moshe Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 1 | 470 | Sukkah 29 |
| 065 | Sukkah | Raschi + Korban HaEdah | Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49) | 549 | Sukkah 29 |
| 066 | Sukkah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Pnei Moshe Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3 | 265 | Sukkah 42 |
| 067 | Sukkah | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 4 Teil 4; Korban HaEdah Perek 4 Teil 5; Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53); Raschi Teil 27 (Daf 54–56); Pnei Moshe Perek 5 Teil 1 | 527 | Sukkah 42 |
| 068 | Sukkah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 5 Teil 2; Pnei Moshe Perek 5 Teil 3; Korban HaEdah Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 3; Korban HaEdah Perek 5 Teil 4 | 274 | Sukkah 50 |
| 069 | Sukkah | Korban HaEdah | Korban HaEdah Perek 5 Teil 5 | 47 | Sukkah 50 |
| 070 | Beitzah | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 581 | Beitzah 2 |
| 071 | Beitzah | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 7 (Daf 14–15); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2 | 556 | Beitzah 2 |
| 072 | Beitzah | Raschi + Korban HaEdah | Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21) | 523 | Beitzah 2 |
| 073 | Beitzah | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 11 (Daf 22–23); Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2 | 385 | Beitzah 15 |
| 074 | Beitzah | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 2 Teil 3; Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Pnei Moshe Perek 3 Teil 1 | 506 | Beitzah 15 |
| 075 | Beitzah | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Pnei Moshe Perek 4 Teil 1 | 591 | Beitzah 23 |
| 076 | Beitzah | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–40); Pnei Moshe Perek 5 Teil 1 | 541 | Beitzah 29 |
| 077 | Beitzah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 3 | 255 | Beitzah 35 |
| 078 | Rosh Hashanah | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 400 | Rosh Hashanah 2 |
| 079 | Rosh Hashanah | Raschi + Pnei Moshe | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2 | 554 | Rosh Hashanah 2 |
| 080 | Rosh Hashanah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5 | 483 | Rosh Hashanah 2 |
| 081 | Rosh Hashanah | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25); Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2 | 513 | Rosh Hashanah 22 |
| 082 | Rosh Hashanah | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2 | 435 | Rosh Hashanah 25 |
| 083 | Rosh Hashanah | Raschi + Pnei Moshe | Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Pnei Moshe Perek 4 Teil 3 | 330 | Rosh Hashanah 29 |
| 084 | Rosh Hashanah | Korban HaEdah | Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 4 | 161 | Rosh Hashanah 29 |
| 085 | Taanit | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11) | 566 | Taanit 2 |
| 086 | Taanit | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 6 (Daf 12–13); Raschi Teil 7 (Daf 14–15); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 1 | 529 | Taanit 2 |
| 087 | Taanit | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Raschi Teil 8 (Daf 16–17); Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2 | 522 | Taanit 2 |
| 088 | Taanit | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 4; Raschi Teil 9 (Daf 18–19) | 442 | Taanit 15 |
| 089 | Taanit | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 1 | 562 | Taanit 18 |
| 090 | Taanit | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Pnei Moshe Perek 4 Teil 1 | 390 | Taanit 18 |
| 091 | Taanit | Pnei Moshe | Pnei Moshe Perek 4 Teil 2; Pnei Moshe Perek 4 Teil 3; Pnei Moshe Perek 4 Teil 4; Pnei Moshe Perek 4 Teil 5; Pnei Moshe Perek 4 Teil 6; Pnei Moshe Perek 4 Teil 7 | 232 | Taanit 26 |
| 092 | Taanit | Korban HaEdah | Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 4; Korban HaEdah Perek 4 Teil 5; Korban HaEdah Perek 4 Teil 6 | 245 | Taanit 26 |
| 093 | Taanit | Korban HaEdah | Korban HaEdah Perek 4 Teil 7; Korban HaEdah Perek 4 Teil 8; Korban HaEdah Perek 4 Teil 9; Korban HaEdah Perek 4 Teil 10; Korban HaEdah Perek 4 Teil 11; Korban HaEdah Perek 4 Teil 12 | 188 | Taanit 26 |
| 094 | Taanit | Korban HaEdah | Korban HaEdah Perek 4 Teil 13; Korban HaEdah Perek 4 Teil 14 | 84 | Taanit 26 |
| 095 | Megillah | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 7 (Daf 14–15) | 467 | Megillah 2 |
| 096 | Megillah | Raschi + Pnei Moshe | Raschi Teil 8 (Daf 16–17); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4; Pnei Moshe Perek 1 Teil 5 | 446 | Megillah 2 |
| 097 | Megillah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 6; Pnei Moshe Perek 1 Teil 7; Pnei Moshe Perek 1 Teil 8; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3 | 362 | Megillah 2 |
| 098 | Megillah | Korban HaEdah | Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 6; Korban HaEdah Perek 1 Teil 7; Korban HaEdah Perek 1 Teil 8; Korban HaEdah Perek 1 Teil 9 | 416 | Megillah 2 |
| 099 | Megillah | Raschi + Korban HaEdah | Korban HaEdah Perek 1 Teil 10; Korban HaEdah Perek 1 Teil 11; Korban HaEdah Perek 1 Teil 12; Korban HaEdah Perek 1 Teil 13; Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21) | 335 | Megillah 2 |
| 100 | Megillah | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Raschi Teil 11 (Daf 22–23) | 413 | Megillah 17 |
| 101 | Megillah | Raschi + Pnei Moshe | Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–32); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2 | 586 | Megillah 21 |
| 102 | Megillah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 4; Pnei Moshe Perek 3 Teil 1 | 520 | Megillah 21 |
| 103 | Megillah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3 | 293 | Megillah 25 |
| 104 | Moed Katan | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11) | 587 | Moed Katan 2 |
| 105 | Moed Katan | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4 | 509 | Moed Katan 2 |
| 106 | Moed Katan | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 6 (Daf 12–13); Pnei Moshe Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 1; Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17) | 542 | Moed Katan 11 |
| 107 | Moed Katan | Raschi | Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29) | 432 | Moed Katan 18 |
| 108 | Moed Katan | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Pnei Moshe Perek 3 Teil 3; Pnei Moshe Perek 3 Teil 4; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2 | 524 | Moed Katan 13 |
| 109 | Moed Katan | Korban HaEdah | Korban HaEdah Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 4; Korban HaEdah Perek 3 Teil 5; Korban HaEdah Perek 3 Teil 6; Korban HaEdah Perek 3 Teil 7 | 401 | Moed Katan 13 |
| 110 | Chagigah | Raschi + Pnei Moshe | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Pnei Moshe Perek 1 Teil 1 | 426 | Chagigah 2 |
| 111 | Chagigah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4 | 268 | Chagigah 2 |
| 112 | Chagigah | Raschi + Korban HaEdah | Korban HaEdah Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 6; Korban HaEdah Perek 1 Teil 7; Raschi Teil 6 (Daf 12–13); Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17) | 322 | Chagigah 2 |
| 113 | Chagigah | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 9 (Daf 18–19); Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2 | 410 | Chagigah 11 |
| 114 | Chagigah | Raschi + Korban HaEdah | Korban HaEdah Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 4; Korban HaEdah Perek 2 Teil 5; Korban HaEdah Perek 2 Teil 6; Korban HaEdah Perek 2 Teil 7; Raschi Teil 10 (Daf 20–21) | 324 | Chagigah 11 |
| 115 | Chagigah | Raschi + Pnei Moshe | Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Pnei Moshe Perek 3 Teil 3 | 317 | Chagigah 20 |
| 116 | Chagigah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 3 Teil 4; Pnei Moshe Perek 3 Teil 5; Pnei Moshe Perek 3 Teil 6; Pnei Moshe Perek 3 Teil 7; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2 | 233 | Chagigah 20 |
| 117 | Chagigah | Korban HaEdah | Korban HaEdah Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 4; Korban HaEdah Perek 3 Teil 5; Korban HaEdah Perek 3 Teil 6; Korban HaEdah Perek 3 Teil 7; Korban HaEdah Perek 3 Teil 8 | 229 | Chagigah 20 |
| 118 | Chagigah | Korban HaEdah | Korban HaEdah Perek 3 Teil 9 | 39 | Chagigah 20 |
| 119 | Yevamot | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 423 | Yevamot 2 |
| 120 | Yevamot | Raschi + Pnei Moshe | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4 | 455 | Yevamot 2 |
| 121 | Yevamot | Raschi + Korban HaEdah | Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21) | 515 | Yevamot 2 |
| 122 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25); Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 1 | 545 | Yevamot 17 |
| 123 | Yevamot | Raschi + Korban HaEdah | Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33) | 515 | Yevamot 17 |
| 124 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 17 (Daf 34–35); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3 | 526 | Yevamot 26 |
| 125 | Yevamot | Raschi | Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47) | 554 | Yevamot 36 |
| 126 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 24 (Daf 48–49); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Pnei Moshe Perek 4 Teil 3; Pnei Moshe Perek 4 Teil 4; Korban HaEdah Perek 4 Teil 1 | 529 | Yevamot 35 |
| 127 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 4; Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53); Pnei Moshe Perek 5 Teil 1 | 552 | Yevamot 35 |
| 128 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 2; Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59) | 424 | Yevamot 50 |
| 129 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 30 (Daf 60–61); Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 1 | 550 | Yevamot 53 |
| 130 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 6 Teil 2; Raschi Teil 33 (Daf 66–67); Raschi Teil 34 (Daf 68–69); Pnei Moshe Perek 7 Teil 1; Pnei Moshe Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 1 | 565 | Yevamot 53 |
| 131 | Yevamot | Raschi + Korban HaEdah | Korban HaEdah Perek 7 Teil 2; Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73); Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Raschi Teil 39 (Daf 78–79) | 566 | Yevamot 66 |
| 132 | Yevamot | Raschi + Pnei Moshe | Raschi Teil 40 (Daf 80–81); Raschi Teil 41 (Daf 82–83); Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2; Pnei Moshe Perek 8 Teil 3; Pnei Moshe Perek 8 Teil 4 | 481 | Yevamot 70 |
| 133 | Yevamot | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 8 Teil 5; Korban HaEdah Perek 8 Teil 1; Korban HaEdah Perek 8 Teil 2; Korban HaEdah Perek 8 Teil 3; Korban HaEdah Perek 8 Teil 4; Korban HaEdah Perek 8 Teil 5 | 445 | Yevamot 70 |
| 134 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 42 (Daf 84–85); Raschi Teil 43 (Daf 86–87); Pnei Moshe Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 1; Raschi Teil 44 (Daf 88–89); Raschi Teil 45 (Daf 90–91) | 496 | Yevamot 84 |
| 135 | Yevamot | Raschi + Pnei Moshe | Raschi Teil 46 (Daf 92–93); Raschi Teil 47 (Daf 94–95); Raschi Teil 48 (Daf 96–97); Pnei Moshe Perek 10 Teil 1; Pnei Moshe Perek 10 Teil 2; Pnei Moshe Perek 10 Teil 3 | 487 | Yevamot 87 |
| 136 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 10 Teil 4; Korban HaEdah Perek 10 Teil 1; Korban HaEdah Perek 10 Teil 2; Korban HaEdah Perek 10 Teil 3; Korban HaEdah Perek 10 Teil 4; Raschi Teil 49 (Daf 98–99) | 470 | Yevamot 87 |
| 137 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 50 (Daf 100–101); Pnei Moshe Perek 11 Teil 1; Pnei Moshe Perek 11 Teil 2; Pnei Moshe Perek 11 Teil 3; Pnei Moshe Perek 11 Teil 4; Korban HaEdah Perek 11 Teil 1 | 457 | Yevamot 97 |
| 138 | Yevamot | Raschi + Korban HaEdah | Korban HaEdah Perek 11 Teil 2; Korban HaEdah Perek 11 Teil 3; Korban HaEdah Perek 11 Teil 4; Raschi Teil 51 (Daf 102–103); Raschi Teil 52 (Daf 104–105); Raschi Teil 53 (Daf 106–107) | 410 | Yevamot 97 |
| 139 | Yevamot | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 12 Teil 1; Pnei Moshe Perek 12 Teil 2; Pnei Moshe Perek 12 Teil 3; Korban HaEdah Perek 12 Teil 1; Korban HaEdah Perek 12 Teil 2; Korban HaEdah Perek 12 Teil 3 | 445 | Yevamot 101 |
| 140 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 54 (Daf 108–109); Raschi Teil 55 (Daf 110–111); Pnei Moshe Perek 13 Teil 1; Pnei Moshe Perek 13 Teil 2; Pnei Moshe Perek 13 Teil 3; Korban HaEdah Perek 13 Teil 1 | 519 | Yevamot 107 |
| 141 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 13 Teil 2; Korban HaEdah Perek 13 Teil 3; Raschi Teil 56 (Daf 112–113); Pnei Moshe Perek 14 Teil 1; Korban HaEdah Perek 14 Teil 1; Raschi Teil 57 (Daf 114–115) | 459 | Yevamot 107 |
| 142 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 58 (Daf 116–117); Raschi Teil 59 (Daf 118–119); Pnei Moshe Perek 15 Teil 1; Pnei Moshe Perek 15 Teil 2; Pnei Moshe Perek 15 Teil 3; Korban HaEdah Perek 15 Teil 1 | 478 | Yevamot 114 |
| 143 | Yevamot | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 15 Teil 2; Korban HaEdah Perek 15 Teil 3; Raschi Teil 60 (Daf 120–122); Pnei Moshe Perek 16 Teil 1; Pnei Moshe Perek 16 Teil 2; Korban HaEdah Perek 16 Teil 1 | 553 | Yevamot 114 |
| 144 | Yevamot | Korban HaEdah | Korban HaEdah Perek 16 Teil 2 | 46 | Yevamot 119 |
| 145 | Ketubot | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 518 | Ketubot 2 |
| 146 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 7 (Daf 14–15); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 1 | 540 | Ketubot 2 |
| 147 | Ketubot | Raschi + Korban HaEdah | Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5; Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19) | 499 | Ketubot 2 |
| 148 | Ketubot | Raschi + Pnei Moshe | Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Pnei Moshe Perek 2 Teil 1 | 524 | Ketubot 15 |
| 149 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Raschi Teil 15 (Daf 30–31) | 552 | Ketubot 15 |
| 150 | Ketubot | Raschi + Pnei Moshe | Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Pnei Moshe Perek 3 Teil 1 | 508 | Ketubot 29 |
| 151 | Ketubot | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 3 Teil 2; Pnei Moshe Perek 3 Teil 3; Pnei Moshe Perek 3 Teil 4; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3 | 523 | Ketubot 29 |
| 152 | Ketubot | Raschi + Korban HaEdah | Korban HaEdah Perek 3 Teil 4; Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49); Raschi Teil 25 (Daf 50–51) | 451 | Ketubot 29 |
| 153 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 26 (Daf 52–53); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Pnei Moshe Perek 4 Teil 3; Pnei Moshe Perek 4 Teil 4; Korban HaEdah Perek 4 Teil 1 | 509 | Ketubot 41 |
| 154 | Ketubot | Raschi + Korban HaEdah | Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 4; Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59) | 527 | Ketubot 41 |
| 155 | Ketubot | Raschi + Pnei Moshe | Raschi Teil 30 (Daf 60–61); Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Pnei Moshe Perek 5 Teil 1; Pnei Moshe Perek 5 Teil 2 | 555 | Ketubot 54 |
| 156 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 5 Teil 3; Korban HaEdah Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 3; Raschi Teil 33 (Daf 66–67); Raschi Teil 34 (Daf 68–69) | 545 | Ketubot 54 |
| 157 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 2; Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73) | 488 | Ketubot 65 |
| 158 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Pnei Moshe Perek 7 Teil 1; Pnei Moshe Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 1; Korban HaEdah Perek 7 Teil 2 | 581 | Ketubot 70 |
| 159 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 39 (Daf 78–79); Raschi Teil 40 (Daf 80–81); Raschi Teil 41 (Daf 82–83); Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2; Korban HaEdah Perek 8 Teil 1 | 521 | Ketubot 78 |
| 160 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 8 Teil 2; Raschi Teil 42 (Daf 84–85); Raschi Teil 43 (Daf 86–87); Raschi Teil 44 (Daf 88–89); Pnei Moshe Perek 9 Teil 1; Pnei Moshe Perek 9 Teil 2 | 560 | Ketubot 78 |
| 161 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 9 Teil 3; Korban HaEdah Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 2; Korban HaEdah Perek 9 Teil 3; Raschi Teil 45 (Daf 90–91); Raschi Teil 46 (Daf 92–93) | 439 | Ketubot 83 |
| 162 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 47 (Daf 94–95); Pnei Moshe Perek 10 Teil 1; Pnei Moshe Perek 10 Teil 2; Korban HaEdah Perek 10 Teil 1; Korban HaEdah Perek 10 Teil 2; Raschi Teil 48 (Daf 96–97) | 413 | Ketubot 90 |
| 163 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 49 (Daf 98–99); Raschi Teil 50 (Daf 100–101); Pnei Moshe Perek 11 Teil 1; Pnei Moshe Perek 11 Teil 2; Korban HaEdah Perek 11 Teil 1; Korban HaEdah Perek 11 Teil 2 | 512 | Ketubot 95 |
| 164 | Ketubot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 51 (Daf 102–103); Pnei Moshe Perek 12 Teil 1; Pnei Moshe Perek 12 Teil 2; Pnei Moshe Perek 12 Teil 3; Korban HaEdah Perek 12 Teil 1; Korban HaEdah Perek 12 Teil 2 | 384 | Ketubot 101 |
| 165 | Ketubot | Raschi + Korban HaEdah | Korban HaEdah Perek 12 Teil 3; Raschi Teil 52 (Daf 104–105); Raschi Teil 53 (Daf 106–107); Raschi Teil 54 (Daf 108–109); Raschi Teil 55 (Daf 110–112) | 483 | Ketubot 101 |
| 166 | Ketubot | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 13 Teil 1; Pnei Moshe Perek 13 Teil 2; Korban HaEdah Perek 13 Teil 1; Korban HaEdah Perek 13 Teil 2; Korban HaEdah Perek 13 Teil 3 | 416 | Ketubot 104 |
| 167 | Nedarim | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 297 | Nedarim 2 |
| 168 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17) | 452 | Nedarim 2 |
| 169 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 9 (Daf 18–19); Pnei Moshe Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 1; Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25) | 434 | Nedarim 13 |
| 170 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 1 | 514 | Nedarim 20 |
| 171 | Nedarim | Raschi + Korban HaEdah | Korban HaEdah Perek 3 Teil 2; Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41) | 434 | Nedarim 20 |
| 172 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2 | 379 | Nedarim 32 |
| 173 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49); Pnei Moshe Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 1; Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53) | 422 | Nedarim 45 |
| 174 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 3; Raschi Teil 27 (Daf 54–55) | 504 | Nedarim 49 |
| 175 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59); Pnei Moshe Perek 7 Teil 1; Korban HaEdah Perek 7 Teil 1; Raschi Teil 30 (Daf 60–61); Raschi Teil 31 (Daf 62–63) | 427 | Nedarim 54 |
| 176 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2; Korban HaEdah Perek 8 Teil 1; Korban HaEdah Perek 8 Teil 2; Raschi Teil 32 (Daf 64–65); Pnei Moshe Perek 9 Teil 1 | 446 | Nedarim 60 |
| 177 | Nedarim | Raschi + Korban HaEdah | Korban HaEdah Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 2; Raschi Teil 33 (Daf 66–67); Raschi Teil 34 (Daf 68–69); Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73) | 321 | Nedarim 64 |
| 178 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Raschi Teil 39 (Daf 78–79); Pnei Moshe Perek 10 Teil 1; Pnei Moshe Perek 10 Teil 2; Korban HaEdah Perek 10 Teil 1 | 416 | Nedarim 66 |
| 179 | Nedarim | Raschi + Korban HaEdah | Korban HaEdah Perek 10 Teil 2; Raschi Teil 40 (Daf 80–81); Raschi Teil 41 (Daf 82–83); Raschi Teil 42 (Daf 84–85); Raschi Teil 43 (Daf 86–87); Raschi Teil 44 (Daf 88–89) | 301 | Nedarim 66 |
| 180 | Nedarim | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 45 (Daf 90–91); Pnei Moshe Perek 11 Teil 1; Pnei Moshe Perek 11 Teil 2; Korban HaEdah Perek 11 Teil 1; Korban HaEdah Perek 11 Teil 2 | 411 | Nedarim 79 |
| 181 | Nazir | Raschi + Pnei Moshe | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2 | 363 | Nazir 2 |
| 182 | Nazir | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13); Raschi Teil 7 (Daf 14–15); Pnei Moshe Perek 2 Teil 1 | 399 | Nazir 2 |
| 183 | Nazir | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Raschi Teil 8 (Daf 16–17) | 301 | Nazir 9 |
| 184 | Nazir | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 9 (Daf 18–19); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Raschi Teil 10 (Daf 20–21) | 388 | Nazir 16 |
| 185 | Nazir | Raschi + Pnei Moshe | Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2 | 304 | Nazir 20 |
| 186 | Nazir | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 4 Teil 3; Pnei Moshe Perek 4 Teil 4; Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 4 | 225 | Nazir 20 |
| 187 | Nazir | Raschi + Pnei Moshe | Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Pnei Moshe Perek 5 Teil 1; Pnei Moshe Perek 5 Teil 2; Pnei Moshe Perek 5 Teil 3; Pnei Moshe Perek 5 Teil 4 | 285 | Nazir 30 |
| 188 | Nazir | Raschi + Korban HaEdah | Korban HaEdah Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 3; Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–39) | 354 | Nazir 30 |
| 189 | Nazir | Raschi + Pnei Moshe | Raschi Teil 20 (Daf 40–41); Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2 | 424 | Nazir 34 |
| 190 | Nazir | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 6 Teil 3; Pnei Moshe Perek 6 Teil 4; Korban HaEdah Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 3; Korban HaEdah Perek 6 Teil 4 | 366 | Nazir 34 |
| 191 | Nazir | Raschi + Korban HaEdah | Korban HaEdah Perek 6 Teil 5; Korban HaEdah Perek 6 Teil 6; Raschi Teil 24 (Daf 48–49); Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53); Raschi Teil 27 (Daf 54–55) | 269 | Nazir 34 |
| 192 | Nazir | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 28 (Daf 56–57); Pnei Moshe Perek 7 Teil 1; Pnei Moshe Perek 7 Teil 2; Pnei Moshe Perek 7 Teil 3; Korban HaEdah Perek 7 Teil 1; Korban HaEdah Perek 7 Teil 2 | 419 | Nazir 47 |
| 193 | Nazir | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 7 Teil 3; Korban HaEdah Perek 7 Teil 4; Raschi Teil 29 (Daf 58–59); Raschi Teil 30 (Daf 60–61); Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2 | 349 | Nazir 47 |
| 194 | Nazir | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 8 Teil 3; Korban HaEdah Perek 8 Teil 1; Korban HaEdah Perek 8 Teil 2; Korban HaEdah Perek 8 Teil 3; Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–66) | 324 | Nazir 57 |
| 195 | Nazir | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 9 Teil 1; Pnei Moshe Perek 9 Teil 2; Pnei Moshe Perek 9 Teil 3; Korban HaEdah Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 2; Korban HaEdah Perek 9 Teil 3 | 470 | Nazir 61 |
| 196 | Sotah | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9) | 470 | Sotah 2 |
| 197 | Sotah | Raschi + Pnei Moshe | Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4 | 434 | Sotah 2 |
| 198 | Sotah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 5; Pnei Moshe Perek 1 Teil 6; Pnei Moshe Perek 1 Teil 7; Pnei Moshe Perek 1 Teil 8; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2 | 203 | Sotah 2 |
| 199 | Sotah | Korban HaEdah | Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 6; Korban HaEdah Perek 1 Teil 7; Korban HaEdah Perek 1 Teil 8 | 229 | Sotah 2 |
| 200 | Sotah | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 9; Korban HaEdah Perek 1 Teil 10; Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Pnei Moshe Perek 2 Teil 1 | 392 | Sotah 2 |
| 201 | Sotah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Pnei Moshe Perek 2 Teil 4; Pnei Moshe Perek 2 Teil 5; Pnei Moshe Perek 2 Teil 6; Korban HaEdah Perek 2 Teil 1 | 212 | Sotah 14 |
| 202 | Sotah | Korban HaEdah | Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 4; Korban HaEdah Perek 2 Teil 5; Korban HaEdah Perek 2 Teil 6; Korban HaEdah Perek 2 Teil 7 | 230 | Sotah 14 |
| 203 | Sotah | Raschi + Pnei Moshe | Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Pnei Moshe Perek 3 Teil 3; Pnei Moshe Perek 3 Teil 4 | 339 | Sotah 19 |
| 204 | Sotah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 3 Teil 5; Pnei Moshe Perek 3 Teil 6; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 4 | 276 | Sotah 19 |
| 205 | Sotah | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 3 Teil 5; Korban HaEdah Perek 3 Teil 6; Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Pnei Moshe Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 1 | 454 | Sotah 19 |
| 206 | Sotah | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Pnei Moshe Perek 5 Teil 1; Pnei Moshe Perek 5 Teil 2; Pnei Moshe Perek 5 Teil 3; Korban HaEdah Perek 5 Teil 1 | 494 | Sotah 27 |
| 207 | Sotah | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 3; Pnei Moshe Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 1; Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35) | 474 | Sotah 27 |
| 208 | Sotah | Raschi + Pnei Moshe | Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Pnei Moshe Perek 7 Teil 1; Pnei Moshe Perek 7 Teil 2; Pnei Moshe Perek 7 Teil 3 | 336 | Sotah 32 |
| 209 | Sotah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 7 Teil 4; Pnei Moshe Perek 7 Teil 5; Pnei Moshe Perek 7 Teil 6; Korban HaEdah Perek 7 Teil 1; Korban HaEdah Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 3 | 229 | Sotah 32 |
| 210 | Sotah | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 7 Teil 4; Korban HaEdah Perek 7 Teil 5; Korban HaEdah Perek 7 Teil 6; Korban HaEdah Perek 7 Teil 7; Raschi Teil 21 (Daf 42–43); Pnei Moshe Perek 8 Teil 1 | 292 | Sotah 32 |
| 211 | Sotah | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 8 Teil 2; Pnei Moshe Perek 8 Teil 3; Korban HaEdah Perek 8 Teil 1; Korban HaEdah Perek 8 Teil 2; Korban HaEdah Perek 8 Teil 3; Raschi Teil 22 (Daf 44–45) | 592 | Sotah 42 |
| 212 | Sotah | Raschi + Pnei Moshe | Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49); Pnei Moshe Perek 9 Teil 1; Pnei Moshe Perek 9 Teil 2; Pnei Moshe Perek 9 Teil 3 | 578 | Sotah 44 |
| 213 | Sotah | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 9 Teil 4; Korban HaEdah Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 2; Korban HaEdah Perek 9 Teil 3; Korban HaEdah Perek 9 Teil 4 | 481 | Sotah 44 |
| 214 | Gittin | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 489 | Gittin 2 |
| 215 | Gittin | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 7 (Daf 14–15); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2 | 552 | Gittin 2 |
| 216 | Gittin | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 3; Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Pnei Moshe Perek 2 Teil 1 | 525 | Gittin 2 |
| 217 | Gittin | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29) | 480 | Gittin 15 |
| 218 | Gittin | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 15 (Daf 30–31); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2 | 522 | Gittin 24 |
| 219 | Gittin | Raschi | Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41) | 500 | Gittin 32 |
| 220 | Gittin | Raschi + Pnei Moshe | Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Pnei Moshe Perek 4 Teil 3 | 590 | Gittin 32 |
| 221 | Gittin | Raschi + Korban HaEdah | Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 3; Raschi Teil 24 (Daf 48–49); Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53) | 543 | Gittin 32 |
| 222 | Gittin | Raschi + Pnei Moshe | Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59); Raschi Teil 30 (Daf 60–61); Pnei Moshe Perek 5 Teil 1; Pnei Moshe Perek 5 Teil 2 | 525 | Gittin 48 |
| 223 | Gittin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 5 Teil 3; Pnei Moshe Perek 5 Teil 4; Korban HaEdah Perek 5 Teil 1; Korban HaEdah Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 3; Korban HaEdah Perek 5 Teil 4 | 578 | Gittin 48 |
| 224 | Gittin | Raschi + Pnei Moshe | Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Raschi Teil 33 (Daf 66–67); Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2 | 544 | Gittin 62 |
| 225 | Gittin | Raschi + Korban HaEdah | Korban HaEdah Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 2; Raschi Teil 34 (Daf 68–69); Raschi Teil 35 (Daf 70–71) | 569 | Gittin 62 |
| 226 | Gittin | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 36 (Daf 72–73); Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Pnei Moshe Perek 7 Teil 1; Pnei Moshe Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 1 | 581 | Gittin 67 |
| 227 | Gittin | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 3; Raschi Teil 39 (Daf 78–79); Raschi Teil 40 (Daf 80–81); Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2 | 500 | Gittin 67 |
| 228 | Gittin | Raschi + Korban HaEdah | Korban HaEdah Perek 8 Teil 1; Korban HaEdah Perek 8 Teil 2; Raschi Teil 41 (Daf 82–83); Raschi Teil 42 (Daf 84–85); Raschi Teil 43 (Daf 86–87) | 523 | Gittin 77 |
| 229 | Gittin | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 44 (Daf 88–90); Pnei Moshe Perek 9 Teil 1; Pnei Moshe Perek 9 Teil 2; Korban HaEdah Perek 9 Teil 1; Korban HaEdah Perek 9 Teil 2 | 579 | Gittin 82 |
| 230 | Kiddushin | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 397 | Kiddushin 2 |
| 231 | Kiddushin | Raschi | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25) | 518 | Kiddushin 14 |
| 232 | Kiddushin | Raschi | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37) | 410 | Kiddushin 26 |
| 233 | Kiddushin | Raschi + Pnei Moshe | Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4 | 491 | Kiddushin 2 |
| 234 | Kiddushin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 5; Pnei Moshe Perek 1 Teil 6; Pnei Moshe Perek 1 Teil 7; Pnei Moshe Perek 1 Teil 8; Pnei Moshe Perek 1 Teil 9; Korban HaEdah Perek 1 Teil 1 | 509 | Kiddushin 2 |
| 235 | Kiddushin | Korban HaEdah | Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 6; Korban HaEdah Perek 1 Teil 7 | 478 | Kiddushin 2 |
| 236 | Kiddushin | Korban HaEdah | Korban HaEdah Perek 1 Teil 8; Korban HaEdah Perek 1 Teil 9; Korban HaEdah Perek 1 Teil 10; Korban HaEdah Perek 1 Teil 11; Korban HaEdah Perek 1 Teil 12 | 528 | Kiddushin 2 |
| 237 | Kiddushin | Raschi | Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49); Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53) | 571 | Kiddushin 42 |
| 238 | Kiddushin | Raschi + Pnei Moshe | Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Pnei Moshe Perek 2 Teil 4 | 383 | Kiddushin 41 |
| 239 | Kiddushin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 2 Teil 5; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 4; Korban HaEdah Perek 2 Teil 5 | 384 | Kiddushin 41 |
| 240 | Kiddushin | Raschi + Korban HaEdah | Korban HaEdah Perek 2 Teil 6; Raschi Teil 29 (Daf 58–59); Raschi Teil 30 (Daf 60–61); Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Raschi Teil 33 (Daf 66–67) | 497 | Kiddushin 41 |
| 241 | Kiddushin | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 34 (Daf 68–69); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2; Pnei Moshe Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 1 | 501 | Kiddushin 58 |
| 242 | Kiddushin | Raschi + Korban HaEdah | Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 4; Korban HaEdah Perek 3 Teil 5; Raschi Teil 35 (Daf 70–71) | 534 | Kiddushin 58 |
| 243 | Kiddushin | Raschi | Raschi Teil 36 (Daf 72–73); Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Raschi Teil 39 (Daf 78–79) | 458 | Kiddushin 72 |
| 244 | Kiddushin | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 40 (Daf 80–82); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Pnei Moshe Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2 | 566 | Kiddushin 69 |
| 245 | Kiddushin | Korban HaEdah | Korban HaEdah Perek 4 Teil 3; Korban HaEdah Perek 4 Teil 4; Korban HaEdah Perek 4 Teil 5 | 241 | Kiddushin 69 |
| 246 | Bava Kamma | Pnei Moshe | Pnei Moshe ganzer Jeruschalmi (Text zuerst lokal anlegen) | 1.537 | Bava Kamma 2 |
| 247 | Bava Kamma | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 505 | Bava Kamma 2 |
| 248 | Bava Kamma | Raschi | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25) | 542 | Bava Kamma 14 |
| 249 | Bava Kamma | Raschi | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37) | 466 | Bava Kamma 26 |
| 250 | Bava Kamma | Raschi | Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49) | 390 | Bava Kamma 38 |
| 251 | Bava Kamma | Raschi | Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53); Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59); Raschi Teil 30 (Daf 60–61) | 397 | Bava Kamma 50 |
| 252 | Bava Kamma | Raschi | Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Raschi Teil 33 (Daf 66–67); Raschi Teil 34 (Daf 68–69); Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73) | 316 | Bava Kamma 62 |
| 253 | Bava Kamma | Raschi | Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Raschi Teil 39 (Daf 78–79); Raschi Teil 40 (Daf 80–81); Raschi Teil 41 (Daf 82–83); Raschi Teil 42 (Daf 84–85) | 443 | Bava Kamma 74 |
| 254 | Bava Kamma | Raschi | Raschi Teil 43 (Daf 86–87); Raschi Teil 44 (Daf 88–89); Raschi Teil 45 (Daf 90–91); Raschi Teil 46 (Daf 92–93); Raschi Teil 47 (Daf 94–95); Raschi Teil 48 (Daf 96–97) | 422 | Bava Kamma 86 |
| 255 | Bava Kamma | Raschi | Raschi Teil 49 (Daf 98–99); Raschi Teil 50 (Daf 100–101); Raschi Teil 51 (Daf 102–103); Raschi Teil 52 (Daf 104–105); Raschi Teil 53 (Daf 106–107); Raschi Teil 54 (Daf 108–109) | 442 | Bava Kamma 98 |
| 256 | Bava Kamma | Raschi | Raschi Teil 55 (Daf 110–111); Raschi Teil 56 (Daf 112–113); Raschi Teil 57 (Daf 114–115); Raschi Teil 58 (Daf 116–117); Raschi Teil 59 (Daf 118–119) | 539 | Bava Kamma 110 |
| 257 | Bava Metzia | Pnei Moshe | Pnei Moshe ganzer Jeruschalmi (Text zuerst lokal anlegen) | 1.402 | Bava Metzia 2 |
| 258 | Bava Metzia | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 469 | Bava Metzia 2 |
| 259 | Bava Metzia | Raschi | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25) | 522 | Bava Metzia 14 |
| 260 | Bava Metzia | Raschi | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37) | 567 | Bava Metzia 26 |
| 261 | Bava Metzia | Raschi | Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47) | 533 | Bava Metzia 38 |
| 262 | Bava Metzia | Raschi | Raschi Teil 24 (Daf 48–49); Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53); Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57) | 535 | Bava Metzia 48 |
| 263 | Bava Metzia | Raschi | Raschi Teil 29 (Daf 58–59); Raschi Teil 30 (Daf 60–61); Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Raschi Teil 33 (Daf 66–67); Raschi Teil 34 (Daf 68–69) | 584 | Bava Metzia 58 |
| 264 | Bava Metzia | Raschi | Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73); Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Raschi Teil 39 (Daf 78–79); Raschi Teil 40 (Daf 80–81) | 598 | Bava Metzia 70 |
| 265 | Bava Metzia | Raschi | Raschi Teil 41 (Daf 82–83); Raschi Teil 42 (Daf 84–85); Raschi Teil 43 (Daf 86–87); Raschi Teil 44 (Daf 88–89); Raschi Teil 45 (Daf 90–91) | 513 | Bava Metzia 82 |
| 266 | Bava Metzia | Raschi | Raschi Teil 46 (Daf 92–93); Raschi Teil 47 (Daf 94–95); Raschi Teil 48 (Daf 96–97); Raschi Teil 49 (Daf 98–99); Raschi Teil 50 (Daf 100–101); Raschi Teil 51 (Daf 102–103) | 553 | Bava Metzia 92 |
| 267 | Bava Metzia | Raschi | Raschi Teil 52 (Daf 104–105); Raschi Teil 53 (Daf 106–107); Raschi Teil 54 (Daf 108–109); Raschi Teil 55 (Daf 110–111); Raschi Teil 56 (Daf 112–113); Raschi Teil 57 (Daf 114–115) | 579 | Bava Metzia 104 |
| 268 | Bava Metzia | Raschi | Raschi Teil 58 (Daf 116–117); Raschi Teil 59 (Daf 118–119) | 180 | Bava Metzia 116 |
| 269 | Bava Batra | Pnei Moshe | Pnei Moshe ganzer Jeruschalmi (Text zuerst lokal anlegen) | 1.495 | Bava Batra 2 |
| 270 | Bava Batra | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 495 | Bava Batra 2 |
| 271 | Bava Batra | Raschi | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25) | 524 | Bava Batra 14 |
| 272 | Bava Batra | Raschi | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29) | 85 | Bava Batra 26 |
| 273 | Sanhedrin | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 555 | Sanhedrin 2 |
| 274 | Sanhedrin | Raschi + Pnei Moshe | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4 | 477 | Sanhedrin 2 |
| 275 | Sanhedrin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5 | 475 | Sanhedrin 2 |
| 276 | Sanhedrin | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 6; Korban HaEdah Perek 1 Teil 7; Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Pnei Moshe Perek 2 Teil 1 | 461 | Sanhedrin 2 |
| 277 | Sanhedrin | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 2 Teil 2; Pnei Moshe Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Raschi Teil 12 (Daf 24–25) | 505 | Sanhedrin 18 |
| 278 | Sanhedrin | Raschi + Pnei Moshe | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2 | 522 | Sanhedrin 23 |
| 279 | Sanhedrin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 4; Korban HaEdah Perek 3 Teil 5 | 415 | Sanhedrin 23 |
| 280 | Sanhedrin | Raschi + Pnei Moshe | Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–39); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2 | 559 | Sanhedrin 32 |
| 281 | Sanhedrin | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Raschi Teil 20 (Daf 40–41); Pnei Moshe Perek 5 Teil 1; Pnei Moshe Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 1 | 520 | Sanhedrin 32 |
| 282 | Sanhedrin | Raschi + Korban HaEdah | Korban HaEdah Perek 5 Teil 2; Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49) | 500 | Sanhedrin 40 |
| 283 | Sanhedrin | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 1; Korban HaEdah Perek 6 Teil 2; Korban HaEdah Perek 6 Teil 3; Raschi Teil 25 (Daf 50–51) | 468 | Sanhedrin 42 |
| 284 | Sanhedrin | Raschi | Raschi Teil 26 (Daf 52–53); Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59); Raschi Teil 30 (Daf 60–61) | 521 | Sanhedrin 52 |
| 285 | Sanhedrin | Raschi + Pnei Moshe | Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Raschi Teil 33 (Daf 66–67); Pnei Moshe Perek 7 Teil 1; Pnei Moshe Perek 7 Teil 2 | 566 | Sanhedrin 49 |
| 286 | Sanhedrin | Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 7 Teil 3; Pnei Moshe Perek 7 Teil 4; Pnei Moshe Perek 7 Teil 5; Korban HaEdah Perek 7 Teil 1; Korban HaEdah Perek 7 Teil 2; Korban HaEdah Perek 7 Teil 3 | 492 | Sanhedrin 49 |
| 287 | Sanhedrin | Raschi + Korban HaEdah | Korban HaEdah Perek 7 Teil 4; Korban HaEdah Perek 7 Teil 5; Korban HaEdah Perek 7 Teil 6; Raschi Teil 34 (Daf 68–69); Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73) | 570 | Sanhedrin 49 |
| 288 | Sanhedrin | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 37 (Daf 74–75); Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2; Korban HaEdah Perek 8 Teil 1; Korban HaEdah Perek 8 Teil 2; Raschi Teil 38 (Daf 76–77) | 532 | Sanhedrin 68 |
| 289 | Sanhedrin | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 39 (Daf 78–79); Raschi Teil 40 (Daf 80–81); Raschi Teil 41 (Daf 82–83); Pnei Moshe Perek 9 Teil 1; Pnei Moshe Perek 9 Teil 2; Korban HaEdah Perek 9 Teil 1 | 572 | Sanhedrin 75 |
| 290 | Sanhedrin | Raschi + Korban HaEdah | Korban HaEdah Perek 9 Teil 2; Raschi Teil 42 (Daf 84–85); Raschi Teil 43 (Daf 86–87); Raschi Teil 44 (Daf 88–89); Raschi Teil 45 (Daf 90–91) | 485 | Sanhedrin 75 |
| 291 | Sanhedrin | Raschi | Raschi Teil 46 (Daf 92–93); Raschi Teil 47 (Daf 94–95); Raschi Teil 48 (Daf 96–97); Raschi Teil 49 (Daf 98–99) | 558 | Sanhedrin 92 |
| 292 | Sanhedrin | Raschi | Raschi Teil 50 (Daf 100–101); Raschi Teil 51 (Daf 102–103); Raschi Teil 52 (Daf 104–105); Raschi Teil 53 (Daf 106–107) | 538 | Sanhedrin 100 |
| 293 | Sanhedrin | Raschi + Pnei Moshe | Raschi Teil 54 (Daf 108–109); Raschi Teil 55 (Daf 110–111); Raschi Teil 56 (Daf 112–113); Pnei Moshe Perek 11 Teil 1; Pnei Moshe Perek 11 Teil 2 | 517 | Sanhedrin 84 |
| 294 | Sanhedrin | Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 11 Teil 1; Korban HaEdah Perek 11 Teil 2; Pnei Moshe Perek 10 Teil 1; Pnei Moshe Perek 10 Teil 2; Pnei Moshe Perek 10 Teil 3; Korban HaEdah Perek 10 Teil 1 | 507 | Sanhedrin 84 |
| 295 | Sanhedrin | Korban HaEdah | Korban HaEdah Perek 10 Teil 2; Korban HaEdah Perek 10 Teil 3; Korban HaEdah Perek 10 Teil 4; Korban HaEdah Perek 10 Teil 5; Korban HaEdah Perek 10 Teil 6 | 416 | Sanhedrin 90 |
| 296 | Makkot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Pnei Moshe Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2 | 420 | Makkot 2 |
| 297 | Makkot | Raschi | Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13); Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19) | 462 | Makkot 8 |
| 298 | Makkot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–24); Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2 | 482 | Makkot 7 |
| 299 | Makkot | Pnei Moshe | Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2 | 83 | Makkot 7 |
| 300 | Shevuot | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 421 | Shevuot 2 |
| 301 | Shevuot | Pnei Moshe | Pnei Moshe Perek 1 Teil 1; Pnei Moshe Perek 1 Teil 2; Pnei Moshe Perek 1 Teil 3; Pnei Moshe Perek 1 Teil 4; Pnei Moshe Perek 1 Teil 5; Pnei Moshe Perek 1 Teil 6 | 240 | Shevuot 2 |
| 302 | Shevuot | Korban HaEdah | Korban HaEdah Perek 1 Teil 1; Korban HaEdah Perek 1 Teil 2; Korban HaEdah Perek 1 Teil 3; Korban HaEdah Perek 1 Teil 4; Korban HaEdah Perek 1 Teil 5; Korban HaEdah Perek 1 Teil 6 | 242 | Shevuot 2 |
| 303 | Shevuot | Raschi + Pnei Moshe + Korban HaEdah | Korban HaEdah Perek 1 Teil 7; Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Pnei Moshe Perek 2 Teil 1; Pnei Moshe Perek 2 Teil 2 | 398 | Shevuot 2 |
| 304 | Shevuot | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 1; Korban HaEdah Perek 2 Teil 2; Korban HaEdah Perek 2 Teil 3; Korban HaEdah Perek 2 Teil 4; Raschi Teil 10 (Daf 20–21) | 291 | Shevuot 14 |
| 305 | Shevuot | Raschi + Pnei Moshe | Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Pnei Moshe Perek 3 Teil 1; Pnei Moshe Perek 3 Teil 2 | 463 | Shevuot 19 |
| 306 | Shevuot | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 3 Teil 3; Korban HaEdah Perek 3 Teil 1; Korban HaEdah Perek 3 Teil 2; Korban HaEdah Perek 3 Teil 3; Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33) | 470 | Shevuot 19 |
| 307 | Shevuot | Raschi + Pnei Moshe + Korban HaEdah | Raschi Teil 17 (Daf 34–35); Pnei Moshe Perek 4 Teil 1; Pnei Moshe Perek 4 Teil 2; Korban HaEdah Perek 4 Teil 1; Korban HaEdah Perek 4 Teil 2; Raschi Teil 18 (Daf 36–37) | 520 | Shevuot 30 |
| 308 | Shevuot | Raschi + Pnei Moshe + Korban HaEdah | Pnei Moshe Perek 5 Teil 1; Pnei Moshe Perek 5 Teil 2; Korban HaEdah Perek 5 Teil 1; Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Raschi Teil 21 (Daf 42–43) | 485 | Shevuot 36 |
| 309 | Shevuot | Raschi + Pnei Moshe | Pnei Moshe Perek 6 Teil 1; Pnei Moshe Perek 6 Teil 2; Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49); Pnei Moshe Perek 7 Teil 1 | 538 | Shevuot 38 |
| 310 | Shevuot | Pnei Moshe | Pnei Moshe Perek 7 Teil 2; Pnei Moshe Perek 8 Teil 1; Pnei Moshe Perek 8 Teil 2 | 243 | Shevuot 44 |
| 311 | Avodah Zarah | Pnei Moshe | Pnei Moshe ganzer Jeruschalmi (Text zuerst lokal anlegen) | 1.720 | Avodah Zarah 2 |
| 312 | Avodah Zarah | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 491 | Avodah Zarah 2 |
| 313 | Avodah Zarah | Raschi | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25) | 572 | Avodah Zarah 14 |
| 314 | Avodah Zarah | Raschi | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35) | 541 | Avodah Zarah 26 |
| 315 | Avodah Zarah | Raschi | Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47) | 553 | Avodah Zarah 36 |
| 316 | Avodah Zarah | Raschi | Raschi Teil 24 (Daf 48–49); Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53); Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59) | 487 | Avodah Zarah 48 |
| 317 | Avodah Zarah | Raschi | Raschi Teil 30 (Daf 60–61); Raschi Teil 32 (Daf 64–65); Raschi Teil 33 (Daf 66–67); Raschi Teil 34 (Daf 68–69); Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73) | 383 | Avodah Zarah 60 |
| 318 | Avodah Zarah | Raschi | Raschi Teil 37 (Daf 74–76) | 113 | Avodah Zarah 74 |
| 319 | Horayot | Pnei Moshe | Pnei Moshe ganzer Jeruschalmi (Text zuerst lokal anlegen) | 706 | Horayot 2 |
| 320 | Horayot | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11) | 541 | Horayot 2 |
| 321 | Horayot | Raschi | Raschi Teil 6 (Daf 12–14) | 131 | Horayot 12 |
| 322 | Zevachim | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 566 | Zevachim 2 |
| 323 | Zevachim | Raschi | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25) | 575 | Zevachim 14 |
| 324 | Zevachim | Raschi | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37) | 577 | Zevachim 26 |
| 325 | Zevachim | Raschi | Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49) | 570 | Zevachim 38 |
| 326 | Zevachim | Raschi | Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53); Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59); Raschi Teil 30 (Daf 60–61) | 526 | Zevachim 50 |
| 327 | Zevachim | Raschi | Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Raschi Teil 33 (Daf 66–67); Raschi Teil 34 (Daf 68–69); Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73) | 469 | Zevachim 62 |
| 328 | Zevachim | Raschi | Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Raschi Teil 39 (Daf 78–79); Raschi Teil 40 (Daf 80–81); Raschi Teil 41 (Daf 82–83); Raschi Teil 42 (Daf 84–85) | 483 | Zevachim 74 |
| 329 | Zevachim | Raschi | Raschi Teil 43 (Daf 86–87); Raschi Teil 44 (Daf 88–89); Raschi Teil 45 (Daf 90–91); Raschi Teil 46 (Daf 92–93); Raschi Teil 47 (Daf 94–95); Raschi Teil 48 (Daf 96–97) | 559 | Zevachim 86 |
| 330 | Zevachim | Raschi | Raschi Teil 49 (Daf 98–99); Raschi Teil 50 (Daf 100–101); Raschi Teil 51 (Daf 102–103); Raschi Teil 52 (Daf 104–105); Raschi Teil 53 (Daf 106–107); Raschi Teil 54 (Daf 108–109) | 569 | Zevachim 98 |
| 331 | Zevachim | Raschi | Raschi Teil 55 (Daf 110–111); Raschi Teil 56 (Daf 112–113); Raschi Teil 57 (Daf 114–115); Raschi Teil 58 (Daf 116–117); Raschi Teil 59 (Daf 118–120) | 501 | Zevachim 110 |
| 332 | Menachot | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 556 | Menachot 2 |
| 333 | Menachot | Raschi | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23); Raschi Teil 12 (Daf 24–25) | 510 | Menachot 14 |
| 334 | Menachot | Raschi | Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33); Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37) | 583 | Menachot 26 |
| 335 | Menachot | Raschi | Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Raschi Teil 21 (Daf 42–43); Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49) | 547 | Menachot 38 |
| 336 | Menachot | Raschi | Raschi Teil 25 (Daf 50–51); Raschi Teil 26 (Daf 52–53); Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59); Raschi Teil 30 (Daf 60–61) | 507 | Menachot 50 |
| 337 | Menachot | Raschi | Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Raschi Teil 33 (Daf 66–67); Raschi Teil 34 (Daf 68–69); Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73) | 565 | Menachot 62 |
| 338 | Menachot | Raschi | Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Raschi Teil 39 (Daf 78–79); Raschi Teil 40 (Daf 80–81); Raschi Teil 41 (Daf 82–83) | 516 | Menachot 74 |
| 339 | Menachot | Raschi | Raschi Teil 42 (Daf 84–85); Raschi Teil 43 (Daf 86–87); Raschi Teil 44 (Daf 88–89); Raschi Teil 45 (Daf 90–91); Raschi Teil 46 (Daf 92–93); Raschi Teil 47 (Daf 94–95) | 535 | Menachot 84 |
| 340 | Menachot | Raschi | Raschi Teil 48 (Daf 96–97); Raschi Teil 49 (Daf 98–99); Raschi Teil 50 (Daf 100–101); Raschi Teil 51 (Daf 102–103); Raschi Teil 52 (Daf 104–105); Raschi Teil 53 (Daf 106–107) | 543 | Menachot 96 |
| 341 | Menachot | Raschi | Raschi Teil 54 (Daf 108–110) | 126 | Menachot 108 |
| 342 | Chullin | Raschi | Raschi Teil 1 (Daf 2–3); Raschi Teil 2 (Daf 4–5); Raschi Teil 3 (Daf 6–7); Raschi Teil 4 (Daf 8–9); Raschi Teil 5 (Daf 10–11); Raschi Teil 6 (Daf 12–13) | 519 | Chullin 2 |
| 343 | Chullin | Raschi | Raschi Teil 7 (Daf 14–15); Raschi Teil 8 (Daf 16–17); Raschi Teil 9 (Daf 18–19); Raschi Teil 10 (Daf 20–21); Raschi Teil 11 (Daf 22–23) | 503 | Chullin 14 |
| 344 | Chullin | Raschi | Raschi Teil 12 (Daf 24–25); Raschi Teil 13 (Daf 26–27); Raschi Teil 14 (Daf 28–29); Raschi Teil 15 (Daf 30–31); Raschi Teil 16 (Daf 32–33) | 541 | Chullin 24 |
| 345 | Chullin | Raschi | Raschi Teil 17 (Daf 34–35); Raschi Teil 18 (Daf 36–37); Raschi Teil 19 (Daf 38–39); Raschi Teil 20 (Daf 40–41); Raschi Teil 21 (Daf 42–43) | 481 | Chullin 34 |
| 346 | Chullin | Raschi | Raschi Teil 22 (Daf 44–45); Raschi Teil 23 (Daf 46–47); Raschi Teil 24 (Daf 48–49); Raschi Teil 25 (Daf 50–51) | 540 | Chullin 44 |
| 347 | Chullin | Raschi | Raschi Teil 26 (Daf 52–53); Raschi Teil 27 (Daf 54–55); Raschi Teil 28 (Daf 56–57); Raschi Teil 29 (Daf 58–59); Raschi Teil 30 (Daf 60–61) | 590 | Chullin 52 |
| 348 | Chullin | Raschi | Raschi Teil 31 (Daf 62–63); Raschi Teil 32 (Daf 64–65); Raschi Teil 33 (Daf 66–67); Raschi Teil 34 (Daf 68–69); Raschi Teil 35 (Daf 70–71); Raschi Teil 36 (Daf 72–73) | 568 | Chullin 62 |
| 349 | Chullin | Raschi | Raschi Teil 37 (Daf 74–75); Raschi Teil 38 (Daf 76–77); Raschi Teil 39 (Daf 78–79); Raschi Teil 40 (Daf 80–81); Raschi Teil 41 (Daf 82–83) | 544 | Chullin 74 |
| 350 | Chullin | Raschi | Raschi Teil 42 (Daf 84–85); Raschi Teil 43 (Daf 86–87); Raschi Teil 44 (Daf 88–89); Raschi Teil 45 (Daf 90–91); Raschi Teil 46 (Daf 92–93) | 534 | Chullin 84 |
| 351 | Chullin | Raschi | Raschi Teil 47 (Daf 94–95); Raschi Teil 48 (Daf 96–97); Raschi Teil 49 (Daf 98–99); Raschi Teil 50 (Daf 100–101); Raschi Teil 51 (Daf 102–103); Raschi Teil 52 (Daf 104–105) | 533 | Chullin 94 |
| 352 | Chullin | Raschi | Raschi Teil 53 (Daf 106–107); Raschi Teil 54 (Daf 108–109); Raschi Teil 55 (Daf 110–111); Raschi Teil 56 (Daf 112–113); Raschi Teil 57 (Daf 114–115); Raschi Teil 58 (Daf 116–117) | 515 | Chullin 106 |
| 353 | Chullin | Raschi | Raschi Teil 59 (Daf 118–119); Raschi Teil 60 (Daf 120–121); Raschi Teil 61 (Daf 122–123); Raschi Teil 62 (Daf 124–125); Raschi Teil 63 (Daf 126–127) | 592 | Chullin 118 |
| 354 | Chullin | Raschi | Raschi Teil 64 (Daf 128–129); Raschi Teil 65 (Daf 130–131); Raschi Teil 66 (Daf 132–133); Raschi Teil 67 (Daf 134–135) | 500 | Chullin 128 |
| 355 | Chullin | Raschi | Raschi Teil 68 (Daf 136–137); Raschi Teil 69 (Daf 138–139); Raschi Teil 70 (Daf 140–142) | 418 | Chullin 136 |
