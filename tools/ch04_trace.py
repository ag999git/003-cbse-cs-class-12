"""Chapter 4 Exception handling: the page "Trace it yourself" (28 Dec 2026; online plan ch04-online-plan-v1.md,
section 7: the method box and six more output programs, each with its "which blocks run" table; not promised in print,
as Chapter 2's O2-6).
Six loops around a try statement, none printed in the book and none an online question. For each, the trace table is
made by the book's own tracer (01-chapters/ch03-functions/tools/trace_table_v1.py, Python's line tracing, every line
shown, so the line that fails and the except line that is checked both have a row) and stored in the page; the
page's script (book/assets/javascripts/ch01-trace.js, as Chapter 2) shows the table with empty cells and compares what
is typed with what Python gave. Below, each program has its "which blocks run" table (tools/ch04_pagekit.rounds()),
folded. Nothing runs in the browser as Python.
Run:  py -3.12 -X utf8 tools/ch04_trace.py   (from the repository folder)."""
import html
import json
import re
import sys

import ch04_common as K
from ch04_common import MD, checks, head, lined, ok, out_box, run
from ch04_pagekit import blocks_table, fold, rounds, write

sys.path.insert(0, str(K.PROJECT / '01-chapters' / 'ch03-functions' / 'tools'))
from trace_table_v1 import trace  # noqa: E402

LOOPS = [  # (title, program, the names traced, the blocks that must run in each round)
    ('Add up the quantities', '# add the quantities; a word counts as 0\ntotal = 0\nfor t in ["4", "x", "6"]:\n'
     '    try:\n        n = int(t)\n    except ValueError:\n        n = 0\n    total += n\nprint(total)\n',
     ['t', 'n', 'total'], [['try'], ['try', 'except ValueError'], ['try']]),
    ('Ten shared out', '# share 10 among d people; 0 people gives -1\nfor d in [5, 0, 2]:\n    try:\n'
     '        r = 10 // d\n    except ZeroDivisionError:\n        r = -1\n    finally:\n        print(r)\n',
     ['d', 'r'], [['try', 'finally'], ['try', 'except ZeroDivisionError', 'finally'], ['try', 'finally']]),
    ('A bill from a price list', '# add the prices of the items that are sold\nprices = {"tee": 499, "cap": 299}\n'
     'bill = 0\nfor item in ["cap", "bag", "tee"]:\n    try:\n        p = prices[item]\n    except KeyError:\n'
     '        print("no", item)\n    else:\n        bill += p\nprint(bill)\n',
     ['item', 'p', 'bill'], [['try', 'else'], ['try', 'except KeyError'], ['try', 'else']]),
    ('Sizes by position', '# the size at each position, or "none"\nsizes = ["S", "M", "L"]\nfor i in [2, 5, 0]:\n'
     '    try:\n        s = sizes[i]\n    except IndexError:\n        s = "none"\n    print(i, s)\n',
     ['i', 's'], [['try'], ['try', 'except IndexError'], ['try']]),
    ('The first good count', '# the first entry that is a whole number above 0\nfriends = 0\n'
     'for t in ["two", "0", "3", "5"]:\n    try:\n        friends = int(t)\n    except ValueError:\n        continue\n'
     '    if friends > 0:\n        break\nprint("friends:", friends)\n',
     ['t', 'friends'], [['try', 'except ValueError'], ['try'], ['try']]),
    ('Two kinds of failure', '# 100 divided by each value\nfor v in [4, "5", 0]:\n    try:\n        x = 100 / v\n'
     '    except ZeroDivisionError:\n        x = 0\n    except TypeError:\n        x = -1\n    print(x)\n',
     ['v', 'x'], [['try'], ['try', 'except TypeError'], ['try', 'except ZeroDivisionError']]),
]


def loops():
    corpus = re.sub(r'\s+', ' ', MD)
    online = ''.join(p.read_text(encoding='utf-8') for p in (K.D / 'questions').glob('*.md'))
    out = []
    for title, src, names, want in LOOPS:
        ok(re.sub(r'\s+', ' ', src.strip()) not in corpus, title)           # not a program of the book
        body = src.split('\n', 1)[1].strip()
        ok(body not in online, title)                                        # not an online question
        rs, _, failed = rounds(src)
        ok(failed == '' and [r['blocks'] for r in rs] == want, (title, [r['blocks'] for r in rs]))
        rows, printed = trace(src, [(n, [('global', n)]) for n in names], every_line=True)
        ok(printed == run(src), title)
        ok(1 < len(rows) <= 45, (title, len(rows)))
        out.append(dict(title=title, src=src, names=names, frm='new',
                        rows=[{'line': ln, 'vals': st, 'printed': pr} for ln, st, changed, pr, note in rows],
                        output=printed, rs=rs))
    # in every loop some round throws, and the line that throws has its own row
    for L in out:
        thrown = [r['line'] for r in L['rs'] if r['line']]
        ok(thrown and all(any(row['line'] == n for row in L['rows']) for n in thrown), L['title'])
    return out


def page():
    data = loops()
    opts = ''.join(f'<option value="{k}">{k + 1}. {html.escape(L["title"])}</option>' for k, L in enumerate(data))
    method = re.search(r'> \*\*Which blocks run\? A method for every output question\*\*\n>\n((?:> - .*\n)+)', MD)
    md = head('Trace it yourself', 'Practise and revise', 'Six loops around a `try` statement: fill in the trace '
              'table, cell by cell, and check it against what Python did; then check which blocks ran')
    md += ('**First, the method of the book** ("Which blocks run?", the box before the chapter\'s questions), for '
           'every output question:\n\n'
           + '\n'.join(ln[2:] for ln in method.group(1).strip('\n').split('\n')) + '\n\n'
           'Choose a loop. Its program appears with its trace table: the **Line** column is filled in, in the order '
           'Python runs the lines, **every** line: the line that fails has its own row (its name keeps the value it '
           'had, because the line was not carried out), and so has the `except` line that Python checks. For each '
           'row, write the value of each name **after** that line, and what the line prints. Then press **Check**: a '
           'right cell turns green and a wrong one red. **Show one row** fills in the first row that is not yet right.'
           '\n\nWrite a string with its quotes, as Python shows it (`\'x\'`), and a printed space or new line simply '
           'as nothing: the page compares the printed text without its spaces.\n\n'
           '<div class="c1tr" markdown="0">\n'
           f'<label>Loop: <select id="c1tr-pick">{opts}</select></label>\n'
           '<pre id="c1tr-code" class="c1tr-code"></pre>\n'
           '<div id="c1tr-table"></div>\n'
           '<button id="c1tr-check" type="button">Check</button> <button id="c1tr-one" type="button" class="c1light">'
           'Show one row</button> <button id="c1tr-all" type="button" class="c1light">Show the whole table</button>\n'
           '<p id="c1tr-msg" aria-live="polite"></p>\n'
           '<script type="application/json" id="c1tr-data">'
           + json.dumps([{k: v for k, v in L.items() if k != 'rs'} for L in data]).replace('</', '<\\/')
           + '</script>\n</div>\n\n'
           '## Which blocks ran: check each loop\n\nThe `try` statement runs once for each item of the loop. Write '
           'the blocks of each run in a table, as the book does for `split()`, then open the answer.\n\n')
    for k, L in enumerate(data, 1):
        md += (f'### {k}. {L["title"]}\n\n' + lined(L['src']) + '\n'
               + fold(blocks_table(L['src'], L['rs']) + '\n' + out_box(L['output'])))
    md += ('**Where the right values come from.** Every table was made when this page was built, by running the '
           'program with Python\'s line tracing (the same tracer that made the book\'s trace tables), so the page can '
           'never disagree with Python.\n')
    write('practice-trace-it-yourself.md', md)
    return data


if __name__ == '__main__':
    d = page()
    import subprocess
    r = subprocess.run(['node', 'tools/ch04_trace_test.js'], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0)
    print(len(d), 'loops,', sum(len(L['rows']) for L in d), 'rows;', checks[0], 'checks passed')
