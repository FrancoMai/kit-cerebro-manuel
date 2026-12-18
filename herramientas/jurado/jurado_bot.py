#!/usr/bin/env python3
"""jurado_bot.py — JURADO DE CLIENTES IDEALES sobre los anuncios de testeo (skill `jurado` del kit LBDP).

POR QUE EXISTE
  Dueno 12/11 (reel de Juampi "el que vende se gradua"): "quiero aplicar el jurado de los anuncios nuevos, que sea un
  bot que los testeos los mire... apliquemosle el skill de jurado". Camino de cada anuncio nuevo: entra -> EL JURADO
  VOTA antes de gastar -> a los 3 dias se compara con lo que paso -> el jurado aprende.

QUE HACE
  --cancha     Lee por Graph API (token de LECTURA, regla 30) los anuncios vivos de las campanas de TESTEO de todas las
               cuentas con familia, los agrupa por PIEZA (image_hash / video_id: las copias son la misma pieza) y juzga
               A CIEGAS las que todavia no tienen veredicto: lo mas nuevo primero, con tope por mercado y por vuelta.
               10 clientes ideales por familia + mercado (jurado/avatares/), cada uno vota en primera persona; el
               jurado llena la planilla y pronostica GANADOR / VENDE / NO VENDE. Un `claude -p` por mercado, solo con
               Read (mira las imagenes), nunca mas de MAX_CLAUDE por vuelta (regla 35).
  --revision   A los 3 dias de juzgada, cruza cada pieza con su gasto y sus compras. HOY las compras salen de Meta y
               el informe va marcado "segun Meta, provisorio": la skill pide ventas COBRADAS por anuncio (utm_id) y
               todavia no hay lector de la tienda por anuncio. Sin eso NO se cierra ningun veredicto final.
  --marcador   Reescribe jurado/MARCADOR.md con el acierto por mercado.

ES CONSEJO, NO COMPUERTA (principio de la skill + regla 45: "nunca sabemos cual puede ser winner")
  No prende, no apaga ni edita nada en Meta: este archivo no tiene ninguna escritura a Meta. Su opinion no frena nada
  hasta acertar >= 70 % "vende / no vende" sobre >= 20 piezas cerradas en ese mercado, y aun asi decide el dueno.

LIMITES DE LA v1 (12/11), a la vista para que nadie los descubra tarde
  - Juzga IMAGENES. Los videos quedan contados como "video sin juzgar": falta bajar el mp4, los cuadros y la locucion.
  - Los 10 clientes salen del conocimiento del modelo sobre el pais, sin investigacion de voz de cliente.
  - La revision usa compras de Meta (provisorio) hasta tener las cobradas por anuncio.

USO
  python3 jurado_bot.py --cancha [--mercado PL] [--familia MiOferta] [--tope 8] [--seco]
  python3 jurado_bot.py --revision
  python3 jurado_bot.py --marcador
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import reporte_meta  # noqa: E402
import reporte_profit  # noqa: E402

GRAPH = "https://graph.facebook.com/v26.0"
DIR = os.path.join(AQUI, "jurado")
LOG = os.path.join(AQUI, "logs", "jurado.log")
CONFIG = os.path.join(AQUI, "escala-config.json")
ART = timezone(timedelta(hours=-3))
MODELO = "claude-sonnet-5-5"
MAX_CLAUDE = 6      # regla 35: nunca mas de 10 `claude -p` por tarea; aca 6 por vuelta, avatares incluidos
TOPE_MERCADO = 8    # piezas por mercado por vuelta
DIAS_REVISION = 3

TEST = re.compile(r"\b(TEST|TESTEO|TESTEOS)\b", re.I)
NO_TEST = re.compile(r"DESCORCHE|TRAFICO", re.I)
MERCADO = re.compile(r"\|\s*([A-Z]{2}(?:\+[A-Z]{2})?)\s*\|")
MERCADO_V2 = re.compile(r"^\s*(?:FAMILIA1|FAMILIA2|FAMILIA3)\s+([A-Z]{2})\b", re.I)
CASOS = re.compile(r"Case Files|Akt[aá]k|Akta\b|Dosare|spisy|CASOS", re.I)
REMEDIOS = re.compile(r"Libro|Ancestral|Sposoby|Megold|Remed|Sagesse", re.I)
PAIS = {"EN": "paises de habla inglesa (Estados Unidos, Reino Unido, Canada, Australia)", "GB": "Reino Unido",
        "FR": "Francia", "PL": "Polonia", "ES": "Espana y Latinoamerica", "HU": "Hungria", "TR": "Turquia", "IN": "India",
        "CZ": "Chequia", "IT": "Italia", "RO": "Rumania", "PT": "Portugal", "SE": "Suecia", "DK": "Dinamarca",
        "NL": "Paises Bajos y Belgica", "GR": "Grecia", "RS": "Serbia", "FI": "Finlandia", "NO": "Noruega",
        "SK": "Eslovaquia", "SI": "Eslovenia", "BG": "Bulgaria", "DE": "Alemania y Austria", "IL": "Israel",
        "JP": "Japon", "SA": "Arabia Saudita"}
PRODUCTO = {
    "MiOferta": "un juego de cartas DIGITAL para parejas, picante: retos y preguntas para jugar de a dos en casa. Se compra "
              "online, se paga una vez y llega al instante (PDF y app). Low ticket.",
    "Casos": "un juego DIGITAL de casos criminales para resolver en casa (expedientes para jugar en pareja, en familia o "
             "con amigos). Se compra online y llega al instante en PDF. Low ticket.",
    "Remedios": "un libro DIGITAL de remedios naturales ancestrales. Se compra online y llega al instante en PDF. Low ticket.",
}

PROMPT_AVATARES = """Arma el JURADO DE CLIENTES IDEALES de un producto en un mercado. Sin herramientas: responde con lo que sabes del pais.
Producto: {producto}
Mercado: {pais}. Se vende con anuncios de Facebook e Instagram, a publico frio que va scrolleando en el celular.

Crea 10 personas distintas y creibles de ese mercado que PODRIAN comprarlo, con contexto real del pais (ciudades, trabajos,
plata, como compran online, que medios de pago usan, que les da verguenza o desconfianza). Tienen que cubrir estos 10 perfiles,
uno cada uno, adaptados al producto: (1) compra seguido estas cosas por internet; (2) cuida el peso, paga en cuotas o con el
medio local; (3) duda de si le va a llegar o de si es una estafa; (4) mira el celular sin sonido, en el transporte; (5) casi
nunca compra online; (6) mira todo antes de decidir; (7) compara precios y busca alternativas gratis; (8) compra de noche, por
impulso; (9) no compra sin resenas o prueba social; (10) desconfia de todo.
peso: 1.0 si es el comprador tipico del producto, 0.7 si es intermedio, 0.4 si es de borde.

Responde SOLO un JSON:
{{"mercado":"{mercado}","familia":"{familia}","contexto":"<5 lineas: como compra online ese pais, medios de pago, pudor o tabu frente al producto, que desconfianza es tipica>",
 "avatares":[{{"id":1,"nombre":"<nombre local>","edad":0,"ciudad":"","familia":"","trabajo":"","nivel_economico":"","redes":"",
   "preocupacion":"","que_lo_frena":"","que_lo_hace_parar":"","que_lo_hace_comprar":"","como_habla":"","escepticismo":5,"peso":1.0,"aprendido":[]}}]}}"""

PROMPT_JUICIO = """Sos el JURADO DE CLIENTES IDEALES de un negocio de productos digitales. Juzgas A CIEGAS {n} anuncios de IMAGEN que recien
salen: todavia no gastaron ni tienen resultados. No ves nombres, cuentas ni numeros, y no los pidas.

Producto: {producto}
Mercado: {pais}. El anuncio aparece en Facebook e Instagram, a publico frio, en el celular.
Contexto del mercado: {contexto}

LO QUE YA SABEMOS (para que no opines como una moneda): en testeo la gran mayoria de las piezas NO vende y muy pocas ganan
(un colega con miles de piezas medidas: ~1 a 5 % gana). Un jurado que dice "vende" a casi todo no sirve. Se exigente.
{libreta}
PIEZAS. Abri cada imagen con Read antes de opinar (estan en esta carpeta):
{piezas}

LOS 10 CLIENTES (cada uno vota como esa persona, en primera persona, con su plata, su pudor y su desconfianza):
{avatares}

POR CADA PIEZA:
1. Cada uno de los 10 vota: para_scroll (true/false), compra (true/false), prob_compra (0-100), por_que (<= 18 palabras, en
   espanol), notas del 1 al 10 (gancho, impacto, creatividad) y lo_que_mas_me_pego (<= 8 palabras).
2. El jurado llena la planilla, nota 1-10 y un porque corto de cada una: gancho (frena el scroll en el primer vistazo),
   impacto, creatividad, producto (se entiende que se vende), confianza, mercado (suena y se ve nativo: idioma del copy, gente,
   lugares). Voz, locucion y ritmo no aplican a una imagen.
3. pronostico: GANADOR, VENDE o NO VENDE. nota 1-10. por_que_funcionaria, riesgo, mejora (una, concreta) y angulo_corto
   (<= 8 palabras).
4. riesgo_meta: bajo, medio o alto de que Meta la rechace por contenido para adultos (piel, lenceria, poses, texto sexual
   explicito), con el motivo en <= 12 palabras. Es un dato aparte: no cambia el voto de los clientes.
Al final, el ranking de la tanda, de la que mas va a vender a la que menos.

Responde SOLO un JSON, sin texto antes ni despues:
{{"piezas":[{{"p":"p01","votos":[{{"id":1,"para_scroll":true,"compra":false,"prob_compra":0,"por_que":"","notas":{{"gancho":0,"impacto":0,"creatividad":0}},"lo_que_mas_me_pego":""}}],
  "planilla":{{"gancho":[0,""],"impacto":[0,""],"creatividad":[0,""],"producto":[0,""],"confianza":[0,""],"mercado":[0,""]}},
  "pronostico":"NO VENDE","nota":0,"por_que_funcionaria":"","riesgo":"","mejora":"","angulo_corto":"","riesgo_meta":"bajo: "}}],
 "ranking":["p01"]}}"""


def log(texto):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now(ART):%Y-%m-%d %H:%M} jurado {texto}\n")


def graph(ruta, token, **p):
    p["access_token"] = token
    url, out = f"{GRAPH}/{ruta}?{urllib.parse.urlencode(p)}", []
    while url:
        with urllib.request.urlopen(url, timeout=90) as r:
            d = json.loads(r.read())
        if "data" not in d:
            return d
        out += d["data"]
        url = d.get("paging", {}).get("next")
    return out


def cargar(ruta, defecto):
    try:
        with open(ruta, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return defecto


def guardar(ruta, datos):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta + ".tmp", "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    os.replace(ruta + ".tmp", ruta)


def claude(prompt, cwd, herramientas=()):
    """Un `claude -p` sin Meta y sin poder escribirle a nadie (regla 53). Devuelve el objeto JSON de la respuesta."""
    import contingencia_lecturas as contingencia
    if contingencia.vigente():
        from jurado_codex_temporal import ejecutar
        return ejecutar(prompt, cwd, herramientas)
    entorno = dict(os.environ)
    entorno["PATH"] = os.pathsep.join([os.path.expanduser("~/.local/bin"), "/opt/homebrew/bin", "/usr/local/bin",
                                       entorno.get("PATH", "/usr/bin:/bin")])
    entorno["TELEGRAM_AVISO_MINUTOS"] = "100000"
    for k in [k for k in entorno if k.startswith(("CLAUDE_CODE_", "CLAUDECODE"))]:
        del entorno[k]
    os.makedirs(cwd, exist_ok=True)
    comando = ["claude", "-p", prompt, "--model", MODELO, "--output-format", "json", "--permission-mode", "dontAsk",
               "--setting-sources", "local", "--max-turns", "40", "--disallowedTools", *reporte_meta.SIN_HERRAMIENTAS]
    if herramientas:
        comando += ["--allowedTools", *herramientas]
    r = subprocess.run(comando, env=entorno, capture_output=True, text=True, timeout=30 * 60,
                       stdin=subprocess.DEVNULL, cwd=cwd)
    datos = json.loads(r.stdout)
    uso = datos.get("usage") or {}
    log(f"claude -p: {uso.get('input_tokens', 0) + uso.get('cache_read_input_tokens', 0) + uso.get('cache_creation_input_tokens', 0)} "
        f"tokens de entrada, {uso.get('output_tokens', 0)} de salida, {datos.get('total_cost_usd', 0):.2f} USD")
    return reporte_meta.json_robusto(datos.get("result") or "", False)


def familia_de(nombre, familia_cuenta):
    if CASOS.search(nombre or ""):
        return "Casos"
    if REMEDIOS.search(nombre or ""):
        return "Remedios"
    return familia_cuenta or "MiOferta"


def mercado_de(nombre):
    m = MERCADO_V2.search(nombre or "") or MERCADO.search(nombre or "")
    return m.group(1).upper().split("+")[0] if m else None


def leer_cancha(token):
    """pieza -> datos, de todos los anuncios vivos de campanas de testeo. La clave es la pieza real, nunca el nombre."""
    cfg = cargar(CONFIG, {})
    piezas, videos, errores = {}, 0, []
    for nombre, c in cfg.get("cuentas", {}).items():
        if not c.get("familia") or not c.get("act") or c.get("deshabilitada"):
            continue
        try:
            ads = graph(f"act_{c['act']}/ads", token, limit=200,
                        effective_status='["ACTIVE","PENDING_REVIEW","WITH_ISSUES","DISAPPROVED"]',
                        fields="name,created_time,effective_status,campaign{name,effective_status},"
                               "creative{image_hash,image_url,thumbnail_url,video_id,body,title}")
        except (urllib.error.URLError, OSError, ValueError) as e:
            errores.append(f"{nombre}: {str(e)[:80]}")
            continue
        for a in ads if isinstance(ads, list) else []:
            camp = (a.get("campaign") or {}).get("name") or ""
            if not TEST.search(camp) or NO_TEST.search(camp) or (a.get("campaign") or {}).get("effective_status") != "ACTIVE":
                continue
            cr = a.get("creative") or {}
            mercado = mercado_de(camp)
            if not mercado:
                continue
            if cr.get("video_id"):
                videos += 1
                continue
            if not cr.get("image_hash") or not cr.get("image_url"):
                continue
            fam = familia_de(camp, c["familia"])
            clave = cr["image_hash"]
            p = piezas.setdefault(clave, {"clave": clave, "tipo": "imagen", "familia": fam, "mercado": mercado, "ads": [],
                                          "creado": a.get("created_time", ""), "imagen": cr["image_url"],
                                          "copy": " / ".join(x for x in (cr.get("title"), cr.get("body")) if x)})
            p["ads"].append({"id": a["id"], "cuenta": nombre, "act": c["act"], "nombre": a.get("name"),
                             "campana": camp, "estado": a.get("effective_status"), "creado": a.get("created_time")})
            p["creado"] = min(p["creado"], a.get("created_time", "")) or p["creado"]
    return piezas, videos, errores


def ruta_veredicto(p):
    return os.path.join(DIR, "veredictos", f"{p['familia']}-{p['mercado']}", f"{p['clave']}.json")


def avatares_de(familia, mercado, seco=False):
    ruta = os.path.join(DIR, "avatares", f"{familia}-{mercado}.json")
    av = cargar(ruta, None)
    if av or seco:
        return av, False
    av = claude(PROMPT_AVATARES.format(producto=PRODUCTO.get(familia, PRODUCTO["MiOferta"]), pais=PAIS.get(mercado, mercado),
                                       mercado=mercado, familia=familia), DIR)
    if not av or len(av.get("avatares") or []) != 10:
        raise RuntimeError(f"avatares {familia}-{mercado}: no vinieron 10")
    av["creado"] = datetime.now(ART).strftime("%Y-%m-%d %H:%M")
    av["origen"] = "v1: conocimiento del modelo, sin investigacion de voz de cliente"
    guardar(ruta, av)
    return av, True


def juzgar(familia, mercado, lote, av):
    sello = datetime.now(ART).strftime("%Y%m%d-%H%M")
    carpeta = os.path.join(DIR, "lotes", f"{sello}-{familia}-{mercado}")
    os.makedirs(carpeta, exist_ok=True)
    lineas = []
    for i, p in enumerate(lote, 1):
        p["p"] = f"p{i:02d}"
        destino = os.path.join(carpeta, f"{p['p']}.jpg")
        with urllib.request.urlopen(p["imagen"], timeout=90) as r, open(destino, "wb") as f:
            shutil.copyfileobj(r, f)
        lineas.append(f"- {p['p']}: archivo {p['p']}.jpg · texto del anuncio: {p['copy'][:600] or '(sin texto)'}")
    libreta = ""
    ruta_lib = os.path.join(DIR, "aprendizajes", f"{familia}-{mercado}.md")
    if os.path.exists(ruta_lib):
        libreta = "LIBRETA DE ESTE MERCADO (aprendido de lo que ya paso):\n" + open(ruta_lib, encoding="utf-8").read()[:3000] + "\n"
    resumen = [{k: a.get(k) for k in ("id", "nombre", "edad", "ciudad", "trabajo", "nivel_economico", "preocupacion",
                                      "que_lo_frena", "que_lo_hace_parar", "que_lo_hace_comprar", "escepticismo", "aprendido")}
               for a in av["avatares"]]
    res = claude(PROMPT_JUICIO.format(n=len(lote), producto=PRODUCTO.get(familia, PRODUCTO["MiOferta"]),
                                      pais=PAIS.get(mercado, mercado), contexto=av.get("contexto", ""), libreta=libreta,
                                      piezas="\n".join(lineas), avatares=json.dumps(resumen, ensure_ascii=False)),
                 carpeta, herramientas=("Read",))
    por_p = {x.get("p"): x for x in (res or {}).get("piezas", [])}
    pesos = {a["id"]: float(a.get("peso") or 1.0) for a in av["avatares"]}
    ranking = (res or {}).get("ranking") or []
    hechas = []
    for p in lote:
        j = por_p.get(p["p"])
        if not j or len(j.get("votos") or []) < 8 or j.get("pronostico") not in ("GANADOR", "VENDE", "NO VENDE"):
            log(f"{familia}-{mercado} {p['clave'][:10]}: veredicto incompleto, no se guarda (se juzga en la proxima vuelta)")
            continue
        suma = sum(pesos.get(v.get("id"), 1.0) for v in j["votos"]) or 1.0
        j["prob_ponderada"] = round(sum(pesos.get(v.get("id"), 1.0) * float(v.get("prob_compra") or 0) for v in j["votos"]) / suma, 1)
        j["compran"] = sum(1 for v in j["votos"] if v.get("compra"))
        j["puesto"] = (ranking.index(p["p"]) + 1) if p["p"] in ranking else None
        j["de"] = len(lote)
        guardar(ruta_veredicto(p), {"clave": p["clave"], "tipo": p["tipo"], "familia": familia, "mercado": mercado,
                                    "creado": p["creado"], "juzgado": datetime.now(ART).strftime("%Y-%m-%d %H:%M"),
                                    "lote": os.path.basename(carpeta), "ads": p["ads"], "copy": p["copy"],
                                    "previo": j, "revision": None, "final": None})
        hechas.append((p, j))
    return hechas


def cancha(a):
    token = <SECRETO>()
    if not token:
        log("FALLO: sin token de lectura de Meta")
        print("sin token de lectura de Meta")
        return 1
    piezas, videos, errores = leer_cancha(token)
    nuevas = [p for p in piezas.values() if not os.path.exists(ruta_veredicto(p))
              and (not a.mercado or p["mercado"] == a.mercado.upper()) and (not a.familia or p["familia"] == a.familia)]
    grupos = {}
    for p in sorted(nuevas, key=lambda p: p["creado"], reverse=True):
        grupos.setdefault((p["familia"], p["mercado"]), []).append(p)
    orden = sorted(grupos.items(), key=lambda g: g[1][0]["creado"], reverse=True)
    print(f"cancha: {len(piezas)} piezas de imagen en testeo, {len(nuevas)} sin veredicto en {len(grupos)} mercados; "
          f"{videos} anuncios de video sin juzgar (v1); errores de lectura: {errores or 'ninguno'}")
    if not a.seco:  # la madre mira este log: una vuelta sin piezas nuevas tambien deja su linea
        log(f"cancha: {len(piezas)} piezas de imagen en testeo, {len(nuevas)} sin veredicto en {len(grupos)} mercados, "
            f"{videos} anuncios de video sin juzgar; errores de lectura {len(errores)}")
    if a.seco:
        for (fam, mer), lote in orden:
            print(f"  {fam} {mer}: {len(lote)} piezas nuevas (juzgaria {min(len(lote), a.tope)})")
        return 0
    llamadas, informe, pendientes, juzgadas = 0, [], 0, 0
    for (fam, mer), lote in orden:
        falta_av = not os.path.exists(os.path.join(DIR, "avatares", f"{fam}-{mer}.json"))
        if llamadas + 1 + (1 if falta_av else 0) > MAX_CLAUDE:
            pendientes += len(lote)
            continue
        try:
            av, creado = avatares_de(fam, mer)
            llamadas += 1 if creado else 0
            hechas = juzgar(fam, mer, lote[:a.tope], av)
            llamadas += 1
        except Exception as e:
            log(f"{fam}-{mer}: FALLO {type(e).__name__}: {str(e)[:200]}")
            informe.append(f"{fam} {PAIS.get(mer, mer)}: no se pudo juzgar ({type(e).__name__})")
            continue
        pendientes += max(0, len(lote) - a.tope)
        log(f"{fam}-{mer}: {len(hechas)} piezas juzgadas de {len(lote)} nuevas")
        juzgadas += len(hechas)
        if hechas:
            informe.append(f"{fam} · {PAIS.get(mer, mer)}")
            for p, j in sorted(hechas, key=lambda x: x[1].get("puesto") or 99):
                nombre = (p["ads"][0].get("nombre") or "").split(" | ")[0]
                informe.append(f"{j.get('puesto') or '-'}. {nombre}: {j['pronostico']} · compran {j['compran']} de 10 · "
                               f"{j.get('angulo_corto', '')} · rechazo Meta {str(j.get('riesgo_meta', '')).split(':')[0]}")
            informe.append("")
    marcador()
    if informe:
        texto = ("JURADO (consejo, no prende ni apaga nada): piezas nuevas de testeo juzgadas a ciegas\n\n" + "\n".join(informe).strip()
                 + (f"\n\nQuedan {pendientes} piezas para la proxima vuelta." if pendientes else "")
                 + (f"\n{videos} anuncios de video sin juzgar (la v1 juzga imagenes)." if videos else ""))
        with open(os.path.join(DIR, "ULTIMO.md"), "w", encoding="utf-8") as f:
            f.write(texto + "\n")
        print(texto)
        # Las vueltas con --sin-telegram no se pierden: lo juzgado se junta en POR-AVISAR.md y sale entero en la proxima
        # vuelta que si avisa (2 mensajes por dia como mucho, regla 21). Una vuelta que solo fallo queda en el log.
        cola_aviso = os.path.join(DIR, "POR-AVISAR.md")
        if juzgadas:
            with open(cola_aviso, "a", encoding="utf-8") as f:
                f.write("\n".join(informe).strip() + "\n\n")
    cola_aviso = os.path.join(DIR, "POR-AVISAR.md")
    if not a.sin_telegram and os.path.exists(cola_aviso) and os.path.getsize(cola_aviso) > 5:
        cuerpo = open(cola_aviso, encoding="utf-8").read().strip()
        aviso = ("JURADO (consejo, no prende ni apaga nada): piezas nuevas de testeo juzgadas a ciegas\n\n" + cuerpo
                 + (f"\n\nQuedan {pendientes} piezas para la proxima vuelta." if pendientes else ""))
        try:
            from telegram import enviar
            for i in range(0, len(aviso), 3800):
                enviar(aviso[i:i + 3800])
            os.remove(cola_aviso)
        except Exception as e:
            log(f"no pude avisar por Telegram (queda en POR-AVISAR.md): {e}")
    return 0


def _compras(fila):
    for x in fila.get("actions") or []:
        if x.get("action_type") == "purchase":
            return float(x["value"])
    return 0.0


def revision(a):
    token = <SECRETO>()
    if not token:
        log("FALLO revision: sin token de lectura de Meta")
        return 1
    import auditor_testeos
    hoy, hechas = datetime.now(ART), 0
    for raiz, _, archivos in os.walk(os.path.join(DIR, "veredictos")):
        for n in archivos:
            ruta = os.path.join(raiz, n)
            v = cargar(ruta, None)
            if not v or v.get("revision") or not v.get("juzgado"):
                continue
            if (hoy - datetime.strptime(v["juzgado"], "%Y-%m-%d %H:%M").replace(tzinfo=ART)).days < DIAS_REVISION:
                continue
            gasto = compras = 0.0
            try:
                for ad in v["ads"]:
                    filas = graph(f"{ad['id']}/insights", token, fields="spend,actions", date_preset="maximum")
                    for f in filas if isinstance(filas, list) else []:
                        gasto += float(f.get("spend") or 0)
                        compras += _compras(f)
            except (urllib.error.URLError, OSError, ValueError) as e:
                log(f"revision {n}: sin dato ({str(e)[:80]}): no se revisa hoy")  # sin dato no es cero
                continue
            T = float(auditor_testeos.T.get(v["mercado"]) or 28)
            dijo_vende = v["previo"]["pronostico"] in ("GANADOR", "VENDE")
            if gasto < 0.5 * T and compras < 1:
                acierto = "TEMPRANO"
            else:
                acierto = "SI" if dijo_vende == (compras >= 1) else "NO"
            v["revision"] = {"fecha": hoy.strftime("%Y-%m-%d %H:%M"), "gasto": round(gasto, 2), "compras": compras,
                             "fuente": "segun Meta, provisorio (faltan las cobradas por anuncio)", "acierto": acierto}
            guardar(ruta, v)
            hechas += 1
    log(f"revision: {hechas} piezas revisadas a {DIAS_REVISION} dias (provisorio, compras de Meta)")
    marcador()
    print(f"revision: {hechas} piezas")
    return 0


def marcador():
    filas = {}
    for raiz, _, archivos in os.walk(os.path.join(DIR, "veredictos")):
        for n in archivos:
            v = cargar(os.path.join(raiz, n), None)
            if not isinstance(v, dict) or not v:
                continue
            # 20/11 auditoria: veredictos viejos sin "familia"/"mercado" tiraban KeyError y el jurado no juzgaba (42 h)
            m = filas.setdefault(f"{v.get('familia') or '?'} {v.get('mercado') or '?'}", {"juzgadas": 0, "si": 0, "no": 0, "temprano": 0})
            m["juzgadas"] += 1
            r = (v.get("revision") or {}).get("acierto")
            if r:
                m[r.lower()] += 1
    L = ["# Marcador del jurado", "",
         f"Actualizado {datetime.now(ART):%Y-%m-%d %H:%M}. Acierto = dijo vende / no vende y paso eso, a 3 dias, con compras de Meta (provisorio).",
         "El jurado es consejo: gana peso recien con >= 70 % sobre >= 20 piezas revisadas en el mercado.", "",
         "| Mercado | Juzgadas | Revisadas | Acierto | Temprano |", "|---|---|---|---|---|"]
    for k, m in sorted(filas.items()):
        rev = m["si"] + m["no"]
        L.append(f"| {k} | {m['juzgadas']} | {rev} | {(str(round(100 * m['si'] / rev)) + ' %') if rev else '-'} | {m['temprano']} |")
    os.makedirs(DIR, exist_ok=True)
    with open(os.path.join(DIR, "MARCADOR.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--cancha", action="store_true")
    g.add_argument("--revision", action="store_true")
    g.add_argument("--marcador", action="store_true")
    ap.add_argument("--mercado")
    ap.add_argument("--familia")
    ap.add_argument("--tope", type=int, default=TOPE_MERCADO)
    ap.add_argument("--seco", action="store_true")
    ap.add_argument("--sin-telegram", dest="sin_telegram", action="store_true")
    a = ap.parse_args()
    if a.cancha:
        return cancha(a)
    if a.revision:
        return revision(a)
    marcador()
    return 0


if __name__ == "__main__":
    sys.exit(main())
