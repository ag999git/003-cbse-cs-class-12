"""ch09-net.js against Python (31 Dec 2026): every possible set of broken parts in the bus, the star and the tree, and the
journey of the three messages.   From the repository root:  py -3.12 -X utf8 tools/ch09_test.py"""
import itertools
import json
import re
import subprocess

js = r"""const c=require('./book/assets/javascripts/ch09-net.js');const o={steps:c.STEPS,shapes:{}};
for(const s in c.NET){const n=c.NET[s],ids=n.parts.map(p=>p.id),r=[];for(let b=0;b<1<<ids.length;b++){const x=ids.filter((_,i)=>b>>i&1);r.push([x,c.groups(s,x),c.tell(s,x)])}
o.shapes[s]={pcs:n.pcs,ids,r,why:ids.map(i=>[i,c.why(s,i)])}}console.log(JSON.stringify(o))"""
o = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, encoding='utf-8', check=True).stdout)


def reach(shape, broken, a, b):
    """written from the rules of section 9.2, without a search: which parts must be whole on the way from a to b?"""
    need = {a, b}
    if shape == 'bus':
        need |= {'main'}
    elif shape == 'star':
        need |= {'switch'}
    else:
        g = [1 if x in ('Carol', 'Dave', 'Frank') else 2 for x in (a, b)]
        need |= {f'switch {i}' for i in g}
        if g[0] != g[1]:
            need |= {'main', 'up 1', 'up 2'}
    return not need & set(broken)


count = 0
for shape, parts in (('bus', 6), ('star', 6), ('tree', 11)):
    s = o['shapes'][shape]
    assert len(s['ids']) == parts and len(s['r']) == 2 ** parts
    for broken, groups, say in s['r']:
        count += 1
        assert sorted(sum(groups, [])) == sorted(s['pcs'])
        of = {w: i for i, g in enumerate(groups) for w in g}
        for a, b in itertools.combinations(s['pcs'], 2):
            assert (of[a] == of[b]) == reach(shape, broken, a, b), (shape, broken, a, b)
        alone = {g[0] for g in groups if len(g) == 1}
        if not broken:
            assert 'Nothing is broken' in say
        elif len(alone) == len(s['pcs']):
            assert 'whole network stops' in say
        else:
            for m in re.findall(r'([A-Z][A-Za-z, ]*?) still reach each other', say):
                assert sorted(re.findall(r'[A-Z][a-z]+', m)) in [sorted(g) for g in groups], say
            cut = re.search(r'other\.(?: But[^.]*\.)? ([A-Z][^.]*?) (?:is|are) cut off\.$', say)
            assert (set(re.findall(r'[A-Z][a-z]+', cut[1])) if cut else set()) == alone, say
single = {(s, b[0]): t for s in o['shapes'] for b, _, t in o['shapes'][s]['r'] if len(b) == 1}
stop = {k for k, t in single.items() if 'whole network stops' in t}
assert stop == {('bus', 'main'), ('star', 'switch')}, stop                     # the weak points printed in the book
WAY = dict(call=[('C', 'R', 'VoIP'), ('R', 'C', 'VoIP')], web=[('C', 'R', 'HTTPS'), ('R', 'C', 'HTTPS')],
           mail=[('C', '1', 'SMTP'), ('1', '2', 'SMTP'), ('R', '2', 'POP3'), ('2', 'R', 'POP3')])      # as in Figure 9.5
for m, way in WAY.items():
    assert [(x[m][1], x[m][0], x[m][2]) for x in o['steps'] if x[m][2]] == way, m
print(count, 'sets of broken parts and', len(o['steps']), 'steps of the three messages are right')
