"""Corre montar_warp del metodo y lo corta apenas deja la toma limpia (warp.mp4 + props.json): el subtitulo propio del
metodo (Remotion VslPalabra) no se usa en la edicion V3 y es lo que mas calienta la maquina.
Uso: python3 montar_rapido.py <carpeta> <total> <log>"""
import os, signal, subprocess, sys, time
c, total, log = sys.argv[1], sys.argv[2], sys.argv[3]
p = os.path.basename(c.rstrip("/"))
warp = os.path.expanduser(f"~/herramientas/metodo-6c/remotion/public/proyectos-{p}-warp.mp4")
props = os.path.join(c, "montaje", "props.json")
t0 = time.time()
cmd = ["nice", "-n", "10", "python3", os.path.expanduser("~/herramientas/metodo-6c/6c.py"), "montar_warp.py", c, "--ref-json", os.path.join(c, "ritmo.json"),
       "--total", total, "--cada", "2", "--enfoque", "0.12", "--grano", "0.6", "--audio-limpio", "--nr", "10", "--brillo-voz", "4",
       "--lufs", "-13.2", "--retraso-audio", "0.04"]
pr = subprocess.Popen(cmd, stdout=open(log, "w"), stderr=subprocess.STDOUT, start_new_session=True)
while pr.poll() is None and time.time() - t0 < 2400:
    time.sleep(5)
    listo = all(os.path.exists(x) and os.path.getmtime(x) > t0 for x in (warp, props))
    if listo and "crudo listo" in open(log, errors="ignore").read():
        time.sleep(3)
        os.killpg(pr.pid, signal.SIGTERM)
        subprocess.run(["pkill", "-f", "remotion render src/index.ts VslPalabra"])
        break
if pr.poll() is None:
    os.killpg(pr.pid, signal.SIGTERM)
print("ok" if os.path.exists(warp) and os.path.getmtime(warp) > t0 else "sin toma")
