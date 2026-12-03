"""Die Überhangprüfung muss frei auskragende Flächen erkennen und echte Brücken zulassen."""
import unittest

import FreeCAD  # noqa: F401
import Part
from FreeCAD import Vector

import pruefung

OBEN = Vector(0, 0, 1)


def pfeiler_mit_bruecke(abstand, breite=10.0):
    links = Part.makeBox(5, breite, 10)
    rechts = Part.makeBox(5, breite, 10, Vector(5 + abstand, 0, 0))
    deck = Part.makeBox(10 + abstand, breite, 2, Vector(0, 0, 10))
    return links.fuse([rechts, deck]).removeSplitter()


class TestUeberhaenge(unittest.TestCase):
    def test_kragplatte_wird_erkannt(self):
        wand = Part.makeBox(40, 10, 10)
        kragen = Part.makeBox(40, 4, 2, Vector(0, 10, 8))
        self.assertNotEqual(pruefung.ueberhaenge(wand.fuse(kragen).removeSplitter(), OBEN), [])

    def test_kappe_mit_nut_wird_erkannt(self):
        pfosten = Part.makeBox(5, 5, 10, Vector(12.5, 12.5, 0))
        kappe = Part.makeBox(30, 30, 2, Vector(0, 0, 10))
        nut = Part.makeBox(1, 30, 1, Vector(14.5, 0, 10))
        form = pfosten.fuse(kappe).cut(nut).removeSplitter()
        self.assertNotEqual(pruefung.ueberhaenge(form, OBEN), [])

    def test_bruecke_20mm_wird_erkannt(self):
        self.assertNotEqual(pruefung.ueberhaenge(pfeiler_mit_bruecke(20), OBEN), [])

    def test_bruecke_10mm_ist_ok(self):
        self.assertEqual(pruefung.ueberhaenge(pfeiler_mit_bruecke(10), OBEN), [])

    def test_fase_45_grad_ist_ok(self):
        wand = Part.makeBox(40, 10, 10)
        profil = [Vector(0, 10, 10), Vector(0, 14, 10), Vector(0, 14, 8), Vector(0, 10, 4), Vector(0, 10, 10)]
        fase = Part.Face(Part.makePolygon(profil)).extrude(Vector(40, 0, 0))
        self.assertEqual(pruefung.ueberhaenge(wand.fuse(fase).removeSplitter(), OBEN), [])

    def test_kleiner_absatz_ist_ok(self):
        wand = Part.makeBox(40, 10, 10)
        absatz = Part.makeBox(40, 1, 2, Vector(0, 10, 8))
        self.assertEqual(pruefung.ueberhaenge(wand.fuse(absatz).removeSplitter(), OBEN), [])


if __name__ == "__main__":
    unittest.main()
