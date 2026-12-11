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
      <div style={{fontFamily: sans, fontWeight: 700, fontSize: 26, letterSpacing: 3, color: C.amber, textTransform: 'uppercase'}}>{kicker}</div>
      <div style={{fontFamily: sans, fontWeight: 600, fontSize: 46, color: C.cream, marginTop: 6, lineHeight: 1.15}}>{text}</div>
      <div style={{fontFamily: sans, fontSize: 25, color: C.muted, marginTop: 10, opacity: 0.9}}>{source}</div>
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
      fontSize: 22,
      letterSpacing: 2,
      color: 'rgba(241,239,232,0.8)',
      textShadow: '0 1px 6px rgba(0,0,0,0.8)',
      textTransform: 'uppercase',
    }}
  >
    AI illustration
  </div>
);

/** Paper card with a typed excerpt. Lines are given explicitly so the marker sweeps line by line, in reading order. */
type Seg = {t: string; m?: boolean};
const DocCard: React.FC<{lines: Seg[][]; label: string; source: string; start: number}> = ({lines, label, source, start}) => {
  const f = useCurrentFrame();
  const inP = prog(f, start, start + 22);
  const push = interpolate(f, [start, start + 240], [1, 1.06], {extrapolateRight: 'clamp'});
  // marker timing: total marked characters swept at a steady speed, line after line
  const marked = lines.flat().filter((g) => g.m);
  const total = marked.reduce((n, g) => n + g.t.length, 0);
  const hiStart = start + 34;
  const hiDur = 34;
  let done = 0;
  return (
    <AbsoluteFill style={{background: `radial-gradient(ellipse 75% 65% at 50% 45%, ${C.deep} 0%, ${C.night} 70%, #000 100%)`}}>
      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', transform: `scale(${push})`}}>
        <div
          style={{
            position: 'relative',
            width: 'fit-content',
            maxWidth: 1500,
            background: 'linear-gradient(180deg, #F6F1E4 0%, #EEE7D6 100%)',
            padding: '64px 92px 52px',
            boxShadow: '0 50px 110px rgba(0,0,0,0.6), 0 2px 0 rgba(255,255,255,0.4) inset',
            transform: `translateY(${(1 - inP) * 60}px) rotate(${-1.0 + inP * 0.4}deg)`,
            opacity: inP,
          }}
        >
          <svg width="100%" height="100%" style={{position: 'absolute', inset: 0, opacity: 0.22, mixBlendMode: 'multiply'}}>
            <filter id="paper">
              <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed={7} />
              <feColorMatrix type="saturate" values="0" />
            </filter>
            <rect width="100%" height="100%" filter="url(#paper)" />
          </svg>
          <div style={{position: 'relative', fontFamily: sans, fontWeight: 600, fontSize: 26, letterSpacing: 3, color: '#5E574A', textTransform: 'uppercase', marginBottom: 30}}>{label}</div>
          <div style={{position: 'relative', fontFamily: serif, fontSize: 60, lineHeight: 1.38, color: '#1E1B16'}}>
            {lines.map((line, li) => (
              <div key={li}>
                {line.map((g, gi) => {
                  if (!g.m) return <span key={gi}>{g.t}</span>;
                  const a0 = hiStart + (done / total) * hiDur;
                  done += g.t.length;
                  const a1 = hiStart + (done / total) * hiDur;
                  const p = interpolate(f, [a0, a1], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
                  return (
                    <span
                      key={gi}
                      style={{
                        backgroundImage: 'linear-gradient(rgba(239,159,39,0.62), rgba(239,159,39,0.62))',
                        backgroundRepeat: 'no-repeat',
                        backgroundPosition: '0 88%',
                        backgroundSize: `${p * 100}% 60%`,
                      }}
                    >
                      {g.t}
                    </span>
                  );
                })}
              </div>
            ))}
          </div>
          <div style={{position: 'relative', marginTop: 34, paddingTop: 18, borderTop: '2px solid rgba(94,87,74,0.25)', fontFamily: sans, fontSize: 24, color: '#5E574A'}}>{source}</div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const Fade: React.FC<{dur: number; children: React.ReactNode; inF?: number; outF?: number}> = ({dur, children, inF = 12, outF = 0}) => {
  const f = useCurrentFrame();
  const o = Math.min(inF ? prog(f, 0, inF, easeInOut) : 1, outF ? 1 - prog(f, dur - outF, dur) : 1);
  return <AbsoluteFill style={{opacity: o}}>{children}</AbsoluteFill>;
};

export const SAMPLE_FRAMES = 330;

export const Sample: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <FontFaces />
    <Sequence from={0} durationInFrames={170}>
      <Fade dur={170} inF={10}>
        <Still src="ep001/aisle.png" dur={170} from={1.0} to={1.12} panX={-30} />
        <AiTag />
        <Callout start={28} kicker="Peak · early 2000" text="710 Toys “R” Us stores in the U.S." source="Source: Toys “R” Us 2002 Annual Report, ten-year summary" />
      </Fade>
    </Sequence>
    <Sequence from={160} durationInFrames={170}>
      <Fade dur={170} inF={14} outF={14}>
        <DocCard
          start={4}
          label="Toys “R” Us · 2005 filing"
          lines={[
            [{t: '“… '}, {t: 'will increase substantially', m: true}],
            [{t: 'the amount of their debt', m: true}, {t: ' …”'}],
          ]}
          source="Source: Form 8-K, Exhibit 99.2 (2005), SEC EDGAR"
        />
      </Fade>
    </Sequence>
    <Finish />
  </AbsoluteFill>
);
