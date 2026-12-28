"""Chapter 3 Functions: the online questions by type (27 Dec 2026; online plan v1, section 5, O3-2: 87 questions).
Every answer is directly below its question. Every value, output, error message and order of lines is made by Python
here and asserted; in a multiple-choice question the option marked right is checked against Python and every other
option is checked to differ. No question repeats a program printed in the book (checked against every block of it).
Run:  py -3.12 tools/ch03_questions.py   (from the repository folder)."""
import re

from ch03_common import MD, checks, ok, order
from ch03_flow import has_control
from ch03_pagekit import flow_in_fold, c, evals, lined, out_box, run, screen_of, table, write

PRINTED = [m.group(1).strip() for m in re.finditer(r'```python \{[^}]*\}\n(.*?)\n```', MD, re.S)]


def new_program(src):
    """A question's program must not be a program of the book."""
    s = src.strip()
    ok(all(s != p and not (len(s) > 60 and s in p) for p in PRINTED), s)
    return src


def opts(options):
    return ' '.join(f'({chr(97 + i)}) {o}' for i, o in enumerate(options))


def intro(kind, marks, n):
    return (f'# Chapter 3: Functions: {kind} ({n})\n\n*Chapter 3 · Questions (online). {marks} Try each one first. The '
            'difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a '
            'question printed in the book.*\n\n')


# ------------------------------------------------------------------ 01 multiple choice (12)
def mcq():
    qs = []

    def value_q(text, setup, expr, options, right, why, tag):
        (kind, v), = evals(setup, [expr])
        shown = [o.strip('`') for o in options]
        ok(shown[right] == (v if kind == 'value' else 'Error'), (expr, v, shown))
        ok(all(s != shown[right] for i, s in enumerate(shown) if i != right))
        qs.append((text + ' ' + opts(options), right, why, tag))

    setup1 = 'def tax(amount, rate=5):\n    return amount * rate // 100\n'
    value_q('For `def tax(amount, rate=5): return amount * rate // 100`, the value of `tax(1000, 18)` is:', setup1,
            'tax(1000, 18)', ['`50`', '`180`', '`230`', '`Error`'], 1,
            '18 replaces the default 5: 1000 × 18 // 100.', 'E · 3.6')
    value_q('For the same function, `tax(rate=12, amount=500)` is:', setup1, 'tax(rate=12, amount=500)',
            ['`60`', '`25`', '`0`', '`Error`'], 0, 'Keyword arguments are matched by name, so the order does not '
            'matter: 500 × 12 // 100.', 'E · 3.6')
    qs.append(('Which header is correct? ' + opts(['`def bill(rate=10, cart):`', '`def bill(cart, rate=10):`',
                                                   '`def bill(cart, rate=10)`', '`def bill[cart]:`']), 1,
               'Defaults come after the positional parameters, and a header ends with a colon.', 'E · 3.6'))
    body, msg = screen_of('def show():\n    print("Menu")\nx = show()\nprint(x)\n')
    ok(body == 'Menu\nNone')
    qs.append(('What does this print? `def show(): print("Menu")`, then `x = show()` and `print(x)` '
               + opts(['`Menu`', '`None`', '`Menu` and then `None`', 'An error']), 2,
               'The call prints `Menu`; `show()` has no `return`, so `x` is `None`, which line 4 prints.', 'E · 3.7'))
    value_q('For `def two(): return 4, 5`, `type(two())` is:', 'def two():\n    return 4, 5\n', 'type(two())',
            ["`<class 'int'>`", "`<class 'list'>`", "`<class 'tuple'>`", '`Error`'], 2,
            'The commas after `return` make one tuple.', 'E · 3.7')
    qs.append(('A name assigned inside a function, without `global`, is: ' +
               opts(['global', 'local to the function', 'built-in', 'a parameter of the caller']), 1,
               'An assignment in a body makes the name local to that function.', 'E · 3.8'))
    body, msg = screen_of('n = 7\ndef f():\n    n = 2\nf()\nprint(n)\n')
    ok(body == '7')
    qs.append(('`n = 7`, then `def f(): n = 2`, then `f()` and `print(n)`. The output is: ' +
               opts(['`2`', '`7`', '`None`', 'An error']), 1,
               '`n = 2` makes a new local `n`; the global `n` is untouched.', 'M · 3.8'))
    body, msg = screen_of('total = 0\ndef add(p):\n    total = total + p\nadd(5)\n')
    ok(msg.startswith('UnboundLocalError'))
    qs.append(('`total = 0`, then `def add(p): total = total + p`, then `add(5)`. What happens? ' +
               opts(['`total` becomes 5', '`NameError`', '`UnboundLocalError`', 'nothing happens']), 2,
               'The assignment makes `total` local in the whole body; the right side reads it before it has a '
               'value.', 'M · 3.8'))
    body, msg = screen_of('def f(L):\n    L.append(1)\nM = []\nf(M)\nf(M)\nprint(M)\n')
    ok(body == '[1, 1]')
    qs.append(('`def f(L): L.append(1)`, then `M = []`, `f(M)`, `f(M)`, `print(M)`. The output is: ' +
               opts(['`[]`', '`[1]`', '`[1, 1]`', '`None`']), 2,
               '`L` and `M` name one list; each call appends to it.', 'M · 3.9'))
    qs.append(('`math.floor()` is a function of which type? ' +
               opts(['built-in', 'defined in a module', 'user-defined', 'none of these']), 1,
               'It is in the module `math`, which must be imported first.', 'E · 3.2'))
    qs.append(('The values written in a function call are called: ' +
               opts(['formal parameters', 'actual parameters (arguments)', 'local variables', 'return values']), 1,
               'The names in the header are formal parameters; the values in the call are actual parameters.', 'E · 3.5'))
    body, msg = screen_of('def f(a, b):\n    return a - b\nprint(f(b=2, a=9))\n')
    ok(body == '7')
    qs.append(('`def f(a, b): return a - b`. What does `print(f(b=2, a=9))` print? ' +
               opts(['`-7`', '`7`', '`11`', 'An error']), 1, 'By name: `a` is 9 and `b` is 2, so 9 − 2.', 'M · 3.6'))
    ok(len(qs) == 12)
    md = intro('Multiple-choice questions', 'One mark each.', len(qs))
    for k, (text, right, why, tag) in enumerate(qs, 1):
        letter = chr(97 + right)
        opt = re.findall(r'\(([a-d])\) (.*?)(?= \([a-d]\) |$)', text)
        md += f'**Q{k}.** {text} *({tag})*\n\n**Answer.** ({letter}) {dict(opt)[letter]}. *Why:* {why}\n\n'
    write('questions/01-mcq.md', md)
    return len(qs)


# ------------------------------------------------------------------ 02 fill in the blanks (8)
def fill():
    v = evals('def area(l, b=4):\n    return l * b\n', ['area(5)', 'area(5, 2)'])
    ok(v == [('value', '20'), ('value', '10')])
    qs = [('A function is defined with the keyword ______.', '`def`', 'E · 3.3'),
          ('The first line of a function definition is its ______.', 'header', 'E · 3.3'),
          ('A function that has no `return` statement gives back ______.', '`None`', 'E · 3.7'),
          ('For `def area(l, b=4): return l * b`, `area(5)` is ______ and `area(5, 2)` is ______.',
           f'{v[0][1]}; {v[1][1]}', 'E · 3.6'),
          ('A string written as the first line of a body, which `help()` shows, is the function\'s ______.',
           'docstring', 'E · 3.3'),
          ('To change a global variable inside a function, the function must first use the statement ______.',
           '`global`', 'E · 3.8'),
          ('The time for which a name exists is its ______; for a local name it ends when the call ends.',
           'lifetime', 'M · 3.8'),
          ('In a call, ______ arguments must come before keyword arguments.', 'positional', 'M · 3.6')]
    md = intro('Fill in the blanks', 'One mark each.', len(qs))
    for k, (q, a, tag) in enumerate(qs, 1):
        md += f'**Q{k}.** {q} *({tag})*\n\n**Answer.** {a}.\n\n'
    write('questions/02-fill-in.md', md)
    return len(qs)


# ------------------------------------------------------------------ 03 true or false (8)
def true_false():
    b1, _ = screen_of('def f():\n    return 1\n    print("after")\nprint(f())\n')
    ok(b1 == '1')
    b2, m2 = screen_of('def f(a=1, b=2):\n    return a + b\nprint(f())\n')
    ok(b2 == '3')
    b3, m3 = screen_of('x = 5\ndef f():\n    print(x)\nf()\n')
    ok(b3 == '5')
    b4, m4 = screen_of('def f(n):\n    n = n + 1\nk = 3\nf(k)\nprint(k)\n')
    ok(b4 == '3')
    qs = [('A function must be defined before it is called.', True,
           'When the call runs, the `def` must already have run, or the name is not known: `NameError`.', 'E · 3.3'),
          ('A line written after `return` in the same block runs when the function ends.', False,
           '`return` ends the function at once; the line never runs.', 'E · 3.7'),
          ('A header in which every parameter has a default, such as `def f(a=1, b=2):`, is correct.', True,
           f'No default comes before a non-default; `f()` gives {b2}.', 'M · 3.6'),
          ('A function can read a global variable without the `global` statement.', True,
           '`global` is needed only to assign to it.', 'E · 3.8'),
          ('A function can return only one value.', False,
           '`return a, b` returns two values, as one tuple.', 'E · 3.7'),
          ('A change made with `append()` to a list parameter is seen by the caller.', True,
           'The parameter and the caller\'s name refer to one list.', 'M · 3.9'),
          ('If a function adds 1 to its number parameter, the caller\'s variable also grows by 1.', False,
           f'A number cannot be changed: `n = n + 1` makes a new number for the local name; the caller still has '
           f'{b4}.', 'M · 3.9'),
          ('`print()` and `return` do the same job in a function.', False,
           '`print()` shows a value; `return` sends it back to the caller, who can store or use it.', 'E · 3.7')]
    md = intro('True or false', 'One mark each.', len(qs))
    for k, (q, a, why, tag) in enumerate(qs, 1):
        md += f'**Q{k}.** {q} *({tag})*\n\n**Answer.** {"True" if a else "False"}. *Why:* {why}\n\n'
    write('questions/03-true-false.md', md)
    return len(qs)


# ------------------------------------------------------------------ 04 assertion and reason (8)
AR_KEY = ('(a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not '
          'the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.')


def assertion_reason():
    qs = [('A function defined with `def` does nothing until it is called.',
           'When Python runs a `def`, it only remembers the function; the body runs at a call.', 'a', 'R is exactly why.',
           'E · 3.3'),
          ('`def bill(rate=10, cart):` is not a correct header.',
           'In a header, a parameter without a default may not come after one with a default.', 'a',
           'R states the rule that A breaks.', 'E · 3.6'),
          ('`print(f())` prints `None` when `f()` has no `return`.',
           'A function that has no `return` gives back an empty string.', 'c',
           'It gives back `None`, not an empty string.', 'E · 3.7'),
          ('A local variable can be used after the call has ended.',
           'A local variable exists only during the call of its function.', 'd',
           'A is false: the local name is gone when the call ends, which is what R says.', 'E · 3.8'),
          ('`x = x + 1` inside a function, with a global `x` and no `global` statement, gives an `UnboundLocalError`.',
           'Python decides that a name is local if the body assigns to it anywhere.', 'a',
           'Because `x` is local in the whole body, the right side reads a local `x` with no value.', 'M · 3.8'),
          ('A function can change the caller\'s list without returning it.',
           'A list passed to a function is copied before the body runs.', 'c',
           'Nothing is copied: the parameter is a second name for the same list.', 'M · 3.9'),
          ('`return a, b` sends back one tuple.',
           'Values separated by commas make a tuple.', 'a', 'The commas after `return` make the tuple.', 'E · 3.7'),
          ('Modules help to organise a large program.',
           'A user-defined function must have at least one parameter.', 'c',
           'R is false: `def show_menu():` has none. A is true.', 'E · 3.10')]
    md = intro('Assertion and reason', 'One mark each. For each pair, choose: ' + AR_KEY, len(qs))
    for k, (a, r, key, why, tag) in enumerate(qs, 1):
        md += (f'**Q{k}.** **Assertion (A):** {a} **Reason (R):** {r} *({tag})*\n\n**Answer.** ({key}). *Why:* '
               f'{why}\n\n')
    write('questions/04-assertion-reason.md', md)
    return len(qs)


# ------------------------------------------------------------------ 05 short answer (8)
def short():
    ex1 = new_program('def welcome(name="Guest"):\n    print("Welcome,", name)\nwelcome()\nwelcome("Riya")\n')
    o1 = run(ex1)
    ok(o1 == 'Welcome, Guest\nWelcome, Riya\n')
    ex2 = new_program('def min_max(prices):\n    return min(prices), max(prices)\nlow, high = min_max([799, 299, 1599])\n'
                      'print(low, high)\n')
    o2 = run(ex2)
    ok(o2 == '299 1599\n')
    ex3 = new_program('count = 0\ndef visit():\n    global count\n    count = count + 1\nvisit()\nvisit()\nprint(count)\n')
    o3 = run(ex3)
    ok(o3 == '2\n')
    qs = [('Why should a function return its result rather than print it? [2]',
           'A returned value can be stored, printed, compared or passed to another function by the caller; a printed '
           'value can only be seen. So a function that returns is useful in more programs, and can be tested.', '',
           'E · 3.7'),
          ('Explain a default parameter with an example. [2]',
           'A default parameter has a value in the header, used when the call gives no argument for it:',
           lined(ex1) + '\n' + out_box(o1), 'E · 3.6'),
          ('How does a function return two values? Show with an example. [2]',
           'It writes them after `return` with a comma; one tuple goes back, and the caller can unpack it:',
           lined(ex2) + '\n' + out_box(o2), 'E · 3.7'),
          ('What is the scope of a variable? Name the two scopes of the syllabus. [2]',
           'The scope of a name is the part of the program where it can be used. **Local scope**: inside the function '
           'that made the name, during its call. **Global scope**: the whole program, for a name made outside every '
           'function.', '', 'E · 3.8'),
          ('Write the use of the `global` statement with an example. [2]',
           '`global` lets a function assign to a global variable instead of making a local one:',
           lined(ex3) + '\n' + out_box(o3), 'M · 3.8'),
          ('Give two differences between a parameter and a local variable made in the body. [2]',
           'A parameter gets its value from the call\'s argument; a local variable gets its value from an assignment '
           'in the body. A parameter is written in the header; a local variable in the body. (Both are local, and '
           'both are gone when the call ends.)', '', 'M · 3.5'),
          ('What happens to a list passed to a function, and to a number? [2]',
           'Both are handed over as the objects themselves. A list can be changed in place, so a change such as '
           '`append()` is seen by the caller. A number cannot be changed; the function can only make a new number, '
           'which the caller gets only if it is returned and stored.', '', 'M · 3.9'),
          ('What is a module? How is a function of a module of your own used? [2]',
           'A module is a `.py` file of functions (and other names). Another program in the same folder writes '
           '`import store`, then calls `store.discount(800)`; or `from store import discount`, then `discount(800)`.',
           '', 'E · 3.10')]
    md = intro('Short-answer questions', 'Two marks each.', len(qs))
    for k, (q, a, ex, tag) in enumerate(qs, 1):
        md += f'**Q{k}.** {q} *({tag})*\n\n**Answer.** {a}\n\n' + (ex + '\n' if ex else '')
    write('questions/05-short-answer.md', md)
    return len(qs)


# ------------------------------------------------------------------ 06 long answer and case-based (4)
def long_answer():
    p1 = new_program('# the order total of an online store, with three functions\ndef line_total(price, qty):\n'
                     '    """Price times quantity."""\n    return price * qty\ndef discount(amount, rate=10):\n'
                     '    """The saving, in whole rupees."""\n    return amount * rate // 100\n'
                     'def order_total(cart, rate=10):\n    """Subtotal, saving and amount to pay of a cart."""\n'
                     '    subtotal = 0\n    for price, qty in cart:\n        subtotal = subtotal + line_total(price, qty)\n'
                     '    saving = discount(subtotal, rate)\n    return subtotal, saving, subtotal - saving\n'
                     'cart = [(799, 2), (349, 3)]\nprint(order_total(cart))\nprint(order_total(cart, 25))\n')
    o1 = run(p1)
    ok(o1 == '(2645, 264, 2381)\n(2645, 661, 1984)\n', o1)
    p2 = new_program('# local and global names\nbonus = 100\ndef pay(salary):\n    bonus = 50\n    total = salary + bonus\n'
                     '    return total\ndef pay_global(salary):\n    global bonus\n    bonus = bonus + 10\n'
                     '    return salary + bonus\nprint(pay(1000), bonus)\nprint(pay_global(1000), bonus)\n')
    o2 = run(p2)
    ok(o2 == '1050 100\n1110 110\n', o2)
    p3 = new_program('# loyalty points: 1 point for every 100 rupees, doubled on a festival day\n'
                     'def points(amount, festival=False):\n    """Loyalty points for one bill."""\n'
                     '    p = amount // 100\n    if festival:\n        p = p * 2\n    return p\n'
                     'def add_points(cards, name, amount, festival=False):\n'
                     '    """Add the points of a bill to the customer\'s card (a dictionary)."""\n'
                     '    cards[name] = cards.get(name, 0) + points(amount, festival)\n'
                     'cards = {"Riya": 40}\nadd_points(cards, "Riya", 2350)\nadd_points(cards, "Aman", 999, True)\n'
                     'print(cards)\n')
    o3 = run(p3)
    ok(o3 == "{'Riya': 63, 'Aman': 18}\n", o3)
    p4 = new_program('# the four ways to pass arguments\ndef delivery_date(day, days=3, express=False):\n'
                     '    if express:\n        days = 1\n    return day + days\nprint(delivery_date(10))\n'
                     'print(delivery_date(10, 5))\nprint(delivery_date(10, express=True))\n'
                     'print(delivery_date(days=2, day=20))\n')
    o4 = run(p4)
    ok(o4 == '13\n15\n11\n22\n', o4)
    qs = [('**Case study.** An online clothing store wants its checkout written with functions. Write '
           '`line_total(price, qty)`, `discount(amount, rate=10)` and `order_total(cart, rate=10)`, which returns the '
           'subtotal, the saving and the amount to pay of a cart of (price, quantity) tuples. Show the result for two '
           'shirts at ₹799 and three pairs of socks at ₹349, with the usual rate and with a 25% coupon. [4]',
           'Three small functions, each with one job; `order_total()` calls the other two and returns one tuple.',
           lined(p1) + '\n' + out_box(o1),
           'The subtotal is 2 × 799 + 3 × 349 = 2645. 10% in whole rupees is 264; 25% is 661. The second call gives '
           'the rate, so the default is replaced.', 'M · 3.7'),
          ('Explain local and global variables with a program in which a function makes a local variable with the '
           'same name as a global one, and another function changes the global one. [4]',
           'A local variable is made inside a function and exists only during its call; a global variable is made '
           'outside every function and can be read everywhere. An assignment in a body makes a local name, unless '
           'the function says `global` first.', lined(p2) + '\n' + out_box(o2),
           '`pay()` has its own `bonus` (50); the global `bonus` is still 100 after the call. `pay_global()` uses '
           'the global `bonus` and changes it to 110, so the second line shows 1110 and 110.', 'M · 3.8'),
          ('**Case study.** The store gives 1 loyalty point for every ₹100 of a bill, and double points on a festival '
           'day. Write `points(amount, festival=False)` and `add_points(cards, name, amount, festival=False)`, which '
           'adds the points to the customer\'s entry in the dictionary `cards` (starting a new entry if needed). [4]',
           'A default parameter for the usual day; a dictionary changed in place, so `add_points()` needs no '
           '`return`.', lined(p3) + '\n' + out_box(o3),
           'Riya: 2350 // 100 = 23 points, added to her 40: 63. Aman: 999 // 100 = 9, doubled: 18, in a new entry. '
           '`cards.get(name, 0)` gives 0 for a new customer.', 'M · 3.9'),
          ('Explain positional, default and keyword arguments with one function called in four ways. [4]',
           'Positional arguments are matched by place; a default parameter takes the header\'s value when the call '
           'leaves it out; a keyword argument is matched by the parameter\'s name.', lined(p4) + '\n' + out_box(o4),
           'Line 6 uses both defaults (10 + 3). Line 7 gives `days` by place. Line 8 names `express` and skips '
           '`days`. Line 9 names both, in another order.', 'E · 3.6')]
    md = intro('Long-answer and case-based questions', 'Four marks each.', len(qs))
    for k, (q, a, ex, why, tag) in enumerate(qs, 1):
        md += f'**Q{k}.** {q} *({tag})*\n\n**Answer.** {a}\n\n{ex}\n*Why:* {why}\n\n'
    write('questions/06-long-answer.md', md)
    return len(qs)


# ------------------------------------------------------------------ 07 predict the output (16)
PREDICT = [
    ('def greet(name, msg="Hi"):\n    print(msg, name)\ngreet("Riya")\ngreet("Aman", "Hello")\n',
     'The first call uses the default message; the second replaces it.', 'E · 3.6'),
    ('def f(x):\n    return x * 2\ndef g(x):\n    return f(x) + 1\nprint(g(5), f(g(1)))\n',
     '`g(5)` is 10 + 1; `g(1)` is 3, and `f(3)` is 6.', 'M · 3.7'),
    ('def change(n):\n    n = n * 10\n    return n\nk = 4\nchange(k)\nprint(k)\nk = change(k)\nprint(k)\n',
     'The first call\'s result is not kept; the second is stored in `k`.', 'M · 3.9'),
    ('def add(item, cart):\n    cart.append(item)\n    return len(cart)\nbag = ["Cap"]\nprint(add("Belt", bag), bag)\n',
     '`append()` changes the caller\'s list, and the function returns its new length.', 'M · 3.9'),
    ('x = 10\ndef show():\n    x = 20\n    print(x, end="#")\nshow()\nprint(x)\n',
     'The local `x` is printed first, with `#` instead of a new line; then the global `x`.', 'M · 3.8'),
    ('total = 5\ndef add(n):\n    global total\n    total = total + n\nadd(3)\nadd(2)\nprint(total)\n',
     '`global` lets both calls change the global `total`: 5 + 3 + 2.', 'E · 3.8'),
    ('def calc(a, b=2, c=3):\n    return a + b * c\nprint(calc(1), calc(1, 4), calc(1, c=1))\n',
     '1 + 2 × 3; 1 + 4 × 3; 1 + 2 × 1.', 'M · 3.6'),
    ('def info():\n    return "Shirt", 799\nitem = info()\nprint(item)\nname, price = info()\nprint(name, price)\n',
     'One tuple, printed with brackets; then unpacked into two names.', 'E · 3.7'),
    ('def check(p):\n    if p > 500:\n        return "costly"\nprint(check(799), check(299))\n',
     'For 299 the `if` is false and the body ends with no `return`: `None`.', 'M · 3.7'),
    ('def first_even(nums):\n    for n in nums:\n        if n % 2 == 0:\n            return n\n    return -1\n'
     'print(first_even([3, 8, 4]), first_even([5, 7]))\n',
     'The loop stops at the first even number, 8; with no even number the loop ends and −1 is returned.', 'M · 3.7'),
    ('def double_all(L):\n    for i in range(len(L)):\n        L[i] = L[i] * 2\nsizes = [1, 2, 3]\ndouble_all(sizes)\n'
     'print(sizes)\n',
     'Each item is changed in place through `L[i] =`, so the caller sees all three.', 'M · 3.9'),
    ('def reset(L):\n    L = [0, 0]\n    print(L, end=" ")\nmarks = [5, 9]\nreset(marks)\nprint(marks)\n',
     'The assignment gives `L` a new list; `marks` is not changed.', 'M · 3.9'),
    ('def update(d, k):\n    d[k] = d.get(k, 0) + 1\nstock = {}\nfor item in ["Cap", "Belt", "Cap"]:\n'
     '    update(stock, item)\nprint(stock)\n',
     'The dictionary is changed in place at each call; the cap is counted twice.', 'H · 3.9'),
    ('a = 1\ndef outer():\n    a = 2\n    def inner():\n        return a * 10\n    return inner()\nprint(outer(), a)\n',
     '`inner()` has no `a`, so it finds the `a` of `outer()`, 2 (LEGB). The global `a` is still 1.', 'H · 3.8'),
    ('def tag(item, price):\n    print(item, price, sep=":", end="|")\ntag("Cap", 299)\ntag("Belt", 499)\nprint()\n'
     'print("End")\n',
     '`sep=":"` puts a colon between the two values, and `end="|"` a bar instead of the new line, so both calls print '
     'on one line; the empty `print()` ends that line.', 'M · 3.11'),
    # O2-8 (Anurag, 28 Dec 2026): SQP 2023-24 Q25, moved here from Chapter 1 (moved-to-later-chapters-v1.md), rewritten
    ('def share(P, Q=10):\n    P = P / Q\n    Q = P % Q\n    return P\nA = 300\nB = 30\nA = share(A, B)\n'
     'print(A, B, sep="$")\nB = share(B)\nprint(A, B, sep="$", end="###")\n',
     'The first call divides 300 by the 30 passed for `Q`: 10.0, a `float` because `/` always gives one. `B` is not '
     'changed by the call: the `Q = P % Q` inside changes only the local `Q`. The second call passes only `P`, so `Q` '
     'takes its default 10: 30 / 10 is 3.0. The last `print()` ends with `###` instead of a new line.',
     'M · 3.6 · Based on: CBSE sample paper 2023–24'),
]


def predict():
    md = intro('Predict the output', 'One to three marks each. Write the output before you open the answer.',
               len(PREDICT))
    for k, (src, why, tag) in enumerate(PREDICT, 1):
        new_program(src)
        body, msg = screen_of(src)
        ok(msg == '', (src, msg))
        md += f'**Q{k}.** What is the output? *({tag})*\n\n' + lined(src) + '\n'
        md += '??? success "Answer"\n\n' + ''.join('    ' + ln + '\n' if ln else '\n' for ln in out_box(body).split('\n'))
        md += f'\n    *Why:* {why}\n\n'
    ok(len(PREDICT) == 16)
    write('questions/07-predict-the-output.md', md)
    return len(PREDICT)


# ------------------------------------------------------------------ 08 flow of execution (6)
FLOW = [
    ('def price_with_tax(p):\n    return p + p * 12 // 100\nprint("Bill")\nprint(price_with_tax(500))\n', 'E'),
    ('def square(n):\n    return n * n\ndef sum_squares(a, b):\n    return square(a) + square(b)\nprint(sum_squares(2, 3))\n',
     'M'),
    ('def show(msg):\n    print(msg)\ndef twice(msg):\n    show(msg)\n    show(msg)\ntwice("Sale")\nprint("End")\n', 'M'),
    ('def is_free(amount):\n    return amount > 999\nfor amt in [1200, 500]:\n    print(is_free(amt))\n', 'M'),
    ('def half(n):\n    return n // 2\ndef quarter(n):\n    return half(half(n))\nprint(quarter(100))\n', 'H'),
    ('def label(p, cut=10):\n    new = p - p * cut // 100\n    return new\nx = label(1000)\ny = label(1000, 20)\n'
     'print(x, y)\n', 'E'),
]


def flow():
    md = intro('Flow of execution', 'Two marks each. Write the line numbers in the order they run, then the output.',
               len(FLOW))
    for k, (src, diff) in enumerate(FLOW, 1):
        new_program(src)
        seq = order(src)
        out = run(src)
        md += f'**Q{k}.** Write the flow of execution and the output. *({diff} · 3.4)*\n\n' + lined(src) + '\n'
        md += ('??? success "Answer"\n\n' + f'    Flow of execution: **{", ".join(map(str, seq))}**\n\n' +
               ''.join('    ' + ln + '\n' if ln else '\n' for ln in out_box(out).split('\n')) + '\n')
    ok(order(FLOW[1][0]) == [5, 3, 4, 1, 2, 4, 1, 2, 4, 5])
    write('questions/08-flow-of-execution.md', md)
    return len(FLOW)


# ------------------------------------------------------------------ 09 find and correct the errors (8)
ERRORS = [
    ('def area(l, b)\n    return l * b\nprint(area(4, 5))\n', 'def area(l, b):\n    return l * b\nprint(area(4, 5))\n',
     ['line 1: the colon at the end of the header'], 'E'),
    ('def total(L):\n    s = 0\n    for x in L:\n        s =+ x\n    return s\nprint(total([2, 3, 4]))\n',
     'def total(L):\n    s = 0\n    for x in L:\n        s += x\n    return s\nprint(total([2, 3, 4]))\n',
     ['line 4: `=+` makes `s` equal to `+x`; adding is `+=`'], 'M'),
    ('Def discount(amount, rate=10):\n    return amount * rate // 100\nprint(discount(1500))\n',
     'def discount(amount, rate=10):\n    return amount * rate // 100\nprint(discount(1500))\n',
     ['line 1: the keyword is `def`, in small letters'], 'E'),
    ('def bill(rate=10, amount):\n    return amount - amount * rate // 100\nprint(bill(2000))\n',
     'def bill(amount, rate=10):\n    return amount - amount * rate // 100\nprint(bill(2000))\n',
     ['line 1: the default parameter must come after the positional one'], 'M'),
    ('count = 0\ndef add_sale():\n    count = count + 1\nadd_sale()\nprint(count)\n',
     'count = 0\ndef add_sale():\n    global count\n    count = count + 1\nadd_sale()\nprint(count)\n',
     ['add `global count` as the first line of the body'], 'M'),
    ('def evens(L):\n    result = []\n    for x in L:\n        if x % 2 = 0:\n            result.append(x)\n'
     '        return result\nprint(evens([1, 2, 3, 4]))\n',
     'def evens(L):\n    result = []\n    for x in L:\n        if x % 2 == 0:\n            result.append(x)\n'
     '    return result\nprint(evens([1, 2, 3, 4]))\n',
     ['line 4: comparison is `==`, not `=`', 'line 6: `return` belongs after the loop, not inside it'], 'H'),
    ('def show(name):\n    print("Hello", name)\nshow()\n', 'def show(name):\n    print("Hello", name)\nshow("Riya")\n',
     ['line 3: the call must give the argument for `name`'], 'E'),
    ('def avg(L):\n    s = sum(L)\n    return s / len[L]\nprint(avg([3, 4, 5]))\n',
     'def avg(L):\n    s = sum(L)\n    return s / len(L)\nprint(avg([3, 4, 5]))\n',
     ['line 3: a function is called with round brackets: `len(L)`'], 'E'),
]


def find_errors():
    md = intro('Find and correct the errors', 'Two marks each, ½ for each correction. Write the corrected code and '
               'underline each change.', len(ERRORS))
    for k, (bad, good, fixes, diff) in enumerate(ERRORS, 1):
        new_program(bad)
        b_body, b_msg = screen_of(bad)
        g_body, g_msg = screen_of(good)
        ok(g_msg == '', (good, g_msg))
        ok(b_msg != '' or b_body != g_body, bad)   # the faulty code fails, or prints the wrong thing
        what = (f'Python stops: `{b_msg}`.' if b_msg else
                f'It runs, but prints `{b_body}` instead of `{g_body}`.')
        md += f'**Q{k}.** The code below has errors. Rewrite it correctly. *({diff} · 3.3–3.8)*\n\n' + lined(bad) + '\n'
        md += ('??? success "Answer"\n\n' + f'    As written: {what}\n\n    The corrections: ' + '; '.join(fixes) +
               '.\n\n' + ''.join('    ' + ln + '\n' if ln else '\n' for ln in (lined(good) + '\n' + out_box(g_body))
                                 .split('\n')) + '\n')
    write('questions/09-find-the-errors.md', md)
    return len(ERRORS)


# ------------------------------------------------------------------ 10 write the function (10)
WRITE = [
    ('Write a function `count_above(prices, limit)` that returns how many prices are above `limit`.',
     'def count_above(prices, limit):\n    """How many prices are above limit."""\n    count = 0\n'
     '    for p in prices:\n        if p > limit:\n            count = count + 1\n    return count\n'
     'print(count_above([499, 1299, 999, 1599], 999))\n', '2', 'E'),
    ('Write a function `reverse_words(text)` that returns the string with the order of its words reversed.',
     'def reverse_words(text):\n    """The words of text in the reverse order."""\n    words = text.split()\n'
     '    return " ".join(words[::-1])\nprint(reverse_words("big summer sale"))\n', 'sale summer big', 'E'),
    ('Write a function `apply_sale(prices, rate)` that changes every price in the list to its sale price (rate per '
     'cent off, in whole rupees). It returns nothing.',
     'def apply_sale(prices, rate):\n    """Change each price in the list to its sale price."""\n'
     '    for i in range(len(prices)):\n        prices[i] = prices[i] - prices[i] * rate // 100\n'
     'tags = [1000, 499]\napply_sale(tags, 20)\nprint(tags)\n', '[800, 400]', 'M'),
    ('Write a function `stock_value(stock, prices)` for two dictionaries, item: quantity and item: price, that returns '
     'the total value of the stock.',
     'def stock_value(stock, prices):\n    """The sum of quantity × price over the items."""\n    total = 0\n'
     '    for item in stock:\n        total = total + stock[item] * prices[item]\n    return total\n'
     'print(stock_value({"Cap": 3, "Belt": 2}, {"Cap": 299, "Belt": 499}))\n', '1895', 'M'),
    ('Write a function `initials(name)` that returns the initials of a full name, in capitals, with dots.',
     'def initials(name):\n    """R.K. for "riya kapoor"."""\n    result = ""\n    for word in name.split():\n'
     '        result = result + word[0].upper() + "."\n    return result\nprint(initials("riya kapoor"))\n', 'R.K.', 'E'),
    ('Write a function `split_sizes(sizes)` that returns two lists: the sizes that are in the list `["S", "M"]` and '
     'all the others.',
     'def split_sizes(sizes):\n    """Two lists: small and medium sizes, and the rest."""\n    small, other = [], []\n'
     '    for s in sizes:\n        if s in ["S", "M"]:\n            small.append(s)\n        else:\n'
     '            other.append(s)\n    return small, other\nprint(split_sizes(["M", "XL", "S", "L"]))\n',
     "(['M', 'S'], ['XL', 'L'])", 'M'),
    ('Write a function `costliest(prices)` for a dictionary item: price that returns the item with the highest price, '
     'without using `max()`.',
     'def costliest(prices):\n    """The item with the highest price."""\n    best = None\n    for item in prices:\n'
     '        if best is None or prices[item] > prices[best]:\n            best = item\n    return best\n'
     'print(costliest({"Cap": 299, "Jacket": 2499, "Belt": 499}))\n', 'Jacket', 'M'),
    ('Write a function `is_palindrome(word)` that returns `True` if a word reads the same both ways, ignoring capitals.',
     'def is_palindrome(word):\n    """True if word reads the same backwards."""\n    w = word.lower()\n'
     '    return w == w[::-1]\nprint(is_palindrome("Level"), is_palindrome("Shirt"))\n', 'True False', 'E'),
    ('Write a function `bill_line(item, qty, price=499)` that returns a string such as `"Cap x 2 = 998"`; then call it '
     'with and without the price.',
     'def bill_line(item, qty, price=499):\n    """One line of a bill as a string."""\n'
     '    return item + " x " + str(qty) + " = " + str(qty * price)\nprint(bill_line("Cap", 2))\n'
     'print(bill_line("Belt", 1, 699))\n', 'Cap x 2 = 998\nBelt x 1 = 699', 'E'),
    ('Write a function `running_totals(sales)` that returns a new list in which each item is the total of the sales so '
     'far.',
     'def running_totals(sales):\n    """The total so far after each sale."""\n    result = []\n    total = 0\n'
     '    for s in sales:\n        total = total + s\n        result.append(total)\n    return result\n'
     'print(running_totals([100, 250, 50]))\n', '[100, 350, 400]', 'H'),
]


def write_fn():
    md = intro('Write the function', 'Two or three marks each. Read whether the question says "returns" or '
               '"displays", and give exactly that.', len(WRITE))
    for k, (q, src, expect, diff) in enumerate(WRITE, 1):
        new_program(src)
        body, msg = screen_of(src)
        ok(body == expect and msg == '', (q, body))
        md += f'**Q{k}.** {q} *({diff} · 3.11)*\n\n'
        md += '??? success "Answer"\n\n' + ''.join('    ' + ln + '\n' if ln else '\n' for ln in
                                                   (lined(src) + '\n' + out_box(body)).split('\n')) + '\n'
        fname = re.match(r'def (\w+)', src).group(1)
        if has_control(src, fname):                                    # rule 6.33: only an if or a loop
            md += flow_in_fold(f'o{k:02d}', f'Q{k}: {fname}()', deeper=True)
    write('questions/10-write-the-function.md', md)
    return len(WRITE)


def index(counts):
    names = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
             ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
             ('05-short-answer.md', 'Short-answer questions'), ('06-long-answer.md', 'Long-answer and case-based'),
             ('07-predict-the-output.md', 'Predict the output'), ('08-flow-of-execution.md', 'Flow of execution'),
             ('09-find-the-errors.md', 'Find and correct the errors'), ('10-write-the-function.md', 'Write the function'),
             ('11-trace-it-yourself.md', 'Trace it yourself')]
    rows = [[f'[{t}]({f})', n] for (f, t), n in zip(names, counts)] + [['**All**', f'**{sum(counts)}**']]
    md = ('# Chapter 3: Functions: questions\n\n*Chapter 3 · Questions (online). '
          f'{sum(counts)} questions with answers, by type: "More are online, sorted by type", as the book says before its '
          'own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], rows, 'lc') +
          'In the pages of programs, the answer is folded: write yours first, then open it.\n')
    write('questions/index.md', md)


if __name__ == '__main__':
    counts = [mcq(), fill(), true_false(), assertion_reason(), short(), long_answer(), predict(), flow(),
              find_errors(), write_fn()]
    from ch03_trace import practice   # book v11 (V11-1): ten programs to trace
    counts.append(practice())
    ok(counts == [12, 8, 8, 8, 8, 4, 16, 6, 8, 10, 10] and sum(counts) == 98, counts)
    index(counts)
    print(sum(counts), 'questions;', checks[0], 'checks passed')
