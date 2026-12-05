import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, random, staticFile, useCurrentFrame} from 'remotion';

export type ProTheme = {
  id: string;
  title: string; // big Arabic title
  latin: string;
  tagline: string;
  hero: string; // background photo
  heroCut: string; // cutout png (subject) placed over the title
  heroTitleTop: number; // y of the title in px
  titleSize?: number;
  titleSplit?: {right: string; left: string; gap: number; center: number};
  s2: {img: string; value: number; suffix: string; label: string; heading: string; body: string};
  s3: {img: string; heading: string; body: string; cards: {v: string; l: string}[]};
  accent: string;
};

const ease = Easing.bezier(0.16, 1, 0.3, 1);
const io = Easing.bezier(0.76, 0, 0.24, 1);
const c = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const e = (f: number, a: number, b: number, from = 0, to = 1, easing = ease) => interpolate(f, [a, b], [from, to], {...c, easing});
const AR = 'Tajawal, sans-serif';
const LAT = 'Inter, sans-serif';

const Grain: React.FC<{f: number}> = ({f}) => {
  const ox = Math.floor(random(`g${Math.floor(f / 2)}`) * 200);
  const oy = Math.floor(random(`h${Math.floor(f / 2)}`) * 200);
  return (
    <AbsoluteFill style={{opacity: 0.07, mixBlendMode: 'overlay', backgroundImage: 'repeating-radial-gradient(circle at 17% 32%, #fff 0 1px, transparent 1px 3px), repeating-radial-gradient(circle at 73% 61%, #000 0 1px, transparent 1px 4px)', backgroundPosition: `${ox}px ${oy}px`}} />
  );
};

const LineReveal: React.FC<{p: number; children: React.ReactNode; style?: React.CSSProperties; dy?: number}> = ({p, children, style, dy = 80}) => (
  <div style={{overflow: 'hidden', padding: '24px 40px', margin: '-24px -40px', ...style}}>
    <div style={{transform: `translateY(${(1 - p) * dy}px)`, opacity: Math.min(1, p * 2)}}>{children}</div>
  </div>
);

const Photo: React.FC<{src: string; scale: number; x?: number; y?: number; blur?: number; style?: React.CSSProperties}> = ({src, scale, x = 0, y = 0, blur = 0, style}) => (
  <Img src={staticFile(src)} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', transform: `translate(${x}px, ${y}px) scale(${scale})`, filter: blur ? `blur(${blur}px)` : undefined, ...style}} />
);

export const PRO_DURATION = 270;

export const ProDeck: React.FC<{theme: ProTheme}> = ({theme}) => {
  const f = useCurrentFrame();
  const T2 = 92, T3 = 180;

  // ================= SCENE 1 : depth title =================
  const s1 = f < T2 + 20;
  const camZ = interpolate(f, [0, T2 + 20], [1.18, 1.0], {...c, easing: Easing.out(Easing.quad)});
  const cutZ = interpolate(f, [0, T2 + 20], [1.24, 1.0], {...c, easing: Easing.out(Easing.quad)});
  const titleP = e(f, 8, 46);
  const titleTrack = interpolate(titleP, [0, 1], [60, 0]);
  const tagP = e(f, 30, 60);
  const sweep = interpolate(f, [20, 70], [-600, 2400], {...c, easing: io});
  const out1 = e(f, T2 - 6, T2 + 16, 0, 1, io); // zoom-through transition

  // ================= SCENE 2 : stat =================
  const in2 = e(f, T2 - 4, T2 + 22, 0, 1, io);
  const l2 = f - T2;
  const count = Math.round(theme.s2.value * e(l2, 12, 62, 0, 1, Easing.out(Easing.cubic)));
  const out2 = e(f, T3 - 6, T3 + 14, 0, 1, io);

  // ================= SCENE 3 : split + cards =================
  const l3 = f - T3;
  const in3 = e(l3, -6, 20, 0, 1, io);

  const fade = e(f, 0, 6) * e(f, PRO_DURATION - 8, PRO_DURATION, 1, 0);

  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden', fontFamily: AR, opacity: fade}}>
      {/* ---------- scene 1 ---------- */}
      {s1 && (
        <AbsoluteFill style={{transform: `scale(${1 + out1 * 0.6})`, opacity: 1 - out1, filter: `blur(${out1 * 18}px)`}}>
          <Photo src={theme.hero} scale={camZ} />
          <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.35), rgba(0,0,0,0) 40%, rgba(0,0,0,0.55))'}} />
          <div style={{position: 'absolute', left: 0, right: 0, top: theme.heroTitleTop, textAlign: 'center', transform: `scale(${interpolate(titleP, [0, 1], [1.25, 1])})`}}>
            {(() => {
              const st: React.CSSProperties = {
                fontWeight: 900, fontSize: theme.titleSize ?? 420, lineHeight: 1, color: '#fff', direction: 'rtl', letterSpacing: titleTrack,
                opacity: titleP, filter: `blur(${(1 - titleP) * 30}px)`, textShadow: '0 30px 80px rgba(0,0,0,0.35)', whiteSpace: 'nowrap',
              };
              const sp = theme.titleSplit;
              if (!sp) return <div style={st}>{theme.title}</div>;
              const open = interpolate(titleP, [0, 1], [-120, 0]);
              return (
                <div style={{position: 'relative', height: (theme.titleSize ?? 420) * 1.1}}>
                  <div style={{...st, position: 'absolute', left: sp.center + sp.gap / 2 + open, textAlign: 'left'}}>{sp.right}</div>
                  <div style={{...st, position: 'absolute', right: 1920 - (sp.center - sp.gap / 2) + open, textAlign: 'right'}}>{sp.left}</div>
                </div>
              );
            })()}
          </div>
          {/* subject in front of the title */}
          <Photo src={theme.heroCut} scale={cutZ} />
          {/* light sweep */}
          <div style={{position: 'absolute', top: -200, left: sweep, width: 260, height: 1500, transform: 'rotate(18deg)', background: 'linear-gradient(90deg, transparent, rgba(255,255,255,0.18), transparent)', mixBlendMode: 'screen'}} />
          {/* HUD */}
          <div style={{position: 'absolute', left: 90, bottom: 80, opacity: tagP, transform: `translateY(${(1 - tagP) * 30}px)`}}>
            <div style={{fontFamily: LAT, fontWeight: 600, fontSize: 26, letterSpacing: 12, color: 'rgba(255,255,255,0.75)'}}>{theme.latin}</div>
            <div style={{height: 2, width: 280 * tagP, background: theme.accent, margin: '18px 0'}} />
          </div>
          <div style={{position: 'absolute', right: 90, bottom: 72, direction: 'rtl', opacity: tagP, transform: `translateY(${(1 - tagP) * 30}px)`}}>
            <div style={{fontWeight: 700, fontSize: 52, color: '#fff'}}>{theme.tagline}</div>
          </div>
        </AbsoluteFill>
      )}

      {/* ---------- scene 2 ---------- */}
      {f >= T2 - 6 && f < T3 + 16 && (
        <AbsoluteFill style={{opacity: in2 * (1 - out2), transform: `scale(${interpolate(in2, [0, 1], [1.25, 1]) * (1 - out2 * 0.08)})`}}>
          <Photo src={theme.s2.img} scale={interpolate(l2, [0, 110], [1.12, 1.0], c)} x={interpolate(l2, [0, 110], [40, -40], c)} />
          <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(0,0,0,0.75) 0%, rgba(0,0,0,0.25) 50%, rgba(0,0,0,0.7) 100%)'}} />
          {/* stat left */}
          <div style={{position: 'absolute', left: 110, top: 360}}>
            <LineReveal p={e(l2, 10, 34)}>
              <div style={{fontFamily: LAT, fontWeight: 800, fontSize: 150, color: '#fff', letterSpacing: -5, lineHeight: 1}}>
                {count.toLocaleString('en-US')}
                <span style={{color: theme.accent}}>{theme.s2.suffix}</span>
              </div>
            </LineReveal>
            <div style={{height: 3, width: 520 * e(l2, 22, 52), background: `linear-gradient(90deg, ${theme.accent}, transparent)`, margin: '26px 0'}} />
            <LineReveal p={e(l2, 26, 48)} dy={40}>
              <div style={{fontWeight: 500, fontSize: 46, color: 'rgba(255,255,255,0.85)', direction: 'rtl', textAlign: 'left'}}>{theme.s2.label}</div>
            </LineReveal>
          </div>
          {/* glass card right */}
          <div
            style={{
              position: 'absolute', right: 90, top: 300, width: 580, padding: '46px 50px', borderRadius: 32, direction: 'rtl',
              background: 'rgba(255,255,255,0.08)', border: '1px solid rgba(255,255,255,0.2)', backdropFilter: 'blur(24px)',
              boxShadow: '0 40px 100px rgba(0,0,0,0.4)', opacity: e(l2, 16, 40), transform: `translateX(${(1 - e(l2, 16, 46)) * 120}px)`,
            }}
          >
            <div style={{fontFamily: LAT, fontSize: 22, letterSpacing: 8, color: theme.accent, fontWeight: 700, direction: 'ltr', textAlign: 'right'}}>02</div>
            <LineReveal p={e(l2, 24, 50)}>
              <div style={{fontWeight: 900, fontSize: 76, color: '#fff', lineHeight: 1.3, marginTop: 6}}>{theme.s2.heading}</div>
            </LineReveal>
            <LineReveal p={e(l2, 32, 58)} dy={40}>
              <div style={{fontWeight: 400, fontSize: 38, color: 'rgba(255,255,255,0.78)', lineHeight: 1.7, marginTop: 16}}>{theme.s2.body}</div>
            </LineReveal>
          </div>
        </AbsoluteFill>
      )}

      {/* ---------- scene 3 ---------- */}
      {f >= T3 - 6 && (
        <AbsoluteFill style={{opacity: in3}}>
          <Photo src={theme.s3.img} scale={1.25} blur={30} style={{opacity: 0.55}} />
          <AbsoluteFill style={{background: 'rgba(0,0,0,0.45)'}} />
          {/* framed photo sliding in with mask */}
          <div
            style={{
              position: 'absolute', left: 90, top: 110, width: 960, height: 860, borderRadius: 36, overflow: 'hidden',
              clipPath: `inset(0 ${(1 - e(l3, 0, 30, 0, 1, io)) * 100}% 0 0 round 36px)`, boxShadow: '0 50px 120px rgba(0,0,0,0.5)',
            }}
          >
            <Photo src={theme.s3.img} scale={interpolate(l3, [0, 90], [1.3, 1.08], c)} />
          </div>
          <div style={{position: 'absolute', right: 110, top: 150, width: 680, direction: 'rtl'}}>
            <div style={{fontFamily: LAT, fontSize: 22, letterSpacing: 8, color: theme.accent, fontWeight: 700, direction: 'ltr', textAlign: 'right', opacity: e(l3, 10, 30)}}>03</div>
            <LineReveal p={e(l3, 12, 40)}>
              <div style={{fontWeight: 900, fontSize: 104, color: '#fff', lineHeight: 1.25}}>{theme.s3.heading}</div>
            </LineReveal>
            <div style={{height: 3, width: 200 * e(l3, 22, 50), background: theme.accent, margin: '22px 0 26px auto'}} />
            <LineReveal p={e(l3, 22, 48)} dy={40}>
              <div style={{fontWeight: 400, fontSize: 40, color: 'rgba(255,255,255,0.8)', lineHeight: 1.7}}>{theme.s3.body}</div>
            </LineReveal>
            <div style={{display: 'flex', gap: 20, marginTop: 50}}>
              {theme.s3.cards.map((cd, i) => {
                const p = e(l3, 34 + i * 6, 62 + i * 6);
                return (
                  <div key={i} style={{flex: 1, padding: '30px 18px', borderRadius: 24, background: 'rgba(255,255,255,0.08)', border: '1px solid rgba(255,255,255,0.18)', textAlign: 'center', opacity: p, transform: `translateY(${(1 - p) * 60}px)`}}>
                    <div style={{fontWeight: 900, fontSize: 60, color: '#fff', lineHeight: 1.1}}>{cd.v}</div>
                    <div style={{fontWeight: 500, fontSize: 26, color: 'rgba(255,255,255,0.7)', marginTop: 8}}>{cd.l}</div>
                  </div>
                );
              })}
            </div>
          </div>
        </AbsoluteFill>
      )}

      {/* persistent progress bar + vignette + grain */}
      <div style={{position: 'absolute', left: 90, right: 90, top: 50, height: 2, background: 'rgba(255,255,255,0.15)', opacity: e(f, 30, 50)}}>
        <div style={{height: '100%', width: `${(f / PRO_DURATION) * 100}%`, background: '#fff'}} />
      </div>
      <AbsoluteFill style={{background: 'radial-gradient(120% 100% at 50% 50%, transparent 60%, rgba(0,0,0,0.55))'}} />
      <Grain f={f} />
    </AbsoluteFill>
  );
};
