from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from PIL import Image
from lxml import etree
import os, copy

D = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(D, 'img')
W, H = 1920, 1080
PX = 6350  # EMU per px (13.333in / 1920)

NAVY = '0B1530'; NAVY2 = '111F45'; CARD = '18295A'; CARD2 = '213670'
LIME = 'C8F560'; ORANGE = 'FF8A3D'; WHITE = 'FFFFFF'; MUTED = 'AEB9D6'; SKY = '6FB7FF'; PINK = 'FF5C8A'
FONT = 'Tajawal'

prs = Presentation()
prs.slide_width = Emu(W * PX); prs.slide_height = Emu(H * PX)
BL = prs.slide_layouts[6]

def E(v): return Emu(int(v * PX))
def rgb(h): return RGBColor.from_string(h)

def bg(s, color=NAVY):
    f = s.background.fill; f.solid(); f.fore_color.rgb = rgb(color)

def rect(s, x, y, w, h, color, shape=MSO_SHAPE.RECTANGLE, radius=None, alpha=None, line=None):
    sh = s.shapes.add_shape(shape, E(x), E(y), E(w), E(h))
    sh.shadow.inherit = False
    if color is None: sh.fill.background()
    else:
        sh.fill.solid(); sh.fill.fore_color.rgb = rgb(color)
        if alpha is not None:
            clr = sh.fill._xPr.find(qn('a:solidFill'))[0]
            a = etree.SubElement(clr, qn('a:alpha')); a.set('val', str(int(alpha * 100000)))
    if line: sh.line.color.rgb = rgb(line[0]); sh.line.width = Pt(line[1])
    else: sh.line.fill.background()
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius / min(w, h)
    return sh

def grad(s, x, y, w, h, stops, angle=0):
    """stops: list of (pos0-1, color, alpha0-1)"""
    sh = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(x), E(y), E(w), E(h))
    sh.line.fill.background(); sh.shadow.inherit = False
    spPr = sh._element.spPr
    for t in ('a:solidFill', 'a:noFill', 'a:gradFill'):
        for el in spPr.findall(qn(t)): spPr.remove(el)
    g = etree.Element(qn('a:gradFill')); g.set('rotWithShape', '1')
    gl = etree.SubElement(g, qn('a:gsLst'))
    for p, c, a in stops:
        gs = etree.SubElement(gl, qn('a:gs')); gs.set('pos', str(int(p * 100000)))
        sc = etree.SubElement(gs, qn('a:srgbClr')); sc.set('val', c)
        al = etree.SubElement(sc, qn('a:alpha')); al.set('val', str(int(a * 100000)))
    lin = etree.SubElement(g, qn('a:lin')); lin.set('ang', str(int(angle * 60000))); lin.set('scaled', '0')
    prst = spPr.find(qn('a:prstGeom'))
    prst.addnext(g)
    return sh

def photo(s, name, x, y, w, h, fx=0.5, fy=0.5):
    p = os.path.join(IMG, name + '.jpg')
    iw, ih = Image.open(p).size
    pic = s.shapes.add_picture(p, E(x), E(y), E(w), E(h))
    tr = w / h; ir = iw / ih
    if ir > tr:  # crop sides
        keep = tr / ir; extra = 1 - keep
        l = extra * fx; pic.crop_left = l; pic.crop_right = extra - l
    else:
        keep = ir / tr; extra = 1 - keep
        t = extra * fy; pic.crop_top = t; pic.crop_bottom = extra - t
    return pic

def text(s, x, y, w, h, runs, size=28, color=WHITE, bold=False, align='r', anchor='t', lh=1.15, rtl=True, font=FONT):
    """runs: str or list of paragraphs; each paragraph str or list of (text, dict)"""
    tb = s.shapes.add_textbox(E(x), E(y), E(w), E(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}[anchor]
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {'r': PP_ALIGN.RIGHT, 'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER}[align]
        p.line_spacing = lh
        if rtl: p._p.get_or_add_pPr().set('rtl', '1')
        segs = para if isinstance(para, list) else [(para, {})]
        for t, st in segs:
            r = p.add_run(); r.text = t
            f = r.font; f.size = Pt(st.get('size', size) * 0.6); f.bold = st.get('bold', bold)
            f.color.rgb = rgb(st.get('color', color)); f.name = st.get('font', font)
            rPr = r._r.get_or_add_rPr()
            for tag in ('a:latin', 'a:ea', 'a:cs'):
                el = rPr.find(qn(tag))
                if el is None: el = etree.SubElement(rPr, qn(tag))
                el.set('typeface', st.get('font', font))
    return tb

def chip(s, x, y, w, h, label, color=LIME, tcolor=NAVY, size=24):
    rect(s, x, y, w, h, color, MSO_SHAPE.ROUNDED_RECTANGLE, radius=h / 2)
    text(s, x, y, w, h, label, size=size, color=tcolor, bold=True, align='c', anchor='m')

def card(s, x, y, w, h, color=CARD, radius=28, alpha=None, line=None):
    return rect(s, x, y, w, h, color, MSO_SHAPE.ROUNDED_RECTANGLE, radius=radius, alpha=alpha, line=line)

def header(s, kicker, title, num=None, x=110, w=1700):
    if num:
        text(s, x, 70, w, 40, [[(num, {'color': LIME, 'bold': True}), ('  ' + kicker, {'color': MUTED})]], size=26)
    else:
        text(s, x, 70, w, 40, kicker, size=26, color=LIME, bold=True)
    text(s, x, 112, w, 110, title, size=68, bold=True)

def line(s, x1, y1, x2, y2, color, wt=4, arrow=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x1), E(y1), E(x2), E(y2))
    c.line.color.rgb = rgb(color); c.line.width = Pt(wt)
    if arrow:
        ln = c.line._get_or_add_ln(); te = etree.SubElement(ln, qn('a:tailEnd')); te.set('type', 'triangle'); te.set('w', 'med'); te.set('len', 'med')
    return c

def footer(s, n):
    text(s, 110, 1010, 600, 40, 'فيزياء ١  •  الحركة المتسارعة', size=20, color=MUTED, align='l', rtl=True)
    text(s, 1610, 1010, 200, 40, f'{n:02d}', size=20, color=MUTED, bold=True, align='r')

def notes(s, t): s.notes_slide.notes_text_frame.text = t

slides = []
def new():
    s = prs.slides.add_slide(BL); bg(s); slides.append(s); return s

# ---------- 1 COVER ----------
s = new()
photo(s, 'race', 0, 0, W, H, fx=0.35)
grad(s, 0, 0, W, H, [(0, NAVY, 0.15), (0.45, NAVY, 0.55), (1, NAVY, 0.97)], angle=0)
grad(s, 0, 700, W, 380, [(0, NAVY, 0), (1, NAVY, 0.9)], angle=90)
chip(s, 1490, 150, 320, 60, 'فيزياء ١  |  أول ثانوي', size=24)
text(s, 900, 240, 910, 260, 'التسارع', size=210, bold=True, lh=1.0)
text(s, 900, 500, 910, 70, [[('ACCELERATION', {'color': LIME, 'bold': True, 'font': 'Montserrat'})]], size=46, rtl=False, align='r')
text(s, 900, 590, 910, 110, 'كيف تتغيّر السرعة؟ ولماذا نشعر بالاندفاع عند الانطلاق والتوقف؟', size=34, color=MUTED, lh=1.3)
rect(s, 1700, 740, 110, 8, LIME)
text(s, 1100, 770, 710, 50, 'الفصل الثالث: الحركة المتسارعة', size=30, bold=True)
text(s, 1100, 820, 710, 50, 'إعداد المعلمة: ....................', size=28, color=MUTED)
notes(s, 'افتتاح الدرس: اعرضي الشريحة واسألي الطالبات: متى تشعرين بأنك تندفعين للخلف في السيارة؟')

# ---------- 2 OBJECTIVES ----------
s = new()
photo(s, 'speedo', 0, 0, 700, H, fx=0.3)
grad(s, 0, 0, 700, H, [(0, NAVY, 0), (1, NAVY, 0.95)], angle=0)
text(s, 760, 70, 1050, 40, 'بنهاية الدرس ستكونين قادرة على', size=26, color=LIME, bold=True)
text(s, 760, 112, 1050, 110, 'أهداف الدرس', size=68, bold=True)
objs = ['تعريف التسارع وتحديد وحدته  m/s²',
        'التمييز بين التسارع الموجب والسالب (التباطؤ)',
        'المقارنة بين التسارع المتوسط والتسارع اللحظي',
        'حساب التسارع من ميل منحنى (السرعة – الزمن)',
        'تطبيق معادلات الحركة بتسارع ثابت لحل المسائل']
for i, o in enumerate(objs):
    y = 270 + i * 140
    card(s, 760, y, 1050, 112, CARD, radius=24)
    rect(s, 1690, y + 22, 96, 68, LIME, MSO_SHAPE.ROUNDED_RECTANGLE, radius=18)
    text(s, 1690, y + 22, 96, 68, f'0{i+1}', size=32, color=NAVY, bold=True, align='c', anchor='m', rtl=False)
    text(s, 800, y, 860, 112, o, size=32, anchor='m')
footer(s, 2)

# ---------- 3 WARM UP ----------
s = new()
photo(s, 'traffic2', 1240, 0, 680, H, fx=0.3)
grad(s, 1240, 0, 680, H, [(0, NAVY, 0.95), (0.6, NAVY, 0.2), (1, NAVY, 0)], angle=0)
header(s, 'نشاط تهيئة • ٣ دقائق', 'أشعلي تفكيرك!', x=110, w=1300)
text(s, 110, 245, 1300, 60, 'انطلقت سيارتان من السكون عند الإشارة الخضراء…', size=34, color=MUTED)
for i, (lbl, t, c) in enumerate([('السيارة A', '4 ثوانٍ', LIME), ('السيارة B', '10 ثوانٍ', ORANGE)]):
    x = 760 - i * 650
    card(s, x, 340, 600, 300, CARD, radius=30)
    rect(s, x, 340, 600, 10, c)
    text(s, x + 40, 380, 520, 50, lbl, size=34, bold=True, color=c)
    text(s, x + 40, 440, 520, 120, [[('0 → 100', {'size': 64, 'bold': True}), (' km/h', {'size': 30, 'color': MUTED})]], size=64, rtl=False, align='r')
    text(s, x + 40, 560, 520, 50, 'خلال ' + t, size=34, color=WHITE)
card(s, 110, 690, 1250, 230, NAVY2, radius=30, line=(LIME, 2))
text(s, 150, 715, 1170, 60, '؟  أيّهما أكبر تسارعاً… ولماذا؟', size=44, bold=True, color=LIME)
text(s, 150, 790, 1170, 120, ['• ماذا يحدث لسرعتك عندما يضغط السائق على البنزين؟ وعلى الفرامل؟',
                              '• هل يمكن أن يتسارع جسم وسرعته ثابتة المقدار؟ (فكّري في المنعطف)'], size=28, color=WHITE, lh=1.35)
footer(s, 3)
notes(s, 'الإجابة: السيارة A تسارعها ≈ 6.9 m/s² والسيارة B ≈ 2.8 m/s². التغير في السرعة نفسه لكن الزمن أقل ⇐ تسارع أكبر. المنعطف: تغيّر الاتجاه = تسارع.')

# ---------- 4 DEFINITION ----------
s = new()
header(s, 'المفهوم الأساسي', 'ما هو التسارع؟', num='01')
text(s, 760, 245, 1050, 130, [[('التسارع: ', {'bold': True, 'color': LIME}), ('المعدّل الزمني لتغيّر السرعة المتجهة، أي مقدار التغيّر في السرعة خلال كل ثانية.', {})]], size=36, lh=1.35)
card(s, 110, 245, 600, 420, CARD, radius=34)
text(s, 110, 280, 600, 50, 'القانون', size=28, color=MUTED, align='c')
text(s, 110, 340, 600, 160, [[('a = ', {}), ('Δv', {'color': LIME}), (' / ', {}), ('Δt', {'color': ORANGE})]], size=76, bold=True, align='c', rtl=False, font='Montserrat')
text(s, 110, 520, 600, 60, 'a = (vf − vi) / (tf − ti)', size=34, color=WHITE, align='c', rtl=False, font='Montserrat')
facts = [('الوحدة', 'متر لكل ثانية تربيع  m/s²', LIME),
         ('نوع الكمية', 'كمية متجهة: لها مقدار واتجاه', SKY),
         ('متى يحدث؟', 'إذا تغيّر مقدار السرعة أو اتجاهها أو كلاهما', ORANGE)]
for i, (k, v, c) in enumerate(facts):
    y = 420 + i * 160
    card(s, 760, y, 1050, 135, CARD, radius=24)
    rect(s, 1792, y + 25, 8, 85, c)
    text(s, 800, y + 18, 960, 45, k, size=26, color=c, bold=True)
    text(s, 800, y + 62, 960, 60, v, size=34, bold=True)
photo(s, 'watch', 110, 700, 600, 230, fy=0.5)
grad(s, 110, 700, 600, 230, [(0, NAVY, 0), (1, NAVY, 0.6)], angle=0)
text(s, 140, 840, 540, 70, 'مثال: 2 m/s² تعني أن السرعة تزداد 2 m/s كل ثانية', size=26, bold=True)
footer(s, 4)

# ---------- 5 SIGN ----------
s = new()
header(s, 'اتجاه التسارع', 'موجب أم سالب؟', num='02')
text(s, 110, 245, 1700, 60, 'القاعدة الذهبية: قارني اتجاه التسارع باتجاه السرعة — لا تنظري للإشارة وحدها!', size=34, color=MUTED)
cases = [('v موجبة  +  a موجب', 'تزداد السرعة', '→  →', LIME, 'تسارع'),
         ('v موجبة  +  a سالب', 'تتناقص السرعة', '→  ←', ORANGE, 'تباطؤ'),
         ('v سالبة  +  a سالب', 'تزداد السرعة', '←  ←', LIME, 'تسارع'),
         ('v سالبة  +  a موجب', 'تتناقص السرعة', '←  →', ORANGE, 'تباطؤ')]
for i, (cond, res, arr, c, tag) in enumerate(cases):
    col = i % 2; row = i // 2
    x = 960 - col * 850 + (0 if col == 0 else 0); x = 960 if col == 0 else 110
    y = 340 + row * 250
    card(s, x, y, 800, 220, CARD, radius=28)
    chip(s, x + 30, y + 30, 160, 52, tag, color=c, size=24)
    text(s, x + 220, y + 28, 550, 60, cond, size=34, bold=True, rtl=True)
    text(s, x + 220, y + 95, 550, 60, res, size=32, color=c, bold=True)
    text(s, x + 30, y + 120, 250, 80, arr, size=54, color=WHITE, bold=True, align='c', rtl=False)
card(s, 110, 860, 1650, 110, NAVY2, radius=24, line=(PINK, 2))
text(s, 150, 860, 1570, 110, [[('⚠ مفهوم خاطئ شائع: ', {'color': PINK, 'bold': True}), ('التسارع السالب لا يعني دائماً التباطؤ؛ قد يعني زيادة السرعة في الاتجاه السالب.', {})]], size=30, anchor='m')
footer(s, 5)

# ---------- 6 AVG vs INST ----------
s = new()
header(s, 'نوعان من التسارع', 'المتوسط واللحظي', num='03')
for i, (t, d, f, c) in enumerate([
    ('التسارع المتوسط', 'التغيّر الكلي في السرعة مقسوماً على الفترة الزمنية كاملة.', 'ميل الخط القاطع بين نقطتين على منحنى (v–t)', LIME),
    ('التسارع اللحظي', 'التسارع عند لحظة زمنية معيّنة بالضبط.', 'ميل المماس للمنحنى عند تلك النقطة', ORANGE)]):
    y = 260 + i * 300
    card(s, 860, y, 950, 260, CARD, radius=28)
    rect(s, 1782, y + 30, 8, 200, c)
    text(s, 900, y + 25, 860, 60, t, size=40, bold=True, color=c)
    text(s, 900, y + 92, 860, 80, d, size=30, lh=1.3)
    text(s, 900, y + 180, 860, 50, '◀  ' + f, size=26, color=MUTED)
# graph
card(s, 110, 260, 700, 560, NAVY2, radius=28)
ox, oy = 190, 740
line(s, ox, oy, 770, oy, MUTED, 2.5, arrow=True); line(s, ox, oy, ox, 300, MUTED, 2.5, arrow=True)
text(s, 730, 750, 60, 40, 't', size=28, color=MUTED, align='c', rtl=False)
text(s, 150, 290, 40, 40, 'v', size=28, color=MUTED, align='c', rtl=False)
pts = [(ox + i * 14, oy - (i * 14) ** 2 / 1000 * 0.9 - 10) for i in range(0, 41)]
for a, b in zip(pts, pts[1:]):
    line(s, a[0], a[1], b[0], b[1], SKY, 5)
p1, p2 = pts[8], pts[36]
line(s, p1[0] - 40, p1[1] + (p2[1] - p1[1]) / (p2[0] - p1[0]) * -40, p2[0] + 40, p2[1] + (p2[1] - p1[1]) / (p2[0] - p1[0]) * 40, LIME, 3)
pt = pts[24]; sl = 2 * (24 * 14) / 1000 * 0.9
line(s, pt[0] - 130, pt[1] + sl * 130, pt[0] + 130, pt[1] - sl * 130, ORANGE, 3)
for p, c in [(p1, LIME), (p2, LIME), (pt, ORANGE)]:
    rect(s, p[0] - 10, p[1] - 10, 20, 20, c, MSO_SHAPE.OVAL)
text(s, 130, 790, 660, 40, [[('━ قاطع = متوسط   ', {'color': LIME}), ('━ مماس = لحظي', {'color': ORANGE})]], size=24, align='c')
card(s, 110, 860, 1700, 110, NAVY2, radius=24, line=(LIME, 2))
text(s, 150, 860, 1620, 110, [[('💡 ', {}), ('في الحركة بتسارع ثابت: التسارع المتوسط = التسارع اللحظي، ويكون منحنى (v–t) خطاً مستقيماً.', {})]], size=30, anchor='m')
footer(s, 6)

# ---------- 7 V-T GRAPH ----------
s = new()
header(s, 'قراءة الرسوم البيانية', 'منحنى السرعة – الزمن', num='04')
card(s, 110, 250, 900, 700, NAVY2, radius=30)
ox, oy, gw, gh = 200, 860, 760, 540
for k in range(1, 6):
    line(s, ox, oy - k * 100, ox + gw - 20, oy - k * 100, '24366B', 1)
line(s, ox, oy, ox + gw, oy, MUTED, 2.5, arrow=True); line(s, ox, oy, ox, oy - gh - 20, MUTED, 2.5, arrow=True)
text(s, ox + gw - 120, oy + 12, 140, 40, 'الزمن t (s)', size=22, color=MUTED, align='c')
text(s, ox - 80, oy - gh - 70, 220, 40, 'السرعة v (m/s)', size=22, color=MUTED, align='l')
line(s, ox, oy - 100, ox + 300, oy - 400, LIME, 6)      # accel
line(s, ox + 300, oy - 400, ox + 520, oy - 400, SKY, 6)  # const
line(s, ox + 520, oy - 400, ox + 700, oy - 60, ORANGE, 6)  # decel
text(s, ox + 20, oy - 380, 260, 40, 'a موجب', size=24, color=LIME, bold=True, align='c')
text(s, ox + 300, oy - 460, 220, 40, 'a = 0', size=24, color=SKY, bold=True, align='c', rtl=False)
text(s, ox + 560, oy - 300, 200, 40, 'a سالب', size=24, color=ORANGE, bold=True, align='c')
# shaded area hint
info = [('الميل = التسارع', 'a = Δv / Δt  (ميل الخط)', LIME),
        ('المساحة تحت المنحنى = الإزاحة', 'نحسبها كمساحة مثلث أو مستطيل أو شبه منحرف', SKY),
        ('خط مستقيم مائل', 'يعني تسارعاً ثابتاً', ORANGE),
        ('خط أفقي', 'سرعة ثابتة ⇐ التسارع صفر', MUTED)]
for i, (k, v, c) in enumerate(info):
    y = 250 + i * 178
    card(s, 1060, y, 750, 155, CARD, radius=24)
    rect(s, 1782, y + 28, 8, 100, c)
    text(s, 1100, y + 22, 660, 55, k, size=32, bold=True, color=c)
    text(s, 1100, y + 80, 660, 60, v, size=26, color=WHITE)
footer(s, 7)

# ---------- 8 EQUATIONS ----------
s = new()
header(s, 'أدوات حل المسائل', 'معادلات الحركة بتسارع ثابت', num='05')
eqs = [('vf = vi + a t', 'لا تحتوي على الإزاحة  d', LIME, '①'),
       ('d = vi t + ½ a t²', 'لا تحتوي على السرعة النهائية  vf', SKY, '②'),
       ('vf² = vi² + 2 a d', 'لا تحتوي على الزمن  t', ORANGE, '③')]
for i, (e, m, c, n) in enumerate(eqs):
    x = 1260 - i * 575
    card(s, x, 260, 550, 420, CARD, radius=32)
    rect(s, x, 260, 550, 12, c)
    text(s, x, 300, 550, 80, n, size=64, color=c, bold=True, align='c')
    text(s, x + 20, 400, 510, 120, e, size=50, bold=True, align='c', anchor='m', rtl=False, font='Montserrat')
    rect(s, x + 60, 545, 430, 2, '2E4585')
    text(s, x + 30, 565, 490, 90, m, size=28, color=c, align='c', bold=True)
card(s, 110, 720, 1700, 250, NAVY2, radius=28, line=(LIME, 2))
text(s, 150, 745, 1620, 50, 'خطوات الحل الذكية', size=34, bold=True, color=LIME)
for i, st in enumerate(['اكتبي المعطيات بالرموز', 'حدّدي المطلوب', 'اختاري المعادلة التي ينقصها المتغيّر غير المطلوب', 'عوّضي واحسبي مع الوحدة']):
    x = 1390 - i * 420
    rect(s, x + 330, 820, 56, 56, LIME, MSO_SHAPE.OVAL)
    text(s, x + 330, 820, 56, 56, str(i + 1), size=28, color=NAVY, bold=True, align='c', anchor='m', rtl=False)
    text(s, x, 815, 315, 130, st, size=25, lh=1.25)
footer(s, 8)

# ---------- 9 EXAMPLE 1 ----------
def example(n, kicker, title, img, q, given, steps, answer, fx=0.5):
    s = new()
    photo(s, img, 0, 0, 640, H, fx=fx)
    grad(s, 0, 0, 640, H, [(0, NAVY, 0), (1, NAVY, 0.9)], angle=0)
    chip(s, 60, 60, 230, 56, kicker, color=LIME, size=24)
    text(s, 700, 70, 1110, 40, 'مثال محلول', size=26, color=LIME, bold=True)
    text(s, 700, 112, 1110, 100, title, size=62, bold=True)
    card(s, 700, 235, 1110, 140, CARD, radius=24)
    text(s, 740, 235, 1030, 140, q, size=29, anchor='m', lh=1.3)
    text(s, 1360, 410, 450, 45, 'المعطيات', size=28, color=SKY, bold=True)
    for i, g in enumerate(given):
        card(s, 1360, 465 + i * 95, 450, 80, NAVY2, radius=18)
        text(s, 1360, 465 + i * 95, 450, 80, g, size=30, bold=True, align='c', anchor='m', rtl=False, font='Montserrat')
    text(s, 700, 410, 620, 45, 'الحل', size=28, color=LIME, bold=True)
    for i, (lab, eq) in enumerate(steps):
        y = 465 + i * 120
        card(s, 700, y, 620, 105, CARD, radius=20)
        text(s, 730, y + 8, 560, 40, lab, size=22, color=MUTED)
        text(s, 730, y + 45, 560, 55, eq, size=30, bold=True, rtl=False, align='r', font='Montserrat')
    card(s, 700, 920 - (0 if len(steps) <= 3 else -0), 1110, 70, LIME, radius=20)
    text(s, 700, 920, 1110, 70, answer, size=32, color=NAVY, bold=True, align='c', anchor='m')
    return s
s = example(1, 'تسارع موجب', 'سيارة تنطلق 🏁', 'race2',
            'سيارة سباق تبدأ من السكون وتصل سرعتها إلى 20 m/s خلال 5 s. احسبي تسارعها والمسافة التي قطعتها.',
            ['vi = 0', 'vf = 20 m/s', 't = 5 s'],
            [('1) التسارع', 'a = (20 − 0) ÷ 5 = 4 m/s²'), ('2) الإزاحة (المعادلة ②)', 'd = 0 + ½ × 4 × 5² = 50 m'), ('تحقّق بالمعادلة ③', '20² = 0 + 2 × 4 × 50 ✓')],
            'الإجابة:  a = 4 m/s²   و   d = 50 m', fx=0.4)
footer(s, 9)

s = example(2, 'تسارع سالب', 'الفرامل 🛑', 'trails',
            'سيارة تسير بسرعة 30 m/s، ضغط السائق الفرامل فتوقفت بعد 6 s. احسبي التسارع ومسافة التوقف.',
            ['vi = 30 m/s', 'vf = 0', 't = 6 s'],
            [('1) التسارع', 'a = (0 − 30) ÷ 6 = −5 m/s²'), ('2) مسافة التوقف', 'd = ½ (30 + 0) × 6 = 90 m'), ('معنى الإشارة', 'a عكس اتجاه الحركة ⇐ تباطؤ')],
            'الإجابة:  a = −5 m/s²   و   مسافة التوقف = 90 m', fx=0.6)
footer(s, 10)
notes(s, 'سؤال إثرائي: لماذا تُحدَّد مسافة أمان بين السيارات؟ لو كانت السرعة 60 m/s بنفس التباطؤ تصبح مسافة التوقف 360 m (أربعة أضعاف) لأن d ∝ v².')

# ---------- 11 FREE FALL ----------
s = new()
photo(s, 'sky1', 960, 0, 960, H, fx=0.5)
grad(s, 960, 0, 960, H, [(0, NAVY, 0.95), (0.5, NAVY, 0.3), (1, NAVY, 0)], angle=0)
header(s, 'حالة خاصة', 'السقوط الحر', num='06', x=110, w=900)
text(s, 110, 245, 880, 130, 'حركة جسم تحت تأثير الجاذبية الأرضية فقط مع إهمال مقاومة الهواء.', size=32, color=MUTED, lh=1.35)
card(s, 110, 380, 880, 200, CARD, radius=30)
text(s, 110, 395, 880, 110, [[('g = 9.8', {'color': LIME}), (' m/s²', {'size': 40, 'color': WHITE})]], size=80, bold=True, align='c', rtl=False, font='Montserrat')
text(s, 110, 525, 880, 50, 'تسارع ثابت نحو مركز الأرض لجميع الأجسام', size=28, align='c')
card(s, 110, 610, 880, 320, NAVY2, radius=28, line=(SKY, 2))
text(s, 150, 630, 800, 50, 'مثال: كرة سقطت من السكون، بعد 3 s:', size=30, bold=True, color=SKY)
text(s, 150, 700, 800, 70, 'v = g t = 9.8 × 3 = 29.4 m/s', size=34, bold=True, rtl=False, align='r', font='Montserrat')
text(s, 150, 780, 800, 70, 'd = ½ g t² = ½ × 9.8 × 9 = 44.1 m', size=34, bold=True, rtl=False, align='r', font='Montserrat')
text(s, 150, 860, 800, 50, 'هل تسقط الريشة والمطرقة معاً على القمر؟ نعم!', size=26, color=LIME)
footer(s, 11)

# ---------- 12 APPLICATIONS ----------
s = new()
header(s, 'الفيزياء من حولنا', 'التسارع في حياتنا', num='07')
apps = [('rocket', 'إطلاق صاروخ', '≈ 30 m/s²', 0.5), ('coaster', 'الأفعوانية', 'حتى 4g', 0.5),
        ('land', 'إقلاع الطائرة', '≈ 3 m/s²', 0.6), ('sport', 'سيارة رياضية', '≈ 10 m/s²', 0.5)]
for i, (im, t, v, fx) in enumerate(apps):
    x = 1390 - i * 427
    photo(s, im, x, 260, 400, 560, fx=fx)
    grad(s, x, 260, 400, 560, [(0, NAVY, 0), (0.55, NAVY, 0.1), (1, NAVY, 0.95)], angle=90)
    text(s, x + 25, 690, 350, 50, t, size=32, bold=True)
    text(s, x + 25, 740, 350, 60, v, size=40, bold=True, color=LIME, rtl=False, align='r', font='Montserrat')
card(s, 110, 860, 1700, 110, NAVY2, radius=24, line=(LIME, 2))
text(s, 150, 860, 1620, 110, [[('🛡 الوسادة الهوائية: ', {'color': LIME, 'bold': True}), ('تُطيل زمن توقف الراكب فيقلّ تسارعه (التباطؤ) وتقلّ الإصابة.', {})]], size=30, anchor='m')
footer(s, 12)

# ---------- 13 DIVIDER ----------
s = new()
photo(s, 'class2', 0, 0, W, H, fy=0.4)
grad(s, 0, 0, W, H, [(0, NAVY, 0.6), (1, NAVY, 0.97)], angle=0)
chip(s, 1530, 210, 280, 60, 'دليل المعلمة', size=26)
text(s, 700, 290, 1110, 300, ['استراتيجيات', 'تدريس الدرس'], size=110, bold=True, lh=1.05)
text(s, 700, 730, 1110, 60, '٥ استراتيجيات نشطة تجعل الطالبة محور التعلّم', size=36, color=MUTED)
for i, t in enumerate(['فكّر • زاوج • شارك', 'المختبر المصغّر', 'الجيكسو', 'تحدّي السرعة', 'KWL']):
    w_ = 300; x = 1510 - i * 320
    chip(s, x, 830, w_, 60, t, color=CARD2, tcolor=WHITE, size=24)
footer(s, 13)

# ---------- 14 THINK PAIR SHARE ----------
def strat(n, title, sub, img=None, fx=0.5):
    s = new()
    header(s, f'استراتيجية {n}', title, num=f'S{n}')
    text(s, 110, 225, 1700, 50, sub, size=30, color=MUTED)
    return s
s = strat(1, 'فكّر – زاوج – شارك', 'الهدف: تنشيط المعرفة السابقة وكشف المفاهيم الخاطئة حول التسارع')
steps = [('فكّري', '1 دقيقة', 'تقرأ كل طالبة سؤال السيارتين (A و B) وتكتب إجابتها بصمت مع التبرير.', LIME),
         ('زاوجي', '2 دقيقتان', 'تتبادل كل طالبتين الإجابة، وتتفقان على إجابة واحدة مقنعة.', SKY),
         ('شاركي', '3 دقائق', 'تعرض بعض الثنائيات إجاباتها، وتناقش المعلمة: هل السالب = تباطؤ دائماً؟', ORANGE)]
for i, (t, d, v, c) in enumerate(steps):
    x = 1260 - i * 575
    card(s, x, 320, 550, 470, CARD, radius=30)
    rect(s, x + 205, 350, 140, 140, c, MSO_SHAPE.OVAL)
    text(s, x + 205, 350, 140, 140, str(i + 1), size=72, color=NAVY, bold=True, align='c', anchor='m', rtl=False)
    text(s, x, 510, 550, 60, t, size=44, bold=True, align='c', color=c)
    chip(s, x + 185, 580, 180, 46, d, color=NAVY2, tcolor=WHITE, size=22)
    text(s, x + 40, 645, 470, 140, v, size=25, align='c', lh=1.3)
    if i < 2: text(s, x - 40, 520, 40, 60, '◀', size=36, color=MUTED, align='c', rtl=False)
card(s, 110, 830, 1700, 140, NAVY2, radius=24, line=(LIME, 2))
text(s, 150, 830, 1620, 140, [[('أداة التقييم: ', {'color': LIME, 'bold': True}), ('بطاقة صغيرة تكتب فيها الطالبة إجابتها الأولى ثم إجابتها بعد النقاش، لملاحظة تغيّر الفهم.', {})]], size=30, anchor='m', lh=1.3)
footer(s, 14)

# ---------- 15 MINI LAB ----------
s = strat(2, 'المختبر المصغّر', 'تعلّم بالاستقصاء: نقيس التسارع بأدوات بسيطة داخل الفصل')
photo(s, 'lab', 110, 300, 560, 660, fx=0.45)
grad(s, 110, 300, 560, 660, [(0, NAVY, 0), (0.6, NAVY, 0), (1, NAVY, 0.85)], angle=90)
text(s, 140, 860, 500, 80, 'كل مجموعة = 4 طالبات', size=30, bold=True)
card(s, 1260, 300, 550, 660, CARD, radius=28)
text(s, 1300, 330, 470, 50, '🧰 الأدوات', size=34, bold=True, color=LIME)
text(s, 1300, 400, 470, 400, ['• لوح خشبي مائل (كتب تحته)', '• كرة أو سيارة لعبة', '• شريط قياس متري', '• ساعة إيقاف (الجوال)', '• ورقة رسم بياني'], size=29, lh=1.6)
card(s, 720, 300, 500, 660, CARD, radius=28)
text(s, 760, 330, 420, 50, '📋 الخطوات', size=34, bold=True, color=SKY)
text(s, 760, 400, 420, 540, ['١. ضعي علامات عند 0.5 و 1 و 1.5 m',
                             '٢. أفلتي الكرة من السكون وسجّلي الزمن لكل مسافة (3 محاولات)',
                             '٣. احسبي التسارع:  a = 2d / t²',
                             '٤. ارسمي منحنى (d – t²) وقارني نتائج المجموعات'], size=27, lh=1.45)
footer(s, 15)

# ---------- 16 JIGSAW ----------
s = strat(3, 'الجيكسو (التعلّم التعاوني)', 'كل طالبة خبيرة في جزء… وتعلّمه لمجموعتها')
groups = [('١', 'تعريف التسارع وإشارته', LIME), ('٢', 'منحنى السرعة – الزمن', SKY), ('٣', 'المعادلات الثلاث', ORANGE), ('٤', 'السقوط الحر', PINK)]
for i, (n_, t, c) in enumerate(groups):
    x = 1400 - i * 430
    card(s, x, 310, 410, 250, CARD, radius=28)
    rect(s, x, 310, 410, 10, c)
    text(s, x, 340, 410, 50, 'مجموعة الخبيرات ' + n_, size=26, color=c, bold=True, align='c')
    text(s, x + 20, 400, 370, 130, t, size=34, bold=True, align='c', anchor='m')
for i, (t, d) in enumerate([('المجموعات الأم', 'تُقسَّم الطالبات إلى مجموعات من 4، لكل طالبة رقم من ١ إلى ٤'),
                            ('مجموعات الخبيرات', 'تجتمع صاحبات الرقم نفسه 10 دقائق لدراسة جزئهن بعمق'),
                            ('العودة والتعليم', 'تعود كل خبيرة لمجموعتها الأم وتشرح جزأها في 3 دقائق'),
                            ('التقويم', 'اختبار قصير فردي يشمل الأجزاء الأربعة')]):
    x = 1400 - i * 430
    rect(s, x + 175, 600, 60, 60, WHITE, MSO_SHAPE.OVAL)
    text(s, x + 175, 600, 60, 60, str(i + 1), size=28, color=NAVY, bold=True, align='c', anchor='m', rtl=False)
    text(s, x, 680, 410, 50, t, size=30, bold=True, align='c', color=LIME)
    text(s, x + 15, 735, 380, 200, d, size=25, align='c', color=WHITE, lh=1.35)
line(s, 330, 630, 1590, 630, '2E4585', 2)
footer(s, 16)

# ---------- 17 SPEED CHALLENGE + EXIT ----------
s = strat(4, 'تحدّي السرعة + بطاقة الخروج', 'تقويم تكويني ممتع يقيس الفهم قبل نهاية الحصة')
card(s, 960, 300, 850, 660, CARD, radius=30)
text(s, 1000, 330, 770, 60, '🏆 تحدّي السرعة (Kahoot / Wordwall)', size=34, bold=True, color=LIME)
text(s, 1000, 410, 770, 520, ['• 8 أسئلة سريعة: 20 ثانية لكل سؤال',
                              '• تتنافس المجموعات على السبورة أو عبر الجوال',
                              '• أسئلة حسابية + أسئلة مفاهيمية عن إشارة التسارع',
                              '• نقاط إضافية لأسرع إجابة صحيحة',
                              '• المعلمة تناقش السؤال الأكثر خطأً فوراً'], size=29, lh=1.6)
card(s, 110, 300, 800, 660, WHITE, radius=30)
rect(s, 110, 300, 800, 110, ORANGE, MSO_SHAPE.ROUNDED_RECTANGLE, radius=30)
rect(s, 110, 360, 800, 50, ORANGE)
text(s, 110, 300, 800, 110, 'EXIT TICKET  •  بطاقة الخروج', size=36, bold=True, color=WHITE, align='c', anchor='m')
text(s, 160, 450, 700, 50, 'الاسم: ..........................', size=28, color=NAVY)
text(s, 160, 530, 700, 150, 'دراجة تزداد سرعتها من 2 m/s إلى 8 m/s خلال 3 s. ما تسارعها؟', size=32, bold=True, color=NAVY, lh=1.35)
for i, t in enumerate(['أ) 2 m/s²', 'ب) 3.3 m/s²', 'ج) 6 m/s²']):
    rect(s, 520 - i * 0, 690 + i * 80, 340, 64, 'EEF2FB', MSO_SHAPE.ROUNDED_RECTANGLE, radius=14)
    text(s, 520, 690 + i * 80, 320, 64, t, size=28, color=NAVY, bold=True, anchor='m', rtl=True)
text(s, 160, 700, 330, 200, 'كم أنا واثقة؟\n😟  😐  😃', size=28, color=NAVY, align='c', lh=1.6)
footer(s, 17)
notes(s, 'إجابة بطاقة الخروج: a = (8 − 2) ÷ 3 = 2 m/s² (أ).')

# ---------- 18 KWL ----------
s = strat(5, 'جدول KWL + خريطة المفاهيم', 'تبدأ به الحصة وتنتهي به… لتقيس الطالبة تعلّمها بنفسها')
cols = [('K', 'ماذا أعرف؟', 'السرعة = المسافة ÷ الزمن\nالسيارة تسرع وتبطئ', LIME),
        ('W', 'ماذا أريد أن أعرف؟', 'كيف أحسب مقدار التغيّر في السرعة؟\nلماذا نندفع عند التوقف؟', SKY),
        ('L', 'ماذا تعلّمت؟', 'a = Δv/Δt  ووحدته m/s²\nالسالب ليس دائماً تباطؤاً', ORANGE)]
for i, (k, t, ex, c) in enumerate(cols):
    x = 1260 - i * 575
    card(s, x, 300, 550, 430, CARD, radius=30)
    text(s, x, 320, 550, 110, k, size=96, bold=True, color=c, align='c', rtl=False, font='Montserrat')
    text(s, x, 440, 550, 55, t, size=34, bold=True, align='c')
    rect(s, x + 60, 510, 430, 2, '2E4585')
    text(s, x + 40, 530, 470, 180, ex, size=26, color=MUTED, align='c', lh=1.4)
card(s, 110, 770, 1700, 200, NAVY2, radius=26, line=(LIME, 2))
text(s, 150, 790, 1620, 50, '🗺 خريطة المفاهيم في نهاية الدرس', size=32, bold=True, color=LIME)
chain = ['السرعة المتجهة', 'التسارع', 'منحنى v–t', 'المعادلات', 'السقوط الحر']
for i, t in enumerate(chain):
    x = 1460 - i * 330
    chip(s, x, 870, 290, 64, t, color=CARD2, tcolor=WHITE, size=26)
    if i < 4: text(s, x - 40, 870, 40, 64, '◀', size=28, color=LIME, align='c', anchor='m', rtl=False)
footer(s, 18)

# ---------- 19 QUIZ ----------
s = new()
header(s, 'تقويم ختامي', 'اختبري نفسك ✍', num='08')
qs = [('ما وحدة قياس التسارع؟', 'm/s²'),
      ('قطار تزداد سرعته من 10 إلى 25 m/s خلال 5 s. احسبي تسارعه.', '3 m/s²'),
      ('صح أم خطأ: التسارع السالب يعني دائماً تباطؤ الجسم.', 'خطأ'),
      ('سقط حجر من السكون، ما سرعته بعد 2 s؟', '19.6 m/s')]
for i, (q, a) in enumerate(qs):
    col = i % 2; row = i // 2
    x = 960 if col == 0 else 110; y = 270 + row * 340
    card(s, x, y, 850, 300, CARD, radius=28)
    rect(s, x + 730, y + 30, 90, 90, LIME, MSO_SHAPE.ROUNDED_RECTANGLE, radius=22)
    text(s, x + 730, y + 30, 90, 90, str(i + 1), size=48, color=NAVY, bold=True, align='c', anchor='m', rtl=False)
    text(s, x + 40, y + 30, 670, 170, q, size=32, bold=True, lh=1.35)
    chip(s, x + 40, y + 215, 300, 56, 'الإجابة: ' + a, color=NAVY2, tcolor=LIME, size=24)
footer(s, 19)
notes(s, 'يمكن إخفاء الإجابات بحذف الشرائح الصغيرة أو إضافة حركة ظهور عند النقر (Animate) لكل إجابة.')

# ---------- 20 SUMMARY ----------
s = new()
header(s, 'تذكّري دائماً', 'الخلاصة', num='09')
sm = [('التعريف', 'a = Δv / Δt', 'بوحدة m/s² وكمية متجهة', LIME),
      ('الإشارة', 'a مع v ⇐ تسارع', 'a عكس v ⇐ تباطؤ', ORANGE),
      ('الرسم', 'الميل = a', 'المساحة = الإزاحة', SKY),
      ('السقوط الحر', 'g = 9.8 m/s²', 'لجميع الأجسام بإهمال الهواء', PINK)]
for i, (k, big, small, c) in enumerate(sm):
    x = 1400 - i * 430
    card(s, x, 280, 410, 480, CARD, radius=30)
    rect(s, x, 280, 410, 12, c)
    text(s, x, 320, 410, 50, k, size=30, color=c, bold=True, align='c')
    text(s, x + 20, 400, 370, 180, big, size=44, bold=True, align='c', anchor='m', font='Montserrat' if i in (0, 2, 3) else FONT)
    text(s, x + 20, 610, 370, 120, small, size=27, color=MUTED, align='c', lh=1.3)
card(s, 110, 800, 1700, 170, NAVY2, radius=26, line=(LIME, 2))
text(s, 150, 800, 1620, 170, [[('المعادلات الثلاث:   ', {'color': LIME, 'bold': True}), ('vf = vi + at     •     d = vi t + ½at²     •     vf² = vi² + 2ad', {'font': 'Montserrat', 'bold': True})]], size=32, anchor='m', align='c')
footer(s, 20)

# ---------- 21 THANKS ----------
s = new()
photo(s, 'rocket', 0, 0, W, H, fx=0.5)
grad(s, 0, 0, W, H, [(0, NAVY, 0.2), (0.55, NAVY, 0.75), (1, NAVY, 0.97)], angle=0)
text(s, 760, 300, 1050, 220, 'شكراً لكن', size=150, bold=True)
text(s, 760, 520, 1050, 80, '«العلم يتسارع… وأنتنّ كذلك!» 🚀', size=44, color=LIME, bold=True)
card(s, 960, 660, 850, 200, CARD, radius=28, alpha=0.9)
text(s, 1000, 680, 770, 50, '📚 الواجب', size=34, bold=True, color=LIME)
text(s, 1000, 740, 770, 110, 'حل مسائل التقويم في الكتاب صفحة (....)\nالأسئلة: ......', size=30, lh=1.4)
footer(s, 21)

out = os.path.join(D, 'التسارع-أول-ثانوي.pptx')
prs.save(out); print(out, len(prs.slides))
