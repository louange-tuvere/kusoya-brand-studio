"""KUSOYA Brand Studio — editable PowerPoint kit (python-pptx).

Coordinates are in pixels on a 1920 x 1080 canvas, the same as the HTML/PDF slides, so a layout can be ported 1:1.
Every element is a native shape, text box, table, connector or chart, so the deck stays editable.

    import sys; sys.path.insert(0, '<skill>/scripts')
    from kusoya_pptx import Deck
    d = Deck(theme='group')                 # or 'tech', 'support-services', 'real-estate', 'academy', 'advisory'
    s = d.slide()
    d.title(s, 'Our services', 'Five business arms, one standard.')
    d.card(s, 112, 300, 520, 300); d.text(s, 140, 330, 460, 40, ('Kusoya Tech', d.SB, 26, d.PRI))
    d.footer(s, 3, 'Who we are')
    d.save('/path/out.pptx')

Fonts: Poppins / Roboto. Install them (kusoya.install_fonts()) before converting to PDF with LibreOffice,
and tell the user the PDF is the safe version when the viewer's computer lacks the fonts.
"""
import os, sys
from lxml import etree
from PIL import ImageFont
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.oxml.ns import qn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kusoya import SUB, C, FONTS, icon_png, logo

def E(px): return Emu(int(round(px * 6350)))          # 1 px on the 1920 canvas = 6350 EMU
def rgb(h): return RGBColor.from_string(h.lstrip('#'))
_PB = f'{FONTS}/poppins/Poppins-Bold.ttf'
def text_width(t, px, font=_PB): return ImageFont.truetype(font, 200).getlength(t) * px / 200

class Deck:
    B, SB, M, R, RM = 'Poppins', 'Poppins SemiBold', 'Poppins Medium', 'Roboto', 'Roboto Medium'

    def __init__(self, theme='group'):
        t = SUB[theme]; self.theme = theme
        self.PRI = t['colour'].lstrip('#')
        self.ACC = ('F95C38' if theme == 'group' else t['colour'].lstrip('#'))
        self.LINE = ('004589' if theme == 'group' else '1A1A1A')
        self.TINT = t['tint'].lstrip('#'); self.TITLE = t['title'].lstrip('#')
        self.INK, self.TXT, self.MUT, self.BORDER, self.WHITE = '1A1A1A', '333333', '6B6E73', 'E3E5E8', 'FFFFFF'
        self.prs = Presentation(); self.prs.slide_width = E(1920); self.prs.slide_height = E(1080)
        self.icon_dir = os.path.join(os.getcwd(), '_icons')

    # ---------------------------------------------------------------- primitives
    def slide(self): return self.prs.slides.add_slide(self.prs.slide_layouts[6])

    @staticmethod
    def _nostyle(shp):
        st = shp._element.find(qn('p:style'))
        if st is not None: shp._element.remove(st)

    def rect(self, s, x, y, w, h, fill=None, line=None, lw=1.5, r=None, shape=None, rot=0):
        shp = s.shapes.add_shape(shape or (MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE), E(x), E(y), E(w), E(h))
        if r and shape is None: shp.adjustments[0] = min(.5, r / min(w, h))
        if fill: shp.fill.solid(); shp.fill.fore_color.rgb = rgb(fill)
        else: shp.fill.background()
        if line: shp.line.color.rgb = rgb(line); shp.line.width = Pt(lw * .75)
        else: shp.line.fill.background()
        if rot: shp.rotation = rot
        self._nostyle(shp); return shp

    def oval(self, s, x, y, d, fill, line=None): return self.rect(s, x, y, d, d, fill, line, shape=MSO_SHAPE.OVAL)

    def text(self, s, x, y, w, h, paras, align='l', anchor='t', wrap=True):
        """paras: a run tuple, or a list of paragraphs; paragraph = run tuple or list of runs.
        run = (text, font, px, colour, bold=False, italic=False, letter_spacing_px=0)"""
        tb = s.shapes.add_textbox(E(x), E(y), E(w), E(h)); tf = tb.text_frame; tf.word_wrap = wrap
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        tf.vertical_anchor = {'t': MSO_ANCHOR.TOP, 'm': MSO_ANCHOR.MIDDLE, 'b': MSO_ANCHOR.BOTTOM}[anchor]
        if isinstance(paras, tuple): paras = [[paras]]
        for i, para in enumerate(paras):
            if isinstance(para, tuple): para = [para]
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[align]
            for run in para:
                t, f, px, c, b, it, sp = (list(run) + [False, False, 0])[:7]
                r = p.add_run(); r.text = t; r.font.name = f; r.font.size = Pt(px * .5); r.font.color.rgb = rgb(c)
                r.font.bold = b; r.font.italic = it
                if sp: r._r.get_or_add_rPr().set('spc', str(int(sp * 50)))
        return tb

    def pic(self, s, path, x, y, w=None, h=None):
        return s.shapes.add_picture(path, E(x), E(y), E(w) if w else None, E(h) if h else None)

    def line(self, s, x1, y1, x2, y2, col='9FB0C6', w=2.5, dash=False):
        c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x1), E(y1), E(x2), E(y2))
        c.line.color.rgb = rgb(col); c.line.width = Pt(w * .5)
        if dash: c.line.dash_style = MSO_LINE_DASH_STYLE.DASH
        self._nostyle(c); return c

    def icon(self, s, name, x, y, size, col=None, sw=2):
        return self.pic(s, icon_png(name, col or self.PRI, 160, sw, self.icon_dir), x, y, size, size)

    def tile(self, s, name, x, y, size=56, isz=28, bg=None, col=None, rad=12):
        self.rect(s, x, y, size, size, bg or self.TINT, r=rad); self.icon(s, name, x + (size - isz) / 2, y + (size - isz) / 2, isz, col)

    def card(self, s, x, y, w, h, r=24, fill='FFFFFF', line='E3E5E8'): return self.rect(s, x, y, w, h, fill, line, 1.5, r=r)

    # ---------------------------------------------------------------- brand blocks
    def title(self, s, title, sub=None, x=112, y=80, w=1500, light=False):
        col = 'FFFFFF' if light else self.TITLE
        self.text(s, x, y, w, 80, (title, self.B, 56, col, True), anchor='m')
        tw = min(text_width(title, 56), w)
        self.rect(s, x, y + 91, 28, 5, 'FFFFFF' if (light and self.theme != 'group') else self.ACC)
        self.rect(s, x + 38, y + 91, max(40, tw * .75 - 38), 5, 'FFFFFF' if light else self.LINE)
        if sub: self.text(s, x, y + 116, w, 40, (sub, self.SB, 28, 'E1E8F1' if light else self.TXT))

    def footer(self, s, n, section, deck_title='KUSOYA Presentation', light=False):
        c = 'C7D3E3' if light else self.MUT
        self.text(s, 112, 1016, 900, 24, [[(f'{SUB[self.theme]["name"] if self.theme != "group" else "KUSOYA Limited"}  |  {deck_title}', self.R, 14, c)]], anchor='m')
        self.text(s, 1308, 1016, 500, 24, [[(section + '   ', self.R, 14, c), (f'{n:02d}', self.R, 14, 'FFFFFF' if light else '5F6368', True)]], align='r', anchor='m')

    def table(self, s, x, y, colw, rows_h, data, header_fill=None):
        """data rows of cells: (text, font, px, colour, fill, bold, align). Header row first. No vertical lines."""
        gt = s.shapes.add_table(len(data), len(colw), E(x), E(y), E(sum(colw)), E(sum(rows_h))); tbl = gt.table
        tblPr = tbl._tbl.tblPr; tblPr.set('firstRow', '0'); tblPr.set('bandRow', '0')
        sid = tblPr.find(qn('a:tableStyleId'))
        if sid is None: sid = etree.SubElement(tblPr, qn('a:tableStyleId'))
        sid.text = '{2D5ABB26-0587-4C30-8999-92F81FD0307C}'
        for j, cw in enumerate(colw): tbl.columns[j].width = E(cw)
        for i, rh in enumerate(rows_h): tbl.rows[i].height = E(rh)
        for i, row in enumerate(data):
            for j, (t, f, px, c, fill, b, al) in enumerate(row):
                cell = tbl.cell(i, j); cell.fill.solid(); cell.fill.fore_color.rgb = rgb(fill)
                cell.margin_left = cell.margin_right = E(22); cell.margin_top = cell.margin_bottom = E(6); cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                p = cell.text_frame.paragraphs[0]; cell.text_frame.word_wrap = True
                p.alignment = {'l': PP_ALIGN.LEFT, 'r': PP_ALIGN.RIGHT, 'c': PP_ALIGN.CENTER}[al]
                r = p.add_run(); r.text = t; r.font.name = f; r.font.size = Pt(px * .5); r.font.color.rgb = rgb(c); r.font.bold = b
                tcPr = cell._tc.get_or_add_tcPr()
                for tag in ('a:lnL', 'a:lnR', 'a:lnT', 'a:lnB'):
                    ln = etree.SubElement(tcPr, qn(tag), w='19050' if tag == 'a:lnB' else '0')
                    if tag == 'a:lnB':
                        sf = etree.SubElement(ln, qn('a:solidFill')); etree.SubElement(sf, qn('a:srgbClr'), val=self.BORDER)
                    else: etree.SubElement(ln, qn('a:noFill'))
                for fl in [e for e in tcPr if e.tag in (qn('a:solidFill'), qn('a:noFill'))]: tcPr.remove(fl); tcPr.append(fl)
        return gt

    def donut(self, s, x, y, d, labels, values, colours, hole=66):
        """Native, editable doughnut chart (Edit Data works). Put the centre label as a separate text box."""
        cd = CategoryChartData(); cd.categories = labels; cd.add_series('Values', values)
        ch = s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT, E(x), E(y), E(d), E(d), cd).chart
        ch.has_legend = False; ch.has_title = False
        dn = ch._chartSpace.find('.//' + qn('c:doughnutChart'))
        hs = dn.find(qn('c:holeSize'))
        if hs is None: hs = etree.SubElement(dn, qn('c:holeSize'))
        hs.set('val', str(hole))
        for i, col in enumerate(colours):
            pt = ch.plots[0].series[0].points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(col)
            pt.format.line.color.rgb = rgb('FFFFFF'); pt.format.line.width = Pt(2)
        return ch

    def save(self, out):
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True); self.prs.save(out); return out
