# -*- coding: utf-8 -*-
"""despertar.py - entrega un mensaje a un chat de Claude Code ABIERTO (vivo, idle u ocupado)
por la mensajeria oficial entre sesiones (SendMessage; docs code.claude.com/docs/en/cross-session-messaging):
un chat idle arranca un turno con el mensaje; uno ocupado lo lee entre herramientas.
Via: relevo de un solo uso `claude -p --model haiku` que solo puede usar SendMessage (2026-12-14).
Nunca abre otra copia del chat. Si falla -> False (el llamador deja el buzon y loguea).
Uso CLI: py -3 despertar.py <sessionId> "<texto>"   |   py -3 despertar.py --vivo <sessionId>
"""
import ctypes, glob, json, os, subprocess, sys, time

SES = os.path.join(os.path.expanduser("~"), ".claude", "sessions")
CLAUDE = os.path.expanduser(r"~\.local\bin\claude.exe")
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "torre", "despertar.jsonl")


def _pid_vivo(pid):
    if os.name != "nt":
        try: os.kill(pid, 0); return True
        except Exception: return False
    h = ctypes.windll.kernel32.OpenProcess(0x1000, False, int(pid))  # QUERY_LIMITED_INFORMATION
    if not h: return False
    code = ctypes.c_ulong()
    ok = ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
    ctypes.windll.kernel32.CloseHandle(h)
    return bool(ok) and code.value == 259  # STILL_ACTIVE


def sesion_viva(sid):
    """Devuelve el registro de ~/.claude/sessions/<pid>.json del chat abierto con ese sessionId, o None."""
    for f in glob.glob(os.path.join(SES, "*.json")):
        try: d = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        if d.get("sessionId") == sid and d.get("messagingSocketPath") and _pid_vivo(d.get("pid") or 0):
            return d
    return None


def _log(r):
    try:
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as h: h.write(json.dumps(r, ensure_ascii=False) + "\n")
    except Exception: pass


def despertar(sid, texto, timeout=150):
    """True si el relevo confirma que SendMessage llego a la sesion."""
    viva = sesion_viva(sid)
    r = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"), "sid": sid, "estado_chat": (viva or {}).get("status"), "ok": False}
    if not viva:
        r["motivo"] = "no hay chat abierto con ese sid"; _log(r); return False
    nombre = (viva.get("name") or "").replace("\n", " ")[:200]
    prompt = ("Sos un relevo mecanico. Destino: la sesion local llamada \"" + nombre + "\" (sessionId " + sid + ", pipe "
              + viva.get("messagingSocketPath", "") + "). Llama a SendMessage con to=\"" + nombre + "\"; si dice que el nombre es "
              "ambiguo o no alcanza, llama ListAgents, busca la fila de ESE sessionId/nombre y reenvia con to=\"<nombre> [ref]\" de esa fila "
              "(nunca a otra sesion; si no podes identificarla con certeza, no envies y responde FALLO). message="
              "EXACTAMENTE el texto entre <<<MSG y MSG>>> (sin esas marcas, sin cambiar nada). No hagas nada mas. "
              "Despues responde una sola linea: ENTREGADO si el resultado fue exitoso, o FALLO: <motivo>.\n<<<MSG\n" + texto + "\nMSG>>>")
    try:
        p = subprocess.run([CLAUDE, "-p", "--model", "haiku", "--output-format", "stream-json", "--verbose", "--allowedTools", "SendMessage", "ListAgents",
                            "--disallowedTools", "Bash", "Edit", "Write", "Read", "--max-turns", "4"],
                           input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=timeout,
                           cwd=os.path.dirname(os.path.abspath(__file__)),
                           creationflags=0x08000000 if os.name == "nt" else 0)
        # La verdad es el resultado de la herramienta SendMessage, no lo que diga el relevo
        # (el texto del mensaje puede "mandarle" al relevo otra respuesta; paso en la prueba 14/12).
        ids, res = set(), []
        for ln in (p.stdout or "").splitlines():
            try: ev = json.loads(ln)
            except Exception: continue
            for c in ((ev.get("message") or {}).get("content") or []) if isinstance((ev.get("message") or {}).get("content"), list) else []:
                if c.get("type") == "tool_use" and c.get("name") == "SendMessage": ids.add(c.get("id"))
                elif c.get("type") == "tool_result" and c.get("tool_use_id") in ids:
                    t = c.get("content"); t = json.dumps(t, ensure_ascii=False) if not isinstance(t, str) else t
                    res.append((bool(c.get("is_error")), t))
        r["salida"] = " | ".join(t[:200] for _, t in res) or (p.stdout or "")[-200:]
        r["ok"] = any(not err and ('"success":true' in t.replace("\\", "").replace(" ", "")) for err, t in res)
    except Exception as e:
        r["motivo"] = str(e)[:200]
    _log(r)
    return r["ok"]


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--vivo":
        print(json.dumps(sesion_viva(sys.argv[2]), ensure_ascii=False)); sys.exit(0)
    ok = despertar(sys.argv[1], sys.argv[2])
    print("ENTREGADO" if ok else "FALLO"); sys.exit(0 if ok else 1)
