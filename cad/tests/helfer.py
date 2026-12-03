"""Gemeinsame Hilfen für die Tests (Display-Koordinaten)."""
import FreeCAD

import pruefung


def frei_box(w_unten):
    """Bereich innerhalb der Rahmenöffnung, in dem es kein Gehäusematerial gibt."""
    return FreeCAD.BoundBox(-37.9, -36.8, w_unten, 38.2, 43.1, 0.7)


def modul_teile(modul):
    return list(modul.values())


def einsetz_teile(modul):
    """Alles, was beim Einsetzen durch die Rahmenöffnung muss: alles unter der Glasunterseite."""
    unter_glas = pruefung.quader(-50, 50, -50, 50, -30, 0)
    return [modul["glas"].common(unter_glas)] + [modul[g] for g in ("platine", "bauteile", "usb", "taster", "klemme")]
