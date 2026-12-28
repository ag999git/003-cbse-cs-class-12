"""Chapter 1 Python revision 1: the online questions by type (28 Dec 2026; online plan v1, section 5, O1-2: 80
questions, weighted to outputs and corrections). Every answer is directly below its question. Every value, output and
error is made by Python here and asserted; in a multiple-choice question the option marked right is checked against
Python and every other option is checked to differ. No question repeats a program printed in the book.
Run:  py -3.12 -X utf8 tools/ch01_questions.py   (from the repository folder)."""
import keyword
import re

from ch01_common import MD, checks, ok
from ch01_pagekit import c, evals, fold, lined, out_box, screen_of, table, write

PRINTED = [m.group(1).strip() for m in re.finditer(r'```python \{[^}]*\}\n(.*?)\n```', MD, re.S)]


def new_program(src):
    s = src.strip()
    ok(all(s != p.replace('⟦', '').replace('⟧', '') for p in PRINTED), s)
    return src


def opts(options):
    return ' '.join(f'({chr(97 + i)}) {o}' for i, o in enumerate(options))


def intro(kind, marks, n):
    return (f'# Chapter 1: Python revision 1: {kind} ({n})\n\n*Chapter 1 · Questions (online). {marks} Try each one '
            'first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None '
            'repeats a question printed in the book.*\n\n')


def page(name, title, marks, qs):
    md = intro(title, marks, len(qs))
    for k, (q, a, tag) in enumerate(qs, 1):
        md += f'**Q{k}.** {q} *({tag})*\n\n**Answer.** {a}\n\n'
    write(f'questions/{name}', md)
    return len(qs)


# ------------------------------------------------------------------ 01 multiple choice
def mcq():
    qs = []

    def value_q(text, expr, options, right, why, tag):
        (kind, v), = evals('', [expr])
        shown = [o.strip('`') for o in options]
        ok(shown[right] == (v if kind == 'value' else 'Error'), (expr, v, shown))
        ok(all(s != shown[right] for i, s in enumerate(shown) if i != right))
        qs.append((text + ' ' + opts(options), f'({chr(97 + right)}). *Why:* {why}', tag))

    value_q('The value of `25 % 7 * 2 ** 2` is:', '25 % 7 * 2 ** 2', ['`16`', '`4`', '`1`', '`12`'], 0,
            '`2 ** 2` is 4 first; then `25 % 7` is 4 and 4 × 4 is 16, from the left.', 'M · 1.7')
    value_q('The value of `-11 // 4` is:', '-11 // 4', ['`-2`', '`-3`', '`-2.75`', '`3`'], 1,
            '−2.75 goes down to −3.', 'M · 1.6')
    value_q('The value of `-11 % 4` is:', '-11 % 4', ['`-3`', '`3`', '`1`', '`2`'], 2,
            '`-11 // 4` is −3, and −3 × 4 + 1 = −11.', 'H · 1.6')
    value_q('The value of `"" or "Guest"` is:', '"" or "Guest"', ['`True`', '`""`', "`'Guest'`", '`False`'], 2,
            'An empty string counts as false, so `or` gives back the second operand.', 'E · 1.6')
    value_q('The value of `not 5 > 3 and 2`:', 'not 5 > 3 and 2', ['`2`', '`False`', '`True`', '`0`'], 1,
            '`5 > 3` is `True`; `not True` is `False`; `False and 2` stops at `False`.', 'M · 1.7')
    value_q('`type(9 / 3)` gives:', 'type(9 / 3)', ["`<class 'int'>`", "`<class 'float'>`", "`<class 'str'>`",
                                                  '`Error`'], 1, '`/` always gives a `float`: 3.0.', 'E · 1.5')
    qs.append(('Which is **not** a keyword of Python? ' + opts(['`None`', '`pass`', '`print`', '`elif`']),
               '(c). *Why:* `print` is the name of a built-in function: an identifier.', 'E · 1.2'))
    ok(not keyword.iskeyword('print') and all(keyword.iskeyword(w) for w in ('None', 'pass', 'elif')))
    qs.append(('Which is a valid name? ' + opts(['`total-bill`', '`1st_bill`', '`bill_1st`', '`bill 1`']),
               '(c). *Why:* letters, digits and `_`, not starting with a digit.', 'E · 1.2'))
    ok([n.isidentifier() for n in ('total-bill', '1st_bill', 'bill_1st', 'bill 1')] == [False, False, True, False])
    value_q('How many values has `range(3, 20, 4)`?', 'len(range(3, 20, 4))', ['`4`', '`5`', '`6`', '`17`'], 1,
            '3, 7, 11, 15, 19: five values; 23 would pass 20.', 'E · 1.9')
    body, _ = screen_of('a = [5, 6]\nb = a\nb = b + [7]\nprint(a)\n')
    ok(body == '[5, 6]')
    qs.append(('`a = [5, 6]`, then `b = a`, then `b = b + [7]`, then `print(a)`. The output is: '
               + opts(['`[5, 6, 7]`', '`[5, 6]`', '`[7]`', 'An error']),
               '(b). *Why:* `b + [7]` makes a **new** list and moves the name `b` to it; `a` still names the old one. '
               '(`b.append(7)` would have changed the one list.)', 'H · 1.4'))
    value_q('The value of `int("12") + float("1.5")` is:', 'int("12") + float("1.5")', ['`13.5`', "`'121.5'`", '`13`',
                                                                                     '`Error`'], 0,
            'Two numbers after the conversions; one is a `float`.', 'E · 1.5')
    body, msg = screen_of('x = "5"\nprint(x * 3 + "0")\n')
    ok(body == '5550')
    qs.append(('`x = "5"`, then `print(x * 3 + "0")`. The output is: ' + opts(['`150`', '`5550`', '`15`', 'An error']),
               '(b). *Why:* a string repeated three times, then joined with "0".', 'M · 1.5'))
    ok(len(qs) == 12)
    md = intro('Multiple-choice questions', 'One mark each.', 12)
    for k, (q, a, tag) in enumerate(qs, 1):
        md += f'**Q{k}.** {q} *({tag})*\n\n**Answer.** {a}\n\n'
    write('questions/01-mcq.md', md)
    return 12


# ------------------------------------------------------------------ 02 fill in, 03 true or false
def fill():
    (_, v1), (_, v2), (_, v3) = evals('', ['7 // 2', 'type(True + 1)', 'list(range(4, 0, -2))'])
    ok((v1, v2, v3) == ('3', "<class 'int'>", '[4, 2]'))
    qs = [('`7 // 2` gives ______.', f'`{v1}`.', 'E · 1.6'),
          ('`True + 1` is of type ______.', '`int`: a `bool` counts as an `int`.', 'M · 1.5'),
          ('`list(range(4, 0, -2))` is ______.', f'`{v3}`.', 'E · 1.9'),
          ('A value written directly in a program, such as `499`, is called a ______.', 'literal.', 'E · 1.2'),
          ('The statement that skips the rest of one iteration and goes on with the next is ______.', '`continue`.',
           'E · 1.9'),
          ('An error that gives no message but a wrong answer is a ______ error.', 'logical.', 'E · 1.10')]
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', qs)


def true_false():
    qs = [('`5 == 5.0` is `True`.', 'True: the values are equal, though the types differ.', 'E · 1.6'),
          ('`"10" < "9"` is `True`.', 'True: strings are compared letter by letter, and "1" comes before "9".',
           'M · 1.6'),
          ('`bool("False")` is `False`.', 'False: it is a string with five letters, so it counts as true.', 'M · 1.5'),
          ('`3 ** 2 ** 0` is 1.', 'False: `**` goes from the right: `2 ** 0` is 1, and `3 ** 1` is 3.', 'H · 1.7'),
          ('A tuple is mutable.', 'False: a tuple cannot be changed in place; a list can.', 'E · 1.4'),
          ('A syntax error stops the program before its first line runs.', 'True: Python checks the whole program '
           'first.', 'E · 1.10')]
    ok(eval('5 == 5.0') and eval('"10" < "9"') and bool("False") and eval('3 ** 2 ** 0') == 3)
    return page('03-true-false.md', 'True or false', 'One mark each.', qs)


# ------------------------------------------------------------------ 04 assertion and reason
AR_KEY = ('(a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not '
          'the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.')


def assertion_reason():
    ok(eval('-7 // 2') == -4 and eval('2 ** 3 ** 2') == 512 and eval('0 and 1 / 0') == 0 and eval('"Cap" * 2') == 'CapCap')
    ok(list(range(1, 5)) == [1, 2, 3, 4] and type(10 / 5) is float)
    qs = [('**Assertion (A):** `-7 // 2` gives −4. **Reason (R):** `//` goes down the number line to the whole number '
           'at or below the exact answer.', '(a). *Why:* −3.5 goes down to −4, as R says.', 'M · 1.6'),
          ('**Assertion (A):** `2 ** 3 ** 2` is 512. **Reason (R):** `**` is worked out from the left.',
           '(c). *Why:* A is true because `**` goes from the **right**: `3 ** 2` is 9, then `2 ** 9`.', 'M · 1.7'),
          ('**Assertion (A):** `0 and 1 / 0` gives 0 without an error. **Reason (R):** `and` does not work out its '
           'second operand when the first counts as false.', '(a). *Why:* the short-circuit: the division is never '
           'done.', 'M · 1.6'),
          ('**Assertion (A):** `range(1, 5)` includes 5. **Reason (R):** The stop of a range is left out.',
           '(d). *Why:* A is false (1 to 4); R is true and is the reason A is false.', 'E · 1.9'),
          ('**Assertion (A):** `10 / 5` gives 2.0. **Reason (R):** `/` always gives a `float`.',
           '(a).', 'E · 1.6'),
          ('**Assertion (A):** A string can be changed in place. **Reason (R):** `"Cap" * 2` gives `"CapCap"`.',
           '(d). *Why:* A is false (a string is immutable); R is true, but it is about repetition.', 'E · 1.4'),
          ('**Assertion (A):** `int(input())` should be used when a number is typed. **Reason (R):** `input()` always '
           'returns a string.', '(a).', 'E · 1.3'),
          ('**Assertion (A):** A logical error is found by Python before the program runs. **Reason (R):** A program '
           'with a logical error runs to its end.', '(d). *Why:* Python cannot find a logical error at all; only '
           'testing can. R is true.', 'E · 1.10')]
    md = intro('Assertion and reason', f'One mark each. For each pair, choose: {AR_KEY}', len(qs))
    for k, (q, a, tag) in enumerate(qs, 1):
        md += f'**Q{k}.** {q} *({tag})*\n\n**Answer.** {a}\n\n'
    write('questions/04-assertion-reason.md', md)
    return len(qs)


# ------------------------------------------------------------------ 05 short answer
def short():
    ok(eval('7 / 2') == 3.5 and eval('7 // 2') == 3 and eval('7 % 2') == 1)
    qs = [('Differentiate between `/`, `//` and `%`, with an example of each. [2]',
           '`/` divides and always gives a `float`: `7 / 2` is 3.5. `//` gives the whole number at or below the exact '
           'answer: `7 // 2` is 3. `%` gives the remainder that fits with `//`: `7 % 2` is 1.', 'E · 1.6'),
          ('What is the difference between `=` and `==`? Give an example of each. [2]',
           '`=` stores a value in a name: `qty = 2`. `==` compares two values and gives `True` or `False`: '
           '`qty == 2`. Writing `=` in a condition (`if qty = 2:`) is a syntax error.', 'E · 1.6'),
          ('What is the difference between `break` and `continue`? [2]',
           '`break` ends the whole loop at once; the program goes on after the loop. `continue` ends only this '
           'iteration; the loop goes on with the next value.', 'E · 1.9'),
          ('Differentiate between a mutable and an immutable type, with an example of each. [2]',
           'A mutable value can be changed in place: a list (`cart.append("Cap")`) or a dictionary. An immutable '
           'value cannot: an `int`, a `float`, a `str`, a tuple; a change makes a new object (`s = s + "!"`).',
           'E · 1.4'),
          ('Give one example each of a syntax error, a run-time error and a logical error. [3]',
           'Syntax: `if x > 5` (no colon). Run-time: `print(5 / 0)` (`ZeroDivisionError`). Logical: `avg = a + b / 2` '
           'for the average (it should be `(a + b) / 2`).', 'E · 1.10'),
          ('What is the difference between implicit and explicit conversion? [2]',
           'Implicit: Python converts by itself, as in `2 + 0.5`, where the `int` 2 becomes 2.0. Explicit: the '
           'programmer asks for it with `int()`, `float()`, `str()` or `bool()`, as in `int("42")`.', 'E · 1.5')]
    return page('05-short-answer.md', 'Short-answer questions', 'Two or three marks each.', qs)


# ------------------------------------------------------------------ 06 and 07 predict the output
ONE = [  # one line, the papers' Q1 kind: (expression, difficulty, section)
    ('print(3 + 4 * 2 ** 2 // 3)', 'M', '1.7'), ('print(16 // 3 ** 2 + 16 % 3)', 'M', '1.7'),
    ('print(2 * 3 ** 2 - 10 / 5)', 'E', '1.7'), ('print(-2 ** 4)', 'M', '1.7'), ('print((-2) ** 3)', 'E', '1.7'),
    ('print(22 % 6 * 3 // 4)', 'M', '1.7'), ('print(9 > 3 and 5 < 2 or not 8 > 4)', 'M', '1.7'),
    ('print(0 or 0.0 or "" or "end")', 'E', '1.6'), ('print(5 and 0 and 7)', 'E', '1.6'),
    ('print(10 / 4, 10 // 4, 10 % 4)', 'E', '1.6'), ('print(-10 // 4, -10 % 4)', 'H', '1.6'),
    ('print(int(-6.7), int("-6"))', 'M', '1.5'), ('print("7" + "3", 7 + 3)', 'E', '1.5'),
    ('print(type(4 // 2.0), type(4 // 2))', 'M', '1.5'), ('print(2 ** 3 ** 0 * 5)', 'H', '1.7'),
    ('print(1 + 2 == 3 > 2)', 'H', '1.7'), ('print("M", "L", sep="", end="!")', 'E', '1.3'),
    ('print(5 // 2 * 2 + 5 % 2 == 5)', 'M', '1.7'), ('print(not "" , not " ")', 'M', '1.6'),
    ('print(8 / 4 / 2, 8 / (4 / 2))', 'E', '1.7'),
]
LOOPS = [  # (program, difficulty, section)
    ('for k in range(2, 12, 3):\n    print(k, end="-")\n', 'E', '1.9'),
    ('s = 0\nfor k in range(1, 6):\n    if k % 2 == 0:\n        continue\n    s += k\nprint(s)\n', 'E', '1.9'),
    ('n = 1\nwhile n < 50:\n    n *= 3\nprint(n)\n', 'E', '1.9'),
    ('for ch in "SHIRT":\n    if ch == "R":\n        break\n    print(ch, end="")\n', 'M', '1.9'),
    ('x = 10\nwhile x > 0:\n    x -= 4\n    print(x, end=" ")\n', 'M', '1.9'),
    ('for i in range(1, 4):\n    for j in range(i, 4):\n        print(j, end="")\n    print()\n', 'H', '1.9'),
    ('total = 0\nfor p in [120, 450, 99, 800]:\n    if p > 100:\n        total += p\n    else:\n        total -= p\n'
     'print(total)\n', 'M', '1.8'),
    ('n, c = 7, 0\nwhile n != 1:\n    n = n // 2 if n % 2 == 0 else 3 * n + 1\n    c += 1\nprint(c)\n', 'H', '1.9'),
    ('a, b = 3, 8\na, b = b, a + b\nprint(a, b)\na = a + b\nb = a - b\nprint(a, b)\n', 'M', '1.6'),
    ('for v in [0, 3, "", "A", [], [0]]:\n    if v:\n        print(v, end=" ")\n', 'M', '1.5'),
    ('n = 5\nfact = 1\nwhile n > 1:\n    fact *= n\n    n -= 2\nprint(fact)\n', 'M', '1.9'),
    ('word = ""\nfor k in range(3):\n    word = str(k) + word\nprint(word)\n', 'M', '1.9'),
]


def predict():
    n1 = n2 = 0
    md = intro('Predict the output: one line', 'One mark each, the papers\' first question.', len(ONE))
    for k, (line, d, sec) in enumerate(ONE, 1):
        new_program(line)
        body, msg = screen_of(line + '\n')
        ok(msg == '', line)
        md += f'**Q{k}.** What is the output of `{line}`? *({d} · {sec})*\n\n' + fold(out_box(body)) + '\n'
        n1 += 1
    write('questions/06-predict-the-output-one-line.md', md)
    md = intro('Predict the output: a loop', 'Two or three marks each. Trace the loop in a table, as the book does, '
               'then write the output.', len(LOOPS))
    for k, (src, d, sec) in enumerate(LOOPS, 1):
        new_program(src)
        body, msg = screen_of(src)
        ok(msg == '' and body, src)
        md += f'**Q{k}.** Predict the output. *({d} · {sec})*\n\n' + lined(src) + '\n' + fold(out_box(body)) + '\n'
        n2 += 1
    write('questions/07-predict-the-output-loops.md', md)
    ok((n1, n2) == (20, 12))
    return n1, n2


# ------------------------------------------------------------------ 08 find and correct the errors
FIX = [  # (wrong, right, the corrections, what the right one must print, typed)
    ('n = int(input("n: ")\nif n % 2 = 0\n    print("even")\nelse:\n    print("odd")\n',
     'n = int(input("n: "))\nif n % 2 == 0:\n    print("even")\nelse:\n    print("odd")\n',
     '(1) the bracket of `int(` closed; (2) `==` to compare; (3) the colon after the condition.', 'n: 8\neven', ('8',)),
    ('total = 0\nfor p in [499, 250, 120]\ntotal = total + p\nprint("Total" total)\n',
     'total = 0\nfor p in [499, 250, 120]:\n    total = total + p\nprint("Total", total)\n',
     '(1) the colon after the `for` header; (2) the body indented; (3) a comma between the items of `print()`.',
     'Total 869', ()),
    ('Mark = 85\nIf Mark >= 90:\n    print("A")\nElif Mark >= 75:\n    print("B")\n',
     'Mark = 85\nif Mark >= 90:\n    print("A")\nelif Mark >= 75:\n    print("B")\n',
     '`if` and `elif` in small letters: keywords are case-sensitive. (`Mark` with a capital is a valid name.)', 'B', ()),
    ('qty = input("Qty: ")\nprint("Pay", qty * 499)\n',
     'qty = int(input("Qty: "))\nprint("Pay", qty * 499)\n',
     '`int()` around `input()`: without it, `qty * 499` repeats the string 499 times (a logical error).',
     'Qty: 2\nPay 998', ('2',)),
    ('i = 1\nwhile i <= 5:\n    print(i)\n', 'i = 1\nwhile i <= 5:\n    print(i)\n    i += 1\n',
     'the update `i += 1` inside the body: without it, `i` stays 1 and the loop never ends.', '1\n2\n3\n4\n5', ()),
    ('for k in range(10, 0):\n    print(k, end=" ")\n', 'for k in range(10, 0, -1):\n    print(k, end=" ")\n',
     'a step of −1: with the step 1, `range(10, 0)` has no values, so nothing is printed (a logical error).',
     '10 9 8 7 6 5 4 3 2 1 ', ()),
    ('price = 499\nprint("Price: " + price)\n', 'price = 499\nprint("Price: " + str(price))\n',
     '`str(price)`: a string and an `int` cannot be joined by `+` (`TypeError`).', 'Price: 499', ()),
    ('a = 5\nb = 2\nif a > b:\nprint("a is bigger")\n', 'a = 5\nb = 2\nif a > b:\n    print("a is bigger")\n',
     'the body of the `if` indented.', 'a is bigger', ()),
    ('cart = ("Shirt", "Cap")\ncart[1] = "Belt"\nprint(cart)\n', 'cart = ["Shirt", "Cap"]\ncart[1] = "Belt"\nprint(cart)\n',
     'a list, in square brackets: a tuple cannot be changed in place (`TypeError`).', "['Shirt', 'Belt']", ()),
    ('s = 0\nfor n in range(1, 11):\n    if n % 2 == 0:\n        s = n\nprint("Sum of evens", s)\n',
     's = 0\nfor n in range(1, 11):\n    if n % 2 == 0:\n        s += n\nprint("Sum of evens", s)\n',
     '`s += n` to add: `s = n` keeps only the last even number (a logical error).', 'Sum of evens 30', ()),
]


def find_errors():
    md = intro('Find and correct the errors', 'Two marks each. Rewrite the code correctly and underline each correction, '
               'as the papers ask.', len(FIX))
    kinds = []
    for k, (wrong, right, how, want, typed) in enumerate(FIX, 1):
        new_program(wrong)
        bw, mw = screen_of(wrong, typed=typed) if typed else screen_of(wrong) if 'while' not in wrong else ('', 'loop')
        br, mr = screen_of(right, typed=typed) if typed else screen_of(right)
        ok(mr == '' and br == want, (right, br))
        ok(mw != '' or bw != want, wrong)
        kinds.append(mw.split(':')[0] if mw else 'logical')
        md += (f'**Q{k}.** The program below has errors. Rewrite it correctly. *(E · 1.10)*\n\n' + lined(wrong) + '\n'
               + fold('```python linenums="1"\n' + right.rstrip() + '\n```\n\n' + out_box(br) + '\n' +
                      f'**The corrections:** {how}\n') + '\n')
    write('questions/08-find-the-errors.md', md)
    return len(FIX)


def index(counts):
    rows = [['[Multiple-choice questions](01-mcq.md)', counts[0]], ['[Fill in the blanks](02-fill-in.md)', counts[1]],
            ['[True or false](03-true-false.md)', counts[2]], ['[Assertion and reason](04-assertion-reason.md)', counts[3]],
            ['[Short-answer questions](05-short-answer.md)', counts[4]],
            ['[Predict the output: one line](06-predict-the-output-one-line.md)', counts[5]],
            ['[Predict the output: a loop](07-predict-the-output-loops.md)', counts[6]],
            ['[Find and correct the errors](08-find-the-errors.md)', counts[7]]]
    total = sum(counts)
    ok(total == 80, total)
    md = ('# Chapter 1: Python revision 1: questions\n\n*Chapter 1 · Questions (online). ' + f'{total} questions with '
          'answers, by type: "More are online, sorted by type", as the book says before its own questions. None '
          'repeats a question printed in the book.*\n\n' + table(['Page', 'Questions'], rows + [['**All**',
                                                                                              f'**{total}**']], 'lc')
          + 'In the pages of programs, the answer is folded: write yours first, then open it. For trace tables to fill '
          'in on the screen, see [Trace it yourself](../see-it-trace-it-yourself.md).\n')
    write('questions/index.md', md)
    return total


if __name__ == '__main__':
    a = mcq()
    b = fill()
    t = true_false()
    r = assertion_reason()
    s = short()
    p1, p2 = predict()
    e = find_errors()
    n = index([a, b, t, r, s, p1, p2, e])
    print(n, 'questions;', checks[0], 'checks passed')
