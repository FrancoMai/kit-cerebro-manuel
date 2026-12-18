#!/usr/bin/env python3
"""Musica y estruendos sinteticos del molde (gratis), con los tiempos de cada anuncio.
Uso: sonido_anuncio.py plan.json salida.wav
plan.json (segundos):
{
 "T": 34.2,                       total del video
 "cambio": 8.04,                  la musica oscura corta y entra la luminosa (entrada al libro)
 "latidos": [[0.2,3.9],[5.65,7.85]],
 "cohetes": [[0.02,0.9],[2.72,0.7],[3.22,0.9],[3.6,0.5],[26.72,1.0]],   [segundo, fuerza]
 "silencios": [[4.1,8.0,0.0],[27.9,30.5,0.12]],                         [desde, hasta, nivel] silencios de musica en frases clave
 "duck": [[0.25,3.95],[8.47,27.7]],                                     musica mas baja bajo la voz
 "fin_voz": 30.4                  arranca el acorde final de la tarjeta de cierre
}
Mismo sonido que el anuncio 1 aprobado; los risers, whooshes y golpes salen del pack, en Remotion.
"""
import json, sys, wave
import numpy as np

plan = json.load(open(sys.argv[1], encoding="utf-8"))
salida = sys.argv[2]
SR = 48000
T = float(plan["T"])
CAMBIO = float(plan["cambio"])
FIN_VOZ = float(plan["fin_voz"])
N = int(SR * T)
t = np.arange(N) / SR
rng = np.random.default_rng(7)
fx = np.zeros(N)


def env(a, b, sh=1.0):
    return np.clip((t - a) / (b - a), 0, 1) ** sh


def put(sig, at, arr):
    i = int(at * SR)
    j = min(N, i + len(arr))
    if 0 <= i < N:
        sig[i:j] += arr[: j - i]


def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x)
    s = 0.0
    for k in range(len(x)):
        s = (1 - a) * x[k] + a * s
        y[k] = s
    return y


def hp(x, fc):
    return x - lp(x, fc)


def thump(f0=55, dur=0.5, amp=1.0, fall=0.6):
    tt = np.arange(int(SR * dur)) / SR
    f = f0 * (1 + fall * np.exp(-tt * 25))
    return amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)


def boom(dur=1.6, amp=1.0):
    tt = np.arange(int(SR * dur)) / SR
    n = lp(rng.standard_normal(len(tt)), 900) * np.exp(-tt * 3.2) * 3.0
    return amp * (0.7 * thump(48, dur, 1.0, 1.0) + n)


def crackle(dur=1.4, amp=0.4, dens=140):
    tt = np.arange(int(SR * dur)) / SR
    out = np.zeros(len(tt))
    for _ in range(int(dens * dur)):
        p = int(rng.random() ** 1.6 * len(tt))
        l = int(SR * rng.uniform(0.001, 0.004))
        a_ = rng.uniform(0.3, 1) * np.exp(-p / SR * 2.0)
        if p + l < len(out):
            out[p : p + l] += a_ * rng.standard_normal(l)
    return amp * hp(out, 1500)


def heart(at, amp=0.55):
    put(fx, at, thump(52, 0.35, amp, 0.7))
    put(fx, at + 0.2, thump(48, 0.3, amp * 0.6, 0.6))


for seg, (a, b) in enumerate(plan.get("latidos", [])):
    x = a
    bpm = 70 + 8 * min(seg, 1)
    while x < b:
        heart(x, plan.get("latido_amp", 0.55))
        x += 60 / bpm * (1 - 0.12 * ((x - a) / (b - a)))

for at, amp in plan.get("cohetes", []):
    put(fx, at, boom(1.8, 0.8 * amp))
    put(fx, at + 0.1, crackle(1.5, 0.45 * amp))


def pad(freqs, det=0.004):
    y = np.zeros(N)
    for f in freqs:
        for d in (-det, 0, det):
            y += np.sin(2 * np.pi * f * (1 + d) * t + rng.uniform(0, 6.28))
    return y / (len(freqs) * 3)


am = lp(pad([110, 130.8, 164.8, 220]), 700) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.18 * t))
cm = lp(pad([130.8, 164.8, 196, 261.6, 329.6]), 1800) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.25 * t))
pulse = np.zeros(N)
for k, fr in enumerate([261.6, 329.6, 392, 523.2] * 60):
    st = CAMBIO + 0.16 + k * 0.5
    if st > T - 0.3:
        break
    tt = np.arange(int(SR * 0.5)) / SR
    put(pulse, st, 0.5 * np.sin(2 * np.pi * fr * tt) * np.exp(-tt * 5))
pulse = lp(pulse, 2500)

g_a = env(0, 2.5) * (1 - env(CAMBIO - 0.04, CAMBIO))
g_c = env(CAMBIO, CAMBIO + 0.96)
sil = np.ones(N)
for a, b, fl in plan.get("silencios", []):
    m = (t >= a) & (t < b)
    sil[m] = np.minimum(sil[m], fl)
k = int(0.06 * SR)
sil = np.convolve(sil, np.ones(k) / k, mode="same")
duck = np.ones(N)
for a, b in plan.get("duck", []):
    duck[(t > a) & (t < b)] = 0.55
k = int(0.2 * SR)
duck = np.convolve(duck, np.ones(k) / k, mode="same")
swell = env(FIN_VOZ, T - 1.0, sh=1.5) * np.exp(-np.clip(t - (T - 1.0), 0, None) * 2)
mus = (0.50 * am * g_a + 0.55 * (cm + 0.6 * pulse) * g_c) * sil * duck + 0.55 * cm * swell * (t > FIN_VOZ - 0.1)
mix = 0.75 * fx + mus * 0.7
mix = mix / np.max(np.abs(mix)) * 0.85
mix *= np.clip((T - t) / 0.5, 0, 1)
st = np.stack([mix, mix], 1)
with wave.open(salida, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print("ok", salida, round(T, 2), "s")
