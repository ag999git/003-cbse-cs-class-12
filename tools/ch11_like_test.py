"""Chapter 11 (29 Dec 2026): the pattern tester of page 11.8 (ch11-see.js) compared with MySQL's LIKE.   py -3.12 -X utf8 tools/ch11_like_test.py"""
import itertools
import json
import subprocess

from ch11_common import ROOT, Server

store = json.loads((ROOT / 'tools' / 'ch11_store.json').read_text(encoding='utf-8'))
texts = sorted({v for t in ('PRODUCT', 'CUSTOMER') for r in store[t] for v in r if isinstance(v, str)} | {'', 'a', 'ab', 'aab', '50% off', 'a_b', 'Pune '})
pats = [''.join(p) for n in range(4) for p in itertools.product('%_aP', repeat=n)] + ['%Jeans', '%t%', '_o%', '%L', '____', '%jeans%', '%@%', '%.com', 'C10_', '%a%a%', '50\\% off', 'a\\_b', '%\\%%', '% %', '_%_%_']
js = f'const f=require({json.dumps(str(ROOT / "book/assets/javascripts/ch11-see.js"))}).fit;const [t,p]=JSON.parse(require("fs").readFileSync(0,"utf8"));' \
     'console.log(JSON.stringify(p.map(q=>t.map(x=>{const r=f(q,x);if(r&&r.map(y=>y.v).join("")!==x)throw q+x;return r?1:0}))))'
mine = json.loads(subprocess.run(['node', '-e', js], input=json.dumps([texts, pats]), capture_output=True, text=True, encoding='utf-8', check=True).stdout)
q = lambda s: "'" + s.replace("'", "''") + "'"
t2 = lambda s: "'" + s.replace('\\', '\\\\').replace("'", "''") + "'"
bad = 0
with Server() as srv:
    for k in range(0, len(pats), 10):
        cols = ', '.join(f'CONCAT({", ".join(f"{t2(x)} LIKE {q(p)}" for x in texts)}) AS p{i}' for i, p in enumerate(pats[k:k + 10]))
        kind, out = srv.run(f'SELECT {cols};', rows=False)
        out = out if isinstance(out, str) else '\n'.join(out)
        got = [c.strip() for c in out.splitlines()[3].strip('|').split('|')]
        for p, g, m in zip(pats[k:k + 10], got, mine[k:k + 10]):
            for x, a, b in zip(texts, g, m):
                if int(a) != b:
                    bad += 1
                    print('DIFFERENT', repr(p), repr(x), 'MySQL', a, 'page', b)
print(len(texts) * len(pats), 'pairs of text and pattern:', bad, 'different')
