"""Chapter 12 SQL 2, online pages: what every generator shares (29 Dec 2026; online plan
01-chapters/ch12-sql-2/ch12-online-plan-v1.md, O12-1 to O12-8 approved). Pages go to book/unit-3/030-ch12-sql-2/.
The server, the store and the boxes are those of Chapter 11 (ch11_common.py). Imported, never run."""
import re
import sys

from ch11_common import FOOT, PROJECT, ROOT, Server, box, checks, count, fold, item, ok, sql, table  # noqa: F401
from ch11_common import three_tables as _three

CH = PROJECT / '01-chapters' / 'ch12-sql-2'
D = ROOT / 'book' / 'unit-3' / '030-ch12-sql-2'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch12'
for p in (D, IMG):
    p.mkdir(parents=True, exist_ok=True)
MD = max(CH.glob('ch12-sql-2-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1))).read_text(encoding='utf-8')


def head(title, sec, intro):
    return f'# {title}\n\n*Chapter 12 · section {sec}. {intro}*\n\n'


def write(name, text, foot=True):
    (D / name).write_text(text.rstrip('\n') + '\n' + (FOOT if foot else ''), encoding='utf-8', newline='\n')
    print('wrote', name)


def fig(name, alt, caption, width=680):
    ok((IMG / name).exists(), name)
    return f'![{alt}](../../assets/images/ch12/{name}){{ width="{width}" }}\n\n*{caption}*\n\n'


def three_tables(srv):
    return _three(srv)


def shown(srv, names, title):
    """Other tables, folded or open: names of tables that the page has made with srv.fresh(extra)"""
    t = ''
    for n in names:
        kind, out = srv.go_on(f'SELECT * FROM {n};', rows=False)
        ok(kind == 'output', out)
        t += f'**{n}**\n\n' + box(out)
    return (f'### {title}\n\n' if title else '') + t


def make(pages):
    want = sys.argv[1:]
    with Server() as srv:
        for sec, f in pages.items():
            if not want or sec in want:
                f(srv)
    print(checks[0], 'checks passed')
