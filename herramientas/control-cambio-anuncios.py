"""Control post-cambio de anuncios (Franco 2026-12-11, error grave: viejos seguian prendidos).
Uso: control-cambio-anuncios.py <pares.json> [--simulacro]
  pares.json = dict {clave: {nuevo, viejo, mercado}} (ignora claves que empiezan con _) o lista [{nuevo, viejo, mercado}].
  --simulacro = solo lee y reporta, no arregla ni avisa.
  Lo llaman al terminar todos los scripts de cambio 00:00 (regla en 02-notas/procedimiento-automatizaciones-madrugada.md).
Verifica por API cada par: nuevo ACTIVE y viejo DELETED. Si falla, reintenta (activar nuevo / DELETED viejo)
salvo nuevo DISAPPROVED (eso lo toma vigia-rechazos). Lo que no se arregla va por telegram --urgente. Sin IA."""
import json, os, sys, time, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import meta_ads as M

_p = M._pedir
def _espera(*a, **k):
    for _ in range(90):
        try:
            return _p(*a, **k)
        except Exception as e:
            if "Enfriando" in type(e).__name__ or "nfriam" in str(e) or " 17" in str(e):
                print("espera cuota Meta", flush=True); time.sleep(60); continue
            raise
    raise RuntimeError("cuota Meta sin bajar en 90 min")
M._pedir = _espera

F = sys.argv[1]
SIM = "--simulacro" in sys.argv
S = json.load(open(F, encoding="utf-8"))
if isinstance(S, list):
    S = {str(i): r for i, r in enumerate(S) if isinstance(r, dict)}
mal = []
for k, r in S.items():
    if k.startswith("_") or "nuevo" not in r or "viejo" not in r:
        continue
    if r.get("st_viejo") and r.get("st_viejo") != "ACTIVE" and not r.get("cambio_hecho"):
        continue  # par de campana pausada sin cambio pedido
    try:
        n = M._pedir("GET", r["nuevo"], {"fields": "effective_status,status"})
        try:
            v = M._pedir("GET", r["viejo"], {"fields": "status"})["status"]
        except Exception:
            v = "DELETED"
        ok = n["status"] == "ACTIVE" and v in ("DELETED", "ARCHIVED")
        if not ok and not SIM and n["effective_status"] not in ("DISAPPROVED",):
            if n["status"] != "ACTIVE":
                M._pedir("POST", r["nuevo"], cuerpo={"status": "ACTIVE"}); time.sleep(3)
            if v not in ("DELETED", "ARCHIVED"):
                M._pedir("POST", r["viejo"], cuerpo={"status": "DELETED"}); time.sleep(3)
            n = M._pedir("GET", r["nuevo"], {"fields": "status"})
            ok = n["status"] == "ACTIVE"
        print(("OK " if ok else "MAL ") + r.get("mercado", "?") + f" nuevo={r['nuevo']} viejo={r['viejo']}", flush=True)
        if not ok:
            mal.append(r.get("mercado", "?"))
    except Exception as e:
        print("ERR", r.get("mercado"), str(e)[:200], flush=True); mal.append(str(r.get("mercado")))
if mal and not SIM:
    subprocess.run([sys.executable, os.path.join(H, "telegram.py"), "--urgente",
                    f"Cambio de anuncios NO quedo bien en {len(mal)} pares: {', '.join(sorted(set(mal)))[:300]} ({F})"])
print("FIN", "mal:", len(mal))
