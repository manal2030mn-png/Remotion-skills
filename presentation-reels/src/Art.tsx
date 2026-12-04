import React from 'react';
import {random} from 'remotion';
import {RiyadhArt, JeddahArt} from './CityArt';

const W = 1920, H = 1080;

const dune = (baseY: number, amp: number, wl: number, phase: number, width = 2600) => {
  let d = `M ${-300} ${H + 10} L ${-300} ${baseY}`;
  const step = wl / 2;
  for (let x = -300; x < width; x += step) {
    const i = Math.round((x + 300) / step);
    const y1 = baseY + Math.sin(i * 1.7 + phase) * amp;
    const y2 = baseY + Math.sin((i + 1) * 1.7 + phase) * amp;
    const cx = x + step * 0.55;
    // sharp crest on one side, soft slope on the other
    d += ` C ${cx} ${y1 - amp * 0.9}, ${cx + step * 0.1} ${y2 - amp * 0.2}, ${x + step} ${y2}`;
  }
  d += ` L ${width} ${H + 10} Z`;
  return d;
};

const Stars: React.FC<{n: number; t: number; seed: string; maxY?: number}> = ({n, t, seed, maxY = H}) => (
  <>
    {new Array(n).fill(0).map((_, i) => {
      const x = random(`${seed}x${i}`) * W;
      const y = random(`${seed}y${i}`) * maxY;
      const r = 0.6 + random(`${seed}r${i}`) * 1.8;
      const tw = 0.45 + 0.55 * Math.abs(Math.sin(t * 0.05 + i));
      return <circle key={i} cx={x} cy={y} r={r} fill="#fff" opacity={tw * (0.4 + random(`${seed}o${i}`) * 0.6)} />;
    })}
  </>
);

export const DesertArt: React.FC<{t: number; flat?: boolean; pan?: number}> = ({t, flat, pan = 0}) => {
  if (flat) {
    return (
      <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
        <rect width={W} height={H} fill="#7cc4ff" />
        <circle cx={1500} cy={250} r={120} fill="#ffe14d" />
        <path d={dune(620, 60, 520, 0.4)} fill="#f4c46a" />
        <path d={dune(780, 50, 640, 2.1)} fill="#e8a64a" />
        <path d={dune(930, 40, 700, 4)} fill="#d98c32" />
      </svg>
    );
  }
  const p = (k: number) => -t * k - pan * k * 6;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
      <defs>
        <linearGradient id="dsky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#040817" />
          <stop offset="0.45" stopColor="#14214a" />
          <stop offset="0.72" stopColor="#7a3b4a" />
          <stop offset="0.85" stopColor="#f08a4b" />
        </linearGradient>
        <radialGradient id="dmoon" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#fff6e0" stopOpacity="0.9" />
          <stop offset="1" stopColor="#fff6e0" stopOpacity="0" />
        </radialGradient>
        {[
          ['d1', '#c9783e', '#6b2f17'],
          ['d2', '#e88a45', '#8a3a19'],
          ['d3', '#f59a52', '#9c3f17'],
          ['d4', '#ffb067', '#a2441a'],
        ].map(([id, a, b]) => (
          <linearGradient key={id} id={id} x1="0" y1="0" x2="0.3" y2="1">
            <stop offset="0" stopColor={a} />
            <stop offset="1" stopColor={b} />
          </linearGradient>
        ))}
        <linearGradient id="dhaze" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ffb27a" stopOpacity="0" />
          <stop offset="1" stopColor="#ffb27a" stopOpacity="0.35" />
        </linearGradient>
      </defs>
      <rect width={W} height={H} fill="url(#dsky)" />
      <Stars n={180} t={t} seed="ds" maxY={620} />
      <circle cx={1420 + p(0.05)} cy={230} r={260} fill="url(#dmoon)" />
      <circle cx={1420 + p(0.05)} cy={230} r={62} fill="#fff3dc" />
      <g transform={`translate(${p(0.15)},0)`}><path d={dune(600, 45, 700, 0.4)} fill="url(#d1)" /></g>
      <rect y={540} width={W} height={200} fill="url(#dhaze)" />
      <g transform={`translate(${p(0.3)},0)`}><path d={dune(720, 60, 820, 2.1)} fill="url(#d2)" /></g>
      <g transform={`translate(${p(0.55)},0)`}><path d={dune(850, 70, 900, 4.2)} fill="url(#d3)" /></g>
      <g transform={`translate(${p(0.9)},0)`}><path d={dune(990, 60, 1000, 1.3)} fill="url(#d4)" /></g>
    </svg>
  );
};

export const SpaceArt: React.FC<{t: number; flat?: boolean; pan?: number}> = ({t, flat, pan = 0}) => {
  if (flat) {
    return (
      <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
        <rect width={W} height={H} fill="#000" />
        <Stars n={40} t={0} seed="fs" />
        <circle cx={700} cy={540} r={260} fill="#e8a33c" />
        <ellipse cx={700} cy={540} rx={470} ry={90} fill="none" stroke="#ffe066" strokeWidth={34} />
        <circle cx={1450} cy={300} r={90} fill="#3d7bff" />
        <circle cx={1500} cy={800} r={55} fill="#d9442b" />
      </svg>
    );
  }
  const px = 1180 - pan * 60;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
      <defs>
        <radialGradient id="neb1" cx="0.25" cy="0.3" r="0.6">
          <stop offset="0" stopColor="#6b3cff" stopOpacity="0.55" />
          <stop offset="1" stopColor="#6b3cff" stopOpacity="0" />
        </radialGradient>
        <radialGradient id="neb2" cx="0.8" cy="0.85" r="0.55">
          <stop offset="0" stopColor="#1a7bff" stopOpacity="0.45" />
          <stop offset="1" stopColor="#1a7bff" stopOpacity="0" />
        </radialGradient>
        <radialGradient id="neb3" cx="0.55" cy="0.1" r="0.4">
          <stop offset="0" stopColor="#ff4fa3" stopOpacity="0.25" />
          <stop offset="1" stopColor="#ff4fa3" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="bands" x1="0" y1="0" x2="0.15" y2="1">
          {new Array(14).fill(0).map((_, i) => (
            <stop key={i} offset={i / 13} stopColor={['#f3d3a1', '#d9a36a', '#f7e2bd', '#c58852', '#e8c08a'][i % 5]} />
          ))}
        </linearGradient>
        <radialGradient id="shade" cx="0.32" cy="0.3" r="0.85">
          <stop offset="0" stopColor="#000" stopOpacity="0" />
          <stop offset="0.55" stopColor="#000" stopOpacity="0.15" />
          <stop offset="1" stopColor="#000" stopOpacity="0.92" />
        </radialGradient>
        <radialGradient id="atmo" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0.8" stopColor="#ffd9a0" stopOpacity="0.35" />
          <stop offset="1" stopColor="#ffd9a0" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="ring" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#e9d2a8" stopOpacity="0.1" />
          <stop offset="0.3" stopColor="#f2dfb8" stopOpacity="0.85" />
          <stop offset="0.7" stopColor="#c9a874" stopOpacity="0.7" />
          <stop offset="1" stopColor="#e9d2a8" stopOpacity="0.1" />
        </linearGradient>
        <clipPath id="pclip"><circle cx={px} cy={560} r={300} /></clipPath>
        <clipPath id="front"><rect x={0} y={560} width={W} height={H} /></clipPath>
      </defs>
      <rect width={W} height={H} fill="#03030d" />
      <rect width={W} height={H} fill="url(#neb1)" />
      <rect width={W} height={H} fill="url(#neb2)" />
      <rect width={W} height={H} fill="url(#neb3)" />
      <g transform={`translate(${-t * 0.2 - pan * 20},0)`}><Stars n={320} t={t} seed="ss" /></g>
      <g transform={`rotate(-14 ${px} 560)`}>
        <ellipse cx={px} cy={560} rx={560} ry={120} fill="none" stroke="url(#ring)" strokeWidth={46} opacity={0.9} />
        <circle cx={px} cy={560} r={340} fill="url(#atmo)" />
        <g clipPath="url(#pclip)">
          <rect x={px - 320} y={260 - (t * 0.4) % 60} width={640} height={700} fill="url(#bands)" />
          <circle cx={px} cy={560} r={300} fill="url(#shade)" />
        </g>
        <g clipPath="url(#front)">
          <ellipse cx={px} cy={560} rx={560} ry={120} fill="none" stroke="url(#ring)" strokeWidth={46} />
        </g>
      </g>
      <circle cx={420 + t * 0.6} cy={260} r={38} fill="#5b8cff" />
      <circle cx={420 + t * 0.6} cy={260} r={38} fill="url(#shade)" />
      <circle cx={300 - t * 0.3} cy={860} r={22} fill="#c9573a" />
      <circle cx={300 - t * 0.3} cy={860} r={22} fill="url(#shade)" />
    </svg>
  );
};

export const ThemeArt: React.FC<{id: string; t: number; flat?: boolean; pan?: number}> = ({id, ...rest}) =>
  id === 'desert' ? <DesertArt {...rest} /> : id === 'space' ? <SpaceArt {...rest} /> : id === 'riyadh' ? <RiyadhArt {...rest} /> : <JeddahArt {...rest} />;
