#!/bin/sh
# Prüfungen mit FreeCADs eigenem Python (unittest). Aufruf: cad/test.sh [-k name]
B=${FREECAD_RES:-/Applications/FreeCAD.app/Contents/Resources}  # FreeCAD-Ressourcen (lib/, bin/python)
cd "$(dirname "$0")" && PYTHONPATH="$B/lib:." exec "$B/bin/python" -m unittest discover -s tests -v "$@"
