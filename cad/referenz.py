"""Waveshare-Referenzmodell und Ersatzkörper in Display-Koordinaten."""
import tempfile
import zipfile
from pathlib import Path

import FreeCAD
import Part
from FreeCAD import Placement, Rotation, Vector

from formen import rundrechteck

PROJEKT = Path(__file__).resolve().parent.parent
ZIP = PROJEKT / "referenz" / "Esp32-s3-touch-lcd-4_asm.zip"
CACHE = PROJEKT / "referenz" / "cache"
DOWNLOAD = "https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-4/Esp32-s3-touch-lcd-4_asm.zip"
GRUPPEN = ("glas", "platine", "bauteile", "usb", "taster", "klemme")


def modell_nach_display():
    """STEP (X, Y, Z) → Display (u = -X, v = -Y, w = Z - 2,5)."""
    return Placement(Vector(0, 0, -2.5), Rotation(Vector(0, 0, 1), 180))


def _gruppe(obj):
    label = obj.Label
    eltern = [p.Label for p in obj.InListRecursive]
    if label.startswith("TL040") or label == "EVA":
        return "glas"
    if label == "BOARD":
        return "platine"
    if "H1_ASM" in eltern:
        return "usb"
    if label.startswith("TACT-SWITCH"):
        return "taster"
    if label.startswith("XK15EDGR"):
        return "klemme"
    return "bauteile"


def baue_cache():
    import Import

    if not ZIP.exists():
        raise FileNotFoundError(
            f"3D-Modell des Displays fehlt: {ZIP.name} von {DOWNLOAD} laden und nach referenz/ legen.")
    CACHE.mkdir(parents=True, exist_ok=True)
    gruppen = {g: [] for g in GRUPPEN}
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(ZIP) as z:
            name = [n for n in z.namelist() if n.lower().endswith(".stp")][0]
            z.extract(name, tmp)
        doc = FreeCAD.newDocument("waveshare_import")
        try:
            Import.insert(str(Path(tmp) / name), doc.Name)
            trafo = modell_nach_display().toMatrix()
            for o in doc.Objects:
                if o.TypeId != "Part::Feature" or o.Shape.isNull() or not o.Shape.Solids:
                    continue
                s = o.Shape.copy()
                s.Placement = o.getGlobalPlacement()
                g = _gruppe(o)
                if g == "bauteile" and s.Volume <= 3:
                    continue
                gruppen[g].append(s.transformGeometry(trafo))
        finally:
            FreeCAD.closeDocument(doc.Name)
    for g, formen in gruppen.items():
        Part.makeCompound(formen).exportBrep(str(CACHE / f"{g}.brep"))


def lade_modul():
    if not all((CACHE / f"{g}.brep").exists() for g in GRUPPEN):
        baue_cache()
    modul = {}
    for g in GRUPPEN:
        s = Part.Shape()
        s.read(str(CACHE / f"{g}.brep"))
        modul[g] = s
    return modul


def glas_echt(p):
    """Echtes Deckglas: 84,2 × 84,2 × glasdicke, Ecken R glas_r, Unterseite bei w = 0."""
    b = 2 * p.glas_u
    h = p.glas_v_oben - p.glas_v_unten
    mitte = (0, (p.glas_v_oben + p.glas_v_unten) / 2, 0)
    return rundrechteck(b, h, p.glas_r, mitte, "uv").extrude(Vector(0, 0, p.glasdicke))


def usb_stecker(p):
    """Umspritzung eines USB-C-Kabelsteckers (12,35 × 6,5, R 1,5), von der Buchse 25 mm nach außen."""
    f = rundrechteck(12.35, 6.5, 1.5, (p.usb_mund_u, p.usb_v, p.usb_w), "vw")
    return f.extrude(Vector(25, 0, 0))
