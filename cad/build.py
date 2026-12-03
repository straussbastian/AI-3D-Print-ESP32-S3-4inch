"""Baut alle Versionen, exportiert die Druckdateien (STL, 3MF, STEP) und ein FreeCAD-Dokument mit allen Versionen.

    v1  Passprobe (20-mm-Rahmenring zum Testen der Glaspassung)
    v2  Keil (45°-Gehäuse in einem Stück)
    v3  Ständer (schlanke Platte auf Fuß, Hohlkehle, Stützkeile)
    v4  zweiteilig (schwarzer Ständer + oranges Gehäuse, gesteckt und verklebt)

Aufruf: cad/build.sh [ausgabeordner]  (mit Farben: in FreeCAD build.baue_alles(gui=True))
"""
from pathlib import Path

import FreeCAD  # muss vor Mesh/Part geladen werden, sonst Absturz
import Mesh  # noqa: F401
import MeshPart
from FreeCAD import Placement, Rotation, Vector

import dataclasses

import Part

from parameter import Parameter
import gehaeuse
import rahmen
import referenz
import staender
import zweiteilig

PROJEKT = Path(__file__).resolve().parent.parent
AUSGABE = PROJEKT / "gehaeuse"
FCSTD = "gehaeuse-alle-versionen.FCStd"
ABSTAND = 120.0  # Versatz der Versionen nebeneinander im FreeCAD-Dokument
ORANGE, SCHWARZ, BLAU = (0.85, 0.55, 0.15), (0.13, 0.13, 0.13), (0.1, 0.3, 0.7)


def exportiere(form, name, ausgabe):
    ausgabe = Path(ausgabe)
    ausgabe.mkdir(parents=True, exist_ok=True)
    netz = MeshPart.meshFromShape(Shape=form, LinearDeflection=0.02, AngularDeflection=0.1)
    pfade = [ausgabe / f"{name}.stl", ausgabe / f"{name}.3mf", ausgabe / f"{name}.step"]
    netz.write(str(pfade[0]))
    netz.write(str(pfade[1]))
    form.exportStep(str(pfade[2]))
    return pfade


def passprobe_druckfertig(p):
    """Passprobe in Druckausrichtung: offene Rückseite auf dem Bett (z = 0), Front oben."""
    ring = rahmen.rahmen_ring(p)
    ring.translate(Vector(0, 0, -ring.BoundBox.ZMin))
    return ring


def druckteile(p):
    """Alle Druckteile in Drucklage, als {Dateiname: Form}."""
    return {
        "v1-passprobe": passprobe_druckfertig(p),
        "v2-keil": gehaeuse.gehaeuse_welt(p),
        "v3-staender": staender.staender_welt(p),
        "v4-staender-schwarz": zweiteilig.staender_welt(p),
        "v4-gehaeuse-orange": zweiteilig.gehaeuse_druck(p),
    }


def _parameter_tabelle(doc, p):
    tabelle = doc.addObject("Spreadsheet::Sheet", "Parameter")
    tabelle.set("A1", "Name")
    tabelle.set("B1", "Wert")
    tabelle.set("C1", "Einheit")
    for i, feld in enumerate(dataclasses.fields(p), start=2):
        wert = getattr(p, feld.name)
        zahl = isinstance(wert, float)
        tabelle.set(f"A{i}", feld.name)
        tabelle.set(f"B{i}", str(wert) if zahl else "'" + str(wert))
        tabelle.set(f"C{i}", "mm" if zahl else "")
    tabelle.set("E1", "'Nur zur Übersicht: Werte in cad/parameter.py ändern, dann cad/build.sh ausführen.")
    return tabelle


def _ablegen(doc, name, label, form, versatz, farbe=None):
    """Form als Part::Feature ablegen, um `versatz` verschoben (die eigene Lage der Form bleibt erhalten)."""
    obj = doc.addObject("Part::Feature", name)
    obj.Shape = form
    obj.Placement = Placement(versatz, Rotation()).multiply(form.Placement)
    obj.Label = label
    return obj, farbe


def _modul_link(doc, name, label, modul, lage):
    link = doc.addObject("App::Link", name)
    link.LinkedObject = modul
    link.Placement = lage.multiply(modul.Placement)
    link.Label = label
    return link


def _module_ablegen(doc, p, x):
    """Display-Modul an v2 als Form, an v3 und v4 als Verknüpfung darauf."""
    pl = gehaeuse.display_platzierung(p)
    modul_form = Part.makeCompound(list(referenz.lade_modul().values()) + [referenz.glas_echt(p)])
    modul, _ = _ablegen(doc, "Modul_V2", "Display-Modul v2", modul_form.transformed(pl.toMatrix()), x(2))
    _modul_link(doc, "Modul_V3", "Display-Modul v3", modul, Placement(x(3) - x(2), Rotation()))
    pl_v4 = gehaeuse.display_platzierung(zweiteilig.p_b(p))
    _modul_link(doc, "Modul_V4", "Display-Modul v4", modul,
                Placement(x(4) - x(2), Rotation()).multiply(pl_v4).multiply(pl.inverse()))
    return modul


def baue_alles(ausgabe=AUSGABE, gui=False, p=None, mit_modul=False):
    """Alle Versionen bauen, als Druckdateien exportieren und gemeinsam als FreeCAD-Dokument speichern.

    mit_modul=True legt das Display-Modell von Waveshare zur Ansicht dazu. Es gehört Waveshare,
    deshalb ist es im veröffentlichten Dokument nicht enthalten.
    """
    p = p or Parameter()
    ausgabe = Path(ausgabe)
    teile = druckteile(p)
    for name, form in teile.items():
        exportiere(form, name, ausgabe)

    name = "Gehaeuse"
    if name in FreeCAD.listDocuments():
        FreeCAD.closeDocument(name)
    doc = FreeCAD.newDocument(name)
    x = lambda i: Vector((i - 2) * ABSTAND, 0, 0)  # v1 links, v4 rechts
    gefaerbt = [
        _ablegen(doc, "V1_Passprobe", "v1 Passprobe", teile["v1-passprobe"], x(1), ORANGE),
        _ablegen(doc, "V2_Keil", "v2 Keil", teile["v2-keil"], x(2), ORANGE),
        _ablegen(doc, "V3_Staender", "v3 Ständer", teile["v3-staender"], x(3), ORANGE),
        _ablegen(doc, "V4_Staender", "v4 Ständer (schwarz)", teile["v4-staender-schwarz"], x(4), SCHWARZ),
        _ablegen(doc, "V4_Gehaeuse", "v4 Gehäuse (orange)", zweiteilig.gehaeuse_welt(p), x(4), ORANGE),
    ]
    modul = _module_ablegen(doc, p, x) if mit_modul else None
    _parameter_tabelle(doc, p)
    doc.recompute()

    if gui:
        import FreeCADGui
        for obj, farbe in gefaerbt:
            obj.ViewObject.ShapeColor = farbe
        if modul:
            modul.ViewObject.ShapeColor = BLAU
            modul.ViewObject.Transparency = 70
        ansicht = FreeCADGui.getDocument(name).ActiveView
        ansicht.viewIsometric()
        ansicht.fitAll()

    fcstd = ausgabe / FCSTD
    doc.saveAs(str(fcstd))
    if not gui:
        FreeCAD.closeDocument(doc.Name)
    return fcstd


if __name__ == "__main__":
    import sys
    print(baue_alles(sys.argv[1] if len(sys.argv) > 1 else AUSGABE))
