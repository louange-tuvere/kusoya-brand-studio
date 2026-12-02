"""KUSOYA Limited invoice — simple version. A4."""
import asyncio
src = open('/home/claude/kusoya/letterhead2.py').read()
exec(src[:src.index('# ---------------------------------------------------------------- OPTION A')])   # CSS, ic, B, A, colours

ITEMS = [('[Service or item description]', 1, 1000.00), ('[Service or item description]', 2, 250.00), ('[Service or item description]', 1, 1500.00)]
sub = sum(q * p for _, q, p in ITEMS); vat = round(sub * 0.16, 2); tot = sub + vat
assert (sub, vat, tot) == (3000.0, 480.0, 3480.0)
rows = ''.join(f'<tr><td>{d}</td><td class="r">{q}</td><td class="r">{p:,.2f}</td><td class="r">{q*p:,.2f}</td></tr>' for d, q, p in ITEMS)

CSS2 = CSS + f'''
.wrap{{position:absolute;left:22mm;right:22mm;top:20mm;bottom:20mm}}
.top{{position:absolute;left:0;right:0;top:0;height:2mm;background:linear-gradient(90deg,{OR} 0 30mm,{BLUE} 30mm)}}
h1{{font:700 24pt/1 Poppins;color:{BLUE}}}
.ul{{display:flex;gap:.8mm;width:75%;margin-top:2mm}} .ul i{{flex:none;width:3mm;height:1mm;background:{OR}}} .ul b{{flex:1;height:1mm;background:{BLUE}}}
.k{{font-size:8.4pt;color:{MUT}}} .v{{font-size:9.4pt;color:{TXT}}}
table{{width:100%;border-collapse:collapse;font-size:9.4pt;margin-top:10mm}}
th{{font:500 8.4pt Roboto;color:{MUT};text-align:left;padding:0 0 2.4mm;border-bottom:1pt solid {BLUE}}}
td{{padding:3.2mm 0;border-bottom:.6pt solid #E6E7E8}}
.r{{text-align:right;font-variant-numeric:tabular-nums}} th.r{{text-align:right}}
.sum{{width:70mm;margin-left:auto;margin-top:4mm;font-size:9.4pt}}
.sum div{{display:flex;justify-content:space-between;padding:1.6mm 0}}
.sum .t{{border-top:1pt solid {BLUE};margin-top:1mm;padding-top:2.6mm;font:700 12pt Poppins;color:{BLUE}}}
'''

ph = lambda t: f'<span style="color:{PH}">{t}</span>'
body = f'''<div class="top"></div>
<div class="wrap">
 <div style="display:flex;justify-content:space-between;align-items:flex-start">
  <div style="display:flex;align-items:center;gap:2.2mm"><img src="{A}/icon_color.png" style="height:11mm"><img src="{A}/wordmark_blue.png" style="height:5.2mm"></div>
  <div style="text-align:right;line-height:1.7">
   <div class="k">Invoice No. <span class="v">KSY-INV-2026-{ph('[0000]')}</span></div>
   <div class="k">Date <span class="v">15 October 2026</span></div>
   <div class="k">Due <span class="v">14 November 2026</span></div></div>
 </div>

 <div style="margin-top:14mm;display:inline-block"><h1>Invoice</h1><div class="ul"><i></i><b></b></div></div>

 <div style="display:flex;justify-content:space-between;margin-top:8mm">
  <div><div class="k">Bill to</div>
   <div style="font:600 11pt Poppins;color:{BLUE};margin-top:.6mm">{ph('[Client name]')}</div>
   <div class="v" style="line-height:1.6">{ph('[Address, City]')}<br>{ph('[KRA PIN]')}</div></div>
  <div style="text-align:right"><div class="k">From</div>
   <div style="font:600 11pt Poppins;color:{BLUE};margin-top:.6mm">KUSOYA Limited</div>
   <div class="v" style="line-height:1.6">2129 Office Suites, Westlands, Nairobi<br>KRA PIN {ph('[P000000000X]')}</div></div>
 </div>

 <table><thead><tr><th>Description</th><th class="r" style="width:16mm">Qty</th><th class="r" style="width:30mm">Unit price</th><th class="r" style="width:32mm">Amount (KES)</th></tr></thead><tbody>{rows}</tbody></table>

 <div class="sum">
  <div><span class="k">Subtotal</span><span>{sub:,.2f}</span></div>
  <div><span class="k">VAT 16%</span><span>{vat:,.2f}</span></div>
  <div class="t"><span>Total (KES)</span><span>{tot:,.2f}</span></div>
 </div>

 <div style="position:absolute;left:0;right:0;bottom:16mm">
  <div style="font:600 9pt Poppins;color:{BLUE};margin-bottom:1.4mm">Payment details</div>
  <div class="v" style="line-height:1.7">KUSOYA Limited · {ph('[Bank name]')} · Account {ph('[0000000000]')} · Branch {ph('[Branch]')}<br>
  <span class="k">Payment due within 30 days. Please quote the invoice number with your payment.</span></div>
 </div>
 <div style="position:absolute;left:0;right:0;bottom:0;border-top:.8pt solid #E6E7E8;padding-top:3mm;display:flex;justify-content:space-between;font-size:8pt;color:{MUT}">
  <span>+254 757 739 603 · info@kusoya.com · www.kusoya.com</span><span style="font-weight:700;color:#000">1 / 1</span></div>
</div>'''

html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS2}</style></head><body><section class="page">{body}</section></body></html>'
open(f'{B}/invoice_simple.html', 'w').write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(f'file://{B}/invoice_simple.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        await pg.pdf(path='/mnt/user-data/outputs/KUSOYA_Invoice_Simple.pdf', format='A4', print_background=True)
        await b.close()
asyncio.run(main()); print('ok')
