#!/bin/sh
# Baut alle Versionen neu: Druckdateien (STL, 3MF, STEP) und gehaeuse-alle-versionen.FCStd nach gehaeuse/.
B=${FREECAD_RES:-/Applications/FreeCAD.app/Contents/Resources}  # FreeCAD-Ressourcen (lib/, bin/python)
cd "$(dirname "$0")" && PYTHONPATH="$B/lib:." exec "$B/bin/python" build.py "$@"
