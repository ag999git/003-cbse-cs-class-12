"""Chapter 6 Binary files and CSV files, the section pages 6.6 to 6.8 (30 Dec 2026; online plan v1, O6-1 to O6-12
approved). Each page keeps the items its printed "Online for 6.x" paragraph promises, by their printed names, and the
review's additions of the plan's section 3; 6.8 has no printed promise (O6-6). Every output and every file is made by
running Python; every fact the text states about one is asserted.
Run:  py -3.12 -X utf8 tools/ch06_pages_b.py   (from the repository folder; ch06_figures.py first)."""
import ch06_common as K
from ch06_common import (SALES_CSV, beyond, book_fig, c, checks, explained, file_box, fold, head, lined, more_on, ok,
                         out_box, practice, run, run_f, see_it, site_fig, table, write)
from ch06_pages_a import shown, task, trace_link

SALES = {'Sales.csv': SALES_CSV}
SEECSV = 'see-it-the-csv-reader.md'
SEEBIN = 'see-it-the-binary-file.md'


# ================================================================== 6.6 CSV files and writer()
COMMA = '''# values with a comma and with quotes in them
import csv
with open("Items.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["item", "price"])
    writer.writerow(["Kurta, cotton", 799])
    writer.writerow(['Shirt "slim fit"', 999])
with open("Items.csv", newline="") as f:
    for row in csv.reader(f):
        print(row)
'''

ROWS3 = [('writerow("ABC")', 'a string: each character becomes a field'),
         ('writerow(["ABC"])', 'a list of one string: one field'),
         ('writerow(["A", "B", "C"])', 'a list of three strings: three fields'),
         ('writerows(["AB", "CD"])', 'a list of strings: each string is a row, each character a field'),
         ('writerow([[1, 2], [3, 4]])', 'a list of lists: each inner list becomes one field')]

DELIM = '''# the same rows with other delimiters
import csv
rows = [["item", "qty"], ["Kurta", 2], ["Jeans", 1]]
with open("Semi.csv", "w", newline="") as f:
    csv.writer(f, delimiter=";").writerows(rows)
with open("Tab.txt", "w", newline="") as f:
    csv.writer(f, delimiter="\\t").writerows(rows)
with open("Semi.csv", newline="") as f:
    print(list(csv.reader(f, delimiter=";")))
with open("Semi.csv", newline="") as f:
    print(list(csv.reader(f)))
'''

DICTW = '''# DictWriter: each row a dictionary, the header from its keys
import csv
orders = [{"order_id": 501, "item": "Kurta", "amount": 1598},
          {"order_id": 502, "item": "Jeans", "amount": 1299}]
with open("Orders.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["order_id", "item", "amount"])
    writer.writeheader()
    writer.writerows(orders)
with open("Orders.csv", newline="") as f:
    for row in csv.DictReader(f):
        print(row["item"], row["amount"])
'''

STAFF_CSV = 'id,name,dept\n1,Neha,Sales\n2,Arjun,Stock\n3,Farah,Sales\n'
WRITE_TASKS = [
    ('Write `make_staff()`, which writes the header `id,name,dept` and these three rows to a new file `Staff.csv`: '
     '`[1, "Neha", "Sales"]`, `[2, "Arjun", "Stock"]`, `[3, "Farah", "Sales"]`.', '''import csv

def make_staff():
    rows = [[1, "Neha", "Sales"], [2, "Arjun", "Stock"], [3, "Farah", "Sales"]]
    with open("Staff.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "dept"])
        writer.writerows(rows)

make_staff()
''', {}, (), 'Staff.csv', 'one `writerow()` for the header, one `writerows()` for the list of lists'),
    ('Write `add_staff()`, which asks for an id, a name and a department and adds the row to `Staff.csv`.', '''import csv

def add_staff():
    row = [int(input("Id: ")), input("Name: "), input("Dept: ")]
    with open("Staff.csv", "a", newline="") as f:
        csv.writer(f).writerow(row)

add_staff()
''', {'Staff.csv': STAFF_CSV}, ('4', 'Kiran', 'Stock'), 'Staff.csv',
     '`a` keeps the four lines and adds the fifth'),
    ('Write `log_sale(item, amount)`, which adds a row to `Log.csv` and writes the header `item,amount` only when the '
     'file is new. Call it twice.', '''import csv

def log_sale(item, amount):
    with open("Log.csv", "a", newline="") as f:
        writer = csv.writer(f)
        if f.tell() == 0:
            writer.writerow(["item", "amount"])
        writer.writerow([item, amount])

log_sale("Cap", 399)
log_sale("Belt", 450)
''', {}, (), 'Log.csv', 'the file is empty only at the first call, so the header is written once'),
    ('Write `save_marks(marks)`, which writes a dictionary such as `{"Ira": 78, "Om": 64}` to `Marks.csv` as rows '
     '`name,marks`, with that header.', '''import csv

def save_marks(marks):
    with open("Marks.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "marks"])
        for name in marks:
            writer.writerow([name, marks[name]])

save_marks({"Ira": 78, "Om": 64})
''', {}, (), 'Marks.csv', 'a loop over a dictionary gives its keys; each row is a list of the key and its value'),
    ('Write `add_users()`, which asks how many users, then a user id and a city for each, and adds every row to '
     '`Users.csv` with one `writerows()`.', '''import csv

def add_users():
    rows = []
    n = int(input("How many? "))
    for i in range(n):
        rows.append([input("User id: "), input("City: ")])
    with open("Users.csv", "a", newline="") as f:
        csv.writer(f).writerows(rows)

add_users()
''', {}, ('2', 'neha5', 'Pune', 'om12', 'Agra'), 'Users.csv', 'the rows are collected in a list first, then written '
     'at once'),
]


def page_66():
    md = head('Online for 6.6: CSV files and `writer()`', 'section 6.6', 'The book writes the day\'s orders with '
              '`writerow()` and `writerows()`, and shows `newline=""` as Figures 6.5 and 6.6; this page opens the file '
              'as a spreadsheet does, keeps a comma inside a value, sends one order through `pickle` and through '
              '`csv`, sorts out what `writerow()` takes, goes beyond the syllabus to other delimiters and '
              '`DictWriter`, and has five "write the rows" tasks')
    md += book_fig('c06-csv-three-v1.png', 'Sales.csv three ways', 'Figure 6.5, larger: `Sales.csv` in Notepad, in a '
                   'spreadsheet, and as the lists that `csv.reader()` gives.')

    md += more_on('6.6', '`Sales.csv` opened in a spreadsheet, and a value with a comma in it')
    rows = [ln.split(',') for ln in SALES_CSV.strip().split('\n')]
    md += ('A spreadsheet opens a CSV file by splitting each line at its commas: line 1 goes into row 1, each field '
           'into the next column. `Sales.csv` becomes this grid (the letters and numbers are the spreadsheet\'s):\n\n')
    md += table(['', 'A', 'B', 'C', 'D'], [[f'**{i}**'] + r for i, r in enumerate(rows, 1)], 'clllr')
    md += ('The spreadsheet shows the numbers at the right of their cells, because it turns digits into numbers as it '
           'reads them. Python\'s reader does not: to it, `1598` stays the string `\'1598\'`. Saved from the '
           'spreadsheet as CSV, the file is again plain lines with commas.\n\n')
    body, rc = shown(COMMA, showfile='Items.csv')
    ok(rc.files['Items.csv'] == 'item,price\n"Kurta, cotton",799\n"Shirt ""slim fit""",999\n', rc.files)
    ok(rc.out == "['item', 'price']\n['Kurta, cotton', '799']\n['Shirt \"slim fit\"', '999']", rc.out)
    md += ('**A comma inside a value** would split it in two. The writer sees the comma and puts the whole value in '
           'double quotes; the reader takes everything inside the quotes as one field. **A quote inside a value** is '
           'written twice, `""`, so that it is not taken as the end of the quotes. Neither needs any code from us:\n\n'
           + body)
    md += book_fig('c06-newline-v1.png', 'The same rows with and without newline=""', 'Figure 6.6, larger: without '
                   '`newline=""` the disk holds `\\r\\r\\n`, and the reader gives an empty list after every row.')
    md += ('On Colab and on Linux a line ends with `\\n` alone, so the doubled line ends of Figure 6.6 happen only on '
           'Windows. `newline=""` is right on every computer, and the papers expect it.\n\n')

    md += explained('one order, two round trips')
    md += site_fig('c06-round-trips.png', 'One order through pickle and through csv', '`pickle` gives back an equal '
                   'list; `csv` gives back strings.')
    rt = run('import csv, pickle\norder = [501, "Kurta", 2, 1598]\nwith open("O.dat", "wb") as f:\n    '
             'pickle.dump(order, f)\nwith open("O.csv", "w", newline="") as f:\n    csv.writer(f).writerow(order)\n'
             'with open("O.dat", "rb") as f:\n    a = pickle.load(f)\nwith open("O.csv", newline="") as f:\n'
             '    b = next(csv.reader(f))\nprint(a == order, a[3] + 1)\nprint(b == order, b[3] + "1")\n')
    ok(rt.out == 'True 1599\nFalse 15981', rt.out)
    md += ('Read back, the binary order is equal to the one written: `a[3] + 1` is `1599`. The CSV order is not: its '
           'amount is the string `\'1598\'`, and `+ "1"` joins it to `\'15981\'`. That one difference decides most '
           'CSV answers: every number field is turned back with `int()` or `float()` before it is used.\n\n')

    md += explained('what `writerow()` takes')
    trows = []
    for call, what in ROWS3:
        r = run(f'import csv\nwith open("T.csv", "w", newline="") as f:\n    csv.writer(f).{call}\n')
        line = r.files['T.csv'].rstrip('\n').replace('\n', ' / ')
        trows.append([c(call), what, c(line)])
    ok([t[2] for t in trows] == ['`A,B,C`', '`ABC`', '`A,B,C`', '`A,B / C,D`', '`"[1, 2]","[3, 4]"`'], trows)
    md += ('`writerow()` goes over what it is given, item by item, and writes each item as a field. So what matters is '
           'what one item is. Each call was run on a new file:\n\n' + table(['The call', 'It gets', 'The file holds'],
                                                                           trows))
    md += ('**The first and the third give the same line**, `A,B,C`, for different reasons: a string is a sequence of '
           'characters. The last shows what `writerow()` does with a list of lists: each inner list is written as its '
           'text, in quotes, because it has commas in it. For many rows, use `writerows()`.\n\n')

    rd = run(DELIM)
    ok(rd.out == "[['item', 'qty'], ['Kurta', '2'], ['Jeans', '1']]\n[['item;qty'], ['Kurta;2'], ['Jeans;1']]", rd.out)
    ok(rd.files['Tab.txt'] == 'item\tqty\nKurta\t2\nJeans\t1\n', rd.files['Tab.txt'])
    rw = run(DICTW)
    ok(rw.out == 'Kurta 1598\nJeans 1299' and rw.files['Orders.csv'].startswith('order_id,item,amount\n'), rw.out)
    md += beyond('other delimiters, and `DictWriter`', (
        '**Other delimiters.** In countries that write a decimal comma (`12,5`), CSV files often use `;` between the '
        'fields, and some files use a tab. `delimiter=` tells the writer and the reader which character to use:\n\n'
        + lined(DELIM) + '\n' + out_box(rd.out) + '\n'
        'Read with the wrong delimiter (the second list), each line is one field, `\'item;qty\'`. A file in the '
        'examination uses commas, so `delimiter=` is never needed there.\n\n'
        '**`DictWriter`** writes each row from a dictionary, the columns named in `fieldnames`; `writeheader()` writes '
        'those names as the header. `DictReader` gives each row back as a dictionary, the header as its keys:\n\n'
        + lined(DICTW) + '\n' + out_box(rw.out) + '\n'
        + file_box('Orders.csv', rw.files['Orders.csv'], 'after the run') +
        'Neither is in the syllabus; `writer()` and `reader()` are.'))

    md += practice('"write the rows" tasks')
    md += 'Each answer was run; the file it left is shown below it.\n\n'
    for i, (q, src, files, typed, showf, why) in enumerate(WRITE_TASKS, 1):
        part, r = task(i, q, src, files, typed, showf, why)
        if i == 3:
            ok(r.files['Log.csv'] == 'item,amount\nCap,399\nBelt,450\n', r.files)
        md += part
    write('more-6-6-csv-and-writer.md', md)


# ================================================================== 6.7 reading a CSV file
DAY = 'order_id,item,qty,amount\n601,Kurta,1,799\n602,Jeans,2,2598\n603,Kurta,2,1598\n604,Scarf,1,349\n605,Jeans,1,1299\n'
DAYF = {'Day.csv': DAY}

LARGEST = '''# the largest order of the day
import csv

def largest_order():
    best = None
    with open("Day.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if best is None or int(row[3]) > int(best[3]):
                best = row
    print("Largest:", best[0], best[1], best[3])

largest_order()
'''

OF_ITEM = '''# the orders of one item, and how many pieces
import csv

def orders_of(item):
    pieces = 0
    with open("Day.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[1] == item:
                print(row[0], row[2], row[3])
                pieces = pieces + int(row[2])
    print(pieces, item, "in all")

orders_of("Kurta")
'''

PER_ITEM = '''# the total for each item, in a dictionary
import csv

def total_per_item():
    totals = {}
    with open("Day.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            item = row[1]
            totals[item] = totals.get(item, 0) + int(row[3])
    for item in totals:
        print(item, totals[item])

total_per_item()
'''

CONVERT = '''# convert before you calculate
row = ["501", "Kurta", "2", "1598"]
print(row[3] + "50")
print(int(row[3]) + 50)
print(row[2] * 3)
print(int(row[2]) * 3)
print(int("007"))
'''

EMPTY_NEXT = '''# a file with nothing in it: next(reader) and next(reader, None)
import csv
with open("Empty.csv", newline="") as f:
    reader = csv.reader(f)
    print(next(reader, None))
with open("Empty.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
'''

BREAK_FIELD = '''# a value with a line break in it
import csv
with open("Notes.csv", "w", newline="") as f:
    csv.writer(f).writerow(["Kurta", "wash cold\\ndry in shade"])
with open("Notes.csv", newline="") as f:
    for row in csv.reader(f):
        print(row)
with open("Notes.csv") as f:
    print(len(f.readlines()), "lines in the file")
'''

MARKS = 'roll,name,marks\n1,Ira,78\n2,Om,64\n3,Zoya,91\n4,Kabir,58\n'
RENT = 'R1,Scooter,450\nR2,Car,2200\nR3,Bike,300\nR4,Car,2600\n'
CSV_TASKS = [
    ('`Marks.csv` has the header `roll,name,marks`. Write `count_above(m)`, which returns the number of students with '
     'more than `m` marks. Call it with 60.', '''import csv

def count_above(m):
    count = 0
    with open("Marks.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if int(row[2]) > m:
                count = count + 1
    return count

print(count_above(60))
''', {'Marks.csv': MARKS}, None, '78, 64 and 91 are above 60; `int()` before the comparison'),
    ('Write `average_marks()`, which displays the average marks of `Marks.csv`.', '''import csv

def average_marks():
    total = 0
    count = 0
    with open("Marks.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            total = total + int(row[2])
            count = count + 1
    print("Average:", total / count)

average_marks()
''', {'Marks.csv': MARKS}, None, 'the total and the count, then one division after the loop'),
    ('Write `show_topper()`, which displays the name and the marks of the student with the highest marks.',
     '''import csv

def show_topper():
    top = None
    with open("Marks.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if top is None or int(row[2]) > int(top[2]):
                top = row
    print(top[1], top[2])

show_topper()
''', {'Marks.csv': MARKS}, None, 'keep the best row so far; compare numbers, not strings'),
    ('`Rentals.csv` has **no header**; each row is `[rental_id, vehicle, charge]`. Write `count_cars()`, which displays '
     'the number of rentals of a Car and their total charge.', '''import csv

def count_cars():
    count = 0
    total = 0
    with open("Rentals.csv", newline="") as f:
        for row in csv.reader(f):
            if row[1] == "Car":
                count = count + 1
                total = total + int(row[2])
    print(count, "cars, total", total)

count_cars()
''', {'Rentals.csv': RENT}, None, 'no header, so no `next()`: with it, the first rental would be lost'),
    ('Write `copy_toppers()`, which copies the rows of `Marks.csv` with 75 marks or more to a new file `Top.csv`, with '
     'the same header.', '''import csv

def copy_toppers():
    with open("Marks.csv", newline="") as src, \\
         open("Top.csv", "w", newline="") as dst:
        reader = csv.reader(src)
        writer = csv.writer(dst)
        writer.writerow(next(reader))
        for row in reader:
            if int(row[2]) >= 75:
                writer.writerow(row)

copy_toppers()
''', {'Marks.csv': MARKS}, 'Top.csv', '`next(reader)` gives the header row, and `writerow()` writes it to the copy'),
    ('Write `find_roll(r)`, which displays the name of roll number `r` in `Marks.csv`, or "Not found".', '''import csv

def find_roll(r):
    found = False
    with open("Marks.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[0] == str(r):
                print(row[1])
                found = True
    if not found:
        print("Not found")

find_roll(3)
find_roll(8)
''', {'Marks.csv': MARKS}, None, 'the roll in the file is a string; `str(r)` makes the two sides the same type'),
]


def page_67():
    md = head('Online for 6.7: reading a CSV file with `reader()`', 'section 6.7', 'The book counts the orders and '
              'totals them, skips the header with `next()`, and copies the big orders; this page finds the largest '
              'order, the orders of one item and the total for each item, traces the running total, shows why a '
              'value must be converted first, and has six CSV tasks to write')
    md += more_on('6.7', 'the largest order, the orders of one item, and the total for each item')
    md += ('These three use a longer day, `Day.csv`, with two orders of some items:\n\n' + file_box('Day.csv', DAY))
    body, rl = shown(LARGEST, DAYF)
    ok(rl.out == 'Largest: 602 Jeans 2598', rl.out)
    md += ('**The largest order.** `best` keeps the row with the largest amount so far; `None` means "no row yet", so '
           'the first row is always kept. The test compares numbers: as strings, `\'799\'` would beat `\'2598\'`.\n\n'
           + body)
    body, ro = shown(OF_ITEM, DAYF)
    ok(ro.out == '601 1 799\n603 2 1598\n3 Kurta in all', ro.out)
    md += '**The orders of one item.** A test on the item, and a sum of the quantities:\n\n' + body
    body, rp = shown(PER_ITEM, DAYF)
    ok(rp.out == 'Kurta 2397\nJeans 3897\nScarf 349', rp.out)
    md += ('**The total for each item.** A dictionary keeps one total for each item. `totals.get(item, 0)` gives the '
           'total so far, or 0 for an item not seen yet (Class XI, dictionaries):\n\n' + body)

    md += explained('the running total, row by row')
    rt = run(K.block('Count and total'), SALES)
    ok(rt.out == '3 orders, total 5294', rt.out)
    count, total, rows = 0, 0, [['before the loop', '', '`0`', '`0`']]
    for ln in SALES_CSV.strip().split('\n')[1:]:
        row = ln.split(',')
        count, total = count + 1, total + int(row[3])
        rows.append([c(repr(row)), f'`int({row[3]!r})` is `{int(row[3])}`', f'`{count}`', f'`{total}`'])
    ok([r[3] for r in rows] == ['`0`', '`1598`', '`2897`', '`5294`'], rows)
    md += ('The function `total_sales()` of section 6.7, after `next(reader)` has taken the header:\n\n'
           + table(['`row`', 'The amount', '`count`', '`total`'], rows))
    md += ('Each turn adds one to `count` and the amount, as a number, to `total`. Without `int()`, line 12 would add a '
           'string to the number 0 and stop with a `TypeError` at the first row.\n\n')
    re_ = run_f('total = 0\nrow = ["501", "Kurta", "2", "1598"]\ntotal = total + row[3]\n')
    ok(re_.msg == 'TypeError: unsupported operand type(s) for +: \'int\' and \'str\'', re_.msg)
    md += out_box(f'{re_.msg}', 'Without int(): the error') + '\n'

    md += explained('convert before you calculate')
    rc = run(CONVERT)
    ok(rc.out == '159850\n1648\n222\n6\n7', rc.out)
    md += ('A field from the reader is a string, and the string operators do something different from the number ones '
           '(Class XI, strings):\n\n' + lined(CONVERT) + '\n' + out_box(rc.out) + '\n')
    md += table(['Line', 'Strings', 'Numbers'], [
        ['3 and 4', '`+` joins: `\'1598\' + \'50\'` is `\'159850\'`', '`+` adds: 1648'],
        ['5 and 6', '`*` repeats: `\'2\' * 3` is `\'222\'`', '`*` multiplies: 6'],
        ['7', '`"007"` keeps its zeros', '`int("007")` is 7: the zeros are gone']])
    md += ('So convert a field just before a sum, a product or a `>` test, and leave ids such as `"007"` as strings: '
           'they are only compared, and their zeros matter.\n\n')

    re1 = run_f(EMPTY_NEXT, {'Empty.csv': ''})
    ok(re1.out == 'None' and re1.msg == 'StopIteration', (re1.out, re1.msg))
    rb = run(BREAK_FIELD)
    ok(rb.out == "['Kurta', 'wash cold\\ndry in shade']\n2 lines in the file", rb.out)
    md += beyond('`next(reader, None)`, and a line break inside a field', (
        '**An empty file.** `next(reader)` on a file with no rows raises `StopIteration`. Given a second value, '
        '`next(reader, None)` returns that value in place of the error, so a program can test for an empty file:\n\n'
        + lined(EMPTY_NEXT) + '\n' + out_box(f'{re1.out}\nError on line {re1.line}:\n{re1.msg}', 'Output and error')
        + '\n**A line break inside a field.** The writer puts such a value in quotes; the reader joins the two lines '
        'back into one field. The file has two lines but one row:\n\n' + lined(BREAK_FIELD) + '\n' + out_box(rb.out)
        + '\nThis is why the `csv` module, and not `split(",")`, should read a CSV file. The papers\' files have neither '
        'case.'))

    md += see_it(SEECSV, 'the CSV reader', 'moves down `Sales.csv` a row at a time; choose whether the file has a '
                 'header and whether `next(reader)` is used, and watch the count and the total.')

    md += practice('the papers\' CSV tasks, with new files')
    md += ('The papers ask for these shapes: count the rows that pass a test, total or average a column, find the '
           'largest, search by an id, copy the matches; some files have a header and some do not. The files here are '
           'new.\n\n')
    want = {1: '3', 2: 'Average: 72.75', 3: 'Zoya 91', 4: '2 cars, total 4800', 6: 'Zoya\nNot found'}
    for i, (q, src, files, showf, why) in enumerate(CSV_TASKS, 1):
        name = next(iter(files))
        part, r = task(i, q, src, files, (), showf, why)
        if i in want:
            ok(r.out == want[i], (i, r.out))
        md += part
    md += trace_link('has three CSV loops on a new file, row by row, with `int()` and a total, a largest value and a '
                     'count, for you to fill in and check (the total of this section is traced above).')
    write('more-6-7-csv-reader.md', md)



# ================================================================== 6.8 text, binary or CSV?
WHICH = [
    ('The store\'s notice for the window, to be printed: "Sale on Friday, 20% off".', 'Text',
     'it is for people to read, line by line'),
    ('The day\'s orders, to be opened by the accounts team in a spreadsheet.', 'CSV', 'a table that a spreadsheet '
     'opens'),
    ('A game saves the player\'s level, score and a list of items, and loads them next time.', 'Binary',
     'Python objects that only the program reads back, with their types'),
    ('A log of every login, one line each, read by a person when something goes wrong.', 'Text',
     'lines written for people'),
    ('The marks of a class, to be sent to the school office, which uses a spreadsheet.', 'CSV',
     'rows of fields that people and spreadsheets share'),
    ('An app keeps each customer as a dictionary, with a list of past orders inside it.', 'Binary',
     'a dictionary holding a list: `pickle` keeps it as it is; CSV would flatten it into strings'),
    ('A teacher\'s comments on each project, a paragraph each.', 'Text', 'running text, not fields'),
    ('A price list that another shop\'s program will read.', 'CSV', 'plain text in a table form that any program '
     'can read; a pickled file can be read only by Python, and loading a stranger\'s pickle is unsafe'),
    ('A quiz app keeps its questions, each a list `[question, options, answer]`, for its own use.', 'Binary',
     'lists that come back as lists, with no splitting'),
    ('The readings of a temperature sensor, every minute, to be drawn as a chart in a spreadsheet.', 'CSV',
     'a time and a number in each row: a table for a spreadsheet'),
]

CARDS = [
    ('Text file', ['Lines of characters, for people', 'Open in `r`, `w`, `a`', '`write()`; `read()`, `readline()`, '
                   '`readlines()`', 'Comes back as strings', 'Ends with `\'\'`']),
    ('CSV file', ['A table, a row per line, fields split by commas', 'Open in `r`, `w`, `a` with `newline=""`',
                  '`csv.writer()`, `writerow()`; `csv.reader()`', 'Comes back as lists of strings: `int()` first',
                  'The loop just ends']),
    ('Binary file', ['Python objects as `pickle` bytes', 'Open in `rb`, `wb`, `ab`', '`pickle.dump()`; '
                     '`pickle.load()`', 'Comes back an equal object, numbers as numbers',
                     '`load()` raises `EOFError`']),
]


def page_68():
    md = head('Online for 6.8: text, binary or CSV?', 'section 6.8', 'The book compares the three kinds of file in '
              'Table 6.9; this page puts them on three cards and gives ten tasks to sort')
    md += explained('the three kinds of file, on cards')
    for title, points in CARDS:
        md += f'!!! note "{title}"\n\n' + ''.join(f'    - {p}\n' for p in points) + '\n'
    for t in ('newline=', 'EOFError', 'pickle.load(', 'readlines('):
        ok(t in K.MD, t)
    md += ('**Ask two questions.** Who will read the file, people or only this program? Is the data a table of plain '
           'values, or Python objects such as lists inside dictionaries? People and a table: CSV. People and running '
           'text: text. Only the program, and objects: binary.\n\n')
    md += practice('ten tasks: text, binary or CSV?')
    counts = {'Text': 0, 'CSV': 0, 'Binary': 0}
    for i, (q, ans, why) in enumerate(WHICH, 1):
        counts[ans] += 1
        md += f'**{i}.** {q}\n\n' + fold(f'**{ans}**: {why}.\n')
    ok(counts == {'Text': 3, 'CSV': 4, 'Binary': 3}, counts)
    md += ('**In the papers** this is a 1- or 2-mark "one difference" question; the book\'s model answer is in the Exam '
           'Corner.\n\n')
    write('more-6-8-text-binary-or-csv.md', md)


if __name__ == '__main__':
    page_66()
    page_67()
    page_68()
    print(checks[0], 'checks passed')
