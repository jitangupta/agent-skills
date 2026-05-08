import React from 'react';
import {Composition} from 'remotion';
import {Thumbnail, thumbnailSchema} from './Thumbnail';

export const Root: React.FC = () => {
  return (
    <Composition
      id="Thumbnail"
      component={Thumbnail}
      durationInFrames={1}
      fps={30}
      width={1280}
      height={720}
      schema={thumbnailSchema}
      defaultProps={{
        headline: 'CONTROL AI',
        subheadline: 'One file. Better output.',
        background: 'assets/background.png',
        face: 'assets/face.png',
        logo: 'assets/logo.png',
        terminal: 'assets/terminal.png',
        accentColor: '#20D6A3',
        backgroundColor: '#101114',
        showFace: true,
        showLogo: true,
        showTerminal: true
      }}
    />
  );
};
