"""Part D, Chapter 14, Online for 14.5: twenty practice slips (step 5c, 31 Dec 2026; plan part-d-online-plan-v1.md, 3.4,
OD-6 and OD-13). Each slip is one Python problem (8 marks) and four SQL queries on one or two tables (4 marks), as the
lab test sets them, with a model answer after a button (folded) and the 60/20/20 marks of Table 14.5 set out for it.
- Every program is run here with Python 3.12, in a fresh folder with the slip's own files, on a normal, a boundary and a
  wrong input; what it prints (with each typed value after its prompt) is the run shown. Checks on each run are worked
  out here separately.
- Every query is run in MySQL 8.4 on the book's own server (50-tools/sql/mysql_server_v1.py), on fresh tables: the
  store (50-tools/sql/store-v2.sql) or the four small databases of
  01-chapters/ch14-practical-file/tools/online/slips-tables-v1.sql; each result box is what MySQL printed.
- Four pages of five slips in book/practical/014-practical-file/practice-slips/, and its start page; each slip can be
  printed alone (book/assets/javascripts/slips.js, book/assets/stylesheets/slips.css).
Run: py -3.12 -X utf8 tools/ch14_slips.py"""
import contextlib
import io
import os
import pickle
import random
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
sys.path.insert(0, str(PROJECT / '50-tools' / 'sql'))
import mysql_server_v1 as S  # noqa: E402
import run_sql_blocks_v2 as R  # noqa: E402

STORE = PROJECT / '50-tools' / 'sql' / 'store-v2.sql'
SMALL = PROJECT / '01-chapters' / 'ch14-practical-file' / 'tools' / 'online' / 'slips-tables-v1.sql'
OUT = ROOT / 'book' / 'practical' / '014-practical-file' / 'practice-slips'
FAILS = []
CHECKS = [0]


def ok(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


# ====================================================================== the Python problems
class Slip:
    def __init__(self, num, title, problem, files, program, runs, marks, db, tables, queries, given=''):
        self.num, self.title, self.problem, self.files = num, title, problem, files
        self.program, self.runs, self.marks = program, runs, marks
        self.db, self.tables, self.queries, self.given = db, tables, queries, given


SLIPS = []


def slip(*a, **k):
    SLIPS.append(Slip(*a, **k))


NOTICE = 'The sale ends on Sunday\nPay by UPI and get a gift\nTry it on at the store\n'
slip(1, 'Short words of a text file',
     'Write a function `short_words()` that reads the text file `Notice.txt` and displays every word of fewer than four '
     'letters, then returns how many there were. The program prints that number. If the file is not there, it says '
     'so.', {'Notice.txt': NOTICE},
     '''# Slip 1: the words of fewer than four letters in Notice.txt
def short_words(name):
    """Show the short words of the file; return how many."""
    count = 0
    with open(name) as f:
        for line in f:
            for word in line.split():   # the words of one line
                if len(word) < 4:
                    print(word, end=" ")
                    count = count + 1
    print()                             # end the line of words
    return count

try:
    n = short_words("Notice.txt")
    print("Short words:", n)
except FileNotFoundError:
    print("Notice.txt is not there")
''',
     [('`Notice.txt` as above', {}, [], ['Short words: %d' % sum(len(w) < 4 for w in NOTICE.split())]),
      ('an empty `Notice.txt`', {'Notice.txt': ''}, [], ['Short words: 0']),
      ('no `Notice.txt` at all', {'Notice.txt': None}, [], ['Notice.txt is not there'])],
     ['Right for every file: the words of each line by `split()`, `len(word) < 4`, the count returned; an empty '
      'file gives 0, and a missing file a message, not a `FileNotFoundError`.',
      'A comment says what the program does, and a docstring what the function returns; the output says what the '
      'number is.',
      'A function with a parameter, so it works for any file; `with` closes the file; names that say what they hold.'],
     'Store', ['PRODUCT', 'ORDERS'],
     [('Show the code, name and price of the products of size L.',
       "SELECT PCode, PName, Price FROM PRODUCT WHERE Size = 'L';"),
      ('Show the name, size and price of the products of the category Jeans, the costliest first.',
       "SELECT PName, Size, Price FROM PRODUCT WHERE Category = 'Jeans'\nORDER BY Price DESC;"),
      ('Show each product code with the number of its orders and the total quantity ordered.',
       'SELECT PCode, COUNT(*), SUM(Qty) FROM ORDERS GROUP BY PCode;'),
      ('Show the order number, the name of the product and the quantity of every order.',
       'SELECT OrderNo, PName, Qty FROM ORDERS, PRODUCT\nWHERE ORDERS.PCode = PRODUCT.PCode;')])

slip(2, 'Add lines to a text file',
     'Write a function `add_lines()` that asks for lines of feedback, one at a time, until the user presses Enter on '
     'an empty line, and adds them at the end of `Feedback.txt`; it returns how many it added. Write a function '
     '`show()` that prints every line of the file with its number. The lines already in the file must stay.',
     {'Feedback.txt': 'Fast delivery\nThe kurta fits well\n'},
     '''# Slip 2: add feedback lines to Feedback.txt, then show the file
def add_lines(name):
    """Append the lines typed, until an empty line; return how many."""
    added = 0
    with open(name, "a") as f:          # "a": the old lines stay
        while True:
            line = input("Feedback (Enter to stop): ")
            if line == "":
                break
            f.write(line + "\\n")        # one line of the file
            added = added + 1
    return added

def show(name):
    """Print every line of the file with its number."""
    number = 0
    with open(name) as f:
        for line in f:
            number = number + 1
            print(number, line.rstrip("\\n"))

n = add_lines("Feedback.txt")
print("Lines added:", n)
show("Feedback.txt")
''',
     [('two new lines', {}, ['Easy returns', 'Colour as shown', ''], ['Lines added: 2', '1 Fast delivery',
                                                                     '4 Colour as shown']),
      ('no `Feedback.txt` yet: `"a"` makes it', {'Feedback.txt': None}, ['Good packing', ''],
       ['Lines added: 1', '1 Good packing']),
      ('Enter at once', {}, [''], ['Lines added: 0', '2 The kurta fits well'])],
     ['Mode `"a"`, so the old lines stay and a missing file is made; the loop stops at an empty line; each line '
      'written with `"\\n"`; Enter at once adds nothing.',
      'The prompt says how to stop; the comment on `"a"` says why that mode; the output numbers the lines.',
      'Two functions, one for each task; `rstrip("\\n")` so that `print()` does not leave a blank line after each '
      'line; clear names.'],
     'Library', ['BOOK', 'ISSUE'],
     [('Show the title and price of the books of Fiction that cost less than 300.',
       "SELECT Title, Price FROM BOOK WHERE Subject = 'Fiction' AND Price < 300;"),
      ('Show each subject and the number of its books.',
       'SELECT Subject, COUNT(*) FROM BOOK GROUP BY Subject;'),
      ('Increase the price of every book of Computers by 50, then show the books of Computers.',
       "UPDATE BOOK SET Price = Price + 50 WHERE Subject = 'Computers';\n"
       "SELECT * FROM BOOK WHERE Subject = 'Computers';"),
      ('Show the title of each book that is issued and not returned yet, with the member who has it.',
       'SELECT Title, Member FROM BOOK, ISSUE\nWHERE BOOK.BookID = ISSUE.BookID AND ReturnDate IS NULL;')])

STOCK = 'Kurta size M arrived\nJeans 32 waist, 12 pieces\nCaps sold out\nOrder 5004 is late\n'
slip(3, 'Lines with a digit',
     'Write a function `digit_lines()` that displays every line of the text file `Stock.txt` that has a digit in it, '
     'with its line number, and returns how many such lines there are. Write a second function `has_digit()` that '
     'returns `True` if a string has a digit, and use it.', {'Stock.txt': STOCK},
     '''# Slip 3: the lines of Stock.txt that have a digit, with their numbers
def has_digit(text):
    """True if any character of text is a digit."""
    for ch in text:
        if ch.isdigit():
            return True                 # one digit is enough
    return False

def digit_lines(name):
    """Print the lines with a digit; return how many there were."""
    count = 0
    number = 0                          # the line number
    with open(name) as f:
        for line in f:
            number = number + 1
            if has_digit(line):
                print(number, line.rstrip("\\n"))
                count = count + 1
    return count

try:
    print("Lines with a digit:", digit_lines("Stock.txt"))
except FileNotFoundError:
    print("Stock.txt is not there")
''',
     [('`Stock.txt` as above', {}, [], ['2 Jeans 32 waist, 12 pieces', '4 Order 5004 is late',
                                        'Lines with a digit: 2']),
      ('a file with no digit', {'Stock.txt': 'Caps sold out\nNew stock on Monday\n'}, [], ['Lines with a digit: 0']),
      ('no `Stock.txt`', {'Stock.txt': None}, [], ['Stock.txt is not there'])],
     ['The line number counted for every line, not only for the lines printed; `has_digit()` returns at the first '
      'digit; no digit gives 0; a missing file a message.',
      'A docstring for each function; a comment on the line number; the count printed with its label.',
      'Two small functions, each with one job; `has_digit()` returns, so it can be used anywhere; the file closed by '
      '`with`.'],
     'School', ['STUDENT', 'CLUB'],
     [('Show the name and marks of the students of Science whose marks are from 60 to 90.',
       "SELECT Name, Marks FROM STUDENT\nWHERE Stream = 'Science' AND Marks BETWEEN 60 AND 90;"),
      ('Show each stream with its average marks, only the streams whose average is more than 70.',
       'SELECT Stream, AVG(Marks) FROM STUDENT GROUP BY Stream\nHAVING AVG(Marks) > 70;',
       "Sara's marks are NULL, and `AVG()` leaves a NULL out: Science is (91 + 64 + 83) / 3. Commerce, "
       "(78 + 55) / 2 = 66.5, is not shown: `HAVING` tests each group.", ['79.3333', '80.0000']),
      ('Show the names of the students whose name ends with the letter a.',
       "SELECT Name FROM STUDENT WHERE Name LIKE '%a';"),
      ('Add a column Phone of ten characters to the table STUDENT, then show its structure.',
       'ALTER TABLE STUDENT ADD Phone CHAR(10);\nDESC STUDENT;')])

REVIEWS = 'Good fit and soft cloth\nDelivery was late\nThe colour is GOOD\nSize chart is wrong\nVery good price\n'
slip(4, 'Split a text file into two',
     'Write a function `split_reviews()` that reads the text file `Reviews.txt` and copies each line that has the '
     'word good in it, in small or capital letters, to `Good.txt`, and every other line to `Rest.txt`. It returns '
     'the two counts. The program then shows both files.', {'Reviews.txt': REVIEWS},
     '''# Slip 4: the reviews with "good" to Good.txt, the rest to Rest.txt
def split_reviews(name):
    """Write the two files; return the number of lines in each."""
    good = rest = 0
    with open(name) as f:
        lines = f.readlines()           # every line, as a list
    g = open("Good.txt", "w")
    r = open("Rest.txt", "w")
    for line in lines:
        if "good" in line.lower():      # Good, GOOD and good alike
            g.write(line)
            good = good + 1
        else:
            r.write(line)
            rest = rest + 1
    g.close()                           # close: the lines are saved
    r.close()
    return good, rest

try:
    good, rest = split_reviews("Reviews.txt")
    print("Good reviews:", good, "Others:", rest)
    for name in ("Good.txt", "Rest.txt"):
        print("--", name)
        with open(name) as f:
            print(f.read(), end="")
except FileNotFoundError:
    print("Reviews.txt is not there")
''',
     [('`Reviews.txt` as above', {}, [], ['Good reviews: 3 Others: 2', 'The colour is GOOD']),
      ('an empty `Reviews.txt`', {'Reviews.txt': ''}, [], ['Good reviews: 0 Others: 0']),
      ('no `Reviews.txt`', {'Reviews.txt': None}, [], ['Reviews.txt is not there'])],
     ['`line.lower()` so that GOOD and Good are found too; each line goes to one file only; both files are closed '
      'before they are read; an empty file gives two empty files; a missing file a message.',
      'Comments on the two tests that matter (the small letters, the closing); a label before each file shown.',
      'The function returns two values, used together by the caller; a loop over the two names shows both files '
      'with the same lines of code.'],
     'Hospital', ['DOCTOR', 'PATIENT'],
     [('Show the name and age of the patients older than 60, the oldest first.',
       'SELECT Name, Age FROM PATIENT WHERE Age > 60 ORDER BY Age DESC;'),
      ('Show each department with the highest and the lowest fee of its doctors.',
       'SELECT Dept, MAX(Fee), MIN(Fee) FROM DOCTOR GROUP BY Dept;'),
      ('Show the patients whose charges are not entered yet.',
       'SELECT * FROM PATIENT WHERE Charges IS NULL;'),
      ("Show each patient's name with the name and department of the doctor.",
       'SELECT P.Name, D.Name, Dept FROM PATIENT P, DOCTOR D\nWHERE P.DocID = D.DocID;')])

STAFF = [[1, 'Asha', 'Sales', 42000], [2, 'Bilal', 'Accounts', 51000], [3, 'Chitra', 'Sales', 38000],
         [4, 'Deepak', 'Stores', 30000], [5, 'Esha', 'Accounts', 56000]]
slip(5, 'Records of one department in a binary file',
     'The binary file `Staff.dat` holds a list `[code, name, department, salary]` for each member of the staff. '
     'Write a function `dept_report()` that takes a department, displays the code, name and salary of each member '
     'of it, and returns their total salary. The department may be typed in small or capital letters. If no one '
     'works there, say so.', {'Staff.dat': STAFF},
     '''# Slip 5: the staff of one department, from Staff.dat, and their total
import pickle

def dept_report(dept):
    """Show the staff of dept; return their total salary."""
    total = 0
    found = False
    with open("Staff.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)    # [code, name, dept, salary]
                if rec[2].lower() == dept.lower():
                    print(rec[0], rec[1], rec[3])
                    total = total + rec[3]
                    found = True
        except EOFError:                # the end of the file
            pass
    if not found:
        print("No staff in", dept)
    return total

dept = input("Department: ").strip()
print("Total salary:", dept_report(dept))
''',
     [('Sales', {}, ['Sales'], ['1 Asha 42000', '3 Chitra 38000', 'Total salary: 80000']),
      ('in small letters', {}, ['accounts'], ['Total salary: 107000']),
      ('a department with no one', {}, ['Garden'], ['No staff in Garden', 'Total salary: 0'])],
     ['The reading loop of a binary file: `load()` inside `while True`, stopped by `EOFError`; `lower()` on both '
      'sides; `found` gives the message; the total of nobody is 0.',
      'The comment on `load()` says what each record holds; the prompt and the label say what is typed and shown.',
      'One function that returns the total; `strip()` on the input; the file opened in `"rb"` and closed by '
      '`with`.'],
     'BusPass', ['ROUTE', 'PASS'],
     [('Show the passes of the kind Student or Senior.',
       "SELECT * FROM PASS WHERE Kind IN ('Student', 'Senior');"),
      ('Show the routes longer than 15 km, with their two stops.',
       'SELECT RouteNo, FromStop, ToStop FROM ROUTE WHERE KM > 15;'),
      ("Add a pass: BP108, Laila, Student, route 11, 300, valid till 31 March 2027. Then show the passes of "
       "route 11.",
       "INSERT INTO PASS VALUES\n('BP108', 'Laila', 'Student', 11, 300, '2027-03-31');\n"
       "SELECT * FROM PASS WHERE RouteNo = 11;"),
      ('Show each route number with the total amount of its passes.',
       'SELECT RouteNo, SUM(Amount) FROM PASS GROUP BY RouteNo;',
       "`SUM()` leaves out the NULL amount of Kavya's pass, so route 27 is 1500.", ['1500'])],
     given='Staff.dat')

BOOKS = [[11, 'Python Basics', 450], [12, 'Data at Work', 620], [13, 'The Night Train', 299], [14, 'Small Wonders', 350]]
slip(6, 'Remove a record from a binary file',
     'The binary file `Books.dat` holds a list `[number, title, price]` for each book. Write a function '
     '`remove_book()` that takes a book number and writes the file again without that book; it returns `True` if '
     'the book was there. Read the number from the user, say what happened, and show the file.',
     {'Books.dat': BOOKS},
     '''# Slip 6: remove a book from Books.dat by its number
import pickle

def read_all(name):
    """Every record of the binary file, as one list."""
    records = []
    with open(name, "rb") as f:
        try:
            while True:
                records.append(pickle.load(f))
        except EOFError:                # no record left
            pass
    return records

def remove_book(number):
    """Write back every book but this one; True if it was there."""
    books = read_all("Books.dat")
    keep = []
    for book in books:
        if book[0] != number:
            keep.append(book)
    if len(keep) == len(books):         # nothing was left out
        return False
    with open("Books.dat", "wb") as f:  # "wb": write the file again
        for book in keep:
            pickle.dump(book, f)
    return True

try:
    number = int(input("Book number to remove: "))
    if remove_book(number):
        print("Removed", number)
    else:
        print("No book", number)
except ValueError:
    print("Type the book number in digits")
for book in read_all("Books.dat"):
    print(book)
''',
     [('a book that is there', {}, ['13'], ['Removed 13', "[14, 'Small Wonders', 350]"]),
      ('a number that is not there: the file is not written', {}, ['99'], ['No book 99',
                                                                           "[13, 'The Night Train', 299]"]),
      ('a wrong entry', {}, ['thirteen'], ['Type the book number in digits'])],
     ['Every record read into a list first, then the file written again with `"wb"` from the list without that '
      'book; for a number not there, the file is not touched; `int()` in a `try`.',
      'Docstrings for the two functions; comments on the two places that matter (`EOFError`, `"wb"`); a message for '
      'each case.',
      '`read_all()` is used twice, to remove and to show; `remove_book()` returns `True` or `False` and the caller '
      'prints: one job each.'],
     'Store', ['CUSTOMER', 'ORDERS'],
     [('Show the cities of the customers, each city once.',
       'SELECT DISTINCT City FROM CUSTOMER;'),
      ('Show the orders placed from 5 November 2026 to 15 November 2026.',
       "SELECT * FROM ORDERS WHERE ODate BETWEEN '2026-11-05' AND '2026-11-15';"),
      ('Show the number of orders and the total quantity of the orders placed without an account.',
       'SELECT COUNT(*), SUM(Qty) FROM ORDERS WHERE CustID IS NULL;'),
      ('Show the name of each customer with the number of each order, by a natural join.',
       'SELECT Name, OrderNo FROM CUSTOMER NATURAL JOIN ORDERS;',
       'The two tables have one column of the same name, CustID, so the join is on it. Order 5004 was placed '
       'without an account: its CustID is NULL, it matches no customer, and it is not shown.', ['5006'])],
     given='Books.dat')

STOCKD = [{'code': 'K101', 'name': 'Kurta', 'qty': 12}, {'code': 'J204', 'name': 'Jeans', 'qty': 3},
          {'code': 'C330', 'name': 'Cap', 'qty': 0}, {'code': 'S410', 'name': 'Saree', 'qty': 7},
          {'code': 'B520', 'name': 'Belt', 'qty': 4}]
slip(7, 'Copy some records to another binary file',
     'The binary file `Stock.dat` holds a dictionary `{"code": ..., "name": ..., "qty": ...}` for each item of the '
     'store. Write a function `make_reorder()` that copies every item with fewer than 5 in stock to a new binary '
     'file `Reorder.dat`, and returns how many it copied. Then show `Reorder.dat`.', {'Stock.dat': STOCKD},
     '''# Slip 7: copy the items with fewer than 5 in stock to Reorder.dat
import pickle

def make_reorder():
    """Write Reorder.dat; return the number of items copied."""
    copied = 0
    with open("Stock.dat", "rb") as src:
        with open("Reorder.dat", "wb") as dst:
            try:
                while True:
                    item = pickle.load(src)     # one dictionary
                    if item["qty"] < 5:
                        pickle.dump(item, dst)
                        copied = copied + 1
            except EOFError:            # every item has been read
                pass
    return copied

def show(name):
    """Print every dictionary of the binary file, one a line."""
    with open(name, "rb") as f:
        try:
            while True:
                item = pickle.load(f)
                print(item["code"], item["name"], item["qty"])
        except EOFError:
            pass

try:
    print("Items to reorder:", make_reorder())
    show("Reorder.dat")
except FileNotFoundError:
    print("Stock.dat is not there")
''',
     [('`Stock.dat` as above', {}, [], ['Items to reorder: 3', 'J204 Jeans 3', 'C330 Cap 0', 'B520 Belt 4']),
      ('every item with 5 or more', {'Stock.dat': [{'code': 'K101', 'name': 'Kurta', 'qty': 12},
                                                   {'code': 'S410', 'name': 'Saree', 'qty': 5}]}, [],
       ['Items to reorder: 0']),
      ('no `Stock.dat`', {'Stock.dat': None}, [], ['Stock.dat is not there'])],
     ['One record at a time from one file to the other; `< 5`, so 5 itself is not copied (the boundary of run 2); '
      'a missing file a message before `Reorder.dat` is made.',
      'The comments say what a record is and where the loop ends; the count printed with its label.',
      'Two functions; the values of a record by their keys, not by places; the two files closed by `with`.'],
     'Library', ['BOOK', 'ISSUE'],
     [('Show the books written by A. Khan or R. Mehta.',
       "SELECT * FROM BOOK WHERE Author IN ('A. Khan', 'R. Mehta');"),
      ('Show the title of the books whose author is not known.',
       'SELECT Title FROM BOOK WHERE Author IS NULL;'),
      ('Delete the books that have no copies left, then show the table BOOK.',
       'DELETE FROM BOOK WHERE Copies = 0;\nSELECT * FROM BOOK;'),
      ('Show the title of each book issued more than once, with the number of times.',
       'SELECT Title, COUNT(*) FROM BOOK, ISSUE\nWHERE BOOK.BookID = ISSUE.BookID\n'
       'GROUP BY Title HAVING COUNT(*) > 1;')],
     given='Stock.dat')

MEMBERS = [[1, 'Riya Sharma', '9000000201'], [2, 'Arjun Rao', '9000000202'], [3, 'Riyaan Khan', '9000000203'],
           [4, 'Neha Sharma', '9000000204']]
slip(8, 'Search a binary file by a part of a name',
     'The binary file `Members.dat` holds a list `[id, name, phone]` for each member of the store\'s club. Write a '
     'function `search()` that takes a part of a name and displays every member whose name has it, in small or '
     'capital letters, and returns how many were found. Read the part from the user; an empty entry is refused.',
     {'Members.dat': MEMBERS},
     '''# Slip 8: search Members.dat for a name, or a part of one
import pickle

def search(part):
    """Print the members whose name has part; return the count."""
    count = 0
    with open("Members.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)    # [id, name, phone]
                if part.lower() in rec[1].lower():
                    print(rec[0], rec[1], rec[2])
                    count = count + 1
        except EOFError:                # the end of the file
            pass
    return count

part = input("Name to search: ").strip()
if part == "":
    print("Type at least one letter")   # "" is in every name
else:
    n = search(part)
    if n == 0:
        print("No member has", part, "in the name")
    else:
        print(n, "found")
''',
     [('a part of two names', {}, ['riya'], ['1 Riya Sharma 9000000201', '3 Riyaan Khan 9000000203', '2 found']),
      ('a name that is not there', {}, ['Zoya'], ['No member has Zoya in the name']),
      ('Enter at once', {}, [''], ['Type at least one letter'])],
     ['`in` on two strings finds a part anywhere in the name; `lower()` on both; the empty entry refused, because '
      '`""` is in every string and would show every member.',
      'The comment on the empty entry says why it is refused; a message for no match.',
      'The function returns the count and the caller chooses the message; `strip()` so that spaces alone count as '
      'empty.'],
     'School', ['STUDENT', 'CLUB'],
     [('Show the students of section A in the order of their names.',
       "SELECT * FROM STUDENT WHERE Section = 'A' ORDER BY Name;"),
      ('Show each city with the number of its students.',
       'SELECT City, COUNT(*) FROM STUDENT GROUP BY City;'),
      ('Sara (roll 6) has taken the test: change her marks to 69, then show her row.',
       'UPDATE STUDENT SET Marks = 69 WHERE Roll = 6;\nSELECT * FROM STUDENT WHERE Roll = 6;'),
      ('Show the name of each student with the name of the club, by a natural join.',
       'SELECT Name, ClubName FROM STUDENT NATURAL JOIN CLUB;')],
     given='Members.dat')

slip(9, 'Write a CSV file, then read it',
     'Write a program that asks how many students there are, then the name and marks of each, and writes them to '
     '`Marks.csv` with a header row Roll, Name, Marks (the roll numbers 1, 2, 3 ...). Marks must be whole numbers '
     'from 0 to 100: ask again for any other entry. Then read the file back and show the topper and the average.',
     {},
     '''# Slip 9: write Marks.csv from the marks typed, then read it back
import csv

def read_marks():
    """Ask until a whole number from 0 to 100 is typed."""
    while True:
        try:
            m = int(input("  Marks: "))
            if 0 <= m <= 100:
                return m
            print("  Marks are from 0 to 100")
        except ValueError:
            print("  Type the marks in digits")

def write_file(n):
    """Write the header and one row for each of n students."""
    with open("Marks.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Roll", "Name", "Marks"])   # the header row
        for roll in range(1, n + 1):
            print("Student", roll)
            name = input("  Name: ")
            w.writerow([roll, name, read_marks()])

def report():
    """Read the file back: show the topper and the average."""
    total = count = 0
    best = None                                 # no row yet
    with open("Marks.csv", newline="") as f:
        r = csv.reader(f)
        next(r)                                 # skip the header
        for row in r:
            marks = int(row[2])                 # a CSV gives strings
            total = total + marks
            count = count + 1
            if best is None or marks > int(best[2]):
                best = row
    if count == 0:
        print("No students")
    else:
        print("Topper:", best[1], best[2])
        print("Average:", round(total / count, 1))

write_file(int(input("How many students? ")))
report()
''',
     [('three students', {}, ['3', 'Aarav', '91', 'Diya', '78', 'Kabir', '64'],
       ['Topper: Aarav 91', 'Average: %s' % round((91 + 78 + 64) / 3, 1)]),
      ('two wrong entries of marks', {}, ['1', 'Meher', 'ninety', '120', '88'],
       ['  Type the marks in digits', '  Marks are from 0 to 100', 'Topper: Meher 88', 'Average: 88.0']),
      ('no students: the file has only its header', {}, ['0'], ['No students'])],
     ['`newline=""` when the file is written and read; the header written once and skipped by `next()`; `int()` '
      'on the marks read back; the topper kept as a whole row; no rows gives a message, not a `ZeroDivisionError`.',
      'Prompts say what to type; a docstring for each function; the comment that a CSV gives strings.',
      'Three functions, one for each job; `read_marks()` keeps asking, so the file never holds a wrong mark.'],
     'Hospital', ['DOCTOR', 'PATIENT'],
     [('Show the doctors of Cardiology whose fee is 850 or more.',
       "SELECT * FROM DOCTOR WHERE Dept = 'Cardiology' AND Fee >= 850;"),
      ('Show each doctor\'s ID with the number of patients, only for doctors with more than one patient.',
       'SELECT DocID, COUNT(*) FROM PATIENT GROUP BY DocID HAVING COUNT(*) > 1;'),
      ('Show the name and the date of the patients admitted from 10 to 20 October 2026.',
       "SELECT Name, AdmitDate FROM PATIENT\nWHERE AdmitDate BETWEEN '2026-10-10' AND '2026-10-20';"),
      ('Make a table WARD: WardNo, a whole number and the primary key; Name, up to 15 characters, never empty; '
       'Beds, a whole number. Then show its structure.',
       'CREATE TABLE WARD (WardNo INT PRIMARY KEY,\n'
       '  Name VARCHAR(15) NOT NULL, Beds INT);\nDESC WARD;')])

ITEMS = 'Code,Name,Price\nK101,Kurta,899\nJ204,Jeans,1499\nT112,T-shirt,499\nS310,Sneakers,2299\nC330,Cap,249\n'
slip(10, 'Search a CSV file in a range',
     'The CSV file `Items.csv` has a header row Code, Name, Price and one row for each item. Write a function '
     '`in_range()` that displays the items whose price is from a lowest to a highest price, and returns how many. '
     'Read the two prices from the user. Refuse a lowest price more than the highest, and an entry that is not a '
     'number.', {'Items.csv': ITEMS},
     '''# Slip 10: the items of Items.csv whose price is in a range
import csv

def in_range(low, high):
    """Print the items priced from low to high; return how many."""
    count = 0
    with open("Items.csv", newline="") as f:
        r = csv.reader(f)
        next(r)                         # the header row
        for code, name, price in r:     # three values in each row
            if low <= int(price) <= high:
                print(code, name, price)
                count = count + 1
    return count

try:
    low = int(input("Lowest price: "))
    high = int(input("Highest price: "))
    if low > high:
        print("The lowest price cannot be more than the highest")
    else:
        print("Items:", in_range(low, high))
except ValueError:
    print("Type the prices in digits")
''',
     [('from 499 to 1499: both ends are in', {}, ['499', '1499'], ['K101 Kurta 899', 'J204 Jeans 1499',
                                                                   'T112 T-shirt 499', 'Items: 3']),
      ('the two prices the wrong way round', {}, ['1500', '400'], ['The lowest price cannot be more than the highest']),
      ('a word', {}, ['five hundred'], ['Type the prices in digits'])],
     ['`<=` at both ends, so 499 and 1499 are in (the boundary of run 1); the header skipped; `int(price)` before '
      'comparing, because `"899" < "1499"` is `False` as strings.',
      'Prompts for both prices; a message for each wrong entry; the count with its label.',
      'The row unpacked into three names that say what they hold; one function that returns the count.'],
     'BusPass', ['ROUTE', 'PASS'],
     [('Show the passes of the holders whose name begins with H or K.',
       "SELECT * FROM PASS WHERE Name LIKE 'H%' OR Name LIKE 'K%';"),
      ('Show the passes whose amount is not fixed yet.',
       'SELECT PassNo, Name FROM PASS WHERE Amount IS NULL;'),
      ('Show the name and kind of each pass with the two stops of its route.',
       'SELECT Name, Kind, FromStop, ToStop FROM PASS, ROUTE\nWHERE PASS.RouteNo = ROUTE.RouteNo;'),
      ('Delete the passes that end on or before 31 December 2026, then show the table PASS.',
       "DELETE FROM PASS WHERE ValidTill <= '2026-12-31';\nSELECT * FROM PASS;")])

CUSTS = ('CustID,Name,City\nC101,Alice,Kochi\nC102,Bob,Delhi\nC103,Carol,Pune\nC104,Dave,Kolkata\nC105,Alice,Pune\n'
         'C106,Farhan,Delhi\nC107,Gita,Pune\n')
slip(11, 'Count by a value in a CSV file',
     'The CSV file `Customers.csv` has a header row CustID, Name, City and one row for each customer. Write a '
     'function `city_counts()` that returns a dictionary of each city and the number of its customers. Print the '
     'cities in alphabetical order with their counts, and the number of cities.', {'Customers.csv': CUSTS},
     '''# Slip 11: how many customers of Customers.csv live in each city
import csv

def city_counts(name):
    """A dictionary: city -> the number of its customers."""
    counts = {}
    with open(name, newline="") as f:
        r = csv.reader(f)
        next(r)                         # skip the header
        for row in r:
            city = row[2]
            if city in counts:
                counts[city] = counts[city] + 1
            else:
                counts[city] = 1        # the first customer of a city
    return counts

try:
    counts = city_counts("Customers.csv")
    for city in sorted(counts):         # the cities from A to Z
        print(city, counts[city])
    print("Cities:", len(counts))
except FileNotFoundError:
    print("Customers.csv is not there")
''',
     [('`Customers.csv` as above', {}, [], ['Delhi 2', 'Kochi 1', 'Kolkata 1', 'Pune 3', 'Cities: 4']),
      ('only the header row', {'Customers.csv': 'CustID,Name,City\n'}, [], ['Cities: 0']),
      ('no `Customers.csv`', {'Customers.csv': None}, [], ['Customers.csv is not there'])],
     ['A dictionary as a counter: a new city starts at 1, an old one adds 1; `sorted()` on the keys gives the '
      'order asked; a file with only its header gives 0 cities.',
      'The docstring says what the dictionary holds; comments on the header and the first customer of a city.',
      'The function returns the dictionary, and the caller prints it; one name, `counts`, for one thing.'],
     'Store', ['PRODUCT'],
     [('Show the products whose price is from 600 to 1500.',
       'SELECT * FROM PRODUCT WHERE Price BETWEEN 600 AND 1500;'),
      ('Show each category with the highest, the lowest and the average price.',
       'SELECT Category, MAX(Price), MIN(Price), AVG(Price) FROM PRODUCT\nGROUP BY Category;'),
      ('Change the price of P202 to 749, then show that product.',
       "UPDATE PRODUCT SET Price = 749 WHERE PCode = 'P202';\nSELECT * FROM PRODUCT WHERE PCode = 'P202';"),
      ('Show the number of rows in the cartesian product of PRODUCT with itself.',
       'SELECT COUNT(*) FROM PRODUCT A, PRODUCT B;',
       'Each of the 6 rows is paired with each of the 6: 6 x 6 = 36. The aliases A and B name the two copies.',
       ['36'])])

PRICES = 'Code,Name,Price\nK101,Kurta,899\nJ204,Jeans,1499\nT112,T-shirt,499\n'
slip(12, 'Write a changed copy of a CSV file',
     'The CSV file `Prices.csv` has a header row Code, Name, Price. Write a function `raise_prices()` that takes a '
     'percent and writes `NewPrices.csv`, the same rows with every price raised by that percent, rounded to a whole '
     'number; it returns the number of prices changed. Then show the new file. Refuse a percent less than 0, and an '
     'entry that is not a whole number.', {'Prices.csv': PRICES},
     '''# Slip 12: NewPrices.csv: every price of Prices.csv raised by a percent
import csv

def raise_prices(percent):
    """Copy Prices.csv to NewPrices.csv with the new prices."""
    with open("Prices.csv", newline="") as src:
        rows = list(csv.reader(src))    # every row, the header first
    with open("NewPrices.csv", "w", newline="") as dst:
        w = csv.writer(dst)
        w.writerow(rows[0])             # the header, as it was
        for code, name, price in rows[1:]:
            new = round(int(price) * (100 + percent) / 100)
            w.writerow([code, name, new])
    return len(rows) - 1                # the rows after the header

try:
    percent = int(input("Raise by what percent? "))
    if percent < 0:
        print("A raise cannot be less than 0")
    else:
        print("Prices changed:", raise_prices(percent))
        with open("NewPrices.csv", newline="") as f:
            for row in csv.reader(f):
                print(row)
except ValueError:
    print("Type the percent in digits")
''',
     [('10 percent', {}, ['10'], ['Prices changed: 3', "['K101', 'Kurta', '%d']" % round(899 * 110 / 100),
                                  "['J204', 'Jeans', '%d']" % round(1499 * 110 / 100)]),
      ('less than 0', {}, ['-5'], ['A raise cannot be less than 0']),
      ('a word', {}, ['ten'], ['Type the percent in digits'])],
     ['The header copied once, then every other row with its new price; `int()` on the price read; the new price '
      'by `(100 + percent) / 100`; a wrong percent refused before any file is written.',
      'A comment on each of the three places the rows are handled; a prompt; a message for each wrong entry.',
      'The old file is read and closed before the new one is written; the rows unpacked into names.'],
     'Library', ['BOOK', 'ISSUE'],
     [('Show the title and author of every book, in the alphabetical order of the title.',
       'SELECT Title, Author FROM BOOK ORDER BY Title;'),
      ('Show each subject with the total number of copies of its books.',
       'SELECT Subject, SUM(Copies) FROM BOOK GROUP BY Subject;'),
      ('Add a column Shelf of three characters to BOOK, put C1 in it for the books of Computers, then show the '
       'code, the title and the shelf of the books of Computers.',
       "ALTER TABLE BOOK ADD Shelf CHAR(3);\nUPDATE BOOK SET Shelf = 'C1' WHERE Subject = 'Computers';\n"
       "SELECT BookID, Title, Shelf FROM BOOK WHERE Subject = 'Computers';"),
      ('Show the members who have been issued the book Python Basics, with the date.',
       "SELECT Member, IssueDate FROM BOOK, ISSUE\n"
       "WHERE BOOK.BookID = ISSUE.BookID AND Title = 'Python Basics';")])

slip(13, 'A stack from a list of records',
     'A list `customers` holds `[name, city, points]` for each customer. Write a function `push_gold()` that pushes '
     'onto a stack `gold` the name of every customer with more than 300 points, and a function `pop_gold()` that '
     'pops and displays the names one by one and then displays Stack empty.', {},
     '''# Slip 13: push the names of the customers with more than 300
# points, then pop and show them
customers = [["Alice", "Kochi", 450], ["Bob", "Delhi", 120],
             ["Carol", "Pune", 310], ["Dave", "Kolkata", 300],
             ["Esha", "Pune", 820]]
gold = []                               # the stack

def push_gold(people):
    """Push the name of each customer with more than 300 points."""
    for person in people:
        if person[2] > 300:
            gold.append(person[0])      # push: add at the top

def pop_gold():
    """Pop and print every name, then say the stack is empty."""
    while len(gold) > 0:
        print(gold.pop())               # pop: take from the top
    print("Stack empty")

push_gold(customers)
print("Stack:", gold)
pop_gold()
''',
     [('the list as above: Dave has exactly 300', {}, [], ['Stack: [\'Alice\', \'Carol\', \'Esha\']',
                                                           'Esha\nCarol\nAlice\nStack empty']),
      ('an empty list of customers', {'#edit': ('customers = [["Alice"', 'customers = [] and [["Alice"')}, [],
       ['Stack: []\nStack empty'])],
     ['`> 300`, so Dave with 300 is not pushed; the names come out in the opposite order (the last pushed first); '
      '`len(gold) > 0` before every `pop()`, so an empty stack never gives an `IndexError`.',
      'Comments name the two stack operations; a docstring for each function.',
      'The two functions of the question, with the names it gives; the stack is one list, `gold`.'],
     'School', ['STUDENT', 'CLUB'],
     [('Show the name and roll number of the students who are in no club.',
       'SELECT Roll, Name FROM STUDENT WHERE ClubID IS NULL;'),
      ('Show each section with the highest marks in it.',
       'SELECT Section, MAX(Marks) FROM STUDENT GROUP BY Section;'),
      ('Show the students whose name has exactly four letters.',
       "SELECT * FROM STUDENT WHERE Name LIKE '____';"),
      ('Show each club name with the number of its students.',
       'SELECT ClubName, COUNT(*) FROM STUDENT, CLUB\nWHERE STUDENT.ClubID = CLUB.ClubID\nGROUP BY ClubName;')])

SENT = 'An offer on every item ends in an hour'
slip(14, 'A stack of words',
     'Write a function `push_vowel_words()` that takes a sentence and a stack and pushes every word of the sentence '
     'that starts with a vowel. Write a function `pop_all()` that pops and displays the words on one line; if there '
     'are none, it says so. Read the sentence from the user.', {},
     '''# Slip 14: push the words of a sentence that start with a vowel,
# then pop them: they come out in the opposite order
def push_vowel_words(sentence, stack):
    """Push each word that starts with a, e, i, o or u."""
    for word in sentence.split():
        if word[0].lower() in "aeiou":  # An and an alike
            stack.append(word)

def pop_all(stack):
    """Pop and print every word on one line, or say there is none."""
    if len(stack) == 0:
        print("No word starts with a vowel")
        return
    while len(stack) > 0:
        print(stack.pop(), end=" ")
    print()                             # end the line of words

words = []                              # the stack
push_vowel_words(input("Sentence: "), words)
pop_all(words)
''',
     [('a sentence', {}, [SENT], [' '.join(reversed([w for w in SENT.split() if w[0].lower() in 'aeiou']))]),
      ('no word with a vowel first', {}, ['Shop now'], ['No word starts with a vowel']),
      ('an empty sentence', {}, [''], ['No word starts with a vowel'])],
     ['`word[0].lower()` so that An is found too; `split()` gives no word for an empty sentence, so `word[0]` is '
      'never tried on `""`; the stack tested before the first `pop()`.',
      'The comment at the top says why the words come out reversed; a docstring for each function.',
      'The stack passed as a parameter, so the functions work on any list; `return` ends `pop_all()` early.'],
     'Hospital', ['DOCTOR', 'PATIENT'],
     [('Show the name, age and charges of the patients younger than 13.',
       'SELECT Name, Age, Charges FROM PATIENT WHERE Age < 13;'),
      ("Show each doctor's name with the total charges of the doctor's patients.",
       'SELECT D.Name, SUM(Charges) FROM DOCTOR D, PATIENT P\nWHERE D.DocID = P.DocID GROUP BY D.Name;'),
      ('Raise the fee of every doctor of Cardiology by 10%, then show the table DOCTOR.',
       "UPDATE DOCTOR SET Fee = Fee * 1.1 WHERE Dept = 'Cardiology';\nSELECT * FROM DOCTOR;",
       'Fee is an INT column, so 880.0 and 990.0 are kept as 880 and 990.', ['880', '990']),
      ('Show the departments of the doctors, each once.',
       'SELECT DISTINCT Dept FROM DOCTOR;')])

slip(15, 'A stack for undo',
     'A shopping cart keeps the items added on a stack, so that undo takes away the last one. Write a program that '
     'reads commands until stop: add followed by an item pushes it; undo pops the last item (or says there is '
     'nothing to undo); show displays the cart. Any other command is refused. At the end display the number of '
     'items.', {},
     '''# Slip 15: a cart with undo: each item added is pushed on a stack,
# and undo pops the last one
cart = []                               # the stack

def add(item):
    """Push an item onto the cart."""
    cart.append(item)
    print("Added", item)

def undo():
    """Pop the last item added, if there is one."""
    if len(cart) == 0:                  # nothing to undo
        print("Nothing to undo")
    else:
        print("Removed", cart.pop())

while True:
    command = input("add <item>, undo, show or stop: ").strip()
    if command == "stop":
        break
    elif command == "undo":
        undo()
    elif command == "show":
        print("Cart:", cart)
    elif command.startswith("add "):
        add(command[4:])                # the words after "add "
    else:
        print("Type add <item>, undo, show or stop")
print("Items in the cart:", len(cart))
''',
     [('three items and one undo', {}, ['add Kurta', 'add Jeans', 'add Cap', 'undo', 'show', 'stop'],
       ['Removed Cap', "Cart: ['Kurta', 'Jeans']", 'Items in the cart: 2']),
      ('undo on an empty cart', {}, ['undo', 'stop'], ['Nothing to undo', 'Items in the cart: 0']),
      ('a command that is not there', {}, ['buy Kurta', 'stop'], ['Type add <item>, undo, show or stop'])],
     ['A stack, because undo must take away the last item first; the empty cart tested before `pop()`; the item '
      'taken from the command by slicing after `"add "`.',
      'The prompt lists the commands; a message for a wrong one; a docstring for each function.',
      'One loop that reads every command, with `elif`; the two operations of the stack in their own functions.'],
     'BusPass', ['ROUTE', 'PASS'],
     [('Show the routes, the longest first.',
       'SELECT * FROM ROUTE ORDER BY KM DESC;'),
      ('Show each kind of pass with the number of passes of it.',
       'SELECT Kind, COUNT(*) FROM PASS GROUP BY Kind;'),
      ('The pass BP103 is renewed: change its date to 31 December 2027, then show it.',
       "UPDATE PASS SET ValidTill = '2027-12-31' WHERE PassNo = 'BP103';\n"
       "SELECT * FROM PASS WHERE PassNo = 'BP103';"),
      ('Show the passes of route 21 whose amount is more than 400.',
       'SELECT * FROM PASS WHERE RouteNo = 21 AND Amount > 400;')])

slip(16, 'A function that checks a password',
     'Write a function `missing()` that takes a password and returns a list of what it still needs: 8 characters, '
     'a digit, a capital letter (an empty list if it has all three). The program asks for a new password up to three '
     'times, says what is missing each time, and stops when the password is strong.', {},
     '''# Slip 16: ask for a new password until it is strong, three tries
def missing(password):
    """A list of what the password still needs; empty if strong."""
    needs = []
    if len(password) < 8:
        needs.append("8 characters")
    has_digit = has_capital = False
    for ch in password:
        if ch.isdigit():
            has_digit = True
        elif ch.isupper():
            has_capital = True
    if not has_digit:
        needs.append("a digit")
    if not has_capital:
        needs.append("a capital letter")
    return needs

done = False                            # not set yet
tries = 0
while tries < 3 and not done:
    needs = missing(input("New password: "))
    tries = tries + 1
    if len(needs) == 0:
        done = True
    else:
        print("It needs:", ", ".join(needs))
if done:
    print("Password set")
else:
    print("Three tries over: try again later")
''',
     [('a weak one, then a strong one', {}, ['kurta', 'Kurta2026'],
       ['It needs: 8 characters, a digit, a capital letter', 'Password set']),
      ('exactly 8 characters', {}, ['Abcdefg1'], ['Password set']),
      ('three weak ones', {}, ['abc', 'ABCDEFGH', '12345678'], ['It needs: a digit',
                                                                'Three tries over: try again later'])],
     ['All three tests made, so the user is told everything at once; `< 8`, so 8 characters pass (run 2); the loop '
      'stops at a strong password or after three tries.',
      'A docstring says what the list holds; the messages name what is missing.',
      'The function returns a list and does not print, so it can be tested alone; a flag `done` ends the loop.'],
     'Store', ['CUSTOMER', 'ORDERS'],
     [('Show the customers of Pune in the order of their names.',
       "SELECT * FROM CUSTOMER WHERE City = 'Pune' ORDER BY Name;"),
      ('Show each customer ID with the total quantity ordered, leaving out the orders without an account.',
       'SELECT CustID, SUM(Qty) FROM ORDERS WHERE CustID IS NOT NULL\nGROUP BY CustID;'),
      ('Add a customer: C106, Esha, phone 9000000106, no e-mail ID, Kochi. Then show the customers of Kochi.',
       "INSERT INTO CUSTOMER VALUES\n('C106', 'Esha', '9000000106', NULL, 'Kochi');\n"
       "SELECT * FROM CUSTOMER WHERE City = 'Kochi';"),
      ('Show the number of each order with the name and city of the customer.',
       'SELECT OrderNo, Name, City FROM ORDERS, CUSTOMER\nWHERE ORDERS.CustID = CUSTOMER.CustID;',
       'Five orders, not six: order 5004 has no CustID (NULL), and NULL is equal to nothing.', ['5005'])])

READ = '42.5\n40\nforty\n38.25\n\n41\n'
slip(17, 'Numbers from a text file, with exceptions',
     'The text file `Readings.txt` holds the temperatures of a cold store, one a line; some lines are blank, and '
     'some were typed wrongly. Write a function `read_numbers()` that returns a list of the numbers and the count of '
     'the wrong lines (blank lines are not counted). Show the number of readings, their total and average, and the '
     'number of lines left out.', {'Readings.txt': READ},
     '''# Slip 17: total and average the temperatures of Readings.txt;
# a line that is not a number is counted and left out
def read_numbers(name):
    """The numbers of the file, and the number of wrong lines."""
    numbers = []
    bad = 0
    with open(name) as f:
        for line in f:
            if line.strip() == "":
                continue                # a blank line: not counted
            try:
                numbers.append(float(line))
            except ValueError:          # "forty" is not a number
                bad = bad + 1
    return numbers, bad

try:
    numbers, bad = read_numbers("Readings.txt")
    if len(numbers) == 0:
        print("No readings")
    else:
        print("Readings:", len(numbers), "Total:", sum(numbers))
        print("Average:", round(sum(numbers) / len(numbers), 2))
    print("Lines left out:", bad)
except FileNotFoundError:
    print("Readings.txt is not there")
''',
     [('`Readings.txt` as above', {}, [], ['Readings: 4 Total: %s' % (42.5 + 40 + 38.25 + 41),
                                           'Average: %s' % round((42.5 + 40 + 38.25 + 41) / 4, 2),
                                           'Lines left out: 1']),
      ('no good line', {'Readings.txt': 'forty\n\nn/a\n'}, [], ['No readings', 'Lines left out: 2']),
      ('no `Readings.txt`', {'Readings.txt': None}, [], ['Readings.txt is not there'])],
     ['`float()` in a `try` for each line, so one wrong line does not stop the program; blank lines skipped before '
      'the test; no good line gives a message, not a `ZeroDivisionError`.',
      'Comments on the blank line and on the wrong line; every number printed with its label.',
      'The function returns the list and the count together; `sum()` and `len()` do the arithmetic.'],
     'Library', ['BOOK', 'ISSUE'],
     [('Show the books that cost from 300 to 500, the cheapest first.',
       'SELECT * FROM BOOK WHERE Price BETWEEN 300 AND 500 ORDER BY Price;'),
      ('Show each author of more than one book with the average price of the author\'s books.',
       'SELECT Author, AVG(Price) FROM BOOK GROUP BY Author\nHAVING COUNT(*) > 1;'),
      ('Show the issues of the books not returned yet.',
       'SELECT * FROM ISSUE WHERE ReturnDate IS NULL;'),
      ('Delete issue number 4, then show the table ISSUE.',
       'DELETE FROM ISSUE WHERE IssueNo = 4;\nSELECT * FROM ISSUE;')])

WEEK = ['12000', '8500', '9100', '7600', '15400', '21800', '19300']
slip(18, 'A week of sales with functions',
     'Read the sale of each day of a week, Monday to Sunday, from the user; a wrong entry or a sale less than 0 is '
     'asked again. Write functions `average()` and `above()` (the names of the days whose sale is above the '
     'average). Show the best day with its sale, the average, and the days above the average.', {},
     '''# Slip 18: a week of sales: the best day, the average and the days
# above the average
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

def read_sales():
    """Read one sale for each day; a wrong entry is asked again."""
    sales = []
    for day in days:
        while True:
            try:
                amount = int(input(day + ": "))
                if amount >= 0:
                    break
                print("A sale cannot be less than 0")
            except ValueError:
                print("Type the amount in digits")
        sales.append(amount)
    return sales

def average(sales):
    """The mean of the list of sales."""
    return sum(sales) / len(sales)

def above(sales):
    """The names of the days whose sale is above the average."""
    avg = average(sales)
    names = []
    for i in range(len(sales)):
        if sales[i] > avg:
            names.append(days[i])       # place i: the same day
    return names

sales = read_sales()
best = sales.index(max(sales))          # the place of the highest
print("Best day:", days[best], sales[best])
print("Average:", round(average(sales), 2))
print("Above the average:", above(sales))
''',
     [('a week', {}, WEEK, ['Best day: Sat 21800', 'Average: %s' % round(sum(map(int, WEEK)) / 7, 2),
                            "Above the average: ['Fri', 'Sat', 'Sun']"]),
      ('the same sale every day', {}, ['5000'] * 7, ['Best day: Mon 5000', 'Above the average: []']),
      ('two wrong entries on Monday', {}, ['abc', '-5'] + WEEK, ['Type the amount in digits',
                                                               'A sale cannot be less than 0', 'Best day: Sat 21800'])],
     ['The day and its sale kept at the same place of the tuple and the list; `index(max())` finds the best day; '
      '`> avg`, so equal sales give no day above the average (run 2); a wrong entry asked again.',
      'A docstring for each function; prompts name the day; every result with its label.',
      'Three functions; `above()` uses `average()`, not the same arithmetic twice; the days in a tuple, because '
      'they never change.'],
     'School', ['STUDENT', 'CLUB'],
     [('Show the students of Delhi or Jaipur.',
       "SELECT * FROM STUDENT WHERE City IN ('Delhi', 'Jaipur');"),
      ('Show the number of students, and the number whose marks are entered.',
       'SELECT COUNT(*), COUNT(Marks) FROM STUDENT;',
       '`COUNT(*)` counts the rows; `COUNT(Marks)` leaves out the NULL marks of Sara.', ['|        8 |            7 |']),
      ('Delete the students of Humanities with marks below 75, then show the table STUDENT.',
       "DELETE FROM STUDENT WHERE Stream = 'Humanities' AND Marks < 75;\nSELECT * FROM STUDENT;"),
      ('Show the names of the students of the Coding club.',
       "SELECT Name FROM STUDENT, CLUB\nWHERE STUDENT.ClubID = CLUB.ClubID AND ClubName = 'Coding';")])

slip(19, 'A function on a dictionary',
     'A dictionary `marks` holds each student\'s name and marks. Write a function `grade()` that returns A for 75 and '
     'above, B for 50 to 74 and C below 50, and a function `count_grades()` that displays each student with the '
     'grade and returns a dictionary of how many got each grade. Then read a name and show that student\'s grade.',
     {},
     '''# Slip 19: the grade of each student, and how many got each grade
marks = {"Aarav": 91, "Diya": 78, "Kabir": 64, "Meher": 88,
         "Rohan": 45, "Tanvi": 75}

def grade(m):
    """A for 75 and above, B for 50 to 74, C below 50."""
    if m >= 75:
        return "A"
    elif m >= 50:
        return "B"
    return "C"

def count_grades(book):
    """Show each student's grade; return grade -> how many."""
    counts = {"A": 0, "B": 0, "C": 0}
    for name in book:
        g = grade(book[name])
        counts[g] = counts[g] + 1
        print(name, book[name], g)
    return counts

print("Count:", count_grades(marks))
name = input("Whose grade? ").strip().title()   # tanvi -> Tanvi
if name in marks:
    print(name, "has grade", grade(marks[name]))
else:
    print("No student", name)
''',
     [('Tanvi, with exactly 75, typed in small letters', {}, ['tanvi'], ["Count: {'A': 4, 'B': 1, 'C': 1}",
                                                                           'Tanvi has grade A']),
      ('Rohan', {}, ['Rohan'], ['Rohan has grade C']),
      ('a name that is not there', {}, ['Zara'], ['No student Zara'])],
     ['`>=` for the lower ends, so 75 is A and 50 is B; `elif` tests in order; `counts[g] + 1` counts each grade; '
      '`in` tests the keys before `marks[name]`, so no `KeyError`.',
      'The docstring of `grade()` states the three limits; a comment on `title()`.',
      '`grade()` is used twice, by `count_grades()` and for the name typed; the counts start at 0 for all three '
      'grades, so a grade nobody got shows 0.'],
     'Hospital', ['DOCTOR', 'PATIENT'],
     [('Show the patients whose name ends with the letter a.',
       "SELECT * FROM PATIENT WHERE Name LIKE '%a';"),
      ('Show the number of patients of each gender.',
       'SELECT Gender, COUNT(*) FROM PATIENT GROUP BY Gender;'),
      ('Add a patient: 8, Uma, 38, F, D03, admitted 2 November 2026, charges 2500. Then show the patients of D03.',
       "INSERT INTO PATIENT VALUES\n(8, 'Uma', 38, 'F', 'D03', '2026-11-02', 2500);\n"
       "SELECT * FROM PATIENT WHERE DocID = 'D03';"),
      ('Show the name of the patients of the doctors of Cardiology.',
       "SELECT P.Name FROM PATIENT P, DOCTOR D\nWHERE P.DocID = D.DocID AND Dept = 'Cardiology';")])

slip(20, 'A one-time password with random',
     'Write a function `make_otp()` that returns a one-time password (OTP) of six random digits, as a string. The '
     'program shows the OTP (as the app would send it to the phone) and asks the user to type it, three tries at '
     'most. A wrong OTP gives the number of tries left; an entry that is not six digits says so.', {},
     '''# Slip 20: a one-time password (OTP) of six digits, three tries
import random

def make_otp():
    """Six random digits, as a string: 0 may come first."""
    otp = ""
    for i in range(6):
        otp = otp + str(random.randint(0, 9))
    return otp

otp = make_otp()
print("OTP sent to your phone:", otp)   # the app's message
done = False
tries = 0
while tries < 3 and not done:
    typed = input("Type the OTP: ").strip()
    tries = tries + 1
    if typed == otp:
        done = True
    elif len(typed) != 6 or not typed.isdigit():
        print("An OTP is six digits")
    else:
        print("Wrong OTP; tries left:", 3 - tries)
if done:
    print("Verified")
else:
    print("Three tries over: ask for a new OTP")
''',
     [('the right OTP', {'#seed': 7}, ['=OTP'], ['Verified']),
      ('a wrong one, then the right one', {'#seed': 21}, ['=WRONG', '=OTP'], ['Wrong OTP; tries left: 2',
                                                                             'Verified']),
      ('three wrong entries', {'#seed': 3}, ['abc', '=WRONG', '1234'], ['An OTP is six digits',
                                                                        'Three tries over: ask for a new OTP'])],
     ['The OTP built as a string, so a 0 in front is kept (`randint(100000, 999999)` never gives 012345); the '
      'string typed compared with the string made; the loop ends at the right OTP or after three tries.',
      'The docstring says why a string; a different message for a wrong OTP and for a wrong entry.',
      'A flag `done` and a counter `tries` end the loop; `strip()` on the entry; one function that returns.'],
     'BusPass', ['ROUTE', 'PASS'],
     [('Show the passes valid after 31 January 2027.',
       "SELECT * FROM PASS WHERE ValidTill > '2027-01-31';"),
      ('Show each kind of pass with its highest amount, only the kinds whose highest is more than 400.',
       'SELECT Kind, MAX(Amount) FROM PASS GROUP BY Kind\nHAVING MAX(Amount) > 400;',
       'Senior is not shown: its highest is 250, because `MAX()` leaves out the NULL of Kavya.', ['1500']),
      ('Add a column Phone of ten characters to PASS, then show its structure.',
       'ALTER TABLE PASS ADD Phone CHAR(10);\nDESC PASS;'),
      ('Show the name of each pass holder of route 27 with the two stops, by a natural join.',
       'SELECT Name, FromStop, ToStop FROM PASS NATURAL JOIN ROUTE\nWHERE RouteNo = 27;')])


# ====================================================================== running the programs
def run_program(sl, edits, typed):
    """What the program prints, in a fresh folder holding the slip's files (as changed by this run)."""
    files = dict(sl.files)
    files.update({k: v for k, v in edits.items() if not k.startswith('#')})
    src = sl.program
    if '#edit' in edits:
        old, new = edits['#edit']
        ok(src.count(old) == 1, (sl.num, 'edit', old))
        src = src.replace(old, new)
    seed = edits.get('#seed')
    otp = None
    if seed is not None:                       # slip 20: work out the OTP the run will make
        random.seed(seed)
        otp = ''.join(str(random.randint(0, 9)) for _ in range(6))
        wrong = str((int(otp) + 1) % 10 ** 6).zfill(6)
        ok(wrong != otp, 'wrong OTP')
        typed = [otp if t == '=OTP' else wrong if t == '=WRONG' else t for t in typed]
        random.seed(seed)
    feed = iter(typed)
    buf = io.StringIO()

    def fake_input(prompt=''):
        value = next(feed)
        buf.write(prompt + value + '\n')
        return value

    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            for name, content in files.items():
                if content is None:
                    continue
                if isinstance(content, list):
                    with open(name, 'wb') as f:
                        for rec in content:
                            pickle.dump(rec, f)
                else:
                    Path(name).write_text(content, encoding='utf-8', newline='')
            with contextlib.redirect_stdout(buf):
                exec(compile(src, f'<slip {sl.num}>', 'exec'), {'input': fake_input, '__name__': '__main__'})
        finally:
            os.chdir(here)
    ok(not list(feed), (sl.num, 'inputs left'))
    return buf.getvalue().rstrip('\n'), typed


def check_program(sl):
    for i, line in enumerate(sl.program.split('\n'), 1):
        ok(len(line) <= 72, (sl.num, 'line', i, len(line)))
    ok(sl.program.startswith(f'# Slip {sl.num}:'), (sl.num, 'a comment at the top'))
    ok('eval(' not in sl.program, (sl.num, 'eval'))
    ok(len(sl.runs) >= 2 and len(sl.marks) == 3 and len(sl.queries) == 4, (sl.num, 'parts'))
    ok(1 <= len(sl.tables) <= 2, (sl.num, 'one or two tables, as the lab test'))
    import re
    for _, q, *_ in sl.queries:                        # every table a query names is on the slip
        for name in re.findall(r'\b(?:FROM|JOIN|UPDATE|INTO|TABLE|DESC)\s+([A-Z]+)\b', q):
            ok(name in sl.tables or name == 'WARD', (sl.num, name, 'not on the slip'))
    outs = []
    for what, edits, typed, want in sl.runs:
        out, typed = run_program(sl, edits, typed)
        for w in want:
            ok(w in out, (sl.num, what, w, out))
        outs.append((what, out))
    return outs


# ====================================================================== running the queries
def fresh(db):
    """The slip's database, made new; its name."""
    if db == 'Store':
        kind, out, _ = R.run('DROP DATABASE IF EXISTS Store;\n' + STORE.read_text(encoding='utf-8-sig'), None)
    else:
        kind, out, _ = R.run(SMALL.read_text(encoding='utf-8-sig'), None)
    ok(kind == 'output', (db, out))
    return db


def query(db, q):
    kind, out, _ = R.run(q, db, False)
    ok(kind == 'output', (db, q, out))
    ok(out and not any('ERROR' in ln for ln in out), (db, q, out))
    return out


def check_sql(sl):
    fresh(sl.db)
    tables = [(t, query(sl.db, f'SELECT * FROM {t};')) for t in sl.tables]
    answers = []
    for task, q, *more in sl.queries:
        note, want = (more + ['', []])[:2]
        for ln in q.split('\n'):
            ok(len(ln) <= 72, (sl.num, 'sql line', ln))
        fresh(sl.db)                                   # each query on the tables as the slip shows them
        out = query(sl.db, q)
        ok(any(ln.startswith('+') for ln in out) or out[-1:] == ['Empty set'], (sl.num, q, 'a result'))
        ok(out[-1:] != ['Empty set'], (sl.num, q, 'a query of the slip finds rows'))
        for w in want:
            ok(any(w in ln for ln in out), (sl.num, q, w))
        answers.append((task, q, out, note))
    return tables, answers


# ====================================================================== the pages
def box(lines, lang='text'):
    return [f'```{lang}', *lines, '```', '']


def indent(lines):
    return ['    ' + ln if ln else '' for ln in lines]


DBNAME = {'Store': "the store's tables", 'Library': 'the library', 'School': 'the school', 'Hospital': 'the hospital',
          'BusPass': 'the bus pass office'}


def slip_md(sl, outs, tables, answers):
    t = [f'## Slip {sl.num}: {sl.title}', '',
         f'<div class="slip" id="slip-{sl.num:02d}" markdown>', '',
         f'**Practice slip {sl.num}** · Python program 8 marks · SQL queries 4 marks', '',
         f'**A. The Python program (8 marks).** {sl.problem}', '']
    for name, content in sl.files.items():
        if isinstance(content, list):
            t += [f'`{name}` holds these records. Make it first with these lines:', '']
            t += box(['import pickle', f'with open("{name}", "wb") as f:',
                      '    for rec in ' + repr(content[:1])[:-1] + ',', ]
                     + ['                ' + repr(r) + ',' for r in content[1:-1]]
                     + ['                ' + repr(content[-1]) + ']:'] + ['        pickle.dump(rec, f)'], 'python')
        else:
            t += [f'`{name}` holds:', ''] + box(content.rstrip('\n').split('\n'))
    t += [f'**B. The SQL queries (4 marks).** On {DBNAME[sl.db]}:', '']
    for name, out in tables:
        t += [f'**{name}**', ''] + box(out)
    t += [f'{i}. {task}' for i, (task, *_) in enumerate(answers, 1)] + ['']
    t += ['</div>', '',
          f'<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-{sl.num:02d}">'
          f'Print slip {sl.num}</button></p>', '']
    a = ['**The program.**', ''] + box(sl.program.rstrip('\n').split('\n'), 'python')
    for i, (what, out) in enumerate(outs, 1):
        a += [f'Run {i}, {what}:', ''] + box(out.split('\n'))
    a += ['**The marks of this answer (Table 14.5 of the book).**', '',
          '| Part | What this answer does for it |', '|---|---|',
          f'| Logic, 60% (4.8 marks) | {sl.marks[0]} |', f'| Documentation, 20% (1.6 marks) | {sl.marks[1]} |',
          f'| Code quality, 20% (1.6 marks) | {sl.marks[2]} |', '']
    t += ['??? success "Model answer: the program"', ''] + indent(a)
    q = []
    for i, (task, sql, out, note) in enumerate(answers, 1):
        q += [f'**{i}.** {task}', ''] + box(sql.split('\n'), 'sql') + box(out) + ([f'*{note}*', ''] if note else [])
    q += ['Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it '
          'was made.', '']
    t += ['??? success "Model answer: the queries"', ''] + indent(q)
    return t


INTRO = '''*Chapter 14 · Section 14.5 · Twenty practice slips as the lab test sets them: one Python problem (8 marks) and four SQL queries on one or two tables (4 marks). Under each slip, a model answer after a button, with the marks of Table 14.5 of the book set out for it. Every program was run with Python 3.12 on the runs shown, and every query in MySQL 8.4 on the tables shown: each result is what it printed.*'''


def write_pages(made):
    OUT.mkdir(parents=True, exist_ok=True)
    names = []
    for k in range(4):
        group = made[5 * k:5 * k + 5]
        a, b = group[0][0].num, group[-1][0].num
        name = f'slips-{a:02d}-{b:02d}.md'
        lines = [f'# Practice slips {a} to {b}', '', INTRO, '',
                 'Do a slip in the time the test gives: write the steps first, then the program, and test it with a '
                 'normal, a boundary and a wrong input; then type the queries in MySQL. Open the answers only after '
                 'that. *Print slip N* prints the slip alone, without the answers.', '']
        for sl, outs, tables, answers in group:
            lines += slip_md(sl, outs, tables, answers)
        (OUT / name).write_text('\n'.join(lines).rstrip('\n') + '\n', encoding='utf-8', newline='\n')
        names.append((name, a, b, group))
    rows = ['| Slip | The Python program | The SQL queries on |', '|:-:|---|---|']
    for name, a, b, group in names:
        for sl, *_ in group:
            rows.append(f'| [{sl.num}]({name}#slip-{sl.num}-{slug(sl.title)}) | {sl.title} | {DBNAME[sl.db]} |')
    idx = ['# Practice slips', '', INTRO, '',
           '**How to use them.** Scan this page in the last two months before the examination, and do one slip a '
           'week, in the time the test gives. The data files of a Python problem are on its slip: type them, or '
           'make them with the lines given, before you start. The tables of the queries are on the slip too; '
           '[MySQL: the first ten minutes](../../../get-started/mysql-first-ten-minutes.md) shows how to start MySQL and run a file of SQL.', '',
           '**The slips by kind.** Text files: 1 to 4. Binary files: 5 to 8. CSV files: 9 to 12. The stack: 13 to '
           '15. Functions and exceptions: 16 to 20. The queries use the store of Chapters 10 to 13 and four small '
           'databases: a library, a school, a hospital and a bus pass office.', '',
           '**The tables of the four small databases** as one file of SQL, to make them on your own computer: '
           '[slips-tables.sql](../../../assets/practical/slips-tables.sql).', '']
    idx += rows + ['']
    idx += ['**The pages.**', ''] + [f'- [Slips {a} to {b}]({name})' for name, a, b, _ in names] + ['']
    (OUT / 'index.md').write_text('\n'.join(idx), encoding='utf-8', newline='\n')
    (OUT / '.pages').write_text('title: Practice slips\nnav:\n    - index.md\n'
                                + ''.join(f'    - {n}\n' for n, *_ in names), encoding='utf-8', newline='\n')
    dst = ROOT / 'book' / 'assets' / 'practical' / 'slips-tables.sql'
    dst.write_bytes(SMALL.read_bytes())


def slug(title):
    import re
    return re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')


def main():
    ok([s.num for s in SLIPS] == list(range(1, 21)), 'twenty slips')
    made = []
    with S.server():
        R.empty_server()
        try:
            for sl in SLIPS:
                outs = check_program(sl)
                tables, answers = check_sql(sl)
                made.append((sl, outs, tables, answers))
        finally:
            R.empty_server()
    write_pages(made)
    kinds = {}
    for sl in SLIPS:
        kinds[sl.db] = kinds.get(sl.db, 0) + 1
    ok(kinds == {'Store': 4, 'Library': 4, 'School': 4, 'Hospital': 4, 'BusPass': 4}, kinds)
    print(len(SLIPS), 'slips;', CHECKS[0], 'checks;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
