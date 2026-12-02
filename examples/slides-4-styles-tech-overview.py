"""Kusoya Tech overview in four design styles (same content): Corporate, Bold, Minimal, Technical.
Subsidiary deck rules (Presentation Prompt §2.2b): neutrals + Teal only; KUSOYA Blue/Orange only inside the logo."""
import asyncio
src = open('/home/claude/kusoya/sub_decks.py').read()
exec(src[:src.index("asyncio.run(render(deck(SS)")])   # helpers, deck(), TECH, render()

C, TINT, BLK, MUT, LG = '#00A9B7', '#E5F6F8', '#000000', '#6B6E73', '#E6E7E8'
T = TECH
NAME = 'Kusoya Tech'
STEPS = [('database', 'Capture', 'Service requests, assets and readings collected in one system.'),
         ('activity', 'Monitor', 'Assets, services and SLAs tracked in real time.'),
         ('wrench', 'Act', 'Work orders scheduled, assigned and escalated automatically.'),
         ('chart-column', 'Report', 'Dashboards and management reports for every level.')]
MODS = [('headset', 'Helpdesk management', 'Ticket routing, SLA monitoring and automated escalation.', ['AI-powered ticket routing and prioritisation', 'Real-time resolution tracking and SLA monitoring', 'Automated escalation and notifications']),
        ('boxes', 'Asset management', 'Full asset lifecycle, history and replacement planning.', ['Complete asset lifecycle management', 'IoT sensor integration for real-time monitoring', 'Asset optimisation and replacement planning']),
        ('calendar-check', 'Preventive maintenance', 'Automated scheduling, budgets and compliance.', ['Automated scheduling with predictive algorithms', 'Real-time budget tracking and cost control', 'Compliance monitoring and reporting']),
        ('file-signature', 'Contract management', 'Contract lifecycle, compliance and renewals.', ['End-to-end contract lifecycle management', 'Automated compliance monitoring', 'Renewal management and cost analysis']),
        ('zap', 'Energy management', 'Real-time consumption monitoring and cost analysis.', ['Real-time consumption monitoring', 'AI-driven optimisation recommendations', 'Cost analysis and sustainability reporting']),
        ('chart-column', 'Analytics and reporting', 'Executive dashboards, KPIs and audit reporting.', ['Customisable executive dashboards', 'KPI tracking and benchmarking', 'Compliance and audit reporting'])]
CONTACTS = [('phone', '+254 757 739 603'), ('mail', 'info@kusoya.com'), ('globe', 'www.kusoya.com'), ('at-sign', '@kusoya_limited'), ('map-pin', '2129 Office Suites, Westlands, Nairobi')]
WHO = T['who_text']


def ul(dash=C, line=BLK, w=28, h=5, g=10, lw=None):
    return f'<div class="ul" style="gap:{g}px"><i style="background:{dash};width:{w}px;height:{h}px"></i><b style="background:{line};width:{lw or round(w*7.9)}px;height:{h}px"></b></div>'

def foot(n, style, color=MUT, left=112):
    return (f'<div class="footer" style="left:{left}px;color:{color}"><span>{NAME}&nbsp;&nbsp;|&nbsp;&nbsp;Solutions overview ({style})</span>'
            f'<span>Kusoya Tech&nbsp;&nbsp;&nbsp;<b class="pg">{n:02d}</b></span></div>')

def lockup(h=60, variant='white', text='#fff', sep='rgba(255,255,255,.6)'):
    return (f'<div style="display:flex;align-items:center;gap:22px">{logo_h(h, variant)}'
            f'<span style="width:2px;height:{h*0.8:.0f}px;background:{sep}"></span>'
            f'<span style="font-family:Roboto;font-size:{h*0.52:.0f}px;color:{text};white-space:nowrap">Tech</span></div>')

def contacts(color, icolor, size=17):
    return ''.join(f'<span style="display:inline-flex;align-items:center;gap:10px">{ic(n, 20, icolor)}{v}</span>' for n, v in CONTACTS)

def grad(c=C, start=36, end=76, angle=90):
    stops = [(0, 'FF'), (start, 'FF')]
    eas = ['F5', 'E0', 'B8', '85', '52', '26', '0A', '00']
    for k, a in enumerate(eas):
        stops.append((start + (end - start) * (k + 1) / len(eas), a))
    return f'linear-gradient({angle}deg,' + ','.join(f'{c}{a} {p:.0f}%' for p, a in stops) + ')'


# =================================================================== BOLD
def bold():
    S = []
    S.append(f'''<section class="slide" style="background:#000">
 <div class="abs" style="inset:0;background:url({IMG}/g_tech.jpg) 50% 30%/cover no-repeat"></div>
 <div class="abs" style="inset:0;background:{grad(C, 30, 72, 0)}"></div>
 <div class="abs" style="left:112px;top:88px">{lockup(60)}</div>
 <div class="abs" style="left:112px;bottom:96px;width:1500px">
  <div style="font-weight:500;font-size:24px;color:#000">Solutions overview</div>
  <div class="display white" style="font-size:150px;line-height:150px;letter-spacing:-4px;margin-top:12px">Digital and technology</div>
  {ul('#fff', 'rgba(255,255,255,.55)', 44, 8, 16)}
  <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:30px">
   <div style="font-family:Poppins;font-weight:600;font-size:44px;line-height:52px;color:#fff">From data to decisions.</div>
   <div style="font-size:20px;color:#000">October 2026</div></div></div>
</section>''')
    pills = ''.join(f'<span style="display:inline-flex;align-items:center;gap:12px;background:#000;color:#fff;border-radius:40px;padding:14px 26px;font-family:Poppins;font-weight:600;font-size:21px">{ic(i, 26, C)}{t}</span>' for i, t in T['pillars'])
    S.append(f'''<section class="slide">
 <div class="abs" style="left:0;top:0;width:1000px;height:1080px;background:{C};overflow:hidden">
  <img class="abs" src="{A}/pattern_white.png" style="left:520px;top:620px;width:700px;opacity:.2"></div>
 <div class="abs" style="left:112px;top:110px;width:800px">
  <div style="font-family:Poppins;font-weight:700;font-size:72px;line-height:80px;color:#fff">Who we are</div>{ul('#fff', 'rgba(255,255,255,.55)')}
  <div style="font-family:Poppins;font-weight:600;font-size:44px;line-height:56px;color:#fff;margin-top:44px">One clear view of performance, on every device.</div>
  <div style="font-size:24px;line-height:36px;color:#000;margin-top:32px">{WHO}</div>
  <div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:40px">{pills}</div></div>
 <div class="abs" style="left:1000px;top:0;width:920px;height:1080px;background:#000;overflow:hidden">
  <img class="abs" src="{A}/pattern_white.png" style="left:420px;top:-200px;width:700px;opacity:.1">
  <img class="abs" src="{IMG}/ifms-mockup-tablet.png" style="left:110px;top:200px;height:640px">
  <img class="abs" src="{IMG}/ifms-mockup-phone.png" style="left:560px;top:330px;height:540px"></div>
 {foot(2, 'Bold', '#000')}</section>''')
    tiles = ''
    for k, (i, t, d, _) in enumerate(MODS):
        x = 112 + (k % 3) * 576; y = 330 + (k // 3) * 330
        tiles += f'''<div class="abs" style="left:{x}px;top:{y}px;width:544px;height:298px;border-radius:28px;background:#141414;padding:36px 40px;overflow:hidden">
  <div style="display:flex;justify-content:space-between;align-items:flex-start"><div style="font-family:Poppins;font-weight:700;font-size:64px;line-height:64px;color:{C}">{k+1:02d}</div>{ic(i, 44, '#fff')}</div>
  <div style="font-family:Poppins;font-weight:600;font-size:30px;line-height:38px;color:#fff;margin-top:34px">{t}</div>
  <div style="font-size:20px;line-height:29px;color:#C9CBCE;margin-top:8px">{d}</div></div>'''
    S.append(f'''<section class="slide" style="background:#000">
 <div class="abs" style="left:112px;top:88px"><h1 style="color:#fff;font-size:64px;line-height:72px">Solid J. modules</h1>{ul(C, '#fff')}
  <div class="sub" style="color:#C9CBCE">Our Integrated Facilities Management System.</div></div>
 {tiles}{foot(3, 'Bold', '#9A9DA1')}</section>''')
    cols = ''
    for k, (i, t, d) in enumerate(STEPS):
        x = 112 + k * 432
        cols += f'''<div class="abs" style="left:{x}px;top:330px;width:400px">
  <div style="font-family:Poppins;font-weight:700;font-size:200px;line-height:180px;color:#fff;letter-spacing:-6px">{k+1}</div>
  <div style="height:5px;width:100%;background:#000;margin-top:30px"></div>
  <div style="display:flex;align-items:center;gap:14px;margin-top:30px">{ic(i, 40, '#000')}<div style="font-family:Poppins;font-weight:700;font-size:44px;line-height:52px;color:#000">{t}</div></div>
  <div style="font-size:23px;line-height:34px;color:#000;margin-top:14px;width:360px">{d}</div></div>'''
    S.append(f'''<section class="slide" style="background:{C}">
 <img class="abs" src="{A}/pattern_white.png" style="right:-180px;bottom:-260px;width:800px;opacity:.18">
 <div class="abs" style="left:112px;top:88px"><h1 style="color:#fff;font-size:64px;line-height:72px">From data to decisions</h1>{ul('#fff', 'rgba(255,255,255,.55)')}</div>
 {cols}
 <div class="abs" style="left:112px;top:900px;font-family:Poppins;font-weight:600;font-size:36px;color:#fff">Greater visibility, faster decisions, stronger accountability.</div>
 {foot(4, 'Bold', '#000')}</section>''')
    S.append(f'''<section class="slide" style="background:#000;color:#fff">
 <div class="abs" style="inset:0;background:url({IMG}/g_tech.jpg) 50% 30%/cover no-repeat;opacity:.35"></div>
 <div class="abs" style="inset:0;background:linear-gradient(90deg,#000 0%,#000 30%,#000000B0 60%,#00000040 100%)"></div>
 <div class="abs" style="left:112px;top:0;height:1080px;display:flex;align-items:center"><div>
  <div class="display white" style="font-size:260px;line-height:240px;letter-spacing:-8px">Thank you.</div>
  <div style="margin-top:44px">{ul(C, '#fff', 44, 8, 16)}</div>
  <div style="margin-top:36px;font-family:Poppins;font-weight:600;font-size:40px;color:{C}">From data to decisions.</div></div></div>
 <div class="abs" style="left:112px;right:112px;bottom:72px;padding-top:22px;border-top:1.5px solid rgba(255,255,255,.3);display:flex;flex-wrap:wrap;gap:12px 36px;font-size:17px;color:#fff">{contacts('#fff', C)}</div>
</section>''')
    return S


# =================================================================== MINIMAL
def minimal():
    S = []
    S.append(f'''<section class="slide">
 <div class="abs" style="left:0;top:0;width:16px;height:1080px;background:{C}"></div>
 <div class="abs" style="left:112px;top:88px">{lockup(52, 'color', '#000', '#C9CBCE')}</div>
 <div class="abs" style="left:112px;top:380px;width:1300px">
  <div style="font-size:22px;color:{MUT}">Solutions overview</div>
  <div style="font-family:Poppins;font-weight:600;font-size:104px;line-height:112px;color:#000;letter-spacing:-2px;margin-top:20px">Digital and technology</div>
  {ul(C, '#000', 28, 5, 10)}
  <div style="font-size:30px;line-height:40px;color:#333;margin-top:30px">From data to decisions.</div></div>
 <div class="abs" style="left:112px;bottom:72px;font-size:18px;color:{MUT}">October 2026</div>
 <div class="abs" style="right:112px;bottom:72px;font-size:18px;color:{MUT}">www.kusoya.com</div>
</section>''')
    S.append(f'''<section class="slide">
 <div class="abs" style="left:112px;top:88px"><div class="lbl" style="font-size:18px">Who we are</div></div>
 <div class="abs" style="left:112px;top:260px;width:1000px">
  <div style="font-family:Poppins;font-weight:600;font-size:56px;line-height:68px;color:#000;letter-spacing:-1px">One clear view of performance, on every device.</div>
  {ul(C, '#000')}
  <div style="font-size:24px;line-height:38px;color:#333;margin-top:40px;width:900px">{WHO}</div>
  <div style="display:flex;gap:48px;margin-top:56px">{''.join(f'<div style="font-size:20px;color:#000;border-top:2px solid {C};padding-top:14px;width:240px">{t}</div>' for _, t in T['pillars'])}</div></div>
 <div class="abs" style="left:1288px;top:260px;width:520px;height:640px;border-radius:28px;background:#F2F3F4;display:flex;align-items:center;justify-content:center">
  <img src="{IMG}/ifms-mockup-phone.png" style="height:560px"></div>
 {foot(2, 'Minimal')}</section>''')
    rows = ''
    for k, (i, t, d, _) in enumerate(MODS):
        col, row = k % 2, k // 2
        x = 112 + col * 864; y = 330 + row * 196
        rows += f'''<div class="abs" style="left:{x}px;top:{y}px;width:832px;border-top:1.5px solid {LG};padding-top:30px;display:flex;gap:36px">
  <div style="font-family:Poppins;font-weight:500;font-size:22px;color:{C};width:40px">{k+1:02d}</div>
  <div><div style="font-family:Poppins;font-weight:600;font-size:28px;line-height:36px;color:#000">{t}</div>
  <div style="font-size:21px;line-height:31px;color:#333;margin-top:8px">{d}</div></div></div>'''
    S.append(f'''<section class="slide">
 <div class="titlezone"><h1 style="color:#000;font-weight:600">Solid J. modules</h1>{ul(C, '#000')}<div class="sub" style="font-weight:500;color:{MUT}">Our Integrated Facilities Management System.</div></div>
 {rows}{foot(3, 'Minimal')}</section>''')
    pts = ''
    for k, (i, t, d) in enumerate(STEPS):
        x = 112 + k * 432
        pts += f'''<div class="abs" style="left:{x}px;top:470px;width:380px">
  <div style="width:22px;height:22px;border-radius:50%;background:{C if k == 3 else '#fff'};border:3px solid {C}"></div>
  <div style="font-family:Poppins;font-weight:600;font-size:34px;color:#000;margin-top:40px">{t}</div>
  <div style="font-size:22px;line-height:34px;color:#333;margin-top:12px">{d}</div></div>'''
    S.append(f'''<section class="slide">
 <div class="titlezone"><h1 style="color:#000;font-weight:600">From data to decisions</h1>{ul(C, '#000')}<div class="sub" style="font-weight:500;color:{MUT}">How Solid J. turns site activity into action.</div></div>
 <div class="abs" style="left:122px;top:482px;width:1320px;height:2px;background:{LG}"></div>
 {pts}
 <div class="abs" style="left:112px;top:820px;font-family:Poppins;font-weight:500;font-size:30px;color:#000">Greater visibility, faster decisions, stronger accountability.</div>
 {foot(4, 'Minimal')}</section>''')
    S.append(f'''<section class="slide">
 <div class="abs" style="left:0;top:0;width:16px;height:1080px;background:{C}"></div>
 <div class="abs" style="left:112px;top:0;height:1080px;display:flex;align-items:center"><div>
  <div style="font-family:Poppins;font-weight:600;font-size:200px;line-height:200px;color:#000;letter-spacing:-6px">Thank you.</div>
  <div style="margin-top:40px">{ul(C, '#000', 36, 6, 12)}</div>
  <div style="margin-top:32px;font-size:28px;color:#333">Kusoya Tech – From data to decisions.</div></div></div>
 <div class="abs" style="left:112px;right:112px;bottom:72px;padding-top:22px;border-top:1.5px solid {LG};display:flex;flex-wrap:wrap;gap:12px 36px;font-size:17px;color:#333">{contacts('#333', C)}</div>
 <div class="abs" style="right:112px;top:88px">{logo_h(44, 'color')}</div>
</section>''')
    return S


# =================================================================== TECHNICAL
GRID = "background-color:#000;background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:48px 48px"
MONO = "font-family:'DejaVu Sans Mono',Menlo,monospace"

def technical():
    S = []
    S.append(f'''<section class="slide" style="{GRID}">
 <div class="abs" style="left:112px;top:88px">{lockup(56)}</div>
 <div class="abs" style="left:112px;top:330px;width:860px">
  <div style="{MONO};font-size:20px;color:{C};letter-spacing:1px">// Solutions overview</div>
  <div class="display white" style="font-size:96px;line-height:104px;margin-top:20px">Digital and technology</div>
  {ul(C, '#fff')}
  <div style="font-family:Poppins;font-weight:600;font-size:36px;color:#fff;margin-top:30px">From data to decisions.</div>
  <div style="{MONO};font-size:18px;color:#9A9DA1;margin-top:60px">Helpdesk · Assets · Maintenance · Contracts · Energy · Analytics</div></div>
 <div class="abs" style="left:1010px;top:250px;width:860px;height:560px;border:1.5px solid rgba(0,169,183,.6);border-radius:20px;background:rgba(0,169,183,.08)"></div>
 <img class="abs" src="{IMG}/ifms-mockup.png" style="left:1040px;top:290px;width:800px">
 <div class="abs" style="left:112px;bottom:72px;{MONO};font-size:18px;color:#9A9DA1">October 2026</div>
</section>''')
    def box(x, y, w, h, t, sub, fill='#fff', bd=LG, tc='#000'):
        return f'<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:2px solid {bd};border-radius:16px;background:{fill};padding:18px 22px"><div style="font-family:Poppins;font-weight:600;font-size:22px;color:{tc}">{t}</div><div style="font-size:16px;line-height:22px;color:{"#fff" if tc=="#fff" else "#333"};margin-top:6px">{sub}</div></div>'
    diag = (box(1080, 300, 300, 110, 'Site activity', 'Requests, assets, readings') +
            box(1460, 300, 330, 110, 'Users', 'Web, tablet and mobile') +
            f'<div class="abs" style="left:1228px;top:410px;width:3px;height:70px;background:{C}"></div><div class="abs" style="left:1623px;top:410px;width:3px;height:70px;background:{C}"></div>' +
            f'<div class="abs" style="left:1080px;top:480px;width:710px;height:200px;border-radius:16px;background:{C};padding:24px 28px"><div style="font-family:Poppins;font-weight:700;font-size:36px;color:#fff">Solid J. platform</div><div style="font-size:18px;color:#000;margin-top:8px">Digital workflows · Operational monitoring · Data management</div></div>' +
            f'<div class="abs" style="left:1433px;top:680px;width:3px;height:70px;background:{C}"></div>' +
            box(1080, 750, 710, 110, 'Dashboards and reporting', 'Management reports, KPIs and data-driven decisions', '#000', '#000', '#fff'))
    S.append(f'''<section class="slide">
 <div class="titlezone" style="width:880px"><h1 style="color:#000">Who we are</h1>{ul(C, '#000')}<div class="sub">Technology for facilities and operations.</div></div>
 <div class="abs" style="left:112px;top:300px;width:860px">
  <div style="font-size:24px;line-height:36px;color:#333">{WHO}</div>
  <div style="margin-top:36px;border:1.5px solid {LG};border-radius:16px;overflow:hidden">
  {''.join(f'<div style="display:flex;align-items:center;gap:18px;padding:18px 24px;{"border-top:1.5px solid "+LG+";" if k else ""}"><span style="{MONO};font-size:16px;color:{C}">0{k+1}</span>{ic(i, 28, "#000")}<span style="font-family:Poppins;font-weight:600;font-size:22px;color:#000">{t}</span></div>' for k, (i, t) in enumerate(T['pillars']))}</div></div>
 <div class="abs" style="left:1040px;top:260px;width:790px;height:640px;border-radius:24px;background:#F2F3F4"></div>
 <div class="abs" style="left:1080px;top:270px;{MONO};font-size:15px;color:{MUT}">fig. 1 – how Kusoya Tech fits together</div>
 {diag}{foot(2, 'Technical')}</section>''')
    hdr = f'<div style="display:grid;grid-template-columns:70px 380px 1fr;background:#000;color:#fff;font-family:Poppins;font-weight:600;font-size:19px;padding:16px 24px;border-radius:14px 14px 0 0"><span>#</span><span>Module</span><span>Key capabilities</span></div>'
    body = ''.join(f'''<div style="display:grid;grid-template-columns:70px 380px 1fr;align-items:center;padding:14px 24px;border-bottom:1.5px solid {LG};background:{"#F7F8F8" if k % 2 else "#fff"}">
  <span style="{MONO};font-size:18px;color:{C}">{k+1:02d}</span>
  <span style="display:flex;align-items:center;gap:14px">{ic(i, 28, '#000')}<span style="font-family:Poppins;font-weight:600;font-size:22px;color:#000">{t}</span></span>
  <span style="display:flex;gap:10px;flex-wrap:wrap">{''.join(f'<span style="font-size:16px;line-height:20px;background:{TINT};border-radius:8px;padding:6px 10px;color:#000">{b}</span>' for b in bl)}</span></div>''' for k, (i, t, d, bl) in enumerate(MODS))
    S.append(f'''<section class="slide">
 <div class="titlezone"><h1 style="color:#000">Solid J. modules</h1>{ul(C, '#000')}<div class="sub">Our Integrated Facilities Management System: six modules, one platform.</div></div>
 <div class="abs" style="left:112px;top:290px;width:1696px;border-left:6px solid {C};border-radius:14px;overflow:hidden">{hdr}{body}</div>
 {foot(3, 'Technical')}</section>''')
    flow = ''
    for k, (i, t, d) in enumerate(STEPS):
        x = 112 + k * 432
        flow += f'''<div class="abs" style="left:{x}px;top:300px;width:384px;height:250px;border:2px solid {C if k in (0, 3) else LG};border-radius:18px;background:#fff;padding:24px 26px">
  <div style="display:flex;justify-content:space-between;align-items:center"><span style="{MONO};font-size:16px;color:{C}">step_0{k+1}</span>{ic(i, 32, '#000')}</div>
  <div style="font-family:Poppins;font-weight:700;font-size:32px;color:#000;margin-top:16px">{t}</div>
  <div style="font-size:19px;line-height:28px;color:#333;margin-top:8px">{d}</div></div>'''
        if k < 3:
            flow += f'<div class="abs" style="left:{x+390}px;top:410px;width:38px;height:30px;display:flex;align-items:center;justify-content:center">{ic("arrow-right", 30, C)}</div>'
    S.append(f'''<section class="slide">
 <div class="titlezone"><h1 style="color:#000">From data to decisions</h1>{ul(C, '#000')}<div class="sub">How Solid J. turns site activity into action.</div></div>
 {flow}
 <div class="abs" style="left:112px;top:590px;width:1060px;height:374px;border-radius:20px;background:#F2F3F4;overflow:hidden;display:flex;align-items:center;justify-content:center"><img src="{IMG}/maint3.png" style="height:340px"></div>
 <div class="abs" style="left:1204px;top:590px;width:604px;height:374px;border-radius:20px;{GRID};padding:40px 44px">
  <div style="{MONO};font-size:16px;color:{C}">// outcome</div>
  <div style="font-family:Poppins;font-weight:600;font-size:36px;line-height:46px;color:#fff;margin-top:16px">Greater visibility, faster decisions, stronger accountability.</div></div>
 {foot(4, 'Technical')}</section>''')
    S.append(f'''<section class="slide" style="{GRID}">
 <div class="abs" style="left:112px;top:0;height:1080px;display:flex;align-items:center"><div>
  <div style="{MONO};font-size:22px;color:{C}">// end of presentation</div>
  <div class="display white" style="font-size:220px;line-height:220px;letter-spacing:-6px;margin-top:16px">Thank you.</div>
  <div style="margin-top:40px">{ul(C, '#fff', 44, 8, 16)}</div>
  <div style="margin-top:32px;font-family:Poppins;font-weight:600;font-size:36px;color:#fff">Kusoya Tech – From data to decisions.</div></div></div>
 <div class="abs" style="right:112px;top:88px">{lockup(48)}</div>
 <div class="abs" style="left:112px;right:112px;bottom:72px;padding-top:22px;border-top:1.5px solid rgba(255,255,255,.25);display:flex;flex-wrap:wrap;gap:12px 36px;font-size:17px;color:#fff">{contacts('#fff', C)}</div>
</section>''')
    return S


O = '/mnt/user-data/outputs/KUSOYA_Tech_Overview_Style-'
asyncio.run(render(deck(TECH), O + '1-Corporate.pdf', 'prev_t1'))
asyncio.run(render(bold(), O + '2-Bold.pdf', 'prev_t2'))
asyncio.run(render(minimal(), O + '3-Minimal.pdf', 'prev_t3'))
asyncio.run(render(technical(), O + '4-Technical.pdf', 'prev_t4'))
print('ok')
