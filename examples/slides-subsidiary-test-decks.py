"""Two 5-slide subsidiary test decks built to the KUSOYA Presentation Prompt v3.1 (§2.2b):
only the KUSOYA neutrals plus the subsidiary colour; no KUSOYA Blue or Orange outside the logo."""
import os, asyncio
src = open('/home/claude/kusoya/deck.py').read()
exec(src[:src.index('def kenya_svg')])          # helpers (ic, photo, bullets, ...) and base css

NEU_TEXT, MUTED, LG, LG2 = '#333333', '#6B6E73', '#E6E7E8', '#F2F3F4'
CONTACTS = [('phone', '+254 757 739 603'), ('mail', 'info@kusoya.com'), ('globe', 'www.kusoya.com'),
            ('at-sign', '@kusoya_limited'), ('map-pin', '2129 Office Suites, Westlands, Nairobi')]


def deck(T):
    C, TINT, TITLE = T['c'], T['tint'], T['title_c']
    name, short = T['name'], T['short']

    def ul(on_colour=False, big=False):
        w, h, g = (44, 8, 16) if big else (28, 5, 10)
        if on_colour:   # on the subsidiary colour: white dash, softer white line
            return f'<div class="ul" style="gap:{g}px"><i style="background:#fff;width:{w}px;height:{h}px"></i><b style="background:rgba(255,255,255,.55);width:{w*7.9:.0f}px;height:{h}px"></b></div>'
        return f'<div class="ul" style="gap:{g}px"><i style="background:{C};width:{w}px;height:{h}px"></i><b style="background:#000;width:{w*7.9:.0f}px;height:{h}px"></b></div>'

    def ttl(t, sub=None, width=1696):
        s = f'<div class="sub">{sub}</div>' if sub else ''
        return f'<div class="titlezone" style="width:{width}px"><h1 style="color:{TITLE}">{t}</h1>{ul()}{s}</div>'

    def foot(n, left=112):
        return (f'<div class="footer" style="left:{left}px"><span>{name}&nbsp;&nbsp;|&nbsp;&nbsp;{T["deck_title"]}</span>'
                f'<span>{T["section"]}&nbsp;&nbsp;&nbsp;<b class="pg">{n:02d}</b></span></div>')

    def lockup(h=60):
        return (f'<div style="display:flex;align-items:center;gap:22px">{logo_h(h, "white")}'
                f'<span style="width:2px;height:{h*0.8:.0f}px;background:rgba(255,255,255,.6)"></span>'
                f'<span style="font-family:Roboto;font-weight:400;font-size:{h*0.52:.0f}px;color:#fff;white-space:nowrap">{short}</span></div>')

    S = []
    # 1 COVER --------------------------------------------------------------
    S.append(f'''<section class="slide" style="background:{C}">
 <div class="abs" style="left:760px;top:0;right:0;bottom:0;background:url({IMG}/{T["cover_img"]}) {T["cover_pos"]}/cover no-repeat"></div>
 <div class="abs" style="left:760px;top:0;width:520px;bottom:0;background:linear-gradient(90deg,{C} 0%,{C}00 100%)"></div>
 <div class="abs" style="left:0;top:0;width:900px;bottom:0;background:{C};clip-path:polygon(0 0,100% 0,84% 100%,0 100%)"></div>
 <img class="abs" src="{A}/pattern_white.png" style="left:-120px;top:640px;width:620px;opacity:.22">
 <div class="abs" style="left:112px;top:88px">{lockup(60)}</div>
 <div class="abs" style="left:112px;top:330px;width:720px;color:#fff">
   <div style="font-weight:500;font-size:24px;opacity:.9">{T["deck_title"]}</div>
   <div class="display white" style="font-size:88px;line-height:96px;margin-top:16px">{T["cover_title"]}</div>
   {ul(True)}
   <div style="margin-top:30px;font-family:Poppins;font-weight:600;font-size:36px;line-height:46px">{T["tagline"]}</div>
 </div>
 <div class="abs" style="left:112px;bottom:72px;font-size:20px;color:rgba(255,255,255,.9)">October 2026</div>
</section>''')

    # 2 WHO WE ARE ---------------------------------------------------------
    pill = ''.join(f'''<div style="flex:1;background:{TINT};border-radius:20px;padding:22px 22px">
      {ic(i, 34, '#000')}<div style="font-family:Poppins;font-weight:600;font-size:21px;line-height:28px;color:#000;margin-top:12px">{t}</div></div>''' for i, t in T['pillars'])
    S.append(f'''<section class="slide">
 <div class="abs" style="left:112px;top:88px;width:860px"><h1 class="xl" style="color:{TITLE}">Who we are</h1>{ul()}
  <div class="sub">{T["who_sub"]}</div>
  <div class="lead" style="margin-top:28px">{T["who_text"]}</div>
  <div style="display:flex;gap:20px;margin-top:36px">{pill}</div>
  <div style="margin-top:40px;font-family:Poppins;font-weight:600;font-size:30px;line-height:40px;color:{TITLE}">{T["who_quote"]}</div></div>
 {T["who_visual"]}
 {foot(2)}</section>''')

    # 3 SERVICES / MODULES (card grid 3x2) ----------------------------------
    cards = ''
    for k, (i, t, d) in enumerate(T['cards']):
        x = 112 + (k % 3) * 576; y = 300 + (k // 3) * 340
        cards += f'''<div class="abs" style="left:{x}px;top:{y}px;width:544px;height:308px;border:1.5px solid {LG};border-radius:24px;overflow:hidden;background:#fff">
  <div style="height:8px;background:{C}"></div><div style="padding:32px 36px">
  <div class="tile" style="width:64px;height:64px;border-radius:16px;background:{TINT}">{ic(i, 34, '#000')}</div>
  <div class="h3" style="color:#000;margin-top:22px;font-size:26px">{t}</div>
  <div style="font-size:19px;line-height:28px;margin-top:8px">{d}</div></div></div>'''
    S.append(f'<section class="slide">{ttl(T["cards_title"], T["cards_sub"])}{cards}{foot(3)}</section>')

    # 4 IN ACTION / HOW IT WORKS -------------------------------------------
    S.append(f'<section class="slide">{ttl(T["s4_title"], T["s4_sub"])}{T["s4_body"](C, TINT)}{foot(4)}</section>')

    # 5 THANK YOU ------------------------------------------------------------
    cl = ''.join(f'<span style="display:inline-flex;align-items:center;gap:10px">{ic(n, 20, "#fff")}{v}</span>' for n, v in CONTACTS)
    S.append(f'''<section class="slide" style="background:{C};color:#fff">
 <img class="abs" src="{A}/pattern_white.png" style="right:-160px;top:-200px;width:900px;opacity:.16">
 <div class="abs" style="left:112px;top:0;height:1080px;display:flex;align-items:center"><div>
   <div class="display white" style="font-size:240px;line-height:230px;letter-spacing:-6px">Thank you.</div>
   <div style="margin-top:44px">{ul(True, True)}</div>
   <div style="margin-top:36px;font-family:Poppins;font-weight:600;font-size:36px;line-height:46px">{name} – {T["tagline"]}</div></div></div>
 <div class="abs" style="left:112px;right:112px;bottom:72px;padding-top:22px;border-top:1.5px solid rgba(255,255,255,.35);display:flex;flex-wrap:wrap;gap:12px 36px;font-size:17px;line-height:22px;color:#fff">{cl}</div>
</section>''')
    return S


# ============================================================ SUPPORT SERVICES
def ss_action(C, TINT):
    items = [('Pest management', 'PCPB-licensed pest control, fumigation and hygiene.', 'page_16-Pest.jpg', '70% 70%'),
             ('Landscaping', 'Grounds care and landscape maintenance.', 'page_16-landscaping.jpg', '50% 40%'),
             ('Waste management', 'Collection, segregation and safe disposal.', 'page_16-waste.jpg', '50% 40%'),
             ('Reception', 'Front-of-house and visitor management.', 'page_16-reception.jpg', '60% 40%')]
    out = ''
    for i, (t, d, s, pos) in enumerate(items):
        x = 112 + i * 432
        out += f'''<div class="abs" style="left:{x}px;top:300px;width:400px;height:664px;border:1.5px solid #E6E7E8;border-radius:28px;overflow:hidden;background:#fff">
 <div style="height:420px;background:#E6E7E8 url({IMG}/{s}) {pos}/cover no-repeat"></div>
 <div style="padding:26px 30px"><div style="display:flex;align-items:center;gap:12px"><span style="width:12px;height:12px;border-radius:3px;background:{C}"></span>
 <div class="h3" style="font-size:26px;color:#000">{t}</div></div><div style="font-size:19px;line-height:28px;margin-top:10px">{d}</div></div></div>'''
    return out

SS = dict(name='Kusoya Support Services', short='Support Services', c='#035135', tint='#E6EEEA', title_c='#035135',
          deck_title='Services overview', section='Support Services', cover_img='page_33-Cleaning_team.jpg', cover_pos='50% 40%',
          cover_title='Facilities and operations support', tagline='Supporting What Matters.',
          who_sub='Facilities and operations, delivered every day.',
          who_text='Kusoya Support Services delivers the day-to-day services that keep a facility running: cleaning and soft services, workplace and operational support, and security, food and technical services, under one integrated facilities management contract.',
          pillars=[('users', 'Trained, supervised personnel'), ('clipboard-check', 'Standardised SOPs and KPIs'), ('shield-check', 'Single point of accountability')],
          who_quote='Reliable services, delivered by people who are trained and accountable.',
          who_visual=f'''<div class="abs" style="left:1040px;top:88px;width:768px;height:600px;border-radius:40px;background:#E6E7E8 url({IMG}/page_15-1.jpg) 50% 45%/cover no-repeat"></div>
 <div class="abs" style="left:1340px;top:560px;width:468px;height:404px;border-radius:32px;border:10px solid #fff;background:#E6E7E8 url({IMG}/page_15-2.jpg) 50% 45%/cover no-repeat"></div>''',
          cards_title='What we deliver', cards_sub='Integrated facilities management and soft services.',
          cards=[('brush-cleaning', 'Cleaning services', 'Routine, deep and specialised cleaning of offices and sites.'),
                 ('bug', 'Pest management', 'PCPB-licensed pest control, fumigation and hygiene.'),
                 ('trees', 'Landscaping', 'Grounds care and landscape maintenance.'),
                 ('recycle', 'Waste management', 'Collection, segregation and safe disposal.'),
                 ('concierge-bell', 'Reception', 'Front-of-house and visitor management.'),
                 ('shield', 'Security, food and technical', 'Workplace and operational support services.')],
          s4_title='Support services in action', s4_sub='Our teams on site.', s4_body=ss_action)


# ============================================================ TECH
def tech_how(C, TINT):
    steps = [('database', 'Capture', 'Service requests, assets and readings collected in one system.'),
             ('activity', 'Monitor', 'Assets, services and SLAs tracked in real time.'),
             ('wrench', 'Act', 'Work orders scheduled, assigned and escalated automatically.'),
             ('chart-column', 'Report', 'Dashboards and management reports for every level.')]
    out = f'<div class="abs" style="left:112px;top:300px;width:1696px;height:420px;border-radius:32px;background:{TINT}"></div>'
    for i, (n, t, d) in enumerate(steps):
        x = 152 + i * 414
        out += f'''<div class="abs" style="left:{x}px;top:344px;width:370px">
  <div style="display:flex;align-items:center;gap:18px"><div style="width:72px;height:72px;border-radius:50%;background:{C};display:flex;align-items:center;justify-content:center;font-family:Poppins;font-weight:700;font-size:36px;color:#fff">{i+1}</div>
  {ic(n, 40, '#000')}</div>
  <div class="h3" style="font-size:30px;line-height:38px;color:#000;margin-top:26px">{t}</div>
  <div style="font-size:20px;line-height:30px;margin-top:10px">{d}</div></div>'''
        if i < 3:
            out += f'<div class="abs" style="left:{x+250}px;top:378px;width:130px;height:3px;background:{C}"></div>'
    out += f'''<div class="abs" style="left:112px;top:760px;width:1696px;height:204px;border-radius:32px;background:#000;overflow:hidden;display:flex;align-items:center;padding:0 56px;gap:40px">
  <img class="abs" src="{A}/pattern_white.png" style="right:-80px;top:-140px;width:520px;opacity:.16">
  <span style="width:40px;height:5px;background:{C};flex:none"></span>
  <div style="font-family:Poppins;font-weight:600;font-size:36px;line-height:46px;color:#fff;position:relative">Greater visibility, faster decisions, stronger accountability.</div></div>'''
    return out

TECH = dict(name='Kusoya Tech', short='Tech', c='#00A9B7', tint='#E5F6F8', title_c='#000000',
            deck_title='Solutions overview', section='Kusoya Tech', cover_img='g_tech.jpg', cover_pos='50% 50%',
            cover_title='Digital and technology', tagline='From data to decisions.',
            who_sub='Technology for facilities and operations.',
            who_text='Kusoya Tech builds and runs the digital side of facilities management: digital workflow solutions, operational monitoring, dashboards and reporting, data management and technology-enabled service management, with Solid J. at its core.',
            pillars=[('workflow', 'Digital workflows'), ('monitor-check', 'Operational monitoring'), ('chart-column', 'Dashboards and reporting')],
            who_quote='One clear view of performance, on every device.',
            who_visual=f'''<div class="abs" style="left:1040px;top:88px;width:768px;height:876px;border-radius:40px;background:#E5F6F8;overflow:hidden">
  <img class="abs" src="{A}/pattern_black.png" style="left:380px;top:-120px;width:520px;opacity:.07">
  <img class="abs" src="{IMG}/ifms-mockup-tablet.png" style="left:40px;top:150px;height:560px">
  <img class="abs" src="{IMG}/ifms-mockup-phone.png" style="left:470px;top:250px;height:480px"></div>''',
            cards_title='Solid J. modules', cards_sub='Our Integrated Facilities Management System.',
            cards=[('headset', 'Helpdesk management', 'Ticket routing, SLA monitoring and automated escalation.'),
                   ('boxes', 'Asset management', 'Full asset lifecycle, history and replacement planning.'),
                   ('calendar-check', 'Preventive maintenance', 'Automated scheduling, budgets and compliance.'),
                   ('file-signature', 'Contract management', 'Contract lifecycle, compliance and renewals.'),
                   ('zap', 'Energy management', 'Real-time consumption monitoring and cost analysis.'),
                   ('chart-column', 'Analytics and reporting', 'Executive dashboards, KPIs and audit reporting.')],
            s4_title='From data to decisions', s4_sub='How Solid J. turns site activity into action.', s4_body=tech_how)


async def render(slides, out, prev):
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(slides)}</body></html>'
    hp = f'/home/claude/kusoya/{prev}.html'; open(hp, 'w').write(html)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
        await pg.goto(f'file://{hp}', wait_until='networkidle'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        await pg.pdf(path=out, width='1920px', height='1080px', print_background=True)
        os.makedirs(f'/home/claude/kusoya/{prev}', exist_ok=True)
        for i in range(len(slides)):
            await pg.screenshot(path=f'/home/claude/kusoya/{prev}/{i+1:02d}.png', clip={'x': 0, 'y': i*1080, 'width': 1920, 'height': 1080}, full_page=True)
        await b.close()

asyncio.run(render(deck(SS), '/mnt/user-data/outputs/KUSOYA_Support-Services_Overview_2026-10.pdf', 'prev_ss'))
asyncio.run(render(deck(TECH), '/mnt/user-data/outputs/KUSOYA_Tech_Overview_2026-10.pdf', 'prev_tech'))
print('ok')
