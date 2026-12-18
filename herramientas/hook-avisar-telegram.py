#!/usr/bin/env python3
"""hook-avisar-telegram.py — Notification + Stop + PermissionRequest. Le avisa al
dueño por Telegram cuando un chat de Claude termina o lo necesita, y le deja
aprobar los permisos desde el celu.

POR QUE EXISTE
  El dueño trabaja con varios chats abiertos a la vez y con tareas largas (renders
  de UGC, tandas de imágenes, escalas de Meta). Hasta el 2026-10-18 la única forma
  de saber si un chat había terminado, o estaba trabado esperando un permiso, era
  volver a la Mac a mirar. El 2026-10-19 pidió: lo terminado, UNA línea ("terminados
  y subidos los ads de la oferta en frances"); lo que necesita su OK, con "ACCION REQUERIDA:"
  adelante; y poder dar el permiso por Telegram.

QUE HACE
  - Stop: si el pedido tardó 4 min o más (TELEGRAM_AVISO_MINUTOS), o 1 min o más con
    la Mac sin tocar hace 2 min, manda UNA línea. La escribe Haiku (`claude -p`, sin
    hooks ni herramientas, en un proceso aparte para no frenar el chat): qué quedó
    hecho, o "ACCION REQUERIDA: ..." si la respuesta le pide una decisión. Si Haiku
    falla, va la primera línea de la respuesta. Un mismo pedido avisa una sola vez
    cada 5 minutos (las tareas en segundo plano despiertan al chat varias veces).
  - PermissionRequest: si la Mac está sin tocar hace 60 s o más (él no está), manda
    "ACCION REQUERIDA: <qué>" con botones Aprobar / Rechazar y espera hasta 25 min.
    Si toca la Mac mientras espera, suelta y el permiso queda en la Mac de siempre.
    Si él está en la Mac, no manda nada: decide el diálogo de siempre.
  - Notification de permiso (o pregunta de un conector): si ya salió el mensaje con
    botones, calla; si no, una línea de aviso. "Esperando tu respuesta": nunca.
  - Calla en la sesión del bot (la que corre con --channels): esa ya le escribe
    por Telegram y sus permisos le llegan con los botones del plugin. Tampoco
    actúa en chats sin diálogo (`claude -p`, modo dontAsk o bypassPermissions).
  Nunca bloquea por error: si algo falla, lo anota en logs/ y deja el flujo normal.
  El texto pasa por el tapado de secretos de telegram.py.

COMO SE APRUEBA DESDE TELEGRAM (sin segundo bot)
  Telegram deja un solo lector de mensajes por bot, y ese lector es el plugin de la
  sesión del bot. Los botones usan el formato del plugin (perm:allow:<5 letras>):
  al tocarlos, el plugin solo verifica que sea el dueño (allowFrom), le agrega al
  texto "✅ Allowed" o "❌ Denied" y saca los botones. Este hook sondea cada 2 s con
  editMessageReplyMarkup: "not modified" = sigue pendiente; si cambió, lee el texto
  que dejó el plugin y lo traduce. Sin sesión del bot prendida, el toque queda en
  cola hasta que el vigilante la levanta (<= 5 min). Si un día el plugin cambia ese
  formato, los botones dejan de responder y el permiso queda en la Mac: el hook no
  aprueba nada que no sea exactamente texto + "✅ Allowed".

COMO SE REGISTRA (lo corre el dueño: Claude Code no deja que Claude edite su
propio settings.json)
  python3 ~/herramientas/hook-avisar-telegram.py --registrar

COMO SE PRUEBA
  python3 ~/herramientas/hook-avisar-telegram.py --probar   (simula, no manda nada)
"""
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
LOG = os.path.join(AQUI, "logs", "telegram-avisos.log")
ESTADO = os.path.join(AQUI, "logs", "telegram-avisos-estado.json")
MINUTOS = float(os.environ.get("TELEGRAM_AVISO_MINUTOS", "4"))
REAVISO_SEG = 300
AUSENTE_SEG = 60          # Mac sin tocar desde hace esto = el dueño no está
VOLVIO_SEG = 4            # Mac tocada hace menos que esto = volvió
ESPERA_PERMISO_SEG = 25 * 60
SONDEO_SEG = 2
MODELO_RESUMEN = "claude-haiku-5-5"
LETRAS_ID = "abcdefghijkmnopqrstuvwxyz"  # el plugin acepta [a-km-z]{5}
APROBADO, RECHAZADO = "✅ Allowed", "❌ Denied"   # lo que escribe el plugin


def _log(texto):
    try:
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {texto}\n")
    except OSError:
        pass


def _procesos_padre():
    """Los argumentos de los procesos padre (hasta 6 niveles)."""
    pid, cadena = os.getppid(), []
    for _ in range(6):
        try:
            salida = subprocess.run(["ps", "-o", "ppid=,args=", "-p", str(pid)],
                                    capture_output=True, text=True, timeout=3).stdout
        except (OSError, subprocess.SubprocessError):
            break
        partes = salida.strip().split(None, 1)
        if len(partes) < 2:
            break
        cadena.append(partes[1])
        pid = int(partes[0])
        if pid <= 1:
            break
    return cadena


def _es_sesion_del_bot(padres):
    return any("--channels" in a for a in padres)


def _es_sin_dialogo(padres, d):
    if d.get("permission_mode") in ("dontAsk", "bypassPermissions"):
        return True
    for a in padres:
        partes = a.split()
        if partes and os.path.basename(partes[0]) == "claude" and (
                "-p" in partes or "--print" in partes):
            return True
    return False


def _mac_sin_tocar():
    """Segundos desde el último toque de teclado o mouse en la Mac (None si no se sabe)."""
    try:
        salida = subprocess.run(["ioreg", "-c", "IOHIDSystem"], capture_output=True,
                                text=True, timeout=3).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    for linea in salida.splitlines():
        if "HIDIdleTime" in linea:
            try:
                return int(linea.rsplit("=", 1)[1].strip()) / 1e9
            except (IndexError, ValueError):
                return None
    return None


def _texto_humano(entrada):
    """Lo que escribió el dueño en una entrada 'user' del transcript, o None si es
    un resultado de herramienta, un aviso del sistema o una notificación de tarea."""
    if entrada.get("type") != "user" or entrada.get("isMeta"):
        return None
    contenido = (entrada.get("message") or {}).get("content")
    if isinstance(contenido, str):
        bloques = [contenido]
    elif isinstance(contenido, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in contenido):
            return None
        bloques = [b.get("text", "") for b in contenido
                   if isinstance(b, dict) and b.get("type") == "text"]
    else:
        return None
    for t in bloques:
        t = t.strip()
        if t and not t.startswith("<"):
            return t
    return None


def _leer_transcript(ruta):
    primero = ultimo = momento = respuesta = None
    try:
        with open(ruta, encoding="utf-8") as f:
            for linea in f:
                try:
                    e = json.loads(linea)
                except ValueError:
                    continue
                t = _texto_humano(e)
                if t:
                    primero = primero or t
                    ultimo, momento, respuesta = t, e.get("timestamp"), None
                elif e.get("type") == "assistant":
                    contenido = (e.get("message") or {}).get("content")
                    if isinstance(contenido, list):
                        txt = "\n".join(b.get("text", "") for b in contenido
                                        if isinstance(b, dict) and b.get("type") == "text").strip()
                        if txt:
                            respuesta = txt
    except OSError:
        pass
    return primero, ultimo, momento, respuesta


def _segundos(iso):
    try:
        return datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp()
    except (AttributeError, ValueError):
        return None


def _corto(texto, n):
    texto = " ".join((texto or "").split())
    return texto if len(texto) <= n else texto[: n - 1].rstrip() + "…"


def _cargar_estado():
    try:
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _guardar_estado(estado):
    recientes = sorted(estado.items(), key=lambda kv: kv[1].get("hora", 0))[-50:]
    try:
        os.makedirs(os.path.dirname(ESTADO), exist_ok=True)
        with open(ESTADO, "w", encoding="utf-8") as f:
            json.dump(dict(recientes), f)
    except OSError:
        pass


# ---------------------------------------------------------------- Stop: una línea

PROMPT_RESUMEN = """Pedido del dueño: «{pedido}»
Respuesta final del asistente: «{respuesta}»

Devolvé SOLO una línea. Solo si la respuesta le pregunta algo al dueño o le pide \
explícitamente que decida, apruebe o haga algo, la línea es 'ACCION REQUERIDA: ' + qué tiene que decidir o hacer (máx 12 \
palabras). Si no, una línea de qué quedó hecho, máx 10 palabras, minúsculas, sin \
punto final, sin emojis, estilo 'terminados y subidos los ads de la oferta en frances'."""


def _primera_linea(texto):
    for linea in (texto or "").splitlines():
        linea = linea.strip().lstrip("#>*-| ").replace("**", "").replace("`", "").strip()
        if linea:
            return _corto(linea, 120)
    return "terminó un chat"


def resumir(pedido, respuesta):
    """Una línea para el celu. Haiku sin hooks ni herramientas; si falla, la primera
    línea de la respuesta."""
    entorno = dict(os.environ)
    entorno["PATH"] = os.pathsep.join([os.path.expanduser("~/.local/bin"),
                                       "/opt/homebrew/bin", "/usr/local/bin",
                                       entorno.get("PATH", "/usr/bin:/bin")])
    entorno["TELEGRAM_AVISO_MINUTOS"] = "100000"
    for clave in [k for k in entorno if k.startswith(("CLAUDE_CODE_", "CLAUDECODE"))]:
        del entorno[clave]
    prompt = PROMPT_RESUMEN.format(pedido=_corto(pedido, 400), respuesta=(respuesta or "")[:3500])
    try:
        r = subprocess.run(
            ["claude", "-p", prompt, "--model", MODELO_RESUMEN,
             "--settings", '{"disableAllHooks": true}', "--setting-sources", "local",
             "--strict-mcp-config", "--tools", "", "--no-session-persistence",
             "--disable-slash-commands", "--output-format", "text"],
            cwd=tempfile.gettempdir(), env=entorno, capture_output=True, text=True,
            timeout=45, stdin=subprocess.DEVNULL)
        linea = _primera_linea(r.stdout) if r.returncode == 0 and r.stdout.strip() else None
    except (OSError, subprocess.SubprocessError):
        linea = None
    return linea.strip("\"'«»") if linea else _primera_linea(respuesta)


def debe_avisar_fin(d, ahora=None, sin_tocar=None):
    """(pedido, respuesta) si este Stop merece la línea, o None."""
    ahora = ahora or time.time()
    _, ultimo, momento, respuesta = _leer_transcript(d.get("transcript_path") or "")
    inicio = _segundos(momento)
    if inicio is None:
        return None
    dura = ahora - inicio
    ausente = sin_tocar is not None and sin_tocar >= 120
    if dura < MINUTOS * 60 and not (ausente and dura >= 60):
        return None
    estado = _cargar_estado()
    sesion = d.get("session_id") or "?"
    previo = estado.get(sesion)
    if previo and previo.get("pedido") == momento and ahora - previo.get("hora", 0) < REAVISO_SEG:
        return None
    estado[sesion] = {"pedido": momento, "hora": ahora}
    _guardar_estado(estado)
    return ultimo, d.get("last_assistant_message") or respuesta or ""


def lanzar_resumen(pedido, respuesta):
    """El resumen corre aparte: el chat no espera a Haiku ni a Telegram."""
    p = subprocess.Popen([sys.executable, os.path.abspath(__file__), "--resumir"],
                         stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)
    p.stdin.write(json.dumps({"pedido": pedido, "respuesta": respuesta[:4000]}).encode())
    p.stdin.close()


# ------------------------------------------------- PermissionRequest: con botones

def _que_pide(d):
    """(qué, detalle) en criollo para el mensaje de permiso."""
    herramienta = d.get("tool_name") or "?"
    entrada = d.get("tool_input") or {}
    if herramienta == "Bash":
        return (entrada.get("description") or "correr un comando",
                _corto(entrada.get("command"), 300))
    if herramienta in ("Edit", "Write", "NotebookEdit", "MultiEdit"):
        ruta = entrada.get("file_path") or entrada.get("notebook_path") or "?"
        return f"editar {os.path.basename(ruta)}", ruta
    if herramienta.startswith("mcp__"):
        partes = herramienta.split("__")
        servidor = partes[1].replace("claude_ai_", "").replace("_", " ")
        return f"{servidor}: {partes[-1]}", _corto(json.dumps(entrada, ensure_ascii=False), 300)
    return herramienta, _corto(json.dumps(entrada, ensure_ascii=False), 300)


def texto_permiso(d):
    primero, _, _, _ = _leer_transcript(d.get("transcript_path") or "")
    que, detalle = _que_pide(d)
    return f"ACCION REQUERIDA: {_corto(que, 90)}\n{detalle}\nChat: «{_corto(primero, 60)}»"


def _decision(behavior, mensaje=None):
    decision = {"behavior": behavior}
    if mensaje:
        decision["message"] = mensaje
    return {"hookSpecificOutput": {"hookEventName": "PermissionRequest", "decision": decision}}


def pedir_permiso(d, mirar_la_mac=True):
    """Manda el pedido con botones y espera. Devuelve la salida del hook o None."""
    import telegram
    rid = "".join(random.choice(LETRAS_ID) for _ in range(5))
    chat, mid, enviado, teclado = telegram.enviar_con_botones(
        texto_permiso(d), [("✅ Aprobar", f"perm:allow:{rid}"), ("❌ Rechazar", f"perm:deny:{rid}")])
    estado = _cargar_estado()
    estado["perm:" + (d.get("session_id") or "?")] = {"hora": time.time()}
    _guardar_estado(estado)
    _log(f"PermissionRequest enviado ({d.get('session_id')}, {d.get('tool_name')})")

    def cerrar(pie):
        try:
            telegram.llamar("editMessageText", {"chat_id": chat, "message_id": mid,
                                                "text": f"{enviado}\n{pie}"})
        except RuntimeError:
            pass

    limite = time.time() + ESPERA_PERMISO_SEG
    while time.time() < limite:
        time.sleep(SONDEO_SEG)
        try:
            r = telegram.llamar("editMessageReplyMarkup", {
                "chat_id": chat, "message_id": mid, "reply_markup": teclado})
        except RuntimeError as e:
            if "not modified" not in str(e):
                if "not found" in str(e):
                    return None
                _log(f"sondeo: {e}")
        else:
            texto = (r.get("text") if isinstance(r, dict) else "") or ""
            if texto.strip() == f"{enviado}\n\n{APROBADO}".strip():
                cerrar("✅ Aprobado")
                _log(f"PermissionRequest APROBADO por Telegram ({d.get('session_id')})")
                return _decision("allow")
            if texto.strip() == f"{enviado}\n\n{RECHAZADO}".strip():
                cerrar("❌ Rechazado")
                _log(f"PermissionRequest RECHAZADO por Telegram ({d.get('session_id')})")
                return _decision("deny", "El dueño lo rechazó por Telegram.")
            # cambió por otra cosa: el sondeo ya repuso los botones, se sigue esperando
        sin_tocar = _mac_sin_tocar() if mirar_la_mac else None
        if sin_tocar is not None and sin_tocar < VOLVIO_SEG:
            cerrar("(volviste a la Mac: respondelo ahí)")
            return None
    cerrar("(venció: queda esperando en la Mac)")
    return None


# ---------------------------------------------------------------- Notification

def texto_notificacion(d, ahora=None):
    ahora = ahora or time.time()
    tipo = d.get("notification_type")
    mensaje = d.get("message") or ""
    es_permiso = (tipo in ("permission_prompt", "elicitation_dialog")
                  or (not tipo and "permission" in mensaje.lower()))
    if not es_permiso:
        return None
    previo = _cargar_estado().get("perm:" + (d.get("session_id") or "?"))
    if previo and ahora - previo.get("hora", 0) < ESPERA_PERMISO_SEG + 60:
        return None  # ya le llegó con botones
    primero, _, _, _ = _leer_transcript(d.get("transcript_path") or "")
    return f"ACCION REQUERIDA: un chat espera tu permiso en la Mac («{_corto(primero, 60)}»)"


# ---------------------------------------------------------------- comandos

def registrar():
    ruta = os.path.expanduser("~/.claude/settings.json")
    try:
        with open(ruta, encoding="utf-8") as f:
            ajustes = json.load(f)
    except FileNotFoundError:
        ajustes = {}
    else:
        shutil.copy(ruta, ruta + ".respaldo-" + time.strftime("%Y%m%d-%H%M%S"))
    comando = f'python3 "{os.path.abspath(__file__)}"'
    sumados = []
    for evento, espera in (("Notification", 20), ("Stop", 20),
                           ("PermissionRequest", ESPERA_PERMISO_SEG + 120)):
        lista = ajustes.setdefault("hooks", {}).setdefault(evento, [])
        if not any(h.get("command") == comando for m in lista for h in m.get("hooks", [])):
            lista.append({"hooks": [{"type": "command", "command": comando, "timeout": espera}]})
            sumados.append(evento)
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(ajustes, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"OK: sumados {', '.join(sumados)}" if sumados else "OK: ya estaban registrados")
    print("Toman efecto en los chats que abras desde ahora.")


def probar():
    tmp = tempfile.mkdtemp()
    tr = os.path.join(tmp, "t.jsonl")
    hace = lambda m: datetime.utcfromtimestamp(time.time() - m * 60).isoformat() + "Z"
    with open(tr, "w", encoding="utf-8") as f:
        for e in (
            {"type": "user", "timestamp": hace(20), "message": {"content": "armá 6 UGC de la oferta en FR"}},
            {"type": "user", "timestamp": hace(19), "message": {"content": [{"type": "tool_result"}]}},
            {"type": "user", "timestamp": hace(9), "message": {"content": "<task-notification>listo</task-notification>"}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": "Listos los 6 videos en Drive POR SUBIR. token: <TOKEN_TELEGRAM>"}]}},
        ):
            f.write(json.dumps(e) + "\n")
    global ESTADO
    ESTADO = os.path.join(tmp, "estado.json")
    base = {"cwd": "/Users/x/cerebro", "transcript_path": tr, "session_id": "s1"}
    from telegram import tapar_secretos
    print("--- permiso (texto del mensaje con botones):")
    print(tapar_secretos(texto_permiso({**base, "hook_event_name": "PermissionRequest", "tool_name": "Bash",
                                        "tool_input": {"command": "python3 subir.py --cp X",
                                                       "description": "Subir 6 anuncios a la cuenta X"}})))
    print("--- notificación de permiso sin botones previos:")
    print(texto_notificacion({**base, "notification_type": "permission_prompt", "message": "needs permission"}))
    print("--- esperando respuesta (calla):",
          texto_notificacion({**base, "notification_type": "idle_prompt", "message": "waiting"}))
    fin = debe_avisar_fin({**base, "hook_event_name": "Stop"})
    print("--- terminó tras 20 min, línea de Haiku:")
    print(tapar_secretos(resumir(*fin)) if fin else "(no manda nada)")
    print("--- mismo pedido enseguida (calla):", debe_avisar_fin({**base, "hook_event_name": "Stop"}))
    padres = _procesos_padre()
    print(f"--- ¿sesión del bot?: {_es_sesion_del_bot(padres)} | Mac sin tocar: {_mac_sin_tocar()} s")


def main():
    if "--probar" in sys.argv:
        probar()
        return 0
    if "--registrar" in sys.argv:
        registrar()
        return 0
    if "--probar-boton" in sys.argv:  # manda un pedido de prueba de verdad y espera el toque
        global ESPERA_PERMISO_SEG
        ESPERA_PERMISO_SEG = 300
        salida = pedir_permiso({"tool_name": "Bash", "session_id": "prueba", "tool_input": {
            "command": "(prueba: no corre nada)",
            "description": "PRUEBA del boton, toca Aprobar o Rechazar"}}, mirar_la_mac=False)
        print(json.dumps(salida) if salida else "sin respuesta en 5 min")
        return 0
    if "--resumir" in sys.argv:
        try:
            datos = json.load(sys.stdin)
            from telegram import enviar
            enviar(resumir(datos.get("pedido"), datos.get("respuesta")))
            _log("Stop enviado")
        except Exception as e:
            _log(f"error en el resumen: {type(e).__name__}: {e}")
        return 0
    try:
        d = json.load(sys.stdin)
        padres = _procesos_padre()
        if _es_sesion_del_bot(padres):
            return 0
        evento = d.get("hook_event_name")
        if evento == "PermissionRequest":
            sin_tocar = _mac_sin_tocar()
            if _es_sin_dialogo(padres, d) or sin_tocar is None or sin_tocar < AUSENTE_SEG:
                return 0
            salida = pedir_permiso(d)
            if salida:
                print(json.dumps(salida))
        elif evento == "Stop":
            fin = debe_avisar_fin(d, sin_tocar=_mac_sin_tocar())
            if fin:
                lanzar_resumen(*fin)
        elif evento == "Notification":
            aviso = texto_notificacion(d)
            if aviso:
                from telegram import enviar
                enviar(aviso)
                _log(f"Notification enviado ({d.get('session_id')})")
    except Exception as e:  # un hook nunca rompe la sesión
        _log(f"error: {type(e).__name__}: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
