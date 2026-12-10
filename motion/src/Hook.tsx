import React from 'react';
import {AbsoluteFill, Easing, interpolate, Sequence, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {evolvePath} from '@remotion/paths';
import {Backdrop, C, Camera, Counter, Finish, FontFaces, prog, Rise, sans, serif, Whip, easeOut} from './brand';

const center: React.CSSProperties = {justifyContent: 'center', alignItems: 'center'};

const Kicker: React.FC<{text: string; start: number; color?: string}> = ({text, start, color = C.muted}) => {
  const f = useCurrentFrame();
  const p = prog(f, start, start + 24);
  return (
    <div
      style={{
        fontFamily: sans,
        fontWeight: 600,
        fontSize: 30,
        letterSpacing: `${0.2 + (1 - p) * 0.4}em`,
        color,
        opacity: p,
        textTransform: 'uppercase',
      }}
    >
      {text}
    </div>
  );
};

/* ---------- S1: the two numbers ---------- */
const NumRow: React.FC<{label: string; value: number; start: number; end: number; color: string; show: number}> = ({label, value, start, end, color, show}) => (
  <div style={{display: 'flex', flexDirection: 'column', opacity: show, transform: `translateY(${(1 - show) * 60}px)`}}>
    <div style={{fontFamily: sans, fontWeight: 700, fontSize: 30, letterSpacing: '0.22em', color, opacity: 0.85, marginBottom: 4}}>{label}</div>
    <Counter value={value} start={start} end={end} style={{fontFamily: sans, fontWeight: 800, fontSize: 158, color, letterSpacing: '-0.02em', lineHeight: 1}} />
  </div>
);

const Numbers: React.FC = () => {
  const f = useCurrentFrame();
  const first = prog(f, 10, 30);
  const second = prog(f, 110, 135);
  const bracket = prog(f, 205, 240);
  const tag = spring({frame: f - 236, fps: 30, config: {damping: 12, mass: 0.6}});
  const glow = prog(f, 190, 230);
  const path = 'M 0 0 L 44 0 L 44 236 L 0 236';
  const ev = evolvePath(bracket, path);
  return (
    <AbsoluteFill>
      <Backdrop />
      <Camera dur={330} from={{s: 1.0, x: 30, y: 30}} to={{s: 1.07, x: -50, y: -10}}>
        <AbsoluteFill style={{...center, flexDirection: 'column', gap: 34}}>
          <Kicker text={'Toys "R" Us · fiscal 2016'} start={4} />
          <div style={{position: 'relative', display: 'flex', flexDirection: 'column', gap: 30, marginRight: 260}}>
            <NumRow label="OPERATING PROFIT" value={460000000} start={16} end={80} color={C.cream} show={first} />
            <div style={{textShadow: `0 0 ${50 * glow}px rgba(239,159,39,0.45)`}}>
              <NumRow label="INTEREST BILL" value={457000000} start={118} end={185} color={C.amber} show={second} />
            </div>
            <svg width="70" height="250" style={{position: 'absolute', right: -80, top: 70, overflow: 'visible'}} viewBox="-4 -4 60 244">
              <path d={path} stroke={C.amber} strokeWidth={6} fill="none" strokeLinecap="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
            </svg>
            <div
              style={{
                position: 'absolute', right: -310, top: 160, transform: `scale(${tag})`, transformOrigin: 'left center',
                background: C.amber, color: C.deep, fontFamily: sans, fontWeight: 800, fontSize: 46, padding: '10px 24px', borderRadius: 10,
                boxShadow: '0 20px 60px rgba(0,0,0,0.45)', whiteSpace: 'nowrap',
              }}
            >
              $3M left
            </div>
          </div>
          <div style={{fontFamily: sans, fontSize: 22, color: C.muted, opacity: prog(f, 250, 280) * 0.8}}>
            Source: Toys "R" Us, Inc. Form 10-K, fiscal year ended January 28, 2017
          </div>
        </AbsoluteFill>
      </Camera>
    </AbsoluteFill>
  );
};

/* ---------- S2: 99 cents ---------- */
const NinetyNine: React.FC = () => {
  const f = useCurrentFrame();
  const pop = spring({frame: f - 4, fps: 30, config: {damping: 14, mass: 0.9}});
  const glow = 0.25 + 0.15 * Math.sin(f / 6);
  return (
    <AbsoluteFill>
      <Backdrop glow="#3a2a10" />
      <Camera dur={130} from={{s: 1.15, x: 0, y: 0}} to={{s: 1.0, x: 0, y: 0}}>
        <AbsoluteFill style={{...center, flexDirection: 'row', gap: 70}}>
          <div
            style={{
              fontFamily: sans,
              fontWeight: 900,
              fontSize: 420,
              color: C.amber,
              lineHeight: 0.9,
              transform: `scale(${0.6 + 0.4 * pop})`,
              textShadow: `0 0 80px rgba(239,159,39,${glow})`,
            }}
          >
            99¢
          </div>
          <div style={{display: 'flex', flexDirection: 'column', gap: 14, maxWidth: 760}}>
            <Rise text="of every dollar it earned from operations" start={14} style={{fontFamily: serif, fontSize: 64, color: C.cream, lineHeight: 1.15}} />
            <Rise text="was matched by interest." start={46} style={{fontFamily: serif, fontSize: 64, color: C.amber, fontStyle: 'italic', lineHeight: 1.15}} />
            <div style={{fontFamily: sans, fontSize: 22, color: C.muted, opacity: prog(f, 70, 95) * 0.8}}>
              Interest expense $457M ÷ operating earnings $460M · our arithmetic
            </div>
          </div>
        </AbsoluteFill>
      </Camera>
    </AbsoluteFill>
  );
};

/* ---------- S3: the myth ---------- */
const Myth: React.FC = () => {
  const f = useCurrentFrame();
  const card = prog(f, 0, 30);
  const strike = prog(f, 78, 100, Easing.inOut(Easing.cubic));
  const tilt = interpolate(f, [0, 200], [18, -6]);
  const shake = f > 100 && f < 108 ? Math.sin(f * 3) * 6 : 0;
  return (
    <AbsoluteFill>
      <Backdrop />
      <Camera dur={200} from={{s: 1.0, x: 0, y: 0}} to={{s: 1.08, x: 0, y: -20}}>
        <AbsoluteFill style={{...center, flexDirection: 'column', gap: 44, perspective: 1400}}>
          <Kicker text="Everyone says" start={4} />
          <div
            style={{
              transform: `rotateX(${tilt}deg) translateY(${(1 - card) * 120}px) translateX(${shake}px)`,
              opacity: card,
              background: 'linear-gradient(180deg, #F6F4EE 0%, #E6E2D6 100%)',
              color: '#1c1c1c',
              padding: '46px 70px 52px',
              borderRadius: 6,
              boxShadow: '0 40px 120px rgba(0,0,0,0.6)',
              position: 'relative',
              minWidth: 1150,
            }}
          >
            <div style={{fontFamily: sans, fontWeight: 700, fontSize: 22, letterSpacing: '0.3em', color: '#6b6b6b', marginBottom: 14}}>
              THE POPULAR STORY
            </div>
            <div style={{fontFamily: serif, fontWeight: 700, fontSize: 96, lineHeight: 1.05, position: 'relative'}}>
              Amazon{' '}
              <span style={{position: 'relative', display: 'inline-block'}}>
                killed
                <span
                  style={{
                    position: 'absolute',
                    left: -8,
                    top: '52%',
                    height: 14,
                    width: `${strike * 104}%`,
                    background: C.amber,
                    borderRadius: 7,
                    transform: 'rotate(-3deg)',
                  }}
                />
              </span>{' '}
              Toys "R" Us.
            </div>
          </div>
          <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6}}>
            <Rise text="Amazon hurt it." start={112} style={{fontFamily: serif, fontSize: 70, color: C.cream}} />
            <Rise text="This number made the wound fatal." start={140} style={{fontFamily: serif, fontSize: 70, color: C.amber, fontStyle: 'italic'}} />
          </div>
        </AbsoluteFill>
      </Camera>
    </AbsoluteFill>
  );
};

/* ---------- S4: 3D bars ---------- */
const Bar3D: React.FC<{w: number; color: string; dark: string; label: string; value: string; delay: number}> = ({
  w,
  color,
  dark,
  label,
  value,
  delay,
}) => {
  const f = useCurrentFrame();
  const p = prog(f, delay, delay + 50);
  const width = w * p;
  return (
    <div style={{position: 'relative', height: 130, marginBottom: 70}}>
      <div style={{position: 'absolute', top: -58, fontFamily: sans, fontWeight: 600, fontSize: 34, color}}>{label}</div>
      <div
        style={{
          position: 'absolute',
          height: 110,
          width,
          background: `linear-gradient(180deg, ${color} 0%, ${dark} 100%)`,
          borderRadius: 6,
          boxShadow: `0 30px 60px rgba(0,0,0,0.5), 0 0 40px ${color}33`,
        }}
      />
      <div style={{position: 'absolute', height: 10, width, top: 0, background: 'rgba(255,255,255,0.35)', borderRadius: '6px 6px 0 0'}} />
      <div
        style={{
          position: 'absolute',
          left: width + 30,
          top: 18,
          fontFamily: sans,
          fontWeight: 800,
          fontSize: 72,
          color,
          opacity: p,
          fontVariantNumeric: 'tabular-nums',
        }}
      >
        {value}
      </div>
    </div>
  );
};

const Bars: React.FC = () => {
  const f = useCurrentFrame();
  const sk = interpolate(f, [0, 180], [-5, -1.5]);
  const sx = interpolate(f, [0, 180], [0.94, 1]);
  return (
    <AbsoluteFill>
      <Backdrop />
      <Camera dur={180} from={{s: 0.95, x: 60, y: 30}} to={{s: 1.04, x: -20, y: 0}}>
        <AbsoluteFill style={{...center}}>
          <div style={{transform: `skewY(${sk}deg) scaleX(${sx})`, width: 1500}}>
            <div style={{fontFamily: serif, fontWeight: 700, fontSize: 60, color: C.cream, marginBottom: 90, opacity: prog(f, 0, 20)}}>
              Fiscal 2016, in one picture
            </div>
            <Bar3D w={1100} color={C.cream} dark="#BFBAAD" label="Operating earnings" value="$460M" delay={12} />
            <Bar3D w={1093} color={C.amber} dark="#B06F10" label="Interest expense" value="$457M" delay={40} />
            <Bar3D w={603} color={C.blue} dark="#1F5E9E" label="Capital expenditure" value="$252M" delay={70} />
          </div>
        </AbsoluteFill>
        <div style={{position: 'absolute', left: 160, bottom: 70, fontFamily: sans, fontSize: 22, color: C.muted, opacity: 0.8}}>
          Source: Toys "R" Us, Inc. Form 10-K, fiscal year ended January 28, 2017
        </div>
      </Camera>
    </AbsoluteFill>
  );
};

/* ---------- S5: timeline dolly ---------- */
const YEARS = Array.from({length: 19}, (_, i) => 2000 + i);
const X = (y: number) => 300 + (y - 2000) * 230;

const Timeline: React.FC = () => {
  const f = useCurrentFrame();
  // camera keyframes in timeline space: 2005 -> sweep to 2016 -> whip back to 2000
  const camX = interpolate(f, [0, 40, 150, 185, 280], [X(2005), X(2005), X(2016), X(2000), X(2000)], {
    easing: Easing.bezier(0.65, 0, 0.35, 1),
    extrapolateRight: 'clamp',
  });
  const scale = interpolate(f, [0, 40, 150, 185, 280], [1.35, 1.25, 1.0, 1.3, 1.45], {extrapolateRight: 'clamp'});
  const blur = Math.min(14, Math.abs(interpolate(f, [150, 168, 185], [0, 14, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})));
  const pulse = 1 + 0.25 * Math.sin(f / 4);
  return (
    <AbsoluteFill>
      <Backdrop gridShift={camX * 0.3} />
      <AbsoluteFill style={{transform: `scale(${scale})`, filter: `blur(${blur}px)`}}>
        <div style={{position: 'absolute', left: 960 - camX, top: 560, width: 5000, height: 2}}>
          <div style={{position: 'absolute', left: 0, top: 0, width: X(2018) + 200, height: 4, background: C.grid}} />
          {YEARS.map((y) => (
            <div key={y} style={{position: 'absolute', left: X(y) - 40, top: 30, width: 80, textAlign: 'center', fontFamily: sans, fontSize: 24, color: C.muted, opacity: 0.7}}>
              {y}
            </div>
          ))}
          {YEARS.filter((y) => y > 2005 && y <= 2016).map((y, i) => {
            const p = prog(f, 45 + i * 9, 60 + i * 9);
            return (
              <div key={`t${y}`} style={{position: 'absolute', left: X(y) - 26, top: -150 * p - 10, width: 52, height: 150 * p, background: `linear-gradient(180deg, ${C.amber}, #7a4a08)`, borderRadius: 4, opacity: 0.9}} />
            );
          })}
          <div style={{position: 'absolute', left: X(2005) - 22, top: -20, width: 44, height: 44, borderRadius: 22, background: C.amber, boxShadow: `0 0 40px ${C.amber}`}} />
          <div style={{position: 'absolute', left: X(2017) - 14, top: -12, width: 28, height: 28, borderRadius: 14, background: C.cream}} />
          <div style={{position: 'absolute', left: X(2000) - 22, top: -20, width: 44, height: 44, borderRadius: 22, border: `5px solid ${C.cream}`, transform: `scale(${f > 185 ? pulse : 1})`}} />
          <div style={{position: 'absolute', left: X(2000) - 30, top: -130, fontFamily: serif, fontWeight: 700, fontSize: 90, color: C.cream, opacity: prog(f, 195, 215)}}>?</div>
          <div style={{position: 'absolute', left: X(2005) - 120, top: 80, width: 240, textAlign: 'center', fontFamily: sans, fontWeight: 700, fontSize: 26, letterSpacing: '0.15em', color: C.amber}}>BUYOUT</div>
          <div style={{position: 'absolute', left: X(2011) - 200, top: -230, width: 400, textAlign: 'center', fontFamily: sans, fontWeight: 600, fontSize: 26, letterSpacing: '0.12em', color: C.amber, opacity: prog(f, 90, 120)}}>INTEREST, EVERY YEAR</div>
          <div style={{position: 'absolute', left: X(2017) - 120, top: 80, width: 240, textAlign: 'center', fontFamily: sans, fontWeight: 700, fontSize: 26, letterSpacing: '0.15em', color: C.cream}}>CHAPTER 11</div>
          <div style={{position: 'absolute', left: X(2000) - 160, top: 80, width: 320, textAlign: 'center', fontFamily: sans, fontWeight: 700, fontSize: 26, letterSpacing: '0.15em', color: C.cream, opacity: prog(f, 200, 225)}}>AMAZON DEAL</div>
        </div>
      </AbsoluteFill>
      <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'flex-start', padding: '0 160px 150px'}}>
        <Sequence from={0} durationInFrames={70} layout="none">
          <Rise text="One decision in 2005." start={6} style={{fontFamily: serif, fontSize: 72, color: C.amber}} />
        </Sequence>
        <Sequence from={70} durationInFrames={95} layout="none">
          <Rise text="And a bill that arrived every single year after it." start={2} style={{fontFamily: serif, fontSize: 64, color: C.cream}} />
        </Sequence>
        <Sequence from={190} durationInFrames={100} layout="none">
          <Rise text="But first: a deal with Amazon." start={4} style={{fontFamily: serif, fontSize: 72, color: C.cream, fontStyle: 'italic'}} />
        </Sequence>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* ---------- S6: title sting ---------- */
const Title: React.FC = () => {
  const f = useCurrentFrame();
  const slam = spring({frame: f - 62, fps: 30, config: {damping: 9, mass: 0.7, stiffness: 180}});
  const kick = f >= 62 && f < 72 ? Math.sin((f - 62) * 2.2) * (72 - f) * 1.2 : 0;
  const logo = prog(f, 130, 160);
  const out = prog(f, 118, 132);
  const bars = [0.35, 0.55, 0.78, 1.0, 0.62, 0.3];
  return (
    <AbsoluteFill>
      <Backdrop />
      <Camera dur={200} from={{s: 1.0, x: 0, y: 0}} to={{s: 1.05, x: 0, y: 0}}>
        <AbsoluteFill style={{...center, flexDirection: 'column', gap: 10, opacity: 1 - out, transform: `translate(${kick}px, ${kick * 0.6}px)`}}>
          <Rise text={'Amazon didn\'t kill Toys "R" Us alone.'} start={4} stagger={4} style={{fontFamily: serif, fontWeight: 700, fontSize: 92, color: C.cream, justifyContent: 'center'}} />
          <div
            style={{
              fontFamily: sans,
              fontWeight: 900,
              fontSize: 120,
              color: C.amber,
              letterSpacing: '-0.01em',
              transform: `scale(${1.6 - 0.6 * slam})`,
              opacity: Math.min(1, slam * 1.4),
              textShadow: '0 0 60px rgba(239,159,39,0.35)',
            }}
          >
            THIS NUMBER DID THE REST.
          </div>
        </AbsoluteFill>
        <AbsoluteFill style={{...center, flexDirection: 'column', gap: 26, opacity: logo}}>
          <div style={{fontFamily: serif, fontWeight: 700, fontSize: 180, color: C.cream, lineHeight: 1}}>
            R<span style={{color: C.amber}}>&amp;</span>R
          </div>
          <div style={{display: 'flex', alignItems: 'flex-end', gap: 14, height: 90}}>
            {bars.map((b, i) => {
              const p = prog(f, 140 + i * 4, 165 + i * 4);
              return <div key={i} style={{width: 34, height: 90 * b * p, background: i === bars.length - 1 ? C.amber : C.cream, borderRadius: 4}} />;
            })}
          </div>
          <div style={{fontFamily: sans, fontWeight: 600, fontSize: 30, letterSpacing: '0.3em', color: C.muted}}>RUIN &amp; REVENUE</div>
        </AbsoluteFill>
      </Camera>
    </AbsoluteFill>
  );
};

/* ---------- assembly ---------- */
export const HOOK_SCENES = [
  {from: 0, dur: 330, el: <Numbers />},
  {from: 320, dur: 130, el: <NinetyNine />},
  {from: 440, dur: 200, el: <Myth />},
  {from: 630, dur: 180, el: <Bars />},
  {from: 800, dur: 290, el: <Timeline />},
  {from: 1080, dur: 200, el: <Title />},
];
export const HOOK_FRAMES = 1280;

export const Hook: React.FC = () => {
  const {fps} = useVideoConfig();
  void fps;
  return (
    <AbsoluteFill style={{background: C.night}}>
      <FontFaces />
      {HOOK_SCENES.map((s, i) => (
        <Sequence key={i} from={s.from} durationInFrames={s.dur}>
          <Whip dur={s.dur} inF={i === 0 ? 1 : 10} outF={i === HOOK_SCENES.length - 1 ? 14 : 10} dir={i % 2 ? -1 : 1}>
            {s.el}
          </Whip>
        </Sequence>
      ))}
      <Finish />
    </AbsoluteFill>
  );
};

export {easeOut};
