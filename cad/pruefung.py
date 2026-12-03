"""Geometrische Prüfungen für Tests: Material, Freiraum, Kollisionen, Überhänge."""
import FreeCAD
import Part
from FreeCAD import Vector

EPS_VOL = 1e-6


def ist_material(form, punkt):
    return form.isInside(Vector(*punkt), 1e-6, True)


def quader(u0, u1, v0, v1, w0, w1):
    return Part.makeBox(u1 - u0, v1 - v0, w1 - w0, Vector(u0, v0, w0))


def ist_frei(form, u0, u1, v0, v1, w0, w1):
    return form.common(quader(u0, u1, v0, v1, w0, w1)).Volume < EPS_VOL


def _solids(teile):
    for t in teile:
        yield from t.Solids


def kollisionen(form, teile, frei_box):
    """Indizes aller Solids aus `teile`, die `form` schneiden.

    Solids, deren BoundBox ganz in `frei_box` liegt (dort gibt es kein Gehäusematerial),
    werden übersprungen.
    """
    treffer = []
    for i, s in enumerate(_solids(teile)):
        if frei_box.isInside(s.BoundBox):
            continue
        if not s.BoundBox.intersect(form.BoundBox):
            continue
        if s.common(form).Volume > EPS_VOL:
            treffer.append(i)
    return treffer


def einsetzweg(teile, w_oben=5.0):
    """BoundBox jedes Solids als Quader, in w bis `w_oben` verlängert (Einsetzen von vorn)."""
    wege = []
    for s in _solids(teile):
        bb = s.BoundBox
        wege.append(quader(bb.XMin, bb.XMax, bb.YMin, bb.YMax, bb.ZMin, max(w_oben, bb.ZMax)))
    return wege


def ueberhaenge(form, oben, steil=0.75, bruecke=15.0, bett=0.01, klein=3.0):
    """Bereiche, die beim Druck Stützmaterial bräuchten (leere Liste = stützfrei).

    Die Form wird vernetzt. Netzdreiecke, deren Normale · oben < -steil ist (steiler als
    ca. 48° überhängend) und die nicht auf dem Bett liegen, werden zu zusammenhängenden
    Bereichen gruppiert. Ein Bereich ist unbedenklich, wenn er in einer waagrechten
    Richtung höchstens `klein` mm misst oder wenn er eine Brücke ist: Spannweite entlang
    einer waagrechten Achse ≤ `bruecke` und an beiden Enden dieser Achse liegt darunter
    Material. Rückgabe: je Bereich (Mitte, Ausdehnung h1, Ausdehnung h2).
    """
    import MeshPart

    oben = Vector(oben).normalize()
    a = Vector(1, 0, 0) if abs(oben.x) < 0.9 else Vector(0, 1, 0)
    h1 = oben.cross(a).normalize()
    h2 = oben.cross(h1).normalize()
    netz = MeshPart.meshFromShape(Shape=form, LinearDeflection=0.05, AngularDeflection=0.2)
    punkte, dreiecke = netz.Topology
    bett_h = min(pt.dot(oben) for pt in punkte)
    facetten = netz.Facets
    abwaerts = set()
    for i, f in enumerate(facetten):
        if f.Normal.dot(oben) >= -steil:
            continue
        if max(punkte[k].dot(oben) for k in dreiecke[i]) - bett_h <= bett:
            continue  # liegt auf dem Bett
        abwaerts.add(i)

    bereiche = []
    offen = set(abwaerts)
    while offen:
        start_i = offen.pop()
        gruppe, stapel = [start_i], [start_i]
        while stapel:
            for n in facetten[stapel.pop()].NeighbourIndices:
                if n in offen:
                    offen.remove(n)
                    gruppe.append(n)
                    stapel.append(n)
        pkte = [punkte[k] for i in gruppe for k in dreiecke[i]]
        if not _unbedenklich(form, pkte, oben, h1, h2, bruecke, klein):
            mitte = sum(pkte, Vector()) * (1.0 / len(pkte))
            bereiche.append((mitte, _spanne(pkte, h1), _spanne(pkte, h2)))
    return bereiche


def _spanne(pkte, achse):
    werte = [q.dot(achse) for q in pkte]
    return max(werte) - min(werte)


def _unbedenklich(form, pkte, oben, h1, h2, bruecke, klein):
    if min(_spanne(pkte, h1), _spanne(pkte, h2)) <= klein:
        return True  # schmaler Absatz/Grat: druckbar
    mitte = sum(pkte, Vector()) * (1.0 / len(pkte))
    unten = min(q.dot(oben) for q in pkte)
    tiefer = oben * (unten - 0.5 - mitte.dot(oben))  # 0,5 mm unter der Unterseite des Bereichs
    for achse in (h1, h2):
        spanne = _spanne(pkte, achse)
        if spanne > bruecke:
            continue
        lo = min(q.dot(achse) for q in pkte)
        hi = max(q.dot(achse) for q in pkte)
        m = mitte.dot(achse)
        enden = [mitte + achse * (lo - 0.5 - m) + tiefer, mitte + achse * (hi + 0.5 - m) + tiefer]
        if all(form.isInside(e, 1e-6, True) for e in enden):
            return True
    return False


def kippkraft(teile, platzierung, glas_w, kante_y, display_g=60.0, fuellgrad=0.7, dichte=1.24):
    """Kraft (N) oben mittig senkrecht ins Glas (v = 38), ab der alles über die hintere Fußkante y = kante_y kippt.

    Annahmen: Druckteile wiegen `fuellgrad` × Vollmaterial PLA (`dichte` g/cm³), das Display-Modul
    `display_g` Gramm mit Schwerpunkt nahe der Glasmitte. `platzierung` bildet Display- auf Welt-Koordinaten ab.
    """
    massen = [(sol.Volume / 1000 * dichte * fuellgrad, sol.CenterOfMass.y) for t in teile for sol in t.Solids]
    massen.append((display_g, platzierung.multVec(Vector(0, 0.8, -3)).y))
    m = sum(mi for mi, _ in massen)
    y_s = sum(mi * yi for mi, yi in massen) / m
    tipp = platzierung.multVec(Vector(0, 38, glas_w))
    d = platzierung.Rotation.multVec(Vector(0, 0, -1))
    arm = abs((tipp.y - kante_y) * d.z - tipp.z * d.y)
    return m / 1000 * 9.81 * (kante_y - y_s) / arm
