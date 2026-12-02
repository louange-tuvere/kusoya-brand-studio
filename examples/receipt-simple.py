"""KUSOYA Limited receipt — simple, A5 landscape. PDF + layers for Word."""
import asyncio
src = open('/home/claude/kusoya/letterhead2.py').read()
exec(src[:src.index('# ---------------------------------------------------------------- OPTION A')])   # CSS, ic, B, A, colours

AMT = 3480.00
CSS2 = CSS.replace('@page{{size:A4;margin:0}}', '').replace('@page{size:A4;margin:0}', '') + f'''
@page{{size:210mm 148mm;margin:0}}
.page{{width:210mm;height:148mm}}
.top{{position:absolute;left:0;right:0;top:0;height:2mm;background:linear-gradient(90deg,{OR} 0 30mm,{BLUE} 30mm)}}
.wrap{{position:absolute;left:16mm;right:16mm;top:12mm;bottom:10mm}}
.k{{font-size:8pt;color:{MUT}}} .v{{font-size:9pt;color:{TXT}}}
h1{{font:700 20pt/1 Poppins;color:{BLUE}}}
.ul{{display:flex;gap:.8mm;width:75%;margin-top:1.8mm}} .ul i{{flex:none;width:3mm;height:1mm;background:{OR}}} .ul b{{flex:1;height:1mm;background:{BLUE}}}
table{{width:100%;border-collapse:collapse;font-size:9pt;margin-top:6mm}}
th{{font:500 8pt Roboto;color:{MUT};text-align:left;padding:0 0 2mm;border-bottom:1pt solid {BLUE}}}
td{{padding:2.6mm 0;border-bottom:.6pt solid #E6E7E8}}
.r{{text-align:right;font-variant-numeric:tabular-nums}} th.r{{text-align:right}}
.tk{{display:inline-flex;align-items:center;gap:1.4mm;margin-right:4.5mm;font-size:8.6pt;color:{TXT}}}
.tk:before{{content:"";width:3mm;height:3mm;border:.9pt solid {BLUE};border-radius:.6mm}}
'''
ph = lambda t: f'<span style="color:{PH}">{t}</span>'
FOOT = f'''<img class="abs" src="{A}/pattern_blue.png" style="right:-16mm;bottom:-26mm;width:72mm;transform:rotate(-90deg);opacity:.4">
<div class="abs" style="left:16mm;width:110mm;bottom:7mm;border-top:.8pt solid #E6E7E8;padding-top:2.4mm;font-size:7.6pt;color:{MUT}">+254 757 739 603 · info@kusoya.com · www.kusoya.com · 2129 Office Suites, Westlands, Nairobi</div>'''

body = f'''<div class="top"></div>
<div class="wrap">
 <div style="display:flex;justify-content:space-between;align-items:flex-start">
  <div style="display:flex;align-items:center;gap:1.8mm"><img src="{A}/icon_color.png" style="height:9mm"><img src="{A}/wordmark_blue.png" style="height:4.3mm"></div>
  <div style="text-align:right;line-height:1.7">
   <div class="k">Receipt No. <span class="v">KSY-RCT-2026-{ph('[0000]')}</span></div>
   <div class="k">Date <span class="v">15 October 2026</span></div></div>
 </div>

 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:7mm">
  <div><div style="display:inline-block"><h1>Receipt</h1><div class="ul"><i></i><b></b></div></div>
   <div class="k" style="margin-top:5mm">Received from</div>
   <div style="font:600 10.5pt Poppins;color:{PH};margin-top:.4mm">[Client name]</div></div>
  <div style="text-align:right"><div class="k">Amount received</div>
   <div style="font:700 19pt/1.2 Poppins;color:{BLUE}">KES {AMT:,.2f}</div>
   <div class="k" style="margin-top:.6mm">Kenya Shillings Three Thousand Four Hundred and Eighty Only</div></div>
 </div>

 <table><thead><tr><th style="width:44mm">Invoice No.</th><th>Being payment for</th><th class="r" style="width:30mm">Amount (KES)</th></tr></thead>
  <tbody><tr><td>KSY-INV-2026-{ph('[0000]')}</td><td>{ph('[Description of the service or invoice]')}</td><td class="r">{AMT:,.2f}</td></tr></tbody></table>

 <div style="display:flex;align-items:center;margin-top:4.5mm;flex-wrap:wrap;gap:1.5mm 0">
  <span class="k" style="margin-right:4mm">Paid by</span><span class="tk">Bank transfer</span><span class="tk">M-Pesa</span><span class="tk">Cheque</span><span class="tk">Cash</span>
  <span class="k">Ref. <span class="v">{ph('[Transaction / cheque no.]')}</span></span></div>

 <div style="position:absolute;left:0;bottom:12mm;width:62mm">
  <div style="height:8mm;border-bottom:.6pt solid #C9CBCE"></div>
  <div style="font:600 8.6pt Poppins;color:{BLUE};margin-top:1.2mm">Received by</div>
  <div class="k">For and on behalf of KUSOYA Limited</div></div>
 <div style="position:absolute;left:78mm;bottom:15mm;font:500 9pt Poppins;color:{BLUE}">Thank you for your payment.</div>
</div>{FOOT}'''

html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS2}</style></head><body><section class="page">{body}</section></body></html>'
open(f'{B}/receipt.html', 'w').write(html)
layer = lambda inner, w, h: f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS2} body{{margin:0}}</style></head><body><div style="width:{w}mm;height:{h}mm;position:relative;overflow:hidden">{inner}</div></body></html>'
open(f'{B}/rct_f.html', 'w').write(layer(FOOT, 210, 50))
open(f'{B}/rct_h.html', 'w').write(layer('<div class="top"></div>', 210, 3))
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(f'file://{B}/receipt.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        await pg.pdf(path='/mnt/user-data/outputs/KUSOYA_Receipt_Simple.pdf', width='210mm', height='148mm', print_background=True)
        for name, h in [('rct_f', 50), ('rct_h', 3)]:
            q = await b.new_page(viewport={'width': 794, 'height': int(h / 297 * 1123) + 1}, device_scale_factor=4)
            await q.goto(f'file://{B}/{name}.html'); await q.evaluate('document.fonts.ready'); await q.wait_for_timeout(300)
            await q.screenshot(path=f'{B}/{name}.png', clip={'x': 0, 'y': 0, 'width': 794, 'height': h / 297 * 1123}, omit_background=True)
        await b.close()
asyncio.run(main()); print('ok')
