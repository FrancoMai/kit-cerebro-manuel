#!/usr/bin/env python3
"""Prepara el método 6C en esta computadora (Mac o Windows). Lo corre Claude la primera vez que usás /metodo-6c.

    Mac:      python3 ~/herramientas/metodo-6c/preparar.py
    Windows:  py -3 ~/herramientas/metodo-6c/preparar.py      (o python, si «py» no existe)

Instala lo que falte, sin tocar lo que ya está:
  1. uv, que baja Python 3.12 y las librerías en una carpeta propia (~/herramientas/metodo-6c/.venv);
  2. ffmpeg y node, bajados de sus fuentes oficiales a esta carpeta (sin permisos de administrador);
  3. Remotion (el subtítulo) y su navegador;
  4. los modelos de cara (MediaPipe, OpenCV) y de voz (Whisper, ~1,6 GB);
  5. revisa que esté tu clave de ApiMart en ~/herramientas/.env (APIMART_KEY=...).
Cada paso imprime [ok]. Se puede correr de nuevo cuando quieras: lo que ya está no se vuelve a bajar.
"""
import json
import os
import platform
import shutil
import subprocess
import sys
import time
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "scripts"))
ES_WIN = os.name == "nt"
HOME = os.path.expanduser("~")
VENV_PY = os.path.join(BASE, ".venv", "Scripts", "python.exe") if ES_WIN else os.path.join(BASE, ".venv", "bin", "python")
MODELOS = os.path.join(BASE, "modelos")
URLS = [  # fuentes oficiales (MediaPipe de Google y opencv_zoo), con su tamaño mínimo esperado
    ("face_landmarker.task", "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task", 3000000),
    ("face_detection_yunet_2023mar.onnx", "https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx", 200000),
    ("face_recognition_sface_2021dec.onnx", "https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/face_recognition_sface/face_recognition_sface_2021dec.onnx", 30000000),
]
FILTROS = ["lut3d", "loudnorm", "afftdn", "anoisesrc", "atempo", "unsharp", "amix", "highshelf", "noise"]
faltas = []

for _s in (sys.stdout, sys.stderr):  # Windows con salida por tubería: cp1252 revienta con «ñ»
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def ok(m):
    print(f"[ok] {m}", flush=True)


def falta(m, como):
    faltas.append(m)
    print(f"[falta] {m}\n        → {como}", flush=True)


def correr(cmd, **kw):
    kw.setdefault("capture_output", True)
    kw.setdefault("text", True)
    try:
        return subprocess.run(cmd, **kw)
    except (FileNotFoundError, OSError) as e:
        return subprocess.CompletedProcess(cmd, 127, "", str(e))


def compat():
    import importlib
    import compat as c
    return importlib.reload(c)


# ------------------------------------------------------------------------------------------------ 1. uv y Python
def uv():
    exe = "uv.exe" if ES_WIN else "uv"
    casas = {HOME, os.environ.get("HOMEDRIVE", "") + os.environ.get("HOMEPATH", "")}  # la carpeta real de Windows
    cand = [shutil.which("uv")]
    for h in casas:
        if h:
            cand += [os.path.join(h, ".local", "bin", exe), os.path.join(h, ".cargo", "bin", exe)]
    cand += [os.path.join(dp, exe) for dp, _, fs in os.walk(os.path.join(BASE, ".uv")) if exe in fs]
    for c in cand:
        if c and os.path.exists(c):
            return c
    return None


def paso_python():
    u = uv()
    if not u:
        print("instalando uv (baja Python y las librerías)…", flush=True)
        if ES_WIN:
            correr(["powershell", "-NoProfile", "-ExecutionPolicy", "ByPass", "-c", "irm <URL> | iex"])
        else:
            correr(["sh", "-c", "curl -LsSf <URL> | sh"])
        u = uv()
    if not u:  # último recurso: uv como paquete de pip, dentro de la carpeta del método
        correr([sys.executable, "-m", "pip", "install", "--quiet", "--target", os.path.join(BASE, ".uv"), "uv"])
        u = uv()
    if not u:
        return falta("uv", "instalalo a mano desde <URL> y volvé a correr este archivo")
    ok("uv")
    if not os.path.exists(VENV_PY):
        r = correr([u, "venv", "--python", "3.12", os.path.join(BASE, ".venv")])
        if r.returncode != 0:
            return falta("Python 3.12 del método", r.stderr[-400:])
    req = os.path.join(BASE, "requirements.txt")
    marca = os.path.join(BASE, ".venv", ".requirements")
    if not os.path.exists(marca) or open(marca).read() != open(req).read():
        print("instalando librerías de Python (la primera vez tarda unos minutos)…", flush=True)
        r = correr([u, "pip", "install", "--python", VENV_PY, "-r", req])
        if r.returncode != 0:
            return falta("librerías de Python", r.stderr[-800:])
        shutil.copy(req, marca)
    ok(f"Python 3.12 y librerías en {os.path.join(BASE, '.venv')}")


# ------------------------------------------------------------------------------------------------ 2. ffmpeg y node
# Se bajan de las fuentes que recomienda cada proyecto (ffmpeg.org → gyan.dev para Windows y evermeet.cx para Mac Intel;
# Mac con chip Apple: martin-riedl.de, nativo y firmado, porque ffmpeg.org no enlaza uno;
# node → nodejs.org) a la carpeta del método: sin permisos de administrador ni carteles, y sin tocar el PATH
# (compat.py los encuentra ahí). Homebrew o winget quedan como segunda opción.
BIN = os.path.join(BASE, "bin")
NODE = os.path.join(BASE, "node")


def descargar(url, destino):
    for intento in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "metodo-6c-preparar"})
            with urllib.request.urlopen(req, timeout=300) as r, open(destino, "wb") as f:
                shutil.copyfileobj(r, f, 1 << 20)
            return True
        except OSError:
            time.sleep(3 * (intento + 1))
    return False


def ffmpeg_directo():
    import zipfile
    os.makedirs(BIN, exist_ok=True)
    tmp = os.path.join(BASE, ".descarga.zip")
    try:
        if ES_WIN:
            if not descargar("<URL>", tmp):
                return False
            with zipfile.ZipFile(tmp) as z:
                for n in z.namelist():
                    if n.endswith(("/bin/ffmpeg.exe", "/bin/ffprobe.exe")):
                        with z.open(n) as o, open(os.path.join(BIN, os.path.basename(n)), "wb") as d:
                            shutil.copyfileobj(o, d)
            return True
        apple = platform.machine().lower() in ("arm64", "aarch64")
        for prog in ("ffmpeg", "ffprobe"):
            if apple:  # nativo para chip Apple (firmado; el de evermeet es para Intel y necesitaría Rosetta)
                url = f"<URL>"
            else:
                with urllib.request.urlopen(f"<URL>", timeout=60) as r:
                    url = json.load(r)["download"]["zip"]["url"]
            if not descargar(url, tmp):
                return False
            with zipfile.ZipFile(tmp) as z:
                z.extract(prog, BIN)
            os.chmod(os.path.join(BIN, prog), 0o755)
        return True
    except (OSError, ValueError, KeyError, zipfile.BadZipFile):
        return False
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


def node_directo():
    import tarfile
    import zipfile
    try:
        with urllib.request.urlopen("https://nodejs.org/dist/index.json", timeout=60) as r:
            v = next(x["version"] for x in json.load(r) if x["lts"])
        arq = "arm64" if platform.machine().lower() in ("arm64", "aarch64") else "x64"
        nombre = f"node-{v}-win-{arq}.zip" if ES_WIN else f"node-{v}-darwin-{arq}.tar.gz"
        tmp = os.path.join(BASE, ".descarga-node")
        if not descargar(f"https://nodejs.org/dist/{v}/{nombre}", tmp):
            return False
        destino = os.path.join(BASE, ".node-nuevo")
        shutil.rmtree(destino, ignore_errors=True)
        if ES_WIN:
            with zipfile.ZipFile(tmp) as z:
                z.extractall(destino)
        else:
            with tarfile.open(tmp) as t:
                t.extractall(destino)
        os.remove(tmp)
        shutil.rmtree(NODE, ignore_errors=True)
        os.replace(os.path.join(destino, os.listdir(destino)[0]), NODE)
        shutil.rmtree(destino, ignore_errors=True)
        return True
    except (OSError, ValueError, StopIteration, zipfile.BadZipFile, tarfile.TarError):
        return False


def instalar_paquete(winget_id, brew):
    if ES_WIN:
        if shutil.which("winget"):
            return correr(["winget", "install", "-e", "--id", winget_id, "--silent", "--accept-package-agreements",
                           "--accept-source-agreements"]).returncode == 0
        if shutil.which("choco"):
            return correr(["choco", "install", "-y", {"Gyan.FFmpeg": "ffmpeg", "OpenJS.NodeJS.LTS": "nodejs-lts"}[winget_id]]).returncode == 0
        return False
    b = shutil.which("brew") or next((x for x in ("/opt/homebrew/bin/brew", "/usr/local/bin/brew") if os.path.exists(x)), None)
    return bool(b) and correr([b, "install", brew]).returncode == 0


def ffmpeg_sirve(c):
    if not (os.path.isabs(c.FF) and os.path.isabs(c.FP)):
        return None
    r = correr([c.FF, "-hide_banner", "-filters"])
    if r.returncode != 0:
        return None  # en Mac con chip Apple, el de evermeet necesita Rosetta
    return [f for f in FILTROS if f" {f} " not in r.stdout]


def paso_ffmpeg_node():
    c = compat()
    sin = ffmpeg_sirve(c)
    if sin is None or sin:
        print("bajando ffmpeg…", flush=True)
        if not ES_WIN and (shutil.which("brew") or os.path.exists("/opt/homebrew/bin/brew")):
            instalar_paquete("Gyan.FFmpeg", "ffmpeg")  # en Mac, Homebrew da la versión nativa para chip Apple
        c = compat()
        sin = ffmpeg_sirve(c)
        if sin is None or sin:
            ffmpeg_directo() or instalar_paquete("Gyan.FFmpeg", "ffmpeg")
            c = compat()
            sin = ffmpeg_sirve(c)
    if sin is None:
        falta("ffmpeg", "Windows: winget install -e --id Gyan.FFmpeg · Mac: instalá Homebrew (<URL>) y después "
              "brew install ffmpeg (o, en Mac con chip Apple, Rosetta: softwareupdate --install-rosetta --agree-to-license)")
    elif sin:
        falta("ffmpeg completo", f"tu ffmpeg no trae {', '.join(sin)}: instalá la versión completa")
    else:
        ok(f"ffmpeg ({c.FF})")
    if not os.path.isabs(c.herramienta("npx")):
        print("bajando node…", flush=True)
        node_directo() or instalar_paquete("OpenJS.NodeJS.LTS", "node")
        c = compat()
    npx, npm = c.herramienta("npx"), c.herramienta("npm")
    if not os.path.isabs(npx):
        return falta("node", "Windows: winget install -e --id OpenJS.NodeJS.LTS · Mac: brew install node")
    ok(f"node ({npx})")
    rem = os.path.join(BASE, "remotion")
    if not os.path.isdir(os.path.join(rem, "node_modules", "remotion")):
        print("instalando Remotion (el subtítulo)…", flush=True)
        r = correr([npm, "ci" if os.path.exists(os.path.join(rem, "package-lock.json")) else "install", "--no-audit", "--no-fund"],
                   cwd=rem, env=c.env_node())
        if r.returncode != 0:
            return falta("Remotion", (r.stderr or r.stdout)[-600:])
    correr([npx, "remotion", "browser", "ensure"], cwd=rem, env=c.env_node())  # el navegador que renderiza (si falta, lo baja)
    ok("Remotion")


# ------------------------------------------------------------------------------------------------ 3. modelos
def bajar(nombre, url, minimo):
    destino = os.path.join(MODELOS, nombre)
    if os.path.exists(destino) and os.path.getsize(destino) >= minimo:
        return True
    os.makedirs(MODELOS, exist_ok=True)
    for intento in range(3):
        try:
            with urllib.request.urlopen(url, timeout=120) as r, open(destino + ".parte", "wb") as f:
                shutil.copyfileobj(r, f, 1 << 20)
            if os.path.getsize(destino + ".parte") >= minimo:
                os.replace(destino + ".parte", destino)
                return True
        except OSError:
            time.sleep(3 * (intento + 1))
    return False


def paso_modelos():
    for nombre, url, minimo in URLS:
        if bajar(nombre, url, minimo):
            ok(f"modelo {nombre}")
        else:
            falta(f"modelo {nombre}", f"no lo pude bajar de {url}: revisá la conexión y volvé a correr")
    if not os.path.exists(VENV_PY):
        return
    w = os.path.join(MODELOS, "whisper")
    if not os.path.isdir(w) or not any("large-v3-turbo" in d for d in os.listdir(w)):
        print("bajando Whisper (la voz, ~1,6 GB, una sola vez)…", flush=True)
    r = correr([VENV_PY, "-c", "import compat; from faster_whisper import WhisperModel; "
                f"WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', download_root=compat.ruta_segura({w!r}))"],
               cwd=os.path.join(BASE, "scripts"))
    if r.returncode == 0:
        ok("modelo Whisper large-v3-turbo")
    else:
        falta("modelo Whisper", r.stderr[-500:])


# ------------------------------------------------------------------------------------------------ 4. clave de ApiMart
def clave_apimart():
    if os.environ.get("APIMART_KEY"):
        return True
    env = os.path.join(HOME, "herramientas", ".env")
    if os.path.exists(env):
        for linea in open(env, encoding="utf-8", errors="ignore"):
            if linea.strip().startswith("APIMART_KEY=") and len(linea.split("=", 1)[1].strip().strip('"\'')) > 10:
                return True
    return os.path.exists(os.path.join(HOME, ".config", "apimart", "key"))


def paso_clave():
    if clave_apimart():
        ok("clave de ApiMart")
    else:
        falta("clave de ApiMart", "abrí el archivo ~/herramientas/.env y completá la línea  APIMART_KEY=tu-clave  "
              "(la sacás en apimart.ai → API keys). Nunca la pegues en el chat.")


# ------------------------------------------------------------------------------------------------ 5. prueba
def paso_prueba():
    if not os.path.exists(VENV_PY):
        return
    r = correr([VENV_PY, "-c", "import compat, vsl_cadena, montar_warp, ritmo_natural, revision_humana; print('ok')"],
               cwd=os.path.join(BASE, "scripts"))
    if r.returncode == 0 and "ok" in r.stdout:
        ok("los scripts del método cargan sin errores")
    else:
        falta("scripts del método", (r.stderr or r.stdout)[-800:])


def main():
    print(f"Método 6C · preparando en {platform.system()} {platform.machine()}", flush=True)
    paso_python()
    paso_ffmpeg_node()
    paso_modelos()
    paso_clave()
    paso_prueba()
    estado = {"listo": not faltas, "faltas": faltas, "fecha": time.strftime("%Y-%m-%d %H:%M"), "sistema": platform.system()}
    json.dump(estado, open(os.path.join(BASE, ".preparado.json"), "w"), ensure_ascii=False, indent=1)
    if faltas:
        print(f"\nFALTAN {len(faltas)}: {', '.join(faltas)}. Arreglá eso y volvé a correr este archivo.")
        sys.exit(1)
    print("\n[ok] Listo. El método 6C está preparado.")


if __name__ == "__main__":
    main()
