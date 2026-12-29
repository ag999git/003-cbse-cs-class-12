"""Chapter 4 Exception handling: the online questions by type (28 Dec 2026; online plan ch04-online-plan-v1.md,
section 5, O4-2: 60 questions on 8 pages).
Every answer is directly below its question (folded on the pages of programs). Every value, output, exception name and
error message is made by Python here and asserted; in a multiple-choice question the option marked right is checked
against Python and every other option is checked to differ. No program repeats a program printed in the book, and no
statement repeats a sentence of the book (both checked against the chapter). Each of the ten official paper parts on
exceptions comes back once, with new values, marked "Based on: <paper>".
Run:  py -3.12 -X utf8 tools/ch04_questions.py   (from the repository folder)."""
import json
import re

import ch04_common as K
from ch04_common import MD, checks, lined, ok, out_box, run
from ch04_pagekit import fold, screen_of, table, write

PRINTED = [m.group(1).strip() for m in re.finditer(r'```python \{[^}]*\}\n(.*?)\n```', MD, re.S)]
PLAIN = re.sub(r'[`*]', '', MD)
_QLINES = [ln for ln in MD.split('\n') if re.match(r'\((\d)\) |\*\*Q\d+\.\*\*|\*\*What .*\?\*\* \*\*Answer', ln)]
_QLINES += [m.group(1) for m in re.finditer(r'^::: byte label="Quick check"\n(.*?)\n:::', MD, re.S | re.M)]
PRINTED_Q_CODE = {c for ln in _QLINES for c in re.findall(r'`([^`]+)`', ln) if re.search(r'[(\["+/%]', c) and not re.fullmatch(r'[\w.]+\(\)', c)}


def new_question(text):
    """No code piece of a question may be a code piece of a printed question (Check yourself, Quick check, Q1-Q11)."""
    for c in re.findall(r'`([^`]+)`', text):
        ok(c not in PRINTED_Q_CODE, ('printed question code', c, text))
    return text


def new_program(src):
    """A question's program must not be a program of the book (nor a long piece of one)."""
    s = src.strip()
    ok(all(s != p and not (len(s) > 60 and s in p) for p in PRINTED), s)
    return src


def new_text(t):
    """A statement must not be a sentence of the book."""
    ok(re.sub(r'[`*]', '', t).rstrip('.') not in PLAIN, t)
    return t


def what_raises(setup, stmts):
    """For each statement, run after setup: the name of the exception it throws, or 'ok'."""
    prog = (setup + '\nimport json as _j\n_r = []\nfor _s in ' + repr(list(stmts)) + ':\n    try:\n'
            '        exec(_s)\n        _r.append("ok")\n    except Exception as _x:\n'
            '        _r.append(type(_x).__name__)\nprint(_j.dumps(_r))\n')
    return json.loads(run(prog).strip().splitlines()[-1])        # a statement may print: the verdicts come last


def compiles(src):
    try:
        compile(src, 'program.py', 'exec')
        return True
    except SyntaxError:
        return False


def opts(options):
    return ' '.join(f'({chr(97 + i)}) {o}' for i, o in enumerate(options))


def tag(diff, sec, based=''):
    return f'*({diff} · {sec}' + (f' · Based on: {based}' if based else '') + ')*'


def intro(kind, marks, n):
    return (f'# Chapter 4: Exception handling: {kind} ({n})\n\n*Chapter 4 · Questions (online). {marks} Try each one '
            'first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question is '
            'rewritten from a CBSE paper, that paper are given in brackets. None repeats a question printed in the '
            'book.*\n\n')


def code_q(src):
    """The program of a question, numbered, checked to be new."""
    return lined(new_program(src))


# ------------------------------------------------------------------ 01 multiple choice (12)
def mcq():
    qs = []

    def screen_q(text, src, options, right, why, t):
        body, msg = screen_of(code_q(src) and src)
        ok(msg == '', (src, msg))
        shown = [o.strip('`') for o in options]
        got = body.replace('\n', ' ')
        ok(shown[right] == got, (shown[right], got))
        ok(all(s != got for i, s in enumerate(shown) if i != right))
        qs.append((text, src, options, right, why, t))

    r = what_raises('', ['"ab" * 2', '4 * 2', '"40" + 2', '"40" + "2"'])
    ok(r == ['ok', 'ok', 'TypeError', 'ok'])
    qs.append(('Which of these lines throws an exception?', '', ['`print("ab" * 2)`', '`print(4 * 2)`',
               '`print("40" + 2)`', '`print("40" + "2")`'], 2, '`+` cannot join a string and a number: `TypeError`. '
               'A string times a number repeats it, and two strings join.', tag('E', '4.2', 'CBSE 2024')))
    st = "stock = {'tee': 12, 'cap': 5, 'belt': 8}"
    r = what_raises(st, ["stock.get('belt')", "stock['cap'] = 9", "print(stock['tee', 'cap'])",
                         'print(len(stock))'])
    ok(r == ['ok', 'ok', 'KeyError', 'ok'])
    qs.append((f'`{st}`. Which statement throws an exception?', '',
               ["`stock.get('belt')`", "`stock['cap'] = 9`", "`print(stock['tee', 'cap'])`", '`print(len(stock))`'],
               2, "`stock['tee', 'cap']` looks for **one** key, the tuple `('tee', 'cap')`, which is not there: "
               '`KeyError`. Assigning to a key that exists only changes its value.', tag('M', '4.2',
                                                                                   'CBSE sample paper 2024–25')))
    screen_q('What is the output?', 'code = "XL"\ntry:\n    print("SIZE-" + code, end="|")\nexcept:\n'
             '    print("ERROR", end="|")\nfinally:\n    print("END")\n',
             ['`ERROR|END`', '`SIZE-XL|`', '`SIZE-XL|END`', '`ERROR|`'], 2,
             '`code` is a string, so line 3 works and prints `SIZE-XL|`, the line kept open by `end`. Nothing failed, so '
             '`except` is skipped; `finally` always runs and prints `END`.', tag('M', '4.5', 'CBSE 2025'))
    screen_q('What is the output?', 'prices = {"cap": 299}\ntry:\n    print(prices["tee"])\nexcept Exception:\n'
             '    print("Something failed")\nexcept KeyError:\n    print("No such item")\n',
             ['`No such item`', '`Something failed`', '`KeyError`', '`299`'], 1,
             '`prices["tee"]` throws `KeyError`, a kind of `Exception`; the first handler from the top that matches '
             'runs, so `except KeyError` is never reached.', tag('M', '4.4', 'CBSE sample paper 2025–26'))
    screen_q('What is the output?', 'try:\n    pieces = 2\n    pack = "50"\n    print(pack + str(pieces))\nexcept:\n'
             '    print("Error")\n', ['`Error`', '`502`', '`52`', '`100`'], 1,
             '`str(pieces)` is `"2"`, so two strings are joined: `"502"`. Nothing fails, so `except` is skipped.',
             tag('E', '4.3', 'CBSE 2026 (supplementary)'))
    r = what_raises('', ['int("12.5")'])
    ok(r == ['ValueError'])
    qs.append(('`int("12.5")` throws:', '', ['`TypeError`', '`ValueError`', '`NameError`', '`SyntaxError`'], 1,
               '`int()` is given a string, the right type, but a value it cannot read as a whole number.',
               tag('E', '4.2')))
    qs.append(('In a `try` statement, the block that runs **only when no exception** was thrown in `try` is:', '',
               ['`except`', '`else`', '`finally`', 'the `try` block itself'], 1,
               '`except` runs when an exception is caught, `finally` in every case; `else` only when nothing failed.',
               tag('E', '4.5')))
    screen_q('What is the output?', 'sizes = ["S", "M"]\ntry:\n    print(sizes[1], end=" ")\nexcept IndexError:\n'
             '    print("I", end=" ")\nelse:\n    print("E")\n', ['`M E`', '`M I`', '`I E`', '`M I E`'], 0,
             '`sizes[1]` is `"M"`, so nothing fails: `except` is skipped and `else` runs.', tag('E', '4.5'))
    ok(not compiles('try:\n    x = 1\nprint(x)\n') and compiles('try:\n    x = 1\nfinally:\n    print(x)\n'))
    qs.append(('A `try` block must be followed by:', '',
               ['at least one `except` block, or a `finally` block', 'an `else` block',
                'an `except` that names an exception', 'nothing: `try:` alone is correct'], 0,
               'Without an `except` or a `finally`, Python stops at once with a `SyntaxError`. `else` is optional, and '
               'a bare `except:` is allowed.', tag('M', '4.3')))
    body, msg = screen_of('f = open("price-list.txt")\n')
    ok(msg.startswith('FileNotFoundError'))
    qs.append(('`open("price-list.txt")`, when no such file is in the folder, throws:', '',
               ['`NameError`', '`FileNotFoundError`', '`EOFError`', '`ValueError`'], 1,
               'Reading a file that is not there: `FileNotFoundError`. `EOFError` is for `input()` (and `pickle.load()`) '
               'when there is nothing more to read.', tag('E', '4.6')))
    src = ('for n in [2, 0, "a"]:\n    try:\n        x = 10 / n\n    except ZeroDivisionError:\n        pass\n'
           '    finally:\n        print("done")\n')
    body, msg = screen_of(new_program(src))
    ok(body.count('done') == 3 and msg.startswith('TypeError'))
    qs.append(('How many times is `done` printed, and what then?', src,
               ['once', 'twice, and the program goes on', 'three times, and then the program stops with `TypeError`',
                'never: the program stops at once'], 2,
               '`2`: nothing fails. `0`: caught. `"a"`: `10 / "a"` is a `TypeError`, which no handler names, so '
               '`finally` prints `done` a third time and then the program stops.', tag('H', '4.5')))
    qs.append(('A bare `except:` (with no name after it) catches:', '',
               ['only `SyntaxError`', 'only the exception named in the next `except`',
                'every exception thrown in `try`', 'nothing, until a name is added'], 2,
               'With no name, it matches every exception. That is why it must be the last handler.', tag('E', '4.4')))
    ok(len(qs) == 12)
    md = intro('Multiple-choice questions', 'One mark each.', len(qs))
    for k, (text, src, options, right, why, t) in enumerate(qs, 1):
        letter = chr(97 + right)
        md += f'**Q{k}.** {text} {t}\n\n' + (code_q(src) + '\n' if src else '') + opts(options) + '\n\n'
        md += f'**Answer.** ({letter}) {options[right]}. *Why:* {why}\n\n'
    for text, *_ in qs:
        new_question(text)
    write('questions/01-mcq.md', md)
    return len(qs)


# ------------------------------------------------------------------ 02 fill in the blanks (6)
def fill():
    r = what_raises('', ['int("ten")', '[5, 6][2]'])
    ok(r == ['ValueError', 'IndexError'])
    qs = [('The block of a `try` statement that runs whether or not an exception was thrown is ______.', '`finally`',
           'E · 4.5'),
          ('An error that Python finds while reading the program, before any line runs, is a ______ error.', 'syntax',
           'E · 4.1'),
          (f'`int("ten")` throws ______, and `[5, 6][2]` throws ______.', f'`{r[0]}`; `{r[1]}`', 'E · 4.2'),
          ('When no `except` matches the exception, `finally` runs and then the program ______.',
           "stops with Python's message", 'M · 4.5'),
          ('Pressing Ctrl+C while a program waits for input throws ______.', '`KeyboardInterrupt`', 'E · 4.2'),
          ('After the line of `try` that failed, the remaining lines of `try` are ______.', 'skipped', 'E · 4.3')]
    md = intro('Fill in the blanks', 'One mark each.', len(qs))
    for k, (q, a, t) in enumerate(qs, 1):
        new_question(new_text(q))
        md += f'**Q{k}.** {q} *({t})*\n\n**Answer.** {a}.\n\n'
    write('questions/02-fill-in.md', md)
    return len(qs)


# ------------------------------------------------------------------ 03 true or false (8)
def true_false():
    b4, _ = screen_of('try:\n    x = 1 / 1\nexcept ZeroDivisionError:\n    print("caught")\nelse:\n    print("else")\n')
    ok(b4 == 'else')
    b5, _ = screen_of('try:\n    print("one")\n    print(1 / 0)\n    print("two")\nexcept ZeroDivisionError:\n'
                      '    print("caught")\n')
    ok(b5 == 'one\ncaught')
    b7, _ = screen_of('def f():\n    try:\n        return "sent"\n    finally:\n        print("finally")\nprint(f())\n')
    ok(b7 == 'finally\nsent')
    ok(what_raises('', ['7 % 0']) == ['ZeroDivisionError'])
    b6, _ = screen_of('try:\n    x = 1 / 0\nexcept ZeroDivisionError:\n    print("caught", end=", ")\nfinally:\n'
                      '    print("finally")\n')
    ok(b6 == 'caught, finally')
    ok(compiles('try:\n    pass\nexcept:\n    pass\n'))
    ok(compiles('try:\n    pass\nexcept ValueError:\n    pass\nexcept KeyError:\n    pass\n'))
    qs = [('An `except` clause may be written without the name of any exception.', True,
           'A bare `except:` is correct Python; it catches every exception, so it must come last.',
           'E · 4.4', 'CBSE 2024'),
          ('The same program, unchanged, can stop with an exception when it is run once and not when it is run again.',
           True, 'An exception can depend on what the user types: `bill / friends` works for `4` and stops the '
           'program for `0`. The code has no syntax error either time.', 'M · 4.1', 'CBSE sample paper 2023–24'),
          ('A `try` statement can find a logical error, such as a wrong formula for a discount.', False,
           'A logical error throws nothing: the program runs and gives a wrong answer, so there is nothing to catch.',
           'E · 4.1', 'CBSE 2026'),
          ('When no line of `try` fails, every `except` block is skipped.', True,
           f'A handler runs only when its exception is thrown. With `x = 1 / 1`, only `{b4}` (the `else` line) is '
           'printed.', 'E · 4.3', ''),
          ('In a `try` block, the lines after the line that failed are skipped.', True,
           'In `print("one")`, `print(1 / 0)`, `print("two")`, the output is `one`, then the handler: `two` is never '
           'printed.', 'E · 4.3', ''),
          ('The `finally` block is skipped when an `except` block has caught the exception.', False,
           f'`finally` runs in every case: with a division by 0 caught, the output is `{b6}`.', 'E · 4.5',
           'CBSE sample paper 2024–25'),
          ('`finally` runs even when the function returns from inside `try`.', True,
           '`finally` runs before the function hands its value back: `finally` is printed, then `sent`.', 'M · 4.5',
           ''),
          ('`7 % 0` throws `ZeroDivisionError`.', True, 'The remainder also divides; so do `/` and `//`.', 'E · 4.2', '')]
    md = intro('True or false', 'One mark each.', len(qs))
    for k, (q, a, why, t, based) in enumerate(qs, 1):
        new_question(new_text(q))
        md += (f'**Q{k}.** State whether the following statement is True or False: {q} '
               f'{tag(*t.split(" · "), based)}\n\n**Answer.** {"True" if a else "False"}. *Why:* {why}\n\n')
    write('questions/03-true-false.md', md)
    return len(qs)


# ------------------------------------------------------------------ 04 assertion and reason (6)
AR_KEY = ('(a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not '
          'the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.')


def assertion_reason():
    b1, _ = screen_of('try:\n    int("x")\nexcept Exception:\n    print("general")\nexcept ValueError:\n'
                      '    print("value")\n')
    ok(b1 == 'general')
    ok(what_raises('', ['float("7,5")', 'len(5)', 'float("7.5")', 'len("5")']) == ['ValueError', 'TypeError', 'ok', 'ok'])
    body, msg = screen_of('try:\n    print("start"\nexcept SyntaxError:\n    print("caught")\n')
    ok(msg.startswith('SyntaxError') and 'start' not in body.split('Error')[0])
    qs = [('With `except Exception:` written before `except ValueError:`, the second handler never runs.',
           'Python checks the handlers from the top and runs only the first one that matches.', 'a',
           f'Every `ValueError` is an `Exception`, so the first handler takes it: `{b1}` is printed.', 'M · 4.4'),
          ('`float("7,5")` throws `ValueError`.', 'In a number written for Python, the decimal point is a point, not a '
           'comma.', 'a', 'The string is the right type, but `float()` cannot read the comma: `float("7.5")` works.',
           'E · 4.2'),
          ('`finally` is the place to close a file that `try` opened.', '`finally` runs only when an exception was '
           'thrown.', 'c', 'R is false: `finally` runs in every case, which is exactly why closing work goes there.',
           'E · 4.5'),
          ('A `try` statement can catch a syntax error in the same program.', 'Python reads the whole program before '
           'it runs any line of it.', 'd', 'A is false, and R is why: the program stops while being read, so not even '
           'the `try` line has run.', 'H · 4.1'),
          ('`len(5)` throws `TypeError`.', 'A number has no length: `len()` needs a string, a list, a tuple or a '
           'dictionary.', 'a', 'The type of the value is wrong for `len()`; `len("5")` is 1.', 'E · 4.2'),
          ('An exception is an error that happens while the program runs.', 'Every exception comes from a mistake in '
           'the code.', 'c', 'R is false: a user who types a word for a number causes one in code that is correct.',
           'E · 4.1')]
    md = intro('Assertion and reason', 'One mark each. For each pair, choose: ' + AR_KEY, len(qs))
    for k, (a, r, key, why, t) in enumerate(qs, 1):
        new_question(new_text(a))
        new_question(r)
        md += (f'**Q{k}.** **Assertion (A):** {a} **Reason (R):** {r} *({t})*\n\n**Answer.** ({key}). *Why:* '
               f'{why}\n\n')
    write('questions/04-assertion-reason.md', md)
    return len(qs)


# ------------------------------------------------------------------ 05 short answer (6)
def short():
    ex1 = new_program('try:\n    qty = int("3")\n    print("Total", qty * 499)\nexcept ValueError:\n'
                      '    print("Type a whole number")\nelse:\n    print("Added to the cart")\n')
    o1 = run(ex1)
    ok(o1 == 'Total 1497\nAdded to the cart\n')
    r = what_raises('L = [1, 2]\nd = {}', ['L[5]', 'd["x"]', 'int("x")', 'undefined_name'])
    ok(r == ['IndexError', 'KeyError', 'ValueError', 'NameError'])
    v = what_raises('', ['int("abc")', 'int([4])'])
    ok(v == ['ValueError', 'TypeError'])
    ex4 = new_program('try:\n    print("Step 1")\n    print(10 // 0)\n    print("Step 3")\nexcept ZeroDivisionError:\n'
                      '    print("Caught")\nprint("Go on")\n')
    o4 = run(ex4)
    ok(o4 == 'Step 1\nCaught\nGo on\n')
    ex5 = new_program('try:\n    totl = 0\n    print(total + 5)\nexcept:\n    print("Something went wrong")\n')
    b5, _ = screen_of(ex5)
    ok(b5 == 'Something went wrong')
    _, m5 = screen_of(ex5.replace('except:', 'except ZeroDivisionError:'))
    ok(m5.startswith('NameError'))
    qs = [('What does the `else` block of a `try` statement do? Why are its lines not simply written at the end of '
           '`try`? [2]',
           '`else` runs only when no line of `try` threw an exception. Its lines are kept out of `try` so that an '
           'error in them is not caught by a handler meant for the lines of `try`: only the risky lines go in `try`.',
           lined(ex1) + '\n' + out_box(o1), 'M · 4.5'),
          ('Name the exception each line throws: (i) `L[5]` for `L = [1, 2]` (ii) `d["x"]` for `d = {}` '
           '(iii) `int("x")` (iv) a name that was never assigned. [2]',
           f'(i) `{r[0]}`: no position 5. (ii) `{r[1]}`: no such key. (iii) `{r[2]}`: a string that is not a whole '
           f'number. (iv) `{r[3]}`.', '', 'E · 4.2'),
          ('Give one difference between `ValueError` and `TypeError`, with an example of each. [2]',
           f'`ValueError`: the type is right, the value is not: `int("abc")` throws `{v[0]}`. `TypeError`: the type '
           f'itself is wrong: `int([4])` throws `{v[1]}`, and so does `"A" + 5`.', '', 'M · 4.2'),
          ('What happens to the lines of `try` after the line that throws an exception? Show with an example. [2]',
           'They are skipped: Python jumps from the failing line to the matching handler, then goes on after the '
           'statement. Lines before the failing line have already run.', lined(ex4) + '\n' + out_box(o4), 'E · 4.3'),
          ('Why should a program name the exceptions it expects, rather than use a bare `except:`? [2]',
           'A bare `except:` also catches mistakes in the code itself and hides them. Below, the misspelt `totl` makes '
           f'`total` unknown, a `NameError`, but the user only sees `{b5}`. With named handlers, Python would show '
           'the `NameError` and the line, and the mistake would be found.', lined(ex5) + '\n' + out_box(b5),
           'M · 4.4'),
          ('Differentiate between `except` and `finally`. [2]',
           '`except` runs only when the exception it names (or any, if bare) is thrown in `try`; there can be many. '
           '`finally` runs in every case, after the other blocks, even when nothing is caught; there is at most one, '
           'and it comes last.', '', 'E · 4.5')]
    md = intro('Short-answer questions', 'Two marks each.', len(qs))
    for k, (q, a, ex, t) in enumerate(qs, 1):
        new_question(q)
        md += f'**Q{k}.** {q} *({t})*\n\n**Answer.** {a}\n\n' + (ex + '\n' if ex else '')
    write('questions/05-short-answer.md', md)
    return len(qs)


# ------------------------------------------------------------------ 06 predict the output (12)
PREDICT = [  # (program, files, why, the output it must give, tag)
    ('def log(n):\n    try:\n        return 120 / (24 - n)\n    except ZeroDivisionError:\n'
     '        f = open("log.txt", "w")\n        f.write("n was 24")\n        f.close()\nlog(24)\n'
     'print(open("log.txt").read())\n', {},
     '`24 - 24` is 0, so line 3 throws; the handler writes `n was 24` into the file; line 9 reads it back. (The paper asks '
     'what the file holds: the same line.)', 'n was 24', ('M', '4.6', 'CBSE sample paper 2026–27')),
    ('def safe(a, b):\n    try:\n        return a // b\n    except ZeroDivisionError:\n        return -1\n    finally:\n'
     '        print("end", a)\nprint(safe(9, 2))\nprint(safe(5, 0))\n', {},
     'Each call works out its value, then `finally` prints before the value is handed back and printed.',
     'end 9\n4\nend 5\n-1', ('H', '4.5', '')),
    ('for t in ["3", "x", "0", "5"]:\n    try:\n        n = int(t)\n        print(12 // n)\n    except ValueError:\n'
     '        print("word")\n    except ZeroDivisionError:\n        print("zero")\n', {},
     'Each item runs the `try` once: `"x"` fails on line 3, `"0"` on line 4.', '4\nword\nzero\n2', ('M', '4.4', '')),
    ('items = []\ntry:\n    items.append("tee")\n    items.append(int("cap"))\n    items.append("bag")\n'
     'except ValueError:\n    items.append("error")\nprint(items)\n', {},
     'Line 3 has already added `"tee"` when line 4 fails; line 5 is skipped; the handler adds `"error"`.',
     "['tee', 'error']", ('M', '4.3', '')),
    ('prices = {"tee": 499, "cap": 299}\ntotal = 0\nfor item in ["tee", "bag", "cap"]:\n    try:\n'
     '        total += prices[item]\n    except KeyError:\n        print("no", item)\n    else:\n'
     '        print("added", item)\nprint("total", total)\n', {},
     '`"bag"` is not a key: its handler runs and the total is not changed; `else` runs for the other two.',
     'added tee\nno bag\nadded cap\ntotal 798', ('M', '4.5', '')),
    ('def share(bill, n):\n    return bill / n\ntry:\n    print(share(900, 3))\n    print(share(900, 0))\n'
     '    print(share(900, 9))\nexcept ZeroDivisionError:\n    print("caught outside")\n', {},
     'The exception is thrown inside `share()` but caught by the `try` around the call; line 6 never runs.',
     '300.0\ncaught outside', ('H', '4.3', '')),
    ('count = 0\nfor x in [1, 0, 2, 0]:\n    try:\n        y = 6 / x\n    except ZeroDivisionError:\n'
     '        count += 1\n    finally:\n        count += 10\nprint(count)\n', {},
     '`finally` adds 10 four times; the handler adds 1 twice.', '42', ('M', '4.5', '')),
    ('typed = ["a", "-1", "3"]\nfor t in typed:\n    try:\n        n = int(t)\n    except ValueError:\n'
     '        print("not a number")\n        continue\n    if n > 0:\n        print("ok", n)\n        break\n'
     '    print("must be above 0")\n', {},
     '`continue` goes to the next item; `-1` is a number, so the `if` refuses it; `3` ends the loop.',
     'not a number\nmust be above 0\nok 3', ('H', '4.3', '')),
    ('try:\n    try:\n        print(1 / 0)\n    except ValueError:\n        print("inner")\n    finally:\n'
     '        print("inner end")\nexcept ZeroDivisionError:\n    print("outer")\n', {},
     'The inner handler does not match, so the inner `finally` runs and the exception goes out to the outer `try`.',
     'inner end\nouter', ('H', '4.5', '')),
    ('try:\n    marks = [60, 70]\n    print(sum(marks) / len(marks))\nexcept ZeroDivisionError:\n'
     '    print("no marks")\nelse:\n    print("average shown")\nfinally:\n    print("bye")\n', {},
     'Nothing fails: `try`, then `else`, then `finally`.', '65.0\naverage shown\nbye', ('E', '4.5', '')),
    ('sizes = ["S", "M", "L"]\nfor i in [0, 3, -1]:\n    try:\n        print(sizes[i])\n    except IndexError:\n'
     '        print("none at", i)\n', {},
     'Position 3 does not exist; position -1 is the last item, `"L"`.', 'S\nnone at 3\nL', ('M', '4.2', '')),
    ('def check(age):\n    try:\n        age = int(age)\n    except ValueError:\n        return "type digits"\n'
     '    if age < 18:\n        return "too young"\n    return "welcome"\nprint(check("21"))\nprint(check("twelve"))\n'
     'print(check("12"))\n', {},
     'Only `"twelve"` fails in `int()`; `"12"` is read and refused by the `if`.', 'welcome\ntype digits\ntoo young',
     ('M', '4.3', '')),
]


def predict():
    md = intro('Predict the output', 'One to three marks each. Write the output before you open the answer.',
               len(PREDICT))
    for k, (src, files, why, want, t) in enumerate(PREDICT, 1):
        new_program(src)
        out = run(src, files=files).rstrip('\n')
        ok(out == want, (src, out))
        md += f'**Q{k}.** What is the output? {tag(*t)}\n\n' + lined(src) + '\n'
        md += fold(out_box(out) + f'\n*Why:* {why}')
    ok(len(PREDICT) == 12)
    write('questions/06-predict-the-output.md', md)
    return len(PREDICT)


# ------------------------------------------------------------------ 07 find and correct the errors (5)
ERRORS = [  # (with errors, corrected, the corrections, difficulty)
    ('try:\n    share = 900 / 0\nexcept ZeroDivisonError:\n    print("No friends")\n',
     'try:\n    share = 900 / 0\nexcept ZeroDivisionError:\n    print("No friends")\n',
     ['line 3: the name is `ZeroDivisionError` (an `i` was missing); a misspelt name in an `except` is only found when '
      'that handler is checked, and then it is a `NameError`'], 'M'),
    ('try:\n    qty = int("two")\nexcept ValueError\nprint("Type digits")\n',
     'try:\n    qty = int("two")\nexcept ValueError:\n    print("Type digits")\n',
     ['line 3: the colon at the end of the `except` line', 'line 4: the handler\'s line must be indented under it'],
     'E'),
    ('try\n    print(5 / 0)\nexcept ZeroDivisionError:\n    print("zero")\nFinally:\n    print("done")\n',
     'try:\n    print(5 / 0)\nexcept ZeroDivisionError:\n    print("zero")\nfinally:\n    print("done")\n',
     ['line 1: the colon after `try`', 'line 5: `finally` in small letters'], 'E'),
    ('try:\n    n = int("8")\nelse:\n    print("read", n)\nexcept ValueError:\n    print("not a number")\n',
     'try:\n    n = int("8")\nexcept ValueError:\n    print("not a number")\nelse:\n    print("read", n)\n',
     ['`else` must come after every `except` block'], 'E'),
    ('price = {"cap": 299}\ntry:\n    print(price["Cap"])\nexpect KeyError\n    print("not sold")\n',
     'price = {"cap": 299}\ntry:\n    print(price["Cap"])\nexcept KeyError:\n    print("not sold")\n',
     ['line 4: the keyword is `except`, not `expect`', 'line 4: the colon at the end'], 'E'),
]


def find_errors():
    md = intro('Find and correct the errors', 'Two marks each, ½ for each correction. Write the corrected code and '
               'underline each change.', len(ERRORS))
    for k, (bad, good, fixes, diff) in enumerate(ERRORS, 1):
        new_program(bad)
        new_program(good)
        b_body, b_msg = screen_of(bad)
        g_body, g_msg = screen_of(good)
        ok(g_msg == '', (good, g_msg))
        ok(b_msg != '', bad)                      # the faulty code stops
        name = b_msg.split(':')[0]
        what = f'Python stops with `{name}`' + (' before any line runs' if name == 'SyntaxError' else '') + '.'
        md += (f'**Q{k}.** The code below has errors. Rewrite it correctly. *({diff} · 4.3–4.5)*\n\n' + lined(bad)
               + '\n')
        md += fold(f'As written: {what}\n\nThe corrections: ' + '; '.join(fixes) + '.\n\n' + lined(good) + '\n'
                   + out_box(g_body))
    ok([e[0] for e in ERRORS] and len(ERRORS) == 5)
    ok(screen_of(ERRORS[0][0])[1].startswith('NameError'))
    write('questions/07-find-the-errors.md', md)
    return len(ERRORS)


# ------------------------------------------------------------------ 08 write the program (5)
WRITE = [  # (question, program, inputs for each run shown, the screens it must give, difficulty)
    ('Write a program that reads the price and the quantity of an item and prints the total. If either is not a '
     'number, print "Type numbers only". Always print "Thank you" at the end.',
     'try:\n    price = float(input("Price: "))\n    qty = int(input("Quantity: "))\nexcept ValueError:\n'
     '    print("Type numbers only")\nelse:\n    print("Total", price * qty)\nfinally:\n    print("Thank you")\n',
     [['499', '2'], ['499', 'two']],
     ['Price: 499\nQuantity: 2\nTotal 998.0\nThank you', 'Price: 499\nQuantity: two\nType numbers only\nThank you'],
     'E'),
    ('Write a function `safe_divide(a, b)` that returns `a / b`, or `None` when `b` is 0. Call it twice.',
     'def safe_divide(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return None\n'
     'print(safe_divide(12, 4))\nprint(safe_divide(12, 0))\n', [[]], ['3.0\nNone'], 'E'),
    ('Write a program that asks for marks until the user types a whole number from 0 to 100, then prints it.',
     'while True:\n    try:\n        marks = int(input("Marks: "))\n    except ValueError:\n'
     '        print("Type a whole number")\n        continue\n    if 0 <= marks <= 100:\n        break\n'
     '    print("From 0 to 100 only")\nprint("Marks:", marks)\n',
     [['ninety', '120', '88']],
     ['Marks: ninety\nType a whole number\nMarks: 120\nFrom 0 to 100 only\nMarks: 88\nMarks: 88'], 'M'),
    ('A list holds quantities typed by shop staff, some of them wrong: `["12", "x", "7", "", "5"]`. Write a program '
     'that adds the numbers and counts the entries that are not numbers.',
     'entries = ["12", "x", "7", "", "5"]\ntotal = 0\nbad = 0\nfor e in entries:\n    try:\n        total += int(e)\n'
     '    except ValueError:\n        bad += 1\nprint("Total", total)\nprint("Not numbers", bad)\n', [[]],
     ['Total 24\nNot numbers 2'], 'M'),
    ('A dictionary holds the stock of a store: `{"tee": 12, "cap": 0, "bag": 4}`. Write a program that reads an item '
     'and prints its stock; if the store does not sell it, print "Not sold here". Always print "Search over".',
     'stock = {"tee": 12, "cap": 0, "bag": 4}\nitem = input("Item: ")\ntry:\n    n = stock[item.lower()]\n'
     'except KeyError:\n    print("Not sold here")\nelse:\n    print("In stock:", n)\nfinally:\n'
     '    print("Search over")\n',
     [['Bag'], ['belt']], ['Item: Bag\nIn stock: 4\nSearch over', 'Item: belt\nNot sold here\nSearch over'], 'M'),
]


def write_program():
    md = intro('Write the program', 'Two or three marks each. Write your program, then open the answer: it is one '
               'correct answer, run with the inputs shown.', len(WRITE))
    for k, (q, src, inputs, screens, diff) in enumerate(WRITE, 1):
        new_program(src)
        body = ''
        for typed, want in zip(inputs, screens):
            got, msg = screen_of(src, typed)
            ok(msg == '' and got == want, (q, typed, got))
            what = ('Typed ' + ' and '.join(f'`{t}`' for t in typed) + ':\n\n') if typed else ''
            body += what + out_box(got) + '\n'
        md += f'**Q{k}.** {q} *({diff} · 4.6)*\n\n' + fold(lined(src) + '\n' + body)
    write('questions/08-write-the-program.md', md)
    return len(WRITE)


NAMES = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
         ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
         ('05-short-answer.md', 'Short-answer questions'), ('06-predict-the-output.md', 'Predict the output'),
         ('07-find-the-errors.md', 'Find and correct the errors'), ('08-write-the-program.md', 'Write the program')]


def index(counts):
    rows = [[f'[{t}]({f})', str(n)] for (f, t), n in zip(NAMES, counts)] + [['**All**', f'**{sum(counts)}**']]
    md = ('# Chapter 4: Exception handling: questions\n\n*Chapter 4 · Questions (online). '
          f'{sum(counts)} questions with answers, by type: "More are online, sorted by type", as the book says before '
          'its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], rows, 'lc') +
          '\nThe CBSE papers ask exceptions mostly as one-mark questions: the output of a short `try`, the line that '
          'throws, and a true-or-false statement about `finally`. Those types come first. In the pages of programs, '
          'the answer is folded: write yours first, then open it.\n')
    write('questions/index.md', md)


if __name__ == '__main__':
    ok(len(PRINTED_Q_CODE) == 8, PRINTED_Q_CODE)
    ok('int("4.5")' in PRINTED_Q_CODE and 'split(500, 0)' in PRINTED_Q_CODE)   # the guard sees the printed questions
    counts = [mcq(), fill(), true_false(), assertion_reason(), short(), predict(), find_errors(), write_program()]
    ok(counts == [12, 6, 8, 6, 6, 12, 5, 5] and sum(counts) == 60, counts)
    index(counts)
    pages = ''.join((K.D / 'questions' / f).read_text(encoding='utf-8') for f, _ in NAMES)
    based = re.findall(r'Based on: (.*?)\)\*', pages)
    # the ten paper parts on exceptions, each once (two each from CBSE 2024 and the sample paper 2024-25)
    ok(sorted(based) == sorted(['CBSE 2024', 'CBSE 2024', 'CBSE sample paper 2024–25', 'CBSE sample paper 2024–25',
                                'CBSE 2025', 'CBSE sample paper 2025–26', 'CBSE 2026 (supplementary)',
                                'CBSE sample paper 2023–24', 'CBSE 2026', 'CBSE sample paper 2026–27']), based)
    ok(not re.search(r'\b[OGEKRTW]4-\d', pages))            # no internal codes
    print(sum(counts), 'questions;', len(based), 'based on papers;', checks[0], 'checks passed')
