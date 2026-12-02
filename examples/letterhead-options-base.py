"""Two KUSOYA letterhead options inspired by the user's references. A4 preview PDF."""
import asyncio, re
B = '/home/claude/kusoya'
FP = f'{B}/fonts/fontsource-poppins-5.3.0/package/files'; FR = f'{B}/fonts/fontsource-roboto-5.3.0/package/files'
A = f'file://{B}/assets'
LUC = f'{B}/fonts/lucide-static-1.54.0/package/icons'
BLUE, OR, MUT, TXT, PH = '#004589', '#F95C38', '#6B6E73', '#333333', '#9A9DA1'

def ic(n, s=10, c=OR):
    v = re.sub(r'<!--.*?-->', '', open(f'{LUC}/{n}.svg').read(), flags=re.S)
    v = v.replace('width="24"', f'width="{s}"').replace('height="24"', f'height="{s}"').replace('stroke="currentColor"', f'stroke="{c}"')
    return f'<span class="ic">{v}</span>'

CSS = f'''
@font-face{{font-family:Poppins;font-weight:500;src:url(file://{FP}/poppins-latin-500-normal.woff2)}}
@font-face{{font-family:Poppins;font-weight:600;src:url(file://{FP}/poppins-latin-600-normal.woff2)}}
@font-face{{font-family:Poppins;font-weight:700;src:url(file://{FP}/poppins-latin-700-normal.woff2)}}
@font-face{{font-family:Roboto;font-weight:400;src:url(file://{FR}/roboto-latin-400-normal.woff2)}}
@font-face{{font-family:Roboto;font-weight:500;src:url(file://{FR}/roboto-latin-500-normal.woff2)}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font:400 10.5pt/1.6 Roboto,Arial,sans-serif;color:{TXT}}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}}
.ic{{display:inline-flex;vertical-align:middle}} .ic svg{{display:block}}
.abs{{position:absolute}}
.logo{{display:flex;align-items:center;gap:2.4mm}}
.lbl{{font:400 8.5pt Roboto;color:{MUT}}}
.name{{font:600 13pt Poppins;color:{BLUE};line-height:1.3}}
.subj{{font:600 11pt Poppins;color:{BLUE}}}
p{{margin-top:3.6mm}}
.ph{{color:{PH}}}
.addr div{{display:flex;gap:2.4mm;font-size:9.2pt;color:{MUT};line-height:1.6}} .addr b{{color:{BLUE};font-weight:500;width:3mm}}
.sig .nm{{font:600 10.5pt Poppins;color:{BLUE}}}
.cl{{display:flex;flex-direction:column;gap:1.4mm;font:400 8.4pt Roboto;color:{MUT}}}
.cl span{{display:inline-flex;align-items:center;gap:2mm}}
'''
CONTACTS = [('map-pin', '2129 Office Suites, Westlands, Nairobi'), ('phone', '+254 757 739 603'), ('mail', 'info@kusoya.com'), ('globe', 'www.kusoya.com  ·  @kusoya_limited')]

def letter(top):
    return f'''<div class="abs" style="left:24mm;right:24mm;top:{top}mm">
 <div style="display:flex;justify-content:space-between;align-items:flex-start">
  <div><div class="lbl">To</div><div class="name">[Recipient name]</div><div class="lbl" style="margin-bottom:2mm">[Title], [Organisation]</div>
   <div class="addr"><div><b>A</b>[Address, City, Country]</div><div><b>E</b>[email@organisation.com]</div><div><b>P</b>[+254 000 000 000]</div></div></div>
  <div style="text-align:right"><div class="lbl">Date: <span style="color:{TXT}">15 October 2026</span></div><div class="lbl" style="margin-top:1mm">Ref: <span style="color:{TXT}">[KSY/XXX/2026/000]</span></div></div></div>
 <div style="margin-top:9mm">Dear <span class="ph">[Recipient name]</span>,</div>
 <div class="subj" style="margin-top:4mm">RE: [Subject of the letter]</div>
 <p>[Opening paragraph. State why you are writing in one or two sentences, so the reader knows the purpose at once.]</p>
 <p>[Main paragraph. Give the details, decisions or requests. Keep paragraphs short, about four to six lines each, in Roboto 10.5 pt with comfortable line spacing.]</p>
 <p>[Closing paragraph. State the next step and who to contact.]</p>
 <div style="margin-top:7mm">Yours sincerely,</div>
 <div class="sig" style="margin-top:14mm"><div class="nm">[Full name]</div><div class="lbl">[Title], KUSOYA Limited</div></div>
</div>'''

# ---------------------------------------------------------------- OPTION A (reference 1)
A_PAGE = f'''<section class="page">
 <img class="abs" src="{A}/pattern_blue.png" style="left:-70mm;top:-62mm;width:165mm;opacity:.07;transform:scaleX(-1)">
 <div class="abs logo" style="left:24mm;top:22mm"><img src="{A}/icon_color.png" style="height:13mm"><img src="{A}/wordmark_blue.png" style="height:6.2mm"></div>
 <div class="abs" style="right:24mm;top:24mm;text-align:right"><div style="font:600 9pt Poppins;color:{BLUE}">KUSOYA Limited</div><div class="lbl" style="font-size:8pt">Where Facilities Management Meets Technology</div></div>
 {letter(52)}
 <img class="abs" src="{A}/pattern_blue.png" style="right:-34mm;bottom:-40mm;width:118mm">
 <img class="abs" src="{A}/pattern_orange.png" style="right:-58mm;bottom:-62mm;width:62mm;opacity:.95">
 <div class="abs" style="left:24mm;bottom:15mm">
  <div style="width:62mm;height:.9mm;background:{OR};margin-bottom:4mm"></div>
  <div class="cl">{"".join(f"<span>{ic(i, 11)}{v}</span>" for i, v in CONTACTS)}</div></div>
</section>'''

# ---------------------------------------------------------------- OPTION B (reference 2)
B_PAGE = f'''<section class="page">
 <div class="abs" style="left:0;top:20mm;width:58mm;height:10mm;background:{BLUE};overflow:hidden">
  <div class="abs" style="right:6mm;top:3.2mm;width:24mm;height:.5mm;background:{OR}"></div>
  <div class="abs" style="right:6mm;top:4.8mm;width:30mm;height:.35mm;background:rgba(255,255,255,.45)"></div>
  <div class="abs" style="right:6mm;top:6.2mm;width:18mm;height:.35mm;background:rgba(255,255,255,.3)"></div></div>
 <div class="abs logo" style="left:63mm;top:18.2mm"><img src="{A}/icon_color.png" style="height:13mm"><div><img src="{A}/wordmark_blue.png" style="height:6.2mm;display:block"><div style="font:500 6.4pt Poppins;color:{MUT};letter-spacing:.5pt;margin-top:1.2mm">Where Facilities Management Meets Technology</div></div></div>
 <img class="abs" src="{A}/pattern_blue.png" style="right:-22mm;top:-26mm;width:78mm">
 {letter(56)}
 <div class="abs" style="left:24mm;right:24mm;bottom:14mm;display:flex;justify-content:space-between;align-items:flex-end;border-top:.8pt solid #E6E7E8;padding-top:4mm">
  <div class="cl" style="flex-direction:row;flex-wrap:wrap;gap:1.4mm 5mm;width:150mm">{"".join(f"<span>{ic(i, 11)}{v}</span>" for i, v in CONTACTS)}</div>
  <img src="{A}/icon_color.png" style="height:8mm"></div>
 <div class="abs" style="left:0;right:0;bottom:0;height:3mm;background:linear-gradient(90deg,{BLUE} 0 172mm,{OR} 172mm)"></div>
</section>'''

html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{A_PAGE}{B_PAGE}</body></html>'
open(f'{B}/letterhead2.html', 'w').write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(f'file://{B}/letterhead2.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        await pg.pdf(path='/mnt/user-data/outputs/KUSOYA_Letterhead_Options-A-B.pdf', format='A4', print_background=True)
        await b.close()
asyncio.run(main()); print('ok')
