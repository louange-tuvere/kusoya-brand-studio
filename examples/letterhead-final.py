"""KUSOYA Limited letterhead (Option A, revised). Builds the preview PDF and the header/footer layers for the Word template."""
import asyncio
src = open('/home/claude/kusoya/letterhead2.py').read()
exec(src[:src.index('# ---------------------------------------------------------------- OPTION A')])   # CSS, ic, CONTACTS, letter()

UL = f'<div style="display:flex;gap:.8mm;width:62mm;margin:3mm 0 4mm"><i style="flex:none;width:3mm;height:1mm;background:{OR}"></i><b style="flex:1;height:1mm;background:{BLUE}"></b></div>'

HEADER = f'''<img class="abs" src="{A}/pattern_blue.png" style="left:-70mm;top:-62mm;width:165mm;opacity:.07">
 <div class="abs logo" style="left:24mm;top:22mm"><img src="{A}/icon_color.png" style="height:13mm"><img src="{A}/wordmark_blue.png" style="height:6.2mm"></div>'''

def FOOTER(h=None):   # h: height of the layer when rendered alone (bottom-anchored)
    return f'''<img class="abs" src="{A}/pattern_blue.png" style="right:-34mm;bottom:-40mm;width:118mm">
 <div class="abs" style="left:24mm;bottom:15mm">
  <div style="font:600 10pt Poppins;color:{BLUE}">KUSOYA Limited</div>
  <div class="lbl" style="font-size:8pt">Where Facilities Management Meets Technology</div>
  {UL}
  <div class="cl">{"".join(f"<span>{ic(i, 11)}{v}</span>" for i, v in CONTACTS)}</div></div>'''

PAGE1 = f'<section class="page">{HEADER}{letter(52)}{FOOTER()}</section>'
PAGE2 = f'<section class="page">{HEADER}<div class="abs" style="left:24mm;right:24mm;top:52mm"><p class="ph" style="margin-top:0">[Continuation page: the letter text continues here.]</p></div>{FOOTER()}</section>'
html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{PAGE1}{PAGE2}</body></html>'
open(f'{B}/lh_final.html', 'w').write(html)

layer = lambda inner, h: f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS} body{{margin:0}}</style></head><body><div style="width:210mm;height:{h}mm;position:relative;overflow:hidden">{inner}</div></body></html>'
open(f'{B}/lhA_h.html', 'w').write(layer(HEADER, 45))
open(f'{B}/lhA_f.html', 'w').write(layer(FOOTER(), 75))

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto(f'file://{B}/lh_final.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        await pg.pdf(path='/mnt/user-data/outputs/KUSOYA_Letterhead_Preview.pdf', format='A4', print_background=True)
        for name, h in [('lhA_h', 45), ('lhA_f', 75)]:
            q = await b.new_page(viewport={'width': 794, 'height': int(h / 297 * 1123) + 1}, device_scale_factor=4)
            await q.goto(f'file://{B}/{name}.html'); await q.evaluate('document.fonts.ready'); await q.wait_for_timeout(300)
            await q.screenshot(path=f'{B}/{name}.png', clip={'x': 0, 'y': 0, 'width': 794, 'height': h / 297 * 1123}, omit_background=True)
        await b.close()
asyncio.run(main()); print('ok')
