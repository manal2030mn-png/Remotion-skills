import React from 'react';
import {AbsoluteFill, interpolate, random, useCurrentFrame} from 'remotion';
import {Theme} from './themes';
import {OldDeck} from './OldDeck';
import {NewDeck} from './NewDeck';

const SWITCH = 195;
const SCREEN = {x: 40, y: 780, w: 1000, h: 562};

const Keyboard: React.FC<{mode: 'old' | 'new'; f: number}> = ({mode, f}) => {
  const rows = 6, cols = 16;
  return (
    <div style={{position: 'absolute', left: 90, top: 1440, width: 900, height: 300, perspective: 900}}>
      <div
        style={{
          width: '100%', height: '100%', transform: 'rotateX(58deg)', transformOrigin: '50% 100%', background: '#0b0b0e', borderRadius: 18,
          boxShadow: mode === 'old' ? '0 0 60px rgba(255,90,40,0.35)' : '0 0 70px rgba(60,110,255,0.55)', padding: 14, boxSizing: 'border-box',
          display: 'grid', gridTemplateColumns: `repeat(${cols}, 1fr)`, gridTemplateRows: `repeat(${rows}, 1fr)`, gap: 6,
        }}
      >
        {new Array(rows * cols).fill(0).map((_, i) => {
          const wave = 0.65 + 0.35 * Math.sin(f * 0.12 - (i % cols) * 0.5);
          const col = mode === 'old' ? `rgba(255,${80 + Math.round(random(`k${i}`) * 60)},40,${0.55 * wave})` : `rgba(70,${120 + Math.round(random(`k${i}`) * 60)},255,${0.75 * wave})`;
          return <div key={i} style={{background: '#16161b', borderRadius: 4, boxShadow: `inset 0 -3px 0 #050507, 0 0 10px ${col}`, borderBottom: `2px solid ${col}`}} />;
        })}
      </div>
    </div>
  );
};

const Rug: React.FC<{mode: 'old' | 'new'}> = ({mode}) => (
  <div style={{position: 'absolute', left: -200, top: 1330, width: 1480, height: 760, perspective: 700}}>
    <div
      style={{
        width: '100%', height: '100%', transform: 'rotateX(55deg)', transformOrigin: '50% 0%',
        backgroundColor: '#5a1414',
        backgroundImage: [
          'radial-gradient(circle at 50% 50%, rgba(240,200,140,0.55) 0 6px, transparent 7px)',
          'repeating-linear-gradient(45deg, rgba(20,10,40,0.55) 0 10px, transparent 10px 40px)',
          'repeating-linear-gradient(-45deg, rgba(200,120,60,0.35) 0 8px, transparent 8px 40px)',
          'linear-gradient(#7a1e1e, #3b0c0c)',
        ].join(','),
        backgroundSize: '56px 56px, auto, auto, auto',
        filter: mode === 'new' ? 'brightness(0.55) saturate(0.8)' : 'brightness(0.75)',
      }}
    />
  </div>
);

export const Reel: React.FC<{theme: Theme}> = ({theme}) => {
  const frame = useCurrentFrame();
  const mode = frame < SWITCH ? 'old' : 'new';
  const local = mode === 'old' ? frame : frame - SWITCH;

  // hand-held camera feel
  const sx = Math.sin(frame * 0.071) * 5 + Math.sin(frame * 0.23 + 1) * 2;
  const sy = Math.sin(frame * 0.053 + 2) * 6 + Math.sin(frame * 0.19) * 2;
  const rot = Math.sin(frame * 0.037) * 0.35;
  const punch = mode === 'new' ? interpolate(local, [0, 10], [1.06, 1], {extrapolateRight: 'clamp'}) : 1;
  const drift = mode === 'old' ? interpolate(local, [0, SWITCH], [1.03, 1.06]) : interpolate(local, [0, 255], [1.03, 1.07]);

  const screenGlow = mode === 'old' ? 'rgba(255,255,255,0.55)' : 'rgba(90,120,255,0.55)';

  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `translate(${sx}px, ${sy}px) rotate(${rot}deg) scale(${drift * punch})`}}>
        {/* wall */}
        <AbsoluteFill
          style={{
            background:
              mode === 'old'
                ? 'radial-gradient(120% 70% at 50% 45%, #4a3424 0%, #24180f 45%, #0a0604 100%)'
                : 'radial-gradient(120% 70% at 50% 40%, #1a1fb0 0%, #0b0f6a 40%, #02031c 100%)',
          }}
        />
        {/* frame hanging on wall */}
        <div style={{position: 'absolute', left: 150, top: 60, width: 780, height: 520, border: '18px solid rgba(0,0,0,0.55)', boxShadow: 'inset 0 0 80px rgba(0,0,0,0.6)', background: 'rgba(0,0,0,0.25)'}} />
        {/* monitor light bar */}
        <div style={{position: 'absolute', left: 280, top: 725, width: 520, height: 16, borderRadius: 8, background: '#111'}} />
        <div style={{position: 'absolute', left: 300, top: 740, width: 480, height: 6, borderRadius: 3, background: mode === 'old' ? '#ffcf8a' : '#9fb4ff', boxShadow: mode === 'old' ? '0 0 30px 8px rgba(255,190,110,0.5)' : '0 0 40px 10px rgba(110,140,255,0.7)'}} />
        {/* side PC tower (new setup) */}
        {mode === 'new' && (
          <div style={{position: 'absolute', left: 1050, top: 700, width: 120, height: 760, background: 'linear-gradient(90deg,#0c0c14,#050508)', borderLeft: '3px solid #5d7bff', boxShadow: '-10px 0 40px rgba(80,110,255,0.5)'}} />
        )}
        <Rug mode={mode} />
        {/* screen light spill on desk */}
        <div style={{position: 'absolute', left: -100, top: 1300, width: 1280, height: 500, background: `radial-gradient(50% 50% at 50% 20%, ${screenGlow}, transparent 70%)`, opacity: 0.5}} />
        {/* monitor */}
        <div style={{position: 'absolute', left: SCREEN.x - 14, top: SCREEN.y - 14, width: SCREEN.w + 28, height: SCREEN.h + 40, background: '#070707', borderRadius: 14, boxShadow: `0 0 120px 10px ${screenGlow.replace('0.55', '0.25')}`}} />
        <div style={{position: 'absolute', left: 470, top: SCREEN.y + SCREEN.h + 26, width: 140, height: 70, background: 'linear-gradient(#111,#050505)'}} />
        <div style={{position: 'absolute', left: SCREEN.x, top: SCREEN.y, width: SCREEN.w, height: SCREEN.h, overflow: 'hidden', background: '#000'}}>
          <div style={{width: 1920, height: 1080, transform: `scale(${SCREEN.w / 1920})`, transformOrigin: '0 0', position: 'relative'}}>
            {mode === 'old' ? <OldDeck theme={theme} f={local} /> : <NewDeck theme={theme} f={local} />}
          </div>
          {/* screen glare + moire-ish phone capture feel */}
          <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(115deg, rgba(255,255,255,0.08), transparent 35%, transparent 70%, rgba(255,255,255,0.04))'}} />
          <div style={{position: 'absolute', inset: 0, backgroundImage: 'repeating-linear-gradient(0deg, rgba(0,0,0,0.05) 0 1px, transparent 1px 3px)'}} />
        </div>
        <Keyboard mode={mode} f={frame} />
      </AbsoluteFill>
      {/* color grade + vignette */}
      <AbsoluteFill style={{background: mode === 'old' ? 'rgba(255,150,60,0.07)' : 'rgba(40,60,255,0.05)', mixBlendMode: 'overlay'}} />
      <AbsoluteFill style={{background: 'radial-gradient(130% 90% at 50% 50%, transparent 55%, rgba(0,0,0,0.6))'}} />
    </AbsoluteFill>
  );
};
