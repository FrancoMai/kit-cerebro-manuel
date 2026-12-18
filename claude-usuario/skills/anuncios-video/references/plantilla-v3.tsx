// Plantilla del molde (viene del anuncio 1 aprobado; la copia exacta de aquel es plantilla-v3-aprobada-anuncio1.tsx). Se edita SOLO el bloque CONFIG; sonidos, destellos y luces salen solos de los planos. Fotos y clips reales, recorrido real por el ebook, SFX del pack, voz Gemini. 0 USD.
import React from "react";
import { AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, staticFile, Easing } from "remotion";
import { TITLE } from "./theme";
import { DURATION, WORDS } from "./words";
import { useT, prog, pop } from "./lib";

const FPS = 30;
const CREMA = "#F7EEDD";
const AMARILLO = "#FFD400";
const ROJO = "#E5322B";
const easeOut = Easing.bezier(0.16, 1, 0.3, 1);

// ---------- tipos ----------
type Trans = "corte" | "whipL" | "whipR" | "zoom" | "giro";
type Shot = { a: number; b: number; src: string; video?: boolean; ss?: number; z?: [number, number]; org?: string; tr?: Trans; shake?: boolean };
type Marca = { x: number; y: number; w: number; h: number; at: number; tipo?: "circulo" | "raya" };
type Pag = { src: string; at: number; foco?: [number, number, number]; marca?: Marca; cap?: string; pip?: { src: string; at: number; lado?: "izq" | "der" } };
type S = { at: number; f: string; v?: number; dur?: number; ini?: number };
type Cartel = { a: number; b: number; txt: string; top?: number; size?: number; rojo?: boolean };

// ========== CONFIG DE ESTE ANUNCIO: los tiempos salen de la tabla de tiempos_voz.py ==========
export const CTA_SECONDS = 3.4; // Prospeccion: subir hasta llegar a 45 s en total
const GANCHO_FIN = 3.95; // fin de la pregunta: subtitulo enorme hasta aca
const LIBRO_INI = 8.04;  // entra el ebook (en Prospeccion, recien en la solucion)
const LIBRO_FIN = 26.72; // sale el ebook
const PRODUCTO_AT = 28.87; // cartel amarillo con el nombre del producto
const BUSCADOR = { at: 5.6, dur: 1.22, txt: "cómo calmar a mi perro con los cohetes", filas: [{ txt: "Abrazalo", at: 6.38 }, { txt: "Ignoralo", at: 6.55 }] }; // at: -99 si no va
const CALENDARIO_AT = 6.85; // calendario (dura 1,25 s); -99 si no va
const RELOJ = { at: -99, dur: 1.3, txt: "23:00" }; // reloj digital; at: -99 si no va
const CONTADOR: number[] = []; // segundos en que aparece cada numero, ej. [2.4,2.6,2.8,3,3.2]: cuenta 1 a N y dice "N PASOS"
const CARTELES: Cartel[] = []; // carteles grandes fuera del libro; texto dentro de y = 220 a 1590, sin pisar el subtitulo
// Textos fijos del molde: CAMBIAR en otro producto o idioma (el valor por defecto es el del anuncio 1). mes/dia = calendario (apagalo con CALENDARIO_AT = -99 si el avatar no tiene fecha limite)
const TEXTOS = { mes: "DIC", dia: "31", producto: "Ruidos sin pánico", cta: "Tocá el botón" };
const SFX_EXTRA: S[] = [{ at: 15.3, f: "riser3.mp3", v: 0.4 }]; // efectos propios; el resto sale solo
const INICIO: Shot[] = [
  { a: 0, b: 0.35, src: "clip/c43.mp4", video: true, ss: 1.5, z: [1.25, 1.35], tr: "corte", shake: true },
  { a: 0.35, b: 1.1, src: "foto/f154.jpg", z: [1.22, 1.32], org: "42% 38%", tr: "zoom" },
  { a: 1.1, b: 1.9, src: "foto/f119.jpg", z: [1.1, 1.28], org: "45% 60%", tr: "whipL" },
  { a: 1.9, b: 2.7, src: "foto/f78.jpg", z: [1.05, 1.2], org: "50% 50%", tr: "whipR" },
  { a: 2.7, b: 3.22, src: "foto/f185.jpg", z: [1.05, 1.18], tr: "zoom", shake: true },
  { a: 3.22, b: 3.95, src: "foto/f172.jpg", z: [1.25, 1.05], tr: "corte", shake: true },
  { a: 3.95, b: 5.55, src: "foto/f71.jpg", z: [1.02, 1.14], org: "55% 35%", tr: "giro" },
  { a: 5.55, b: 6.8, src: "foto/f92.jpg", z: [1.05, 1.18], org: "50% 58%", tr: "whipL" },
  { a: 6.8, b: 8.1, src: "foto/f105.jpg", z: [1.0, 1.28], org: "55% 40%", tr: "zoom" },
];
const FINAL: Shot[] = [
  { a: 26.72, b: 27.93, src: "foto/f178.jpg", z: [1.3, 1.05], tr: "zoom", shake: true },
  { a: 27.93, b: DURATION + 0.1, src: "clip/c36.mp4", video: true, ss: 1, z: [1.0, 1.12], tr: "whipR" },
];
// Paginas ENTERAS: marca en fracciones de la pagina, sobre lo que dice la voz. Sin repetir pagina.
const P: Pag[] = [
  { src: "page/p1.jpg", at: 8.04, foco: [0.5, 0.35, 1.1], cap: "La guía por dentro" },
  { src: "page/p3.jpg", at: 9.25, foco: [0.5, 0.45, 1.25], marca: { x: 0.08, y: 0.46, w: 0.88, h: 0.065, at: 9.6, tipo: "raya" } },
  { src: "page/p14.jpg", at: 10.15, foco: [0.45, 0.3, 1.2] },
  { src: "page/p25.jpg", at: 10.85, foco: [0.55, 0.7, 1.3], marca: { x: 0.02, y: 0.34, w: 0.96, h: 0.58, at: 11.25 }, cap: "La Escalera de Ruidos" },
  { src: "page/p16.jpg", at: 12.4, foco: [0.3, 0.75, 1.3], cap: "Paso 1: su refugio", pip: { src: "foto/f18.jpg", at: 12.65, lado: "der" } },
  { src: "page/p17.jpg", at: 13.3, foco: [0.5, 0.25, 1.25] },
  { src: "page/p20.jpg", at: 14.2, foco: [0.4, 0.8, 1.3], cap: "Paso 2: sonido bajito + premio", pip: { src: "foto/f123.jpg", at: 14.45, lado: "izq" } },
  { src: "page/p11.jpg", at: 15.1, foco: [0.75, 0.35, 1.35], marca: { x: 0.655, y: 0.2, w: 0.335, h: 0.42, at: 15.4 } },
  { src: "page/p27.jpg", at: 15.99, foco: [0.5, 0.65, 1.25], cap: "Sube de a poquito", marca: { x: 0.02, y: 0.35, w: 0.96, h: 0.41, at: 16.4 } },
  { src: "page/p14.jpg", at: 17.0, foco: [0.5, 0.65, 1.35] },
  { src: "bono/b1.jpg", at: 17.73, foco: [0.5, 0.4, 1.12], cap: "De regalo: planillas" },
  { src: "page/p42.jpg", at: 19.2, foco: [0.5, 0.55, 1.3], marca: { x: 0.03, y: 0.165, w: 0.94, h: 0.6, at: 19.55 } },
  { src: "bono/b2.jpg", at: 20.6, foco: [0.5, 0.45, 1.12], cap: "De regalo: checklist del refugio" },
  { src: "bono/b3.jpg", at: 22.2, foco: [0.5, 0.45, 1.12], cap: "De regalo: guía de refuerzo positivo" },
  { src: "page/p18.jpg", at: 23.4, foco: [0.5, 0.4, 1.2] },
  { src: "page/p31.jpg", at: 24.25, foco: [0.5, 0.75, 1.3], cap: "La noche del 31" },
  { src: "page/p35.jpg", at: 24.95, foco: [0.5, 0.35, 1.25], cap: "Cuando empieza el ruido" },
  { src: "page/p37.jpg", at: 25.6, foco: [0.5, 0.25, 1.2], cap: "Que no se escape", marca: { x: 0.08, y: 0.135, w: 0.84, h: 0.075, at: 25.8, tipo: "raya" } },
  { src: "page/p40.jpg", at: 26.2, foco: [0.5, 0.25, 1.15], cap: "Tormentas también" },
];
// ========== FIN DE CONFIG ==========

// ---------- planos de foto y video ----------
const Plano: React.FC<{ s: Shot }> = ({ s }) => {
  const t = useT();
  if (t < s.a - 0.02 || t > s.b + 0.3) return null;
  const u = Math.max(0, t - s.a);
  const p = Math.min(1, u / Math.max(0.1, s.b - s.a));
  const z = (s.z?.[0] ?? 1) + ((s.z?.[1] ?? 1.1) - (s.z?.[0] ?? 1)) * p;
  const e = interpolate(u, [0, 0.24], [0, 1], { extrapolateRight: "clamp", easing: easeOut });
  let tx = 0, zz = 1, rot = 0, blur = 0;
  if (s.tr === "whipL") { tx = (1 - e) * 1080; blur = (1 - e) * 36; }
  if (s.tr === "whipR") { tx = (e - 1) * 1080; blur = (1 - e) * 36; }
  if (s.tr === "zoom") { zz = 1.7 - 0.7 * e; blur = (1 - e) * 24; }
  if (s.tr === "giro") { rot = (1 - e) * -14; zz = 1.35 - 0.35 * e; blur = (1 - e) * 18; }
  const fuerza = s.shake ? Math.max(0, 1 - u / 0.7) : 0;
  const mano = 5; // pulso leve de camara en mano
  const jx = Math.sin(t * 2.3) * mano + Math.sin(t * 57) * 16 * fuerza;
  const jy = Math.cos(t * 1.9) * mano + Math.cos(t * 71) * 16 * fuerza;
  const media: React.CSSProperties = { width: "100%", height: "100%", objectFit: "cover", transform: `translate(${jx}px, ${jy}px) scale(${z})`, transformOrigin: s.org ?? "50% 50%" };
  return (
    <AbsoluteFill style={{ transform: `translateX(${tx}px) rotate(${rot}deg) scale(${zz})`, filter: `blur(${blur}px) brightness(1.06) saturate(1.1)`, overflow: "hidden" }}>
      {s.video ? (
        <Sequence from={Math.round(s.a * FPS)} durationInFrames={Math.ceil((s.b - s.a + 0.35) * FPS)}>
          <OffthreadVideo muted src={staticFile(s.src)} startFrom={Math.round((s.ss ?? 0) * FPS)} style={media} />
        </Sequence>
      ) : (
        <Img src={staticFile(s.src)} style={media} />
      )}
    </AbsoluteFill>
  );
};

// ---------- destello de luz (hecho aca: la carpeta Light Leaks del pack vino vacia) ----------
const Luz: React.FC<{ at: number; dur?: number; color?: string }> = ({ at, dur = 0.6, color = "255,150,60" }) => {
  const t = useT();
  const d = t - at;
  if (d < -0.1 || d > dur) return null;
  const o = 0.6 * Math.sin(Math.max(0, Math.min(1, (d + 0.1) / (dur + 0.1))) * Math.PI);
  const x = interpolate(d, [-0.1, dur], [-20, 120]);
  return <AbsoluteFill style={{ mixBlendMode: "screen", opacity: o, background: `radial-gradient(ellipse 70% 90% at ${x}% 45%, rgba(${color},.95) 0%, rgba(255,60,120,.5) 40%, rgba(0,0,0,0) 72%)` }} />;
};
const Blanco: React.FC<{ at: number; dur?: number; peak?: number }> = ({ at, dur = 0.16, peak = 0.85 }) => {
  const t = useT();
  const d = t - at;
  if (d < 0 || d > dur) return null;
  return <AbsoluteFill style={{ background: "#fff", opacity: peak * (1 - d / dur) }} />;
};

// ---------- recorrido real por el ebook ----------
const W = 800, H = 1205, TOP = 170, LEFT = 140, FLIP = 0.36;

const MarcaMano: React.FC<{ m: Marca }> = ({ m }) => {
  const t = useT();
  const p = prog(t, m.at, 0.45);
  if (t < m.at) return null;
  const x = m.x * W, y = m.y * H, w = m.w * W, h = m.h * H;
  const d = m.tipo === "raya"
    ? `M ${x} ${y + h} C ${x + w * 0.3} ${y + h + 10}, ${x + w * 0.7} ${y + h - 10}, ${x + w} ${y + h + 4}`
    : `M ${x + 20} ${y + 2} L ${x + w - 24} ${y - 3} Q ${x + w + 4} ${y} ${x + w + 2} ${y + 26} L ${x + w - 2} ${y + h - 24} Q ${x + w} ${y + h + 4} ${x + w - 26} ${y + h + 2} L ${x + 22} ${y + h - 2} Q ${x - 4} ${y + h} ${x - 2} ${y + h - 26} L ${x + 2} ${y + 22} Q ${x} ${y - 2} ${x + 26} ${y + 1}`;
  return (
    <svg width={W} height={H} style={{ position: "absolute", left: 0, top: 0 }}>
      <path d={d} fill="none" stroke={ROJO} strokeWidth={9} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} />
    </svg>
  );
};

const Hoja: React.FC<{ pag: Pag; hasta: number }> = ({ pag }) => {
  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden", background: "#fff", borderRadius: 10 }}>
      <div style={{ position: "absolute", inset: 0 }}>
        <Img src={staticFile(pag.src)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        {pag.marca && <MarcaMano m={pag.marca} />}
      </div>
    </div>
  );
};

const Polaroid: React.FC<{ p: NonNullable<Pag["pip"]>; hasta: number }> = ({ p, hasta }) => {
  const t = useT();
  if (t < p.at || t > hasta) return null;
  const e = pop(t, p.at, 0.4);
  const der = p.lado !== "izq";
  return (
    <div style={{ position: "absolute", top: 930, [der ? "right" : "left"]: 14, width: 240, padding: "10px 10px 32px", background: "#fff", boxShadow: "0 22px 50px rgba(70,40,10,.35)", transform: `rotate(${(der ? 5 : -5) * e}deg) scale(${e})` }}>
      <Img src={staticFile(p.src)} style={{ width: "100%", height: 280, objectFit: "cover" }} />
    </div>
  );
};

const Sticker: React.FC<{ texto: string; at: number; hasta: number }> = ({ texto, at, hasta }) => {
  const t = useT();
  if (t < at + 0.12 || t > hasta) return null;
  const e = pop(t, at + 0.12, 0.35);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 1392, display: "flex", justifyContent: "center" }}>
      <div style={{ padding: "16px 34px", background: AMARILLO, color: "#1a1a1a", fontFamily: TITLE, fontWeight: 900, fontSize: 46, letterSpacing: -1, borderRadius: 10, boxShadow: "0 12px 26px rgba(70,40,10,.3)", transform: `rotate(-2deg) scale(${e})` }}>{texto}</div>
    </div>
  );
};

const Libro: React.FC = () => {
  const t = useT();
  const fin = LIBRO_FIN + 0.03;
  if (t < LIBRO_INI - 0.04 || t > fin + 0.3) return null;
  const ent = pop(t, LIBRO_INI, 0.5);
  let i = 0;
  P.forEach((p, k) => { if (t >= p.at) i = k; });
  const hasta = (k: number) => (P[k + 1] ? P[k + 1].at : fin);
  const girando = i > 0 && t < P[i].at + FLIP;
  const g = girando ? interpolate(t, [P[i].at, P[i].at + FLIP], [0, 1], { easing: easeOut }) : 1;
  const flot = Math.sin(t * 1.4) * 4;
  const qq = Math.max(0, Math.min(1, (t - P[i].at) / Math.max(0.2, hasta(i) - P[i].at)));
  const empuje = 0.985 + 0.03 * qq;
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 40%, #FFF8EA 0%, ${CREMA} 62%, #EBD9BC 100%)` }}>
      <div style={{ position: "absolute", left: LEFT, top: TOP + flot, width: W, height: H, perspective: 2200, transform: `scale(${(0.72 + 0.28 * ent) * empuje}) rotate(${(1 - ent) * -8}deg)` }}>
        <div style={{ position: "absolute", inset: 0, borderRadius: 10, boxShadow: "0 34px 70px rgba(90,55,20,.38), 0 6px 14px rgba(90,55,20,.2)" }} />
        <Hoja pag={P[i]} hasta={hasta(i)} />
        {girando && (
          <div style={{ position: "absolute", inset: 0, transformOrigin: "0% 50%", transform: `rotateY(${-118 * g}deg)`, opacity: g > 0.85 ? (1 - g) / 0.15 : 1, boxShadow: `0 0 90px rgba(60,30,0,${0.5 * (1 - g)})` }}>
            <Hoja pag={P[i - 1]} hasta={P[i].at} />
          </div>
        )}
      </div>
      {P[i].pip && <Polaroid p={P[i].pip!} hasta={hasta(i)} />}
      {P[i].cap && <Sticker texto={P[i].cap!} at={P[i].at} hasta={hasta(i)} />}
    </AbsoluteFill>
  );
};

// ---------- elementos de los primeros 8 s ----------
const Buscador: React.FC = () => {
  const t = useT();
  if (t < BUSCADOR.at || t > BUSCADOR.at + BUSCADOR.dur) return null;
  const txt = BUSCADOR.txt;
  const n = Math.floor(interpolate(t, [BUSCADOR.at + 0.1, BUSCADOR.at + 0.75], [0, txt.length], { extrapolateRight: "clamp", extrapolateLeft: "clamp" }));
  const e = pop(t, BUSCADOR.at, 0.3);
  const fila = (s: string, at: number) => (t < at ? null : (
    <div style={{ marginTop: 12, padding: "12px 22px", background: "#fff", borderRadius: 14, fontFamily: TITLE, fontWeight: 800, fontSize: 42, color: "#333", transform: `scale(${pop(t, at, 0.25)})`, transformOrigin: "left", boxShadow: "0 8px 20px rgba(0,0,0,.2)" }}>
      <span style={{ color: ROJO }}>✕ </span>{s}
    </div>
  ));
  return (
    <div style={{ position: "absolute", left: 54, right: 54, top: 300, transform: `scale(${e})` }}>
      <div style={{ padding: "22px 30px", background: "#fff", borderRadius: 60, fontFamily: TITLE, fontWeight: 800, fontSize: 38, color: "#222", boxShadow: "0 14px 34px rgba(0,0,0,.28)", whiteSpace: "nowrap", overflow: "hidden" }}>
        🔍 {txt.slice(0, n)}<span style={{ opacity: Math.sin(t * 20) > 0 ? 1 : 0 }}>|</span>
      </div>
      {BUSCADOR.filas.map((f) => <React.Fragment key={f.txt}>{fila(f.txt, f.at)}</React.Fragment>)}
    </div>
  );
};

const Calendario: React.FC = () => {
  const t = useT();
  if (t < CALENDARIO_AT || t > CALENDARIO_AT + 1.25) return null;
  const e = pop(t, CALENDARIO_AT, 0.35);
  const tiemblo = interpolate(t, [CALENDARIO_AT + 0.55, CALENDARIO_AT + 1.19], [0, 9], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 340, top: 300, width: 400, borderRadius: 26, overflow: "hidden", background: "#fff", boxShadow: "0 24px 50px rgba(0,0,0,.35)", transform: `translate(${Math.sin(t * 60) * tiemblo}px, ${Math.cos(t * 70) * tiemblo}px) rotate(-4deg) scale(${e})` }}>
      <div style={{ background: ROJO, color: "#fff", textAlign: "center", fontFamily: TITLE, fontWeight: 900, fontSize: 58, padding: "10px 0" }}>{TEXTOS.mes}</div>
      <div style={{ color: "#1a1a1a", textAlign: "center", fontFamily: TITLE, fontWeight: 900, fontSize: 210, lineHeight: 1.1 }}>{TEXTOS.dia}</div>
    </div>
  );
};

const RelojPantalla: React.FC = () => {
  const t = useT();
  if (t < RELOJ.at || t > RELOJ.at + RELOJ.dur) return null;
  const e = pop(t, RELOJ.at, 0.35);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 330, display: "flex", justifyContent: "center" }}>
      <div style={{ padding: "18px 56px", background: "#111", color: Math.sin(t * 9) > -0.6 ? "#FF3B30" : "#7a1a14", borderRadius: 26, fontFamily: TITLE, fontWeight: 900, fontSize: 190, letterSpacing: 4, boxShadow: "0 24px 50px rgba(0,0,0,.45)", transform: `rotate(-3deg) scale(${e})` }}>{RELOJ.txt}</div>
    </div>
  );
};

const Contador: React.FC = () => {
  const t = useT();
  if (!CONTADOR.length || t < CONTADOR[0] || t > GANCHO_FIN + 0.1) return null;
  const n = CONTADOR.length;
  const finN = CONTADOR[n - 1];
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 300, textAlign: "center" }}>
      <div style={{ display: "flex", justifyContent: "center", gap: 18 }}>
        {CONTADOR.map((at, i) => (t < at ? <div key={i} style={{ width: 170, height: 170 }} /> : (
          <div key={i} style={{ width: 170, height: 170, lineHeight: "170px", borderRadius: 90, background: AMARILLO, color: "#111", fontFamily: TITLE, fontWeight: 900, fontSize: 118, boxShadow: "0 14px 30px rgba(0,0,0,.45)", transform: `translateY(${-i * 14}px) scale(${pop(t, at, 0.22)})` }}>{i + 1}</div>
        )))}
      </div>
      {t >= finN + 0.1 && <div style={{ marginTop: 6, fontFamily: TITLE, fontWeight: 900, fontSize: 130, color: "#fff", WebkitTextStroke: "14px #111", paintOrder: "stroke fill", transform: `scale(${pop(t, finN + 0.1, 0.25)})` }}>{n} PASOS</div>}
    </div>
  );
};

const Carteles: React.FC = () => {
  const t = useT();
  return (
    <>
      {CARTELES.filter((c) => t >= c.a && t <= c.b).map((c) => (
        <div key={c.txt} style={{ position: "absolute", left: 50, right: 50, top: c.top ?? 300, display: "flex", justifyContent: "center" }}>
          <div style={{ padding: "22px 40px", background: c.rojo ? ROJO : AMARILLO, color: c.rojo ? "#fff" : "#1a1a1a", textAlign: "center", fontFamily: TITLE, fontWeight: 900, fontSize: c.size ?? 92, lineHeight: 1.06, letterSpacing: -2, borderRadius: 14, boxShadow: "0 18px 40px rgba(0,0,0,.4)", transform: `rotate(-2deg) scale(${pop(t, c.a, 0.3)})` }}>{c.txt}</div>
        </div>
      ))}
    </>
  );
};

// ---------- cierre ----------
const ProductoFinal: React.FC = () => {
  const t = useT();
  if (t < PRODUCTO_AT || t > DURATION + 0.05) return null;
  const e = pop(t, PRODUCTO_AT, 0.4);
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 1230, display: "flex", justifyContent: "center" }}>
      <div style={{ padding: "22px 44px", background: AMARILLO, color: "#1a1a1a", fontFamily: TITLE, fontWeight: 900, fontSize: 88, letterSpacing: -2, borderRadius: 14, transform: `rotate(-2deg) scale(${e})`, boxShadow: "0 18px 40px rgba(0,0,0,.35)" }}>{TEXTOS.producto}</div>
    </div>
  );
};

const Cierre: React.FC = () => {
  const t = useT();
  if (t < DURATION) return null;
  const e = pop(t, DURATION, 0.5);
  const bob = Math.sin((t - DURATION) * 7) * 16;
  return (
    <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 40%, #FFF8EA 0%, ${CREMA} 65%, #EBD9BC 100%)` }}>
      <div style={{ position: "absolute", left: 245, top: 240, width: 590, height: 889, transform: `rotate(${-4 + Math.sin(t * 1.6) * 1.2}deg) scale(${e})`, boxShadow: "0 40px 80px rgba(90,55,20,.45)", borderRadius: 10, overflow: "hidden" }}>
        <Img src={staticFile("page/p1.jpg")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1190, textAlign: "center", fontFamily: TITLE, fontWeight: 900, fontSize: 92, letterSpacing: -2, color: "#1a1a1a", opacity: prog(t, DURATION + 0.25, 0.3) }}>{TEXTOS.cta}</div>
      <div style={{ position: "absolute", left: 0, right: 0, top: 1300, textAlign: "center", fontSize: 170, color: ROJO, fontWeight: 900, transform: `translateY(${bob}px)`, opacity: prog(t, DURATION + 0.4, 0.3) }}>↓</div>
    </AbsoluteFill>
  );
};

// ---------- subtitulos de reel: palabra activa en amarillo ----------
type Ch = { w: typeof WORDS; s: number; e: number };
const TROZOS: Ch[] = (() => {
  const out: Ch[] = []; let cur: typeof WORDS = [];
  WORDS.forEach((w, i) => {
    cur.push(w);
    const n = WORDS[i + 1];
    if (cur.length >= 3 || /[.?!:,]$/.test(w.w) || !n || n.s - w.e > 0.25) {
      out.push({ w: cur, s: cur[0].s, e: n ? Math.min(n.s, w.e + 0.3) : w.e + 0.4 }); cur = [];
    }
  });
  return out;
})();
const Subs: React.FC = () => {
  const t = useT();
  if (t >= DURATION) return null;
  const c = TROZOS.find((x) => t >= x.s && t < x.e);
  if (!c) return null;
  const gancho = t < GANCHO_FIN;
  const enLibro = t >= LIBRO_INI - 0.04 && t < LIBRO_FIN;
  const size = gancho ? 118 : enLibro ? 62 : 74;
  const base: React.CSSProperties = { fontFamily: TITLE, fontWeight: 900, fontSize: size, lineHeight: 1.04, letterSpacing: -1, WebkitTextStroke: `${gancho ? 16 : enLibro ? 8 : 12}px #111`, paintOrder: "stroke fill", textShadow: "0 6px 16px rgba(0,0,0,.35)" };
  const e = pop(t, c.s, 0.18);
  return (
    <div style={{ position: "absolute", left: 40, right: 40, top: gancho ? 880 : 960, display: "flex", flexWrap: "wrap", justifyContent: "center", gap: gancho ? "0 44px" : "0 30px", transform: `scale(${0.88 + 0.12 * e})` }}>
      {c.w.map((w, i) => {
        const act = t >= w.s && t < (c.w[i + 1]?.s ?? c.e);
        return <span key={i} style={{ ...base, color: act ? AMARILLO : "#fff", display: "inline-block", transform: `scale(${act ? 1.08 : 1})`, textTransform: gancho ? "uppercase" : "none" }}>{w.w.replace(/[.,:;]$/, "")}</span>;
      })}
    </div>
  );
};

// ---------- sonido del pack ----------
const hoja = (at: number): S => ({ at: at - 0.05, f: "paper-suave.wav", v: 0.12, dur: 0.6 });
const WHOOSH: Record<string, S> = { whipL: { at: 0, f: "w1.wav", v: 0.5 }, whipR: { at: 0, f: "w4.wav", v: 0.5 }, zoom: { at: 0, f: "w3.wav", v: 0.5 }, giro: { at: 0, f: "w5.wav", v: 0.45 } };
const PLANOS = [...INICIO, ...FINAL];
const PLANOS_RESTO = PLANOS.slice(1).filter((x) => Math.abs(x.a - LIBRO_FIN) > 0.02);
const BONOS = P.filter((p) => p.src.startsWith("bono/"));
const SHUTTERS = ["shutter1.mp3", "shutter2.mp3", "shutter3.mp3"];
const SFX: S[] = [
  { at: 0, f: "hit2.mp3", v: 0.75 },
  ...PLANOS_RESTO.filter((x) => x.tr && WHOOSH[x.tr]).map((x): S => ({ ...WHOOSH[x.tr!], at: x.a - 0.02 })),
  ...PLANOS_RESTO.filter((x) => x.shake).map((x): S => ({ at: x.a, f: "hit1.mp3", v: 0.45 })),
  ...(BUSCADOR.at > 0 ? [{ at: BUSCADOR.at + 0.1, f: "typing.mp3", v: 0.5, dur: 0.7 }, { at: BUSCADOR.at + 0.78, f: "beeps.mp3", v: 0.3, dur: 0.35 }] : []),
  ...(CALENDARIO_AT > 0 ? [{ at: CALENDARIO_AT, f: "shutter2.mp3", v: 0.6 }] : []),
  ...(RELOJ.at > 0 ? [{ at: RELOJ.at, f: "beeps.mp3", v: 0.35, dur: 0.5 }] : []),
  ...CONTADOR.map((at): S => ({ at, f: "shutter3.mp3", v: 0.6 })),
  ...CARTELES.map((c): S => ({ at: c.a, f: "shutter2.mp3", v: 0.55 })),
  { at: LIBRO_INI - 1.97, f: "riser4.mp3", v: 0.7 },
  { at: LIBRO_INI, f: "hit2.mp3", v: 0.8 }, { at: LIBRO_INI, f: "shutter1.mp3", v: 0.6 },
  ...P.slice(1).map((p) => hoja(p.at)),
  ...P.filter((p) => p.marca).map((p): S => ({ at: p.marca!.at, f: "marker-suave.wav", v: 0.12, dur: 0.6 })),
  ...P.filter((p) => p.pip).map((p): S => ({ at: p.pip!.at, f: "shutter3.mp3", v: 0.7 })),
  ...BONOS.map((p, i): S => ({ at: p.at + 0.05, f: SHUTTERS[i % 3], v: 0.6 })),
  ...(BONOS.length ? [{ at: BONOS[0].at, f: "w3.wav", v: 0.5 }] : []),
  { at: LIBRO_FIN, f: "hit1.mp3", v: 0.6 }, { at: PRODUCTO_AT, f: "shutter2.mp3", v: 0.6 },
  { at: DURATION - 1.7, f: "riser3.mp3", v: 0.5 }, { at: DURATION, f: "hit1.mp3", v: 0.7 }, { at: DURATION + 0.5, f: "beeps.mp3", v: 0.25, dur: 0.5 },
  ...SFX_EXTRA,
];
const Sonidos: React.FC = () => (
  <>
    {SFX.map((s, i) => (
      <Sequence key={i} from={Math.max(0, Math.round(s.at * FPS))} durationInFrames={Math.round((s.dur ?? 3.6) * FPS)}>
        <Audio src={staticFile(`s/${s.f}`)} volume={(s.v ?? 0.5) * 0.8} startFrom={Math.round((s.ini ?? 0) * FPS)} />
      </Sequence>
    ))}
  </>
);

export const Main: React.FC = () => (
  <AbsoluteFill style={{ background: CREMA }}>
    <Audio src={staticFile("voz.wav")} />
    <Audio src={staticFile("mix.wav")} volume={0.5} />
    <Sonidos />
    {INICIO.map((s, i) => <Plano key={i} s={s} />)}
    <Buscador />
    <Calendario />
    <RelojPantalla />
    <Contador />
    <Carteles />
    <Libro />
    {FINAL.map((s, i) => <Plano key={i} s={s} />)}
    <ProductoFinal />
    <Cierre />
    <Blanco at={0} dur={0.12} />
    {PLANOS.slice(1).filter((x) => x.shake).map((x) => <Blanco key={x.a} at={x.a} dur={0.14} />)}
    <Blanco at={INICIO[1].a} dur={0.1} peak={0.6} />
    <Blanco at={LIBRO_INI} dur={0.3} peak={0.9} />
    <Blanco at={LIBRO_FIN} dur={0.16} />
    {PLANOS.filter((x) => x.tr === "giro").map((x) => <Luz key={x.a} at={x.a} />)}
    {P.filter((p) => p.pip || p.src.startsWith("bono/")).map((p, i) => <Luz key={p.at} at={p.at} color={i % 2 ? "255,190,90" : undefined} />)}
    {FINAL.length > 1 && <Luz at={FINAL[1].a} />}
    <Subs />
  </AbsoluteFill>
);
