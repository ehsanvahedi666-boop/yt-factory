import React from 'react';
import {AbsoluteFill, Img, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {C, FontFaces, Finish, prog, easeInOut, sans, serif} from './brand';

/**
 * Style frame for episode 001: the two shot types that carry most of the film
 * besides the charts. 1) AI still with a slow camera move, film grade and one
 * small callout. 2) Paper document card with one highlighted phrase.
 */

/** Ken Burns on a still, with a warm documentary grade. */
const Still: React.FC<{src: string; dur: number; from: number; to: number; panX?: number}> = ({src, dur, from, to, panX = 0}) => {
  const f = useCurrentFrame();
  const p = prog(f, 0, dur, easeInOut);
  const s = from + (to - from) * p;
  const x = panX * p;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <Img
        src={staticFile(src)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          transform: `translateX(${x}px) scale(${s})`,
          filter: 'saturate(0.82) contrast(1.06) sepia(0.12) brightness(0.92)',
        }}
      />
      {/* lift the shadows slightly toward the brand ink colour */}
      <AbsoluteFill style={{background: C.night, mixBlendMode: 'lighten', opacity: 0.18}} />
    </AbsoluteFill>
  );
};

/** One small callout label, lower left, like a museum caption. */
const Callout: React.FC<{start: number; kicker: string; text: string; source: string}> = ({start, kicker, text, source}) => {
  const f = useCurrentFrame();
  const p = prog(f, start, start + 16);
  return (
    <div
      style={{
        position: 'absolute',
        left: 96,
        bottom: 104,
        opacity: p,
        transform: `translateY(${(1 - p) * 18}px)`,
        background: 'rgba(2,26,51,0.78)',
        borderLeft: `6px solid ${C.amber}`,
        padding: '22px 30px 20px 28px',
        maxWidth: 860,
        backdropFilter: 'blur(6px)',
      }}
    >
      <div style={{fontFamily: sans, fontWeight: 700, fontSize: 22, letterSpacing: 3, color: C.amber, textTransform: 'uppercase'}}>{kicker}</div>
      <div style={{fontFamily: sans, fontWeight: 600, fontSize: 46, color: C.cream, marginTop: 6, lineHeight: 1.15}}>{text}</div>
      <div style={{fontFamily: sans, fontSize: 19, color: C.muted, marginTop: 10, opacity: 0.85}}>{source}</div>
    </div>
  );
};

/** Small honest tag for AI reconstructions of dated scenes. */
const AiTag: React.FC = () => (
  <div
    style={{
      position: 'absolute',
      right: 40,
      top: 34,
      fontFamily: sans,
      fontSize: 17,
      letterSpacing: 2,
      color: 'rgba(241,239,232,0.7)',
      textTransform: 'uppercase',
    }}
  >
    AI illustration
  </div>
);

/** Paper card with a typed excerpt; a marker sweeps across one phrase. */
const DocCard: React.FC<{before: string; mark: string; after: string; label: string; start: number}> = ({before, mark, after, label, start}) => {
  const f = useCurrentFrame();
  const inP = prog(f, start, start + 22);
  const hi = prog(f, start + 34, start + 60, easeInOut);
  const push = interpolate(f, [start, start + 240], [1, 1.07], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse 80% 70% at 50% 45%, ${C.deep} 0%, ${C.night} 75%)`}}>
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', transform: `scale(${push})`}}>
        <div
          style={{
            width: 1180,
            background: '#F3EEE2',
            padding: '70px 84px 64px',
            boxShadow: '0 40px 90px rgba(0,0,0,0.55)',
            transform: `translateY(${(1 - inP) * 60}px) rotate(${-1.2 + inP * 0.4}deg)`,
            opacity: inP,
          }}
        >
          <div style={{fontFamily: sans, fontSize: 20, letterSpacing: 3, color: '#6B6457', textTransform: 'uppercase', marginBottom: 26}}>{label}</div>
          <div style={{fontFamily: serif, fontSize: 50, lineHeight: 1.42, color: '#1E1B16'}}>
            {before}
            <span
              style={{
                backgroundImage: `linear-gradient(rgba(239,159,39,0.6), rgba(239,159,39,0.6))`,
                backgroundRepeat: 'no-repeat',
                backgroundPosition: '0 85%',
                backgroundSize: `${hi * 100}% 62%`,
                WebkitBoxDecorationBreak: 'clone',
                boxDecorationBreak: 'clone',
              }}
            >
              {mark}
            </span>
            {after}
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Fade: React.FC<{dur: number; children: React.ReactNode}> = ({dur, children}) => {
  const f = useCurrentFrame();
  const o = Math.min(prog(f, 0, 12), 1 - prog(f, dur - 12, dur));
  return <AbsoluteFill style={{opacity: o}}>{children}</AbsoluteFill>;
};

export const SAMPLE_FRAMES = 330;

export const Sample: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <FontFaces />
    <Sequence from={0} durationInFrames={170}>
      <Fade dur={170}>
        <Still src="ep001/aisle.png" dur={170} from={1.0} to={1.12} panX={-30} />
        <AiTag />
        <Callout start={28} kicker="Peak · early 2000" text="710 Toys “R” Us stores in the U.S." source="Source: Toys “R” Us 2002 Annual Report, ten-year summary" />
      </Fade>
    </Sequence>
    <Sequence from={160} durationInFrames={170}>
      <Fade dur={170}>
        <DocCard
          start={4}
          label="Toys “R” Us · Form 8-K exhibit · 2005"
          before="“… "
          mark="will increase substantially the amount of their debt"
          after=" …”"
        />
      </Fade>
    </Sequence>
    <Finish />
  </AbsoluteFill>
);
