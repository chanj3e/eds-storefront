"""Check every internal link resolves to a file, and every page is non-trivial."""
import os, re, json, sys
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE = os.path.join(REPO, 'site')
pages = []
for dirpath, dirs, files in os.walk(SITE):
    for f in files:
        if f.endswith('.html') and not f.startswith('_'):
            pages.append(os.path.relpath(os.path.join(dirpath, f), SITE))

bad = []
checked = 0
for pg in pages:
    base = os.path.dirname(pg)
    html = open(os.path.join(SITE, pg), encoding='utf-8').read()
    for m in re.finditer(r'(?:href|src)="([^"]+)"', html):
        u = m.group(1)
        if u.startswith(('http://', 'https://', 'mailto:', 'tel:', '#', 'data:', 'javascript:')):
            continue
        u = u.split('#')[0].split('?')[0]
        if not u:
            continue
        target = os.path.normpath(os.path.join(SITE, base, u))
        checked += 1
        if not os.path.exists(target):
            bad.append((pg, m.group(1)))

print('pages', len(pages), 'links checked', checked, 'broken', len(bad))
for b in bad[:20]:
    print('BROKEN', b)

# page size sanity + title present
thin = []
for pg in pages:
    html = open(os.path.join(SITE, pg), encoding='utf-8').read()
    if len(html) < 3000:
        thin.append((pg, len(html)))
    if '<title>' not in html:
        print('NO TITLE', pg)
print('thin pages', thin)
json.dump({'pages': pages, 'broken': bad}, open(os.path.join(REPO, 'linkcheck.json'), 'w'))
