"""Chapter 7 Stack, the section pages 7.1 to 7.3 (31 Dec 2026; online plan v1, O7-1 to O7-12 approved). Each page
keeps the items its printed "Online for 7.x" paragraph promises, under their printed names, and the additions of the
plan's section 3. Every output is made by running Python; every fact the text states about one is asserted.
Run:  py -3.12 -X utf8 tools/ch07_pages_a.py   (from the repository folder; ch07_figures.py first)."""
from ch07_common import (at, beyond, book_fig, c, checks, explained, fold, head, lined, more_on, ok, out_box, practice,
                         run, run_f, see_it, shown, sim, site_fig, table, write)

SEE = 'see-it-the-stack.md'


def ask(i, text, src, why, err=False):
    """A "what does it print?" question: the code without comments (they would give the answer away); the output
    and the reason below a fold."""
    md = f'**{i}.** What does this print?\n\n' + lined(src, bare=True) + '\n'
    r = run_f(src)
    ok(bool(r.msg) == err, (src, r.msg))
    md += fold(out_box(r.screen(), 'Output' if not err else 'Output and error') + f'\n*Why:* {why}\n')
    return md, r


# ================================================================== 7.1 data structures and the stack
BACK = '''# the Back button of a shopping app: a stack of screens
screens = []                            # the stack: empty when the app starts
for name in ["Home", "Kurtas", "Kurta K4417", "Size chart"]:
    screens.append(name)                # opening a screen pushes it
print("On the screen:", screens[-1])    # the top is the screen you see
print("Back leaves:", screens.pop())    # Back pops the top screen
print("On the screen:", screens[-1])    # the screen under it shows again
print("Back leaves:", screens.pop())
print("On the screen:", screens[-1])
'''

BACK_Q = '''# Home, Kurtas, Kurta K4417; Back; then Jeans; Back again
screens = []
for name in ["Home", "Kurtas", "Kurta K4417"]:
    screens.append(name)                # three screens opened: pushed
screens.pop()                           # Back
screens.append("Jeans")                 # a new screen opened: pushed
screens.pop()                           # Back again
print("On the screen:", screens[-1])    # the top is the screen you see
'''

UNDO = '''# Undo in a poster editor: a stack of changes
changes = []                            # the changes made, oldest first
for change in ['type "Sale"', "make it bold", "colour it red"]:
    changes.append(change)              # every change is pushed
    print("Done:", change)
print("Undo:", changes.pop())           # Undo takes back the newest first
print("Undo:", changes.pop())
print("Left:", changes)                 # only the oldest change remains
'''

VIEWED = '''# "Recently viewed": products pushed as they are viewed
viewed = []                             # the stack of products viewed
for product in ["Kurta", "Jeans", "Sneakers", "Cap"]:
    viewed.append(product)              # viewing a product pushes it
for product in viewed[::-1][:3]:        # from the top: the newest first
    print(product)                      # the app shows three of them
print(viewed)                           # the stack itself is not changed
'''

QUEUE = '''# the same three print jobs, kept as a stack and as a queue
jobs = ["Bill 1", "Bill 2", "Bill 3"]   # sent to the printer in order
stack = list(jobs)                      # a copy, used as a stack
queue = list(jobs)                      # a copy, used as a queue
print("The stack gives:", stack.pop())  # the last in comes out first
print("The queue gives:", queue.pop(0)) # the first in comes out first
print("Left:", stack, queue)
'''

UNDO_REDO = '''# Undo and Redo: two stacks
undo_stack, redo_stack = [], []         # changes done; changes taken back
for letter in "ABC":
    undo_stack.append(letter)           # typing pushes onto Undo
print(undo_stack, redo_stack)
for turn in range(2):                   # Undo, twice:
    redo_stack.append(undo_stack.pop()) # pop from Undo, push onto Redo
print(undo_stack, redo_stack)
undo_stack.append(redo_stack.pop())     # Redo: pop Redo, push Undo
print(undo_stack, redo_stack)
undo_stack.append("D")                  # a new change ...
redo_stack.clear()                      # ... empties Redo: no more Redo
print(undo_stack, redo_stack)
'''


def page_71():
    md = head('Online for 7.1: data structures and the stack', 'section 7.1', 'The book names the stack, its one '
              'open end and LIFO, with a shelf of T-shirts and a pile of plates; this page shows three stacks inside '
              'a shopping app, each as a picture and a short program, and goes beyond the syllabus to the queue and '
              'to Undo with Redo')

    md += more_on('7.1', 'stacks in an app')
    md += ('An app keeps many small stacks that you never see. Three of them are below. For each, ask the two '
           'questions of every stack: **where does a new item go, and which item comes out first?** The answer is '
           'always the same: a new item goes on the top, and the top item comes out first.\n\n')

    md += '### The Back button\n\n'
    md += ('Every screen you open is **pushed** onto a stack, and the screen on the top is the one you see. **Back '
           'pops** the top screen, and the screen under it shows again. So Back takes you through the screens in '
           'the reverse of the order you opened them: the last one opened is the first one closed.\n\n')
    md += site_fig('c07-back-screens.png', 'Four screens of a shopping app on a stack; Back pops the top one',
                   'Four screens opened, numbered in the order they were opened; Back pops screen 4, and screen 3 '
                   'is on the screen again.')
    body, r = shown(BACK)
    ok(r.out.split('\n') == ['On the screen: Size chart', 'Back leaves: Size chart', 'On the screen: Kurta K4417',
                             'Back leaves: Kurta K4417', 'On the screen: Kurtas'], r.out)
    md += body
    rq = run(BACK_Q)
    ok(rq.out == 'On the screen: Kurtas', rq.out)
    md += ('**Try it.** You open Home, Kurtas and Kurta K4417, press Back, then open Jeans, and press Back again. '
           'Which screen do you see?\n\n')
    md += fold(lined(BACK_Q) + '\n' + out_box(rq.out) + '\n*Why:* the first Back pops Kurta K4417; Jeans is pushed '
               'onto Kurtas and the second Back pops it, so Kurtas is the top again.\n')

    md += '### Undo\n\n'
    md += ('An editor pushes **every change** you make. **Undo pops** the newest change and takes it back; press it '
           'again and the change before that goes. The changes come off in the reverse of the order they were '
           'made, which is why Undo can never skip a change in the middle.\n\n')
    md += site_fig('c07-undo.png', 'Three changes on a stack; Undo pops the last one', 'Three changes to a poster, '
                   'the last one on the top; Undo pops "colour it red".')
    body, r = shown(UNDO)
    ok(r.out.split('\n')[-3:] == ['Undo: colour it red', 'Undo: make it bold', "Left: ['type \"Sale\"']"], r.out)
    md += body

    md += '### The recently viewed list\n\n'
    md += ('A shopping app **pushes** every product you look at. Its "Recently viewed" row shows the stack **from '
           'the top**: the product viewed last comes first. Showing the row pops nothing, so the stack stays as it '
           'was; that is the "display from the top" of section 7.3.\n\n')
    md += site_fig('c07-recently-viewed.png', 'Four products viewed, shown top first', 'Four products pushed in '
                   'the order they were viewed; the app shows the stack from the top, three at a time.')
    body, r = shown(VIEWED)
    ok(r.out.split('\n') == ['Cap', 'Sneakers', 'Jeans', "['Kurta', 'Jeans', 'Sneakers', 'Cap']"], r.out)
    md += body
    md += table(['The stack', 'What is pushed', 'What comes off, or is shown, first', 'The operation'], [
        ['Back', 'each screen opened', 'the screen opened last', 'pop'],
        ['Undo', 'each change made', 'the newest change', 'pop'],
        ['Recently viewed', 'each product looked at', 'the product viewed last', 'display from the top']])

    md += beyond('the queue, first in, first out, beside the stack', (
        'A **queue** is the other everyday line of items: the customers at a billing counter, or the bills sent to '
        'a printer. Items join at one end, the **rear**, and leave from the other, the **front**, so the item that '
        'came **first** goes **first**: **FIFO**, first in, first out. A stack is the opposite: one end only, and '
        'the last in goes first.\n\n'
        + table(['', 'Stack', 'Queue'], [
            ['The rule', 'LIFO: last in, first out', 'FIFO: first in, first out'],
            ['Items are added at', 'the top', 'the rear'],
            ['Items leave from', 'the top, the same end', 'the front, the other end'],
            ['With a Python list', '`append()` and `pop()`', '`append()` and `pop(0)`'],
            ['In the store', 'the plates in the café: the top one is used first',
             'the print jobs at the billing printer: the first sent is the first printed']])
        + 'The same three print jobs, kept both ways:\n\n' + shown(QUEUE)[0]
        + 'The queue is not in this year\'s syllabus; it is here so that you can tell the two apart. When a '
        'program pairs `append()` with `pop(0)`, it has made a queue, not a stack (the Exam Byte of section 7.3).'))
    rq = run(QUEUE)
    ok(rq.out.split('\n')[:2] == ['The stack gives: Bill 3', 'The queue gives: Bill 1'], rq.out)

    r = run(UNDO_REDO)
    rows = r.out.split('\n')
    ok(rows == ["['A', 'B', 'C'] []", "['A'] ['C', 'B']", "['A', 'B'] ['C']", "['A', 'B', 'D'] []"], rows)
    md += beyond('Undo and Redo with two stacks', (
        'Redo brings back a change that Undo took away. It needs a **second stack**. Undo pops the newest change '
        'from the Undo stack and **pushes it onto the Redo stack**; Redo pops it from there and pushes it back. A '
        'new change after an Undo empties the Redo stack: what was undone can no longer be redone. Each letter '
        'typed below is one change.\n\n'
        + site_fig('c07-undo-redo.png', 'The Undo and Redo stacks after typing, two Undos and one Redo',
                   'The two stacks after typing A, B and C; after two Undos; after one Redo.')
        + shown(UNDO_REDO)[0]
        + 'Line 7 is the whole of Undo, and line 9 the whole of Redo: one pop and one push, between two stacks. '
        'The printed chapter needs only one stack; this is how the apps you use keep both.'))

    at(UNDO_REDO, 7, 'redo_stack.append(undo_stack.pop())')
    at(UNDO_REDO, 9, 'undo_stack.append(redo_stack.pop())')
    write('more-7-1-data-structures-and-the-stack.md', md)


# ================================================================== 7.2 the operations
TABLE_STEPS = ['push 2400', 'push 3100', 'push 1800', 'pop', 'push 2750', 'pop', 'peek', 'pop', 'pop', 'pop']

FIXED = '''# a stack with room for MAX items, like a shelf for three boxes
MAX = 3                                 # the most items the stack can hold

def push(stack, item):                  # push only if there is room
    if len(stack) == MAX:               # full: no room for one more
        print("Overflow:", item, "not pushed")
    else:
        stack.append(item)

def pop_item(stack):                    # pop only if there is an item
    if len(stack) == 0:                 # empty: nothing to give
        print("Underflow")
        return None
    return stack.pop()

shelf = []                              # the stack, empty at the start
for amount in [2400, 3100, 1800, 2750]:
    push(shelf, amount)                 # four pushes, room for three
print(shelf)
for turn in range(4):                   # four pops, three items
    print(pop_item(shelf))
'''

PRACTICE_72 = [
    ([], ['push 5', 'push 8', 'pop', 'push 2', 'push 7', 'pop']),
    ([], ["push 'S'", "push 'M'", "push 'L'", 'pop', 'pop', "push 'XL'"]),
    ([10, 20, 30], ['pop', 'pop', 'push 40', 'peek']),
    ([], ['push 2400', 'pop', 'pop']),
    ([7], ['push 3', 'push 9', 'size', 'pop', 'peek']),
    (['K4417', 'K2210'], ["push 'K1001'", 'pop', 'pop', "push 'K3003'", 'peek']),
    ([], ['push 1', 'push 2', 'push 3', 'pop', 'push 4', 'pop', 'pop', 'empty?']),
    ([100, 200], ['pop', 'pop', 'pop', 'push 300']),
    ([], ["push 'A'", "push 'B'", "push 'C'", "push 'D'", 'pop', 'pop', "push 'E'"]),
    ([], ['push 5', 'push 10', 'pop', 'push 15', 'push 20', 'pop', 'size']),
]


def say(v):
    return 'underflow' if v == 'underflow' else c(repr(v))


def stack_words(s):
    return 'empty' if not s else ', '.join(c(repr(x)) for x in s) + f' (the top is {c(repr(s[-1]))})'


def page_72():
    md = head('Online for 7.2: the operations', 'section 7.2', 'The book runs ten operations on the store\'s order '
              'amounts, in Figure 7.1 and Table 7.3; this page draws the height of the stack through those ten '
              'steps, puts underflow beside overflow, and has ten "the stack after these operations" questions')
    md += book_fig('c07-push-pop-v3.png', 'Seven operations on a stack of order amounts', 'Figure 7.1, larger: '
                   'each push puts the new item (shaded) on the top and gives None; each pop gives the top item '
                   'back; the peek gives the top item (outlined) and leaves it there.')
    md += see_it(SEE, 'the stack', 'has the buttons push, pop, peek, "is it empty?" and size. It draws the stack '
                 'standing up beside the Python list, writes under each step what it gives, and shows the underflow '
                 'message when you pop an empty stack.')

    stack_after, gave = sim([], TABLE_STEPS)
    ok(stack_after == [] and gave == [1800, 2750, 3100, 3100, 2400, 'underflow'], gave)
    sizes = [0]
    for k in range(1, len(TABLE_STEPS) + 1):
        sizes.append(len(sim([], TABLE_STEPS[:k])[0]))
    ok(sizes == [0, 1, 2, 3, 2, 3, 2, 2, 1, 0, 0], sizes)
    pushes = sum(op.startswith('push') for op in TABLE_STEPS)
    real_pops = sum(1 for g in gave if g != 'underflow') - 1          # the peek gave 3100 too
    ok(pushes == 4 and real_pops == 4)
    md += explained('the height of the stack')
    md += ('Count the items on the stack after each step of Table 7.3 and draw the counts as a graph. Every push '
           'lifts the line by one, every pop lowers it by one, and the peek leaves it level. The line can never go '
           'below 0: the pop of step 10 finds nothing to give, and the height stays 0. **That flat end is '
           'underflow.**\n\n')
    md += site_fig('c07-height-graph.png', 'The number of items on the stack after each of the ten steps',
                   'The height of the stack through the ten steps of Table 7.3, from a run of the steps.')
    top = max(sizes)
    peaks = [k for k, s in enumerate(sizes) if s == top]
    ok(top == 3 and peaks == [3, 5])
    level = [k for k in range(1, 11) if sizes[k] == sizes[k - 1]]
    ok(level == [7, 10], level)
    qs = [
        ('What is the most items the stack ever holds, and after which steps?',
         f'{top}, after steps {peaks[0]} and {peaks[1]}: the two highest points of the graph.'),
        ('At which two steps does the line stay level, although an operation is done? Why?',
         f'Steps {level[0]} and {level[1]}. Step {level[0]} is a peek, which takes nothing off; step {level[1]} is '
         'a pop on an empty stack, which has nothing to take.'),
        ('How many items are on the stack after step 6, and which is the top?',
         f'{sizes[6]}: 2400 and 3100, with 3100 on the top (Table 7.3, row 6).'),
        ('Four pushes and four pops leave the stack empty. Why does the fifth pop not take the height to −1?',
         'A stack cannot hold fewer than no items. The fifth pop finds the stack empty: that is underflow, and a '
         'program must test for it before it pops.'),
        ('If step 10 were "push 900" instead of "pop", how high would the line end?',
         f'At {len(sim([], TABLE_STEPS[:9] + ["push 900"])[0])}: the stack was empty after step 9, and a push '
         'lifts the line by one.'),
    ]
    for i, (q, a) in enumerate(qs, 1):
        md += f'**{i}.** {q}\n\n' + fold(a)

    md += explained('underflow and overflow, side by side')
    md += site_fig('c07-under-over.png', 'Underflow: pop on an empty stack; overflow: push on a full stack',
                   'Underflow is a pop (or a peek) with no item to give; overflow is a push with no room left.')
    md += table(['', 'Underflow', 'Overflow'], [
        ['The operation', 'a pop or a peek', 'a push'],
        ['When', 'the stack is empty', 'the stack is full'],
        ['On a stack kept in a Python list', '`IndexError`, unless the program tests first',
         'does not happen: the list grows while the computer has memory'],
        ['The test before it', '`if len(stack) == 0:`', '`if len(stack) == MAX:`, only for a stack of a fixed '
         'size'],
        ['In the papers', 'every 3-mark stack question: the message for an empty stack',
         'only as a definition']])
    r = run(FIXED)
    ok(r.out.split('\n') == ['Overflow: 2750 not pushed', '[2400, 3100, 1800]', '1800', '3100', '2400',
                             'Underflow', 'None'], r.out)
    md += beyond('a stack of fixed size, which can overflow', (
        'A Python list never fills up, so a stack kept in one cannot overflow. A stack with a fixed number of '
        'places can: a shelf with room for three boxes, or the memory a small device sets aside. The program '
        'below gives its stack a size, `MAX = 3`, and tests both ends: `len(stack) == MAX` before a push, and '
        '`len(stack) == 0` before a pop.\n\n' + shown(FIXED)[0]
        + 'The fourth push finds the shelf full: overflow (line 6). The fourth pop finds it empty: underflow '
        '(line 12), and the function returns `None`, which line 21 prints.'))

    md += practice('the stack after these operations')
    md += ('Work each list of operations by hand, from left to right, then open the answer. Write the stack from '
           'the bottom to the top, and what each pop, peek, size or "is it empty?" gave, in order. Every answer '
           'below was worked by Python.\n\n')
    for i, (start, ops) in enumerate(PRACTICE_72, 1):
        after, gave = sim(start, ops)
        st = 'an empty stack' if not start else 'the stack ' + ', '.join(c(repr(x)) for x in start) + \
            ' (bottom to top)'
        md += f'**{i}.** Start with {st}. Then: ' + ', '.join(c(o) for o in ops) + '.\n\n'
        why = ''
        if 'underflow' in gave:
            why = ' The underflow is a pop or a peek on an empty stack: it gives nothing and changes nothing.'
        md += fold(f'The stack: {stack_words(after)}. In order, they gave: {", ".join(say(g) for g in gave)}.{why}')
    # the answers asserted by hand as well, for three of them
    ok(sim(*PRACTICE_72[0]) == ([5, 2], [8, 7]))
    ok(sim(*PRACTICE_72[3]) == ([], [2400, 'underflow']))
    ok(sim(*PRACTICE_72[7]) == ([300], [200, 100, 'underflow']))
    at(FIXED, 6, 'Overflow'); at(FIXED, 12, 'Underflow'); at(FIXED, 21, 'print(pop_item(shelf))')
    write('more-7-2-the-operations.md', md)


# ================================================================== 7.3 a stack with a list
TUPLES = '''# a stack of orders, each a tuple (order ID, amount)
orders = []                              # the stack
orders.append(("A101", 2400))            # push whole records
orders.append(("A102", 3100))
orders.append(("A103", 1800))
top = orders[-1]                         # peek: the newest order
print("Top:", top, "amount", top[1])     # one field of the top record
order_id, amount = orders.pop()          # pop gives the record: unpack it
print("Popped", order_id, amount)
print(orders)                            # two records are left
'''

DICTS = '''# a stack of returns, each a dictionary
returns = []                                         # the stack
returns.append({"code": "K4417", "size": "M"})       # push a record
returns.append({"code": "K2210", "size": "L"})
print(returns[-1]["code"])              # peek, then read one field
item = returns.pop()                    # pop the whole dictionary
print(item["size"], len(returns))       # its field, and the size left
'''

TIMED = '''# pop() against pop(0): the time to empty a long list
import time

def time_to_empty(end, n):          # pop n items from one end of n items
    items = list(range(n))          # a list of n numbers
    start = time.perf_counter()
    while items:
        if end == "top":
            items.pop()             # the end: nothing else moves
        else:
            items.pop(0)            # the front: all the rest move down
    return time.perf_counter() - start

for n in [20000, 80000]:
    top = time_to_empty("top", n)
    front = time_to_empty("front", n)
    print(n, "items:  pop()", round(top, 4), "s   pop(0)",
          round(front, 4), "s")
'''

QUEUE_OR_STACK = '''# append() with pop(): a stack; append() with pop(0): a queue
items = []
for amount in [2400, 3100, 1800]:
    items.append(amount)              # the same three pushes
print(items.pop())                    # the end: the last one in
items.append(1800)                    # put it back on the top
print(items.pop(0))                   # the front: the first one in
print(items)                          # the rest moved down one place
'''

MIDDLE = '''# one line in the middle breaks the stack's rule
orders = [2400, 3100]
orders.insert(1, 1800)            # put in the middle: not a push
orders.append(2750)               # a real push
while orders:                     # pop them all
    print(orders.pop(), end=" ")  # in the order they come out
print()
'''

ASKS = [
    ('S = [5, 10, 15]\nS.append(S.pop() + S.pop())\nprint(S)\n',
     'the first `pop()` gives 15 and the second 10; their sum, 25, is pushed onto the 5 that is left.'),
    ('S = []\nfor n in range(1, 5):\n    S.append(n * n)\nprint(S.pop(), S[-1], len(S))\n',
     'the loop pushes 1, 4, 9 and 16. The pop gives 16; then the top is 9 and three items are left.'),
    ('S = ["S", "M", "L"]\nx = S.pop()\nS.append("XL")\nS.append(x)\nprint(S)\n',
     '"L" is popped and kept in `x`; "XL" is pushed, then "L" again, on the top.'),
    ('S = [1, 2, 3]\nprint(S.append(4), S)\n',
     '`append()` changes the list and gives `None`; by the time `S` is printed, 4 is on it.'),
    ('S = [2400, 3100]\nS = S.append(1800)\nprint(S)\n',
     '`append()` gives `None`, and `S =` keeps that `None`: the stack is lost (the Exam Byte of section 7.3).'),
    ('S = [3, 6, 9]\nwhile len(S) > 1:\n    S.pop()\nprint(S, S[-1])\n',
     'the loop pops while more than one item is left, so it stops with one item, the bottom.'),
    ('S = []\nfor ch in "POP":\n    S.append(ch)\nprint(S.pop() + S.pop() + S.pop())\n',
     'the pops give the letters last first, "P", "O", "P": the word reversed, which for "POP" is the same word.'),
    ('S = [4, 8]\nS.append(S[-1] * 2)\nS.append(len(S))\nprint(S)\n',
     '`S[-1] * 2` is 16, pushed; then `len(S)` is 3, pushed.'),
    ('S = [1, 2, 3, 4]\nfor item in S[::-1]:\n    print(item, end=" ")\nprint(len(S))\n',
     '`S[::-1]` is a reversed copy, so the loop shows the top first and pops nothing: `len(S)` is still 4.'),
    ('S = [7]\nprint(S.pop())\nprint(S.pop())\n',
     'the first pop takes the only item; the second finds the list empty and Python stops with `IndexError` on '
     'line 3. A test for empty before the pop would prevent it.'),
]
ASK_OUT = ['[5, 25]', '16 9 3', "['S', 'M', 'XL', 'L']", 'None [1, 2, 3, 4]', 'None', '[3] 3', 'POP',
           '[4, 8, 16, 3]', '4 3 2 1 4']


def page_73():
    md = head('Online for 7.3: a stack with a list', 'section 7.3', 'The book keeps the stack in a list with its '
              'top at the end, and guards every pop (Figures 7.2 and 7.3); this page puts whole records on the '
              'stack, times `pop(0)` against `pop()`, draws why the end is the right end, and has ten "what does it '
              'print?" questions')
    md += book_fig('c07-list-upright-v1.png', 'The list orders standing up, index 0 at the bottom', 'Figure 7.2, '
                   'larger: the list `orders` standing up; index 0 at the bottom, `[-1]` always at the top.', 300)
    md += book_fig('c07-guard-v4.png', 'Test first, or try and catch: two flowcharts', 'Figure 7.3, larger: test '
                   'first asks before it pops; try and catch pops at once and catches the IndexError of an empty '
                   'stack.')

    md += more_on('7.3', 'a stack of records')
    md += ('The items of a stack need not be single numbers. A **record**, a tuple or a dictionary that holds the '
           'fields of one order or one product, goes on and comes off **whole**: `append()` pushes the whole '
           'record and `pop()` gives the whole record back. A field is read after the record is reached, as '
           '`stack[-1][1]` for a tuple or `stack[-1]["code"]` for a dictionary.\n\n')
    md += '### Tuples\n\n'
    body, r = shown(TUPLES)
    ok(r.out.split('\n') == ["Top: ('A103', 1800) amount 1800", 'Popped A103 1800',
                             "[('A101', 2400), ('A102', 3100)]"], r.out)
    md += body
    md += ('Line 8 **unpacks** the record that `pop()` gives into two names in one step (Chapter 2). The same '
           'lines, done one at a time on the three records of lines 3 to 5:\n\n')
    o = [('A101', 2400), ('A102', 3100), ('A103', 1800)]
    rows = [['`orders[-1]`', c(repr(o[-1])), 'unchanged'],
            ['`orders[-1][1]`', c(repr(o[-1][1])), 'unchanged'],
            ['`orders[0][0]`', c(repr(o[0][0])) + ': the bottom record, which a stack does not reach', 'unchanged'],
            ['`orders.pop()`', c(repr(o[-1])), 'two records'],
            ['`len(orders)`', '`3`', 'unchanged']]
    g = {}
    exec('orders = [("A101", 2400), ("A102", 3100), ("A103", 1800)]', g)
    ok(g['orders'][-1] == o[-1] and g['orders'][-1][1] == 1800 and g['orders'][0][0] == 'A101')
    md += table(['The line, on the three records', 'What it gives', '`orders` after it'], rows)
    md += '### Dictionaries\n\n'
    body, r = shown(DICTS)
    ok(r.out.split('\n') == ['K2210', 'L 1'], r.out)
    md += body
    md += ('CBSE 2026 asked for exactly this: a stack of gadgets, each a dictionary, with a push only when '
           '`gadget["Price"]` passes a test. The field is read by its key; what is pushed is the whole record.\n\n')

    md += more_on('7.3', '`pop(0)` timed against `pop()` on a long list')
    md += ('The book says that `pop()` at the end moves no other item, while `pop(0)` at the front must move every '
           'other item one place. For three orders the difference is too small to see. The program below empties '
           'a long list both ways and measures the time each takes.\n\n')
    r = run(TIMED)
    rows = r.out.split('\n')
    ok(len(rows) == 2)
    tt = [(float(x.split()[3]), float(x.split()[6])) for x in rows]
    ok(all(front > top for top, front in tt), tt)
    ok(tt[1][1] > 4 * tt[0][1], ('pop(0) grows faster than the list', tt))
    md += lined(TIMED) + '\n' + out_box(r.out, 'Output (the times on the computer that made this page)') + '\n'
    a, b = tt[1][0] / tt[0][0], tt[1][1] / tt[0][1]
    ok(b > 2 * a, (a, b))
    md += (f'With four times as many items, `pop()` took {a:.0f} times as long here: it does about the same small '
           f'step for each item. `pop(0)` took {b:.0f} times as long, because every pop also moves all the items '
           'left behind it, and the longer the list, the more there are to move. Your times will differ from these; '
           'the pattern will not. That is why the top of a list stack is its **end**.\n\n')

    md += explained('`pop()` against `pop(0)`: what moves')
    md += site_fig('c07-pop-ends.png', 'pop() takes the top and nothing moves; pop(0) takes the bottom and the '
                   'others move down', '`pop()`: the top leaves and nothing else moves. `pop(0)`: the bottom '
                   'leaves and every other item moves down one place.')
    body, r = shown(QUEUE_OR_STACK)
    ok(r.out.split('\n') == ['1800', '2400', '[3100, 1800]'], r.out)
    md += body
    md += ('Line 5 pops from the end and gives 1800, the last one in: a stack. Line 7 pops from the front and '
           'gives 2400, the first one in: a **queue** (the Beyond of section 7.1). Pushing and popping must work '
           'at the **same end**, or the list is not a stack.\n\n')

    md += explained('a stack is a list used with discipline')
    md += ('A list allows a great deal: reading any index, putting an item in the middle, sorting. A stack allows '
           'only three things at its top: push, pop and peek. **The list becomes a stack because the program '
           'promises to use only those three.** Each other line in the table is legal Python, and each breaks the '
           'promise.\n\n')
    md += table(['The line', 'Allowed on a list?', 'Allowed on a stack?', 'Why'], [
        ['`orders.append(x)`', 'yes', 'yes', 'push'],
        ['`orders.pop()`', 'yes', 'yes', 'pop'],
        ['`orders[-1]`', 'yes', 'yes', 'peek'],
        ['`orders[0]`', 'yes', 'no', 'reads the bottom item'],
        ['`orders.insert(1, x)`', 'yes', 'no', 'puts an item in the middle'],
        ['`orders.pop(0)`', 'yes', 'no', 'takes the bottom item: a queue'],
        ['`orders.remove(3100)`', 'yes', 'no', 'takes an item from wherever it is'],
        ['`orders.sort()`', 'yes', 'no', 'changes the order of the items']])
    body, r = shown(MIDDLE)
    ok(r.out == '2750 3100 1800 2400', r.out)
    md += body
    md += ('1800 was added third, yet it comes out third, not second: the `insert()` of line 3 put it under 3100. '
           'Kept as a stack, with `append(1800)`, the pops would give `2750 1800 3100 2400`. One line in the middle '
           'and the last-in, first-out order is gone.\n\n')

    md += see_it(SEE, 'the stack', 'pushes and pops with buttons and shows the stack and the Python list side by '
                 'side, `[-1]` marked at the top, with the underflow message on an empty stack. Its switch '
                 '`pop()` / `pop(0)` shows the queue of the section above.')

    md += practice('what does it print?')
    md += ('Work out each output by hand first, then open the answer. The code has no comments here: a comment would '
           'give the answer away. Every output was made by Python.\n\n')
    for i, (src, why) in enumerate(ASKS, 1):
        err = i == len(ASKS)
        q, r = ask(i, '', src, why, err)
        if not err:
            ok(r.out == ASK_OUT[i - 1], (i, r.out))
        else:
            ok(r.out == '7' and r.msg == 'IndexError: pop from empty list' and r.line == 3, (r.out, r.msg))
        md += q
    at(TUPLES, 8, 'orders.pop()'); at(QUEUE_OR_STACK, 5, 'items.pop())'); at(QUEUE_OR_STACK, 7, 'pop(0)')
    at(MIDDLE, 3, 'insert(1, 1800)')
    write('more-7-3-a-stack-with-a-list.md', md)


if __name__ == '__main__':
    page_71()
    page_72()
    page_73()
    print(checks[0], 'checks')
