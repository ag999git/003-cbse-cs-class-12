"""Chapter 13 Python with MySQL, online pages: what every generator shares (30 Dec 2026; online plan
01-chapters/ch13-python-with-mysql/ch13-online-plan-v1.md, O13-1 to O13-10 approved).
Pages go to book/unit-3/040-ch13-python-with-mysql/. The server and the boxes are those of Chapter 11; every program is
run by the runner of the printed chapter (50-tools/sql/run_python_mysql_v1.py). Imported, never run."""
import builtins
import contextlib
import io
import re
import sys
import traceback

import mysql.connector as M

from ch11_common import PROJECT, R, ROOT, Server, box, checks, fold, item, ok, sql, table  # noqa: F401

import run_python_mysql_v1 as P  # noqa: E402
from watermark_v1 import verify  # noqa: E402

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


def quick(src, typed=()):
    """(kind, lines): like the runner of the printed chapter, but inside this Python, so a hundred programs take seconds.
    Every connection that the program leaves open is closed, and what it did not commit is lost, as when a program ends.
    The downloads are run by the runner itself, as programs of their own (own_process)."""
    real, opened, left, buf = M.connect, [], list(typed), io.StringIO()

    def connect(**k):
        given = {'password' if n == 'passwd' else n for n in k}
        assert given == {'host', 'user', 'password', 'database'} and k['host'] == 'localhost', k
        bad = k['password'] == 'wrong_password'
        con = real(host=P.S.HOST, port=P.S.PORT, user='root', password='x' if bad else '', database=k['database'])
        opened.append(con)
        return con

    def ask(prompt=''):
        v = left.pop(0)
        print(prompt + v)
        return v
    M.connect, builtins_input, builtins.input = connect, builtins.input, ask
    kind = 'output'
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(src + '\n', 'program.py', 'exec'), {'__name__': '__main__'})
    except Exception as e:
        kind = 'error'
        print(traceback.format_exception_only(e)[-1].strip(), file=buf)
    finally:
        M.connect, builtins.input = real, builtins_input
        for c in opened:
            c.close()
    ok(not left, ('not all typed values were asked for', src))
    return kind, [l.rstrip() for l in buf.getvalue().rstrip('\n').split('\n')] if buf.getvalue().strip() else []


def run(src, typed=(), changes=False, kind='output', own_process=False):
    """The lines that the program prints. changes: must it change the tables, as another client sees them?"""
    before = P.tables()
    k, out = P.run_program(src, list(typed), False) if own_process else quick(src, typed)
    ok(k == kind, (src, k, out))
    ok((P.tables() != before) == changes, ('changed the tables' if not changes else 'nothing changed: commit()?', src))
    return out


def program(src, typed=(), changes=False):
    return code(src) + '*Output:*\n\n' + box(run(src, typed, changes))


def fig(name, alt, caption, width=680):
    """A figure of the printed chapter (600 dpi, marked), copied from the chapter's folder."""
    IMG.mkdir(parents=True, exist_ok=True)
    ok(verify(CH / 'images' / name)[0], name)
    (IMG / name).write_bytes((CH / 'images' / name).read_bytes())
    return f'![{alt}](../../assets/images/ch13/{name}){{ width="{width}" }}\n\n*{caption}*\n\n'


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
