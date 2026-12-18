import {Composition, AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {loadFont} from '@remotion/google-fonts/Poppins';
import React from 'react';

const {fontFamily} = loadFont('normal', {weights: ['800'], subsets: ['latin', 'latin-ext']});

type Palabra = {w: string; ini: number; fin: number};
type Props = {video: string; palabras: Palabra[]; duracion: number; tamano?: number; top?: number};

// Prueba: el render de arranque
const Prueba: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: '#111', justifyContent: 'center', alignItems: 'center'}}>
      <div style={{color: 'white', fontSize: 90, fontFamily, opacity: interpolate(f, [0, 20], [0, 1])}}>Remotion OK</div>
    </AbsoluteFill>
  );
};

// VSL con subtítulo de una palabra por vez, al 75 % del alto
const VslPalabra: React.FC<Props> = ({video, palabras, tamano = 66, top = 74.7}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f / fps;
  // la palabra queda en pantalla hasta que empieza la siguiente
  const idx = palabras.findIndex((p, i) => t >= p.ini && (i === palabras.length - 1 ? t < p.fin + 0.4 : t < palabras[i + 1].ini));
  const actual = idx >= 0 ? palabras[idx] : undefined;
  return (
    <AbsoluteFill style={{background: 'black'}}>
      <OffthreadVideo src={staticFile(video)} />
      {actual ? (
        <div style={{position: 'absolute', left: 0, right: 0, top: `${top}%`, transform: 'translateY(-50%)', textAlign: 'center'}}>
          <span style={{fontFamily, fontWeight: 800, fontSize: tamano, color: 'white', letterSpacing: '-0.5px',
            WebkitTextStroke: `${Math.round(tamano * 0.15)}px black`, paintOrder: 'stroke fill', textShadow: '0 3px 6px rgba(0,0,0,0.35)'}}>
            {actual.w}
          </span>
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

export const Root: React.FC = () => (
  <>
    <Composition id="Prueba" component={Prueba} durationInFrames={60} fps={30} width={1080} height={1920} />
    <Composition id="VslPalabra" component={VslPalabra} fps={30} width={1080} height={1920}
      durationInFrames={1800} defaultProps={{video: 'vsl.mp4', palabras: [], duracion: 60}}
      calculateMetadata={({props}) => ({durationInFrames: Math.ceil(props.duracion * 30)})} />
  </>
);
