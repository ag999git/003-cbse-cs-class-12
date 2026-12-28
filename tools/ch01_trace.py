"""Chapter 1 Python revision 1: the See it page "Trace it yourself" (28 Dec 2026; online plan v1, section 6, O1-5).
Eighteen loops: the eight the book traces (the digits of 1.9, Q18-Q22, Q25, Q26) and ten more, none printed in the
book. For each, its trace table is made here by the chapter's own tracer (01-chapters/ch01-python-revision-1/tools/
trace_table_v1.py, Python's line tracing), and stored in the page as data; the page's script
(book/assets/javascripts/ch01-trace.js) only shows the table with empty cells and compares what is typed with what
Python gave. Nothing runs in the browser as Python.
Run:  py -3.12 -X utf8 tools/ch01_trace.py   (from the repository folder)."""
import html
import json
import sys

from ch01_common import CH, block, checks, head, ok, run, write

sys.path.insert(0, str(CH / 'tools'))
from trace_table_v1 import trace  # noqa: E402

BOOK = [  # (label of the printed block, title, the names traced)
    ('Sum of digits', 'The sum of the digits of 482', ['n', 'total']),
    ('Q18', 'Q18: the digits of 2745', ['n', 'd', 's']),
    ('Q19', 'Q19: continue and break', ['i']),
    ('Q20', 'Q20: points by the price', ['price', 'total']),
    ('Q21', 'Q21: a while that counts down', ['x']),
    ('Q22', 'Q22: a swap without a third name', ['a', 'b']),
    ('Q25', 'Q25: break before the print', ['n']),
    ('Q26', 'Q26: a nested loop', ['I', 'j']),
]
MORE = [  # (title, the program, the names traced)
    ('Count the big orders', '# count the orders above 999\ncount = 0\nfor p in [499, 1299, 250, 2100]:\n'
     '    if p > 999:\n        count += 1\nprint(count)\n', ['p', 'count']),
    ('The largest price', '# the largest price\nprices = [499, 1299, 250, 2100]\nbig = prices[0]\nfor p in prices:\n'
     '    if p > big:\n        big = p\nprint(big)\n', ['p', 'big']),
    ('Reverse a number', '# reverse 371\nn, rev = 371, 0\nwhile n > 0:\n    rev = rev * 10 + n % 10\n    n //= 10\n'
     'print(rev)\n', ['n', 'rev']),
    ('A factorial', '# 5! = 1 x 2 x 3 x 4 x 5\nf = 1\nfor k in range(1, 6):\n    f *= k\nprint(f)\n', ['k', 'f']),
    ('Steps of 3, down', '# a range that counts down\nfor i in range(10, 0, -3):\n    print(i, end=" ")\n', ['i']),
    ('Halve until small', '# halve the price until it is below 100\nprice = 800\nsteps = 0\nwhile price >= 100:\n'
     '    price //= 2\n    steps += 1\nprint(steps, price)\n', ['price', 'steps']),
    ('Even or odd', '# label each quantity\nfor q in [3, 8, 5]:\n    if q % 2 == 0:\n        print(q, "even")\n'
     '    else:\n        print(q, "odd")\n', ['q']),
    ('A running total with continue', '# add only the prices below 1000\ntotal = 0\nfor p in [499, 1299, 250]:\n'
     '    if p >= 1000:\n        continue\n    total += p\nprint(total)\n', ['p', 'total']),
    ('Count the digits', '# how many digits has 90210?\nn, digits = 90210, 0\nwhile n > 0:\n    digits += 1\n'
     '    n //= 10\nprint(digits)\n', ['n', 'digits']),
    ('A nested loop of products', '# a small times table\nfor r in range(1, 3):\n    for c in range(1, 4):\n'
     '        print(r * c, end=" ")\n    print()\n', ['r', 'c']),
]


def loops():
    out = []
    for label, title, names in BOOK:
        out.append(dict(title=title, src=block(label), names=names, frm='the book, ' + (
            'section 1.9' if label == 'Sum of digits' else label)))
    for title, src, names in MORE:
        out.append(dict(title=title, src=src, names=names, frm='new'))
    for L in out:
        cols = [(n, [('global', n)]) for n in L['names']]
        rows, printed = trace(L['src'], cols)
        ok(printed == run(L['src']), L['title'])
        ok(1 < len(rows) <= 40, (L['title'], len(rows)))
        L['rows'] = [{'line': ln, 'vals': st, 'printed': pr} for ln, st, changed, pr, note in rows]
        L['output'] = printed
    ok(len(out) == 18 and sum(L['frm'] == 'new' for L in out) == 10)
    return out


def LOOPS_INFO():  # noqa: N802
    return [{'title': L['title'], 'from': L['frm']} for L in loops()]


def page():
    data = loops()
    opts = ''.join(f'<option value="{k}">{k + 1}. {html.escape(L["title"])} ({html.escape(L["frm"])})</option>'
                   for k, L in enumerate(data))
    md = head('See it: trace it yourself', 'See it, section 1.9', 'Fill in the trace table of a loop, cell by cell, '
              'and check it against what Python did')
    md += ('Choose a loop. Its program appears with its trace table: the **Line** column is filled in, in the order '
           'Python runs the lines; the other cells are empty. For each row, write the value of each name **after** that '
           'line has run, and what the line prints (leave a cell empty if the name has no value yet, or the line prints '
           'nothing). Then press **Check**: a right cell turns green and a wrong one red. **Show one row** fills in the '
           'first row that is not yet right, if you are stuck.\n\n'
           'Write a string with its quotes, as Python shows it (`\'M\'`), and a printed space or new line simply as '
           'nothing: the page compares the printed text without its spaces.\n\n'
           '<div class="c1tr" markdown="0">\n'
           f'<label>Loop: <select id="c1tr-pick">{opts}</select></label>\n'
           '<pre id="c1tr-code" class="c1tr-code"></pre>\n'
           '<div id="c1tr-table"></div>\n'
           '<button id="c1tr-check" type="button">Check</button> <button id="c1tr-one" type="button" class="c1light">'
           'Show one row</button> <button id="c1tr-all" type="button" class="c1light">Show the whole table</button>\n'
           '<p id="c1tr-msg" aria-live="polite"></p>\n'
           '<script type="application/json" id="c1tr-data">' + json.dumps(data).replace('</', '<\\/') + '</script>\n'
           '</div>\n\n'
           '**Where the right values come from.** Every table was made when this page was built, by running the program '
           'with Python\'s line tracing (the same tracer that made the book\'s trace tables), so the page can never '
           'disagree with Python. The book\'s own eight tables, with their notes, are in the book below each question.\n')
    write('see-it-trace-it-yourself.md', md)
    return data


if __name__ == '__main__':
    d = page()
    print(len(d), 'loops,', sum(len(L['rows']) for L in d), 'rows;', checks[0], 'checks passed')
