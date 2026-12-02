"""Convert body.html into a JSON list of blocks for the docx-js builder."""
import json, re
from bs4 import BeautifulSoup, NavigableString, Tag

soup = BeautifulSoup(open('/home/claude/prop/body.html').read(), 'html.parser')
FIGS = iter(['dg_arch.png', 'dg_hier.png', 'dg_flow.png'])

def runs(node, bold=False, italic=False, hl=False):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString):
            t = re.sub(r'\s+', ' ', str(c))
            if t: out.append({'t': t, 'b': bold, 'i': italic, 'h': hl})
        elif isinstance(c, Tag):
            if c.name == 'br': out.append({'br': True})
            elif c.name in ('strong', 'b'): out += runs(c, True, italic, hl)
            elif c.name in ('em', 'i'): out += runs(c, bold, True, hl)
            elif c.name == 'span' and 'ph' in (c.get('class') or []): out += runs(c, bold, italic, True)
            elif c.name == 'span' and 'ic' in (c.get('class') or []): continue
            else: out += runs(c, bold, italic, hl)
    # trim
    if out and 't' in out[0]: out[0]['t'] = out[0]['t'].lstrip()
    if out and 't' in out[-1]: out[-1]['t'] = out[-1]['t'].rstrip()
    return [r for r in out if r.get('br') or r['t']]

def table(t):
    cls = t.get('class') or []
    head = [{'runs': runs(th), 'num': 'num' in (th.get('class') or []), 'client': 'client' in (th.get('class') or [])} for th in t.select('thead th')]
    rows = []
    for tr in t.select('tbody tr'):
        rc = tr.get('class') or []
        cells = []
        for td in tr.find_all('td', recursive=False):
            cells.append({'runs': runs(td), 'num': 'num' in (td.get('class') or [])})
        rows.append({'cells': cells, 'total': 'total' in rc, 'disc': 'disc' in rc})
    return {'k': 'table', 'head': head, 'rows': rows, 'phase': 'phase' in cls, 'resp': 'resp' in cls}

blocks = []
def walk(el):
    for c in el.children:
        if not isinstance(c, Tag): continue
        cls = c.get('class') or []
        if 'marker' in cls or 'ul' in cls: continue
        if c.name == 'section':
            walk(c); continue
        if c.name == 'h1':
            num = c.find('span', class_='num')
            n = num.get_text() if num else ''
            if num: num.extract()
            blocks.append({'k': 'h1', 'num': n, 'text': c.get_text(strip=True)})
        elif c.name == 'h2': blocks.append({'k': 'h2', 'text': c.get_text(strip=True)})
        elif c.name == 'h3': blocks.append({'k': 'h3', 'text': c.get_text(strip=True)})
        elif c.name == 'p': blocks.append({'k': 'note' if 'note' in cls else 'p', 'runs': runs(c)})
        elif c.name == 'ul': blocks.append({'k': 'ul', 'items': [runs(li) for li in c.find_all('li', recursive=False)]})
        elif c.name == 'ol': blocks.append({'k': 'ol', 'items': [runs(li) for li in c.find_all('li', recursive=False)]})
        elif c.name == 'table': blocks.append(table(c))
        elif c.name == 'figure':
            cap = c.find('figcaption')
            blocks.append({'k': 'fig', 'img': next(FIGS), 'cap': cap.get_text(strip=True) if cap else ''})
        elif c.name == 'div' and 'callout' in cls:
            title = c.find('div', class_='t').get_text(strip=True)
            if c.find('div', class_='kfig'):
                figs = [{'v': d.find(class_='v').get_text(strip=True), 'l': d.find(class_='l').get_text(strip=True)} for d in c.select('.kfig > div')]
                blocks.append({'k': 'kfig', 'title': title, 'figs': figs})
            else:
                items = [runs(oc.find_all('span', recursive=False)[-1]) for oc in c.select('.oc')]
                blocks.append({'k': 'callout', 'title': title, 'items': items})
        elif c.name == 'div' and 'lead3' in cls:
            cols = []
            for col in c.select('.c'):
                cols.append({'title': col.find('h3').get_text(strip=True), 'items': [runs(li) for li in col.select('li')], 'o': 'o' in (col.get('class') or [])})
            blocks.append({'k': 'cols3', 'cols': cols})
        elif c.name == 'div' and 'sig' in cls:
            blocks.append({'k': 'sig', 'parties': [d.find(class_='t').get_text(strip=True) for d in c.find_all('div', recursive=False)],
                           'labels': ['Name', 'Title', 'Signature', 'Date', 'Company stamp']})
        elif c.name == 'div':
            walk(c)
walk(soup.body)
# sections start on new page except "cont" ones
for s in soup.select('section'):
    pass
cont = [s.find('h1').get_text(strip=True) for s in soup.select('section.cont')]
json.dump({'blocks': blocks, 'cont': cont}, open('/home/claude/prop/wd/blocks.json', 'w'), ensure_ascii=False, indent=0)
from collections import Counter
print(Counter(b['k'] for b in blocks), cont)
