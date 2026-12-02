"""Job card — Sanitary bin servicing (Kusoya Support Services). A4, one page, fill by hand.
Content exactly as in KUSOYA_Job_Card_Sanitary_Bin_Servicing_2.docx; brand: KUSOYA colours + Support Services green touches."""
import asyncio
src = open('/home/claude/kusoya/job_card.py').read()
exec(src[:src.index('def F(')])     # B, A, ic(), CSS
G = '#035135'

CSS2 = CSS + f'''
.top{{background:linear-gradient(90deg,{G} 0 30mm,#004589 30mm)}}
.ul i{{background:{G}}}
.strip{{position:absolute;left:0;top:2.2mm;width:30mm;height:.8mm;background:{G}}}
.cells{{display:grid;grid-template-columns:1.15fr 1fr 1.25fr;border:1pt solid #004589;border-radius:2mm;overflow:hidden;margin-top:4mm}}
.cells > div{{border-right:.8pt solid #D5D7D9}} .cells > div:last-child{{border-right:none}}
.cells .l{{background:#004589;color:#fff;font:500 7.3pt Roboto;padding:1.2mm 3mm}}
.cells .v{{padding:1.6mm 3mm;min-height:9mm;font:600 9.5pt Poppins;color:#004589}}
.kv{{display:grid;grid-template-columns:30mm 1fr 30mm 1fr}}
.kv .k{{background:#F7F8F8;font:500 7.6pt Roboto;color:#004589;padding:2.1mm 3mm;border-bottom:.8pt solid #E6E7E8;border-right:.8pt solid #E6E7E8}}
.kv .v{{border-bottom:.8pt solid #E6E7E8;border-right:.8pt solid #E6E7E8;min-height:8mm}}
.kv > div:nth-child(4n){{border-right:none}}
.kv > div:nth-last-child(-n+4){{border-bottom:none}}
td.c{{text-align:center;color:#004589}}
.box{{display:inline-block;width:3.2mm;height:3.2mm;border:.9pt solid #004589;border-radius:.6mm;vertical-align:middle}}
.gdm{{display:flex;gap:1.6mm;justify-content:center}}
.gdm span{{width:4.6mm;height:4.6mm;border:.8pt solid #9A9DA1;border-radius:50%;display:flex;align-items:center;justify-content:center;font:600 6.6pt Poppins;color:#6B6E73}}
tr.tot td{{background:#E8F1F8 !important;border-top:1pt solid #004589;font-weight:700;color:#004589}}
.legend{{display:flex;gap:3mm;font-size:7pt;color:#6B6E73;margin-left:auto}}
.legend b{{color:#004589;font-weight:700}}
.stamp{{border:1.2pt dashed #9A9DA1;border-radius:2mm;display:flex;align-items:center;justify-content:center;color:#9A9DA1;font:500 7.2pt Roboto;text-align:center}}
.office{{margin-top:3mm;background:#F2F3F4;border-radius:2mm;padding:2.4mm 3mm;display:flex;gap:6mm;align-items:center;font-size:7.6pt;color:#6B6E73;flex-wrap:wrap}}
.office .fl{{display:inline-block;border-bottom:.6pt solid #9A9DA1;width:34mm;height:4mm;vertical-align:bottom}}
.tk{{display:inline-flex;align-items:center;gap:1.3mm;margin-right:3.2mm;font-size:8pt;color:#333}}
.tk:before{{content:"";width:3mm;height:3mm;border:.9pt solid #004589;border-radius:.6mm}}
'''

def tk(*o): return ''.join(f'<span class="tk">{x}</span>' for x in o)
def SEC(n, t, body, hint=''):
    return f'<div class="sec"><div class="sh"><span class="n">{n}</span><span class="t">{t}</span>{hint}</div>{body}</div>'
def LINES(n): return '<div class="lines">' + '<div></div>' * n + '</div>'

head = f'''<div class="top"></div>
<div class="head" style="padding-top:8mm;align-items:flex-start">
 <div><div style="display:flex;align-items:center;gap:3mm"><div class="logo"><img src="{A}/icon_color.png" style="height:8.5mm"><img src="{A}/wordmark_blue.png" style="height:4mm"></div>
   <span style="width:.8pt;height:6.5mm;background:#C9CBCE"></span><span style="font:400 10.5pt Roboto;color:{G}">Support Services</span></div>
  <div class="ttl" style="margin-top:5mm"><h1>Job card – Sanitary bin servicing</h1><div class="ul"><i></i><b></b></div></div>
  <div class="sub">Kusoya Support Services · Sanitary &amp; Hygiene Services (General)</div></div>
</div>
<div class="cells">
 <div><div class="l">Job Card No.</div><div class="v">KL-KSS-JC-2026-<span style="color:#C9CBCE">________</span></div></div>
 <div><div class="l">Contract / PO Ref.</div><div class="v"></div></div>
 <div><div class="l">Service Frequency</div><div class="v" style="font:400 8pt Roboto;padding-top:1.8mm;line-height:1.9">{tk('Weekly', 'Fortnightly')}<br>{tk('Monthly', 'One-off')}</div></div>
</div>'''

pairs = [('Client name', 'Branch / site'), ('Physical location / floor', 'Date of service'), ('Contact person', 'Time in'),
         ('Contact phone', 'Time out'), ('Contact email', 'Kusoya technician(s)')]
kv = '<div class="kv">' + ''.join(f'<div class="k">{a}</div><div class="v"></div><div class="k">{b}</div><div class="v"></div>' for a, b in pairs) + '</div>'
secA = SEC('A', 'Client &amp; visit details', kv)

bx = '<span class="box"></span>'
gdm = '<div class="gdm"><span>G</span><span>D</span><span>M</span></div>'
rows = ''.join(f'<tr><td class="c" style="color:#9A9DA1">{i}</td><td></td><td></td><td></td><td class="c">{bx}</td><td class="c">{bx}</td><td class="c">{bx}</td><td>{gdm}</td><td></td></tr>' for i in range(1, 7))
rows += '<tr class="tot"><td colspan="2">TOTAL</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>'
tbl = f'''<table><thead><tr>
 <th style="width:7mm">#</th><th>Washroom / location</th><th style="width:13mm">Bins on site</th><th style="width:15mm">Bins serviced</th>
 <th style="width:16mm;text-align:center">Emptied &amp; disposed</th><th style="width:16mm;text-align:center">Cleaned &amp; sanitised</th><th style="width:17mm;text-align:center">Liner / refill replaced</th>
 <th style="width:20mm;text-align:center">Condition (G / D / M)</th><th style="width:30mm">Remarks</th></tr></thead><tbody>{rows}</tbody></table>'''
legend = '<span class="legend"><span>Tick ✓ tasks done</span><span><b>G</b> = Good</span><span><b>D</b> = Damaged</span><span><b>M</b> = Missing</span></span>'
secB = SEC('B', 'Service record', tbl, legend)

pc = [('Total bins serviced', 'Bins not serviced (reason)'), ('Bins installed / removed', 'Waste collected (bags / kg)'), ('Consumables used', 'Next service date')]
kv2 = '<div class="kv" style="grid-template-columns:34mm 1fr 34mm 1fr">' + ''.join(f'<div class="k">{a}</div><div class="v"></div><div class="k">{b}</div><div class="v"></div>' for a, b in pc) + '</div>'
issues = f'<div style="border-top:.8pt solid #E6E7E8;padding:1.6mm 3mm 0"><div style="font:500 7.6pt Roboto;color:#004589">Issues, client requests or follow-up actions:</div></div>{LINES(3)}'
secC = SEC('C', 'Visit summary', kv2 + issues)

sg = f'''<div style="padding:1.8mm 3mm;font-size:7.6pt;font-style:italic;color:#6B6E73;border-bottom:.8pt solid #E6E7E8">Kusoya Supervisor confirms the work done; Client Agent confirms the number of bins serviced and satisfactory completion.</div>
<table style="table-layout:fixed"><thead><tr><th style="width:32mm">Role</th><th>Name</th><th style="width:34mm">Signature</th><th style="width:28mm">Date &amp; time</th><th style="width:40mm">Client official stamp</th></tr></thead><tbody>
<tr><td style="color:#004589;font:600 8pt Poppins;height:10mm">Kusoya Technician</td><td></td><td></td><td></td><td rowspan="3" style="padding:2mm;background:#fff"><div class="stamp" style="height:27mm">Client official stamp</div></td></tr>
<tr><td style="color:#004589;font:600 8pt Poppins;height:10mm;background:#F9FAFA">Kusoya Supervisor</td><td></td><td></td><td></td></tr>
<tr><td style="color:#004589;font:600 8pt Poppins;height:10mm">Client Agent</td><td></td><td></td><td></td></tr></tbody></table>
<div style="border-top:.8pt solid #E6E7E8;padding:2.2mm 3mm;display:flex;align-items:center;gap:4mm"><span style="font:600 8pt Poppins;color:#004589">Client service rating:</span>{tk('Excellent', 'Good', 'Fair', 'Poor')}</div>'''
secD = SEC('D', 'Confirmation &amp; sign-off', sg)

office = f'''<div class="office"><span style="font:600 7.8pt Poppins;color:#004589">Office use only</span>
 <span>Received by: <span class="fl"></span></span><span>Date: <span class="fl" style="width:22mm"></span></span>
 <span>Invoiced: {tk('Yes', 'No')}</span><span>Invoice No.: <span class="fl" style="width:26mm"></span></span></div>'''

c = ''.join(f'<span style="display:inline-flex;align-items:center;gap:1.2mm">{ic(i, 9, "#6B6E73")}{v}</span>' for i, v in [('phone', '+254 757 739 603'), ('mail', 'info@kusoya.com'), ('globe', 'www.kusoya.com')])
foot = f'<div class="foot"><span>Kusoya Support Services &nbsp;|&nbsp; Job card – Sanitary bin servicing</span><span class="c">{c}</span></div>'

page = f'<section class="page"><div class="strip"></div>{head}{secA}{secB}{secC}{secD}{office}{foot}</section>'
html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS2}</style></head><body>{page}</body></html>'
open(f'{B}/sanitary_bin.html', 'w').write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(f'file://{B}/sanitary_bin.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        await pg.pdf(path='/mnt/user-data/outputs/KUSOYA_Job-Card_Sanitary-Bin-Servicing.pdf', format='A4', print_background=True)
        await b.close()
asyncio.run(main()); print('ok')
