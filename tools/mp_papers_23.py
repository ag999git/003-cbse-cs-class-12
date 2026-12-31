"""Part D, Model papers 2 and 3 online (step 5f, 31 Dec 2026; plan part-d-online-plan-v1.md 3.7, OD-10 and OD-11).
Papers 2 and 3 are not printed in the book, so each page has the whole paper, with "Show the answer" under each
question (the marking scheme's answer, folded), the PDF of the paper in the book's look, the slot table of its
blueprint, and the files and MySQL tables its questions use.
Read from the newest 01-chapters/model-papers/model-paper-N-vK.md (Paper 3: v2, 31 Dec) (made by run_code_blocks.py and run_sql_blocks_v2.py, so every
output there was made by running the code), model-paper-N-blueprint-v1.md, the same version's PDF and tools/mpN-*.sql.
The data files are taken from the paper's own file boxes; the SQL files are run in MySQL 8.4 on the book's server.
Writes book/model-papers/paper-2.md, paper-3.md and their files in book/assets/model-papers/.
Run: py -3.12 -X utf8 tools/mp_papers_23.py"""
import ast
import contextlib
import io
import os
import pickle
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch11_common import PROJECT, R, ROOT, Server  # noqa: E402

MP = PROJECT / '01-chapters' / 'model-papers'
D = ROOT / 'book' / 'model-papers'
DL = ROOT / 'book' / 'assets' / 'model-papers'


def newest(n):
    """The newest made version of Model paper n: model-paper-n-vK.md."""
    fs = sorted(MP.glob(f'model-paper-{n}-v*.md'), key=lambda f: int(f.stem.rsplit('-v', 1)[1]))
    return fs[-1]
FAILS = []
CHECKS = [0]

PAPERS = {
    2: {'sql': 'mp2-books.sql', 'db': 'BOOKDB', 'setting': 'an online bookshop',
        'files': {'Reviews.txt': 'Question 29 B (a text file)'},
        'extra_sql': None,
        'sql_qs': 'Questions 14 to 16, 27, 32, 34 and 35'},
    3: {'sql': 'mp3-phones.sql', 'db': 'PHONEDB', 'setting': 'a phone shop and its service centre',
        'files': {'Jobs.txt': 'Question 29 (a text file)', 'Phones.csv': 'Question 33 (a CSV file)',
                  'Stock.dat': 'Question 36 (a binary file of records)'},
        'extra_sql': ('mp3-q27.sql', 'the table `SPARE` of Question 27, without its primary key'),
        'sql_qs': 'Questions 14 to 16, 32, 34 and 35'},
}


def ok(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


# ------------------------------------------------------------------ the book's markup, block by block
def blocks(text):
    """The blocks of the markup: a fenced code block, a ::: container and a paragraph are each one block."""
    lines, out, i = text.split('\n'), [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith('```'):
            j = i + 1
            while not lines[j].startswith('```'):
                j += 1
            out.append('\n'.join(lines[i:j + 1]))
            i = j + 1
        elif ln.startswith(':::') and ln.strip() != ':::':
            if ln.strip() == '::: newpage':
                out.append(ln)
                i += 1
                continue
            j, inside = i + 1, False
            while True:
                if lines[j].startswith('```'):
                    inside = not inside
                elif lines[j].strip() == ':::' and not inside:
                    break
                j += 1
            out.append('\n'.join(lines[i:j + 1]))
            i = j + 1
        else:
            j = i
            while j < len(lines) and lines[j].strip() and not lines[j].startswith(('```', ':::')):
                j += 1
            out.append('\n'.join(lines[i:j]))
            i = j
    return out


def fence(b):
    """A fenced block of the book as one for the website: a title for a program's file, its output and a file."""
    head, body = b.split('\n', 1)
    body = body.rsplit('```', 1)[0].rstrip('\n')
    m = re.match(r'```(\w+)\s*(?:\{(.*)\})?\s*$', head)
    lang, attrs = m[1], m[2] or ''
    num = ' linenums="1"' if re.search(r'\blines\b', attrs) else ''
    if lang == 'output':
        return f'```text title="Output"\n{body}\n```'
    if lang == 'file':
        name = re.search(r'name=(\S+)', attrs)[1]
        when = ' after the run' if re.search(r'\bafter\b', attrs) else ''
        what = ': its records' if 'pickle' in attrs else ''
        return f'```text title="{name}{when}{what}"\n{body}\n```'
    label = re.search(r'label=(\S+)', attrs)
    title = f' title="{label[1]}"' if label else ''
    return f'```{lang}{title}{num}\n{body}\n```'


def convert(bs):
    out = []
    for b in bs:
        first = b.split('\n', 1)[0]
        if first.startswith('{cols=') or first.strip() == '::: newpage':
            b = b.split('\n', 1)[1] if '\n' in b and first.startswith('{cols=') else ''
            if not b:
                continue
        if b.startswith('```'):
            out.append(fence(b))
        elif b.startswith('::: byte'):
            label = re.search(r'label="([^"]+)"', first)
            inner = convert(blocks(b.split('\n', 1)[1].rsplit(':::', 1)[0]))
            out.append(f'!!! tip "{label[1] if label else "Exam Byte"}"\n\n' + indent('\n\n'.join(inner)))
        elif b.startswith('::: columns'):
            inner = b.split('\n', 1)[1].rsplit(':::', 1)[0].replace('\n|||\n', '\n\n')
            out.extend(convert(blocks(inner)))
        else:
            ok(not b.startswith(':::'), ('a container not converted', first))
            out.append(b)
    return out


def indent(t):
    return '\n'.join(('    ' + ln) if ln.strip() else '' for ln in t.split('\n'))


# ------------------------------------------------------------------ the paper and its scheme
QSTART = re.compile(r'^\*\*(\d+)\.\*\*')


def questions(bs, cut_at_bytes=True):
    """[(None or the question's number, its blocks)] in order: what comes before a question has None. In the paper
    an Exam Byte stands between two questions; in the scheme it belongs to the answer it is in."""
    out = [[None, []]]
    for b in bs:
        m = QSTART.match(b)
        if m:
            out.append([int(m[1]), [b]])
        elif b.startswith('## ') or (cut_at_bytes and b.startswith('::: byte')):
            out.append([None, [b]])
        else:
            out[-1][1].append(b)
    return out


def scheme_answers(scheme):
    """{question: its answer, as website markdown} from the marking scheme."""
    ans = {}
    a = scheme.split('### Section A')[1].split('### Section B')[0]
    for ln in a.split('\n'):
        m = re.match(r'^\| (\d+) \| (.*?) \| (.*) \|$', ln)
        if m:
            ans[int(m[1])] = f'**Answer:** {m[2]}. *Why:* {m[3]}'
    ok(sorted(ans) == list(range(1, 22)), 'the 21 answers of Section A')
    a_bytes = [b for b in blocks(a) if b.startswith('::: byte')]   # an Exam Byte after the table: with answer 21
    if a_bytes:
        ans[21] += '\n\n' + '\n\n'.join(convert(a_bytes))
    rest = scheme.split('### Section B')[1].split('### Your marks')[0]
    rest = re.sub(r'^### Section [CDE]\n', '', rest, flags=re.M)
    for q, bs in questions(blocks(rest), cut_at_bytes=False):
        if q is None:
            ok(all(b.startswith('::: byte') for b in bs), ('scheme text outside an answer', bs[:1]))
            if bs:                                            # an Exam Byte before the first answer of Section B
                ans[21] += '\n\n' + '\n\n'.join(convert(bs))
            continue
        bs[0] = QSTART.sub('', bs[0]).lstrip()
        ans[q] = '\n\n'.join(convert(bs))
    ok(sorted(ans) == list(range(1, 38)), ('37 answers', sorted(ans)))
    return ans


def page_of(n):
    cfg = PAPERS[n]
    md = newest(n).read_text(encoding='utf-8')
    paper, scheme = md.split('::: newpage', 1)
    ok('## Marking scheme' in scheme and '## Marking scheme' not in paper, 'the paper, then the scheme')
    ans = scheme_answers(scheme)
    intro_scheme = scheme.split('## Marking scheme')[1].split('### Section A')[0].strip()
    your = scheme.split('### Your marks')[1].strip()

    head, body = paper.split('## Section A', 1)
    hb = blocks(head)
    ok(hb[0] == f'# Model Paper {n}', 'the title')
    old = ('- The marking scheme follows the paper. Write the paper in three hours first, then mark it yourself.')
    rest_head = '\n\n'.join(hb[1:])
    ok(old in rest_head, 'the line on the marking scheme')
    rest_head = rest_head.replace(old, '- The answer of each question is folded under it, from the marking scheme: '
                                       'write the paper in three hours first, then open the answers and mark it.')
    parts, seen = [], []
    for q, bs in questions(blocks('## Section A' + body)):
        conv = convert(bs)
        if q is None:
            parts.extend(conv)
            continue
        seen.append(q)
        parts.extend(conv)
        parts.append('??? success "Show the answer"\n\n' + indent(ans[q]))
    ok(seen == list(range(1, 38)), ('37 questions in order', seen))
    # each question's marks, and an answer for every OR
    for q in range(22, 38):
        has_or = re.search(r'^\*\*' + str(q) + r'\.\*\* A\.', paper, re.M)
        if has_or:
            ok(re.search(r'(^|\n)(OR )?B\.', ans[q]), ('the answer of B of', q))
    return md, paper, rest_head, parts, intro_scheme, your, ans


# ------------------------------------------------------------------ the slot table (OD-11)
KIND = {'E': 'Easy', 'M': 'Medium', 'H': 'Hard'}
UNIT = {'1': 'Unit 1 · Python', '2': 'Unit 2 · Networks', '3': 'Unit 3 · Databases'}


def slots(blue, paper):
    part = blue.split('## 2. Question by question')[1].split('\n## ')[0]
    rows = []
    for ln in part.split('\n'):
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) != 10 or not re.match(r'^\d+( OR)?$', c[0]):
            continue
        q, sec, marks, unit, _book, _sub, _topic, typ, _often, diff = c
        if q.endswith('OR'):
            prev = rows[-1]
            ok(typ != '', ('the kind of', q))
            rows.append((q, '', prev[2], unit, typ, ''))
        else:
            rows.append((q, sec, marks, unit, typ, KIND[diff]))
    main = [r for r in rows if not r[0].endswith('OR')]
    ok([int(r[0]) for r in main] == list(range(1, 38)), '37 questions in the blueprint')
    ok(sum(int(r[2]) for r in main) == 70, '70 marks')
    by_unit = {}
    for r in main:
        by_unit[r[3]] = by_unit.get(r[3], 0) + int(r[2])
    ok(by_unit == {'1': 40, '2': 10, '3': 20}, ('units', by_unit))
    for r in main:
        m = re.search(r'^\*\*' + r[0] + r'\.\*\*.*?\[(\d)\]', paper, re.M | re.S)
        ok(m and m[1] == r[2], ('marks of', r[0]))
    for r in rows:
        if r[0].endswith('OR'):
            q = r[0].split()[0]
            block = paper.split(f'**{q}.**')[1].split(f'**{int(q) + 1}.**')[0]
            ok('\n\nOR\n\n' in block, ('an OR in the paper', r[0]))
    return '| Q | Section | Marks | Unit | Kind of question | Difficulty |\n|:-:|:-:|:-:|---|---|---|\n' + '\n'.join(
        f'| {q} | {s} | {m} | {UNIT[u]} | {k} | {d} |' for q, s, m, u, k, d in rows)


# ------------------------------------------------------------------ the files
def file_box(md, name):
    m = re.search(r'```file \{name=' + re.escape(name) + r'( pickle)?\}\n(.*?)```', md, re.S)
    ok(m, ('the file box of', name))
    return m[2], bool(m[1])


def downloads(n, md):
    cfg, made, shown = PAPERS[n], [], []
    for name in cfg['files']:
        text, pk = file_box(md, name)
        if not pk:
            (DL / name).write_text(text, encoding='utf-8', newline='\n')
            made.append(name)
            continue
        records = [ast.literal_eval(ln) for ln in text.strip().split('\n')]
        b = io.BytesIO()
        for r in records:
            pickle.dump(r, b)
        (DL / name).write_bytes(b.getvalue())
        maker = f'make_{Path(name).stem.lower()}.py'
        src = (f'# Makes {name}, the file of Model paper {n}, Question 36\nimport pickle\n\n'
               'records = [' + ',\n           '.join(repr(r) for r in records) + ']\n'
               f'with open("{name}", "wb") as f:\n    for rec in records:\n        pickle.dump(rec, f)\n'
               'print(len(records), "records written")\n')
        for ln in src.split('\n'):
            ok(len(ln) <= 72, ('72 characters', ln))
        (DL / maker).write_text(src, encoding='utf-8', newline='\n')
        here = os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            os.chdir(d)
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(src, {'__name__': '__main__'})
                ok(Path(name).read_bytes() == b.getvalue(), maker)
            finally:
                os.chdir(here)
        made += [name, maker]
        shown.append((maker, src))
    sqls = [(cfg['sql'], f'paper-{n}-tables.sql', cfg['db'])]
    if cfg['extra_sql']:
        sqls.append((cfg['extra_sql'][0], f'paper-{n}-q27.sql', None))
    counts = []
    with Server():
        for src_name, out_name, db in sqls:
            sql = (MP / 'tools' / src_name).read_text(encoding='utf-8')
            (DL / out_name).write_text(sql, encoding='utf-8', newline='\n')
            R.empty_server()
            k, out, _ = R.run(sql, None, False)
            ok(k == 'output', (out_name, out))
            if db:
                for t in re.findall(r'CREATE TABLE (\w+)', sql):
                    k, out, _ = R.run(f'SELECT COUNT(*) FROM {t};', db, False)
                    ok(k == 'output', out)
                    counts.append((t, int(re.search(r'\|\s+(\d+) \|', '\n'.join(out))[1])))
            made.append(out_name)
        R.empty_server()
    pdf = f'model-paper-{n}.pdf'
    shutil.copyfile(newest(n).with_suffix('.pdf'), DL / pdf)
    made.append(pdf)
    return made, shown, counts, sqls


# ------------------------------------------------------------------ the page
def write(n):
    cfg = PAPERS[n]
    md, paper, rest_head, parts, intro_scheme, your, ans = page_of(n)
    blue = (MP / f'model-paper-{n}-blueprint-v1.md').read_text(encoding='utf-8')
    slot = slots(blue, paper)
    made, shown, counts, sqls = downloads(n, md)
    dl = lambda f: f'[{f}](../assets/model-papers/{f}){{ download="{f}" }}'  # noqa: E731
    files = '\n'.join(f'- **{cfg["files"][f]}**: {dl(f)}' + (
        f', or make it yourself with {dl("make_" + Path(f).stem.lower() + ".py")}' if f.endswith('.dat') else '')
        + '.' for f in cfg['files'])
    t = [f'# Model paper {n}',
         f'*Model papers · Model paper {n}, online only: the whole paper, set in {cfg["setting"]}, with the answer of '
         f'each question folded under it, the paper as a PDF, and the files and tables its questions use.*',
         f'**How to use it.** Download the paper as a PDF ({dl(f"model-paper-{n}.pdf")}, the paper and then its '
         'marking scheme, in the look of the book) and write it in three hours, as in the examination, without the '
         'book. Or write it from this page, with every answer closed. Then run your programs on the files and your '
         'queries on the tables at the end of this page, and only then open the answers and mark your paper.',
         rest_head, *parts,
         '## Marking your paper',
         intro_scheme, your,
         '## The kind of question in each slot',
         'For each question: its section, its marks, its unit, the kind of question and how hard it is. An OR row is '
         'the internal choice of the question above it, for the same marks.',
         slot,
         '## The files and tables of the paper',
         files,
         'Put each file in the folder of your program before you run it. A program that changes its file changes '
         'your copy: download it again for a fresh start.']
    t += [f'`{name}`:\n\n```python\n{src.rstrip()}\n```' for name, src in shown]
    t.append(f'{dl(sqls[0][1])} makes the database `{cfg["db"]}` with the tables of {cfg["sql_qs"]}: '
             + ', '.join(f'{a} ({c} rows)' for a, c in counts) + '. In MySQL, `source` the file, as [MySQL: the '
             'first ten minutes](../get-started/mysql-first-ten-minutes.md) shows; run it again to undo the changes of '
             'an `UPDATE`, an `INSERT` or a `DELETE`.')
    if cfg['extra_sql']:
        t.append(f'{dl(sqls[1][1])} makes {cfg["extra_sql"][1]}, in a database of its own, so that you can try your '
                 '`ALTER TABLE`.')
    t += ['---',
          '*Every output on this page was made by running the code with Python 3.12 and the queries with MySQL 8.4, '
          'on these files and tables.*',
          '**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE '
          f'Class XII* (Trividya), Model paper {n} (online).']
    page = '\n\n'.join(t) + '\n'
    # the page's own checks
    ok(page.count('??? success "Show the answer"') == 37, '37 answers folded')
    ok(page.count('!!! tip "') == md.count('\n::: byte'), ('every Exam Byte on the page', n))
    ok('Model Paper' not in page.replace(f'Model paper {n}', ''), 'one spelling of the title')
    for bad in (':::', '{lines', '{nobox', '{name=', '|||', '{cols=', 'Asked in'):
        ok(bad not in page, ('left in the page', bad))
    infence, pad = False, 0
    for ln in page.split('\n'):
        if ln.strip().startswith('```'):
            infence, pad = not infence, len(ln) - len(ln.lstrip(' '))
            continue
        if infence:
            ok(len(ln) - pad <= 72, ('a code line over 72 characters', n, ln))
    ok(not infence, 'the fences close')
    (D / f'paper-{n}.md').write_text(page, encoding='utf-8', newline='\n')
    print(f'paper-{n}.md:', len(page.split('\n')), 'lines;', ', '.join(made))


def main():
    D.mkdir(parents=True, exist_ok=True)
    DL.mkdir(parents=True, exist_ok=True)
    for n in PAPERS:
        write(n)
    print(CHECKS[0], 'checks;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
