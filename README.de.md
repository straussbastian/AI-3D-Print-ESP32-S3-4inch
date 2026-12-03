<div align="center">

# 🖥️ Tischständer für das Waveshare ESP32-S3-Touch-LCD-4

🇩🇪 **Deutsch** · 🇬🇧 [English](README.md)

**Ein 3D-druckbares Gehäuse für das 4-Zoll-Touch-Display, entworfen im Gespräch mit einer KI.**<br>
Jedes Maß steht in Python, jede Anforderung ist ein Test, und kein Teil braucht Stützmaterial.

![FreeCAD 1.1](https://img.shields.io/badge/FreeCAD-1.1-e08a26?style=flat-square&logo=freecad&logoColor=white)
![Python](https://img.shields.io/badge/Python-parametrisch-222222?style=flat-square&logo=python&logoColor=white)
![Druck ohne Stützen](https://img.shields.io/badge/Druck-ohne%20St%C3%BCtzen-e08a26?style=flat-square)
![Testgetrieben](https://img.shields.io/badge/Entwurf-testgetrieben-222222?style=flat-square)
![Claude Code](https://img.shields.io/badge/gebaut%20mit-Claude%20Code-e08a26?style=flat-square&logo=claude&logoColor=white)
![Lizenz](https://img.shields.io/badge/Lizenz-MIT%20%2B%20CC%20BY--NC--SA%204.0-222222?style=flat-square)

<img src="gehaeuse/bilder/uebersicht.png" alt="Alle vier Versionen nebeneinander: Passprobe, Keil, Ständer, zweiteilig" width="100%">

<sub>Von links nach rechts: v1 Passprobe · v2 Keil · v3 Ständer · v4 zweiteilig (schwarz + orange)</sub>

</div>

---

## ✨ Auf einen Blick

- 📐 **45° Neigung.** Das Display steht schräg auf dem Tisch, gut lesbar und gut zu bedienen.
- 🪟 **Bündiges Glas.** Es sitzt in einer passgenauen Tasche mit 0,25 mm Spiel je Seite und ist an drei Seiten auf einen Kleberahmen geklebt.
- 🔌 **USB-C seitlich.** Auch normale Kabel mit dicker Umspritzung stecken voll ein.
- 🔘 **PWR, RESET und BOOT** bleiben von außen erreichbar.
- 🖨️ **Keine Stützen.** Jeder Überhang ist höchstens 45° steil oder eine kurze Brücke. Das prüft ein Test.
- 🧱 **Hält Tippen aus.** Hohlkehle und Stützkeile entlasten den Fußübergang. Das Gehäuse kippt erst bei etwa 3,7 N, das sind rund 370 g Druck oben aufs Glas.
- 🎨 **Zweifarbig ohne Mehrfarbdrucker.** Bei v4 werden schwarzer Ständer und oranges Gehäuse gesteckt und verklebt.

<table>
<tr>
<td width="33%"><img src="gehaeuse/bilder/v4-vorn.png" alt="v4 von vorn"></td>
<td width="33%"><img src="gehaeuse/bilder/v4-explosion.png" alt="v4 auseinandergezogen: Stifte am Gehäuse, Löcher im Ständer"></td>
<td width="33%"><img src="gehaeuse/bilder/v3-staender-hinten.png" alt="v3 von hinten mit Hohlkehle und Stützkeilen"></td>
</tr>
<tr>
<td align="center"><sub>v4 von vorn</sub></td>
<td align="center"><sub>v4 auseinandergezogen: zwei Stifte, ein Klebespalt</sub></td>
<td align="center"><sub>v3 von hinten: Hohlkehle und Stützkeile</sub></td>
</tr>
</table>

---

## 🧬 Die Entwicklung von v1 bis v4

| | Version | Idee | Stand |
|:---:|---|---|---|
| <img src="gehaeuse/bilder/v1-passprobe.png" width="150"> | **v1 Passprobe**<br>`v1-passprobe` | Erst testen, dann drucken. Ein 20 mm hoher Rahmenring mit Glastasche, Kleberahmen, USB-Durchbruch und Tasterbohrungen. | ✅ gedruckt, das Display passt perfekt |
| <img src="gehaeuse/bilder/v2-keil-iso.png" width="150"> | **v2 Keil**<br>`v2-keil` | Der direkte Weg: ein massiver 45°-Keil in einem Stück. Funktioniert, wirkt aber plump. | ✔️ fertig, abgelöst |
| <img src="gehaeuse/bilder/v3-staender-vorn.png" width="150"> | **v3 Ständer**<br>`v3-staender` | Eine schlanke Platte auf einem flachen Fuß. Eine Hohlkehle R10 und zwei 45°-Stützkeile nehmen die Last beim Tippen auf. | 🖨️ im Probedruck |
| <img src="gehaeuse/bilder/v4-explosion.png" width="150"> | **v4 zweiteilig**<br>`v4-staender-schwarz`<br>`v4-gehaeuse-orange` | Wie v3, aber in zwei Farben. Das Gehäuse legt sich in eine V-Mulde und rutscht die Schräge hinab auf zwei Stifte, dann wird es verklebt. | 🆕 bereit zum Druck |

<details>
<summary><b>Maße, Gewicht und Standfestigkeit</b></summary>

| | Maße (B × T × H) | Gewicht¹ | kippt ab² |
|---|---|---|---|
| v1 Passprobe | 89,7 × 89,7 × 20,0 mm | ≈ 18 g | – |
| v2 Keil | 89,7 × 77,9 × 77,4 mm | ≈ 196 g | ≈ 2,1 N |
| v3 Ständer | 89,7 × 99,6 × 77,0 mm | ≈ 77 g | ≈ 3,8 N |
| v4 Ständer | 88,0 × 96,8 × 32,6 mm | ≈ 55 g | ≈ 3,6 N³ |
| v4 Gehäuse | 89,7 × 93,7 × 20,5 mm (Drucklage) | ≈ 33 g | |

¹ PLA, geschätzt mit 70 % des Vollmaterials.<br>
² Kraft senkrecht oben mittig aufs Glas, ab der alles samt Display (≈ 60 g) nach hinten kippt. 1 N entspricht etwa 100 g. Normales Tippen liegt deutlich darunter.<br>
³ Ständer und Gehäuse zusammen.
</details>

---

## 🤖 Wie es entstanden ist

Das Gehäuse ist im Gespräch mit [Claude Code](https://claude.com/claude-code) entstanden.

- Die KI schreibt die Geometrie als Python-Code für FreeCAD.
- Sie baut die Modelle live im geöffneten FreeCAD und rendert Vorschaubilder zum Begutachten.
- Jede Anforderung wird zuerst als Test formuliert und erst danach gebaut.

Grundlage ist das offizielle 3D-Modell des Displays von Waveshare. Gegen dieses Modell prüfen die Tests jede Version:

- Passt das Glas?
- Stößt beim Einsetzen kein Bauteil an?
- Steckt der USB-Stecker voll ein?
- Bleiben Taster und Flexband frei?
- Druckt sich das Teil ohne Stützen?
- Wie viel Kraft verträgt der Ständer, bevor er kippt?

```mermaid
flowchart LR
    P["parameter.py<br/>alle Maße"] --> R["rahmen.py<br/>Glastasche · Kleberahmen<br/>USB · Taster"]
    W["Waveshare-<br/>3D-Modell"] --> T
    R --> V1["v1 Passprobe"] & V2["v2 Keil"] & V3["v3 Ständer"] & V4["v4 zweiteilig"]
    V1 & V2 & V3 & V4 --> T{"57 Tests<br/>Passung · Kollision<br/>Überhang · Kippen"}
    T -->|grün| B["build.py"]
    B --> F["STL · 3MF · STEP<br/>+ FreeCAD-Dokument"]
```

> 💡 **Ein Beispiel.** Bei v4 saßen die Stiftlöcher zuerst im orangen Gehäuse.
> Der Test „Loch bricht nicht in den Hohlraum“ schlug fehl, denn die Wand dort ist nur 2,5 mm dick.
> Deshalb sitzen die Stifte jetzt am Gehäuse und die Löcher im massiven Ständer, rundum mit mindestens 1 mm Wand.
> Der Fehler fiel also auf, bevor ein Gramm Filament verdruckt war.

---

## 🖨️ Drucken

Die Dateien in [`gehaeuse/`](gehaeuse) sind schon richtig ausgerichtet. Nimm die `.3mf` für den Slicer, die `.stl` als Alternative und die `.step` für CAD.

> 🟢 **Bambu Lab:** [`gehaeuse/bambu-gesamtdruck.3mf`](gehaeuse/bambu-gesamtdruck.3mf) ist ein fertiges Bambu-Studio-Projekt für den P1S mit 0,4-mm-Düse.
> Es enthält den Gesamtdruck auf vier Platten: v2 Keil, v3 Ständer, v4 Ständer (schwarz) und v4 Gehäuse (orange).
> Der v3-Ständer und der v4-Ständer haben schon 4 Wände und 25 % Gyroid als Objekt-Einstellung.

| Teil | Lage auf dem Druckbett |
|---|---|
| v1 Passprobe | offene Rückseite unten |
| v2 Keil | Standfläche unten |
| v3 Ständer | Fuß unten |
| v4 Ständer (schwarz) | Fuß unten |
| v4 Gehäuse (orange) | Rückseite unten, Front oben, so wie die Passprobe |

- **Material:** PLA oder PETG.
- **Schichthöhe:** 0,2 mm mit 0,4-mm-Düse.
- **Stützen:** keine.
- **Für v3 und den v4-Ständer:** 4 Wandlinien und 20–25 % Gyroid-Infill. Beim Tippen geht die Last durch den Übergang zwischen Platte und Fuß.

## 🔧 Zusammenbau

1. **Grünen Klemmstecker abziehen**, unten am Modul. Er wird nicht gebraucht, und der Kleberahmen läuft dort durch. Die Steckerleiste bleibt auf der Platine.
2. **microSD-Karte jetzt einsetzen**, falls du eine brauchst. Nach dem Kleben kommst du nicht mehr an den Slot.
3. **Nur v4: das Gehäuse zuerst auf den Ständer kleben.**
   1. Das orange Gehäuse in die Mulde legen und hinabschieben, bis beide Stifte in den Löchern sitzen.
   2. Mit Sekundenkleber (Gel) oder 2K-Kleber fixieren. Der Klebespalt ist 0,15 mm.
4. **Klebeband aufbringen:** doppelseitiges Klebeband, 0,5 mm dick, links, rechts und unten auf den Kleberahmen. Oben bleibt frei, dort läuft das Flexband.
5. **Display von vorn einsetzen**, mit USB-C rechts, und das Glas andrücken. Es liegt dann bündig.
6. **Nur v3 und v4: vier selbstklebende Gummifüße** Ø 10 mm in die Mulden an der Unterseite kleben.

> Die Taster liegen etwa 7 mm tief hinter Bohrungen mit 3,5 mm Durchmesser.
> Eine Büroklammer oder ein Zahnstocher erreicht sie, eine Kugelschreiberspitze vermutlich nicht.

---

## 🛠️ Selbst bauen und ändern

**Du brauchst:**

- **FreeCAD 1.1**, getestet mit 1.1.1 unter macOS. Die Skripte nehmen FreeCADs eigenes Python. Liegt FreeCAD woanders, setze `FREECAD_RES` auf den Ordner mit `lib/` und `bin/python`.
- **Das 3D-Modell des Displays.** Es liegt aus Urheberrechtsgründen nicht im Repo. Lade [Esp32-s3-touch-lcd-4_asm.zip](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-4/Esp32-s3-touch-lcd-4_asm.zip) bei Waveshare herunter und lege die Datei unverändert nach `referenz/`.

```sh
cad/test.sh                 # alle Prüfungen
cad/test.sh -k zweiteilig   # nur eine Testdatei
cad/build.sh                # alle Druckdateien und das FCStd neu nach gehaeuse/
```

Alle Maße stehen in [`cad/parameter.py`](cad/parameter.py). Ändere die Werte dort, lass die Tests laufen und baue neu.
Die Tabelle im FreeCAD-Dokument zeigt die Maße nur an und steuert nichts.

<details>
<summary><b>FreeCAD-Dokument mit Farben bauen</b></summary>

`cad/build.sh` läuft ohne Oberfläche, deshalb hat das Dokument dann keine Farben.
Mit Farben baust du in der Python-Konsole von FreeCAD:

```python
import sys; sys.path.insert(0, "/pfad/zum/repo/cad")
import build; build.baue_alles(gui=True)
```

Mit `build.baue_alles(gui=True, mit_modul=True)` kommt das Display-Modell von Waveshare zur Ansicht dazu.
Dafür muss das ZIP in `referenz/` liegen. Das Dokument im Repo enthält das Modell nicht.
</details>

<details>
<summary><b>Was die Tests prüfen</b></summary>

- **Glas:** mindestens 0,24 mm Luft und bündig mit der Front.
- **Modul:** keine Kollision mit dem Waveshare-Modell, auch nicht auf dem Weg beim Einsetzen.
- **USB-C:** mindestens 0,3 mm Luft um einen umspritzten Kabelstecker.
- **Taster und Flexband:** liegen frei. Das Flexband zum Display berührt nichts.
- **Druck:** keine Überhänge, die Stützen brauchen. Geprüft wird auf dem Dreiecksnetz, in Bereichen zusammengefasst.
- **v3:** Hohlkehle und Stützkeile halbieren mindestens die Biegespannung am Fußübergang.
- **v4:** Klebespalt zwischen 0,1 und 0,2 mm. Die Stifte stecken in den Löchern, und um jedes Loch bleibt mindestens 1 mm Wand.
- **Standfestigkeit:** Kippkraft über 2,5 N.
- **Export:** Jede Druckdatei ist ein geschlossenes Netz ohne Non-Manifold-Kanten und liegt flach auf dem Bett.
</details>

<details>
<summary><b>Ordner</b></summary>

```
cad/
├── parameter.py     alle Maße
├── rahmen.py        Glastasche, Kleberahmen, USB- und Tasterdurchbruch
├── gehaeuse.py      v2 Keil
├── staender.py      v3 Ständer
├── zweiteilig.py    v4 zweiteilig
├── referenz.py      lädt das Waveshare-Modell
├── pruefung.py      Kollisionen, Überhänge, Kippkraft
├── build.py         Export aller Versionen
└── tests/
gehaeuse/            Druckdateien und gehaeuse-alle-versionen.FCStd
└── bilder/          Ansichten aller Versionen
referenz/            Waveshare-Modell (selbst laden) und eine Ansicht der Klebezone
docs/superpowers/    Design-Spec und Umsetzungsplan von v1 und v2
```
</details>

---

## 📄 Lizenz

- **Code** in `cad/`: [MIT](LICENSE).
- **Modelle, Druckdateien, Bilder und Texte:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.de). Nachdrucken, ändern und teilen ist erlaubt, mit Namensnennung, nicht kommerziell und unter derselben Lizenz.

Das Display, sein 3D-Modell und die Produktfotos gehören [Waveshare](https://www.waveshare.com) und sind nicht Teil dieses Repos.
Die Bilder zeigen das Display nur zur Veranschaulichung. Die Einzelheiten stehen in [LICENSE](LICENSE).
