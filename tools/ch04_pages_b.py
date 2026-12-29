"""Chapter 4 Exception handling, the section pages 4.4, 4.5 and 4.6 (28 Dec 2026, late night; online plan v1, O4-1 to
O4-9 approved). Each page keeps the three items its printed "Online for 4.x" paragraph promises, by their printed
names; the "which blocks run" tables are made by ch04_pagekit.rounds(), never typed. Every output is made by Python.
Run:  py -3.12 -X utf8 tools/ch04_pages_b.py   (from the repository folder)."""
import ch04_common as K
from ch04_common import checks
from ch04_figures import PATHS
from ch04_pagekit import (beyond, block, blocks_table, book_fig, explained, fold, head, lined, ok, out_box,
                          path_text, practice, rounds, screen_box, screen_of, site_fig, table, whole, write)


# ================================================================== 4.4 more than one except
def page_44():
    md = head('Online for 4.4: more than one `except`', 'section 4.4', 'The book has one handler for each exception, '
              'two in one, and a general handler written first; this page runs the same program with the handlers in '
              'both orders, shows what a general handler hides, and, beyond the syllabus, `except ... as e`, `raise` '
              'and `assert`')

    # ---- Explained: The order of the handlers
    md += explained('The order of the handlers')
    first = ('for typed in ["four", "0", "4"]:\n    try:\n        print(1200 / int(typed))\n    except Exception:\n'
             '        print("Something went wrong")\n    except ValueError:\n        print("Type a number")\n'
             '    except ZeroDivisionError:\n        print("At least one friend")\n')
    last = ('for typed in ["four", "0", "4"]:\n    try:\n        print(1200 / int(typed))\n    except ValueError:\n'
            '        print("Type a number")\n    except ZeroDivisionError:\n        print("At least one friend")\n'
            '    except Exception:\n        print("Something went wrong")\n')
    col = ('`typed`', ['`"four"`', '`"0"`', '`"4"`'])
    rf, of, ff = rounds(first)
    rl, ol, fl = rounds(last)
    ok(of == 'Something went wrong\nSomething went wrong\n300.0\n' and ff == '', of)
    ok(ol == 'Type a number\nAt least one friend\n300.0\n' and fl == '', ol)
    ok(all('except ValueError' not in r['blocks'] and 'except ZeroDivisionError' not in r['blocks'] for r in rf))
    md += ('The papers like to ask what a program prints when its `except Exception:` comes first. Here is one '
           'program written both ways. Each `try` runs three times, once for each string in the list.\n\n'
           '### The general handler first\n\n' + lined(first) + '\n' + out_box(of) + '\n' + blocks_table(first, rf, col)
           + 'Both `ValueError` and `ZeroDivisionError` are kinds of `Exception` (the family on the 4.2 page), so the '
           'first handler matches both, and the two useful handlers below it **never run**, whatever is typed. Python '
           'does not warn you: the program runs, and the user is told only that something went wrong.\n\n'
           '### The general handler last\n\n' + lined(last) + '\n' + out_box(ol) + '\n' + blocks_table(last, rl, col)
           + 'Now each exception meets its own handler first. `except Exception:` is still there for anything '
           'unexpected, but it is reached only when neither named handler matches.\n\n')
    bare = ('try:\n    print(1200 / 0)\nexcept:\n    print("Something went wrong")\nexcept ZeroDivisionError:\n'
            '    print("At least one friend")\n')
    s_b, m_b = whole(bare)
    ok(m_b == "SyntaxError: default 'except:' must be last" and 'Traceback' not in s_b, s_b)
    md += ('### A bare `except:` first\n\nWith `except Exception:` first, Python lets the program run. With a bare '
           '`except:` first, it refuses to start it at all:\n\n' + lined(bare) + '\n' + screen_box(s_b) + '\n'
           'A bare `except:` catches **every** exception, so a handler below it could never be reached, and Python '
           'treats that as a mistake in the grammar. The rule for an answer: **named handlers first; a general one, '
           'if any, last.**\n\n')

    # ---- Explained: What a general handler hides
    md += explained('What a general handler hides')
    hide = ('def split(bill, friends_typed):\n    try:\n        friends = int(friends_typed)\n'
            '        print("Each pays", bill / freinds)\n    except:\n        print("Something went wrong")\n\n'
            'split(1200, "4")\nsplit(1200, "four")\n')
    s1 = screen_of(hide)[0]
    s2 = screen_of(hide.replace('    except:\n', '    except Exception:\n'))[0]
    named = hide.replace('    except:\n        print("Something went wrong")\n',
                         '    except ValueError:\n        print("Type a whole number")\n'
                         '    except ZeroDivisionError:\n        print("At least one friend, please")\n')
    s3, m3 = screen_of(named)
    fixed = named.replace('freinds', 'friends')
    s4, m4 = screen_of(fixed)
    ok(s1 == s2 == 'Something went wrong\nSomething went wrong', (s1, s2))
    ok(m3.startswith("NameError: name 'freinds' is not defined") and 'line 4' in s3, s3)
    ok(m4 == '' and s4 == 'Each pays 300.0\nType a whole number', s4)
    md += ('Line 4 has a slip: `freinds` for `friends`. Run with a bare `except:`, the program hides it:\n\n'
           + lined(hide) + '\n' + out_box(s1) + '\n'
           'Both calls print the same thing, though they went wrong for different reasons. The first was typed '
           'correctly, `"4"`, and failed only because of the slip in **your own code**, a `NameError`; the second '
           'failed because the user typed a word. The handler cannot tell them apart, so neither can you. With '
           '`except Exception:` in place of `except:` the screen is exactly the same.\n\n'
           'Now name the exceptions you expect, and nothing else:\n\n' + lined(named) + '\n' + out_box(s3) + '\n'
           'The `NameError` is not caught, so Python shows its message, with the line and even the right spelling. '
           'Correct line 4, and the program does what it should:\n\n' + out_box(s4) + '\n'
           '**So:** a general handler is a blanket over every fault, the user\'s and yours. Name the exceptions that '
           'the user can cause; let the others show themselves while you test the program.\n\n')

    # ---- Beyond the syllabus: except ... as e
    as_e = ('for typed in ["four", "0", "4"]:\n    try:\n        print("Each pays", 1200 / int(typed))\n'
            '    except (ValueError, ZeroDivisionError) as e:\n        print(type(e).__name__ + ":", e)\n')
    s_e = whole(as_e)[0]
    ok(s_e == ("ValueError: invalid literal for int() with base 10: 'four'\nZeroDivisionError: division by zero\n"
               "Each pays 300.0"), s_e)
    md += beyond('`except ... as e`', (
        'An exception is an object that carries its own message (the 4.1 page). `as e` gives that object a name in '
        'the handler, so the handler can show what went wrong in Python\'s own words. `print(e)` prints the message; '
        '`type(e).__name__` is the name of the exception.\n\n' + lined(as_e) + '\n' + out_box(s_e) + '\n'
        'This helps the person who wrote the program more than the user, who would rather read "type a number". Many '
        'programs do both: a plain message on the screen, and Python\'s message written to a log file.'))

    # ---- Beyond the syllabus: raise and assert
    rz = ('def split(bill, friends):\n    if friends < 1:\n        raise ValueError("at least one friend is needed")\n'
          '    return bill / friends\n\nfor n in [4, -2]:\n    try:\n        print("Each pays", split(1200, n))\n'
          '    except ValueError as e:\n        print("Not done:", e)\n')
    s_r = whole(rz)[0]
    ok(s_r == 'Each pays 300.0\nNot done: at least one friend is needed', s_r)
    asr = 'friends = -2\nassert friends > 0, "friends must be above 0"\nprint("Each pays", 1200 / friends)\n'
    s_a, m_a = whole(asr)
    ok(m_a == 'AssertionError: friends must be above 0' and 'Each pays' not in s_a, s_a)
    md += beyond('`raise` and `assert`', (
        'So far only Python has thrown exceptions. A program can throw one too. NCERT\'s chapter shows both ways, '
        'though the syllabus does not name them.\n\n'
        '**`raise`** throws the exception you name, with your own message. A count of -2 friends is not an error to '
        'Python, but it is to the app, so `split()` says so; the caller catches it like any other `ValueError`:\n\n'
        + lined(rz) + '\n' + out_box(s_r) + '\n'
        '**`assert`** checks a condition that must be true. If it is false, it throws `AssertionError` with the '
        'message after the comma; if it is true, nothing happens:\n\n' + lined(asr) + '\n' + screen_box(s_a) + '\n'
        'Programmers use `assert` while testing, to stop at once when something that must never happen has '
        'happened; `raise` is for an error the program means to report.'))
    write('more-4-4-more-than-one-except.md', md)


# ================================================================== 4.5 else and finally
MORE = [  # (program, why, the screen it must give or None when it stops, labels of the times the try ran)
    ('try:\n    print("A")\nexcept:\n    print("B")\nelse:\n    print("C")\nfinally:\n    print("D")',
     'Nothing fails, so the handler is skipped, `else` runs, then `finally`.', 'A\nC\nD', None),
    ('try:\n    print(1 / 0)\nexcept ZeroDivisionError:\n    print("Z")\nelse:\n    print("E")\nfinally:\n'
     '    print("F")',
     'Line 2 throws before it prints; the handler runs, so `else` does not; `finally` always does.', 'Z\nF', None),
    ('try:\n    print(int("x"))\nexcept ZeroDivisionError:\n    print("Z")\nfinally:\n    print("F")\nprint("After")',
     '`int("x")` throws `ValueError`, which no handler names: `finally` runs, then the program stops, so `After` is '
     'never printed.', None, None),
    ('try:\n    print("Open")\n    x = [1][3]\nfinally:\n    print("Close")',
     'A `try` with only `finally` catches nothing, but its closing work is still done before the program stops.',
     None, None),
    ('def f():\n    try:\n        return "T"\n    finally:\n        print("F", end=" ")\n\nprint(f())',
     '`return` gets `"T"` ready; `finally` prints `F` and a space first; then `print()` prints the value.',
     'F T', None),
    ('def f(n):\n    try:\n        r = 10 / n\n    except ZeroDivisionError:\n        return 0\n    else:\n'
     '        return r\n    finally:\n        print("checked", end=" ")\n\nprint(f(5))\nprint(f(0))',
     'Both calls print `checked` before their value: `finally` runs before the `return` of `else` and before the '
     '`return` of the handler.', 'checked 2.0\nchecked 0', ['`f(5)`', '`f(0)`']),
    ('for v in [2, 0, "a"]:\n    try:\n        x = 10 / v\n    except ZeroDivisionError:\n        print("Z", end="#")\n'
     '    except TypeError:\n        print("T", end="#")\n    else:\n        print(x, end="#")\n    finally:\n'
     '        print("F", end="#")',
     'Three times through the statement: `else` for 2, the first handler for 0, the second for `"a"`; `finally` '
     'every time.', '5.0#F#Z#F#T#F#', ['`2`', '`0`', '`"a"`']),
    ('try:\n    n = int("4")\nexcept ValueError:\n    print("V")\nelse:\n    print(10 / (n - 4))\nfinally:\n'
     '    print("F")',
     'Nothing in `try` fails, so `else` runs, and **its** line divides by 0. The handlers belong to the `try` block '
     'only, so nothing catches it: `finally` runs, and the program stops. This is why the book keeps the `try` block '
     'small and the lines that follow in `else`: an error there is not mistaken for the one `except` expects.',
     None, None),
    ('try:\n    print(1 / 0)\nexcept ZeroDivisionError:\n    print(total)\nfinally:\n    print("F")',
     'The handler runs, but `total` has no value: a `NameError` inside the handler. `finally` still runs, and then '
     'the program stops with the `NameError`.', None, None),
    ('total = 0\nfor s in ["10", "x", "5"]:\n    try:\n        n = int(s)\n    except ValueError:\n        total -= 1\n'
     '    else:\n        total += n\n    finally:\n        total += 100\nprint(total)',
     '10 + 100, then −1 + 100, then 5 + 100: 110 + 99 + 105 = 314.', '314', ['`"10"`', '`"x"`', '`"5"`']),
    ('while True:\n    try:\n        print("In the loop")\n        break\n    finally:\n        print("F")\nprint("Out")',
     '`break` leaves the loop, but the `try` statement must finish first: `finally` runs on the way out.',
     'In the loop\nF\nOut', None),
    ('prices = {"tee": 500}\nfor item in ["tee", "cap"]:\n    try:\n        p = prices[item]\n    except KeyError:\n'
     '        print(item, "not sold")\n    else:\n        print(item, p)\n    finally:\n        print("--")',
     '`"tee"` is a key, so `else` prints its price; `"cap"` is not, so the handler runs; `--` after each.',
     'tee 500\n--\ncap not sold\n--', ['`"tee"`', '`"cap"`']),
]
STEP_NAMES = {1: 'start', 2: 'run the `try` lines', 3: 'did a line fail?', 4: 'is there an `except` for it?',
              5: 'run that `except` block', 6: 'run `else`', 7: 'run `finally`', 8: 'run `finally`',
              9: 'stop with Python\'s message', 10: 'go on after the statement', 11: 'end'}


def page_45():
    md = head('Online for 4.5: `else` and `finally`', 'section 4.5', 'The book has Figure 4.1, the three calls of '
              '`split()` and `finally` after `return`; this page has the figure larger and drawn once for each path, '
              'twelve more `try` statements with `else` and `finally`, each traced, and, beyond the syllabus, `with`')
    md += book_fig('c04-try-blocks-v1.png', 'Figure 4.1: the try statement step by step', 'Figure 4.1 of the book, '
                   'larger: the steps of a `try` statement, numbered as in the book.', width=620)

    # ---- Figure 4.1, one path at a time (made from the three calls of the book)
    three = block('Split a bill three times')
    rs, _, failed = rounds(three)
    ok(failed == 'TypeError' and len(rs) == 3)
    ok(rs[0]['blocks'] == ['try', 'else', 'finally'] and not rs[0]['stops'])
    ok(rs[1]['blocks'] == ['try', 'except ZeroDivisionError', 'finally'] and not rs[1]['stops'])
    ok(rs[2]['blocks'] == ['try', 'finally'] and rs[2]['stops'])
    md += ('## Figure 4.1, one path at a time\n\nEvery run of a `try` statement takes one path through Figure 4.1. '
           'Here are the three paths, each drawn in orange, with the call of `split()` from the book that takes '
           'it.\n\n')
    for (case, call, words), r in zip([('else', 'split(1200, 4)', 'nothing fails'),
                                       ('caught', 'split(1200, 0)', 'an exception is thrown and caught'),
                                       ('not-caught', 'split("1200", 4)', 'an exception is thrown and not caught')], rs):
        steps = PATHS[case]
        ok(steps[0] == 1 and steps[-1] == 11 and (7 in steps or 8 in steps))
        md += (f'### When {words}: `{call}`\n\n'
               + site_fig(f'c04-try-blocks-v1-path-{case}.png', f'The path when {words}', f'`{call}`: the path when '
                          f'{words}.', width=560)
               + 'Steps ' + ', '.join(f'{n} ({STEP_NAMES[n]})' for n in steps) + '. The blocks: ' + path_text(r)
               + '.\n\n')
    md += ('Steps 7 and 8 both run `finally`. They are two boxes because what comes **after** `finally` differs: the '
           'program goes on (step 10) or stops (step 9).\n\n')

    # ---- See it: which blocks run (the page is made in the next step of the plan; linked once it is there)
    seeit = K.D / 'see-it-which-blocks-run.md'
    name = '[See it: which blocks run](see-it-which-blocks-run.md)' if seeit.exists() else '*See it: which blocks run*'
    md += ('## See it: which blocks run\n\n'
           f'On the page {name}, choose a program, the bill and the number of friends, and press **Run**. The path '
           'through Figure 4.1 lights up in orange, the steps are listed by number, the blocks that ran are named, and '
           'the screen shows what was printed or Python\'s message. Every result there was made by running Python.\n\n')

    # ---- More on 4.5
    md += ('## More on 4.5\n\nTwelve more `try` statements with `else` and `finally`. Write down what each prints, '
           'and which blocks ran; if the program stops, the error it stops with. The answer has the screen and a '
           'table of the blocks that ran, made by running the program.\n\n')
    for k, (src, why, expect, labels) in enumerate(MORE):
        body, msg = screen_of(src + '\n')
        r, _, failed = rounds(src)
        if expect is None:
            ok(msg != '' and r[-1]['stops'], (src, body))
        else:
            ok(msg == '' and body == expect, (src, body))
        if labels:
            ok(len(labels) == len(r), (labels, len(r)))
        tbl = blocks_table(src, r, ('Run', labels) if labels else None)
        md += (f'**{k + 1}.** What is printed?\n\n' + lined(src) + '\n'
               + fold(out_box(body) + '\n' + tbl + '**Why.** ' + why + '\n'))
    ok(len(MORE) == 12)

    # ---- Beyond the syllabus: with
    menu = {'prices.txt': 'Tee 499\nCap 299\n'}
    fin = ('menu = open("prices.txt")\ntry:\n    print(menu.read(), end="")\nfinally:\n    menu.close()\n'
           'print("Closed:", menu.closed)\n')
    wth = 'with open("prices.txt") as menu:\n    print(menu.read(), end="")\nprint("Closed:", menu.closed)\n'
    bad = ('try:\n    with open("prices.txt") as menu:\n        total = int(menu.read())\nexcept ValueError:\n'
           '    print("Not a number; closed:", menu.closed)\n')
    s_fin = screen_of(fin, files=menu)[0]
    s_wth = screen_of(wth, files=menu)[0]
    s_bad = screen_of(bad, files=menu)[0]
    ok(s_fin == s_wth == 'Tee 499\nCap 299\nClosed: True', (s_fin, s_wth))
    ok(s_bad == 'Not a number; closed: True', s_bad)
    md += beyond('`with`', (
        'Chapter 5 opens files, and a file that is opened must be closed, whatever happens while it is read. That '
        'is work for `finally`. Here the folder holds a file `prices.txt` with two lines:\n\n'
        + lined(fin) + '\n' + out_box(s_fin) + '\n'
        'Python has a shorter way that does the same: `with`. The file is closed by itself when the `with` block '
        'ends, by any way at all, as if a `finally` with `close()` were written for you:\n\n'
        + lined(wth) + '\n' + out_box(s_wth) + '\n'
        'Even when a line inside `with` throws, the file is closed before the handler runs:\n\n'
        + lined(bad) + '\n' + out_box(s_bad) + '\n'
        'The syllabus names `with` for files (Chapter 5); the link to `finally` is the idea behind it.'))
    write('more-4-5-else-and-finally.md', md)


# ================================================================== 4.6 putting it together
APP_RUNS = [  # (typed, the blocks that must run, what to say)
    (['1250', '3'], ['try', 'else', 'finally'], 'Both numbers are read, the share is worked out, and `else` shows it '
     'to two places.'),
    (['1250', 'four'], ['try', 'except ValueError', 'finally'], '`int("four")` cannot be read.'),
    (['1250', '0'], ['try', 'except ZeroDivisionError', 'finally'], 'The division by 0 is caught by the second '
     'handler.'),
    (['twelve hundred'], ['try', 'except ValueError', 'finally'], 'Line 3 throws at once, so the number of friends '
     'is **never asked**: the rest of `try` is skipped.'),
    (['1200', '4.5'], ['try', 'except ValueError', 'finally'], '`int()` does not read a decimal point; `float()` on '
     'line 3 would have.'),
    (['1200', '-3'], ['try', 'else', 'finally'], 'No exception, and a share that makes no sense. The app needs an '
     '`if`, as the loop that refuses 0 on the 4.3 page.'),
    (['1e3', '4'], ['try', 'else', 'finally'], '`float()` reads `1e3` as 1 × 10³, that is 1000.0.'),
    ([], ['try', 'finally'], 'Nothing was typed at all and the input ended: `input()` throws `EOFError`, which no '
     'handler names. `finally` prints its line, on the same line as the prompt, which is still waiting, and the '
     'program stops.'),
]
SAFE = [  # (title, the program, typed for a run that stops, the exception, the safe program, runs of it)
    ('A percentage',
     'marks = int(input("Marks: "))\ntotal = int(input("Out of: "))\nprint("Percentage", marks / total * 100)',
     ['45', '0'], 'ZeroDivisionError',
     'try:\n    marks = int(input("Marks: "))\n    total = int(input("Out of: "))\n    percent = marks / total * 100\n'
     'except ValueError:\n    print("Type whole numbers only")\nexcept ZeroDivisionError:\n'
     '    print("The total cannot be 0")\nelse:\n    print("Percentage", round(percent, 2))',
     [['45', '60'], ['45', 'sixty'], ['45', '0']]),
    ('A position in a list',
     'sizes = ["S", "M", "L", "XL"]\nn = int(input("Position (0 to 3): "))\nprint("Size", sizes[n])',
     ['4'], 'IndexError',
     'sizes = ["S", "M", "L", "XL"]\ntry:\n    n = int(input("Position (0 to 3): "))\n    size = sizes[n]\n'
     'except ValueError:\n    print("Type a whole number")\nexcept IndexError:\n    print("Choose 0 to 3")\nelse:\n'
     '    print("Size", size)',
     [['3'], ['4'], ['two']]),
    ('A price from a dictionary',
     'price = {"tee": 499, "cap": 299, "bag": 999}\nitem = input("Item: ")\nprint("Price", price[item])',
     ['belt'], 'KeyError',
     'price = {"tee": 499, "cap": 299, "bag": 999}\nitem = input("Item: ")\ntry:\n    p = price[item.lower()]\n'
     'except KeyError:\n    print("We do not sell", item)\nelse:\n    print("Price", p)',
     [['Cap'], ['belt']]),
    ('An average',
     'typed = input("Marks, separated by commas: ")\nmarks = typed.split(",")\ntotal = 0\nfor m in marks:\n'
     '    total += int(m)\nprint("Average", total / len(marks))',
     ['70,80,,90'], 'ValueError',
     'typed = input("Marks, separated by commas: ")\nmarks = typed.split(",")\ntotal = 0\ntry:\n    for m in marks:\n'
     '        total += int(m)\nexcept ValueError:\n    print("Every mark must be a whole number")\nelse:\n'
     '    print("Average", total / len(marks))',
     [['70, 80, 90'], ['70,80,,90'], ['70,eighty']]),
    ('The price of one piece',
     'cost = float(input("Pack price: "))\npieces = int(input("Pieces in the pack: "))\n'
     'print("Each piece costs", round(cost / pieces, 2))',
     ['250', '0'], 'ZeroDivisionError',
     'try:\n    cost = float(input("Pack price: "))\n    pieces = int(input("Pieces in the pack: "))\n'
     '    each = cost / pieces\nexcept ValueError:\n    print("Type numbers only")\nexcept ZeroDivisionError:\n'
     '    print("A pack has at least one piece")\nelse:\n    print("Each piece costs", round(each, 2))\nfinally:\n'
     '    print("Thank you for shopping")',
     [['250', '6'], ['250', 'six'], ['250', '0']]),
]


def page_46():
    md = head('Online for 4.6: putting it together', 'section 4.6', 'The book has the bill-split app with every block, '
              'and a look ahead at a missing file; this page runs the app with eight inputs, has five programs to '
              'make safe, and the `try` statements of the file chapters')

    # ---- Explained: The bill-split app
    app = block('The bill-split app')
    md += explained('The bill-split app')
    md += ('The app of section 4.6 again, with its flowchart, numbered as the lines of the program. Below it, the app '
           'is run with eight different inputs; for each, the blocks that ran, made by running it.\n\n'
           + lined(app) + '\n'
           + site_fig('c04-bill-split-app-flow.png', 'The bill-split app: the flowchart', 'The bill-split app as a '
                      'flowchart.', width=560))
    for k, (typed, want, say) in enumerate(APP_RUNS):
        r, _, failed = rounds(app, typed)
        ok(len(r) == 1 and r[0]['blocks'] == want, (typed, r[0]['blocks']))
        body = screen_of(app, typed)[0]
        what = (' and '.join(f'`{t}`' for t in typed) if typed else 'nothing')
        md += (f'**{k + 1}. Typed {what}.** {say}\n\nThe blocks: {path_text(r[0])}.\n\n' + screen_box(body) + '\n')
    ok(len(APP_RUNS) == 8)

    # ---- Practice: Make it safe
    md += practice('Make it safe')
    md += ('Five short programs of the kind Classes XI and XII write. Each works when the user types what it expects, '
           'and stops with Python\'s message when the user does not. Protect each with `try`, so that it tells the '
           'user what to correct and never stops with a message. Then open the answer.\n\n')
    for k, (title, src, bad, exc, safe, runs) in enumerate(SAFE):
        body, msg = screen_of(src + '\n', bad)
        ok(msg.split(':')[0] == exc, (title, msg))
        ans = lined(safe) + '\n'
        for t in runs:
            b, m = screen_of(safe + '\n', t)
            ok(m == '', (title, t, b))
            ans += screen_box(b, f'Typed {" and ".join(t)}') + '\n'
        ans += ('**How.** Only the lines that can fail go in `try`; each exception the user can cause has its own '
                'handler with a message that says what to type; the result is shown in `else`, so it is shown only '
                'when everything worked.\n')
        md += (f'**{k + 1}. {title}.**\n\n' + lined(src) + '\n'
               f'Typed {" and ".join(f"`{t}`" for t in bad)}, it stops:\n\n' + screen_box(body) + '\n' + fold(ans))
    ok(len(SAFE) == 5)

    # ---- Explained: try with files
    md += explained('`try` with files')
    md += ('Chapters 5 and 6 read and write files, and a file brings exceptions of its own: it may not be there, it '
           'may hold something the program does not expect, or it may come to an end. Come back to this part when '
           'you reach those chapters.\n\n')
    # 29 Dec 2026 (Chapter 5 online plan v1, O5-6): the full programs, with the store's Stock.txt, are on the 5.3 page
    md += ('**Now that Chapter 5 is written,** the full programs, with the store\'s `Stock.txt`, are on its page '
           '[Online for 5.3: `try` with files](../005-ch05-text-files/more-5-3-opening-and-closing.md'
           '#explained-try-with-files). The short version stays here.\n\n')
    miss = block('A missing file')
    s_m = screen_of(miss)[0]
    s_h = screen_of(miss, files={'prices.txt': 'Tee 499\nCap 299\n'})[0]
    ok(s_m == 'The price list is missing' and s_h == 'Tee 499\nCap 299\n'.rstrip('\n'), (s_m, s_h))
    md += ('### A file that is not there\n\nThe program of section 4.6, run twice: first with no `prices.txt` in the '
           'folder, then with one that holds two lines.\n\n' + lined(miss) + '\n'
           + screen_box(s_m, 'With no prices.txt') + '\n' + screen_box(s_h, 'With prices.txt') + '\n')
    rd = ('menu = open("prices.txt")\ntry:\n    for line in menu:\n        name, price = line.split(",")\n'
          '        print(name, int(price))\nfinally:\n    menu.close()\n    print("File closed:", menu.closed)\n')
    s_rd, m_rd = screen_of(rd, files={'prices.txt': 'Tee,499\nCap,299\nBag,nine hundred\n'})
    ok(s_rd.startswith('Tee 499\nCap 299\nFile closed: True\nError on line 5:') and m_rd.startswith('ValueError'),
       s_rd)
    md += ('### `finally` closes the file\n\n`prices.txt` holds three lines, `Tee,499`, `Cap,299` and '
           '`Bag,nine hundred`. The third price is not a number:\n\n' + lined(rd) + '\n' + screen_box(s_rd) + '\n'
           'The program stops at the third line, but not before `finally` has closed the file.\n\n')
    pk = ('import pickle\nwith open("orders.dat", "wb") as f:\n    pickle.dump({"id": 1, "total": 1250}, f)\n'
          '    pickle.dump({"id": 2, "total": 800}, f)\n\nf = open("orders.dat", "rb")\ntry:\n    while True:\n'
          '        order = pickle.load(f)\n        print(order)\nexcept EOFError:\n    print("All orders read")\n'
          'finally:\n    f.close()\n')
    s_pk = screen_of(pk)[0]
    ok(s_pk == "{'id': 1, 'total': 1250}\n{'id': 2, 'total': 800}\nAll orders read", s_pk)
    md += ('### `EOFError` ends the reading of a binary file\n\nA binary file (Chapter 6) holds records written by '
           '`pickle.dump()`. A program cannot know how many there are, so it reads with `pickle.load()` until there '
           'are no more; then `pickle.load()` throws `EOFError`, and the handler ends the reading. Here the first '
           'lines write two orders, and the rest read them back:\n\n' + lined(pk) + '\n' + out_box(s_pk) + '\n'
           'Here `EOFError` is not a mistake at all: it is how the program learns that the file has ended.\n\n')
    lg = ('try:\n    bill = float("twelve hundred")\nexcept ValueError:\n    log = open("errors.txt", "a")\n'
          '    log.write("The bill was not a number\\n")\n    log.close()\nprint(open("errors.txt").read(), end="")\n')
    s_lg = screen_of(lg)[0]
    ok(s_lg == 'The bill was not a number', s_lg)
    md += ('### A handler that writes to a file\n\nA handler can do more than print. This one writes the error into '
           'a log file, so that it can be read later, and the last line shows what the file holds:\n\n'
           + lined(lg) + '\n' + out_box(s_lg) + '\n')
    write('more-4-6-putting-it-together.md', md)


if __name__ == '__main__':
    page_44()
    page_45()
    page_46()
    print('checks', checks[0])
