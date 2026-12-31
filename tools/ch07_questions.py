"""Chapter 7 Stack: the online questions by type (31 Dec 2026; online plan 01-chapters/ch07-stack/ch07-online-plan-v1.md,
section 5, O7-3 approved: 60 questions on 8 pages, and on the questions index "Change one thing" (8) and the 60-second
recall (12)). Made from tools/ch06_questions.py (Chapter 6 is unchanged).
Every answer is directly below its question (folded on the pages of programs). Every output and error is made here by
running Python 3.12 and asserted; in a multiple-choice question the option marked right is checked against Python and
every other option is checked to differ. No program repeats a program of the book or of the section pages, no code piece
of a question repeats one of a printed question, and no statement repeats a sentence of the book (all checked). The
code of an output or find-the-error question has no comments (they would give the answer away); every answer program
has them. Where a question keeps the shape of a printed question that is itself based on a CBSE paper (its "Based on"
line in the book), with new data and a new test, it carries the same "Based on" line.
Run:  py -3.12 -X utf8 tools/ch07_questions.py   (from the repository folder)."""
import re

import ch07_common as K
from ch07_common import MD, block, checks, fold, lined, ok, out_box, run, run_f, table, write

PRINTED = [m.group(1).strip() for m in re.finditer(r'```python \{[^}]*\}\n(.*?)\n```', MD, re.S)]
for _p in K.D.glob('*.md'):          # the programs of the section pages count as printed too
    PRINTED += [m.group(1).strip() for m in re.finditer(r'```python[^\n]*\n(.*?)\n```', _p.read_text(encoding='utf-8'),
                                                         re.S)]
PLAIN = re.sub(r'[`*]', '', MD)
_QLINES = [ln for ln in MD.split('\n') if re.match(r'\((\d)\) |\*\*Q\d+\.\*\*|\*\*\d+\.\*\* |\*\*(Differentiate|Explain|'
                                                   r'Predict)\.\*\*|Assertion|Reason|\*\*\d+\.\*\* \*\*A', ln)]
_QLINES += [m.group(1) for m in re.finditer(r'^::: byte label="Quick check"\n(.*?)\n:::', MD, re.S | re.M)]
PRINTED_Q_CODE = {c for ln in _QLINES for c in re.findall(r'`([^`]+)`', ln)
                  if re.search(r'[(\["+/%=]', c) and not re.fullmatch(r'[\w.]+\(\)', c) and len(c) > 3
                  and not re.fullmatch(r'"\w+"', c)}
# the operations themselves (Table 7.4 of the book) are the words of the subject, not a printed question's code
BASIC = {'stack[-1]', 'stack.pop()', 'stack.append(x)', 'len(stack) == 0', 'len(stack)', 'stack[::-1]', 'pop(0)',
         'pop()', 'append()', 'insert(0, x)', 'S[-1]', 'S.pop()'}
PRINTED_Q_CODE -= BASIC
BASED = {}
for _m in re.finditer(r'^\*\*(Q\d+)\.\*\*(?:(?!\n\*\*Q\d+\.).)*?\nTags: ([^\n]*)', MD, re.S | re.M):
    if 'Based on: ' in _m.group(2):     # one question at a time: never the Tags line of the next one
        BASED[_m.group(1)] = _m.group(2).split('Based on: ')[1].strip()


def based(q):
    ok(q in BASED, q)
    return BASED[q]


def new_question(text):
    for c_ in re.findall(r'`([^`]+)`', text):
        ok(c_ not in PRINTED_Q_CODE, ('printed question code', c_, text))
    return text


def new_program(src):
    s = src.strip()
    ok(all(s != p and not (len(s) > 60 and s in p) for p in PRINTED), s)
    return src


def new_text(t):
    ok(re.sub(r'[`*]', '', t).rstrip('.') not in PLAIN, t)
    return t


def opts(options):
    return ' '.join(f'({chr(97 + i)}) {o}' for i, o in enumerate(options))


def tag(diff, sec, based_on=''):
    return f'*({diff} · {sec}' + (f' · Based on: {based_on}' if based_on else '') + ')*'


def intro(kind, marks, n):
    return (f'# Chapter 7: Stack: {kind} ({n})\n\n*Chapter 7 · Questions (online). {marks} Try each one first. The '
            'difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of '
            'a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in '
            'the book. Every output was made by running Python.*\n\n')


def orders_possible(items):
    """Every order in which items, pushed in this order, can come off a stack, popping whenever we like."""
    found = set()

    def go(i, stack, out):
        if i == len(items) and not stack:
            found.add(tuple(out))
            return
        if i < len(items):
            go(i + 1, stack + [items[i]], out)
        if stack:
            go(i, stack[:-1], out + [stack[-1]])
    go(0, [], [])
    return found


# ------------------------------------------------------------------ 01 multiple choice (10)
def mcq():
    qs = []

    def screen_q(text, src, options, right, why, t):
        new_program(src)
        out = run(src).out.replace('\n', ' ')
        shown = [o.strip('`') for o in options]
        ok(shown[right] == out, (shown[right], out))
        ok(all(s != out for i, s in enumerate(shown) if i != right))
        qs.append((text, src, options, right, why, t))

    qs.append(('Which operation gives the top item of a stack and leaves it there?', '',
               ['push', 'pop', 'peek', 'size'], 2, 'Peek only reads the top (`stack[-1]`); pop takes it off.',
               tag('E', '7.2')))
    can = orders_possible(['A', 'B', 'C'])
    choices = [('C', 'B', 'A'), ('A', 'B', 'C'), ('B', 'C', 'A'), ('C', 'A', 'B')]
    ok([x in can for x in choices] == [True, True, True, False] and len(can) == 5, can)
    qs.append(('A, B and C are pushed in that order; a pop may come between any two pushes. Which order can **not** '
               'come off the stack?', '', [', '.join(x) for x in choices], 3,
               'For C to come first, A and B must both be on the stack, B above A; so B must come off before A. '
               'Python tried every way of mixing the pushes and pops: five orders can come off, and C, A, B is not '
               'one of them.', tag('H', '7.2')))
    screen_q('What is the output?', 'S = [[]]\nprint(len(S) == 0)\n', ['`True`', '`False`', '`None`', '`[]`'], 1,
             '`S` holds one item, an empty list; a stack with one item is not empty.', tag('M', '7.3'))
    screen_q('What is the output?', 'S = [3, 7]\na = S[-1]\nb = S.pop()\nprint(a == b, len(S))\n',
             ['`True 1`', '`True 2`', '`False 1`', '`False 2`'], 0,
             'Peek and pop give the same top item, 7; only the pop takes it off, so one item is left.',
             tag('E', '7.3'))
    screen_q('What is the output?', 'S = [4, 9]\nS.append(S.pop() + 5)\nprint(S)\n',
             ['`[4, 9, 14]`', '`[4, 14]`', '`[14]`', '`[9, 14]`'], 1,
             'The pop takes 9 off; 9 + 5 = 14 is pushed back in its place.', tag('M', '7.3'))
    pairs = {'append() and pop()': ('append', 'pop()'), 'append() and pop(0)': ('append', 'pop(0)'),
             'insert(0, x) and pop(0)': ('insert0', 'pop(0)'), 'insert(0, x) and pop()': ('insert0', 'pop()')}
    first_out = {}
    for name, (put, take) in pairs.items():
        src = 'S = []\nfor x in [1, 2, 3]:\n' + ('    S.append(x)\n' if put == 'append' else '    S.insert(0, x)\n')
        src += f'print(S.{take})\n'
        first_out[name] = run(src).out
    ok(first_out == {'append() and pop()': '3', 'append() and pop(0)': '1', 'insert(0, x) and pop(0)': '3',
                     'insert(0, x) and pop()': '1'}, first_out)
    qs.append(('1, 2 and 3 are added to an empty list in that order. Which pair of methods makes it a stack, so that '
               '3 comes out first?', '',
               ['`append()` and `pop(0)`', '`insert(0, x)` and `pop()`', '`append()` and `pop()`',
                '`append()` and `insert(0, x)`'], 2,
               'Python gave 3 first for `append()` with `pop()` and for `insert(0, x)` with `pop(0)`: both add and '
               'take at the same end. `append()` with `pop(0)`, and `insert(0, x)` with `pop()`, gave 1: a queue. '
               '(d) has no way to take an item out.', tag('M', '7.3')))
    tests = {'st == None': [], 'len(st) == 0': [], 'st == 0': []}
    for st in ([], [0], [5]):
        for t in tests:
            tests[t].append(eval(t, {'st': st}))
    ok(tests == {'st == None': [False, False, False], 'len(st) == 0': [True, False, False],
                 'st == 0': [False, False, False]}, tests)
    ok(run_f('st = []\nprint(st[0] == 0)\n').msg == 'IndexError: list index out of range')
    qs.append(('Which test is `True` for the empty stack `st = []` and `False` for any other stack?', '',
               ['`st == None`', '`len(st) == 0`', '`st[0] == 0`', '`st == 0`'], 1,
               'A list is never `None` or `0`, so (a) and (d) are always `False`; `st[0]` on an empty list stops '
               'with `IndexError`.', tag('E', '7.3')))
    sl = run('stack = [6, 2, 9]\nview = stack[::-1]\nprint(view, stack)\n').out
    ok(sl == '[9, 2, 6] [6, 2, 9]', sl)
    qs.append(('What does `stack[::-1]` do to `stack`?', '',
               ['reverses it in place', 'makes a new list, top first, and leaves `stack` as it was',
                'pops every item', 'stops with an error on an empty stack'], 1,
               f'For `stack = [6, 2, 9]` it gave `[9, 2, 6]`, and `stack` was still `[6, 2, 9]`. On `[]` it gives '
               '`[]`.', tag('E', '7.3')))
    screen_q('What is the output?', 'S = []\nfor n in [5, 2, 8]:\n    if n > 3:\n        S.append(n)\n'
             'print(S.pop() if S else "Empty")\n', ['`5`', '`2`', '`8`', '`Empty`'], 2,
             '5 and 8 pass the test; 8 was pushed last, so it is the top.', tag('E', '7.5'))
    qs.append(('A stack with room for four items holds four. A push now causes', '',
               ['underflow', 'overflow', 'a peek', 'nothing: the stack grows'], 1,
               'Overflow is a push with no room left. A stack kept in a Python list would grow, but this one has a '
               'fixed size of four.', tag('E', '7.2')))
    ok(len(qs) == 10)
    md = intro('Multiple-choice questions', 'One mark each.', len(qs))
    for k, (text, src, options, right, why, t) in enumerate(qs, 1):
        new_question(text)
        md += f'**Q{k}.** {text} {t}\n\n' + (lined(src, bare=True) + '\n' if src else '') + opts(options) + '\n\n'
        md += f'**Answer.** ({chr(97 + right)}) {options[right]}. *Why:* {why}\n\n'
    write('questions/01-mcq.md', md)
    return len(qs)


# ------------------------------------------------------------------ 02 fill in the blanks (5)
def fill():
    g = run('stack = []\nprint(stack.append(5))\n').out
    ok(g == 'None')
    e = run_f('stack = []\nprint(stack[-1])\n').msg
    ok(e == 'IndexError: list index out of range', e)
    i = run('stack = [12, 7, 30]\nprint(len(stack) - 1, stack[len(stack) - 1] == stack.pop())\n').out
    ok(i == '2 True', i)
    q = run('line = []\nfor x in ["T1", "T2", "T3"]:\n    line.append(x)\nprint(line.pop(0))\n').out
    ok(q == 'T1')
    qs = [('The one end of a stack where items go on and come off is called its ______.', 'top',
           'The item there is the top item; in a list stack it is `stack[-1]`.', 'E · 7.1'),
          ('`stack.append(x)` gives back ______.', '`None`',
           f'`print(stack.append(5))` printed `{g}`: `append()` changes the list and gives nothing.', 'E · 7.3'),
          ('A peek on an empty list, `stack[-1]`, stops with `IndexError: ______`.', '`list index out of range`',
           'A pop on an empty list gives a different message: `pop from empty list`.', 'M · 7.3'),
          ('In `stack = [12, 7, 30]`, the item that `pop()` takes is at index ______.', '2 (or −1)',
           'The top is the last index, `len(stack) - 1`; Python gave 2.', 'E · 7.3'),
          ('A list used with `append()` to add and `pop(0)` to take out works as a ______.', 'queue',
           'The first item added, `T1`, came out first: first in, first out.', 'M · 7.3')]
    md = intro('Fill in the blanks', 'One mark each.', len(qs))
    for k, (qq, a, why, t) in enumerate(qs, 1):
        new_question(new_text(qq))
        md += f'**Q{k}.** {qq} *({t})*\n\n**Answer.** {a}. *Why:* {why}\n\n'
    write('questions/02-fill-in.md', md)
    return len(qs)


# ------------------------------------------------------------------ 03 true or false (6)
def true_false():
    same = run('S = [8, 3, 6]\nprint(S[-1] == S.pop())\n').out
    ok(same == 'True')
    empty = run('S = [1, 2]\nS.pop()\nS.pop()\nprint(S, S is None)\n').out
    ok(empty == '[] False', empty)
    loop = run('S = [1, 2, 3]\nn = 0\nwhile S:\n    S.pop()\n    n = n + 1\nprint(n, S)\n').out
    ok(loop == '3 []')
    two = run_f('S = []\nS.append(1, 2)\n').msg
    ok(two == 'TypeError: list.append() takes exactly one argument (2 given)', two)
    glob = run('T = []\ndef put(x):\n    T.append(x)\nput(5)\nprint(T)\n').out
    ok(glob == '[5]')
    bottom = run('S = []\nfor x in "ABC":\n    S.append(x)\nS.pop()\nprint(S[0])\n').out
    ok(bottom == 'A')
    qs = [('For a stack that is not empty, `stack[-1]` and `stack.pop()` give the same item.', True,
           'Both give the top; only `pop()` takes it off.', 'E · 7.3'),
          ('After two pops of a stack of two items, the stack is `None`.', False,
           f'It is still a list, an empty one: Python printed `{empty}`.', 'E · 7.3'),
          ('`while stack:` stops as soon as the stack is empty.', True,
           'An empty list counts as false; the loop popped three items and stopped.', 'E · 7.4'),
          ('`S.append(1, 2)` pushes two items in one step.', False,
           f'`append()` takes one item: `{two}`.', 'M · 7.3'),
          ('A function that pushes onto a global list must say `global` first.', False,
           '`append()` changes the list the name already holds; `global` is needed only to give the name a new '
           'value.', 'M · 7.4'),
          ('The item at the bottom of a stack is the earliest pushed of the items on it.', True,
           'Every later item went on above it; after `"A"`, `"B"`, `"C"` and one pop, the bottom is still `A`.',
           'E · 7.2')]
    md = intro('True or false', 'One mark each.', len(qs))
    for k, (q, a, why, t) in enumerate(qs, 1):
        new_question(new_text(q))
        md += (f'**Q{k}.** State whether the following statement is True or False: {q} *({t})*\n\n'
               f'**Answer.** {"True" if a else "False"}. *Why:* {why}\n\n')
    write('questions/03-true-false.md', md)
    return len(qs)


# ------------------------------------------------------------------ 04 assertion and reason (6)
AR_KEY = ('(a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not '
          'the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.')


def assertion_reason():
    pe = run_f('print([].pop())\n').msg
    ok(pe == 'IndexError: pop from empty list')
    fn = block('Matching parentheses with a stack').split('\nprint(brackets_match(')[0]
    bm = run(fn + '\nprint(brackets_match("((a)"))\n').out.split('\n')
    ok(bm[-1] == 'False' and bm[-2] == ') pop  [\'(\']', bm)
    sa = run('S = [1]\nS = S.append(5)\nprint(S)\n').out
    ok(sa == 'None')
    qs = [('The practical\'s `pop_item()` gives `None` for an empty stack.',
           'A list\'s own `pop()` gives `None` when the list is empty.', 'c',
           f'R is false: `[].pop()` stops with `{pe}`. `pop_item()` gives `None` because it tests first and '
           '`return None` is its own line.', 'M · 7.4'),
          ('`brackets_match("((a)")` returns `False`.', 'One `(` is still on the stack when no character is left.',
           'a', 'The last line returns `len(stack) == 0`, which is `False` with one `(` left.', 'E · 7.5'),
          ('A stack kept in a Python list can underflow.', 'A Python list has no fixed size.', 'b',
           'Both are true, but R explains why a list stack cannot overflow; underflow comes from popping an empty '
           'list.', 'M · 7.2'),
          ('`S = S.append(5)` pushes 5 and keeps the stack.', '`append()` gives back `None`.', 'd',
           f'A is false: `S` became `{sa}`, and the stack was lost. R is true, and it is why A is false.', 'E · 7.3'),
          ('`for x in S[::-1]:` with `print(x)` shows the stack from the top and leaves it whole.',
           'A slice makes a new list.', 'a', 'The loop reads the reversed copy; `S` itself is never changed.',
           'E · 7.3'),
          ('In a pop-all function, "Stack Empty" is printed after the `while` loop, not inside it.',
           'The message should appear once, when no item is left.', 'a',
           'Inside the loop it would follow every item.', 'E · 7.5')]
    md = intro('Assertion and reason', 'One mark each. For each pair, choose: ' + AR_KEY, len(qs))
    for k, (a, r, key, why, t) in enumerate(qs, 1):
        new_question(new_text(a))
        new_question(r)
        md += (f'**Q{k}.** **Assertion (A):** {a} **Reason (R):** {r} *({t})*\n\n**Answer.** ({key}). *Why:* '
               f'{why}\n\n')
    write('questions/04-assertion-reason.md', md)
    return len(qs)


# ------------------------------------------------------------------ 05 short answer (5)
def short():
    ex1 = new_program('# LIFO: three pushes, then three pops\nbag = []\nfor item in ["Cap", "Belt", "Scarf"]:\n'
                      '    bag.append(item)           # pushed in this order\nwhile bag:\n'
                      '    print(bag.pop())           # the last one in comes out first\n')
    o1 = run(ex1).out
    ok(o1 == 'Scarf\nBelt\nCap', o1)
    ex2 = new_program('bag = [2400, 3100]\nprint(bag.append(1800))  # push: gives None\n'
                      'print(bag[-1])            # peek: the top, which stays\nprint(bag.pop())          # pop: '
                      'the top, taken off\nprint(bag)\n')
    o2 = run(ex2).out
    ok(o2 == 'None\n1800\n1800\n[2400, 3100]', o2)
    ex3 = new_program('# without the test, a pop on an empty stack stops the program\nbag = []\n'
                      'print(bag.pop())          # no test first\nprint("this line never runs")\n')
    r3 = run_f(ex3)
    ok(r3.msg == 'IndexError: pop from empty list' and r3.line == 3, (r3.msg, r3.line))
    ex5 = new_program('# the same three print jobs: a stack, then a queue\njobs = ["J1", "J2", "J3"]\n'
                      'stack, queue = list(jobs), list(jobs)\nprint(stack.pop(), queue.pop(0))  # J3 and J1\n')
    o5 = run(ex5).out
    ok(o5 == 'J3 J1', o5)
    qs = [('What does LIFO mean? Show it with three pushes and the pops that follow. [2]',
           '**LIFO** is *last in, first out*: the item pushed last is the first one popped, because a stack is '
           'reached only at its top. Pushed as Cap, Belt, Scarf, the items come off as Scarf, Belt, Cap.',
           lined(ex1) + '\n' + out_box(o1), 'E · 7.1'),
          ('Write the Python lines for push, pop and peek on a list `bag` used as a stack, and say what each gives. '
           '[2]', '`bag.append(x)` pushes and gives `None`; `bag.pop()` takes the top off and gives it; `bag[-1]` '
           'gives the top and leaves it on.', lined(ex2) + '\n' + out_box(o2), 'E · 7.3'),
          ('Why must a pop function test for an empty stack? Show what happens without the test, and name two ways '
           'to guard the pop. [2]',
           'Popping an empty list is underflow: Python stops the program with `IndexError`, so nothing after it '
           'runs. Guard it by testing first (`if len(bag) == 0:` and a message) or by `try` with '
           '`except IndexError:`.', lined(ex3) + '\n' + out_box(r3.screen(), 'Output and error'), 'M · 7.3'),
          ('Name three uses of a stack in software, and say what is pushed in each. [2]',
           'The **Back** button pushes each screen you open; **Undo** pushes each change you make; checking '
           '**brackets** pushes each `(` of an expression. In each, the newest item is the one needed first.', '',
           'E · 7.1'),
          ('Differentiate between a stack and a queue, with the list methods of each. [2]',
           'A **stack** adds and removes at one end, so the last in is the first out (LIFO): `append()` and '
           '`pop()`. A **queue** adds at one end and removes from the other, so the first in is the first out '
           '(FIFO): `append()` and `pop(0)`. The queue is not in this year\'s syllabus.',
           lined(ex5) + '\n' + out_box(o5), 'M · 7.1')]
    md = intro('Short-answer questions', 'Two marks each.', len(qs))
    for k, (q, a, ex, t) in enumerate(qs, 1):
        new_question(q)
        md += f'**Q{k}.** {q} *({t})*\n\n**Answer.** {a}\n\n' + (ex + '\n' if ex else '')
    write('questions/05-short-answer.md', md)
    return len(qs)


# ------------------------------------------------------------------ 06 predict the output (10)
PREDICT = [  # (program, why, the output it must give, tag, an error)
    ('S = [2, 4, 6]\nS.append(S[0] + S[-1])\nprint(S.pop(), S)\n',
     '2 + 6 = 8 is pushed, then popped again before `S` is printed.', '8 [2, 4, 6]', ('E', '7.3'), False),
    ('S = []\nfor w in ["Kurta", "Cap", "Belt"]:\n    S.append(len(w))\nprint(S, S.pop() + S.pop())\n',
     '`print()` works out both arguments before it prints: the two pops (4, then 3) happen first, so `S` is '
     'printed as `[5]`.', '[5] 7', ('H', '7.3'), False),
    ('S = [10, 20, 30]\nwhile len(S) > 0 and S[-1] > 15:\n    print(S.pop(), end=" ")\nprint(S)\n',
     'The loop pops while the top is above 15: 30, then 20; it stops at 10.', '30 20 [10]', ('M', '7.4'), False),
    ('A = [1, 2, 3]\nB = A\nB.pop()\nprint(A, len(B))\n',
     '`B = A` makes a second name for the same list, so the pop through `B` changes `A` too.', '[1, 2] 2',
     ('M', '7.4'), False),
    ('S = []\nfor n in range(1, 6):\n    if n % 2:\n        S.append(n)\n    else:\n        S.pop()\nprint(S)\n',
     'Odd numbers are pushed, even ones pop: 1 on, off; 3 on, off; 5 on.', '[5]', ('M', '7.3'), False),
    ('S = ["(", "("]\nfor ch in "))":\n    S.pop()\nprint(len(S) == 0, S)\n',
     'Two `)` pop the two `(`: they match, and the stack is empty.', 'True []', ('E', '7.5'), False),
    ('S = [100, 200, 300]\ntop = S[-1]\nS[-1] = top + 1\nprint(S.pop(), S)\n',
     '`S[-1] = top + 1` changes the top item in place; the pop then gives the new value.', '301 [100, 200]',
     ('M', '7.3'), False),
    ('def push(st, x):\n    st.append(x)\n    return st\n\nS = []\nT = push(push(S, 1), 2)\nprint(S, T, len(S))\n',
     'Each call pushes onto the one list and returns it, so `T` and `S` are the same list.', '[1, 2] [1, 2] 2',
     ('H', '7.4'), False),
    ('S = [5, 1, 4]\nR = []\nwhile S:\n    R.append(S.pop())\nprint(R[-1], R)\n',
     'Popping all of `S` onto `R` reverses it; the old bottom, 5, is the new top.', '5 [4, 1, 5]', ('M', '7.4'),
     False),
    ('S = [1, 2]\nS.pop()\nS.pop()\nprint(S[-1])\n',
     'Two pops empty the stack; the peek then finds nothing.', '', ('E', '7.3'), True),
]


def predict():
    md = intro('Predict the output', 'One or two marks each. Write the output before you open the answer.',
               len(PREDICT))
    for k, (src, why, want, t, err) in enumerate(PREDICT, 1):
        new_program(src)
        r = run_f(src)
        ok(bool(r.msg) == err, (src, r.msg))
        if err:
            ok(r.msg == 'IndexError: list index out of range' and r.line == 4, (r.msg, r.line))
        else:
            ok(r.out == want, (src, r.out))
        md += f'**Q{k}.** What is the output? {tag(*t)}\n\n' + lined(src, bare=True) + '\n'
        md += fold(out_box(r.screen(), 'Output and error' if err else 'Output') + f'\n*Why:* {why}')
    ok(len(PREDICT) == 10)
    write('questions/06-predict-the-output.md', md)
    return len(PREDICT)


# ------------------------------------------------------------------ 07 find and correct the errors (6)
ERRORS = [  # (with errors, corrected (commented), the corrections, difficulty, typed)
    ('stack = []\ndef push_item(item)\n    stack.push(item)\npush_item("K4417")\nprint(stack)\n',
     'stack = []\ndef push_item(item):        # the colon\n    stack.append(item)       # a list pushes with append()\n'
     'push_item("K4417")\nprint(stack)\n',
     ['line 2: the colon after `def push_item(item)`', 'line 3: `stack.append(item)`: a list has no `push()`'], 'E',
     ()),
    ('def pop_item(stack):\n    if stack == None:\n        print("Underflow")\n    else:\n        return stack[0]\n'
     'print(pop_item([5, 9]))\nprint(pop_item([]))\n',
     'def pop_item(stack):\n    if len(stack) == 0:      # an empty stack is [], never None\n'
     '        print("Underflow")\n    else:\n        return stack.pop()   # the top, taken off\n'
     'print(pop_item([5, 9]))\nprint(pop_item([]))\n',
     ['line 2: `len(stack) == 0`: an empty stack is `[]`, not `None`',
      'line 5: `stack.pop()`: `stack[0]` reads the bottom item and takes nothing off'], 'E', ()),
    ('def display(St):\n    if len(St) = 0:\n        print("Empty Stack")\n    for x in St:\n        print(x)\n'
     'display([10, 20, 30])\n',
     'def display(St):\n    if len(St) == 0:         # == compares; = gives a value\n        print("Empty Stack")\n'
     '    for x in St[::-1]:       # from the top: a reversed copy\n        print(x)\ndisplay([10, 20, 30])\n',
     ['line 2: `==` to compare', 'line 4: `St[::-1]`, to display from the top'], 'E', ()),
    ('Orders = [2400, 3100]\ndef pop_all():\n    while Orders:\n        print(Orders.pop())\n'
     '        print("Stack Empty")\n    Orders = []\npop_all()\n',
     'Orders = [2400, 3100]\ndef pop_all():\n    while Orders:            # until the stack is empty\n'
     '        print(Orders.pop())\n    print("Stack Empty")     # once, after the loop\npop_all()\n',
     ['line 5: the message after the loop, at the level of `while`',
      'line 6: delete `Orders = []`: the loop has already emptied the list, and the line makes `Orders` a local '
      'name, so Python stops at line 3'], 'M', ()),
    ('Stock = {"Kurta": 2, "Cap": 9, "Belt": 1}\nLow = []\ndef push_low():\n    for item in Stock.values():\n'
     '        if Stock[item] < 3:\n            Low.append(item)\npush_low()\nprint(Low)\n',
     'Stock = {"Kurta": 2, "Cap": 9, "Belt": 1}\nLow = []\ndef push_low():\n'
     '    for item in Stock:       # the keys: the item names\n        if Stock[item] < 3:  # test the value\n'
     '            Low.append(item) # push the key\npush_low()\nprint(Low)\n',
     ['line 4: `for item in Stock:`: the loop must give the keys, since line 5 looks each one up'], 'M', ()),
    ('big = []\nfor i in range(3):\n    amount = input("Amount: ")\n    if amount > 2000:\n'
     '        big.append(amount)\nwhile big:\n    print(big.pop(0), end=" ")\nprint()\n',
     'big = []\nfor i in range(3):\n    amount = int(input("Amount: "))  # a number for the test\n'
     '    if amount > 2000:\n        big.append(amount)\nwhile big:\n'
     '    print(big.pop(), end=" ")        # the top: newest first\nprint()\n',
     ['line 3: `int(input(...))`: `input()` gives a string, and a string cannot be compared with 2000',
      'line 7: `big.pop()`: `pop(0)` takes the oldest item, as a queue does'], 'M', ('2400', '900', '3100')),
]


def find_errors():
    md = intro('Find and correct the errors', 'Two marks each, ½ or 1 for each correction, as in the papers. Write the '
               'corrected code and underline each change.', len(ERRORS))
    for k, (bad, good, fixes, diff, typed) in enumerate(ERRORS, 1):
        new_program(bad)
        new_program(good)
        b = run_f(bad, typed)
        g = run_f(good, typed)
        ok(g.msg == '', (good, g.msg))
        ok(b.msg != '' or b.out != g.out, bad)
        if b.msg:
            name = b.msg.split(':')[0]
            what = (f'Python stops with `{name}`' + (' before any line runs' if name == 'SyntaxError' else
                                                      f' on line {b.line}') + '.')
        else:
            what = 'It runs, but wrongly.\n\n' + out_box(b.out)
        md += (f'**Q{k}.** The code below has errors. Rewrite it correctly. *({diff} · 7.3–7.5)*\n\n'
               + lined(bad, bare=True) + '\n')
        md += fold(f'As written: {what}\n\nThe corrections: ' + '; '.join(fixes) + '.\n\n' + lined(good) + '\n'
                   + (out_box(g.out) if g.out else ''))
    ok(run_f(ERRORS[0][0]).msg.startswith('SyntaxError'))
    ok(run_f(ERRORS[1][0]).msg == 'IndexError: list index out of range')
    ok(run_f(ERRORS[3][0]).msg.startswith('UnboundLocalError') and run_f(ERRORS[3][0]).line == 3)
    ok(run_f(ERRORS[4][0]).msg == 'KeyError: 2')
    ok(run_f(ERRORS[5][0], ('2400', '900', '3100')).msg.startswith('TypeError'))
    ok(run(ERRORS[5][1], ('2400', '900', '3100')).out.split('\n')[-1] == '3100 2400')
    write('questions/07-find-the-errors.md', md)
    return len(ERRORS)


# ------------------------------------------------------------------ 08 write the stack functions (12)
WRITE = [  # (question, program, typed, the output's last lines, difficulty, the printed question it is shaped on)
    ('A list `Temps` holds the highest temperatures of the days of a month, for example `Temps = [33, 36, 31, 35, '
     '40, 29, 38]`. Write `push_hot()`, which pushes every temperature of 35 or more onto the stack `Hot`, and '
     '`pop_hot()`, which pops and displays them, then displays "Stack Empty".', '''Temps = [33, 36, 31, 35, 40, 29, 38]
Hot = []                          # the stack

def push_hot():                   # push the days of 35 or more
    for t in Temps:
        if t >= 35:               # "35 or more": >=
            Hot.append(t)

def pop_hot():                    # pop all, then the message
    while Hot:
        print(Hot.pop())
    print("Stack Empty")          # once, after the loop

push_hot()
pop_hot()
''', (), '38\n40\n35\n36\nStack Empty', 'E', 'Q15', '`>=` keeps the boundary day, 35'),
    ('A dictionary `Seats` holds the seats left for each show of a cinema app, `{show: seats}`. Write '
     '`push_full(Seats)`, which pushes onto the stack `Full` every show with no seats left, and `pop_full()`, which '
     'pops and displays the shows, then displays "Stack empty".', '''Full = []                         # the stack

def push_full(Seats):             # Seats: {show: seats left}
    for show in Seats:            # the keys: the shows
        if Seats[show] == 0:      # test the value
            Full.append(show)     # push the key

def pop_full():                   # pop all, then the message
    while Full:
        print(Full.pop())
    print("Stack empty")

push_full({"10 AM": 4, "1 PM": 0, "4 PM": 0, "7 PM": 12})
pop_full()
''', (), '4 PM\n1 PM\nStack empty', 'E', 'Q16', 'the loop goes over the keys and tests each value'),
    ('A nested list `Students` holds `[roll, name, house, marks]`. Write `Push_element(Students)`, which pushes '
     '`[roll, name]` onto the stack `RedTop` for every student of the house "Red" with marks above 80, and '
     '`Pop_element()`, which pops and displays them, then displays "Stack Empty".', '''RedTop = []                                  # the stack

def Push_element(Students):                  # [roll, name, house, marks]
    for rec in Students:
        if rec[2] == "Red" and rec[3] > 80:  # both tests must pass
            RedTop.append([rec[0], rec[1]])  # two fields only

def Pop_element():                           # pop all, then the message
    while RedTop:
        print(RedTop.pop())
    print("Stack Empty")

Students = [[1, "Ira", "Red", 91], [2, "Om", "Blue", 88],
            [3, "Zoya", "Red", 79], [4, "Dev", "Red", 85]]
Push_element(Students)
Pop_element()
''', (), "[4, 'Dev']\n[1, 'Ira']\nStack Empty", 'M', 'Q17', 'two tests joined by `and`; two fields pushed'),
    ('A stack `BookStack` holds records `[title, author, price]`. Write `push_book(BookStack, new_book)`, '
     '`pop_book(BookStack)`, which pops the top record and returns it, or displays "Underflow" if the stack is '
     'empty, and `peep(BookStack)`, which displays the top record without deleting it, or displays "None".',
     '''def push_book(BookStack, new_book):   # push one record
    BookStack.append(new_book)

def pop_book(BookStack):              # pop one and return it
    if len(BookStack) == 0:
        print("Underflow")
    else:
        return BookStack.pop()

def peep(BookStack):                  # show the top, keep it
    if len(BookStack) == 0:
        print("None")
    else:
        print(BookStack[-1])

B = []
push_book(B, ["Wings of Fire", "A P J Abdul Kalam", 299])
push_book(B, ["Malgudi Days", "R K Narayan", 199])
peep(B)
print(pop_book(B))
print(len(B))
''', (), "['Malgudi Days', 'R K Narayan', 199]\n['Malgudi Days', 'R K Narayan', 199]\n1", 'E', 'Q18',
     'peek is `[-1]`; pop is `pop()` after the test'),
    ('Write `push_first4(N, St)`, which pushes the first four elements of the list `N` onto the stack `St`; '
     '`remove_one(St)`, which pops an element and returns it, or displays "Stack Underflow" and returns `None`; and '
     '`show_all(St)`, which displays every element from the top without deleting it, or displays "Empty Stack".',
     '''def push_first4(N, St):     # the first four: N[:4]
    for x in N[:4]:
        St.append(x)

def remove_one(St):         # pop one and return it
    if len(St) == 0:
        print("Stack Underflow")
        return None
    return St.pop()

def show_all(St):           # display without deleting
    if len(St) == 0:
        print("Empty Stack")
    for x in St[::-1]:      # top first
        print(x)

St = []
push_first4([7, 14, 21, 28, 35, 42], St)
print(remove_one(St))
show_all(St)
''', (), '28\n21\n14\n7', 'M', 'Q22', '`N[:4]` is the slice of the first four'),
    ('A stack `AppStack` holds records of apps, each a dictionary with the keys `"App"` and `"Size"` (in MB). '
     'Write `push_app(AppStack, app)`, which pushes `app` if its size is under 100; `pop_app(AppStack)`, which pops '
     'the top record and returns it, or displays "UNDERFLOW"; and `display(AppStack)`, which displays the records '
     'from the top, or displays "EMPTY STACK".', '''def push_app(AppStack, app):       # push if under 100 MB
    if app["Size"] < 100:             # read the field by its key
        AppStack.append(app)

def pop_app(AppStack):             # pop one and return it
    if len(AppStack) == 0:
        print("UNDERFLOW")
    else:
        return AppStack.pop()

def display(AppStack):             # from the top
    if len(AppStack) == 0:
        print("EMPTY STACK")
    for rec in AppStack[::-1]:
        print(rec["App"], rec["Size"])

A = []
for a in [{"App": "Notes", "Size": 40}, {"App": "Maps", "Size": 180},
          {"App": "Pay", "Size": 75}]:
    push_app(A, a)
display(A)
print(pop_app(A)["App"])
''', (), 'Pay 75\nNotes 40\nPay', 'M', 'Q23', 'the size is read by its key, `app["Size"]`'),
    ('Write a program that accepts 6 positive integers from the user and pushes onto a stack every number that is '
     'a multiple of 7. Then it pops them all and displays them on one line.', '''# read 6 numbers; push the multiples of 7; pop them all
sevens = []                         # the stack
for count in range(6):
    n = int(input("Number: "))      # a number, not a string
    if n % 7 == 0:                  # a multiple of 7
        sevens.append(n)
while sevens:                       # pop all, on one line
    print(sevens.pop(), end=" ")
print()
''', ('14', '5', '49', '20', '70', '9'), '70 49 14', 'M', 'Q24', '`n % 7 == 0`; `int()` first'),
    ('A dictionary `Prices` holds `{item: price}`. Write `push_mid(Prices)`, which pushes onto the stack `Mid` the '
     'items priced from 500 to 1500, both included, and `pop_mid()`, which pops and displays them, then displays '
     '"Stack Empty".', '''Mid = []                              # the stack

def push_mid(Prices):                 # {item: price}
    for item in Prices:
        if 500 <= Prices[item] <= 1500:  # both ends included
            Mid.append(item)

def pop_mid():
    while Mid:
        print(Mid.pop())
    print("Stack Empty")

push_mid({"Cap": 399, "Belt": 500, "Kurta": 1299, "Jeans": 1500,
          "Jacket": 2499})
pop_mid()
''', (), 'Jeans\nKurta\nBelt\nStack Empty', 'M', 'Q16', 'the two boundary items, 500 and 1500, are in'),
    ('Write `push_consonants(text, St)`, which pushes onto the stack `St` every letter of `text` that is not a '
     'vowel, and returns how many were pushed. Spaces and digits are not letters.', '''def push_consonants(text, St):   # push the consonants, count them
    count = 0
    for ch in text:
        if ch.isalpha() and ch not in "aeiouAEIOU":  # no vowel
            St.append(ch)
            count = count + 1
    return count

St = []
print(push_consonants("Big Sale 2026", St))
print(St)
''', (), "4\n['B', 'g', 'S', 'l']", 'M', 'Q22',
     '`isalpha()` keeps out the space and the digits'),
    ('Write `reverse_list(L)`, which uses a stack to return a new list with the items of `L` in the reverse order, '
     'without slicing. `L` must not change.', '''def reverse_list(L):              # reverse with a stack, no slice
    stack = []
    for x in L:
        stack.append(x)              # push every item
    result = []
    while stack:
        result.append(stack.pop())   # pop: last first
    return result

codes = ["K1", "K2", "K3"]
print(reverse_list(codes))
print(codes)                         # not changed
''', (), "['K3', 'K2', 'K1']\n['K1', 'K2', 'K3']", 'E', '', 'push all, then pop all'),
    ('Write `transfer(Src, Dst)`, which pops every item of the stack `Src` and pushes it onto the stack `Dst`, and '
     'returns how many items it moved.', '''def transfer(Src, Dst):          # move every item, count them
    moved = 0
    while len(Src) > 0:
        Dst.append(Src.pop())       # pop from one, push onto the other
        moved = moved + 1
    return moved

A, B = [10, 20, 30], [5]
print(transfer(A, B))
print(A, B)
''', (), '3\n[] [5, 30, 20, 10]', 'M', '', 'the top of `Src` lands first, so the order turns over'),
    ('Write `deepest(expression)`, which uses a stack to return the largest number of `(` open at one time, or '
     '`-1` if the parentheses do not match.', '''def deepest(expression):         # the most "(" open at once
    stack = []
    most = 0
    for ch in expression:
        if ch == "(":
            stack.append(ch)
            most = max(most, len(stack))  # the height after a push
        elif ch == ")":
            if len(stack) == 0:     # nothing to match
                return -1
            stack.pop()
    if len(stack) > 0:              # a "(" left open
        return -1
    return most

print(deepest("((2+3)*(4/2))+2"))
print(deepest("(a+(b*(c)))"))
print(deepest("(2+3))"))
''', (), '2\n3\n-1', 'H', '', 'the height of the stack after each push'),
]


def write_functions():
    md = intro('Write the stack functions', 'Three marks each, as Question 30 of the papers. Write your answer, then '
               'open it: it is one correct answer, run, and the marking schemes accept other correct ones.',
               len(WRITE))
    for k, (q, src, typed, want, diff, shaped, test) in enumerate(WRITE, 1):
        new_question(q)
        new_program(src)
        r = run(src, typed)
        ok(r.out.split('\n')[-len(want.split('\n')):] == want.split('\n'), (q[:40], r.out))
        md += f'**Q{k}.** {q} [3] {tag(diff, "7.4–7.5", based(shaped) if shaped else "")}\n\n'
        md += fold(f'The test: {test}.\n\n' + lined(src) + '\n'
                   + out_box(r.out, 'Output' + (', typing ' + ', '.join(typed) if typed else '')))
    write('questions/08-write-the-stack-functions.md', md)
    return len(WRITE)


# ------------------------------------------------------------------ Change one thing (8) and the recall (12)
CHANGES = [  # (label, the line, the new line, extra calls, what happened, the output it must give)
    ('A global stack', 'print(big_orders.pop())', 'print(big_orders.pop(0))', '',
     'The bottom comes off first: 2400, 3100, 2750, the order they were pushed. That is a queue.',
     '[2400, 3100, 2750]\n2400\n3100\n2750\nStack Empty'),
    ('A global stack', 'while big_orders:     # while it has an item', 'if big_orders:', '',
     'An `if` runs once: one pop, and then "Stack Empty" is printed although two items are still on the stack.',
     '[2400, 3100, 2750]\n2750\nStack Empty'),
    ('A global stack', '    print("Stack Empty")  # once, after the loop',
     '        print("Stack Empty")', '',
     'Inside the loop, the message follows every item, and it is wrong the first two times.',
     '[2400, 3100, 2750]\n2750\nStack Empty\n3100\nStack Empty\n2400\nStack Empty'),
    ('Push from a dictionary and a string', 'if sizes_left[size] < 3:', 'if sizes_left[size] <= 4:', '',
     'S, with 4 left, now passes too; it comes first because the keys are gone through in order.',
     "['S', 'M', 'XL']\n['E', 'a', 'e', 'u']"),
    ('Test first', 'return stack.pop()   # the top item', 'print(stack.pop())', '',
     'The item is printed inside the function, which then returns nothing: the caller prints `None` after 7.',
     '7\nNone\nUnderflow\nNone'),
    ('Reverse a string with a stack', 'backwards = backwards + stack.pop()', 'backwards = stack.pop() + backwards',
     '', 'Each popped letter now goes in front, which turns the order back again: the word comes out as it went in.',
     'STACK\nKurta'),
    ('Matching parentheses with a stack', 'return len(stack) == 0   # True if none left', 'return True',
     'print(brackets_match("(()"))',
     'The book\'s two expressions give the same answers, so the change hides; one more call, on `(()`, shows it: '
     'a `(` left open now gives `True`.', None),
    ('The list as a stack', 'orders.append(1800)        # push', 'orders.insert(0, 1800)', '',
     '1800 goes to the bottom, not the top: the peek and the pop now give 3100.',
     '[1800, 2400, 3100]\n3100\n3\n3100\n[1800, 2400]\nFalse'),
]

RECALL = [('What does LIFO stand for?', 'last in, first out'),
          ('Which end of a list is the top of a stack?', 'the end: `stack[-1]`'),
          ('Push with which method?', '`append()`'),
          ('What does a push give back?', '`None`'),
          ('Pop with which method?', '`pop()`, with no index'),
          ('Peek with what?', '`stack[-1]`'),
          ('What is underflow?', 'a pop or a peek on an empty stack'),
          ('What error does `pop()` on `[]` raise?', '`IndexError`'),
          ('The test before every pop?', '`len(stack) == 0`'),
          ('Display from the top without deleting?', '`for item in stack[::-1]:`'),
          ('Where does "Stack Empty" go in a pop-all?', 'after the `while` loop, once'),
          ('`append()` with `pop(0)` makes what?', 'a queue')]


def changes_md():
    md = ('## Change one thing\n\nEach row changes one line of a program of the book. Say what will happen, then open '
          'the answer: the changed program was run.\n\n')
    for k, (label, old, new, extra, why, want) in enumerate(CHANGES, 1):
        src = block(label)
        ok(src.count(old) == 1, (label, old))
        changed = src.replace(old, new) + (extra + '\n' if extra else '')
        r = run(changed, tuple(K.typed_of(label)))
        if want is not None:
            ok(r.out == want, (label, r.out))
        else:
            ok(r.out.split('\n')[-1] == 'True' and r.out.split('\n')[6] == 'True', r.out)
        line = old.split("#")[0].strip()
        if line == new.strip():  # only the indent changes: say so, not "write the same line"
            ok(len(new) - len(new.lstrip()) == len(old) - len(old.lstrip()) + 4, (label, old))
            what = f'Indent `{line}` four more spaces, so that it is inside the loop above it.'
        else:
            what = f'In `{line}`, write `{new.strip()}`.'
        if extra:
            what += f' Then add the line `{extra}`.'
        md += f'**{k}.** *{label}* (the book\'s program). {what}\n\n'
        md += fold(out_box(r.out) + f'\n*What happened:* {why}\n')
    return md


def recall_md():
    md = ('## The 60-second recall\n\nSay the twelve answers aloud in a minute, then open the fold to check.\n\n')
    for k, (q, _) in enumerate(RECALL, 1):
        md += f'{k}. {q}\n'
    md += '\n' + fold(''.join(f'{k}. {a}\n' for k, (_, a) in enumerate(RECALL, 1)), 'The answers')
    for q, a in RECALL:
        for c_ in re.findall(r'`([^`]+)`', a):
            ok(c_.split('(')[0] in MD, c_)
    return md


NAMES = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
         ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
         ('05-short-answer.md', 'Short-answer questions'), ('06-predict-the-output.md', 'Predict the output'),
         ('07-find-the-errors.md', 'Find and correct the errors'),
         ('08-write-the-stack-functions.md', 'Write the stack functions')]


def index(counts):
    rows = [[f'[{t}]({f})', str(n)] for (f, t), n in zip(NAMES, counts)] + [['**All**', f'**{sum(counts)}**']]
    md = ('# Chapter 7: Stack: questions\n\n*Chapter 7 · Questions (online). '
          f'{sum(counts)} questions with answers, by type: "More are online, sorted by type", as the book says before '
          'its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], rows, 'lc') +
          '\nEvery CBSE paper of 2023–24 to 2026–27 asks a 3-mark stack question (Table 7.10 of the book), so '
          '*Write the stack functions* has the most questions, each in a paper\'s shape with new data and a new test, '
          'and *Predict the output* comes next: output questions on `append()` and `pop()` are the 1- and 2-mark '
          'kind. In the pages of programs the answer is folded: write yours first, then open it. More tasks in the '
          'papers\' shapes are on [Practise: the 3-mark stack question](../practise-the-3-mark-stack-question.md).'
          '\n\n')
    md += changes_md() + recall_md()
    write('questions/index.md', md)


if __name__ == '__main__':
    ok(BASED.get('Q15') == 'CBSE 2024' and 'Q14' not in BASED and BASED.get('Q24') == 'CBSE 2026', BASED)
    counts = [mcq(), fill(), true_false(), assertion_reason(), short(), predict(), find_errors(), write_functions()]
    ok(counts == [10, 5, 6, 6, 5, 10, 6, 12] and sum(counts) == 60, counts)
    index(counts)
    print(sum(counts), 'questions,', len(CHANGES), 'changes,', len(RECALL), 'recall;', checks[0], 'checks passed')
