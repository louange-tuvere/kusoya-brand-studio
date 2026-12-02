"""KUSOYA Brand Studio — shared build kit.

Import this in every build script so fonts, colours, logos, icons and the PDF renderer are always the
approved ones, wherever the skill is installed:

    import sys; sys.path.insert(0, '<skill>/scripts')
    from kusoya import *

Main helpers
    css_base()                     @font-face rules (Poppins, Roboto) + reset; add your own CSS after it
    C / SUB / sub(name)            brand colours and per-subsidiary colour sets
    logo(kind, colour)             path to an approved logo file (file:// ready with url())
    pattern(colour)                path to the KUSOYA pattern recoloured
    icon(name, size, colour, sw)   inline Lucide SVG (outline icons, brand style)
    icon_png(name, colour, px)     the same icon as PNG (for PowerPoint / Word)
    ease(...)                      smooth multi-stop gradient (never use 2-3 stop fades)
    underline_js                   JS that sizes every .ul signature underline to 3/4 of its title
    render_pdf(html, out, size)    HTML -> PDF with headless Chromium (A4, A5, 16:9 ...)
    preview(pdf, out_png)          contact sheet of the rendered pages, to check visually
"""
import os, re, asyncio, subprocess, glob

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(SKILL, 'assets')
FONTS = os.path.join(ASSETS, 'fonts')
ICONS = os.path.join(ASSETS, 'icons')
LOGOS = os.path.join(ASSETS, 'logos')
PATTERNS = os.path.join(ASSETS, 'pattern')
IMAGES = os.path.join(ASSETS, 'images')

def url(path):
    """file:// URL for a local asset (use inside CSS url(...) or <img src>)."""
    return 'file://' + os.path.abspath(path)

# ------------------------------------------------------------------ colours
C = dict(
    blue='#004589', orange='#F95C38', gray='#E6E7E8', gray2='#F2F3F4', white='#FFFFFF', black='#000000',
    ink='#1A1A1A', text='#333333', muted='#6B6E73', placeholder='#9A9DA1', line='#E3E5E8', navy='#001F33', slate='#2A3E55',
    blue_tints=['#001F33', '#0B5FA8', '#3B82C4', '#7AA9D8', '#E8F1F8'], orange_tints=['#C63E1E', '#FB8B6F', '#FDBAAA', '#FEE9E1'],
)
# Current subsidiaries (business arms). Kusoya Capital and Kusoya Impact Hub are not active arms: do not use them.
SUB = {
    'group':            dict(name='KUSOYA Limited', colour='#004589', accent='#F95C38', tint='#E8F1F8', title='#004589', dark=True,
                             tagline='Where Facilities Management Meets Technology', logo='kusoya_horizontal'),
    'tech':             dict(name='Kusoya Tech', colour='#00A9B7', accent='#00A9B7', tint='#E5F6F8', title='#1A1A1A', dark=False,
                             tagline='From data to decisions.', logo='kusoya-tech_lockup'),
    'support-services': dict(name='Kusoya Support Services', colour='#035135', accent='#035135', tint='#E6EEEA', title='#035135', dark=True,
                             tagline='Supporting What Matters.', logo='kusoya-support-services_lockup'),
    'real-estate':      dict(name='Kusoya Real Estate', colour='#F95C38', accent='#F95C38', tint='#FEE9E1', title='#1A1A1A', dark=False,
                             tagline='Keeping Buildings Working Better.', logo='kusoya-real-estate_lockup'),
    'academy':          dict(name='Kusoya Academy', colour='#004589', accent='#004589', tint='#E8F1F8', title='#004589', dark=True,
                             tagline='Building Skills. Shaping the Future.', logo='kusoya-academy_lockup'),
    'advisory':         dict(name='Kusoya Advisory', colour='#743042', accent='#743042', tint='#F3E9EC', title='#743042', dark=True,
                             tagline='', logo='kusoya-advisory_lockup'),
}
def sub(key='group'):
    """Colour set for a document: 'group' (KUSOYA Blue + Orange) or one subsidiary (neutrals + its colour)."""
    return SUB[key]

CONTACT = dict(phone='+254 757 739 603', email='info@kusoya.com', web='www.kusoya.com', social='@kusoya_limited',
               office='2129 Office Suites, Westlands, Nairobi', po_box='P.O. Box 13350-00100')

# ------------------------------------------------------------------ files
def logo(kind='horizontal', colour='colour', subsidiary=None):
    """kind: horizontal | stacked | icon | wordmark | lockup.  colour: colour | white | black | blue | orange | teal | green | burgundy |
    subsidiary-colour (lockups only). For a subsidiary lockup pass subsidiary='tech' etc. and kind='lockup'."""
    if subsidiary and subsidiary != 'group':
        p = f'{LOGOS}/kusoya-{subsidiary}_lockup_{colour}.png'
    else:
        p = f'{LOGOS}/kusoya_{kind}_{colour}.png'
    if not os.path.exists(p):
        raise FileNotFoundError(f'{p} — see assets/logos for the available files')
    return p

def pattern(colour='white'):
    """white | lightgray | blue | orange | black | teal | green | burgundy. Use at 10-60 % opacity, once per page."""
    return f'{PATTERNS}/kusoya_pattern_{colour}.png'

def image(rel):
    """Path of a bundled photo, e.g. image('photos/support_housekeeping.jpg'). See assets/images/INDEX.md."""
    return os.path.join(IMAGES, rel)

# ------------------------------------------------------------------ fonts
def css_base(extra_reset=True):
    f = []
    for w, n in [(400, 'Regular'), (500, 'Medium'), (600, 'SemiBold'), (700, 'Bold')]:
        f.append(f"@font-face{{font-family:Poppins;font-weight:{w};src:url({url(f'{FONTS}/poppins/Poppins-{n}.ttf')})}}")
    f.append(f"@font-face{{font-family:Poppins;font-weight:800;src:url({url(f'{FONTS}/poppins/poppins-latin-800-normal.woff2')})}}")
    for w in (300, 400, 500, 700):
        f.append(f"@font-face{{font-family:Roboto;font-weight:{w};font-style:normal;src:url({url(f'{FONTS}/roboto/roboto-latin-{w}-normal.woff2')})}}")
        f.append(f"@font-face{{font-family:Roboto;font-weight:{w};font-style:italic;src:url({url(f'{FONTS}/roboto/roboto-latin-{w}-italic.woff2')})}}")
    reset = '*{box-sizing:border-box;margin:0;padding:0} body{-webkit-print-color-adjust:exact;print-color-adjust:exact}' if extra_reset else ''
    return '\n'.join(f) + '\n' + reset

# ------------------------------------------------------------------ icons (Lucide, outline, 2 px at 24 px)
def icon(name, size=24, colour='#004589', sw=2, cls='ic'):
    p = f'{ICONS}/{name}.svg'
    if not os.path.exists(p):
        raise FileNotFoundError(f'icon "{name}" not found in assets/icons (Lucide names, e.g. building-2, shield-check)')
    s = re.sub(r'<!--.*?-->', '', open(p).read(), flags=re.S)
    s = re.sub(r'width="24"', f'width="{size}"', s, 1); s = re.sub(r'height="24"', f'height="{size}"', s, 1)
    if sw != 2: s = s.replace('stroke-width="2"', f'stroke-width="{sw}"')
    return f'<span class="{cls}" style="display:inline-flex;flex:none;color:{colour};width:{size}px;height:{size}px">{s}</span>'

def icon_png(name, colour='004589', px=160, sw=2, out_dir=None):
    import cairosvg
    out_dir = out_dir or os.path.join(os.getcwd(), '_icons'); os.makedirs(out_dir, exist_ok=True)
    colour = colour.lstrip('#'); out = f'{out_dir}/{name}_{colour}_{sw}.png'
    if not os.path.exists(out):
        s = re.sub(r'<!--.*?-->', '', open(f'{ICONS}/{name}.svg').read(), flags=re.S)
        s = s.replace('currentColor', f'#{colour}').replace('stroke-width="2"', f'stroke-width="{sw}"')
        cairosvg.svg2png(bytestring=s.encode(), write_to=out, output_width=px, output_height=px)
    return out

# ------------------------------------------------------------------ gradients
def ease(rgb='0,69,137', a0=1.0, a1=0.0, p0=0, p1=100, angle=90, n=24):
    """Smooth eased fade (smoothstep, n stops). rgb as 'r,g,b'. Example: photo overlay solid to 36 %, clear at 76 %:
    background: ease('0,69,137', 1, 0, 36, 76, 90). Never place a separate solid panel next to a fade."""
    st = []
    for k in range(n + 1):
        t = k / n; e = t * t * (3 - 2 * t)
        st.append(f'rgba({rgb},{a0 + (a1 - a0) * e:.3f}) {p0 + (p1 - p0) * t:.2f}%')
    return f'linear-gradient({angle}deg,{",".join(st)})'

def hex_rgb(h):
    h = h.lstrip('#'); return ','.join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))

# ------------------------------------------------------------------ signature underline
# Markup: <div style="display:inline-block"><h1>Title</h1><div class="ul"><i></i><b></b></div></div>
UNDERLINE_CSS = '.ul{display:flex;gap:1mm;margin-top:3mm} .ul i{flex:none;width:4mm;height:1.2mm;background:var(--accent,#F95C38)} .ul b{flex:1;height:1.2mm;background:var(--line,#004589)}'
underline_js = """() => { document.querySelectorAll('.ul').forEach(u => { if (u.dataset.fixed) return; const p = u.previousElementSibling; if (!p) return;
  const r = document.createRange(); r.selectNodeContents(p); let w = 0; for (const c of r.getClientRects()) w = Math.max(w, c.width);
  u.style.width = (0.75 * w) + 'px'; }); }"""

# ------------------------------------------------------------------ render
SIZES = {'A4': ('210mm', '297mm'), 'A4-landscape': ('297mm', '210mm'), 'A5': ('148mm', '210mm'), 'A5-landscape': ('210mm', '148mm'),
         '16:9': ('1920px', '1080px')}

def render_pdf(html, out_pdf, size='A4', html_path=None, extra_js=None):
    """Write html to a file next to the output and print it to PDF with Chromium (Playwright).
    Fonts and images must be referenced with file:// URLs (use url()). Runs the underline sizing script first."""
    from playwright.async_api import async_playwright
    html_path = html_path or os.path.splitext(out_pdf)[0] + '.html'
    os.makedirs(os.path.dirname(os.path.abspath(out_pdf)), exist_ok=True)
    open(html_path, 'w').write(html)
    w, h = SIZES.get(size, size)
    async def go():
        async with async_playwright() as p:
            b = await p.chromium.launch()
            vw = 1920 if size == '16:9' else 794
            pg = await b.new_page(viewport={'width': vw, 'height': 1080 if size == '16:9' else 1123})
            await pg.goto('file://' + os.path.abspath(html_path), wait_until='networkidle')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.evaluate(underline_js)
            if extra_js: await pg.evaluate(extra_js)
            await pg.pdf(path=out_pdf, width=w, height=h, print_background=True)
            await b.close()
    asyncio.run(go())
    return out_pdf

def preview(pdf, out_png=None, dpi=40, cols=4, pages=None):
    """Contact sheet of a PDF (all pages, or a list). Look at it before delivering."""
    from PIL import Image
    tmp = os.path.splitext(pdf)[0] + '_pv'
    for f in glob.glob(tmp + '-*.png'): os.remove(f)
    cmd = ['pdftoppm', '-r', str(dpi), '-png']
    subprocess.run(cmd + [pdf, tmp], check=True)
    files = sorted(glob.glob(tmp + '-*.png'), key=lambda x: int(re.findall(r'-(\d+)\.png$', x)[0]))
    if pages: files = [files[p - 1] for p in pages if p <= len(files)]
    ims = [Image.open(f).convert('RGB') for f in files]
    w = max(i.width for i in ims); h = max(i.height for i in ims); cols = min(cols, len(ims)); rows = (len(ims) + cols - 1) // cols
    s = Image.new('RGB', (cols * (w + 10) + 10, rows * (h + 10) + 10), '#8A8D91')
    for k, im in enumerate(ims): s.paste(im, (10 + (k % cols) * (w + 10), 10 + (k // cols) * (h + 10)))
    out_png = out_png or os.path.splitext(pdf)[0] + '_preview.png'
    s.save(out_png)
    for f in files: os.remove(f)
    return out_png

def install_fonts():
    """Install the bundled Poppins and Roboto for LibreOffice / PowerPoint previews on this machine (Linux)."""
    d = os.path.expanduser('~/.fonts'); os.makedirs(d, exist_ok=True)
    for f in glob.glob(f'{FONTS}/*/*.ttf'):
        dst = os.path.join(d, os.path.basename(f))
        if not os.path.exists(dst): open(dst, 'wb').write(open(f, 'rb').read())
    subprocess.run(['fc-cache', '-f'], capture_output=True)

__all__ = ['SKILL', 'ASSETS', 'IMAGES', 'url', 'C', 'SUB', 'sub', 'CONTACT', 'logo', 'pattern', 'image', 'css_base', 'icon', 'icon_png',
           'ease', 'hex_rgb', 'UNDERLINE_CSS', 'underline_js', 'render_pdf', 'preview', 'install_fonts', 'SIZES']
