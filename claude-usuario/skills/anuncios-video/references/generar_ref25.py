#!/usr/bin/env python3
"""Modo ref25 (video-first, 25 s): planos de VIDEO real de ~0,6 s, corte seco, paginas con fondo de color que cambia,
cartel blanco arriba, cierre con boton verde. Reusa armar() de generar_v4 y parchea el video.tsx generado.
Uso: py -3 generar_ref25.py   -> work/R25/remotion/src/video.tsx"""
import re, json
import generar_v4 as g
g.TR = ["corte"] * 5
CL = "FUENTES/"
def c(n): return CL + n
BL = c("boy-and-girl-getting-lunch-at-school-5904547.mp4"); CH = c("children-opening-lunch-boxes-5904772.mp4")
GI = c("a-girl-putting-blueberries-on-her-plate-8122740.mp4"); MD = c("mother-and-daughter-eating-together-7939019.mp4")
BB = c("a-woman-holding-her-baby-in-a-kitchen-7279087.mp4"); DR = c("woman-giving-drinks-to-children-6264839.mp4")
TE = c("close-up-on-tearing-chicken-breast-with-hands-9829921.mp4"); CF = c("a-chef-cutting-fried-chicken-11557009.mp4")
SC = c("close-up-of-a-schnitzel-6419990.mp4"); CW = c("crispy-chicken-wings-with-dipping-sauce-36695819.mp4")
PL = c("delicious-fried-chicken-platter-with-dip-36712863.mp4"); CA = c("person-cutting-carrots-5793716.mp4")
planos = [(BL,.5),(CH,1),(GI,.5),(MD,.5),(BB,.5),(DR,.5),(BL,3),(CH,3),(GI,3),(MD,4),(BB,3),(TE,.5),(PL,.5),(TE,3)]
cortes = [0,.55,1.10,1.70,2.30,3.00,3.60,4.20,4.80,5.40,6.00,6.60,7.20,7.80,8.2]
inicio = [("clip", p, cortes[i], cortes[i+1], ss) for i,(p,ss) in enumerate(planos)]
S = dict(voz="voz/R25-problema-solucion.wav", work="work/R25", GF=6.3, LI=8.2, LF=21.2, inicio=inicio,
  paginas=[(1,"Nuggetsy z ukrytymi warzywami",8.2,12.3),(4,"30 przepisów w 5 bazach",12.3,15.3),
           (5,"Składniki na jednej stronie",15.3,18.1),(6,"Trzy kroki · 180 °C · 12 min",18.1,21.2)],
  carteles=[(0.10,2.9,"TWÓJ SYN ODSUWA WARZYWA?"),(3.0,6.1,"PROSISZ, TŁUMACZYSZ… I NIC"),(6.3,8.1,"DZIECI KOCHAJĄ NUGGETSY"),(21.25,23.3,"DOSTAJESZ OD RAZU NA MAILA")])
g.scaffold("R25", S)
g.armar("R25", S)
f = g.AQUI / "work/R25/remotion/src/video.tsx"
s = f.read_text(encoding="utf-8")
# 1) cartel blanco redondeado arriba, texto oscuro
s = s.replace('background: c.rojo ? ROJO : AMARILLO, color: c.rojo ? "#fff" : "#1a1a1a"', 'background: "#fff", color: "#111"')
s = s.replace("rotate(-2deg) scale(${pop(t, c.a, 0.3)})", "scale(${pop(t, c.a, 0.3)})")
s = s.replace("top: 330, size: 84", "top: 190, size: 62")
# 2) fondos de color con rayas que se mueven y cambian por pagina
BGS = ["#FFC9DD","#BFE8B5","#FFD8B0","#FFF0A0","#BDE6F5","#FFF0DC"]
bgs = "const BGS = %s;\nconst bgPag = (i: number, t: number) => `repeating-linear-gradient(135deg, ${BGS[i %% BGS.length]} 0px, ${BGS[i %% BGS.length]} 70px, rgba(255,255,255,.35) 70px, rgba(255,255,255,.35) 140px)`;\n" % json.dumps(BGS)
s = s.replace("const CREMA =", bgs + "const CREMA =", 1)
s = s.replace("background: `radial-gradient(ellipse at 50% 40%, #FFF8EA 0%, ${CREMA} 62%, #EBD9BC 100%)` }}>\n      <div style={{ position: \"absolute\", left: LEFT",
              "background: bgPag(i, t), backgroundPosition: `${(t * 90) % 140}px ${(t * 90) % 140}px` }}>\n      <div style={{ position: \"absolute\", left: LEFT")
# 3) giro de pagina casi instantaneo (corte seco)
s = s.replace("FLIP = 0.36", "FLIP = 0.08")
# 4) B-roll de video entre paginas y cierre: FINAL = clips 21.2-23.4 + portada
def sh(p, a, b, ss): 
    nm = "clip/" + g.ruta(p).stem[:24] + ".mp4"
    return '  { a: %s, b: %s, src: "%s", video: true, ss: %s, z: [1.1, 1.25], tr: "corte" },' % (a, b, nm, ss)
extra = [(CW,21.2,21.8,.5),(PL,21.8,22.4,.5),(CA,22.4,23.4,1)]
for p,a,b,ss in extra:
    d = g.AQUI / "work/R25/remotion/public" / ("clip/" + g.ruta(p).stem[:24] + ".mp4")
    if not d.exists():
        import subprocess
        subprocess.run([g.FFMPEG,"-v","error","-y","-i",str(g.ruta(p)),"-t","10","-an","-vf","crop=ih*9/16:ih,scale=1080:1920,fps=30","-c:v","libx264","-crf","20",str(d)],check=True)
s = s.replace("const FINAL: Shot[] = [\n", "const FINAL: Shot[] = [\n" + "\n".join(sh(*e) for e in extra) + "\n", 1)
s = re.sub(r'(\{ a: )21\.2(, b: [\d.]+, src: "foto/portada.jpg")', r"\g<1>23.4\2", s)
f.write_text(s, encoding="utf-8")
print("patch ok")
