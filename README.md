<div align="center">

# 🖥️ Desk Stand for the Waveshare ESP32-S3-Touch-LCD-4

🇬🇧 **English** · 🇩🇪 [Deutsch](README.de.md)

**A 3D-printable enclosure for the 4-inch touch display, designed in conversation with an AI.**<br>
Every dimension lives in Python, every requirement is a test, and no part needs support material.

![FreeCAD 1.1](https://img.shields.io/badge/FreeCAD-1.1-e08a26?style=flat-square&logo=freecad&logoColor=white)
![Python](https://img.shields.io/badge/Python-parametric-222222?style=flat-square&logo=python&logoColor=white)
![No supports](https://img.shields.io/badge/print-no%20supports-e08a26?style=flat-square)
![Test-driven](https://img.shields.io/badge/design-test--driven-222222?style=flat-square)
![Claude Code](https://img.shields.io/badge/built%20with-Claude%20Code-e08a26?style=flat-square&logo=claude&logoColor=white)
![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY--NC--SA%204.0-222222?style=flat-square)

<img src="gehaeuse/bilder/uebersicht.png" alt="All four versions side by side: fit test, wedge, stand, two-part" width="100%">

<sub>Left to right: v1 fit test · v2 wedge · v3 stand · v4 two-part (black + orange)</sub>

</div>

---

## ✨ At a glance

- 📐 **45° tilt.** The display leans back on the desk, easy to read and easy to touch.
- 🪟 **Flush glass.** It sits in a precise pocket with 0.25 mm clearance per side, taped to an adhesive frame on three sides.
- 🔌 **USB-C from the side.** Even regular cables with bulky overmolding plug in all the way.
- 🔘 **PWR, RESET and BOOT** stay reachable from outside.
- 🖨️ **No supports.** Every overhang is 45° or less, or a short bridge. A test checks this.
- 🧱 **Built for tapping.** A fillet and two gussets relieve the joint above the foot. The stand only tips at about 3.7 N, roughly 370 g of pressure on the top of the glass.
- 🎨 **Two colours without a multi-colour printer.** In v4 a black stand and an orange housing are pinned and glued together.

<table>
<tr>
<td width="33%"><img src="gehaeuse/bilder/v4-vorn.png" alt="v4 from the front"></td>
<td width="33%"><img src="gehaeuse/bilder/v4-explosion.png" alt="v4 exploded: pins on the housing, holes in the stand"></td>
<td width="33%"><img src="gehaeuse/bilder/v3-staender-hinten.png" alt="v3 from behind with fillet and gussets"></td>
</tr>
<tr>
<td align="center"><sub>v4 from the front</sub></td>
<td align="center"><sub>v4 exploded: two pins, one glue gap</sub></td>
<td align="center"><sub>v3 from behind: fillet and gussets</sub></td>
</tr>
</table>

---

## 🧬 From v1 to v4

| | Version | Idea | Status |
|:---:|---|---|---|
| <img src="gehaeuse/bilder/v1-passprobe.png" width="150"> | **v1 fit test**<br>`v1-passprobe` | Test first, then print. A 20 mm tall frame ring with the glass pocket, adhesive frame, USB cut-out and button holes. | ✅ printed, the display fits perfectly |
| <img src="gehaeuse/bilder/v2-keil-iso.png" width="150"> | **v2 wedge**<br>`v2-keil` | The direct approach: a solid 45° wedge in one piece. Works, but looks bulky. | ✔️ done, superseded |
| <img src="gehaeuse/bilder/v3-staender-vorn.png" width="150"> | **v3 stand**<br>`v3-staender` | A slim plate on a flat foot. An R10 fillet and two 45° gussets take the load when you tap. | 🖨️ test print running |
| <img src="gehaeuse/bilder/v4-explosion.png" width="150"> | **v4 two-part**<br>`v4-staender-schwarz`<br>`v4-gehaeuse-orange` | Like v3, but in two colours. The housing drops into a V-cradle, slides down the slope onto two pins and gets glued. | 🆕 ready to print |

<details>
<summary><b>Size, weight and stability</b></summary>

| | Size (W × D × H) | Weight¹ | Tips at² |
|---|---|---|---|
| v1 fit test | 89.7 × 89.7 × 20.0 mm | ≈ 18 g | – |
| v2 wedge | 89.7 × 77.9 × 77.4 mm | ≈ 196 g | ≈ 2.1 N |
| v3 stand | 89.7 × 99.6 × 77.0 mm | ≈ 77 g | ≈ 3.8 N |
| v4 stand | 88.0 × 96.8 × 32.6 mm | ≈ 55 g | ≈ 3.6 N³ |
| v4 housing | 89.7 × 93.7 × 20.5 mm (as printed) | ≈ 33 g | |

¹ PLA, estimated at 70 % of solid material.<br>
² Force pressing straight into the glass at the top centre at which everything, display included (≈ 60 g), tips backwards. 1 N is about 100 g. Normal tapping is well below that.<br>
³ Stand and housing together.
</details>

---

## 🤖 How it was made

The enclosure was designed in conversation with [Claude Code](https://claude.com/claude-code).

- The AI writes the geometry as Python code for FreeCAD.
- It builds the models live in a running FreeCAD and renders preview images for review.
- Every requirement is written as a test first and only then built.

The base is Waveshare's official 3D model of the display. The tests check every version against it:

- Does the glass fit?
- Does nothing collide while the module is inserted?
- Does the USB plug go all the way in?
- Do the buttons and the flex cable stay clear?
- Does the part print without supports?
- How much force can the stand take before it tips?

```mermaid
flowchart LR
    P["parameter.py<br/>all dimensions"] --> R["rahmen.py<br/>glass pocket · adhesive frame<br/>USB · buttons"]
    W["Waveshare<br/>3D model"] --> T
    R --> V1["v1 fit test"] & V2["v2 wedge"] & V3["v3 stand"] & V4["v4 two-part"]
    V1 & V2 & V3 & V4 --> T{"57 tests<br/>fit · collision<br/>overhang · tipping"}
    T -->|green| B["build.py"]
    B --> F["STL · 3MF · STEP<br/>+ FreeCAD document"]
```

> 💡 **An example.** In v4 the pin holes first sat in the orange housing.
> The test "hole does not break into the cavity" failed, because the wall there is only 2.5 mm thick.
> So the pins now sit on the housing and the holes in the solid stand, with at least 1 mm of wall all around.
> The mistake was caught before a single gram of filament was wasted.

---

## 🖨️ Printing

The files in [`gehaeuse/`](gehaeuse) are already oriented correctly. Use the `.3mf` for your slicer, the `.stl` as an alternative and the `.step` for CAD.

> 🟢 **Bambu Lab:** [`gehaeuse/bambu-gesamtdruck.3mf`](gehaeuse/bambu-gesamtdruck.3mf) is a ready-made Bambu Studio project for the P1S with a 0.4 mm nozzle.
> It holds the complete print on four plates: v2 wedge, v3 stand, v4 stand (black) and v4 housing (orange).
> The v3 stand and the v4 stand already carry 4 walls and 25 % gyroid as per-object settings.

| Part | Orientation on the bed |
|---|---|
| v1 fit test | open back down |
| v2 wedge | base down |
| v3 stand | foot down |
| v4 stand (black) | foot down |
| v4 housing (orange) | back down, front up, like the fit test |

- **Material:** PLA or PETG.
- **Layer height:** 0.2 mm with a 0.4 mm nozzle.
- **Supports:** none.
- **For v3 and the v4 stand:** 4 walls and 20–25 % gyroid infill. When you tap, the load goes through the joint between plate and foot.

## 🔧 Assembly

1. **Pull off the green terminal plug** at the bottom of the module. It is not needed, and the adhesive frame runs through there. The pin header stays on the board.
2. **Insert the microSD card now** if you need one. Once glued in, you can no longer reach the slot.
3. **v4 only: glue the housing to the stand first.**
   1. Lay the orange housing into the cradle and slide it down until both pins sit in their holes.
   2. Fix it with gel superglue or two-part epoxy. The glue gap is 0.15 mm.
4. **Apply tape:** double-sided tape, 0.5 mm thick, on the left, right and bottom of the adhesive frame. Keep the top free, that is where the flex cable runs.
5. **Insert the display from the front**, with USB-C on the right, and press the glass in. It then sits flush.
6. **v3 and v4 only: stick four self-adhesive rubber feet**, Ø 10 mm, into the recesses underneath.

> The buttons sit about 7 mm deep behind 3.5 mm holes.
> A paper clip or a toothpick reaches them, a ballpoint pen tip probably won't.

---

## 🛠️ Build and modify it yourself

**You need:**

- **FreeCAD 1.1**, tested with 1.1.1 on macOS. The scripts use FreeCAD's own Python. If FreeCAD lives elsewhere, point `FREECAD_RES` to the folder that holds `lib/` and `bin/python`.
- **The display's 3D model.** It is not in this repo for copyright reasons. Download [Esp32-s3-touch-lcd-4_asm.zip](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-4/Esp32-s3-touch-lcd-4_asm.zip) from Waveshare and put it unchanged into `referenz/`.

```sh
cad/test.sh                 # all checks
cad/test.sh -k zweiteilig   # a single test file
cad/build.sh                # rebuild all print files and the FCStd into gehaeuse/
```

All dimensions live in [`cad/parameter.py`](cad/parameter.py). Change the values there, run the tests and rebuild.
The spreadsheet in the FreeCAD document only shows the dimensions and does not drive anything.

<details>
<summary><b>Build the FreeCAD document with colours</b></summary>

`cad/build.sh` runs without a GUI, so the document then has no colours.
For colours, build from FreeCAD's Python console:

```python
import sys; sys.path.insert(0, "/path/to/repo/cad")
import build; build.baue_alles(gui=True)
```

With `build.baue_alles(gui=True, mit_modul=True)` Waveshare's display model is added for viewing.
This needs the ZIP in `referenz/`. The document in this repo does not contain the model.
</details>

<details>
<summary><b>What the tests check</b></summary>

- **Glass:** at least 0.24 mm clearance and flush with the front.
- **Module:** no collision with Waveshare's model, including the path while inserting it.
- **USB-C:** at least 0.3 mm of air around an overmolded cable plug.
- **Buttons and flex cable:** stay clear. The flex cable to the display touches nothing.
- **Printing:** no overhangs that would need supports. Checked on the triangle mesh, grouped into regions.
- **v3:** the fillet and gussets at least halve the bending stress at the foot joint.
- **v4:** glue gap between 0.1 and 0.2 mm. The pins sit in their holes, with at least 1 mm of wall around each hole.
- **Stability:** tipping force above 2.5 N.
- **Export:** every print file is a closed mesh without non-manifold edges and lies flat on the bed.
</details>

<details>
<summary><b>Folders</b></summary>

The code is written in German. The names translate as follows.

```
cad/
├── parameter.py     all dimensions
├── rahmen.py        glass pocket, adhesive frame, USB and button cut-outs
├── gehaeuse.py      v2 wedge (Keil)
├── staender.py      v3 stand (Ständer)
├── zweiteilig.py    v4 two-part
├── referenz.py      loads the Waveshare model
├── pruefung.py      collisions, overhangs, tipping force
├── build.py         export of all versions
└── tests/
gehaeuse/            print files and gehaeuse-alle-versionen.FCStd (all versions)
└── bilder/          renders of all versions
referenz/            Waveshare model (download yourself) and a view of the adhesive zone
docs/superpowers/    design spec and implementation plan for v1 and v2 (German)
```
</details>

---

## 📄 License

- **Code** in `cad/`: [MIT](LICENSE).
- **Models, print files, images and text:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). You may print, remix and share them with attribution, non-commercially and under the same license.

The display, its 3D model and the product photos belong to [Waveshare](https://www.waveshare.com) and are not part of this repository.
The renders show the display for illustration only. Details are in [LICENSE](LICENSE).
