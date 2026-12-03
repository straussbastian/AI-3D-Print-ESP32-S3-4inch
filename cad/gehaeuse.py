"""45°-Gehäusekeil. Formelemente in Display-Koordinaten, Ergebnis in Welt-Koordinaten (Tisch bei z = 0)."""
import FreeCAD  # noqa: F401  (vor Part laden)
import Part
from FreeCAD import Matrix, Placement, Rotation, Vector

import rahmen


def display_platzierung(p):
    """Display → Welt: Drehung um x um 45°, untere Frontkante (aussen_v_unten, front_w) auf (y = 0, z = kinn)."""
    rot = Rotation(Vector(1, 0, 0), 45)
    ecke = rot.multVec(Vector(0, p.aussen_v_unten, p.front_w))
    return Placement(Vector(0, -ecke.y, p.kinn - ecke.z), rot)


def keil_rohling(p):
    """Seitenprofil A-B-C-D-E in (y, z), über die ganze Breite extrudiert (Welt)."""
    pl = display_platzierung(p)
    c = pl.multVec(Vector(0, p.aussen_v_oben, p.front_w))
    d = pl.multVec(Vector(0, p.aussen_v_oben, p.hohlraum_w - p.wand))
    profil = [(0, 0), (0, p.kinn), (c.y, c.z), (d.y, d.z), (d.y, 0)]
    x0 = -p.aussen_u
    punkte = [Vector(x0, y, z) for y, z in profil]
    flaeche = Part.Face(Part.makePolygon(punkte + [punkte[0]]))
    return flaeche.extrude(Vector(2 * p.aussen_u, 0, 0))


def beschriftung(p):
    """Gravur PWR / RST / BOOT in der rechten Außenwand, Text entlang -w ab w = -12, mittig auf dem Taster."""
    lage = Rotation(Vector(0, 0, -1), Vector(0, 1, 0), Vector(1, 0, 0), "ZXY")  # x→-w, y→+v, z→+u
    koerper = []
    for name, v in zip(p.taster_namen, p.taster_v):
        zeichen = Part.makeWireString(name, p.schrift, p.schrift_hoehe)
        flaechen = [Part.makeFace(wires, "Part::FaceMakerBullseye") for wires in zeichen if wires]
        text = Part.makeCompound(flaechen)
        bb = text.BoundBox
        m = Matrix()
        m.move(Vector(-bb.XMin, -(bb.YMin + bb.YMax) / 2, 0))
        text = text.transformed(m)
        ziel = Placement(Vector(p.aussen_u - p.schrift_tiefe, v, -12.0), lage)
        text = text.transformed(ziel.toMatrix())
        koerper.append(text.extrude(Vector(p.schrift_tiefe + 0.5, 0, 0)))
    return koerper


def fuesse(p, tiefe_y):
    x = p.aussen_u - 10
    return [Part.makeCylinder(p.fuss_d / 2, p.fuss_tiefe + 0.5, Vector(sx * x, y, -0.5), Vector(0, 0, 1))
            for sx in (-1, 1) for y in (10, tiefe_y - 10)]


def gehaeuse_welt(p):
    pl = display_platzierung(p)
    roh = keil_rohling(p)
    form = roh.transformed(pl.inverse().toMatrix())
    form = rahmen.bearbeite(form, p, p.hohlraum_w)
    form = form.cut(beschriftung(p))
    form = form.transformed(pl.toMatrix())
    form = form.cut(fuesse(p, roh.BoundBox.YMax))
    return form.removeSplitter()


def gehaeuse_display(p):
    return gehaeuse_welt(p).transformed(display_platzierung(p).inverse().toMatrix())
