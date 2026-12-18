// EJEMPLO Prospección (45-60 s): copiar sobre template-anuncio/src/video.tsx. Textos = marcadores.
import React from "react";
import { AbsoluteFill } from "remotion";
import { C } from "./theme";
import { DURATION } from "./words";
import { Background, Sfx, Sounds } from "./lib";
import { SubsV } from "./reel";
import { CtaBoton, Fuente, Gancho, Idea, ImagenProblema, PdfPreview } from "./anuncio";

export const CTA_SECONDS = 3.4;
const MODO: "voz" | "video" = "voz";
const PRODUCTO = "NOMBRE DEL PRODUCTO";
const KEYWORDS = ["palabra", "clave"];

const SFX: Sfx[] = [
  { at: 0.1, f: "whoosh", v: 0.6 }, { at: 8.0, f: "whoosh" }, { at: 25.0, f: "whoosh" }, { at: 25.4, f: "boom", v: 0.5 },
  { at: 38.0, f: "whoosh" }, { at: 40.0, f: "pop" }, { at: 43.0, f: "pop" },
  { at: DURATION, f: "whoosh" }, { at: DURATION + 0.4, f: "ding" },
];

export const Main: React.FC = () => (
  <AbsoluteFill style={{ background: C.bg }}>
    <Background />
    <Fuente modo={MODO} />
    {/* 0-8 s GANCHO provocador (creencia equivocada / confesión / mito). Sin nombrar el producto */}
    <ImagenProblema from={0} to={8.0} src="img/gancho.jpg" />
    <Gancho to={7.8} texto="Creencia equivocada del nicho dicha de frente" mark="equivocada" />
    {/* 8-25 s HISTORIA: intento fallido. El producto NO aparece. Caso típico, sin cifras ni resultados personales */}
    {/* (la voz lleva la historia; imágenes de apoyo opcionales en public/img/) */}
    {/* 25-38 s POR QUÉ LO NORMAL FALLA: una sola razón, con nombre */}
    <Idea from={25.2} to={37.8} chip="Por qué falla" texto="Te dan teoría, no el paso hecho" color="#FF6B6B" />
    {/* 38-52 s SOLUCIÓN CON NOMBRE: método nombrado + PDF real */}
    <PdfPreview from={38.0} to={51.8} pages={[{ src: "pdf/p01.png", at: 41.0 }, { src: "pdf/p02.png", at: 44.5 }, { src: "pdf/p03.png", at: 48.0 }]} />
    {/* 52-60 s CIERRE: duda común en voz + garantía REAL + CTA. Cero testimonios */}
    <SubsV keywords={KEYWORDS} hide={[[DURATION, 999]]} yAt={() => 1480} />
    <CtaBoton from={DURATION} producto={PRODUCTO} />
    <Sounds list={SFX} />
  </AbsoluteFill>
);
