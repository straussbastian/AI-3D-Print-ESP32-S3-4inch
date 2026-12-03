"""Alle Maße des 45°-Gehäuses (mm).

Display-Koordinaten (u, v, w): von vorn gesehen u nach rechts (USB-Seite +u),
v nach oben entlang der Schräge, w aus dem Glas heraus. Ursprung in der Mitte
der aktiven Fläche, w = 0 ist die Glasunterseite.
Spec: docs/superpowers/specs/2026-12-03-gehaeuse-45grad-design.md
"""
from dataclasses import dataclass

A = 0.5 ** 0.5  # sin 45° = cos 45°


@dataclass(frozen=True)
class Parameter:
    # Spec-Tabelle „Parameter (Startwerte)“
    glasdicke: float = 1.0
    klebeband: float = 0.5
    glasspiel: float = 0.25
    wand: float = 2.5
    rahmen_dicke: float = 2.0
    hohlraum_tiefe: float = 17.0
    flexband_freiraum: float = 0.5
    passprobe_tiefe: float = 20.0
    kinn: float = 14.0
    usb_breite: float = 13.0
    usb_hoehe: float = 7.5
    usb_r: float = 2.0
    taster_bohrung: float = 3.5
    stecker_luecke: float = 0.0  # grüner Stecker wird abgezogen → unterer Rahmen durchgehend

    # Glas und Modul (aus dem Waveshare-STEP, Display-Koordinaten)
    glas_u: float = 42.1  # halbe Glasbreite
    glas_v_unten: float = -41.27
    glas_v_oben: float = 42.93
    glas_r: float = 2.2
    tasche_r: float = 2.45  # = glas_r + glasspiel: Ecken konzentrisch, überall 0,25 mm Spiel
    rahmen_innen_links: float = -37.99
    rahmen_innen_rechts: float = 38.30
    rahmen_innen_unten: float = -36.89
    usb_mund_u: float = 36.98
    usb_v: float = -9.88
    usb_w: float = -8.97
    taster_u: float = 38.02
    taster_v: tuple = (15.48, 22.68, 29.88)
    taster_namen: tuple = ("BOOT", "RST", "PWR")
    taster_w: float = -9.55

    # Gehäuse
    boden: float = 2.5
    fuss_d: float = 10.0
    fuss_tiefe: float = 1.0
    schrift: str = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
    schrift_hoehe: float = 2.5
    schrift_tiefe: float = 0.4

    @property
    def front_w(self):
        return self.glasdicke

    @property
    def rahmen_oben_w(self):
        return -self.klebeband

    @property
    def rahmen_unten_w(self):
        return -self.klebeband - self.rahmen_dicke

    @property
    def tasche_u(self):
        return self.glas_u + self.glasspiel

    @property
    def tasche_v_unten(self):
        return self.glas_v_unten - self.glasspiel

    @property
    def tasche_v_oben(self):
        return self.glas_v_oben + self.glasspiel

    @property
    def aussen_u(self):
        return self.tasche_u + self.wand

    @property
    def aussen_v_unten(self):
        return self.tasche_v_unten - self.wand

    @property
    def aussen_v_oben(self):
        return self.tasche_v_oben + self.wand

    @property
    def hohlraum_w(self):
        return -self.hohlraum_tiefe

    @property
    def hohlraum_v_oben(self):
        return self.tasche_v_oben + self.flexband_freiraum
