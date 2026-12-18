"""arreglar-mejoras-ia.py - rehace el creativo de un anuncio IDENTICO pero con las mejoras IA prohibidas apagadas.

Por que existe (auditoria 2026-12-02): en CP CEREBRO los anuncios se crean por Graph y ahi no habia
proteccion; salian con Secuencia y "Lo mas destacado del sitio" prendidos (format_transformation_spec
ausente). Un creativo no se edita: se crea uno nuevo igual y se le asigna al anuncio (vuelve a revision).

Uso:
  py -3 arreglar-mejoras-ia.py --anuncio ID [ID ...]              simulacro: muestra que haria
  py -3 arreglar-mejoras-ia.py --anuncio ID [ID ...] --confirmar  lo hace y verifica con payload-meta.py vivo

REGLA DE FRANCO (2026-12-02): cambiar anuncios YA publicados que estan gastando reinicia el aprendizaje.
Solo usarlo sin preguntar en anuncios que todavia no arrancaron (campana programada) o de una oferta que se
esta lanzando. Cambio masivo sobre lo publicado = avisar a Franco antes.
"""
import argparse, json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meta_ads as m  # noqa: E402

CUENTA = "act_<CUENTA_META>"   # Franco 2026-12-18: TESTEOS GLOBAL
PERMITIDAS = ("inline_comment", "enhance_cta")  # Franco 2026-12-10 (app publica, medido): via DE CERO (object_story_spec), nunca object_story_id; receta inline_comment + enhance_cta OPT_IN, resto OPT_OUT; standard_enhancements la prende Meta sola = TOLERADA
TOLERADAS = ("standard_enhancements",)
import blindaje_meta  # noqa: E402
APAGADO = blindaje_meta._APAGADO  # una sola fuente (2026-12-07: la copia local divergia y el blindaje frenaba)
CAMPOS = ("id,name,object_story_id,object_story_spec,url_tags,instagram_user_id,actor_id,"
          "degrees_of_freedom_spec,asset_feed_spec")


def nuevo_payload(cr):
    if cr.get("asset_feed_spec"):
        raise SystemExit(f"creativo {cr['id']}: trae asset_feed_spec (flexible); rehacerlo a mano, no se copia")
    p = {"name": (cr.get("name") or "creativo")[:90] + " sin-ia"}
    if cr.get("object_story_id"):
        p["object_story_id"] = cr["object_story_id"]
    elif cr.get("object_story_spec"):
        p["object_story_spec"] = cr["object_story_spec"]
        vd = p["object_story_spec"].get("video_data") or {}
        if vd.get("image_hash") and vd.get("image_url"):
            vd.pop("image_url")  # Meta: solo uno de los dos (error 1443051, 2026-12-09)
    else:
        raise SystemExit(f"creativo {cr['id']}: sin object_story_id ni object_story_spec")
    for k in ("url_tags", "instagram_user_id"):
        if cr.get(k):
            p[k] = cr[k]
    cf = ((cr.get("degrees_of_freedom_spec") or {}).get("creative_features_spec") or {})
    cf = {k: {"enroll_status": "OPT_IN" if k in PERMITIDAS else "OPT_OUT"} for k in cf}
    for k in PERMITIDAS:
        cf[k] = {"enroll_status": "OPT_IN"}
    p["degrees_of_freedom_spec"] = {"creative_features_spec": cf}
    p.update(APAGADO)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--anuncio", nargs="+", required=True)
    ap.add_argument("--confirmar", action="store_true")
    ap.add_argument("--cuenta", default=CUENTA, help="act_... (default TESTEOS GLOBAL; ESCALA Winners = act_<CUENTA_META>; ESCALA GLOBAL S/O = act_<CUENTA_META>)")
    a = ap.parse_args()
    hechos = []
    for ad in a.anuncio:
        info = m._pedir("GET", ad, {"fields": "id,name,effective_status,campaign{start_time},creative{%s}" % CAMPOS})
        cr = info["creative"]
        p = nuevo_payload(cr)
        print(f"{ad} '{info['name']}' ({info['effective_status']}): creativo {cr['id']} -> nuevo con "
              f"{len(p['degrees_of_freedom_spec']['creative_features_spec'])} mejoras, solo {PERMITIDAS} prendidas")
        if not a.confirmar:
            continue
        cuerpo = {k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in p.items()}
        nuevo = m._pedir("POST", f"{a.cuenta}/adcreatives", cuerpo=cuerpo)
        m._pedir("POST", ad, cuerpo={"creative": json.dumps({"creative_id": nuevo["id"]})})
        print(f"   OK creativo nuevo {nuevo['id']} asignado")
        hechos.append(ad)
    if not a.confirmar:
        print("SIMULACRO: no se cambio nada (agregar --confirmar)")
        return 0
    camps = {m._pedir("GET", ad, {"fields": "campaign_id"})["campaign_id"] for ad in hechos}
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "payload-meta.py"),
                        "vivo", "--campana", *camps], capture_output=True, text=True, encoding="utf-8")
    print(r.stdout.strip())
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
