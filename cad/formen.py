"""Kleine Geometrie-Helfer."""
import FreeCAD  # noqa: F401  (vor Part laden)
import Part
from FreeCAD import Placement, Rotation, Vector


def rundrechteck(b, h, r, mitte, ebene):
    """Fläche eines Rechtecks b × h mit Eckradius r.

    ebene "uv": b entlang u, h entlang v, bei w = mitte[2].
    ebene "vw": b entlang v, h entlang w, bei u = mitte[0].
    """
    klotz = Part.makeBox(b, h, 1, Vector(-b / 2, -h / 2, -1))
    if r > 0:
        senkrecht = [e for e in klotz.Edges
                     if (e.Vertexes[0].Point - e.Vertexes[1].Point).normalize().z ** 2 > 0.99]
        klotz = klotz.makeFillet(r, senkrecht)
    f = [f for f in klotz.Faces if f.BoundBox.ZMin > -1e-9][0].copy()  # Deckfläche bei z = 0
    if ebene == "uv":
        f.translate(Vector(*mitte))
    else:  # "vw": lokale x → v, lokale y → w, Normale → u
        f.Placement = Placement(Vector(*mitte), Rotation(Vector(0, 1, 0), Vector(0, 0, 1), Vector(1, 0, 0), "ZXY"))
    return f
