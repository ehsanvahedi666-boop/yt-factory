/* Ep 001, sample section 0:44.37 to 2:08.90 (global frames 1331 to 3867), scenes 02 and 03.
   Every event is keyed to the v3.6 narration word times (narration_timeline.json, 30 fps).
   g = global frame. Shots follow edit/timeline.json. */
import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, OffthreadVideo, random, Sequence, spring, staticFile, useCurrentFrame} from 'remotion';
import {Backdrop, C, Finish, FontFaces, prog, sans, serif} from './brand';

export const SEC02_START = 1331;
export const SEC02_FRAMES = 3867 - 1331;
const W = 1920;
const H = 1080;
const ease = Easing.bezier(0.16, 1, 0.3, 1);
const inOut = Easing.bezier(0.65, 0, 0.35, 1);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const lerp = (g: number, a: number, b: number, v0: number, v1: number, e = inOut) => interpolate(g, [a, b], [v0, v1], {...cl, easing: e});

/** global frame inside a Sequence that starts at global frame `off` */
const useG = (off: number) => useCurrentFrame() + off;

/* ---------- shared bits (same look as the hook) ---------- */
const Source: React.FC<{g: number; at: number; text: string}> = ({g, at, text}) => (
  <div style={{position: 'absolute', left: 96, bottom: 64, fontFamily: sans, fontWeight: 500, fontSize: 22, letterSpacing: '0.02em', color: C.muted, opacity: 0.75 * prog(g, at, at + 20)}}>
    <span style={{fontWeight: 700, letterSpacing: '0.18em', marginRight: 14, fontSize: 18}}>SOURCE</span>
    {text}
  </div>
);

const AiTag: React.FC<{o?: number}> = ({o = 1}) => (
  <div style={{position: 'absolute', right: 64, top: 56, padding: '7px 14px', borderRadius: 6, background: 'rgba(0,0,0,0.45)', fontFamily: sans, fontWeight: 500, fontSize: 19, color: 'rgba(241,239,232,0.82)', opacity: o}}>
    AI-generated image
  </div>
);

const Credit: React.FC<{text: string; o?: number}> = ({text, o = 1}) => (
  <div style={{position: 'absolute', right: 40, bottom: 30, fontFamily: sans, fontWeight: 500, fontSize: 17, color: 'rgba(241,239,232,0.7)', opacity: o, textShadow: '0 2px 8px rgba(0,0,0,0.8)'}}>{text}</div>
);

const Kicker: React.FC<{g: number; at: number; text: string; color?: string; size?: number}> = ({g, at, text, color = C.amber, size = 28}) => {
  const p = prog(g, at, at + 22);
  return (
    <div style={{fontFamily: sans, fontWeight: 700, fontSize: size, letterSpacing: `${0.22 + (1 - p) * 0.35}em`, color, opacity: p, textTransform: 'uppercase', whiteSpace: 'nowrap'}}>
      {text}
    </div>
  );
};

/** A word that lands on its narration frame (3 frames early). */
const Word: React.FC<{g: number; at: number; children: React.ReactNode; style?: React.CSSProperties}> = ({g, at, children, style}) => {
  const p = prog(g, at - 3, at + 12, ease);
  return (
    <span style={{display: 'inline-block', opacity: p, transform: `translateY(${(1 - p) * 34}px)`, filter: `blur(${(1 - p) * 7}px)`, ...style}}>
      {children}
    </span>
  );
};

/** Still image with a slow camera move and a light breathing exposure. */
const Still: React.FC<{src: string; g: number; a: number; b: number; s0: number; s1: number; x0?: number; x1?: number; y0?: number; y1?: number; ox?: string; filter?: string; e?: (t: number) => number}> = ({
  src, g, a, b, s0, s1, x0 = 0, x1 = 0, y0 = 0, y1 = 0, ox = '50% 50%', filter = '', e = inOut,
}) => {
  const s = lerp(g, a, b, s0, s1, e);
  const x = lerp(g, a, b, x0, x1, e);
  const y = lerp(g, a, b, y0, y1, e);
  const breathe = 1 + 0.015 * Math.sin((g - a) / 40);
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <Img src={staticFile(src)} style={{width: W, height: H, objectFit: 'cover', transform: `translate(${x}px, ${y}px) scale(${s})`, transformOrigin: ox, filter: `brightness(${breathe}) ${filter}`}} />
    </AbsoluteFill>
  );
};

/** Floating dust in the light, for the period stills. */
const Dust: React.FC<{g: number; n?: number; o?: number}> = ({g, n = 26, o = 0.5}) => (
  <AbsoluteFill style={{pointerEvents: 'none', opacity: o}}>
    {Array.from({length: n}, (_, i) => {
      const x = random(`dx${i}`) * W + Math.sin((g + i * 40) / 70) * 30;
      const y = ((random(`dy${i}`) * H - g * (0.15 + random(`dv${i}`) * 0.25)) % H + H) % H;
      const r = 1.5 + random(`dr${i}`) * 2.5;
      return <div key={i} style={{position: 'absolute', left: x, top: y, width: r, height: r, borderRadius: r, background: 'rgba(255,236,200,0.8)', filter: 'blur(0.6px)'}} />;
    })}
  </AbsoluteFill>
);

/** Lower-left fact panel used over stills. */
const Callout: React.FC<{g: number; at: number; kicker?: string; children: React.ReactNode; source?: string; srcAt?: number}> = ({g, at, kicker, children, source, srcAt}) => {
  const p = prog(g, at, at + 18, ease);
  return (
    <>
      <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(2,26,51,0.82) 0%, rgba(2,26,51,0.35) 32%, rgba(2,26,51,0) 55%)', opacity: p}} />
      <div style={{position: 'absolute', left: 96, bottom: 132, display: 'flex', flexDirection: 'column', gap: 14}}>
        {kicker && (
          <div style={{display: 'flex', alignItems: 'center', gap: 16}}>
            <div style={{width: 6, height: 32, background: C.amber, transform: `scaleY(${p})`}} />
            <Kicker g={g} at={at} text={kicker} />
          </div>
        )}
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 66, lineHeight: 1.1, color: C.cream, textShadow: '0 6px 30px rgba(0,0,0,0.6)', maxWidth: 1400}}>{children}</div>
      </div>
      {source && <Source g={g} at={srcAt ?? at + 10} text={source} />}
    </>
  );
};

/* ============ A 1331–1502 (2.1): "the story of how a company that still made an operating profit ran out of road" ============ */
const A: React.FC = () => {
  const g = useG(1331);
  const road = prog(g, 1451, 1478, inOut);
  const stop = prog(g, 1475, 1484, ease);
  return (
    <AbsoluteFill>
      <Still src="ep001/P03_c.png" g={g} a={1331} b={1502} s0={1.12} s1={1.0} y0={-20} y1={0} filter="saturate(0.85)" />
      <AbsoluteFill style={{background: 'rgba(2,26,51,0.5)'}} />
      <AiTag o={prog(g, 1334, 1350)} />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 30}}>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 74, color: C.cream, textAlign: 'center', lineHeight: 1.15, textShadow: '0 8px 40px rgba(0,0,0,0.7)'}}>
          <Word g={g} at={1379}>A</Word> <Word g={g} at={1379}>company</Word> <Word g={g} at={1386}>that</Word> <Word g={g} at={1395} style={{color: C.amber}}>still</Word>{' '}
          <Word g={g} at={1408}>made</Word> <Word g={g} at={1415}>an</Word> <Word g={g} at={1420}>operating</Word> <Word g={g} at={1434}>profit</Word>
          <br />
          <Word g={g} at={1451}>ran</Word> <Word g={g} at={1465}>out</Word> <Word g={g} at={1471}>of</Word> <Word g={g} at={1475}>road.</Word>
        </div>
        {/* the road: a line that runs out and stops at a bar */}
        <div style={{position: 'relative', width: 900, height: 40, marginTop: 10}}>
          <div style={{position: 'absolute', left: 0, top: 18, height: 4, width: 860 * road, background: `repeating-linear-gradient(90deg, ${C.cream} 0 46px, transparent 46px 70px)`}} />
          <div style={{position: 'absolute', left: 860, top: 0, width: 8, height: 40, background: '#E0574F', transform: `scaleY(${stop})`, borderRadius: 2}} />
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* ============ B 1500–1720 (2.2): timeline 1948–2018, one decision in 2005, a bill every year ============ */
const TL_X0 = 200;
const TL_X1 = 1720;
const yx = (y: number) => TL_X0 + ((y - 1948) / (2018 - 1948)) * (TL_X1 - TL_X0);
const Timeline: React.FC<{g: number; drawAt: number; decisionAt: number; billAt: number; yearsAt: number; q?: number; qAt?: number; dim?: number; labels?: number}> = ({g, drawAt, decisionAt, billAt, yearsAt, qAt = 99999, dim = 0, labels = 1}) => {
  const draw = prog(g, drawAt, drawAt + 26, inOut);
  const dec = spring({frame: g - decisionAt, fps: 30, config: {damping: 12, mass: 0.5}});
  const bill = prog(g, billAt, billAt + 14, ease);
  const q = spring({frame: g - qAt, fps: 30, config: {damping: 9, mass: 0.6}});
  const pulse = g > qAt ? 0.5 + 0.5 * Math.sin((g - qAt) / 5) : 0;
  const Y = 560;
  return (
    <AbsoluteFill style={{opacity: 1 - dim}}>
      <div style={{position: 'absolute', left: TL_X0, top: Y, height: 4, width: (TL_X1 - TL_X0) * draw, background: C.cream, borderRadius: 2}} />
      {[1948, 2018].map((y) => (
        <div key={y} style={{position: 'absolute', left: yx(y) - 60, top: Y + (y === 2018 ? 100 : 30), width: 120, textAlign: 'center', fontFamily: sans, fontWeight: 700, fontSize: 30, color: C.muted, opacity: prog(g, drawAt + (y === 1948 ? 0 : 22), drawAt + (y === 1948 ? 14 : 36))}}>{y}</div>
      ))}
      {/* 2005: the decision */}
      <div style={{position: 'absolute', left: yx(2005) - 17, top: Y - 15, width: 34, height: 34, borderRadius: 17, background: C.amber, transform: `scale(${dec})`, boxShadow: '0 0 40px rgba(239,159,39,0.6)'}} />
      <div style={{position: 'absolute', left: yx(2005) - 200, top: Y - 150, width: 400, textAlign: 'center', opacity: labels * prog(g, decisionAt, decisionAt + 14)}}>
        <div style={{fontFamily: sans, fontWeight: 800, fontSize: 34, color: C.amber, letterSpacing: '0.12em'}}>2005</div>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 46, color: C.cream}}>one decision</div>
      </div>
      {/* the bill: one stamp per year, 2006-2017 */}
      {Array.from({length: 12}, (_, i) => {
        const y = 2006 + i;
        const at = yearsAt + i * 4;
        const p = spring({frame: g - at, fps: 30, config: {damping: 11, mass: 0.4}});
        return <div key={y} style={{position: 'absolute', left: yx(y) - 7, top: Y + 18, width: 14, height: 70 * p, background: `linear-gradient(180deg, ${C.amber}, #B06F10)`, borderRadius: 3, opacity: bill}} />;
      })}
      <div style={{position: 'absolute', right: W - TL_X1 - 20, top: Y + 110, fontFamily: sans, fontWeight: 700, fontSize: 28, letterSpacing: '0.14em', color: C.cream, opacity: labels * prog(g, billAt, billAt + 16), whiteSpace: 'nowrap'}}>
        A BILL · <span style={{color: C.amber}}>EVERY SINGLE YEAR</span>
      </div>
      {/* the twist: 2000 */}
      <div style={{position: 'absolute', left: yx(2000) - 40, top: Y - 132, width: 80, textAlign: 'center', fontFamily: serif, fontWeight: 700, fontSize: 96, color: C.amber, transform: `scale(${q})`, textShadow: `0 0 ${30 + 30 * pulse}px rgba(239,159,39,0.7)`}}>?</div>
      <div style={{position: 'absolute', left: yx(2000) - 10, top: Y - 8, width: 20, height: 20, borderRadius: 10, background: C.cream, transform: `scale(${q})`}} />
      <div style={{position: 'absolute', left: yx(2000) - 100, top: Y + 30, width: 200, textAlign: 'center', fontFamily: sans, fontWeight: 700, fontSize: 30, color: C.amber, opacity: prog(g, qAt + 4, qAt + 18)}}>2000</div>
    </AbsoluteFill>
  );
};

const B: React.FC = () => {
  const g = useG(1500);
  const cam = lerp(g, 1500, 1720, 1.0, 1.05);
  return (
    <AbsoluteFill>
      <Backdrop />
      <AbsoluteFill style={{transform: `scale(${cam})`}}>
        <div style={{position: 'absolute', left: 200, top: 190}}>
          <Kicker g={g} at={1504} text="It’s a story about" color={C.muted} />
        </div>
        <Timeline g={g} drawAt={1504} decisionAt={1542} billAt={1625} yearsAt={1649} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* ============ C 1717–1935 (2.3b): our method, the filings, line by line ============ */
const Doc: React.FC<{g: number; at: number; title: string; x: number; rot: number; hl?: [number, number][]}> = ({g, at, title, x, rot, hl = []}) => {
  const p = spring({frame: g - at, fps: 30, config: {damping: 15, mass: 0.7}});
  return (
    <div style={{position: 'absolute', left: x, top: 310 + (1 - p) * 500, width: 440, height: 580, background: '#F7F4EC', borderRadius: 8, transform: `rotate(${rot * p}deg)`, opacity: Math.min(1, p * 1.5),
      boxShadow: '0 40px 80px rgba(0,0,0,0.5)', padding: '42px 40px', boxSizing: 'border-box'}}>
      <div style={{fontFamily: sans, fontWeight: 900, fontSize: 40, color: C.night, letterSpacing: '0.04em'}}>{title}</div>
      <div style={{height: 3, background: C.night, margin: '16px 0 24px', opacity: 0.8}} />
      {Array.from({length: 13}, (_, i) => {
        const w = 0.55 + random(`${title}${i}`) * 0.45;
        const h = hl.find(([row]) => row === i);
        const hp = h ? prog(g, h[1], h[1] + 9, Easing.inOut(Easing.cubic)) : 0;
        return (
          <div key={i} style={{position: 'relative', height: 12, margin: '0 0 22px', width: `${w * 100}%`}}>
            <div style={{position: 'absolute', inset: 0, background: 'rgba(2,26,51,0.22)', borderRadius: 3}} />
            {h && <div style={{position: 'absolute', left: -6, top: -9, height: 30, width: `calc(${hp * 100}% + 12px)`, background: 'rgba(239,159,39,0.55)', borderRadius: 4, mixBlendMode: 'multiply'}} />}
          </div>
        );
      })}
    </div>
  );
};

const Cc: React.FC = () => {
  const g = useG(1717);
  const cam = lerp(g, 1717, 1935, 1.0, 1.08);
  const camY = lerp(g, 1870, 1935, 0, -40);
  return (
    <AbsoluteFill>
      <Backdrop glow="#1a3350" />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: 1 - prog(g, 1796, 1808)}}>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 84, color: C.cream, textAlign: 'center', lineHeight: 1.2}}>
          <Word g={g} at={1727}>We</Word> <Word g={g} at={1731}>won’t</Word> <Word g={g} at={1742}>take</Word> <Word g={g} at={1746}>the</Word> <Word g={g} at={1752}>usual</Word> <Word g={g} at={1761}>story</Word>
          <br />
          <Word g={g} at={1774}>on</Word> <Word g={g} at={1779} style={{color: C.amber}}>trust.</Word>
        </div>
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 120, top: 96, opacity: prog(g, 1800, 1812)}}>
        <Kicker g={g} at={1803} text="Our method" />
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 56, color: C.cream, marginTop: 14, maxWidth: 1600}}>
          <Word g={g} at={1810}>Check</Word> <Word g={g} at={1815}>the</Word> <Word g={g} at={1815}>story</Word> <Word g={g} at={1819}>against</Word>{' '}
          <Word g={g} at={1832} style={{color: C.amber}}>the company’s own filings</Word>
        </div>
      </div>
      <AbsoluteFill style={{transform: `translateY(${camY}px) scale(${cam})`, transformOrigin: '50% 70%'}}>
        <Doc g={g} at={1832} title="FORM 10-K" x={330} rot={-6} />
        <Doc g={g} at={1840} title="FORM 8-K" x={740} rot={2} hl={[[3, 1884], [4, 1895], [5, 1903]]} />
        <Doc g={g} at={1848} title="FORM S-1" x={1150} rot={7} />
      </AbsoluteFill>
      <div style={{position: 'absolute', right: 120, bottom: 44, fontFamily: sans, fontWeight: 800, fontSize: 42, letterSpacing: '0.16em', color: C.amber, display: 'flex', gap: 18}}>
        <Word g={g} at={1884}>LINE</Word> <Word g={g} at={1895}>BY</Word> <Word g={g} at={1903}>LINE</Word>
      </div>
      <Source g={g} at={1850} text="10-K, 8-K and S-1 filings · SEC EDGAR" />
    </AbsoluteFill>
  );
};

/* ============ D 1932–1985 (2.3): "And there's a twist." The timeline returns with a question mark at 2000 ============ */
const D: React.FC = () => {
  const g = useG(1932);
  const cam = lerp(g, 1932, 1985, 1.05, 1.18, ease);
  const shake = g >= 1958 && g < 1966 ? Math.sin((g - 1958) * 2.6) * (1966 - g) * 1.4 : 0;
  return (
    <AbsoluteFill>
      <Backdrop />
      <AbsoluteFill style={{transform: `translate(${shake}px, 0) scale(${cam})`, transformOrigin: `${yx(2000)}px 560px`}}>
        <Timeline g={g} drawAt={1700} decisionAt={1700} billAt={1700} yearsAt={1600} qAt={1956} labels={1 - prog(g, 1932, 1950)} />
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 200, top: 190}}>
        <Kicker g={g} at={1946} text="And there’s a twist" color={C.cream} />
      </div>
    </AbsoluteFill>
  );
};

/* ============ E 1982–2208 (2.4): years before Amazon was the enemy, a deal with Amazon (open loop pinned) ============ */
const E: React.FC = () => {
  const g = useG(1982);
  const pin = prog(g, 2150, 2172, inOut);
  return (
    <AbsoluteFill>
      <Backdrop glow="#13385f" />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 34, opacity: 1 - pin, transform: `scale(${1 - 0.25 * pin}) translateY(${-60 * pin}px)`}}>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 80, color: C.cream, textAlign: 'center'}}>
          <Word g={g} at={1984}>Years</Word> <Word g={g} at={1990}>before</Word> <Word g={g} at={2001}>Amazon</Word> <Word g={g} at={2014}>was</Word> <Word g={g} at={2025}>the</Word>{' '}
          <Word g={g} at={2031} style={{color: '#E0574F'}}>enemy…</Word>
        </div>
        <div style={{fontFamily: serif, fontStyle: 'italic', fontSize: 64, color: C.muted, textAlign: 'center'}}>
          <Word g={g} at={2055}>Toys “R” Us</Word> <Word g={g} at={2070}>made</Word> <Word g={g} at={2076}>a</Word> <Word g={g} at={2082} style={{color: C.amber, fontStyle: 'normal', fontWeight: 700}}>deal</Word>{' '}
          <Word g={g} at={2087}>with</Word> <Word g={g} at={2094} style={{color: C.amber, fontStyle: 'normal', fontWeight: 700}}>Amazon.</Word>
        </div>
      </AbsoluteFill>
      {/* open loop: pinned for later */}
      <div style={{position: 'absolute', right: 90, top: 80, display: 'flex', alignItems: 'center', gap: 14, padding: '14px 22px', borderRadius: 10, border: `2px solid ${C.amber}`, background: 'rgba(2,26,51,0.75)',
        opacity: prog(g, 2160, 2172), transform: `scale(${0.8 + 0.2 * prog(g, 2160, 2176, ease)})`, transformOrigin: 'right top'}}>
        <div style={{width: 12, height: 12, borderRadius: 6, background: C.amber, boxShadow: `0 0 ${12 + 8 * Math.sin(g / 6)}px ${C.amber}`}} />
        <div style={{fontFamily: sans, fontWeight: 800, fontSize: 24, letterSpacing: '0.16em', color: C.cream}}>LATER · THE AMAZON DEAL</div>
      </div>
    </AbsoluteFill>
  );
};

/* ============ F 2205–2342 (3.1): chapter card, "The climb 1948 – 2000" ============ */
const F: React.FC = () => {
  const g = useG(2205);
  const hit = spring({frame: g - 2212, fps: 30, config: {damping: 13, mass: 0.6}});
  const line = prog(g, 2216, 2290, inOut);
  const pts = [[0, 0.9], [0.18, 0.78], [0.35, 0.7], [0.52, 0.52], [0.7, 0.4], [0.85, 0.22], [1, 0.08]];
  const d = pts.map(([x, y], i) => `${i ? 'L' : 'M'} ${x * 1500} ${y * 420}`).join(' ');
  const push = lerp(g, 2205, 2342, 1.0, 1.06);
  return (
    <AbsoluteFill style={{background: C.night}}>
      <Backdrop glow="#3a2a10" />
      <AbsoluteFill style={{transform: `scale(${push})`}}>
        <svg width="1500" height="420" style={{position: 'absolute', left: 210, top: 420, overflow: 'visible', opacity: 0.55}}>
          <path d={d} stroke={C.amber} strokeWidth={6} fill="none" strokeLinecap="round" strokeDasharray="2200" strokeDashoffset={2200 * (1 - line)} />
        </svg>
        <div style={{position: 'absolute', left: 0, right: 0, top: 90, textAlign: 'center', fontFamily: sans, fontWeight: 900, fontSize: 260, color: 'transparent', WebkitTextStroke: `3px rgba(181,212,244,${0.35 * hit})`, letterSpacing: '0.04em'}}>01</div>
        <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 18}}>
          <Kicker g={g} at={2212} text="Chapter 1" color={C.amber} size={30} />
          <div style={{fontFamily: serif, fontWeight: 700, fontSize: 150, color: C.cream, opacity: hit, transform: `scale(${1.15 - 0.15 * hit})`, letterSpacing: `${0.02 + 0.06 * (1 - hit)}em`}}>The climb</div>
          <div style={{fontFamily: sans, fontWeight: 700, fontSize: 40, letterSpacing: '0.3em', color: C.muted, opacity: prog(g, 2228, 2250)}}>1948 – 2000</div>
        </AbsoluteFill>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* ============ G 2340–2567 (3.2): 1948, Washington DC, Children's Bargain Town ============ */
const G: React.FC = () => {
  const g = useG(2340);
  return (
    <AbsoluteFill>
      <Still src="ep001/P04_b.png" g={g} a={2340} b={2567} s0={1.0} s1={1.16} x0={0} x1={-120} y0={0} y1={10} ox="70% 50%" filter="sepia(0.25) saturate(0.85) contrast(1.04)" />
      <Dust g={g} o={0.35} />
      <AiTag o={prog(g, 2344, 2360)} />
      <Callout g={g} at={2342} kicker="1948 · Washington, D.C." source="Toys “R” Us 2002 Annual Report" srcAt={2470}>
        <Word g={g} at={2448}>A</Word> <Word g={g} at={2469}>baby</Word> <Word g={g} at={2477}>furniture</Word> <Word g={g} at={2489}>store:</Word>
        <br />
        <Word g={g} at={2513} style={{color: C.amber}}>“Children’s</Word> <Word g={g} at={2536} style={{color: C.amber}}>Bargain</Word> <Word g={g} at={2545} style={{color: C.amber}}>Town”</Word>
      </Callout>
    </AbsoluteFill>
  );
};

/* ============ H 2565–2652 (3.3): customers started asking for toys ============ */
const Hh: React.FC = () => {
  const g = useG(2565);
  return (
    <AbsoluteFill>
      <Still src="ep001/P05.png" g={g} a={2565} b={2652} s0={1.04} s1={1.2} x0={0} x1={-160} y0={0} y1={40} ox="75% 40%" filter="sepia(0.18) saturate(0.9)" />
      <Dust g={g} o={0.45} />
      <AiTag />
      <Callout g={g} at={2580}>
        <Word g={g} at={2585}>Customers</Word> <Word g={g} at={2593}>started</Word> <Word g={g} at={2604}>asking</Word> <Word g={g} at={2615}>for</Word>{' '}
        <Word g={g} at={2627} style={{color: C.amber}}>toys.</Word>
      </Callout>
    </AbsoluteFill>
  );
};

/* ============ I 2650–2778 (3.4): Toys > furniture ============ */
const I: React.FC = () => {
  const g = useG(2650);
  const win = prog(g, 2714, 2740, ease);
  const gt = spring({frame: g - 2717, fps: 30, config: {damping: 10, mass: 0.5}});
  return (
    <AbsoluteFill>
      <Backdrop glow="#3a2a10" />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'row', gap: 60}}>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 150 + 60 * win, color: C.amber, opacity: prog(g, 2700, 2712)}}>Toys</div>
        <div style={{fontFamily: sans, fontWeight: 900, fontSize: 160, color: C.cream, transform: `scale(${gt}) rotate(${(1 - gt) * -30}deg)`}}>&gt;</div>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 150 - 40 * win, color: C.cream, opacity: prog(g, 2700, 2712) * (1 - 0.55 * win)}}>furniture</div>
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 0, right: 0, top: 230, display: 'flex', justifyContent: 'center'}}>
        <Kicker g={g} at={2659} text="He noticed something" color={C.muted} />
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 230, textAlign: 'center', fontFamily: serif, fontStyle: 'italic', fontSize: 48, color: C.muted, opacity: prog(g, 2727, 2745)}}>a better business</div>
      <Source g={g} at={2720} text="AP, March 2018" />
    </AbsoluteFill>
  );
};

/* ============ J 2775–2970 (3.5): 1957, a toy store laid out like a supermarket ============ */
const J: React.FC = () => {
  const g = useG(2775);
  const lines = prog(g, 2858, 2902, inOut);
  const vp = {x: 1030, y: 470};
  const ends = [[120, 1080], [560, 1080], [1460, 1080], [1880, 1080]];
  return (
    <AbsoluteFill>
      <Still src="ep001/P06.png" g={g} a={2775} b={2970} s0={1.0} s1={1.22} ox="54% 45%" filter="sepia(0.12) saturate(0.95)" />
      <svg width={W} height={H} style={{position: 'absolute', opacity: 0.75 * (1 - prog(g, 2930, 2960))}}>
        {ends.map(([x, y], i) => {
          const t = Math.min(1, Math.max(0, lines * 1.3 - i * 0.1));
          return <line key={i} x1={vp.x} y1={vp.y} x2={vp.x + (x - vp.x) * t} y2={vp.y + (y - vp.y) * t} stroke={C.amber} strokeWidth={4} strokeDasharray="18 14" />;
        })}
      </svg>
      <AiTag />
      <Callout g={g} at={2783} kicker="1957">
        <Word g={g} at={2856}>A</Word> <Word g={g} at={2876}>toy</Word> <Word g={g} at={2882}>store</Word> <Word g={g} at={2891}>laid</Word> <Word g={g} at={2891}>out</Word>
        <br />
        <Word g={g} at={2891}>like</Word> <Word g={g} at={2897}>a</Word> <Word g={g} at={2902} style={{color: C.amber}}>supermarket</Word>
      </Callout>
    </AbsoluteFill>
  );
};

/* ============ K 2967–3068 (3.6): the name, with the R written backwards ============ */
const K: React.FC = () => {
  const g = useG(2967);
  const flip = prog(g, 2990, 3006, Easing.inOut(Easing.cubic));
  const land = spring({frame: g - 3006, fps: 30, config: {damping: 9, mass: 0.5}});
  const push = lerp(g, 2967, 3068, 1.0, 1.08);
  const L = (t: string, at: number) => (
    <span style={{display: 'inline-block', opacity: prog(g, at, at + 8), transform: `translateY(${(1 - prog(g, at, at + 12, ease)) * 40}px)`}}>{t}</span>
  );
  return (
    <AbsoluteFill>
      <Backdrop />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 40, transform: `scale(${push})`}}>
        <div style={{fontFamily: sans, fontWeight: 900, fontSize: 210, color: C.cream, letterSpacing: '0.02em', display: 'flex', gap: 40}}>
          <span>{L('TOYS', 2970)}</span>
          <span style={{display: 'inline-block', color: flip > 0.5 ? C.amber : C.cream, transform: `rotateY(${180 * flip}deg) scale(${1 + 0.12 * (1 - land) * (g > 3006 ? 1 : 0)})`, opacity: prog(g, 2976, 2984),
            textShadow: flip > 0.5 ? '0 0 60px rgba(239,159,39,0.5)' : 'none'}}>R</span>
          <span>{L('US', 2982)}</span>
        </div>
        <div style={{fontFamily: serif, fontStyle: 'italic', fontSize: 52, color: C.muted, opacity: prog(g, 3004, 3020)}}>the R written backwards</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* ============ L 3065–3338 (3.7): U.S. toy stores, 581 (early 1994) to 710 (early 2000) ============ */
const Lc: React.FC = () => {
  const g = useG(3065);
  const X0 = 340;
  const X1 = 1580;
  const yv = (v: number) => 860 - ((v - 400) / (800 - 400)) * 560;
  const p1 = spring({frame: g - 3140, fps: 30, config: {damping: 12, mass: 0.5}});
  const seg = prog(g, 3250, 3284, inOut);
  const p2 = spring({frame: g - 3284, fps: 30, config: {damping: 10, mass: 0.5}});
  const n1 = Math.round(581 * prog(g, 3134, 3150, Easing.out(Easing.cubic)));
  const cam = lerp(g, 3065, 3338, 1.0, 1.06);
  return (
    <AbsoluteFill>
      <Backdrop />
      <AbsoluteFill style={{transform: `scale(${cam})`}}>
        <div style={{position: 'absolute', left: X0, top: 120}}>
          <Kicker g={g} at={3068} text="U.S. toy stores" color={C.cream} />
        </div>
        {[500, 600, 700].map((v) => (
          <div key={v} style={{position: 'absolute', left: X0 - 20, width: X1 - X0 + 140, top: yv(v), height: 2, background: C.grid, opacity: 0.6 * prog(g, 3070, 3090)}}>
            <div style={{position: 'absolute', left: -90, top: -16, fontFamily: sans, fontWeight: 600, fontSize: 24, color: C.muted}}>{v}</div>
          </div>
        ))}
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <line x1={X0} y1={yv(581)} x2={X0 + (X1 - X0) * seg} y2={yv(581) + (yv(710) - yv(581)) * seg} stroke={C.amber} strokeWidth={8} strokeLinecap="round" />
        </svg>
        <div style={{position: 'absolute', left: X0 - 20, top: yv(581) - 20, width: 40, height: 40, borderRadius: 20, background: C.cream, transform: `scale(${p1})`}} />
        <div style={{position: 'absolute', left: X0 - 10, top: yv(581) + 40, fontFamily: sans, fontWeight: 900, fontSize: 84, color: C.cream, opacity: prog(g, 3134, 3142), fontVariantNumeric: 'tabular-nums'}}>{n1}</div>
        <div style={{position: 'absolute', left: X0 - 10, top: yv(581) + 140, fontFamily: sans, fontWeight: 700, fontSize: 26, letterSpacing: '0.14em', color: C.muted, opacity: prog(g, 3082, 3100)}}>EARLY 1994</div>
        <div style={{position: 'absolute', left: X1 - 24, top: yv(710) - 24, width: 48, height: 48, borderRadius: 24, background: C.amber, transform: `scale(${p2})`, boxShadow: '0 0 50px rgba(239,159,39,0.7)'}} />
        {/* no in-between numbers: only the two sourced values are ever shown */}
        <div style={{position: 'absolute', left: X1 - 120, top: yv(710) - 170, fontFamily: sans, fontWeight: 900, fontSize: 130, color: C.amber, opacity: prog(g, 3280, 3288), fontVariantNumeric: 'tabular-nums', transform: `scale(${1.25 - 0.25 * p2})`, transformOrigin: 'left bottom'}}>710</div>
        <div style={{position: 'absolute', left: X1 - 120, top: yv(710) + 50, fontFamily: sans, fontWeight: 700, fontSize: 26, letterSpacing: '0.14em', color: C.muted, opacity: prog(g, 3242, 3260)}}>EARLY 2000</div>
        <div style={{position: 'absolute', left: X1 - 300, top: yv(710) - 230, padding: '8px 18px', borderRadius: 8, background: C.amber, color: C.night, fontFamily: sans, fontWeight: 900, fontSize: 30, letterSpacing: '0.1em',
          opacity: prog(g, 3292, 3304), transform: `scale(${0.8 + 0.2 * prog(g, 3292, 3306, ease)})`}}>PEAK</div>
      </AbsoluteFill>
      <Source g={g} at={3150} text="Toys “R” Us 2002 Annual Report, ten-year summary" />
    </AbsoluteFill>
  );
};

/* ============ M 3335–3553 (3.8): Picture it. Saturday morning, the doors slide open, aisle after aisle ============ */
const M: React.FC = () => {
  const g = useG(3335);
  const doors = prog(g, 3412, 3440, Easing.inOut(Easing.cubic));
  const s = interpolate(g, [3335, 3418, 3440, 3553], [1.0, 1.05, 1.16, 1.42], {...cl, easing: inOut});
  const glow = 1 + 0.25 * prog(g, 3418, 3440) - 0.2 * prog(g, 3440, 3470);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{overflow: 'hidden'}}>
        <Img src={staticFile('ep001/P03_b.png')} style={{width: W, height: H, objectFit: 'cover', transform: `scale(${s})`, transformOrigin: '52% 46%', filter: `brightness(${glow}) saturate(1.05)`}} />
      </AbsoluteFill>
      {/* the automatic doors: two frosted glass panes slide apart */}
      {[-1, 1].map((d) => (
        <div key={d} style={{position: 'absolute', top: 0, height: H, width: W / 2 + 4, left: d < 0 ? 0 : W / 2 - 4, transform: `translateX(${d * doors * (W / 2 + 40)}px)`,
          background: 'linear-gradient(90deg, rgba(200,220,235,0.55), rgba(235,245,250,0.35) 50%, rgba(200,220,235,0.55))', backdropFilter: 'blur(14px)',
          borderLeft: d > 0 ? '6px solid rgba(60,70,80,0.7)' : undefined, borderRight: d < 0 ? '6px solid rgba(60,70,80,0.7)' : undefined, opacity: 1 - prog(g, 3436, 3446)}} />
      ))}
      <AiTag o={prog(g, 3440, 3456)} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 120, display: 'flex', justifyContent: 'center', opacity: 1 - prog(g, 3404, 3416)}}>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 84, color: C.night, textShadow: '0 2px 20px rgba(255,255,255,0.5)'}}>
          <Word g={g} at={3340}>Picture</Word> <Word g={g} at={3343}>it.</Word>
        </div>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 230, display: 'flex', justifyContent: 'center', opacity: 1 - prog(g, 3404, 3416)}}>
        <Kicker g={g} at={3370} text="A Saturday morning" color={C.night} size={34} />
      </div>
      <Callout g={g} at={3470} kicker="Peak · early 2000" source="Toys “R” Us 2002 Annual Report" srcAt={3486}>
        <Word g={g} at={3478}>710</Word> <Word g={g} at={3488}>Toys “R” Us</Word> <Word g={g} at={3499}>stores</Word> <Word g={g} at={3510}>in</Word> <Word g={g} at={3510}>the</Word> <Word g={g} at={3510}>U.S.</Word>
      </Callout>
    </AbsoluteFill>
  );
};

/* ============ N 3550–3703 (3.9): "it wasn't a shop, it was the destination." Real photo, Times Square flagship ============ */
const Nn: React.FC = () => {
  const g = useG(3550);
  const dest = spring({frame: g - 3655, fps: 30, config: {damping: 12, mass: 0.6}});
  return (
    <AbsoluteFill>
      <Still src="ep001/R1.jpg" g={g} a={3550} b={3703} s0={1.0} s1={1.12} x0={0} x1={-60} ox="70% 40%" />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse 80% 70% at 40% 60%, rgba(2,26,51,0.25) 0%, rgba(2,26,51,0.75) 100%)'}} />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'flex-start', paddingLeft: 140, flexDirection: 'column', gap: 18}}>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 64, color: C.cream, textShadow: '0 6px 30px rgba(0,0,0,0.7)'}}>
          <Word g={g} at={3554}>For</Word> <Word g={g} at={3559}>a</Word> <Word g={g} at={3563}>generation</Word> <Word g={g} at={3572}>of</Word> <Word g={g} at={3583}>kids,</Word>
        </div>
        <div style={{fontFamily: serif, fontStyle: 'italic', fontSize: 56, color: C.muted, textShadow: '0 6px 30px rgba(0,0,0,0.7)'}}>
          <Word g={g} at={3602}>it</Word> <Word g={g} at={3607}>wasn’t</Word> <Word g={g} at={3614}>a</Word> <Word g={g} at={3620}>shop.</Word>
        </div>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 120, color: C.amber, opacity: dest, transform: `scale(${1.2 - 0.2 * dest})`, transformOrigin: 'left center', textShadow: '0 0 60px rgba(239,159,39,0.35), 0 10px 40px rgba(0,0,0,0.7)'}}>
          It was the destination.
        </div>
      </AbsoluteFill>
      <Credit text="Photo: TomasEE, CC BY 3.0 (cropped, graded)" />
    </AbsoluteFill>
  );
};

/* ============ O 3700–3867 (3.10): the crack, owner-made image-to-video clip, last frame held ============ */
const O: React.FC = () => {
  const g = useG(3700);
  const shake = g >= 3832 && g < 3846 ? Math.sin((g - 3832) * 2.2) * (3846 - g) * 1.3 : 0;
  const dark = 0.25 + 0.35 * prog(g, 3767, 3850);
  return (
    <AbsoluteFill style={{transform: `translate(${shake}px, ${shake * 0.6}px)`}}>
      <Sequence from={0} durationInFrames={151}>
        <OffthreadVideo src={staticFile('ep001/V1.mp4')} muted />
      </Sequence>
      <Sequence from={150}>
        <AbsoluteFill style={{transform: `scale(${1 + 0.0015 * (g - 3850)})`}}>
          <Img src={staticFile('ep001/V1_last.png')} style={{width: W, height: H}} />
        </AbsoluteFill>
      </Sequence>
      <AbsoluteFill style={{background: `rgba(2,10,20,${dark})`}} />
      <AiTag o={prog(g, 3704, 3720)} />
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 150, textAlign: 'center', fontFamily: serif, fontWeight: 700, fontSize: 62, color: C.cream, textShadow: '0 6px 30px rgba(0,0,0,0.8)'}}>
        <Word g={g} at={3767}>the</Word> <Word g={g} at={3772}>ground</Word> <Word g={g} at={3781}>had</Word> <Word g={g} at={3803}>already</Word> <Word g={g} at={3815}>started</Word> <Word g={g} at={3825}>to</Word>{' '}
        <Word g={g} at={3833} style={{color: '#E0574F'}}>move.</Word>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- transitions ---------- */
const Fade: React.FC<{children: React.ReactNode; inF: number; outF: number; dur: number; kind?: 'whip' | 'zoom' | 'fade'; dir?: 1 | -1}> = ({children, inF, outF, dur, kind = 'fade', dir = 1}) => {
  const f = useCurrentFrame();
  const a = inF ? prog(f, 0, inF, ease) : 1;
  const b = outF ? prog(f, dur - outF, dur, Easing.in(Easing.cubic)) : 0;
  const o = Math.min(a, 1 - b);
  let t = '';
  let blur = 0;
  if (kind === 'whip') {
    t = `translateX(${(1 - a) * 260 * dir - b * 300 * dir}px)`;
    blur = (1 - a) * 26 + b * 30;
  } else if (kind === 'zoom') {
    t = `scale(${1 + b * 0.35})`;
    blur = b * 18;
  }
  return <AbsoluteFill style={{opacity: o, transform: t, filter: blur > 0.2 ? `blur(${blur}px)` : undefined}}>{children}</AbsoluteFill>;
};

/** Shot in global frames: [from, to) with transition settings. */
const Shot: React.FC<{from: number; to: number; inF?: number; outF?: number; kind?: 'whip' | 'zoom' | 'fade'; dir?: 1 | -1; children: React.ReactNode}> = ({from, to, inF = 8, outF = 8, kind = 'fade', dir = 1, children}) => (
  <Sequence from={from - SEC02_START} durationInFrames={to - from}>
    <Fade inF={inF} outF={outF} dur={to - from} kind={kind} dir={dir}>{children}</Fade>
  </Sequence>
);

export const Ep001Sec02: React.FC = () => (
  <AbsoluteFill style={{background: C.night}}>
    <FontFaces />
    <Shot from={1331} to={1504} inF={10} kind="whip"><A /></Shot>
    <Shot from={1498} to={1723} kind="whip" dir={-1}><B /></Shot>
    <Shot from={1717} to={1938} kind="whip"><Cc /></Shot>
    <Shot from={1932} to={1988} kind="zoom" inF={6}><D /></Shot>
    <Shot from={1982} to={2210} kind="whip"><E /></Shot>
    <Shot from={2205} to={2344} inF={4} kind="zoom"><F /></Shot>
    <Shot from={2338} to={2569} kind="fade" inF={10}><G /></Shot>
    <Shot from={2563} to={2654} kind="whip"><Hh /></Shot>
    <Shot from={2648} to={2780} kind="whip" dir={-1}><I /></Shot>
    <Shot from={2773} to={2972} kind="whip"><J /></Shot>
    <Shot from={2965} to={3070} kind="zoom" inF={6}><K /></Shot>
    <Shot from={3063} to={3340} kind="whip" dir={-1}><Lc /></Shot>
    <Shot from={3333} to={3555} kind="fade" inF={8}><M /></Shot>
    <Shot from={3548} to={3703} kind="fade" inF={10} outF={0}><Nn /></Shot>
    <Shot from={3700} to={3867} inF={0} outF={10}><O /></Shot>
    <Finish />
  </AbsoluteFill>
);
