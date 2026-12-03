"""Version 4: zweiteilig – schwarzer Ständer mit V-Mulde und zwei Stiften, oranges Gehäuse obendrauf.

Das Gehäuse trägt außen an der Unterseite zwei Stifte. Es wird in die V-Mulde gelegt, die Schräge hinab
in die Löcher der vorderen Auflage geschoben und verklebt. (Die Gehäusewände sind nur 2,5 mm dick,
deshalb sitzen die Löcher im massiven Ständer und nicht im Gehäuse.)
Ständer in Welt-Koordinaten (Fuß auf dem Bett); Gehäuse wird liegend gedruckt (Rückseite aufs Bett).
"""
import dataclasses
import math

import FreeCAD  # noqa: F401  (vor Part laden)
import Part
from FreeCAD import Vector

import gehaeuse
import rahmen
import staender as s

HUB = 4.5            # Gehäuse sitzt 4,5 mm höher als bei v3: V-Grund liegt 2 mm im Fuß
SPALT = 0.15         # Klebespalt zwischen Gehäuse und Ständer
FASE = 2.5           # Rückkanten des Gehäuses als 45°-Fase (liegen beim Druck auf dem Bett)
STIFT_D, STIFT_L, LOCH_D, LOCH_T = 4.0, 4.0, 4.3, 5.0
STIFT_U, STIFT_W = 25.0, -14.0
LEISTE_W = -3.5      # vordere Auflage trägt die Gehäuseunterseite bis w = -3.5
SQ = math.sqrt(0.5)


def p_b(p):
    """Parameter mit angehobenem Gehäuse."""
    return dataclasses.replace(p, kinn=p.kinn + HUB)


def platte_huelle(p, extra=0.0):
    """Außenform des Gehäuses (Display-Koordinaten), um `extra` aufgedickt."""
    w0, w1 = p.hohlraum_w - p.wand - extra, p.front_w + extra
    u, v0, v1 = p.aussen_u + extra, p.aussen_v_unten - extra, p.aussen_v_oben + extra
    b = Part.makeBox(2 * u, v1 - v0, w1 - w0, Vector(-u, v0, w0))
    b = b.makeFillet(6.0 + extra, s.kanten(b, s.senkrecht))
    b = b.makeChamfer(FASE + 0.6 * extra, s.kanten(b, lambda e: abs(e.BoundBox.ZMax - w0) < 1e-6 and abs(e.BoundBox.ZMin - w0) < 1e-6))
    return b.makeFillet(1.0 + extra, s.kanten(b, lambda e: e.BoundBox.ZMin > w1 - 1e-6))


def _stift_achsen(p, d, laenge, spitze=0.0):
    """Je ein Zylinder Ø d bei u = ±STIFT_U entlang -v, beginnend 1 mm innerhalb der Gehäuseunterseite
    (Display-Koordinaten); mit `spitze` > 0 endet er in einer Fase."""
    koerper = []
    for sx in (-1, 1):
        basis = Vector(sx * STIFT_U, p.aussen_v_unten + 1.0, STIFT_W)
        zyl = Part.makeCylinder(d / 2, 1.0 + laenge - spitze, basis, Vector(0, -1, 0))
        if spitze > 0:
            ende = basis + Vector(0, -(1.0 + laenge - spitze), 0)
            zyl = zyl.fuse(Part.makeCone(d / 2, d / 2 - spitze, spitze, ende, Vector(0, -1, 0)))
        koerper.append(zyl)
    return koerper


def stifte(p):
    return _stift_achsen(p, STIFT_D, STIFT_L, spitze=0.6)


def stiftloecher(p):
    return _stift_achsen(p, LOCH_D, LOCH_T)


def gehaeuse_display(p):
    """Oranges Gehäuse in Display-Koordinaten, mit zwei Stiften außen an der Unterseite."""
    form = rahmen.bearbeite(platte_huelle(p), p, p.hohlraum_w)
    return form.fuse(stifte(p)).removeSplitter()


def gehaeuse_druck(p):
    """Gehäuse in Drucklage: Rückseite auf dem Bett, Front oben (wie die Passprobe v1)."""
    return gehaeuse_display(p).translated(Vector(0, 0, -(p.hohlraum_w - p.wand)))


def gehaeuse_welt(p):
    """Gehäuse an seinem Platz auf dem Ständer."""
    return gehaeuse_display(p).transformed(gehaeuse.display_platzierung(p_b(p)).toMatrix())


def _umriss_prisma(y0, y1, b_vorn, b_hinten, h):
    e = [Vector(-b_vorn / 2, y0, 0), Vector(b_vorn / 2, y0, 0), Vector(b_hinten / 2, y1, 0), Vector(-b_hinten / 2, y1, 0)]
    f = Part.Face(Part.makePolygon(e + [e[0]])).extrude(Vector(0, 0, h))
    f = f.makeFillet(12.0, s.kanten(f, lambda k: s.senkrecht(k) and k.BoundBox.YMin > y1 - 1e-6))
    return f.makeFillet(5.9, s.kanten(f, lambda k: len(k.Vertexes) == 2 and s.senkrecht(k) and k.BoundBox.YMax < y0 + 1e-6))


def staender_welt(p):
    """Schwarzer Ständer: Fuß, V-Mulde (vordere Auflage + Hohlkehle), Stützkeile, Stiftlöcher, Gummifuß-Mulden."""
    pl = gehaeuse.display_platzierung(p_b(p))
    R = pl.multVec(Vector(0, p.aussen_v_unten, p.hohlraum_w - p.wand))   # Ecke Rückseite/Unterseite
    F = pl.multVec(Vector(0, p.aussen_v_unten, LEISTE_W))                 # Vorderkante der Auflage
    H, Y1 = s.FUSS_H, s.FUSS_Y1
    V0 = Vector(0, R.y + (H - R.z), H)                                    # Rückseitenlinie trifft Fußoberseite
    L = s.KEHLE_R / math.tan(math.radians(22.5))
    T1, T2 = V0 + Vector(0, L, 0), V0 + Vector(0, L * SQ, L * SQ)
    Mk = V0 + Vector(0, L, s.KEHLE_R)
    mitte = Mk + (V0 - Mk).normalize() * s.KEHLE_R
    q = lambda y, z: Vector(-60.0, y, z)
    stuecke = [Part.LineSegment(q(F.y, 0), q(Y1, 0)), Part.LineSegment(q(Y1, 0), q(Y1, H)),
               Part.LineSegment(q(Y1, H), q(T1.y, T1.z)),
               Part.Arc(q(T1.y, T1.z), q(mitte.y, mitte.z), q(T2.y, T2.z)),
               Part.LineSegment(q(T2.y, T2.z), q(R.y, R.z)), Part.LineSegment(q(R.y, R.z), q(F.y, F.z)),
               Part.LineSegment(q(F.y, F.z), q(F.y, 0))]
    koerper = Part.Face(Part.Wire([k.toShape() for k in stuecke])).extrude(Vector(120.0, 0, 0))
    koerper = koerper.common(_umriss_prisma(F.y, Y1, 2 * p.aussen_u, s.FUSS_B_HINTEN, 200.0))
    koerper = koerper.fuse(s.stuetzkeile(V0))
    koerper = koerper.cut(platte_huelle(p, SPALT).transformed(pl.toMatrix()))
    koerper = koerper.cut([l.transformed(pl.toMatrix()) for l in stiftloecher(p)])
    lagen = ((-36.0, F.y + 9.0), (36.0, F.y + 9.0), (-22.0, 90.0), (22.0, 90.0))
    return koerper.cut(s.gummifuesse(lagen)).removeSplitter()
