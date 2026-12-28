"""Chapter 2 Python revision 2: the page "Trace it yourself" (28 Dec 2026; online plan
01-chapters/ch02-python-revision-2/ch02-online-plan-v1.md, O2-6: under "Practise and revise", not promised in print).
Made from tools/ch02_trace.py, which is unchanged, and it uses Chapter 1's page script. Eleven loops over collections:
the three the book traces (Q27, Q28, Q33) and eight more, none printed in the book. For each, its trace table is made here by the chapter's own tracer (01-chapters/ch02-python-revision-2/tools/
trace_table_v1.py, Python's line tracing), and stored in the page as data; the page's script
(book/assets/javascripts/ch01-trace.js) only shows the table with empty cells and compares what is typed with what
Python gave. Nothing runs in the browser as Python.
Run:  py -3.12 -X utf8 tools/ch02_trace.py   (from the repository folder)."""
import html
import json
import sys

from ch02_common import MD as _MD, CH, block, checks, head, ok, run, write

sys.path.insert(0, str(CH / 'tools'))
from trace_table_v1 import trace  # noqa: E402

BOOK = [  # (label of the printed block, title, the names traced)
    ('Q27', 'Q27: a dictionary filled by pop()', ['I', 'L', 'D']),
    ('Q28', 'Q28: a string built letter by letter', ['i', 's2']),
    ('Q33', 'Q33: a list changed while the loop runs', ['X', 'PRICES']),
]
MORE = [  # (title, the program, the names traced)
    ('Count the vowels', '# count the vowels of a brand name\ncount = 0\nfor ch in "Aurelia":\n'
     '    if ch.lower() in "aeiou":\n        count += 1\nprint(count)\n', ['ch', 'count']),
    ('Reverse a word', '# build the word backwards\nw = "SHIRT"\nrev = ""\nfor ch in w:\n    rev = ch + rev\nprint(rev)\n',
     ['ch', 'rev']),
    ('The dearest item', '# find the dearest item and its price\nprices = {"Tee": 499, "Bag": 999, "Cap": 299}\n'
     'best = ""\ntop = 0\nfor item in prices:\n    if prices[item] > top:\n        top = prices[item]\n'
     '        best = item\nprint(best, top)\n', ['item', 'top', 'best']),
    ('Keep the short names', '# a new list of the names with four letters or fewer\nnames = ["Riya", "Arjun", "Om", "Meera"]\n'
     'short = []\nfor n in names:\n    if len(n) <= 4:\n        short.append(n)\nprint(short)\n', ['n', 'short']),
    ('Double in place', '# double every price in the list itself\nL = [10, 25, 40]\nfor i in range(len(L)):\n'
     '    L[i] = L[i] * 2\nprint(L)\n', ['i', 'L']),
    ('Count the colours', '# how many kurtas of each colour are in the cart?\ncart = ["Red", "Blue", "Red", "Black"]\n'
     'colours = {}\nfor c in cart:\n    if c in colours:\n        colours[c] += 1\n    else:\n        colours[c] = 1\n'
     'print(colours)\n', ['c', 'colours']),
    ('Unpack the orders', '# the bill of a list of (item, quantity, price) tuples\n'
     'orders = [("Tee", 2, 499), ("Cap", 1, 299)]\nbill = 0\nfor item, q, p in orders:\n    bill += q * p\n'
     'print(bill)\n', ['item', 'q', 'bill']),
    ('Every second letter', '# take every second letter, from the end\nw = "KURTAS"\nout = ""\n'
     'for i in range(len(w) - 1, -1, -2):\n    out = out + w[i]\nprint(out)\n', ['i', 'out']),
]


def K_MD():  # noqa: N802
    return _MD


def loops():
    out = []
    for label, title, names in BOOK:
        out.append(dict(title=title, src=block(label), names=names, frm='the book, ' + label))
    import re
    corpus = re.sub(r'\s+', ' ', K_MD())
    for title, src, names in MORE:
        ok(re.sub(r'\s+', ' ', src.strip()) not in corpus, title)      # none printed in the book
        out.append(dict(title=title, src=src, names=names, frm='new'))
    for L in out:
        cols = [(n, [('global', n)]) for n in L['names']]
        rows, printed = trace(L['src'], cols)
        ok(printed == run(L['src']), L['title'])
        ok(1 < len(rows) <= 45, (L['title'], len(rows)))
        L['rows'] = [{'line': ln, 'vals': st, 'printed': pr} for ln, st, changed, pr, note in rows]
        L['output'] = printed
    ok(len(out) == 11 and sum(L['frm'] == 'new' for L in out) == 8)
    return out


def LOOPS_INFO():  # noqa: N802
    return [{'title': L['title'], 'from': L['frm']} for L in loops()]


def page():
    data = loops()
    opts = ''.join(f'<option value="{k}">{k + 1}. {html.escape(L["title"])} ({html.escape(L["frm"])})</option>'
                   for k, L in enumerate(data))
    md = head('Trace it yourself', 'Practise and revise', 'Fill in the trace table of a loop, cell by cell, '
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
           'disagree with Python. The book\'s own three tables, with their notes, are in the book below Q27, Q28 and '
           'Q33.\n')
    write('practice-trace-it-yourself.md', md)
    return data


if __name__ == '__main__':
    d = page()
    print(len(d), 'loops,', sum(len(L['rows']) for L in d), 'rows;', checks[0], 'checks passed')
