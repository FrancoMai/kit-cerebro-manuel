// Piezas propias de anuncios de producto digital (se suman a lib.tsx y reel.tsx, que NO se tocan).
// Zonas seguras 9:16: texto entre y=220 y y=1590. Sin precio, sin testimonios, sin logos de terceros.
import React from "react";
import { AbsoluteFill, Audio, Img, OffthreadVideo, interpolate, staticFile } from "remotion";
import { C, TITLE, BODY } from "./theme";
import { useT, prog, pop } from "./lib";

// ---------- estructuras (fuente de verdad: nota de estructuras del cerebro) ----------
export type Tramo = { id: string; de: number; a: number };
export const PS: Tramo[] = [
  { id: "gancho", de: 0, a: 3 },
  { id: "agitacion", de: 3, a: 10 },
  { id: "solucion", de: 10, a: 25 },
  { id: "cta", de: 25, a: 35 },
];
export const PROSPECCION: Tramo[] = [
  { id: "gancho", de: 0, a: 8 },
  { id: "historia", de: 8, a: 25 },
  { id: "falla", de: 25, a: 38 },
  { id: "solucion", de: 38, a: 52 },
  { id: "cierre", de: 52, a: 60 },
];
export const tramoDe = (est: Tramo[], t: number) => est.find((x) => t >= x.de && t < x.a)?.id ?? est[est.length - 1].id;

// ---------- fuente de imagen: voz en off, o persona de IA (cam.mp4) ----------
/** voz: pista de locucion (public/voz.wav). video: persona de IA a pantalla completa (public/cam.mp4, trae su audio). */
export const Fuente: React.FC<{ modo: "voz" | "video" }> = ({ modo }) =>
  modo === "video" ? (
    <>
      <OffthreadVideo muted src={staticFile("cam.mp4")} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      <Audio src={staticFile("cam.mp4")} />
    </>
  ) : (
    <Audio src={staticFile("voz.wav")} />
  );

// ---------- vista previa REAL del PDF ----------
/**
 * Portada + paginas pasando. Imagenes PNG del PDF real en public/pdf/ (cover.png, p01.png, p02.png...).
 * Se generan con scripts/pdf_a_png.py. Nunca un mockup inventado.
 * pages = [{src, at}] (at = segundo en que entra esa pagina). Zona y 250-1180.
 */
export const PdfPreview: React.FC<{ from: number; to: number; cover?: string; pages: { src: string; at: number }[]; coverDur?: number }> = ({
  from,
  to,
  cover = "pdf/cover.png",
  pages,
  coverDur = 2.2,
}) => {
  const t = useT();
  if (t < from - 0.1 || t > to + 0.4) return null;
  const pin = pop(t, from, 0.55);
  const pout = prog(t, to, 0.35);
  const list = [{ src: cover, at: from }, ...pages];
  let idx = 0;
  list.forEach((p, i) => { if (t >= p.at) idx = i; });
  const W = 618, H = 930; // proporcion de pagina del PDF (1400x2109): sin franjas blancas a los costados
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 250, height: H, display: "flex", justifyContent: "center", opacity: Math.min(1, pin * 1.5) * (1 - pout) }}>
      <div style={{ position: "relative", width: W, height: H, transform: `scale(${0.82 + 0.18 * pin})` }}>
        {list.map((p, i) => {
          if (i > idx) return null;
          const enter = i === 0 ? 1 : prog(t, p.at, 0.45);
          // las paginas anteriores quedan debajo hasta que la nueva termina de entrar (sin parpadeo en blanco)
          return (
            <Img
              key={i}
              src={staticFile(p.src)}
              style={{
                position: "absolute", left: 0, top: 0, width: W, height: H, objectFit: "contain", borderRadius: 14,
                background: "#fff", boxShadow: "0 30px 80px rgba(0,0,0,.55), 0 0 0 2px rgba(255,255,255,.08)",
                opacity: Math.min(1, enter * 2),
                transform: `translateX(${(1 - enter) * 120}px) rotate(${(1 - enter) * 4}deg)`,
              }}
            />
          );
        })}
      </div>
    </div>
  );
};

// ---------- gancho: texto grande con la imagen del problema detras ----------
/** Imagen del problema a pantalla completa (public/img/...). Se desvanece al pasar a la agitacion. */
export const ImagenProblema: React.FC<{ from: number; to: number; src: string }> = ({ from, to, src }) => {
  const t = useT();
  if (t > to + 0.5) return null;
  const o = prog(t, from, 0.25) * (1 - prog(t, to, 0.45));
  const z = interpolate(t, [from, to], [1.04, 1.12], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ opacity: o }}>
      <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${z})` }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(11,10,16,.7) 0%, rgba(11,10,16,.25) 45%, rgba(11,10,16,.75) 100%)" }} />
    </AbsoluteFill>
  );
};

/** Frase-gancho grande centrada (<=12 palabras en problema-solucion). `mark` = palabra con marcador. */
export const Gancho: React.FC<{ from?: number; to: number; texto: string; mark?: string }> = ({ from = 0.1, to, texto, mark }) => {
  const t = useT();
  if (t > to + 0.4) return null;
  const o = prog(t, from, 0.3) * (1 - prog(t, to, 0.3));
  const m = prog(t, from + 0.45, 0.4);
  return (
    <AbsoluteFill style={{ opacity: o, justifyContent: "center", padding: "0 60px" }}>
      <div style={{ fontFamily: TITLE, fontWeight: 900, fontSize: 96, lineHeight: 1.06, letterSpacing: -2, textAlign: "center", color: C.text, textShadow: "0 8px 40px rgba(0,0,0,.7)" }}>
        {texto.split(" ").map((w, i) => {
          const isMark = mark && w.replace(/[.,¿?¡!]/g, "").toLowerCase() === mark.toLowerCase();
          return (
            <span key={i} style={{ position: "relative", display: "inline-block", margin: "0 12px", isolation: "isolate" }}>
              {isMark && <span style={{ position: "absolute", left: -10, right: -10, top: 12, bottom: 2, background: C.lime, borderRadius: 8, transformOrigin: "left", transform: `scaleX(${m}) skewX(-6deg)`, zIndex: 0 }} />}
              <span style={{ position: "relative", color: isMark && m > 0.5 ? C.bg : C.text }}>{w}</span>
            </span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// ---------- tarjeta de una idea (agitacion / razon de fondo) ----------
export const Idea: React.FC<{ from: number; to: number; chip: string; texto: string; color?: string }> = ({ from, to, chip, texto, color = C.violet }) => {
  const t = useT();
  if (t < from - 0.1 || t > to + 0.4) return null;
  const p = pop(t, from, 0.5);
  const out = prog(t, to, 0.3);
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 330, opacity: Math.min(1, p * 1.4) * (1 - out), transform: `translateY(${(1 - p) * 40}px)` }}>
      <div style={{ padding: "44px 48px", borderRadius: 36, background: C.card, border: `1.5px solid ${color}66`, boxShadow: `0 24px 70px rgba(0,0,0,.5), 0 0 50px ${color}22` }}>
        <div style={{ display: "inline-block", padding: "8px 22px", borderRadius: 99, background: `${color}26`, color, fontFamily: TITLE, fontWeight: 800, fontSize: 30, letterSpacing: 2, marginBottom: 24 }}>{chip.toUpperCase()}</div>
        <div style={{ fontFamily: TITLE, fontWeight: 900, fontSize: 74, lineHeight: 1.08, letterSpacing: -1.5, color: C.text }}>{texto}</div>
      </div>
    </div>
  );
};

// ---------- CTA: nombre del producto + que tocar. SIN precio, una sola accion ----------
export const CtaBoton: React.FC<{ from: number; producto: string; accion?: string; etiqueta?: string }> = ({ from, producto, accion = "Tocá el botón de abajo", etiqueta = "Conseguí" }) => {
  const t = useT();
  if (t < from - 0.1) return null;
  const p = prog(t, from, 0.5);
  const bp = pop(t, from + 0.3, 0.6);
  const bob = 14 * Math.sin((t - from) * 7);
  return (
    <AbsoluteFill style={{ opacity: p }}>
      <AbsoluteFill style={{ background: "rgba(11,10,16,.86)" }} />
      <div style={{ position: "absolute", top: 470, left: 60, right: 60, display: "flex", flexDirection: "column", alignItems: "center", gap: 38, textAlign: "center", transform: `translateY(${(1 - p) * 40}px)` }}>
        <div style={{ fontFamily: BODY, fontWeight: 600, fontSize: 54, color: C.muted }}>{etiqueta}</div>
        <div style={{ padding: "30px 56px", borderRadius: 36, background: C.lime, color: C.bg, fontFamily: TITLE, fontWeight: 900, fontSize: 92, lineHeight: 1.05, letterSpacing: -2, transform: `scale(${bp})`, boxShadow: `0 0 80px ${C.lime}66` }}>
          {producto}
        </div>
        <div style={{ fontFamily: TITLE, fontWeight: 800, fontSize: 60, color: C.text, opacity: prog(t, from + 0.7, 0.4) }}>{accion}</div>
        <div style={{ fontSize: 130, color: C.lime, transform: `translateY(${bob}px)`, opacity: prog(t, from + 0.9, 0.3) }}>↓</div>
      </div>
    </AbsoluteFill>
  );
};
