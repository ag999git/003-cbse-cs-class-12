"""Chapter 13 Python with MySQL, online pages: what every generator shares (30 Dec 2026; online plan
01-chapters/ch13-python-with-mysql/ch13-online-plan-v1.md, O13-1 to O13-10 approved).
Pages go to book/unit-3/040-ch13-python-with-mysql/. The server and the boxes are those of Chapter 11; every program is
run by the runner of the printed chapter (50-tools/sql/run_python_mysql_v1.py). Imported, never run."""
import re
import sys

from ch11_common import PROJECT, R, ROOT, Server, box, checks, fold, item, ok, sql, table  # noqa: F401

import run_python_mysql_v1 as P  # noqa: E402

CH = PROJECT / '01-chapters' / 'ch13-python-with-mysql'
D = ROOT / 'book' / 'unit-3' / '040-ch13-python-with-mysql'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch13'
PY = ROOT / 'book' / 'assets' / 'python'
for p in (D, PY):
    p.mkdir(parents=True, exist_ok=True)
FOOT = '\n---\n\n*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*\n'
MD = max(CH.glob('ch13-python-with-mysql-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1))).read_text(encoding='utf-8')


def head(title, sec, intro):
    return f'# {title}\n\n*Chapter 13 · section {sec}. {intro}*\n\n'


def write(name, text, foot=True):
    (D / name).write_text(text.rstrip('\n') + '\n' + (FOOT if foot else ''), encoding='utf-8', newline='\n')
    print('wrote', name)


def code(src):
    return f'```python\n{src}\n```\n\n'


def run(src, typed=(), changes=False, kind='output'):
    """The lines that the program prints. changes: must it change the tables, as another client sees them?"""
    before = P.tables()
    k, out = P.run_program(src, list(typed), False)
    ok(k == kind, (src, k, out))
    ok((P.tables() != before) == changes, ('changed the tables' if not changes else 'nothing changed: commit()?', src))
    return out


def program(src, typed=(), changes=False):
    return code(src) + '*Output:*\n\n' + box(run(src, typed, changes))


def download(name, src):
    (PY / name).write_text(src + '\n', encoding='utf-8', newline='\n')
    return f'[{name}](../../assets/python/{name}){{ download="{name}" }}'


def make(pages):
    want = sys.argv[1:]
    with Server() as srv:
        for sec, f in pages.items():
            if not want or sec in want:
                f(srv)
    print(checks[0], 'checks passed')
