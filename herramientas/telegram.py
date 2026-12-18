#!/usr/bin/env python3
"""telegram.py — le manda un mensaje (y archivos) al dueño por su bot de Telegram,
desde cualquier chat, hook o rutina.

    python3 telegram.py "texto"                          mensaje
    python3 telegram.py "mirá esto" --archivo a.png      texto + archivos (repetible)
    echo "texto largo" | python3 telegram.py -           lee el texto de stdin
    python3 telegram.py "..." --silencioso               llega sin sonido
    python3 telegram.py --estado                         ¿anda el bot? (no manda nada)

POR QUE EXISTE
  El bot (plugin oficial de Telegram de Claude Code, activado el 2026-10-18) solo
  le contesta al dueño desde la sesión que corre con --channels. Los demás chats
  (VS Code, otras terminales, hooks, el jardinero) no tenían cómo escribirle.
  Mandar con la API de bots no choca con esa sesión: ella LEE (getUpdates), esto
  solo ENVÍA.

DE DÓNDE SACA LOS DATOS
  Token: <SECRETO> o ~/.claude/channels/telegram/.env (lo escribe el paso
  de configuración; jamás se imprime). Destinatario: TELEGRAM_CHAT_ID o el primer
  usuario de allowFrom en access.json (en un chat privado, el id del chat es el
  del usuario).

LÍMITES (de Telegram)
  Texto: se parte en mensajes de hasta 4000 caracteres, cortando en saltos de
  línea. Archivos: hasta 50 MB. .jpg/.png/.webp de hasta 10 MB van como foto,
  .mp4/.mov como video, el resto como documento. Se validan todos los archivos
  ANTES de mandar nada, para no dejar un envío por la mitad.

COLA DIARIA (Franco, 2026-12-10, regla dura)
  Telegram es SOLO para lo importante. Por defecto NADA sale en el momento: el
  mensaje queda en logs/telegram-cola.jsonl y sale UNA vez por dia dentro del
  reporte de las 06:00 (telegram-escucha.py --reporte usa cola_resumen()).
  Sale al instante solo si es URGENTE de verdad: --urgente, enviar(urgente=True),
  variable TELEGRAM_URGENTE=1 o texto que empieza con "URGENTE".
  Urgente = plata en riesgo ya (cuenta de Meta o pasarela caida, cobros frenados,
  gasto descontrolado), algo que vence y solo Franco puede hacer, o el sistema
  entero caido. Problemas que Claude resuelve solo, avances y cambios = cola.
  --resumen manda la cola ahora en un solo mensaje y la vacia.

SECRETOS
  Si el texto trae algo con forma de token o clave (Telegram, Meta, sk-, GitHub,
  Shopify, Google, Slack, "password: ..."), se tapa antes de salir.
"""
import argparse
import json
import mimetypes
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
import uuid

DIR = os.environ.get("TELEGRAM_STATE_DIR") or os.path.join(
    os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude"),
    "channels", "telegram")
API = "https://api.telegram.org/bot{token}/{metodo}"
MAX_TEXTO = 4000
MAX_ARCHIVO = 50 * 1024 * 1024
MAX_FOTO = 10 * 1024 * 1024
FOTOS = {".jpg", ".jpeg", ".png", ".webp"}
VIDEOS = {".mp4", ".mov", ".m4v"}
ARRANCAR = ("cd ~/cerebro && caffeinate -i claude --channels "
            "plugin:telegram@claude-plugins-official")

SECRETOS = [
    re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{30,}\b"),            # bot de Telegram
    re.compile(r"\bEAA[A-Za-z0-9]{30,}\b"),                    # Meta
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),                  # APIMart, OpenAI, Anthropic
    re.compile(r"\b(?:ghp|gho|ghu|ghs|github_pat)_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"\bshp(?:at|ss|ca|pa)_[A-Fa-f0-9]{20,}\b"),    # Shopify
    re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b"),                 # Google
    re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b"),           # Slack
]
# "password: X", "token=X": solo si el valor parece clave (12+ caracteres con un
# número), para no tapar un "Punto clave: importante".
ETIQUETADO = re.compile(
    r"(?i)\b(api[_ -]?key|secret|password|contrase(?:n|ñ)a|token|clave)"
    r"(\s*[:=]\s*)((?=\S*\d)\S{12,})")


def tapar_secretos(texto):
    for patron in SECRETOS:
        texto = patron.sub("[TAPADO]", texto)
    return ETIQUETADO.sub(lambda m: m.group(1) + m.group(2) + "[TAPADO]", texto)


# Emojis (Franco 2026-12-18): uno al inicio de cada parrafo y de cada aviso, segun el contenido.
EMOJI_REGLAS = [
    (r"URGENTE|urgente|caid|frenad|bloque", "🚨"),                 # urgente
    (r"error|fall[oóa]|rechaz|Traceback|no pudo|no se pudo", "⚠️"),  # problema
    (r"cobro|pago|venta|factur|Stripe|Impul ?Pay|ganancia|ROAS|USD", "💰"),  # plata
    (r"Meta|campa[ñn]a|anuncio|pixel|CAPI|Biblioteca", "📣"),      # anuncios
    (r"oferta|landing|tienda|checkout|producto|libro|video", "🛍️"),  # ofertas
    (r"aplicad|listo|termin|aprob|VERDE|complet|lanzad|public|OK\b", "✅"),  # hecho
    (r"bot|escala|presupuesto|cola|automatic|tarea", "🤖"),        # automatico
    (r"reporte|resumen|avisos|pendiente|prueba", "📊"),            # reportes
]
EMOJI_DEFAULT = "📌"


def _emoji(linea):
    for patron, emo in EMOJI_REGLAS:
        if re.search(patron, linea):
            return emo
    return EMOJI_DEFAULT


def con_emojis(texto):
    """Pone un emoji al inicio de cada parrafo y de cada aviso ('- ...'), sin repetirlo."""
    out, inicio_parrafo = [], True
    for linea in (texto or "").split("\n"):
        s = linea.strip()
        if not s:
            out.append(linea)
            inicio_parrafo = True
            continue
        ya_tiene = ord(s[0]) >= 0x2190
        if s.startswith("- "):
            resto = s[2:]
            out.append(resto if ord(resto[0]) >= 0x2190 else _emoji(resto) + " " + resto)
        elif inicio_parrafo and not ya_tiene:
            out.append(_emoji(s) + " " + s)
        else:
            out.append(linea)
        inicio_parrafo = False
    return "\n".join(out)


def _token():
    t = os.environ.get("TELEGRAM_BOT_TOKEN")
    if t:
        return t.strip()
    try:
        with open(os.path.join(DIR, ".env"), encoding="utf-8") as f:
            for linea in f:
                if linea.startswith("TELEGRAM_BOT_TOKEN="):
                    return linea.split("=", 1)[1].strip().strip("\"'")
    except OSError:
        pass
    return None


def _acceso():
    try:
        with open(os.path.join(DIR, "access.json"), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _destinatario():
    if os.environ.get("TELEGRAM_CHAT_ID"):
        return os.environ["TELEGRAM_CHAT_ID"]
    # 2026-12-03: el chat de Franco vive en el .env (lo usan luca_bot y telegram-escucha); access.json esta vacio
    try:
        for l in open(os.path.expanduser("~/.claude/channels/telegram/.env"), encoding="utf-8"):
            if l.strip().startswith("TELEGRAM_CHAT_ID="):
                return l.split("=", 1)[1].strip().strip('"')
    except OSError:
        pass
    permitidos = _acceso().get("allowFrom") or []
    return str(permitidos[0]) if permitidos else None


def _llamar(token, metodo, campos, archivo=None, espera=15):
    url = API.format(token=token, metodo=metodo)
    if archivo:
        clave, ruta = archivo
        limite = uuid.uuid4().hex
        partes = [
            f'--{limite}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'
            .encode("utf-8") for k, v in campos.items()]
        tipo = mimetypes.guess_type(ruta)[0] or "application/octet-stream"
        with open(ruta, "rb") as f:
            datos = f.read()
        partes.append(
            (f'--{limite}\r\nContent-Disposition: form-data; name="{clave}"; '
             f'filename="{os.path.basename(ruta)}"\r\nContent-Type: {tipo}\r\n\r\n')
            .encode("utf-8") + datos + b"\r\n")
        partes.append(f"--{limite}--\r\n".encode("utf-8"))
        cuerpo = b"".join(partes)
        cabeceras = {"Content-Type": f"multipart/form-data; boundary={limite}"}
    else:
        cuerpo = json.dumps(campos).encode("utf-8")
        cabeceras = {"Content-Type": "application/json"}
    pedido = urllib.request.Request(url, data=cuerpo, headers=cabeceras)
    try:
        with urllib.request.urlopen(pedido, timeout=espera) as r:
            resp = json.load(r)
    except urllib.error.HTTPError as e:
        try:
            resp = json.load(e)
        except ValueError:
            resp = {"ok": False, "description": f"HTTP {e.code}"}
    except urllib.error.URLError as e:
        raise RuntimeError(f"sin conexión con Telegram ({e.reason})") from None
    if not resp.get("ok"):
        raise RuntimeError(resp.get("description") or "Telegram no aceptó el envío")
    return resp["result"]


def _partir(texto):
    partes, actual = [], ""
    for linea in texto.splitlines(keepends=True):
        while len(linea) > MAX_TEXTO:
            if actual:
                partes.append(actual)
                actual = ""
            partes.append(linea[:MAX_TEXTO])
            linea = linea[MAX_TEXTO:]
        if len(actual) + len(linea) > MAX_TEXTO:
            partes.append(actual)
            actual = ""
        actual += linea
    if actual.strip():
        partes.append(actual)
    return partes


def _como_mandar(ruta):
    ext = os.path.splitext(ruta)[1].lower()
    peso = os.path.getsize(ruta)
    if ext in FOTOS and peso <= MAX_FOTO:
        return "sendPhoto", "photo"
    if ext in VIDEOS:
        return "sendVideo", "video"
    return "sendDocument", "document"


COLA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs", "telegram-cola.jsonl")


def es_urgente(texto=None, urgente=False):
    return bool(urgente or os.environ.get("TELEGRAM_URGENTE") == "1"
                or (texto or "").lstrip().upper().startswith("URGENTE"))


def encolar(texto, archivos=()):
    """Guarda el aviso para el resumen diario (no manda nada)."""
    import time
    os.makedirs(os.path.dirname(COLA), exist_ok=True)
    with open(COLA, "a", encoding="utf-8") as f:
        f.write(json.dumps({"ts": time.strftime("%Y-%m-%d %H:%M"),
                            "texto": tapar_secretos(texto or ""),
                            "archivos": list(archivos)}, ensure_ascii=False) + "\n")


def cola_resumen(vaciar=True, tope=3300):
    """Texto con lo acumulado desde el ultimo resumen (sin repetidos); vacia la cola."""
    try:
        with open(COLA, encoding="utf-8") as f:
            items = [json.loads(l) for l in f if l.strip()]
    except (OSError, ValueError):
        items = []
    if not items:
        return ""
    vistos, lineas = {}, []
    for it in items:
        t = " ".join((it.get("texto") or "").split())
        if not t:
            continue
        clave = t[:120]
        if clave in vistos:
            vistos[clave] += 1
            continue
        vistos[clave] = 1
        lineas.append([clave, f"- {it.get('ts', '')[11:]} {t[:280]}"])
    out, largo, resto = [], 0, 0
    for clave, l in lineas:
        if vistos[clave] > 1:
            l += f" (x{vistos[clave]})"
        if largo + len(l) > tope:
            resto += 1
            continue
        out.append(l); largo += len(l)
    if resto:
        out.append(f"- y {resto} avisos mas (detalle en herramientas/logs/telegram-cola-*.jsonl)")
    if vaciar:
        import time
        os.replace(COLA, COLA.replace(".jsonl", "-" + time.strftime("%Y%m%d-%H%M") + ".jsonl"))
    # Linea en blanco entre avisos: asi se lee cada uno sin que se amontone (Franco 2026-12-18)
    return f"Lo que se hizo y paso desde el ultimo resumen ({len(items)} avisos):\n\n" + "\n\n".join(out)


def enviar(texto=None, archivos=(), silencioso=False, urgente=False):
    """Manda texto y/o archivos al dueño SOLO si es urgente; si no, a la cola diaria.
    Devuelve los message_id enviados ([] si quedo en cola)."""
    if not es_urgente(texto, urgente):
        encolar(texto, archivos)
        return []
    token, chat = _token(), _destinatario()
    if not token:
        raise RuntimeError(f"falta el token del bot en {DIR}/.env")
    if not chat:
        raise RuntimeError("no hay ningún usuario autorizado en access.json "
                           "(falta emparejar: /telegram:access pair CODIGO)")
    for ruta in archivos:
        if not os.path.isfile(ruta):
            raise RuntimeError(f"no existe el archivo: {ruta}")
        if os.path.getsize(ruta) > MAX_ARCHIVO:
            raise RuntimeError(f"pesa más de 50 MB, Telegram no lo acepta: {ruta}")
    ids = []
    for parte in _partir(tapar_secretos(con_emojis(texto or ""))):
        r = _llamar(token, "sendMessage", {
            "chat_id": chat, "text": parte, "disable_web_page_preview": True,
            "disable_notification": silencioso})
        ids.append(r["message_id"])
    for ruta in archivos:
        metodo, clave = _como_mandar(ruta)
        campos = {"chat_id": chat, "disable_notification": str(silencioso).lower()}
        if metodo == "sendVideo":
            campos["supports_streaming"] = "true"
        r = _llamar(token, metodo, campos, archivo=(clave, ruta), espera=180)
        ids.append(r["message_id"])
    return ids


def enviar_con_botones(texto, botones):
    """Manda un mensaje con botones abajo: botones = [(etiqueta, callback_data)].
    Devuelve (chat, message_id, texto tal como quedó en Telegram, teclado)."""
    token, chat = _token(), _destinatario()
    if not token or not chat:
        raise RuntimeError("falta el token del bot o el usuario autorizado")
    teclado = {"inline_keyboard": [[{"text": t, "callback_data": d} for t, d in botones]]}
    r = _llamar(token, "sendMessage", {
        "chat_id": chat, "text": tapar_secretos(texto)[:MAX_TEXTO],
        "disable_web_page_preview": True, "reply_markup": teclado})
    return chat, r["message_id"], r.get("text", ""), teclado


def llamar(metodo, campos):
    """Llamada suelta a la API del bot (editar, sondear). Lanza RuntimeError."""
    token = _token()
    if not token:
        raise RuntimeError(f"falta el token del bot en {DIR}/.env")
    return _llamar(token, metodo, campos)


def estado():
    lineas = []
    token = _token()
    if not token:
        lineas.append(f"token: FALTA ({DIR}/.env)")
    else:
        try:
            yo = _llamar(token, "getMe", {})
            lineas.append(f"bot: @{yo.get('username')} (token OK)")
        except RuntimeError as e:
            lineas.append(f"token: NO ANDA ({tapar_secretos(str(e))})")
    acceso = _acceso()
    lineas.append(f"usuarios autorizados: {len(acceso.get('allowFrom') or [])} | "
                  f"política: {acceso.get('dmPolicy', 'sin configurar')}")
    try:
        ps = subprocess.run(["ps", "-axo", "pid=,args="], capture_output=True,
                            text=True, timeout=5).stdout.splitlines()
    except (OSError, subprocess.SubprocessError):
        ps = []
    sesion = [l.split(None, 1)[0] for l in ps
              if "--channels" in l and "plugin:telegram" in l
              and l.split(None, 1)[-1].startswith("claude")]
    if sesion:
        lineas.append(f"sesión que contesta: corriendo (pid {', '.join(sesion)})")
    else:
        lineas.append("sesión que contesta: APAGADA. Pedile a cualquier chat \"prendé el bot "
                      "de Telegram\" (corre en segundo plano con screen; o, con ventana, "
                      f"en la Terminal: {ARRANCAR})")
    return "\n".join(lineas)


def main():
    ap = argparse.ArgumentParser(description="Manda un mensaje al dueño por Telegram")
    ap.add_argument("texto", nargs="?", help='texto del mensaje; "-" lo lee de stdin')
    ap.add_argument("--archivo", action="append", default=[],
                    help="archivo a mandar (se puede repetir)")
    ap.add_argument("--silencioso", action="store_true", help="llega sin sonido")
    ap.add_argument("--estado", action="store_true", help="revisa el bot, no manda nada")
    ap.add_argument("--urgente", action="store_true", help="sale ya (solo lo urgente de verdad)")
    ap.add_argument("--resumen", action="store_true", help="manda la cola acumulada ahora y la vacia")
    a = ap.parse_args()
    if a.estado:
        print(estado())
        return 0
    if a.resumen:
        r = cola_resumen()
        if r:
            enviar(r, urgente=True)
        print("resumen enviado" if r else "cola vacia")
        return 0
    texto = sys.stdin.read() if a.texto == "-" else a.texto
    if not texto and not a.archivo:
        ap.error('pasá un texto, "-" o --archivo')
    try:
        ids = enviar(texto, a.archivo, a.silencioso, a.urgente)
    except RuntimeError as e:
        print("telegram.py: " + tapar_secretos(str(e)), file=sys.stderr)
        return 1
    print(f"enviado ({len(ids)} mensaje(s))" if ids else "en cola para el resumen diario (no es urgente)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
