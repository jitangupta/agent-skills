import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {z} from 'zod';
import './styles.css';

export const thumbnailSchema = z.object({
  headline: z.string(),
  subheadline: z.string().optional(),
  background: z.string().optional(),
  face: z.string().optional(),
  logo: z.string().optional(),
  terminal: z.string().optional(),
  accentColor: z.string().default('#20D6A3'),
  backgroundColor: z.string().default('#101114'),
  showFace: z.boolean().default(true),
  showLogo: z.boolean().default(true),
  showTerminal: z.boolean().default(true)
});

export type ThumbnailProps = z.infer<typeof thumbnailSchema>;

const Asset: React.FC<{src?: string; className: string; show?: boolean}> = ({src, className, show = true}) => {
  if (!src || !show) {
    return null;
  }

  return <Img src={staticFile(src)} className={className} />;
};

export const Thumbnail: React.FC<ThumbnailProps> = ({
  headline,
  subheadline,
  background,
  face,
  logo,
  terminal,
  accentColor,
  backgroundColor,
  showFace,
  showLogo,
  showTerminal
}) => {
  return (
    <AbsoluteFill className="canvas" style={{backgroundColor}}>
      <Asset src={background} className="background" />
      <div className="shade" />

      <div className="textBlock">
        <div className="accent" style={{backgroundColor: accentColor}} />
        <h1>{headline}</h1>
        {subheadline ? <p>{subheadline}</p> : null}
      </div>

      <div className="rightStage">
        <Asset src={terminal} className="terminal" show={showTerminal} />
        <Asset src={logo} className="logo" show={showLogo} />
      </div>

      <Asset src={face} className="face" show={showFace} />
      <div className="timestampSafeZone" />
    </AbsoluteFill>
  );
};
