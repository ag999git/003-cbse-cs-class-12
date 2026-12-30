"""The two See it parts of Chapter 13 against real programs in MySQL (30 Dec 2026).
1. fetch(): 200 random orders of fetchone() and fetchall() on a real cursor.
2. windows(): three changes, with and without commit(); after every line both tables are read, by the program's own
   connection and by a second one.   Run from the repository root:  py -3.12 -X utf8 tools/ch13_see_test.py"""
import json
import random
import subprocess

import ch13_common as C
from ch13_common import M, P, Server, ok

JS = (C.ROOT / 'book' / 'assets' / 'javascripts' / 'ch13-see.js').as_posix()


def node(code, data):
    return json.loads(subprocess.run(['node', '-e', f'const S=require({json.dumps(JS)}),D=JSON.parse(require("fs").readFileSync(0));' + code],
                                     input=json.dumps(data), capture_output=True, text=True, encoding='utf-8', check=True).stdout)


def connect(**k):
    return M.connect(host=P.S.HOST, port=P.S.PORT, user='root', password='', database='Store', **k)


Q = 'SELECT PCode, PName, Price FROM PRODUCT'
random.seed(13)
with Server() as srv:
    srv.fresh()
    con = connect()
    cur = con.cursor()
    cur.execute(Q)
    rows = cur.fetchall()
    con.close()
    seqs, real = [], []
    for i in range(200):
        s = [random.choice(['fetchone'] * 4 + ['fetchall']) for _ in range(random.randint(1, 9))]
        con = connect()
        cur = con.cursor()
        cur.execute(Q)
        real.append([repr(getattr(cur, c)()) for c in s])
        seqs.append(s)
        con.close()
    mine = node('console.log(JSON.stringify(D.s.map(s=>{let l=D.r;return s.map(c=>{const x=S.fetch(l,c);l=x.left;return x.value})})))', {'s': seqs, 'r': rows})
    for s, a, b in zip(seqs, real, mine):
        ok(a == b, (s, a, b))
    n = 0
    for ch in ('add', 'price', 'remove'):
        for commit in (True, False):
            srv.fresh()
            q = node(f'console.log(JSON.stringify(S.CHANGES.{ch}.q))', {})
            js = node(f'const c={str(commit).lower()};console.log(JSON.stringify(S.lines("{ch}",c).map((_,i)=>S.windows(D,"{ch}",c,i+1))))', rows)
            steps = ['connect', 'cursor', 'query', 'execute'] + ['commit'] * commit + ['close']
            ok(len(js) == len(steps))
            second = connect(autocommit=True)          # like the mysql> prompt
            sc = second.cursor()
            prog = pc = None
            for st, w in zip(steps, js):
                if st == 'connect':
                    prog = connect()
                    pc = prog.cursor()
                elif st == 'execute':
                    pc.execute(q)
                elif st == 'commit':
                    prog.commit()
                elif st == 'close':
                    prog.close()
                    prog = None
                seen = None
                if prog:
                    look = prog.cursor()
                    look.execute(Q)
                    seen = look.fetchall()
                sc.execute(Q)
                other = sc.fetchall()
                ok(w['mine'] == (seen and [list(r) for r in seen]), (ch, commit, st, 'program', seen, w['mine']))
                ok(w['other'] == [list(r) for r in other], (ch, commit, st, 'second window', other, w['other']))
                n += 1
            second.close()
print(f'{len(seqs)} orders of calls and {n} states of the two windows compared with MySQL: 0 different')
