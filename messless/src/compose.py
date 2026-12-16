"""Compose MessLess store photos: real studio backgrounds + the MessLess pack mockup."""
import subprocess, os
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'photos')
OUT = os.path.join(HERE, 'comp')
os.makedirs(OUT, exist_ok=True)

pack = Image.open(os.path.join(HERE, 'pouch-front.png')).convert('RGBA')
pack = pack.crop(pack.getchannel('A').getbbox())


def place_bg(src, W, H, cx, cy, scale, tx, ty, name):
    """Scale src so that point (cx,cy) in fractions lands on (tx,ty); extend edges."""
    im = Image.open(os.path.join(P, src))
    w, h = im.size
    out = os.path.join(OUT, name)
    subprocess.run(['convert', os.path.join(P, src), '-virtual-pixel', 'Edge',
                    '-define', f'distort:viewport={W}x{H}+0+0',
                    '-distort', 'SRT', f'{cx*w},{cy*h} {scale} 0 {tx},{ty}',
                    '+repage', out], check=True)
    return Image.open(out).convert('RGBA')


def add_pack(bg, width, cx, bottom, angle=0, shadow=0.55, sw=1.0):
    pk = pack.resize((int(width), int(width * pack.height / pack.width)), Image.LANCZOS)
    rot = pk.rotate(angle, resample=Image.BICUBIC, expand=True)
    # contact shadow
    sh = Image.new('L', bg.size, 0)
    d = ImageDraw.Draw(sh)
    rw = width * 0.46 * sw
    d.ellipse([cx - rw, bottom - width * 0.05, cx + rw, bottom + width * 0.05], fill=int(255 * shadow))
    sh = sh.filter(ImageFilter.GaussianBlur(width * 0.035))
    dark = Image.new('RGBA', bg.size, (20, 38, 36, 255))
    bg = Image.composite(dark, bg, sh)
    # soft ambient shadow
    amb = Image.new('L', bg.size, 0)
    ImageDraw.Draw(amb).ellipse([cx - width * 0.55, bottom - width * 0.12, cx + width * 0.55, bottom + width * 0.09], fill=int(255 * shadow * 0.45))
    amb = amb.filter(ImageFilter.GaussianBlur(width * 0.08))
    bg = Image.composite(dark, bg, amb)
    x = int(cx - rot.width / 2)
    y = int(bottom - rot.height + width * 0.04)
    bg.alpha_composite(rot, (x, y))
    return bg


def grade(im, sat=0.85):
    return ImageEnhance.Color(im.convert('RGB')).enhance(sat)


# ---------- HERO 1290x1620 ----------
W, H = 1290, 1620
bg = place_bg('hero.jpg', W, H, 0.51, 0.72, 1620 / 931 * 1.12, 645, 1190, 'hero_bg.png')
bg = add_pack(bg, 640, 645, 1210, angle=6, shadow=0.6, sw=0.95)
grade(bg, 0.95).save(os.path.join(OUT, 'hero.jpg'), quality=88)

# ---------- BANNERS 1194x450 ----------
BW, BH = 1194, 450
specs = [
    ('ban1.jpg', 'arch.jpg', 0.50, 0.77, 0.60, [(250, 0, 5)]),
    ('ban2.jpg', 'white.jpg', 0.47, 0.71, 0.62, [(230, 34, 10), (230, -30, 2)]),
    ('ban3.jpg', 'hero.jpg', 0.51, 0.72, 0.95, [(215, 52, 12), (215, 0, 6), (215, -50, 0)]),
]
for out, src, cx, cy, sc, packs in specs:
    tx, ty = 320, 345
    bg = place_bg(src, BW, BH, cx, cy, sc, tx, ty, 'tmp_' + out.replace('.jpg', '.png'))
    for i, (wid, dx, ang) in enumerate(packs):
        bg = add_pack(bg, wid, tx + dx, ty + 8 - i * 6, angle=ang, shadow=0.5 if i == 0 else 0.25)
    grade(bg, 0.8).save(os.path.join(OUT, out), quality=88)

# ---------- PRODUCT THUMBS 600x600 on white podium ----------
for name, packs in [('p1.jpg', [(300, 0, 6)]), ('p2.jpg', [(270, 34, 12), (270, -30, 3)]),
                    ('p3.jpg', [(250, 50, 14), (250, 0, 7), (250, -48, 0)])]:
    bg = place_bg('white.jpg', 600, 600, 0.47, 0.71, 0.62, 300, 470, 'tmp_' + name.replace('.jpg', '.png'))
    for i, (wid, dx, ang) in enumerate(packs):
        bg = add_pack(bg, wid, 300 + dx, 478 - i * 6, angle=ang, shadow=0.5 if i == 0 else 0.25)
    grade(bg, 0.8).save(os.path.join(OUT, name), quality=86)

# ---------- ABOUT 600x600: pack on hero podium (tight) ----------
bg = place_bg('hero.jpg', 600, 600, 0.51, 0.72, 0.85, 300, 430, 'tmp_about.png')
bg = add_pack(bg, 330, 300, 440, angle=-5, shadow=0.55)
grade(bg, 0.95).save(os.path.join(OUT, 'about.jpg'), quality=86)

# ---------- CIRCLES 300x300 ----------
circ = {'c_bag.jpg': ('bag.jpg', 0.5, 0.45), 'c_car.jpg': ('car.jpg', 0.78, 0.45),
        'c_shirt.jpg': ('shirt.jpg', 0.45, 0.55), 'c_travel.jpg': ('travel.jpg', 0.55, 0.55),
        'c_coffee.jpg': ('coffee.jpg', 0.6, 0.62)}
for out, (src, fx, fy) in circ.items():
    im = Image.open(os.path.join(P, src)).convert('RGB')
    w, h = im.size
    s = min(w, h) * 0.75
    x0 = max(0, min(w - s, fx * w - s / 2)); y0 = max(0, min(h - s, fy * h - s / 2))
    grade(im.crop((int(x0), int(y0), int(x0 + s), int(y0 + s))).resize((300, 300), Image.LANCZOS), 0.75).save(os.path.join(OUT, out), quality=85)

for f in os.listdir(OUT):
    if f.startswith('tmp_') or f == 'hero_bg.png':
        os.remove(os.path.join(OUT, f))
print(sorted(os.listdir(OUT)))
