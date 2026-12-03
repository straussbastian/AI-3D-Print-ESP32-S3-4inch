"""45°-Gehäusekeil: Lage, Hohlraum, Kollisionen, USB, Taster, Flexband, Gravur, Druckbarkeit."""
import unittest

from FreeCAD import Vector

from parameter import A, Parameter
import gehaeuse
import pruefung
import rahmen
import referenz

from helfer import einsetz_teile, frei_box, modul_teile

T = 0.05
W_UNTEN = -16.9  # knapp über dem Hohlraumboden (w = -17)


class TestGehaeuse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = Parameter()
        cls.welt = gehaeuse.gehaeuse_welt(cls.p)
        cls.disp = gehaeuse.gehaeuse_display(cls.p)
        cls.modul = referenz.lade_modul()

    def test_platzierung(self):
        p = self.p
        pl = gehaeuse.display_platzierung(p)
        ecke = pl.multVec(Vector(0, p.aussen_v_unten, p.front_w))
        for ist, soll in zip(ecke, (0, 0, p.kinn)):
            self.assertAlmostEqual(ist, soll, delta=1e-6)
        n = pl.Rotation.multVec(Vector(0, 0, 1))
        for ist, soll in zip(n, (0, -A, A)):
            self.assertAlmostEqual(ist, soll, delta=1e-9)

    def test_gehaeuse_gueltig(self):
        g = self.welt
        self.assertTrue(g.isValid())
        self.assertEqual(len(g.Solids), 1)
        bb = g.BoundBox
        self.assertAlmostEqual(bb.XMin, -44.85, delta=T)
        self.assertAlmostEqual(bb.XMax, 44.85, delta=T)
        self.assertAlmostEqual(bb.ZMin, 0.0, delta=T)
        self.assertAlmostEqual(bb.ZMax, self.p.kinn + 89.7 * A, delta=T)

    def test_hohlraum_ueber_boden(self):
        h = rahmen.hohlraum(self.p, self.p.hohlraum_w)
        h = h.transformed(gehaeuse.display_platzierung(self.p).toMatrix())
        self.assertGreaterEqual(h.BoundBox.ZMin, self.p.boden)

    def test_modul_kollisionsfrei(self):
        self.assertEqual(pruefung.kollisionen(self.disp, modul_teile(self.modul), frei_box(W_UNTEN)), [])

    def test_einsetzweg_frei(self):
        wege = pruefung.einsetzweg(einsetz_teile(self.modul))
        self.assertEqual(pruefung.kollisionen(self.disp, wege, frei_box(W_UNTEN)), [])

    def test_usb_stecker_passt(self):
        st = referenz.usb_stecker(self.p)
        self.assertEqual(pruefung.kollisionen(self.disp, [st], frei_box(W_UNTEN)), [])
        self.assertGreaterEqual(st.distToShape(self.disp)[0], 0.3)

    def test_taster_erreichbar(self):
        w = self.p.taster_w
        for v in self.p.taster_v:
            self.assertTrue(pruefung.ist_frei(self.disp, 38.1, 46.0, v - 1.2, v + 1.2, w - 1.2, w + 1.2), v)

    def test_flexband_frei(self):
        self.assertTrue(pruefung.ist_frei(self.disp, -37.9, 38.2, 36.9, 43.1, W_UNTEN, -0.01))
        self.assertTrue(pruefung.ist_frei(self.disp, -37.9, 38.2, 43.1, 43.6, W_UNTEN, -0.51))

    def test_beschriftung(self):
        p = self.p
        koerper = gehaeuse.beschriftung(p)
        self.assertEqual(len(koerper), 3)
        roh = gehaeuse.keil_rohling(p).transformed(gehaeuse.display_platzierung(p).inverse().toMatrix())
        for k in koerper:
            self.assertAlmostEqual(k.BoundBox.XMax, p.aussen_u, delta=0.5)
            self.assertGreater(k.common(roh).Volume, 0.5)

    def test_druckbar_ohne_stuetzen(self):
        self.assertEqual(pruefung.ueberhaenge(self.welt, Vector(0, 0, 1)), [])


if __name__ == "__main__":
    unittest.main()
