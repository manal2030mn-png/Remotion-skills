import React from 'react';
import {random} from 'remotion';

const W = 1920, H = 1080;

const Stars: React.FC<{n: number; t: number; seed: string; maxY: number}> = ({n, t, seed, maxY}) => (
  <>
    {new Array(n).fill(0).map((_, i) => (
      <circle key={i} cx={random(`${seed}x${i}`) * W} cy={random(`${seed}y${i}`) * maxY} r={0.6 + random(`${seed}r${i}`) * 1.4} fill="#fff"
        opacity={(0.3 + 0.7 * Math.abs(Math.sin(t * 0.05 + i))) * random(`${seed}o${i}`)} />
    ))}
  </>
);

// a row of generic towers with lit windows
const Skyline: React.FC<{seed: string; ground: number; minH: number; maxH: number; color: string; lit: string; litP: number; from?: number; to?: number}> = ({seed, ground, minH, maxH, color, lit, litP, from = -200, to = 2300}) => {
  const out: React.ReactNode[] = [];
  let x = from, i = 0;
  while (x < to) {
    const w = 50 + random(`${seed}w${i}`) * 90;
    const h = minH + random(`${seed}h${i}`) * (maxH - minH);
    out.push(<rect key={`b${i}`} x={x} y={ground - h} width={w} height={h + 400} fill={color} />);
    if (litP > 0) {
      for (let wy = ground - h + 14; wy < ground - 10; wy += 22) {
        for (let wx = x + 8; wx < x + w - 10; wx += 16) {
          if (random(`${seed}${i}-${wx}-${wy}`) < litP) out.push(<rect key={`w${i}-${wx}-${wy}`} x={wx} y={wy} width={6} height={9} fill={lit} opacity={0.85} />);
        }
      }
    }
    x += w + 6 + random(`${seed}g${i}`) * 30;
    i++;
  }
  return <>{out}</>;
};

const kingdom = (x: number, g: number, top: number) => {
  const h = g - top;
  const outer = `M ${x - 78} ${g} C ${x - 78} ${g - h * 0.45}, ${x - 52} ${top + h * 0.3}, ${x - 26} ${top} L ${x + 26} ${top} C ${x + 52} ${top + h * 0.3}, ${x + 78} ${g - h * 0.45}, ${x + 78} ${g} Z`;
  const hole = `M ${x - 19} ${top - 2} C ${x - 24} ${top + h * 0.28}, ${x + 24} ${top + h * 0.28}, ${x + 19} ${top - 2} Z`;
  return outer + ' ' + hole;
};

export const RiyadhArt: React.FC<{t: number; flat?: boolean; pan?: number}> = ({t, flat, pan = 0}) => {
  if (flat) {
    return (
      <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
        <rect width={W} height={H} fill="#8fd0ff" />
        <circle cx={300} cy={220} r={100} fill="#ffe14d" />
        <Skyline seed="rf" ground={980} minH={120} maxH={300} color="#9aa3ad" lit="#fff" litP={0} />
        <path d={kingdom(1100, 980, 260)} fill="#6b7480" fillRule="evenodd" />
        <path d="M 1500 980 L 1560 400 L 1620 980 Z" fill="#7d8691" />
        <rect y={980} width={W} height={100} fill="#e5c07b" />
      </svg>
    );
  }
  const p = (k: number) => -t * k - pan * k * 8;
  const g = 900;
  const glow = 0.75 + 0.25 * Math.sin(t * 0.08);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
      <defs>
        <linearGradient id="rsky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#030616" />
          <stop offset="0.5" stopColor="#0f1d4a" />
          <stop offset="0.78" stopColor="#3b2a5c" />
          <stop offset="0.9" stopColor="#c56a4a" />
        </linearGradient>
        <linearGradient id="rkc" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor="#0d1326" />
          <stop offset="0.5" stopColor="#25345e" />
          <stop offset="1" stopColor="#0a0f1f" />
        </linearGradient>
        <radialGradient id="rsph" cx="0.4" cy="0.4" r="0.6">
          <stop offset="0" stopColor="#fff4c2" />
          <stop offset="0.5" stopColor="#ffb238" />
          <stop offset="1" stopColor="#a8560f" />
        </radialGradient>
        <radialGradient id="rglow" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#ffb44a" stopOpacity="0.6" />
          <stop offset="1" stopColor="#ffb44a" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="rhaze" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ff9a6a" stopOpacity="0" />
          <stop offset="1" stopColor="#ff9a6a" stopOpacity="0.28" />
        </linearGradient>
        <linearGradient id="rground" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#1a1020" />
          <stop offset="1" stopColor="#05040a" />
        </linearGradient>
      </defs>
      <rect width={W} height={H} fill="url(#rsky)" />
      <Stars n={160} t={t} seed="rs" maxY={500} />
      <g transform={`translate(${p(0.12)},0)`}>
        <Skyline seed="r1" ground={g} minH={60} maxH={180} color="#1b1838" lit="#ffcf7a" litP={0.12} />
      </g>
      <rect y={620} width={W} height={300} fill="url(#rhaze)" />
      <g transform={`translate(${p(0.3)},0)`}>
        {/* Faisaliah-style pyramid tower */}
        <path d={`M 1440 ${g} L 1505 380 L 1570 ${g} Z`} fill="url(#rkc)" stroke="#6f8cff" strokeOpacity={0.5} strokeWidth={2} />
        <line x1={1505} y1={380} x2={1505} y2={330} stroke="#9fb0ff" strokeWidth={3} />
        <circle cx={1505} cy={480} r={70} fill="url(#rglow)" opacity={glow} />
        <circle cx={1505} cy={480} r={24} fill="url(#rsph)" />
        {/* Kingdom-style tower */}
        <path d={kingdom(960, g, 250)} fill="url(#rkc)" fillRule="evenodd" stroke="#7aa0ff" strokeOpacity={0.9 * glow} strokeWidth={3} />
        <rect x={943} y={318} width={34} height={6} fill="#cfe0ff" opacity={glow} />
        <circle cx={960} cy={330} r={120} fill="#5b7dff" opacity={0.12 * glow} />
      </g>
      <g transform={`translate(${p(0.55)},0)`}>
        <Skyline seed="r2" ground={g + 40} minH={40} maxH={200} color="#0c0a18" lit="#ffd98f" litP={0.22} />
      </g>
      <rect y={g + 40} width={W} height={300} fill="url(#rground)" />
      {/* street light streaks */}
      {new Array(14).fill(0).map((_, i) => {
        const x = ((i * 170 + t * 9) % 2400) - 200;
        return <rect key={i} x={x} y={g + 70 + (i % 3) * 18} width={120} height={3} rx={1.5} fill={i % 2 ? '#ff5a4a' : '#fff1c4'} opacity={0.75} />;
      })}
    </svg>
  );
};

export const JeddahArt: React.FC<{t: number; flat?: boolean; pan?: number}> = ({t, flat, pan = 0}) => {
  if (flat) {
    return (
      <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
        <rect width={W} height={H} fill="#8fd0ff" />
        <circle cx={350} cy={240} r={100} fill="#ffe14d" />
        <rect y={640} width={W} height={440} fill="#2f7de0" />
        <rect x={1240} y={200} width={20} height={440} fill="#ffffff" />
        <Skyline seed="jf" ground={640} minH={40} maxH={150} color="#9aa3ad" lit="#fff" litP={0} from={-100} to={700} />
      </svg>
    );
  }
  const hor = 640;
  const fx = 1250 - pan * 70;
  const sway = Math.sin(t * 0.05) * 10;
  return (
    <svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
      <defs>
        <linearGradient id="jsky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#1a1446" />
          <stop offset="0.35" stopColor="#5b2c6f" />
          <stop offset="0.62" stopColor="#e0634a" />
          <stop offset="0.75" stopColor="#ffc06a" />
        </linearGradient>
        <linearGradient id="jsea" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3a3a78" />
          <stop offset="1" stopColor="#070a24" />
        </linearGradient>
        <radialGradient id="jsun" cx="0.5" cy="0.5" r="0.5">
          <stop offset="0" stopColor="#fff2c8" />
          <stop offset="0.35" stopColor="#ffc36a" stopOpacity="0.9" />
          <stop offset="1" stopColor="#ff8a4a" stopOpacity="0" />
        </radialGradient>
        <linearGradient id="jet" x1="0" y1="1" x2="0" y2="0">
          <stop offset="0" stopColor="#ffffff" stopOpacity="0.95" />
          <stop offset="0.8" stopColor="#fff3e6" stopOpacity="0.8" />
          <stop offset="1" stopColor="#ffffff" stopOpacity="0" />
        </linearGradient>
        <filter id="soft"><feGaussianBlur stdDeviation="6" /></filter>
        <filter id="softer"><feGaussianBlur stdDeviation="18" /></filter>
        <clipPath id="seaclip"><rect y={hor} width={W} height={H} /></clipPath>
      </defs>
      <rect width={W} height={H} fill="url(#jsky)" />
      <Stars n={70} t={t} seed="js" maxY={260} />
      <circle cx={560 - pan * 20} cy={hor - 10} r={340} fill="url(#jsun)" />
      <circle cx={560 - pan * 20} cy={hor - 10} r={70} fill="#fff1cf" />
      {/* distant corniche skyline */}
      <g transform={`translate(${-t * 0.1 - pan * 30},0)`}>
        <Skyline seed="j1" ground={hor + 2} minH={30} maxH={150} color="#2a1638" lit="#ffd58a" litP={0.1} from={-300} to={360} />
        <Skyline seed="j2" ground={hor + 2} minH={20} maxH={90} color="#2a1638" lit="#ffd58a" litP={0.1} from={1700} to={2300} />
      </g>
      <rect y={hor} width={W} height={H - hor} fill="url(#jsea)" />
      {/* sun reflection + shimmer */}
      <g clipPath="url(#seaclip)">
        {new Array(70).fill(0).map((_, i) => {
          const y = hor + 6 + Math.pow(random(`jy${i}`), 1.6) * 420;
          const near = (y - hor) / 420;
          const cx = 560 - pan * 20 + (random(`jx${i}`) - 0.5) * (120 + near * 500) + Math.sin(t * 0.1 + i) * 12;
          return <rect key={i} x={cx} y={y} width={20 + near * 90} height={2 + near * 3} rx={2} fill="#ffcf8a" opacity={0.55 - near * 0.3} />;
        })}
        {new Array(40).fill(0).map((_, i) => {
          const y = hor + 20 + random(`jz${i}`) * 420;
          const x = ((random(`jw${i}`) * 2400 + t * (1 + random(`jv${i}`))) % 2400) - 200;
          return <rect key={`s${i}`} x={x} y={y} width={60} height={2} fill="#8fa0ff" opacity={0.25} />;
        })}
      </g>
      {/* fountain */}
      <g transform={`translate(${fx},0)`}>
        <path d={`M -8 ${hor} C -4 ${hor - 200}, ${sway * 0.5 - 2} 340, ${sway} 170 C ${sway + 3} 340, 4 ${hor - 200}, 8 ${hor} Z`} fill="url(#jet)" filter="url(#soft)" />
        <ellipse cx={sway + 6} cy={210} rx={36} ry={70} fill="#fff" opacity={0.35} filter="url(#softer)" />
        <ellipse cx={sway + 30} cy={300} rx={40} ry={120} fill="#fff" opacity={0.18} filter="url(#softer)" />
        <ellipse cx={0} cy={hor} rx={70} ry={10} fill="#fff" opacity={0.5} filter="url(#soft)" />
        <rect x={-2} y={hor} width={4} height={120} fill="#fff" opacity={0.15} filter="url(#soft)" />
      </g>
    </svg>
  );
};
