"""Version 4: zweiteilig – schwarzer Ständer und oranges Gehäuse, gesteckt und verklebt."""
import unittest

import MeshPart
import Part
from FreeCAD import Vector

from parameter import Parameter
import gehaeuse
import pruefung
import referenz
import staender
import zweiteilig

from helfer import einsetz_teile, frei_box, modul_teile

W_UNTEN = -16.9
OBEN = Vector(0, 0, 1)


def netz_box(form):
    """Hüllbox des Druck-Netzes (die exakte Hüllbox von Fasen-Flächen ist ungenau)."""
    return MeshPart.meshFromShape(Shape=form, LinearDeflection=0.05, AngularDeflection=0.2).BoundBox


class TestZweiteilig(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = Parameter()
        cls.pl = gehaeuse.display_platzierung(zweiteilig.p_b(cls.p))
        cls.staender = zweiteilig.staender_welt(cls.p)
        cls.disp = zweiteilig.gehaeuse_display(cls.p)
        cls.welt = zweiteilig.gehaeuse_welt(cls.p)
        cls.druck = zweiteilig.gehaeuse_druck(cls.p)
        cls.modul = referenz.lade_modul()

    def test_teile_gueltig(self):
        for teil in (self.staender, self.disp):
            self.assertTrue(teil.isValid())
            self.assertEqual(len(teil.Solids), 1)

    def test_druckbett(self):
        self.assertAlmostEqual(netz_box(self.staender).ZMin, 0.0, delta=0.01)
        bb = netz_box(self.druck)
        self.assertAlmostEqual(bb.ZMin, 0.0, delta=0.01)
        self.assertAlmostEqual(bb.ZLength, self.p.front_w - (self.p.hohlraum_w - self.p.wand), delta=0.05)

    def test_glas_passt_und_buendig(self):
        glas = referenz.glas_echt(self.p)
        self.assertLess(glas.common(self.disp).Volume, 1e-6)
        self.assertGreaterEqual(glas.distToShape(self.disp)[0], 0.24)
        self.assertAlmostEqual(glas.BoundBox.ZMax, self.disp.optimalBoundingBox().ZMax, delta=0.01)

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

    def test_klebespalt(self):
        self.assertLess(self.staender.common(self.welt).Volume, 1e-6)
        spalt = self.staender.distToShape(self.welt)[0]
        self.assertGreaterEqual(spalt, 0.1)
        self.assertLessEqual(spalt, 0.2)

    def test_stifte_am_gehaeuse_stecken_im_staender(self):
        p = self.p
        for sx in (-1, 1):
            vor_der_unterseite = self.pl.multVec(Vector(sx * zweiteilig.STIFT_U, p.aussen_v_unten - 2.0, zweiteilig.STIFT_W))
            self.assertTrue(pruefung.ist_material(self.welt, vor_der_unterseite), sx)
            self.assertFalse(pruefung.ist_material(self.staender, vor_der_unterseite), sx)

    def test_loch_im_staender_rundum_1mm_wand(self):
        p = self.p
        r = zweiteilig.LOCH_D / 2
        v_oben = p.aussen_v_unten - zweiteilig.SPALT - 0.3
        v_unten = p.aussen_v_unten - zweiteilig.LOCH_T - 1.0
        for sx in (-1, 1):
            mitte = Vector(sx * zweiteilig.STIFT_U, v_unten, zweiteilig.STIFT_W)
            mantel = Part.makeCylinder(r + 1.0, v_oben - v_unten, mitte, Vector(0, 1, 0))
            loch = Part.makeCylinder(r, v_oben - v_unten, mitte + Vector(0, 1.0, 0), Vector(0, 1, 0))
            wand = mantel.cut(loch).transformed(self.pl.toMatrix())
            self.assertGreater(wand.common(self.staender).Volume, 0.99 * wand.Volume, sx)

    def test_druckbar_ohne_stuetzen(self):
        self.assertEqual(pruefung.ueberhaenge(self.staender, OBEN), [])
        self.assertEqual(pruefung.ueberhaenge(self.druck, OBEN), [])

    def test_kippt_nicht_beim_tippen(self):
        kraft = pruefung.kippkraft([self.staender, self.welt], self.pl, self.p.front_w, staender.FUSS_Y1)
        self.assertGreater(kraft, 2.5)


if __name__ == "__main__":
    unittest.main()
