"""Chapter 6 Binary files and CSV files, the section pages 6.1 to 6.5 (30 Dec 2026; online plan v1, O6-1 to O6-12
approved). Each page keeps the items its printed "Online for 6.x" paragraph promises, by their printed names, and the
review's additions of the plan's section 3. Every output and every file is made by running Python; every fact the text
states about one is asserted.
Run:  py -3.12 -X utf8 tools/ch06_pages_a.py   (from the repository folder; ch06_figures.py first)."""
import json
import pickle
import pickletools

import ch06_common as K
from ch06_common import (CUSTOMERS, D, beyond, book_fig, c, checks, explained, file_box, fold, head, lined, more_on,
                         ok, out_box, practice, run, run_f, see_it, site_fig, table, write)


# ------------------------------------------------------------------ shared by both page generators
def trace_link(what):
    """The Trace it yourself item: a link once the page is made (step 4 of the plan), a note until then."""
    page = 'practice-trace-it-yourself.md'
    if (D / page).exists():
        return f'## Trace it yourself\n\nThe page [Trace it yourself]({page}) {what}\n\n'
    return f'## Trace it yourself\n\nThe page *Trace it yourself* {what} (it is being made).\n\n'


def shown(src, files=None, typed=(), showfile=None, title=None, err=False):
    """A program, its output (or its error) and, if asked, a file after the run, all from one real run."""
    r = run_f(src, files, typed=typed)
    ok(bool(r.msg) == err, (src, r.msg))
    md = lined(src, title) + '\n'
    md += out_box(r.screen(), 'Output' if not err else 'Output and error') + '\n'
    for n in ([showfile] if isinstance(showfile, str) else showfile or []):
        md += file_box(n, r.files[n], 'after the run')
    return md, r


def task(i, text, src, files, typed=(), showfile=None, why=''):
    """A practice task: the question, its data file, and the answer (run) below a fold."""
    md = f'**{i}.** {text}\n\n'
    for n, v in (files or {}).items():
        md += file_box(n, v)
    body, r = shown(src, files, typed, showfile)
    md += fold(body + (f'*Why:* {why}\n' if why else ''))
    return md, r


CUST = {'Customers.dat': CUSTOMERS}
SEEIT = 'see-it-the-binary-file.md'


# ================================================================== 6.1 binary files and pickle
WORDS = {'PROTO': 'the version of the pickle format', 'FRAME': 'how many bytes the object takes after this',
         'EMPTY_LIST': 'make a new, empty list', 'EMPTY_TUPLE': 'make a new, empty tuple',
         'EMPTY_DICT': 'make a new, empty dictionary', 'MARK': 'the items start here',
         'MEMOIZE': 'remember the object just made', 'BININT1': 'a whole number from 0 to 255, in one byte',
         'BININT2': 'a whole number from 256 to 65535, in two bytes', 'SHORT_BINUNICODE': 'a string; the next byte '
         'gives its length', 'APPENDS': 'put the items since the mark into the list',
         'TUPLE3': 'make a tuple of the three items above', 'SETITEMS': 'put the key–value pairs since the mark '
         'into the dictionary', 'STOP': 'the object is complete'}


def ops_table(obj):
    b = pickle.dumps(obj)
    ops = list(pickletools.genops(b))
    rows = []
    for k, (op, arg, pos) in enumerate(ops):
        end = ops[k + 1][2] if k + 1 < len(ops) else len(b)
        ok(op.name in WORDS, op.name)
        shown_arg = '' if arg is None or op.name in ('PROTO', 'FRAME') else f' {arg!r}'
        rows.append([f'{pos}', f'`{b[pos:end].hex(" ").upper()}`', f'`{op.name}`', WORDS[op.name] + shown_arg])
    return b, table(['Byte', 'Hex', 'Code', 'What it says'], rows, 'rlll')


THREE_ROUTES = [
    ('write(customer)', '''# route 1: write the list itself
customer = [101, "Asha", 250]
with open("Customer.txt", "w") as f:
    f.write(customer)
'''),
    ('write(str(customer))', '''# route 2: write the list as a string
customer = [101, "Asha", 250]
with open("Customer.txt", "w") as f:
    f.write(str(customer))
with open("Customer.txt") as f:
    back = f.read()
print(back, type(back))
print(back[2])
'''),
    ('pickle.dump(customer, f)', '''# route 3: pickle the list
import pickle
customer = [101, "Asha", 250]
with open("Customer.dat", "wb") as f:
    pickle.dump(customer, f)
with open("Customer.dat", "rb") as f:
    back = pickle.load(f)
print(back, type(back))
print(back[2])
''')]

UNSAFE = '''# a pickle that runs code when it is loaded (here it only prints)
import pickle

class Trick:
    def __reduce__(self):
        return (print, ("This line ran inside load()!",))

data = pickle.dumps(Trick())
print("Loading ...")
obj = pickle.loads(data)
print(obj)
'''

JSON_SRC = '''# the same record as JSON, a text form
import json
customer = [101, "Asha", 250]
with open("Customer.json", "w") as f:
    json.dump(customer, f)
with open("Customer.json") as f:
    back = json.load(f)
print(back, back[2] + 50)
print(json.loads(json.dumps((101, "Asha", 250))))
'''


def page_61():
    md = head('Online for 6.1: binary files and `pickle`', 'section 6.1', 'The book shows one record pickled into '
              '`Customers.dat` and back, as Figure 6.1; this page tries three ways to keep the record, reads the '
              'bytes of a pickled list, tuple and dictionary, and goes beyond the syllabus to unsafe pickles and JSON')
    md += book_fig('c06-pickling-v1.png', 'Pickling and unpickling one record', 'Figure 6.1, larger: `dump()` turns '
                   'the list into bytes in the file; `load()` turns the bytes back into an equal list.')

    md += explained('three routes for one list')
    md += ('A program holds the record `[101, "Asha", 250]` and must keep it in a file. There are three ways to try. '
           'Each is run below; the table after them puts the three side by side.\n\n')
    res = []
    for name, src in THREE_ROUTES:
        err = name == 'write(customer)'
        body, r = shown(src, err=err)
        md += f'**Route: `{name}`**\n\n' + body
        res.append(r)
    ok(res[0].msg == 'TypeError: write() argument must be str, not list', res[0].msg)
    ok(res[1].out == "[101, 'Asha', 250] <class 'str'>\n0", res[1].out)
    ok(res[2].out == "[101, 'Asha', 250] <class 'list'>\n250", res[2].out)
    md += table(['Route', 'What happens', 'What comes back', '`back[2]`'], [
        [c('write(customer)'), '`TypeError`: a text file takes only strings', 'nothing: the file stays empty', '—'],
        [c('write(str(customer))'), 'the 18 characters of the list are written', 'a **string** that looks like a list',
         "`'0'`, the third character"],
        [c('pickle.dump(customer, f)'), 'the list is pickled into bytes', 'an equal **list**', '`250`, the points']])
    ok(len(str(CUSTOMERS[0])) == 18, str(CUSTOMERS[0]))
    md += ('**Only the third route gives the list back.** The second looks right when printed, but `back[2]` is the '
           'third character of a string, `0`, not the points; to use the values the program would have to cut the '
           'string up again. That is the work `pickle` does for us.\n\n')

    md += more_on('6.1', 'the bytes of a pickled list, a tuple and a dictionary')
    md += ('`pickle.dumps(obj)` (with an **s**, for "string of bytes") gives the bytes that `dump()` would write, '
           'without a file. `pickletools`, a module that comes with Python, names each code in them. Here is the '
           'same customer three ways.\n\n')
    for label, obj in (('A list', [101, 'Asha', 250]), ('A tuple', (101, 'Asha', 250)),
                       ('A dictionary', {'id': 101, 'name': 'Asha', 'points': 250})):
        b, tab = ops_table(obj)
        md += f'### {label}: `{obj!r}`, {len(b)} bytes\n\n' + tab
        ok(pickle.loads(b) == obj and type(pickle.loads(b)) is type(obj), obj)
    sizes = [len(pickle.dumps(o)) for o in ([101, 'Asha', 250], (101, 'Asha', 250),
                                            {'id': 101, 'name': 'Asha', 'points': 250})]
    ok(sizes[0] == 27, sizes)
    md += (f'**What the tables show.** The three hold the same values, `101`, `Asha` and `250`, each kept the same '
           f'way: a small number in two bytes (the code `K` and the number), a short string as its code, its length '
           f'and its letters. They differ in the codes that build the object around them: a list is made empty and '
           f'filled (`APPENDS`); a tuple is made from the three items at once (`TUPLE3`); a dictionary also keeps its '
           f'keys, so it takes {sizes[2]} bytes against {sizes[0]}. The last code, `STOP` (`2E`, a full stop), '
           'tells `load()` where the object ends: that is how each `load()` knows where to stop.\n\n')

    rr = run_f(UNSAFE)
    ok(rr.msg == '' and rr.out == 'Loading ...\nThis line ran inside load()!\nNone', rr.out)
    rj = run(JSON_SRC)
    ok(rj.out == "[101, 'Asha', 250] 300\n[101, 'Asha', 250]", rj.out)
    ok(rj.files['Customer.json'] == '[101, "Asha", 250]', rj.files)
    md += beyond('why an unknown pickled file is unsafe', (
        'A pickled file holds codes, and one kind of code says "call this function". `load()` follows the codes, so '
        'it can run a function while it reads. The program below makes such a pickle; here the function is only '
        '`print()`:\n\n' + lined(UNSAFE) + '\n' + out_box(rr.out) + '\n'
        'The line was printed **by `loads()`**, before the program printed anything itself. A file from a stranger '
        'could name a function that deletes files in place of `print()`. So **load only the files your own program '
        'wrote**. A school program does: it writes `Customers.dat` and reads it back.'))
    md += beyond('JSON, a text form of the same data', (
        '**JSON** keeps lists, dictionaries, strings and numbers as **text**, in a form close to Python\'s. A JSON file '
        'can be read in a text editor and by programs in other languages, and loading it runs no code.\n\n'
        + lined(JSON_SRC) + '\n' + out_box(rj.out) + '\n' + file_box('Customer.json', rj.files['Customer.json'] + '\n',
                                                                      'after the run') +
        'The file is text: the string is in double quotes, as JSON writes it. Two things are lost: a tuple comes back '
        'as a list (the last line), and only simple values can be kept. `pickle` keeps any Python object, tuples as '
        'tuples; JSON is for data that other programs, or people, will read.'))
    write('more-6-1-binary-files-and-pickle.md', md)


# ================================================================== 6.2 dump and load
TUPLES = '''# the same customers, as tuples
import pickle
with open("Customers.dat", "wb") as f:
    pickle.dump((101, "Asha", 250), f)
    pickle.dump((102, "Ravi", 80), f)
with open("Customers.dat", "rb") as f:
    rec = pickle.load(f)
    print(rec, type(rec).__name__)
    print(rec[1], rec[2])
'''

DICTS = '''# the same customers, as dictionaries
import pickle
with open("Customers.dat", "wb") as f:
    pickle.dump({"id": 101, "name": "Asha", "points": 250}, f)
    pickle.dump({"id": 102, "name": "Ravi", "points": 80}, f)
with open("Customers.dat", "rb") as f:
    try:
        while True:
            rec = pickle.load(f)
            print(rec["name"], rec["points"])
    except EOFError:
        pass
'''

COUNT = '''# count the customers with more than 100 points
import pickle

def count_loyal():
    count = 0
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] > 100:
                    count = count + 1
        except EOFError:
            pass
    return count

print(count_loyal(), "customers above 100 points")
'''

ENDS = [
    ('`read()` (text)', '''with open("Notes.txt") as f:
    f.read()
    print(repr(f.read()))
''', {'Notes.txt': 'Sale on Friday\n'}, "''", 'an empty string'),
    ('`readline()` (text)', '''with open("Notes.txt") as f:
    f.readline()
    print(repr(f.readline()))
''', {'Notes.txt': 'Sale on Friday\n'}, "''", 'an empty string'),
    ('`readlines()` (text)', '''with open("Notes.txt") as f:
    f.read()
    print(f.readlines())
''', {'Notes.txt': 'Sale on Friday\n'}, '[]', 'an empty list'),
    ('`for line in f` (text)', '''with open("Notes.txt") as f:
    for line in f:
        print(line, end="")
print("the loop ended")
''', {'Notes.txt': 'Sale on Friday\n'}, 'Sale on Friday\nthe loop ended', 'the loop just ends'),
    ('`pickle.load(f)` (binary)', '''import pickle
with open("Customers.dat", "rb") as f:
    for i in range(4):
        print(pickle.load(f))
''', CUST, None, 'the error `EOFError`'),
    ('`next(reader)` (CSV)', '''import csv
with open("Sales.csv", newline="") as f:
    reader = csv.reader(f)
    for i in range(5):
        print(next(reader))
''', {'Sales.csv': K.SALES_CSV}, None, 'the error `StopIteration`'),
]

PREDICT = [
    ('''import pickle
with open("T.dat", "wb") as f:
    pickle.dump([1, 2], f)
    pickle.dump([3, 4], f)
with open("T.dat", "rb") as f:
    print(pickle.load(f))
''', 'One `load()` gives one object, the first that was dumped; the second stays in the file, unread'),
    ('''import pickle
with open("T.dat", "wb") as f:
    pickle.dump([4, 5, 6, 7], f)
with open("T.dat", "rb") as f:
    rec = pickle.load(f)
print(len(rec), rec[-1])
''', 'One `dump()` of a list of four gives one object back: the list, with all four items'),
    ('''import pickle
with open("T.dat", "wb") as f:
    pickle.dump((5, "Kurta"), f)
with open("T.dat", "rb") as f:
    rec = pickle.load(f)
print(type(rec).__name__, rec[1])
''', '`pickle` keeps the type: a tuple comes back a tuple'),
    ('''import pickle
with open("T.dat", "wb") as f:
    for n in (10, 20, 30):
        pickle.dump(n, f)
total = 0
with open("T.dat", "rb") as f:
    for i in range(3):
        total = total + pickle.load(f)
print(total)
''', 'Three `dump()` calls write three numbers; three `load()` calls give them back, as numbers'),
    ('''import pickle
with open("T.dat", "wb") as f:
    pickle.dump({"qty": 2}, f)
with open("T.dat", "rb") as f:
    rec = pickle.load(f)
print(rec["qty"] * 3)
''', 'A dictionary comes back a dictionary, and its value a number'),
    ('''import pickle
with open("T.dat", "wb") as f:
    pickle.dump([1], f)
with open("T.dat", "wb") as f:
    pickle.dump([2], f)
with open("T.dat", "rb") as f:
    try:
        while True:
            print(pickle.load(f))
    except EOFError:
        pass
''', 'The second `wb` empties the file, so only `[2]` is in it'),
    ('''import pickle
with open("T.dat", "wb") as f:
    pickle.dump([1, 2], f)
with open("T.dat", "rb") as f:
    rec = pickle.load(f)
rec.append(3)
print(rec)
with open("T.dat", "rb") as f:
    print(pickle.load(f))
''', 'The change is made to the list in memory; the file still holds `[1, 2]` until the list is dumped again'),
    ('''import pickle
with open("T.dat", "wb") as f:
    pass
with open("T.dat", "rb") as f:
    try:
        print(pickle.load(f))
    except EOFError:
        print("empty")
''', '`wb` made an empty file; the first `load()` finds no object and raises `EOFError`'),
]


def page_62():
    md = head('Online for 6.2: `dump()` and `load()`', 'section 6.2', 'The book has the records of `Customers.dat`, '
              'each `tell()` and the reading loop, as Figures 6.2 and 6.3; this page shows the file growing and each '
              '`load()` as frames, the records as tuples and dictionaries, how each kind of file ends, and eight '
              '"what does it print?" questions')
    md += book_fig('c06-records-v2.png', 'The records of Customers.dat and each tell()', 'Figure 6.2, larger: one '
                   'record for each `dump()`, and where each one starts.')
    md += explained('the file growing, one `dump()` at a time')
    st = [0]
    for r in CUSTOMERS:
        st.append(st[-1] + len(pickle.dumps(r)))
    md += site_fig('c06-file-grows.png', 'Customers.dat after each dump()', 'Each `dump()` adds one record at the '
                   'end; `tell()` after it gives the size of the file so far.')
    md += (f'The records take {st[1]}, {st[2] - st[1]} and {st[3] - st[2]} bytes: Meera\'s name has one letter more. '
           f'So the file is {st[3]} bytes, and no record has a fixed size. That is why a program cannot jump to "record '
           '3": it has to `load()` the records before it.\n\n')
    md += explained('each `load()` in turn')
    md += site_fig('c06-load-frames.png', 'Four load() calls on Customers.dat', 'Each `load()` starts at the pointer '
                   'and reads one record; the fourth finds the end of the file and raises `EOFError`.')
    md += book_fig('c06-reading-loop-v1.png', 'The reading loop', 'Figure 6.3, larger: the reading loop, which ends '
                   'when `load()` raises `EOFError`.', 420)

    md += more_on('6.2', 'the same records as tuples and dictionaries')
    body, rt = shown(TUPLES)
    ok(rt.out == '(101, \'Asha\', 250) tuple\nAsha 250', rt.out)
    md += ('A record can be any Python object. As a **tuple**, it comes back a tuple, read by the same indexes:\n\n'
           + body)
    body, rd = shown(DICTS)
    ok(rd.out == 'Asha 250\nRavi 80', rd.out)
    md += ('As a **dictionary**, each value has a name, and `rec["points"]` says more than `rec[2]`. The reading loop '
           'is the same: only the way a value is taken out changes.\n\n' + body)
    md += ('**Which to use?** The papers use lists, and some use dictionaries (`{show_no: [title, genre]}`, section 6.5 '
           'page). A tuple cannot be changed, so a program that updates a record turns it into a list first.\n\n')
    md += '### A count of the customers with more than 100 points\n\n'
    body, rc = shown(COUNT, CUST)
    ok(rc.out == '2 customers above 100 points', rc.out)
    md += ('The reading loop with a test and a counter: Asha (250) and Meera (120) pass, Ravi (80) does not. The '
           'function **returns** the count; the call prints it.\n\n' + body)

    md += explained('the end of a file in Chapters 5 and 6')
    rows = []
    for what, src, files, want, gives in ENDS:
        r = run_f(src, files)
        if want is None:
            ok(r.msg.startswith(('EOFError', 'StopIteration')), r.msg)
            seen = r.msg.split(':')[0]
        else:
            ok(r.msg == '' and r.out.split('\n')[-1] == want.split('\n')[-1], (what, r.out))
            seen = r.out.split('\n')[-1]
        rows.append([what, gives, c(seen)])
    md += ('Every way of reading must tell the program that the file is over. Each row below was run on a real file, '
           'reading once more after the last line, record or row:\n\n')
    md += table(['Reading with', 'At the end it gives', 'Seen as'], rows)
    md += ('**The two that raise an error** are the ones a loop must catch or avoid: `load()` with `try` and `except '
           'EOFError` (Chapter 4), and `next()`, which a `for` loop over the reader never lets happen.\n\n')

    md += see_it(SEEIT, 'the binary file', 'dumps the records one at a time, shows where each one starts, and then '
                 '`load()`s them one by one, up to the `EOFError` (part 1).')

    md += practice('eight "what does it print?" questions on `dump()` and `load()`')
    md += 'Work each out first, then open the answer. Every answer was made by running the program.\n\n'
    for i, (src, why) in enumerate(PREDICT, 1):
        r = run(src)
        md += f'**{i}.** What does it print?\n\n' + lined(src) + '\n' + fold(out_box(r.out) + f'\n*Why:* {why}.\n')
    write('more-6-2-dump-and-load.md', md)


# ================================================================== 6.3 create, add and show
GRID = '''# a list of records, and one value in it
records = [[101, "Asha", 250], [102, "Ravi", 80], [103, "Meera", 120]]
print(records[1])
print(records[1][2])
print(records[2][1])
'''

TUPLE_FUNCS = '''# add and show, with each record a tuple
import pickle

def add_customer(cid, name, points):
    with open("Customers.dat", "ab") as f:
        pickle.dump((cid, name, points), f)

def show_all():
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                cid, name, points = pickle.load(f)
                print(cid, name, points)
        except EOFError:
            pass

add_customer(104, "Nisha", 40)
show_all()
'''

DICT_FUNCS = '''# add and show, with each record a dictionary
import pickle

def add_customer(cid, name, points):
    rec = {"id": cid, "name": name, "points": points}
    with open("Customers.dat", "ab") as f:
        pickle.dump(rec, f)

def show_all():
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                print(rec["id"], rec["name"], rec["points"])
        except EOFError:
            pass

add_customer(104, "Nisha", 40)
show_all()
'''

ONE_DICT = '''# Points.dat holds ONE dictionary: {id: [name, points]}
import pickle

def add_customer(cid, name, points):
    with open("Points.dat", "rb") as f:
        book = pickle.load(f)              # the whole file is one object
    book[cid] = [name, points]
    with open("Points.dat", "wb") as f:
        pickle.dump(book, f)               # the whole dictionary back

add_customer(104, "Nisha", 40)
with open("Points.dat", "rb") as f:
    print(pickle.load(f))
'''

RUN3 = '''# add two customers
import pickle
with open("New.dat", "{mode}") as f:
    pickle.dump([104, "Nisha", 40], f)
    pickle.dump([105, "Kabir", 60], f)
'''

ITEMS = [[11, 'Kurta', 799], [12, 'Jeans', 1299], [13, 'Scarf', 349]]
ITEM_TASKS = [
    ('Write `create_items()`, which asks for the code, the name and the price of items and writes each as a list '
     '`[code, name, price]` to a new file `Goods.dat`, until the user answers `n` to "More (y/n)?".', '''import pickle

def create_items():
    with open("Goods.dat", "wb") as f:
        while True:
            code = int(input("Code: "))
            name = input("Name: ")
            price = int(input("Price: "))
            pickle.dump([code, name, price], f)
            if input("More (y/n)? ") != "y":
                break

create_items()
''', {}, ('11', 'Kurta', '799', 'y', '12', 'Jeans', '1299', 'n'), 'Goods.dat',
     '`wb` makes the file new; `int()` keeps the code and the price numbers'),
    ('Write `add_item(code, name, price)`, which adds one item to the end of `Goods.dat`, and call it for the item '
     '14, Belt, 450.', '''import pickle

def add_item(code, name, price):
    with open("Goods.dat", "ab") as f:
        pickle.dump([code, name, price], f)

add_item(14, "Belt", 450)
''', {'Goods.dat': ITEMS}, (), 'Goods.dat', '`ab` keeps the three items and adds the fourth after them'),
    ('Write `show_items()`, which displays every item of `Goods.dat` as "code name price".', '''import pickle

def show_items():
    with open("Goods.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                print(rec[0], rec[1], rec[2])
        except EOFError:
            pass

show_items()
''', {'Goods.dat': ITEMS}, (), None, 'the reading loop, with one `print()` for each record'),
    ('Write `count_items()`, which returns the number of items in `Goods.dat`.', '''import pickle

def count_items():
    count = 0
    with open("Goods.dat", "rb") as f:
        try:
            while True:
                pickle.load(f)
                count = count + 1
        except EOFError:
            pass
    return count

print(count_items())
''', {'Goods.dat': ITEMS}, (), None, 'each `load()` that works is one item; `return` after the loop'),
    ('Write `total_value()`, which returns the total of the prices in `Goods.dat`.', '''import pickle

def total_value():
    total = 0
    with open("Goods.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                total = total + rec[2]
        except EOFError:
            pass
    return total

print(total_value())
''', {'Goods.dat': ITEMS}, (), None, 'the prices were pickled as numbers, so they add without `int()`'),
]


def page_63():
    md = head('Online for 6.3: create, add and show', 'section 6.3', 'The book has the functions that create a file, '
              'add records and show them; this page draws a list of records as a grid, runs the same program three '
              'times with `wb` and with `ab`, writes the functions with tuples and dictionaries, adds to a file '
              'written as one dictionary, and has five functions to write')
    md += explained('the indexes of a list of records')
    rg = run(GRID)
    ok(rg.out == "[102, 'Ravi', 80]\n80\nMeera", rg.out)
    md += ('A program that reads all the records into a list holds a list of lists. Two indexes reach one value: the '
           'first picks the record, the second the field in it.\n\n'
           + site_fig('c06-records-grid.png', 'The records as a grid', '`records[1][2]` is record 1 (Ravi), field 2 '
                      '(the points): 80.', 560) + lined(GRID) + '\n' + out_box(rg.out) + '\n')

    md += explained('run it three times: `wb` and `ab`')
    rows, files_w, files_a = [], {}, {}
    for k in (1, 2, 3):
        rw = run(RUN3.format(mode='wb'), files_w)
        ra = run(RUN3.format(mode='ab'), files_a)
        files_w, files_a = {'New.dat': rw.files['New.dat']}, {'New.dat': ra.files['New.dat']}
        rows.append([f'Run {k}', f'{len(rw.files["New.dat"])} records, {len(rw.raw["New.dat"])} bytes',
                     f'{len(ra.files["New.dat"])} records, {len(ra.raw["New.dat"])} bytes'])
    ok([r[1].split()[0] for r in rows] == ['2', '2', '2'] and [r[2].split()[0] for r in rows] == ['2', '4', '6'], rows)
    md += ('The program below adds two customers. It was run three times in the same folder, once with `"wb"` in '
           'place of `{mode}` and once with `"ab"`:\n\n' + lined(RUN3.replace('{mode}', 'wb')) + '\n'
           + table(['', 'With `wb`', 'With `ab`'], rows))
    md += ('**`wb` starts the file again at every run,** so it always holds the two new records. **`ab` keeps what is '
           'there** and adds two at each run: after three runs Nisha and Kabir are in it three times. So a function '
           'that *creates* a file uses `wb`, and one that *adds* to it uses `ab`; a program run twice with the wrong '
           'one shows it at once.\n\n')
    md += file_box('New.dat', files_a['New.dat'], 'after three runs with ab')

    md += more_on('6.3', 'the same functions with tuples and with dictionaries as records')
    tup = {'Customers.dat': [tuple(r) for r in CUSTOMERS]}
    body, r1 = shown(TUPLE_FUNCS, tup)
    ok(r1.out.split('\n')[-1] == '104 Nisha 40' and len(r1.out.split('\n')) == 4, r1.out)
    md += ('**Tuples.** `cid, name, points = pickle.load(f)` unpacks each record into three names (Class XI): the '
           'program reads as plain words.\n\n' + file_box('Customers.dat', tup['Customers.dat']) + body)
    dic = {'Customers.dat': [{'id': a, 'name': b, 'points': p} for a, b, p in CUSTOMERS]}
    body, r2 = shown(DICT_FUNCS, dic)
    ok(r2.out == r1.out, (r1.out, r2.out))
    md += ('**Dictionaries.** The same output, each value taken out by its key.\n\n'
           + file_box('Customers.dat', dic['Customers.dat']) + body)
    md += '### Adding to a file written as one dictionary\n\n'
    one = {101: ['Asha', 250], 102: ['Ravi', 80], 103: ['Meera', 120]}
    body, r3 = shown(ONE_DICT, {'Points.dat': [one]}, showfile='Points.dat')
    ok(r3.files['Points.dat'] == [{**one, 104: ['Nisha', 40]}], r3.files)
    md += ('Some files are written by **one** `dump()` of a whole dictionary, with the ids as keys. Then the file is '
           'one object: `ab` would add a second dictionary after it, which the program\'s single `load()` would never '
           'read. So the program loads the dictionary, adds the key, and dumps it all back with `wb`, as an update '
           'does (section 6.5).\n\n' + file_box('Points.dat', [one]) + body)

    md += see_it(SEEIT, 'the binary file', 'adds Nisha and Kabir with `ab`, or opens the file with `wb` by mistake, '
                 'and shows the file after each (part 2).')

    md += practice('five "write the function" tasks')
    md += 'The file `Goods.dat` holds the items of the store, each `[code, name, price]`.\n\n'
    for i, (q, src, files, typed, showf, why) in enumerate(ITEM_TASKS, 1):
        part, r = task(i, q, src, files, typed, showf, why)
        md += part
        if i == 4:
            ok(r.out == '3', r.out)
        if i == 5:
            ok(r.out == str(sum(x[2] for x in ITEMS)), r.out)
    write('more-6-3-create-add-show.md', md)


# ================================================================== 6.4 search
BY_NAME = '''# search by the whole name, and by a part of it
import pickle

def find_name(name):
    found = False
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[1] == name:
                    print(rec)
                    found = True
        except EOFError:
            pass
    if not found:
        print("No customer called", name)

def find_part(part):
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if part.lower() in rec[1].lower():
                    print(rec)
        except EOFError:
            pass

find_name("Ravi")
find_name("ravi")
find_part("A")
'''

WITH_COUNT = '''# show the matches, then how many there were
import pickle

def show_above(limit):
    count = 0
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] > limit:
                    print(rec[1], rec[2])
                    count = count + 1
        except EOFError:
            pass
    print(count, "customer(s) above", limit)

show_above(100)
'''

WRONG_MSG = '''# the message in the wrong place
import pickle

def show_above(limit):
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] > limit:
                    print(rec[1], rec[2])
                else:
                    print("No customer above", limit)
        except EOFError:
            pass

show_above(100)
'''

BOOKS = [[1, 'Python Basics', 'Mehta', 450], [2, 'Data at Home', 'Rao', 280], [3, 'Code Club', 'Mehta', 320],
         [4, 'Networks', 'Iyer', 520]]
TRIPS = [['T1', 'Jaipur', 3, 9500], ['T2', 'Kochi', 5, 14800], ['T3', 'Jaipur', 6, 16200], ['T4', 'Shimla', 4, 12100]]
SEARCH_TASKS = [
    ('`Books.dat` holds `[book_id, title, author, price]`. Write `show_author(name)`, which displays the books by '
     '`name`, and "No book by" and the name if there is none. Call it for Mehta and for Sen.', '''import pickle

def show_author(name):
    found = False
    with open("Books.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] == name:
                    print(rec[1], rec[3])
                    found = True
        except EOFError:
            pass
    if not found:
        print("No book by", name)

show_author("Mehta")
show_author("Sen")
''', {'Books.dat': BOOKS}, None, 'the flag is tested once, after the loop'),
    ('Write `count_dear()`, which returns the number of books in `Books.dat` priced above 400.', '''import pickle

def count_dear():
    count = 0
    with open("Books.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[3] > 400:
                    count = count + 1
        except EOFError:
            pass
    return count

print(count_dear())
''', {'Books.dat': BOOKS}, None, '450 and 520 are above 400'),
    ('Write `search_book(book_id)`, which displays the title of that book, or "Not found".', '''import pickle

def search_book(book_id):
    with open("Books.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[0] == book_id:
                    print(rec[1])
                    return
        except EOFError:
            pass
    print("Not found")

search_book(3)
search_book(9)
''', {'Books.dat': BOOKS}, None, 'an id is unique, so `return` can stop at the first match; the message comes only '
     'when the loop has read every record'),
    ('`Tours.dat` holds `[trip_id, city, days, fare]`. Write `copy_city(city)`, which copies the trips to `city` to a '
     'new file `City.dat` and returns the number copied. Call it for Jaipur.', '''import pickle

def copy_city(city):
    count = 0
    with open("Tours.dat", "rb") as f1, open("City.dat", "wb") as f2:
        try:
            while True:
                rec = pickle.load(f1)
                if rec[1] == city:
                    pickle.dump(rec, f2)
                    count = count + 1
        except EOFError:
            pass
    return count

print(copy_city("Jaipur"), "copied")
''', {'Tours.dat': TRIPS}, 'City.dat', 'two files open at once: `rb` for the one read, `wb` for the copy'),
    ('Write `show_long()`, which displays the trips of 5 days or more from `Tours.dat`.', '''import pickle

def show_long():
    with open("Tours.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] >= 5:
                    print(rec)
        except EOFError:
            pass

show_long()
''', {'Tours.dat': TRIPS}, None, '"5 days or more" is `>= 5`, not `> 5`'),
    ('Write `copy_cheap()`, which copies the books under 400 from `Books.dat` to `Cheap.dat`, and then displays '
     '`Cheap.dat`.', '''import pickle

def copy_cheap():
    with open("Books.dat", "rb") as f1, open("Cheap.dat", "wb") as f2:
        try:
            while True:
                rec = pickle.load(f1)
                if rec[3] < 400:
                    pickle.dump(rec, f2)
        except EOFError:
            pass
    with open("Cheap.dat", "rb") as f:
        try:
            while True:
                print(pickle.load(f))
        except EOFError:
            pass

copy_cheap()
''', {'Books.dat': BOOKS}, None, 'the copy is closed (the first `with` ends) before it is opened again to read'),
]


def page_64():
    md = head('Online for 6.4: search', 'section 6.4', 'The book has the search with a flag and the copy with a count; '
              'this page searches by a name and by part of a name, traces `found`, draws the copy as a filter, shows '
              'the "not found" message in the wrong place, and has six search and copy tasks to write')
    md += more_on('6.4', 'searching by a name, by part of a name, and with a count')
    body, rn = shown(BY_NAME, CUST)
    ok(rn.out == "[102, 'Ravi', 80]\nNo customer called ravi\n[101, 'Asha', 250]\n[102, 'Ravi', 80]\n"
                 "[103, 'Meera', 120]", rn.out)
    md += ('**A name** is compared as a whole string, and the case counts: `"ravi"` is not `"Ravi"`. **A part of a '
           'name** is found with `in`; turning both into small letters with `lower()` makes the search ignore the '
           'case, so `"A"` finds every name with an a in it.\n\n' + body)
    body, rw = shown(WITH_COUNT, CUST)
    ok(rw.out == 'Asha 250\nMeera 120\n2 customer(s) above 100', rw.out)
    md += ('**A count with the records.** A counter in place of the flag does both jobs: it tells how many matched, and '
           '0 means none did.\n\n' + body)

    md += explained('`found`, record by record')
    printed = K.block('Search with a test')
    rp = run(printed, CUST)
    ok(rp.out == 'Asha 250\nMeera 120\nNo customer above 500', rp.out)
    for limit in (100, 500):
        found, rows = False, []
        for r in CUSTOMERS:
            hit = r[2] > limit
            found = found or hit
            rows.append([c(repr(r)), f'`{r[2]} > {limit}` is `{hit}`', f'`{r[1]} {r[2]}`' if hit else '',
                         f'`{found}`'])
        rows.append(['after the loop', f'`not found` is `{not found}`', '' if found else f'`No customer above {limit}`',
                     f'`{found}`'])
        md += f'**`show_above({limit})`** (the program of section 6.4):\n\n'
        md += table(['Record', 'The test', 'Printed', '`found` after it'], rows)
    md += ('`found` starts `False` once, before the loop. It becomes `True` at Asha and stays `True`: nothing in the loop '
           'sets it back. With 500, no record passes, so it is still `False` after the loop, and only then is the '
           'message printed.\n\n')

    md += explained('the copy as a filter')
    md += site_fig('c06-copy-filter.png', 'copy_gold() as a filter', 'Every record of `Customers.dat` goes through the '
                   'test; only Asha passes into `Gold.dat`.')
    rc = run(K.block('Copy and count'), CUST, show=['Customers.dat', 'Gold.dat'])
    ok(rc.out == '1 copied' and rc.files['Gold.dat'] == [CUSTOMERS[0]] and rc.files['Customers.dat'] == CUSTOMERS,
       rc.files)
    md += ('After the run, `Gold.dat` holds one record and `Customers.dat` still holds all three: a copy reads the first '
           'file and never changes it.\n\n' + file_box('Customers.dat', rc.files['Customers.dat'], 'after the run')
           + file_box('Gold.dat', rc.files['Gold.dat'], 'after the run'))

    md += explained('the "not found" message in the wrong place')
    body, rx = shown(WRONG_MSG, CUST)
    ok(rx.out == 'Asha 250\nNo customer above 100\nMeera 120', rx.out)
    md += ('Here the message is the `else` of the test, inside the loop:\n\n' + body)
    md += ('It says "No customer above 100" **between two customers who are above 100**: it was printed for Ravi, the '
           'one record that failed. The right program (section 6.4) prints `Asha 250` and `Meera 120` and no message. '
           'The `else` of an `if` inside the loop answers "did *this* record match?"; the question asks "did *any* '
           'record match?", which only a flag, tested after the loop, can answer.\n\n')

    md += practice('the papers\' search and copy tasks, with new files')
    md += ('The papers ask for these shapes: show the records that pass a test, with a message if none; count them; '
           'find one by its id; copy the matches to a new file and count them. The files here are new.\n\n')
    want = {2: '2', 4: '2 copied'}
    for i, (q, src, files, showf, why) in enumerate(SEARCH_TASKS, 1):
        part, r = task(i, q, src, files, (), showf, why)
        if i in want:
            ok(r.out == want[i], (i, r.out))
        md += part
    md += trace_link('has a search with `found` and a copy with a count, on a new file, turn by turn, for you to fill in '
                     'and check (the search of this section is traced above).')
    write('more-6-4-search.md', md)


# ================================================================== 6.5 update
IN_PLACE = '''# change one customer's record in place (for study only)
import pickle

def change_in_place(cid, new_name, new_points):
    with open("Customers.dat", "rb+") as f:
        try:
            while True:
                place = f.tell()
                rec = pickle.load(f)
                if rec[0] == cid:
                    rec[1], rec[2] = new_name, new_points
                    f.seek(place)
                    pickle.dump(rec, f)
                    return
        except EOFError:
            pass

change_in_place({cid}, "{name}", {points})
'''

MARKS_DAT = [[1, 'Ira', 31], [2, 'Om', 58], [3, 'Zoya', 29]]
SHOWS = [{1: ['Space Race', 'Science']}, {2: ['Kitchen Stars', 'Food']}, {3: ['Deep Sea', 'Science']}]

SAFE_REPLACE = '''# write the new records to a second file, then put it in the old one's place
import os
import pickle

customers = []
with open("Customers.dat", "rb") as f:
    try:
        while True:
            customers.append(pickle.load(f))
    except EOFError:
        pass
for rec in customers:
    if rec[0] == 101:
        rec[2] = rec[2] + 50
with open("Customers.new", "wb") as f:
    for rec in customers:
        pickle.dump(rec, f)
os.replace("Customers.new", "Customers.dat")
print(os.listdir())
'''

UPDATE_TASKS = [
    ('`Tours.dat` holds `[trip_id, city, days, fare]`. Write `raise_fares()`, which raises every fare by 5%.',
     '''import pickle

def raise_fares():
    trips = []
    with open("Tours.dat", "rb") as f:
        try:
            while True:
                trips.append(pickle.load(f))
        except EOFError:
            pass
    for rec in trips:
        rec[3] = rec[3] * 1.05
    with open("Tours.dat", "wb") as f:
        for rec in trips:
            pickle.dump(rec, f)

raise_fares()
''', {'Tours.dat': TRIPS}, (), 'every record is changed, so there is no test; "by 5%" multiplies by 1.05'),
    ('Write `rename_city(old, new)`, which changes the city `old` to `new` in every trip of `Tours.dat`, and prints how '
     'many trips changed. Call it with "Jaipur" and "Jaipur (Pink City)".', '''import pickle

def rename_city(old, new):
    trips = []
    with open("Tours.dat", "rb") as f:
        try:
            while True:
                trips.append(pickle.load(f))
        except EOFError:
            pass
    count = 0
    for rec in trips:
        if rec[1] == old:
            rec[1] = new
            count = count + 1
    with open("Tours.dat", "wb") as f:
        for rec in trips:
            pickle.dump(rec, f)
    print(count, "trip(s) changed")

rename_city("Jaipur", "Jaipur (Pink City)")
''', {'Tours.dat': TRIPS}, (), 'a longer name is safe here: the whole file is written again'),
    ('`Books.dat` holds `[book_id, title, author, price]`. Write `cut_price(author)`, which takes 50 off the price of '
     'every book by `author`, and prints "No book by" and the name if there is none. Call it for Mehta.',
     '''import pickle

def cut_price(author):
    books = []
    with open("Books.dat", "rb") as f:
        try:
            while True:
                books.append(pickle.load(f))
        except EOFError:
            pass
    found = False
    for rec in books:
        if rec[2] == author:
            rec[3] = rec[3] - 50
            found = True
    if found:
        with open("Books.dat", "wb") as f:
            for rec in books:
                pickle.dump(rec, f)
    else:
        print("No book by", author)

cut_price("Mehta")
''', {'Books.dat': BOOKS}, (), 'the file is written only when something changed'),
    ('Write `set_days()`, which asks for a trip id and a new number of days, and updates that trip in `Tours.dat`.',
     '''import pickle

def set_days():
    trips = []
    with open("Tours.dat", "rb") as f:
        try:
            while True:
                trips.append(pickle.load(f))
        except EOFError:
            pass
    tid = input("Trip id: ")
    for rec in trips:
        if rec[0] == tid:
            rec[2] = int(input("New days: "))
    with open("Tours.dat", "wb") as f:
        for rec in trips:
            pickle.dump(rec, f)

set_days()
''', {'Tours.dat': TRIPS}, ('T4', '5'), 'the trip ids are strings (`"T4"`), so the typed id needs no `int()`; the '
     'days do'),
    ('`Marks.dat` holds `[roll, name, marks]`. Write `add_grace()`, which adds 5 marks to every student below 33.',
     '''import pickle

def add_grace():
    students = []
    with open("Marks.dat", "rb") as f:
        try:
            while True:
                students.append(pickle.load(f))
        except EOFError:
            pass
    for rec in students:
        if rec[2] < 33:
            rec[2] = rec[2] + 5
    with open("Marks.dat", "wb") as f:
        for rec in students:
            pickle.dump(rec, f)

add_grace()
''', {'Marks.dat': MARKS_DAT}, (), 'two records pass the test; the third is '
     'written back as it was'),
    ('`SHOWS.DAT` holds one dictionary per record, `{show_no: [title, genre]}`. Write `set_genre(no, genre)`, which '
     'changes the genre of show `no`. Call it for show 2 and "Cooking".', '''import pickle

def set_genre(no, genre):
    shows = []
    with open("SHOWS.DAT", "rb") as f:
        try:
            while True:
                shows.append(pickle.load(f))
        except EOFError:
            pass
    for rec in shows:
        if no in rec:
            rec[no][1] = genre
    with open("SHOWS.DAT", "wb") as f:
        for rec in shows:
            pickle.dump(rec, f)

set_genre(2, "Cooking")
''', {'SHOWS.DAT': SHOWS}, (), '`no in rec` asks whether the dictionary has that key; `rec[no]` is the list, and `[1]` '
     'its genre'),
]


def page_65():
    md = head('Online for 6.5: update', 'section 6.5', 'The book has the update in three steps, as Figure 6.4, and the '
              'warning about `rb+`; this page draws memory and disk in five steps, runs the `rb+` update in full, '
              'shows why a record\'s size changes, reads the dictionary records of `SHOWS.DAT` key by key, and has '
              'six updates to write')
    md += book_fig('c06-update-v1.png', 'Updating a binary file', 'Figure 6.4, larger: read all, change in the list, '
                   'write all back; below, the same change in place with `rb+`.')

    md += explained('memory and disk in five steps')
    md += site_fig('c06-memory-and-disk.png', 'The update in five steps', 'What is in memory and on the disk after each '
                   'step of the update of section 6.5 (Ravi, 80 to 130).', 620)
    printed = K.block('Add 50 points')
    ru = run(printed, CUST, typed=('102',))
    ok(ru.files['Customers.dat'] == [[101, 'Asha', 250], [102, 'Ravi', 130], [103, 'Meera', 120]], ru.files)
    md += table(['Step', 'Lines of the program', 'In memory: `customers`', 'On the disk: `Customers.dat`'], [
        ['1. Open the file', '4', 'an empty list', '3 records, Ravi 80'],
        ['2. Read all', '5–9', '3 records, Ravi 80', '3 records, Ravi 80'],
        ['3. Change', '12–15', '3 records, **Ravi 130**', '3 records, Ravi 80'],
        ['4. Open with `wb`', '17', '3 records, Ravi 130', '**empty**, 0 bytes'],
        ['5. Write all', '18–19', '3 records, Ravi 130', '3 records, **Ravi 130**']])
    md += ('**Step 4 is the one to fear and to trust.** For a moment the file is empty; only the list holds the '
           'customers. That is why step 4 comes after step 1 has read everything, and why a program must never open '
           'the file with `wb` before it has read it.\n\n')

    md += more_on('6.5', 'the `rb+` update in full')
    md += ('Section 6.5 warns against changing a record in place. Here is the whole method, run on three changes, so '
           'that you can see when it works and when it breaks the file. `rb+` opens the file to read and write without '
           'emptying it; `tell()` notes where each record starts; `seek()` goes back there, and `dump()` writes the '
           'changed record over the old bytes.\n\n')
    md += lined(IN_PLACE.replace('{cid}', 'cid').replace('"{name}"', 'name').replace('{points}', 'points')
                .replace('change_in_place(cid, name, points)', '# called below with three changes'))
    cases = [(102, 'Ravi', 130, 'Ravi: 80 to 130'), (101, 'Asha', 300, 'Asha: 250 to 300'),
             (101, 'Asa', 250, 'Asha to "Asa"')]
    rows = []
    for cid, name, pts, what in cases:
        old = next(r for r in CUSTOMERS if r[0] == cid)
        new = [cid, name, pts]
        r = run(IN_PLACE.format(cid=cid, name=name, points=pts), CUST)
        f = r.files['Customers.dat']
        broke = isinstance(f, tuple)
        ok(broke == (len(pickle.dumps(new)) != len(pickle.dumps(old))), (what, f))
        rows.append([what, f'{len(pickle.dumps(old))} → {len(pickle.dumps(new))}',
                     'broken' if broke else 'works', f'{len(r.raw["Customers.dat"])} bytes'])
        md += f'**{what}.**\n\n' + file_box('Customers.dat', f, 'after the run')
    ok([r[2] for r in rows] == ['works', 'broken', 'broken'], rows)
    md += table(['The change', 'Bytes of the record', 'The file', 'Size after'], rows)
    md += ('**When the record keeps its size**, the new bytes cover the old ones exactly, and the file is right. **When '
           'it grows**, its last byte covers the first byte of the next record; **when it shrinks**, the old record\'s '
           'last byte is left in front of the next one. Either way the next `load()` meets a byte that is not the start '
           'of a record.\n\n')
    md += '### Why a record\'s size changes\n\n'
    vals = [80, 130, 255, 256, 300, 65535, 65536]
    srows = []
    for v in vals:
        b = pickle.dumps(v)
        op = [o.name for o, _, _ in pickletools.genops(b)]
        code = next(x for x in op if x.startswith('BININT'))
        srows.append([f'`{v}`', f'`{code}`', str(len(pickle.dumps([101, 'Asha', v])))])
    ok([r[2] for r in srows] == ['27', '27', '27', '28', '28', '28', '30'], srows)
    md += ('`pickle` keeps a whole number in as few bytes as it can: the bigger the number, the more bytes. The table '
           'gives the code it uses and the size of the record `[101, "Asha", points]`:\n\n')
    md += table(['points', 'Kept as', 'Bytes of the record'], srows, 'rlr')
    md += ('So 80 → 130 keeps 27 bytes, but 250 → 300 crosses 255 and takes one byte more. A string grows or shrinks '
           'with every letter. A program cannot know in advance, which is why the papers\' answers read all, change and '
           'write all back.\n\n')
    rs = run(SAFE_REPLACE, CUST, show=['Customers.dat'])
    ok(rs.out == "['Customers.dat', 'program.py']" and rs.files['Customers.dat'][0] == [101, 'Asha', 300], rs.out)
    md += beyond('a second file, then a rename', (
        'Between step 4 and step 5 the file is empty. If the computer lost power just then, every record would be '
        'lost. Real apps therefore write the new records to a **second** file and then put it in the old one\'s place '
        'with `os.replace()`, which is done in one step:\n\n' + lined(SAFE_REPLACE) + '\n' + out_box(rs.out) + '\n'
        'At every moment one complete file is on the disk. The papers do not ask for this; their answer is the update '
        'of section 6.5.'))

    md += explained('the dictionary record of `SHOWS.DAT`, key by key')
    rec = SHOWS[0]
    show_no = next(iter(rec))
    rows = [[c('rec'), c(repr(rec)), 'what one `load()` gives: a dictionary of one item'],
            [c('list(rec)'), c(repr(list(rec))), 'its keys: one show number'],
            [c('show_no'), c(repr(show_no)), 'what `for show_no in rec` gives'],
            [c('rec[show_no]'), c(repr(rec[show_no])), 'the value: a list `[title, genre]`'],
            [c('rec[show_no][0]'), c(repr(rec[show_no][0])), 'the title'],
            [c('rec[show_no][1]'), c(repr(rec[show_no][1])), 'the genre, which Q31 tests']]
    md += ('Q31 of the book stores each show as `{show_no: [title, genre]}`. The first record, taken apart:\n\n'
           + table(['Expression', 'Value', 'What it is'], rows))
    probe = run('import pickle\nwith open("SHOWS.DAT", "rb") as f:\n    rec = pickle.load(f)\nfor show_no in rec:\n'
                '    print(show_no, rec[show_no], rec[show_no][1])\n', {'SHOWS.DAT': SHOWS})
    ok(probe.out == "1 ['Space Race', 'Science'] Science", probe.out)

    md += see_it(SEEIT, 'the binary file', 'changes a record the right way, with the list and the file side by side, '
                 'and then in place with `rb+`, where 80 → 130 works and 250 → 300 breaks the next record (part 3).')

    md += practice('six updates to write, each with its file')
    md += ('Six papers ask for an update, and only the test and the change differ (Table 6.6 of the book). These six '
           'have new files; each answer was run, and the file after the run is shown.\n\n')
    for i, (q, src, files, typed, why) in enumerate(UPDATE_TASKS, 1):
        name = next(iter(files))
        part, r = task(i, q, src, files, typed, name, why)
        md += part
    write('more-6-5-update.md', md)


if __name__ == '__main__':
    page_61()
    page_62()
    page_63()
    page_64()
    page_65()
    print(checks[0], 'checks passed')
