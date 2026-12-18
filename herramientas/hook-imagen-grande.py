#!/usr/bin/env python3
"""hook-imagen-grande.py — PreToolUse de Read.

POR QUE EXISTE
  Leer una captura PNG/JPG completa mete 90-170 mil tokens al chat, y se
  releen en cada turno. Medido 2026-11-07: 417 lecturas asi en los chats del
  cerebro. Esta compuerta frena la lectura y le indica la miniatura.

QUE HACE
  Si Read apunta a una imagen de mas de 300 KB que no es -mini.jpg, la bloquea
  y le pide a Claude correr miniatura.py y leer el -mini.jpg resultante.
  Ante cualquier error sale 0 y calla (nunca bloquea por fallar el hook).
"""
import json
import os
import sys

LIMITE = 300 * 1024
EXTENSIONES = (".png", ".jpg", ".jpeg", ".webp")


def main() -> int:
    try:
        datos = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        ruta = (datos.get("tool_input") or {}).get("file_path", "")
        if not ruta.lower().endswith(EXTENSIONES):
            return 0
        if "-mini." in os.path.basename(ruta).lower():
            return 0
        if not os.path.isfile(ruta) or os.path.getsize(ruta) <= LIMITE:
            return 0
        mb = os.path.getsize(ruta) / 1024 / 1024
        motivo = (
            f"Imagen de {mb:.1f} MB: leerla completa gasta miles de tokens en cada turno. "
            f"Corre: py -3 \"~/herramientas/miniatura.py\" \"{ruta}\" "
            "y lee la ruta -mini.jpg que devuelve. Si el original hace falta para algo "
            "puntual, decilo al dueno."
        )
        salida = {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": motivo,
            }
        }
        print(json.dumps(salida, ensure_ascii=False))
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
