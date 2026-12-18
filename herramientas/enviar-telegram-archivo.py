#!/usr/bin/env python3
"""Manda por Telegram (mismo bot y chat de los reportes diarios) el texto de un archivo o un texto suelto.
Uso: py -3 enviar-telegram-archivo.py <archivo.md>      o      py -3 enviar-telegram-archivo.py --texto "hola"
Lee TELEGRAM_BOT_TOKEN y TELEGRAM_CHAT_ID de ~/.claude/channels/telegram/.env (igual que luca_bot.py). El token no se imprime.
Sale con codigo 0 si Telegram contesto ok, 1 si fallo."""
import os, sys, json, urllib.parse, urllib.request

def main():
    if len(sys.argv) < 2:
        raise SystemExit("falta archivo o --texto")
    if sys.argv[1] == "--texto":
        texto = " ".join(sys.argv[2:])
    else:
        texto = open(sys.argv[1], encoding="utf-8").read()
    # 2026-12-10 (Franco): solo lo urgente sale ya; el resto a la cola del resumen diario de las 06:00
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import telegram as _tg
    if not _tg.es_urgente(texto):
        _tg.encolar(texto); print("en cola para el resumen diario"); sys.exit(0)
    env = {}
    for l in open(os.path.expanduser("~/.claude/channels/telegram/.env"), encoding="utf-8"):
        if "=" in l:
            k, v = l.strip().split("=", 1)
            env[k] = v
    ok = True
    for i in range(0, len(texto), 3800):
        datos = urllib.parse.urlencode({"chat_id": env["TELEGRAM_CHAT_ID"], "text": texto[i:i + 3800]}).encode()
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(
                f"https://api.telegram.org/bot{env['TELEGRAM_BOT_TOKEN']}/sendMessage", data=datos), timeout=30).read())
            ok = ok and bool(r.get("ok"))
        except Exception as ex:
            print("Telegram fallo:", type(ex).__name__)
            ok = False
    print("enviado" if ok else "NO enviado")
    sys.exit(0 if ok else 1)

main()
