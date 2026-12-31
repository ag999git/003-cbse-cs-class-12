"""Part D, Chapter 15, Online for 15.2 (step 5d, 31 Dec 2026; plan part-d-online-plan-v1.md, 3.5). Writes in
book/practical/015-project-guide/:
- worked-project.md        the CSV version as printed (read from the chapter, never typed again), its printed run,
                           and every row of the test table run on its own; "do not list" (it holds printed code)
- worked-project-mysql.md  the same project with the table ORDERLINE; the same menu; the same test table
- model-report.md          the report of the worked project under the eight headings of section 15.4 (new text)
- twelve-ideas.md          each idea of Table 15.3 with its data, its menu, the first two steps of its plan
and the downloads in book/assets/project/. The report template (Word and PDF) is made by
01-chapters/ch15-project-guide/tools/online/report_template_v1.py.
Every run: Python 3.12, and MySQL 8.4 on the book's own server through the daughter's tools/ch13_common.py (used,
never changed). The two versions must print the same invoices. Run: py -3.12 -X utf8 tools/ch15_project.py"""
import contextlib
import csv
import io
import os
import pickle
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch13_common import R, Server, quick  # noqa: E402
from ch11_common import PROJECT, ROOT  # noqa: E402

CH = PROJECT / '01-chapters' / 'ch15-project-guide'
MD = max(CH.glob('ch15-project-guide-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name)[1]))
D = ROOT / 'book' / 'practical' / '015-project-guide'
DL = ROOT / 'book' / 'assets' / 'project'
ORDERLINE = CH / 'tools' / 'online' / 'orderline-v1.sql'
NOINDEX = '---\nrobots: noindex\n---\n\n'
FAILS = []
CHECKS = [0]


def ok(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


def box(text, lang='text'):
    return f'```{lang}\n{text.rstrip(chr(10))}\n```\n\n'


# ------------------------------------------------------------------ the printed project
src_md = MD.read_text(encoding='utf-8')
m = re.search(r'```python \{lines data=Orders\.csv showfile=Orders\.csv input=([^ ]+) label=invoice\.py\}\n(.*?)```',
              src_md, re.S)
ok(m, 'the program in the chapter')
BOOK_TYPED = m[1].split('|')
CSV_PROGRAM = m[2]
ORDERS = re.search(r'```file \{name=Orders\.csv\}\n(.*?)```', src_md, re.S)[1]
BOOK_OUT = re.search(r'```output\n(1 Add a line.*?)```', src_md, re.S)[1].rstrip('\n')

TESTS = [  # the rows of Table 15.2: (input, expected, typed, what must be printed, the file must be ...)
    ('Invoice of 1001', '3 categories, 5229.78', ['2', '1001', '3'], ['To pay: 5229.78'], 'same'),
    ('Quantity `one`', 'Refused, nothing written', ['1', '1002', 'Belt', 'Bags', 'one', '3'],
     ['Quantity and price must be whole numbers'], 'same'),
    ('Category `clothing`', 'Accepted as `Clothing`', ['1', '1002', 'Socks', 'clothing', '3', '99', '3'],
     ['Added to order 1002'], 'one more line'),
    ('Category `Toys`', 'Refused', ['1', '1002', 'Teddy', 'Toys', '3'],
     ["Category must be one of ['Clothing', 'Footwear', 'Bags']"], 'same'),
    ('Order 1009', '`No such order`', ['2', '1009', '3'], ['No such order'], 'same'),
    ('No `Orders.csv` yet', '`No orders yet`', ['2', '1001', '3'], ['No orders yet', 'No such order'], 'none'),
    ('Choice `7`', '`Choose 1 to 3`', ['7', '3'], ['Choose 1 to 3'], 'same'),
]


def run_csv(typed, with_file=True):
    """(screen, the file afterwards or None): the CSV version in a fresh folder."""
    feed, buf = iter(typed), io.StringIO()

    def ask(prompt=''):
        v = next(feed)
        buf.write(prompt + v + '\n')
        return v
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            if with_file:
                Path('Orders.csv').write_text(ORDERS, encoding='utf-8', newline='')
            with contextlib.redirect_stdout(buf):
                exec(compile(CSV_PROGRAM, 'invoice.py', 'exec'), {'input': ask, '__name__': '__main__'})
            after = Path('Orders.csv').read_text(encoding='utf-8') if Path('Orders.csv').exists() else None
        finally:
            os.chdir(here)
    ok(not list(feed), ('typed values left', typed))
    return buf.getvalue().rstrip('\n'), after


# ------------------------------------------------------------------ the MySQL version
MYSQL_PROGRAM = '''# The store's orders and GST invoice, with MySQL (a Class XII project)
# The table ORDERLINE has one row for each line of an order:
# line number, order number, item, category, quantity, price
import mysql.connector

GST = {"Clothing": 5, "Footwear": 12, "Bags": 18}  # per cent

def add_line(con):
    """Ask for one line of an order and add it to the table."""
    try:
        order = int(input("Order no: "))
        item = input("Item: ")
        category = input("Category: ").title()   # bags -> Bags
        if category not in GST:
            print("Category must be one of", list(GST))
            return
        qty = int(input("Quantity: "))
        price = int(input("Price: "))
    except ValueError:                       # a word, not a number
        print("Order no, quantity and price must be whole numbers")
        return
    cur = con.cursor()
    cur.execute("SELECT MAX(LineNo) FROM ORDERLINE")
    last = cur.fetchone()[0]                 # None: no line yet
    line = 1 if last is None else last + 1
    cur.execute("INSERT INTO ORDERLINE VALUES"
                " (%s, %s, %s, %s, %s, %s)",
                (line, order, item, category, qty, price))
    con.commit()                             # keep the new row
    print("Added to order", order)

def invoice(con):
    """Print the invoice of one order, grouped by category."""
    order = input("Order no: ")
    cur = con.cursor()
    cur.execute("SELECT Item, Qty, Price FROM ORDERLINE"
                " WHERE OrderNo = %s ORDER BY LineNo", (order,))
    rows = cur.fetchall()                    # a list of tuples
    if len(rows) == 0:
        print("No such order")
        return
    print("Invoice for order", order)
    for item, qty, price in rows:
        print(" ", item, qty, "x", price, "=", qty * price)
    cur.execute("SELECT Category, SUM(Qty * Price) FROM ORDERLINE"
                " WHERE OrderNo = %s GROUP BY Category"
                " ORDER BY MIN(LineNo)", (order,))
    to_pay = 0
    for category, amount in cur.fetchall():
        amount = int(amount)                 # SUM() gives a Decimal
        tax = amount * GST[category] / 100
        print(" ", category, amount, "+ GST",
              GST[category], "% =", round(tax, 2))
        to_pay = to_pay + amount + tax
    print("To pay:", round(to_pay, 2))

con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="store")
while True:                                  # the menu
    print("1 Add a line  2 Invoice  3 Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_line(con)
    elif choice == "2":
        invoice(con)
    elif choice == "3":
        break
    else:
        print("Choose 1 to 3")
con.close()
'''
MYSQL_TESTS = [(t[0].replace('No `Orders.csv` yet', 'An empty ORDERLINE'),
                t[1].replace('`No orders yet`', '`No such order`'), t[2],
                ['No such order'] if 'Orders.csv' in t[0] else
                [w.replace('Quantity and price must', 'Order no, quantity and price must') for w in t[3]], t[4])
               for t in TESTS]


def lines_table():
    kind, out, _ = R.run('SELECT * FROM ORDERLINE;', 'store', False)
    ok(kind == 'output', out)
    return out


def run_mysql(srv, typed, empty=False):
    srv.fresh(ORDERLINE.read_text(encoding='utf-8') + ('\nDELETE FROM ORDERLINE;' if empty else ''))
    kind, out = quick(MYSQL_PROGRAM, typed)
    ok(kind == 'output', (typed, out))
    return '\n'.join(out), lines_table()


# ------------------------------------------------------------------ pages
def test_table(rows):
    t = '| Input | Expected | Got |\n|---|---|---|\n'
    return t + ''.join(f'| {a} | {b} | {c} |\n' for a, b, c in rows) + '\n'


FLOW = ROOT / 'book' / 'assets' / 'images' / 'ch15'
FLOWS = [  # (picture, what it shows, how to read it); drawn and walked against Python by tools/ch15_flow.py
    ('c15-flow-menu.png', 'The menu (the main part of the program)', 'Boxes 4, 6 and 8 test the choice one after '
     'another. After 5, 7 or 9 the line goes back up to box 2, so the menu is shown again; only `3` reaches box 10, '
     'where `break` ends the loop.', 640),
    ('c15-flow-add-line.png', '`add_line()`', 'Three tests guard the file: box 4 the category, boxes 7 and 9 the '
     'quantity and the price. A No at any of them ends the function at box 13 without writing; only the path '
     'through box 10 adds a row to `Orders.csv`. The grey boxes are the two messages of refusal.', 420),
    ('c15-flow-lines-of.png', '`lines_of(order)`', 'Boxes 6 to 9 are the loop over the rows of the file: a row whose '
     'first field is the order number is kept (box 9). With no file at all, box 3 goes to box 11, and box 12 '
     'returns the empty list.', 420),
    ('c15-flow-invoice.png', '`invoice()`', 'Two loops, one after the other. Boxes 9 to 13 go over the lines of '
     'the order, print each one and add its amount to the total of its category. Boxes 16 to 19 go over the '
     'categories, add the GST of each and build `to_pay`, printed at box 20.', 420),
]


def flowcharts():
    t = ['## The flowcharts',
         'One flowchart for each part of the program, drawn with the box numbers of the book\'s other flowcharts. '
         'Each one was checked by walking it box by box with the same typed values as the runs below: it prints '
         'what the program prints and leaves the same file.']
    for name, what, how, width in FLOWS:
        ok((FLOW / name).exists(), ('flowchart missing', name))
        t += [f'**{what}.** {how}',
              f'![Flowchart: {what.replace("`", "")} of invoice.py](../../assets/images/ch15/{name}){{ width="{width}" }}']
    return t


def page_csv():
    for ln in CSV_PROGRAM.split('\n'):
        ok(len(ln) <= 72, ('csv line', ln))
    out, after = run_csv(BOOK_TYPED)
    ok(out == BOOK_OUT, 'the printed run is what the program prints')
    t = [NOINDEX + '# The worked project: the CSV version',
         '*Chapter 15 · Section 15.2 · The program and the run are the book\'s own, from *Computer Science with '
         'Python, CBSE Class XII* (Trividya), Chapter 15; here every row of the test table is run on its own. Every '
         'output was made by running the program with Python 3.12.*',
         '**Downloads.** [invoice.py](../../assets/project/invoice.py){ download="invoice.py" } and the file it '
         'starts with, [Orders.csv](../../assets/project/Orders.csv){ download="Orders.csv" }. Put both in one '
         'folder and run `invoice.py` (F5 in IDLE).',
         '## The program', box(CSV_PROGRAM, 'python').rstrip(),
         '## The file at the start', box(ORDERS).rstrip()] + flowcharts() + [
         '## The run of the book', 'The same eleven entries as section 15.2, one after another:', box(out).rstrip(),
         '`Orders.csv` after the run:', box(after).rstrip(),
         '## Every row of the test table, run on its own',
         'Each run starts with the file as above (or, for row 6, with no file at all), so that one test does not '
         'change the next.']
    got = []
    for i, (inp, exp, typed, want, fstate) in enumerate(TESTS, 1):
        out, after = run_csv(typed, with_file=fstate != 'none')
        for w in want:
            ok(w in out, (inp, w, out))
        if fstate == 'same':
            ok(after == ORDERS, (inp, 'file not changed'))
        elif fstate == 'one more line':
            ok(after == ORDERS + '1002,Socks,Clothing,3,99\n', (inp, after))
        else:
            ok(after is None, (inp, 'no file made by an invoice'))
        got.append((inp, exp, 'Yes' if 'Refused' not in exp else 'Refused'))
        t += [f'**Test {i}: {inp}.** Expected: {exp}.', box(out).rstrip()]
        if fstate == 'one more line':
            t += ['`Orders.csv` after it, with the new line at the end:', box(after).rstrip()]
        elif fstate == 'same' and '1' in typed[:1]:
            t += ['`Orders.csv` after it is the same as at the start: nothing was written.']
    t += ['## The test table, as the runs filled it', test_table(got).rstrip(),
          'The MySQL version of the same project: [The worked project with MySQL](worked-project-mysql.md). The '
          'report of this project, written out as a model: [The model report](model-report.md).',
          '---', '**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.2.']
    (D / 'worked-project.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')
    (DL / 'invoice.py').write_text(CSV_PROGRAM, encoding='utf-8', newline='\n')
    (DL / 'Orders.csv').write_text(ORDERS, encoding='utf-8', newline='\n')
    return got


def page_mysql(srv):
    for ln in MYSQL_PROGRAM.split('\n'):
        ok(len(ln) <= 72, ('mysql line', ln))
    srv.fresh(ORDERLINE.read_text(encoding='utf-8'))
    start = lines_table()
    out, after = run_mysql(srv, BOOK_TYPED)
    csv_out, _ = run_csv(BOOK_TYPED)
    same = [ln for ln in out.split('\n') if 'must be whole' not in ln]
    ok(same == [ln for ln in csv_out.split('\n') if 'must be whole' not in ln], ('the two versions differ', out))
    t = ['# The worked project with MySQL',
         '*Chapter 15 · Section 15.2 · The same project as the book\'s, with a MySQL table, `ORDERLINE`, in place of '
         'the file `Orders.csv`: the same menu, the same invoices, the same test table. Every output was made by '
         'running the program with Python 3.12 and MySQL 8.4.*',
         '**What changes.** `lines_of()` is gone: one `SELECT ... WHERE OrderNo = %s` gives the lines of an order, '
         'and the totals of the categories come from one `GROUP BY` (Chapters 12 and 13). A new line is an '
         '`INSERT` with `commit()`. The connection is made once, before the menu, and closed after it. Each line of '
         'the table has a line number, its primary key: the program gives the next one, from `MAX(LineNo)`.',
         '**Downloads.** [invoice_mysql.py](../../assets/project/invoice_mysql.py){ download="invoice_mysql.py" } and '
         '[orderline.sql](../../assets/project/orderline.sql){ download="orderline.sql" }, which makes the table in '
         'the store\'s database (run the store\'s file of Chapter 11 first, then `source` this one, as [MySQL: the '
         'first ten minutes](../../get-started/mysql-first-ten-minutes.md) shows). Put your own password in place of '
         '`your_password`.',
         '## The table', box(ORDERLINE.read_text(encoding='utf-8').split('USE store;\n')[1], 'sql').rstrip(),
         '`SELECT * FROM ORDERLINE;` at the start:', box('\n'.join(start)).rstrip(),
         '## The program', box(MYSQL_PROGRAM, 'python').rstrip(),
         '**Why `int(amount)`.** MySQL\'s `SUM()` gives a `Decimal`, a number type of its own; `int()` makes it a '
         'whole number again, so the GST is worked out and printed as in the CSV version.',
         '**Why `ORDER BY MIN(LineNo)`.** It keeps the categories in the order their first line was added, as the CSV '
         'version prints them; without it, MySQL may give the groups in any order.',
         '## The run of the book', 'The same entries as section 15.2. The invoices are the same as the CSV '
         'version\'s, number for number:', box(out).rstrip(),
         '`SELECT * FROM ORDERLINE;` after the run:', box('\n'.join(after)).rstrip(),
         '## Every row of the test table, run on its own',
         'Each run starts with the four lines above (row 6 with an empty table).']
    got = []
    for i, (inp, exp, typed, want, fstate) in enumerate(MYSQL_TESTS, 1):
        out, after = run_mysql(srv, typed, empty=fstate == 'none')
        for w in want:
            ok(w in out, (inp, w, out))
        rows = sum(1 for ln in after if re.match(r'\|\s+\d', ln))
        ok(rows == {'same': 4, 'one more line': 5, 'none': 0}[fstate], (inp, rows))
        got.append((inp, exp, 'Yes' if 'Refused' not in exp else 'Refused'))
        t += [f'**Test {i}: {inp}.** Expected: {exp}.', box(out).rstrip()]
        if fstate == 'one more line':
            t += ['The table after it:', box('\n'.join(after)).rstrip()]
    t += ['## The test table', test_table(got).rstrip()]
    (D / 'worked-project-mysql.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')
    (DL / 'invoice_mysql.py').write_text(MYSQL_PROGRAM, encoding='utf-8', newline='\n')
    (DL / 'orderline.sql').write_text(ORDERLINE.read_text(encoding='utf-8'), encoding='utf-8', newline='\n')


def page_report(got):
    out, _ = run_csv(TESTS[0][2])
    t = ['# The model report',
         '*Chapter 15 · Section 15.4 · The report of the worked project of section 15.2, written out under the eight '
         'headings of section 15.4, as a group might hand it in. Use it to see how much goes under each heading; '
         'write your own about your own project. The names in brackets are for you to fill in.*',
         '## 1. Title page',
         '**The store\'s orders and GST invoice**  \nA project in Computer Science (083), Class XII, session '
         '2026–27  \nBy [name], [name] and [name], Class XII [section], roll numbers [ ], [ ], [ ]  \n[School]  \n'
         'Guide teacher: [name]',
         '## 2. The problem',
         'A clothing store near our school sells clothes, footwear and bags. The GST rate is different for each of '
         'the three, and the staff worked out each invoice by hand, which was slow and sometimes wrong. Our program '
         'keeps every line of every order in a file and prints the invoice of any order, with the total and the GST '
         'of each category and the amount to pay.',
         '## 3. The plan',
         '**The data.** Each line of an order is one row of a CSV file, `Orders.csv`: the order number, the item, '
         'the category, the quantity and the price. We chose a CSV file because the store can also open it in a '
         'spreadsheet, and because the rows are all of one shape. The GST rates are in a dictionary in the program, '
         'with the category as the key, so that a new rate is one change in one place.',
         '**The functions.**', '',
         '| Function | What it does |\n|---|---|\n'
         '| `add_line()` | Asks for one line of an order, checks the category and the numbers, and adds it at the end '
         'of the file (mode `a`) |\n'
         '| `lines_of(order)` | Returns the rows of one order as a list; `[]` if there are none, with a message if '
         'the file is not there yet |\n'
         '| `invoice()` | Asks for an order number and prints each line, the total and GST of each category, and the '
         'amount to pay |',
         '**The menu.** 1 Add a line, 2 Invoice, 3 Exit, repeated by `while True` until 3; any other choice gives a '
         'message.',
         '## 4. The program',
         'The program in full, with its comments, as in [the worked project](worked-project.md) (about 70 lines). '
         'The file it uses, with its first rows:', box(ORDERS).rstrip(),
         '## 5. Test runs',
         'We tested each part with a normal input, a boundary input and a wrong one. Each test was run on its own, '
         'on the file above.', test_table(got).rstrip(),
         'One run, copied from the screen (test 1):', box(out).rstrip(),
         '## 6. Who did what',
         '- [Name 1]: the plan of the data and `add_line()`, with its checks.\n'
         '- [Name 2]: `lines_of()` and `invoice()`, and the GST arithmetic.\n'
         '- [Name 3]: the menu, the test table and this report.\n'
         '- All three: we ran each other\'s parts and can explain every line.',
         '## 7. What we would add next',
         '- A way to change or delete a line typed wrongly; now it can only be corrected in the file.\n'
         '- The date of each order, so that the store can see the sales of a day or a month.\n'
         '- The invoice saved to a text file, so that it can be printed or sent.\n'
         '- The same program with a MySQL table in place of the file, which we have tried (the MySQL version).',
         '## 8. Sources',
         '- Chapter 15 of our textbook gave the idea and the shape of the menu.\n'
         '- The store\'s manager told us how the invoices were made.\n'
         '- The GST rates in the program are only examples: the real rates are fixed by the government.',
         '---', '*How long is it?* Typed, this report is about eight pages with the program: the shortest a report '
         'may be (section 15.4). A bigger project needs more under 3 and 5, not more pages of program.']
    (D / 'model-report.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')


# ------------------------------------------------------------------ the twelve ideas
IDEAS = [  # (name as Table 15.3, chapters, who uses it, data kind, data text, menu, step 1, step 2, make it yours)
    ('Library returns', '3, 4, 6', 'the school library', 'binary', ('Library.dat', [
        [101, 'Python Basics', ''], [102, 'The Night Train', 'Meher'], [103, 'Small Wonders', '']]),
     'each record is `[book number, title, issued to]`; `""` when the book is in',
     '1 Add a book · 2 Issue · 3 Return (with the days late) · 4 Books that are in · 5 Exit',
     'Write `add_book()` and `show_all()`, and test them with three books.',
     'Write `issue()`: read every record into a list, change the one whose number matches, and write the list '
     'back with `"wb"` (Chapter 6, section 6.5).',
     'The fine for each day late, kept as one constant at the top, so that the librarian can change it.'),
    ('Canteen orders', '3, 6', 'the school canteen', 'csv', ('Canteen.csv', 'Time,Item,Qty,Price\n10:05,Samosa,2,15\n'
                                                             '10:07,Tea,1,10\n10:12,Samosa,3,15\n'),
     'a header row, then one row for each item of an order',
     '1 Add an order · 2 Total of each item · 3 Total of the day · 4 Exit',
     'Write `add_order()`, which adds rows in mode `"a"` with `newline=""`, and read the file back to see them.',
     'Write `item_totals()`, which adds up the amount of each item in a dictionary, as section 6.7 counts.',
     'The item sold most, and the busiest half hour.'),
    ('Report cards', '11, 12, 13', 'a class teacher', 'mysql',
     "CREATE TABLE MARKS (Roll INT PRIMARY KEY, Name VARCHAR(15) NOT NULL,\n  Stream VARCHAR(10), English INT, "
     "Maths INT, CS INT);\nINSERT INTO MARKS VALUES (1, 'Aarav', 'Science', 82, 91, 95),\n  (2, 'Diya', 'Commerce', "
     "88, 76, 84),\n  (3, 'Kabir', 'Science', 70, 64, 72);",
     'one row for each student, a column for each subject',
     '1 Add a student · 2 Report card of a roll number · 3 Average of each stream · 4 Exit',
     'Make the table and insert three students in MySQL; write the `SELECT` of the report card and try it there.',
     'Write `report_card()` in Python: `%s` for the roll number, `fetchone()`, the total and the grade worked out '
     'in Python (Chapter 13).',
     'The rank of each student in the class, by `ORDER BY` the total.'),
    ('Clinic appointments', '11, 13', 'a doctor\'s clinic', 'mysql',
     "CREATE TABLE APPOINTMENT (ApptNo INT PRIMARY KEY,\n  Patient VARCHAR(15) NOT NULL, Phone CHAR(10),\n  ADate "
     "DATE, Slot CHAR(5));\nINSERT INTO APPOINTMENT VALUES\n  (1, 'Kiran', '9000000301', '2027-01-04', '10:00'),\n  "
     "(2, 'Lata', '9000000302', '2027-01-04', '10:15');",
     'one row for each appointment: the date and the time slot',
     '1 Book · 2 Cancel · 3 The list of one day · 4 Exit',
     'Make the table; write `day_list()`, a `SELECT ... WHERE ADate = %s ORDER BY Slot`, and test it.',
     'Write `book()`: before the `INSERT`, a `SELECT` of the same date and slot, so that a slot is never given '
     'twice; then `commit()`.',
     'A message when a day is full, and the first free slot.'),
    ('Stock and reorder list', '3, 6', 'a small shop', 'binary', ('Stock.dat', [
        ['K101', 'Kurta', 12, 5], ['J204', 'Jeans', 3, 4], ['C330', 'Cap', 0, 6]]),
     'each record is `[code, name, in stock, reorder level]`',
     '1 Add an item · 2 A sale (the stock goes down) · 3 The reorder list · 4 Exit',
     'Write `add_item()` and `show_all()`; test them with three items.',
     'Write `sale()`: find the item, refuse a sale of more than is in stock, and write the list back with `"wb"`.',
     'A purchase that raises the stock, and the value of the stock.'),
    ('Quiz with a leaderboard', '4, 5, 6', 'a class quiz', 'text+csv', ('Questions.txt', 'Which file mode adds at the '
                                                                        'end?|r|w|a|a\nWhat does pop() take?|the '
                                                                        'first|the top|every one|the top\n'),
     'each line: the question, three choices and the answer, separated by `|`; the scores in `Scores.csv` '
     '(Name, Score)',
     '1 Play · 2 The top five · 3 Exit',
     'Write `questions()`, which reads `Questions.txt` and splits each line at `|` into a list; print them to check.',
     'Write `play()`: ask each question, count the right answers, and add `[name, score]` to `Scores.csv`.',
     'A time limit for each answer, and the questions in a random order (`random.shuffle()`).'),
    ('Bus pass register', '11, 13', 'a bus depot', 'mysql',
     "CREATE TABLE BUSPASS (PassNo CHAR(5) PRIMARY KEY,\n  Name VARCHAR(15) NOT NULL, RouteNo INT, Kind VARCHAR(8),\n  "
     "ValidTill DATE);\nINSERT INTO BUSPASS VALUES\n  ('BP101', 'Anya', 14, 'Student', '2027-03-31'),\n  ('BP102', "
     "'Dev', 21, 'General', '2026-12-31');",
     'one row for each pass',
     '1 Issue · 2 Renew · 3 Passes that have run out · 4 Exit',
     'Make the table; write `issue()`, an `INSERT` with `%s` and `commit()`, and look at the table in MySQL.',
     'Write `run_out()`: `SELECT ... WHERE ValidTill < %s`, with today\'s date typed, and `fetchall()`.',
     'The passes of a route, and the amount of each kind.'),
    ('Expense tracker', '3, 6', 'a family, or a student', 'csv', ('Expenses.csv', 'Date,Category,Amount,Note\n'
                                                                  '2026-11-02,Food,240,Lunch\n2026-11-05,Travel,60,Bus\n'
                                                                  '2026-12-01,Food,180,Dinner\n'),
     'a header row, then one row for each expense; the date as YYYY-MM-DD',
     '1 Add an expense · 2 Total of each category · 3 Total of each month · 4 Exit',
     'Write `add_expense()`, which checks that the amount is a number (Chapter 4) and adds the row.',
     'Write `month_totals()`: the month is `row[0][:7]`, such as `2026-11`, the key of a dictionary.',
     'A monthly limit for each category, and a warning when it is passed.'),
    ('Gym members', '3, 6', 'a gym', 'binary', ('Members.dat', [
        [1, 'Riya', 'Monthly', '2026-12'], [2, 'Arjun', 'Yearly', '2027-10'], [3, 'Neha', 'Monthly', '2026-11']]),
     'each record is `[id, name, plan, paid till]`; the month as YYYY-MM',
     '1 Add a member · 2 Pay a fee · 3 Members whose fee is due · 4 Exit',
     'Write `add_member()` and `show_all()`; test them with three members.',
     'Write `due(month)`: the members whose "paid till" comes before the month typed. Strings of the form YYYY-MM '
     'compare in the order of the months, so `"2026-11" < "2026-12"` is `True`.',
     'The fee of each plan, and the amount the gym should collect this month.'),
    ('Room booking', '12, 13', 'a guest house', 'mysql',
     "CREATE TABLE ROOM (RoomNo INT PRIMARY KEY, Kind VARCHAR(8), Rate INT);\nCREATE TABLE BOOKING (BookingNo INT "
     "PRIMARY KEY, RoomNo INT,\n  Guest VARCHAR(15), BDate DATE,\n  FOREIGN KEY (RoomNo) REFERENCES ROOM(RoomNo));\n"
     "INSERT INTO ROOM VALUES (101, 'Single', 1800),\n  (102, 'Double', 2600), (103, 'Double', 2600);\n"
     "INSERT INTO BOOKING VALUES (1, 102, 'Farah', '2027-01-15');",
     'two tables: the rooms, and the bookings of a room for a date',
     '1 Book a room · 2 The free rooms of a day · 3 The bookings of a guest · 4 Exit',
     'Make both tables; write the join that shows the booked rooms of a day with their guests, and try it in '
     'MySQL.',
     'Write `free_rooms(day)`: read all the rooms, then the booked ones of that day by the join, and print the '
     'rooms that are not booked.',
     'The bill of a stay: the rate times the number of nights.'),
    ('Undo for notes', '5, 7', 'anyone who keeps notes', 'text', ('Notes.txt', 'Buy a kurta for Diwali\n'
                                                                    'Return the library book\n'),
     'one note a line; while the program runs, a stack of the notes as they were before each change',
     '1 Add a note · 2 Delete a note · 3 Undo · 4 Show · 5 Exit',
     'Write `load()` and `save()`: read the lines of `Notes.txt` into a list, and write the list back with `"w"`.',
     'Before each change, push a copy of the list (`notes[:]`) on the stack; Undo pops it and saves it '
     '(Chapter 7).',
     'Redo, with a second stack.'),
    ('Electricity bills', '3, 6', 'a housing society', 'csv', ('Readings.csv', 'House,Previous,Current\nA-101,4210,'
                                                               '4385\nA-102,3120,3190\nB-201,5600,5880\n'),
     'a header row, then the two meter readings of each house',
     '1 Add a reading · 2 The bill of a house · 3 Bills of all houses · 4 Exit',
     'Write `units(row)` (current − previous) and `bill(u)` by slab, and test `bill()` with 50, 100, 150 and 250 '
     'units before anything else.',
     'Write `all_bills()`, which reads the file and prints each house, its units and its bill.',
     'The slabs in a list at the top, so that new rates are one change.'),
]


def slab_bill(u):
    """The bill of the example: 100 units at 3, the next 100 at 5, the rest at 7 (examples only)."""
    return min(u, 100) * 3 + min(max(u - 100, 0), 100) * 5 + max(u - 200, 0) * 7


def check_idea(srv, idea):
    name, chapters, user, kind, data = idea[:5]
    if kind == 'mysql':
        srv.fresh()
        k, out, _ = R.run(data, 'store', False)
        ok(k == 'output', (name, out))
        tables = re.findall(r'CREATE TABLE (\w+)', data)
        shown = []
        for tb in tables:
            k, out, _ = R.run(f'SELECT * FROM {tb};', 'store', False)
            ok(k == 'output' and len(out) > 4, (name, tb, out))
            shown.append((tb, out))
        return shown
    fname, content = data
    if isinstance(content, list):
        b = io.BytesIO()
        for r in content:
            pickle.dump(r, b)
        b.seek(0)
        back = []
        try:
            while True:
                back.append(pickle.load(b))
        except EOFError:
            pass
        ok(back == content, name)
    elif fname.endswith('.csv'):
        rows = list(csv.reader(io.StringIO(content)))
        ok(len({len(r) for r in rows}) == 1 and len(rows) >= 3, (name, rows))
    else:
        ok(content.endswith('\n') and content.count('\n') >= 2, name)
    return None


def page_ideas(srv):
    for (inp, exp) in [(50, 150), (100, 300), (150, 550), (250, 1150)]:
        ok(slab_bill(inp) == exp, ('slab', inp))
    row = list(csv.reader(io.StringIO(IDEAS[11][4][1])))[1]
    ok(int(row[2]) - int(row[1]) == 175, 'A-101 units')
    ok('2026-11' < '2026-12' < '2027-10', 'months compare as strings')
    t = ['# Twelve ideas for the project',
         '*Chapter 15 · Section 15.3 · Each idea of Table 15.3 of the book, with the data to keep (its file or table, '
         'with a few rows), the menu, the first two steps of its plan, and the chapters it uses. Every table was '
         'made in MySQL 8.4 and every file checked by Python 3.12. Each idea has a page of its own with Steps 1 and 2 '
         'solved, run and drawn as a flowchart. Take an idea only as a start: change it for a real user you have met.*',
         '| Idea | Kept in | Chapters |\n|---|---|---|\n' + ''.join(
             f'| [{idea[0]}](#{i + 1}-{re.sub(r"[^a-z0-9]+", "-", idea[0].lower()).strip("-")}) | '
             f'{ {"binary": "a binary file", "csv": "a CSV file", "mysql": "MySQL", "text": "a text file", "text+csv": "a text file and a CSV file"}[idea[3]]} | {idea[1]} |\n'
             for i, idea in enumerate(IDEAS)).rstrip()]
    for i, idea in enumerate(IDEAS, 1):
        name, chapters, user, kind, data, about, menu, s1, s2, more = idea
        shown = check_idea(srv, idea)
        t += [f'## {i}. {name}', f'*For {user}. Chapters {chapters}.*', f'**The data.** {about[0].upper() + about[1:]}.']
        if kind == 'mysql':
            t += [box(data, 'sql').rstrip()]
            for tb, out in shown:
                t += [f'`SELECT * FROM {tb};`', box('\n'.join(out)).rstrip()]
        elif isinstance(data[1], list):
            t += [f'`{data[0]}` holds, one `pickle.dump()` for each:', box('\n'.join(map(repr, data[1])), 'python').rstrip()]
        else:
            t += [f'`{data[0]}`:', box(data[1]).rstrip()]
        start = f'ideas/{i:02d}-{re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")}.md'
        ok((D / start).exists(), (name, 'its start, made by tools/ch15_ideas.py', start))
        t += [f'**The menu.** {menu}.', f'**Step 1.** {s1}', f'**Step 2.** {s2}', f'**Make it yours.** {more}',
              f'**Steps 1 and 2, solved and run:** [{name}: a start]({start}), with the program, its data, a run, '
              f'the flowchart of Step 2 and a test table to fill in.']
    t += ['---', '*The rates, fees and fines in these ideas are only examples. A project is your own work: plan the '
          'rest of the steps yourself (section 15.1).*']
    (D / 'twelve-ideas.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')


def page_template():
    for n in ('project-report-template.docx', 'project-report-template.pdf'):
        ok((DL / n).exists(), (n, 'made by report_template_v1.py'))
    t = ['# The report template',
         '*Chapter 15 · Section 15.4 · The eight headings of the project report, each with what it holds and room '
         'to write: a Word file to type in, and a PDF to print and fill in by hand.*',
         '**Downloads.** [project-report-template.docx](../../assets/project/project-report-template.docx)'
         '{ download="project-report-template.docx" } (type over the grey lines) and '
         '[project-report-template.pdf](../../assets/project/project-report-template.pdf)'
         '{ download="project-report-template.pdf" } (A4, five pages).',
         '**The eight headings,** as section 15.4 of the book sets them out:', '',
         '| Heading | What it holds |\n|---|---|\n'
         '| 1 Title page | The project\'s name; the names, class and roll numbers of the group; the school and the '
         'session |\n'
         '| 2 The problem | Two or three sentences: who needs the program, and what it does for them |\n'
         '| 3 The plan | The data the program keeps, where and why; the functions and what each does; the menu |\n'
         '| 4 The program | In full, with comments; the files or tables it uses, with their first rows |\n'
         '| 5 Test runs | The test table, and one or two runs copied from the screen |\n'
         '| 6 Who did what | Each member\'s part, in one line each |\n'
         '| 7 What we would add next | The limits you know of, and what you would add with more time |\n'
         '| 8 Sources | Any book, website or person whose idea you used |',
         '**How much to write.** Eight to fifteen pages in all, most of them the program. See [the model '
         'report](model-report.md) of the worked project for how much goes under each heading. The report is '
         'handed in with the project and read before the viva: write it in your own words.']
    (D / 'report-template.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')


def main():
    D.mkdir(parents=True, exist_ok=True)
    DL.mkdir(parents=True, exist_ok=True)
    ok(len(IDEAS) == 12, 'twelve')
    names = re.findall(r'^\| ([A-Z][^|]+?) \| [A-Z][^|]+ \| [\d, ]+ \|$', src_md, re.M)
    ok([i[0] for i in IDEAS] == names, ('the ideas of Table 15.3, in its order', names))
    ok([i[1] for i in IDEAS] == re.findall(r'^\| [A-Z][^|]+? \| [A-Z][^|]+ \| ([\d, ]+) \|$', src_md, re.M),
       'the chapters of Table 15.3')
    got = page_csv()
    with Server() as srv:
        page_mysql(srv)
        page_ideas(srv)
    page_report(got)
    page_template()
    for name in ('worked-project.md', 'worked-project-mysql.md', 'model-report.md', 'twelve-ideas.md'):
        inside = False
        for ln in (D / name).read_text(encoding='utf-8').split('\n'):
            if ln.startswith('```'):
                inside = not inside
            elif inside and not ln.startswith(('+', '|')):
                ok(len(ln) <= 72, (name, 'a code line of more than 72 characters', ln))
    print(CHECKS[0], 'checks;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
