"""Checks of the six pages of the MySQL guide (29 Dec 2026):
1. the letters in every picture (from mysql_guide_pictures.py) are exactly the letters of the table under it;
2. every picture of the guide is used, and every picture used exists;
3. the statements of the pages are run in MySQL (the book's own server) and give the outputs and messages printed there;
4. no private word (Windows user name, computer name) stands on a page.
Run from the repository root:  py -3.12 -X utf8 tools/mysql_guide_check.py"""
import os
import re
import subprocess
import tempfile
from pathlib import Path

import ch10_common as C

# this computer's own names (never written here) and internal codes
PRIVATE = '|'.join([re.escape(os.environ[k]) for k in ('USERNAME', 'COMPUTERNAME') if os.environ.get(k)] + ['DESKTOP-', 'O11-', '@@'])

G = C.ROOT / 'book' / 'get-started'
IMG = C.ROOT / 'book' / 'assets' / 'images' / 'get-started'
PAGES = ['where-will-i-type-sql', 'install-mysql', 'mysql-first-ten-minutes', 'install-mysql-workbench', 'mysql-workbench',
         'mysql-when-things-go-wrong']
text = {p: (G / f'{p}.md').read_text(encoding='utf-8') for p in PAGES}
n, bad = 0, []


def ok(cond, what):
    global n
    n += 1
    if not cond:
        bad.append(what)


# 1 and 2
src = (C.ROOT / 'tools' / 'mysql_guide_pictures.py').read_text(encoding='utf-8')
letters = {}
for m in re.finditer(r"^(?:shot|services)\('([\w-]+)'(.*?)(?=^\S|\Z)", src, re.M | re.S):
    letters[m[1]] = sorted(set(re.findall(r"\('([A-J])', \d", m[2])))
letters['19-permission'], letters['48-menus'] = ['A', 'B'], []
used = set()
for p, t in text.items():
    for m in re.finditer(r'gs-(my|flow)-([\w-]+)\.png\)?\{', t):
        name = m[2]
        ok((IMG / f'gs-{m[1]}-{name}.png').exists(), (p, 'no picture', name))
        if m[1] == 'flow':
            continue
        used.add(name)
        after = t[m.end():]
        after = after[:re.search(r'\n!\[|\n\[!\[|\n#|\Z', after).start()]
        rows = re.findall(r'^\| \*\*([A-J])\*\* \|', after, re.M)
        ok(rows == letters.get(name), (p, name, 'picture', letters.get(name), 'table', rows))
have = {f.stem[6:] for f in IMG.glob('gs-my-*.png')}
ok(have == used, ('not used', have - used, 'missing', used - have))

# 3
import store_data_v2 as d2  # noqa: E402
S = d2.S
STORE = (C.ROOT / 'book' / 'assets' / 'sql' / 'store.sql').as_posix()


def run(q, db=None):
    p = subprocess.run([S.program('mysql'), *S.CONNECT, '-t', '--force', '-vvv', *([f'--database={db}'] if db else [])],
                       input=q, capture_output=True, text=True, encoding='utf-8')
    return p.stdout + p.stderr


def tidy(s):
    return re.sub(r' \(\d+\.\d\d sec\)', '', s).strip()


ten = text['mysql-first-ten-minutes']
with d2.store():
    run(f'source {STORE}')
    for m in re.finditer(r'```sql\n([^`]+?)\n```(.*?)(?=```sql|\n## )', ten, re.S):
        q = m[1]
        for out in re.findall(r'```text\n(\+-.*?)\n```', m[2], re.S)[:1]:
            if q.startswith('SHOW DATABASES'):
                continue                      # the book's own server holds more databases; seen on the new installation
            ok(tidy(out) in tidy(run(q, 'store')), ('output', q))
    ok('Empty set' in run("SELECT * FROM CUSTOMER WHERE City = 'Pune;\n';", 'store'), 'Empty set')
    with tempfile.TemporaryDirectory() as t:
        f = Path(t).as_posix() + '/w.txt'
        for _ in range(2):
            run(f'tee {f}\nSHOW TABLES;\nnotee\nSELECT 1;', 'store')
        w = Path(f).read_text(encoding='utf-8')
        ok(w.count('Tables_in_store') == 2 and 'SELECT 1' not in w, 'tee adds at the end; notee stops')
        r = run(f'source {Path(t).as_posix()}/stor.sql')
        ok(re.search(r"Failed to open file '.*stor\.sql', error: 2", r), r)
    ok('Tables_in_store' not in run('SELECT * FROM CUSTOMER\n\\c\n', 'store') and 'ERROR' not in run('SELECT * FROM\n\\c\n', 'store'), 'backslash c')
    ok('ERROR' not in run("SELECT * FROM CUSTOMER WHERE City = 'Pune;\n'\\c\n", 'store'), 'quote backslash c')
    wrong = text['mysql-when-things-go-wrong']
    for q, db in (('SELECT * FORM PRODUCT;', 'store'), ('SELECT * FROM PRODUCT;', None), ('USE stor;', None),
                  ('SELECT * FROM PRODUCTS;', 'store'), ('SELECT PNam FROM PRODUCT;', 'store'), ('CREATE DATABASE store;', None),
                  ("INSERT INTO PRODUCT VALUES ('P201','Cap','Cap','M',299);", 'store')):
        e = re.search(r'ERROR (\d+ \(\w+\)) at line \d+: (.*?)(?: near .*)?$', run(q, db), re.M)
        ok(e and f'ERROR {e[1]}: {e[2].split(';')[0][:40]}' in wrong, (q, e and e[0]))
    r = run("SELECT * FROM Store.PRODUCT WHERE PName = 'Slim Jeans';\nUPDATE Store.PRODUCT SET Price = 1599 WHERE PName = 'Slim Jeans';\nDESCRIBE Store.PRODUCT;")
    ok('ERROR' not in r and '1 row in set' in r and 'Changed: 1' in r, 'UPDATE')
    ok('near \'FORM Store.PRODUCT\' at line 1' in run('SELECT * FORM Store.PRODUCT;'), '1064')
# 4
for p, t in text.items():
    ok(not re.search(PRIVATE, t, re.I), (p, 'private or internal word'))
print(n, 'checks,', len(bad), 'problems')
for b in bad:
    print('  ', b)
