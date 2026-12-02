"""Starter: KUSOYA A4 document page system (company profile / brochure pages) — cover, one content page, back page.
Run:  python3 starter_a4.py out.pdf [theme]     theme: group | tech | support-services | real-estate | academy | advisory"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from kusoya import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath('KUSOYA_Starter-A4.pdf')
KEY = sys.argv[2] if len(sys.argv) > 2 else 'group'
T = sub(KEY); GROUP = KEY == 'group'
PRI = T['colour']; ACC = C['orange'] if GROUP else T['colour']; LINE = C['blue'] if GROUP else C['ink']; TITLE = T['title']; TINT = T['tint']
NAME = 'KUSOYA Limited' if GROUP else T['name']; TOTAL = 3

CSS = css_base() + f'''
@page{{size:A4;margin:0}}
body{{font:400 9.6pt/1.55 Roboto;color:{C['text']}}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}}
.abs{{position:absolute}}
h1{{font:700 25pt/1.12 Poppins;color:{TITLE};letter-spacing:-.3pt}}
.eyebrow{{font:600 7.6pt Poppins;letter-spacing:1.6pt;text-transform:uppercase;color:{ACC}}}
.ul{{display:flex;gap:1mm;margin-top:3.2mm}} .ul i{{flex:none;width:4mm;height:1.2mm;background:{ACC}}} .ul b{{flex:1;height:1.2mm;background:{LINE}}}
.ul.w b{{background:#fff}}
.foot{{position:absolute;left:18mm;right:18mm;bottom:10mm;display:flex;justify-content:space-between;font:400 7.4pt Roboto;color:{C['muted']};border-top:.5pt solid {C['line']};padding-top:2.6mm}}
.foot b{{font:700 7.6pt Roboto;color:#000}}
.photo{{background-size:cover;background-position:50% 50%}}
.tile{{display:flex;align-items:center;justify-content:center;border-radius:2mm;background:{ACC}}}
'''
def foot(n): return f'<div class="foot"><span>{NAME}&nbsp;&nbsp;|&nbsp;&nbsp;Company profile</span><b>{n} / {TOTAL}</b></div>'
def title(eb, t, no=None):
    big = f'<div style="font:700 62pt/.8 Poppins;color:{ACC};letter-spacing:-2.5pt;margin-right:5mm">{no}</div><div style="width:.8pt;align-self:stretch;background:{C["line"]};margin-right:5mm"></div>' if no else ''
    return f'<div style="display:flex;align-items:flex-start">{big}<div><div class="eyebrow">{eb}</div><div style="display:inline-block;margin-top:2.6mm"><h1>{t}</h1><div class="ul"><i></i><b></b></div></div></div></div>'
lockup = logo('horizontal', 'white') if GROUP else logo(subsidiary=KEY, colour='white')
P = []
P.append(f'''<section class="page" style="background:{C['ink']}">
 <div class="abs photo" style="inset:0;background-image:url({url(image('photos/building_office-tower-dusk.jpg'))});background-position:62% 50%"></div>
 <div class="abs" style="inset:0;background:{ease('20,20,20', .05, .97, 18, 78, 180, 24)}"></div>
 <img class="abs" src="{url(lockup)}" style="left:18mm;top:18mm;height:11mm">
 <div class="abs" style="left:18mm;right:18mm;top:180mm;color:#fff"><div class="eyebrow" style="color:rgba(255,255,255,.8)">Company profile 2026</div>
  <div style="display:inline-block;margin-top:4mm"><div style="font:700 40pt/1.04 Poppins;letter-spacing:-.8pt">{NAME}</div><div class="ul w"><i></i><b></b></div></div>
  <div style="font:400 13pt/1.5 Roboto;margin-top:6mm;color:rgba(255,255,255,.88);width:130mm">{T['tagline']}</div></div></section>''')
stats = [('100%', 'Kenyan owned'), ('50+', 'Professional staff'), ('220+', 'Years of combined experience'), ('8+', 'Years in the market')]
P.append(f'''<section class="page">
 <div class="abs" style="left:18mm;right:18mm;top:22mm">{title('About us', 'Making places<br>work better.', '01')}</div>
 <div class="abs" style="left:18mm;width:104mm;top:74mm"><p style="font:400 11pt/1.6 Roboto">[Intro paragraph from the user's content.]</p></div>
 <div class="abs" style="left:134mm;right:18mm;top:74mm">{''.join(f'<div style="padding:4mm 0;border-top:.5pt solid {C["line"]}"><div style="font:700 21pt/1 Poppins;color:{ACC}">{n}</div><div style="font-size:8.4pt;color:{C["muted"]};margin-top:1.4mm">{l}</div></div>' for n, l in stats)}</div>
 <div class="abs" style="left:18mm;right:18mm;top:200mm;display:grid;grid-template-columns:1fr 1fr 1fr;gap:6mm">
  {''.join(f'<div><div class="tile" style="width:11mm;height:11mm">{icon(i, 20, "#fff", 1.75)}</div><div style="font:600 10pt Poppins;color:{C["ink"]};margin-top:3mm">{t}</div><div style="font-size:8.6pt;color:{C["muted"]};margin-top:1mm">{d}</div></div>' for i, t, d in [('building-2', 'Integrated delivery', 'One coordinated operating model.'), ('shield-check', 'HSE and compliance', 'Safety built into delivery.'), ('chart-column', 'Visibility', 'Reporting you can act on.')])}</div>
 {foot(2)}</section>''')
ct = [('phone', 'Phone', CONTACT['phone']), ('mail', 'Email', CONTACT['email']), ('globe', 'Website', CONTACT['web']), ('map-pin', 'Office', CONTACT['office']), ('mailbox', 'Post', CONTACT['po_box']), ('at-sign', 'Social', CONTACT['social'])]
P.append(f'''<section class="page">
 <div class="abs photo" style="left:0;right:0;top:0;height:150mm;background-image:url({url(image('photos/building_office-tower-dusk.jpg'))})"></div>
 <img class="abs" src="{url(lockup)}" style="left:18mm;top:18mm;height:12mm">
 <img class="abs" src="{url(pattern('black' if not GROUP else 'blue'))}" style="right:-34mm;bottom:-40mm;width:120mm;opacity:.14">
 <div class="abs" style="left:18mm;right:18mm;top:170mm"><div style="display:inline-block"><h1 style="font-size:24pt">Let's make your places<br>work better.</h1><div class="ul"><i></i><b></b></div></div>
  <div style="margin-top:12mm;display:grid;grid-template-columns:repeat(3,1fr);gap:7mm 6mm">{''.join(f'<div style="display:flex;gap:3mm"><div class="tile" style="width:9mm;height:9mm">{icon(i, 16, "#fff", 1.8)}</div><div><div style="font:600 7pt Poppins;letter-spacing:1pt;text-transform:uppercase;color:{C["muted"]}">{l}</div><div style="font-size:8.8pt;color:{C["ink"]};margin-top:.6mm">{v}</div></div></div>' for i, l, v in ct)}</div></div>
 <div class="abs" style="left:18mm;right:18mm;bottom:12mm;text-align:center;font-size:7.6pt;color:{C['muted']};border-top:.5pt solid {C['line']};padding-top:3mm">&copy; 2026 Kusoya Limited</div></section>''')
html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(P)}</body></html>'
render_pdf(html, OUT, 'A4')
print('PDF:', OUT, '| preview:', preview(OUT, cols=3))
