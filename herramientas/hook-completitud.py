#!/usr/bin/env python3
"""hook-completitud.py — Stop. Regla 76 (Franco, 2026-12-09): RESPUESTA COMPLETA A LA PRIMERA.

POR QUE EXISTE
  2026-12-09: Claude entrego la nota del modo GERENTE diciendo "pega esto y construi". Franco
  pregunto "estas seguro?" y recien ahi aparecieron 7 huecos. Franco: "Eso no puede pasar nunca
  mas... darme la respuesta ya completamente pulida, siempre, en cualquier caso". Una regla en
  CLAUDE.md depende de que el modelo se acuerde; este control lo ejecuta el harness (Anthropic,
  best practices: lo que debe pasar siempre va en un hook; Stop con exit 2 = sigue trabajando).

QUE HACE
  Lee el ultimo texto del asistente. Si anuncia algo como terminado/completo/listo para usar,
  bloquea UNA vez el cierre y exige las 4 pasadas de completitud. Con stop_hook_active=true no
  vuelve a bloquear (nunca un bucle). Mensajes de menos de 25 palabras no se juzgan.
  Ante cualquier error, sale 0 y calla.
"""
import json
import re
import sys

for _flujo in (sys.stdin, sys.stdout, sys.stderr):
    try:
        _flujo.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

ANUNCIA_FIN = re.compile(
    r"\b(listo|lista|listos|todo listo|ya est[aá]|est[aá] complet[oa]|qued[oó] complet[oa]|"
    r"qued[oó] list[oa]|queda list[oa]|terminad[oa]|termin[eé]|complet[eé]|"
    r"peg[aá] esto|pegalo|pegala|est[aá] todo|ahora s[ií] tiene|ya tiene todo)\b",
    re.IGNORECASE,
)
MINIMO = 25

PASADAS = (
    "REGLA 76 (Franco, 2026-12-09) RESPUESTA COMPLETA A LA PRIMERA. Antes de entregar esto como "
    "terminado, hace AHORA las 4 pasadas y completa lo que falte (no se lo cuentes a Franco como "
    "'no estaba completo': lo incompleto se completa ANTES de responder):\n"
    "1) PEDIDO: relee TODOS los mensajes de Franco de este chat (no solo el ultimo). Cada cosa "
    "que pidio esta cubierta, con su detalle?\n"
    "2) LO QUE EXISTE: que hay en el cerebro (scripts, hooks, tareas programadas, skills, agentes, "
    "otras sesiones, carpetas) que esto toca, reusa o puede romper? Esta dicho como se protege?\n"
    "3) REGLAS: choca con alguna regla de CLAUDE.md o decision de Franco? Cual manda? Esta escrito?\n"
    "4) PRUEBA: cada afirmacion esta verificada por artefacto (regla 9) o marcada 'sin verificar' "
    "con como se verifica? Hay criterio de terminado?\n"
    "Si las 4 ya estaban cubiertas, NO repitas la respuesta (Franco la ve dos veces, 2026-12-16): termina sin escribir nada. Si faltaba algo, escribi SOLO lo que falta."
)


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


def hubo_herramientas(ruta):
    """True si desde el ultimo mensaje real de Franco hubo alguna herramienta (trabajo real).
    Respuesta de charla sin herramientas = no se bloquea (Franco 2026-12-16: duplicaba mensajes)."""
    uso = False
    with open(ruta, encoding="utf-8", errors="replace") as f:
        for linea in f:
            try:
                d = json.loads(linea)
            except ValueError:
                continue
            msg = d.get("message") or {}
            cont = msg.get("content")
            if d.get("type") == "user" or msg.get("role") == "user":
                es_resultado = isinstance(cont, list) and any(
                    isinstance(c, dict) and c.get("type") == "tool_result" for c in cont)
                if not es_resultado:
                    uso = False
            elif isinstance(cont, list) and any(
                    isinstance(c, dict) and c.get("type") == "tool_use" for c in cont):
                uso = True
    return uso


def main():
    try:
        datos = json.loads(sys.stdin.read() or "{}")
        if datos.get("stop_hook_active"):
            return 0
        ruta = datos.get("transcript_path")
        if not ruta:
            return 0
        if not hubo_herramientas(ruta):
            return 0
        texto = ultimo_texto(ruta)
        if len(texto.split()) < MINIMO:
            return 0
        if ANUNCIA_FIN.search(texto):
            sys.stderr.write(PASADAS)
            return 2
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
