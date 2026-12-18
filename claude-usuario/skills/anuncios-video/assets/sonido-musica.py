# Diseno de sonido sintetico (gratis) para el anuncio 1: latido, risers, cohetes, impactos y musica con silencios.
import numpy as np, wave
SR=48000; T=34.2; N=int(SR*T); t=np.arange(N)/SR
rng=np.random.default_rng(7)
mus=np.zeros(N); fx=np.zeros(N)
def env(a,b,x=1.0,sh=1.0):  # rampa 0->1 entre a y b
    return np.clip((t-a)/(b-a),0,1)**sh
def put(sig,at,arr):
    i=int(at*SR); j=min(N,i+len(arr))
    if i<N: arr_=arr[:j-i]; sig[i:j]+=arr_
def lp(x,fc):  # pasabajos de un polo
    a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); s=0.0
    for k in range(len(x)): s=(1-a)*x[k]+a*s; y[k]=s
    return y
def hp(x,fc): return x-lp(x,fc)
def thump(f0=55,dur=0.5,amp=1.0,fall=0.6):
    tt=np.arange(int(SR*dur))/SR; f=f0*(1+fall*np.exp(-tt*25)); return amp*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)
def boom(dur=1.6,amp=1.0):
    tt=np.arange(int(SR*dur))/SR; n=lp(rng.standard_normal(len(tt)),900)*np.exp(-tt*3.2)*3.0
    return amp*(0.7*thump(48,dur,1.0,1.0)+n)
def crackle(dur=1.4,amp=0.4,dens=140):
    tt=np.arange(int(SR*dur))/SR; out=np.zeros(len(tt)); n=int(dens*dur)
    for _ in range(n):
        p=int(rng.random()**1.6*len(tt)); l=int(SR*rng.uniform(0.001,0.004)); amp_=rng.uniform(0.3,1)*np.exp(-p/SR*2.0)
        if p+l<len(out): out[p:p+l]+=amp_*rng.standard_normal(l)
    return amp*hp(out,1500)
def riser(dur,amp=0.6,f0=180,f1=2600):
    tt=np.arange(int(SR*dur))/SR; k=tt/dur; f=f0*(f1/f0)**k; sw=np.sin(2*np.pi*np.cumsum(f)/SR)
    n=hp(rng.standard_normal(len(tt)),600+2500*0)*k**2.2
    return amp*(0.45*sw*k**1.6+0.7*n)*np.minimum(1,tt*8)
def whoosh(dur=0.35,amp=0.35):
    tt=np.arange(int(SR*dur))/SR; k=tt/dur; n=lp(rng.standard_normal(len(tt)),2500); return amp*n*np.sin(np.pi*k)**1.5
def click(amp=0.25):
    tt=np.arange(int(SR*0.05))/SR; return amp*np.sin(2*np.pi*1800*tt)*np.exp(-tt*120)
def heart(at,amp=0.55):
    put(fx,at,thump(52,0.35,amp,0.7)); put(fx,at+0.2,thump(48,0.3,amp*0.6,0.6))
# ---------- latido (ansiedad): 0-3.9 y 5.6-7.9, acelera ----------
for seg,(a,b) in enumerate([(0.2,3.9),(5.65,7.85)]):
    x=a; bpm=70 if seg==0 else 78
    while x<b: heart(x); x+=60/bpm*(1-0.12*((x-a)/(b-a)))
# ---------- cohetes (solo estruendos; risers, whooshes y golpes salen del pack real en Remotion) ----------
for at,amp in [(0.02,0.9),(2.72,0.7),(3.22,0.9),(3.6,0.5)]:
    put(fx,at,boom(1.8,0.8*amp)); put(fx,at+0.1,crackle(1.5,0.45*amp))
put(fx,26.72,boom(1.8,0.8)); put(fx,26.82,crackle(1.5,0.5))
# ---------- musica: oscura (menor) hasta 8.04, luminosa (mayor) despues ----------
def pad(freqs,det=0.004,g=1.0):
    y=np.zeros(N)
    for f in freqs:
        for d in (-det,0,det): y+=np.sin(2*np.pi*f*(1+d)*t+rng.uniform(0,6.28))
    return g*y/(len(freqs)*3)
am=pad([110,130.8,164.8,220]); am=lp(am,700)*(0.8+0.2*np.sin(2*np.pi*0.18*t))
cm=pad([130.8,164.8,196,261.6,329.6]); cm=lp(cm,1800)*(0.85+0.15*np.sin(2*np.pi*0.25*t))
pulse=np.zeros(N)
for k,fr in enumerate([261.6,329.6,392,523.2]*40):
    st=8.2+k*0.5
    if st>T-0.3: break
    tt=np.arange(int(SR*0.5))/SR; put(pulse,st,0.5*np.sin(2*np.pi*fr*tt)*np.exp(-tt*5))
pulse=lp(pulse,2500)
g_a=env(0,2.5)*(1-env(8.0,8.04,sh=1))             # musica oscura entra 0-2.5, corta en el giro
g_c=env(8.04,9.0)                                   # musica luminosa entra tras el impacto
# silencios de musica en frases clave: 4.1-8.0 (no es tu culpa / nadie te explico) y 27.9-30.4 (CTA hablado)
sil=np.ones(N)
for a,b,fl in [(4.1,8.0,0.0),(27.9,30.5,0.12),(5.0,5.2,0.0)]:
    m=(t>=a)&(t<b); sil[m]=np.minimum(sil[m],fl)
# suaviza los silencios
k=int(0.06*SR); sil=np.convolve(sil,np.ones(k)/k,mode="same")
# ducking leve bajo la voz en el resto
duck=np.where(((t>0.25)&(t<3.95))|((t>8.47)&(t<27.7)),0.55,1.0); duck=np.convolve(duck,np.ones(int(0.2*SR))/int(0.2*SR),mode="same")
swell=env(30.4,33.2,sh=1.5)*np.exp(-np.clip(t-33.2,0,None)*2)  # acorde final en la tarjeta de cierre
mus=(0.50*am*g_a+0.55*(cm+0.6*pulse)*g_c)*sil*duck + 0.55*cm*swell*(t>30.3)
mix=0.75*fx+mus*0.7
mix=mix/np.max(np.abs(mix))*0.85
# fundido final
mix*=np.clip((T-t)/0.5,0,1)
st=np.stack([mix,mix],1)
with wave.open("mix.wav","wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
print("ok",round(T,1),"s pico",round(float(np.max(np.abs(mix))),2))
