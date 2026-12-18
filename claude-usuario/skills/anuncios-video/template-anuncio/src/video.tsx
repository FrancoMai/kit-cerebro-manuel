// ÚNICO archivo que se edita por video. Tiempos en segundos (ver words.ts). EJEMPLO: Problema → Solución.
// Para Prospección copiar references/ejemplo-prospeccion.tsx. Los textos de abajo son marcadores: reemplazar.
import React from "react";
import { AbsoluteFill } from "remotion";
import { C } from "./theme";
import { DURATION } from "./words";
import { Background, Sfx, Sounds } from "./lib";
import { SubsV } from "./reel";
import { CtaBoton, Fuente, Gancho, Idea, ImagenProblema, PdfPreview } from "./anuncio";

export const CTA_SECONDS = 3.4; // el CTA se suma después del habla
const MODO: "voz" | "video" = "voz"; // "video" = persona de IA en public/cam.mp4
const PRODUCTO = "NOMBRE DEL PRODUCTO"; // igual que portada y landing
const KEYWORDS = ["palabra", "clave"]; // 1-2 por frase

const SFX: Sfx[] = [
  { at: 0.1, f: "whoosh", v: 0.6 },
  { at: 3.0, f: "whoosh" }, { at: 3.4, f: "pop" },
  { at: 10.0, f: "whoosh" }, { at: 12.5, f: "pop" }, { at: 15.0, f: "pop" },
  { at: DURATION, f: "whoosh" }, { at: DURATION + 0.4, f: "ding" },
];

export const Main: React.FC = () => (
  <AbsoluteFill style={{ background: C.bg }}>
    <Background />
    <Fuente modo={MODO} />
    {/* 0-3 s GANCHO: dolor en <=12 palabras. NUNCA el producto en el primer cuadro */}
    <ImagenProblema from={0} to={3.0} src="img/problema.jpg" />
    <Gancho to={2.9} texto="Frase del dolor en doce palabras o menos" mark="dolor" />
    {/* 3-10 s AGITACIÓN: una sola idea */}
    <Idea from={3.1} to={9.8} chip="No es tu culpa" texto="Nadie te lo dio ordenado" />
    {/* 10-25 s SOLUCIÓN EN ACCIÓN: PDF real, portada + 2-3 páginas; bonos recién después del s 15 */}
    <PdfPreview
      from={10.0}
      to={24.8}
      pages={[
        { src: "pdf/p01.png", at: 12.5 },
        { src: "pdf/p02.png", at: 15.0 },
        { src: "pdf/p03.png", at: 18.0 },
      ]}
    />
    {/* 25-35 s ESTADO DESEADO + CTA: nombre del producto, qué tocar, sin precio */}
    <SubsV keywords={KEYWORDS} hide={[[DURATION, 999]]} yAt={() => 1000} />
    <CtaBoton from={DURATION} producto={PRODUCTO} />
    <Sounds list={SFX} />
  </AbsoluteFill>
);
