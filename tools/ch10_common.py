"""Chapter 10 Database concepts, online pages: what every generator shares (28 Dec 2026; online plan
01-chapters/ch10-database-concepts/ch10-online-plan-v1.md, O10-1 to O10-9 approved).
Pages go to book/unit-3/010-ch10-database-concepts/. Imported, never run.

The book's folder: this website may be a copy outside the book's folder (Chapters 10 to 13 are made on the branch
sql-chapters). The folder is found in this order: the environment variable BOOK_ROOT; two folders above this website
(Anurag's copy); OneDrive/Python-CBSE-XII in the user's own folder.
The answers about tables are checked in MySQL, on the book's own server (50-tools/sql/store_data_v2.py)."""
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_tries = [Path(os.environ['BOOK_ROOT'])] if os.environ.get('BOOK_ROOT') else []
_tries += [ROOT.parent.parent, Path.home() / 'OneDrive' / 'Python-CBSE-XII']
PROJECT = next(p for p in _tries if (p / '01-chapters').is_dir())
CH = PROJECT / '01-chapters' / 'ch10-database-concepts'
D = ROOT / 'book' / 'unit-3' / '010-ch10-database-concepts'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch10'
for p in (D / 'questions', IMG):
    p.mkdir(parents=True, exist_ok=True)
sys.path[:0] = [str(PROJECT / '50-tools'), str(PROJECT / '50-tools' / 'sql')]
FOOT = '\n---\n\n*Every table with keys on this page was made in MySQL, and every answer about it was checked there.*\n'
checks = [0]
MD = max(CH.glob('ch10-database-concepts-v*.md'),
         key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1))).read_text(encoding='utf-8')


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 10 · {label}. {intro}.*\n\n'


def write(name, text, foot=False):
    (D / name).write_text(text.rstrip('\n') + '\n' + (FOOT if foot else ''), encoding='utf-8')
    print('wrote', name)


def table(header, rows, align=None):
    sep = [{'l': '---', 'c': ':-:'}[a] for a in (align or 'l' * len(header))]
    out = ['| ' + ' | '.join(header) + ' |', '| ' + ' | '.join(sep) + ' |']
    for r in rows:
        ok(len(r) == len(header), r)
        out.append('| ' + ' | '.join('' if x is None else str(x) for x in r) + ' |')
    return '\n'.join(out) + '\n\n'


def fold(md, title='Answer'):
    """A folded answer (pymdownx.details): closed until the student opens it."""
    return f'??? success "{title}"\n\n' + ''.join('    ' + l + '\n' if l else '\n' for l in md.rstrip('\n').split('\n')) + '\n'


def fig(name, alt, caption, width=680):
    ok((IMG / name).exists(), name)
    return f'![{alt}](../../assets/images/ch10/{name}){{ width="{width}" }}\n\n*{caption}*\n\n'


def scheme(name, cols):
    return f'`{name}({", ".join(cols)})`'


def make(db, name, cols, rows, unique=(), optional=(), pk=(), fk=None):
    """Make a table in MySQL. unique: attributes that cannot repeat; optional: attributes that may be NULL;
    pk: the primary key; fk: {attribute: (table, attribute)}. Every row shown must be accepted."""
    q = lambda c: f'`{c}`'
    lines = [f'{q(c)} VARCHAR(60){"" if c in optional else " NOT NULL"}{" UNIQUE" if c in unique and tuple(pk) != (c,) else ""}'
             for c in cols]
    if pk:
        lines.append('PRIMARY KEY (' + ','.join(map(q, pk)) + ')')
    for c, (t, a) in (fk or {}).items():
        lines.append(f'FOREIGN KEY ({q(c)}) REFERENCES `x_{t}`({q(a)})')
    db.query(f'CREATE TABLE `x_{name}` (' + ', '.join(lines) + ')')
    if rows:
        db.query(f'INSERT INTO `x_{name}` VALUES ' + ', '.join(map(values, rows)))
    ok(db.query(f'SELECT COUNT(*) FROM `x_{name}`') == [[str(len(rows))]], name)


def values(r):
    return '(' + ', '.join('NULL' if v == 'NULL' else "'" + str(v).replace("'", "''") + "'" for v in r) + ')'


def candidates(db, name):
    """The attributes that alone can identify every row, by the rules given to MySQL: no repeats, never NULL."""
    return [c for c, null, uniq in db.columns(f'x_{name}') if uniq and not null]
