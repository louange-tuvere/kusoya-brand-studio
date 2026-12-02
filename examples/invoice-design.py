"""KUSOYA Limited invoice — A4, same visual language as the letterhead (option A)."""
import asyncio
src = open('/home/claude/kusoya/letterhead_final.py').read()
exec(src[:src.index('PAGE1 =')])     # CSS, ic, HEADER, FOOTER, PNUM, BLUE, OR, MUT, TXT, PH

ITEMS = [('[Service or item description]', '[Site / period]', 1, 'Month', 1000.00),
         ('[Service or item description]', '[Site / period]', 2, 'Units', 250.00),
         ('[Service or item description]', '[Site / period]', 1, 'Lot', 1500.00)]
VAT = 0.16
rows = ''
sub = 0
for i, (d, n, q, u, p) in enumerate(ITEMS, 1):
    amt = q * p; sub += amt
    rows += f'''<tr><td class="c">{i}</td><td><div class="d">{d}</div><div class="n">{n}</div></td><td class="r">{q}</td><td>{u}</td><td class="r">{p:,.2f}</td><td class="r">{amt:,.2f}</td></tr>'''
vat = round(sub * VAT, 2); tot = sub + vat
assert (sub, vat, tot) == (3500.0, 560.0, 4060.0)

def kv(k, v, ph=False):
    return f'<div class="kv"><span>{k}</span><b class="{"ph" if ph else ""}">{v}</b></div>'

CSS2 = CSS + f'''
.ttl{{display:inline-block}}
.ttl h1{{font:700 26pt/1 Poppins;color:{BLUE};letter-spacing:-.3pt}}
.meta{{width:74mm;border:.8pt solid #E6E7E8;border-radius:2mm;overflow:hidden;background:#fff}}
.meta .kv{{display:flex;justify-content:space-between;padding:1.6mm 3.2mm;border-bottom:.6pt solid #EEF0F1;font-size:8.6pt}}
.meta .kv:last-child{{border-bottom:none}}
.meta .kv span{{color:{MUT}}} .meta .kv b{{font-weight:500;color:{TXT}}}
.meta .hd{{background:{BLUE};color:#fff;font:500 8pt Roboto;padding:1.5mm 3.2mm;letter-spacing:.3pt}}
table.it{{width:100%;border-collapse:collapse;font-size:9pt}}
table.it th{{background:{BLUE};color:#fff;font:500 8.4pt Roboto;text-align:left;padding:2.2mm 2.6mm}}
table.it td{{padding:2.4mm 2.6mm;border-bottom:.6pt solid #E6E7E8;vertical-align:top}}
table.it tr:nth-child(even) td{{background:#F7F8F8}}
table.it .r{{text-align:right;font-variant-numeric:tabular-nums}} table.it th.r{{text-align:right}} table.it .c{{color:#9A9DA1;width:7mm}}
table.it .d{{color:{TXT}}} table.it .n{{font-size:7.8pt;color:{MUT};margin-top:.4mm}}
.tot{{width:74mm}}
.tot .kv{{display:flex;justify-content:space-between;padding:1.7mm 3.2mm;font-size:9pt}}
.tot .kv span{{color:{MUT}}} .tot .kv b{{font-weight:500;font-variant-numeric:tabular-nums}}
.tot .grand{{background:{BLUE};color:#fff;border-radius:1.6mm;margin-top:1.5mm;padding:2.6mm 3.2mm;display:flex;justify-content:space-between;align-items:baseline}}
.tot .grand span{{font:500 9pt Roboto}} .tot .grand b{{font:700 13pt Poppins}}
.box{{border:.8pt solid #E6E7E8;border-radius:2mm;padding:3mm 3.6mm}}
.box h3{{font:600 9pt Poppins;color:{BLUE};margin-bottom:1.6mm}}
.box .kv{{display:flex;gap:3mm;font-size:8.4pt;line-height:1.75}} .box .kv span{{width:27mm;color:{MUT};flex:none}} .box .kv b{{font-weight:500}}
.qr{{width:22mm;height:22mm;border:1pt dashed #9A9DA1;border-radius:1.5mm;display:flex;align-items:center;justify-content:center;text-align:center;font-size:6.6pt;color:#9A9DA1;line-height:1.3}}
'''

ul = f'<div style="display:flex;gap:.8mm;width:75%;margin-top:2.2mm"><i style="flex:none;width:3mm;height:1mm;background:{OR}"></i><b style="flex:1;height:1mm;background:{BLUE}"></b></div>'

body = f'''
<div class="abs" style="left:24mm;right:24mm;top:44mm">
 <div style="display:flex;justify-content:space-between;align-items:flex-start">
  <div>
   <div class="ttl"><h1>Invoice</h1>{ul}</div>
   <div style="margin-top:7mm" class="lbl">Bill to</div>
   <div class="name">[Client legal name]</div>
   <div class="lbl" style="margin-bottom:1.6mm">Attn: [Contact name], [Title]</div>
   <div class="addr"><div><b>A</b>[Address, City, Country]</div><div><b>E</b>[accounts@client.com]</div><div><b>T</b>[Client KRA PIN / Tax ID]</div></div>
  </div>
  <div class="meta">
   <div class="hd">INVOICE DETAILS</div>
   {kv('Invoice No.', 'KSY-INV-2026-[0000]')}
   {kv('Invoice date', '15 October 2026')}
   {kv('Due date', '14 November 2026')}
   {kv('PO / Contract ref.', '[PO-0000]', True)}
   {kv('Currency', 'KES')}
   {kv('Kusoya KRA PIN', '[P000000000X]', True)}
  </div>
 </div>

 <div style="margin-top:8mm">
  <table class="it"><thead><tr><th>#</th><th>Description</th><th class="r" style="width:13mm">Qty</th><th style="width:16mm">Unit</th><th class="r" style="width:26mm">Unit price</th><th class="r" style="width:28mm">Amount</th></tr></thead>
  <tbody>{rows}</tbody></table>
 </div>

 <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-top:5mm;gap:6mm">
  <div style="flex:1">
   <div class="lbl">Amount in words</div>
   <div style="font-size:9pt;color:{TXT};margin-bottom:5mm">Kenya Shillings Four Thousand and Sixty Only</div>
   <div style="display:flex;gap:4mm">
    <div class="box" style="flex:1">
     <h3>Payment details</h3>
     <div class="kv"><span>Account name</span><b>KUSOYA Limited</b></div>
     <div class="kv"><span>Bank</span><b class="ph">[Bank name]</b></div>
     <div class="kv"><span>Account no.</span><b class="ph">[0000000000]</b></div>
     <div class="kv"><span>Branch / SWIFT</span><b class="ph">[Branch] / [SWIFT]</b></div>
     <div class="kv"><span>M-Pesa Paybill</span><b class="ph">[000000] · Acc. [Invoice No.]</b></div>
    </div>
    <div style="display:flex;flex-direction:column;align-items:center;gap:1.4mm">
     <div class="qr">KRA eTIMS<br>QR code</div>
     <div style="font-size:6.8pt;color:{MUT};text-align:center;line-height:1.3">CU Invoice No.<br><span class="ph">[000000000]</span></div>
    </div>
   </div>
  </div>
  <div class="tot">
   <div class="kv"><span>Subtotal</span><b>{sub:,.2f}</b></div>
   <div class="kv"><span>VAT 16%</span><b>{vat:,.2f}</b></div>
   <div class="kv" style="border-top:.6pt solid #E6E7E8"><span>Discount</span><b>0.00</b></div>
   <div class="grand"><span>Total due (KES)</span><b>{tot:,.2f}</b></div>
  </div>
 </div>

 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:7mm">
  <div style="font-size:8.2pt;color:{MUT};line-height:1.6;max-width:100mm">
   <b style="color:{BLUE};font:600 8.6pt Poppins">Terms</b><br>
   Payment due within 30 days of the invoice date. Please quote the invoice number with your payment.
   Prices in KES, VAT at 16% (Kenya).</div>
  <div style="text-align:left;width:60mm">
   <div style="height:11mm;border-bottom:.6pt solid #C9CBCE"></div>
   <div style="font:600 9pt Poppins;color:{BLUE};margin-top:1.4mm">Authorised signature</div>
   <div class="lbl">For and on behalf of KUSOYA Limited</div></div>
 </div>
</div>'''

page = f'<section class="page">{HEADER}{body}{FOOTER()}{PNUM(1, 1)}</section>'
html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS2}</style></head><body>{page}</body></html>'
open(f'{B}/invoice.html', 'w').write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(f'file://{B}/invoice.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        await pg.pdf(path='/mnt/user-data/outputs/KUSOYA_Invoice_Design.pdf', format='A4', print_background=True)
        await b.close()
asyncio.run(main()); print('ok')
