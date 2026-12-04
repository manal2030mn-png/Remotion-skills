import React from 'react';
import {interpolate, random} from 'remotion';
import {ThemeArt} from './Art';
import {Theme} from './themes';

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const serif = '"FreeSerif", "DejaVu Serif", serif';
const arabic = 'Tajawal, "DejaVu Sans", sans-serif';

const Checker: React.FC<{p: number; children: React.ReactNode}> = ({p, children}) => {
  const cols = 10, rows = 6;
  return (
    <div style={{position: 'relative', width: '100%', height: '100%'}}>
      {children}
      {new Array(cols * rows).fill(0).map((_, i) => {
        const th = random(`c${i}`);
        if (p > th) return null;
        return (
          <div key={i} style={{position: 'absolute', background: '#fff', left: `${(i % cols) * 10}%`, top: `${Math.floor(i / cols) * (100 / rows)}%`, width: '10.2%', height: `${100 / rows + 0.3}%`}} />
        );
      })}
    </div>
  );
};

export const OldDeck: React.FC<{theme: Theme; f: number}> = ({theme, f: raw}) => {
  // choppy playback like an old laptop
  const f = Math.floor(raw / 2) * 2;
  const slide = f < 70 ? 1 : f < 135 ? 2 : 3;

  const base: React.CSSProperties = {position: 'absolute', inset: 0, background: '#fff', overflow: 'hidden'};

  if (slide === 1) {
    const tx = interpolate(f, [6, 26], [-900, 0], clamp);
    const imgP = interpolate(f, [28, 52], [0, 1], clamp);
    return (
      <div style={base}>
        <div style={{position: 'absolute', left: 70 + tx, top: 330, fontFamily: serif, fontWeight: 700, fontSize: 120, color: '#111'}}>{theme.oldLatin}</div>
        <div style={{position: 'absolute', right: 110, top: 260, width: 640, height: 400, border: '3px solid #333', opacity: f < 28 ? 0 : 1}}>
          <Checker p={imgP}><ThemeArt id={theme.id} t={0} flat /></Checker>
        </div>
      </div>
    );
  }

  if (slide === 2) {
    const l = f - 70;
    const s = interpolate(l, [14, 40], [0.05, 1], clamp);
    const rot = interpolate(l, [14, 40], [-360, 0], clamp);
    return (
      <div style={base}>
        <div style={{position: 'absolute', top: 70, width: '100%', textAlign: 'center', direction: 'rtl', fontFamily: arabic, fontSize: 54, color: '#222', opacity: l > 6 ? 1 : 0}}>{theme.oldQuestion}</div>
        <div style={{position: 'absolute', left: 560, top: 230, width: 800, height: 500, transform: `scale(${s}) rotate(${rot}deg)`, boxShadow: '18px 18px 0 #999', border: '6px double #1a3fd1', opacity: l > 14 ? 1 : 0}}>
          <ThemeArt id={theme.id} t={0} flat />
        </div>
      </div>
    );
  }

  // slide 3: "wheel" transition + WordArt
  const l = f - 135;
  const ang = interpolate(l, [0, 18], [0, 360], clamp);
  const mask = ang >= 360 ? 'none' : `conic-gradient(#000 ${ang}deg, transparent ${ang}deg)`;
  const bounce = Math.abs(Math.sin(l * 0.25)) * -40;
  return (
    <div style={base}>
      {/* previous slide visible behind the wheel */}
      <div style={{position: 'absolute', left: 560, top: 230, width: 800, height: 500, boxShadow: '18px 18px 0 #999', border: '6px double #1a3fd1'}}>
        <ThemeArt id={theme.id} t={0} flat />
      </div>
      <div style={{...base, WebkitMaskImage: mask, maskImage: mask, background: 'linear-gradient(#fffbe0, #ffe9a8)'} as React.CSSProperties}>
        <div
          style={{
            position: 'absolute', top: 60, width: '100%', textAlign: 'center', direction: 'rtl', fontFamily: arabic, fontWeight: 700, fontSize: 150,
            background: 'linear-gradient(90deg,#ff0000,#ff9900,#ffee00,#33cc33,#0099ff,#9933ff)', WebkitBackgroundClip: 'text', color: 'transparent',
            WebkitTextStroke: '3px #1b1b8f', filter: 'drop-shadow(8px 8px 0 #888)', transform: 'skewX(-8deg)',
          }}
        >
          {theme.wordArt}
        </div>
        <div style={{position: 'absolute', right: 140, top: 380, direction: 'rtl', fontFamily: arabic, fontSize: 56, color: '#1d1d1d', lineHeight: 1.7}}>
          {theme.bullets.map((b, i) => (
            <div key={i} style={{opacity: l > 22 + i * 10 ? 1 : 0}}>
              <span style={{color: '#d10000', marginLeft: 24}}>◆</span>
              {b}
            </div>
          ))}
        </div>
        <div style={{position: 'absolute', left: 130, top: 420 + bounce, width: 520, height: 330, border: '4px solid #000', opacity: l > 30 ? 1 : 0}}>
          <ThemeArt id={theme.id} t={0} flat />
        </div>
      </div>
    </div>
  );
};
