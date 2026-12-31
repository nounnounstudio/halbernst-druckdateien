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
- Hoodie: Gelato legt jede Datei auf ein Quadrat und streckt sie. Sichtbar ist nur der Mittelstreifen. Datei 3600x3600, Inhalt nur in x 345..3255 und y 67..3510. Dateien liegen in hq/.
- Stofftasche: 3600x3600, Inhalt 3420, mittig. Dateien in ht/.
- Trinkflasche: 2610x3141, Inhalt x 200..1100, y 100..2900. Dateien in flasche8/.
- T-Shirt: 4500x5400, Inhalt 4100 breit und bis 4700 hoch, mittig, oben ab y 40. Dateien in ts/ (gen_ts.py).
- Übrige Taschen und Hoodies (Statement, Kunst, Kunst-Meme): rest/ (gen_rest.py).
- Jason hat am 29.12.2026 gesagt: Größer setzen selbstständig machen, ohne Vorschau. Stil (Schrift, Farben, Bild) dabei behalten.
- Farben hell: Rot 214,64,38 und Schwarz 20,20,20. Dunkel (Dark Heather, Maroon, Forest Green, Navy, Black): Gelb 255,190,40 und Weiß 245,245,240. Schrift Anton.

## Werkzeuge
load.py (Hauptbilder laden), measure.py (Druck messen), flag.py (Auffällige + Kontaktbögen). Pfade darin anpassen. sq.py, gen_ht.py, gen_hp.py, hp.py setzen Sprüche neu. tclose.py macht Taschen-Nahaufnahmen.

## Offene Befunde 30.12.2026
1162 aktive Produkte geprüft (1103 gemessen, Rest nur mit den Augen). befund_2026-12-30.json (Shopify-ID -> Grund). Seit 29.12. sind 100 Auffällige erledigt, kein Produkt ist bei der Messung neu dazugekommen.
1. 21 Hoodies und 36 Stofftaschen (Statement, Kunst, Kunst-Meme, dazu Butter und Lieblingsonkel) sind im Shop noch klein. Dateien liegen fertig in rest/, noch nicht über Gelato eingespielt. Wartet auf Jasons Freigabe (Vorher/Nachher vom 30.12. gezeigt).
2. Hoodies "50 – Ein halbes Jahrhundert" (16027152744788) und "Im Ruhestand" (16027158118740) haben noch das alte kleine Motiv und keine Datei in hq/. flag.py meldet sie nicht (Breite knapp über 88 %), deshalb immer mit ansehen.
3. Dunkle Shirts: "Montag" und "Delfin" (blaue Linien kaum sichtbar), "Acht Arme" und "Kopf hoch" (rote Schrift, dunkle Zeichnung schlecht lesbar). Weitere Kunst-Shirts auf dunkel noch prüfen.
4. Alte Galeriebilder bei Hoodies sind weiter da (siehe unten, bestätigt an 16033523269972).
5. Hoodie "Aus. Ganz sicher aus" Forest Green ist erledigt.

## Befunde 29.12.2026
befund_2026-12-29.json (Shopify-ID -> Grund). Dazu von Hand gesehen: Hunde-Halstuch "Ich war's nicht" oben angeschnitten; Thermobecher und Kochschürzen (je 3) sehr klein; Mütze "Kalt" schlecht lesbar (grau auf rot); Kindershirt "Bauchweh hilft gegen Schule" ohne Bild; Hoodie "Aus. Ganz sicher aus" Forest Green mit altem Motiv.
Bewusst so lassen: T-Shirt 16034925773140 (Platzhalter-Witz ohne Bild) und Gelato-Entwurf Kalender e323ca2f.

Bewusst nicht geändert: T-Shirt "Dein eigenes Foto" (16082969067860, Kunde lädt Foto hoch) und die 12 gemeldeten Tassen (Druck füllt die sichtbare Vorderseite in der Breite schon).

## Alte Galeriebilder bei Hoodies (gefunden 29.12.2026, 17:55)
Gelato lässt nach einem Design-Update alte Bilder ohne Variante in der Galerie stehen (64 Hoodies, etwa 570 Bilder mit altem kleinem Motiv, dazu einige vom ersten Lauf mit abgeschnittenem Druck). Erst wenn ALLE Gelato-Läufe fertig sind: Bilder ohne Variantenzuordnung (nicht Bild 1) per fileUpdate referencesToRemove vom Produkt lösen, Dateien nicht löschen.

## Stand 30.12.2026
- Fertig und geprüft: 86 Spruch-Hoodies, 90 Spruch-Taschen, 84 T-Shirts. Alte und abgeschnittene Galeriebilder (1.657) sind von den Hoodies/T-Shirts gelöst, nicht gelöscht.
- Letzter Gelato-Durchgang (69 Produkte): 67 fertig und geprüft, alle 36 Taschen mit Nahaufnahme an 2. Stelle. Schlusskontrolle der 67 am 31.12. um 1:55 Uhr bestanden (final.py: keine alten Bilder, keine Variante ohne Bild, alle Taschen mit Nahaufnahme). Offen: Hoodie „Wir, wenn der Besuch“ (16081456791892), T-Shirt „Acht Arme“ (16041654583636).
- Zeigt Gelato weniger Aufgaben als Produkte: Details des Laufs öffnen, „Download skipped rows“ nennt den Grund. „neither a design nor a print file“ heißt: Diese Variante hat bei Gelato keine Druckdatei, eine Bestellung wäre nicht druckbar. Lösung: Produkt öffnen, Hochladen-Symbol der Variante, Druckdatei hochladen, Connect, Skip mockup. Danach das Produkt neu durchlaufen lassen (Fall: „Wir, wenn der Besuch“, Weinrot M und L, behoben 31.12.).
- Auf dunkler Ware kein fast schwarzer Flächentext (z. B. 20,20,20), auch nicht auf weißer Karte: Das Gelato-Bild zeigt ihn weiß. Stattdessen helle Schrift direkt auf den Stoff.
- Auf dunkler Ware Überschriften gelb (255,190,40), nicht rot.
- Alle Zeilen mittig; nur Designs mit Balken links bleiben linksbündig.
- Bilder ohne Variante bei T-Shirts können neue Zweitansichten sein: nicht pauschal lösen. Prüfen mit det.py und dup.py.
- Noch zu tun: T-Shirts „Acht Arme“ und „Kopf hoch“ auf dunklen Farben (rote Schrift, dunkle Zeichnung).
