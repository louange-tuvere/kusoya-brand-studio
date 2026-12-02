"""KUSOYA Limited — Acknowledgement of receipt. Simple, A4 portrait. PDF + layers for Word."""
import asyncio
src = open('/home/claude/kusoya/letterhead2.py').read()
exec(src[:src.index('# ---------------------------------------------------------------- OPTION A')])

CSS2 = CSS + f'''
.top{{position:absolute;left:0;right:0;top:0;height:2mm;background:linear-gradient(90deg,{OR} 0 30mm,{BLUE} 30mm)}}
.wrap{{position:absolute;left:22mm;right:22mm;top:20mm;bottom:20mm}}
.k{{font-size:8.4pt;color:{MUT}}} .v{{font-size:9.4pt;color:{TXT}}}
h1{{font:700 22pt/1.1 Poppins;color:{BLUE}}}
.ul{{display:flex;gap:.8mm;width:75%;margin-top:2mm}} .ul i{{flex:none;width:3mm;height:1mm;background:{OR}}} .ul b{{flex:1;height:1mm;background:{BLUE}}}
table{{width:100%;border-collapse:collapse;font-size:9.4pt;margin-top:6mm}}
th{{font:500 8.4pt Roboto;color:{MUT};text-align:left;padding:0 0 2.4mm;border-bottom:1pt solid {BLUE}}}
td{{padding:3.2mm 0;border-bottom:.6pt solid #E6E7E8;vertical-align:top}}
.r{{text-align:right}} th.r{{text-align:right}}
.sg .role{{font:600 9.5pt Poppins;color:{BLUE};margin-bottom:1mm}}
.sg .row{{display:flex;align-items:flex-end;height:8mm;border-bottom:.6pt solid #D5D7D9;font-size:7.8pt;color:{MUT};padding-bottom:.6mm}}
.stamp{{border:1.2pt dashed #9A9DA1;border-radius:2mm;height:24mm;margin-top:3mm}}
'''
ph = lambda t: f'<span style="color:{PH}">{t}</span>'
FOOT = f'''<img class="abs" src="{A}/pattern_blue.png" style="right:-20mm;bottom:-32mm;width:90mm;transform:rotate(-90deg);opacity:.4">
<div class="abs" style="left:22mm;width:112mm;bottom:9mm;border-top:.8pt solid #E6E7E8;padding-top:3mm;font-size:8pt;color:{MUT}">+254 757 739 603 · info@kusoya.com · www.kusoya.com</div>'''
rows = ''.join(f'<tr><td style="color:{PH};width:8mm">{i}</td><td>{ph("[Item, document or equipment description]")}</td><td class="r" style="width:16mm">{ph("[0]")}</td><td style="width:52mm;padding-left:6mm">{ph("[Condition / remarks]")}</td></tr>' for i in range(1, 5))
def signer(role, org, stamp=False):
    s = '<div class="stamp"></div>' if stamp else ''
    return f'''<div class="sg" style="flex:1"><div class="role">{role}</div><div class="k" style="margin-bottom:1mm">{org}</div>
 <div class="row">Name</div><div class="row">Title</div><div class="row">Signature</div><div class="row">Date</div>{s}</div>'''

body = f'''<div class="top"></div>
<div class="wrap">
 <div style="display:flex;justify-content:space-between;align-items:flex-start">
  <div style="display:flex;align-items:center;gap:2.2mm"><img src="{A}/icon_color.png" style="height:11mm"><img src="{A}/wordmark_blue.png" style="height:5.2mm"></div>
  <div style="text-align:right;line-height:1.7">
   <div class="k">Ref. No. <span class="v">KSY-ACK-2026-{ph('[0000]')}</span></div>
   <div class="k">Date <span class="v">15 October 2026</span></div></div>
 </div>
 <div style="margin-top:13mm;display:inline-block"><h1>Acknowledgement of receipt</h1><div class="ul"><i></i><b></b></div></div>

 <div style="display:flex;justify-content:space-between;margin-top:8mm">
  <div><div class="k">Delivered by</div><div style="font:600 11pt Poppins;color:{BLUE};margin-top:.6mm">KUSOYA Limited</div>
   <div class="v">2129 Office Suites, Westlands, Nairobi</div></div>
  <div style="text-align:right"><div class="k">Received by</div><div style="font:600 11pt Poppins;color:{PH};margin-top:.6mm">[Recipient organisation]</div>
   <div class="v">{ph('[Site / address]')}</div></div>
 </div>

 <div class="v" style="margin-top:8mm">We confirm receipt of the items listed below, in good order unless stated otherwise in the remarks.</div>
 <table><thead><tr><th>#</th><th>Description</th><th class="r">Qty</th><th style="padding-left:6mm">Condition / remarks</th></tr></thead><tbody>{rows}</tbody></table>
 <div class="k" style="margin-top:4mm">Related reference (PO, contract, delivery note): <span class="v">{ph('[Reference]')}</span></div>

 <div style="display:flex;gap:14mm;margin-top:11mm">
  {signer('Delivered by', 'For and on behalf of KUSOYA Limited')}
  {signer('Received by', ph('For and on behalf of [Recipient organisation]'), True)}
 </div>
</div>{FOOT}<div class="abs" style="right:27mm;bottom:9mm;font:700 9pt Roboto;color:#000">1 / 1</div>'''

html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS2}</style></head><body><section class="page">{body}</section></body></html>'
open(f'{B}/ack.html', 'w').write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(f'file://{B}/ack.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        await pg.pdf(path='/mnt/user-data/outputs/KUSOYA_Acknowledgement-of-Receipt.pdf', format='A4', print_background=True)
        await b.close()
asyncio.run(main()); print('ok')
