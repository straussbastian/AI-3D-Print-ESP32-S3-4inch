# 45°-Tischgehäuse für Waveshare ESP32-S3-Touch-LCD-4 – Design

Stand: 03.12.2026

## Ziel und Warum

Bastian will das Waveshare ESP32-S3-Touch-LCD-4 (4", 480×480) als Panel auf den Tisch stellen.
Das Gehäuse ist ein Keil mit 45°-Schräge. Das Display wird von vorn in die Schräge eingesetzt und
mit doppelseitigem Klebeband auf einen Kleberahmen geklebt. Angeschlossen wird nur USB-C, seitlich.

## Ziele

- Display sitzt bündig in der 45°-Schräge, Glas liegt auf einem Kleberahmen.
- USB-C von der Seite steckbar, auch mit normalem Kabel (Stecker mit Umspritzung).
- Die drei seitlichen Taster (PWR, RESET, BOOT) bleiben von außen erreichbar.
- Druckbar in einem Stück, ohne Stützmaterial.
- Maße parametrisch, damit Toleranzen nach der Passprobe angepasst werden können.

## Nicht-Ziele

- Grüne Klemmleiste (7–36 V, RS485, CAN, I²C) wird nicht genutzt. **Der grüne Stecker wird abgezogen**
  (Bastian, nach der Passprobe am 03.12.2026); nur die Steckerleiste bleibt auf der Platine.
- Kein Akku im Gehäuse, keine Wandmontage, kein abnehmbarer Rückdeckel.
- Display soll nicht werkzeuglos herausnehmbar sein (es ist geklebt).

## Anti-Ziele

- Ein Kleberahmen oder Anpresspunkt, der auf das Flexband an der Oberkante drückt.
- Ein USB-Durchbruch, in den ein normaler Kabelstecker nicht weit genug hineinpasst.

## Randbedingungen (aus dem offiziellen Waveshare-3D-Modell)

Quelle: `referenz/Esp32-s3-touch-lcd-4_asm.zip` (STEP, Waveshare). Das 26,57-mm-Maß der Maßskizze stimmt
mit dem Modell überein.

**Bezugsebene ist die Glasunterseite**, denn sie liegt (über das Klebeband) auf dem Kleberahmen.
Alle Tiefen werden von dort gemessen. So bleibt die Lage von USB-C und Tastern richtig, auch wenn
das echte Glas (1,0 mm) dicker ist als im Modell (0,7 mm). Alle Angaben **von vorn gesehen**: Flexband-Kante oben, Klemmleiste unten,
USB-C rechts.

| Merkmal | Wert |
|---|---|
| Deckglas | 84,2 × 84,2 mm, Ecken R 2,2, Dicke **1,0 mm (von Bastian gemessen;** das Modell zeigt 0,7 mm) |
| LCD-Modul hinter dem Glas | 75,4 × 76,9 mm |
| Freier Glasrand links / rechts / unten / oben | 4,4 / 4,4 / 4,7 / 2,6 mm |
| Oberkante | goldenes Flexband zum Display läuft um die Kante; an Bastians Exemplar reicht es fast bis an die Glaskante. **Kein Kontakt erlaubt** |
| Unterkante | grüner Klemmstecker reicht fast bis an die Glaskante (nicht im 3D-Modell enthalten), mittig ca. 36 mm breit |
| USB-C (Mitte) | 31,4 mm über Glas-Unterkante, 9,0 mm unter der Glasunterseite |
| USB-C-Öffnung | 5,1 mm innen hinter der rechten Glaskante, Buchse 8,9 × 3,2 mm |
| Taster (Mitte) | BOOT 56,8 / RESET 64,0 / PWR 71,2 mm über Glas-Unterkante, 9,6 mm unter der Glasunterseite, Kappe 2,5 × 2,5 mm, 4,1 mm innen hinter der rechten Glaskante |
| Tiefstes Bauteil | Klemmleiste, 14,3 mm unter der Glasunterseite |
| Platine | vier M2,5-Gewindebolzen (nicht genutzt) |

## Ansätze

- **A – Ein Druckteil (gewählt).** Keil, Kleberahmen, USB- und Tasterdurchbruch in einem Teil,
  auf der Standfläche gedruckt. Lagen von USB und Rahmen stehen exakt zueinander; Toleranzen
  werden vorab mit einer kleinen Passprobe geprüft. Nachteil: Treppenstufen auf der Schrägfläche.
- **B – Keil plus separate Frontblende.** Glatte Front, aber eine Fuge, ein zweiter Füge-Schritt,
  und der USB-Durchbruch läge genau an der Trennstelle.
- **Verworfen: Anschrauben über die M2,5-Bolzen.** Bräuchte einen Rückdeckel, und geklebt ist gewünscht.

Bastian hat A gewählt.

## Entwurf

### Form

- Seitenprofil: vorn ein senkrechtes „Kinn“, darüber die 45°-Schräge mit dem Display, oben ein
  Grat, dahinter eine 45°-Rückfläche und eine senkrechte Rückwand bis zum Boden.
- Grob 90 mm breit, 78 mm tief, 75 mm hoch. Endgültige Werte ergeben sich aus den Parametern.
- Die Kinnhöhe wird so gewählt, dass der Hohlraum auch an der unteren Displaykante die volle
  Bauteiltiefe samt Klemmstecker aufnimmt (voraussichtlich ca. 12 mm).
- Vier flache Vertiefungen (Ø 10 × 1 mm) unten für selbstklebende Gummifüße, damit das Gehäuse
  beim Tippen nicht rutscht.

### Glastasche und Kleberahmen

- Tasche 84,7 × 84,7 mm (0,25 mm Spiel je Seite), Ecken R 2,5, Tiefe = Glasdicke + Klebebanddicke
  = 1,0 + 0,5 = 1,5 mm, damit das Glas bündig mit der Gehäusefläche abschließt.
- Wand um die Tasche: 2,5 mm.
- Kleberahmen 2,0 mm dick, Unterseite mit 45°-Fase (stützfrei druckbar):
  - **links:** ganze Länge, 4,1 mm Auflage.
  - **rechts (USB/Taster):** ganze Länge, 3,8 mm Auflage (Innenkante 0,3 mm außerhalb der Tasterkappen).
  - **unten:** ganze Länge, 4,4 mm Auflage (durchgehend, weil der grüne Stecker abgezogen wird).
  - **oben:** kein Rahmen, keine Auflage. Nur die Glastasche bleibt; darunter reicht der Hohlraum
    bis 0,5 mm über die Taschenkante hinaus, damit das Flexband, das fast bis an die Glaskante
    geht, sicher Platz hat. Geklebt wird also nur an drei Seiten.
- Die Öffnung im Rahmen ist so groß, dass das ganze Modul samt Tastern hindurchpasst.

### USB-C

- Durchbruch in der rechten Seitenwand, 13 × 7,5 mm mit gerundeten Ecken, mittig auf der Buchse.
  Die Längsseite liegt entlang der Schräge.
- Der Durchbruch reicht von außen bis an die Buchse, damit auch umspritzte Kabelstecker voll
  einstecken (Buchse liegt sonst ca. 8 mm tief in der Wand).

### Taster

- Drei Bohrungen Ø 3,5 mm in der rechten Seitenwand, jeweils mittig auf einem Taster, bedienbar
  mit Kugelschreiber oder Zahnstocher.
- Kleine vertiefte Beschriftung PWR / RST / BOOT neben den Bohrungen (wird weggelassen, falls sie
  im Druck nicht sauber wird).

### Hohlraum

- 17 mm tief ab Glasunterseite (14,3 mm Bauteile + 2,7 mm Reserve), über die ganze Modulfläche.

### Druck

- Auf der Standfläche, ohne Stützen. Alle Überhänge höchstens 45°.
- PLA oder PETG, 0,2 mm Schichthöhe, Infill nach Belieben (das Teil ist unter dem Hohlraum massiv).

### Passprobe

- **Ergebnis 03.12.2026:** gedruckt, Display passt perfekt.

- Nur der Einpassrahmen, nicht das Gehäuse: ein offener Ring, 20 mm tief ab Glasoberfläche, hinten
  offen. Er entsteht aus denselben Parametern und Formelementen wie das Gehäuse (Tasche,
  Kleberahmen an drei Seiten, Freiraum oben, USB-Durchbruch, Tasterbohrungen).
- Gedruckt mit der offenen Rückseite auf dem Bett. Weil der Ring hinten offen ist, lässt sich das
  Display nach dem Test von hinten wieder herausdrücken (ohne Klebeband testen).
- Damit prüfen: Glas passt in die Tasche und liegt bündig, Modul geht durch den Rahmen,
  Flexband oben bleibt frei, USB-Stecker steckt voll, Taster erreichbar.

### Prüfung im CAD

- Das Waveshare-Modell wird in FreeCAD in das Gehäuse gesetzt. Gehäuse und Modul dürfen sich
  nicht überschneiden.
- Die Achse des USB-Durchbruchs muss durch die Buchsenmitte laufen.

### Ergebnis-Dateien

> Nachtrag 03.12.2026: Die Dateien heißen inzwischen nach Version (`v1-passprobe.*`, `v2-keil.*`, …,
> alle Versionen in `gehaeuse/gehaeuse-alle-versionen.FCStd`), siehe README.

- `gehaeuse/gehaeuse-45grad.FCStd`: parametrisches Modell, alle Maße in einer Tabelle.
- `gehaeuse/gehaeuse-45grad.stl` und `.3mf`, `gehaeuse/passprobe.stl` und `.3mf`, dazu STEP.

## Parameter (Startwerte)

| Name | Wert | Bedeutung |
|---|---|---|
| Glasdicke | 1,0 mm | von Bastian gemessen |
| Klebeband | 0,5 mm | Dicke des Klebebands |
| Glasspiel | 0,25 mm | je Seite |
| Wand | 2,5 mm | um die Tasche |
| Rahmen_Dicke | 2,0 mm | Kleberahmen |
| Hohlraum_Tiefe | 17 mm | ab Glasunterseite |
| Flexband_Freiraum | 0,5 mm | Hohlraum oben über die Taschenkante hinaus |
| Passprobe_Tiefe | 20 mm | Tiefe des Probe-Rings ab Glasoberfläche |
| Kinn | ca. 12 mm | wird beim Bauen aus der Kollisionsprüfung bestimmt |
| USB_Breite × USB_Höhe | 13 × 7,5 mm | Durchbruch für Kabelstecker |
| Taster_Bohrung | 3,5 mm | Durchmesser |
| Stecker_Lücke | 0 mm | keine Unterbrechung des unteren Rahmens (Stecker wird abgezogen) |

## Vom Bauenden festzulegen

- Genaue Kinnhöhe und Gehäusetiefe (aus der Kollisionsprüfung).
- Kantenverrundungen außen.
- Lage der Gummifuß-Vertiefungen.
