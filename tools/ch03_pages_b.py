"""Chapter 3 Functions, online pages for sections 3.6 to 3.8 (27 Dec 2026; online plan v1, O3-1 to O3-9 approved).
Run:  py -3.12 tools/ch03_pages_b.py   (from the repository folder). Every program is run, every number asserted."""
import re

import ch03_figures as F
from ch03_common import checks
from ch03_pagekit import (book_fig, flows_here, flow_in_fold, beyond, block, c, evals, explained, fig, head, know_more, lined, ok, run, screen_of, shown,
                          table, write)


def clean(v):
    """An error from eval() names '<string>, line 1': a student's screen does not."""
    return re.sub(r' \(<string>, line \d+\)$', '', v)


# ------------------------------------------------------------------ 3.6
def page_36():
    setup = 'def discount(amount, rate=10):\n    return amount * rate // 100\n'
    four = ['discount(1500)', 'discount(1500, 20)', 'discount(1500, rate=20)', 'discount(rate=20, amount=1500)',
            'discount()']
    res = evals(setup, four)
    ok([v for _, v in res[:4]] == ['150', '300', '300', '300'] and res[4][0] == 'error', res)
    rows = [[c('discount(1500)'), 'by place', 'default 10', res[0][1]],
            [c('discount(1500, 20)'), 'by place', 'by place: 20', res[1][1]],
            [c('discount(1500, rate=20)'), 'by place', 'by name: 20', res[2][1]],
            [c('discount(rate=20, amount=1500)'), 'by name', 'by name: 20', res[3][1]],
            [c('discount()'), 'nothing', 'default 10', c(res[4][1])]]
    spy = ('def discount(amount, rate=10):\n    print("amount =", amount, "| rate =", rate)\n'
           '    return amount * rate // 100\n' + ''.join(f'discount{x[8:]}\n' for x in four[:4]))
    sp, out = shown(spy, expect='\n'.join(['amount = 1500 | rate = 10'] + ['amount = 1500 | rate = 20'] * 3))

    dsetup = block('Two defaults').split('print(')[0]
    kw = [('delivery(800, fee=29)', 'only `fee` is named: `limit` keeps 999'),
          ('delivery(amt=800, limit=499)', 'all named; `fee` keeps 49'),
          ('delivery(fee=0, amt=500)', 'named, in any order'),
          ('delivery(amt=800, 29)', 'a positional argument after a keyword argument'),
          ('delivery(800, amt=800)', '800 went to `amt` by place, then `amt` was named again'),
          ('delivery(800, fees=29)', 'the header has no parameter `fees`'),
          ('delivery(limit=499)', '`amt` has no default and was not given')]
    kres = evals(dsetup, [x for x, _ in kw])
    ok([k for k, _ in kres] == ['value'] * 3 + ['error'] * 4, kres)
    ok([v for _, v in kres[:3]] == ['29', '0', '0'], kres)
    krows = [[c(call), 'works' if kind == 'value' else 'fails', c(v) if kind == 'value' else c(clean(v)), why]
             for (call, why), (kind, v) in zip(kw, kres)]

    bad, _ = shown(block('Default first'), error='SyntaxError')
    both, _ = shown('def area(length=10, width=5):\n    return length * width\nprint(area(), area(20), area(20, 3))\n',
                    expect='50 100 60')

    trap = ('# a list as a default value\ndef add_item(item, cart=[]):\n    cart.append(item)\n    return cart\n'
            'print(add_item("Cap"))\nprint(add_item("Belt"))\nprint(add_item("Socks", ["Shirt"]))\n'
            'print(add_item("Tie"))\n')
    t1, _ = shown(trap, expect="['Cap']\n['Cap', 'Belt']\n['Shirt', 'Socks']\n['Cap', 'Belt', 'Tie']")
    fix = ('# None as the default, and a new list made inside\ndef add_item(item, cart=None):\n    if cart is None:\n'
           '        cart = []\n    cart.append(item)\n    return cart\nprint(add_item("Cap"))\nprint(add_item("Belt"))\n'
           'print(add_item("Socks", ["Shirt"]))\nprint(add_item("Tie"))\n')
    t2, _ = shown(fix, expect="['Cap']\n['Belt']\n['Shirt', 'Socks']\n['Tie']")

    ex, _ = shown('def bill(amount, rate=10):  # amount: positional, rate: default\n    return amount - amount * rate // 100\n'
                  'print(bill(1500))      # rate takes its default\nprint(bill(1500, 20))  # 20 replaces it\n',
                  expect='1350\n1200')

    md = ('# Online for 3.6: default parameters\n\n*Chapter 3 · section 3.6. The book has defaults, keyword arguments '
          'and the rule that defaults come last; this page runs every call of the section, sorts the keyword calls that '
          'work from those that fail, shows the matching step by step, and the list default.*\n\n')
    md += explained('The four ways to call')
    md += ('The table of the book, with every call run by Python, for `def discount(amount, rate=10):`. The middle '
           'two columns say how each parameter got its value.\n\n')
    md += table(['Call', '`amount` gets its value', '`rate` gets its value', 'Python gives'], rows)
    md += 'A function that prints its parameters shows the same for the four calls that work:\n\n' + sp
    md += ('Three calls give `rate` the value 20, in three ways; the result is the same. The fifth call fails before the '
           'body runs: `amount` has no default, so a call must give it.\n\n')
    md += explained('Keyword arguments')
    md += ('A keyword argument names its parameter: `fee=29`. Three rules decide whether a call works: (1) every name '
           'must be a parameter of the header; (2) the positional arguments come first, the keyword arguments after '
           'them; (3) no parameter may get two values. For `def delivery(amt, limit=999, fee=49):`:\n\n')
    md += table(['Call', 'Result', 'Python gives', 'Why'], krows)
    md += ('The fourth call breaks rule 2, and Python finds it before the program runs, so it is a `SyntaxError`. The '
           'fifth breaks rule 3 and the sixth rule 1; the last one leaves out the parameter that has no default. These '
           'three are found only when the call runs: `TypeError`s.\n\n')
    md += explained('Why defaults come last')
    md += ('Python matches the arguments of a call in three steps: first the positional ones, **from the left**; then '
           'the keyword ones, by name; then every parameter still empty takes its default. For '
           '`delivery(800, fee=29)`:\n\n')
    md += table(['Step', 'Parameter', 'Gets', 'From'],
                [[1, '`amt`', '800', 'the first positional argument'],
                 [2, '`fee`', '29', 'the keyword argument `fee=29`'],
                 [3, '`limit`', '999', 'its default: nothing else gave it a value']], 'clll')
    md += ('Now imagine the header `def discount(rate=10, amount):`, with the default first, and the call '
           '`discount(1500)`. Step 1 gives the first positional argument to the **first** parameter: `rate` gets 1500. '
           'Step 3 then finds `amount` empty, with no default. Every call with one argument would fail this way, and '
           'the default could never be used. So Python refuses such a header at once:\n\n' + bad)
    md += ('When **every** parameter has a default, there is no problem, because no parameter can be left without a '
           'value:\n\n' + both)
    md += know_more('The list default',
                    'The Exam Byte of the book says a default is worked out **once**, when the `def` line runs, not at '
                    'each call. For a number that never matters. For a list it does: every call that leaves out `cart` '
                    'gets **the same list**, which keeps what earlier calls put in it.\n\n' + t1 +
                    'The second call printed `[\'Cap\', \'Belt\']`, not `[\'Belt\']`: the cap of the first call was '
                    'still in the shared list. The third call gave a list of its own, so it was not affected; the '
                    'fourth used the shared list again.\n\n**The fix:** make `None` the default, and make a new list '
                    'inside the body, on every call that needs one:\n\n' + t2)
    md += explained('Default or positional?')
    md += ('**Question.** What is the difference between default parameters and positional parameters? Give an example '
           'of a function header that uses both. [2] *(Based on: CBSE 2026)*\n\n'
           '**Answer.** A **positional** parameter has no value in the header; every call must give it an argument, '
           'which is matched to it by its position. A **default** parameter has a value in the header, which is used '
           'when the call gives no argument for it. In a header, the default parameters come after all the positional '
           'ones. Example: `def bill(amount, rate=10):` here `amount` is positional and `rate` is a default '
           'parameter.\n\n' + ex +
           '**How the marks are given.** The marking scheme gives 1 mark for one correct difference and 1 mark for a '
           'correct header that uses both kinds; one difference is enough. Write the example as a header with a '
           'comment that names which parameter is which, as above: the marks are for the header, and two calls that '
           'show the default at work make the answer certain.\n')
    md += flows_here('more-3-6-default-parameters.md')
    write('more-3-6-default-parameters.md', md)


# ------------------------------------------------------------------ 3.7
def page_37():
    md = head('Online for 3.7: returning values', 'section 3.7',
              'The book has the round trip, `None`, several values and the early `return`; this page draws three more '
              'round trips, writes one function both ways, and runs every way to get `None` and every unpacking error.')
    md += explained('The round trip')
    d1 = ['def discount(amount, rate=10):', '    return amount * rate // 100']
    d2 = ['def delivery(amount, free_above=999):', '    if amount > free_above:', '        return 0', '    return 49']
    d3 = {'line_total': ['def line_total(price, qty):', '    return price * qty'],
          'sale_price': ['def sale_price(amount):', '    saving = amount * 10 // 100', '    return amount - saving']}
    g = {}
    exec('\n'.join(d1 + d2 + d3['line_total'] + d3['sale_price']), g)
    v1, v2, v3a = g['discount'](2000, 20), g['delivery'](800), g['line_total'](749, 2)
    v3 = g['sale_price'](v3a)
    ok((v1, v2, v3a, v3) == (400, 49, 1498, 1349), (v1, v2, v3a, v3))
    F.trip_fig('c03-trip-1.png', {'discount': d1}, 'saving = discount(2000, 20)',
               [{'fn': 'discount', 'call': 'discount(2000, 20)', 'arg': '2000', 'result': v1,
                 'notes': ['amount = 2000, rate = 20', f'return sends 2000 × 20 // 100 = {v1} back']}])
    F.trip_fig('c03-trip-2.png', {'delivery': d2}, 'fee = delivery(800)',
               [{'fn': 'delivery', 'call': 'delivery(800)', 'arg': '800', 'result': v2,
                 'notes': ['amount = 800, free_above = 999', f'800 is not above 999: {v2} comes back']}])
    F.trip_fig('c03-trip-3.png', d3, 'bill = sale_price(line_total(749, 2))',
               [{'fn': 'line_total', 'call': 'line_total(749, 2)', 'arg': '749', 'result': v3a,
                 'notes': ['price = 749, qty = 2', f'return sends 749 × 2 = {v3a} back']},
                {'fn': 'sale_price', 'call': f'sale_price({v3a})', 'arg': str(v3a), 'result': v3,
                 'notes': [f'amount = {v3a}, saving = {v3a * 10 // 100}',
                           f'return sends {v3a} − {v3a * 10 // 100} = {v3} back']}])
    md += ('In each figure the call is boxed in orange. The value goes in, the body works, and the value that comes '
           'back **replaces the call** in the line. Only then does `=` store it.\n\n')
    md += fig('c03-trip-1.png', 'The round trip of discount(2000, 20)', f'Two arguments go in; {v1} comes back, and '
              f'the line becomes `saving = {v1}`.')
    md += fig('c03-trip-2.png', 'The round trip of delivery(800)', f'One argument; `free_above` keeps its default. '
              f'The `if` is false, so the last line returns {v2}.')
    md += fig('c03-trip-3.png', 'A call inside a call', f'The inner call runs first and is replaced by {v3a}; only '
              f'then can the outer call run. The line becomes `bill = {v3}`.')
    md += explained('`return` and `print()`')
    md += book_fig('c03-print-return-v11.png', 'A function that prints and a function that returns, called with the same values',
                   'In the book, section 3.7: the same call `(499, 2)`. `print()` sends 998 to the screen and `x` gets `None`; `return` sends 998 back to `x`, and nothing appears on the screen.')
    both = ('# the same job, written two ways\ndef total_r(price, qty):\n    return price * qty  # sends it back\n'
            'def total_p(price, qty):\n    print(price * qty)   # shows it, sends back None\na = total_r(499, 2)\n'
            'b = total_p(499, 2)\nprint("a =", a, "| b =", b)\nprint(total_r(299, 1) + 1)\nprint(total_p(299, 1) + 1)\n')
    bt, out = shown(both, error='TypeError')
    ok(out.startswith('998\na = 998 | b = None\n300\n299\nError on line 10:'), out)
    md += 'Both functions work out price × quantity. Only one of them gives the answer back.\n\n' + bt
    md += table(['', '`total_r()`: returns', '`total_p()`: prints'],
                [['Lines 6 and 7: the call', 'nothing on the screen; `a` gets 998', 'prints 998; `b` gets `None`'],
                 ['Line 8: the stored value', '998', '`None`'],
                 ['Lines 9 and 10: used in `+ 1`', '300', 'prints 299, then `TypeError`: `None + 1`']])
    md += ('So `total_p()` is useless inside a calculation. The rule of the book: a function returns its answer, and '
           'only a function whose job is to show something prints. A question that says "displays" asks for `print()`; '
           'one that says "returns" asks for `return`.\n\n')
    md += explained('`None`')
    nn = ('def no_return():\n    saving = 100        # no return at all\ndef bare_return():\n    return              # return with no value\n'
          'def only_if(n):\n    if n > 0:\n        return "positive"  # no return when n <= 0\nprint(no_return())\n'
          'print(bare_return())\nprint(only_if(5), only_if(-5))\nprint(print("Hi"))\ncart = ["Shirt"]\n'
          'cart = cart.append("Cap")\nprint(cart)\n')
    nb, _ = shown(nn, expect='None\nNone\npositive None\nHi\nNone\nNone')
    md += ('A call always gives something back. When there is nothing to give, it gives `None`. Five ways:\n\n' + nb)
    md += table(['Line', 'Why `None`'],
                [['8', 'the body ends without a `return`'], ['9', '`return` with no value'],
                 ['10', 'for −5 the `if` is false, and the body ends without reaching a `return`'],
                 ['11', '`print()` is a function too: it shows `Hi` and returns `None`, which the outer `print()` shows'],
                 ['13, 14', '`append()` changes the list and returns `None`; `cart =` then throws the list away']],
                'cl')
    md += ('The last one is a favourite bug: `cart = cart.append("Cap")` loses the whole cart. Write '
           '`cart.append("Cap")` alone. The same is true of `sort()`: `prices.sort()` sorts in place and returns '
           '`None`, while `sorted(prices)` returns a new list.\n\n')
    md += explained('Returning several values')
    bsrc = block('bill() returns three values').split('riya_cart =')[0]
    calls = ['bill(riya_cart)', 'type(bill(riya_cart))', 'bill(riya_cart)[0]', 'bill(riya_cart)[-1]',
             'len(bill(riya_cart))']
    br = evals(bsrc + 'riya_cart = [(499, 2), (1299, 1)]\n', calls)
    ok([v for _, v in br] == ['(2297, 229, 2068)', "<class 'tuple'>", '2297', '2068', '3'], br)
    md += ('The function `bill()` of the book returns three values, `subtotal, saving, subtotal - saving`: one tuple. '
           'Everything that works on a tuple works on its result:\n\n')
    md += table(['Expression', 'Python gives'], [[c(e), c(v)] for e, (_, v) in zip(calls, br)])
    un = [('subtotal, saving, pay = bill(riya_cart)', 'three names, three items'),
          ('subtotal, saving = bill(riya_cart)', 'two names for three items'),
          ('a, b, c, d = bill(riya_cart)', 'four names for three items'),
          ('result = bill(riya_cart)', 'one name: it gets the whole tuple')]
    urows = []
    for st, why in un:
        body, msg = screen_of(bsrc + 'riya_cart = [(499, 2), (1299, 1)]\n' + st + '\n')
        urows.append([c(st), c(msg) if msg else 'works', why])
    ok(urows[0][1] == 'works' and urows[3][1] == 'works' and 'too many values' in urows[1][1]
       and 'not enough values' in urows[2][1], urows)
    md += 'Unpacking needs as many names as there are items:\n\n' + table(['Statement', 'Python gives', ''], urows)
    mm, _ = shown('# the lowest and the highest price\ndef cheapest_and_costliest(prices):\n'
                  '    return min(prices), max(prices)\nlow, high = cheapest_and_costliest([799, 299, 1299, 499])\n'
                  'print("From", low, "to", high)\n', expect='From 299 to 1299')
    md += ('A common 2-mark shape: return two results at once and unpack them at the call.\n\n' + mm)
    md += ('With square brackets, `return [low, high]` would return a **list** of two items; it can be unpacked in the '
           'same way. Without brackets, the commas make a tuple.\n\n')
    md += explained('An early `return`')
    md += book_fig('c03-price-tags-v11.png', 'The price tags of first_costly(prices, 999)',
                   'In the book, section 3.7: the loop checks 299 and 499, returns 1299, and never looks at 1999.')
    good = ('# the position of the first item with this name, or -1\ndef position_of(items, wanted):\n'
            '    for i in range(len(items)):\n        if items[i] == wanted:\n            return i  # found: stop at once\n'
            '    return -1             # the loop ended: not there\ncart = ["Shirt", "Cap", "Belt", "Cap"]\n'
            'print(position_of(cart, "Cap"))\nprint(position_of(cart, "Socks"))\n')
    g1, _ = shown(good, expect='1\n-1')
    bad = ('# the same search, with the second return in the wrong place\ndef position_of(items, wanted):\n'
           '    for i in range(len(items)):\n        if items[i] == wanted:\n            return i\n        else:\n'
           '            return -1  # stops at the first item that is not wanted\ncart = ["Shirt", "Cap", "Belt", "Cap"]\n'
           'print(position_of(cart, "Cap"))\nprint(position_of(cart, "Shirt"))\n')
    g2, _ = shown(bad, expect='-1\n0')
    md += ('A `return` inside a loop ends the loop and the function together. That is exactly what a search needs: '
           'stop at the first match.\n\n' + g1)
    md += ('`"Cap"` is at positions 1 and 3; the function stops at 1, the first. For `"Socks"` the loop runs to the end, '
           'and only then does line 6 return −1. The `return -1` must be **after** the loop. Put it inside, in an '
           '`else`, and the function gives up at the first item that does not match:\n\n' + g2)
    md += ('The cap is in the cart, yet the answer is −1: the first item, `"Shirt"`, was not the cap, so the `else` '
           'returned at once, and the loop never reached position 1. This is the bug of question Q34 in the book. '
           'Rule: a "not found" `return` goes after the loop, never in an `else` inside it.\n\n')
    md += explained('The return statement, the 2-mark answer')
    ex, _ = shown('def line_total(price, qty):\n    return price * qty  # sends the product back\n'
                  'shirts = line_total(499, 2)  # the call is replaced by 998\nprint(shirts)\n', expect='998')
    md += ('**Question.** What does the `return` statement do in a function? Explain with the help of an example. [2] '
           '*(Based on: CBSE 2025)*\n\n**Answer.** The `return` statement ends the function and sends a value back to '
           'the statement that called it; the call is then replaced by that value, which can be stored, printed or '
           'used in a calculation. A function without `return` gives `None`.\n\n' + ex +
           '**How the marks are given.** 1 mark for the explanation and 1 mark for a correct example; a correct example '
           'that is fully explained earns both. Two points make the explanation complete: the value **goes back to the '
           'caller**, and the function **ends**. An example that only prints inside the function shows no `return` and '
           'earns nothing for the example.\n')
    md += flows_here('more-3-7-returning-values.md')
    write('more-3-7-returning-values.md', md)


# ------------------------------------------------------------------ 3.8
def page_38():
    md = head('Online for 3.8: scope, local and global', 'section 3.8',
              'The book has one scope figure, `global` and the `UnboundLocalError`; this page draws the scopes of every '
              'program of the section, tries six bodies that read or change a global name, and goes on to LEGB and '
              'closures.')
    md += explained('Scopes')
    md += book_fig('c03-scope-time-v11.png', 'The same name before, during and after the call',
                   'In the book, section 3.8: the local `rate` of `festival_sale()` is made by the call and gone when the call ends; the global `rate` stays 10.')
    md += ('For each program of the section: the program at the left; at the right the outer scope with the global '
           'names (their values when the program ends), and one box for each call with its local names (their values '
           'when the call ended).\n\n')
    progs = [('A local name', 'c03-scope-local.png'), ('Reading a global', 'c03-scope-reading.png'),
             ('Same name, two variables', 'c03-scope-same.png'), ('global', 'c03-scope-global.png'),
             ('UnboundLocalError', 'c03-scope-unbound.png')]
    notes = {}
    for label, png in progs:
        src = block(label)
        name, calls, glb, err = F.scope_fig(png, src)
        notes[label] = (calls, glb, err)
    calls, glb, err = notes['A local name']
    ok(calls == [('discount', {'amount': '1500', 'saving': '150'})] and err.startswith('NameError'), notes['A local name'])
    md += f'### {progs[0][0]}\n\n' + fig(progs[0][1], 'Scopes of A local name', '`saving` lives only in the scope of '
                                         'the call; when line 6 asks for it, it is gone: `NameError`.')
    calls, glb, err = notes['Reading a global']
    ok([loc for _, loc in calls] == [{'amount': '1500'}, {'amount': '1500'}] and glb['rate'] == '20')
    md += f'### {progs[1][0]}\n\n' + fig(progs[1][1], 'Scopes of Reading a global', 'Two calls, two scopes, each with '
                                         'its own `amount`. Neither has a `rate`: both read the global one, 10 at the '
                                         'first call and 20 at the second.')
    calls, glb, err = notes['Same name, two variables']
    ok(calls == [('festival_sale', {'rate': '30'})] and glb['rate'] == '10')
    md += f'### {progs[2][0]}\n\n' + fig(progs[2][1], 'Scopes of Same name, two variables', 'Two `rate`s: the local one '
                                         '(30) in the scope of the call, the global one (10) outside, untouched.')
    calls, glb, err = notes['global']
    ok(calls == [('festival_sale', {})] and glb['rate'] == '30')
    md += f'### {progs[3][0]}\n\n' + fig(progs[3][1], 'Scopes of global', 'With `global rate`, the function has no '
                                         'local names: its `rate` is the outer one, which becomes 30.')
    calls, glb, err = notes['UnboundLocalError']
    ok(calls == [('add_visit', {'count': None})] and err.startswith('UnboundLocalError'))
    md += f'### {progs[4][0]}\n\n' + fig(progs[4][1], 'Scopes of UnboundLocalError', 'The scope of the call has a local '
                                         '`count` with no value yet; the right side of line 3 needs it, and the call '
                                         'fails.')
    md += explained('`UnboundLocalError`, step by step')
    bodies = [('    print(count)', 'reads only'),
              ('    count = 5', 'assigns only'),
              ('    count = count + 1', 'reads, then assigns'),
              ('    count += 1', 'the same, written short'),
              ('    print(count)\n    count = 5', 'reads in line 3, assigns only in line 4'),
              ('    global count\n    count = count + 1', 'says `global` first')]
    rows = []
    for body, kind in bodies:
        src = f'count = 0\ndef add_visit():\n{body}\nadd_visit()\nprint("after the call:", count)\n'
        scr, msg = screen_of(src)
        rows.append(['<br>'.join(c(x.strip()) for x in body.split('\n')), kind,
                     scr.replace('\n', '<br>') if not msg else c(msg.split(':')[0]) + ' in line 3'])
    ok(rows[0][2] == '0<br>after the call: 0' and rows[1][2] == 'after the call: 0', rows)
    ok(all('UnboundLocalError' in rows[k][2] for k in (2, 3, 4)) and rows[5][2] == 'after the call: 1', rows)
    md += ('Each row is the body of `add_visit()` in the program `count = 0`, `def add_visit(): …`, `add_visit()`, '
           '`print("after the call:", count)`, run by Python.\n\n')
    md += table(['The body', 'What it does with `count`', 'The screen'], rows)
    md += ('Row 5 is the proof that Python decides **before** the call. Its line 3 only reads `count`, exactly like row '
           '1, and yet it fails. The reason is line 4: when Python reads the `def`, it sees that the body assigns to '
           '`count` somewhere, and so `count` is local in **the whole body**, even in the lines above the assignment. '
           'When line 3 runs, that local `count` has no value yet. Rows 3 and 4 fail for the same reason in one line: '
           'the right side, `count + 1`, is worked out before `=` stores anything. Only `global count` (row 6) tells '
           'Python that the name is the outer one.\n\n')
    md += explained('`global`, and why it is used rarely')
    gv, _ = shown('# a visit counter with global\nvisits = 0\ndef add_visit():\n    global visits\n'
                  '    visits = visits + 1\nadd_visit()\nadd_visit()\nprint(visits)\n', expect='2')
    rv, _ = shown('# the same counter: the value goes in and comes back\ndef add_visit(visits):\n    return visits + 1\n'
                  'visits = 0\nvisits = add_visit(visits)\nvisits = add_visit(visits)\nprint(visits)\n', expect='2')
    md += 'Both programs count two visits.\n\n' + gv + rv
    md += ('The first `add_visit()` works only in a program that has a global `visits`, and it changes that name '
           'without the caller saying so: to know what any line of the program does to `visits`, you must read every '
           'function. The second takes the value in and hands the new one back; the caller can see in line 5 that '
           '`visits` changes, and the function can be tested alone: `add_visit(41)` must be 42. That is why programs '
           'use `global` rarely. Papers still ask about it, so know what it does, and use `return` in your own '
           'programs.\n\n')
    legb, _ = shown('rate = 10                       # G: the global scope\ndef checkout():\n'
                    '    rate = 20                   # E: the enclosing function\n    def coupon():\n'
                    '        print(rate, len("Cap"))  # rate from E, len from B\n    coupon()\ncheckout()\n'
                    'print(rate)\n', expect='20 3\n10')
    legb2, _ = shown('rate = 10\ndef checkout():\n    rate = 20\n    def coupon():\n        rate = 30               # L: local to coupon()\n'
                     '        print(rate)\n    coupon()\ncheckout()\n', expect='30')
    md += know_more('LEGB',
                    'When a function uses a name, Python looks for it in four places, in this order, and takes the '
                    'first it finds: **L**ocal (the function\'s own names), **E**nclosing (the names of a function '
                    'around it, when one function is written inside another), **G**lobal (the program\'s names), '
                    '**B**uilt-in (`len`, `print`).\n\n' + legb +
                    '`coupon()` has no `rate` of its own, so Python looks in the function around it, `checkout()`, and '
                    'finds 20. It has no `len` either, and nobody around it has one, so it finds the built-in. The '
                    'global `rate` is still 10. Give `coupon()` its own `rate`, and **L** wins:\n\n' + legb2 +
                    'The syllabus asks only for local and global scope; the four letters explain why a local name hides '
                    'a global name of the same spelling.')
    ns, out = shown('# the names of a program\nrate = 10\ndef discount(amount):\n    saving = amount * rate // 100\n'
                    '    print("inside:", sorted(locals()))\n    return saving\ndiscount(1500)\n'
                    'print("outside:", sorted(n for n in globals() if not n.startswith("__")))\n',
                    expect="inside: ['amount', 'saving']\noutside: ['discount', 'rate']")
    cl, _ = shown('# a function that makes functions\ndef make_discount(rate):\n    def discount(amount):\n'
                  '        return amount * rate // 100  # rate: from the enclosing call\n    return discount\n'
                  'festival = make_discount(30)\nusual = make_discount(10)\nprint(festival(1500), usual(1500))\n',
                  expect='450 150')
    nl, _ = shown('# nonlocal: an inner function changes a name of the enclosing one\ndef make_counter():\n'
                  '    count = 0\n    def add_visit():\n        nonlocal count\n        count = count + 1\n'
                  '        return count\n    return add_visit\nshop_visits = make_counter()\nshop_visits()\n'
                  'print(shop_visits())\n', expect='2')
    md += beyond('Namespaces, nested functions and closures',
                 'A **namespace** is the table of names Python keeps for one scope. `locals()` and `globals()` show '
                 'them; here, the names starting with `__` that Python adds for itself are left out.\n\n' + ns +
                 'A function may be written **inside** another, and an outer function may even **return** the inner '
                 'one. The inner function keeps the names of the call that made it, even after that call has ended: '
                 'such a function is a **closure**.\n\n' + cl +
                 '`festival` and `usual` are two functions made by two calls; each remembers its own `rate`. The '
                 'statement `nonlocal` is to the enclosing scope what `global` is to the global one:\n\n' + nl +
                 'None of this is in the CBSE syllabus. It is the way Python\'s own tools, such as decorators, are '
                 'built, and you will meet it in college.')
    write('more-3-8-scope.md', md)


if __name__ == '__main__':
    page_36()
    page_37()
    page_38()
    print('smallest figure text', min(F.SMALLEST), 'pt;', checks[0], 'checks passed')
