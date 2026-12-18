"""chrome.py — el Chrome del globo: un perfil de Chrome aparte, con el puerto de depuración
abierto SOLO en 127.0.0.1, para leer tu sesión de Impultienda sin tocar tu Chrome de siempre.

POR QUÉ UN PERFIL APARTE
  Chrome 136 o más nuevo no abre el puerto de depuración sobre el perfil de siempre (bien
  hecho: cualquier programa de tu compu podría leer todas tus sesiones). Por eso el globo usa
  su propio perfil en ~/.globo/chrome. Ahí entrás UNA vez a Impultienda y queda guardado.
  En ese perfil entrá solo a Impultienda: nada de banco, mail ni redes.

SIN DEPENDENCIAS
  El cliente WebSocket está escrito acá abajo (RFC 6455), solo contra 127.0.0.1.
  No hace falta instalar nada con pip.
"""
import base64
import json
import os
import platform
import shutil
import socket
import struct
import subprocess
import time
import urllib.request
from pathlib import Path

PERFIL = Path.home() / ".globo" / "edge"


# ---------------------------------------------------------------- WebSocket --
class WS:
    """Cliente WebSocket mínimo, solo lo que CDP necesita. Sin TLS: es la misma compu."""

    def __init__(self, url, timeout=30):
        if not url.startswith("ws://"):
            raise ValueError(f"esperaba ws://, vino {url[:40]}")
        host_port, _, ruta = url[5:].partition("/")
        host, _, puerto = host_port.partition(":")
        self.s = socket.create_connection((host, int(puerto or 80)), timeout=timeout)
        self.s.settimeout(timeout)
        clave = <SECRETO>(os.urandom(16)).decode()
        self.s.sendall((f"GET /{ruta} HTTP/1.1\r\nHost: {host_port}\r\nUpgrade: websocket\r\n"
                        f"Connection: Upgrade\r\nSec-WebSocket-Key: {clave}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        cab = b""
        while b"\r\n\r\n" not in cab:
            trozo = self.s.recv(4096)
            if not trozo:
                raise RuntimeError("Chrome cortó la conexión")
            cab += trozo
        if b" 101 " not in cab.split(b"\r\n", 1)[0]:
            raise RuntimeError("Chrome rechazó la conexión de depuración")
        self.resto = cab.split(b"\r\n\r\n", 1)[1]

    def _leer(self, n):
        while len(self.resto) < n:
            trozo = self.s.recv(1 << 16)
            if not trozo:
                raise RuntimeError("Chrome cerró la conexión")
            self.resto += trozo
        salida, self.resto = self.resto[:n], self.resto[n:]
        return salida

    def _marco(self, opcode, datos):
        m, n, mask = bytearray([0x80 | opcode]), len(datos), os.urandom(4)
        if n < 126:
            m.append(0x80 | n)
        elif n < (1 << 16):
            m.append(0x80 | 126)
            m += struct.pack(">H", n)
        else:
            m.append(0x80 | 127)
            m += struct.pack(">Q", n)
        return bytes(m + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(datos)))

    def enviar(self, texto):
        self.s.sendall(self._marco(0x1, texto.encode()))

    def recibir(self):
        partes = []
        while True:
            b1, b2 = self._leer(2)
            fin, opcode, n = b1 & 0x80, b1 & 0x0F, b2 & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._leer(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._leer(8))[0]
            carga = self._leer(n) if n else b""
            if opcode == 0x9:                 # ping -> pong
                self.s.sendall(self._marco(0xA, carga))
                continue
            if opcode == 0xA:
                continue
            if opcode == 0x8:
                raise RuntimeError("Chrome cerró el websocket")
            partes.append(carga)
            if fin:
                return b"".join(partes).decode("utf-8", "replace")

    def cerrar(self):
        try:
            self.s.close()
        except OSError:
            pass


# --------------------------------------------------------------------- CDP --
class CDP:
    def __init__(self, ws_url):
        self.ws = WS(ws_url)
        self.n = 0

    def cmd(self, metodo, params=None, sesion=None, espera=30):
        self.n += 1
        mio = self.n
        msg = {"id": mio, "method": metodo, "params": params or {}}
        if sesion:
            msg["sessionId"] = sesion
        self.ws.enviar(json.dumps(msg))
        limite = time.time() + espera
        while time.time() < limite:
            r = json.loads(self.ws.recibir())
            if r.get("id") == mio:
                if "error" in r:
                    raise RuntimeError(f"{metodo}: {r['error'].get('message', r['error'])}")
                return r.get("result", {})
        raise TimeoutError(f"{metodo} no contestó en {espera} s")

    def cerrar(self):
        self.ws.cerrar()


def _http(puerto, ruta):
    with urllib.request.urlopen(f"http://127.0.0.1:{puerto}{ruta}", timeout=5) as r:
        return json.loads(r.read().decode())


def vivo(puerto):
    try:
        _http(puerto, "/json/version")
        return True
    except Exception:
        return False


def conectar(puerto):
    return CDP(_http(puerto, "/json/version")["webSocketDebuggerUrl"])


def ejecutable():
    """Dónde está Chrome en esta compu (macOS, Windows o Linux)."""
    sistema = platform.system()
    if sistema == "Darwin":
        candidatos = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                      str(Path.home() / "Applications/Google Chrome.app/Contents/MacOS/Google Chrome")]
    elif sistema == "Windows":
        # Franco 2026-11-29: Edge (su navegador predeterminado) con perfil propio; asi no se toca el Chrome de trabajo (regla 69)
        candidatos = [os.path.join(os.environ.get(v, ""), "Microsoft", "Edge", "Application", "msedge.exe")
                      for v in ("PROGRAMFILES(X86)", "PROGRAMFILES")] + [os.path.join(os.environ.get(v, ""), "Google", "Chrome", "Application", "chrome.exe")
                      for v in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
    else:
        candidatos = [shutil.which(n) or "" for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser")]
    for c in candidatos:
        if c and os.path.exists(c):
            return c
    raise RuntimeError("no encontré Google Chrome instalado")


def abrir(puerto, url="https://impultienda.ar/dashboard", al_frente=False):
    """Abre el Chrome del globo. En macOS arranca en segundo plano (no te roba el foco)
    salvo que pidas `al_frente` (la primera vez, para que entres a Impultienda)."""
    if vivo(puerto):
        return True
    PERFIL.mkdir(parents=True, exist_ok=True)
    args = [f"--remote-debugging-port={puerto}", f"--user-data-dir={PERFIL}",
            "--remote-allow-origins=http://127.0.0.1", "--no-first-run", "--no-default-browser-check", "--disable-sync",
            "--disable-features=msImplicitSignin,msEdgeSyncConsent,EdgeEnhanceImagesEnabled", "--new-window", url]
    exe = ejecutable()
    if platform.system() == "Darwin":
        app = exe.split("/Contents/")[0]
        cmd = ["open", "-n", "-a", app, "--args", *args] if al_frente else ["open", "-g", "-n", "-a", app, "--args", *args]
    else:
        cmd = [exe, *args]
    subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(40):
        time.sleep(0.5)
        if vivo(puerto):
            return True
    return False
