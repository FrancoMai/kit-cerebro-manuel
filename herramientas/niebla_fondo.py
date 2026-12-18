"""Niebla en movimiento: desenfoca + vela solo lo que cambia en el fondo; carta y mano (quietas) intactas.
uv run --with numpy --with pillow python ~/herramientas/niebla_fondo.py entrada.mp4 salida.mp4 [--umbral 16] [--blur 22] [--velo 0.22] [--mascara qa/m.png]"""
import subprocess, sys, argparse, json
import numpy as np
from PIL import Image, ImageFilter
ap = argparse.ArgumentParser()
ap.add_argument("ent"); ap.add_argument("sal")
ap.add_argument("--umbral", type=float, default=16); ap.add_argument("--blur", type=float, default=22)
ap.add_argument("--velo", type=float, default=0.22); ap.add_argument("--mascara", default=None)
ap.add_argument("--proteger", default=None, help="x0,y0,x1,y1 en fraccion: zona que nunca se toca (carta)")
a = ap.parse_args()
info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", a.ent], capture_output=True, text=True).stdout)["streams"][0]
W, H = info["width"], info["height"]; fps = info["r_frame_rate"]
def frames(w, h, gray=False):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.ent, "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "gray" if gray else "rgb24", "-"], stdout=subprocess.PIPE)
    n = w * h * (1 if gray else 3)
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape((h, w) if gray else (h, w, 3))
# pasada 1: diferencia maxima contra el primer cuadro (baja resolucion)
w, h = W // 4, H // 4
first = None; mx = np.zeros((h, w), np.float32)
for f in frames(w, h, True):
    f = f.astype(np.float32)
    f = np.asarray(Image.fromarray(f.astype(np.uint8)).filter(ImageFilter.GaussianBlur(2)), np.float32)
    if first is None: first = f; continue
    mx = np.maximum(mx, np.abs(f - first))
m = (mx > a.umbral).astype(np.uint8) * 255
mi = Image.fromarray(m).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))
if a.proteger:
    z = np.array(mi, np.float32)
    for caja in a.proteger.split(";"):
        x0, y0, x1, y1 = [float(v) for v in caja.split(",")]
        z[int(y0*h):int(y1*h), int(x0*w):int(x1*w)] = 0
    mi = Image.fromarray(z.astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))
mi = mi.resize((W, H), Image.BILINEAR)
if a.mascara: mi.save(a.mascara)
M = (np.asarray(mi, np.float32) / 255.0)[..., None]
print(f"mascara: {M.mean()*100:.1f}% del cuadro", file=sys.stderr)
velo = np.array([70, 45, 28], np.float32)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", fps, "-i", "-",
    "-c:v", "libx264", "-preset", "slow", "-b:v", "8M", "-maxrate", "9M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.sal], stdin=subprocess.PIPE)
for f in frames(W, H):
    fl = f.astype(np.float32)
    bl = np.asarray(Image.fromarray(f).filter(ImageFilter.GaussianBlur(a.blur)), np.float32)
    bl = bl * (1 - a.velo) + velo * a.velo
    o = fl * (1 - M) + bl * M
    enc.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
print("ok", a.sal, file=sys.stderr)
