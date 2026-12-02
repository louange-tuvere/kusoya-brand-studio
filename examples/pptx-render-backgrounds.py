import asyncio, os
from playwright.async_api import async_playwright
S=os.path.dirname(os.path.abspath(__file__))
def ease(rgb,a0,a1,p0,p1,ang=90,n=30):
    st=[]
    for k in range(n+1):
        t=k/n; e=t*t*(3-2*t); st.append(f'rgba({rgb},{a0+(a1-a0)*e:.3f}) {p0+(p1-p0)*t:.1f}%')
    return f'linear-gradient({ang}deg,{",".join(st)})'
cover=f'''<div style="position:absolute;inset:0;background:#004589"></div>
<div style="position:absolute;right:0;top:0;width:820px;height:1080px;background:url(file://{S}/clean/cover_src.jpg) 100% 50%/auto 1080px no-repeat"></div>
<div style="position:absolute;right:0;top:0;width:820px;height:1080px;background:{ease('0,69,137',1,0,0,50)}"></div>
<div style="position:absolute;inset:0;background:{ease('0,40,90',0,.6,70,100,180,20)}"></div>'''
div=f'''<div style="position:absolute;inset:0;background:#004589"></div><img src="file://{S}/pattern_blue.png" style="position:absolute;right:-180px;top:-120px;width:1000px;opacity:.55">'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=2)
        for name,h in [('bg_cover',cover),('bg_divider',div)]:
            open(f'{S}/_bg.html','w').write(f'<html><body style="margin:0;width:1920px;height:1080px;position:relative;overflow:hidden">{h}</body></html>'); await pg.goto(f'file://{S}/_bg.html', wait_until='networkidle'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{S}/{name}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
