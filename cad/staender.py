"""Version 3: Ständer – schlanke 45°-Displayplatte auf flachem Fuß, mit Hohlkehle und Stützkeilen.

Ergebnis in Welt-Koordinaten (Tisch bei z = 0), gedruckt in einem Stück mit dem Fuß auf dem Bett.
"""
import math

import FreeCAD  # noqa: F401  (vor Part laden)
import Part
from FreeCAD import Vector

import gehaeuse
import rahmen

FUSS_H, FUSS_Y0, FUSS_Y1, FUSS_B_HINTEN = 6.0, 10.0, 100.0, 64.0
KEHLE_R, KEHLE_B = 10.0, 74.0
RIPPE_T, RIPPE_X, RIPPE_Y = 5.0, 24.0, 70.0
GUMMIFUSS_D, GUMMIFUSS_TIEFE = 10.0, 1.0
GUMMIFUSS_LAGEN = ((-36.0, 17.0), (36.0, 17.0), (-22.0, 90.0), (22.0, 90.0))
SQ = math.sqrt(0.5)


def kanten(form, test):
    return [e for e in form.Edges if test(e)]


def richtung(kante):
    return (kante.Vertexes[1].Point - kante.Vertexes[0].Point).normalize()


def senkrecht(kante):
    return abs(richtung(kante).z) > 0.99


def profil_x(punkte_yz, x0, breite):
    """Polygon in der y-z-Ebene bei x0, um `breite` in +x extrudiert."""
    pts = [Vector(x0, y, z) for y, z in punkte_yz]
    return Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(Vector(breite, 0, 0))


def platte(p):
    """Displayplatte in Display-Koordinaten: Ecken R6, Rückkanten R4, Frontkanten R1."""
    w0, w1 = p.hohlraum_w - p.wand, p.front_w
    b = Part.makeBox(2 * p.aussen_u, p.aussen_v_oben - p.aussen_v_unten, w1 - w0,
                     Vector(-p.aussen_u, p.aussen_v_unten, w0))
    b = b.makeFillet(6.0, kanten(b, senkrecht))
    b = b.makeFillet(4.0, kanten(b, lambda e: abs(e.BoundBox.ZMax - w0) < 1e-6 and abs(e.BoundBox.ZMin - w0) < 1e-6))
    return b.makeFillet(1.0, kanten(b, lambda e: e.BoundBox.ZMin > w1 - 1e-6))


def fuss(p):
    """Flacher Fuß: vorn so breit wie die Platte, nach hinten schmaler, Ecken rund."""
    bv = 2 * p.aussen_u
    ecken = [Vector(-bv / 2, FUSS_Y0, 0), Vector(bv / 2, FUSS_Y0, 0),
             Vector(FUSS_B_HINTEN / 2, FUSS_Y1, 0), Vector(-FUSS_B_HINTEN / 2, FUSS_Y1, 0)]
    f = Part.Face(Part.makePolygon(ecken + [ecken[0]])).extrude(Vector(0, 0, FUSS_H))
    f = f.makeFillet(12.0, kanten(f, lambda e: senkrecht(e) and e.BoundBox.YMin > FUSS_Y1 - 1e-6))
    f = f.makeFillet(5.9, kanten(f, lambda e: len(e.Vertexes) == 2 and senkrecht(e) and e.BoundBox.YMax < FUSS_Y0 + 1e-6))
    return f.makeFillet(2.0, kanten(f, lambda e: e.BoundBox.ZMin > FUSS_H - 1e-6 and e.BoundBox.YMin > FUSS_Y0 + 1e-6))


def rueckseite(p, platzierung=None):
    """Rückfläche der Platte in der Welt (z = y - c); liefert c und den Punkt V, an dem sie die Fußoberseite trifft."""
    pl = platzierung or gehaeuse.display_platzierung(p)
    q = pl.multVec(Vector(0, p.aussen_v_unten, p.hohlraum_w - p.wand))
    c = q.y - q.z
    return c, Vector(0, FUSS_H + c, FUSS_H)


def hohlkehle(p):
    """Konkave Rundung R KEHLE_R zwischen Plattenrückseite und Fußoberseite."""
    _, V = rueckseite(p)
    L = KEHLE_R / math.tan(math.radians(22.5))
    n_in = Vector(0, -SQ, SQ)  # von der Rückfläche in die Platte hinein
    T1, T2 = V + Vector(0, L, 0), V + Vector(0, L * SQ, L * SQ)
    M = V + Vector(0, L, KEHLE_R)
    mitte = M + (V - M).normalize() * KEHLE_R
    x0 = -KEHLE_B / 2
    pv = lambda v: Vector(x0, v.y, v.z)
    Vi = V + Vector(0, -2.0, -0.3)
    stuecke = [Part.LineSegment(pv(Vi), pv(T1 + Vector(0, 0, -0.3))),
               Part.LineSegment(pv(T1 + Vector(0, 0, -0.3)), pv(T1)),
               Part.Arc(pv(T1), pv(mitte), pv(T2)),
               Part.LineSegment(pv(T2), pv(T2 + n_in * 0.3)),
               Part.LineSegment(pv(T2 + n_in * 0.3), pv(Vi))]
    return Part.Face(Part.Wire([s.toShape() for s in stuecke])).extrude(Vector(KEHLE_B, 0, 0))


def stuetzkeile(V):
    """Zwei dreieckige Keile vom Fuß (bis y = RIPPE_Y) unter 45° hinauf zur Plattenrückseite; V wie in rueckseite()."""
    s = (RIPPE_Y - V.y) / 2
    spitze = Vector(0, RIPPE_Y - s, FUSS_H + s)
    profil = [(V.y - 2.0, FUSS_H - 0.3), (RIPPE_Y, FUSS_H - 0.3), (RIPPE_Y, FUSS_H),
              (spitze.y, spitze.z), (spitze.y - 0.3, spitze.z + 0.3)]
    return [profil_x(profil, sx * RIPPE_X - RIPPE_T / 2, RIPPE_T) for sx in (-1, 1)]


def gummifuesse(lagen=GUMMIFUSS_LAGEN):
    """Mulden für selbstklebende Gummifüße in der Unterseite."""
    return [Part.makeCylinder(GUMMIFUSS_D / 2, GUMMIFUSS_TIEFE + 0.5, Vector(x, y, -0.5), Vector(0, 0, 1))
            for x, y in lagen]


def staender_welt(p, verstaerkt=True):
    """Ständer in einem Stück. verstaerkt=False lässt Hohlkehle und Stützkeile weg (nur zum Vergleich)."""
    pl = gehaeuse.display_platzierung(p)
    M, MI = pl.toMatrix(), pl.inverse().toMatrix()
    teile = [fuss(p)]
    if verstaerkt:
        teile += [hohlkehle(p)] + stuetzkeile(rueckseite(p)[1])
    roh = platte(p).transformed(M).fuse(teile).common(Part.makeBox(400, 400, 400, Vector(-200, -200, 0)))
    form = rahmen.bearbeite(roh.transformed(MI), p, p.hohlraum_w).transformed(M)
    return form.cut(gummifuesse()).removeSplitter()


def biegung(form, p, kraft_n, hoehen):
    """Biegespannung (MPa) in waagrechten Schnitten bei den Höhen z.

    Last: `kraft_n` oben mittig auf dem Glas, senkrecht hinein. Rückgabe je Höhe:
    (z, Schnittfläche mm², Widerstandsmoment mm³, Spannung MPa) oder (z, None) ohne Material.
    """
    pl = gehaeuse.display_platzierung(p)
    P = pl.multVec(Vector(0, 38, p.front_w))
    d = pl.Rotation.multVec(Vector(0, 0, -1))
    werte = []
    for z in hoehen:
        scheibe = form.common(Part.makeBox(400, 400, 0.1, Vector(-200, -200, z)))
        sol = scheibe.Solids
        vol = sum(s.Volume for s in sol)
        if vol < 1e-6:
            werte.append((z, None))
            continue
        yc = sum(s.Volume * s.CenterOfMass.y for s in sol) / vol
        I = sum(s.MatrixOfInertia.A11 + s.Volume * (s.CenterOfMass.y - yc) ** 2 for s in sol) / 0.1
        bb = scheibe.BoundBox
        W = I / max(yc - bb.YMin, bb.YMax - yc)
        Mb = abs((P.y - yc) * kraft_n * d.z - (P.z - z) * kraft_n * d.y)
        werte.append((z, vol / 0.1, W, Mb / W))
    return werte
