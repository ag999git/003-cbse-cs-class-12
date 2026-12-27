"""Chapter 3 Functions, online pages for sections 3.1 to 3.5 (27 Dec 2026; online plan v1, O3-1 to O3-9 approved).
Run:  py -3.12 tools/ch03_pages_a.py   (from the repository folder). Every program is run, every number asserted."""
import subprocess
import sys

import ch03_figures as F
from ch03_common import checks
from ch03_pagekit import (colour, flows_here, flow_in_fold, block, c, evals, explained, fig, head, know_more, lined, ok, out_box, run, screen_of, see,
                          shown, table, write)


# ------------------------------------------------------------------ 3.1 and 3.2
CUSTOMERS = [('Riya', [(499, 2), (1299, 1)]), ('Aman', [(299, 1)]), ('Sana', [(799, 1)]),
             ('Kabir', [(1499, 1), (149, 2)]), ('Zoya', [(999, 1)])]


def pay_of(cart):
    total = sum(p * q for p, q in cart)
    pay = total - total * 10 // 100
    return pay + (49 if pay <= 999 else 0)


def page_31():
    # the checkout without functions: six lines a customer, delivery remembered for everyone this time
    lines = ['# five bills, written out line by line']
    for k, (name, cart) in enumerate(CUSTOMERS, 1):
        lines += [f'total{k} = ' + ' + '.join(f'{p} * {q}' for p, q in cart),
                  f'saving{k} = total{k} * 10 // 100',
                  f'pay{k} = total{k} - saving{k}',
                  f'if pay{k} <= 999:',
                  f'    pay{k} = pay{k} + 49',
                  f'print("{name} pays", pay{k})']
    without = '\n'.join(lines) + '\n'
    w = block('With functions').rstrip('\n').split('\n')
    ok(w[-2].startswith('print("Riya pays"') and w[-1].startswith('print("Aman pays"'))
    calls = [f'print("{n} pays", to_pay(' + ' + '.join(f'{p} * {q}' if q > 1 else f'{p}' for p, q in cart) + '))'
             for n, cart in CUSTOMERS]
    with_ = '\n'.join(['# the same five bills, with functions'] + w[1:-2] + calls) + '\n'
    expect = '\n'.join(f'{n} pays {pay_of(cart)}' for n, cart in CUSTOMERS)
    a, out1 = shown(without, expect=expect, title='Without functions')
    b, out2 = shown(with_, expect=expect, title='With functions')
    ok(out1 == out2)
    n1, n2 = len(without.strip().split('\n')), len(with_.strip().split('\n'))
    k1, k2 = without.count('10 // 100'), with_.count('10 // 100')
    ok((n1, n2, k1, k2) == (31, 15, 5, 1), (n1, n2, k1, k2))
    zoya = pay_of(CUSTOMERS[4][1])
    ok(zoya == 999 - 99 + 49)

    # the built-in functions, as Python lists them
    src = ('# the names of the built-in functions\nimport builtins\n'
           'names = [n for n in dir(builtins) if n.islower() and not n.startswith("_")]\n'
           'print(len(names), "names")\n'
           'for start in range(0, len(names), 8):\n'
           '    print(", ".join(names[start:start + 8]))\n')
    bi, out = shown(src)
    count = int(out.split()[0])
    bare = subprocess.run([sys.executable, '-I', '-S', '-c', src], capture_output=True, text=True).stdout
    extra = sorted(set(', '.join(out.split('\n')[1:]).split(', ')) - set(', '.join(bare.split('\n')[1:]).split(', ')))
    ok(extra == ['copyright', 'credits', 'exit', 'help', 'license', 'quit'], extra)
    used = ['print("Hi")', 'len("Jeans")', 'int("42")', 'float("2.5")', 'str(499)', 'type(499)', 'max(299, 1299)',
            'min([799, 299, 1299])', 'sum([499, 1299])', 'round(4.25)', 'abs(-5)', 'sorted([799, 299, 1299])',
            'list(range(3))', 'divmod(27, 6)']
    vals = evals('', used[1:])
    rows = [[c('print("Hi")'), 'shows `Hi`, gives back `None`']]
    rows += [[c(e), c(v)] for e, (kind, v) in zip(used[1:], vals) if ok(kind == 'value') is None]

    # modular programming: the store's app cut into its functions
    app = ('# the checkout app, cut into its functions\n'
           'def line_total(price, qty):\n'
           '    """Price times quantity."""\n'
           '    return price * qty\n'
           'def cart_total(cart):\n'
           '    """The sum of the line totals of a cart of (price, quantity) tuples."""\n'
           '    total = 0\n'
           '    for price, qty in cart:\n'
           '        total = total + line_total(price, qty)\n'
           '    return total\n'
           'def discount(amount, rate=10):\n'
           '    """The saving, in whole rupees."""\n'
           '    return amount * rate // 100\n'
           'def delivery(amount):\n'
           '    """49 up to 999 rupees, free above."""\n'
           '    if amount <= 999:\n'
           '        return 49\n'
           '    return 0\n'
           'def show_bill(name, cart):\n'
           '    """Print the bill of one customer."""\n'
           '    subtotal = cart_total(cart)\n'
           '    pay = subtotal - discount(subtotal)\n'
           '    pay = pay + delivery(pay)\n'
           '    print(name, "| subtotal", subtotal, "| pays", pay)\n'
           '# the main program: three lines\n'
           'show_bill("Riya", [(499, 2), (1299, 1)])\n'
           'show_bill("Aman", [(299, 1)])\n')
    ap, out = shown(app, expect='Riya | subtotal 2297 | pays 2068\nAman | subtotal 299 | pays 319')
    tests = ('# testing each function on its own, with answers known in advance\n'
             + app.split('# the main program')[0].split('\n', 1)[1] +
             'print(line_total(499, 2) == 998)\n'
             'print(cart_total([(100, 2), (50, 1)]) == 250)\n'
             'print(discount(1500) == 150, discount(1500, 20) == 300)\n'
             'print(delivery(999) == 49, delivery(1000) == 0)\n')
    tst = run(tests)
    ok(tst == 'True\nTrue\nTrue True\nTrue True\n', tst)

    md = head('Online for 3.1 and 3.2: why functions, and their types', 'sections 3.1 and 3.2',
              'The book shows two bills with and without functions, and the three types of function; this page runs '
              'both programs for five customers, prints the list of built-in functions, and cuts the store\'s app '
              'into its functions.')
    md += explained('The checkout, with and without functions')
    md += (f'The book wrote two bills. Here are five, for Riya, Aman, Sana, Kabir and Zoya, written both ways. This time '
           'the long program remembers the delivery charge for every customer, so the two programs print the same '
           'five bills.\n\n')
    md += a + b
    md += table(['', 'Without functions', 'With functions'],
                [['Lines', n1, n2], ['A sixth customer costs', '6 more lines', '1 more line'],
                 ['Places to change for a 15% discount', k1, k2]], 'lcc')
    md += (f'Look at Zoya. Her jeans cost ₹999; after the 10% discount she owes ₹{999 - 99}, which is ₹999 or less, so '
           f'₹49 is added: ₹{zoya}. In the long program that rule is written five times, and every copy had to be '
           'right. In the short one it is written once, in `delivery()`, and every call uses it. This is the whole '
           'case for functions in one example: **write once, call often, change in one place.**\n\n')
    md += explained('How many built-in functions?')
    md += ('Python can list its own built-in functions. The module `builtins` holds them, and `dir()` gives their names. '
           'The program keeps the names in small letters (the names with capitals are mostly the error types of Chapter 4) '
           'and prints them eight to a line:\n\n')
    md += bi
    md += (f'Python {sys.version_info[0]}.{sys.version_info[1]} prints {count} names. Six of them, '
           + ', '.join(f'`{e}`' for e in extra) + ', are added when Python starts for you to type in, in IDLE or a '
           'terminal; a program can use the rest anywhere. Some, such as `int`, `str`, `list` and `range`, are really '
           'types, but they are called like functions and the syllabus counts them as built-in functions. You need '
           'only a few of them for the examination: those of Class XI and this book.\n\n')
    md += table(['Built-in function', 'Gives'], rows)
    md += explained('Modular programming')
    md += ('**Modular programming** means building a program out of small parts, each with one job. Here is the store\'s '
           'checkout app cut into five functions. Each has a docstring that says its one job, and the main program is '
           'only three lines: a comment and two calls.\n\n')
    md += ap
    md += table(['Function', 'Its one job', 'Called by'],
                [[c('line_total()'), 'price × quantity', c('cart_total()')],
                 [c('cart_total()'), 'add up the line totals of a cart', c('show_bill()')],
                 [c('discount()'), 'the saving, 10% unless a rate is given', c('show_bill()')],
                 [c('delivery()'), '₹49 up to ₹999, free above', c('show_bill()')],
                 [c('show_bill()'), 'print one customer\'s bill', 'the main program']])
    md += ('Aman\'s cap costs ₹299; the discount is ₹29, so he owes ₹270, and with the delivery charge ₹319. Each part '
           'can be **tested on its own** before the parts are joined, with numbers whose answer you already know. If '
           'every line below prints `True`, each function does its job:\n\n')
    md += lined(tests) + '\n' + out_box(tst) + '\n'
    md += ('This is how your report-file programs and your project should be built: a few small functions, each tested, '
           'and a short main program that calls them.\n')
    md += flows_here('more-3-1-why-and-types.md')
    write('more-3-1-why-and-types.md', md)


# ------------------------------------------------------------------ 3.3
def page_33():
    wrong = [('def bill(cart)\n    return len(cart)\n', 'no colon'),
             ('def bill:\n    return 0\n', 'no brackets'),
             ('bill(cart):\n    return len(cart)\n', 'no `def`'),
             ('Def bill(cart):\n    return len(cart)\n', '`Def` with a capital: not the keyword'),
             ('def bill(cart):\nreturn len(cart)\n', 'the body is not indented'),
             ('def bill("cart"):\n    return 0\n', 'a value, not a name, in the header'),
             ('def bill(cart, cart):\n    return 0\n', 'the same parameter twice'),
             ('def bill(cart);\n    return 0\n', 'a semicolon instead of the colon')]
    rows = []
    for src, fault in wrong:
        body, msg = screen_of(src)
        ok(msg.startswith(('SyntaxError', 'IndentationError')), msg)
        first = src.split('\n')[0]
        rows.append([c(first) + ('<br>' + c(src.split('\n')[1]) if 'indented' in fault else ''), fault, c(msg)])

    doc3 = ('def discount(amount, rate=10):\n'
            '    """Return the saving on amount, in whole rupees.\n'
            '\n'
            '    rate is the discount in per cent; 10 unless a coupon gives more.\n'
            '    """\n'
            '    return amount * rate // 100\n'
            'help(discount)\n')
    d1, out = shown(doc3)
    ok('Return the saving on amount' in out and 'discount(amount, rate=10)' in out)
    nodoc = ('def discount(amount, rate=10):\n'
             '    # Return the saving on amount: a comment, not a docstring\n'
             '    return amount * rate // 100\n'
             'help(discount)\n')
    d2, out2 = shown(nodoc)
    ok('comment' not in out2, out2)
    late = ('def discount(amount, rate=10):\n'
            '    saving = amount * rate // 100\n'
            '    """Return the saving on amount."""\n'
            '    return saving\n'
            'help(discount)\n')
    d3, out3 = shown(late)
    ok('Return the saving' not in out3, out3)

    nb, _ = shown(block('Call before def'), error='NameError')
    later_ok = ('# a body may call a function defined below it\n'
                'def to_pay(amount):\n'
                '    return amount - discount(amount)\n'
                'def discount(amount):\n'
                '    return amount * 10 // 100\n'
                'print(to_pay(1500))\n')
    l1, _ = shown(later_ok, expect='1350')
    later_bad = ('# the call comes before discount() is defined\n'
                 'def to_pay(amount):\n'
                 '    return amount - discount(amount)\n'
                 'print(to_pay(1500))\n'
                 'def discount(amount):\n'
                 '    return amount * 10 // 100\n')
    l2, out = shown(later_bad, error="NameError: name 'discount' is not defined")
    ok('Error on line 3' in out, out)

    names = ['line_total', 'bill2', '_total', 'showBill', '2bill', 'line-total', 'line total', 'def', 'class',
             'total$']
    nrows = []
    for n in names:
        body, msg = screen_of(f'def {n}():\n    pass\n')
        nrows.append([c(n), 'allowed' if not msg else 'not allowed', c(msg) if msg else '—'])
    ok([r[1] for r in nrows] == ['allowed'] * 4 + ['not allowed'] * 6, nrows)
    hide, _ = shown('# a function that takes the name of a built-in\nprint(len("Cap"))\ndef len(x):\n    return 0\n'
                    'print(len("Cap"))\n', expect='3\n0')

    md = head('Online for 3.3: creating and calling a function', 'section 3.3',
              'The book has the parts of a definition, docstrings, and the rule "define before you call"; this page '
              'shows the headers that fail and why, `help()` at work, a body that calls a later function, and the names '
              'a function may have.')
    md += explained('The parts of a definition')
    md += fig('print-c03-anatomy-v5.png', 'The parts of a function definition', 'The figure of the book: the header '
              'with its five parts, and the indented body.')
    md += ('A header has five parts, and each one can be missed. These are the faults that "correct the code" questions '
           'put into headers, each run by Python. All of them are found **before** the program runs: not even a line '
           'above the fault is run.\n\n')
    md += table(['The header', 'The fault', 'What Python says'], rows)
    ok(rows[0][2] == rows[7][2])
    md += ('Notice that `def bill(cart)` and `def bill(cart);` give the same message: Python says what it expected, a '
           'colon, not what was written instead. And a capital `D` gives only "invalid syntax": Python does not know '
           'that `Def` was meant to be `def`. In an answer, write the corrected line in full, and underline what you '
           'changed.\n\n')
    md += explained('Docstrings and `help()`')
    md += ('A docstring may run over several lines. Its first line says what the function does; after a blank line come '
           'the details. `help()` prints the header, then the whole docstring:\n\n')
    md += d1
    md += ('A **comment** is not a docstring. Python throws comments away, so `help()` has nothing to show:\n\n')
    md += d2
    md += ('And a docstring must be the **first** line of the body. A string written further down is only a string '
           'that does nothing:\n\n')
    md += d3
    md += explained('Define before you call')
    md += ('The rule of the book, run: the call in line 1 comes before the `def` in line 2.\n\n')
    md += nb
    md += ('**A body may call a function that is defined below it.** Here `to_pay()` uses `discount()`, which is '
           'defined after it. This works, because line 3 runs only when line 6 calls `to_pay()`, and by then Python has '
           'read both definitions:\n\n')
    md += l1
    md += ('Move the call above the second definition, and the same body fails. Python reports the error **in line 3**, '
           'inside `to_pay()`, because that is where the name `discount` was needed; but the cause is line 4, which '
           'called `to_pay()` before line 5 had defined `discount()`:\n\n')
    md += l2
    md += ('So the rule is about **time**, not about the order on the page: a function must be defined before the '
           'moment it is called. The simplest way to keep the rule: all the definitions first, then the main program.\n\n')
    md += explained("A function's name")
    md += ('A function\'s name follows the rules of every name in Python (Class XI, Chapter 6). Each name below was tried '
           'by Python in the header `def name():`.\n\n')
    md += table(['Name', 'Result', 'What Python says'], nrows)
    md += ('A name may even be the name of a built-in function, but then the built-in is hidden. After line 3 below, '
           '`len` means the new function, and the real `len()` cannot be reached any more in this program:\n\n')
    md += hide
    md += ('So never name your function `len`, `max`, `sum`, `list` or `print`. Name it by its job: `count_vowels`, '
           '`show_bill`.\n')
    write('more-3-3-creating-and-calling.md', md)


# ------------------------------------------------------------------ 3.4
FLOW_QS = [
    ('A function called twice',
     'def greet(name):\n    print("Hello,", name)\ngreet("Riya")\ngreet("Aman")\nprint("Done")\n',
     'Lines 1 and 2 are read. Each call runs the header and the body, then comes back to its own line: 3, 1, 2, 3, '
     'then 4, 1, 2, 4, then 5.'),
    ('A call inside a loop',
     'def with_tax(price):\n    return price + price * 5 // 100\nfor price in [100, 400]:\n    print(with_tax(price))\n',
     'Line 3 runs three times: twice it gives the loop a price, and the third time it finds no more prices, so the loop '
     'ends. Each time round, line 4 calls the function and comes back to print.'),
    ('A default parameter',
     'def delivery(amount, fee=49):\n    if amount > 999:\n        return 0\n    return fee\nprint(delivery(800))\n'
     'print(delivery(1500, 29))\n',
     'In the first call 800 is not above 999, so line 3 is skipped and line 4 returns the default fee. In the second '
     'call line 3 returns 0, so line 4 is not reached.'),
    ('A function that calls another',
     'def line_total(price, qty):\n    return price * qty\ndef bill(p1, q1, p2, q2):\n'
     '    total = line_total(p1, q1) + line_total(p2, q2)\n    return total\nprint(bill(499, 2, 299, 1))\n',
     'Line 4 calls `line_total()` twice, one after the other; after each call the flow comes back to line 4. Only then '
     'can the sum be stored and returned.'),
    ('A call in a condition',
     'def is_costly(price):\n    return price > 999\ndef label(price):\n    if is_costly(price):\n'
     '        return "Premium"\n    return "Regular"\nprint(label(1299))\nprint(label(499))\n',
     'The `if` in line 4 needs the value of `is_costly(price)` first, so it calls it. For 1299 the value is `True` and '
     'line 5 returns; for 499 it is `False`, and line 6 returns.'),
]


def page_34():
    md = head('Online for 3.4: flow of execution', 'section 3.4',
              'The book traces two programs; this page links the step-through, solves five flow-of-execution questions '
              'in the papers\' style, and draws the flowchart of a function call.')
    md += explained('Step through a program')
    md += ('The interactive page [Step through a program](see-it-step-through.md) runs the two programs of this '
           'section, `flow.py` and "Two levels", and three more programs of the chapter, one step at a time: press '
           '**Next**, and the line that runs lights up, with the value of every name at that moment, in the main '
           'program and inside each call that is running.\n\n')
    two = block('Two levels: discount() is called inside to_pay()')
    name, seq = F.flow_fig('c03-flow-two-levels.png', two, 'a call inside a function: the flow goes in two levels '
                           'and comes back one level at a time')
    ok(seq == [6, 7, 3, 4, 1, 2, 4, 5, 7, 8], seq)
    md += ('Here is the second program of the section drawn in the form of the book\'s figure: the step numbers in '
           'orange discs beside the lines, a calling line in full orange.\n\n')
    md += fig(name, 'Two levels, with the order of the steps', 'Two levels: line 7 calls `to_pay()`, whose line 4 '
              'calls `discount()`. Steps 7 and 9 are the two comebacks.')
    md += explained('Flow-of-execution questions')
    md += ('The papers ask: "Write the flow of execution (the line numbers in the order they run) and the output." Use '
           'the method of the book: number the lines, skip the definitions, start at the main program, and at each '
           'call write the calling line, the header, the body, and the calling line again.\n\n')
    for k, (title, src, why) in enumerate(FLOW_QS, 1):
        seq = F.order(src)
        out = run(src).rstrip('\n')
        name, seq2 = F.flow_fig(f'c03-flow-q{k}.png', src)
        ok(seq == seq2)
        md += f'### Question {k}: {title}\n\n' + lined(src)
        md += (f'**Answer.** Flow of execution: **{", ".join(map(str, seq))}**.\n\n' + out_box(out) + '\n')
        md += f'*Why:* {why}\n\n'
        md += fig(name, f'Question {k} with its steps', f'Question {k}: each disc is a step; a full orange disc is a '
                  'calling line.')
    from ch03_trace import section_34
    md += section_34()
    md += explained('The flowchart of a function call')
    F.callchart('c03-callchart.png')
    md += ('A flowchart shows a call with a box with **double sides**, the flowchart sign of a process that is described '
           'somewhere else. The function then has a flowchart of its own: it starts at its header, with the values of '
           'its parameters, and ends with Return. The call jumps across, and the value comes back to the box that '
           'made the call.\n\n')
    md += fig('c03-callchart.png', 'The flowchart of a function call', 'The main program of `flow.py` at the left, '
              'the function at the right.')
    md += ('The flowcharts of every program of the chapter, drawn in this way, are on the page '
           '[Flowcharts of the programs](practice-flowcharts-of-the-programs.md).\n')
    write('more-3-4-flow-of-execution.md', md)


# ------------------------------------------------------------------ 3.5
def page_35():
    pa = [('def restock(stock, item, qty):', 'restock(shop, "Cap", 10)',
           'Three parameters, three arguments. The first argument is a name, `shop`: the parameter `stock` gets the '
           'dictionary that `shop` refers to.'),
          ('def delivery(amt, limit=999, fee=49):', 'delivery(800, 499)',
           'Three parameters, two arguments: 800 goes to `amt`, 499 to `limit`, and `fee` keeps its default, 49.'),
          ('def line_total(price, qty):', 'line_total(price + 100, count)',
           'An argument can be an expression. Python works it out first, with the caller\'s names: the caller\'s '
           '`price` is 499, so the parameter `price` gets 599, and `qty` gets the value of `count`, 2. The two '
           '`price`s are different names (section 3.8).')]
    md = head('Online for 3.5: parameters and arguments', 'section 3.5',
              'The book has one call matched to its header, Dev\'s labels, and the two `TypeError`s of a wrong number; '
              'this page draws three more calls, lists every message, and explains "formal" and "actual".')
    md += explained('Parameters and arguments')
    md += ('The parameters are in the **header**, the arguments in the **call**. Each line joins a parameter to the '
           'argument in the same place.\n\n')
    for k, (h, call, note) in enumerate(pa, 1):
        F.pa_fig(f'c03-pa-{k}.png', h, call)
        md += fig(f'c03-pa-{k}.png', f'Parameters and arguments of {call}', f'`{h}` called as `{call}`.')
        md += note + '\n\n'
    prog = ('def delivery(amt, limit=999, fee=49):\n    print("amt =", amt, "| limit =", limit, "| fee =", fee)\n'
            'delivery(800, 499)\nprice = 499\ncount = 2\ndef line_total(price, qty):\n'
            '    print("price =", price, "| qty =", qty)\nline_total(price + 100, count)\n')
    p, _ = shown(prog, expect='amt = 800 | limit = 499 | fee = 49\nprice = 599 | qty = 2')
    md += 'Printing the parameters inside the functions shows what each one received:\n\n' + p
    md += explained('The `TypeError` messages')
    setup = 'def line_total(price, qty):\n    return price * qty\ndef show_menu():\n    return "menu"\n'
    calls = [('line_total(499)', 'one argument is missing; the message names it'),
             ('line_total()', 'both are missing'),
             ('line_total(499, 2, 10)', 'one argument too many'),
             ('show_menu("Riya")', 'a function with no parameters was given one'),
             ('line_total(499, qtty=2)', 'a keyword argument with a name the header does not have (section 3.6)'),
             ('line_total(499, price=2)', '499 already went to `price` by its place, and then `price=2` named it again'),
             ('line_total("Cap", "2")', 'the call is right, but the body cannot multiply two strings')]
    res = evals(setup, [x for x, _ in calls])
    rows = []
    for (call, meaning), (kind, v) in zip(calls, res):
        ok(kind == 'error' and v.startswith('TypeError'), (call, v))
        rows.append([c(call), c(v), meaning])
    md += ('For `def line_total(price, qty):` and `def show_menu():`, Python gave these messages:\n\n')
    md += table(['Call', 'What Python says', 'What it means'], rows)
    md += ('The first six messages name the function and come from the **call**: the arguments do not fit the header. '
           'The last one comes from **inside** the body: the call fitted, but the values were of the wrong type. All '
           'seven are `TypeError`s, but only the first six are about parameters and arguments.\n\n')
    md += explained("Dev's labels")
    md += ('Meera hands Dev the values; Dev sticks the labels of the header on them, in order. Here is the job of the '
           'book, `line_total(499, 2)`:\n\n') + colour('colour-meera-dev-labels.jpg')
    md += 'Three more jobs:\n\n'
    labels = [('def delivery(amount, free_above):', 'delivery(1200, 999)', 'Two values, two labels, in order.', ''),
              ('def greet(name):', 'greet("Riya")', 'One value, a string, and one label.',
               'One value, one label. It comes off when the job ends.'),
              ('def restock(stock, item, qty):', 'restock(shop, "Cap", 10)',
               'Three labels. The first value is the dictionary that Meera calls `shop`: Dev\'s label `stock` goes on '
               'the same dictionary (section 3.9 shows what follows from that).',
               'Three values, three labels, in order. They come off when the job ends.')]
    for k, (h, call, note, cap) in enumerate(labels, 1):
        F.labels_fig(f'c03-labels-{k}.png', h, call, cap)
        md += fig(f'c03-labels-{k}.png', f"Dev's labels for {call}", f'`{call}`: {note}')
    md += explained('Formal and actual')
    md += ('Books and marking schemes use two pairs of words for the same two things. Both are correct in an answer.\n\n')
    md += table(['In the header', 'In the call'],
                [['parameter', 'argument'], ['formal parameter', 'actual parameter'],
                 ['formal argument', 'actual argument'], ['a **name**, waiting for a value', 'a **value** (or an '
                                                          'expression that gives one)']])
    q = ('def discount(amount, rate=10):\n    return amount * rate // 100\nprice = 1500\n'
         'print(discount(price, 20))\n')
    out = run(q).strip()
    md += ('**A 2-mark question.** Name the formal and the actual parameters in this program.\n\n' + lined(q) +
           f'\n**Answer.** Formal parameters (line 1): `amount` and `rate`. Actual parameters (line 4): `price` and '
           f'`20`. The program prints {out}: `amount` gets 1500, the value of `price`, and `rate` gets 20.\n')
    ok(out == '300')
    write('more-3-5-parameters-and-arguments.md', md)


if __name__ == '__main__':
    F.copy_print_figures()
    page_31()
    page_33()
    page_34()
    page_35()
    print('smallest figure text', min(F.SMALLEST), 'pt;', checks[0], 'checks passed')
