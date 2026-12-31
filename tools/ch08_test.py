"""ch08-net.js against Python: the time of a file, its words and its steps, for many sizes and speeds (31 Dec 2026).
Run from the repository root:  py -3.12 -X utf8 tools/ch08_test.py"""
import itertools
import json
import subprocess
from fractions import Fraction

S, R = dict(KB=10**3, MB=10**6, GB=10**9), dict(kbps=10**3, Mbps=10**6, Gbps=10**9)
cases = [(n, su, r, ru) for n, su, r, ru in itertools.product((1, 4, 5, 7.5, 60, 1500, 100000), S, (1, 8, 20, 300, 100000), R)]
js = "const c=require('./book/assets/javascripts/ch08-net.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>[c.seconds(...x),c.words(c.seconds(...x)),c.steps(...x)])))"
out = json.loads(subprocess.run(['node', '-e', js], input=json.dumps(cases), capture_output=True, text=True, encoding='utf-8', check=True).stdout)
for (n, su, r, ru), (sec, words, steps) in zip(cases, out):
    true = Fraction(n) * S[su] * 8 / (r * R[ru])
    assert abs(sec - float(true)) <= 1e-9 * float(true), (n, su, r, ru, sec)
    p = words.replace(',', '').split()
    if words.startswith('less'):
        assert true < 1, (true, words)
    else:
        back = sum(float(a) * {'h': 3600, 'm': 60, 's': 1}[b[0]] for a, b in zip(p[::2], p[1::2]))
        assert abs(back - float(true)) <= max(0.006 * float(true), 31 if 'hour' in words else 0.51), (true, words)
        assert '60 s' not in words and '60 m' not in words, words
    assert steps[0].count('×') == 1 and len(steps) == 2
assert out[cases.index((5, 'MB', 20, 'Mbps'))][2] == ['Step 1. Change bytes to bits: 5 MB = 5 × 8 = 40 megabits.', 'Step 2. Divide by the rate: 40 ÷ 20 = 2 seconds.']
print(len(cases), 'cases agree with Python')


# ---- two ways to send, the switch, the hill (step 2)
js = r"""const c=require('./book/assets/javascripts/ch08-net.js');const out={net:[],sw:[],hill:{}};
for(const m of ['circuit','packet'])for(let b=-1;b<14;b++)for(let r=-1;r<14;r++){let s=c.startNet(m),log=[s],i=0;
 while(s.phase!=='end'&&i<60){if(i===b||i===r){s=c.breakNet(s);log.push(s);if(s.phase==='end')break}s=c.nextNet(s);log.push(s);i++}out.net.push({m,b,r,log})}
const W=['Carol','Dave','Frank','Grace'];let q=[[{},0]];const seen={};while(q.length){const [t]=q.shift(),k=JSON.stringify(Object.keys(t).sort());if(seen[k])continue;seen[k]=1;
 for(const f of W)for(const g of W)if(f!==g){const x=c.switchSend(t,f,g);out.sw.push({t,f,g,x});q.push([x.table])}}
for(const w of ['micro','radio'])for(const l of ['flat','hill','tower'])out.hill[w+l]=c.reach(w,l).ok;console.log(JSON.stringify(out));"""
o = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, encoding='utf-8', check=True).stdout)
LINKS = {frozenset(x) for x in ('AP', 'PQ', 'PR', 'QR', 'QS', 'RS', 'SB')}
late = 0
for run in o['net']:
    log, m = run['log'], run['m']
    assert log[-1]['phase'] == 'end' and [p['at'] for p in log[-1]['parts']] == ['B'] * 4, run['b']
    assert sorted(log[-1]['order']) == [1, 2, 3, 4]
    if m == 'circuit':
        assert log[-1]['order'] == [1, 2, 3, 4] and log[-1]['path'] is None
    late += m == 'packet' and log[-1]['order'] != [1, 2, 3, 4]
    for a, b in zip(log, log[1:]):
        for p, q in zip(a['parts'], b['parts']):
            if p['at'] != q['at'] and not (b['phase'] == 'cut' and q['at'] == 'A'):
                hop = frozenset((p['at'], q['at']))
                assert hop in LINKS and not (a['broken'] and hop == frozenset('QS')), (m, run['b'], p, q)
                assert m == 'packet' or a['path'] and {p['at'], q['at']} <= set(a['path'])       # nothing moves without a reserved path
plain = next(r for r in o['net'] if r['m'] == 'packet' and r['b'] == r['r'] == -1)['log'][-1]
assert plain['order'] == [2, 1, 3, 4] and late                                                       # as in Figure 8.5: packet 2 before packet 1
for s in o['sw']:
    x, n = s['x'], ['Carol', 'Dave', 'Frank', 'Grace']
    want = [n.index(s['g']) + 1] if s['g'] in s['t'] else [i + 1 for i in range(4) if n[i] != s['f']]
    assert x['out'] == want and x['table'] == {**s['t'], s['f']: n.index(s['f']) + 1}
assert o['hill'] == dict(microflat=True, microhill=False, microtower=True, radioflat=True, radiohill=True, radiotower=True)
print(len(o['net']), 'journeys,', len(o['sw']), 'files through the switch and 6 hills are right')
