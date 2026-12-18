#!/usr/bin/env python3
"""Render an Arabic font specimen image: specimen.py "<text>" "Font A,Font B" out.png"""
import sys, subprocess, tempfile, os, html, json
text, fonts, out = sys.argv[1], [f.strip() for f in sys.argv[2].split(',') if f.strip()], os.path.abspath(sys.argv[3])
fam = '&'.join('family=' + f.replace(' ', '+') for f in fonts)
rows = ''.join(f'<div class="r"><div class="n">{html.escape(f)}</div><div class="t" style="font-family:\'{f}\'">{html.escape(text)}</div><div class="b" style="font-family:\'{f}\'">٠١٢٣ · 25 ر.س · منيو تفاعلي فخم</div></div>' for f in fonts)
page = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?{fam}&display=swap" rel="stylesheet"><style>
body{{margin:0;background:#f6f1ea;color:#1d1510;font-family:sans-serif;width:1200px}}.r{{padding:26px 48px;border-bottom:1px solid #e2d8cc}}
.n{{font:600 15px/1 sans-serif;color:#8a7560;direction:ltr;text-align:right;margin-bottom:10px}}.t{{font-size:64px;line-height:1.35}}.b{{font-size:24px;line-height:1.8;opacity:.75}}</style></head><body>{rows}</body></html>'''
d = tempfile.mkdtemp(); p = os.path.join(d, 'spec.html'); open(p, 'w').write(page)
js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const pg=await b.newPage({{viewport:{{width:1200,height:800}}}});await pg.goto('file://{p}');await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(1500);await pg.screenshot({{path:{json.dumps(out)},fullPage:true}});await b.close()}})()"
subprocess.run(['node', '-e', js], check=True)
print(out)
