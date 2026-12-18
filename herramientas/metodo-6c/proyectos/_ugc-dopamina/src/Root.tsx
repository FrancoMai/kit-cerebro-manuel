// Capa de edicion "dopaminica" sobre la cara que habla del metodo 6C.
// Cortes con zoom, insertos, mazos animados, carta que se da vuelta, banners, sello, timer,
// subtitulo de una palabra con clave en color, CTA con flechas y efectos de sonido.
import {
  AbsoluteFill, Audio, Composition, Img, OffthreadVideo, Sequence, interpolate, spring,
  staticFile, useCurrentFrame, useVideoConfig,
} from 'remotion';
import {loadFont as montserrat} from '@remotion/google-fonts/Montserrat';
import {loadFont as cormorant} from '@remotion/google-fonts/CormorantGaramond';
import {loadFont as cinzel} from '@remotion/google-fonts/Cinzel';
import {loadFont as playfair} from '@remotion/google-fonts/PlayfairDisplay';
import {loadFont as crimson} from '@remotion/google-fonts/CrimsonPro';
import React from 'react';

const {fontFamily: MONT} = montserrat('normal', {weights: ['800', '900'], subsets: ['latin', 'latin-ext']});
const {fontFamily: CORM} = cormorant('normal', {weights: ['600', '700'], subsets: ['latin', 'latin-ext']});
const {fontFamily: CINZ} = cinzel('normal', {weights: ['600', '700'], subsets: ['latin', 'latin-ext']});
const {fontFamily: PLAY} = playfair('normal', {weights: ['700', '800'], subsets: ['latin', 'latin-ext']});
const {fontFamily: CRIM} = crimson('normal', {weights: ['400', '500'], subsets: ['latin', 'latin-ext']});

const ORO = '#C9A86A';
const AMARILLO = '#FFE14D';

type Seg = {src: string; desde: number; ini: number; fin: number};
type Zoom = {ini: number; fin: number; escala: number; ox: number; oy: number};
type Palabra = {w: string; ini: number; fin: number; clave?: boolean; emoji?: string};
type Insert =
  | {tipo: 'imagen'; src: string; ini: number; fin: number; modo?: 'cover' | 'blur'; foco?: [number, number]; sticker?: string}
  | {tipo: 'mazos'; ini: number; fin: number; nombres: string[]; tiempos: number[]; titulo?: string}
  | {tipo: 'carta'; ini: number; fin: number; etiqueta: string; lineas: string[]; tiempo: string; marca: string}
  | {tipo: 'cartaReal'; ini: number; fin: number; marca: string; numero: string; icono: 'gota' | 'gotaLlena' | 'corazon'; titulo: string; texto: string; pie: string}
  | {tipo: 'mazosReal'; ini: number; fin: number; nombres: string[]; tiempos: number[]; paquete: string; marca: string; iconos: ('gota' | 'gotaLlena' | 'corazon')[]};
type Banner = {texto: string; ini: number; fin: number};
type Props = {
  duracion: number; segmentos: Seg[]; zooms: Zoom[]; palabras: Palabra[]; inserts: Insert[];
  banners: Banner[]; badge?: {texto: string; ini: number; fin: number};
  cta?: {linea1: string; linea2: string; ini: number; fin: number};
  recordatorio?: {texto: string; ini: number; fin: number};
  timer?: {ini: number; fin: number; desde: number; etiqueta: string};
  sfx: {src: string; t: number; vol?: number}[]; flashes: number[]; sacudidas?: number[]; voz: {src: string; desde: number; ini: number; fin: number}[];
};

const enRango = (t: number, a: number, b: number) => t >= a && t < b;

// ---------- cara que habla: segmentos + zoom de corte duro ----------
const Cara: React.FC<{segmentos: Seg[]; zooms: Zoom[]; shakeEn: number[]}> = ({segmentos, zooms, shakeEn}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const z = zooms.find((zz) => enRango(t, zz.ini, zz.fin));
  const escala = z ? z.escala : 1;
  const ox = z ? z.ox : 50;
  const oy = z ? z.oy : 32;
  // sacudida corta despues de cada flash
  let dx = 0, dy = 0;
  for (const s of shakeEn) {
    const k = t - s;
    if (k >= 0 && k < 0.25) {
      const a = (1 - k / 0.25) * 14;
      dx = Math.sin(k * 90) * a; dy = Math.cos(k * 70) * a;
    }
  }
  return (
    <AbsoluteFill style={{transform: `translate(${dx}px, ${dy}px) scale(${escala})`, transformOrigin: `${ox}% ${oy}%`}}>
      {segmentos.map((s, i) => (
        <Sequence key={i} from={Math.round(s.ini * fps)} durationInFrames={Math.max(1, Math.round((s.fin - s.ini) * fps))}>
          <OffthreadVideo src={staticFile(s.src)} startFrom={Math.round(s.desde * fps)} muted
            style={{width: '100%', height: '100%', objectFit: 'cover'}} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

// ---------- insertos ----------
const InsertImagen: React.FC<{ins: Extract<Insert, {tipo: 'imagen'}>}> = ({ins}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const dur = (ins.fin - ins.ini) * fps;
  const kb = interpolate(f, [0, dur], [1.08, 1.22]);
  const entra = spring({frame: f, fps, config: {damping: 14, mass: 0.6}});
  const [fx, fy] = ins.foco || [50, 50];
  const img = (
    <Img src={staticFile(ins.src)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: `${fx}% ${fy}%`,
      transform: `scale(${kb})`, transformOrigin: `${fx}% ${fy}%`}} />
  );
  return (
    <AbsoluteFill style={{background: 'black'}}>
      {ins.modo === 'blur' ? (
        <>
          <AbsoluteFill style={{filter: 'blur(40px) brightness(0.6)', transform: 'scale(1.2)'}}>
            <Img src={staticFile(ins.src)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
          </AbsoluteFill>
          <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
            <div style={{width: '100%', aspectRatio: '3 / 2', overflow: 'hidden', transform: `scale(${0.9 + 0.1 * entra})`,
              boxShadow: '0 30px 80px rgba(0,0,0,0.6)'}}>
              <Img src={staticFile(ins.src)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${kb})`}} />
            </div>
          </AbsoluteFill>
        </>
      ) : img}
      {ins.sticker ? (
        <div style={{position: 'absolute', ...(ins.modo === 'blur' ? {right: 70, top: '27%'} : {left: 50, top: '66%'}), fontSize: 150,
          transform: `scale(${entra}) rotate(${-12 + 12 * entra}deg)`}}>
          {ins.sticker}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

const Carta: React.FC<{ancho: number; children?: React.ReactNode; dorso?: boolean}> = ({ancho, children, dorso}) => (
  <div style={{width: ancho, height: ancho * 1.5, borderRadius: ancho * 0.07, background: 'linear-gradient(160deg,#1b1b1b,#070707)',
    boxShadow: '0 30px 70px rgba(0,0,0,0.75)', position: 'relative', overflow: 'hidden'}}>
    <div style={{position: 'absolute', inset: ancho * 0.045, border: `${Math.max(2, ancho * 0.008)}px solid ${ORO}`, borderRadius: ancho * 0.04}} />
    <div style={{position: 'absolute', inset: ancho * 0.07, border: `1px solid ${ORO}`, borderRadius: ancho * 0.03, opacity: 0.7}} />
    {dorso ? (
      <div style={{position: 'absolute', inset: 0, display: 'flex', justifyContent: 'center', alignItems: 'center',
        color: ORO, fontSize: ancho * 0.3, fontFamily: CINZ}}>&#10022;</div>
    ) : children}
  </div>
);

const InsertMazos: React.FC<{ins: Extract<Insert, {tipo: 'mazos'}>; t0: number}> = ({ins, t0}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const giros = [-14, 0, 14];
  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 45%, #3a0d0d 0%, #120404 55%, #000 100%)', justifyContent: 'center', alignItems: 'center'}}>
      {ins.titulo ? (
        <div style={{position: 'absolute', top: '17%', width: '100%', textAlign: 'center', fontFamily: CINZ, fontWeight: 700, fontSize: 64,
          color: ORO, letterSpacing: 4, opacity: interpolate(f, [0, 8], [0, 1], {extrapolateRight: 'clamp'})}}>{ins.titulo}</div>
      ) : null}
      <div style={{position: 'relative', width: 900, height: 700, marginTop: 80}}>
        {ins.nombres.map((n, i) => {
          const ti = Math.max(0, (ins.tiempos[i] - t0) * fps - 3);
          const s = spring({frame: f - ti, fps, config: {damping: 12, mass: 0.7}});
          return (
            <div key={i} style={{position: 'absolute', left: 300 + (i - 1) * 250, top: 40, transformOrigin: '50% 120%',
              transform: `translateY(${(1 - s) * 900}px) rotate(${giros[i] * s}deg)`, opacity: s > 0.01 ? 1 : 0}}>
              <Carta ancho={300}>
                <div style={{position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', gap: 18}}>
                  <div style={{color: ORO, fontSize: 64, fontFamily: CINZ}}>&#10022;</div>
                  <div style={{color: '#F2EEE6', fontFamily: CINZ, fontWeight: 700, fontSize: n.length > 9 ? 32 : 38, letterSpacing: 2}}>{n}</div>
                  <div style={{color: ORO, fontFamily: CINZ, fontSize: 22, letterSpacing: 3}}>DECK {i + 1}</div>
                </div>
              </Carta>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

const InsertCarta: React.FC<{ins: Extract<Insert, {tipo: 'carta'}>}> = ({ins}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const giro = interpolate(spring({frame: f - 4, fps, config: {damping: 15}}), [0, 1], [180, 0]);
  const entra = spring({frame: f, fps, config: {damping: 13}});
  const frente = giro < 90;
  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 45%, #3a0d0d 0%, #120404 55%, #000 100%)', justifyContent: 'center', alignItems: 'center'}}>
      <div style={{transform: `perspective(1600px) translateY(${(1 - entra) * 600}px) rotateY(${giro}deg) scale(${0.85 + 0.15 * entra})`}}>
        <div style={{transform: frente ? 'none' : 'rotateY(180deg)'}}>
          <Carta ancho={640} dorso={!frente}>
            <div style={{position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', padding: '90px 70px', boxSizing: 'border-box'}}>
              <div style={{color: ORO, fontSize: 48, fontFamily: CINZ}}>&#10022;</div>
              <div style={{color: ORO, fontFamily: CINZ, fontWeight: 600, fontSize: 26, letterSpacing: 4, marginTop: 10}}>{ins.etiqueta}</div>
              <div style={{flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 8}}>
                {ins.lineas.map((l, i) => (
                  <div key={i} style={{color: '#F2EEE6', fontFamily: CORM, fontWeight: 700, fontSize: 62, textAlign: 'center', lineHeight: 1.12}}>{l}</div>
                ))}
              </div>
              <div style={{width: 220, height: 2, background: ORO, marginBottom: 26}} />
              <div style={{color: ORO, fontFamily: CINZ, fontWeight: 700, fontSize: 64}}>{ins.tiempo}</div>
              <div style={{color: ORO, fontFamily: CINZ, fontSize: 24, letterSpacing: 5, marginTop: 26}}>{ins.marca}</div>
            </div>
          </Carta>
        </div>
      </div>
    </AbsoluteFill>
  );
};


// ---------- cartas con el diseno real del mazo (bordo, filetes dorados, icono, Playfair + Crimson) ----------
const ORO_R = '#D4B06A';
const FONDO_R = 'radial-gradient(ellipse at 50% 38%, #6E1630 0%, #4A0E22 55%, #2C0814 100%)';
const Icono: React.FC<{tipo: 'gota' | 'gotaLlena' | 'corazon'; tam: number; opac?: number}> = ({tipo, tam, opac = 1}) => (
  <svg width={tam} height={tam} viewBox="0 0 100 100" style={{opacity: opac}}>
    <circle cx="50" cy="50" r="46" fill="none" stroke={ORO_R} strokeWidth="3" />
    <circle cx="50" cy="50" r="39" fill="none" stroke={ORO_R} strokeWidth="1.2" />
    {Array.from({length: 8}, (_, k) => {
      const a = (k * Math.PI) / 4;
      return <circle key={k} cx={50 + 42.5 * Math.cos(a)} cy={50 + 42.5 * Math.sin(a)} r="1.8" fill={ORO_R} />;
    })}
    {tipo === 'corazon' ? (
      <path d="M50 70 C 30 56, 28 40, 40 36 C 46 34, 50 40, 50 43 C 50 40, 54 34, 60 36 C 72 40, 70 56, 50 70 Z" fill="none" stroke={ORO_R} strokeWidth="3" />
    ) : (
      <path d="M50 24 C 56 36, 66 46, 66 56 C 66 66, 59 73, 50 73 C 41 73, 34 66, 34 56 C 34 46, 44 36, 50 24 Z"
        fill={tipo === 'gotaLlena' ? ORO_R : 'none'} stroke={ORO_R} strokeWidth="3" />
    )}
  </svg>
);
const MarcoReal: React.FC<{ancho: number; children?: React.ReactNode}> = ({ancho, children}) => {
  const k = ancho / 1000;
  const esquina = (rot: number, pos: React.CSSProperties) => (
    <svg width={90 * k} height={90 * k} viewBox="0 0 90 90" style={{position: 'absolute', ...pos, transform: `rotate(${rot}deg)`}}>
      <path d="M8 60 C 8 30, 30 8, 60 8" fill="none" stroke={ORO_R} strokeWidth="2.2" />
      <path d="M18 60 C 18 36, 36 18, 60 18" fill="none" stroke={ORO_R} strokeWidth="1.4" />
      <circle cx="60" cy="8" r="2.5" fill={ORO_R} /><circle cx="8" cy="60" r="2.5" fill={ORO_R} />
    </svg>
  );
  return (
    <div style={{width: ancho, height: ancho * 1.5, borderRadius: 36 * k, background: FONDO_R, position: 'relative', overflow: 'hidden',
      boxShadow: '0 40px 90px rgba(0,0,0,0.7), 0 0 0 1px rgba(212,176,106,0.25)'}}>
      <div style={{position: 'absolute', inset: 28 * k, border: `${3 * k}px solid ${ORO_R}`, borderRadius: 26 * k}} />
      <div style={{position: 'absolute', inset: 44 * k, border: `${1.4 * k}px solid ${ORO_R}`, borderRadius: 16 * k, opacity: 0.8}} />
      {esquina(0, {left: 40 * k, top: 40 * k})}{esquina(90, {right: 40 * k, top: 40 * k})}
      {esquina(270, {left: 40 * k, bottom: 40 * k})}{esquina(180, {right: 40 * k, bottom: 40 * k})}
      {children}
    </div>
  );
};
const CaraCarta: React.FC<{ancho: number; ins: Extract<Insert, {tipo: 'cartaReal'}>}> = ({ancho, ins}) => {
  const k = ancho / 1000;
  return (
    <MarcoReal ancho={ancho}>
      <div style={{position: 'absolute', top: 96 * k, width: '100%', textAlign: 'center', color: ORO_R, fontFamily: CRIM, fontSize: 26 * k, letterSpacing: 11 * k}}>{ins.marca}</div>
      <div style={{position: 'absolute', top: 96 * k, right: 100 * k, color: ORO_R, fontFamily: CRIM, fontSize: 28 * k, letterSpacing: 3 * k}}>{ins.numero}</div>
      <div style={{position: 'absolute', top: 160 * k, width: '100%', display: 'flex', justifyContent: 'center'}}><Icono tipo={ins.icono} tam={150 * k} /></div>
      <div style={{position: 'absolute', top: 330 * k, left: 70 * k, right: 70 * k, textAlign: 'center', color: ORO_R, fontFamily: PLAY, fontWeight: 700,
        fontSize: (ins.titulo.length > 22 ? 46 : 54) * k, lineHeight: 1.1}}>{ins.titulo}</div>
      <div style={{position: 'absolute', top: (ins.titulo.length > 22 ? 470 : 420) * k, width: '100%', display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 14 * k}}>
        <div style={{width: 90 * k, height: 1.5 * k, background: ORO_R}} /><div style={{color: ORO_R, fontSize: 26 * k}}>&#10070;</div><div style={{width: 90 * k, height: 1.5 * k, background: ORO_R}} />
      </div>
      <div style={{position: 'absolute', top: 640 * k, width: '100%', display: 'flex', justifyContent: 'center'}}><Icono tipo={ins.icono} tam={200 * k} opac={0.07} /></div>
      <div style={{position: 'absolute', top: 560 * k, bottom: 300 * k, left: 95 * k, right: 95 * k, display: 'flex', alignItems: 'center', justifyContent: 'center',
        textAlign: 'center', color: '#F4E9DD', fontFamily: CRIM, fontWeight: 500, fontSize: (ins.texto.length > 170 ? 40 : 46) * k, lineHeight: 1.32}}>{ins.texto}</div>
      <div style={{position: 'absolute', bottom: 96 * k, width: '100%', display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 22 * k}}>
        <div style={{width: 70 * k, height: 1.5 * k, background: ORO_R}} />
        <div style={{color: ORO_R, fontFamily: CRIM, fontWeight: 500, fontSize: (ins.pie.length > 26 ? 21 : 25) * k, letterSpacing: (ins.pie.length > 26 ? 5 : 8) * k, whiteSpace: 'nowrap'}}>{ins.pie}</div>
        <div style={{width: 70 * k, height: 1.5 * k, background: ORO_R}} />
      </div>
    </MarcoReal>
  );
};
const DorsoCarta: React.FC<{ancho: number}> = ({ancho}) => (
  <MarcoReal ancho={ancho}>
    <div style={{position: 'absolute', inset: 0, display: 'flex', justifyContent: 'center', alignItems: 'center'}}><Icono tipo="gotaLlena" tam={ancho * 0.3} /></div>
  </MarcoReal>
);
const FondoTerciopelo: React.FC<{children: React.ReactNode}> = ({children}) => (
  <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 42%, #2a0910 0%, #12040a 60%, #050103 100%)', justifyContent: 'center', alignItems: 'center'}}>
    {children}
  </AbsoluteFill>
);
const InsertCartaReal: React.FC<{ins: Extract<Insert, {tipo: 'cartaReal'}>}> = ({ins}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const dur = (ins.fin - ins.ini) * fps;
  const entra = spring({frame: f, fps, config: {damping: 14}});
  const giro = interpolate(spring({frame: f - 5, fps, config: {damping: 16}}), [0, 1], [180, 0]);
  const empuje = interpolate(f, [0, dur], [0.95, 1.04]);
  const brillo = interpolate(f, [12, 34], [-60, 160], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const frente = giro < 90;
  return (
    <FondoTerciopelo>
      <div style={{transform: `perspective(1800px) translateY(${(1 - entra) * 700}px) rotateY(${giro}deg) rotateZ(${(1 - entra) * -8}deg) scale(${empuje})`}}>
        <div style={{transform: frente ? 'none' : 'rotateY(180deg)', position: 'relative'}}>
          {frente ? <CaraCarta ancho={920} ins={ins} /> : <DorsoCarta ancho={920} />}
          {frente ? <div style={{position: 'absolute', inset: 0, borderRadius: 28, pointerEvents: 'none',
            background: `linear-gradient(115deg, transparent ${brillo - 20}%, rgba(255,235,190,0.28) ${brillo}%, transparent ${brillo + 20}%)`}} /> : null}
        </div>
      </div>
    </FondoTerciopelo>
  );
};
const InsertMazosReal: React.FC<{ins: Extract<Insert, {tipo: 'mazosReal'}>; t0: number}> = ({ins, t0}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const n = ins.nombres.length;
  const ancho = n > 3 ? 250 : 340;
  const paso = n > 3 ? 195 : 255;
  return (
    <FondoTerciopelo>
      <div style={{position: 'absolute', top: '15%', width: '100%', textAlign: 'center', color: ORO_R, fontFamily: PLAY, fontWeight: 700, fontSize: 70,
        letterSpacing: 3, opacity: interpolate(f, [0, 8], [0, 1], {extrapolateRight: 'clamp'})}}>{ins.marca}</div>
      <div style={{position: 'relative', width: 1000, height: ancho * 1.7}}>
        {ins.nombres.map((nm, i) => {
          const ti = Math.max(0, (ins.tiempos[i] - t0) * fps - 3);
          const sp = spring({frame: f - ti, fps, config: {damping: 12, mass: 0.7}});
          const giro = (i - (n - 1) / 2) * (n > 3 ? 9 : 12);
          return (
            <div key={i} style={{position: 'absolute', left: 500 - ancho / 2 + (i - (n - 1) / 2) * paso, top: 30, transformOrigin: '50% 130%',
              transform: `translateY(${(1 - sp) * 1100}px) rotate(${giro * sp}deg)`, opacity: sp > 0.01 ? 1 : 0}}>
              <MarcoReal ancho={ancho}>
                <div style={{position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', justifyContent: 'center', alignItems: 'center', gap: 16 * ancho / 340}}>
                  <Icono tipo={ins.iconos[i] || 'gota'} tam={ancho * 0.36} />
                  <div style={{color: ORO_R, fontFamily: CRIM, fontSize: ancho * 0.07, letterSpacing: ancho * 0.03}}>{ins.paquete} {['I', 'II', 'III', 'IV'][i]}</div>
                  <div style={{color: ORO_R, fontFamily: PLAY, fontWeight: 700, fontSize: nm.length > 12 ? ancho * 0.085 : ancho * 0.115, textAlign: 'center', padding: '0 8%'}}>{nm}</div>
                </div>
              </MarcoReal>
            </div>
          );
        })}
      </div>
    </FondoTerciopelo>
  );
};

// ---------- graficos ----------
const CajaBlanca: React.FC<{texto: string; tam: number; entra: number}> = ({texto, tam, entra}) => (
  <div style={{display: 'inline-block', background: 'white', color: '#111', fontFamily: MONT, fontWeight: 900, fontSize: tam, lineHeight: 1.18,
    padding: '18px 30px', borderRadius: 26, textAlign: 'center', maxWidth: 940, boxShadow: '0 8px 30px rgba(0,0,0,0.35)',
    transform: `scale(${0.6 + 0.4 * entra})`, opacity: entra}}>{texto}</div>
);

const Banners: React.FC<{banners: Banner[]; ocultoEn?: [number, number][]}> = ({banners, ocultoEn = []}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const b = banners.find((x) => enRango(t, x.ini, x.fin));
  if (!b || ocultoEn.some(([a0, b0]) => enRango(t, a0, b0))) return null;
  const entra = spring({frame: f - Math.round(b.ini * fps), fps, config: {damping: 11, mass: 0.5}});
  return (
    <div style={{position: 'absolute', top: '7.5%', width: '100%', display: 'flex', justifyContent: 'center'}}>
      <CajaBlanca texto={b.texto} tam={54} entra={entra} />
    </div>
  );
};

const Badge: React.FC<{b: NonNullable<Props['badge']>; ocultoEn: [number, number][]}> = ({b, ocultoEn}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  if (!enRango(t, b.ini, b.fin) || ocultoEn.some(([a, c]) => enRango(t, a, c))) return null;
  const entra = spring({frame: f - Math.round(b.ini * fps), fps, config: {damping: 9}});
  const late = 1 + 0.05 * Math.sin(t * 6);
  const puntas = Array.from({length: 24}, (_, i) => {
    const a = (i / 24) * Math.PI * 2; const r = i % 2 ? 0.86 : 1;
    return `${50 + 50 * r * Math.cos(a)}% ${50 + 50 * r * Math.sin(a)}%`;
  }).join(',');
  return (
    <div style={{position: 'absolute', right: 34, top: '15.5%', width: 175, height: 175, transform: `scale(${entra * late}) rotate(-12deg)`}}>
      <div style={{position: 'absolute', inset: 0, background: '#E0141E', clipPath: `polygon(${puntas})`, boxShadow: '0 6px 20px rgba(0,0,0,0.4)'}} />
      <div style={{position: 'absolute', inset: 0, display: 'flex', justifyContent: 'center', alignItems: 'center', textAlign: 'center',
        color: 'white', fontFamily: MONT, fontWeight: 900, fontSize: 36, lineHeight: 1.0, whiteSpace: 'pre-line'}}>{b.texto}</div>
    </div>
  );
};

const Timer: React.FC<{tm: NonNullable<Props['timer']>}> = ({tm}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  if (!enRango(t, tm.ini, tm.fin)) return null;
  const quedan = Math.max(0, Math.ceil(tm.desde - (t - tm.ini)));
  const entra = spring({frame: f - Math.round(tm.ini * fps), fps, config: {damping: 10}});
  return (
    <div style={{position: 'absolute', left: 40, top: '22%', transform: `scale(${entra})`, background: 'rgba(10,10,10,0.82)', border: `3px solid ${ORO}`,
      borderRadius: 24, padding: '16px 30px', color: 'white', fontFamily: MONT, fontWeight: 900, fontSize: 84, textAlign: 'center'}}>
      <div style={{fontSize: 28, color: ORO, letterSpacing: 2}}>{tm.etiqueta}</div>
      &#9201; {Math.floor(quedan / 60)}:{String(quedan % 60).padStart(2, '0')}
    </div>
  );
};

const Cta: React.FC<{c: NonNullable<Props['cta']>}> = ({c}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  if (!enRango(t, c.ini, c.fin)) return null;
  const entra = spring({frame: f - Math.round(c.ini * fps), fps, config: {damping: 10}});
  const salto = Math.abs(Math.sin(t * 7)) * 26;
  const late = 1 + 0.035 * Math.sin(t * 8);
  return (
    <div style={{position: 'absolute', top: '69%', width: '100%', display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
      <div style={{transform: `scale(${(0.6 + 0.4 * entra) * late})`, opacity: entra, background: '#E0141E', borderRadius: 30, padding: '22px 34px',
        textAlign: 'center', boxShadow: '0 10px 40px rgba(224,20,30,0.55)', maxWidth: 960, border: '5px solid white'}}>
        <div style={{color: 'white', fontFamily: MONT, fontWeight: 900, fontSize: 66, lineHeight: 1.08, whiteSpace: 'pre-line'}}>{c.linea1}</div>
        <div style={{color: AMARILLO, fontFamily: MONT, fontWeight: 800, fontSize: 38, marginTop: 8}}>{c.linea2}</div>
      </div>
      <div style={{display: 'flex', gap: 220, marginTop: 18, transform: `translateY(${salto}px)`, opacity: entra}}>
        {[0, 1, 2].map((i) => (
          <div key={i} style={{width: 0, height: 0, borderLeft: '46px solid transparent', borderRight: '46px solid transparent',
            borderTop: '70px solid #E0141E', filter: 'drop-shadow(0 0 3px white) drop-shadow(0 0 3px white)'}} />
        ))}
      </div>
    </div>
  );
};

const Recordatorio: React.FC<{r: NonNullable<Props['recordatorio']>}> = ({r}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  if (!enRango(t, r.ini, r.fin)) return null;
  const entra = spring({frame: f - Math.round(r.ini * fps), fps, config: {damping: 11}});
  return (
    <div style={{position: 'absolute', top: '76%', width: '100%', display: 'flex', justifyContent: 'center'}}>
      <div style={{transform: `scale(${entra})`, background: 'white', color: '#111', fontFamily: MONT, fontWeight: 900, fontSize: 48,
        borderRadius: 999, padding: '16px 38px', boxShadow: '0 6px 24px rgba(0,0,0,0.35)'}}>{r.texto}</div>
    </div>
  );
};

// ---------- subtitulo de una palabra con salto ----------
const Subtitulo: React.FC<{palabras: Palabra[]; ocultoEn: [number, number][]; ctaEn?: [number, number]}> = ({palabras, ocultoEn, ctaEn}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  const idx = palabras.findIndex((p, i) => t >= p.ini && (i === palabras.length - 1 ? t < p.fin + 0.4 : t < palabras[i + 1].ini));
  if (idx < 0) return null;
  const p = palabras[idx];
  const abajo = ocultoEn.some(([a, b]) => enRango(t, a, b));
  const enCta = ctaEn ? enRango(t, ctaEn[0], ctaEn[1]) : false;
  const k = f - Math.round(p.ini * fps);
  const salto = interpolate(k, [0, 3, 6], [1.45, 0.92, 1], {extrapolateRight: 'clamp'});
  const tam = p.clave ? 104 : 92;
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: enCta ? '55%' : abajo ? '84%' : '60%', transform: 'translateY(-50%)', textAlign: 'center'}}>
      <span style={{display: 'inline-block', transform: `scale(${salto}) rotate(${p.clave ? -3 : 0}deg)`, fontFamily: MONT, fontWeight: 900,
        fontSize: tam, color: p.clave ? AMARILLO : 'white', textTransform: 'uppercase', letterSpacing: '-1px',
        WebkitTextStroke: `${Math.round(tam * 0.16)}px black`, paintOrder: 'stroke fill', textShadow: '0 6px 14px rgba(0,0,0,0.5)'}}>
        {p.w}{p.emoji ? <span style={{WebkitTextStroke: '0px'}}> {p.emoji}</span> : null}
      </span>
    </div>
  );
};

const Flashes: React.FC<{flashes: number[]}> = ({flashes}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  let o = 0;
  for (const s of flashes) {
    const k = t - s;
    if (k >= 0 && k < 0.2) o = Math.max(o, 1 - k / 0.2);
  }
  return o > 0 ? <AbsoluteFill style={{background: 'white', opacity: o * 0.85}} /> : null;
};

const Ugc: React.FC<Props> = (p) => {
  const {fps} = useVideoConfig();
  const enInsert: [number, number][] = p.inserts.map((i) => [i.ini, i.fin] as [number, number]);
  const sinBadge: [number, number][] = p.inserts.filter((i) => i.tipo !== 'imagen').map((i) => [i.ini, i.fin] as [number, number]);
  return (
    <AbsoluteFill style={{background: 'black'}}>
      <Cara segmentos={p.segmentos} zooms={p.zooms} shakeEn={[...(p.sacudidas || []), ...p.flashes]} />
      {p.inserts.map((ins, i) => (
        <Sequence key={i} from={Math.round(ins.ini * fps)} durationInFrames={Math.max(1, Math.round((ins.fin - ins.ini) * fps))}>
          {ins.tipo === 'imagen' ? <InsertImagen ins={ins} /> : ins.tipo === 'mazos' ? <InsertMazos ins={ins} t0={ins.ini} />
            : ins.tipo === 'cartaReal' ? <InsertCartaReal ins={ins} /> : ins.tipo === 'mazosReal' ? <InsertMazosReal ins={ins} t0={ins.ini} /> : <InsertCarta ins={ins} />}
        </Sequence>
      ))}
      <Banners banners={p.banners} ocultoEn={p.inserts.filter((i) => i.tipo === 'cartaReal' || i.tipo === 'mazosReal').map((i) => [i.ini, i.fin] as [number, number])} />
      {p.badge ? <Badge b={p.badge} ocultoEn={sinBadge} /> : null}
      {p.timer ? <Timer tm={p.timer} /> : null}
      <Subtitulo palabras={p.palabras} ocultoEn={enInsert} ctaEn={p.cta ? [p.cta.ini, p.cta.fin] : undefined} />
      {p.recordatorio ? <Recordatorio r={p.recordatorio} /> : null}
      {p.cta ? <Cta c={p.cta} /> : null}
      <Flashes flashes={p.flashes} />
      {p.voz.map((v, i) => (
        <Sequence key={'v' + i} from={Math.round(v.ini * fps)} durationInFrames={Math.max(1, Math.round((v.fin - v.ini) * fps))}>
          <Audio src={staticFile(v.src)} startFrom={Math.round(v.desde * fps)} />
        </Sequence>
      ))}
      {p.sfx.map((s, i) => (
        <Sequence key={'s' + i} from={Math.max(0, Math.round(s.t * fps))} durationInFrames={Math.round(1.2 * fps)}>
          <Audio src={staticFile(s.src)} volume={s.vol ?? 0.35} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

export const Root: React.FC = () => (
  <Composition id="Ugc" component={Ugc as unknown as React.FC<Record<string, unknown>>} fps={30} width={1080} height={1920}
    durationInFrames={900}
    defaultProps={{duracion: 30, segmentos: [], zooms: [], palabras: [], inserts: [], banners: [], sfx: [], flashes: [], voz: []}}
    calculateMetadata={({props}) => ({durationInFrames: Math.ceil((props as unknown as Props).duracion * 30)})} />
);
