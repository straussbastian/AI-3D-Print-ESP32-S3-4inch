"""Lage des Waveshare-Referenzmodells in Display-Koordinaten (u, v, w)."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from parameter import Parameter
import referenz

T = 0.02


class TestReferenz(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = Parameter()
        cls.modul = referenz.lade_modul()

    def test_glas_lage(self):
        bb = self.modul["glas"].BoundBox
        self.assertAlmostEqual(bb.XMin, -42.1, delta=T)
        self.assertAlmostEqual(bb.XMax, 42.1, delta=T)
        self.assertAlmostEqual(bb.YMin, -41.27, delta=T)
        self.assertAlmostEqual(bb.YMax, 42.93, delta=T)
        self.assertAlmostEqual(bb.ZMax, 0.7, delta=T)  # Modellglas 0,7 mm, Unterseite bei w = 0

    def test_usb_lage(self):
        bb = self.modul["usb"].BoundBox
        self.assertAlmostEqual(bb.XMax, self.p.usb_mund_u, delta=T)
        self.assertAlmostEqual((bb.YMin + bb.YMax) / 2, self.p.usb_v, delta=T)
        self.assertAlmostEqual(bb.ZMin, -10.55, delta=T)
        self.assertAlmostEqual(self.p.usb_w, bb.ZMin + 3.16 / 2, delta=T)

    def test_taster_lage(self):
        solids = self.modul["taster"].Solids
        self.assertEqual(len(solids), 3)
        self.assertAlmostEqual(max(s.BoundBox.XMax for s in solids), self.p.taster_u, delta=T)
        mitten = sorted((s.BoundBox.YMin + s.BoundBox.YMax) / 2 for s in solids)
        for ist, soll in zip(mitten, self.p.taster_v):
            self.assertAlmostEqual(ist, soll, delta=T)

    def test_glas_echt(self):
        g = referenz.glas_echt(self.p)
        bb = g.BoundBox
        for ist, soll in [(bb.XMin, -42.1), (bb.XMax, 42.1), (bb.YMin, -41.27),
                          (bb.YMax, 42.93), (bb.ZMin, 0.0), (bb.ZMax, 1.0)]:
            self.assertAlmostEqual(ist, soll, delta=T)
        self.assertGreater(g.Volume, 7080)
        self.assertLess(g.Volume, 84.2 * 84.2 * 1.0)


class TestOhneWaveshareModell(unittest.TestCase):
    def test_fehlendes_zip_nennt_download(self):
        with tempfile.TemporaryDirectory() as tmp, \
                mock.patch.object(referenz, "ZIP", Path(tmp) / "fehlt.zip"), \
                mock.patch.object(referenz, "CACHE", Path(tmp) / "cache"):
            with self.assertRaises(FileNotFoundError) as fehler:
                referenz.lade_modul()
        self.assertIn(referenz.DOWNLOAD, str(fehler.exception))
        self.assertIn("referenz/", str(fehler.exception))


if __name__ == "__main__":
    unittest.main()
