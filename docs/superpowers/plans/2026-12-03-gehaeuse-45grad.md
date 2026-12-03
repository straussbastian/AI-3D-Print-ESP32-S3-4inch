# 45°-Tischgehäuse ESP32-S3-Touch-LCD-4 – Umsetzungsplan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ein druckfertiges, stützfreies 45°-Tischgehäuse mit Kleberahmen an drei Seiten, USB-C- und Tasterzugang rechts, plus eine Passprobe (Rahmenring 20 mm), gebaut und geprüft in FreeCAD.

**Architecture:** Python-Skripte im Ordner `cad/` erzeugen die Geometrie mit dem Part-Modul von FreeCAD (keine PartDesign-Features). Alle Formelemente des Rahmens werden im Display-Koordinatensystem gebaut und von Passprobe und Gehäuse gemeinsam genutzt. Das Gehäuse wird erst am Ende in die 45°-Lage gesetzt. Geprüft wird ohne Oberfläche (`unittest` mit FreeCADs Python) gegen das offizielle Waveshare-STEP-Modell. Angezeigt wird das Ergebnis über das FreeCAD-MCP in der laufenden FreeCAD-Oberfläche.

**Tech Stack:** FreeCAD 1.1.1 (`/Applications/FreeCAD.app`), dessen Python mit `Part`, `Import`, `Mesh`, `MeshPart`; `unittest` (pytest ist dort nicht installiert).

**Spec:** `docs/superpowers/specs/2026-12-03-gehaeuse-45grad-design.md`

## Änderung nach der Passprobe (03.12.2026)

Passprobe passt. Bastian zieht den grünen Klemmstecker ab: `stecker_luecke = 0`, unterer Kleberahmen durchgehend. `stecker_ersatz` entfällt in Code und Tests; im Test `test_kleberahmen_drei_seiten` ist (0, −39, −1,5) jetzt Material.

## Global Constraints

- Alle Maße in mm. Werte aus der Spec, Tabelle „Parameter (Startwerte)“, unverändert übernehmen.
- **Display-Koordinaten (u, v, w):** von vorn gesehen u nach rechts (USB-Seite +u), v nach oben entlang der Schräge, w aus dem Glas heraus. Ursprung: Mitte der aktiven Fläche, **w = 0 ist die Glasunterseite** (Bezugsebene der Spec).
- **Modell → Display:** Waveshare-STEP-Koordinaten (X, Y, Z) werden mit `Placement(Vector(0, 0, -2.5), Rotation(Vector(0, 0, 1), 180))` umgerechnet (u = −X, v = −Y, w = Z − 2,5).
- **Welt-Koordinaten (x, y, z):** x = u, y nach hinten, z nach oben, Tisch bei z = 0. Display → Welt ist eine Drehung um x um +45° plus Verschiebung (siehe Task 3).
- Gehäusefront (Glasoberfläche) liegt bei w = `glasdicke` = 1,0; Oberseite Kleberahmen bei w = −`klebeband` = −0,5.
- Prüfungen laufen mit `cad/test.sh` (FreeCADs Python + `unittest`).
- Ausgabe-Dateien nach `gehaeuse/` im Projektordner.
- Der Projektordner heißt `waveshare 3d print 4"` (mit Anführungszeichen): Pfade in Shell-Befehlen immer quoten.
- **Kein `git commit` ohne Bastians Freigabe.**

## Review Focus

1. **Echtes Gerät weicht vom STEP ab** (Flexband reicht bei Bastian fast an die Glaskante, Klemmstecker fehlt im Modell): oben muss ein Streifen bis 0,5 mm über die Glaskante frei sein, unten muss ein Ersatzklotz für den Stecker passen → `test_flexband_frei`, `test_modul_kollisionsfrei` (Task 2, Task 3).
2. **Größerer USB-Kabelstecker** (Umspritzung bis 12,35 × 6,5 mm): muss bis an die Buchse reichen, mit ≥ 0,3 mm Luft → `test_usb_stecker_passt` (Task 2, Task 3).
3. **Glas klemmt oder wackelt**: ringsum ≥ 0,25 mm Spiel, keine Überschneidung → `test_glas_passt` (Task 2).
4. **Glas steht über oder liegt zu tief**: Glasoberfläche bündig mit der Gehäusefront → `test_glas_buendig` (Task 2).
5. **Druck braucht doch Stützen**: keine nach unten zeigende Fläche steiler als ca. 48°, außer Brücken ≤ 15 mm → `test_druckbar_ohne_stuetzen` (Task 2, Task 3).

---

### Task 1: Parameter, Referenzmodell und Prüfwerkzeug

**Files:**
- Create: `cad/test.sh`, `cad/parameter.py`, `cad/referenz.py`, `cad/pruefung.py`, `cad/tests/test_referenz.py`, `.gitignore`

**Interfaces:**
- Produces:
  - `parameter.A = 0.5 ** 0.5`
  - `parameter.Parameter` (frozen dataclass) mit den Feldern unten und den abgeleiteten Properties `front_w` (= glasdicke), `rahmen_oben_w` (= −klebeband), `rahmen_unten_w` (= −klebeband − rahmen_dicke), `tasche_u` (= glas_u + glasspiel), `tasche_v_unten`, `tasche_v_oben`, `aussen_u` (= tasche_u + wand), `aussen_v_unten`, `aussen_v_oben`, `hohlraum_w` (= −hohlraum_tiefe), `hohlraum_v_oben` (= tasche_v_oben + flexband_freiraum)
  - `referenz.lade_modul() -> dict[str, Part.Shape]` mit den Schlüsseln `glas`, `platine`, `bauteile`, `usb`, `taster`, `klemme`, alle in Display-Koordinaten
  - `referenz.stecker_ersatz(p) -> Part.Shape`, `referenz.glas_echt(p) -> Part.Shape`, `referenz.usb_stecker(p) -> Part.Shape`
  - `pruefung.ist_material(form, punkt) -> bool`, `pruefung.ist_frei(form, u0, u1, v0, v1, w0, w1) -> bool`, `pruefung.kollisionen(form, teile, frei_box) -> list[int]`, `pruefung.einsetzweg(teile, w_oben=5.0) -> list[Part.Shape]`, `pruefung.ueberhaenge(form, oben, steil=0.75, bruecke=15.0, bett=0.01) -> list[int]`

Felder von `Parameter` (Startwerte):

```python
glasdicke=1.0; klebeband=0.5; glasspiel=0.25; wand=2.5; rahmen_dicke=2.0
hohlraum_tiefe=17.0; flexband_freiraum=0.5; passprobe_tiefe=20.0; kinn=14.0
usb_breite=13.0; usb_hoehe=7.5; usb_r=2.0; taster_bohrung=3.5; stecker_luecke=42.0
glas_u=42.1; glas_v_unten=-41.27; glas_v_oben=42.93; glas_r=2.2; tasche_r=2.5
rahmen_innen_links=-37.99; rahmen_innen_rechts=38.30; rahmen_innen_unten=-36.89
usb_mund_u=36.98; usb_v=-9.88; usb_w=-8.97
taster_u=38.02; taster_v=(15.48, 22.68, 29.88); taster_namen=("BOOT", "RST", "PWR"); taster_w=-9.55
boden=2.5; fuss_d=10.0; fuss_tiefe=1.0
schrift="/System/Library/Fonts/Supplemental/Arial Bold.ttf"; schrift_hoehe=2.5; schrift_tiefe=0.4
```

- [ ] **Step 1: Testlauf-Skript und Ausschluss anlegen**

`cad/test.sh` (ausführbar):

```sh
#!/bin/sh
B=/Applications/FreeCAD.app/Contents/Resources
cd "$(dirname "$0")" && PYTHONPATH="$B/lib:." exec "$B/bin/python" -m unittest discover -s tests -v "$@"
```

`.gitignore` enthält `referenz/cache/` und `__pycache__/`.

- [ ] **Step 2: Fehlschlagende Tests schreiben** – `cad/tests/test_referenz.py`

```python
def test_glas_lage(self):        # modul["glas"].BoundBox
    # XMin/XMax == ∓42.1, YMin == -41.27, YMax == 42.93, ZMax == 0.7 (Modellglas), alles ±0.02
def test_usb_lage(self):         # modul["usb"].BoundBox
    # XMax == p.usb_mund_u (36.98); (YMin+YMax)/2 == p.usb_v (-9.88); ZMin == -10.55;
    # p.usb_w == ZMin + 3.16/2 (Schalenhöhe 3,16)  — alles ±0.02
def test_taster_lage(self):      # 3 Solids in modul["taster"]
    # max XMax == p.taster_u (38.02); sortierte v-Mitten == p.taster_v  (±0.02)
def test_stecker_ersatz(self):   # BoundBox == u[-19.65, 18.35], v[p.glas_v_unten+0.5, -25.65], w[-14.3, -2.5]
def test_glas_echt(self):        # BoundBox == u ±42.1, v[-41.27, 42.93], w[0, 1.0]; Volume ≈ 84.2*84.2*1.0 − Eckenabzug (> 7080)
```

- [ ] **Step 3: Test laufen lassen, er muss fehlschlagen**

Run: `cad/test.sh -k test_referenz`
Expected: FAIL / ImportError (`parameter`, `referenz` fehlen)

- [ ] **Step 4: `parameter.py`, `referenz.py`, `pruefung.py` implementieren**

- `referenz.lade_modul()`: liest `referenz/cache/<schlüssel>.brep`. Fehlt der Cache, baut ihn `baue_cache()`: STEP aus `referenz/Esp32-s3-touch-lcd-4_asm.zip` in ein Temp-Verzeichnis entpacken, mit `Import.insert` laden, jede `Part::Feature` mit `getGlobalPlacement()` in Weltlage holen, dann gruppieren: Label beginnt mit `TL040` oder ist `EVA` → `glas`; `BOARD` → `platine`; ein Elternteil heißt `H1_ASM` → `usb`; Label beginnt mit `TACT-SWITCH` → `taster`; Label beginnt mit `XK15EDGR` → `klemme`; sonst, falls Volumen > 3 mm³ → `bauteile`. Jede Gruppe als Compound mit Modell → Display transformieren und als BREP speichern. Dauert beim ersten Mal ca. 75 s.
- `stecker_ersatz`: Quader wie im Test. `glas_echt`: 84,2 × 84,2 × `glasdicke`, senkrechte Kanten R `glas_r`. `usb_stecker`: gerundetes Rechteck 12,35 (v) × 6,5 (w), R 1,5, um (`usb_v`, `usb_w`), entlang u von `usb_mund_u` bis `usb_mund_u` + 25.
- `pruefung.ist_frei`: Volumen von `form.common(box) < 1e-6`. `ist_material`: `form.isInside(Vector(*punkt), 1e-6, True)`.
- `kollisionen`: für jedes Solid aller `teile` zuerst prüfen, ob seine BoundBox ganz in `frei_box` liegt (dann überspringen), sonst exakt `common` > 1e-6 → Index merken.
- `einsetzweg`: BoundBox jedes Solids als Quader, in w bis `w_oben` verlängert.
- `ueberhaenge`: Flächennormalen auf einem 5×5-Raster im Parameterbereich abtasten. Eine Fläche zählt als Überhang, wenn eine Normale · `oben` < −`steil`, die Fläche nicht auf dem Bett liegt (ihre min. Höhe entlang `oben` liegt mehr als `bett` über dem tiefsten Punkt der Form) und beide horizontalen Ausdehnungen ihrer BoundBox größer als `bruecke` sind.

- [ ] **Step 5: Tests laufen lassen, sie müssen bestehen**

Run: `".../cad/test.sh" -k test_referenz`
Expected: 5 Tests OK

---

### Task 2: Kleberahmen-Formelemente und Passprobe

**Files:**
- Create: `cad/rahmen.py`, `cad/build.py`, `cad/tests/test_rahmen.py`

**Interfaces:**
- Consumes: alles aus Task 1
- Produces:
  - `rahmen.bearbeite(rohling: Part.Shape, p) -> Part.Shape`: zieht Tasche und Hohlraum ab, fügt den Kleberahmen hinzu, zieht USB-Durchbruch und Tasterbohrungen ab (alles in Display-Koordinaten)
  - `rahmen.hohlraum(p, w_unten: float) -> Part.Shape`, `rahmen.rahmen_ring(p) -> Part.Shape`
  - `build.exportiere(form, name, ausgabe: Path) -> list[Path]` (.stl, .3mf, .step), `build.baue_passprobe(ausgabe: Path) -> list[Path]`

Geometrie (Display-Koordinaten, `p` = `Parameter()`):
- **Tasche:** Grundfläche u ±`tasche_u`, v [`tasche_v_unten`, `tasche_v_oben`], Ecken R `tasche_r`; w von `rahmen_oben_w` bis `front_w` + 1.
- **Hohlraum:** gleiche Grundfläche, aber oben bis `hohlraum_v_oben`; w von `w_unten` bis `rahmen_oben_w`.
- **Kleberahmen:** vier Prismen, Querschnitt mit 45°-Fase unten:
  - links, Querschnitt (u, w): (−tasche_u, −0,5) → (rahmen_innen_links, −0,5) → (rahmen_innen_links, −2,5) → (−tasche_u, −2,5 − (tasche_u + rahmen_innen_links)), entlang v über [tasche_v_unten, tasche_v_oben]
  - rechts spiegelbildlich mit `rahmen_innen_rechts`
  - unten links / unten rechts, Querschnitt (v, w) analog mit `rahmen_innen_unten`, entlang u über [−tasche_u, −stecker_luecke/2] bzw. [stecker_luecke/2, tasche_u]
  - oben: **keiner**
- **USB-Durchbruch:** gerundetes Rechteck `usb_breite` (v) × `usb_hoehe` (w), R `usb_r`, Mitte (`usb_v`, `usb_w`), entlang u von 36,0 bis `aussen_u` + 1.
- **Tasterbohrungen:** Zylinder Ø `taster_bohrung` entlang u von 38,5 bis `aussen_u` + 1 an (v_i, `taster_w`).
- **Passprobe** = `bearbeite(Quader u ±aussen_u, v [aussen_v_unten, aussen_v_oben], w [front_w − passprobe_tiefe, front_w], p)`, Hohlraum dabei bis unter den Quader verlängert (hinten offen).

- [ ] **Step 1: Fehlschlagende Tests schreiben** – `cad/tests/test_rahmen.py` (Ring = `rahmen_ring(p)`, Modul = `lade_modul()`)

```python
def test_ring_gueltig(self):           # isValid, 1 Solid, BoundBox u ±44.85, v[-44.02, 45.68], w[-19.0, 1.0]
def test_glas_passt(self):             # glas_echt ∩ Ring < 1e-6; glas_echt.distToShape(Ring)[0] >= 0.24
def test_glas_buendig(self):           # glas_echt.BoundBox.ZMax == Ring.BoundBox.ZMax (±0.01)
def test_kleberahmen_drei_seiten(self):
    # Material bei (-40.0,0,-1.5), (40.2,0,-1.5), (-30,-39,-1.5), (30,-39,-1.5)
    # frei bei (0,-39,-1.5) [Steckerlücke], (0,41.5,-1.5), (-30,41.5,-1.5) [oben kein Rahmen]
def test_flexband_frei(self):          # ist_frei(Ring, -37.9, 38.2, 36.9, 43.1, -19.0, -0.01)
                                       # und ist_frei(Ring, -37.9, 38.2, 43.1, 43.6, -19.0, -0.51)  (Freiraum über die Taschenkante)
def test_modul_kollisionsfrei(self):   # kollisionen(Ring, alle Modul-Solids + stecker_ersatz, frei_box) == []
def test_einsetzweg_frei(self):        # kollisionen(Ring, einsetzweg(glas∩{w<0} + übrige Gruppen + stecker_ersatz), frei_box) == []
def test_usb_stecker_passt(self):      # kollisionen(Ring, [usb_stecker]) == []; usb_stecker.distToShape(Ring)[0] >= 0.3
def test_taster_erreichbar(self):      # für jedes v_i: ist_frei(Ring, 38.1, 46.0, v_i-1.2, v_i+1.2, taster_w-1.2, taster_w+1.2)
def test_druckbar_ohne_stuetzen(self): # ueberhaenge(Ring, oben=Vector(0,0,1)) == []  (Rückseite auf dem Bett)
```

`frei_box` = BoundBox u [−37,9, 38,2], v [−36,8, 43,1], w [−19, 0,7], darin liegt kein Gehäusematerial.

- [ ] **Step 2: Tests laufen lassen, sie müssen fehlschlagen**

Run: `".../cad/test.sh" -k test_rahmen` → Expected: FAIL (`rahmen` fehlt)

- [ ] **Step 3: `rahmen.py` implementieren** (Formelemente wie oben, `bearbeite` und `rahmen_ring`)

- [ ] **Step 4: Tests laufen lassen, sie müssen bestehen**

Run: `".../cad/test.sh" -k test_rahmen` → Expected: 10 Tests OK. Wenn ein Kollisionstest scheitert: Index der kollidierenden Teile ausgeben, Ursache benennen. Werte nur ändern, wenn die Spec das zulässt, sonst Bastian fragen.

- [ ] **Step 5: `build.exportiere` und `build.baue_passprobe` implementieren und ausführen**

- Vernetzung mit `MeshPart.meshFromShape(form, LinearDeflection=0.02, AngularDeflection=0.1)`, STL und 3MF über `Mesh.Mesh.write`, STEP über `form.exportStep`.
- Die Passprobe wird so verschoben, dass w_min auf z = 0 liegt (Druckausrichtung: Rückseite aufs Bett).
- Ausgabe: `gehaeuse/passprobe.stl`, `.3mf`, `.step`.
- Prüfen: `Mesh.Mesh("gehaeuse/passprobe.stl")` ist `isSolid()`, hat keine `hasNonManifolds()`, BoundBox z [0, 20].

- [ ] **Step 6: In der FreeCAD-Oberfläche zeigen**

Über das MCP (`execute_python`): `cad/` in `sys.path` aufnehmen, alle `cad`-Module mit `importlib.reload` neu laden. Dokument `Passprobe` mit Passprobe, Referenzmodul (halbtransparent) und echtem Glas anlegen, isometrischen Screenshot nach `gehaeuse/passprobe.png` speichern.

- [ ] **Step 7: HALT – Passprobe von Bastian drucken lassen**

Bastian bekommt `gehaeuse/passprobe.3mf` und die Prüfliste aus der Spec: Glas passt und liegt bündig, Modul geht durch, Flexband frei, USB-Stecker steckt voll, Taster erreichbar. Seine Rückmeldung in die Parameter einarbeiten, die Tests erneut laufen lassen, dann Task 3.

---

### Task 3: Gehäusekeil

**Files:**
- Create: `cad/gehaeuse.py`, `cad/tests/test_gehaeuse.py`

**Interfaces:**
- Consumes: `rahmen.bearbeite`, `rahmen.hohlraum`, alles aus Task 1
- Produces:
  - `gehaeuse.display_platzierung(p) -> FreeCAD.Placement`: Drehung `Rotation(Vector(1,0,0), 45)`; die Verschiebung bringt den Punkt (0, `aussen_v_unten`, `front_w`) nach (0, 0, `kinn`)
  - `gehaeuse.beschriftung(p) -> list[Part.Shape]`: 3 Gravur-Körper
  - `gehaeuse.gehaeuse_welt(p) -> Part.Shape`, `gehaeuse.gehaeuse_display(p) -> Part.Shape` (= Welt-Form, mit der inversen Platzierung zurückgerechnet)

Geometrie:
- **Keilrohling:** Seitenprofil in (y, z), in x über ±`aussen_u` extrudiert. Eckpunkte: A (0, 0) → B (0, kinn) → C = Welt von (v = aussen_v_oben, w = front_w) → D = Welt von (v = aussen_v_oben, w = hohlraum_w − wand) → E (y_D, 0). Bei kinn = 14 ergibt das etwa 89,7 × 77,9 × 77,4 mm (B × T × H).
- Ablauf: Rohling (Welt) mit der inversen Platzierung in Display-Koordinaten rechnen → `bearbeite(…, p)` mit Hohlraum von w = `hohlraum_w` → Gravuren abziehen → zurück in die Welt → Gummifuß-Mulden abziehen.
- **Gravur:** `Part.makeWireString(name, schrift, schrift_hoehe)` zu Flächen, `schrift_tiefe` tief in die rechte Außenwand (u = `aussen_u`). Text läuft entlang −w und beginnt bei w = −12,0, mittig auf v_i.
- **Gummifüße:** 4 Zylinder Ø `fuss_d`, `fuss_tiefe` tief, von z = 0 nach oben, bei x = ±(aussen_u − 10), y = 10 und y = y_D − 10.

- [ ] **Step 1: Fehlschlagende Tests schreiben** – `cad/tests/test_gehaeuse.py`

```python
def test_platzierung(self):            # multVec((0, aussen_v_unten, front_w)) ≈ (0, 0, kinn); Rotation.multVec((0,0,1)) ≈ (0, -A, A)
def test_gehaeuse_gueltig(self):       # isValid, 1 Solid; Welt-BoundBox x ±44.85, ZMin 0, ZMax ≈ kinn + 89.7*A (±0.05)
def test_hohlraum_ueber_boden(self):   # hohlraum(p, hohlraum_w) in Welt: BoundBox.ZMin >= p.boden
def test_modul_kollisionsfrei(self):   # wie Task 2, mit gehaeuse_display(p), frei_box w-Untergrenze -16.9
def test_einsetzweg_frei(self):        # wie Task 2
def test_usb_stecker_passt(self):      # wie Task 2
def test_taster_erreichbar(self):      # wie Task 2, Kanal bis u = 46.0 (durch die Außenwand)
def test_flexband_frei(self):          # wie Task 2, mit gehaeuse_display und w-Untergrenze -16.9
def test_beschriftung(self):           # 3 Körper; je Körper: XMax ≈ aussen_u (±0.5) und common mit dem Rohling > 0.5 mm³
def test_druckbar_ohne_stuetzen(self): # ueberhaenge(gehaeuse_welt, oben=Vector(0,0,1)) == []
```

- [ ] **Step 2: Tests laufen lassen, sie müssen fehlschlagen**

Run: `".../cad/test.sh" -k test_gehaeuse` → Expected: FAIL (`gehaeuse` fehlt)

- [ ] **Step 3: `gehaeuse.py` implementieren**

- [ ] **Step 4: Tests laufen lassen, sie müssen bestehen**

Run: `".../cad/test.sh" -k test_gehaeuse` → Expected: 10 Tests OK. Scheitert nur `test_beschriftung` an unsauberer Geometrie, wird die Gravur weggelassen (so erlaubt die Spec), und Bastian erfährt das.

- [ ] **Step 5: Ganze Testsammlung laufen lassen**

Run: `".../cad/test.sh"` → Expected: alle Tests OK

---

### Task 4: FreeCAD-Dokument, Export und Anzeige

**Files:**
- Modify: `cad/build.py`
- Create: `cad/tests/test_export.py`

**Interfaces:**
- Consumes: `gehaeuse.gehaeuse_welt`, `gehaeuse.display_platzierung`, `rahmen.rahmen_ring`, `build.exportiere`, `referenz.lade_modul`
- Produces: `build.baue_alles(ausgabe: Path, gui: bool = False) -> Path` (Pfad der FCStd)

- [ ] **Step 1: Fehlschlagenden Test schreiben** – `cad/tests/test_export.py`

```python
def test_baue_alles(self):  # in tempfile.TemporaryDirectory()
    # Dateien existieren: gehaeuse-45grad.FCStd/.stl/.3mf/.step, passprobe.stl/.3mf/.step
    # Mesh gehaeuse-45grad.stl: isSolid() True, hasNonManifolds() False, BoundBox.ZMin == 0 (±0.01)
    # FCStd enthält die Objekte "Gehaeuse", "Passprobe", "Modul", "Parameter" (Spreadsheet)
```

- [ ] **Step 2: Test laufen lassen, er muss fehlschlagen** – `".../cad/test.sh" -k test_export` → FAIL

- [ ] **Step 3: `baue_alles` implementieren**

- Dokument `Gehaeuse45` mit den Objekten:
  - `Gehaeuse` (Welt)
  - `Passprobe` (Welt, um x = +120 neben das Gehäuse gesetzt)
  - `Modul` (Referenzmodell plus `stecker_ersatz`, mit `display_platzierung` ins Gehäuse gesetzt, 70 % transparent)
  - `Parameter` (Spreadsheet mit allen Feldern von `Parameter`: Name, Wert, Einheit)
- Speichern als `gehaeuse-45grad.FCStd`, Exporte über `exportiere`.
- Bei `gui=True` zusätzlich isometrische Ansicht und `fitAll`.

- [ ] **Step 4: Test laufen lassen, er muss bestehen** – `".../cad/test.sh" -k test_export` → OK

- [ ] **Step 5: Echte Ausgabe erzeugen und in FreeCAD zeigen**

Über das MCP: Module neu laden, dann `build.baue_alles(Path(<projekt>/gehaeuse), gui=True)`. Screenshots isometrisch und von rechts (USB-Seite) nach `gehaeuse/` speichern und Bastian zeigen.

- [ ] **Step 6: Abschluss**

Volle Testsammlung grün melden, Dateien in `gehaeuse/` auflisten und Bastian fragen, ob committet werden soll.
