"""Chapter 11 SQL 1, online pages: what every generator shares (29 Dec 2026; online plan
01-chapters/ch11-sql-1/ch11-online-plan-v1.md, O11-1 to O11-10 approved). Pages go to book/unit-3/020-ch11-sql-1/.
Every result box is what MySQL prints: it is filled by running the statement on the book's own server while the page is made.
Imported, never run."""
import re
import sys
from pathlib import Path

from ch10_common import PROJECT, ROOT, fold, table  # noqa: F401  (finds the book's folder; sets the paths of the tools)

import mysql_server_v1 as S  # noqa: E402
import run_sql_blocks_v2 as R  # noqa: E402

CH = PROJECT / '01-chapters' / 'ch11-sql-1'
D = ROOT / 'book' / 'unit-3' / '020-ch11-sql-1'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch11'
for p in (D / 'questions', IMG):
    p.mkdir(parents=True, exist_ok=True)
STORE = PROJECT / '50-tools' / 'sql' / 'store-v2.sql'
FOOT = '\n---\n\n*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*\n'
MD = max(CH.glob('ch11-sql-1-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1))).read_text(encoding='utf-8')
checks = [0]


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def head(title, sec, intro):
    return f'# {title}\n\n*Chapter 11 · section {sec}. {intro}*\n\n'


def write(name, text, foot=True):
    (D / name).write_text(text.rstrip('\n') + '\n' + (FOOT if foot else ''), encoding='utf-8', newline='\n')
    print('wrote', name)


def fig(name, alt, caption, width=680):
    ok((IMG / name).exists(), name)
    return f'![{alt}](../../assets/images/ch11/{name}){{ width="{width}" }}\n\n*{caption}*\n\n'


def sql(q):
    return f'```sql\n{q}\n```\n\n'


def box(lines):
    return '```text\n' + '\n'.join(lines) + '\n```\n\n'


class Server:
    """The store on the book's server. fresh() makes the three tables new; a changed store is made new before the next use."""
    def __enter__(self):
        self.cm = S.server()
        self.cm.__enter__()
        self.dirty = self.first = True
        return self

    def __exit__(self, *a):
        R.empty_server()
        return self.cm.__exit__(*a)

    def fresh(self, extra=''):
        if self.first:                      # the first time every old database goes; later one call makes the store new
            R.empty_server()
            self.first = False
        kind, out, _ = R.run('DROP DATABASE IF EXISTS store;\n' + STORE.read_text(encoding='utf-8-sig'), None)
        ok(kind == 'output', out)
        if extra:
            kind, out, _ = R.run(extra, 'store')
            ok(kind == 'output', (extra, out))
        self.dirty = bool(extra)

    def run(self, q, rows=True):
        """(kind, lines) of one or more statements; the store is made fresh first if something was changed before"""
        if self.dirty:
            self.fresh()
        kind, out, _ = R.run(q, 'store', rows)
        if not re.match(r'\s*(SELECT|DESC|SHOW)', q, re.I):
            self.dirty = True
        return kind, out

    def go_on(self, q, rows=True):
        """like run, but on the store as the statements before left it"""
        kind, out, _ = R.run(q, 'store', rows)
        self.dirty = True
        return kind, out

    def answer(self, q, n=None):
        """the statement and its result box; n: the number of rows it must give (or change)"""
        kind, out = self.run(q)
        ok(kind == 'output', (q, out))
        if n is not None:
            ok(count(out) == n, (q, n, out))
        return sql(q) + box(out)


def count(out):
    if out[-1:] == ['Empty set'] or out == ['Empty set']:
        return 0
    m = [re.match(r'(?:Query OK, )?(\d+) rows? (?:in set|affected)', l) for l in out]
    return [int(x[1]) for x in m if x][-1]


def three_tables(srv):
    """The store's tables, folded, for looking up while practising."""
    t = ''.join(f'**{n}**\n\n' + box(srv.run(f'SELECT * FROM {n};', rows=False)[1]) for n in ('CUSTOMER', 'PRODUCT', 'ORDERS'))
    return '??? info "The three tables of the store (open them while you practise)"\n\n' + ''.join('    ' + l + '\n' if l else '\n' for l in t.rstrip('\n').split('\n')) + '\n'


def item(i, question, answer):
    return f'**{i}.** {question}\n\n' + fold(answer)


def make(pages):
    """Make all the pages of a script, or only those whose section numbers are given: ... ch11_pages_a.py 11.3 11.4"""
    want = sys.argv[1:]
    with Server() as srv:
        for sec, f in pages.items():
            if not want or sec in want:
                f(srv)
    print(checks[0], 'checks passed')
