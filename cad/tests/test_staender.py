"""Version 3: Ständer – schlanke 45°-Platte auf Fuß mit Hohlkehle und Stützkeilen."""
import unittest

from FreeCAD import Vector

from parameter import Parameter
import gehaeuse
import pruefung
import referenz
import staender

from helfer import einsetz_teile, frei_box, modul_teile

W_UNTEN = -16.9


class TestStaender(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = Parameter()
        cls.pl = gehaeuse.display_platzierung(cls.p)
        cls.welt = staender.staender_welt(cls.p)
        cls.disp = cls.welt.transformed(cls.pl.inverse().toMatrix())
        cls.modul = referenz.lade_modul()

    def test_gueltig(self):
        f = self.welt
        self.assertTrue(f.isValid())
        self.assertEqual(len(f.Solids), 1)
        bb = f.optimalBoundingBox()
        self.assertAlmostEqual(bb.XMin, -self.p.aussen_u, delta=0.05)
        self.assertAlmostEqual(bb.XMax, self.p.aussen_u, delta=0.05)
        self.assertAlmostEqual(bb.ZMin, 0.0, delta=0.02)
        self.assertAlmostEqual(bb.YMax, staender.FUSS_Y1, delta=0.05)

    def test_glas_passt(self):
        glas = referenz.glas_echt(self.p)
        self.assertLess(glas.common(self.disp).Volume, 1e-6)
        self.assertGreaterEqual(glas.distToShape(self.disp)[0], 0.24)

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

    def test_druckbar_ohne_stuetzen(self):
        self.assertEqual(pruefung.ueberhaenge(self.welt, Vector(0, 0, 1)), [])

    def test_verstaerkung_entlastet_uebergang(self):
        ohne = staender.staender_welt(self.p, verstaerkt=False)
        s_ohne = staender.biegung(ohne, self.p, 30.0, [6.2])[0][3]
        s_mit = staender.biegung(self.welt, self.p, 30.0, [6.2])[0][3]
        self.assertLess(s_mit, 0.5 * s_ohne)

    def test_kippt_nicht_beim_tippen(self):
        kraft = pruefung.kippkraft([self.welt], self.pl, self.p.front_w, staender.FUSS_Y1)
        self.assertGreater(kraft, 2.5)

    def test_gummifuss_mulden(self):
        for x, y in staender.GUMMIFUSS_LAGEN:
            self.assertFalse(pruefung.ist_material(self.welt, (x, y, 0.5)), (x, y))


if __name__ == "__main__":
    unittest.main()
