"""Formelemente des Kleberahmens in Display-Koordinaten, gemeinsam für Passprobe und Gehäuse."""
import FreeCAD  # noqa: F401  (vor Part laden)
import Part
from FreeCAD import Vector

from formen import rundrechteck


def tasche(p):
    """Glastasche: von der Rahmenoberseite bis über die Front."""
    b = 2 * p.tasche_u
    h = p.tasche_v_oben - p.tasche_v_unten
    mitte = (0, (p.tasche_v_oben + p.tasche_v_unten) / 2, p.rahmen_oben_w)
    return rundrechteck(b, h, p.tasche_r, mitte, "uv").extrude(Vector(0, 0, p.front_w + 1 - p.rahmen_oben_w))


def hohlraum(p, w_unten):
    """Hohlraum unter dem Rahmen; oben um flexband_freiraum über die Taschenkante hinaus."""
    b = 2 * p.tasche_u
    h = p.hohlraum_v_oben - p.tasche_v_unten
    mitte = (0, (p.hohlraum_v_oben + p.tasche_v_unten) / 2, w_unten)
    return rundrechteck(b, h, p.tasche_r, mitte, "uv").extrude(Vector(0, 0, p.rahmen_oben_w - w_unten))


def _prisma(punkte, richtung):
    return Part.Face(Part.makePolygon([Vector(*q) for q in punkte] + [Vector(*punkte[0])])).extrude(richtung)


def kleberahmen(p):
    """Rahmen an drei Seiten (links, rechts, unten mit Steckerlücke), Unterseite mit 45°-Fase."""
    o, un = p.rahmen_oben_w, p.rahmen_unten_w
    tu = p.tasche_u
    v0 = p.tasche_v_unten
    v1 = p.hohlraum_v_oben  # bis an die Rückwand des Flexband-Freiraums, sonst nur Linienkontakt zum Taschenrand
    li, re, ui = p.rahmen_innen_links, p.rahmen_innen_rechts, p.rahmen_innen_unten
    laenge_v = Vector(0, v1 - v0, 0)
    links = _prisma([(-tu, v0, o), (li, v0, o), (li, v0, un), (-tu, v0, un - (tu + li))], laenge_v)
    rechts = _prisma([(tu, v0, o), (re, v0, o), (re, v0, un), (tu, v0, un - (tu - re))], laenge_v)
    halb = p.stecker_luecke / 2
    laenge_u = Vector(tu - halb, 0, 0)
    quer = lambda u: [(u, v0, o), (u, ui, o), (u, ui, un), (u, v0, un - (ui - v0))]
    unten_links = _prisma(quer(-tu), laenge_u)
    unten_rechts = _prisma(quer(halb), laenge_u)
    return links.fuse([rechts, unten_links, unten_rechts]).removeSplitter()


def usb_durchbruch(p):
    f = rundrechteck(p.usb_breite, p.usb_hoehe, p.usb_r, (36.0, p.usb_v, p.usb_w), "vw")
    return f.extrude(Vector(p.aussen_u + 1 - 36.0, 0, 0))


def taster_bohrungen(p):
    laenge = p.aussen_u + 1 - 38.5
    return [Part.makeCylinder(p.taster_bohrung / 2, laenge, Vector(38.5, v, p.taster_w), Vector(1, 0, 0))
            for v in p.taster_v]


def bearbeite(rohling, p, w_unten):
    """Tasche und Hohlraum abziehen, Kleberahmen ergänzen, USB-Durchbruch und Tasterbohrungen abziehen."""
    form = rohling.cut([tasche(p), hohlraum(p, w_unten)])
    form = form.fuse(kleberahmen(p))
    form = form.cut([usb_durchbruch(p)] + taster_bohrungen(p))
    return form.removeSplitter()


def rahmen_ring(p):
    """Passprobe: Ring passprobe_tiefe tief ab Front, hinten offen."""
    w0 = p.front_w - p.passprobe_tiefe
    b = 2 * p.aussen_u
    h = p.aussen_v_oben - p.aussen_v_unten
    rohling = Part.makeBox(b, h, p.passprobe_tiefe, Vector(-p.aussen_u, p.aussen_v_unten, w0))
    return bearbeite(rohling, p, w0 - 1)
