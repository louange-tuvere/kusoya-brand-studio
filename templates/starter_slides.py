"""Starter: KUSOYA 16:9 deck (Corporate style) — Cover, one content slide, Thank you.
Copy this file, add slides as <section class="s"> blocks, then run:  python3 starter_slides.py out.pdf [theme]
theme: group | tech | support-services | real-estate | academy | advisory"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from kusoya import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath('KUSOYA_Starter-Deck.pdf')
T = sub(sys.argv[2] if len(sys.argv) > 2 else 'group')
GROUP = T is SUB['group']
PRI = T['colour']; ACC = C['orange'] if GROUP else T['colour']; LINE = C['blue'] if GROUP else C['ink']
TITLE = T['title']; TINT = T['tint']

CSS = css_base() + f'''
@page{{size:1920px 1080px;margin:0}}
body{{font:400 22px/1.5 Roboto;color:{C['text']}}}
.s{{width:1920px;height:1080px;position:relative;overflow:hidden;page-break-after:always;background:#fff}}
.a{{position:absolute}}
h1{{font:700 56px/1.1 Poppins;color:{TITLE};letter-spacing:-.5px}}
.sub{{font:600 28px/1.3 Poppins;color:{C['text']};margin-top:22px}}
.ul{{display:flex;gap:10px;margin-top:20px;height:5px}} .ul i{{flex:none;width:28px;background:{ACC}}} .ul b{{flex:1;background:{LINE}}}
.ul.w i{{background:{'#fff' if not GROUP else ACC}}} .ul.w b{{background:#fff}}
.strip{{position:absolute;left:0;top:0;width:1920px;height:10px;background:linear-gradient(90deg,{ACC} 0 220px,{LINE} 220px)}}
.corner{{position:absolute;right:-190px;bottom:-250px;width:560px;transform:rotate(-90deg);opacity:.22}}
.foot{{position:absolute;left:112px;right:112px;top:1022px;display:flex;justify-content:space-between;font:400 14px Roboto;color:{C['muted']}}}
.foot b{{color:#5F6368;margin-left:12px}}
.card{{background:#fff;border:1.5px solid {C['line']};border-radius:24px;padding:32px}}
.tile{{width:64px;height:64px;border-radius:16px;background:{TINT};display:flex;align-items:center;justify-content:center}}
'''
DECK = 'KUSOYA Presentation'
def head(t, s): return f'<div class="a" style="left:112px;top:88px;right:112px"><div style="display:inline-block"><h1>{t}</h1><div class="ul"><i></i><b></b></div></div><div class="sub">{s}</div></div>'
def foot(n, sec): return f'<div class="foot"><span>{"KUSOYA Limited" if GROUP else T["name"]}&nbsp;&nbsp;|&nbsp;&nbsp;{DECK}</span><span>{sec}<b>{n:02d}</b></span></div>'
def content_bg(): return f'<div class="strip"></div><img class="corner" src="{url(pattern("blue" if GROUP else "black"))}">'

cover_logo = logo('horizontal', 'white') if GROUP else logo(subsidiary=[k for k, v in SUB.items() if v is T][0], colour='white')
slides = []
# ---- Cover (plain colour + pattern; for a photo cover put the photo full-bleed under ease(hex_rgb(PRI),1,0,36,76,90))
slides.append(f'''<section class="s" style="background:{PRI}">
 <img class="a" src="{url(pattern('white'))}" style="right:-160px;bottom:-200px;width:900px;opacity:.22">
 <img class="a" src="{url(cover_logo)}" style="left:112px;top:88px;height:64px">
 <div class="a" style="left:112px;top:330px;width:1100px;color:#fff">
  <div style="font:500 22px Roboto;opacity:.85">Company profile</div>
  <div style="display:inline-block;margin-top:20px"><div style="font:700 92px/1.05 Poppins;letter-spacing:-1px">Making places<br>work better</div><div class="ul w" style="margin-top:28px"><i></i><b></b></div></div>
  <div style="font:400 26px/1.5 Roboto;margin-top:28px;opacity:.88">{T['tagline']}</div></div>
 <div class="a" style="left:112px;right:112px;top:958px;height:1px;background:rgba(255,255,255,.3)"></div>
 <div class="a" style="left:112px;top:985px;font:400 20px Roboto;color:#fff">Presented to [Audience]</div>
 <div class="a" style="right:112px;top:985px;font:500 20px Roboto;color:#fff">[Month Year]</div></section>''')
# ---- Content: card grid
cards = [('building-2', 'Integrated delivery', 'One accountable team for every service on site.'),
         ('shield-check', 'HSE and compliance', 'Safety, competency and compliance built into delivery.'),
         ('chart-column', 'Technology-enabled visibility', 'Better reporting, monitoring and accountability.')]
cc = ''.join(f'<div class="card"><div class="tile">{icon(i, 32, PRI, 1.8)}</div><div style="font:600 26px Poppins;color:{TITLE};margin-top:24px">{t}</div><div style="margin-top:10px">{d}</div></div>' for i, t, d in cards)
slides.append(f'''<section class="s">{content_bg()}{head('Why KUSOYA', 'What clients get from one coordinated team.')}
 <div class="a" style="left:112px;right:112px;top:330px;display:grid;grid-template-columns:repeat(3,1fr);gap:32px">{cc}</div>{foot(2, 'Who we are')}</section>''')
# ---- Thank you (always last)
ct = [('phone', CONTACT['phone']), ('mail', CONTACT['email']), ('globe', CONTACT['web']), ('at-sign', CONTACT['social']), ('map-pin', CONTACT['office'])]
slides.append(f'''<section class="s" style="background:{PRI}">
 <div class="a" style="left:112px;top:330px;color:#fff"><div style="display:inline-block"><div style="font:700 240px/.95 Poppins;letter-spacing:-6px">Thank you.</div>
  <div class="ul w" style="height:8px;margin-top:36px"><i style="width:44px"></i><b></b></div></div></div>
 <div class="a" style="left:112px;right:112px;top:930px;height:1px;background:rgba(255,255,255,.3)"></div>
 <div class="a" style="left:112px;top:965px;display:flex;gap:34px;font:400 17px Roboto;color:rgba(255,255,255,.88)">{''.join(f'<span style="display:flex;gap:10px;align-items:center">{icon(i, 20, C["orange"] if GROUP else "#fff", 2)}{t}</span>' for i, t in ct)}</div>
 <img class="a" src="{url(logo('icon', 'white'))}" style="right:112px;top:930px;height:96px"></section>''')

html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(slides)}</body></html>'
render_pdf(html, OUT, '16:9')
print('PDF:', OUT, '| preview:', preview(OUT, cols=3))
