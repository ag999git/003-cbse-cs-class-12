"""ch09-net.js against Python (31 Dec 2026): every drawing and every break on the five campuses of Draw your own layout, the parts of many
URLs, and the steps from the click to the page.   From the repository root:  py -3.12 -X utf8 tools/ch09_test_b.py"""
import html
import json
import re
import subprocess
from itertools import combinations, product
from pathlib import Path
from urllib.parse import urlsplit

page = Path('book/unit-2/020-ch09-networks-2/more-9-5a-draw-your-own-layout.md').read_text(encoding='utf-8')
data = json.loads(html.unescape(re.search(r'data-campus="([^"]*)"', page)[1]))
P, D, T = ('https', 'http', 'ftp', 'HTTPS'), ('www.example.com', 'example.org', 'shop.example.in', 'a.b.gov.in', 'x-1.example.com'), ('', '/', '/a', '/a/b.html', '/a/b?x=1', '/~c/d.xml')
urls = [f'{p}://{d}{t}' for p, d, t in product(P, D, T)]
bare = [d + t for d, t in product(D, T)]
wrong = ['', ' ', 'https:/www.example.com', 'https://', 'https://example', 'example', 'alice@example.com', 'https://www example.com', 'https:\\\\example.com', 'gopher://example.com', 'https://-a.com', 'https://a..com', 'http://.com']
js = r"""const c=require('./book/assets/javascripts/ch09-net.js');const i=JSON.parse(require('fs').readFileSync(0));const o={u:i.u.map(x=>[c.urlParts(x),c.urlDiff(c.urlParts(x))]),k:c.CLICK,l:[]};
for(const m of i.d)for(let n=0;n<729;n++){const a=[],b=[];let k=n;for(let j=0;j<6;j++){const s=k%3;k=(k-s)/3;if(s)a.push(j);if(s===2)b.push(j)}o.l.push([a,b,c.judge(m,a,b)])}console.log(JSON.stringify(o))"""
o = json.loads(subprocess.run(['node', '-e', js], input=json.dumps(dict(u=urls + bare + wrong, d=data)), capture_output=True, text=True, encoding='utf-8', check=True).stdout)

for u, (r, diff) in zip(urls + bare, o['u']):
    s = urlsplit(u if '://' in u else '//' + u)
    path = s.path + ('?' + s.query if s.query else '')
    assert not r['error'] and (r['protocol'], r['domain'], r['path']) == (s.scheme, s.netloc, path), (u, r)
    same = s.netloc == 'www.example.com'
    assert ('another website' in diff) == (not same) and (not same or ('another page' in diff) == (path != '/shirts/blue.html')), (u, diff)
assert all(r['error'] and not diff for r, diff in o['u'][len(urls + bare):])


def way(c, lines, a, b):
    """is there a way from a to b? Tried out over every order of the other blocks, not by joining sets"""
    has = {frozenset(c['m'][i][:2]) for i in lines}
    mid = [q for q in c['pcs'] if q not in (a, b)]
    return a == b or any(all(frozenset(e) in has for e in zip((a, *m), (*m, b))) for k in range(3) for m in __import__('itertools').permutations(mid, k))


n = 0
for k, c in enumerate(data):
    names, server = list(c['pcs']), max(c['pcs'], key=c['pcs'].get)
    best = min(sum(c['m'][i][2] for i in l) for l in combinations(range(6), 3) if all(way(c, l, server, q) for q in names))
    for a, b, r in o['l'][729 * k:729 * (k + 1)]:
        n += 1
        left = [i for i in a if i not in b]
        reach = [q for q in names if way(c, a, server, q)]
        assert r['server'] == server and r['metres'] == sum(c['m'][i][2] for i in a) and r['shortest'] == best
        assert r['missing'] == [q for q in names if q not in reach]
        assert r['lost'] == [q for q in reach if not way(c, left, server, q)]
        assert r['repeaters'] == [i for i in a if c['m'][i][2] > 100]
        parts = {frozenset(q for q in names if way(c, a, p, q)) for p in names}
        assert r['extra'] == len(a) - (4 - len(parts))
        star = [q for q in names if len(a) == 3 and all(q in c['m'][i][:2] for i in a)]
        assert r['star'] == (star[0] if star else '')
for w, stops in (('right', ['BD', 'DB', 'BW', 'WB']), ('wrong', ['BD', 'DB'])):
    assert [s[0] + s[1] for s in o['k'][w][1:]] == stops
print(n, 'drawings with their breaks,', len(o['u']), 'addresses and both journeys to the page are right')
