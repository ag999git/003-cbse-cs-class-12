"""Chapter 6 Binary files and CSV files: the page "Trace it yourself" (30 Dec 2026; online plan
01-chapters/ch06-binary-and-csv-files/ch06-online-plan-v1.md, section 7: the search with `found`, the copy with a count,
the update, and the CSV total, each turn by turn with its table to check against, as the printed Table 6.5).
Six functions in those shapes, on small files of their own: none is a program of the book, nor of another page of the
site (the book's own update, search and total are traced in print and on the pages of 6.4, 6.5 and 6.7). Each turn
table is made by Python's own tracer (sys.settrace) while the function runs on its file: at the test line of each turn,
the record or the row and whether the test passes; after the turn, the names the function keeps (the flag, the count,
the total, the record) and what the turn printed. Each table is also worked out a second way, straight from the file's
records, and the two must agree. The page's script is Chapter 1's (book/assets/javascripts/ch01-trace.js), with the
first column named "Turn"; nothing runs in the browser as Python. Tested with every button pressed by
tools/ch06_trace_test.js.
Run:  py -3.12 -X utf8 tools/ch06_trace.py   (from the repository folder)."""
import html
import json
import os
import pickle
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import ch06_common as K
from ch06_common import MD, checks, file_box, fold, head, lined, ok, out_box, run, table, write

RIDERS = [[7, 'Kiran', 14], [8, 'Joy', 3], [9, 'Lata', 22], [10, 'Neel', 9]]
FARES = 'trip_id,city,fare\nT1,Agra,450\nT2,Goa,1200\nT3,Agra,380\nT4,Ooty,900\n'
FARE_ROWS = [ln.split(',') for ln in FARES.split('\n')[1:-1]]

# (title, the shape, file, its contents, function, the loop's name, the test as written, the names kept after each turn,
#  the second working: the rows [loop value, test, kept..., printed])
FUNCS = [
    ('Riders above 15 trips', 'search with a flag', 'Riders.dat', RIDERS, '''import pickle

def show_frequent(n):
    found = False
    with open("Riders.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] > n:
                    print(rec[1])
                    found = True
        except EOFError:
            pass
    if not found:
        print("No rider above", n)

show_frequent(15)
''', 'rec', 'rec[2] > n', ['found'],
     lambda: _flag(RIDERS, lambda r: r[2] > 15, lambda r: r[1])),
    ('Copy the riders below 10 trips', 'copy with a count', 'Riders.dat', RIDERS, '''import pickle

def copy_few(n):
    count = 0
    with open("Riders.dat", "rb") as f1, open("Few.dat", "wb") as f2:
        try:
            while True:
                rec = pickle.load(f1)
                if rec[2] < n:
                    pickle.dump(rec, f2)
                    count = count + 1
        except EOFError:
            pass
    return count

print(copy_few(10), "copied")
''', 'rec', 'rec[2] < n', ['count'],
     lambda: _count(RIDERS, lambda r: r[2] < 10)),
    ('Add 5 trips to rider 8', 'update: read all, change, write all back', 'Riders.dat', RIDERS, '''import pickle

def add_trips(rid, k):
    riders = []
    with open("Riders.dat", "rb") as f:
        try:
            while True:
                riders.append(pickle.load(f))
        except EOFError:
            pass
    for rec in riders:
        if rec[0] == rid:
            rec[2] = rec[2] + k
    with open("Riders.dat", "wb") as f:
        for rec in riders:
            pickle.dump(rec, f)

add_trips(8, 5)
''', 'rec', 'rec[0] == rid', ['rec[2]'],
     lambda: [[repr(r), str(r[0] == 8), str(r[2] + 5 if r[0] == 8 else r[2]), ''] for r in RIDERS]),
    ('The fares to Agra', 'CSV total, with a header', 'Fares.csv', FARES, '''import csv

def city_total(city):
    total = 0
    with open("Fares.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[1] == city:
                total = total + int(row[2])
    return total

print(city_total("Agra"))
''', 'row', 'row[1] == city', ['total'],
     lambda: _total(FARE_ROWS, lambda r: r[1] == 'Agra', lambda r: int(r[2]))),
    ('The largest fare', 'CSV largest, converting before comparing', 'Fares.csv', FARES, '''import csv

def top_fare():
    best = 0
    with open("Fares.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if int(row[2]) > best:
                best = int(row[2])
    return best

print(top_fare())
''', 'row', 'int(row[2]) > best', ['best'],
     lambda: _best(FARE_ROWS)),
    ('Copy the fares of 900 or more', 'CSV copy with a count', 'Fares.csv', FARES, '''import csv

def copy_dear():
    count = 0
    with open("Fares.csv", newline="") as f1, open("Dear.csv", "w", newline="") as f2:
        reader = csv.reader(f1)
        writer = csv.writer(f2)
        next(reader)
        for row in reader:
            if int(row[2]) >= 900:
                writer.writerow(row)
                count = count + 1
    return count

print(copy_dear(), "rows copied")
''', 'row', 'int(row[2]) >= 900', ['count'],
     lambda: _count(FARE_ROWS, lambda r: int(r[2]) >= 900)),
]


def _flag(recs, test, said):
    rows, found = [], False
    for r in recs:
        p = test(r)
        found = found or p
        rows.append([repr(r), str(p), str(found), said(r) if p else ''])
    return rows


def _count(recs, test):
    rows, count = [], 0
    for r in recs:
        p = test(r)
        count += p
        rows.append([repr(r), str(p), str(count), ''])
    return rows


def _total(recs, test, value):
    rows, total = [], 0
    for r in recs:
        p = test(r)
        total += value(r) if p else 0
        rows.append([repr(r), str(p), str(total), ''])
    return rows


def _best(recs):
    rows, best = [], 0
    for r in recs:
        p = int(r[2]) > best
        best = int(r[2]) if p else best
        rows.append([repr(r), str(p), str(best), ''])
    return rows


def body_lines(lines, test_no):
    """The line numbers of the test's body: what a turn runs after its test."""
    ind = len(lines[test_no - 1]) - len(lines[test_no - 1].lstrip())
    end = test_no
    while end < len(lines) and (lines[end].strip() == '' or len(lines[end]) - len(lines[end].lstrip()) > ind):
        end += 1
    return range(test_no, end + 1)


def turns(src, name, contents, var, test, kept):
    """The turns, by Python's tracer: [[the loop's value, test, kept after the turn..., printed in the turn]]."""
    lines = src.split('\n')
    test_no = next(i for i, ln in enumerate(lines, 1) if ln.strip() == f'if {test}:')
    body = body_lines(lines, test_no)
    hits, printed, after = [], [], []

    def after_turn(frame):
        prev = hits[-1]
        env = dict(frame.f_locals)
        env[var] = prev['obj']                     # the record of that turn, as the turn left it
        after.append([str(eval(k, {}, env)) for k in kept])

    def rec(*a, **kw):        # a print outside the loop's body (before, after, or the call's) belongs to no turn
        f = sys._getframe(1)
        turn = len(hits) if f.f_code.co_name != '<module>' and f.f_lineno in body else -1
        printed.append((turn, kw.get('sep', ' ').join(str(x) for x in a) + kw.get('end', '\n')))

    def tr(frame, event, arg):
        if frame.f_code.co_filename != '<prog>':
            return tr
        if frame.f_code.co_name != '<module>':
            if event == 'line' and frame.f_lineno == test_no:
                v = dict(frame.f_locals)
                if len(hits) > len(after):
                    after_turn(frame)
                hits.append({'shown': repr(v[var]), 'test': str(eval(test, {}, v)), 'obj': v[var]})
            elif event == 'line' and frame.f_lineno not in body and hits and len(hits) > len(after) \
                    and frame.f_lineno > test_no:
                after_turn(frame)                  # the loop has ended: the last turn is over
            elif event == 'return' and hits and len(hits) > len(after):
                after_turn(frame)
        return tr
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / name
        if isinstance(contents, list):
            with open(p, 'wb') as fh:
                for r in contents:
                    pickle.dump(r, fh)
        else:
            with open(p, 'w', encoding='utf-8') as fh:
                fh.write(contents)
        os.chdir(d)
        sys.settrace(tr)
        try:
            exec(compile(src, '<prog>', 'exec'), {'__name__': '__main__', 'print': rec})
        finally:
            sys.settrace(None)
            os.chdir(here)
    ok(len(after) == len(hits), (name, len(after), len(hits)))
    rows = []
    for k, h in enumerate(hits, 1):
        said = ''.join(p for t, p in printed if t == k).rstrip('\n')
        rows.append([h['shown'], h['test']] + after[k - 1] + [said])
    return rows


def start_values(src, kept):
    """The kept names' values before the loop, from the line that sets each (`found = False`, `count = 0`)."""
    out = []
    for k in kept:
        m = re.search(rf'^\s+{re.escape(k)} = (.+)$', src, re.M) if k.isidentifier() else None   # a name, not a field
        out.append(m.group(1) if m else None)
    return out


def tables():
    corpus = re.sub(r'\s+', ' ', MD)
    online = ''.join(p.read_text(encoding='utf-8') for p in K.D.rglob('*.md') if p.name != 'practice-trace-it-yourself.md')
    out = []
    for title, shape, name, contents, src, var, test, kept, second in FUNCS:
        ok(re.sub(r'\s+', ' ', src.strip()) not in corpus, title)            # not a program of the book
        fn = re.search(r'^def .*?(?=\n\n)', src, re.S | re.M).group(0)
        ok(fn not in online and fn.split('\n', 1)[1] not in MD, title)        # nor of another page of the site
        rows = turns(src, name, contents, var, test, kept)
        ok(rows == second(), (title, rows, second()))
        files = {name: contents}
        r = run(src, files)
        printed = [x[-1] for x in rows if x[-1]]
        ok(all(p in r.out.split('\n') for p in printed), (title, r.out))
        ok(2 <= len(rows) <= 6, (title, len(rows)))
        ok(any(x[1] == 'True' for x in rows) and any(x[1] == 'False' for x in rows), title)
        names = [var, test] + kept
        starts = start_values(src, kept)
        start = ([{'line': 'Start', 'vals': ['', ''] + starts, 'printed': ''}] if all(starts) else [])
        data_rows = start + [{'line': str(k), 'vals': x[:-1], 'printed': x[-1]} for k, x in enumerate(rows, 1)]
        after = {n: v for n, v in r.files.items() if n != name or v != contents}
        out.append(dict(title=title, src=src, names=names, head='Turn', frm='new', rows=data_rows, output=r.out,
                        file=(name, contents), shape=shape, after=after))
    return out


def page():
    data = tables()
    opts = ''.join(f'<option value="{k}">{k + 1}. {html.escape(L["title"])}</option>' for k, L in enumerate(data))
    steps = re.search(r'\*\*The binary-file function in steps\.\*\*.*?\n\n::: columns[^\n]*\n((?:\d\. [^\n]*\n)+)', MD, re.S)
    ok(steps is not None)
    steps = steps.group(1).strip('\n').split('\n')
    ok(len(steps) == 9 and steps[0].startswith('1.') and steps[-1] == '9. End.', steps)
    md = head('Trace it yourself', 'Practise and revise', 'Six binary-file and CSV functions on small files: the '
              'search with a flag, the copy with a count, the update, and three CSV loops. Fill in the turn table of '
              'each, cell by cell, and check it against what Python did, as the book\'s Table 6.5')
    md += ('**First, the steps of the book** (Figure 6.7, the binary-file function):\n\n' + '\n'.join(steps) +
           '\n\n**How to trace a file function.** The loop gives one record (or one row) on each turn: step 6 of the '
           'figure. For each turn, write that record as Python shows it, whether the test is `True` or `False`, and '
           'the names the function keeps **after** the turn: the flag, the count, the total, or the changed field. '
           'The **Start** row holds their values before the loop. When a turn prints, write what it prints.\n\n'
           'Choose a function. Its program appears with its table, the turns numbered. Each function\'s file is shown '
           'below the table, with the rest of its working. Press **Check**: a right cell turns green and a wrong one '
           'red. **Show one row** fills in the first row that is not yet right.\n\n'
           'Write a list with its brackets and quotes, as Python shows it: `[7, \'Kiran\', 14]`. A row of a CSV file is '
           'a list of strings: `[\'T1\', \'Agra\', \'450\']`. Spaces are not compared.\n\n'
           '<div class="c1tr" markdown="0">\n'
           f'<label>Function: <select id="c1tr-pick">{opts}</select></label>\n'
           '<pre id="c1tr-code" class="c1tr-code"></pre>\n'
           '<div id="c1tr-table"></div>\n'
           '<button id="c1tr-check" type="button">Check</button> <button id="c1tr-one" type="button" class="c1light">'
           'Show one row</button> <button id="c1tr-all" type="button" class="c1light">Show the whole table</button>\n'
           '<p id="c1tr-msg" aria-live="polite"></p>\n'
           '<script type="application/json" id="c1tr-data">'
           + json.dumps([{k: v for k, v in L.items() if k not in ('file', 'shape', 'after')} for L in data])
           .replace('</', '<\\/') + '</script>\n</div>\n\n'
           '## The six functions and their files\n\nWork each table on paper too, then open the answer. A `.dat` file '
           'is shown by its records, one `dump()` each.\n\n')
    for k, L in enumerate(data, 1):
        name, contents = L['file']
        cols = ['Turn'] + [f'`{n}`' for n in L['names']] + ['Printed']
        rows = [[r['line']] + [f'`{v}`' if v else '' for v in r['vals']] + [f'`{r["printed"]}`' if r['printed'] else '']
                for r in L['rows']]
        ans = table(cols, rows, 'c' * len(cols)) + out_box(L['output'])
        ans += ''.join('\n' + file_box(n, v, 'after the run') for n, v in L['after'].items())
        md += (f'### {k}. {L["title"]}\n\n*The shape: {L["shape"]}.*\n\n' + file_box(name, contents) + lined(L['src'])
               + '\n' + fold(ans))
    md += ('**Where the right values come from.** Every table was made when this page was built, by running the '
           'function on its file with Python\'s line tracing, and worked out a second time straight from the file\'s '
           'records; the two had to agree, so the page can never disagree with Python.\n')
    write('practice-trace-it-yourself.md', md)
    return data


if __name__ == '__main__':
    d = page()
    r = subprocess.run(['node', 'tools/ch06_trace_test.js'], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0)
    print(len(d), 'functions,', sum(len(L['rows']) for L in d), 'rows;', checks[0], 'checks passed')
