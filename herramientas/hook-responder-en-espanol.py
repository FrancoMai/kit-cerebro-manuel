#!/usr/bin/env python3
"""hook-responder-en-espanol.py — Stop.

POR QUE EXISTE
  El 2026-10-13/14, en una misma sesion, el agente le respondio al dueno en
  ingles TRES veces, la segunda y la tercera con la memoria "responder en
  espanol" ya guardada. Una memoria depende de que el agente se acuerde; esto
  lo ejecuta el harness al terminar cada respuesta.
  Leccion madre: [[2026-08-11-cerebro-ia-leccion-que-se-repite-pide-compuerta]].

QUE HACE
  Lee el ultimo mensaje de texto del asistente en el transcript. Si tiene mas
  palabras comunes del ingles que del espanol, bloquea el cierre del turno y le
  pide al modelo que reescriba la respuesta en espanol rioplatense.
  Si stop_hook_active es true (ya se bloqueo una vez) no vuelve a bloquear:
  nunca un bucle. Ante cualquier error, sale 0 y calla.
"""
import json
import re
import sys

for _flujo in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _flujo.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

INGLES = set("the and is are was were this that with for you your have has not "
             "but what which will would should could here there they them it's "
             "i'm don't can't i'll we're let's from into about".split())
ESPANOL = set("el la los las que de del y es son fue esta este con para por "
              "pero como mas ya no se lo te tu vos hay sin muy todo cuando "
              "porque tambien ahora".split())
MINIMO = 25  # palabras: mensajes muy cortos no se juzgan


def ultimo_texto(ruta):
    texto = ""
    with open(ruta, encoding="utf-8", errors="replace") as f:
        for linea in f:
            try:
                d = json.loads(linea)
            except ValueError:
                continue
            msg = d.get("message") or {}
            if d.get("type") != "assistant" and msg.get("role") != "assistant":
                continue
            cont = msg.get("content")
            partes = []
            if isinstance(cont, str):
                partes.append(cont)
            elif isinstance(cont, list):
                for c in cont:
                    if isinstance(c, dict) and c.get("type") == "text":
                        partes.append(c.get("text", ""))
            if partes:
                texto = "\n".join(partes)
    return texto


def main():
    try:
        datos = json.load(sys.stdin)
        if datos.get("stop_hook_active"):
            return 0
        texto = ultimo_texto(datos.get("transcript_path", ""))
        texto = re.sub(r"```.*?```|`[^`]*`|https?://\S+", " ", texto, flags=re.S)
        palabras = re.findall(r"[a-záéíóúñ']+", texto.lower())
        if len(palabras) < MINIMO:
            return 0
        en = sum(p in INGLES for p in palabras)
        es = sum(p in ESPANOL for p in palabras)
        if en > es:
            print(json.dumps({
                "decision": "block",
                "reason": "La respuesta salio en ingles. El dueno pidio "
                          "TODO en espanol rioplatense, sin excepcion: "
                          "reescribila completa en espanol.",
            }, ensure_ascii=False))
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
