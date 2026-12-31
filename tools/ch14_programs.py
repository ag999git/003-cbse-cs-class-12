"""Two pages of Part D, Chapter 14, Online for 14.2 (step 5b, 31 Dec 2026; plan part-d-online-plan-v1.md, 3.1):
- program-15-in-full.md: Program 15 of Table 14.2, the case program on an order ID, as one whole entry A to H,
  its program with comments and three runs;
- program-14-two-more-tasks.md: Program 14 (section 14.2 of the book) with two more functions, add_product() and
  change_price(), and three runs. The book's own four functions are not printed again (printed text stays in the
  book): they are read from the chapter and run with the new code.
Every output is made here by running the code with Python 3.12, with the typed inputs shown after their prompts.
Program 15's first run is checked against the outputs of the workbook's Program 15 (case_programs_v1.json).
Run: py -3.12 -X utf8 tools/ch14_programs.py"""
import contextlib
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJ = ROOT.parents[1]
CH14 = PROJ / '01-chapters' / 'ch14-practical-file'
OUT = ROOT / 'book' / 'practical' / '014-practical-file'
FAILS = []


def ok(cond, what):
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


def run(src, typed):
    """Run src with these typed lines; the screen as the student sees it (each typed value after its prompt)."""
    feed = iter(typed)
    buf = io.StringIO()

    def fake_input(prompt=''):
        value = next(feed)
        buf.write(prompt + value + '\n')
        return value

    with contextlib.redirect_stdout(buf):
        exec(compile(src, '<program>', 'exec'), {'input': fake_input, '__name__': '__main__'})
    left = list(feed)
    ok(not left, ('inputs not used', left))
    return buf.getvalue().rstrip('\n')


def short(src, name):
    for i, line in enumerate(src.split('\n'), 1):
        ok(len(line) <= 72, (name, i, len(line), line))


# ------------------------------------------------------------------ Program 15
P15 = '''# Program 15: a case program on an order ID
# An ID is five parts joined by "-": where the order came from,
# the year, the city, the order number and the size.

def valid(oid):                         # task 8: is its shape right?
    parts = oid.split("-")
    return (len(parts) == 5
            and len(parts[1]) == 4 and parts[1].isdigit()
            and len(parts[3]) == 4 and parts[3].isdigit())

order_id = input("Order ID: ").strip().upper()
if not valid(order_id):                 # test the shape before indexing
    print("Not a valid order ID:", order_id)
else:
    print("Length:", len(order_id))                  # task 1
    parts = order_id.split("-")                      # task 2
    print("Parts:", parts)
    print("City:", parts[2], "Size:", parts[4])      # task 3
    number = int(parts[3])                           # task 4: "0457"
    print("Order number:", number, "Next:", number + 1)
    letters = digits = 0                             # task 5: one loop
    for ch in order_id:
        if ch.isalpha():
            letters = letters + 1
        elif ch.isdigit():
            digits = digits + 1
    print("Letters:", letters, "Digits:", digits)
    print("From the app:", order_id.startswith("APP"))     # task 6
    print("Size L:", "-".join(parts[:4] + ["L"]))          # task 7
print("Task 8:")
for test in ["WEB-2027-BOM-0012-M", "WEB-2027-BOM-12-M", "hello"]:
    print(test, valid(test))
'''
RUNS15 = [('the store\'s own ID', ['APP-2026-DEL-0457-XL']),
          ('an ID typed in small letters, with a space after it', ['web-2027-bom-0012-m ']),
          ('an unusual input: an order number of three digits', ['APP-2026-DEL-457-XL'])]


def page15():
    short(P15, 'P15')
    outs = [run(P15, typed) for _, typed in RUNS15]
    # run 1 must print what the workbook's "Check your output" gives for each task
    case = next(c for c in json.loads((CH14 / 'tools' / 'online' / 'case_programs_v1.json').read_text(
        encoding='utf-8')) if c['id'] == 't15') if (CH14 / 'tools' / 'online' / 'case_programs_v1.json').exists() \
        else None
    ok(case, 'case_programs_v1.json has t15')
    if case:
        c = case['checks']
        lines = outs[0].split('\n')
        want = [f'Length: {c[0]}', f'Parts: {c[1]}', 'City: ' + c[2].replace(' ', ' Size: '),
                'Order number: ' + c[3].replace(' ', ' Next: '),
                'Letters: ' + c[4].split(', ')[0].split()[1] + ' Digits: ' + c[4].split(', ')[1].split()[1],
                f'From the app: {c[5]}', f'Size L: {c[6]}']
        ok(lines[1:8] == want, ('run 1 against the workbook', lines[1:8], want))
        ok(', '.join(ln.split()[-1] for ln in lines[-3:]) == c[7], ('task 8', lines[-3:], c[7]))
    ok('Not a valid order ID: APP-2026-DEL-457-XL' in outs[2], 'run 3 refused')
    ok('Length: 19' in outs[1] and 'From the app: False' in outs[1], 'run 2')
    t = ['# Program 15 in full: the order ID', '',
         '*Chapter 14 · Section 14.2 · Program 15 of Table 14.2 as one whole entry of the practical file, parts A to '
         'H, in the shape of Program 14 in the book. Every output below was made by running the program with '
         'Python 3.12. Do the entry yourself first, in the [workbook](workbook/t15-case-order-id.md); then compare.*',
         '', '> **A · Program 15: a case program on an order ID.** Date: 13-08-2026', '>',
         '> **B · Aim.** The store\'s app gives every order an ID such as `APP-2026-DEL-0457-XL`: where the order came '
         'from, the year, the city, the order number and the size, joined by `-`. To do seven tasks on the ID with '
         'the string methods of Class XI, and to write a function, `valid()`, that says whether an ID has the right '
         'shape.', '>',
         '> **C · Input and output.** Input: an order ID. Output: its length, its parts, the city and the size, the '
         'order number and the next one, the counts of letters and digits, whether it came from the app, the ID with '
         'the size L; or a message if the ID is not valid. Then `valid()` on the three IDs of task 8.', '>',
         '> **D · Steps.** (1) Write `valid()`: split the ID at each `-`; it is valid only if there are five parts and '
         'the second and fourth are four digits. (2) Read the ID; if it is not valid, say so and do no task. '
         '(3) Tasks 1 to 4: `len()`, `split()`, two parts by index, the order number by `int()`. (4) Task 5: one loop '
         'with `isalpha()` and `isdigit()`. (5) Task 6 by `startswith()`; task 7: the first four parts and `"L"`, '
         'joined again by `"-".join()`. (6) Test `valid()` on the three IDs of task 8.', '',
         '**E · Program.**', '', '```python', P15.rstrip('\n'), '```', '',
         '**F · Output.** Three runs. The workbook\'s data is one fixed ID; this entry reads the ID instead, so that '
         'it can be tested on a normal input and an unusual one, as part F asks.', '']
    for i, ((what, _), out) in enumerate(zip(RUNS15, outs), 1):
        t += [f'Run {i}, {what}:', '', '```text', out, '```', '']
    t += ['> **G · What I learnt.** `split()` gives strings, so the order number `"0457"` must go through `int()` '
          'before 1 can be added, and `int()` drops the zero in front. Testing the shape first with `valid()` means '
          'a wrong ID never reaches the tasks: run 3 gets a message, and an ID such as `hello`, one part only, '
          'can never stop the program with an `IndexError` at `parts[2]`. '
          '`strip()` and `upper()` make run 2\'s ID match.', '>',
          '> **H · Teacher\'s remark and sign.** ______________________', '',
          '**The flowchart of task 8**, `valid()`, is on the page [The flowcharts of the 15 '
          'programs](flowcharts.md#15-program-15-task-8-is-an-order-id-valid).', '',
          '**Why the program is written this way.**', '',
          '- **Each task under a comment with its number.** The examiner may set one task; the comment shows where it '
          'is, and documentation is 20% of the program\'s marks (Table 14.5 of the book).',
          '- **`valid()` returns, it does not print.** Its answer is used twice: to guard the tasks, and in the test '
          'of task 8.',
          '- **One loop for two counts** (task 5), with `elif`: a character is a letter or a digit, never both, and '
          '`-` is neither.', '']
    return '\n'.join(t)


# ------------------------------------------------------------------ Program 14 with two more tasks
NEW14 = '''def add_product(items, code, name, price, stock):   # task 5
    if code in items:
        print("Code", code, "is already used")     # never overwrite
    else:
        items[code] = [name, price, stock]         # a new key
        print("Added", code)

def change_price(items, code, price):               # task 6
    if code not in items:
        print("No product", code)
    elif price <= 0:
        print("A price must be more than 0")
    else:
        items[code][1] = price                     # place 1: price
        print("New price of", code, "is", price)
'''
MAIN14 = '''print("Add a product")
code = input("Code: ").upper()
name = input("Name: ")
price = int(input("Price: "))
stock = int(input("Number in stock: "))
add_product(products, code, name, price, stock)
print("Change a price")
code = input("Code: ").upper()
change_price(products, code, int(input("New price: ")))
show_all(products)                     # the dictionary after both
print("Value of the stock:", stock_value(products))
'''
RUNS14 = [('a new product, and a new price for the kurta', ['C450', 'Cap', '299', '15', 'k101', '949']),
          ('a code that is already used, and a code that is not there', ['K101', 'Kurta', '999', '3', 'X999', '500']),
          ('a price of 0', ['B120', 'Belt', '349', '8', 'T112', '0'])]


def book14():
    """The book's products dictionary and its four functions, from the chapter's Program 14 (its main part left out)."""
    md = sorted(CH14.glob('ch14-practical-file-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name)[1]))[-1]
    m = re.search(r'```python \{[^}]*label=products\.py\}\n(.*?)```', md.read_text(encoding='utf-8'), re.S)
    ok(m, ('Program 14 in', md.name))
    lines = m[1].rstrip('\n').split('\n')
    cut = max(i for i, ln in enumerate(lines) if ln.startswith('    return') or ln.startswith('        return')) + 1
    return '\n'.join(lines[:cut]) + '\n', md.name


def page14():
    base, mdname = book14()
    ok('def stock_value' in base and 'def show_all' in base and 'show_all(products)\n' not in base, 'the book part')
    short(NEW14 + MAIN14, 'P14')
    src = base + '\n' + NEW14 + '\n' + MAIN14
    outs = [run(src, typed) for _, typed in RUNS14]
    ok('Added C450' in outs[0] and 'New price of K101 is 949' in outs[0], 'run 1')
    ok('Code K101 is already used' in outs[1] and 'No product X999' in outs[1], 'run 2')
    ok('A price must be more than 0' in outs[2] and 'T112 T-shirt 499 20' in outs[2], 'run 3')
    v1 = 28263 - 899 * 12 + 949 * 12 + 299 * 15
    ok(f'Value of the stock: {v1}' in outs[0], ('run 1 value', v1))
    t = ['# Program 14 with two more tasks', '',
         '*Chapter 14 · Section 14.2 · Program 14 of the book, the store\'s product dictionary, with two more '
         'functions: one adds a product, one changes a price. The four functions of the book, the dictionary and '
         'their comments are not printed again: they are the same as in section 14.2, and the runs below join them '
         'to the new code. Every output was made by running the program with Python 3.12.*', '',
         '**The two tasks.** 5: add a product, but never over a code that is already used. 6: change the price of '
         'a product, but only of a product that is there, and only to a price more than 0. Each function gives a '
         'message when the code is not right, the same way `show_one()` does.', '',
         '**Before you read on,** write the two functions yourself, and add the steps to part D: (6) add a product '
         'if its code is new; (7) change a price if the code is there and the price is more than 0.', '',
         '## The two functions', '',
         'Put them after `stock_value()`, before the main part.', '', '```python', NEW14.rstrip('\n'), '```', '',
         '## The main part', '',
         'It takes the place of the book\'s four last lines: it reads a product to add and a price to change, then '
         'shows the dictionary and the value of the stock again.', '',
         '```python', MAIN14.rstrip('\n'), '```', '',
         '## Three runs', '']
    for i, ((what, _), out) in enumerate(zip(RUNS14, outs), 1):
        t += [f'Run {i}, {what}:', '', '```text', out, '```', '']
    t += ['## What the two functions teach', '',
          '- **`items[code] = [...]` adds a key, or replaces its value.** A dictionary does not warn: that is why '
          '`add_product()` tests `code in items` first. Without the test, run 2 would have replaced the kurta.',
          '- **`items[code][1] = price` changes the list inside the dictionary.** The list is the value; place 1 is '
          'the price, as in `stock_value()`.',
          '- **The function changes the caller\'s dictionary.** `items` and `products` name the same dictionary, '
          'so `show_all(products)` shows the change; nothing is returned (Chapter 3, section 3.9 of the book).',
          '- **`if`, `elif`, `else` in `change_price()`:** the tests go in order, so a code that is not there is '
          'refused before its price is looked at.']
    return '\n'.join(t).rstrip('\n') + '\n'


def main():
    (OUT / 'program-15-in-full.md').write_text(page15() + '\n', encoding='utf-8')
    (OUT / 'program-14-two-more-tasks.md').write_text(page14(), encoding='utf-8')
    print('2 pages written;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
