"""Part D, the model papers online (step 5e, 31 Dec 2026; plan part-d-online-plan-v1.md, 3.7, OD-9 and OD-11).
Paper 1 is printed in the book, so its page is short (OD-9, the copying rule): what it covers, its slot table (unit,
kind of question, marks, difficulty; OD-11), and the data of Questions 29, 33 and 36 and its MySQL tables, to run
one's own answers. Nothing of the paper's text or answers is copied.
The data are read from 01-chapters/model-papers/model-paper-1-v1.md (the files the marking scheme runs on) and
tools/mp1-store.sql; the slot table from model-paper-1-blueprint-v1.md, checked against the paper (its marks and
sections). The book's own answers are run here on the downloads, and must print what the marking scheme prints; the
SQL file is run in MySQL 8.4 on the book's server. Papers 2 and 3 come in 5f.
Writes book/model-papers/paper-1.md and book/assets/model-papers/. Run: py -3.12 -X utf8 tools/mp_papers.py"""
import ast
import contextlib
import io
import os
import pickle
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch11_common import PROJECT, R, ROOT, Server  # noqa: E402

MP = PROJECT / '01-chapters' / 'model-papers'
PAPER = (MP / 'model-paper-1-v1.md').read_text(encoding='utf-8')
BLUE = (MP / 'model-paper-1-blueprint-v1.md').read_text(encoding='utf-8')
SQLFILE = MP / 'tools' / 'mp1-store.sql'
D = ROOT / 'book' / 'model-papers'
DL = ROOT / 'book' / 'assets' / 'model-papers'
FAILS = []
CHECKS = [0]


def ok(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


def box(text, lang='text'):
    return f'```{lang}\n{text.rstrip(chr(10))}\n```'


# ------------------------------------------------------------------ the data of the paper
def file_block(name):
    m = re.search(r'```file \{name=' + re.escape(name) + r'( pickle)?\}\n(.*?)```', PAPER, re.S)
    ok(m, name)
    return m[2], bool(m[1])


def module(label):
    m = re.search(r'```python \{lines norun label=' + re.escape(label) + r'\}\n(.*?)```', PAPER, re.S)
    ok(m, label)
    return m[1]


def runs():
    """Each run of the marking scheme: (data file, module, the lines run, typed, the output printed)."""
    out = []
    for m in re.finditer(r'```python \{lines data=(\S+) with=(\S+?)(?: input=([^}]*?))?(?: showfile=\S+)?\}\n(.*?)```'
                         r'\s*```output\n(.*?)```', PAPER, re.S):
        out.append((m[1], m[2], m[4], m[3].split('|') if m[3] else [], m[5].rstrip('\n')))
    return out


def run_answer(data, label, lines, typed, files):
    feed, buf = iter(typed), io.StringIO()

    def ask(prompt=''):
        v = next(feed)
        buf.write(prompt + v + '\n')
        return v
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            (Path(d) / data).write_bytes(files[data])
            ns = {'input': ask, '__name__': '__main__'}
            with contextlib.redirect_stdout(buf):
                exec(compile(module(label), label, 'exec'), ns)
                body = '\n'.join(ln for ln in lines.split('\n') if not ln.startswith('from '))
                exec(compile(body, 'run', 'exec'), ns)
        finally:
            os.chdir(here)
    return buf.getvalue().rstrip('\n')


# ------------------------------------------------------------------ the slot table
KIND = {'E': 'Easy', 'M': 'Medium', 'H': 'Hard'}
# The blueprint leaves the kind of an OR row blank (it is often not the kind of the row above): each set here,
# with a word its topic must hold
OR_KIND = {'22': ('Differentiate', 'conversion'), '24': ('Write statements', 'Statements'),
           '25': ('Possible outputs + values', 'Possible outputs'), '27': ('Differentiate', '`UPDATE`'),
           '28': ('Advantage and limitation', 'advantage'), '29': ('Write a function', 'function'),
           '31': ('Write a function', 'function'), '32': ('Predict the output', 'output')}


def slots():
    part = BLUE.split('## 2. Question by question')[1].split('\n## ')[0]
    rows = []
    for ln in part.split('\n'):
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) != 9 or not re.match(r'^\d+( OR)?$', c[0]):
            continue
        q, sec, marks, unit, _book, topic, typ, _often, diff = c
        if q.endswith('OR'):
            prev, (kind, word) = rows[-1], OR_KIND[q.split()[0]]
            ok(word in topic and typ in ('', kind), ('the kind of', q))
            rows.append((q, prev[1], prev[2], unit, kind, ''))
        else:
            rows.append((q, sec, marks, unit, typ, KIND[diff]))
    return rows


def check_slots(rows):
    main = [r for r in rows if not r[0].endswith('OR')]
    ok([int(r[0]) for r in main] == list(range(1, 38)), '37 questions')
    ok(len(rows) - len(main) == len(OR_KIND), 'the OR rows')
    ok(sum(int(r[2]) for r in main) == 70, '70 marks')
    by_unit = {}
    for r in main:
        by_unit[r[3]] = by_unit.get(r[3], 0) + int(r[2])
    ok(by_unit == {'1': 40, '2': 10, '3': 20}, ('units', by_unit))
    for r in main:                                    # the marks of each question as the paper prints them
        m = re.search(r'^\*\*' + r[0] + r'\.\*\*.*?\[(\d)\]', PAPER, re.M | re.S)
        ok(m and m[1] == r[2], ('marks of', r[0]))
    unit_name = {'1': 'Unit 1 · Python', '2': 'Unit 2 · Networks', '3': 'Unit 3 · Databases'}
    return unit_name


# ------------------------------------------------------------------ the page
def main():
    D.mkdir(parents=True, exist_ok=True)
    DL.mkdir(parents=True, exist_ok=True)
    notes, _ = file_block('Notes.txt')
    items, _ = file_block('Items.csv')
    prods, pk = file_block('Products.dat')
    ok(pk, 'Products.dat is a pickled file')
    records = [ast.literal_eval(ln) for ln in prods.strip().split('\n')]
    b = io.BytesIO()
    for r in records:
        pickle.dump(r, b)
    files = {'Notes.txt': notes.encode(), 'Items.csv': items.encode(), 'Products.dat': b.getvalue()}
    make = ('# Makes Products.dat, the file of Model paper 1, Question 36\nimport pickle\n\n'
            'records = [' + ',\n           '.join(repr(r) for r in records) + ']\n'
            'with open("Products.dat", "wb") as f:\n    for rec in records:\n        pickle.dump(rec, f)\n'
            'print(len(records), "records written")\n')
    # the book's own answers, run on these files, print what the marking scheme prints
    rs = runs()
    ok(sorted(r[0] for r in rs) == ['Items.csv', 'Notes.txt', 'Products.dat'], [r[0] for r in rs])
    for data, label, lines, typed, want in rs:
        ok(run_answer(data, label, lines, typed, files) == want, ('the answer of', label))
    # the downloads, and the maker of Products.dat run on its own
    (DL / 'Notes.txt').write_text(notes, encoding='utf-8', newline='\n')
    (DL / 'Items.csv').write_text(items, encoding='utf-8', newline='\n')
    (DL / 'Products.dat').write_bytes(files['Products.dat'])
    (DL / 'make_products.py').write_text(make, encoding='utf-8', newline='\n')
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(make, {'__name__': '__main__'})
            ok(Path('Products.dat').read_bytes() == files['Products.dat'], 'make_products.py')
        finally:
            os.chdir(here)
    for ln in make.split('\n'):
        ok(len(ln) <= 72, ln)
    sql = SQLFILE.read_text(encoding='utf-8')
    (DL / 'paper-1-tables.sql').write_text(sql, encoding='utf-8', newline='\n')
    tables = re.findall(r'CREATE TABLE (\w+)', sql)
    shown = []
    with Server():
        R.empty_server()
        k, out, _ = R.run(sql, None, False)
        ok(k == 'output', out)
        for t in tables:
            k, out, _ = R.run(f'SELECT COUNT(*) FROM {t};', 'STOREDB', False)
            ok(k == 'output', out)
            shown.append((t, int(re.search(r'\|\s+(\d+) \|', '\n'.join(out))[1])))
        R.empty_server()

    rows = slots()
    unit_name = check_slots(rows)
    sec = BLUE.split('## 1. Sections and units')[1].split('\n## ')[0]
    sec_table = '\n'.join(ln for ln in sec.split('\n') if ln.startswith('|'))
    slot = '| Q | Section | Marks | Unit | Kind of question | Difficulty |\n|:-:|:-:|:-:|---|---|---|\n' + '\n'.join(
        f'| {q} | {s if not q.endswith("OR") else ""} | {m} | {unit_name[u]} | {k} | {d} |' for q, s, m, u, k, d in rows)
    dl = lambda n: f'[{n}](../assets/model-papers/{n}){{ download="{n}" }}'  # noqa: E731
    t = ['---\nrobots: noindex\n---', '# Model paper 1',
         '*Model papers · Model paper 1 is printed in the book, with its marking scheme after it. This page has what '
         'the paper covers, the kind of question in each slot, and the files and tables its questions use, so that '
         'you can run your own answers.*',
         '**How to use it.** Write the paper in three hours, as in the examination, without the book. Then run your '
         'programs on the files below and your queries on the tables below, and only then check your answers against '
         'the marking scheme in the book.',
         '## What it covers',
         'Thirty-seven questions, 70 marks, in the pattern of the CBSE sample question paper 2026–27: Section A of '
         '1 mark each, B of 2, C of 3, D of 4 and E of 5, with an internal choice (OR) in some questions.',
         sec_table,
         '## The kind of question in each slot',
         'For each question: its section, its marks, its unit, the kind of question and how hard it is. An OR row is '
         'the internal choice of the question above it, for the same marks.',
         slot,
         '## The files of the paper',
         f'- **Question 29** (a text file): {dl("Notes.txt")}.\n'
         f'- **Question 33** (a CSV file): {dl("Items.csv")}.\n'
         f'- **Question 36** (a binary file of records `[PCode, PName, Price]`): {dl("Products.dat")}, or make it '
         f'yourself with {dl("make_products.py")}.',
         'Put each file in the folder of your program before you run it. Each answer changes its file: download it '
         'again for a fresh start.',
         '`Notes.txt`:', box(notes), '`Items.csv`:', box(items),
         '`make_products.py`:', box(make, 'python'),
         '## The tables of the paper',
         f'{dl("paper-1-tables.sql")} makes the database `STOREDB` with the tables of Questions 15, 16, 32, 34 and '
         f'35: ' + ', '.join(f'{n} ({c} rows)' for n, c in shown) + '. In MySQL, `source` the file, as [MySQL: the '
         'first ten minutes](../get-started/mysql-first-ten-minutes.md) shows; run it again to undo the changes of '
         'an `UPDATE` or an `INSERT`. Question 27 makes a new `SUPPLIER` table: try it in an empty database of its '
         'own, since `STOREDB` already has one.',
         '---',
         '*The files and tables are those the marking scheme of the book runs on: the book\'s answers were run on '
         'these downloads with Python 3.12 and MySQL 8.4, and print what the marking scheme prints.*',
         '**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE '
         'Class XII* (Trividya), Model paper 1.']
    (D / 'paper-1.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')
    print(CHECKS[0], 'checks;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
