import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, staticFile} from 'remotion';
import type {Escena} from './ads';

const FPS = 30;

export const Anuncio: React.FC<{escenas: Escena[]}> = ({escenas}) => (
  <AbsoluteFill style={{background: '#1B1530'}}>
    {escenas.map((e, i) => (
      <Sequence key={i} from={Math.round(e.desde * FPS)} durationInFrames={Math.round(e.dura * FPS)}>
        <AbsoluteFill>
          {e.clip && (
            <OffthreadVideo
              src={staticFile(e.clip)}
              muted
              style={{width: '100%', height: '100%', objectFit: 'cover'}}
            />
          )}
          {e.img && (
            <Img
              src={staticFile(e.img)}
              style={{position: 'absolute', top: 0, left: 0, width: '100%', height: 1380, objectFit: 'contain', background: '#FFF8E7'}}
            />
          )}
          {e.texto && (
            <div
              style={{
                position: 'absolute',
                left: 60,
                right: 60,
                bottom: 200,
                fontFamily: 'Arial Black, Arial, sans-serif',
                fontSize: 72,
                lineHeight: 1.12,
                color: '#fff',
                textAlign: 'center',
                textShadow: '0 4px 18px rgba(0,0,0,0.85)',
              }}
            >
              {e.texto}
            </div>
          )}
        </AbsoluteFill>
      </Sequence>
    ))}
  </AbsoluteFill>
);
