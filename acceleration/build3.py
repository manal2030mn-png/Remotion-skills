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


# ======== transitions ========
NS_MC = 'http://schemas.openxmlformats.org/markup-compatibility/2006'
NS_P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
NS_P14 = 'http://schemas.microsoft.com/office/powerpoint/2010/main'
NS_P159 = 'http://schemas.microsoft.com/office/powerpoint/2015/09/main'

def transition(s, kind='fade'):
    sld = s._element
    for el in sld.findall('{%s}AlternateContent' % NS_MC): sld.remove(el)
    ac = etree.SubElement(sld, '{%s}AlternateContent' % NS_MC, nsmap={'mc': NS_MC, 'p14': NS_P14, 'p159': NS_P159})
    if kind == 'morph':
        ch = etree.SubElement(ac, '{%s}Choice' % NS_MC); ch.set('Requires', 'p159')
        tr = etree.SubElement(ch, '{%s}transition' % NS_P, nsmap={'p14': NS_P14, 'p159': NS_P159})
        tr.set('spd', 'slow'); tr.set('{%s}dur' % NS_P14, '900')
        m = etree.SubElement(tr, '{%s}morph' % NS_P159); m.set('option', 'byObject')
    else:
        ch = etree.SubElement(ac, '{%s}Choice' % NS_MC); ch.set('Requires', 'p14')
        tr = etree.SubElement(ch, '{%s}transition' % NS_P, nsmap={'p14': NS_P14})
        tr.set('spd', 'slow'); tr.set('{%s}dur' % NS_P14, '700')
        if kind == 'push':
            pu = etree.SubElement(tr, '{%s}push' % NS_P); pu.set('dir', 'l')
        else:
            etree.SubElement(tr, '{%s}fade' % NS_P)
    fb = etree.SubElement(ac, '{%s}Fallback' % NS_MC)
    tr2 = etree.SubElement(fb, '{%s}transition' % NS_P); tr2.set('spd', 'slow')
    etree.SubElement(tr2, '{%s}fade' % NS_P)

def nm(sh, name):
    sh.name = '!!' + name; return sh


def bgphoto(s, name, top=0.55, bot=0.96, fx=0.5, fy=0.5):
    photo(s, name, 0, 0, W, H, fx=fx, fy=fy)
    grad(s, 0, 0, W, H, [(0, NAVY, top), (0.4, NAVY, (top + bot) / 2), (1, NAVY, bot)], angle=90)

slides = []
def new(kind='fade'):
    s = prs.slides.add_slide(BL); bg(s); slides.append(s); transition(s, kind); return s

PAGE = [0]
def footer2(s):
    text(s, 110, 1010, 600, 40, 'فيزياء ١  •  الحركة المتسارعة  •  أ. بسمه عثمان', size=20, color=MUTED, align='l', rtl=True)
    text(s, 1610, 1010, 200, 40, f'{PAGE[0]:02d}', size=20, color=MUTED, bold=True, align='r')


# ======== strategy phase slides ========
STRATS = {
 'tps': ('فكّر – زاوج – شارك', 'class', 0.5, LIME, '٦ دقائق',
  'تنشيط المعرفة السابقة وكشف المفاهيم الخاطئة (مع سؤال السيارتين)',
  ['فكّري (1 د): تقرأ كل طالبة سؤال السيارتين A و B وتكتب إجابتها بصمت.',
   'زاوجي (2 د): تتبادل كل طالبتين الإجابة وتتفقان على إجابة مقنعة.',
   'شاركي (3 د): تعرض الثنائيات إجاباتها، وتناقش المعلمة: هل السالب = تباطؤ دائماً؟',
   'التقييم: بطاقة صغيرة فيها الإجابة قبل النقاش وبعده.']),
 'kw': ('جدول KWL (البداية)', 'study', 0.35, SKY, '٤ دقائق',
  'ربط الدرس بخبرات الطالبة وإثارة الفضول',
  ['توزّع المعلمة جدولاً من ثلاثة أعمدة: K • W • L.',
   'K – ماذا أعرف؟ مثال: السرعة = المسافة ÷ الزمن، والسيارة تسرع وتبطئ.',
   'W – ماذا أريد أن أعرف؟ مثال: كيف أحسب التغيّر في السرعة؟ لماذا نندفع عند التوقف؟',
   'يبقى عمود L فارغاً… تكمله الطالبة في نهاية الحصة.']),
 'lab': ('المختبر المصغّر', 'lab', 0.45, LIME, '١٥ دقيقة',
  'تعلّم بالاستقصاء: نقيس التسارع بأدوات بسيطة بعد شرح المعادلات',
  ['الأدوات: لوح خشبي مائل + كرة أو سيارة لعبة + شريط متري + ساعة الجوال.',
   'ضعي علامات عند 0.5 و 1 و 1.5 m، وأفلتي الكرة من السكون.',
   'سجّلي الزمن لكل مسافة (3 محاولات) واحسبي:  a = 2d / t²',
   'ارسمي منحنى (d – t²) وقارني نتائج المجموعات.']),
 'jig': ('الجيكسو (التعلّم التعاوني)', 'class2', 0.4, ORANGE, '٢٠ دقيقة',
  'تعميق الفهم: كل طالبة خبيرة في جزء… وتعلّمه لمجموعتها',
  ['المجموعات الأم: 4 طالبات، لكل طالبة رقم من ١ إلى ٤.',
   'الخبيرات: ١ تعريف التسارع وإشارته • ٢ منحنى v–t • ٣ المعادلات • ٤ السقوط الحر.',
   'تجتمع صاحبات الرقم نفسه 10 دقائق، ثم تعود كل خبيرة وتشرح جزأها في 3 دقائق.',
   'التقويم: اختبار قصير فردي يشمل الأجزاء الأربعة.']),
 'speed': ('تحدّي السرعة + بطاقة الخروج', 'watch', 0.5, PINK, '١٠ دقائق',
  'تقويم ختامي ممتع يقيس الفهم قبل نهاية الحصة',
  ['مسابقة Kahoot أو Wordwall: 8 أسئلة × 20 ثانية بين المجموعات.',
   'أسئلة حسابية + أسئلة مفاهيمية عن إشارة التسارع، ونقاط لأسرع إجابة.',
   'بطاقة الخروج: دراجة تزداد سرعتها من 2 إلى 8 m/s خلال 3 s، ما تسارعها؟ (2 m/s²)',
   'تناقش المعلمة السؤال الأكثر خطأً فوراً.']),
 'l': ('KWL (الختام) + خريطة المفاهيم', 'study2', 0.5, LIME, '٥ دقائق',
  'تقيس الطالبة تعلّمها بنفسها وتربط المفاهيم',
  ['تعود الطالبة لجدولها وتكمل عمود L – ماذا تعلّمت؟',
   'مثال: a = Δv/Δt ووحدته m/s²، والتسارع السالب ليس دائماً تباطؤاً.',
   'خريطة المفاهيم: السرعة ← التسارع ← منحنى v–t ← المعادلات ← السقوط الحر.',
   'تقارن الطالبة بين W و L: هل أجبتُ عن أسئلتي؟']),
}

def strat_phase(phase, keys, pcolor):
    for k, key in enumerate(keys):
        t, im, fx, c, dur, goal, steps = STRATS[key]
        s = new('fade' if k == 0 else 'morph')
        bgphoto(s, 'n_street', top=0.6, bot=0.95)
        text(s, 900, 60, 910, 40, [[('دليل المعلمة', {'color': LIME, 'bold': True}), ('  •  استراتيجيات ' + phase, {'color': MUTED})]], size=26)
        chip(s, 110, 55, 400, 54, 'استراتيجيات ' + phase, color=pcolor, size=24)
        # two tabs
        wide, small, gap = 900, 600, 20
        x = 1810
        for j, kk in enumerate(keys):
            on = j == k
            ww = wide if on else small
            x -= ww
            nm(rect(s, x, 120, ww, 80, STRATS[kk][3] if on else CARD, MSO_SHAPE.ROUNDED_RECTANGLE, radius=20), f'ptab{j}')
            text(s, x + 10, 120, ww - 20, 80, f'{j+1}. ' + STRATS[kk][0], size=30 if on else 24, bold=True, color=NAVY if on else MUTED, align='c', anchor='m')
            x -= gap
        nm(card(s, 110, 230, 1700, 750, CARD, radius=32), 'pcard')
        nm(photo(s, im, 140, 260, 620, 690, fx=fx), f'pphoto{key}')
        grad(s, 140, 260, 620, 690, [(0, NAVY, 0), (0.6, NAVY, 0), (1, NAVY, 0.85)], angle=90)
        chip(s, 170, 870, 240, 54, '⏱ ' + dur, color=c, size=24)
        text(s, 800, 260, 980, 90, t, size=54, bold=True, color=c)
        text(s, 800, 345, 980, 50, 'الهدف: ' + goal, size=27, color=MUTED)
        for i, st in enumerate(steps):
            y = 430 + i * 130
            nm(rect(s, 1720, y + 10, 60, 60, c, MSO_SHAPE.OVAL), f'pnum{i}')
            text(s, 1720, y + 10, 60, 60, str(i + 1), size=28, color=NAVY, bold=True, align='c', anchor='m', rtl=False)
            text(s, 800, y, 890, 120, st, size=29, lh=1.3, anchor='m')
        footer2(s)

# ---------- 1 COVER ----------
PAGE[0] += 1
s = new()
photo(s, 'race', 0, 0, W, H, fx=0.35)
grad(s, 0, 0, W, H, [(0, NAVY, 0.15), (0.45, NAVY, 0.55), (1, NAVY, 0.97)], angle=0)
grad(s, 0, 700, W, 380, [(0, NAVY, 0), (1, NAVY, 0.9)], angle=90)
chip(s, 1490, 150, 320, 60, 'فيزياء ١  |  أول ثانوي', size=24)
text(s, 900, 240, 910, 260, 'التسارع', size=210, bold=True, lh=1.0)
text(s, 900, 500, 910, 70, [[('ACCELERATION', {'color': LIME, 'bold': True, 'font': 'Montserrat'})]], size=46, rtl=False, align='r')
text(s, 900, 590, 910, 110, 'كيف تتغيّر السرعة؟ ولماذا نشعر بالاندفاع عند الانطلاق والتوقف؟', size=34, color=MUTED, lh=1.3)
rect(s, 1700, 740, 110, 8, LIME)
text(s, 900, 770, 910, 50, 'الفصل الثالث: الحركة المتسارعة  •  درس التسارع', size=30, bold=True)
text(s, 900, 835, 910, 50, [[('إعداد المعلمة: ', {'color': MUTED}), ('بسمه عثمان', {'color': LIME, 'bold': True})]], size=32)
# small photo strip
for i, im in enumerate(['rocket', 'sky1', 'coaster']):
    x = 110 + i * 190
    p = photo(s, im, x, 860, 170, 120)
text(s, 110, 815, 560, 40, 'التسارع في كل مكان حولنا', size=22, color=MUTED, align='l')
notes(s, 'افتتاح الدرس: اسألي الطالبات: متى تشعرين بأنك تندفعين للخلف في السيارة؟')

# ---------- 2 OBJECTIVES ----------
PAGE[0] += 1
s = new()
photo(s, 'speedo', 0, 0, 700, 640, fx=0.3)
photo(s, 'study', 0, 650, 345, 430, fx=0.35)
photo(s, 'train', 355, 650, 345, 430, fx=0.6)
grad(s, 0, 0, 700, H, [(0, NAVY, 0), (1, NAVY, 0.85)], angle=0)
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
footer2(s)

# ---------- 3 WARM UP ----------
PAGE[0] += 1
s = new()
photo(s, 'traffic2', 1240, 0, 680, H, fx=0.3)
grad(s, 1240, 0, 680, H, [(0, NAVY, 0.95), (0.6, NAVY, 0.2), (1, NAVY, 0)], angle=0)
header(s, 'نشاط تهيئة • ٣ دقائق', 'أشعلي تفكيرك!', x=110, w=1300)
text(s, 110, 245, 1300, 60, 'انطلقت سيارتان من السكون عند الإشارة الخضراء…', size=34, color=MUTED)
for i, (lbl, t, c, im) in enumerate([('السيارة A', '4 ثوانٍ', LIME, 'n_car'), ('السيارة B', '10 ثوانٍ', ORANGE, 'n_carroad')]):
    x = 760 - i * 650
    card(s, x, 340, 600, 300, CARD, radius=30)
    photo(s, im, x + 380, 360, 200, 260, fx=0.5)
    rect(s, x, 340, 600, 10, c)
    text(s, x + 30, 380, 340, 50, lbl, size=34, bold=True, color=c)
    text(s, x + 30, 445, 340, 100, [[('0 → 100', {'size': 54, 'bold': True}), (' km/h', {'size': 26, 'color': MUTED})]], size=54, rtl=False, align='r')
    text(s, x + 30, 560, 340, 50, 'خلال ' + t, size=34, color=WHITE)
card(s, 110, 690, 1250, 230, NAVY2, radius=30, line=(LIME, 2))
text(s, 150, 715, 1170, 60, '؟  أيّهما أكبر تسارعاً… ولماذا؟', size=44, bold=True, color=LIME)
text(s, 150, 790, 1170, 120, ['• ماذا يحدث لسرعتك عندما يضغط السائق على البنزين؟ وعلى الفرامل؟',
                              '• هل يمكن أن يتسارع جسم وسرعته ثابتة المقدار؟ (فكّري في المنعطف)'], size=28, color=WHITE, lh=1.35)
footer2(s)
notes(s, 'الإجابة: السيارة A تسارعها ≈ 6.9 m/s² والسيارة B ≈ 2.8 m/s². التغير في السرعة نفسه لكن الزمن أقل ⇐ تسارع أكبر. المنعطف: تغيّر الاتجاه = تسارع.')

PAGE[0] += 1
strat_phase('المقدمة', ['tps', 'kw'], SKY)

# ---------- 4 DEFINITION ----------
PAGE[0] += 1
s = new()
bgphoto(s, 'n_street', top=0.22, bot=0.88)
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
photo(s, 'n_glow', 110, 700, 600, 230, fy=0.5)
grad(s, 110, 700, 600, 230, [(0, NAVY, 0), (1, NAVY, 0.75)], angle=90)
text(s, 140, 850, 540, 70, 'مثال: 2 m/s² تعني أن السرعة تزداد 2 m/s كل ثانية', size=26, bold=True)
footer2(s)

# ---------- 5 SIGN ----------
PAGE[0] += 1
s = new()
photo(s, 'bike', 1400, 0, 520, H, fx=0.55)
grad(s, 1400, 0, 520, H, [(0, NAVY, 0.95), (0.5, NAVY, 0.25), (1, NAVY, 0)], angle=0)
header(s, 'اتجاه التسارع', 'موجب أم سالب؟', num='02', x=110, w=1250)
text(s, 110, 245, 1250, 60, 'القاعدة الذهبية: قارني اتجاه التسارع باتجاه السرعة — لا تنظري للإشارة وحدها!', size=30, color=MUTED)
cases = [('v موجبة  +  a موجب', 'تزداد السرعة', '→  →', LIME, 'تسارع'),
         ('v موجبة  +  a سالب', 'تتناقص السرعة', '→  ←', ORANGE, 'تباطؤ'),
         ('v سالبة  +  a سالب', 'تزداد السرعة', '←  ←', LIME, 'تسارع'),
         ('v سالبة  +  a موجب', 'تتناقص السرعة', '←  →', ORANGE, 'تباطؤ')]
for i, (cond, res, arr, c, tag) in enumerate(cases):
    col = i % 2; row = i // 2
    x = 745 if col == 0 else 110; y = 330 + row * 250
    card(s, x, y, 615, 220, CARD, radius=28)
    chip(s, x + 25, y + 30, 140, 50, tag, color=c, size=22)
    text(s, x + 190, y + 28, 400, 60, cond, size=30, bold=True, rtl=True)
    text(s, x + 190, y + 95, 400, 60, res, size=30, color=c, bold=True)
    text(s, x + 25, y + 115, 220, 80, arr, size=50, color=WHITE, bold=True, align='c', rtl=False)
card(s, 110, 850, 1250, 120, NAVY2, radius=24, line=(PINK, 2))
text(s, 150, 850, 1170, 120, [[('⚠ مفهوم خاطئ شائع: ', {'color': PINK, 'bold': True}), ('التسارع السالب لا يعني دائماً التباطؤ؛ قد يعني زيادة السرعة في الاتجاه السالب.', {})]], size=28, anchor='m', lh=1.3)
footer2(s)

# ---------- 6 AVG vs INST ----------
PAGE[0] += 1
s = new()
bgphoto(s, 'n_traintun', top=0.22, bot=0.88)
header(s, 'نوعان من التسارع', 'المتوسط واللحظي', num='03')
for i, (t, d, f, c, im) in enumerate([
    ('التسارع المتوسط', 'التغيّر الكلي في السرعة مقسوماً على الفترة الزمنية كاملة.', 'ميل الخط القاطع بين نقطتين على منحنى (v–t)', LIME, 'train'),
    ('التسارع اللحظي', 'التسارع عند لحظة زمنية معيّنة بالضبط (قراءة عدّاد السرعة الآن).', 'ميل المماس للمنحنى عند تلك النقطة', ORANGE, 'speedo')]):
    y = 260 + i * 300
    card(s, 860, y, 950, 260, CARD, radius=28)
    photo(s, im, 880, y + 20, 220, 220, fx=0.5)
    rect(s, 1782, y + 30, 8, 200, c)
    text(s, 1130, y + 25, 630, 60, t, size=40, bold=True, color=c)
    text(s, 1130, y + 92, 630, 80, d, size=27, lh=1.3)
    text(s, 1130, y + 185, 630, 50, '◀  ' + f, size=23, color=MUTED)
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
footer2(s)

# ---------- 7 V-T GRAPH ----------
PAGE[0] += 1
s = new()
bgphoto(s, 'n_neon', top=0.22, bot=0.88)
header(s, 'قراءة الرسوم البيانية', 'منحنى السرعة – الزمن', num='04')
card(s, 110, 250, 900, 700, NAVY2, radius=30)
ox, oy, gw, gh = 200, 860, 760, 540
for k in range(1, 6):
    line(s, ox, oy - k * 100, ox + gw - 20, oy - k * 100, '24366B', 1)
line(s, ox, oy, ox + gw, oy, MUTED, 2.5, arrow=True); line(s, ox, oy, ox, oy - gh - 20, MUTED, 2.5, arrow=True)
text(s, ox + gw - 120, oy + 12, 140, 40, 'الزمن t (s)', size=22, color=MUTED, align='c')
text(s, ox - 80, oy - gh - 70, 220, 40, 'السرعة v (m/s)', size=22, color=MUTED, align='l')
line(s, ox, oy - 100, ox + 300, oy - 400, LIME, 6)
line(s, ox + 300, oy - 400, ox + 520, oy - 400, SKY, 6)
line(s, ox + 520, oy - 400, ox + 700, oy - 60, ORANGE, 6)
text(s, ox + 20, oy - 380, 260, 40, 'a موجب', size=24, color=LIME, bold=True, align='c')
text(s, ox + 300, oy - 460, 220, 40, 'a = 0', size=24, color=SKY, bold=True, align='c', rtl=False)
text(s, ox + 560, oy - 300, 200, 40, 'a سالب', size=24, color=ORANGE, bold=True, align='c')
info = [('الميل = التسارع', 'a = Δv / Δt  (ميل الخط)', LIME),
        ('المساحة تحت المنحنى = الإزاحة', 'مساحة مثلث أو مستطيل أو شبه منحرف', SKY),
        ('خط مستقيم مائل', 'يعني تسارعاً ثابتاً', ORANGE),
        ('خط أفقي', 'سرعة ثابتة ⇐ التسارع صفر', MUTED)]
for i, (k, v, c) in enumerate(info):
    y = 250 + i * 178
    card(s, 1060, y, 750, 155, CARD, radius=24)
    rect(s, 1782, y + 28, 8, 100, c)
    text(s, 1100, y + 22, 660, 55, k, size=32, bold=True, color=c)
    text(s, 1100, y + 80, 660, 60, v, size=26, color=WHITE)
footer2(s)

# ---------- 8 EQUATIONS ----------
PAGE[0] += 1
s = new()
bgphoto(s, 'n_hwy', top=0.22, bot=0.88)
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
footer2(s)

# ---------- 9 EXAMPLES (2 states, morph) ----------
PAGE[0] += 1
def example(kind, kicker, title, img, q, given, steps, answer, fx=0.5, tab=0):
    s = new(kind)
    nm(photo(s, img, 0, 0, 640, H, fx=fx), 'exphoto')
    grad(s, 0, 0, 640, H, [(0, NAVY, 0), (1, NAVY, 0.9)], angle=0)
    chip(s, 60, 60, 230, 56, kicker, color=LIME if tab == 0 else ORANGE, size=24)
    text(s, 700, 70, 700, 40, 'أمثلة محلولة', size=26, color=LIME, bold=True)
    # tabs
    for j, lab in enumerate(['مثال ١', 'مثال ٢']):
        on = j == tab
        nm(rect(s, 1660 - j * 170, 60, 150, 50, LIME if on else CARD, MSO_SHAPE.ROUNDED_RECTANGLE, radius=25), f'extab{j}')
        text(s, 1660 - j * 170, 60, 150, 50, lab, size=22, bold=True, color=NAVY if on else MUTED, align='c', anchor='m')
    text(s, 700, 112, 1110, 100, title, size=62, bold=True)
    nm(card(s, 700, 235, 1110, 140, CARD, radius=24), 'exq')
    text(s, 740, 235, 1030, 140, q, size=29, anchor='m', lh=1.3)
    text(s, 1360, 410, 450, 45, 'المعطيات', size=28, color=SKY, bold=True)
    for i, g in enumerate(given):
        nm(card(s, 1360, 465 + i * 95, 450, 80, NAVY2, radius=18), f'exg{i}')
        text(s, 1360, 465 + i * 95, 450, 80, g, size=30, bold=True, align='c', anchor='m', rtl=False, font='Montserrat')
    text(s, 700, 410, 620, 45, 'الحل', size=28, color=LIME, bold=True)
    for i, (lab, eq) in enumerate(steps):
        y = 465 + i * 120
        nm(card(s, 700, y, 620, 105, CARD, radius=20), f'exs{i}')
        text(s, 730, y + 8, 560, 40, lab, size=22, color=MUTED)
        text(s, 730, y + 45, 560, 55, eq, size=30, bold=True, rtl=False, align='r', font='Montserrat')
    nm(card(s, 700, 920, 1110, 70, LIME, radius=20), 'exans')
    text(s, 700, 920, 1110, 70, answer, size=32, color=NAVY, bold=True, align='c', anchor='m')
    return s
s = example('fade', 'تسارع موجب', 'سيارة تنطلق 🏁', 'race2',
            'سيارة سباق تبدأ من السكون وتصل سرعتها إلى 20 m/s خلال 5 s. احسبي تسارعها والمسافة التي قطعتها.',
            ['vi = 0', 'vf = 20 m/s', 't = 5 s'],
            [('1) التسارع', 'a = (20 − 0) ÷ 5 = 4 m/s²'), ('2) الإزاحة (المعادلة ②)', 'd = 0 + ½ × 4 × 5² = 50 m'), ('تحقّق بالمعادلة ③', '20² = 0 + 2 × 4 × 50 ✓')],
            'الإجابة:  a = 4 m/s²   و   d = 50 m', fx=0.4, tab=0)
footer2(s)
s = example('morph', 'تسارع سالب', 'الفرامل 🛑', 'trails',
            'سيارة تسير بسرعة 30 m/s، ضغط السائق الفرامل فتوقفت بعد 6 s. احسبي التسارع ومسافة التوقف.',
            ['vi = 30 m/s', 'vf = 0', 't = 6 s'],
            [('1) التسارع', 'a = (0 − 30) ÷ 6 = −5 m/s²'), ('2) مسافة التوقف', 'd = ½ (30 + 0) × 6 = 90 m'), ('معنى الإشارة', 'a عكس اتجاه الحركة ⇐ تباطؤ')],
            'الإجابة:  a = −5 m/s²   و   مسافة التوقف = 90 m', fx=0.6, tab=1)
footer2(s)
notes(s, 'سؤال إثرائي: لماذا تُحدَّد مسافة أمان بين السيارات؟ لو تضاعفت السرعة بنفس التباطؤ تصبح مسافة التوقف أربعة أضعاف لأن d ∝ v².')

PAGE[0] += 1
strat_phase('أثناء الشرح', ['lab', 'jig'], ORANGE)

# ---------- 10 FREE FALL ----------
PAGE[0] += 1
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
footer2(s)

# ---------- 11 APPLICATIONS ----------
PAGE[0] += 1
s = new()
header(s, 'الفيزياء من حولنا', 'التسارع في حياتنا', num='07')
apps = [('rocket', 'إطلاق صاروخ', '≈ 30 m/s²', 0.5), ('coaster', 'الأفعوانية', 'حتى 4g', 0.5),
        ('land', 'إقلاع الطائرة', '≈ 3 m/s²', 0.6), ('sport', 'سيارة رياضية', '≈ 10 m/s²', 0.5), ('elev', 'المصعد', '≈ 1 m/s²', 0.5)]
cw = 324
for i, (im, t, v, fx) in enumerate(apps):
    x = 1810 - cw - i * (cw + 20)
    photo(s, im, x, 260, cw, 560, fx=fx)
    grad(s, x, 260, cw, 560, [(0, NAVY, 0), (0.55, NAVY, 0.1), (1, NAVY, 0.95)], angle=90)
    text(s, x + 20, 690, cw - 40, 50, t, size=30, bold=True)
    text(s, x + 20, 740, cw - 40, 60, v, size=36, bold=True, color=LIME, rtl=False, align='r', font='Montserrat')
card(s, 110, 860, 1700, 110, NAVY2, radius=24, line=(LIME, 2))
text(s, 150, 860, 1620, 110, [[('🛡 الوسادة الهوائية: ', {'color': LIME, 'bold': True}), ('تُطيل زمن توقف الراكب فيقلّ تسارعه (التباطؤ) وتقلّ الإصابة.', {})]], size=30, anchor='m')
footer2(s)

# ---------- 13 QUIZ (question -> answer) ----------
PAGE[0] += 1
qs = [('ما وحدة قياس التسارع؟', 'm/s²', 'speedo2'),
      ('قطار تزداد سرعته من 10 إلى 25 m/s خلال 5 s. احسبي تسارعه.', '3 m/s²', 'train'),
      ('صح أم خطأ: التسارع السالب يعني دائماً تباطؤ الجسم.', 'خطأ ✗', 'bike'),
      ('سقط حجر من السكون، ما سرعته بعد 2 s؟', '19.6 m/s', 'sky2')]
for state in (0, 1):
    s = new('fade' if state == 0 else 'morph')
    bgphoto(s, 'n_tunnel', top=0.22, bot=0.88)
    header(s, 'تقويم ختامي', 'اختبري نفسك ✍' if state == 0 else 'الإجابات ✅', num='08')
    for i, (q, a, im) in enumerate(qs):
        col = i % 2; row = i // 2
        x = 960 if col == 0 else 110; y = 260 + row * 360
        nm(card(s, x, y, 850, 330, CARD, radius=28), f'qcard{i}')
        nm(photo(s, im, x + 20, y + 20, 200, 290, fx=0.5), f'qph{i}')
        rect(s, x + 730, y + 30, 90, 90, LIME, MSO_SHAPE.ROUNDED_RECTANGLE, radius=22)
        text(s, x + 730, y + 30, 90, 90, str(i + 1), size=48, color=NAVY, bold=True, align='c', anchor='m', rtl=False)
        text(s, x + 245, y + 30, 470, 190, q, size=30, bold=True, lh=1.35)
        if state == 1:
            nm(card(s, x + 245, y + 235, 575, 70, LIME, radius=20), f'qans{i}')
            text(s, x + 245, y + 235, 575, 70, 'الإجابة:  ' + a, size=30, color=NAVY, bold=True, align='c', anchor='m')
        else:
            nm(card(s, x + 245, y + 235, 575, 70, NAVY2, radius=20, line=('2E4585', 1.5)), f'qans{i}')
            text(s, x + 245, y + 235, 575, 70, 'الإجابة: ؟', size=28, color=MUTED, align='c', anchor='m')
    footer2(s)
notes(s, 'شريحة الإجابات: اعرضيها بعد أن تحاول الطالبات الحل.')

# ---------- 14 SUMMARY (base + 4 focus) ----------
PAGE[0] += 1
sm = [('التعريف', 'a = Δv / Δt', 'بوحدة m/s² وكمية متجهة', 'التسارع هو المعدّل الزمني لتغيّر السرعة المتجهة', LIME, True),
      ('الإشارة', 'a مع v ⇐ تسارع', 'a عكس v ⇐ تباطؤ', 'قارني الاتجاهين دائماً — الإشارة وحدها لا تكفي', ORANGE, False),
      ('الرسم', 'الميل = a', 'المساحة = الإزاحة', 'في منحنى (السرعة – الزمن): الميل تسارع والمساحة إزاحة', SKY, False),
      ('السقوط الحر', 'g = 9.8 m/s²', 'لجميع الأجسام بإهمال الهواء', 'تسارع ثابت نحو مركز الأرض', PINK, True)]
for focus in (-1, 0, 1, 2, 3):
    s = new('fade' if focus == -1 else 'morph')
    bgphoto(s, 'n_race', top=0.05, bot=0.85, fy=0.45)
    header(s, 'تذكّري دائماً', 'الخلاصة', num='09')
    big, gap = 700, 20
    if focus == -1: widths = [410] * 4; gap = 20
    else:
        sw = (1700 - big - 3 * gap) / 3
        widths = [big if j == focus else sw for j in range(4)]
    x = 1810
    for j, (k, bigt, small, extra, c, lat) in enumerate(sm):
        w_ = widths[j]; x -= w_
        on = j == focus
        top = 250 if on else 280; hh = 520 if on else 470
        nm(card(s, x, top, w_, hh, CARD2 if on else CARD, radius=30, line=(c, 3) if on else None), f'smcard{j}')
        nm(rect(s, x, top, w_, 12, c), f'smbar{j}')
        text(s, x, top + 40, w_, 50, k, size=36 if on else 28, color=c, bold=True, align='c')
        text(s, x + 20, top + 110, w_ - 40, 170, bigt, size=(68 if on else 36), bold=True, align='c', anchor='m',
             font='Montserrat' if lat else FONT, rtl=not lat)
        text(s, x + 20, top + 300, w_ - 40, 90, small, size=32 if on else 24, color=WHITE if on else MUTED, align='c', lh=1.3)
        if on:
            text(s, x + 40, top + 400, w_ - 80, 100, extra, size=26, color=MUTED, align='c', lh=1.3)
        x -= gap
    card(s, 110, 820, 1700, 150, NAVY2, radius=26, line=(LIME, 2))
    text(s, 150, 820, 1620, 150, [[('المعادلات الثلاث:   ', {'color': LIME, 'bold': True}), ('vf = vi + at     •     d = vi t + ½at²     •     vf² = vi² + 2ad', {'font': 'Montserrat', 'bold': True})]], size=32, anchor='m', align='c')
    footer2(s)

PAGE[0] += 1
strat_phase('الخاتمة', ['speed', 'l'], PINK)

# ---------- 15 THANKS + HOMEWORK ----------
PAGE[0] += 1
s = new()
photo(s, 'rocket', 0, 0, W, H, fx=0.5)
grad(s, 0, 0, W, H, [(0, NAVY, 0.2), (0.5, NAVY, 0.8), (1, NAVY, 0.97)], angle=0)
text(s, 860, 90, 950, 180, 'شكراً لكنّ', size=130, bold=True)
text(s, 860, 270, 950, 70, '«العلم يتسارع… وأنتنّ كذلك!» 🚀', size=40, color=LIME, bold=True)
card(s, 640, 380, 1170, 580, CARD, radius=30)
photo(s, 'elev', 670, 410, 260, 520, fx=0.5)
text(s, 960, 410, 820, 50, '📚 الواجب', size=36, bold=True, color=LIME)
text(s, 960, 465, 820, 50, 'كتاب الطالب – صفحة ٦٨ – مسائل تدريبية، السؤال (٥)', size=26, bold=True, color=WHITE)
text(s, 960, 530, 820, 330, 'ارسمي منحنى (السرعة المتجهة – الزمن) لحركة مصعد يبدأ من السكون عند الطابق الأرضي في بناية من ثلاثة طوابق، ثم يتسارع إلى أعلى مدة 2.0 s بمقدار 0.5 m/s²، ويستمر في الصعود بسرعة منتظمة 1.0 m/s مدة 12.0 s، وبعدئذٍ يتأثر بتسارع ثابت إلى أسفل مقداره 0.25 m/s² مدة 4.0 s حتى يصل إلى الطابق الثالث.', size=29, lh=1.45)
chip(s, 1360, 880, 420, 50, 'إثراء: مسائل صفحة ٧٠', color=NAVY2, tcolor=LIME, size=22)
footer2(s)
notes(s, 'الواجب من كتاب الفيزياء ١ (نظام المسارات): مسائل تدريبية – التسارع المتوسط صفحة ٦٨ السؤال ٥. إذا اختلف ترقيم الصفحات في طبعتك عدّليه.')

out = os.path.join(D, 'التسارع-أول-ثانوي.pptx')
prs.save(out); print(out, len(prs.slides))
