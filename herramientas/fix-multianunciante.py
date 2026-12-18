# NO CORRER sin OK de Franco (2026-12-02): edita anuncios publicados = reinician aprendizaje. Frenado por Franco.
"""fix-multianunciante.py - corrige anuncios de CP CEREBRO de a uno, MUY lento (Franco 2026-12-02).
Creativo nuevo con el mismo posteo (object_story_id) y url_tags, multianunciante OPT_OUT,
solo inline_comment (enhance_cta OPT_IN (Franco 2026-12-10, app publica, via de cero), Franco 2026-12-05). Seguridad anti-freno:
 - lee los medidores de uso de Meta (x-business-use-case-usage / x-ad-account-usage / x-app-usage)
   y si cualquiera pasa 25% espera 30 min; si Meta frena, espera 60 min.
 - 1 anuncio cada 4-8 min al azar; maximo 10 por hora.
 - no corre 00:30-03:00 hora AR (bot de escala y tareas de madrugada usan la cuenta).
 - candado (un solo proceso); retoma solo con fix-log.jsonl. Al terminar escribe TERMINADO.
Estado: ~/cerebro/_staging/fix-multianunciante/
"""
import os, json, time, random, re, sys, datetime, urllib.request, urllib.parse, urllib.error
from zoneinfo import ZoneInfo
D = r"~\cerebro\_staging\fix-multianunciante"
T = os.environ.get("META_TOKEN") or os.environ.get("META_ACCESS_TOKEN")
V = "https://graph.facebook.com/v23.0/"; ACT = "act_<CUENTA_META>"  # Franco 2026-12-18: TESTEOS GLOBAL (pasar otra si hace falta)
LOG = os.path.join(D, "fix-log.jsonl"); LOCK = os.path.join(D, "corriendo.lock")
OFF = ["site_extensions", "carousel_to_video", "video_filtering", "translate_voiceover", "image_animation",
       "profile_card", "ig_video_native_subtitle", "text_overlay_translation"]


class Frenado(Exception):
    pass


def uso(h):
    mx = 0
    for k in ("x-business-use-case-usage", "x-ad-account-usage", "x-app-usage"):
        v = h.get(k)
        if v:
            for n in re.findall(r'"(?:call_count|total_cputime|total_time|acc_id_util_pct)"\s*:\s*([\d.]+)', v):
                mx = max(mx, float(n))
    return mx


ULTIMO_USO = [0]


def call(path, data=None, **p):
    time.sleep(random.uniform(3, 7))  # nunca dos llamadas pegadas
    if data is None:
        p["access_token"] = T
        req = urllib.request.Request(V + path + "?" + urllib.parse.urlencode(p))
    else:
        d = {k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in data.items()}
        d["access_token"] = T
        req = urllib.request.Request(V + path, urllib.parse.urlencode(d).encode())
    try:
        r = urllib.request.urlopen(req, timeout=60)
        ULTIMO_USO[0] = uso(r.headers)
        return json.load(r)
    except urllib.error.HTTPError as e:
        ULTIMO_USO[0] = uso(e.headers)
        body = json.load(e)
        err = body.get("error", {})
        if err.get("code") in (4, 17, 32, 613, 80000, 80003, 80004, 80014) or "too many" in json.dumps(err).lower():
            raise Frenado(err.get("message"))
        return {"error": err}


FTS = [{"data_source": ["none"], "format": "carousel"}, {"data_source": ["none"], "format": "sa_collection"}, {"data_source": ["none"], "format": "video_slideshow"}]


def ftv(cr):
    """Secuencia / Coleccion / presentacion sin 'lo mas destacado del sitio web' (medido en el Administrador 2026-12-02)."""
    f = {x.get("format"): x.get("data_source") for x in (cr.get("format_transformation_spec") or [])}
    return all(f.get(k) == ["none"] for k in ("carousel", "sa_collection", "video_slideshow"))


def fix(ad):
    a = call(ad, fields="name,effective_status,creative{id,name,effective_object_story_id,url_tags,contextual_multi_ads,degrees_of_freedom_spec,creative_sourcing_spec,format_transformation_spec}")
    if "error" in a:
        return {"ad": ad, "err": a["error"].get("message")}
    cr = a["creative"]; f = (cr.get("degrees_of_freedom_spec") or {}).get("creative_features_spec", {})
    extra = [k for k, v in f.items() if v.get("enroll_status") == "OPT_IN" and k != "inline_comment"]
    dss = ((cr.get("creative_sourcing_spec") or {}).get("destination_screenshot_spec") or {}).get("enroll_status")
    if (cr.get("contextual_multi_ads") or {}).get("enroll_status") == "OPT_OUT" and not extra and dss == "OPT_OUT" and ftv(cr):
        return {"ad": ad, "ya_ok": True}
    spec = {k: {"enroll_status": "OPT_OUT"} for k in set(OFF) | set(f)}
    spec.pop("standard_enhancements", None)
    spec["enhance_cta"] = {"enroll_status": "OPT_IN"}; spec["inline_comment"] = {"enroll_status": "OPT_IN"}
    body = {"name": (cr.get("name") or a["name"])[:90], "object_story_id": cr["effective_object_story_id"],
            "contextual_multi_ads": {"enroll_status": "OPT_OUT"},
            # "Lo mas destacado del sitio web" + formato "Secuencia" (medido en el Administrador 2026-12-02)
            "creative_sourcing_spec": {"destination_screenshot_spec": {"enroll_status": "OPT_OUT"}},
            "format_transformation_spec": FTS, "degrees_of_freedom_spec": {"creative_features_spec": spec}}
    if cr.get("url_tags"):
        body["url_tags"] = cr["url_tags"]
    n = call(ACT + "/adcreatives", body)
    for _ in range(10):
        if "error" not in n:
            break
        m = re.search(r"Param key '([a-z_]+)'", json.dumps(n["error"]))
        if not m or m.group(1) not in spec or m.group(1) == "inline_comment":
            break
        spec.pop(m.group(1)); n = call(ACT + "/adcreatives", body)
    if "error" in n:
        return {"ad": ad, "err": n["error"].get("error_user_msg") or n["error"].get("message")}
    u = call(ad, {"creative": {"creative_id": n["id"]}})
    if "error" in u:
        return {"ad": ad, "err": u["error"].get("message")}
    c = call(n["id"], fields="contextual_multi_ads,degrees_of_freedom_spec,url_tags,effective_object_story_id,creative_sourcing_spec,format_transformation_spec")
    fs = (c.get("degrees_of_freedom_spec") or {}).get("creative_features_spec", {})
    return {"ad": ad, "old": cr["id"], "new": n["id"], "multi": c.get("contextual_multi_ads"),
            "destacado": ftv(c), "opt_in": [k for k, v in fs.items() if v.get("enroll_status") == "OPT_IN"],
            "post_ok": c.get("effective_object_story_id") == cr["effective_object_story_id"],
            "utm_ok": c.get("url_tags") == cr.get("url_tags")}


def log(r):
    r["hora"] = datetime.datetime.now(ZoneInfo("America/Argentina/Buenos_Aires")).strftime("%Y-%m-%d %H:%M")
    open(LOG, "a", encoding="utf-8").write(json.dumps(r) + "\n")


def main():
    if os.path.exists(LOCK) and time.time() - os.path.getmtime(LOCK) < 3 * 3600:
        print("ya corre"); return
    open(LOCK, "w").write(str(os.getpid()))
    try:
        hechos = set()
        if os.path.exists(LOG):
            for l in open(LOG, encoding="utf-8"):
                j = json.loads(l)
                if j.get("ya_ok") or ("new" in j and j.get("destacado") is True):
                    hechos.add(j["ad"])
        pend = [i for i in open(os.path.join(D, "ids.txt")).read().split() if i not in hechos]
        errores = {}
        while pend:
            os.utime(LOCK)
            ahora = datetime.datetime.now(ZoneInfo("America/Argentina/Buenos_Aires"))
            if (ahora.hour == 0 and ahora.minute >= 30) or 1 <= ahora.hour < 3:
                time.sleep(600); continue
            if ULTIMO_USO[0] > 25:
                log({"pausa": f"uso {ULTIMO_USO[0]}%"}); ULTIMO_USO[0] = 0; time.sleep(1800); continue
            ad = pend[0]
            try:
                r = fix(ad)
            except Frenado as e:
                log({"frenado": str(e)}); time.sleep(3600); continue
            except Exception as e:
                r = {"ad": ad, "err": str(e)[:200]}
            log(r)
            if "err" in r:
                errores[ad] = errores.get(ad, 0) + 1
                pend.pop(0)
                if errores[ad] < 3:
                    pend.append(ad)
            else:
                pend.pop(0)
            time.sleep(random.uniform(240, 480) if "new" in r else random.uniform(40, 80))
        open(os.path.join(D, "TERMINADO"), "w").write("ok")
        os.system('schtasks /Delete /TN "Cerebro-Fix-Multianunciante" /F >NUL 2>&1')
    finally:
        os.remove(LOCK)


if __name__ == "__main__":
    main()
