"""Chapter 7 Stack: the two See it pages (31 Dec 2026; online plan ch07-online-plan-v1.md, section 6; O7-4).

  see-it-the-stack.md            push (an amount from the list or one you type), pop, peek, "is it empty?" and size,
                                 with buttons; the stack drawn standing up beside the Python list, [-1] at the top;
                                 what each operation gives, and Python's IndexError on an empty stack (underflow);
                                 the height of the stack as a graph; a switch pop() / pop(0), which makes a queue.
  see-it-matching-parentheses.md brackets_match() of section 7.5 a character at a time, for the book's expressions or
                                 one you type: the characters, the stack, Figure 7.5 with the steps of that character
                                 in orange, the screen of the printed program, and True or False with its step.

As in Chapters 1-6, nothing runs in the browser as Python. Every result the pages show is worked by the page script
book/assets/javascripts/ch07-seeit.js, and that script is tested against Python here: tools/ch07_page_test.js presses
every button of both pages and compares each result with what Python gave for the same presses:
  - 300 sequences of stack operations, run on real Python lists (the values, the lists and the IndexError messages);
  - the book's five expressions and 200 made ones, each run through the printed brackets_match() for its screen.
The test cases are written to tools/ch07_seeit_cases.json (made again on every run).
Run:  py -3.12 -X utf8 tools/ch07_seeit.py   (from the repository folder; ch07_figures.py first)."""
import json
import random
import subprocess

import ch07_common as K
from ch07_common import block, checks, head, ok, run, site_fig, write

AMOUNTS = [2400, 3100, 1800, 2750, 900, 1500]
ROOM = 10                                   # the picture has room for ten items
BM = block('Matching parentheses with a stack')
PRESETS = ['((2+3)*(4/2))+2', '(2+3))', '(()', ')(', '(a(b)']


# ================================================================== the stack, by real Python lists
def python_ops(ops):
    """Run ops on a real Python list; give, after each, the line, what it gave (repr), the error and the list."""
    stack, out = [], []
    for name, value, front in ops:
        line = {'push': f'stack.append({value})', 'pop': 'stack.pop(0)' if front else 'stack.pop()',
                'peek': 'stack[-1]', 'empty': 'len(stack) == 0', 'size': 'len(stack)'}[name]
        gives, err = '', ''
        try:
            if name == 'push':
                gives = repr(stack.append(value))
            elif name == 'pop':
                gives = repr(stack.pop(0) if front else stack.pop())
            elif name == 'peek':
                gives = repr(stack[-1])
            elif name == 'empty':
                gives = repr(len(stack) == 0)
            else:
                gives = repr(len(stack))
        except IndexError as e:
            err = 'IndexError: ' + str(e)
        out.append({'line': line, 'gives': gives, 'err': err, 'list': repr(stack), 'size': len(stack)})
    return out


def stack_cases(n=300):
    rnd = random.Random(7)
    cases = []
    for _ in range(n):
        ops, size = [], 0
        for _ in range(rnd.randint(1, 25)):
            name = rnd.choice(['push', 'push', 'push', 'pop', 'pop', 'peek', 'empty', 'size'])
            if name == 'push' and size == ROOM:
                name = 'pop'
            value = rnd.choice(AMOUNTS) if rnd.random() < 0.6 else rnd.randint(0, 99999)
            front = rnd.random() < 0.25
            ops.append([name, value if name == 'push' else None, front if name == 'pop' else False])
            size = size + 1 if name == 'push' else (max(0, size - 1) if name == 'pop' else size)
        cases.append({'ops': ops, 'python': python_ops([tuple(o) for o in ops])})
    errs = {s['err'] for c in cases for s in c['python'] if s['err']}
    ok(errs == {'IndexError: pop from empty list', 'IndexError: list index out of range'}, errs)
    ok(any(o[0] == 'pop' and o[2] for c in cases for o in c['ops']), 'some pop(0)')
    return cases


# ================================================================== the parentheses, by the printed program
def bm_steps(expr):
    """The steps of brackets_match() for expr, one for each character read (and the start and the end): its case
    (which path of Figure 7.5), the stack after it, and the screen of the printed program so far."""
    stack, screen, steps = [], [], [{'case': 'start', 'at': -1, 'stack': [], 'screen': ''}]
    for i, ch in enumerate(expr):
        if ch == '(':
            stack.append(ch)
            screen.append(f'{ch} push {stack!r}')
            case = 'open'
        elif ch == ')':
            if len(stack) == 0:
                screen.append(f'{ch} nothing to pop')
                screen.append('False')
                steps.append({'case': 'empty', 'at': i, 'stack': [], 'screen': '\n'.join(screen), 'result': False})
                return steps
            stack.pop()
            screen.append(f'{ch} pop  {stack!r}')
            case = 'close'
        else:
            case = 'other'
        steps.append({'case': case, 'at': i, 'stack': list(stack), 'screen': '\n'.join(screen)})
    screen.append(repr(len(stack) == 0))
    steps.append({'case': 'end', 'at': len(expr), 'stack': list(stack), 'screen': '\n'.join(screen),
                  'result': len(stack) == 0})
    return steps


def printed_screen(expr):
    """What the printed program prints for expr: its brackets_match(), its own two prints taken off."""
    fn = BM.split('\nprint(brackets_match(')[0]
    ok(fn.rstrip().endswith('return len(stack) == 0   # True if none left'), fn[-80:])
    return run(fn + f'\nprint(brackets_match({expr!r}))\n').out


def made_expressions(n=200):
    rnd = random.Random(75)
    out = []
    while len(out) < n:
        e = ''.join(rnd.choice('(()))ab+1') for _ in range(rnd.randint(1, 12)))
        if e not in out:
            out.append(e)
    return out


def bm_cases():
    exprs = PRESETS + made_expressions()
    cases = []
    for e in exprs:
        st = bm_steps(e)
        ok(st[-1]['screen'] == printed_screen(e), (e, st[-1]['screen']))
        cases.append({'expr': e, 'steps': st})
    res = {e['expr']: e['steps'][-1]['result'] for e in cases[:len(PRESETS)]}
    ok(res == {'((2+3)*(4/2))+2': True, '(2+3))': False, '(()': False, ')(': False, '(a(b)': False}, res)
    ok({s['case'] for c in cases for s in c['steps']} == {'start', 'open', 'close', 'empty', 'other', 'end'})
    return cases


# ================================================================== the pages
def stack_page():
    data = {'amounts': AMOUNTS, 'room': ROOM}
    js = json.dumps(data)
    md = head('See it: the stack', 'See it, sections 7.2 and 7.3', 'Push, pop and peek with buttons and watch the '
              'stack, the Python list and the height of the stack change; every result is the one Python gives, '
              'and the page was tested against Python on 300 runs of presses')
    md += ('The stack is drawn **standing up**, as in Figure 7.2: index 0 at the bottom, `[-1]` at the top. Beside '
           'it is the same stack as Python prints it. Under each press you see the line of Python it stands for and '
           'what that line gives.\n\n'
           '**Before each press, say what will happen:** what the line gives, and what the stack looks like after '
           'it. Then press and check.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<p><label>Push: <select id="s07-amount"></select></label> '
           '<label>or type a number: <input id="s07-own" class="c07-own" size="7" maxlength="6" '
           'inputmode="numeric"></label></p>\n'
           '<p><button type="button" id="s07-push">push</button>'
           '<button type="button" id="s07-pop">pop</button>'
           '<button type="button" id="s07-peek">peek</button>'
           '<button type="button" id="s07-empty">is it empty?</button>'
           '<button type="button" id="s07-size">size</button>'
           '<button type="button" id="s07-reset">Start again</button></p>\n'
           '<p><label>pop takes: <select id="s07-mode"><option value="top">the top: stack.pop()</option>'
           '<option value="bottom">the bottom: stack.pop(0)</option></select></label></p>\n'
           '<div class="c07-two"><div id="s07-stack"></div><div><div id="s07-list"></div>'
           '<div id="s07-said"></div></div></div>\n'
           '<p class="ch03-cap">The height of the stack after each press</p>\n<div id="s07-graph"></div>\n'
           '<p class="ch03-cap">Every press so far</p>\n<div id="s07-log"></div>\n</div>\n\n'
           f'<script id="s07-data" type="application/json">{js}</script>\n'
           '<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse('
           'document.getElementById("s07-data").textContent); Ch07.stackPage(d); });</script>\n\n'
           '## Things to try\n\n'
           '1. Push 2400, 3100 and 1800, then pop three times. In what order do they come off? Pop once more: '
           'that is **underflow**, and Python stops with `IndexError`.\n'
           '2. Peek, then pop. Both give the same item; only one takes it off. Watch the height graph: the peek '
           'leaves the line level.\n'
           '3. Push three amounts, switch **pop takes** to `pop(0)`, and pop. The item pushed **first** comes '
           'out, and every other item moves down one place: the list is now a **queue**, not a stack.\n'
           '4. Ask **is it empty?** and **size** at any time: they only look, and the stack does not change.\n\n'
           '*The picture has room for ten items; a Python list would go on growing (section 7.2, overflow).*\n\n'
           '*Back to [Online for 7.2](more-7-2-the-operations.md) or [7.3](more-7-3-a-stack-with-a-list.md).*\n')
    write('see-it-the-stack.md', md)


def brackets_page(presets):
    import ch07_figures as F
    pics = ''
    for case in F.BRACKET_PATHS:
        name = f'c07-brackets-path-{case}.png'
        cap = {'start': 'the start: steps 1 and 2 make the empty stack',
               'open': 'a `(`: steps 3, 4 and 5 push it, then back to step 3',
               'other': 'any other character: steps 3, 4 and 6, then back to step 3',
               'close': 'a `)` with a `(` to match: steps 3, 4, 6, 7 and 9 pop it, then back to step 3',
               'empty': 'a `)` on an empty stack: steps 3, 4, 6, 7 and 8 return False at once',
               'end': 'no character left: steps 3, 10 and 11 return True if the stack is empty'}[case]
        pics += (f'<div class="c07-pic" id="s75-pic-{case}" markdown="1">\n\n'
                 + site_fig(name, f'Figure 7.5 with the path of {case} in orange', f'Figure 7.5: {cap}.', 720)
                 + '</div>\n\n')
    data = {'presets': presets}
    js = json.dumps(data, ensure_ascii=False)
    ok('</' not in js)
    md = head('See it: matching parentheses', 'See it, section 7.5', 'Run `brackets_match()` of section 7.5 a '
              'character at a time, on the book\'s expressions or one you type, and watch the stack and the step of '
              'Figure 7.5 that each character takes; tested against the printed program on 205 expressions')
    md += ('Choose an expression, or type your own and press **Use it**. Then press **Next character**. The '
           'character just read is lit; under it are the stack, what the program has printed so far, and Figure 7.5 '
           'with that character\'s steps in orange.\n\n'
           '**Before each press, say which way the character will go:** pushed, popped, passed over, or the end of '
           'the run.\n\n'
           '<div class="ch03-lab" markdown="0">\n'
           '<p><label>Expression: <select id="s75-expr"></select></label> '
           '<label>or type one: <input id="s75-own" class="c07-own" size="18" maxlength="30"></label>'
           '<button type="button" id="s75-use">Use it</button></p>\n'
           '<p><button type="button" id="s75-next">Next character ▶</button>'
           '<button type="button" id="s75-reset">Start again</button></p>\n'
           '<div id="s75-chars"></div>\n<p id="s75-say" class="ch03-step"></p>\n'
           '<div class="c07-two"><div id="s75-stack"></div><div id="s75-screen"></div></div>\n</div>\n\n'
           + pics +
           f'<script id="s75-data" type="application/json">{js}</script>\n'
           '<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse('
           'document.getElementById("s75-data").textContent); Ch07.bracketsPage(d); });</script>\n\n'
           '## Things to try\n\n'
           '1. `((2+3)*(4/2))+2`: how many `(` are on the stack at most? (The height graph of '
           '[Online for 7.5](more-7-5-the-papers-programs.md) draws it.)\n'
           '2. `(2+3))`: which character ends the run, and at which step?\n'
           '3. `(()` and `)(`: both give `False`. Which one ends at step 8, and which at step 10?\n'
           '4. Type an expression of your own that has as many `(` as `)` but still gives `False`.\n\n'
           '*Back to [Online for 7.5](more-7-5-the-papers-programs.md).*\n')
    write('see-it-matching-parentheses.md', md)


if __name__ == '__main__':
    sc = stack_cases()
    bc = bm_cases()
    (K.ROOT / 'tools' / 'ch07_seeit_cases.json').write_text(json.dumps({'stack': sc, 'brackets': bc}),
                                                            encoding='utf-8')
    stack_page()
    brackets_page(bc[:len(PRESETS)])
    r = subprocess.run(['node', str(K.ROOT / 'tools' / 'ch07_page_test.js'), str(K.D),
                        str(K.ROOT / 'book' / 'assets' / 'javascripts' / 'ch07-seeit.js'),
                        str(K.ROOT / 'tools' / 'ch07_seeit_cases.json')], capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0)
    print(len(sc), 'stack runs;', len(bc), 'expressions;', checks[0], 'checks passed')
