"""Chapter 7 Stack, the section pages 7.4 and 7.5 and the Practise page (31 Dec 2026; online plan v1, O7-1 to O7-12
approved). Each page keeps the items its printed "Online for 7.x" paragraph promises, under their printed names, and
the additions of the plan's section 3. Every output is made by running Python; every fact stated about one is asserted.
Run:  py -3.12 -X utf8 tools/ch07_pages_b.py   (from the repository folder; ch07_figures.py first)."""
from ch07_common import (at, beyond, block, book_fig, c, checks, explained, fold, head, lined, more_on, ok, out_box,
                         narrow, run, run_f, shown, site_fig, table, trace_link, typed_of, write)

PRACTISE = 'practise-the-3-mark-stack-question.md'
CH3 = '../003-ch03-functions/'


def practise_item(what):
    return (f'## Practise: the 3-mark stack question\n\nThe page [Practise: the 3-mark stack question]({PRACTISE}) '
            f'{what}\n\n')


def screen_lines(out):
    """The lines a program printed, without the echoed prompts."""
    return [ln for ln in out.split('\n') if not ln.startswith(('Choice: ', 'Product code: '))]


# ================================================================== 7.4 the stack as functions
PRACTICAL = block('The practical: a stack using a list')
TYPED = typed_of('The practical: a stack using a list')
PARTS = PRACTICAL.split('\n\n')          # the header and is_empty, push, pop_item, peek, display, the menu
ok(len(PARTS) == 6 and PARTS[0].startswith('# Practical') and PARTS[5].startswith('codes = []'), len(PARTS))

STEP_TESTS = [
    ('The stack and the empty test', 'An empty list is the stack. `is_empty()` is asked before every pop and peek, '
     'so it is written first.', '''codes = []                     # the stack, empty
print(is_empty(codes))         # nothing on it yet
codes.append("K4417")          # one item, pushed by hand for the test
print(is_empty(codes))
'''),
    ('Push', '`push()` only appends; it returns nothing, and the caller\'s list grows.', '''codes = []
push(codes, "K4417")           # two pushes
push(codes, "K2210")
print(codes)                   # the top is the end of the list
'''),
    ('Pop, after the test', '`pop_item()` asks `is_empty()` first, so an empty stack prints `Underflow` and gives '
     '`None` instead of stopping with `IndexError`.', '''codes = ["K4417", "K2210"]
print(pop_item(codes))         # the top comes off
print(pop_item(codes))
print(pop_item(codes))         # a third pop: the stack is empty
'''),
    ('Peek', '`peek()` gives the top and leaves it there; on an empty stack it gives `None`.', '''codes = ["K4417", "K2210"]
print(peek(codes))             # the top, left on the stack
print(codes)                   # not changed
print(peek([]))                # an empty stack
'''),
    ('Display from the top', '`display()` loops over a reversed copy, so the top comes first and the stack is not '
     'changed.', '''codes = ["K4417", "K2210"]
display(codes)                 # top first
display([])                    # an empty stack
'''),
]
STEP_OUT = ['True\nFalse', "['K4417', 'K2210']", 'K2210\nK4417\nUnderflow\nNone', "K2210\n['K4417', 'K2210']\nNone",
            'K2210\nK4417\nStack is empty']

RECORDS = '''# Practical: a stack of products, each a record (code, name, price)
def is_empty(stack):                       # True when nothing is on it
    return len(stack) == 0

def push(stack, item):                     # put a record on the top
    stack.append(item)

def pop_item(stack):                       # take off the top record
    if is_empty(stack):                    # test first
        print("Underflow")
        return None
    return stack.pop()

def peek(stack):                           # the top record, left on
    if is_empty(stack):
        return None
    return stack[-1]

def display(stack):                        # the records, top first
    if is_empty(stack):
        print("Stack is empty")
    for code, name, price in stack[::-1]:  # unpack each record
        print(code, name, "Rs", price)

products = []                              # the stack of records
print("1 Push  2 Pop  3 Peek  4 Display  5 Exit")
while True:
    choice = int(input("Choice: "))
    if choice == 1:
        code = input("Code: ")
        name = input("Name: ")
        price = int(input("Price: "))      # a number, for the record
        push(products, (code, name, price))  # one tuple: a record
    elif choice == 2:
        item = pop_item(products)          # None if the stack was empty
        if item is not None:
            print("Popped", item)
    elif choice == 3:
        print("Top:", peek(products))
    elif choice == 4:
        display(products)
    elif choice == 5:
        break
    else:
        print("Choose 1 to 5")
print("Bye")
'''
RECORDS_TYPED = ['1', 'K4417', 'Kurta', '1299', '1', 'J2210', 'Jeans', '1899', '4', '2', '3', '5']

GLOBAL5 = '''# the five functions for a global stack: no stack parameter
codes = []                      # the stack, made outside every function

def is_empty():
    return len(codes) == 0      # reads the global list

def push(item):
    codes.append(item)          # changes the list: no global needed

def pop_item():
    if is_empty():              # test first
        print("Underflow")
        return None
    return codes.pop()

def peek():
    if is_empty():
        return None
    return codes[-1]

def display():
    if is_empty():
        print("Stack is empty")
    for item in codes[::-1]:    # top first
        print(item)

push("K4417")
push("K2210")
print("Top:", peek())
display()
print("Popped", pop_item())
print("Popped", pop_item())
print("Popped", pop_item())     # the stack is empty by now
'''

TWO_NAMES = '''# push() is given the list itself: two names, one list
def push(stack, item):          # stack: a second name for the list
    stack.append(item)          # changes that one list

codes = ["K4417"]
push(codes, "K2210")            # no return, yet codes grows
print(codes)
'''

TWO_WAYS = '''# two ways to empty the global stack inside a function
big_orders = [2400, 3100]

def clear_stack():
    big_orders.clear()          # changes the global list itself

def reset_stack():
    global big_orders           # the name now means the global one
    big_orders = []             # so the global name gets a new list

clear_stack()
print(big_orders)
big_orders.append(1800)         # one item again
reset_stack()
print(big_orders)
'''


def practical_trace():
    """The printed run, turn by turn: what was typed, what it does, the stack after it, and what was printed
    (each printed part from a real run of the typed values up to that turn, then choice 5)."""
    turns, k = [], 0
    while k < len(TYPED):
        if TYPED[k] == '1':
            turns.append(TYPED[k:k + 2])
            k += 2
        else:
            turns.append(TYPED[k:k + 1])
            k += 1
    ok(turns[-1] == ['5'])
    full = run(PRACTICAL, TYPED).out
    rows, prev, stack, used = [], screen_lines(run(PRACTICAL, ['5']).out)[:-1], [], []
    does = {'1': 'push', '2': 'pop', '3': 'peek', '4': 'display', '5': 'exit'}
    for t in turns[:-1]:
        used += t
        now = screen_lines(run(PRACTICAL, used + ['5']).out)[:-1]
        new = now[len(prev):]
        prev = now
        ch = t[0]
        if ch == '1':
            stack.append(t[1])
        elif ch == '2' and stack:
            stack.pop()
        rows.append([str(len(rows) + 1), ', '.join(c(x) for x in t), does[ch] + (f' {c(t[1])}' if ch == '1' else ''),
                     ', '.join(stack) if stack else 'empty', '<br>'.join(c(x) for x in new) or 'nothing'])
    ok(screen_lines(full)[-1] == 'Bye')
    rows.append([str(len(rows) + 1), '`5`', 'exit', ', '.join(stack) if stack else 'empty', '`Bye`'])
    return rows, stack


def page_74():
    md = head('Online for 7.4: the stack as functions', 'section 7.4', 'The book writes the practical as five '
              'functions and a menu (Figure 7.4), then the stack as a global list; this page builds the practical '
              'one function at a time, traces its printed run, runs it on a stack of records, writes the five '
              'functions for a global stack, and draws the two names of one list')
    md += book_fig('c07-menu-v4.png', 'The menu loop of the practical as a flowchart', 'Figure 7.4, larger: the '
                   'menu loop of the practical; every choice but 5 comes back to the next input().')

    md += explained('the practical, built one function at a time')
    md += ('Write the practical in this order and test each function before the next. Each step below shows the '
           'new function from the printed program and three or four test lines; the steps run with the functions '
           'of the steps before them.\n\n')
    defs = ''
    for i, ((name, why, test), want) in enumerate(zip(STEP_TESTS, STEP_OUT), 1):
        fn = PARTS[i - 1]
        defs += fn + '\n\n'
        r = run(defs + test)
        ok(r.out == want, (name, r.out))
        md += f'### Step {i}: {name}\n\n{why}\n\n' + lined(narrow(fn + '\n\n' + test)) + '\n' + out_box(r.out) + '\n'
    md += ('### Step 6: the menu\n\nLast, the loop of Figure 7.4 calls the five functions. The whole program, with '
           'the run of the book:\n\n')
    body, r = shown(narrow(PRACTICAL), TYPED)
    md += body
    rows, left = practical_trace()
    ok(left == [], left)
    md += ('**The run, turn by turn.** Each row is one choice; the stack is written from the bottom to the top.\n\n')
    md += table(['Turn', 'Typed', 'What it does', '`codes` after it', 'Printed'], rows, 'clllll'[:5])

    md += '### Peek on an empty stack\n\n'
    r = run(PRACTICAL, ['3', '5'])
    ok(screen_lines(r.out)[1:] == ['Top: None', 'Bye'], r.out)
    md += ('Choose 3 before anything is pushed and the program prints `Top: None`: `peek()` returns `None` for an '
           'empty stack, and line 36 prints whatever it gets. It does not stop, but the message is not clear. Three '
           'more lines in the menu say what happened:\n\n')
    old3 = '        print("Top:", peek(codes))             # look, do not remove\n'
    ok(old3 in PRACTICAL)
    new3 = ('        top = peek(codes)                      # None if the stack is empty\n'
            '        if top is None:\n'
            '            print("Stack is empty")            # rather than "Top: None"\n'
            '        else:\n'
            '            print("Top:", top)                 # look, do not remove\n')
    better = PRACTICAL.replace(old3, new3)
    r = run(better, ['3', '1', 'K4417', '3', '5'])
    ok(screen_lines(r.out)[1:] == ['Stack is empty', 'Top: K4417', 'Bye'], r.out)
    md += lined(narrow(new3), 'The new choice 3') + '\n' + out_box(r.out, 'Output, choosing 3, then 1, then 3') + '\n'

    md += '### A choice that is not a number\n\n'
    md += ('Type `two` instead of `2` and `int()` cannot turn it into a number: the program stops with '
           '`ValueError`, and the stack is lost.\n\n')
    r = run_f(PRACTICAL, ['1', 'K4417', 'two'])
    ok(r.msg == "ValueError: invalid literal for int() with base 10: 'two'" and r.line == 28, (r.msg, r.line))
    md += out_box(r.screen(), 'Output and error, typing 1, K4417, two') + '\n'
    md += ('A `try` around that one line (Chapter 4, section 4.3) catches it, and `continue` goes back to the next '
           '`input()`:\n\n')
    oldc = '    choice = int(input("Choice: "))            # the choice as a number\n'
    ok(oldc in PRACTICAL)
    newc = ('    try:\n'
            '        choice = int(input("Choice: "))        # the choice as a number\n'
            '    except ValueError:                         # letters, or nothing typed\n'
            '        print("Type a number from 1 to 5")\n'
            '        continue                               # ask again\n')
    safe = PRACTICAL.replace(oldc, newc)
    r = run(safe, ['1', 'K4417', 'two', '2', '5'])
    ok(screen_lines(r.out)[1:] == ['Type a number from 1 to 5', 'Popped K4417', 'Bye'], r.out)
    md += lined(narrow(newc), 'The new line 28') + '\n' + out_box(r.out, 'Output, typing 1, K4417, two, 2, 5') + '\n'
    md += ('The practical of the syllabus does not ask for this; it is the kind of care that the 20% for '
           'documentation and code quality rewards.\n\n')

    md += more_on('7.4', 'the practical with a stack of records')
    md += ('The same five functions work for any item. Here each item is a **record**, a tuple of a product\'s '
           'code, name and price. Only two places change: choice 1 asks for three fields and pushes them as one '
           'tuple (line 33), and `display()` unpacks each record to print it (line 22).\n\n')
    body, r = shown(RECORDS, RECORDS_TYPED)
    lines = screen_lines(r.out)
    ok("Popped ('J2210', 'Jeans', 1899)" in lines and "Top: ('K4417', 'Kurta', 1299)" in lines
       and 'J2210 Jeans Rs 1899' in lines, lines)
    md += body

    md += more_on('7.4', 'the same five functions for a global stack')
    md += ('Many papers keep the stack in a global list, and the functions take no stack parameter. Each function '
           'reads or changes `codes` directly. None of them needs `global`, because none gives `codes` a new value: '
           '`append()` and `pop()` change the list the name already holds.\n\n')
    body, r = shown(GLOBAL5)
    ok(r.out.split('\n') == ['Top: K2210', 'K2210', 'K4417', 'Popped K2210', 'Popped K4417', 'Underflow',
                             'Popped None'], r.out)
    md += body
    md += table(['', 'The stack as a parameter', 'A global stack'], [
        ['A call', '`push(codes, "K4417")`', '`push("K4417")`'],
        ['More than one stack', 'yes: pass the one you mean', 'no: every function uses `codes`'],
        ['In the papers', '`push_movie(MovieStack, new_movie)` (CBSE sample paper 2024–25)',
         '`PushBig()`, `Push_element(NList)` with a global `nearby`'],
        ['Write it', 'when the question names the stack as a parameter', 'when it does not']])
    md += ('The last `Popped None` shows one more point: the global `pop_item()` printed `Underflow` and returned '
           '`None`, and the caller printed that `None`. The printed practical tests `item is not None` before it '
           'prints, for this reason.\n\n')

    md += explained('two names for one list')
    md += site_fig('c07-two-names.png', 'codes and stack, two names for one list', 'During `push(codes, "K2210")`, '
                   '`codes` and `stack` are two names for the same list, so `append()` changes the list the program '
                   'holds.')
    body, r = shown(TWO_NAMES)
    ok(r.out == "['K4417', 'K2210']", r.out)
    md += body
    md += (f'More in Chapter 3: [lists and dictionaries as arguments]({CH3}more-3-9-lists-and-dictionaries.md).\n\n')

    md += explained('the global list against a new local name')
    md += site_fig('c07-global-local.png', 'big_orders = [] inside a function makes a new local name',
                   'Inside `clear_stack()`, `big_orders = []` makes a second, local `big_orders`; the global '
                   'stack keeps its items.')
    body, r = shown(block('A new list, not the stack'))
    ok(r.out == '[2400, 3100]', r.out)
    md += body
    md += 'Two ways that do empty the global stack:\n\n'
    body, r = shown(TWO_WAYS)
    ok(r.out == '[]\n[]', r.out)
    md += body
    md += ('`clear()` changes the list itself, as `append()` does. `global` makes `big_orders = []` give the '
           f'**global** name a new, empty list. More in Chapter 3: [global and local names]({CH3}more-3-8-scope.md).'
           '\n\n')

    md += practise_item('has new tasks in the papers\' shapes, from the five functions of the practical to the push '
                        'and pop pairs of section 7.5, each answer commented and run.')
    md += trace_link('works the pop-all loop of the global-stack program turn by turn, with a table to check your '
                     'own against.')
    at(PRACTICAL, 36, 'print("Top:", peek(codes))'); at(PRACTICAL, 28, 'choice = int(input')
    at(RECORDS, 33, 'push(products, (code, name, price))'); at(RECORDS, 22, 'for code, name, price in')
    write('more-7-4-the-stack-as-functions.md', md)


# ================================================================== 7.5 the papers' programs
NESTED = '''# push [code, name] of every product out of stock, then pop them all
Products = [["K4417", "Kurta", 1299, 0], ["J2210", "Jeans", 1899, 6],
            ["S1001", "Sneakers", 2999, 0], ["C3003", "Cap", 399, 12]]
OutStock = []                               # the stack

def push_out(NList):                        # each: [code, name, price, stock]
    for rec in NList:
        if rec[3] == 0:                     # field 3: the pieces in stock
            OutStock.append([rec[0], rec[1]])  # push two fields only

def pop_out():
    while OutStock:                         # until the stack is empty
        print(OutStock.pop())
    print("Stack Empty")                    # once, after the loop

push_out(Products)
pop_out()
'''

LAST5 = '''# push the last five items of a list, then pop one and display the rest
def push_trail(N, myStack):           # N and myStack are lists
    for x in N[-5:]:                  # the slice of the last five
        myStack.append(x)             # pushed in the list's order

def pop_one(myStack):                 # pop and return the top
    if len(myStack) == 0:
        print("Stack Underflow")
        return None
    return myStack.pop()

def display_all(myStack):             # display without deleting
    if len(myStack) == 0:
        print("Empty Stack")
    for x in myStack[::-1]:           # top first
        print(x, end=" ")
    print()

S = []
push_trail([1, 2, 3, 4, 5, 6, 7], S)
print(S)
print(pop_one(S))
display_all(S)
'''

SHORT = '''# a slice never fails: a shorter list gives all its items
print([10, 20, 30][-5:])              # only three items
print([10, 20, 30, 40, 50, 60][-5:])  # six items: the last five
'''

VALUES = '''# push the prices above 1500 from {product: price}, two ways
prices = {"Kurta": 1299, "Jeans": 1899, "Sneakers": 2999, "Cap": 399}
costly = []                                 # the stack
for product in prices:                      # the keys, in order
    if prices[product] > 1500:              # test the value
        costly.append(prices[product])      # push the value, not the key
print(costly)

costly2 = []
for price in prices.values():               # the values alone
    if price > 1500:
        costly2.append(price)
print(costly2, costly == costly2)
'''

POSTFIX = '''# the value of a postfix expression: "2 3 + 4 *" means (2 + 3) * 4
def postfix_value(expression):
    stack = []                            # the numbers waiting
    for token in expression.split():      # numbers and signs, by spaces
        if token in "+-*/":
            right = stack.pop()           # the top is the right number
            left = stack.pop()
            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            else:
                stack.append(left / right)
        else:
            stack.append(int(token))      # a number: push it
    return stack.pop()                    # the one value left

print(postfix_value("2 3 + 4 *"))
print(postfix_value("10 2 8 * + 3 -"))
'''

KINDS = '''# three kinds of bracket: each closer must match the opener on top
PAIRS = {")": "(", "]": "[", "}": "{"}    # each closer and its opener

def all_match(expression):
    stack = []
    for ch in expression:
        if ch in "([{":
            stack.append(ch)              # push every opener
        elif ch in PAIRS:
            if len(stack) == 0 or stack.pop() != PAIRS[ch]:
                return False              # nothing to pop, or the wrong kind
    return len(stack) == 0                # True if every opener was closed

for e in ["{[()]}", "{[(])}", "([)", "a[b{c}d]e"]:
    print(e, all_match(e))
'''

DEQUE = '''# "recently viewed": keep only the last five with deque(maxlen=5)
from collections import deque

recent = deque(maxlen=5)              # holds five; a sixth pushes one out
for code in ["K1", "K2", "K3", "K4", "K5", "K6", "K7"]:
    recent.append(code)               # the oldest falls off the bottom
print(list(recent))
print(recent.pop())                   # pop() still takes the newest
print(list(recent)[::-1])             # shown top first
'''

LIFO = '''# LifoQueue: a ready-made stack in the queue module
from queue import LifoQueue

bills = LifoQueue()                   # a stack
for b in ["Bill 1", "Bill 2", "Bill 3"]:
    bills.put(b)                      # put() pushes
print(bills.get())                    # get() pops: the last one in
print(bills.qsize(), bills.empty())   # the size, and "is it empty?"
'''


def postfix_trace(expr):
    st, rows = [], []
    for tok in expr.split():
        if tok in '+-*/':
            r_, l_ = st.pop(), st.pop()
            v = {'+': l_ + r_, '-': l_ - r_, '*': l_ * r_, '/': l_ / r_}[tok]
            st.append(v)
            rows.append([c(tok), f'pop {r_} and {l_}; push {l_} {tok} {r_} = {v}', ', '.join(map(str, st))])
        else:
            st.append(int(tok))
            rows.append([c(tok), f'push {tok}', ', '.join(map(str, st))])
    return rows, st


def page_75():
    md = head('Online for 7.5: the papers\' programs', 'section 7.5', 'The book gives the two halves of a 3-mark '
              'answer, pushes from a dictionary and a string, and matches parentheses (Figures 7.5 and 7.6); this '
              'page works the papers\' push from a nested list, the last five items of a list and a dictionary\'s '
              'values, draws the parentheses as a graph, and goes beyond the syllabus to postfix, three kinds of '
              'bracket and `deque`')
    md += book_fig('c07-brackets-v4.png', 'brackets_match() as a flowchart', 'Figure 7.5, larger: a ( is pushed, a '
                   ') pops one, and a ) on an empty stack ends it with False.')
    md += book_fig('c07-steps-v2.png', 'The two halves of a 3-mark stack answer as flowcharts', 'Figure 7.6, '
                   'larger: push the items that pass a test; pop until empty, then the message.')

    md += more_on('7.5', 'the papers\' push from a nested list')
    md += ('A **nested list** holds one list per record, and a field is reached by its index: `rec[3]` is the '
           'fourth field. The papers then push either the whole record or a few of its fields, as a new list. Here '
           'the stack gets the code and the name of every product with no pieces left.\n\n')
    body, r = shown(NESTED)
    ok(r.out.split('\n') == ["['S1001', 'Sneakers']", "['K4417', 'Kurta']", 'Stack Empty'], r.out)
    md += body
    md += ('Line 9 builds a new list of two fields for each record that passes. Writing `OutStock.append(rec)` '
           'would push all four fields: right only if the question asks for the whole record.\n\n')

    md += more_on('7.5', 'the last five items of a list')
    md += ('CBSE 2025 asked for `push_trail(N, myStack)`, which pushes the last five elements of the list `N`, with '
           'a pop that returns the top and a display that does not delete. `N[-5:]` is the slice of the last five '
           '(Chapter 2), pushed in the order they stand in the list.\n\n')
    body, r = shown(LAST5)
    ok(r.out.split('\n') == ['[3, 4, 5, 6, 7]', '7', '6 5 4 3'], r.out)
    md += body
    md += 'If the list holds fewer than five items, the slice gives all of them, and nothing stops:\n\n'
    body, r = shown(SHORT)
    ok(r.out == '[10, 20, 30]\n[20, 30, 40, 50, 60]', r.out)
    md += body

    md += more_on('7.5', 'a dictionary\'s values')
    md += ('When the question asks for the **values**, push `d[key]`, or go through `d.values()` and push each '
           'one. Both give the same stack, in the order of the keys.\n\n')
    body, r = shown(VALUES)
    ok(r.out == '[1899, 2999]\n[1899, 2999] True', r.out)
    md += body
    md += ('Use the first form when the test or the push also needs the key; the second when only the values '
           'matter.\n\n')

    md += explained('the parentheses as a graph')
    md += ('Draw the number of `(` on the stack after each character of the two expressions of the book. A `(` '
           'lifts the line, a `)` lowers it. The parentheses match when the line **never needs to go below 0** '
           'and **ends at 0**.\n\n')
    md += site_fig('c07-brackets-height.png', 'The height of the stack after each character of two expressions',
                   'The stack of `brackets_match()` after each character: the first expression ends at 0 (True); the '
                   'second meets a `)` with nothing to pop (False).')
    import ch07_figures as F
    h1, h2 = F.heights('((2+3)*(4/2))+2'), F.heights('(2+3))')
    ok(h1[-1] == 0 and min(h1) == 0 and None not in h1 and max(h1) == 2, h1)
    ok(h2[-1] is None and len(h2) == 6, h2)
    md += (f'The first line climbs to {max(h1)}, the most `(` open at once, and comes back to 0. The second comes '
           'back to 0 after five characters, and the sixth, a `)`, has nothing to pop.\n\n')

    md += practise_item('has new tasks in each shape of Table 7.7 and each kind of second half of Table 7.9, and '
                        'the test tables of three printed questions.')

    rows, st = postfix_trace('2 3 + 4 *')
    ok(st == [20])
    r = run(POSTFIX)
    ok(r.out == '20\n23', r.out)
    md += beyond('postfix expressions worked with a stack', (
        'In **postfix** form an operator comes after its two numbers: `2 3 +` means 2 + 3, and `2 3 + 4 *` means '
        '(2 + 3) × 4, with no brackets needed. A stack works it out: push each number; at an operator, pop two, '
        'work them, and push the result. One value is left at the end.\n\n'
        + table(['Token', 'What happens', 'The stack after it'], rows)
        + shown(POSTFIX)[0]
        + 'The first number popped is the **right-hand** one (line 6): for `10 2 -` the pops give 2, then 10, and '
        'the result is 10 − 2.'))

    r = run(KINDS)
    ok(r.out.split('\n') == ['{[()]} True', '{[(])} False', '([) False', 'a[b{c}d]e True'], r.out)
    md += beyond('three kinds of bracket', (
        'With `()`, `[]` and `{}` together, every closer must match the **kind** of opener on the top. The '
        'dictionary `PAIRS` gives each closer its opener, and a pop that gives the wrong kind ends it at '
        'once.\n\n' + shown(KINDS)[0]
        + 'In `{[(])}` the `]` arrives while `(` is on the top: right in number, wrong in kind, so `False`.'))

    r = run(DEQUE)
    ok(r.out.split('\n') == ["['K3', 'K4', 'K5', 'K6', 'K7']", 'K7', "['K6', 'K5', 'K4', 'K3']"], r.out)
    rl = run(LIFO)
    ok(rl.out == 'Bill 3\n2 False', rl.out)
    md += beyond('keeping only the last five with `deque`, and `LifoQueue`', (
        'An app\'s "recently viewed" row keeps a few items only. A `deque` (a double-ended queue, from the '
        '`collections` module) with `maxlen=5` does that by itself: when a sixth item is pushed, the oldest falls '
        'off the other end. `append()` and `pop()` still work at the top, as on a list.\n\n' + shown(DEQUE)[0]
        + 'The `queue` module has a ready-made stack too, `LifoQueue`, named after LIFO:\n\n' + shown(LIFO)[0]
        + 'Neither is in the syllabus. In the exam, the stack is always a list, `append()` and `pop()`.'))
    at(NESTED, 9, 'OutStock.append([rec[0], rec[1]])'); at(POSTFIX, 6, 'right = stack.pop()')
    write('more-7-5-the-papers-programs.md', md)


# ================================================================== Practise: the 3-mark stack question
TASKS = [
    ('Push from a list of numbers', 'A list `Ratings` holds the stars (1 to 5) that customers gave a product. Write '
     '`push_low()`, which pushes every rating below 3 onto the global stack `Low`, and `pop_low()`, which pops and '
     'displays them, then displays "Stack Empty".', '''Ratings = [5, 2, 4, 1, 3, 2, 5]
Low = []                          # the stack

def push_low():                   # push the ratings below 3
    for r in Ratings:
        if r < 3:                 # "below 3": 3 itself is not pushed
            Low.append(r)

def pop_low():                    # pop all, then the message
    while Low:
        print(Low.pop())
    print("Stack Empty")          # once, after the loop

push_low()
pop_low()
''', [], '2\n1\n2\nStack Empty'),
    ('Push whole records', 'A list `Orders` holds tuples `(order_id, city, amount)`. Write `push_big(Orders, St)`, '
     'which pushes every order of 2500 or more, and `pop_order(St)`, which pops the top order and returns it, or '
     'displays "Underflow" and returns `None` if the stack is empty.', '''def push_big(Orders, St):        # push the whole record
    for rec in Orders:
        if rec[2] >= 2500:            # "2500 or more": >=
            St.append(rec)

def pop_order(St):                # pop one and return it
    if len(St) == 0:
        print("Underflow")
        return None
    return St.pop()

St = []
push_big([("A1", "Pune", 2400), ("A2", "Agra", 3100),
          ("A3", "Pune", 2500)], St)
print(pop_order(St))
print(pop_order(St))
print(pop_order(St))
''', [], "('A3', 'Pune', 2500)\n('A2', 'Agra', 3100)\nUnderflow\nNone"),
    ('Push the keys of a dictionary', 'A dictionary `Scores` holds `{name: marks}`. Write `push_toppers(Scores, '
     'St)`, which pushes the name of every student with 90 or more, and `show(St)`, which displays the names from '
     'the top without deleting them, or displays "Empty" if there are none.', '''def push_toppers(Scores, St):     # push the keys that pass
    for name in Scores:               # the keys: the names
        if Scores[name] >= 90:        # test the value
            St.append(name)           # push the key

def show(St):                     # display without deleting
    if len(St) == 0:
        print("Empty")
    for name in St[::-1]:             # top first
        print(name)

St = []
push_toppers({"Asha": 94, "Dev": 81, "Meera": 90, "Ravi": 67}, St)
show(St)
print(St)                             # not changed by show()
show([])
''', [], "Meera\nAsha\n['Asha', 'Meera']\nEmpty"),
    ('Push the values of a dictionary', 'A dictionary `Fares` holds `{mode: fare}` for a trip to the store. Write '
     '`push_fares(Fares)`, which pushes onto the global stack `High` every fare above 100, and `pop_fares()`, '
     'which pops and displays them on one line, then displays "Stack Empty".', '''High = []                         # the stack

def push_fares(Fares):            # push the values that pass
    for fare in Fares.values():
        if fare > 100:
            High.append(fare)

def pop_fares():                  # pop all on one line
    while High:
        print(High.pop(), end=" ")
    print("Stack Empty")          # ends the line too

push_fares({"Auto": 120, "Cab": 340, "Metro": 60, "Bus": 25})
pop_fares()
''', [], '340 120 Stack Empty'),
    ('Push from a string', 'Write `push_digits(text)`, which pushes every digit of the string `text` onto a stack, '
     'and returns the digits popped, joined into one string.', '''def push_digits(text):            # the digits, reversed by the stack
    stack = []
    for ch in text:
        if ch.isdigit():              # "0" to "9" only
            stack.append(ch)
    result = ""
    while stack:                      # pop all: last first
        result = result + stack.pop()
    return result

print(push_digits("Order 4417 at 10:30"))
''', [], '03017144'),
    ('Push the capital letters', 'Write `push_caps(S, St)`, which pushes every capital letter of the string `S` '
     'onto the stack `St`, and displays how many were pushed.', '''def push_caps(S, St):              # push the capitals, then count
    for ch in S:
        if ch.isupper():              # "A" to "Z" only
            St.append(ch)
    print(len(St), "pushed")

St = []
push_caps("Big Diwali Sale at Trends Mall", St)
print(St)
''', [], "5 pushed\n['B', 'D', 'S', 'T', 'M']"),
    ('Pop all with the message', 'Write `pop_all(St)`, which pops and displays every element of the stack `St`, '
     'then displays "Stack Empty". Call it on a stack of three and on an empty stack.', '''def pop_all(St):                  # pop and display all, then the message
    while len(St) > 0:                # until the stack is empty
        print(St.pop())
    print("Stack Empty")              # after the loop, once

pop_all(["S", "M", "L"])
pop_all([])                           # only the message
''', [], 'L\nM\nS\nStack Empty\nStack Empty'),
    ('Pop one and return it', 'Write `pop_top(St)`, which pops the top element and returns it; if the stack is '
     'empty, it displays "Stack Underflow" and returns `None`.', '''def pop_top(St):                  # pop one and return it
    if len(St) == 0:                  # test first
        print("Stack Underflow")
        return None
    return St.pop()                   # the top item

St = [1299]
print(pop_top(St))
print(pop_top(St))                    # now empty
''', [], '1299\nStack Underflow\nNone'),
    ('Display without deleting', 'A stack `Cart` holds `[item, price]` lists. Write `show_cart(Cart)`, which '
     'displays every list from the top without deleting it, then the total of the prices, or displays "Cart '
     'empty".', '''def show_cart(Cart):               # display without deleting
    if len(Cart) == 0:
        print("Cart empty")
        return
    total = 0
    for item, price in Cart[::-1]:    # top first; unpack each list
        print(item, price)
        total = total + price
    print("Total", total)

show_cart([["Kurta", 1299], ["Cap", 399]])
show_cart([])
''', [], 'Cap 399\nKurta 1299\nTotal 1698\nCart empty'),
    ('A global stack, push and pop', 'A global stack `Basket` holds item names. Write `add_item(item)`, which '
     'pushes the name of a tuple `(name, price)` if the price is below 1000, and `remove_item()`, which pops the '
     'top name and returns it, or displays "Basket empty".', '''Basket = []                       # the global stack

def add_item(item):               # item: (name, price)
    if item[1] < 1000:
        Basket.append(item[0])    # push the name only

def remove_item():                # pop one and return it
    if len(Basket) == 0:
        print("Basket empty")
        return None
    return Basket.pop()

for it in [("Cap", 399), ("Jeans", 1899), ("Belt", 549)]:
    add_item(it)
print(Basket)
print(remove_item(), remove_item())
remove_item()
''', [], "['Cap', 'Belt']\nBelt Cap\nBasket empty"),
    ('The stack as a parameter, push and add up', 'Write `push_even(N, St)`, which pushes every even number of the '
     'list `N`, and `pop_sum(St)`, which pops all the elements and returns their sum.', '''def push_even(N, St):             # push the even numbers
    for x in N:
        if x % 2 == 0:
            St.append(x)

def pop_sum(St):                  # pop all, add them up
    total = 0
    while St:
        total = total + St.pop()
    return total

St = []
push_even([12, 7, 30, 15, 8], St)
print(St)
print(pop_sum(St), St)
''', [], '[12, 30, 8]\n50 []'),
    ('A whole program with input()', 'Write a program that reads five product codes, pushes those that start '
     'with "K", and then pops and displays them on one line.', '''# read five codes; push those that start with "K"; pop them all
kurtas = []                           # the stack
for count in range(5):
    code = input("Code: ")
    if code.startswith("K"):          # or: code[0] == "K"
        kurtas.append(code)
while kurtas:                         # pop all
    print(kurtas.pop(), end=" ")
print()                               # end the line
''', ['K4417', 'J2210', 'K1001', 'S3003', 'K2020'], 'Code: K4417\nCode: J2210\nCode: K1001\nCode: S3003\n'
     'Code: K2020\nK2020 K1001 K4417'),
]


def page_practise():
    md = head('Practise: the 3-mark stack question', 'sections 7.4 and 7.5', 'The book gives the two halves of a '
              '3-mark answer (Figure 7.6) and fifteen questions of the papers\' kind; this page draws the other two '
              'answer patterns, has twelve new tasks in the papers\' shapes, and the test tables of three printed '
              'questions')
    md += '## The four answer patterns\n\n'
    md += ('Every second half of a 3-mark answer is one of three: **pop all**, **pop one**, or **display without '
           'deleting**. With the push, that makes four patterns. Figure 7.6 of the book draws two; the other two '
           'are below.\n\n')
    md += book_fig('c07-steps-v2.png', 'Push the items that pass; pop all, then the message', 'Figure 7.6 of the '
                   'book: (1) push the items that pass a test; (2) pop until empty, then the message.')
    md += site_fig('c07-pattern-pop-one.png', 'Pop one and return it, as a flowchart', '(3) Pop one and return '
                   'it: one test, then the message or `return stack.pop()`.', 360)
    md += site_fig('c07-pattern-display.png', 'Display without deleting, as a flowchart', '(4) Display without '
                   'deleting: the test, then a loop over `stack[::-1]` that pops nothing.', 380)
    md += table(['The question says', 'The pattern', 'The key line'], [
        ['"push … every … that …"', '(1) push the items that pass', '`if test:` then `stack.append(...)`'],
        ['"pop … and display … then display \'Stack Empty\'"', '(2) pop all', '`while stack:` '
         '`print(stack.pop())`'],
        ['"pop … and return …"', '(3) pop one', '`if len(stack) == 0:` … `return stack.pop()`'],
        ['"display … without deleting"', '(4) display', '`for item in stack[::-1]:`']])

    md += '## Twelve tasks\n\n'
    md += ('Write each answer on paper first, then open it. Every answer is commented and was run; the output is '
           'below it. The first ten have the shapes of the papers\' questions; the last two, a sum and a program '
           'with `input()`, are the kind CBSE 2026 asked.\n\n')
    for i, (name, q, src, typed, want) in enumerate(TASKS, 1):
        body, r = shown(src, typed)
        ok(r.out == want, (name, r.out))
        md += f'### {i}. {name}\n\n{q}\n\n' + fold(body)

    md += '## Test tables for three printed questions\n\n'
    md += ('A test table runs an answer on values chosen to catch the usual slips: a value **on the boundary**, '
           'a value that passes **one test of two**, and the **order** in which items are pushed. Each row below '
           'is a run of the book\'s answer.\n\n')

    # Q15: >= 10000
    q15 = block('Q15 answer')
    ok('if count >= 10000:' in q15)
    head15 = 'Steps = [8200, 12500, 6400, 10050, 15300, 9999, 11000]\n'
    ok(q15.startswith(head15))
    rows = []
    for v in [9999, 10000, 10001]:
        for form in ('>=', '>'):
            src = q15.replace(head15, f'Steps = [{v}]\n').replace('count >= 10000', f'count {form} 10000')
            out = run(src).out.split('\n')
            rows.append((v, form, out[0]))
    got = {(v, f): o for v, f, o in rows}
    ok(got[(10000, '>=')] == '[10000]' and got[(10000, '>')] == '[]' and got[(9999, '>=')] == '[]'
       and got[(10001, '>')] == '[10001]', got)
    md += '### Q15: "10000 or more"\n\n'
    md += table(['`Steps`', '`Active` with `>= 10000` (the answer)', '`Active` with `> 10000`'],
                [[c(f'[{v}]'), c(got[(v, '>=')]), c(got[(v, '>')])] for v in [9999, 10000, 10001]])
    md += ('Only the boundary value, 10000, tells the two apart: "10000 or more" includes it. Test the boundary '
           'every time.\n\n')

    # Q17: two tests joined by and
    q17 = block('Q17 answer')
    cut = q17.index('NList = [')
    base = q17[:cut]
    cases = [['D1', 'Noida', 18], ['D2', 'Delhi', 9], ['D3', 'Agra', 210], ['D4', 'Delhi', 60],
             ['D5', 'Gurugram', 50], ['D6', 'Faridabad', 49]]
    rows17 = []
    for rec in cases:
        res = []
        for join in ('and', 'or'):
            src = base.replace('rec[1] != "Delhi" and rec[2] < 50', f'rec[1] != "Delhi" {join} rec[2] < 50')
            src += f'Push_element([{rec!r}])\nprint(nearby)\n'
            res.append(run(src).out)
        rows17.append([c(repr(rec)), c(res[0]), c(res[1])])
    pushed = [r_[0] for r_, rec in zip(rows17, cases)]
    ok([r_[1] for r_ in rows17] == ["`[['D1', 'Noida']]`", '`[]`', '`[]`', '`[]`', '`[]`',
                                    "`[['D6', 'Faridabad']]`"], [r_[1] for r_ in rows17])
    ok(rows17[2][2] == "`[['D3', 'Agra']]`" and rows17[1][2] == "`[['D2', 'Delhi']]`", rows17)
    md += '### Q17: two tests, two fields pushed\n\n'
    md += table(['One delivery', '`nearby` with `and` (the answer)', '`nearby` with `or`'], rows17)
    md += ('With `and`, a delivery is pushed only when **both** tests pass; with `or`, either one is enough, and '
           'Delhi at 9 km and Agra at 210 km get in. 50 km is not "less than 50", and 49 is. Every row pushes two '
           'fields, `[order_id, city]`, never the km.\n\n')

    # Q22: N[-3:] against N[-3:][::-1]
    q22 = block('Q22 answer')
    ok('for x in N[-3:]:' in q22)
    rows22 = []
    for form in ('N[-3:]', 'N[-3:][::-1]'):
        src = q22.replace('for x in N[-3:]:', f'for x in {form}:')
        out = run(src).out.split('\n')
        rows22.append([c(form), c(out[0]), c(out[1])])
    ok(rows22[0][1:] == ['`[16, 23, 42]`', '`42`'] and rows22[1][1:] == ['`[42, 23, 16]`', '`16`'], rows22)
    md += '### Q22: the last three, in which order?\n\n'
    md += table(['The loop goes over', '`St` after `push_last3([4, 8, 15, 16, 23, 42], St)`', 'The first '
                 '`pop_one(St)` gives'], rows22)
    md += ('`N[-3:]` pushes the three in the order they stand, so the last element of `N` is the top. Reversing '
           'the slice puts 16 on the top instead. CBSE 2025\'s example pushes the elements in the list\'s order; '
           'read the question\'s example to be sure.\n\n')
    md += ('## Where next\n\nThe printed Q15 to Q29 are the papers\' questions with their answers. More of the '
           '3-mark kind are on the question page [Write the stack functions](questions/08-write-the-stack-functions.md), '
           'and the other kinds on the [questions with answers](questions/index.md).\n\n')
    write(PRACTISE, md)


if __name__ == '__main__':
    page_practise()
    page_74()
    page_75()
    print(checks[0], 'checks')
