#!/usr/bin/env python3
"""Lanzador del método 6C: corre un script con el Python del método, igual en Mac y en Windows.

    Mac:      python3 ~/herramientas/metodo-6c/6c.py <script> [argumentos]
    Windows:  py -3 ~/herramientas/metodo-6c/6c.py <script> [argumentos]

<script> es el nombre sin «.py»: vsl_cadena, ritmo_natural, montar_warp, revision_humana, transcribir_literal…
Ejemplo:  python3 ~/herramientas/metodo-6c/6c.py revision_humana mi-video/final.mp4 --carpeta mi-video
"""
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
PY = os.path.join(BASE, ".venv", "Scripts", "python.exe") if os.name == "nt" else os.path.join(BASE, ".venv", "bin", "python")


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        print("scripts:", ", ".join(sorted(f[:-3] for f in os.listdir(os.path.join(BASE, "scripts"))
                                            if f.endswith(".py") and f != "compat.py")))
        return 0
    nombre = sys.argv[1][:-3] if sys.argv[1].endswith(".py") else sys.argv[1]
    script = os.path.join(BASE, "scripts", nombre + ".py")
    if not os.path.exists(script):
        print(f"No existe el script «{nombre}». Mirá la lista con: 6c.py --help")
        return 2
    if not os.path.exists(PY):
        print("El método 6C todavía no está preparado en esta computadora. Corré primero:\n"
              f"  {'py -3' if os.name == 'nt' else 'python3'} {os.path.join(BASE, 'preparar.py')}")
        return 3
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    return subprocess.call([PY, script, *sys.argv[2:]], env=env)


if __name__ == "__main__":
    sys.exit(main())
