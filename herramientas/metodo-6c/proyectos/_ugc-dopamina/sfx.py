# Efectos de sonido sinteticos (sin licencias): whoosh, pop, tick, ding, impacto
import numpy as np, wave, sys, os
SR=48000
def guardar(n, x):
    x = np.clip(x, -1, 1); x = (x * 32767 * 0.9).astype(np.int16)
    with wave.open(os.path.join(sys.argv[1], n + ".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
rng = np.random.default_rng(7)
def env(n, a, r):
    t = np.arange(n); e = np.minimum(1, t / max(1, a)) * np.exp(-np.maximum(0, t - a) / max(1, r)); return e
# whoosh: ruido filtrado con barrido de banda (0,45 s)
n = int(SR * 0.45); ruido = rng.standard_normal(n)
fc = np.linspace(300, 4500, n) ** 1.0
y = np.zeros(n); lp = 0; bp = 0
for i in range(n):  # filtro de estado variable simple
    f = 2 * np.sin(np.pi * fc[i] / SR); hp = ruido[i] - lp - 0.6 * bp; bp += f * hp; lp += f * bp; y[i] = bp
y *= np.sin(np.linspace(0, np.pi, n)) ** 2; guardar("whoosh", y / np.abs(y).max() * 0.8)
# pop: seno que cae 900->250 Hz, 90 ms
n = int(SR * 0.09); t = np.arange(n) / SR; f = np.linspace(900, 250, n); ph = 2 * np.pi * np.cumsum(f) / SR
guardar("pop", np.sin(ph) * env(n, 40, n / 5))
# tick: clic corto
n = int(SR * 0.03); guardar("tick", rng.standard_normal(n) * env(n, 5, n / 8) * 0.6)
# ding: campana 1320 Hz con armonicos
n = int(SR * 0.9); t = np.arange(n) / SR
d = (np.sin(2*np.pi*1320*t) + 0.5*np.sin(2*np.pi*2640*t) + 0.25*np.sin(2*np.pi*3960*t)) * np.exp(-t * 5)
guardar("ding", d / np.abs(d).max() * 0.7)
# impacto: golpe grave + ruido
n = int(SR * 0.5); t = np.arange(n) / SR; f = np.linspace(120, 40, n); ph = 2*np.pi*np.cumsum(f)/SR
g = np.sin(ph) * np.exp(-t * 7) + rng.standard_normal(n) * np.exp(-t * 30) * 0.4
guardar("impacto", g / np.abs(g).max())
print("ok")
