# Halbernst: Regeln für Druckgröße und Zentrierung

## Soll-Werte (gemessen am 2048er Gelato-Bild, Anteil der Bildbreite/-höhe)
| Produkt | volle Breite | volle Höhe | Mitte x |
|---|---|---|---|
| T-Shirt | 0.31 | 0.38 | 0.496 |
| Kindershirt | 0.30 | 0.345 | 0.498 |
| Hoodie | 0.265 | 0.316 | 0.517 |
| Stofftasche | 0.297 | 0.297 | 0.499 |
| Trinkflasche | 0.092 | 0.311 | 0.513 |
| Tasse | 0.42 | 0.336 | 0.529 |

- klein: Breite UND Höhe unter 88 % vom Soll. flach: Fläche unter 35 % und Höhe unter 40 % vom Soll. schief: Mitte mehr als 0.012 daneben.
- abgeschnitten: Hoodie-Breite über 0.273 (Druck stößt an den Rand des Druckfensters). Immer auch ansehen: angeschnittene Buchstaben oben, unten, links, rechts.
- Druck ist fast so groß wie die Druckfläche (Wunsch von Jason). Vergleich Druckereien: Full Front meist 10 bis 12 Zoll breit, etwa 2 bis 4 Zoll unter dem Kragen, mittig (Vistaprint, Rush Order Tees, Gelato, Printful).

## Druckdateien
- DAUERREGEL (Jason, 2.1.2027): Linksbündige T-Shirts und Kindershirts selbstständig mittig setzen, ohne zu fragen. Mit gen_mitte.py nur die Zeilen verschieben, Größe, Schrift und Farbe bleiben. Ansehen, in mitte/ speichern, über Gelato einspielen, danach das echte Bild ansehen. Ausgenommen und links lassen: Wörterbuch-Designs, Listen, Weihnachtsmodus und Designs mit Balken links.
- Hoodie: Gelato legt jede Datei auf ein Quadrat und streckt sie. Sichtbar ist nur der Mittelstreifen. Datei 3600x3600, Inhalt nur in x 345..3255 und y 67..3510. Dateien liegen in hq/.
- Stofftasche: 3600x3600, Inhalt 3420, mittig. Dateien in ht/.
- Trinkflasche: 2610x3141, Inhalt x 200..1100, y 100..2900. Dateien in flasche8/.
- T-Shirt: 4500x5400, Inhalt 4100 breit und bis 4700 hoch, mittig, oben ab y 40. Dateien in ts/ (gen_ts.py).
- Übrige Taschen und Hoodies (Statement, Kunst, Kunst-Meme): rest/ (gen_rest.py).
- Jason hat am 29.12.2026 gesagt: Größer setzen selbstständig machen, ohne Vorschau. Stil (Schrift, Farben, Bild) dabei behalten.
- Farben hell: Rot 214,64,38 und Schwarz 20,20,20. Dunkel (Dark Heather, Maroon, Forest Green, Navy, Black): Gelb 255,190,40 und Weiß 245,245,240. Schrift Anton.

## Werkzeuge
load.py (Hauptbilder laden), measure.py (Druck messen), flag.py (Auffällige + Kontaktbögen). Pfade darin anpassen. sq.py, gen_ht.py, gen_hp.py, hp.py setzen Sprüche neu. tclose.py macht Taschen-Nahaufnahmen.

## Offene Befunde 2.1.2027 (neuester Stand, gilt vor den älteren Abschnitten)
1162 aktive Produkte: alle Hauptbilder geladen, 1103 gemessen, 110 auffällige und 210 weitere angesehen, dunkle Farbbilder von 24 Produkten (19 Stichprobe, dazu die 5 offenen). 1061 in Ordnung, 101 waren offen (am selben Tag behoben). Kein Hauptbild hat sich seit dem 1.1. geändert.
Alles aus Punkt 1 bis 3 vom 1.1. ist erledigt (5 Kunst-T-Shirts rot auf dunkel, 58 Produkte aus f3112/, 34 linksbündige Shirts).
Neu: 4 weitere linksbündige T-Shirts, von left.py übersehen: Mecklenburg-Vorpommern "Schwer zu schreiben" 16030386848084, Ich schlafe nicht 16011993481556, Ich segle nicht 16027411972436, Gipfel erreicht 16025726583124. Entwurf: Vorher_Nachher_2027-01-02.png. Zusammen 38.
FREIGEGEBEN von Jason am 2.1.2027: alle 38 linksbündigen Shirts mittig. Druckdateien fertig und angesehen in mitte/ (hell und dunkel, mitte/map.json nach Produkttitel, gen_mitte.py). Nur die Zeilen sind verschoben, Größe, Schrift und Farbe bleiben. Im Lauf ad9f2824, siehe unten. Hell: White, Ash, Natural, Light Blue, Sport Grey. Dunkel: Dark Heather, Maroon, Forest Green, Navy, Black.
ERLEDIGT: Gelato-Lauf ad9f2824 am 2.1. mit 101 von 101 fertig (5 Kunst-T-Shirts, 58 aus f3112/, 38 aus mitte/). Alle 6424 Varianten haben ein Bild, alle geänderten Varianten das neue, alle 101 Produkte im Shop angesehen und in Ordnung. befund_2027-01-02.json ist leer.
ERLEDIGT am 2.1. mit Jasons Ja: 138 alte Galeriebilder bei 9 Produkten (alte_bilder_2027-01-02.json) und 3 Oma-Bilder mit Komma (76552269201748, 76547280929108, 75923888243028) vom Produkt gelöst, Dateien bleiben in Shopify. Oma-Tasche und Oma-Flasche haben neue Nahaufnahmen und Infokarte (oma-nah/), Komma aus den Titeln von Hoodie, Tasche, Flasche genommen (Jasons Ja, 2.1.). Die Shopify-Titel weichen damit von den Titeln in älteren Listen (csv/, f3112/map.json, hq_map, ht_map) ab. OFFEN: Komma noch im Titel von T-Shirt 16011673207124 und Tasse 16026384826708 und im ersten Satz der Beschreibungen (Jason fragen). Infokarte der Tasse hat das Komma auch. Dazu: 30 Flaschen-Beschreibungen nennen einen „roten Akzentstrich“, prüfen gegen das Bild (Jason fragen). Ausschnitt Flaschen-Nahaufnahme: am 2048er Bild x 658, y 924, Kante 790.
Die je 1 Zusatzbild bei Kunst-Memes und Kunst-T-Shirts (weiß, zweite Ansicht) ist richtig und bleibt.
Nachkontrolle: nach2.py.
Export der Varianten: „Export CSV“ kommt per Mail (Link 24 Stunden gültig), im Gelato-Tab per fetch lesen, die Shell erreicht den Server nicht.
Tassen "vibe checken", "Jogginghosen-Tag", "nicht zickig" mit den T-Shirts verglichen: Buchstaben vollständig, nur durch die Rundung schmal.
Reihum-Auswahl: 2.1. war Start 2, Schritt 5. Nächstes Mal Start 3.
Werkzeuge neu: left2.py (teilt zusammengewachsene kleine Zeilen, sehr empfindlich, Treffer immer ansehen), sheets.py (Kontaktbögen und Reihum-Auswahl). Shopify-Abfrage: 24 ID-Bereiche in 4 Abfragen, drei Bereiche mit über 100 nachladen.

## Offene Befunde 1.1.2027
1162 aktive Produkte: alle Hauptbilder geladen, 1103 gemessen, 110 auffällige und 210 weitere angesehen, alle 131 Tassen vergrößert, dunkle Farbbilder von 92 Produkten. 1065 in Ordnung, 97 offen (befund_2027-01-01.json). Keine neuen Fehler.
Erledigt und im Shop gesehen: 59 von 64 roten Überschriften, 3 blasse Zeichnungen, Thermobecher, Schürzen, Halstuch, Mütze Kalt, Tasse "Ich gehe", Kindershirt Bauchweh.
1. 5 Kunst-T-Shirts noch rot auf dunkel (Lauf f503cb89 unvollständig): Bin unterwegs 16041018687828, Einsamer Wolf 16041257042260, Müde seit 2009 16041690464596, Gelassen 16042292969812, Sturkopf 16084662681940.
2. 58 freigegebene Produkte in f3112/ noch nicht eingespielt: 8 Kunst-Meme, 39 Zahlen-Shirts, 8 Statement, 3 Komma.
3. Linksbündig: 34 Spruch-Shirts, Ja von Jason fehlt (Entwurf Vorher_Nachher_2027-01-01.png, vn_links.py). Vorschlag: 12 Wörterbuch-Designs, 2 Listen und Weihnachtsmodus bleiben links, daher nicht mehr als Befund gezählt.
Gelato war am 1.1. um 9:45 Uhr im eingebauten Browser abgemeldet, Anmeldeanfrage lief ab. Der Stand des Laufs wurde deshalb nicht in Gelato geprüft und nichts eingespielt.
Tassen: Schrift bis x 1034 (von 1400) ist nicht abgeschnitten, rechts bleibt ein schmaler weißer Rand.
Reihum-Auswahl: 1.1. war sortierte ID-Liste ohne Auffällige, Start 1, Schritt 5. Nächstes Mal Start 2.
Werkzeuge neu: load2.py (Shopify höchstens 100 je Abfrage, ID-Bereiche als Aliase p0 bis p13), dark.py (dunkle Variantenbilder, alte Bilder nach Datum finden; Variantenbild über media, nicht image). Pfade anpassen.

## Offene Befunde 31.12.2026
**In Arbeit (31.12., 13:15):** Jason hat Punkt 1 bis 6 freigegeben. Zwei Sitzungen arbeiten parallel. Punkt 1, 2 und 7 (ts/pd2, klein/) laufen in der anderen Sitzung. Punkt 3 bis 6 (58 Produkte, Dateien und map.json in f3112/) spielt die Sitzung mit f3112/ ein, sobald der laufende Gelato-Lauf fertig ist. Bitte nicht doppelt machen.
1162 aktive Produkte geprüft: Hauptbilder alle geladen und alle auf Kontaktbögen angesehen, 1103 gemessen, dazu dunkle Farbbilder von 109 Hoodies und 116 T-Shirts. 981 in Ordnung, 181 mit Befund (befund_2026-12-31.json). Bei 409 Produkten (109 Hoodies, 300 T-Shirts) hat jede der ersten 60 Varianten ein Bild. Alles unten wartet auf Jasons Freigabe, Entwurf: Vorher_Nachher_2026-12-31.png.
1. Abgeschnitten: Tasse "Ich gehe. Die Kaffeemaschine bleibt" (16026388332884, D und E am Rand angeschnitten) und Hunde-Halstuch "Ich war's nicht" (16035670786388, oben). Keine freigegebene Datei vorhanden.
2. Kunst-T-Shirts auf dunkel: 64 haben noch die rote Überschrift statt gelb. Bei 3 ist die Zeichnung kaum sichtbar (Glückskäfer, Kraut und Rüben, Nicht dick), wie "Acht Arme" aufhellen.
3. Kunst-Meme-T-Shirts auf dunkel: 8 haben noch die weiße Karte mit blasser Schrift. Vorbild ist "Paketbote" (memecard.py).
4. 39 Zahlen-Shirts (33 T-Shirts, 6 Kindershirts): große Zahl steht links, rechts ist leer. Weitere 49 Shirts haben linksbündige Zeilen ohne Balken (left.py findet sie, auch Wörterbuch- und Merch-Designs, dort mit Jason klären). measure.py sieht das nicht, weil die Gesamtbreite stimmt.
5. 6 Statement-T-Shirts noch klein und tief: Monstera, Soft Life, Hundemama, Croissant, Romantisiere, Delulu. Dazu 2 Taschen: Romantisiere, Slay.
6. "Hast du schon gegessen?, Oma" hat ein Komma nach dem Fragezeichen (Hoodie, Tasche, Flasche). Der Fehler steckt auch in den Dateien in hq/ und ht/, deshalb nicht erneut einspielen.
7. Weiter offen: Thermobecher und Kochschürzen (je 3) sehr klein, Mütze "Kalt" schlecht lesbar, Kindershirt "Bauchweh hilft gegen Schule" ohne Hauptbild.
Erledigt seit 30.12.: "Delfin" und "Montag" auf dunkel, Statement-, Kunst- und Meme-Hoodies und fast alle Taschen groß, Hoodies "50" und "Im Ruhestand" neu.

Werkzeuge neu: left.py (linksbündige Shirts), mug.py (Tassen groß ansehen, Rand prüfen), vorher_nachher.py (Vergleichsbild). load.py: Pfad der Ergebnisdateien anpassen, Shopify-Abfrage per ID-Bereich geht in 3 Abfragen.

## Befunde 29.12.2026
befund_2026-12-29.json (Shopify-ID -> Grund). Dazu von Hand gesehen: Hunde-Halstuch "Ich war's nicht" oben angeschnitten; Thermobecher und Kochschürzen (je 3) sehr klein; Mütze "Kalt" schlecht lesbar (grau auf rot); Kindershirt "Bauchweh hilft gegen Schule" ohne Bild; Hoodie "Aus. Ganz sicher aus" Forest Green mit altem Motiv.
Bewusst so lassen: T-Shirt 16034925773140 (Platzhalter-Witz ohne Bild) und Gelato-Entwurf Kalender e323ca2f.

Bewusst nicht geändert: T-Shirt "Dein eigenes Foto" (16082969067860, Kunde lädt Foto hoch) und die 12 gemeldeten Tassen (Druck füllt die sichtbare Vorderseite in der Breite schon).

## Alte Galeriebilder bei Hoodies (gefunden 29.12.2026, 17:55)
Gelato lässt nach einem Design-Update alte Bilder ohne Variante in der Galerie stehen (64 Hoodies, etwa 570 Bilder mit altem kleinem Motiv, dazu einige vom ersten Lauf mit abgeschnittenem Druck). Erst wenn ALLE Gelato-Läufe fertig sind: Bilder ohne Variantenzuordnung (nicht Bild 1) per fileUpdate referencesToRemove vom Produkt lösen, Dateien nicht löschen.

## Stand 30.12.2026
- Fertig und geprüft: 86 Spruch-Hoodies, 90 Spruch-Taschen, 84 T-Shirts. Alte und abgeschnittene Galeriebilder (1.657) sind von den Hoodies/T-Shirts gelöst, nicht gelöscht.
- Letzter Gelato-Durchgang (69 Produkte): alle 69 fertig und geprüft, alle 36 Taschen mit Nahaufnahme an 2. Stelle. Schlusskontrolle der 67 am 31.12. um 1:55 Uhr bestanden (final.py: keine alten Bilder, keine Variante ohne Bild, alle Taschen mit Nahaufnahme).
- Zeigt Gelato weniger Aufgaben als Produkte: Details des Laufs öffnen, „Download skipped rows“ nennt den Grund. „neither a design nor a print file“ heißt: Diese Variante hat bei Gelato keine Druckdatei, eine Bestellung wäre nicht druckbar. Lösung: Produkt öffnen, Hochladen-Symbol der Variante, Druckdatei hochladen, Connect, Skip mockup. Danach das Produkt neu durchlaufen lassen (Fall: „Wir, wenn der Besuch“, Weinrot M und L, behoben 31.12.).
- Auf dunkler Ware kein fast schwarzer Flächentext (z. B. 20,20,20), auch nicht auf weißer Karte: Das Gelato-Bild zeigt ihn weiß. Stattdessen helle Schrift direkt auf den Stoff.
- Auf dunkler Ware Überschriften gelb (255,190,40), nicht rot.
- Alle Zeilen mittig; nur Designs mit Balken links bleiben linksbündig.
- Bilder ohne Variante bei T-Shirts können neue Zweitansichten sein: nicht pauschal lösen. Prüfen mit det.py und dup.py.
- „Acht Arme“ und „Kopf hoch“ sind auf dunklen Farben erledigt (31.12.).

## Stand 31.12.2026, 13:55 Uhr (Jason hat Ja gesagt zu: Kindershirt Bauchweh, Becher, Schürzen, Halstuch, Mütze Kalt, rote Überschriften gelb)
- Fertig und angesehen: Kindershirt Bauchweh (40 Varianten mit Gelato verbunden, 9 Bilder), 3 Thermobecher, 3 Kochschürzen, Mütze Kalt (gelb, im Editor eingesetzt, Sammel-Update hängt bei Stickerei), Tasse „Ich gehe“ (samt Nahaufnahme).
- Zwischenstand 1.1. 08:30 Uhr: f503cb89 bei 64 von 69, seit 03:26 Uhr steht er, noch NICHT fertig. Gelato im Browser abgemeldet, Jason muss sich anmelden. Es fehlen Bin unterwegs, Einsamer Wolf, Müde seit 2009, Gelassen, Sturkopf: danach Lauf abbrechen und nur diese 5 neu starten (Zeilen aus localStorage hb_pd3_csv). 3 Halstücher und 61 T-Shirts live und angesehen, in Ordnung. Gelato entfernt die alten dunklen Bilder dabei selbst.
- Läuft: Gelato f503cb89 (66 Kunst-T-Shirts dunkel, Dateien ts/pd2/, gelb.py, dazu 3 Halstücher klein/hal*c.png). Danach neue Bilder ansehen und alte Bilder ohne Variante lösen.
- Druckflächen: Thermobecher 1640x2500 (Vorderseite im Bild x 40..960), Schürze 3000x3000, Halstuch 1890x2480 (Text erst ab y 600), Mütze 1500x531.
- Produkte neu verbinden: „Connect products via file“ mit Shopify-Nummern (csv/bauchweh_verbinden.csv als Vorlage). Bilder danach über „Edit mockups“ und „Publish to Store“.
- 1.294 zu 1.161 Produkte bei Gelato: Der Unterschied sind nie veröffentlichte Doppel („not published yet“), im Shop nicht sichtbar. Nicht löschen ohne Jasons Ja.
- FREIGEGEBEN von Jason in der anderen Sitzung (31.12.), Dateien fertig in f3112/ (58 Produkte), wird nach Lauf f503cb89 von der Sitzung mit f3112/ gestartet, nicht doppelt machen: Kunst-Meme, Zahlen-Shirts, Statement, Komma. Nur die 49 linksbündigen Shirts warten noch auf ein Ja.
- Alte Notiz dazu: 8 Kunst-Meme-T-Shirts mit blasser Karte, 39 Zahlen-Shirts, 49 linksbündige Shirts, 6 Statement-T-Shirts und 2 Taschen klein, Komma bei „Hast du schon gegessen?, Oma“.
