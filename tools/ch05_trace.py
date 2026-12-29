"""Chapter 5 Files and text files: the page "Trace it yourself" (29 Dec 2026; online plan
01-chapters/ch05-text-files/ch05-online-plan-v1.md, section 7: the method and six more text-file functions on small
files, each with its turn table, as the printed table of count_low_stock() in 5.8; the 5.8 item made larger).
Six functions, none printed in the book, none an online question and none on the 5.8 page. Each turn table is made by
Python's own tracer (sys.settrace) while the function runs on its file: at the test line of each turn, the piece of the
file and whether the test passes; after the turn, the count (or the best so far) and what the turn printed. Each table
is also worked out a second way, straight from the file's text, and the two must agree. The page's script is
Chapter 1's (book/assets/javascripts/ch01-trace.js), with the first column named "Turn"; nothing runs in the browser
as Python. Tested with every button pressed by tools/ch05_trace_test.js.
Run:  py -3.12 -X utf8 tools/ch05_trace.py   (from the repository folder)."""
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import ch05_common as K
from ch05_common import MD, checks, file_box, fold, head, lined, ok, out_box, run, table, write

# (title, file, its text, function, the loop's name, [column, how it is worked out from the turn's names],
#  the test as written, the name kept after each turn ('' when the function only displays), the second working:
#  a function of the text that gives the rows [values..., kept, printed])
FUNCS = [
    ('Short words', 'Tees.txt', 'Tees in red\nand blue\n',
     'def count_short():\n    count = 0\n    with open("Tees.txt") as f:\n        for word in f.read().split():\n'
     '            if len(word) <= 3:\n                count = count + 1\n    return count\n\nprint(count_short())\n',
     'word', [('word', lambda v: repr(v['word']))], 'len(word) <= 3', 'count',
     lambda t: _counting(t.split(), lambda w: len(w) <= 3, repr)),
    ('Lines that end with a number', 'Shelf.txt', 'Kurta M 12\nSale today\nJeans L 5\n',
     'def count_stock_lines():\n    count = 0\n    with open("Shelf.txt") as f:\n        for line in f:\n'
     '            if line.split()[-1].isdigit():\n                count = count + 1\n    return count\n\n'
     'print(count_stock_lines())\n',
     'line', [('line.strip()', lambda v: repr(v['line'].strip()))], 'line.split()[-1].isdigit()', 'count',
     lambda t: _counting(t.splitlines(keepends=True), lambda ln: ln.split()[-1].isdigit(), lambda ln: repr(ln.strip()))),
    ('Punctuation marks', 'Sign.txt', 'Hi, ok!\n',
     'def count_marks():\n    count = 0\n    with open("Sign.txt") as f:\n        for ch in f.read():\n'
     '            if ch in ",.!?":\n                count = count + 1\n    return count\n\nprint(count_marks())\n',
     'ch', [('ch', lambda v: repr(v['ch']))], 'ch in ",.!?"', 'count',
     lambda t: _counting(list(t), lambda c: c in ',.!?', repr)),
    ('Lines of more than two words', 'Racks.txt', 'Linen shirts\nCotton kurtas for all\nNew\n',
     'def show_long_lines():\n    with open("Racks.txt") as f:\n        for line in f:\n'
     '            if len(line.split()) > 2:\n                print(line, end="")\n\nshow_long_lines()\n',
     'line', [('line.strip()', lambda v: repr(v['line'].strip()))], 'len(line.split()) > 2', '',
     lambda t: [[repr(ln.strip()), str(len(ln.split()) > 2), ln.rstrip('\n') if len(ln.split()) > 2 else '']
                for ln in t.splitlines(keepends=True)]),
    ('Prices above 500', 'Prices.txt', 'Kurta 499\nJeans 1299 and 2 caps\n',
     'def count_big_prices():\n    count = 0\n    with open("Prices.txt") as f:\n        for word in f.read().split():\n'
     '            if word.isdigit() and int(word) > 500:\n                count = count + 1\n    return count\n\n'
     'print(count_big_prices())\n',
     'word', [('word', lambda v: repr(v['word']))], 'word.isdigit() and int(word) > 500', 'count',
     lambda t: _counting(t.split(), lambda w: w.isdigit() and int(w) > 500, repr)),
    ('The longest word', 'Bags.txt', 'Tote bag\nSling\n',
     'def longest_word():\n    best = ""\n    with open("Bags.txt") as f:\n        for word in f.read().split():\n'
     '            if len(word) > len(best):\n                best = word\n    return best\n\nprint(longest_word())\n',
     'word', [('word', lambda v: repr(v['word']))], 'len(word) > len(best)', 'best',
     lambda t: _longest(t.split())),
]


def _counting(pieces, test, show):
    rows, count = [], 0
    for p in pieces:
        passed = test(p)
        count += passed
        rows.append([show(p), str(passed), str(count), ''])
    return rows


def _longest(words):
    rows, best = [], ''
    for w in words:
        passed = len(w) > len(best)
        best = w if passed else best
        rows.append([repr(w), str(passed), repr(best), ''])
    return rows


def turns(src, name, text, var, cols, test, kept):
    """The turns, by Python's tracer: [[column values..., test, kept after the turn, printed in the turn]]."""
    lines = src.split('\n')
    test_no = next(i for i, ln in enumerate(lines, 1) if ln.strip() == f'if {test}:')
    hits, printed, after, done = [], [], [], [False]

    def rec(*a, **kw):        # a print after the function has returned (the call's) belongs to no turn
        printed.append((-1 if done[0] else len(hits), kw.get('sep', ' ').join(str(x) for x in a) + kw.get('end', '\n')))

    def tr(frame, event, arg):
        if frame.f_code.co_filename != '<prog>':
            return tr
        if frame.f_code.co_name != '<module>':
            if event == 'line' and frame.f_lineno == test_no:
                v = dict(frame.f_locals)
                if hits and kept:
                    after.append(v[kept])
                hits.append(v)
            elif event == 'return':
                done[0] = True
                if kept and hits:
                    after.append(frame.f_locals[kept])
        return tr
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        with open(Path(d) / name, 'w', encoding='utf-8') as fh:
            fh.write(text)
        os.chdir(d)
        sys.settrace(tr)
        try:
            exec(compile(src, '<prog>', 'exec'), {'__name__': '__main__', 'print': rec})
        finally:
            sys.settrace(None)
            os.chdir(here)
    rows = []
    for k, v in enumerate(hits, 1):
        shown = [f(v) for _, f in cols]
        passed = str(eval(test, {}, v))
        keep = (repr(after[k - 1]) if isinstance(after[k - 1], str) else str(after[k - 1])) if kept else None
        said = ''.join(p for t, p in printed if t == k).rstrip('\n')
        rows.append(shown + [passed] + ([keep] if kept else []) + [said])
    return rows


def tables():
    corpus = re.sub(r'\s+', ' ', MD)
    online = ''.join(p.read_text(encoding='utf-8') for p in K.D.rglob('*.md') if p.name != 'practice-trace-it-yourself.md')
    out = []
    for title, name, text, src, var, cols, test, kept, second in FUNCS:
        ok(re.sub(r'\s+', ' ', src.strip()) not in corpus, title)            # not a program of the book
        body = src.split('\n', 1)[1].split('\n\n')[0]
        ok(body not in online, title)                                         # not on another page of the site
        ok(f'`{test}`' not in online and test not in corpus, (title, test))   # nor its test
        rows = turns(src, name, text, var, cols, test, kept)
        want = second(text)
        if not kept:
            want = [r[:2] + [r[2]] for r in want]
        else:
            want = [r[:3] + [r[3]] for r in want]
        ok(rows == want, (title, rows, want))
        r = run(src, {name: text})
        if kept:
            ok(r.out == rows[-1][2].strip("'"), (title, r.out, rows[-1]))
        else:
            ok(r.out == '\n'.join(x[-1] for x in rows if x[-1]), (title, r.out))
        ok(2 <= len(rows) <= 8, (title, len(rows)))
        ok(any(x[len(cols)] == 'True' for x in rows) and any(x[len(cols)] == 'False' for x in rows), title)
        names = [c for c, _ in cols] + [test] + ([kept] if kept else [])
        start = ([{'line': 'Start', 'vals': [''] * (len(cols) + 1) + ['0' if kept == 'count' else "''"],
                   'printed': ''}] if kept else [])
        data_rows = start + [{'line': str(k), 'vals': x[:-1], 'printed': x[-1]} for k, x in enumerate(rows, 1)]
        out.append(dict(title=title, src=src, names=names, head='Turn', frm='new', rows=data_rows, output=r.out,
                        file=(name, text), test=test, kept=kept))
    return out


def page():
    data = tables()
    opts = ''.join(f'<option value="{k}">{k + 1}. {html.escape(L["title"])}</option>' for k, L in enumerate(data))
    method = re.search(r'> \*\*The text-file function: a method for every 3-mark question\*\*\n>\n((?:> - .*\n)+)', MD)
    steps = [ln[2:] for ln in method.group(1).strip('\n').split('\n')]
    ok(len(steps) == 4, steps)
    md = head('Trace it yourself', 'Practise and revise', 'Six text-file functions on small files: fill in the turn '
              'table of each, cell by cell, and check it against what Python did, as the book\'s table of '
              '`count_low_stock()` in 5.8')
    md += ('**First, the method of the book** (the box before the chapter\'s questions):\n\n' + '\n'.join(steps) +
           '\n\n**How to trace a text-file function.** The loop gives one piece of the file on each turn: a character, '
           'a word or a line, as the loop says. For each turn, write that piece, whether the test is `True` or '
           '`False`, and what the count (or the best so far) is **after** the turn; the **Start** row holds its value '
           'before the loop. When the function displays, write what the turn prints.\n\n'
           'Choose a function. Its program appears with its table, the turns numbered. Each function\'s file is shown '
           'below the table, with the rest of its working. Press **Check**: a right cell turns green and a wrong one '
           'red. **Show one row** fills in the first row that is not yet right.\n\n'
           'Write a string with its quotes, as Python shows it: `\'red\'`, and a line end as `\'\\n\'`. A line is '
           'shown as `line.strip()`, without its line end, so that it is easy to type. Spaces are not compared.\n\n'
           '<div class="c1tr" markdown="0">\n'
           f'<label>Function: <select id="c1tr-pick">{opts}</select></label>\n'
           '<pre id="c1tr-code" class="c1tr-code"></pre>\n'
           '<div id="c1tr-table"></div>\n'
           '<button id="c1tr-check" type="button">Check</button> <button id="c1tr-one" type="button" class="c1light">'
           'Show one row</button> <button id="c1tr-all" type="button" class="c1light">Show the whole table</button>\n'
           '<p id="c1tr-msg" aria-live="polite"></p>\n'
           '<script type="application/json" id="c1tr-data">'
           + json.dumps([{k: v for k, v in L.items() if k not in ('file', 'test', 'kept')} for L in data])
           .replace('</', '<\\/') + '</script>\n</div>\n\n'
           '## The six functions and their files\n\nWork each table on paper too, then open the answer.\n\n')
    for k, L in enumerate(data, 1):
        name, text = L['file']
        cols = ['Turn'] + [f'`{n}`' for n in L['names']] + (['Printed'] if not L['kept'] else [])
        rows = []
        for r in L['rows']:
            vals = [f'`{v}`' if v else '' for v in r['vals']]
            rows.append([r['line']] + vals + ([f'`{r["printed"]}`' if r['printed'] else ''] if not L['kept'] else []))
        md += (f'### {k}. {L["title"]}\n\n' + file_box(name, text) + lined(L['src']) + '\n'
               + fold(table(cols, rows, 'c' * len(cols)) + out_box(L['output'])))
    md += ('**Where the right values come from.** Every table was made when this page was built, by running the '
           'function on its file with Python\'s line tracing, and worked out a second time straight from the file\'s '
           'text; the two had to agree, so the page can never disagree with Python.\n')
    write('practice-trace-it-yourself.md', md)
    return data


if __name__ == '__main__':
    d = page()
    r = subprocess.run(['node', 'tools/ch05_trace_test.js'], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0)
    print(len(d), 'functions,', sum(len(L['rows']) for L in d), 'rows;', checks[0], 'checks passed')
