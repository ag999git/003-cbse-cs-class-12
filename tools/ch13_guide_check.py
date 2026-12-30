"""Checks of the guide page Connect Python to MySQL (30 Dec 2026): the letters of the pictures against the tables; the two
programs on the page are the files to download, and give what the pictures show; every message is caused on purpose; no
private word on the pages or in the downloads.  Run from the repository root:  py -3.12 -X utf8 tools/ch13_guide_check.py"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import ch13_common as C
from ch13_common import P, Server, ok, run

G = C.ROOT / 'book' / 'get-started'
t = (G / 'connect-python-to-mysql.md').read_text(encoding='utf-8')
src = (C.ROOT / 'tools' / 'ch13_guide_pictures.py').read_text(encoding='utf-8')
letters = {m[1]: re.findall(r"\('([A-J])', \d", m[2]) for m in re.finditer(r"^shot\('([\w-]+)'(.*)$", src, re.M)}
used = []
for m in re.finditer(r'gs-pm-([\w-]+)\.png\)?\{', t):
    after = t[m.end():]
    after = after[:re.search(r'\n!\[|\n\[!\[|\n#|\Z', after).start()]
    ok(re.findall(r'^\| \*\*([A-J])\*\* \|', after, re.M) == letters[m[1]], m[1])
    used.append(m[1])
ok(sorted(used) == sorted(letters), used)
blocks = re.findall(r'```python\n(.*?)\n```', t, re.S)
files = [(C.PY / n).read_text(encoding='utf-8').rstrip('\n') for n in ('test_connection.py', 'show_products.py')]
ok(blocks == files, 'the programs on the page are not the files')


def last(prog, name='t.py'):
    with tempfile.TemporaryDirectory() as d:
        Path(d, name).write_text(prog, encoding='utf-8')
        p = subprocess.run([sys.executable, name], capture_output=True, text=True, cwd=d)
    return (p.stdout + p.stderr).strip().split('\n')[-1]


with Server() as srv:
    srv.fresh()
    ok(run(files[0]) == ['Connected: True'], 'test')
    out = run(files[1])
    ok(len(out) == 7 and out[0] == 'P201 Plain T-shirt 499' and out[-1] == 'Products found: 6', out)
    ok([l.split()[-1] for l in run(files[1].replace('Price', 'Size'))[:6]] == ['M', 'L', 'XL', 'M', 'L', 'L'], 'Size')
    k, e = P.run_program(files[0], [], True)
    ok(k == 'error' and "1045 (28000): Access denied for user 'root'@'localhost' (using password: YES)" in e[-1], e)
    ok("1045 (28000): Access denied for user 'root'@'localhost' (using password: YES)" in t, '1045 on the page')
    e = run(files[0].replace('Store', 'Stor'), kind='error')
    ok(e[-1].endswith("1049 (42000): Unknown database 'stor'") and "1049 (42000): Unknown database 'stor'" in t, e)
e = last(files[0].replace('host="localhost"', 'host="localhost", port=3399'))
ok("2003" in e and "Can't connect to MySQL server on 'localhost:3399'" in e, e)
e = last(files[0].replace('localhost', 'lokalhost'))
ok('2003' in e, e)
e = last(files[0], 'mysql.py')
ok(e in t, e)
e = subprocess.run([sys.executable, '-I', '-S', '-c', 'import mysql.connector'], capture_output=True, text=True).stderr.strip().split('\n')[-1]
ok(e in t, e)
private = '|'.join([re.escape(os.environ[k]) for k in ('USERNAME', 'COMPUTERNAME') if os.environ.get(k)] + ['DESKTOP-', 'O13-', '@@'])
for f in [G / 'connect-python-to-mysql.md', *C.D.rglob('*.md'), *C.PY.glob('*.py')]:
    s = f.read_text(encoding='utf-8')
    ok(not re.search(private, s, re.I), f.name)
    if f.suffix == '.py':
        ok(re.findall(r'password="(.*?)"', s) == ['your_password'], f.name)
print(C.checks[0], 'checks, 0 problems')
