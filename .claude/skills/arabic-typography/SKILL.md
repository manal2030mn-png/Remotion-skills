---
name: arabic-typography
description: Professional Arabic typography for menus, websites, Salla/Zid stores, brand identities, banners and video text. Use whenever a design contains Arabic text — choosing Arabic fonts, pairing Arabic with Latin fonts, setting sizes/weights/line-height for Arabic, or making a font specimen for a client. Prevents defaulting to the same Arabic font (IBM Plex Sans Arabic) on every project.
---

# Arabic Typography (MENOVA)

## Rule zero: never default
Past projects used **IBM Plex Sans Arabic** almost everywhere (camelstep, daffy, bianchi, rushfa, kims, samim, contracts, menova). It is a safe body font, not a personality.
For every new project:
1. Read the brand (logo letterforms, Instagram mood, product type, price level).
2. Pick a **display/heading** Arabic font with character + a **body** Arabic font that is readable.
3. Do not reuse the previous project's pairing. Check with:
   `grep -rhoE "family=[A-Za-z+]+" --include=*.html <other project dirs> | sort | uniq -c`
4. If the user asked to choose, render a specimen (see Scripts) and send it as an image.

## Catalog (all on Google Fonts → work on the web, Netlify/Cloudflare, and are in Canva)

### Display / headings (personality)
| Font | Mood | Best for |
|---|---|---|
| **Reem Kufi** (400–700) | geometric Kufi, modern-heritage | coffee, Saudi brands, dates, oud |
| **Reem Kufi Fun** | playful Kufi | kids, desserts, juice |
| **El Messiri** (400–700) | elegant, soft curves | spa, beauty, abayas, perfume |
| **Aref Ruqaa** (400/700) | Ruqaa calligraphy | luxury accents, one word only, invitations |
| **Amiri** (400/700) | classic Naskh, literary | law, Quran/education, premium heritage |
| **Lalezar** | heavy, bold poster | burgers, fast food, sales banners |
| **Rakkas** | bold Thuluth-like display | Ramadan, heritage restaurants, events |
| **Lemonada** (300–700) | rounded, friendly | cafes, bakeries, ice-cream, kids |
| **Marhey** (300–700) | hand-drawn, fun | street food, juice, social posts |
| **Blaka / Blaka Ink** | gothic-Arabic, edgy | streetwear, barbers, bold brands |
| **Jomhuria / Katibeh** | condensed display | big hero words, posters |
| **Badeen Display** | contemporary display | fashion, art, campaigns |
| **Kufam** | modern Kufi with italics | tech, sport, energetic brands |
| **Ruwudu / Alyamama** | contemporary serif | editorial, luxury, real estate |
| **Baloo Bhaijaan 2** (400–800) | round, bubbly | kids, sweets, juice, fun brands |
| **Cairo Play** (200–1000) | Cairo with playful ligatures | youth, gaming, sport, events |
| **Reem Kufi Ink / Aref Ruqaa Ink** | color-font versions | big hero words, posters |
| **Handjet** (100–900) | pixel/modular | tech, gaming, neon, night events |
| **Vibes** | bold contemporary display | social posts, sales, youthful |
| **Qahiri** | old Cairo Kufi | heritage, Egyptian/Levant food, coffee houses |
| **Playpen Sans Arabic** (100–800) | handwriting | notes, kids, friendly cafes |
| **Mirza** (400–700) | classic Naskh display | oud, perfume, heritage hospitality |

### Body / UI (readability)
| Font | Character | Notes |
|---|---|---|
| **Alexandria** (100–900) | modern geometric, wide | great for luxury minimal + numbers |
| **Readex Pro** (200–700) | rounded geometric | friendly, food & retail |
| **Cairo** (200–1000) | tight, popular | dense menus, many items |
| **Tajawal** (200–900) ⭐ | clean, modern, very Saudi | MUST-HAVE: user's favorite. Built into Salla & Zid & Canva; use 800–900 for headings, 400–500 body, 300 on dark. Bang Cafe store uses it |
| **Almarai** (300–800) | Saudi, very readable | stores, gov-like trust |
| **Beiruti** (200–900) | contemporary, crisp | fashion, beauty, editorial UI |
| **Zain** (200–900) | modern, slightly condensed | stores, apps, cards |
| **Fustat** (200–800) | humanist, warm | cafes, restaurants |
| **Mada** (200–900) | clean, soft | clinics, services |
| **Noto Kufi Arabic** (100–900) | robust Kufi body | signage, dashboards |
| **Changa** (200–800) | squared, techy | gaming, tech, sport |
| **Markazi Text** (400–700) | text serif | long reading, legal, books |
| **IBM Plex Sans Arabic** | neutral corporate | only if nothing else fits |
| **Vazirmatn** (100–900) | very clean, neutral | dashboards, forms, long UI |
| **Estedad** (100–900) | modern, soft | apps, services, startups |
| **Rubik** (300–900) | rounded, friendly | food delivery, apps |
| **Harmattan** (400–700) | readable Naskh-sans | education, long text |
| **Noto Naskh Arabic / Scheherazade New / Lateef** | traditional Naskh | Quran circles, education, legal text |

## Tajawal (always available)
Tajawal is a core font for MENOVA: offer it in every specimen as one option, and use it whenever the client or platform (Salla/Zid theme) needs a safe, clean Arabic font. Pair a display font with Tajawal body for personality (e.g. Reem Kufi + Tajawal, El Messiri + Tajawal, Lalezar + Tajawal).

## Ready pairings by industry (display + body + Latin)
| Industry | Arabic display | Arabic body | Latin |
|---|---|---|---|
| Specialty coffee (modern) | Reem Kufi 600 | Alexandria 300/500 | Jost / Manrope |
| Coffee (warm, cozy) | Lemonada 600 | Fustat 400 | DM Serif Display + DM Sans |
| Luxury restaurant / dates | Ruwudu 600 | Alexandria 300 | Cormorant Garamond |
| Burger / fast food | Lalezar | Cairo 600 | Anton / Bebas Neue |
| Pizza / Italian | El Messiri 700 | Readex Pro 400 | Playfair Display |
| Desserts / chocolate / ice-cream | El Messiri 600 or Lemonada | Beiruti 400 | Fraunces |
| Spa / beauty / perfume | Aref Ruqaa (accent) + El Messiri | Beiruti 300 | Cormorant / Bodoni Moda |
| Abayas / fashion | Badeen Display or Ruwudu | Zain 400 | Italiana / Gloock |
| Law / consulting | Amiri 700 | Markazi Text or Almarai | Libre Baskerville |
| Clinic / services | Mada 700 | Mada 400 | Inter / Manrope |
| Kids / juice / fun | Reem Kufi Fun or Marhey | Readex Pro | Fredoka |
| Ramadan / heritage events | Rakkas or Aref Ruqaa | Amiri | Cinzel |
| Tech / apps | Kufam or Changa | Zain | Space Grotesk |
| Stores (Salla/Zid) | Tajawal 800 | Tajawal 400 | Poppins |
| Stores (alt) | Almarai 800 | Almarai 400 | Poppins |
| Coffee merch / minimal brown store | Tajawal 700 | Tajawal 300/400 | Jost |
| Any project (safe + modern) | Tajawal 900 | Tajawal 400 | Manrope / Inter |

## Premium (non-Google) fonts — reference only
Popular in Saudi branding but licensed/commercial: 29LT Bukra, GE SS Two, Ping AR+LT, Somar, Frutiger Arabic, Bahij, DIN Next Arabic, Thmanyah Sans/Serif (free from Thmanyah for personal & commercial use — check license before embedding). Use them only if the client owns the license or supplies the files; otherwise pick the closest Google font:
- 29LT Bukra → Alexandria / Kufam · GE SS Two → Tajawal / Almarai · DIN Next Arabic → Noto Kufi Arabic · Somar → Zain / Beiruti

## Setting Arabic correctly
- `dir="rtl"` + `lang="ar"` on html; use logical CSS (`margin-inline-start`, `text-align:start`).
- **Never** `letter-spacing` on Arabic (breaks joining). Set `letter-spacing:0` on Arabic, keep tracking only for Latin caps.
- **Never** italic/oblique Arabic; never `text-transform`.
- Arabic looks ~15–20% smaller than Latin at the same px: body 16–18px, menu item names 18–22px, hero 44–72px (mobile 34–48px).
- `line-height`: body 1.7–1.9, headings 1.25–1.4 (Arabic needs room for dots/descenders).
- Weights: headings 600–800, body 300–400. Light (200/300) only on large sizes on dark backgrounds.
- Mixed text: declare both fonts, Latin first for Latin glyphs:
  `font-family:'Jost','Alexandria',sans-serif;` (Latin font lacks Arabic → falls through).
  For Arabic-first brands put the Arabic font first and add `unicode-range` or a separate `.en` class.
- Prices: decide Western (25) vs Arabic-Indic (٢٥) digits once per project and keep it. Menus in KSA: Western digits + ﷼ icon or "ر.س" are clearest.
- Calligraphic fonts (Aref Ruqaa, Rakkas): headings of 1–4 words max, never paragraphs or buttons.
- Load only used weights: `https://fonts.googleapis.com/css2?family=Reem+Kufi:wght@600&family=Alexandria:wght@300;500&display=swap`.

## Platform notes
- **Salla / Zid themes**: only the theme's font list is available unless custom CSS (Salla Pro / Zid Growth) → then `@import` Google Fonts. Almarai, Tajawal, Cairo, IBM Plex are usually in the list.
- **Canva**: all fonts above exist in Canva; tell the user the exact name.
- **Video text (ffmpeg/Remotion)**: render Arabic via Chromium/HTML (shaping is correct), not ffmpeg drawtext.

## Scripts
`scripts/specimen.py "<sample text>" "<Font A>,<Font B>,..." out.png` → renders a side-by-side specimen image (Chromium/Playwright) so the user can pick. Example:
`python3 .claude/skills/arabic-typography/scripts/specimen.py "قهوة تصنع يومك" "Reem Kufi,El Messiri,Lemonada,Alexandria,Ruwudu,Lalezar" /tmp/spec.png`
