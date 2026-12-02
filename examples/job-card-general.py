"""KUSOYA Job Card — A4 portrait, 2 pages (print double-sided), fill by hand."""
import asyncio
B = '/home/claude/kusoya'
FP = f'{B}/fonts/fontsource-poppins-5.3.0/package/files'; FR = f'{B}/fonts/fontsource-roboto-5.3.0/package/files'
A = f'file://{B}/assets'
LUC = f'{B}/fonts/lucide-static-1.54.0/package/icons'
import re
def ic(n, s=13, c='#004589'):
    v = re.sub(r'<!--.*?-->', '', open(f'{LUC}/{n}.svg').read(), flags=re.S)
    v = v.replace('width="24"', f'width="{s}"').replace('height="24"', f'height="{s}"').replace('stroke="currentColor"', f'stroke="{c}"')
    return f'<span class="ic">{v}</span>'

CSS = f'''
@font-face{{font-family:Poppins;font-weight:600;src:url(file://{FP}/poppins-latin-600-normal.woff2)}}
@font-face{{font-family:Poppins;font-weight:700;src:url(file://{FP}/poppins-latin-700-normal.woff2)}}
@font-face{{font-family:Roboto;font-weight:400;src:url(file://{FR}/roboto-latin-400-normal.woff2)}}
@font-face{{font-family:Roboto;font-weight:500;src:url(file://{FR}/roboto-latin-500-normal.woff2)}}
@font-face{{font-family:Roboto;font-weight:700;src:url(file://{FR}/roboto-latin-700-normal.woff2)}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font:400 8.6pt/1.3 Roboto,Arial,sans-serif;color:#333}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;padding:0 12mm}}
.ic{{display:inline-flex;vertical-align:middle}} .ic svg{{display:block}}
.top{{position:absolute;left:0;right:0;top:0;height:2.2mm;background:linear-gradient(90deg,#F95C38 0 30mm,#004589 30mm)}}
.head{{display:flex;justify-content:space-between;align-items:flex-end;padding-top:9mm}}
.logo{{display:flex;align-items:center;gap:2mm}} .logo img{{display:block}}
.ttl{{display:inline-block}}
.ttl h1{{font:700 21pt/1.1 Poppins;color:#004589;letter-spacing:-.2pt}}
.ul{{display:flex;gap:.8mm;width:50%;margin-top:1.8mm}} .ul i{{flex:none;width:3mm;height:1mm;background:#F95C38}} .ul b{{flex:1;height:1mm;background:#004589}}
.sub{{font-size:8pt;color:#6B6E73;margin-top:1.5mm}}
.idbox{{border:1.2pt solid #004589;border-radius:2mm;width:62mm;overflow:hidden}}
.idbox .l{{background:#004589;color:#fff;font:500 7.5pt Roboto;padding:1.2mm 3mm;letter-spacing:.2pt}}
.idbox .v{{height:9mm;padding:1.4mm 3mm;font:600 12pt Poppins;color:#C9CBCE}}
.meta{{display:flex;gap:3mm;margin-top:4mm}}
.sec{{margin-top:3.6mm;border:.8pt solid #D5D7D9;border-radius:2mm;overflow:hidden;break-inside:avoid}}
.sh{{display:flex;align-items:center;gap:2.2mm;background:#F2F3F4;padding:1.6mm 3mm;border-bottom:.8pt solid #D5D7D9}}
.sh .n{{font:700 9pt Poppins;color:#F95C38}} .sh .t{{font:600 9.2pt Poppins;color:#004589}}
.sh .hint{{margin-left:auto;font-size:7pt;color:#6B6E73}}
.grid{{display:grid}}
.f{{padding:1.3mm 3mm 0;border-right:.8pt solid #E6E7E8;border-bottom:.8pt solid #E6E7E8;min-height:10.5mm}}
.f .lb{{font:500 6.8pt Roboto;color:#6B6E73;letter-spacing:.15pt}}
.f.nr{{border-right:none}} .f.nb{{border-bottom:none}}
.ck{{display:flex;flex-wrap:wrap;gap:1.2mm 4mm;padding:1.6mm 0 1.6mm}}
.ck span{{display:inline-flex;align-items:center;gap:1.4mm;font-size:8pt;color:#333;white-space:nowrap}}
.ck span:before{{content:"";width:3mm;height:3mm;border:.9pt solid #004589;border-radius:.6mm;flex:none}}
.lines{{padding:0 3mm 1.5mm}}
.lines div{{height:6.6mm;border-bottom:.6pt solid #D5D7D9}}
table{{width:100%;border-collapse:collapse;font-size:8pt}}
th{{background:#004589;color:#fff;font:500 7.4pt Roboto;text-align:left;padding:1.5mm 2mm}}
td{{height:7mm;border-bottom:.6pt solid #E6E7E8;border-right:.6pt solid #E6E7E8;padding:0 2mm;color:#9A9DA1;font-size:7.5pt}}
td:last-child{{border-right:none}} tr:nth-child(even) td{{background:#F9FAFA}}
.foot{{position:absolute;left:12mm;right:12mm;bottom:7mm;display:flex;justify-content:space-between;align-items:center;font-size:6.8pt;color:#6B6E73;border-top:.8pt solid #E6E7E8;padding-top:2mm}}
.foot .c{{display:flex;gap:3.5mm;align-items:center}}
.note{{font-size:7pt;color:#6B6E73;margin-top:2mm}}
.sig{{display:grid;grid-template-columns:repeat(3,1fr)}}
.sig .p{{border-right:.8pt solid #E6E7E8;padding:2mm 3mm}}
.sig .p:last-child{{border-right:none}}
.sig .r{{font:600 8.2pt Poppins;color:#004589;margin-bottom:1mm}}
.sig .row{{display:flex;align-items:flex-end;gap:2mm;height:7.4mm;border-bottom:.6pt solid #D5D7D9;font:500 6.8pt Roboto;color:#6B6E73;padding-bottom:.6mm}}
.stars{{display:flex;gap:2.4mm;align-items:center}}
.stars b{{width:6.4mm;height:6.4mm;border:.9pt solid #004589;border-radius:50%;display:flex;align-items:center;justify-content:center;font:600 7.5pt Poppins;color:#004589}}
'''

def F(label, span=1, cls=''):
    return f'<div class="f {cls}" style="grid-column:span {span}"><div class="lb">{label}</div></div>'

def CK(label, opts, span=1, cls=''):
    return f'<div class="f {cls}" style="grid-column:span {span}"><div class="lb">{label}</div><div class="ck">{"".join(f"<span>{o}</span>" for o in opts)}</div></div>'

def SEC(n, t, body, hint=''):
    h = f'<span class="hint">{hint}</span>' if hint else ''
    return f'<div class="sec"><div class="sh"><span class="n">{n:02d}</span><span class="t">{t}</span>{h}</div>{body}</div>'

def LINES(n): return '<div class="lines">' + '<div></div>' * n + '</div>'

def foot(p):
    c = ''.join(f'<span style="display:inline-flex;align-items:center;gap:1.2mm">{ic(i, 9, "#6B6E73")}{v}</span>' for i, v in [('phone', '+254 757 739 603'), ('mail', 'info@kusoya.com'), ('globe', 'www.kusoya.com')])
    return f'<div class="foot"><span>KSY-FRM-JC-001 &nbsp;·&nbsp; Rev. 01 &nbsp;·&nbsp; October 2026</span><span class="c">{c}</span><span style="font-weight:500">Page {p} of 2</span></div>'

def header(sub):
    return f'''<div class="top"></div>
<div class="head">
 <div><div class="logo"><img src="{A}/icon_color.png" style="height:9mm"><img src="{A}/wordmark_blue.png" style="height:4.3mm"></div>
  <div style="margin-top:5mm" class="ttl"><h1>Job card</h1><div class="ul"><i></i><b></b></div></div>
  <div class="sub">{sub}</div></div>
 <div class="idbox"><div class="l">JOB CARD NO.</div><div class="v">JC-______</div></div>
</div>'''

# ---------------------------------------------------------------- PAGE 1
g1 = '<div class="grid" style="grid-template-columns:1fr 1fr 1fr 1fr">' + ''.join([
    F('Date raised'), F('Time raised'), F('Solid J. ticket / WO no.'), F('Requested by', cls='nr'),
    F('Client', 2), F('Site / building', 2, 'nr'),
    F('Location / floor / room', 2), F('Asset / equipment', 1), F('Asset tag no.', cls='nr'),
    CK('Job type', ['Preventive', 'Corrective', 'Emergency', 'Inspection', 'Installation', 'Other: ________'], 3), CK('Service line', ['MEP', 'Civil', 'HVAC', 'Electrical', 'Plumbing', 'Soft services'], 1, 'nr'),
    CK('Priority', ['Critical', 'High', 'Medium', 'Low'], 2, 'nb'), F('Requester contact (phone / email)', 2, 'nr nb'),
]) + '</div>'
g2 = '<div class="grid" style="grid-template-columns:1fr 1fr 1fr 1fr">' + ''.join([
    F('Assigned technician(s)', 2), F('Trade', 1), F('Supervisor', 1, 'nr'),
    F('Scheduled date', 1, 'nb'), F('Scheduled time', 1, 'nb'), F('Target completion (SLA)', 1, 'nb'), F('Assigned by', 1, 'nr nb'),
]) + '</div>'
g3 = '<div class="grid" style="grid-template-columns:1fr 1fr">' + ''.join([
    CK('PPE used', ['Helmet', 'Safety boots', 'Gloves', 'Goggles', 'Ear protection', 'Harness', 'Reflective vest', 'Mask']),
    CK('Before starting', ['Risk assessment done', 'Area barricaded', 'Client informed', 'Tools inspected'], cls='nr'),
    CK('Permit to work', ['Not required', 'Hot work', 'Work at height', 'Electrical', 'Confined space'], cls='nb'),
    '<div class="f nr nb"><div class="lb">Isolation / lock-out tag-out (LOTO)</div><div class="ck"><span>Not required</span><span>Done, LOTO no.: ________</span><span>Permit no.: ________</span></div></div>',
]) + '</div>'
p1 = f'''<section class="page">{header('Maintenance and service job record. Complete in block capitals; one card per job.')}
{SEC(1, 'Job details', g1)}
{SEC(2, 'Fault reported / work requested', LINES(4), 'As reported by the requester')}
{SEC(3, 'Assignment', g2)}
{SEC(4, 'Health and safety', g3, 'Tick all that apply')}
{SEC(5, 'Work carried out', LINES(6), 'What was done, readings taken, tests performed')}
{foot(1)}</section>'''

# ---------------------------------------------------------------- PAGE 2
mat = '<table><thead><tr><th style="width:8mm">No.</th><th>Material / spare part</th><th style="width:28mm">Part / store no.</th><th style="width:14mm">Qty</th><th style="width:14mm">Unit</th><th style="width:34mm">Source</th></tr></thead><tbody>' + \
    ''.join(f'<tr><td style="color:#9A9DA1">{i}</td><td></td><td></td><td></td><td></td><td>Store / Client / Purchased</td></tr>' for i in range(1, 7)) + '</tbody></table>'
lab = '<table><thead><tr><th style="width:8mm">No.</th><th>Name</th><th style="width:30mm">Trade</th><th style="width:22mm">Start</th><th style="width:22mm">Finish</th><th style="width:20mm">Hours</th></tr></thead><tbody>' + \
    ''.join(f'<tr><td style="color:#9A9DA1">{i}</td><td></td><td></td><td></td><td></td><td></td></tr>' for i in range(1, 4)) + \
    '<tr><td></td><td style="color:#333;font-weight:700">Total labour hours</td><td></td><td></td><td></td><td></td></tr></tbody></table>'
g6 = '<div class="grid" style="grid-template-columns:1fr 1fr 1fr 1fr">' + ''.join([
    F('Arrival on site'), F('Work started'), F('Work completed'), F('Downtime (hours)', cls='nr nb'),
]) + '</div>'
g7 = '<div class="grid" style="grid-template-columns:1fr 1fr">' + ''.join([
    CK('Job status', ['Completed', 'Partially completed', 'Awaiting parts', 'Follow-up needed', 'Referred to specialist'], 2),
    '<div class="f nb"><div class="lb">Root cause (if found)</div>' + LINES(2).replace('class="lines"', 'class="lines" style="padding:0"') + '</div>',
    '<div class="f nr nb"><div class="lb">Recommendations / follow-up action</div>' + LINES(2).replace('class="lines"', 'class="lines" style="padding:0"') + '</div>',
]) + '</div>'
def sp(role):
    return f'<div class="p"><div class="r">{role}</div><div class="row">Name</div><div class="row">Signature</div><div class="row">Date and time</div></div>'
sig = f'<div class="sig">{sp("Technician")}{sp("Supervisor")}{sp("Client representative")}</div>'
sat = f'''<div class="grid" style="grid-template-columns:auto 1fr;border-top:.8pt solid #E6E7E8">
 <div class="f nb" style="padding-bottom:1.6mm"><div class="lb">Client satisfaction</div><div class="stars" style="margin-top:1.4mm">{"".join(f"<b>{i}</b>" for i in range(1, 6))}<span style="font-size:7pt;color:#6B6E73;margin-left:1mm">1 Poor · 5 Excellent</span></div></div>
 <div class="f nr nb"><div class="lb">Client comments</div>{LINES(1).replace('class="lines"', 'class="lines" style="padding:0"')}</div></div>'''
office = '<div class="grid" style="grid-template-columns:1fr 1fr 1fr">' + ''.join([
    CK('Closed in Solid J.', ['Yes', 'No']), F('Closed by'), F('Date closed', cls='nr'),
]) + '</div>'
p2 = f'''<section class="page">
<div class="top"></div>
<div class="head" style="padding-top:8mm;align-items:center">
 <div style="display:flex;align-items:center;gap:4mm"><img src="{A}/icon_color.png" style="height:8mm"><div style="font:700 13pt Poppins;color:#004589">Job card <span style="font:400 9pt Roboto;color:#6B6E73;margin-left:2mm">continued</span></div></div>
 <div class="idbox" style="width:62mm"><div class="l">JOB CARD NO.</div><div class="v" style="height:7.5mm">JC-______</div></div></div>
{SEC(6, 'Materials and spare parts used', mat)}
{SEC(7, 'Labour and time', g6 + lab)}
{SEC(8, 'Job status and findings', g7)}
{SEC(9, 'Sign-off', sig + sat)}
{SEC(10, 'Office use only', office)}
<div class="note">Return the completed card to the supervisor within 24 hours of completing the job. The supervisor checks it and closes the ticket in Solid J..</div>
{foot(2)}</section>'''

html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{p1}{p2}</body></html>'
open(f'{B}/job_card.html', 'w').write(html)
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(f'file://{B}/job_card.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        await pg.pdf(path='/mnt/user-data/outputs/KUSOYA_Job-Card_KSY-FRM-JC-001.pdf', format='A4', print_background=True)
        await b.close()
asyncio.run(main()); print('ok')
