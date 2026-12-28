"""Chapter 1 Python revision 1, online pages for sections 1.6 to 1.10 (28 Dec 2026; online plan v1, O1-1 to O1-10
approved). Each page keeps the items its printed "Online for 1.x" paragraph promises, by their printed names.
Every program is run by a fresh Python and every number is asserted. It also writes tools/ch01_lab_cases.json, the
chapter's expressions, which tools/ch01_lab_test.py adds to its test of the operator lab.
Run:  py -3.12 -X utf8 tools/ch01_pages_b.py   (from the repository folder)."""
import json
import re

import ch01_common as K
import ch01_figures as F
from ch01_common import checks
from ch01_pagekit import (block, book_fig, c, class_xi, from_xi, evals, explained, fig, fold, head, know_more, lab_steps, ok,
                          out_box, screen_of, see, shown, staircase, table, write)
from ch01_common import traceback_of


def stair_md(e):
    r = lab_steps([e])[0]
    ok('lines' in r, e)
    return staircase(e, r['lines'], r['value']) + f'The value is `{r["value"]}`, of type `{r["type"]}`.\n', r


# ------------------------------------------------------------------ 1.6 Operators
FLOORS = [(17, 5), (-17, 5), (17, -5), (-17, -5), (7, 2), (-7, 2), (7.5, 2), (-7.5, 2)]
ANDOR_A = ['0', '5', '""', '"Guest"', '[]', '[1]', 'None', 'True', 'False', '0.0']
ANDOR_B = ['8', '0', '"Riya"', '[]']


def andor_rows():
    rows = []
    for k, a in enumerate(ANDOR_A):
        for op in ('and', 'or'):
            b = ANDOR_B[(k + (op == 'or')) % len(ANDOR_B)]
            e = f'{a} {op} {b}'
            av = eval(a)
            decides = (not av) if op == 'and' else bool(av)
            v = eval(e)
            want = av if decides else eval(b)
            ok(v == want and type(v) is type(want), e)
            rows.append([c(e), 'true' if av else 'false', 'no: A decides' if decides else 'yes', c(repr(v))])
    # the other twenty: the short-circuit at work with an error, and three operands
    for e, why in [('0 and 10 / 0', 'A is false: B, the division by zero, is never worked out'),
                   ('5 or 10 / 0', 'A is true: B is never worked out'),
                   ('5 and 10 / 2', 'A is true: B is worked out and is the answer'),
                   ('"" or 0', 'both count as false: the last is the answer'),
                   ('[] and 7', 'an empty list counts as false'),
                   ('[0] and 7', 'a list with one item counts as true, even if the item is 0'),
                   ('"0" or 9', 'the string "0" is not empty: true'),
                   ('" " and "X"', 'a space is a character: true'),
                   ('0 or "" or "Guest"', '`or` goes on to the first true operand'),
                   ('5 and 8 and 0', '`and` goes on to the first false operand'),
                   ('1 and 2 and 3', 'no operand is false: the last is the answer'),
                   ('0 or 0.0 or None', 'no operand is true: the last is the answer'),
                   ('not 0 and 5', '`not 0` is `True`; `True and 5` gives 5'),
                   ('not (0 and 5)', '`0 and 5` is 0; `not 0` is `True`'),
                   ('5 or 0 and 1 / 0', '`and` first: `5 or (0 and 1 / 0)`; 5 is true, so nothing else is worked out'),
                   ('0 and 5 or 7', '`(0 and 5) or 7`: 0, then 0 or 7'),
                   ('3 > 2 and "yes"', 'the comparison is `True`, so B is the answer'),
                   ('3 > 5 or "no"', 'the comparison is `False`, so B is the answer'),
                   ('None or [] or {}', 'all three count as false: the last'),
                   ('"Cap" and ""', 'A is true: B is the answer, the empty string')]:
        v = eval(e)
        rows.append([c(e), '', why, c(repr(v))])
    ok(len(rows) == 40, len(rows))
    return rows


def page_16():
    md = head('Online for 1.6: operators', 'section 1.6', 'The book has the operator table, the number line of one '
              'division and the short-circuit table; this page draws the number line for eight divisions and works out '
              'forty `and` and `or` expressions')
    md += explained('`//` and `%` with negative numbers')
    md += ('`a // b` goes **down** the number line to the whole number at or below `a / b`; `a % b` is what is left, '
           'so that `(a // b) * b + a % b` gives back `a`. `int(a / b)` goes **towards 0** instead. The three agree when '
           'the answer is positive and differ when it is negative. Each line below was drawn from what Python gives.\n\n')
    rows = []
    for a, b in FLOORS:
        name, (q, r, t) = F.floor(a, b)
        ok(q * b + r == a)
        ok(r == 0 or (r > 0) == (b > 0), (a, b, r))           # the remainder takes the sign of the divisor
        md += f'### `{a} // {b}` and `{a} % {b}`\n\n' + fig(name, f'{a} // {b} on the number line',
                                                               f'{a} / {b} = {a / b}: `//` gives {q}, `%` gives {r}, '
                                                               f'`int()` gives {t}.')
        rows.append([c(f'{a} / {b}'), c(repr(a / b)), c(repr(q)), c(repr(r)), c(repr(t))])
    md += '### The eight in one table\n\n' + table(['Division', '`/`', '`//`', '`%`', '`int(a / b)`'], rows)
    md += ('**Two rules to remember.** `//` goes down, never towards 0. The remainder `%` has the sign of the '
           '**divisor** (the number after `%`), or is 0. With a `float` anywhere, both give a `float`.\n\n')
    md += explained('What `and` and `or` give back')
    md += ('`and` and `or` do not always give `True` or `False`: they give back one of their **operands**. `A and B` '
           'gives A if A counts as false, otherwise B; `A or B` gives A if A counts as true, otherwise B. When A '
           'decides, B is **not worked out at all** (the short-circuit). Forty expressions, each worked out by Python; '
           'cover the last column and say the answer first.\n\n')
    rows = andor_rows()
    md += table(['Expression', 'A counts as', 'B worked out?', 'Gives'], rows[:20], 'lccl')
    md += 'And twenty more, where the short-circuit or the order of `not`, `and`, `or` is the trap:\n\n'
    md += table(['Expression', 'Why', 'Gives'], [[r[0], r[2], r[3]] for r in rows[20:]])
    bits = [('6 & 3', '110 & 011 = 010'), ('6 | 3', '110 | 011 = 111'), ('6 ^ 3', '110 ^ 011 = 101'),
            ('5 & 1', '101 & 001 = 001: 1 for an odd number'), ('True & False', 'on `bool`s, like `and` but '
                                                                                 'without the short-circuit')]
    brows = []
    for e, how in bits:
        v = eval(e)
        brows.append([c(e), c(repr(v)), how])
    ok(eval('6 & 3') == 2 and eval('6 | 3') == 7 and eval('6 ^ 3') == 5)
    md += know_more('Bitwise operators', (
        'The syllabus does not name these, and the recent papers have not asked them; they are here because a student '
        'meets them by mistake: `&` for `and`, `|` for `or`. They work on the **bits** of whole numbers, one place at '
        'a time: `&` gives 1 where both bits are 1, `|` where either is, `^` where exactly one is.\n\n'
        + table(['Expression', 'Gives', 'In bits'], brows) +
        'A trap: `&` comes **before** the comparisons, so `x > 1 & y > 1` is not `(x > 1) and (y > 1)`. Use `and`.'))
    md += class_xi(8, 'Class XI: Chapter 8', 'It teaches every operator of the syllabus, the short-circuit and the '
                   'order of evaluation, with the expression stepper.')
    md += from_xi('1.6')
    write('more-1-6-operators.md', md)


# ------------------------------------------------------------------ 1.7 Precedence and evaluation
FIFTY = [
    '2 + 3 * 4', '(2 + 3) * 4', '10 - 4 - 3', '2 ** 3 ** 2', '(2 ** 3) ** 2', '-3 ** 2', '(-3) ** 2', '20 // 4 * 2',
    '20 / 4 * 2', '17 % 5 * 2', '2 * 17 % 5', '7 + 8 % 3 ** 2', '100 / 10 ** 2', '9 // 2 ** 2', '18 % 4 + 3 * 2',
    '5 + 3 > 7', '5 + 3 > 7 and 2 < 1', '4 > 2 or 1 / 0', 'not 3 > 5', 'not 0 and 7', 'not 7 or 0', '1 or 0 and 0',
    '(1 or 0) and 0', '3 * 2 ** 2 // 5', '30 - 2 ** 3 * 3', '15 // 4 + 15 % 4', '-15 // 4', '-15 % 4', '2 * 3 + 4 * 5',
    '24 / 4 / 2', '2 ** -2', '6 + 3 / 3 * 2', '(6 + 3) / (3 * 2)', '10 > 5 > 1', '5 == 5.0 and 5 is not None',
    '7 // 2 * 2 + 7 % 2', '1 + 2 * 3 - 4 / 2', '50 - 5 * 2 ** 2 // 4', '3 + 3.00', '8 % 3 ** 2 // 2',
    '12 / 4 == 12 // 4', '0 or 9 and 0', '2 < 3 < 1', '"Ab" * 2 + "C"', '"a" + "b" * 3', '4 + 4 // 4 - 4 % 4',
    '(4 + 4) // (4 - 4 % 4)', '2 ** 2 * 3 + 1', 'not (2 > 1 and 3 > 4)', '6 - 2 - 2 * 2 ** 0',
]
CHAPTER_EXPRS = ['14 % 3 ** 2 * 4', '3 - 2 ** 2 ** 3 + 99 / 11', '19 < 11 and 29 > 19 or not 75 > 30', '18*4/6*2/3-8',
                 '7+6/4**2//3+5', '17%2**3*3', '4-2**2**2+81/9', '12-2**3**2+120/10', '30+64**1**2/8', '20/4 == 20//4',
                 '15<9 and 30>15 or not 60>40', 'not 0 or 5 and 0']


def page_17():
    ok(len(FIFTY) == 50 and len(set(FIFTY)) == 50)
    for e in CHAPTER_EXPRS:
        ok(e in K.MD.replace('`', '').replace('⟦', '').replace('⟧', ''), e)
    (K.ROOT / 'tools' / 'ch01_lab_cases.json').write_text(json.dumps(CHAPTER_EXPRS + FIFTY), encoding='utf-8')
    md = head('Online for 1.7: precedence and evaluation', 'section 1.7', 'The book works out twelve expressions one '
              'line below the other; this page gives fifty more to work out yourself, each answer in the same form, and '
              'the operator lab for your own')
    md += explained('Evaluate it yourself')
    md += ('Fifty expressions of the papers\' kind. For each: write it again after each operator, one line below the '
           'other, the highest step of the ladder first (the book\'s Figure 1.2); on one step, from the left, except '
           '`**`, which goes from the right. Then open the answer: it is set out as the book sets it out, with the part '
           'about to be worked out underlined. Every line was made by the operator lab and checked by Python.\n\n')
    for k, e in enumerate(FIFTY, 1):
        sm, r = stair_md(e)
        md += f'**{k}.** `{e}`\n\n' + fold(sm)
    md += explained('The operator lab') + (
        'The page [The operator lab](see-it-operator-lab.md) lets you type any expression of numbers, strings, '
        '`True`, `False`, `None` and lists, and shows each step in the same form, the part being worked out '
        'underlined, with the reason for the operator chosen. Use it to check an expression of your own, or one '
        'from a paper.\n\n')
    md += class_xi('8.7', 'Class XI: Chapter 8, section 8.7', 'The whole of section 8.7: the precedence table, '
                   'associativity and the step lists, with the questions of that chapter.')
    md += from_xi('1.7')
    write('more-1-7-precedence.md', md)

    # the See it page: the operator lab
    ex = ''.join(f'<button class="c1lab-ex" type="button" data-expr="{e.replace(chr(34), "&quot;")}">'
                 f'{e.replace("<", "&lt;").replace(chr(34), "&quot;")}</button> ' for e in CHAPTER_EXPRS)
    lab = head('See it: the operator lab', 'See it, section 1.7', 'Type an expression and watch Python work it out, one '
               'operator at a time, set out as the book sets it out')
    lab += ('Type an expression made of numbers, strings, `True`, `False`, `None`, lists and the operators of the '
            'chapter, then press **Work it out**. Each line works out **one** operator, the one underlined: among the '
            'operators whose operands are already values, the one highest on the ladder (on a tie, the leftmost; `**` '
            'from the right). The right side of `and` and `or` is worked out only if it is needed. The buttons below '
            'the box are the twelve expressions of the chapter.\n\n'
            '<div class="c1lab-box" markdown="0">\n'
            '<input id="c1lab-input" type="text" value="14 % 3 ** 2 * 4" aria-label="An expression" spellcheck="false" '
            'autocomplete="off">\n<button id="c1lab-go" type="button">Work it out</button>\n'
            f'<div>The chapter\'s twelve: {ex}</div>\n<div id="c1lab-out" aria-live="polite"></div>\n</div>\n\n'
            '**The ladder** (the book\'s Figure 1.2): 1 brackets · 2 `**` · 3 unary `-` `+` · 4 `*` `/` `//` `%` · '
            '5 `+` `-` · 6 comparisons, `is`, `in` · 7 `not` · 8 `and` · 9 `or`.\n\n'
            '**What it does not do:** names (type values, not `price`), tuples, dictionaries, `%` on strings, the '
            'bitwise operators, and `is` with anything but `None`, `True` and `False` (compare values with `==`).\n\n'
            '**How it was checked.** This is the expression stepper of the Class XI book, Chapter 8, with the '
            'underlining added. Before this page was published it was run on the chapter\'s 62 expressions and on '
            'five thousand random ones, and every line, value and type matched Python 3.12 (and, where Python stops '
            'with an error, the same error). It is the one page of the chapter where the working is done in your '
            'browser: an expression you type cannot be worked out in advance.\n')
    write('see-it-operator-lab.md', lab, foot=False)


# ------------------------------------------------------------------ 1.8 Conditions
RIGHT = '# the right order: the strongest condition first\nbill = 1200\nif bill >= 1000:\n    delivery = 0\nelif bill >= 500:\n    delivery = 49\nelse:\n    delivery = 99\nprint("Pay", bill + delivery)\n'
WRONG = '# the wrong order: the weaker condition first\nbill = 1200\nif bill >= 500:\n    delivery = 49\nelif bill >= 1000:\n    delivery = 0\nelse:\n    delivery = 99\nprint("Pay", bill + delivery)\n'
TRUTHY = ['0', '0.0', '""', '[]', '()', '{}', 'None', 'False', '1', '-5', '0.1', '"0"', '" "', '"False"', '[0]',
          '[[]]', '(0,)', '{"": 0}', 'True', '"None"']


def page_18():
    md = head('Online for 1.8: conditions', 'section 1.8', 'The book has the shape of `if`–`elif`–`else` and the '
              'delivery program; this page draws the wrong and the right order of its conditions with the path of '
              'one bill, and tries twenty values as conditions')
    md += explained('The order of `elif`')
    md += ('The delivery program, for a bill of ₹1200, written twice: with the strongest condition first, as in the '
           'book, and with the weaker one first. Python asks the conditions from the top and runs the block of the '
           '**first** that is true; the others are never asked. The path of the bill is in orange.\n\n')
    pr, br = shown(RIGHT, title='The right order', expect='Pay 1200')
    pw, bw = shown(WRONG, title='The wrong order', expect='Pay 1249')
    fr, _, pathr = F.flow_program('elif-right', RIGHT)
    fw, _, pathw = F.flow_program('elif-wrong', WRONG)
    md += ('<div class="grid2" markdown="1">\n<div markdown="1">\n\n' + pr +
           fig(fr[0], 'Flowchart of the right order', 'The right order: `bill >= 1000` is true, so delivery is 0.',
               width=330) + '\n</div>\n<div markdown="1">\n\n' + pw +
           fig(fw[0], 'Flowchart of the wrong order', 'The wrong order: `bill >= 500` is true first, so ₹1200 pays '
               '₹49, and the test for ₹1000 is never reached.', width=330) + '\n</div>\n</div>\n\n')
    md += ('**The rule.** When the conditions overlap (every bill of ₹1000 or more is also ₹500 or more), put the '
           '**strongest** first. In the wrong order, the second condition can never be reached by any bill: the program '
           'runs without an error, but it is wrong for every bill of ₹1000 or more, a logical error (section 1.10).\n\n')
    md += explained('Truthy and falsy')
    md += book_fig('c01-falsy-v2.png', 'Which values count as false, and which count as true',
                   'The book\'s figure of section 1.5: the values that count as false, and the traps that count as true.')
    md += ('An `if`, a `while`, `and`, `or` and `not` all ask the same question of a value: does it **count as true**? '
           'Twenty values, each given to `bool()` and to an `if`; Python gave the same answer both ways for every '
           'one.\n\n')
    rows = []
    res = evals('', [f'bool({v})' for v in TRUTHY])
    for v, (_, b) in zip(TRUTHY, res):
        prog = f'if {v}:\n    print("true")\nelse:\n    print("false")\n'
        body, _ = screen_of(prog)
        ok(body == ('true' if b == 'True' else 'false'), v)
        rows.append([c(v), c(b), body])
    ok(sum(r[1] == '`False`' for r in rows) == 8, [r[1] for r in rows])
    md += table(['Value', '`bool()` gives', 'The `if` prints'], rows, 'lcc')
    md += ('Exactly eight count as false: `False`, `None`, the zeros and the empty collections. Every other value, '
           'however it looks (`"0"`, `"False"`, `[0]`, `[[]]`), counts as true.\n\n')
    md += class_xi(9, 'Class XI: Chapter 9', 'It teaches `if`, `if`–`else`, `elif` and nested `if` in full, with '
                   'flowcharts for every program and the "which branch runs" page.')
    md += from_xi('1.8')
    write('more-1-8-conditions.md', md)


# ------------------------------------------------------------------ 1.9 Loops
def page_19(trace_loops):
    md = head('Online for 1.9: loops', 'section 1.9', 'The book traces eight loops and draws the flowcharts of '
              '`break` and `continue`; this page lets you fill in the trace tables yourself, draws each turn of the two '
              'loops with its path, and adds the loop `else`')
    md += explained('Trace it yourself')
    md += ('The trace tables of the chapter\'s questions, and ten more loops to trace, are on the page '
           '[Trace it yourself](see-it-trace-it-yourself.md). Choose a loop; its trace table appears with the cells '
           'empty; fill them in row by row and press **Check**. Every right value was made by Python\'s own tracer when '
           'the page was built.\n\n' + table(['Loop', 'From'], [[t, w] for t, w in trace_loops]))
    md += explained('`break` and `continue`')
    md += ('The two programs of the book, drawn as flowcharts. The first picture of each has the path of the whole '
           'run; then one picture for each different way through the loop, and which values take it.\n\n')
    for label, intro in (('break', 'stop at the first 4'), ('continue', 'skip the multiples of 3')):
        src = block(label)
        prog, body = shown(src, title=label)
        files, turns, boxes = F.flow_program(label, src, cut=True)
        md += f'### `{label}`: {intro}\n\n' + prog + fig(files[0], f'Flowchart of the {label} program',
                                                          f'The {label} program: the path of the whole run.', width=340)
        lo = 1
        values = list(range(1, 11)) if label == 'break' else list(range(1, 8))
        for (seg, which), f in zip(turns, files[1:]):
            vals = [values[i - 1] if i - 1 < len(values) else None for i in which]
            if label == 'break':
                ok(turns[0][1] == [1, 2, 3] and turns[1][1] == [4], turns)
            else:
                ok([t[1] for t in turns] == [[1, 2, 4, 5, 7], [3, 6], [8]], turns)
            if vals == [None] or (label == 'break' and which == [4]):
                pass
            words = (f'`n` is {", ".join(str(v) for v in vals)}' if None not in vals else 'no value is left')
            last = label == 'continue' and None in vals
            cap = ('the loop ends: boxes ' if last else f'{words}: boxes ') + ', '.join(map(str, seg))
            if label == 'break' and which == [4]:
                cap = f'`n` is 4: `break`, boxes {", ".join(map(str, seg))}; 5 to 10 are never reached'
            md += fig(f, f'A turn of the {label} loop', cap + '.', width=300)
            lo += 1
    md += ('**Read the pictures.** `break` (box 4, Yes) leaves the loop at once and goes on after it, though values are '
           'left. `continue` (box 4, Yes) skips only the rest of **this** turn, and goes back to ask for the next value.\n\n')
    els = ('# the loop else: runs only if the loop was not ended by break\nfor n in [3, 5, 7]:\n    if n % 2 == 0:\n'
           '        print("even:", n)\n        break\nelse:\n    print("no even number")\n')
    pe, be = shown(els, expect='no even number')
    md += know_more('The loop `else`', (
        'The syllabus does not name it, and the recent papers have not asked it. A `for` or a `while` may have an '
        '`else`: it runs once, after the loop, **only if the loop was not ended by `break`**. It suits a search: the '
        '`else` says "not found".\n\n' + pe + 'With `[3, 4, 7]` the loop would print `even: 4` and end by `break`, and '
        'the `else` would not run.'))
    pe2, _ = shown(els.replace('[3, 5, 7]', '[3, 4, 7]'), expect='even: 4')
    md += class_xi(10, 'Class XI: Chapter 10', 'It teaches `while`, `range()`, `for`, `break` and `continue`, the loop '
                   'patterns and the nested loops in full, with the "watch the loop" page.')
    md += from_xi('1.9')
    write('more-1-9-loops.md', md)


# ------------------------------------------------------------------ 1.10 Kinds of error
ERRS = [  # (program, what the last line says)
    ('# a bracket missing\na, b = 40, 60\nprint("Avg", (a + b) / 2\n', 'the bracket opened on line 3 is never closed'),
    ('# divided by 0\na, b, n = 40, 60, 0\nprint("Ready")\nprint((a + b) / n)\n', 'a division by zero'),
    ('# a decimal string to int\nqty = int("3.5")\n', 'the string holds no whole number'),
    ('# a number plus a string\nprint(7 + "-")\n', 'an `int` and a `str` cannot be added'),
    ('# change a letter of a string\nsize = "M"\nsize[0] = "L"\n', 'a string cannot be changed in place'),
    ('# a name with no value\ntotal = 499\nprint(totl)\n', 'the name was spelled wrongly, so it has no value'),
    ('# a position that does not exist\ncart = ["Shirt", "Cap"]\nprint(cart[2])\n', 'the list has positions 0 and 1 only'),
    ('# = where == is needed\nbill = 750\nif bill = 750:\n    print("yes")\n', '`=` stores; a condition needs `==`'),
    ('# a block not indented\nbill = 750\nif bill > 500:\nprint("big order")\n', 'the line after a header must be indented'),
    ('# a missing colon\nfor n in range(3)\n    print(n)\n', 'a header ends with a colon'),
]
WHICH = [  # (program, kind, why; for a logical error: what it should print)
    ('print("Total" 750)\n', 'syntax', 'the comma between the items is missing'),
    ('price = 499\nprint(price / 0)\n', 'run-time', 'a division by zero, while the program runs'),
    ('a, b = 40, 60\nprint(a + b / 2)\n', 'logical', 'it prints 70.0, not the average 50.0: `/` comes before `+`'),
    ('for i in range(1, 10):\n    print(i, end=" ")\n', 'logical', 'meant to print 1 to 10, it stops at 9'),
    ('if 5 > 3\n    print("yes")\n', 'syntax', 'the colon after the condition is missing'),
    ('qty = int("two")\n', 'run-time', '`int()` cannot read the word'),
    ('points = 24\npoints =+ 5\nprint(points)\n', 'logical', '`=+ 5` stores +5: it prints 5, not 29'),
    ('cart = ["Shirt"]\nprint(cart[1])\n', 'run-time', 'there is no position 1'),
    ('print("Cap\')\n', 'syntax', 'the string is opened with `"` and never closed'),
    ('n = 10\nwhile n > 0:\n    print(n)\n    n = n - 3\nprint("n is", n)\n', 'logical',
     'meant to stop at 0, it prints down to 1 and ends with n at −2: the check comes before the update'),
    ('Print("Hi")\n', 'run-time', '`Print` with a capital is no name Python knows: a `NameError` when the line runs'),
    ('total = 0\nfor p in [499, 250]:\n    total = p\nprint(total)\n', 'logical',
     'it keeps only the last price, 250: the line should be `total += p`'),
    ('else = 5\n', 'syntax', '`else` is a keyword and cannot be a name'),
    ('mark = "72"\nif mark >= 60:\n    print("pass")\n', 'run-time', 'a `str` cannot be compared with an `int` by `>=`'),
    ('bill = 1200\nif bill >= 500:\n    d = 49\nelif bill >= 1000:\n    d = 0\nprint(d)\n', 'logical',
     'it prints 49; a bill of ₹1200 should pay 0: the conditions are in the wrong order'),
    ('x = 5\n  y = 6\n', 'syntax', 'line 2 is indented for no reason'),
    ('size = "M"\nsize[0] = "L"\n', 'run-time', 'a string cannot be changed in place'),
    ('n = 482\ns = 0\nwhile n > 0:\n    s = s + n // 10\n    n = n // 10\nprint(s)\n', 'logical',
     'meant to add the digits (14), it adds `n // 10` instead of the last digit `n % 10`, and gives 52'),
    ('for n in range(5):\nprint(n)\n', 'syntax', 'the body of the loop is not indented'),
    ('prices = [499, 250]\nprint(prices[0] + prices[2])\n', 'run-time', 'position 2 does not exist'),
]


def page_110():
    md = head('Online for 1.10: kinds of error', 'section 1.10', 'The book shows three programs and a table of '
              'run-time errors; this page reads the message of ten errors line by line, and gives twenty programs to '
              'sort into the three kinds')
    md += explained('Reading an error message')
    md += ('When a program stops, Python prints a message. Read it from the **bottom**: the last line names the error '
           'and says what went wrong; the line above it shows the line of the program, and the line number is in '
           '"line N". (A syntax error is found before anything runs, so it points at the line with a `^` under the '
           'place.) Ten programs, each with its full message as Python printed it.\n\n')
    for k, (src, what) in enumerate(ERRS, 1):
        out, err = traceback_of(src)
        last = err.strip().splitlines()[-1]
        nums = re.findall(r'line (\d+)', err)
        ok(last and nums, src)
        md += (f'### {k}. {src.splitlines()[0][2:].capitalize()}\n\n```python linenums="1"\n{src.rstrip()}\n```\n\n'
               + (out_box(out) if out else '') +
               f'```text title="The message"\n{err.rstrip()}\n```\n\n'
               f'**Read it:** the last line, `{last}`, names the error and the reason: {what}. "line {nums[-1]}" is the '
               f'line to correct.\n\n')
    md += explained('Which kind?')
    md += ('Twenty programs. For each, decide: a **syntax** error (the program does not start), a **run-time** error '
           '(it starts, and stops at one line), or a **logical** error (it runs to the end and gives a wrong answer). '
           'Then open the answer. Each was decided by Python: a syntax error fails to compile; a run-time error compiles '
           'and stops; a logical error runs without a message.\n\n')
    kinds = []
    for k, (src, kind, why) in enumerate(WHICH, 1):
        out, err = traceback_of(src)
        last = err.strip().splitlines()[-1] if err.strip() else ''
        try:
            compile(src, '<p>', 'exec')
            compiles = True
        except SyntaxError:
            compiles = False
        got = 'syntax' if not compiles else ('run-time' if err else 'logical')
        ok(got == kind, (src, got, kind))
        if kind == 'logical':      # what the answer says the program prints
            said = {0: '70.0', 1: '1 2 3 4 5 6 7 8 9', 2: '5', 3: '10\n7\n4\n1\nn is -2', 4: '250', 5: '49', 6: '52'}
            ok(out.strip() == said[len([x for x in kinds if x == 'logical'])], (src, out))
        kinds.append(kind)
        shown_out = (out.rstrip() + ('\n' if out.strip() and last else '') + (last if last else '')).strip()
        ans = (f'**A {kind} error.** {why[0].upper() + why[1:]}.' +
               (f' Python prints:\n\n```text\n{shown_out}\n```\n' if shown_out else '\n'))
        md += f'**{k}.**\n\n```python linenums="1"\n{src.rstrip()}\n```\n\n' + fold(ans)
    ok(kinds.count('syntax') == 6 and kinds.count('run-time') == 7 and kinds.count('logical') == 7, kinds)
    md += class_xi(11, 'Class XI: Chapter 11', 'It teaches the three kinds, reading a message, debugging step by step '
                   'and correcting code, with the "which kind of error" page.')
    md += from_xi('1.10')
    write('more-1-10-kinds-of-error.md', md)


def trace_list():
    """The loops of the trace-it-yourself page, as made by tools/ch01_trace.py."""
    import ch01_trace as T
    return [(t['title'], t['from']) for t in T.LOOPS_INFO()]


if __name__ == '__main__':
    page_16()
    page_17()
    page_18()
    page_19(trace_list())
    page_110()
    print(checks[0], 'checks passed')
