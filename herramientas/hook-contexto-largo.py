#!/usr/bin/env python3
"""hook-contexto-largo.py — UserPromptSubmit.

POR QUE EXISTE
  Cada mensaje relee TODO el chat. Un chat de 300k cuesta 300k por mensaje.
  Medido 2026-11-07: chats de 674k y 965k tokens. El dueno tiene que enterarse
  antes de que el chat se haga caro, no despues.

QUE HACE
  Lee el transcript del chat actual (transcript_path) y toma el contexto del
  ultimo mensaje del asistente (input + cache leido + cache creado).
    - >= 150k: avisa a Claude que lo diga explicito al dueno en 1 linea.
    - >= 100k: aviso suave.
  Lo que imprime sale como contexto para Claude. Ante cualquier error, calla.
"""
import json
import os
import sys

UMBRAL_ALTO = 150_000
UMBRAL_SUAVE = 100_000
COLA_BYTES = 3_000_000


def ultimo_contexto(ruta: str) -> int:
    with open(ruta, "rb") as f:
        f.seek(0, os.SEEK_END)
        tam = f.tell()
        f.seek(max(0, tam - COLA_BYTES))
        cola = f.read().decode("utf-8", errors="ignore").splitlines()
    for linea in reversed(cola):
        if '"usage"' not in linea:
            continue
        try:
            d = json.loads(linea)
        except Exception:
            continue
        m = d.get("message") or {}
        u = m.get("usage")
        if d.get("type") != "assistant" or not u:
            continue
        return (
            u.get("input_tokens", 0)
            + u.get("cache_read_input_tokens", 0)
            + u.get("cache_creation_input_tokens", 0)
        )
    return 0


def main() -> int:
    try:
        datos = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        ruta = datos.get("transcript_path", "")
        if not ruta or not os.path.isfile(ruta):
            return 0
        ctx = ultimo_contexto(ruta)
        k = round(ctx / 1000)
        if ctx >= UMBRAL_ALTO:
            print(
                f"AVISO DE CONTEXTO: este chat va en ~{k}k tokens (limite de criterio: 150k). "
                "Regla 50 de CLAUDE.md: antes de responder, decile al dueno en UNA linea explicita "
                "que el chat esta muy largo y que se compacta solo (o /compact). Chat nuevo solo si "
                "cambia el tema. Despues responde el pedido igual."
            )
        elif ctx >= UMBRAL_SUAVE:
            print(
                f"Contexto del chat: ~{k}k tokens. Si el pedido es largo, avisa en una linea "
                "que a 150k se compacta solo (regla 50)."
            )
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
