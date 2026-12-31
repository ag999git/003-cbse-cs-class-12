"""Chapter 7 Stack: the page "Trace it yourself" (31 Dec 2026; online plan 01-chapters/ch07-stack/ch07-online-plan-v1.md,
section 7, approved: the pop-all loop, which print promises in "Online for 7.4", reversing a string, brackets_match()
and the largest odd number, Q29). Made from tools/ch06_trace.py (Chapter 6 is unchanged).
These are the book's own programs, as the plan says: a student traces a program they have read. Q29's pops are traced
in print (Table 7.15), so here its push loop is traced instead; the pop-all loop is traced with the push loop before
it. Each turn table is made by Python's own tracer (sys.settrace) while the program runs: after each turn of the loop,
the names the table names, and what the turn printed; a Start row holds their values before the loop. Each table is
also worked out a second way, by a few lines of Python written for it, and the two must agree. The page's script is
Chapter 1's (book/assets/javascripts/ch01-trace.js), with the first column named "Turn"; nothing runs in the browser
as Python. Tested with every button pressed by tools/ch07_trace_test.js.
Run:  py -3.12 -X utf8 tools/ch07_trace.py   (from the repository folder)."""
import html
import json
import subprocess
import sys

import ch07_common as K
from ch07_common import fold, head, lined, ok, out_box, run, table, write


def body_of(lines, header):
    """The line numbers of the loop's body: the lines after the header that are indented deeper."""
    ind = len(lines[header - 1]) - len(lines[header - 1].lstrip())
    end = header
    while end < len(lines) and (lines[end].strip() == '' or len(lines[end]) - len(lines[end].lstrip()) > ind):
        end += 1
    return set(range(header + 1, end + 1))


def turns(src, func, header_text, names, start_names, call=1, typed=()):
    """Run src; trace the loop whose line is header_text in the call number `call` of func ('<module>' for the
    program itself). Returns (the Start row or None, [[the names after each turn..., printed in the turn]])."""
    lines = src.split('\n')
    hits = [i for i, ln in enumerate(lines, 1) if ln.strip() == header_text]
    ok(len(hits) == 1, (header_text, hits))
    header = hits[0]
    body = body_of(lines, header)
    st = {'calls': 0, 'frame': None, 'inprog': False, 'start': None, 'printed': ''}
    rows = []
    feed = iter(typed)

    def values(frame):
        env = {**frame.f_globals, **frame.f_locals}
        return [repr(eval(n, {}, env)) for n in names]

    def close(frame):
        rows.append(values(frame) + [st['printed'].rstrip('\n')])
        st['inprog'], st['printed'] = False, ''

    def tr(frame, event, arg):
        if frame.f_code.co_filename != '<prog>':
            return tr
        if frame.f_code.co_name == func and event == 'call':
            st['calls'] += 1
            if st['calls'] == call:
                st['frame'] = frame
        if func == '<module>' and st['frame'] is None and frame.f_code.co_name == '<module>':
            st['frame'] = frame
        if frame is not st['frame']:
            return tr
        if event == 'line':
            if frame.f_lineno == header:
                if st['start'] is None:
                    env = {**frame.f_globals, **frame.f_locals}
                    st['start'] = [repr(eval(n, {}, env)) if n in start_names else '' for n in names]
                if st['inprog']:
                    close(frame)
            elif frame.f_lineno in body:
                st['inprog'] = True
            elif st['inprog']:
                close(frame)                       # the loop left by a break: the last turn is over
        elif event == 'return' and st['inprog']:
            close(frame)                           # a return inside the loop ends the last turn
        return tr

    def rec(*a, **kw):
        s = kw.get('sep', ' ').join(str(x) for x in a) + kw.get('end', '\n')
        if st['inprog'] and sys._getframe(1) is st['frame']:
            st['printed'] += s

    sys.settrace(tr)
    try:
        exec(compile(src, '<prog>', 'exec'), {'__name__': '__main__', 'print': rec,
                                              'input': lambda prompt='': next(feed)})
    finally:
        sys.settrace(None)
    ok(st['start'] is not None and rows, header_text)
    return st['start'], rows


# ------------------------------------------------------------------ the second working of each table
def w_push():
    stack, out = [], []
    for amount in [1500, 2400, 900, 3100, 2750]:
        if amount > 2000:
            stack.append(amount)
        out.append([repr(amount), repr(amount > 2000), repr(list(stack)), ''])
    return out


def w_popall():
    stack, out = [2400, 3100, 2750], []
    while stack:
        top = stack.pop()
        out.append([repr(list(stack)), str(top)])
    return out


def w_reverse():
    stack, back, out = list('STACK'), '', []
    while stack:
        back = back + stack.pop()
        out.append([repr(list(stack)), repr(back), ''])
    return out


def w_brackets():
    stack, out = [], []
    for ch in '(2+3))':
        said = ''
        if ch == '(':
            stack.append(ch)
            said = f'( push {stack}'
        elif ch == ')':
            if not stack:
                out.append([repr(ch), repr(list(stack)), ') nothing to pop'])
                break
            stack.pop()
            said = f') pop  {stack}'
        out.append([repr(ch), repr(list(stack)), said])
    return out


def w_odd():
    odd, out = [], []
    for count, n in enumerate([12, 7, 25, 8, 19, 3]):
        if n % 2 == 1:
            odd.append(n)
        out.append([repr(count), repr(n), repr(n % 2 == 1), repr(list(odd)), ''])
    return out


# (title, the program's label, what is traced, the function, the loop's line, the names, the names of the Start row,
#  which call, the second working)
LOOPS = [
    ('The push loop of the global stack', 'A global stack', 'the `for` loop of `push_big()`', 'push_big',
     'for amount in amounts:', ['amount', 'amount > 2000', 'big_orders'], ['big_orders'], 1, w_push),
    ('The pop-all loop', 'A global stack', 'the `while` loop of `pop_big()`', 'pop_big', 'while big_orders:     # '
     'while it has an item', ['big_orders'], ['big_orders'], 1, w_popall),
    ('Reverse a string with a stack', 'Reverse a string with a stack', 'the `while` loop, in the first call, '
     '`reverse_text("STACK")`', 'reverse_text', 'while stack:              # until empty', ['stack', 'backwards'],
     ['stack', 'backwards'], 1, w_reverse),
    ('Matching parentheses', 'Matching parentheses with a stack', 'the `for` loop, in the second call, '
     '`brackets_match("(2+3))")`', 'brackets_match', 'for ch in expression:', ['ch', 'stack'], ['stack'], 2,
     w_brackets),
    ('The push loop of Q29, the largest odd number', 'Q29 answer', 'the `for` loop that reads the six numbers (the '
     'book typed 12, 7, 25, 8, 19 and 3; its pops are traced in print, in Table 7.15)', '<module>',
     'for count in range(6):   # six numbers', ['count', 'n', 'n % 2 == 1', 'odd'], ['odd'], 1, w_odd),
]


def tables():
    out = []
    for title, label, what, func, header_text, names, start_names, call, second in LOOPS:
        src = K.block(label)
        typed = tuple(K.typed_of(label))
        start, rows = turns(src, func, header_text, names, start_names, call, typed)
        ok(rows == second(), (title, rows, second()))
        r = run(src, typed)
        for x in rows:
            for p in filter(None, x[-1].split('\n')):
                ok(p in r.out.split('\n'), (title, p))           # what a turn printed is in the program's output
        ok(2 <= len(rows) <= 6, (title, len(rows)))
        tests = [k for k, n in enumerate(names) if any(o in n for o in ('>', '==', '<'))]
        for k in tests:
            ok({x[k] for x in rows} == {'True', 'False'}, (title, 'the test is both True and False'))
        data_rows = ([{'line': 'Start', 'vals': start, 'printed': ''}] +
                     [{'line': str(k), 'vals': x[:-1], 'printed': x[-1]} for k, x in enumerate(rows, 1)])
        out.append(dict(title=title, src=src, names=names, head='Turn', frm='new', rows=data_rows, output=r.out,
                        what=what, typed=typed))
    return out


def page():
    data = tables()
    opts = ''.join(f'<option value="{k}">{k + 1}. {html.escape(L["title"])}</option>' for k, L in enumerate(data))
    md = head('Trace it yourself', 'Practise and revise', 'Five loops of the book\'s own programs: the push loop and '
              'the pop-all loop of the global stack, reversing a string, matching parentheses, and the push loop of '
              'Q29. Fill in the turn table of each, cell by cell, and check it against what Python did')
    md += ('**How to trace a stack loop.** Each turn of the loop is one row. Write the names of the table as they '
           'are **after** the turn: the stack, the item the turn worked on, and the test, `True` or `False`. The '
           '**Start** row holds the stack before the loop. When a turn prints, write what it prints.\n\n'
           'Choose a loop. Its program appears with its table, the turns numbered. Press **Check**: a right cell '
           'turns green and a wrong one red. **Show one row** fills in the first row that is not yet right.\n\n'
           'Write a list with its brackets, and a string with its quotes, as Python shows them: `[2400, 3100]`, '
           '`\'S\'`, `[\'S\', \'T\']`. Spaces are not compared.\n\n'
           '<div class="c1tr" markdown="0">\n'
           f'<label>Loop: <select id="c1tr-pick">{opts}</select></label>\n'
           '<pre id="c1tr-code" class="c1tr-code"></pre>\n'
           '<div id="c1tr-table"></div>\n'
           '<button id="c1tr-check" type="button">Check</button> <button id="c1tr-one" type="button" class="c1light">'
           'Show one row</button> <button id="c1tr-all" type="button" class="c1light">Show the whole table</button>\n'
           '<p id="c1tr-msg" aria-live="polite"></p>\n'
           '<script type="application/json" id="c1tr-data">'
           + json.dumps([{k: v for k, v in L.items() if k not in ('what', 'typed')} for L in data])
           .replace('</', '<\\/') + '</script>\n</div>\n\n'
           '## The five loops\n\nWork each table on paper too, then open the answer.\n\n')
    for k, L in enumerate(data, 1):
        cols = ['Turn'] + [f'`{n}`' for n in L['names']] + ['Printed']
        rows = [[r['line']] + [f'`{v}`' if v else '' for v in r['vals']] + [f'`{r["printed"]}`' if r['printed'] else '']
                for r in L['rows']]
        md += (f'### {k}. {L["title"]}\n\n*Traced: {L["what"]}.*\n\n' + lined(L['src']) + '\n'
               + fold(table(cols, rows, 'c' * len(cols)) + out_box(L['output'])))
    md += ('**Where the right values come from.** Every table was made when this page was built, by running the '
           'program with Python\'s line tracing, and worked out a second time by a few lines of Python written for '
           'it; the two had to agree, so the page can never disagree with Python.\n')
    write('practice-trace-it-yourself.md', md)
    return data


if __name__ == '__main__':
    d = page()
    r = subprocess.run(['node', 'tools/ch07_trace_test.js'], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0)
    print(len(d), 'loops,', sum(len(L['rows']) for L in d), 'rows;', K.checks[0], 'checks passed')
