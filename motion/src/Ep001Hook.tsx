/* Ep 001 hook (0:00–0:44.35), final-quality motion, every event keyed to narration v2 word times (30 fps). */
import React from 'react';
import {AbsoluteFill, Easing, interpolate, OffthreadVideo, random, Sequence, spring, staticFile, useCurrentFrame} from 'remotion';
import {Backdrop, C, Finish, FontFaces, prog, sans, serif} from './brand';

export const EP1_HOOK_FRAMES = 1331;
const W = 1920;
const H = 1080;
const ease = Easing.bezier(0.16, 1, 0.3, 1);
const inOut = Easing.bezier(0.65, 0, 0.35, 1);
const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const lerp = (g: number, a: number, b: number, v0: number, v1: number, e = inOut) => interpolate(g, [a, b], [v0, v1], {...cl, easing: e});
const RED = '#E0574F';

/* global frame inside a Sequence */
const useG = (off: number) => useCurrentFrame() + off;

/* ---------- shared bits ---------- */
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

const Kicker: React.FC<{g: number; at: number; text: string; color?: string; size?: number}> = ({g, at, text, color = C.amber, size = 28}) => {
  const p = prog(g, at, at + 22);
  return (
    <div style={{fontFamily: sans, fontWeight: 700, fontSize: size, letterSpacing: `${0.22 + (1 - p) * 0.35}em`, color, opacity: p, textTransform: 'uppercase', whiteSpace: 'nowrap'}}>
      {text}
    </div>
  );
};

/** Word that lands exactly on its narration frame (2-3 frames early). */
const Word: React.FC<{g: number; at: number; children: React.ReactNode; style?: React.CSSProperties}> = ({g, at, children, style}) => {
  const p = prog(g, at - 3, at + 12, ease);
  return (
    <span style={{display: 'inline-block', opacity: p, transform: `translateY(${(1 - p) * 34}px)`, filter: `blur(${(1 - p) * 7}px)`, ...style}}>
      {children}
    </span>
  );
};

const fmtM = (v: number) => `$${Math.round(v)}M`;

/* ============ S1 0–150: closed store, rain, windows go dark on "close" ============ */
const S1: React.FC = () => {
  const g = useG(0);
  const panel = prog(g, 12, 34, ease);
  return (
    <AbsoluteFill>
      <OffthreadVideo src={staticFile('ep001/P01_plate.mp4')} muted style={{filter: 'brightness(1.18) contrast(1.06)'}} />
      <AbsoluteFill style={{background: 'linear-gradient(0deg, rgba(2,26,51,0.7) 0%, rgba(2,26,51,0.2) 34%, rgba(2,26,51,0) 55%)', opacity: panel}} />
      <AiTag o={prog(g, 4, 20)} />
      <div style={{position: 'absolute', right: 110, bottom: 150, display: 'flex', flexDirection: 'column', gap: 18, alignItems: 'flex-end', textAlign: 'right'}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 18}}>
          <div style={{width: 6, height: 34, background: C.amber, transform: `scaleY(${panel})`}} />
          <Kicker g={g} at={14} text="March 2018" />
        </div>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 74, lineHeight: 1.08, color: C.cream, whiteSpace: 'nowrap', textShadow: '0 6px 30px rgba(0,0,0,0.6)'}}>
          <Word g={g} at={66}>Toys “R” Us</Word> <Word g={g} at={81}>asks</Word> <Word g={g} at={89}>the</Word> <Word g={g} at={93}>court</Word>
          <br />
          <Word g={g} at={104}>to</Word> <Word g={g} at={110}>let</Word> <Word g={g} at={115}>it</Word>{' '}
          <Word g={g} at={120} style={{color: C.amber}}>close.</Word>
        </div>
      </div>
    </AbsoluteFill>
  );
};

/* ============ S2 145–272: 735 stores, all lights go out ============ */
const COLS = 35;
const ROWS = 21; // 35 x 21 = 735
const S2: React.FC = () => {
  const g = useG(145);
  const cam = lerp(g, 145, 200, 2.6, 1, ease);
  const camY = lerp(g, 145, 200, -40, 0, ease);
  const n = Math.round(735 * prog(g, 151, 200, Easing.out(Easing.cubic)));
  const cw = 32;
  const ch = 20;
  const gap = 9;
  const gw = COLS * (cw + gap) - gap;
  const gh = ROWS * (ch + gap) - gap;
  return (
    <AbsoluteFill>
      <Backdrop />
      <AbsoluteFill style={{transform: `translateY(${camY}px) scale(${cam})`, transformOrigin: '50% 58%'}}>
        <div style={{position: 'absolute', left: (W - gw) / 2, top: 345, width: gw, height: gh}}>
          {Array.from({length: COLS * ROWS}, (_, i) => {
            const c = i % COLS;
            const r = Math.floor(i / COLS);
            const dc = Math.hypot(c - COLS / 2, (r - ROWS / 2) * 1.4);
            const on = prog(g, 146 + dc * 0.9, 156 + dc * 0.9);
            // lights out: a wave sweeping left -> right on "stores." (227-255)
            const off = prog(g, 226 + c * 0.75 + random(`o${i}`) * 5, 232 + c * 0.75 + random(`o${i}`) * 5);
            const lit = on * (1 - off);
            return (
              <div key={i} style={{position: 'absolute', left: c * (cw + gap), top: r * (ch + gap), width: cw, height: ch, borderRadius: 4, opacity: on,
                background: `rgba(26,79,133,${0.55 + 0.2 * (1 - lit)})`, boxShadow: lit > 0.05 ? `0 0 ${14 * lit}px rgba(239,159,39,${0.55 * lit})` : 'none'}}>
                <div style={{position: 'absolute', left: 5, right: 5, top: 7, bottom: 4, borderRadius: 2, background: `rgba(255,182,72,${0.08 + 0.92 * lit})`}} />
              </div>
            );
          })}
        </div>
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 0, right: 0, top: 92, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6}}>
        <div style={{fontFamily: sans, fontWeight: 900, fontSize: 168, lineHeight: 1, color: g > 240 ? C.cream : C.amber, fontVariantNumeric: 'tabular-nums', opacity: prog(g, 150, 156),
          textShadow: `0 0 ${60 * (1 - prog(g, 228, 250))}px rgba(239,159,39,0.45)`}}>
          {n}
        </div>
        <Kicker g={g} at={208} text="U.S. stores · every one of them" color={C.cream} size={30} />
      </div>
      <Source g={g} at={215} text="Wind-down motion, U.S. Bankruptcy Court (E.D. Va.), March 15, 2018" />
    </AbsoluteFill>
  );
};

/* ============ S3 267–487: $4.9B of debt ============ */
const S3: React.FC = () => {
  const g = useG(267);
  const v = 4.9 * prog(g, 381, 424, Easing.out(Easing.cubic));
  const land = spring({frame: g - 424, fps: 30, config: {damping: 11, mass: 0.6, stiffness: 170}});
  const col = prog(g, 381, 440, Easing.out(Easing.cubic));
  const push = lerp(g, 267, 487, 1.0, 1.07);
  const arrow = prog(g, 322, 352, ease);
  return (
    <AbsoluteFill>
      <Backdrop />
      <AbsoluteFill style={{transform: `scale(${push})`}}>
        {/* the debt column rising behind the number */}
        <div style={{position: 'absolute', left: W / 2 - 520, width: 1040, bottom: 0, height: 760 * col, background: 'radial-gradient(ellipse 50% 70% at 50% 100%, rgba(224,87,79,0.42) 0%, rgba(150,40,30,0.18) 45%, rgba(2,26,51,0) 75%)'}} />
        {/* date rail: Sep 2017 <- Mar 2018 */}
        <div style={{position: 'absolute', left: 560, top: lerp(g, 368, 392, 500, 150, ease), width: 800, opacity: prog(g, 268, 290), transform: `scale(${lerp(g, 368, 392, 1.45, 1, ease)})`}}>
          <div style={{position: 'absolute', left: 0, right: 0, top: 22, height: 3, background: C.grid}} />
          <div style={{position: 'absolute', left: 0, top: 10, width: 26, height: 26, borderRadius: 13, background: C.amber, transform: `scale(${prog(g, 278, 292, ease)})`}} />
          <div style={{position: 'absolute', right: 0, top: 13, width: 20, height: 20, borderRadius: 10, background: C.cream}} />
          <div style={{position: 'absolute', left: -60, top: 52, whiteSpace: 'nowrap', fontFamily: sans, fontWeight: 700, fontSize: 24, letterSpacing: '0.12em', color: C.amber, opacity: prog(g, 280, 298)}}>SEPT 2017 · CHAPTER 11</div>
          <div style={{position: 'absolute', right: -40, top: 52, fontFamily: sans, fontWeight: 600, fontSize: 24, letterSpacing: '0.12em', color: C.muted}}>MARCH 2018</div>
          <svg width="800" height="60" style={{position: 'absolute', left: 0, top: -48, overflow: 'visible'}}>
            <path d={`M ${780} 40 Q 400 ${-20} ${30} 40`} stroke={C.muted} strokeWidth={3} fill="none" strokeDasharray="900" strokeDashoffset={900 * (1 - arrow)} />
          </svg>
          <div style={{position: 'absolute', left: 0, right: 0, top: -72, textAlign: 'center', fontFamily: serif, fontStyle: 'italic', fontSize: 30, color: C.muted, opacity: arrow}}>almost six months earlier</div>
        </div>
        <div style={{position: 'absolute', left: 0, right: 0, top: 360, display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
          <div style={{fontFamily: sans, fontWeight: 900, fontSize: 330, lineHeight: 1, color: C.amber, fontVariantNumeric: 'tabular-nums', letterSpacing: '-0.02em',
            opacity: prog(g, 379, 384), transform: `scale(${g < 424 ? 1 : 1 + 0.06 * (1 - land)})`, textShadow: '0 0 90px rgba(239,159,39,0.35), 0 20px 60px rgba(0,0,0,0.5)'}}>
            ${v.toFixed(1)}B
          </div>
          <div style={{marginTop: 18}}>
            <Kicker g={g} at={444} text="of debt" color={C.cream} size={44} />
          </div>
        </div>
      </AbsoluteFill>
      <Source g={g} at={430} text="CNBC, September 18, 2017 (bankruptcy filing)" />
    </AbsoluteFill>
  );
};

/* ============ S4 482–540: "Here's what that debt did." ============ */
const S4: React.FC = () => {
  const g = useG(482);
  const s = lerp(g, 482, 540, 1.0, 1.06);
  return (
    <AbsoluteFill>
      <Backdrop />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', transform: `scale(${s})`}}>
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 104, color: C.cream, display: 'flex', gap: '0 0.28em'}}>
          <Word g={g} at={482}>Here’s</Word> <Word g={g} at={492}>what</Word> <Word g={g} at={497}>that</Word>{' '}
          <Word g={g} at={503} style={{color: C.amber}}>debt</Word> <Word g={g} at={511}>did.</Word>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* ============ S5 533–885: operating profit vs interest, then dive into the $3M gap ============ */
const BAR_X = 230;
const BAR_W = 1260; // = $460M
const Y1 = 430;
const Y2 = 640;
const BH = 120;
const S5: React.FC = () => {
  const g = useG(533);
  const p1 = prog(g, 624, 660, ease);
  const p2 = prog(g, 804, 843, ease);
  const w1 = BAR_W * p1;
  const w2 = BAR_W * (457 / 460) * p2;
  const s1 = spring({frame: g - 660, fps: 30, config: {damping: 13, mass: 0.5}});
  const s2 = spring({frame: g - 843, fps: 30, config: {damping: 13, mass: 0.5}});
  // dive: bar 2 slides up against bar 1, then the camera pushes 10x into the bar ends, where they differ by $3M
  const join = prog(g, 844, 858, inOut);
  const lift = (Y2 - (Y1 + BH)) * join;
  const Z = 14;
  const z = interpolate(g, [850, 870], [1, Z], {...cl, easing: Easing.bezier(0.7, 0, 0.2, 1)});
  const e1 = BAR_X + BAR_W;
  const e2 = BAR_X + BAR_W * (457 / 460);
  const fx = (e1 + e2) / 2;
  const fy = Y1 + BH;
  const drift = lerp(g, 533, 846, 0, -30);
  const gapTag = spring({frame: g - 868, fps: 30, config: {damping: 10, mass: 0.5}});
  const dim = prog(g, 846, 860);
  const sx1 = W / 2 + (e1 - fx) * Z; // screen x of bar ends once fully zoomed
  const sx2 = W / 2 + (e2 - fx) * Z;
  return (
    <AbsoluteFill>
      <Backdrop />
      <AbsoluteFill style={{transformOrigin: `${fx}px ${fy}px`, transform: `translate(${(W / 2 - fx) * ((z - 1) / (Z - 1)) + drift * (1 - dim)}px, ${(H / 2 - fy) * ((z - 1) / (Z - 1))}px) scale(${z})`, filter: `blur(${Math.max(0, Math.sin(Math.PI * prog(g, 850, 870)) * 3)}px)`}}>
        <div style={{position: 'absolute', left: BAR_X, top: 150, opacity: prog(g, 536, 556) * (1 - dim)}}>
          <div style={{fontFamily: serif, fontWeight: 700, fontSize: 62, color: C.cream}}>
            <Word g={g} at={536}>Fiscal 2016</Word>
          </div>
          <div style={{marginTop: 6, fontFamily: sans, fontWeight: 500, fontSize: 28, color: C.muted}}>
            <Word g={g} at={540}>the last full year before bankruptcy</Word>
          </div>
        </div>
        {/* bar 1 */}
        <div style={{position: 'absolute', left: BAR_X, top: Y1 - 50, fontFamily: sans, fontWeight: 700, fontSize: 26, letterSpacing: '0.18em', color: C.cream, opacity: prog(g, 612, 628) * (1 - dim)}}>OPERATING PROFIT</div>
        <div style={{position: 'absolute', left: BAR_X, top: Y1, height: BH, width: w1 * (1 + 0.012 * (1 - s1) * (g > 660 ? 1 : 0)), background: `linear-gradient(180deg, #FFFDF6 0%, ${C.cream} 45%, #CFC9BA 100%)`, borderRadius: 5 * (1 - dim), boxShadow: '0 24px 60px rgba(0,0,0,0.45)'}} />
        <div style={{position: 'absolute', left: BAR_X + w1 + 28, top: Y1 + 18, fontFamily: sans, fontWeight: 900, fontSize: 76, color: C.cream, opacity: p1 * (1 - dim), fontVariantNumeric: 'tabular-nums'}}>{fmtM(460 * p1)}</div>
        {/* bar 2 */}
        <div style={{position: 'absolute', left: BAR_X, top: Y2 - 50, fontFamily: sans, fontWeight: 700, fontSize: 26, letterSpacing: '0.18em', color: C.amber, opacity: prog(g, 766, 782) * (1 - dim)}}>INTEREST BILL</div>
        <div style={{position: 'absolute', left: BAR_X, top: Y2 - lift, height: BH, width: w2 * (1 + 0.012 * (1 - s2) * (g > 843 ? 1 : 0)), background: `linear-gradient(180deg, ${C.amberHot} 0%, ${C.amber} 45%, #B06F10 100%)`, borderRadius: 5 * (1 - dim), boxShadow: '0 24px 60px rgba(0,0,0,0.45), 0 0 50px rgba(239,159,39,0.25)'}} />
        <div style={{position: 'absolute', left: BAR_X + w2 + 28, top: Y2 + 18, fontFamily: sans, fontWeight: 900, fontSize: 76, color: C.amber, opacity: p2 * (1 - dim), fontVariantNumeric: 'tabular-nums'}}>{fmtM(457 * p2)}</div>
              </AbsoluteFill>
      {/* the $3M gap, drawn in screen space once we are zoomed in */}
      <AbsoluteFill style={{opacity: prog(g, 866, 872)}}>
        <div style={{position: 'absolute', left: sx2 + 4, top: H / 2 + 60, width: sx1 - sx2 - 8, height: 4, background: C.cream, transform: `scaleX(${prog(g, 866, 874, ease)})`}} />
        <div style={{position: 'absolute', left: sx2 + 2, top: H / 2 + 44, width: 4, height: 36, background: C.cream}} />
        <div style={{position: 'absolute', left: sx1 - 6, top: H / 2 + 44, width: 4, height: 36, background: C.cream}} />
        <div style={{position: 'absolute', left: sx1 + 60, top: H / 2 - 150, display: 'flex', flexDirection: 'column', gap: 10, transform: `scale(${0.7 + 0.3 * gapTag})`, transformOrigin: 'left center'}}>
          <div style={{background: C.amber, color: C.night, fontFamily: sans, fontWeight: 900, fontSize: 76, padding: '8px 28px', borderRadius: 10, boxShadow: '0 20px 60px rgba(0,0,0,0.5)', whiteSpace: 'nowrap'}}>$3M left</div>
          <div style={{fontFamily: sans, fontWeight: 700, fontSize: 28, color: C.night, background: 'rgba(241,239,232,0.9)', padding: '6px 14px', borderRadius: 6, alignSelf: 'flex-start'}}>after the interest bill</div>
        </div>
        <div style={{position: 'absolute', left: 110, top: H / 2 - 150, fontFamily: sans, fontWeight: 800, fontSize: 30, letterSpacing: '0.16em', color: C.night}}>OPERATING PROFIT $460M</div>
        <div style={{position: 'absolute', left: 110, top: H / 2 + 110, fontFamily: sans, fontWeight: 800, fontSize: 30, letterSpacing: '0.16em', color: C.night}}>INTEREST BILL $457M</div>
      </AbsoluteFill>
      <div style={{opacity: 1 - dim}}>
        <Source g={g} at={630} text="Toys “R” Us, Inc. Form 10-K, fiscal year ended January 28, 2017" />
      </div>
    </AbsoluteFill>
  );
};

/* ============ S6 880–1058: 99 cents of every dollar ============ */
const S6: React.FC = () => {
  const g = useG(880);
  const enter = prog(g, 880, 900, ease);
  const fill = prog(g, 928, 962, Easing.inOut(Easing.cubic));
  const cents = Math.round(99 * fill);
  const lastPulse = 0.5 + 0.5 * Math.sin((g - 990) / 4);
  const cell = 56;
  const gp = 8;
  const gx = 1060;
  const gy = 250;
  const s = lerp(g, 880, 1058, 1.04, 1.0);
  return (
    <AbsoluteFill>
      <Backdrop glow="#3a2a10" />
      <AbsoluteFill style={{transform: `scale(${s})`}}>
        <div style={{position: 'absolute', left: 150, top: 300, opacity: enter}}>
          <Kicker g={g} at={884} text="Interest expense" color={C.amber} />
          <div style={{fontFamily: sans, fontWeight: 900, fontSize: 290, lineHeight: 0.95, color: C.amber, fontVariantNumeric: 'tabular-nums', marginTop: 10, textShadow: '0 0 80px rgba(239,159,39,0.3)'}}>
            {cents}¢
          </div>
          <div style={{fontFamily: serif, fontSize: 52, lineHeight: 1.2, color: C.cream, marginTop: 18, maxWidth: 760}}>
            <Word g={g} at={962}>of</Word> <Word g={g} at={965}>every</Word> <Word g={g} at={975}>$1</Word> <Word g={g} at={994}>earned</Word>{' '}
            <Word g={g} at={1003}>from</Word> <Word g={g} at={1008}>operations</Word>
          </div>
        </div>
        {/* $1 = 100 cents */}
        <div style={{position: 'absolute', left: gx, top: gy, width: 10 * cell + 9 * gp, height: 10 * cell + 9 * gp}}>
          {Array.from({length: 100}, (_, i) => {
            const c = i % 10;
            const r = Math.floor(i / 10);
            const appear = prog(g, 884 + (r + c) * 0.9, 896 + (r + c) * 0.9, ease);
            const isLast = i === 99;
            const turned = !isLast && prog(g, 928 + i * 0.3, 934 + i * 0.3) > 0.5;
            const bg = isLast ? C.cream : turned ? C.amber : 'rgba(241,239,232,0.16)';
            return (
              <div key={i} style={{position: 'absolute', left: c * (cell + gp), top: r * (cell + gp), width: cell, height: cell, borderRadius: 8, background: bg, opacity: appear,
                transform: `scale(${0.6 + 0.4 * appear})`, boxShadow: isLast && g > 990 ? `0 0 ${20 + 20 * lastPulse}px rgba(241,239,232,0.6)` : 'none'}} />
            );
          })}
          <div style={{position: 'absolute', right: -14, bottom: -86, fontFamily: sans, fontWeight: 700, fontSize: 24, letterSpacing: '0.1em', color: C.cream, opacity: prog(g, 990, 1006), whiteSpace: 'nowrap', textAlign: 'right'}}>
            ↑ 1¢ LEFT OVER
          </div>
          <div style={{position: 'absolute', left: 0, top: -58, fontFamily: sans, fontWeight: 700, fontSize: 26, letterSpacing: '0.2em', color: C.muted, opacity: enter}}>$1 OF OPERATING PROFIT</div>
        </div>
      </AbsoluteFill>
      <Source g={g} at={960} text="Our arithmetic: $457M interest ÷ $460M operating profit (10-K, fiscal 2016)" />
    </AbsoluteFill>
  );
};

/* ============ S7 1053–1210: "Everyone says Amazon killed…" over the empty aisle ============ */
const S7: React.FC = () => {
  const g = useG(1053);
  const strike = prog(g, 1158, 1170, Easing.inOut(Easing.cubic));
  const hurt = prog(g, 1163, 1176, ease);
  const shade = prog(g, 1050, 1068);
  return (
    <AbsoluteFill>
      <OffthreadVideo src={staticFile('ep001/P02_plate.mp4')} muted />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse 70% 70% at 50% 45%, rgba(2,26,51,0.35) 0%, rgba(2,26,51,0.8) 100%)', opacity: shade}} />
      <AiTag o={shade} />
      <AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center', flexDirection: 'column', gap: 118, paddingTop: 170}}>
        <Kicker g={g} at={1053} text="Everyone says" color={C.muted} size={30} />
        <div style={{fontFamily: serif, fontWeight: 700, fontSize: 118, color: C.cream, textShadow: '0 10px 40px rgba(0,0,0,0.7)', whiteSpace: 'nowrap', position: 'relative'}}>
          <Word g={g} at={1072}>Amazon</Word>{' '}
          <span style={{position: 'relative', display: 'inline-block'}}>
            <span style={{opacity: 1 - 0.55 * strike}}><Word g={g} at={1094}>killed</Word></span>
            <span style={{position: 'absolute', left: -6, right: -6, top: '54%', height: 12, background: C.amber, borderRadius: 6, transform: `scaleX(${strike}) rotate(-3deg)`, transformOrigin: 'left center'}} />
            <span style={{position: 'absolute', left: '50%', top: -96, transform: `translate(-50%, ${(1 - hurt) * 20}px) rotate(-4deg)`, opacity: hurt, fontStyle: 'italic', color: C.amber, fontSize: 96}}>hurt</span>
          </span>{' '}
          <Word g={g} at={1105}>Toys</Word> <Word g={g} at={1113}>“R”</Word> <Word g={g} at={1118}>Us.</Word>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* ============ S8 1206–1296: $457M, the number that made the wound fatal ============ */
const S8: React.FC = () => {
  const g = useG(1206);
  const slam = spring({frame: g - 1228, fps: 30, config: {damping: 9, mass: 0.7, stiffness: 190}});
  const shake = g >= 1228 && g < 1238 ? Math.sin((g - 1228) * 2.4) * (1238 - g) * 1.6 : 0;
  const red = prog(g, 1268, 1290);
  const col = `rgb(${Math.round(239 + (224 - 239) * red)}, ${Math.round(159 + (87 - 159) * red)}, ${Math.round(39 + (79 - 39) * red)})`;
  const push = lerp(g, 1228, 1296, 1, 1.05);
  return (
    <AbsoluteFill style={{background: '#01101F'}}>
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 14, transform: `translate(${shake}px, ${shake * 0.5}px) scale(${push})`}}>
        <div style={{fontFamily: sans, fontWeight: 700, fontSize: 30, letterSpacing: '0.3em', color: C.muted, opacity: prog(g, 1212, 1226)}}>BUT THIS IS THE NUMBER</div>
        <div style={{fontFamily: sans, fontWeight: 900, fontSize: 300, lineHeight: 1, color: col, opacity: g >= 1227 ? 1 : 0, transform: `scale(${1.5 - 0.5 * slam})`,
          textShadow: `0 0 ${70 + 40 * red}px rgba(${red > 0.5 ? '224,87,79' : '239,159,39'},0.45)`}}>
          $457M
        </div>
        <div style={{fontFamily: serif, fontStyle: 'italic', fontSize: 62, color: C.cream, display: 'flex', gap: '0 0.28em'}}>
          <Word g={g} at={1237}>that</Word> <Word g={g} at={1242}>made</Word> <Word g={g} at={1252}>the</Word> <Word g={g} at={1256}>wound</Word>{' '}
          <Word g={g} at={1268} style={{color: RED, fontWeight: 700}}>fatal.</Word>
        </div>
      </AbsoluteFill>
      <Source g={g} at={1240} text="Interest expense, fiscal 2016 · Toys “R” Us 10-K" />
    </AbsoluteFill>
  );
};

/* ============ S9 1294–1331: channel sting ============ */
const S9: React.FC = () => {
  const g = useG(1294);
  const p = spring({frame: g - 1295, fps: 30, config: {damping: 14, mass: 0.6}});
  const bars = [0.35, 0.55, 0.78, 1.0, 0.62, 0.3];
  return (
    <AbsoluteFill style={{background: C.night, justifyContent: 'center', alignItems: 'center', flexDirection: 'column', gap: 18}}>
      <div style={{display: 'flex', alignItems: 'flex-end', gap: 12, height: 70}}>
        {bars.map((b, i) => (
          <div key={i} style={{width: 26, height: 70 * b * prog(g, 1295 + i * 2, 1307 + i * 2, ease), background: i === 5 ? RED : i === 4 ? C.amber : C.cream, borderRadius: 3}} />
        ))}
      </div>
      <div style={{fontFamily: sans, fontWeight: 800, fontSize: 64, letterSpacing: `${0.34 - 0.08 * p}em`, color: C.cream, opacity: p}}>
        RUIN <span style={{color: C.amber}}>&amp;</span> REVENUE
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

export const Ep001Hook: React.FC = () => (
  <AbsoluteFill style={{background: C.night}}>
    <FontFaces />
    <Sequence from={0} durationInFrames={152}><Fade inF={0} outF={8} dur={152} kind="zoom"><S1 /></Fade></Sequence>
    <Sequence from={145} durationInFrames={127}><Fade inF={8} outF={8} dur={127} kind="whip"><S2 /></Fade></Sequence>
    <Sequence from={265} durationInFrames={222}><Fade inF={8} outF={7} dur={222} kind="whip" dir={-1}><S3 /></Fade></Sequence>
    <Sequence from={481} durationInFrames={58}><Fade inF={6} outF={8} dur={58} kind="whip"><S4 /></Fade></Sequence>
    <Sequence from={532} durationInFrames={350}><Fade inF={8} outF={6} dur={350}><S5 /></Fade></Sequence>
    <Sequence from={878} durationInFrames={176}><Fade inF={8} outF={8} dur={176}><S6 /></Fade></Sequence>
    <Sequence from={1053} durationInFrames={153}><Fade inF={8} outF={0} dur={153}><S7 /></Fade></Sequence>
    <Sequence from={1206} durationInFrames={90}><Fade inF={0} outF={0} dur={90}><S8 /></Fade></Sequence>
    <Sequence from={1294} durationInFrames={37}><Fade inF={0} outF={0} dur={37}><S9 /></Fade></Sequence>
    <Finish />
  </AbsoluteFill>
);
