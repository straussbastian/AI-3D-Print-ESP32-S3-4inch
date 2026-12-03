"""Gesamtbau: Druckdateien v1–v4 und ein FreeCAD-Dokument mit allen Versionen."""
import itertools
import tempfile
import unittest
from pathlib import Path

import FreeCAD
import Mesh

import build

DRUCKTEILE = ["v1-passprobe", "v2-keil", "v3-staender", "v4-staender-schwarz", "v4-gehaeuse-orange"]
FCSTD = "gehaeuse-alle-versionen.FCStd"
OBJEKTE = ["V1_Passprobe", "V2_Keil", "V3_Staender", "V4_Staender", "V4_Gehaeuse", "Parameter"]
MODUL = ["Modul_V2", "Modul_V3", "Modul_V4"]


class TestExport(unittest.TestCase):
    def test_baue_alles(self):
        with tempfile.TemporaryDirectory() as tmp:
            aus = Path(tmp)
            fcstd = build.baue_alles(aus)
            self.assertEqual(fcstd, aus / FCSTD)
            self.assertTrue(fcstd.exists())
            for name, ext in itertools.product(DRUCKTEILE, ("stl", "3mf", "step")):
                self.assertTrue((aus / f"{name}.{ext}").exists(), f"{name}.{ext}")
            for name in DRUCKTEILE:
                netz = Mesh.Mesh(str(aus / f"{name}.stl"))
                self.assertTrue(netz.isSolid(), name)
                self.assertFalse(netz.hasNonManifolds(), name)
                self.assertAlmostEqual(netz.BoundBox.ZMin, 0.0, delta=0.01, msg=name)

            doc = FreeCAD.openDocument(str(fcstd))
            try:
                namen = {o.Name for o in doc.Objects}
                for n in OBJEKTE:
                    self.assertIn(n, namen)
                # Das Waveshare-Modell gehört Waveshare und kommt nicht ins veröffentlichte Dokument
                self.assertEqual(sorted(namen), sorted(OBJEKTE))
                self.assertEqual(doc.getObject("Parameter").TypeId, "Spreadsheet::Sheet")
                # Die Versionen stehen nebeneinander, ohne sich zu überlappen
                bereiche = sorted((doc.getObject(n).Shape.BoundBox.XMin, doc.getObject(n).Shape.BoundBox.XMax)
                                  for n in ("V1_Passprobe", "V2_Keil", "V3_Staender", "V4_Staender"))
                for (_, rechts), (links, _) in zip(bereiche, bereiche[1:]):
                    self.assertLess(rechts, links)
                # Das V4-Gehäuse sitzt im Dokument auf seinem Ständer, nicht daneben
                spalt = doc.getObject("V4_Gehaeuse").Shape.distToShape(doc.getObject("V4_Staender").Shape)[0]
                self.assertGreaterEqual(spalt, 0.1)
                self.assertLessEqual(spalt, 0.2)
            finally:
                FreeCAD.closeDocument(doc.Name)

    def test_mit_modul_zur_ansicht(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc = FreeCAD.openDocument(str(build.baue_alles(Path(tmp), mit_modul=True)))
            try:
                namen = {o.Name for o in doc.Objects}
                for n in OBJEKTE + MODUL:
                    self.assertIn(n, namen)
            finally:
                FreeCAD.closeDocument(doc.Name)


if __name__ == "__main__":
    unittest.main()
