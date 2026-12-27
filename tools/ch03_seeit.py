"""Chapter 3 Functions: the two "See it" pages (27 Dec 2026; online plan v1, section 6; O3-3: every state is made by
Python when the page is built, nothing runs in the browser as Python).
  see-it-step-through.md  the programs of section 3.4 (and three more) step by step: the line that runs, what it does,
                          the names of the main program and of every call open at that moment, and the screen so far.
  see-it-function-lab.md  the functions of the chapter, each with calls to choose from; for each call the screen that
                          Python gave.
The script that shows them is book/assets/javascripts/ch03-functions.js; tools/ch03_page_test.js presses every button.
Run:  py -3.12 tools/ch03_seeit.py   (from the repository folder)."""
import ast
import io
import json
import subprocess
import sys

from ch03_common import block, checks, ok, order, write
from ch03_pagekit import screen_of


# ------------------------------------------------------------------ the step-through
def show(v):
    return 'function' if callable(v) else repr(v)


def parse_line(text):
    """One line of a program as a tree, to find its calls; a header line (if, for, else) is given a body."""
    code_part = text.split('  #')[0].rstrip()
    for t in (code_part, code_part + ' pass'):
        try:
            return ast.parse(t)
        except SyntaxError:
            pass
    return ast.parse('')


def steps_of(src):
    """Run src and record one step for each entry of order(src): the line, what happens, every scope open after the
    step (the main program first, then the calls, innermost last) and the screen so far."""
    lines = src.split('\n')
    screen = io.StringIO()
    steps = []
    pending = []     # steps whose 'after' state is taken at the next event

    def scopes(frame):
        st = []
        f = frame
        while f is not None and f.f_code.co_filename == '<prog>':
            if f.f_code.co_name == '<module>':
                names = [[k, show(v)] for k, v in f.f_globals.items() if not k.startswith('__') and k != 'print']
                st.append(['main program', names])
            else:
                names = [[k, repr(v)] for k, v in f.f_locals.items()]
                st.append([f'{f.f_code.co_name}()', names])
            f = f.f_back
        st.reverse()
        return st

    def settle(frame):
        while pending:
            s = pending.pop()
            s['scopes'] = scopes(frame)
            s['screen'] = screen.getvalue()

    def add(line, text, frame=None, now=False):
        s = {'line': line, 'text': text}
        steps.append(s)
        if now:
            s['scopes'], s['screen'] = scopes(frame), screen.getvalue()
        else:
            pending.append(s)

    def tr(frame, event, arg):
        if frame.f_code.co_filename != '<prog>':
            return tr
        name = frame.f_code.co_name
        if event == 'call' and name != '<module>':
            settle(frame.f_back)
            params = ', '.join(f'{k} = {v!r}' for k, v in frame.f_locals.items())
            add(frame.f_code.co_firstlineno, f'The jump to the header of `{name}()`: ' + (params or 'no parameters'),
                frame, now=True)
        elif event == 'line':
            settle(frame)
            text = lines[frame.f_lineno - 1].strip()
            if name == '<module>' and text.startswith('def '):
                return tr
            calls = [n for n in ast.walk(parse_line(text))
                     if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id != 'print']
            where = 'the main program' if name == '<module>' else f'the body of `{name}()`'
            if calls:
                add(frame.f_lineno, f'Line {frame.f_lineno}, in {where}, needs a call: '
                    + ', '.join(f'`{ast.unparse(cl)}`' for cl in calls) + '.', frame)
            else:
                add(frame.f_lineno, f'Line {frame.f_lineno} runs, in {where}.', frame)
        elif event == 'return' and name != '<module>':
            settle(frame)
            steps[-1]['text'] += f' `return` sends back `{arg!r}`; the call ends.' if \
                lines[steps[-1]['line'] - 1].strip().startswith('return') else \
                f' The body ends; the call gives back `{arg!r}`.'
            back = frame.f_back
            whole = parse_line(lines[back.f_lineno - 1].strip()).body
            alone = len(whole) == 1 and isinstance(whole[0], ast.Expr) and isinstance(whole[0].value, ast.Call) \
                and getattr(whole[0].value.func, 'id', '') == name
            add(back.f_lineno, f'Back on line {back.f_lineno}: ' + (
                f'the call gives `{arg!r}`, which the line does not use.' if alone else
                f'the call is replaced by `{arg!r}`, and the line goes on.'), back)
        return tr

    g = {'print': lambda *a, **k: print(*a, **k, file=screen)}
    code = compile(src, '<prog>', 'exec')
    sys.settrace(tr)
    try:
        exec(code, g)
    finally:
        sys.settrace(None)
    settle(None)
    for s in steps:   # the last steps are settled after the program: take the final globals
        if s.get('scopes') == []:
            s['scopes'] = [['main program', [[k, show(v)] for k, v in g.items() if not k.startswith('__')
                                             and k != 'print']]]
    seq = [s['line'] for s in steps]
    dedup = []
    for s in steps:
        if dedup and dedup[-1]['line'] == s['line'] and s['text'].startswith('Back'):
            continue
        dedup.append(s)
    ok([s['line'] for s in dedup] == order(src), (seq, order(src)))
    real = subprocess.run([sys.executable, '-I', '-c', src], capture_output=True, text=True).stdout
    ok(dedup[-1]['screen'] == real, (dedup[-1]['screen'], real))
    return dedup


STEP_PROGS = [('flow.py', 'flow.py', 'The program of Figure 3.2: one call.'),
              ('Two levels', 'Two levels: discount() is called inside to_pay()', 'A call inside a function: two levels.'),
              ('A call inside a call', 'A call inside a call', 'The inner call runs first; its value is the argument of '
                                                               'the outer one.'),
              ('A default rate', 'A default rate', 'Two calls: one uses the default, one replaces it.'),
              ('global', 'global', 'A function that changes a global name.')]


def strip_answers(src):
    """The chapter's demonstration blocks carry the answers as comments (# 150): the step-through shows them bare."""
    out = []
    for ln in src.split('\n'):
        if '  # ' in ln and ln.split('  # ')[0].strip().startswith('print('):
            ln = ln.split('  # ')[0]
        out.append(ln)
    return '\n'.join(out)


def step_page():
    progs = []
    total = 0
    for title, label, note in STEP_PROGS:
        src = strip_answers(block(label)).rstrip('\n') + '\n'
        st = steps_of(src)
        total += len(st)
        progs.append({'title': title, 'note': note, 'lines': src.rstrip('\n').split('\n'), 'steps': st})
    flow = progs[0]['steps']
    ok([s['line'] for s in flow] == [4, 5, 1, 2, 3, 5, 6])
    ok(flow[2]['scopes'][-1] == ['line_total()', [['price', '499'], ['qty', '2']]], flow[2])
    ok(flow[5]['scopes'] == [['main program', [['line_total', 'function'], ['shirts', '998']]]], flow[5])
    data = json.dumps(progs, ensure_ascii=False)
    ok('</' not in data)
    md = ('# See it: step through a program\n\n*Chapter 3 · See it, section 3.4. Five programs of the chapter, one step '
          f'at a time ({total} steps, every one made by Python when this page was made).*\n\n'
          '**How to read it.** Press **Next**. The line that runs is lit in orange; the line under the program says what '
          'it does. Below it are the names of the **main program**, and, while a call is running, the names of that '
          'call: its parameters and the names its body has made. When the call ends, its box goes: its names are wiped '
          'out. The screen at the bottom shows what has been printed so far.\n\n'
          '<div class="ch03-lab" markdown="0">\n'
          '<p><label>Program: <select id="s03-prog"></select></label> <button type="button" id="s03-start">⏮ Start</button> '
          '<button type="button" id="s03-prev">◀ Back</button> <button type="button" id="s03-next">Next ▶</button></p>\n'
          '<div id="s03-answer"></div>\n</div>\n'
          f'<script id="s03-data" type="application/json">{data}</script>\n'
          '<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse('
          'document.getElementById("s03-data").textContent); Ch03.stepPage(d); });</script>\n\n'
          '*The order of the steps is the order of the book: a call is written as its line, the header, the body, and '
          'the line again (section 3.4).*\n')
    write('see-it-step-through.md', md)
    return total


# ------------------------------------------------------------------ the function lab
LAB = [
    ('line_total()', 'def line_total(price, qty):\n    return price * qty\n', '',
     ['line_total(499, 2)', 'line_total(1299, 1)', 'line_total(2, 499)', 'line_total(499)', 'line_total(499, 2, 10)',
      'line_total("Cap", 2)']),
    ('discount(): a default', block('A default rate').split('print(')[0], '',
     ['discount(1500)', 'discount(1500, 20)', 'discount(1500, rate=20)', 'discount(rate=20, amount=1500)',
      'discount(999)', 'discount()']),
    ('delivery(): two defaults', block('Two defaults').split('print(')[0], '',
     ['delivery(1500)', 'delivery(800)', 'delivery(800, 499)', 'delivery(800, fee=29)', 'delivery(800, 29)',
      'delivery(fee=0, amt=500)', 'delivery(800, fees=29)']),
    ('to_pay(): a function that calls another', block('Two levels: discount() is called inside to_pay()').split(
        'print("Start")')[0], '', ['to_pay(1500)', 'to_pay(999)', 'to_pay(10)', 'to_pay(0)']),
    ('first_costly(): an early return', block('return ends the function').split('prices =')[0], '',
     ['first_costly([299, 499, 1299, 1999], 999)', 'first_costly([299, 499], 999)',
      'first_costly([1999, 1299], 999)', 'first_costly([299, 1299, 1999], 1500)', 'first_costly([], 999)']),
    ('show_total(): print, not return', block('print instead of return').split('total =')[0], '',
     ['show_total(499, 2)', 'show_total(299, 1)']),
    ('bill(): three values', block('bill() returns three values').split('riya_cart =')[0], '',
     ['bill([(499, 2), (1299, 1)])', 'bill([(499, 2), (1299, 1)], 20)', 'bill([(299, 1)])', 'bill([])']),
    ('sale(): a number', block('A number').split('price =')[0], '', ['sale(1500)', 'sale(999)', 'sale(10)']),
    ('add_item(): a list', block('A list').split('riya =')[0], 'riya',
     ['add_item(riya, "Jeans")', 'add_item(riya, "Cap")', 'add_item(riya.copy(), "Cap")', 'add_item(riya)']),
    ('restock(): a dictionary', block('A dictionary').split('shop =')[0], 'shop',
     ['restock(shop, "Cap", 10)', 'restock(shop, "Belt", 4)', 'restock(shop, "Cap", -5)']),
    ('total_received(): Program 1', block('Program 1').split('total_received([')[0], '',
     ['total_received([10, -5, 20, -3, 7])', 'total_received([5, -2, 0, 8])', 'total_received([-4, -1])',
      'total_received([])']),
    ('capital_words(): Program 2', block('Program 2').split('names =')[0], '',
     ['capital_words(["shirt", "denim jeans", "cap"])', 'capital_words(["t-shirt", "JEANS"])', 'capital_words([])']),
    ('avg_len(): Program 3', block('Program 3').split('items =')[0], '',
     ['avg_len(["shirt", "jeans", "cap", "belt"])', 'avg_len(["cap"])', 'avg_len([])']),
    ('price_of(): Program 4', block('Program 4').split('name =')[0], '',
     ['price_of(prices, "Cap")', 'price_of(prices, "Shirt")', 'price_of(prices, "Belt")', 'price_of(prices, "cap")']),
]
STARTS = {'riya': 'riya = ["T-shirt"]\n', 'shop': 'shop = {"Cap": 5}\n'}


def lab_page():
    funcs, n = [], 0
    for title, setup, after, calls in LAB:
        setup = setup.rstrip('\n') + '\n'
        ok('def ' in setup)
        start = STARTS.get(after, '')
        if title.startswith('price_of'):
            start = 'prices = {"Shirt": 799, "Cap": 299}\n'
        results = []
        for call in calls:
            prog = start + f'print({call})\n' + (f'print({after})\n' if after else '')
            scr, msg = screen_of(setup + prog)
            results.append({'call': call, 'prog': prog.rstrip('\n'), 'screen': scr, 'error': bool(msg)})
            n += 1
        funcs.append({'title': title, 'def': setup.rstrip('\n'), 'results': results})
    r = {f['title']: f['results'] for f in funcs}
    ok(r['discount(): a default'][0]['screen'] == '150' and r['discount(): a default'][5]['error'])
    ok(r['show_total(): print, not return'][0]['screen'] == '998\nNone')
    ok(r['add_item(): a list'][2]['screen'] == "None\n['T-shirt']")
    ok(r['avg_len(): Program 3'][2]['error'] and 'ZeroDivisionError' in r['avg_len(): Program 3'][2]['screen'])
    data = json.dumps(funcs, ensure_ascii=False)
    ok('</' not in data)
    md = ('# See it: the function lab\n\n*Chapter 3 · See it, section 3.11. Fourteen functions of the chapter, with '
          f'{n} calls to choose from; every screen was made by Python when this page was made.*\n\n'
          '**How to use it.** Choose a function: its definition appears. Then choose a call. You see the lines that '
          'were run after the definition, and the screen Python gave. Before you look, say what you expect: that is '
          'the practice of an output question.\n\n'
          '<div class="ch03-lab" markdown="0">\n'
          '<p><label>Function: <select id="l03-func"></select></label> <label>Call: <select id="l03-call"></select>'
          '</label></p>\n<div id="l03-answer"></div>\n</div>\n'
          f'<script id="l03-data" type="application/json">{data}</script>\n'
          '<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse('
          'document.getElementById("l03-data").textContent); Ch03.labPage(d); });</script>\n\n'
          'The functions are those of the book, so the definitions are short; the calls include some that fail, '
          'because the error messages are asked too.\n')
    write('see-it-function-lab.md', md)
    return n


if __name__ == '__main__':
    s = step_page()
    n = lab_page()
    r = subprocess.run(['node', 'tools/ch03_page_test.js'], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0)
    print(s, 'steps,', n, 'lab calls;', checks[0], 'checks passed')
