"""Builds the English mirror under /en/ from the Spanish pages and adds the ES/EN switch.
Run from the repo root: python3 _i18n/build.py  (fails listing any untranslated text)."""
import os, re, sys
from bs4 import BeautifulSoup, Comment
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://www.fongcerrud.com'
PAGES = {'/': '/en/', '/nosotros/': '/en/about/', '/contacto/': '/en/contact/', '/universo/': '/en/universe/',
         '/orym/': '/en/orym/', '/orym/privacidad/': '/en/orym/privacy/'}
T = {}
for ln in open(os.path.join(ROOT, '_i18n', 'en.tsv'), encoding='utf-8'):
    ln = ln.rstrip('\n')
    if ln.strip():
        a, b = ln.split('\t'); T[a] = b
LET = re.compile(r'[A-Za-zÁÉÍÓÚáéíóúñ]{2}')
missing = set()
KEEP = {'FONGCERRUD', 'STUDIOS', 'FC', 'ORYM', 'OR', 'SMASH YOUR GOALS', 'Apps', 'Legal', 'CF', 'CC', 'Cesar Fong', 'Caro Cerrud',
        'info@fongcerrud.com', 'website', 'html', 'Error 404', 'ES', 'Español', 'Sismotap'}

def tr(s):
    v = ' '.join(s.split())
    if not v or not LET.search(v) or v in KEEP or v.startswith('http'): return s
    if v in T: out = T[v]
    else: missing.add(v); return s
    return s[:len(s) - len(s.lstrip())] + out + s[len(s.rstrip()):]

def file_of(path): return os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/' else os.path.join(ROOT, 'index.html')

def map_href(h):
    m = re.match(r'^(https://www\.fongcerrud\.com)?(/[^#?]*)(.*)$', h or '')
    if not m: return h
    pre, path, rest = m.groups()
    if path in PAGES: return (pre or '') + PAGES[path] + rest
    return h

def add_switch(s, other, lang_other):
    nav = s.select_one('nav.nav')
    if nav and not nav.select_one('a.lang'):
        a = s.new_tag('a', href=other); a['class'] = 'lang'; a['lang'] = lang_other
        a['aria-label'] = 'English version' if lang_other == 'en' else 'Versión en español'
        a.string = lang_other.upper()
        cta = nav.select_one('a.cta'); (cta.insert_before(a) if cta else nav.append(a))
    mnav = s.select_one('#menu nav')
    if mnav and not mnav.select_one('a[lang]'):
        a = s.new_tag('a', href=other); a['lang'] = lang_other
        a.string = 'English' if lang_other == 'en' else 'Español'
        mnav.append(a)

def hreflang(s, es, en):
    for l in s.head.find_all('link', rel='alternate'): l.decompose()
    for code, href in (('es', BASE + es), ('en', BASE + en), ('x-default', BASE + es)):
        s.head.append(s.new_tag('link', rel='alternate', hreflang=code, href=href))

for es, en in PAGES.items():
    src = open(file_of(es), encoding='utf-8').read()
    s = BeautifulSoup(src, 'html.parser')
    add_switch(s, en, 'en'); hreflang(s, es, en)
    open(file_of(es), 'w', encoding='utf-8').write(str(s))
    e = BeautifulSoup(str(s), 'html.parser')
    e.html['lang'] = 'en'
    for a in e.select('nav a[lang=en], #menu nav a[lang=en]'):
        a['href'] = es; a['lang'] = 'es'; a.string = 'ES' if 'lang' in (a.get('class') or []) else 'Español'
        if a.get('aria-label'): a['aria-label'] = 'Versión en español'
    for tag in e.find_all(True):
        if tag.name == 'a' and tag.get('lang') == 'es': continue
        if tag.get('href'): tag['href'] = map_href(tag['href'])
        if tag.name == 'meta' and tag.get('property') == 'og:url': tag['content'] = map_href(tag['content'])
    can = e.head.find('link', rel='canonical')
    if can: can['href'] = BASE + en
    for t in e.find_all(string=True):
        if isinstance(t, Comment) or t.parent.name in ('script', 'style'): continue
        n = tr(str(t))
        if n != str(t): t.replace_with(n)
    for tag in e.find_all(True):
        for a in ('alt', 'aria-label', 'placeholder', 'title', 'data-mail', 'data-ok'):
            if tag.get(a) and not (tag.name == 'a' and tag.get('lang') == 'es' and a == 'aria-label'): tag[a] = tr(tag[a])
        if tag.name == 'meta' and tag.get('content') and (tag.get('name') == 'description' or (tag.get('property') or '').startswith('og:')) and tag.get('property') not in ('og:url', 'og:type', 'og:image'):
            tag['content'] = tr(tag['content'])
    out = file_of(en); os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(str(e))

sm = os.path.join(ROOT, 'sitemap.xml'); x = open(sm, encoding='utf-8').read()
for en in PAGES.values():
    loc = f'<url><loc>{BASE}{en}</loc></url>'
    if f'{BASE}{en}</loc>' not in x: x = x.replace('</urlset>', loc + '</urlset>')
open(sm, 'w', encoding='utf-8').write(x)
if missing:
    print('MISSING:'); [print(' -', m) for m in sorted(missing)]; sys.exit(1)
print('en ok')
