#!/usr/bin/env python3
"""telegram-escucha.py - Franco le escribe (texto o audio) al bot y Claude le contesta.

SOLO LECTURA (Franco, 2026-11-23): por Telegram se piden reportes y resumenes.
El trabajo (lanzar, apagar, escalar, editar) va por Remote Control.
- Solo obedece al chat de Franco (TELEGRAM_CHAT_ID). Cualquier otro se ignora.
- Audio: se pasa a texto en local (faster-whisper), sin mandar nada a la nube.
- Cada mensaje llama a `claude -p` con herramientas de lectura nada mas.
- Sesion propia (no pisa la de VS Code). "/nuevo" la reinicia.
- Gasta cuota solo cuando Franco escribe. No hay llamadas por reloj.

USO: py -3 telegram-escucha.py            (queda escuchando)
     py -3 telegram-escucha.py --probar "texto"   (corre una consulta sin Telegram)
El token vive en ~/.claude/channels/telegram/.env, nunca en markdown ni en el log.
"""
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
import uuid

HOME = os.path.expanduser("~")
ENV = os.path.join(HOME, ".claude", "channels", "telegram", ".env")
CEREBRO = r"~\cerebro"
LOGS = os.path.join(HOME, "herramientas", "logs")
OFFSET_F = os.path.join(LOGS, "telegram-escucha.offset")
SESION_F = os.path.join(LOGS, "telegram-escucha.sesion")
LOG_F = os.path.join(LOGS, "telegram-escucha.log")
PUERTO_CANDADO = 47653
MAX_MENSAJES_SESION = 25
TIMEOUT_CLAUDE = 420
MODELO_CLAUDE = "sonnet"
MODELO_VOZ = "medium"

PERMITIDAS = ",".join([
    "Read", "Grep", "Glob",
    "mcp__claude_ai_Facebook_Ads__ads_get_ad_accounts",
    "mcp__claude_ai_Facebook_Ads__ads_get_ad_entities",
    "mcp__claude_ai_Facebook_Ads__ads_get_field_context",
    "mcp__claude_ai_Facebook_Ads__ads_get_dataset_stats",
    "mcp__claude_ai_Impultienda__impultienda_listar_tiendas",
    "mcp__claude_ai_Impultienda__impultienda_resumen_cuenta",
    "mcp__claude_ai_Impultienda__impultienda_listar_ventas",
    "mcp__claude_ai_Impultienda__impultienda_estadisticas",
    "mcp__claude_ai_Impultienda__impultienda_campanas_utm",
])
PROHIBIDAS = "Bash,PowerShell,Write,Edit,NotebookEdit,Agent,WebFetch"

SISTEMA = (
    "Estas respondiendo a Franco por Telegram desde su celular. MODO SOLO LECTURA: "
    "reportes, resumenes y consultas. NO ejecutes cambios: nada de apagar, escalar, lanzar, "
    "crear, editar ni guardar. Si pide trabajo, decile en una frase que eso va por Remote Control. "
    "Cuentas de anuncios (Franco 2026-12-18): TESTEOS GLOBAL <ID>, ESCALA Winners <ID> y ESCALA GLOBAL S/O <ID> (CP CEREBRO y CP CEREBRO 2 deshabilitadas por Meta, solo historial). Su gasto te llega YA LEIDO por Graph API al final del pedido; nunca digas que no tenes el gasto ni el conector. La verdad de ventas es Impultienda. "
    "Responde en espanol simple, corto, directo, TEXTO PLANO sin markdown ni tablas, "
    "con numeros concretos. Si no sabes algo, decilo; no inventes. "
    "Si mide el dia en curso, aclara que es parcial. "
    "Estilo (Franco, 2026-12-14, manda): CERO RELLENO. Formato 'Oferta: lo que paso' en UNA linea corta "
    "por cosa, sin explicaciones ni porques. Del Bot Luca solo lo que HIZO (apago, escalo, clavo, BIDCAP, "
    "replico): 'Italia Higado Sano: escalo x2'. NUNCA lo que esta en prueba, esperando, sin cambios "
    "o 'sigue igual'. Nada de frases de introduccion ni cierre. Secciones con emoji, muy cortas. "
    "Lo pendiente solo si Franco tiene que hacer algo.NUNCA le avises de pagar facturas ni cargos de "
    "Shopify ni de nada de Shopify, salvo contracargos o algo puntual muy importante."
)

_modelo_voz = None


def log(msg):
    os.makedirs(LOGS, exist_ok=True)
    with open(LOG_F, "a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + msg + "\n")


def cargar_env():
    e = {}
    for linea in open(ENV, encoding="utf-8"):
        if "=" in linea:
            k, v = linea.strip().split("=", 1)
            e[k] = v
    return e


E = None


def api(metodo, datos=None, timeout=70):
    url = f"https://api.telegram.org/bot{E['TELEGRAM_BOT_TOKEN']}/{metodo}"
    cuerpo = urllib.parse.urlencode(datos or {}).encode()
    with urllib.request.urlopen(urllib.request.Request(url, data=cuerpo), timeout=timeout) as r:
        return json.load(r)


PEND_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "telegram-pendientes.json")


def enviar(texto):
    # 2026-12-03: antes 1 solo intento; un corte de red perdia la respuesta o el reporte de las 06:00.
    # Ahora 5 intentos (5,15,30,60 s) y, si igual falla, queda en telegram-pendientes.json y la
    # escucha lo reenvia apenas vuelve internet. Nunca se pierde un mensaje.
    texto = texto.strip() or "(sin respuesta)"
    partes = [texto[i:i + 3800] for i in range(0, len(texto), 3800)]
    for n, parte in enumerate(partes):
        for espera in (5, 15, 30, 60, None):
            try:
                api("sendMessage", {"chat_id": E["TELEGRAM_CHAT_ID"], "text": parte}, timeout=30)
                break
            except Exception as ex:
                if espera is None:
                    guardar_pendiente(partes[n:])
                    log(f"envio fallido, queda pendiente: {type(ex).__name__}")
                    return False
                time.sleep(espera)
    return True


def guardar_pendiente(partes):
    try:
        viejas = json.load(open(PEND_F, encoding="utf-8"))
    except Exception:
        viejas = []
    json.dump(viejas + partes, open(PEND_F, "w", encoding="utf-8"))


def reenviar_pendientes():
    if not os.path.exists(PEND_F):
        return
    try:
        partes = json.load(open(PEND_F, encoding="utf-8"))
    except Exception:
        partes = []
    os.remove(PEND_F)
    if partes and enviar((chr(10) * 2).join(partes)):
        log(f"reenviados {len(partes)} mensajes pendientes")


def escribiendo():
    try:
        api("sendChatAction", {"chat_id": E["TELEGRAM_CHAT_ID"], "action": "typing"}, timeout=10)
    except Exception:
        pass


def decodificar(ruta):
    """ogg/oga -> float32 mono 16 kHz con av directo. No usa faster_whisper.decode_audio:
    pasa metadata_errors a av.open y las versiones nuevas de av lo rechazan (2026-11-23)."""
    import av
    import numpy as np
    rs = av.audio.resampler.AudioResampler(format="s16", layout="mono", rate=16000)
    trozos = []
    with av.open(ruta, mode="r") as cont:
        for fr in cont.decode(audio=0):
            for f in rs.resample(fr):
                trozos.append(f.to_ndarray().reshape(-1))
        for f in rs.resample(None):
            trozos.append(f.to_ndarray().reshape(-1))
    if not trozos:
        return np.zeros(0, dtype=np.float32)
    return np.concatenate(trozos).astype(np.float32) / 32768.0


def transcribir(ruta):
    global _modelo_voz
    from faster_whisper import WhisperModel
    if _modelo_voz is None:
        _modelo_voz = WhisperModel(MODELO_VOZ, device="cpu", compute_type="int8")
    segs, _ = _modelo_voz.transcribe(
        decodificar(ruta), language="es", vad_filter=True,
        initial_prompt="Fijate como vienen las campañas de Meta, el ROAS, las ventas y las ofertas.")
    return " ".join(s.text.strip() for s in segs).strip()


def bajar_audio(file_id):
    info = api("getFile", {"file_id": file_id})["result"]
    url = f"https://api.telegram.org/file/bot{E['TELEGRAM_BOT_TOKEN']}/{info['file_path']}"
    ruta = os.path.join(tempfile.gettempdir(), "tg-" + uuid.uuid4().hex + ".oga")
    with urllib.request.urlopen(url, timeout=60) as r, open(ruta, "wb") as f:
        shutil.copyfileobj(r, f)
    return ruta


def leer_sesion():
    try:
        d = json.load(open(SESION_F, encoding="utf-8"))
        return d["id"], d["n"]
    except Exception:
        return None, 0


def guardar_sesion(sid, n):
    json.dump({"id": sid, "n": n}, open(SESION_F, "w", encoding="utf-8"))


PROMPT_REPORTE = (
    "Arma el REPORTE DIARIO de AYER (dia calendario anterior, hora Argentina; usa date_preset yesterday "
    "en Meta y periodo ayer en Impultienda) para Franco. Cubre TODO el negocio, no solo Meta. "
    "Secciones con emoji congruente: "
    "💰 PLATA (3-4 lineas: gasto Meta, ventas Impultienda, ganancia = venta x0,948 menos gasto, ROAS), "
    "📈 CAMPAÑAS (solo las que vendieron: 'Oferta Pais: X ventas, ROAS Y'), "
    "🤖 BOT LUCA (solo acciones hechas, 'Oferta: apago / escalo x2 / +20% / clavo 10 USD / BIDCAP / replico'; "
    "si no hizo nada, 'sin cambios'; PROHIBIDO listar lo que esta en prueba o esperando), ✅ QUE SE HIZO AYER (lee 01-diario/ y "
    "_staging/resumen-diario/ del dia: ofertas lanzadas, clones, cambios), 🛡️ CONTRACARGOS, "
    "📊 AOV (lee _staging/aov-diario/ del dia: AOV global 7d y por tienda; si hay linea HITO, va primera "
    "y textual: pasamos de X a Y USD por cliente), "
    "📧 MAILS (lee _staging/atencion-diaria/ de ayer y de hoy y el final de herramientas/logs/atencion-diaria.log: "
    "cuantos mails de clientes se respondieron y en que cuenta; si la tarea no corrio, fallo o no hay reporte, "
    "decir 'la atencion de mails NO corrio' y NUNCA 'no hubo mensajes'), "
    "PROHIBIDO mencionar fallos, reintentos, reparaciones o 'arreglado solo' de tareas automaticas: si Claude lo arregla solo, no se dice (Franco 2026-12-18). "
    "⏳ PENDIENTE (lo que le toca a Franco; sin facturas ni cargos de Shopify; PROHIBIDO pedirle el celular "
    "o telefono para Impultienda: el cartel 'Agrega tu celular' se cierra y lo resuelve Claude, Franco 2026-12-03). "
    "Cada seccion maximo 1 linea por cosa, formato 'Nombre: que paso', sin explicaciones. "
    "Seccion sin nada importante = se omite. Sin inventar: si un dato no lo pudiste ver, decilo en 1 linea."
)


# Franco 2026-12-18: CP CEREBRO y CP CEREBRO 2 deshabilitadas por Meta. Las 3 cuentas nuevas se leen por Graph API.
CUENTAS_META = {"TESTEOS GLOBAL": "act_<CUENTA_META>", "ESCALA Winners": "act_<CUENTA_META>", "ESCALA GLOBAL S/O": "act_<CUENTA_META>"}


def meta_por_graph(presets=("yesterday", "today")):
    """2026-12-12 (Franco): el conector MCP de Meta responde 'This ad account is not enabled for
    the Ads MCP' en CP CEREBRO, asi que el gasto se lee aca por Graph API (META_TOKEN del Llavero,
    misma via que luca_bot.py) y se le pasa a Claude como dato ya leido."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import meta_ads as m
    except Exception as ex:
        return f"[Meta por Graph API: no cargo meta_ads.py ({type(ex).__name__})]"
    out = ["DATOS DE META YA LEIDOS POR GRAPH API (fuente: Graph API, META_TOKEN) de las 3 cuentas nuevas (TESTEOS GLOBAL, ESCALA Winners, ESCALA GLOBAL S/O); CP CEREBRO y CP CEREBRO 2 estan deshabilitadas desde 2026-12-18:"]
    for nombre, cid in CUENTAS_META.items():
        for pr in presets:
            try:
                filas = m._pedir("GET", f"{cid}/insights", {
                    "level": "campaign", "date_preset": pr, "limit": 500,
                    "fields": "campaign_name,spend,actions,action_values",
                    "action_attribution_windows": '["7d_click"]'}).get("data", [])
            except Exception as ex:
                out.append(f"- {nombre} {pr}: error {type(ex).__name__}: {str(ex)[:150]}")
                continue
            tot = sum(float(f.get("spend", 0)) for f in filas)
            out.append(f"- {nombre} ({cid[4:]}) {pr}{' (PARCIAL, dia en curso)' if pr == 'today' else ''}: gasto total {tot:.2f} USD en {len(filas)} campanas")
            for f in sorted(filas, key=lambda x: -float(x.get("spend", 0))):
                if float(f.get("spend", 0)) < 0.01:
                    continue
                comp = sum(float(a.get("value", 0)) for a in f.get("actions", []) if a.get("action_type") == "purchase")
                out.append(f"    {f.get('campaign_name')}: {float(f['spend']):.2f} USD, compras Meta {comp:.0f}")
    return chr(10).join(out)


def impul_ayer_archivo():
    """2026-12-12: ventas de ayer por tienda desde logs/impul-ventas.json (lo arma el bot 01:12),
    para no leer 95 tiendas por el conector y chocar con el limite."""
    try:
        d = json.load(open(os.path.join(LOGS, "impul-ventas.json"), encoding="utf-8"))
        ayer = time.strftime("%Y-%m-%d", time.localtime(time.time() - 86400))
        dia = d.get("dias", {}).get(ayer)
        if dia is None:
            return f"[impul-ventas.json no tiene {ayer}: leer Impultienda por el conector]"
        n = sum(v[0] for v in dia.values()); usd = sum(v[1] for v in dia.values())
        out = [f"VENTAS IMPULTIENDA DE AYER {ayer} YA LEIDAS (fuente: logs/impul-ventas.json, generado {d.get('generado')}): {n} ventas, {usd:.2f} USD"]
        out += [f"    {k}: {v[0]} ventas, {v[1]:.2f} USD" for k, v in sorted(dia.items(), key=lambda x: -x[1][1]) if v[0]]
        if d.get("fallas"):
            out.append("Tiendas que el archivo NO pudo leer (completar solo esas con impultienda_listar_ventas o impultienda_estadisticas): " + "; ".join(map(str, d["fallas"]))[:1500])
        return chr(10).join(out)
    except Exception as ex:
        return f"[impul-ventas.json no se pudo leer ({type(ex).__name__})]"


def preguntar_claude(pregunta, nueva=False):
    exe = shutil.which("claude") or os.path.join(HOME, ".local", "bin", "claude.exe")
    sid, n = leer_sesion()
    if nueva or not sid or n >= MAX_MENSAJES_SESION:
        sid, n = str(uuid.uuid4()), 0
        modo = ["--session-id", sid]
    else:
        modo = ["--resume", sid]
    cmd = [exe, "-p", pregunta, *modo, "--model", MODELO_CLAUDE,
           "--allowedTools", PERMITIDAS, "--disallowedTools", PROHIBIDAS,
           "--permission-mode", "default", "--append-system-prompt", SISTEMA]
    r = subprocess.run(cmd, cwd=CEREBRO, capture_output=True, text=True,
                       encoding="utf-8", timeout=TIMEOUT_CLAUDE)
    if r.returncode != 0 and modo[0] == "--resume":
        # sesion perdida: arranca una nueva una sola vez
        sid, n = str(uuid.uuid4()), 0
        cmd[cmd.index("--resume")] = "--session-id"
        cmd[cmd.index("--session-id") + 1] = sid
        r = subprocess.run(cmd, cwd=CEREBRO, capture_output=True, text=True,
                           encoding="utf-8", timeout=TIMEOUT_CLAUDE)
    if r.returncode != 0:
        log(f"claude fallo rc={r.returncode} err={r.stderr[-300:]}")
        return "No pude responder ahora (error interno). Probá de nuevo en un minuto."
    if not nueva:
        guardar_sesion(sid, n + 1)
    return r.stdout.strip()


def manejar(msg):
    if str(msg["chat"]["id"]) != str(E["TELEGRAM_CHAT_ID"]):
        log("ignorado: chat no autorizado")
        return
    texto = msg.get("text")
    if not texto and (msg.get("voice") or msg.get("audio")):
        escribiendo()
        fid = (msg.get("voice") or msg.get("audio"))["file_id"]
        ruta = bajar_audio(fid)
        try:
            texto = transcribir(ruta)
        finally:
            try:
                os.remove(ruta)
            except OSError:
                pass
        if not texto:
            enviar("No te entendi el audio. Probá de nuevo o escribime.")
            return
        enviar("Te entendi: " + texto)
    if not texto:
        enviar("Solo leo texto y audios.")
        return
    if texto.strip().lower() in ("/nuevo", "/reset"):
        guardar_sesion(None, 0)
        enviar("Listo, empezamos una conversacion nueva.")
        return
    if texto.strip().lower() in ("/start", "/ayuda"):
        enviar("Estoy. Pedime reportes y resumenes por texto o audio. Para trabajo (lanzar, apagar, escalar) usa Remote Control. /nuevo reinicia la charla.")
        return
    escribiendo()
    enviar(preguntar_claude(texto + chr(10) * 2 + meta_por_graph()))


def autotest_voz():
    """Genera un ogg opus de 1 s y lo pasa por decodificar(). Falla fuerte si la cadena de audio se rompe."""
    import av
    import numpy as np
    ruta = os.path.join(tempfile.gettempdir(), "tg-autotest.ogg")
    c = av.open(ruta, "w")
    st = c.add_stream("libopus", rate=48000)
    st.layout = "mono"
    x = (np.sin(np.arange(48000) * 0.05) * 8000).astype(np.int16).reshape(1, -1)
    fr = av.AudioFrame.from_ndarray(x, format="s16", layout="mono")
    fr.sample_rate = 48000
    for p in st.encode(fr):
        c.mux(p)
    for p in st.encode(None):
        c.mux(p)
    c.close()
    n = len(decodificar(ruta))
    os.remove(ruta)
    if n < 8000:
        raise RuntimeError(f"autotest voz: solo {n} muestras")
    return n


def main():
    global E
    E = cargar_env()
    if "--probar-voz" in sys.argv:
        print("voz OK, muestras:", autotest_voz())
        return
    if "--probar" in sys.argv:
        print(preguntar_claude(sys.argv[sys.argv.index("--probar") + 1]))
        return
    if "--reporte" in sys.argv:  # reporte diario, una sola llamada, sesion aparte
        # Franco 2026-12-18: lo que Claude arregla solo NO va a Telegram (ni fallos de tareas ni "arreglado esta noche").
        # salud-tareas.py y reparador-ultimo.md siguen corriendo y se ven en la torre; lo urgente sale por --urgente.
        salud = ""
        texto = preguntar_claude(PROMPT_REPORTE + chr(10) * 2 + meta_por_graph() + chr(10) * 2 + impul_ayer_archivo(), nueva=True)
        try:  # 2026-12-10 (Franco): los avisos del dia van juntos aca, no sueltos
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
            import telegram as _tg
            cola = _tg.cola_resumen()
            if cola:
                texto = texto + chr(10) * 2 + cola
        except Exception as ex:
            log(f"cola telegram fallo: {type(ex).__name__}")
        enviar(salud + texto)
        log("reporte diario enviado")
        return
    candado = socket.socket()
    try:
        candado.bind(("127.0.0.1", PUERTO_CANDADO))
    except OSError:
        sys.exit("Ya hay otro telegram-escucha corriendo.")
    os.makedirs(LOGS, exist_ok=True)
    if os.path.exists(OFFSET_F):
        offset = int(open(OFFSET_F).read() or 0)
    else:  # primera vez: ignora lo viejo
        pend = api("getUpdates", {"timeout": 0})["result"]
        offset = pend[-1]["update_id"] + 1 if pend else 0
        open(OFFSET_F, "w").write(str(offset))
    try:
        log(f"autotest voz OK ({autotest_voz()} muestras)")
    except Exception as ex:
        log(f"AUTOTEST VOZ FALLO: {type(ex).__name__}: {str(ex)[:200]}")
        try:
            enviar(f"Aviso: el audio no anda ({type(ex).__name__}). El texto si. Claude lo arregla por Remote Control.")
        except Exception:
            pass
    log("escuchando")
    caido = 0
    while True:
        try:
            res = api("getUpdates", {"offset": offset, "timeout": 50, "allowed_updates": '["message"]'}, timeout=70)
            for u in res.get("result", []):
                offset = u["update_id"] + 1
                open(OFFSET_F, "w").write(str(offset))
                if "message" in u:
                    try:
                        manejar(u["message"])
                    except Exception as ex:  # un mensaje malo no tumba al programa
                        log(f"error manejando: {type(ex).__name__}: {str(ex)[:200]}")
                        try:
                            enviar(f"Algo fallo con ese mensaje ({type(ex).__name__}). Ya quedo anotado; avisale a Claude por Remote Control.")
                        except Exception:
                            pass
            if caido:  # volvio internet: avisar una vez y mandar lo que quedo pendiente
                log(f"red OK de nuevo tras {int(time.time() - caido)} s")
                caido = 0
            reenviar_pendientes()
        except Exception as ex:
            if not caido:  # una sola linea por corte (antes: 1 linea cada 10 s, tapaba los errores reales)
                caido = time.time()
                log(f"error de red: {type(ex).__name__}: {str(ex)[:150]}")
            time.sleep(10)


if __name__ == "__main__":
    main()
