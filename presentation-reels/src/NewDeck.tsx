import React from 'react';
import {Easing, interpolate} from 'remotion';
import {ThemeArt} from './Art';
import {Theme} from './themes';

const ease = Easing.bezier(0.16, 1, 0.3, 1);
const io = Easing.bezier(0.65, 0, 0.35, 1);
const c = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const e = (f: number, a: number, b: number, from = 0, to = 1, easing = ease) => interpolate(f, [a, b], [from, to], {...c, easing});
const cairo = 'Tajawal, sans-serif';

const Reveal: React.FC<{p: number; children: React.ReactNode; style?: React.CSSProperties; dy?: number}> = ({p, children, style, dy = 60}) => (
  <div style={{overflow: 'hidden', padding: '20px 40px', margin: '-20px -40px', ...style}}>
    <div style={{transform: `translateY(${(1 - p) * dy}px)`, opacity: Math.min(1, p * 1.5), filter: `blur(${(1 - p) * 12}px)`}}>{children}</div>
  </div>
);

export const NewDeck: React.FC<{theme: Theme; f: number}> = ({theme, f}) => {
  const A_END = 95, B_END = 175;
  // ---------- background art with continuous camera move ----------
  const zoom = interpolate(f, [0, 255], [1.22, 1.05], {...c, easing: Easing.out(Easing.quad)});
  const pan = e(f, A_END - 8, A_END + 22, 0, 1, io) + e(f, B_END - 8, B_END + 22, 0, 1, io);
  const blurBg = e(f, B_END - 4, B_END + 20, 0, 14, io);
  const dark = e(f, A_END - 8, A_END + 22, 0, 0.35, io) + e(f, B_END - 6, B_END + 20, 0, 0.25, io);

  // ---------- slide A ----------
  const titleIn = e(f, 6, 34);
  const toTop = e(f, 52, 80, 0, 1, io);
  const aOut = e(f, A_END - 8, A_END + 4, 1, 0, io);
  const tagIn = e(f, 22, 44);
  const subIn = e(f, 62, 86);

  // ---------- slide B ----------
  const bIn = e(f, A_END + 4, A_END + 30);
  const bOut = e(f, B_END - 6, B_END + 6, 1, 0, io);
  const count = Math.round(theme.stat.value * e(f, A_END + 10, A_END + 60, 0, 1, Easing.out(Easing.cubic)));

  // ---------- slide C ----------
  const cIn = e(f, B_END + 6, B_END + 30);

  return (
    <div style={{position: 'absolute', inset: 0, background: '#000', overflow: 'hidden', fontFamily: cairo}}>
      <div style={{position: 'absolute', inset: 0, transform: `scale(${zoom})`, filter: `blur(${blurBg}px)`}}>
        <ThemeArt id={theme.id} t={f} pan={pan} />
      </div>
      <div style={{position: 'absolute', inset: 0, background: `rgba(0,0,0,${dark})`}} />
      <div style={{position: 'absolute', inset: 0, background: 'linear-gradient(90deg, rgba(0,0,0,0.0), rgba(0,0,0,0) 50%, rgba(0,0,0,0.45))', opacity: bIn * bOut}} />

      {/* ===== A ===== */}
      {f < A_END + 6 && (
        <div style={{position: 'absolute', inset: 0, opacity: aOut}}>
          <div
            style={{
              position: 'absolute', left: 0, right: 0, top: interpolate(toTop, [0, 1], [300, 70]), textAlign: 'center',
              transform: `scale(${interpolate(toTop, [0, 1], [1, 0.42])})`, transformOrigin: '50% 0%',
            }}
          >
            <Reveal p={tagIn} dy={20}>
              <div style={{fontFamily: 'Inter, sans-serif', fontWeight: 600, fontSize: 30, letterSpacing: interpolate(tagIn, [0, 1], [30, 14]), color: theme.accent2}}>{theme.newTag}</div>
            </Reveal>
            <Reveal p={titleIn} dy={140}>
              <div style={{fontWeight: 900, fontSize: 250, lineHeight: 1.25, color: '#fff', textShadow: '0 20px 60px rgba(0,0,0,0.5)', direction: 'rtl'}}>{theme.newTitle}</div>
            </Reveal>
          </div>
          <div style={{position: 'absolute', right: 120, top: 520, direction: 'rtl', textAlign: 'right'}}>
            <div style={{height: 8, width: 160 * subIn, background: theme.accent, marginRight: 0, marginBottom: 22, borderRadius: 4, marginLeft: 'auto'}} />
            <Reveal p={subIn}>
              <div style={{fontWeight: 700, fontSize: 66, color: '#fff'}}>{theme.newSub}</div>
            </Reveal>
          </div>
        </div>
      )}

      {/* ===== B ===== */}
      {f >= A_END - 2 && f < B_END + 8 && (
        <div style={{position: 'absolute', inset: 0, opacity: bOut}}>
          <div style={{position: 'absolute', top: 60, left: 0, right: 0, textAlign: 'center', fontWeight: 900, fontSize: 64, color: '#fff', opacity: bIn}}>{theme.newTitle}</div>
          <div style={{position: 'absolute', right: 120, top: 300, direction: 'rtl', textAlign: 'right', width: 760}}>
            <Reveal p={e(f, A_END + 6, A_END + 30)}>
              <div style={{fontWeight: 900, fontSize: 92, color: '#fff', lineHeight: 1.3}}>{theme.stat.heading}</div>
            </Reveal>
            <div style={{height: 6, width: 220 * e(f, A_END + 14, A_END + 40), background: `linear-gradient(90deg, ${theme.accent2}, ${theme.accent})`, margin: '18px 0 30px auto', borderRadius: 3}} />
            {theme.stat.body.map((b, i) => (
              <Reveal key={i} p={e(f, A_END + 20 + i * 6, A_END + 44 + i * 6)} dy={30}>
                <div style={{fontWeight: 400, fontSize: 46, color: 'rgba(255,255,255,0.82)', lineHeight: 1.6}}>{b}</div>
              </Reveal>
            ))}
          </div>
          <div style={{position: 'absolute', left: 130, top: 330, opacity: e(f, A_END + 8, A_END + 26)}}>
            <div style={{fontFamily: 'Inter, sans-serif', fontWeight: 800, fontSize: 150, color: theme.accent2, letterSpacing: -4, lineHeight: 1}}>{count.toLocaleString('en-US')}</div>
            <div style={{direction: 'rtl', textAlign: 'left', fontWeight: 700, fontSize: 50, color: '#fff', marginTop: 10}}>
              {theme.stat.unit} <span style={{fontWeight: 400, color: 'rgba(255,255,255,0.65)', fontSize: 40}}>· {theme.stat.label}</span>
            </div>
          </div>
        </div>
      )}

      {/* ===== C ===== */}
      {f >= B_END - 2 && (
        <div style={{position: 'absolute', inset: 0}}>
          <Reveal p={cIn} style={{position: 'absolute', top: 150, left: 0, right: 0, textAlign: 'center'}}>
            <div style={{fontWeight: 900, fontSize: 96, color: '#fff', direction: 'rtl'}}>{theme.cardsTitle}</div>
          </Reveal>
          <div style={{position: 'absolute', top: 430, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 50, direction: 'rtl'}}>
            {theme.cards.map((card, i) => {
              const p = e(f, B_END + 14 + i * 7, B_END + 44 + i * 7);
              return (
                <div
                  key={i}
                  style={{
                    width: 460, height: 400, borderRadius: 36, background: 'rgba(255,255,255,0.08)', border: '1.5px solid rgba(255,255,255,0.22)',
                    boxShadow: '0 30px 80px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.25)',
                    transform: `translateY(${(1 - p) * 160}px) scale(${0.9 + 0.1 * p})`, opacity: p,
                    display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 10, position: 'relative', overflow: 'hidden',
                  }}
                >
                  <div style={{position: 'absolute', top: 0, left: 0, right: 0, height: 6, background: `linear-gradient(90deg, ${theme.accent}, ${theme.accent2})`}} />
                  <div style={{fontWeight: 900, fontSize: 130, color: theme.accent2, lineHeight: 1.1}}>{card.v}</div>
                  <div style={{fontWeight: 700, fontSize: 46, color: '#fff'}}>{card.l}</div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};
