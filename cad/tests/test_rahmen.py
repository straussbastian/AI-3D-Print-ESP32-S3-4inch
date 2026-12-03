"""Passprobe (Rahmenring) gegen Glas, Modul, USB-Stecker, Taster und Druckbarkeit."""
import unittest

from FreeCAD import Vector

from parameter import Parameter
import pruefung
import referenz
import rahmen

from helfer import einsetz_teile, frei_box, modul_teile

T = 0.02


class TestRahmen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = Parameter()
        cls.ring = rahmen.rahmen_ring(cls.p)
        cls.modul = referenz.lade_modul()

    def test_ring_gueltig(self):
        r = self.ring
        self.assertTrue(r.isValid())
        self.assertEqual(len(r.Solids), 1)
        bb = r.BoundBox
        for ist, soll in [(bb.XMin, -44.85), (bb.XMax, 44.85), (bb.YMin, -44.02),
                          (bb.YMax, 45.68), (bb.ZMin, -19.0), (bb.ZMax, 1.0)]:
            self.assertAlmostEqual(ist, soll, delta=T)

    def test_glas_passt(self):
        glas = referenz.glas_echt(self.p)
        self.assertLess(glas.common(self.ring).Volume, 1e-6)
        self.assertGreaterEqual(glas.distToShape(self.ring)[0], 0.24)

    def test_glas_buendig(self):
        glas = referenz.glas_echt(self.p)
        self.assertAlmostEqual(glas.BoundBox.ZMax, self.ring.BoundBox.ZMax, delta=0.01)

    def test_kleberahmen_drei_seiten(self):
        for pkt in [(-40.0, 0, -1.5), (40.2, 0, -1.5), (-30, -39, -1.5), (30, -39, -1.5), (0, -39, -1.5)]:
            self.assertTrue(pruefung.ist_material(self.ring, pkt), pkt)
        for pkt in [(0, 41.5, -1.5), (-30, 41.5, -1.5)]:
            self.assertFalse(pruefung.ist_material(self.ring, pkt), pkt)

    def test_flexband_frei(self):
        self.assertTrue(pruefung.ist_frei(self.ring, -37.9, 38.2, 36.9, 43.1, -19.0, -0.01))
        self.assertTrue(pruefung.ist_frei(self.ring, -37.9, 38.2, 43.1, 43.6, -19.0, -0.51))

    def test_modul_kollisionsfrei(self):
        treffer = pruefung.kollisionen(self.ring, modul_teile(self.modul), frei_box(-19.0))
        self.assertEqual(treffer, [])

    def test_einsetzweg_frei(self):
        wege = pruefung.einsetzweg(einsetz_teile(self.modul))
        self.assertEqual(pruefung.kollisionen(self.ring, wege, frei_box(-19.0)), [])

    def test_usb_stecker_passt(self):
        st = referenz.usb_stecker(self.p)
        self.assertEqual(pruefung.kollisionen(self.ring, [st], frei_box(-19.0)), [])
        self.assertGreaterEqual(st.distToShape(self.ring)[0], 0.3)

    def test_taster_erreichbar(self):
        w = self.p.taster_w
        for v in self.p.taster_v:
            self.assertTrue(pruefung.ist_frei(self.ring, 38.1, 46.0, v - 1.2, v + 1.2, w - 1.2, w + 1.2), v)

    def test_druckbar_ohne_stuetzen(self):
        self.assertEqual(pruefung.ueberhaenge(self.ring, Vector(0, 0, 1)), [])

    def test_netz_geschlossen(self):
        import MeshPart
        netz = MeshPart.meshFromShape(Shape=self.ring, LinearDeflection=0.02, AngularDeflection=0.1)
        self.assertFalse(netz.hasNonManifolds())
        self.assertTrue(netz.isSolid())


if __name__ == "__main__":
    unittest.main()
