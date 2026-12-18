"""Image-to-video en APIMart con cuerpo libre por modelo. Uso:
  python3 ~/herramientas/apimart_video.py imagen.jpg salida.mp4 prompt.txt --modelo kling-v3 [--dur 8] [--extra '{"mode":"pro"}']
Imprime JSON con estado, task, costo. Registra en registro-video.jsonl."""
import json, os, re, sys, time, uuid, mimetypes, urllib.request, urllib.error, argparse
API = "https://api.apimart.ai/v1"
def clave():
    k = os.environ.get("APIMART_API_KEY")
    if k: return k
    for l in open(os.path.expanduser("~/.zshrc")):
        m = re.match(r'\s*export\s+APIMART_API_KEY="?([^"\s]+)"?', l)
        if m: k = m.group(1)
    return k
def pedir(metodo, ruta, cuerpo=None):
    req = urllib.request.Request(API + ruta, method=metodo, data=json.dumps(cuerpo).encode() if cuerpo is not None else None,
        headers={"Authorization": "Bearer " + clave(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        return {"error": {"http": e.code, "cuerpo": e.read().decode()[:800]}}
def subir(ruta):
    b = uuid.uuid4().hex; tipo = mimetypes.guess_type(ruta)[0] or "image/jpeg"
    cuerpo = (f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{os.path.basename(ruta)}\"\r\nContent-Type: {tipo}\r\n\r\n").encode() + open(ruta, "rb").read() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request(API + "/uploads/images", data=cuerpo, method="POST",
        headers={"Authorization": "Bearer " + clave(), "Content-Type": f"multipart/form-data; boundary={b}"})
    with urllib.request.urlopen(req, timeout=120) as r: return json.load(r)["url"]
ap = argparse.ArgumentParser()
ap.add_argument("imagen"); ap.add_argument("salida"); ap.add_argument("prompt")
ap.add_argument("--modelo", default="kling-v3"); ap.add_argument("--dur", type=int, default=8)
ap.add_argument("--loop", action="store_true"); ap.add_argument("--extra", default="{}"); ap.add_argument("--neg", default="")
a = ap.parse_args()
url = a.imagen if a.imagen.startswith("http") else subir(a.imagen)
cuerpo = {"model": a.modelo, "prompt": open(a.prompt).read().strip(), "image_urls": [url, url] if a.loop else [url], "duration": a.dur}
if a.neg: cuerpo["negative_prompt"] = a.neg
cuerpo.update(json.loads(a.extra))
r = pedir("POST", "/videos/generations", cuerpo)
if "error" in r or not r.get("data"):
    print(json.dumps({"estado": "rechazado", "r": r}, ensure_ascii=False)); sys.exit(1)
tid = r["data"][0]["task_id"]
open(os.path.join(os.path.dirname(os.path.abspath(a.salida)), "registro-video.jsonl"), "a").write(json.dumps({"salida": a.salida, "task": tid, "modelo": a.modelo, "t": time.time()}) + "\n")
fin = time.time() + 1500
while time.time() < fin:
    time.sleep(10)
    t = pedir("GET", f"/tasks/{tid}"); d = t.get("data") or {}
    if d.get("status") == "completed":
        v = d["result"]["videos"][0]["url"]; v = v[0] if isinstance(v, list) else v
        urllib.request.urlretrieve(v, a.salida)
        print(json.dumps({"estado": "ok", "task": tid, "costo_usd": d.get("cost"), "creditos": d.get("credits_cost"), "seg": d.get("actual_time"), "salida": a.salida})); sys.exit(0)
    if d.get("status") in ("failed", "cancelled"):
        print(json.dumps({"estado": d.get("status"), "task": tid, "error": d.get("error"), "costo_usd": d.get("cost")}, ensure_ascii=False)); sys.exit(1)
print(json.dumps({"estado": "timeout", "task": tid}))
