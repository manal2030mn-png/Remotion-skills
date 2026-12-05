import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, random, staticFile, useCurrentFrame} from 'remotion';

export type Pro2Theme = {
  title: string;
  titleSize: number;
  titleTop: number;
  titleSplit?: {right: string; left: string; gap: number; center: number};
  zoomOrigin: string; // where the zoom-through dives into, e.g. '50% 20%'
  latin: string;
  tagline: string;
  hero: string;
  heroCut: string;
  s2: {img: string; value: number; suffix: string; label: string; heading: string; body: string};
  gallery: {img: string; label: string}[];
  s4: {img: string; heading: string; body: string; cards: {v: string; l: string}[]};
  accent: string;
};

export const PRO2_DURATION = 345;
const T2 = 84, T3 = 172, T4 = 262;

const ease = Easing.bezier(0.16, 1, 0.3, 1);
const io = Easing.bezier(0.83, 0, 0.17, 1);
const c = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const e = (f: number, a: number, b: number, from = 0, to = 1, easing = ease) => interpolate(f, [a, b], [from, to], {...c, easing});
const AR = 'Tajawal, sans-serif';
const LAT = 'Inter, sans-serif';

const BlurDefs = () => (
  <svg width="0" height="0" style={{position: 'absolute'}}>
    <defs>
      {[8, 20, 40, 70, 110].map((s) => (
        <filter key={s} id={`hb${s}`} x="-20%" y="0" width="140%" height="100%"><feGaussianBlur stdDeviation={`${s} 0`} /></filter>
      ))}
    </defs>
  </svg>
);
const hblur = (v: number) => {
  if (v < 3) return undefined;
  const steps = [8, 20, 40, 70, 110];
  const s = steps.reduce((a, b) => (Math.abs(b - v) < Math.abs(a - v) ? b : a));
  return `url(#hb${s})`;
};

const Photo: React.FC<{src: string; style?: React.CSSProperties}> = ({src, style}) => (
  <Img src={staticFile(src)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', ...style}} />
);

const Reveal: React.FC<{p: number; children: React.ReactNode; dy?: number; style?: React.CSSProperties}> = ({p, children, dy = 90, style}) => (
  <div style={{overflow: 'hidden', padding: '24px 40px', margin: '-24px -40px', ...style}}>
    <div style={{transform: `translateY(${(1 - p) * dy}px) skewY(${(1 - p) * 6}deg)`, opacity: Math.min(1, p * 2), filter: p < 1 ? `blur(${(1 - p) * 8}px)` : undefined}}>{children}</div>
  </div>
);

const Flare: React.FC<{x: number; y: number; o: number; color: string}> = ({x, y, o, color}) => (
  <>
    <div style={{position: 'absolute', left: x - 900, top: y - 3, width: 1800, height: 6, borderRadius: 3, background: `linear-gradient(90deg, transparent, ${color}, #fff, ${color}, transparent)`, opacity: o * 0.8, filter: 'blur(2px)', mixBlendMode: 'screen'}} />
    <div style={{position: 'absolute', left: x - 160, top: y - 160, width: 320, height: 320, borderRadius: '50%', background: `radial-gradient(circle, rgba(255,255,255,0.9), ${color} 25%, transparent 70%)`, opacity: o * 0.6, mixBlendMode: 'screen'}} />
  </>
);

const Grain: React.FC<{f: number}> = ({f}) => (
  <AbsoluteFill style={{opacity: 0.06, mixBlendMode: 'overlay', backgroundImage: 'repeating-radial-gradient(circle at 17% 32%, #fff 0 1px, transparent 1px 3px), repeating-radial-gradient(circle at 73% 61%, #000 0 1px, transparent 1px 4px)', backgroundPosition: `${Math.floor(random(`g${f}`) * 200)}px ${Math.floor(random(`h${f}`) * 200)}px`}} />
);

export const ProDeck2: React.FC<{theme: Pro2Theme}> = ({theme: t}) => {
  const f = useCurrentFrame();

  // ======= scene 1: depth title + zoom-through =======
  const titleP = e(f, 6, 40);
  const camX = interpolate(f, [0, T2], [30, -30]);
  const bgZ = interpolate(f, [0, T2], [1.16, 1.04], {...c, easing: Easing.out(Easing.quad)});
  const cutZ = interpolate(f, [0, T2], [1.22, 1.04], {...c, easing: Easing.out(Easing.quad)});
  const dive = e(f, T2 - 16, T2 + 6, 0, 1, Easing.in(Easing.cubic));
  const flareX = interpolate(f, [10, 70], [200, 1700], {...c, easing: io});
  const tagP = e(f, 26, 54);

  // ======= scene 2: slices + counter =======
  const l2 = f - T2;
  const sliceP = (i: number) => e(l2, -4 + i * 4, 22 + i * 4, 0, 1, io);
  const count = Math.round(t.s2.value * e(l2, 14, 64, 0, 1, Easing.out(Easing.cubic)));
  const whip2 = e(f, T3 - 12, T3 + 4, 0, 1, Easing.in(Easing.cubic));

  // ======= scene 3: 3D gallery =======
  const l3 = f - T3;
  const whipIn3 = e(l3, -4, 14, 1, 0, Easing.out(Easing.cubic));
  const dolly = interpolate(l3, [0, T4 - T3 + 10], [60, -2500], {...c, easing: Easing.inOut(Easing.sin)});
  const out3 = e(f, T4 - 8, T4 + 10, 0, 1, io);

  // ======= scene 4: mask split + cards =======
  const l4 = f - T4;

  const fade = e(f, 0, 5) * e(f, PRO2_DURATION - 10, PRO2_DURATION, 1, 0);

  const titleStyle: React.CSSProperties = {
    fontWeight: 900, fontSize: t.titleSize, lineHeight: 1, color: '#fff', whiteSpace: 'nowrap', direction: 'rtl',
    opacity: titleP, filter: titleP < 1 ? `blur(${(1 - titleP) * 26}px)` : undefined, textShadow: '0 30px 90px rgba(0,0,0,0.4)',
  };
  const open = interpolate(titleP, [0, 1], [-160, 0]);

  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden', fontFamily: AR, opacity: fade}}>
      <BlurDefs />

      {/* ================= SCENE 1 ================= */}
      {f < T2 + 8 && (
        <AbsoluteFill style={{transform: `scale(${1 + dive * 5})`, transformOrigin: t.zoomOrigin, filter: dive > 0.02 ? `blur(${dive * 14}px) brightness(${1 + dive * 1.5})` : undefined}}>
          <Photo src={t.hero} style={{transform: `translateX(${camX * 0.5}px) scale(${bgZ})`}} />
          <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.35), rgba(0,0,0,0) 40%, rgba(0,0,0,0.6))'}} />
          <div style={{position: 'absolute', left: 0, right: 0, top: t.titleTop, transform: `translateX(${camX * 0.9}px) scale(${interpolate(titleP, [0, 1], [1.3, 1])})`, textAlign: 'center'}}>
            {t.titleSplit ? (
              <div style={{position: 'relative', height: t.titleSize * 1.1}}>
                <div style={{...titleStyle, position: 'absolute', left: t.titleSplit.center + t.titleSplit.gap / 2 + open}}>{t.titleSplit.right}</div>
                <div style={{...titleStyle, position: 'absolute', right: 1920 - (t.titleSplit.center - t.titleSplit.gap / 2) + open}}>{t.titleSplit.left}</div>
              </div>
            ) : (
              <div style={titleStyle}>{t.title}</div>
            )}
          </div>
          <Photo src={t.heroCut} style={{transform: `translateX(${camX * 1.4}px) scale(${cutZ})`}} />
          <Flare x={flareX} y={t.titleTop + t.titleSize * 0.55} o={e(f, 10, 30) * e(f, 60, 80, 1, 0)} color={t.accent} />
          <div style={{position: 'absolute', left: 90, bottom: 80, opacity: tagP * (1 - dive)}}>
            <div style={{fontFamily: LAT, fontWeight: 600, fontSize: 26, letterSpacing: interpolate(tagP, [0, 1], [30, 12]), color: 'rgba(255,255,255,0.8)'}}>{t.latin}</div>
            <div style={{height: 2, width: 300 * tagP, background: t.accent, marginTop: 18}} />
          </div>
          <div style={{position: 'absolute', right: 90, bottom: 70, direction: 'rtl', opacity: tagP * (1 - dive)}}>
            <Reveal p={tagP} dy={50}><div style={{fontWeight: 700, fontSize: 54, color: '#fff'}}>{t.tagline}</div></Reveal>
          </div>
        </AbsoluteFill>
      )}

      {/* ================= SCENE 2 ================= */}
      {f >= T2 - 6 && f < T3 + 6 && (
        <AbsoluteFill style={{transform: `translateX(${-whip2 * 1400}px)`, filter: hblur(whip2 * 110)}}>
          {[0, 1, 2].map((i) => {
            const p = sliceP(i);
            const dir = i % 2 ? 1 : -1;
            return (
              <div key={i} style={{position: 'absolute', left: 0, right: 0, top: `${i * 33.34}%`, height: '33.34%', overflow: 'hidden'}}>
                <div style={{position: 'absolute', left: 0, width: 1920, height: 1080, top: -i * 360, transform: `translateX(${(1 - p) * dir * 1920}px)`, filter: hblur((1 - p) * 90)}}>
                  <Photo src={t.s2.img} style={{transform: `scale(${interpolate(l2, [0, 90], [1.15, 1.02], c)})`}} />
                </div>
              </div>
            );
          })}
          <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(0,0,0,0.78), rgba(0,0,0,0.2) 55%, rgba(0,0,0,0.65))', opacity: e(l2, 10, 30)}} />
          <div style={{position: 'absolute', left: 110, top: 330}}>
            <Reveal p={e(l2, 16, 40)}>
              <div style={{fontFamily: LAT, fontWeight: 800, fontSize: 150, color: '#fff', letterSpacing: -5, lineHeight: 1}}>
                {count.toLocaleString('en-US')}<span style={{color: t.accent}}>{t.s2.suffix}</span>
              </div>
            </Reveal>
            <div style={{height: 3, width: 520 * e(l2, 26, 56), background: `linear-gradient(90deg, ${t.accent}, transparent)`, margin: '26px 0'}} />
            <Reveal p={e(l2, 30, 52)} dy={40}>
              <div style={{fontWeight: 500, fontSize: 46, color: 'rgba(255,255,255,0.88)', direction: 'rtl', textAlign: 'left'}}>{t.s2.label}</div>
            </Reveal>
          </div>
          <div style={{position: 'absolute', right: 90, top: 300, width: 580, padding: '46px 50px', borderRadius: 32, direction: 'rtl', background: 'rgba(255,255,255,0.09)', border: '1px solid rgba(255,255,255,0.22)', backdropFilter: 'blur(26px)', boxShadow: '0 40px 100px rgba(0,0,0,0.45)', opacity: e(l2, 20, 42), transform: `translateX(${(1 - e(l2, 20, 50)) * 160}px) rotateY(${(1 - e(l2, 20, 50)) * -20}deg)`}}>
            <Reveal p={e(l2, 28, 54)}><div style={{fontWeight: 900, fontSize: 74, color: '#fff', lineHeight: 1.3}}>{t.s2.heading}</div></Reveal>
            <Reveal p={e(l2, 36, 62)} dy={40}><div style={{fontWeight: 400, fontSize: 37, color: 'rgba(255,255,255,0.8)', lineHeight: 1.7, marginTop: 16}}>{t.s2.body}</div></Reveal>
          </div>
        </AbsoluteFill>
      )}

      {/* ================= SCENE 3 : 3D gallery ================= */}
      {f >= T3 - 4 && f < T4 + 12 && (
        <AbsoluteFill style={{transform: `translateX(${whipIn3 * 1400}px)`, filter: hblur(whipIn3 * 110), opacity: 1 - out3}}>
          <Photo src={t.gallery[0].img} style={{filter: 'blur(40px) brightness(0.45)', transform: 'scale(1.3)'}} />
          <AbsoluteFill style={{perspective: 1500, perspectiveOrigin: '50% 45%'}}>
            {t.gallery.map((g, i) => {
              const x = i * 820 + dolly;
              const rot = interpolate(x, [-1600, 0, 1600], [38, 0, -38], c);
              const z = interpolate(Math.abs(x), [0, 1600], [0, -700], c);
              const appear = e(l3, 4 + i * 5, 30 + i * 5);
              return (
                <div key={i} style={{position: 'absolute', left: 960 - 330 + x, top: 230, width: 660, height: 560, transform: `translateZ(${z}px) rotateY(${rot}deg) translateY(${(1 - appear) * 200}px)`, opacity: appear, transformStyle: 'preserve-3d'}}>
                  <div style={{position: 'absolute', inset: 0, borderRadius: 30, overflow: 'hidden', boxShadow: '0 60px 120px rgba(0,0,0,0.6)', border: '1px solid rgba(255,255,255,0.25)'}}>
                    <Photo src={g.img} style={{transform: `scale(1.15) translateX(${-x * 0.04}px)`}} />
                    <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(0deg, rgba(0,0,0,0.7), transparent 45%)'}} />
                    <div style={{position: 'absolute', right: 34, bottom: 26, direction: 'rtl', fontWeight: 800, fontSize: 48, color: '#fff'}}>{g.label}</div>
                    <div style={{position: 'absolute', left: 34, bottom: 38, fontFamily: LAT, fontWeight: 700, fontSize: 20, letterSpacing: 6, color: t.accent}}>{String(i + 1).padStart(2, '0')}</div>
                  </div>
                </div>
              );
            })}
          </AbsoluteFill>
          <div style={{position: 'absolute', top: 90, left: 0, right: 0, textAlign: 'center', direction: 'rtl'}}>
            <Reveal p={e(l3, 6, 30)}><div style={{fontWeight: 900, fontSize: 70, color: '#fff'}}>معالم {t.title}</div></Reveal>
          </div>
        </AbsoluteFill>
      )}

      {/* ================= SCENE 4 ================= */}
      {f >= T4 - 6 && (
        <AbsoluteFill style={{opacity: e(l4, -6, 10)}}>
          <Photo src={t.s4.img} style={{filter: 'blur(36px) brightness(0.5)', transform: 'scale(1.3)'}} />
          <div style={{position: 'absolute', left: 90, top: 110, width: 960, height: 860, borderRadius: 36, overflow: 'hidden', clipPath: `inset(${(1 - e(l4, 0, 28, 0, 1, io)) * 50}% 0 ${(1 - e(l4, 0, 28, 0, 1, io)) * 50}% 0 round 36px)`, boxShadow: '0 50px 120px rgba(0,0,0,0.5)'}}>
            <Photo src={t.s4.img} style={{transform: `scale(${interpolate(l4, [0, 85], [1.35, 1.06], c)}) translateX(${interpolate(l4, [0, 85], [30, -30], c)}px)`}} />
          </div>
          <div style={{position: 'absolute', right: 110, top: 150, width: 680, direction: 'rtl'}}>
            <Reveal p={e(l4, 12, 38)}><div style={{fontWeight: 900, fontSize: 108, color: '#fff', lineHeight: 1.25}}>{t.s4.heading}</div></Reveal>
            <div style={{height: 3, width: 200 * e(l4, 22, 50), background: t.accent, margin: '22px 0 26px auto'}} />
            <Reveal p={e(l4, 22, 46)} dy={40}><div style={{fontWeight: 400, fontSize: 40, color: 'rgba(255,255,255,0.82)', lineHeight: 1.7}}>{t.s4.body}</div></Reveal>
            <div style={{display: 'flex', gap: 20, marginTop: 50}}>
              {t.s4.cards.map((cd, i) => {
                const p = e(l4, 32 + i * 6, 58 + i * 6);
                return (
                  <div key={i} style={{flex: 1, padding: '30px 14px', borderRadius: 24, background: 'rgba(255,255,255,0.09)', border: '1px solid rgba(255,255,255,0.2)', textAlign: 'center', opacity: p, transform: `translateY(${(1 - p) * 70}px) scale(${0.9 + 0.1 * p})`}}>
                    <div style={{fontWeight: 900, fontSize: 58, color: '#fff', lineHeight: 1.1}}>{cd.v}</div>
                    <div style={{fontWeight: 500, fontSize: 25, color: 'rgba(255,255,255,0.72)', marginTop: 8}}>{cd.l}</div>
                  </div>
                );
              })}
            </div>
          </div>
        </AbsoluteFill>
      )}

      {/* flash on the dive cut */}
      <AbsoluteFill style={{background: '#fff', opacity: e(f, T2 - 4, T2, 0, 0.5) * e(f, T2, T2 + 8, 1, 0), mixBlendMode: 'screen'}} />
      <div style={{position: 'absolute', left: 90, right: 90, top: 50, height: 2, background: 'rgba(255,255,255,0.15)', opacity: e(f, 30, 50)}}>
        <div style={{height: '100%', width: `${(f / PRO2_DURATION) * 100}%`, background: '#fff'}} />
      </div>
      <AbsoluteFill style={{background: 'radial-gradient(120% 100% at 50% 50%, transparent 60%, rgba(0,0,0,0.55))'}} />
      <Grain f={f} />
    </AbsoluteFill>
  );
};
