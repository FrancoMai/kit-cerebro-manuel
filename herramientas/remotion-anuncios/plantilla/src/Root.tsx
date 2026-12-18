import React from 'react';
import {Composition} from 'remotion';
import {Anuncio} from './Anuncio';
import {anuncios} from './ads';

export const RemotionRoot: React.FC = () => (
  <>
    {anuncios.map((a) => (
      <Composition
        key={a.id}
        id={a.id}
        component={Anuncio}
        durationInFrames={Math.round(Math.max(...a.escenas.map((e) => e.desde + e.dura)) * 30)}
        fps={30}
        width={1080}
        height={1920}
        defaultProps={{escenas: a.escenas}}
      />
    ))}
  </>
);
