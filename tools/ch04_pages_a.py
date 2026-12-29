"""Chapter 4 Exception handling, the section pages 4.1, 4.2 and 4.3 (28 Dec 2026, late night; online plan v1, O4-1 to
O4-9 approved). Each page keeps the three items its printed "Online for 4.x" paragraph promises, by their printed
names. Every output and every message is made by running Python; every fact the text states about one is asserted.
Run:  py -3.12 -X utf8 tools/ch04_pages_a.py   (from the repository folder)."""
import ch04_common as K
from ch04_common import checks
from ch04_pagekit import (block, ch1_block, evals, explained, fold, from_xi, head, know_more, beyond, lined, ok,
                          out_box, practice, screen_box, screen_of, site_fig, table, trace, whole, write)


def c(s):
    return K.c(s)


# ================================================================== 4.1 when a program stops
def page_41():
    md = head('Online for 4.1: when a program stops', 'section 4.1', 'The book has the bill-split app stopped by a 0, '
              'and a syntax error set beside an exception; this page has the three kinds of error again with '
              'everything Python prints, the two words *error* and *exception*, and the one place where a syntax error '
              'can be caught')

    # ---- Explained: The three kinds of error
    md += explained('The three kinds of error')
    md += ('Chapter 1 (section 1.10) worked out the average of 40 and 60 three times, and each time something different '
           'went wrong. Here are the same three programs again, with **everything** Python prints, not only the last '
           'line. Read a message from the bottom up: the last line names the error; the lines above it say where it '
           'happened.\n\n')
    syn, rt, lg = ch1_block('Syntax'), ch1_block('Run-time'), ch1_block('Logical')
    s_syn, m_syn = whole(syn)
    s_rt, m_rt = whole(rt)
    s_lg, m_lg = whole(lg)
    ok(m_syn.startswith('SyntaxError') and 'Traceback' not in s_syn and '^' in s_syn, s_syn)
    ok(m_rt == 'ZeroDivisionError: division by zero' and s_rt.startswith('Ready\nTraceback'), s_rt)
    ok(m_lg == '' and s_lg == '70.0', s_lg)
    right = whole(lg.replace('print(a + b / 2)', 'print((a + b) / 2)'))[0]
    ok(right == '50.0', right)

    md += '### 1. A syntax error: a bracket that is never closed\n\n' + lined(syn) + '\n' + screen_box(s_syn) + '\n'
    md += ('Look at what is **missing**: there is no line `Traceback (most recent call last):`. That line means "the '
           'program was running, and this is how it reached the line that failed". A syntax error is found while '
           'Python **reads** the program, before line 1 runs, so there is nothing to trace back. Python shows the file '
           'and the line, the line itself, a caret `^` under the place where it gave up, and the name of the error. '
           'Here the caret is under the bracket that was opened and never closed.\n\n')

    md += '### 2. A run-time error: dividing by 0\n\n' + lined(rt) + '\n' + screen_box(s_rt) + '\n'
    msg_lines = s_rt.splitlines()[1:]
    ok(len(msg_lines) == 5, msg_lines)
    what = ['the program **was running**; what follows is the path to the line that failed, the most recent step last',
            'the file, the line number, and `<module>`: the main program, not inside a function',
            'the line that failed, copied from the program',
            'the part of the line that could not be done: `^` under the operator, `~` under its two sides',
            'the **name** of the exception and what went wrong: the line to read first']
    md += ('`Ready` was printed: lines 2 and 3 ran. Then line 4 could not be carried out. This time the message has '
           'five lines:\n\n')
    md += table(['The line of the message', 'What it tells you'],
                [[c(ln.strip()) if ln.strip() else '', w] for ln, w in zip(msg_lines, what)])

    md += '### 3. A logical error: the wrong order\n\n' + lined(lg) + '\n' + out_box(s_lg) + '\n'
    md += ('No message at all. Every line is correct Python, so Python is satisfied, and it prints 70.0. But the '
           'average of 40 and 60 is 50: `/` is done before `+`, so the line works out `40 + 30`. With brackets, '
           '`print((a + b) / 2)`, it prints 50.0. Nothing was thrown, so **no `try` statement could notice**; only a '
           'test with numbers whose answer you know finds a logical error.\n\n')
    md += table(['The program', 'Printed before it went wrong', 'Python\'s message', 'Can `try` catch it?'],
                [['1. Syntax error', 'nothing: no line ran', '`SyntaxError`, with no `Traceback` line', 'no: the '
                  'program never started'],
                 ['2. Run-time error', '`Ready`', '`Traceback`, then `ZeroDivisionError`', 'yes: it is an exception'],
                 ['3. Logical error', '`70.0`, the wrong answer', 'none', 'no: nothing is thrown']])

    # ---- Explained: Error and exception
    md += explained('Error and exception')
    fam = evals('', ['issubclass(SyntaxError, Exception)', 'issubclass(ZeroDivisionError, Exception)'])
    ok(fam == [('value', 'True'), ('value', 'True')], fam)
    md += ('In everyday speech the two words mean the same. The books use them more carefully, and a "differentiate" '
           'question expects you to as well.\n\n')
    md += table(['Word', 'What it means', 'An example'],
                [['**Error**', 'any fault in a program, of any of the three kinds: syntax, run-time or logical',
                  'all three programs above'],
                 ['**Syntax error** (NCERT also calls it a *parsing error*)', 'a rule of Python is broken; found while '
                  'Python reads the program, before any line runs', '`SyntaxError: \'(\' was never closed`'],
                 ['**Exception**', 'what Python throws when a line cannot be carried out while the program runs; NCERT '
                  'calls it "a Python object that represents an error": it carries the name and the message',
                  '`ZeroDivisionError: division by zero`'],
                 ['**Logical error**', 'the program runs and gives a wrong answer; nothing is thrown', 'the 70.0 above']])
    md += ('**Where the two words meet.** Python reports a syntax error with an exception too: `SyntaxError` is one of '
           'its built-in exceptions (section 4.2), and `issubclass(SyntaxError, Exception)` is `True`. That is why NCERT '
           'says that syntax errors are "also handled as exceptions", and why the book says that every syntax error is '
           'an exception. The difference is **when** it is thrown: a `SyntaxError` while the program is being read, '
           'before your `try` exists; every other exception while a line runs, when a `try` around that line can '
           'catch it.\n\n')
    md += ('**A model answer.** *Differentiate between a syntax error and an exception.* [2]\n\n'
           '- A syntax error breaks a rule of the language, such as a missing colon; it is found before the program '
           'runs, so no line runs, and it cannot be handled by the program: the code must be corrected.\n'
           '- An exception is an error that occurs while a correctly written program runs, when a value is wrong for a '
           'line, such as a division by 0; the lines before it have run, and it can be handled with `try` and '
           '`except`.\n\n')

    # ---- Know more: Catching a syntax error
    own = ('print("Start")\ntry:\n    if 5 > 3\n        print("yes")\nexcept SyntaxError:\n    print("Caught it")\n')
    s_own, m_own = whole(own)
    ok(m_own == "SyntaxError: expected ':'" and 'Start' not in s_own and 'Caught' not in s_own, s_own)
    other = ('answer = \'if 5 > 3\\n    print("yes")\'\nprint("Checking the answer")\ntry:\n    exec(answer)\n'
             'except SyntaxError:\n    print("The answer has a syntax error")\nprint("Next answer")\n')
    s_oth, m_oth = whole(other)
    ok(m_oth == '' and s_oth == 'Checking the answer\nThe answer has a syntax error\nNext answer', s_oth)
    md += know_more('Catching a syntax error', (
        '**Your own program can never catch its own syntax error.** Here is the proof: a missing colon inside `try`, and '
        'an `except SyntaxError:` ready for it.\n\n' + lined(own) + '\n' + screen_box(s_own) + '\n'
        'Not even `Start` is printed. Python read the whole program first, found line 3, and refused to run any of '
        'it, so the `try` never began.\n\n'
        '**The one case where it can be done.** A program can be given *another* piece of code, as a string, and '
        'asked to run it with `exec()`. That code is read only when `exec()` runs, which is while the first program '
        'is running; so its syntax error is thrown at that moment, as an exception that `try` can catch.\n\n'
        + lined(other) + '\n' + out_box(s_oth) + '\n'
        'This is how a quiz app that runs students\' answers can say "syntax error" and go on to the next answer '
        'instead of stopping. `exec()` is not in the syllabus. In the examination the answer stays: a syntax error in '
        'a program cannot be handled; it is corrected by changing the code.'))

    md += from_xi([('more-11-3-run-time', 'the common run-time errors, each with a program that throws it'),
                   ('more-11-6-reading-errors', 'a whole message, read part by part'),
                   ('more-11-5-three-kinds', 'one program with all three kinds, corrected one at a time'),
                   ('see-it-which-kind-of-error', 'decide the kind of error for 42 programs, then see what Python did'),
                   ('practice-break-it-on-purpose', 'four working programs, each broken one way at a time')])
    write('more-4-1-when-a-program-stops.md', md)


# ================================================================== 4.2 the built-in exceptions
SLEEP = 0.6   # Ctrl+C is pressed this many seconds after the program starts
EXC = [  # (name, the start of the last line, what makes Python throw it, [(program, typed, interrupt)])
    ('SyntaxError', 'SyntaxError', 'a rule of Python\'s grammar is broken, so Python refuses to start the program',
     [('print("Sale" 50)\n', (), None), ('price = = 499\n', (), None),
      ('while True print("Next")\n', (), None)]),
    ('IndentationError', 'IndentationError', 'the spaces at the start of a line do not fit the block it belongs to; '
     'it is a kind of `SyntaxError`, found before the program starts',
     [('for size in ["S", "M"]:\nprint(size)\n', (), None), ('bill = 1200\n    print(bill)\n', (), None),
      ('if True:\n        a = 1\n    b = 2\n', (), None)]),
    ('NameError', 'NameError', 'a name is used that has no value yet: misspelt, in the wrong case, or used before '
     'it is given a value',
     [('bill = 1200\nprint(Bill)\n', (), None), ('total = total + 5\n', (), None), ('Print("Thank you")\n', (), None)]),
    ('TypeError', 'TypeError', 'a value of the wrong type is used: two types that an operator cannot join, a '
     'function given a type it does not take, or a change to a value that cannot be changed',
     [('print("Total: " + 500)\n', (), None), ('print(len(1200))\n', (), None),
      ('item = "kurta"\nitem[0] = "K"\n', (), None)]),
    ('ValueError', 'ValueError', 'the type is right, but the value is not: a string that `int()` or `float()` '
     'cannot read as a number',
     [('print(int("4.5"))\n', (), None), ('print(int(""))\n', (), None), ('print(float("12,50"))\n', (), None)]),
    ('ZeroDivisionError', 'ZeroDivisionError', 'a number is divided by 0, with `/`, `//` or `%`; each gives its own '
     'message',
     [('print(1200 // 0)\n', (), None), ('print(1200 % 0)\n', (), None), ('print(0.5 / 0)\n', (), None)]),
    ('IndexError', 'IndexError', 'a position is outside a list, a tuple or a string, or an item is taken from an empty '
     'list',
     [('sizes = ["S", "M", "L"]\nprint(sizes[-4])\n', (), None), ('print("Kurta"[5])\n', (), None),
      ('orders = []\nprint(orders.pop())\n', (), None)]),
    ('KeyError', 'KeyError', 'a key is not in the dictionary: keys must match exactly, capital letters too',
     [('stock = {"tee": 40}\nprint(stock["Tee"])\n', (), None), ('stock = {"tee": 40}\ndel stock["cap"]\n', (), None),
      ('sold = {}\nsold["tee"] += 1\n', (), None)]),
    ('OverflowError', 'OverflowError', 'a decimal (float) result is too large to be stored; whole numbers never '
     'overflow',
     [('print(10.0 ** 400)\n', (), None), ('import math\nprint(math.exp(1000))\n', (), None),
      ('print(float(10 ** 400))\n', (), None)]),
    ('ImportError', '', 'a module, or a name inside it, cannot be imported; a module that is not there at all gives '
     '`ModuleNotFoundError`, a kind of `ImportError`',
     [('from math import squareroot\n', (), None), ('import Random\n', (), None),
      ('from math import Pi\n', (), None)]),
    ('IOError', '', 'a file cannot be opened, read or written. In Python 3 `IOError` is another name for `OSError`, '
     'so the message names the kind of `OSError` that happened',
     [('menu = open("prices.txt")\n', (), None), ('log = open("shop/bills.txt", "w")\n', (), None),
      ('folder = open(".")\n', (), None)]),
    ('FileNotFoundError', 'FileNotFoundError', 'a file opened for reading is not in the folder named (a kind of '
     '`OSError`)',
     [('stock = open("data/stock.csv")\n', (), None), ('orders = open("orders.dat", "rb")\n', (), None),
      ('menu = open("Price list.txt", "r")\n', (), None)]),
    ('EOFError', 'EOFError', '`input()` finds the end of the input: there is nothing more to read. At a keyboard the '
     'input is ended with Ctrl+Z then Enter (Windows) or Ctrl+D (Linux, macOS); it also happens when a program '
     'reads its input from a file that has no more lines',
     [('bill = input("Bill: ")\n', (), None), ('friends = int(input("Friends: "))\n', (), None),
      ('bill = input("Bill: ")\nfriends = input("Friends: ")\n', ('1200',), None)]),
    ('KeyboardInterrupt', 'KeyboardInterrupt', 'the user presses Ctrl+C while the program runs. No line is wrong, so '
     'it cannot be shown by running a line: here each program was stopped with Ctrl+C after a moment, and the message '
     'is the one Python printed. The line it names is the line the program was on',
     [('import time\nprint("Waiting for the payment")\nwhile True:\n    time.sleep(1)\n', (), SLEEP),
      ('import time\nfor n in range(10, 0, -1):\n    print(n)\n    time.sleep(1)\n', (), SLEEP),
      ('import time\n\ndef wait():\n    while True:\n        time.sleep(1)\n\nwait()\nprint("Ready")\n', (), SLEEP)]),
]
NAME_IT = [  # (program, typed, the exception or '' for none, why)
    ('print("15" + 3)', (), 'TypeError', '`+` cannot join a string and a number.'),
    ('L = [10, 20, 30]\nprint(L.pop(6))', (), 'IndexError', 'there is no position 6 in a list of three; `pop()` '
     'gives `IndexError` as `L[6]` would.'),
    ('d = {"a": 1, "b": 2}\nprint(d["a", "b"])', (), 'KeyError', '`d["a", "b"]` looks for one key, the tuple '
     '`("a", "b")`, which is not in the dictionary.'),
    ('print(int("12.5"))', (), 'ValueError', '`int()` reads only whole numbers from a string.'),
    ('print(float("12.5"))', (), '', '`float()` reads a decimal point.'),
    ('print(10 // 0)', (), 'ZeroDivisionError', '`//` divides too.'),
    ('print(len(5))', (), 'TypeError', 'a number has no length; `len()` takes a string, list, tuple or dictionary.'),
    ('s = "Kurta"\ns[0] = "k"', (), 'TypeError', 'a string cannot be changed in place.'),
    ('print("Kurta"[5])', (), 'IndexError', '"Kurta" has positions 0 to 4.'),
    ('print("Kurta"[1:9])', (), '', 'a slice never throws: it stops at the end of the string.'),
    ('total = 0\ntotal = totl + 5', (), 'NameError', '`totl` is misspelt: it has no value.'),
    ('print(int(" 7 "))', (), '', '`int()` ignores spaces at both ends.'),
    ('import Math', (), 'ModuleNotFoundError', 'the module is `math`, in small letters; `ModuleNotFoundError` is a '
     'kind of `ImportError`.'),
    ('price = {"tee": 799}\nprint(price.get("cap"))', (), '', '`get()` gives `None` for a missing key instead of '
     'throwing `KeyError`.'),
    ('print(2 ** 2000.0)', (), 'OverflowError', '`2000.0` makes the result a float, and 2 to the power 2000 is far '
     'too large for one (`2 ** 2000`, with whole numbers, prints all 603 digits).'),
    ('print(max([]))', (), 'ValueError', 'an empty list has no largest item.'),
    ('L = [5, 10]\nprint(L.index(7))', (), 'ValueError', '`index()` cannot find 7: the type is right, the value is '
     'not there.'),
    ('menu = open("stock.txt")', (), 'FileNotFoundError', 'there is no `stock.txt` in the folder.'),
    ('print("Total: " + str(500))', (), '', '`str(500)` makes a string, so `+` joins two strings.'),
    ('d = {"apple": 10}\nd["mango"] += 1', (), 'KeyError', '`+=` must first read `d["mango"]`, which is not there.'),
]


def page_42():
    md = head('Online for 4.2: the built-in exceptions', 'section 4.2', 'The book has fourteen built-in exceptions, '
              'one line each; this page has three more lines for every one of them with everything Python prints, '
              'twenty lines to name, and the family the exceptions belong to')

    md += explained('Every exception of the table')
    md += ('For each exception of the book\'s table: what makes Python throw it, then three more lines that do, each '
           'run in Python with everything it printed. The last line of each message is the one to know.\n\n')
    names = []
    for name, start, why, progs in EXC:
        names.append(name)
        md += f'### `{name}`\n\nPython throws it when {why}.\n\n'
        for k, (src, typed, intr) in enumerate(progs):
            s, m = whole(src, typed, interrupt=intr)
            if name == 'ImportError':
                ok(m.startswith(('ImportError', 'ModuleNotFoundError')), (src, m))
            elif name == 'IOError':
                ok(m.split(':')[0] in ('FileNotFoundError', 'PermissionError', 'IsADirectoryError'), (src, m))
            else:
                ok(m.startswith(start), (src, m))
            if name in ('SyntaxError', 'IndentationError'):
                ok('Traceback' not in s, s)          # found before the program starts
            md += f'**{k + 1}.**\n\n' + lined(src) + '\n' + screen_box(s) + '\n'
        if name == 'IOError':
            same = evals('', ['IOError is OSError'])
            ok(same == [('value', 'True')])
            msgs = [whole(p)[1].split(':')[0] for p, _, _ in progs]
            ok(msgs[0] == msgs[1] == 'FileNotFoundError', msgs)
            catch = 'try:\n    menu = open("prices.txt")\nexcept IOError:\n    print("Cannot open the price list")\n'
            s_c = whole(catch)[0]
            ok(s_c == 'Cannot open the price list', s_c)
            md += (f'The first two are `FileNotFoundError`: one file is not there; for the other, the folder `shop` is '
                   f'not there, so the file cannot be made. The third tries to open a folder as if it were a file: on '
                   f'this computer, with Windows, Python said `{msgs[2]}`; on Colab or another Linux computer it says '
                   '`IsADirectoryError`. All three are kinds of `OSError`, and `IOError is OSError` is `True`, so one '
                   '`except IOError:` catches every one of them:\n\n' + lined(catch) + '\n' + out_box(s_c) + '\n')
        if name == 'EOFError':
            md += ('In the first two, nothing at all was typed, so the prompt is printed and the input is already at '
                   'its end. In the third, `1200` was typed for the bill, and then the input ended: line 1 worked, '
                   'and line 2 threw `EOFError`.\n\n')
    ok(len(names) == 14 and len(set(names)) == 14, names)
    printed_rows = [r for r in K.MD.split('Table: Fourteen built-in exceptions', 1)[1].split('\n\n', 2)[1].splitlines()
                    if r.startswith('| `')]
    ok([r.split('`')[1] for r in printed_rows] == names, 'the same fourteen, in the book\'s order')

    md += practice('Name the exception')
    md += ('Twenty lines of the kind the papers ask: "which of these raises an exception?" For each, name the exception '
           'it throws, or say that it throws none and what it prints. Then open the answer.\n\n')
    for k, (src, typed, exc, why) in enumerate(NAME_IT):
        body, msg = screen_of(src + '\n', typed)
        if exc:
            ok(msg.split(':')[0] == exc, (src, msg))
            ans = f'**`{exc}`**: {why}\n\nPython\'s last line: `{msg}`\n'
        else:
            ok(msg == '', (src, msg))
            ans = f'**None.** It prints `{body}`: {why}\n'
        md += f'**{k + 1}.**\n\n' + lined(src) + '\n' + fold(ans)
    ok(len(NAME_IT) == 20 and len({s for s, *_ in NAME_IT}) == 20)
    ok(sum(1 for *_, e, _ in NAME_IT if not e) == 5)

    fam_prog = ('print(issubclass(ZeroDivisionError, ArithmeticError))\nprint(issubclass(FileNotFoundError, OSError))\n'
                'print(issubclass(KeyError, LookupError))\nprint(issubclass(KeyboardInterrupt, Exception))\n')
    s_f = whole(fam_prog)[0]
    ok(s_f == 'True\nTrue\nTrue\nFalse', s_f)
    look = 'stock = {"tee": 40}\ntry:\n    print(stock["cap"])\nexcept LookupError:\n    print("Not in stock")\n'
    s_l = whole(look)[0]
    ok(s_l == 'Not in stock', s_l)
    md += beyond('The family of exceptions', (
        'The exceptions are not a flat list: each one belongs to a larger one, as a family tree. '
        '`ZeroDivisionError` is a kind of `ArithmeticError`; `FileNotFoundError` is a kind of `OSError`; and nearly '
        'all of them are kinds of `Exception`. Every link in the figure was read from Python itself.\n\n'
        + site_fig('c04-family-of-exceptions.png', 'The family of exceptions', 'The family of the exceptions of the '
                   'book\'s table: each one belongs to the one it hangs from.') +
        '`issubclass(A, B)` asks Python whether A belongs to B:\n\n' + lined(fam_prog) + '\n' + out_box(s_f) + '\n'
        '**What it means for a handler.** An `except` catches the exception it names **and every exception below it '
        'in the tree**. A `KeyError` is a kind of `LookupError`, so `except LookupError:` catches it:\n\n'
        + lined(look) + '\n' + out_box(s_l) + '\n'
        'This is also why `except Exception:` catches nearly everything (section 4.4), and why the book says "nearly": '
        '`KeyboardInterrupt` hangs beside `Exception`, not under it, so `except Exception:` still lets Ctrl+C stop a '
        'program, as the user wants. A bare `except:` catches even Ctrl+C: one more reason to avoid it.'))
    write('more-4-2-built-in-exceptions.md', md)


# ================================================================== 4.3 try and except
def steps_table(src, typed, describe):
    """Step | Line | What happens | Printed by the line: from the program's own run (trace), one row per line."""
    events, output, failed = trace(src, typed)
    ok(failed == '', failed)
    lines = [(e[1], e[2]) for e in events if e[0] == 'line']
    rows = []
    for i, (n, before) in enumerate(lines):
        after = lines[i + 1][1] if i + 1 < len(lines) else output
        said = after[len(before):].rstrip('\n')
        rows.append([str(i + 1), str(n), describe(n, i), ' / '.join(f'`{x}`' for x in said.split('\n')) if said
                     else ''])
    return table(['Step', 'Line', 'What happens', 'Printed'], rows, 'cclL'.lower()), [n for n, _ in lines], output


SHORT = [  # (program, why, the screen it must give): fifteen short try statements, only try and except
    ('try:\n    print("A")\n    x = 5 / 0\n    print("B")\nexcept ZeroDivisionError:\n    print("C")\nprint("D")',
     'Line 2 prints `A`; line 3 throws, so line 4 is skipped; the handler prints `C`; the program goes on to `D`.',
     'A\nC\nD'),
    ('try:\n    x = int("5")\n    print(x * 2)\nexcept ValueError:\n    print("Bad")',
     'Nothing fails, so the handler is skipped.', '10'),
    ('try:\n    x = int("5a")\n    print(x * 2)\nexcept ValueError:\n    print("Bad")',
     '`int("5a")` throws `ValueError` at line 2, so line 3 never runs.', 'Bad'),
    ('try:\n    print("Bill", end="#")\n    print(1200 / 0, end="#")\nexcept ZeroDivisionError:\n'
     '    print("Zero", end="#")\nprint("Done")',
     'Line 3 throws before it prints anything; every `print()` but the last ends with `#` instead of a new line.',
     'Bill#Zero#Done'),
    ('L = [1, 2]\ntry:\n    print(L[2])\nexcept ValueError:\n    print("V")\nprint("End")',
     'Line 3 throws `IndexError`; the only handler names `ValueError`, so nothing catches it and the program stops: '
     '`End` is never printed.', None),
    ('d = {"tee": 499}\ntry:\n    print(d["cap"])\nexcept:\n    print("No such item")',
     'A bare `except:` catches every exception, the `KeyError` too.', 'No such item'),
    ('for v in ["4", "x", "2"]:\n    try:\n        print(10 // int(v))\n    except ValueError:\n        print("skip")',
     'The `try` runs once for each item: `10 // 4` is 2, `"x"` throws `ValueError`, `10 // 2` is 5.', '2\nskip\n5'),
    ('for n in [5, 0, 2]:\n    try:\n        print(10 / n, end=" ")\n    except ZeroDivisionError:\n'
     '        print("zero", end=" ")',
     '`/` always gives a float, so 2.0 and 5.0; the 0 is caught. Each print ends with a space.', '2.0 zero 5.0 '),
    ('x = int("a")\ntry:\n    print(x)\nexcept ValueError:\n    print("Bad")',
     'Line 1 is **outside** the `try`, so its `ValueError` is not caught: the program stops before the `try` '
     'begins.', None),
    ('def f(a):\n    try:\n        return 10 / a\n    except ZeroDivisionError:\n        return -1\n\n'
     'print(f(2), f(0))',
     '`f(2)` gives 5.0; in `f(0)` line 3 throws, and the handler gives back -1.', '5.0 -1'),
    ('count = 0\nfor s in ["3", "three", "30", ""]:\n    try:\n        count += int(s)\n    except ValueError:\n'
     '        count -= 1\nprint(count)',
     '3, then 1 taken off for `"three"`, then 30, then 1 taken off for the empty string: 3 − 1 + 30 − 1 = 31.', '31'),
    ('try:\n    print(1 / 0)\nexcept ZeroDivisionError:\n    print(int("x"))\nprint("End")',
     'The handler runs, but its own line throws `ValueError`, and no `try` is around it: the program stops.', None),
    ('s = "Sale"\ntry:\n    print(s + 50)\nexcept TypeError:\n    print(s + "50")',
     '`s + 50` cannot join a string and a number; the handler joins two strings.', 'Sale50'),
    ('item = "Kurta"\ntry:\n    n = len(item)\n    print(item[n])\nexcept IndexError:\n    print(item[n - 1])',
     '`n` is 5, and position 5 is past the end; the handler prints the last letter, position 4.', 'a'),
    ('n = 3\nwhile n >= 0:\n    try:\n        print(6 // n, end=",")\n    except ZeroDivisionError:\n'
     '        print("stop")\n    n -= 1',
     '6 // 3, 6 // 2 and 6 // 1 are 2, 3 and 6; when `n` is 0 the handler prints `stop`.', '2,3,6,stop'),
]


def page_43():
    md = head('Online for 4.3: `try` and `except`', 'section 4.3', 'The book has the app that catches 0 and the loop '
              'that asks again; this page steps through both, line by line, runs the loop with more inputs, and has '
              'fifteen short `try` statements to work out')

    # ---- Explained: Step through try
    md += explained('Step through `try`')
    md += ('Each table below was made by running the program and recording every line Python carried out, in order. '
           'Two things to watch: the line that throws is the last line of `try` to run, and Python **visits the '
           '`except` line** to check whether it names the exception, before it runs the handler.\n\n')
    catch = block('The app catches 0')

    def d_catch0(n, i):
        return {2: '`bill` is 1200', 3: 'into the `try` block',
                4: '`input()` reads `0`, and `int("0")` gives 0: `friends` is 0',
                5: '`1200 / 0` cannot be done: Python **throws** `ZeroDivisionError`; line 6, the rest of `try`, is '
                   'skipped',
                7: 'Python checks this `except`: it names `ZeroDivisionError`, the exception thrown, so it matches',
                8: 'the handler runs', 9: 'the program goes on after the `try` statement'}[n]

    def d_catch4(n, i):
        return {2: '`bill` is 1200', 3: 'into the `try` block', 4: '`input()` reads `4`: `friends` is 4',
                5: '`1200 / 4` is 300.0', 6: 'the share is printed: the last line of `try`',
                9: 'nothing was thrown, so the `except` block is skipped; the program goes on'}[n]
    t0, l0, o0 = steps_table(catch, ['0'], d_catch0)
    t4, l4, o4 = steps_table(catch, ['4'], d_catch4)
    ok(l0 == [2, 3, 4, 5, 7, 8, 9] and l4 == [2, 3, 4, 5, 6, 9], (l0, l4))
    md += '### The app catches 0, with `0` typed\n\n' + lined(catch) + '\n' + t0
    for k, cap in enumerate(['Line 5 throws: line 6 is skipped.', 'The handler that names the exception runs.',
                             'The program goes on.']):
        md += site_fig(f'c04-step-{k + 1}.png', f'Step {k + 1}', f'The program at line {[5, 8, 9][k]}, with `0` typed. '
                       + cap, width=620)
    md += '### The same app, with `4` typed\n\n' + t4
    md += ('Line 7 does not appear: nothing was thrown, so Python had no reason to look at the `except` line. It jumps '
           'from the end of `try` to the line after the whole statement.\n\n')

    ask = block('Ask again')
    seen = {'5': 0, '3': 0}
    typed = ['four', '4.5', '4']

    def d_ask(n, i):
        if n == 3:
            seen['3'] += 1
            return '`while True:` starts the loop' if seen['3'] == 1 else 'back to the top of the loop'
        if n == 5:
            t = typed[seen['5']]
            seen['5'] += 1
            return (f'`input()` reads `{t}`; `int("{t}")` throws `ValueError`, so line 6 is skipped' if t != '4' else
                    '`input()` reads `4`; `int("4")` gives 4')
        return {2: '`bill` is 1200', 4: 'into the `try` block', 6: '`break`: the loop ends',
                7: 'this `except` names `ValueError`: it matches', 8: 'the hint is printed',
                9: 'after the loop: the share is printed'}[n]
    ta, la, oa = steps_table(ask, typed, d_ask)
    ok(la.count(5) == 3 and la.count(8) == 2 and la[-2:] == [6, 9], la)
    md += '### Ask again, with `four`, `4.5` and `4` typed\n\n' + lined(ask) + '\n' + ta
    md += (f'The `try` statement ran {la.count(4)} times, once for each answer typed. Only the third reached line 6, '
           'the `break`, because only then did line 5 finish without throwing.\n\n')
    md += site_fig('c04-ask-again-flow.png', 'Ask again: the flowchart', 'Ask again as a flowchart, the boxes numbered '
                   'as the lines of the program.', width=520)

    # ---- Explained: Ask again
    md += explained('Ask again')
    md += ('The loop keeps asking until `int()` can read what was typed. Here it is with five more answers. Each was '
           'typed first, and, if the loop asked again, `4` after it.\n\n')
    more = ['', ' 4 ', '4.0', '-2', '0']
    rows = []
    for t in more:
        res = evals('', [f'int({t!r})'])[0]
        body, msg = screen_of(ask, [t, '4'])
        asked = body.count('Friends:')
        if res[0] == 'error':
            ok(asked == 2 and msg == '', (t, body))
            what = 'asks again; then `4` gives `Each pays 300.0`'
        elif int(res[1]) > 0:
            ok(asked == 1 and body.endswith('Each pays 300.0'), (t, body))
            what = '`break`: `Each pays 300.0`'
        elif int(res[1]) < 0:
            ok(asked == 1 and body.endswith('Each pays -600.0'), (t, body))
            what = '`break`: `Each pays -600.0`, a share that makes no sense, but no exception'
        else:
            ok(asked == 1 and msg.startswith('ZeroDivisionError'), (t, body))
            what = '`break`; then line 9 throws `ZeroDivisionError`, outside the `try`, and the program stops'
        rows.append([f'`{t}`' if t.strip() else ('just Enter (an empty string)' if t == '' else f'`{t!r}`'),
                     f'`{res[1]}`' if res[0] == 'value' else '`ValueError`', what])
    rows[1][0] = '` 4 ` (spaces round it)'
    md += table(['Typed', '`int()` gives', 'What happens'], rows)
    md += ('The last two rows show what the loop does **not** check. `int()` reads `-2` and `0` without complaint, so '
           'the loop ends, and the trouble comes later. A version that also refuses 0, and any count below 1:\n\n')
    safe = ('# ask until a whole number above 0 is typed\nbill = 1200\nwhile True:\n    try:\n'
            '        friends = int(input("Friends: "))\n        if friends > 0:\n            break\n'
            '        print("At least one friend, please")\n    except ValueError:\n'
            '        print("Type a whole number, such as 4")\nprint("Each pays", bill / friends)\n')
    s_safe, m_safe = whole(safe, ['four', '0', '-2', '4'])
    ok(m_safe == '' and s_safe.count('Friends:') == 4 and s_safe.endswith('Each pays 300.0'), s_safe)
    md += lined(safe) + '\n' + screen_box(s_safe) + '\n'
    md += ('**Check with `if`, catch with `try`.** "Is the count above 0?" can be asked with an `if` before anything '
           'goes wrong, so it is asked with an `if` (line 6). "Can `int()` read this text?" cannot be asked so easily, '
           'so the program simply tries, and catches the `ValueError` if it comes.\n\n')

    # ---- Practice: What is printed?
    md += practice('What is printed?')
    md += ('Fifteen short `try` statements of the papers\' kind. Write down what each prints, line by line; if the '
           'program stops, write the error it stops with. Then open the answer.\n\n')
    for k, (src, why, expect) in enumerate(SHORT):
        body, msg = screen_of(src + '\n')
        if expect is None:
            ok(msg != '', (src, body))
        else:
            ok(msg == '' and body == expect.rstrip('\n') if not expect.endswith(' ') else body == expect.rstrip('\n'),
               (src, body))
        md += f'**{k + 1}.** What is printed?\n\n' + lined(src) + '\n' + fold(out_box(body) + '\n**Why.** ' + why + '\n')
    ok(len(SHORT) == 15)

    md += from_xi([('beyond-try-except', 'the Class XI book\'s first look at `try` and `except`'),
                   ('more-11-7-debugging', 'how to find a logical error, which `try` cannot catch')])
    write('more-4-3-try-and-except.md', md)


if __name__ == '__main__':
    page_41()
    page_42()
    page_43()
    print('checks', checks[0])
