import React from 'react';
import {AbsoluteFill, interpolate, random, staticFile, useCurrentFrame, Easing} from 'remotion';

export const C = {
  deep: '#042C53',
  ink: '#0C447C',
  night: '#021A33',
  amber: '#EF9F27',
  amberHot: '#FFB648',
  cream: '#F1EFE8',
  muted: '#B5D4F4',
  grid: '#1A4F85',
  blue: '#378ADD',
};

export const serif = "'Lora', Georgia, serif";
export const sans = "'Inter', Arial, sans-serif";

export const FontFaces: React.FC = () => (
  <style>{`
    @font-face { font-family: 'Lora'; src: url('${staticFile('fonts/Lora-Variable.ttf')}'); font-weight: 400 700; }
    @font-face { font-family: 'Inter'; src: url('${staticFile('fonts/Inter-Regular.otf')}'); font-weight: 400; }
    @font-face { font-family: 'Inter'; src: url('${staticFile('fonts/Inter-Medium.otf')}'); font-weight: 500; }
    @font-face { font-family: 'Inter'; src: url('${staticFile('fonts/Inter-SemiBold.otf')}'); font-weight: 600; }
    @font-face { font-family: 'Inter'; src: url('${staticFile('fonts/Inter-Bold.otf')}'); font-weight: 700; }
    @font-face { font-family: 'Inter'; src: url('${staticFile('fonts/Inter-ExtraBold.otf')}'); font-weight: 800; }
    @font-face { font-family: 'Inter'; src: url('${staticFile('fonts/Inter-Black.otf')}'); font-weight: 900; }
  `}</style>
);

export const easeOut = Easing.bezier(0.16, 1, 0.3, 1);
export const easeInOut = Easing.bezier(0.65, 0, 0.35, 1);

/** 0..1 progress between two frames with an expo-like ease. */
export const prog = (f: number, a: number, b: number, ease = easeOut) =>
  interpolate(f, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});

/** Living background: deep-ink radial light, drifting glow, faint parallax grid. */
export const Backdrop: React.FC<{glow?: string; gridShift?: number}> = ({glow = C.ink, gridShift = 0}) => {
  const f = useCurrentFrame();
  const gx = 50 + Math.sin(f / 90) * 12;
  const gy = 40 + Math.cos(f / 110) * 10;
  return (
    <AbsoluteFill style={{background: C.night}}>
      <AbsoluteFill
        style={{
          background: `radial-gradient(ellipse 70% 60% at ${gx}% ${gy}%, ${glow} 0%, ${C.deep} 45%, ${C.night} 100%)`,
        }}
      />
      <AbsoluteFill
        style={{
          opacity: 0.18,
          backgroundImage: `linear-gradient(${C.grid} 1px, transparent 1px), linear-gradient(90deg, ${C.grid} 1px, transparent 1px)`,
          backgroundSize: '96px 96px',
          backgroundPosition: `${-gridShift}px ${f * 0.15}px`,
          maskImage: 'radial-gradient(ellipse 80% 70% at 50% 50%, black 30%, transparent 85%)',
        }}
      />
    </AbsoluteFill>
  );
};

/** Film grain + vignette on top of everything. */
export const Finish: React.FC = () => {
  const f = useCurrentFrame();
  const seed = Math.floor(f / 2);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <svg width="1920" height="1080" style={{position: 'absolute', opacity: 0.09, mixBlendMode: 'overlay'}}>
        <filter id={`grain${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={seed} />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width="1920" height="1080" filter={`url(#grain${seed})`} />
      </svg>
      <AbsoluteFill
        style={{background: 'radial-gradient(ellipse 75% 75% at 50% 50%, transparent 55%, rgba(0,0,0,0.55) 100%)'}}
      />
    </AbsoluteFill>
  );
};

/** Camera: animated push/pan with optional handheld micro-drift. */
export const Camera: React.FC<{
  children: React.ReactNode;
  from?: {s: number; x: number; y: number; r?: number};
  to?: {s: number; x: number; y: number; r?: number};
  dur: number;
  drift?: boolean;
}> = ({children, from = {s: 1, x: 0, y: 0}, to = {s: 1.06, x: 0, y: 0}, dur, drift = true}) => {
  const f = useCurrentFrame();
  const p = prog(f, 0, dur, easeInOut);
  const s = from.s + (to.s - from.s) * p;
  const x = from.x + (to.x - from.x) * p + (drift ? Math.sin(f / 37) * 3 : 0);
  const y = from.y + (to.y - from.y) * p + (drift ? Math.cos(f / 43) * 2 : 0);
  const r = (from.r ?? 0) + ((to.r ?? 0) - (from.r ?? 0)) * p;
  return (
    <AbsoluteFill style={{transform: `translate(${x}px, ${y}px) scale(${s}) rotate(${r}deg)`, transformOrigin: '50% 50%'}}>
      {children}
    </AbsoluteFill>
  );
};

/** Whip transition wrapper: fades/blur-slides a scene in and out. */
export const Whip: React.FC<{children: React.ReactNode; dur: number; inF?: number; outF?: number; dir?: 1 | -1}> = ({
  children,
  dur,
  inF = 10,
  outF = 10,
  dir = 1,
}) => {
  const f = useCurrentFrame();
  const pin = prog(f, 0, inF);
  const pout = prog(f, dur - outF, dur, Easing.in(Easing.cubic));
  const x = (1 - pin) * 220 * dir - pout * 260 * dir;
  const blur = (1 - pin) * 18 + pout * 22;
  const o = Math.min(pin, 1 - pout);
  return (
    <AbsoluteFill style={{opacity: o, transform: `translateX(${x}px)`, filter: `blur(${blur}px)`}}>{children}</AbsoluteFill>
  );
};

/** Text that rises in word by word with a soft blur. */
export const Rise: React.FC<{text: string; start: number; style?: React.CSSProperties; stagger?: number}> = ({
  text,
  start,
  style,
  stagger = 3,
}) => {
  const f = useCurrentFrame();
  const words = text.split(' ');
  return (
    <div style={{display: 'flex', flexWrap: 'wrap', gap: '0 0.28em', ...style}}>
      {words.map((w, i) => {
        const p = prog(f, start + i * stagger, start + i * stagger + 18);
        return (
          <span
            key={i}
            style={{
              display: 'inline-block',
              opacity: p,
              transform: `translateY(${(1 - p) * 40}px)`,
              filter: `blur(${(1 - p) * 8}px)`,
            }}
          >
            {w}
          </span>
        );
      })}
    </div>
  );
};

/** Rolling number counter with tabular digits. */
export const Counter: React.FC<{value: number; start: number; end: number; prefix?: string; style?: React.CSSProperties}> = ({
  value,
  start,
  end,
  prefix = '$',
  style,
}) => {
  const f = useCurrentFrame();
  const p = prog(f, start, end, Easing.out(Easing.cubic));
  const v = Math.round(value * p);
  return <span style={{fontVariantNumeric: 'tabular-nums', ...style}}>{prefix + v.toLocaleString('en-US')}</span>;
};

export const jitter = (f: number, seed: string, amt: number) => (random(`${seed}-${Math.floor(f / 2)}`) - 0.5) * amt;
