"""Chapter 15 v4 online (P15-3, approved 31 Dec 2026): a partly worked start for each of the twelve ideas of
Table 15.3. Writes book/practical/015-project-guide/ideas/NN-name.md (one page an idea), the downloads in
book/assets/project/ideas/NN-name/ (the start program, its data file or its .sql) and the flowchart of the Step 2
function in book/assets/images/ch15/c15-idea-NN.png.

A start, not a solution (the chapter: "Do not copy a project"; "Originality earns the marks"): Steps 1 and 2 of the
plan on the page "Twelve ideas" are written in full and run; every other choice of the menu prints "Not written yet".
Every program is run by Python 3.12 (and MySQL 8.4 on the book's own server, through the daughter's
tools/ch13_common.py, used and never changed); every test of the test table is run on its own from the data of the
start; the flowchart is drawn FROM the program by the builder of Chapter 14 (tools/ch14_flow.py) and walked box by box
against Python: the same screen, the same files, the same tables. Run after tools/ch15_flow.py and before
tools/ch15_project.py:  py -3.12 -X utf8 tools/ch15_ideas.py"""
import contextlib
import copy
import io
import os
import pickle
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch13_common as C13  # noqa: E402
from ch13_common import R, Server, quick  # noqa: E402
from ch14_flow import FnB, feeder, pickled, walk  # noqa: E402
from ch03_flow import defs_only  # noqa: E402
import ch15_project as P15  # noqa: E402
import flow10 as F10  # noqa: E402


class IdeaB(FnB):
    """The builder of Chapter 14, with one change in what a box SHOWS (never in what it does): a statement written
    on several lines (a query in pieces, a tuple on the next line) is joined into one, and a long one is broken at
    spaces, so that a query reads as one sentence."""
    def new(self, kind, text, x, ytop, lines=(), **kw):
        if kind == 'process' and '\n ' in text:
            text = re.sub(r'"\s*\n\s+"', '', text)        # "SELECT ..." " WHERE ..."  ->  one string
            text = re.sub(r'\n\s+', ' ', text)              # a continuation line joins its statement
            text = '\n'.join(F10.wrap(ln, 36) for ln in text.split('\n'))
        return super().new(kind, text, x, ytop, lines, **kw)

ROOT = P15.ROOT
D = P15.D / 'ideas'
DL = P15.DL / 'ideas'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch15'
FAILS, CHECKS = [], [0]
LEFT = 'Not written yet: this part is yours'


def ok(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')


ASK = '''def ask_whole(prompt):
    """Ask until a whole number is typed, and return it."""
    while True:
        text = input(prompt)
        if text.isdigit():              # only the digits 0 to 9
            return int(text)
        print("Type a whole number, such as 3")
'''


def head(title, data_lines, imports, fileline=None):
    t = [f'# {title}: a start for the project (section 15.3)',
         '# Steps 1 and 2 of the plan are done; the rest is your own work.']
    t += ['# ' + ln for ln in data_lines]
    t += [f'import {m}' for m in imports]
    if fileline:
        t += ['', fileline]
    return '\n'.join(t) + '\n'


# ------------------------------------------------------------------ the twelve starts
PROGRAMS = {}

PROGRAMS[1] = head('Library returns', ['Library.dat: one pickled record for each book:',
                                       '[book number, title, issued to]; "" when the book is in'],
                   ['pickle'], 'FILE = "Library.dat"') + '\n' + ASK + '''
# ---- Step 1: add a book, and show every record (a test)
def add_book():
    """Add one book, not issued, at the end of the file."""
    num = ask_whole("Book number: ")
    title = input("Title: ")
    with open(FILE, "ab") as f:         # "ab": add at the end
        pickle.dump([num, title, ""], f)
    print("Added", title)

def show_all():
    """Print every record of the file, one a line."""
    with open(FILE, "rb") as f:
        try:
            while True:
                print(pickle.load(f))
        except EOFError:                # the end of the file
            pass

# ---- Step 2: issue a book
def issue():
    """Read every record, change one, write them all back."""
    num = ask_whole("Book number: ")
    name = input("Issued to: ")
    books = []
    with open(FILE, "rb") as f:
        try:
            while True:
                books.append(pickle.load(f))
        except EOFError:
            pass
    result = "No such book"
    for rec in books:
        if rec[0] == num:
            if rec[2] == "":            # the book is in
                rec[2] = name
                result = "Issued to " + name
            else:
                result = "Already issued to " + rec[2]
    with open(FILE, "wb") as f:         # "wb": write the list back
        for rec in books:
            pickle.dump(rec, f)
    print(result)

# ---- the menu: choices 3 and 4 are yours to write
while True:
    print("1 Add a book  2 Issue  3 Return  4 Books in  5 Exit")
    print("0 Show every record (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        add_book()
    elif choice == "2":
        issue()
    elif choice == "0":
        show_all()
    elif choice in ("3", "4"):
        print("Not written yet: this part is yours")
    elif choice == "5":
        break
    else:
        print("Choose 0 to 5")
'''

PROGRAMS[2] = head('Canteen orders', ['Canteen.csv: a header row, then one row for each item of an',
                                      'order: time, item, quantity, price'],
                   ['csv'], 'FILE = "Canteen.csv"') + '\n' + ASK + '''
# ---- Step 1: add an order, and read the file back (a test)
def add_order():
    """Add the items of one order, a row for each item."""
    time = input("Time (HH:MM): ")
    rows = []
    while True:
        item = input("Item (Enter alone to end): ")
        if item == "":
            break
        qty = ask_whole("Qty: ")
        price = ask_whole("Price: ")
        rows.append([time, item.title(), qty, price])
    with open(FILE, "a", newline="") as f:     # "a": at the end
        csv.writer(f).writerows(rows)
    print(len(rows), "rows added")

def show_all():
    """Print every row of the file."""
    with open(FILE, newline="") as f:
        for row in csv.reader(f):
            print(row)

# ---- Step 2: the total of each item
def item_totals():
    """Add up the amount of each item in a dictionary."""
    totals = {}                         # item -> amount
    with open(FILE, newline="") as f:
        rows = list(csv.reader(f))
    for row in rows[1:]:                # rows[0] is the header
        amount = int(row[2]) * int(row[3])
        totals[row[1]] = totals.get(row[1], 0) + amount
    for item in totals:
        print(item, totals[item])

# ---- the menu: choice 3 is yours to write
while True:
    print("1 Add an order  2 Item totals  3 Day's total  4 Exit")
    print("0 Show every row (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        add_order()
    elif choice == "2":
        item_totals()
    elif choice == "0":
        show_all()
    elif choice == "3":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
'''

CONNECT = '''con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="{db}")
'''

PROGRAMS[3] = head('Report cards', ['The table MARKS of the database school: run school.sql in MySQL',
                                    'first. One row for each student, a column for each subject.'],
                   ['mysql.connector']) + '''
# ---- Step 1 is in MySQL: the table, and the SELECT of a card
# ---- Step 2: the report card of one roll number
def report_card():
    """The total, the percentage and the grade of a student."""
    roll = input("Roll number: ")
    cur = con.cursor()
    cur.execute("SELECT Name, English, Maths, CS FROM MARKS"
                " WHERE Roll = %s", (roll,))
    row = cur.fetchone()                # None: no such roll number
    if row is None:
        print("No such roll number")
    else:
        total = row[1] + row[2] + row[3]
        percent = round(total / 3, 1)
        if percent >= 90:               # grades: an example only
            grade = "A"
        elif percent >= 75:
            grade = "B"
        elif percent >= 60:
            grade = "C"
        else:
            grade = "D"
        print(row[0], "Total:", total, "Per cent:", percent,
              "Grade:", grade)

''' + CONNECT.format(db='school') + '''# ---- the menu: choices 1 and 3 are yours to write
while True:
    print("1 Add a student  2 Report card  3 Averages  4 Exit")
    choice = input("Choice: ")
    if choice == "2":
        report_card()
    elif choice in ("1", "3"):
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 1 to 4")
con.close()
'''

PROGRAMS[4] = head('Clinic appointments', ['The table APPOINTMENT of the database clinic: run clinic.sql',
                                           'in MySQL first. One row for each appointment.'],
                   ['mysql.connector']) + '''
# ---- Step 1: the list of one day
def day_list():
    """The appointments of one day, in the order of time."""
    day = input("Date (YYYY-MM-DD): ")
    cur = con.cursor()
    cur.execute("SELECT Slot, Patient, Phone FROM APPOINTMENT"
                " WHERE ADate = %s ORDER BY Slot", (day,))
    rows = cur.fetchall()
    if len(rows) == 0:
        print("No appointments on", day)
    for slot, patient, phone in rows:
        print(slot, patient, phone)

# ---- Step 2: book a slot, never the same slot twice
def book():
    """Look for the date and slot first; book only if free."""
    day = input("Date (YYYY-MM-DD): ")
    slot = input("Time (HH:MM): ")
    cur = con.cursor()
    cur.execute("SELECT ApptNo FROM APPOINTMENT"
                " WHERE ADate = %s AND Slot = %s", (day, slot))
    taken = cur.fetchone()              # None: the slot is free
    if taken is not None:
        print("That slot is taken")
    else:
        patient = input("Patient: ")
        phone = input("Phone: ")
        cur.execute("SELECT MAX(ApptNo) FROM APPOINTMENT")
        last = cur.fetchone()[0]        # None: no row yet
        number = 1 if last is None else last + 1
        cur.execute("INSERT INTO APPOINTMENT VALUES"
                    " (%s, %s, %s, %s, %s)",
                    (number, patient, phone, day, slot))
        con.commit()                    # keep the new row
        print("Booked: appointment", number)

''' + CONNECT.format(db='clinic') + '''# ---- the menu: choice 2 is yours to write
while True:
    print("1 Book  2 Cancel  3 List of a day  4 Exit")
    choice = input("Choice: ")
    if choice == "1":
        book()
    elif choice == "3":
        day_list()
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 1 to 4")
con.close()
'''

PROGRAMS[5] = head('Stock and reorder list', ['Stock.dat: one pickled record for each item:',
                                              '[code, name, in stock, reorder level]'],
                   ['pickle'], 'FILE = "Stock.dat"') + '\n' + ASK + '''
# ---- Step 1: add an item, and show every record (a test)
def add_item():
    """Add one item at the end of the file."""
    code = input("Code: ").upper()      # k101 -> K101
    name = input("Name: ")
    stock = ask_whole("In stock: ")
    level = ask_whole("Reorder level: ")
    with open(FILE, "ab") as f:         # "ab": add at the end
        pickle.dump([code, name, stock, level], f)
    print("Added", name)

def show_all():
    """Print every record of the file, one a line."""
    with open(FILE, "rb") as f:
        try:
            while True:
                print(pickle.load(f))
        except EOFError:                # the end of the file
            pass

# ---- Step 2: a sale: the stock goes down, never below 0
def sale():
    """Read every record, change one, write them all back."""
    code = input("Code: ")
    qty = ask_whole("Quantity sold: ")
    items = []
    with open(FILE, "rb") as f:
        try:
            while True:
                items.append(pickle.load(f))
        except EOFError:
            pass
    result = "No such item"
    for rec in items:
        if rec[0] == code.upper():
            if qty > rec[2]:            # more than there is
                result = "Only " + str(rec[2]) + " in stock"
            else:
                rec[2] = rec[2] - qty
                result = "Sold; " + str(rec[2]) + " left"
    with open(FILE, "wb") as f:         # "wb": write the list back
        for rec in items:
            pickle.dump(rec, f)
    print(result)

# ---- the menu: choice 3 is yours to write
while True:
    print("1 Add an item  2 A sale  3 Reorder list  4 Exit")
    print("0 Show every record (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        add_item()
    elif choice == "2":
        sale()
    elif choice == "0":
        show_all()
    elif choice == "3":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
'''

PROGRAMS[6] = head('Quiz with a leaderboard', ['Questions.txt: each line is a question, three choices and the',
                                               'answer, separated by |. Scores.csv: a row [name, score]',
                                               'for each game; play() makes the file the first time.'],
                   ['csv'], 'QUESTIONS = "Questions.txt"\nSCORES = "Scores.csv"') + '''
# ---- Step 1: the questions of the file, as lists
def questions():
    """A list with one list for each line of the file."""
    out = []
    with open(QUESTIONS) as f:
        for line in f:
            out.append(line.rstrip("\\n").split("|"))
    return out

# ---- Step 2: play the quiz, and keep the score
def play():
    """Ask every question; add the name and score to the file."""
    name = input("Your name: ")
    score = 0
    for q in questions():
        print(q[0])
        print("  ", q[1], "/", q[2], "/", q[3])
        answer = input("Answer: ")
        if answer.strip().lower() == q[4].lower():
            score = score + 1
    print(name, "scored", score)
    with open(SCORES, "a", newline="") as f:   # "a": at the end
        csv.writer(f).writerow([name, score])

# ---- the menu: choice 2 is yours to write
while True:
    print("1 Play  2 The top five  3 Exit")
    print("0 Show the questions (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        play()
    elif choice == "0":
        for q in questions():
            print(q)
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "3":
        break
    else:
        print("Choose 0 to 3")
'''

PROGRAMS[7] = head('Bus pass register', ['The table BUSPASS of the database depot: run depot.sql in',
                                         'MySQL first. One row for each pass.'],
                   ['mysql.connector']) + '''
# ---- Step 1: issue a pass
def issue():
    """Add a pass to the table; MySQL refuses a number taken."""
    pass_no = input("Pass no (such as BP103): ").upper()
    name = input("Name: ")
    route = input("Route no: ")
    kind = input("Student or General: ").title()
    till = input("Valid till (YYYY-MM-DD): ")
    cur = con.cursor()
    try:
        cur.execute("INSERT INTO BUSPASS VALUES"
                    " (%s, %s, %s, %s, %s)",
                    (pass_no, name, route, kind, till))
        con.commit()                    # keep the new row
        print("Issued", pass_no)
    except mysql.connector.Error as e:  # a number taken, a bad date
        print("Not issued:", e.msg)

# ---- Step 2: the passes that have run out
def run_out():
    """The passes valid only till a day before the date typed."""
    day = input("Today's date (YYYY-MM-DD): ")
    cur = con.cursor()
    cur.execute("SELECT PassNo, Name, ValidTill FROM BUSPASS"
                " WHERE ValidTill < %s ORDER BY ValidTill", (day,))
    rows = cur.fetchall()
    print(len(rows), "passes have run out")
    for row in rows:
        print(row[0], row[1], row[2])

''' + CONNECT.format(db='depot') + '''# ---- the menu: choice 2 is yours to write
while True:
    print("1 Issue  2 Renew  3 Passes run out  4 Exit")
    choice = input("Choice: ")
    if choice == "1":
        issue()
    elif choice == "3":
        run_out()
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 1 to 4")
con.close()
'''

PROGRAMS[8] = head('Expense tracker', ['Expenses.csv: a header row, then one row for each expense:',
                                       'date (YYYY-MM-DD), category, amount, note'],
                   ['csv'], 'FILE = "Expenses.csv"') + '\n' + ASK + '''
# ---- Step 1: add an expense, and read the file back (a test)
def add_expense():
    """Add one expense; the amount must be a whole number."""
    date = input("Date (YYYY-MM-DD): ")
    category = input("Category: ").title()   # food -> Food
    amount = ask_whole("Amount: ")
    note = input("Note: ")
    with open(FILE, "a", newline="") as f:     # "a": at the end
        csv.writer(f).writerow([date, category, amount, note])
    print("Added", amount, "for", category)

def show_all():
    """Print every row of the file."""
    with open(FILE, newline="") as f:
        for row in csv.reader(f):
            print(row)

# ---- Step 2: the total of each month
def month_totals():
    """Add up the amounts of each month in a dictionary."""
    totals = {}                         # "2026-11" -> amount
    with open(FILE, newline="") as f:
        rows = list(csv.reader(f))
    for row in rows[1:]:                # rows[0] is the header
        month = row[0][:7]              # "2026-11-02" -> "2026-11"
        totals[month] = totals.get(month, 0) + int(row[2])
    for month in totals:
        print(month, totals[month])

# ---- the menu: choice 2 is yours to write
while True:
    print("1 Add an expense  2 Category totals  3 Month totals"
          "  4 Exit")
    print("0 Show every row (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        add_expense()
    elif choice == "3":
        month_totals()
    elif choice == "0":
        show_all()
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
'''

PROGRAMS[9] = head('Gym members', ['Members.dat: one pickled record for each member:',
                                   '[id, name, plan, paid till]; the month as YYYY-MM'],
                   ['pickle'], 'FILE = "Members.dat"') + '\n' + ASK + '''
# ---- Step 1: add a member, and show every record (a test)
def add_member():
    """Add one member at the end of the file."""
    num = ask_whole("Member id: ")
    name = input("Name: ")
    plan = input("Monthly or Yearly: ").title()
    till = input("Paid till (YYYY-MM): ")
    with open(FILE, "ab") as f:         # "ab": add at the end
        pickle.dump([num, name, plan, till], f)
    print("Added", name)

def show_all():
    """Print every record of the file, one a line."""
    with open(FILE, "rb") as f:
        try:
            while True:
                print(pickle.load(f))
        except EOFError:                # the end of the file
            pass

# ---- Step 2: the members whose fee is due in a month
def due(month):
    """Members paid only till a month before the one given."""
    count = 0
    with open(FILE, "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[3] < month:      # "2026-11" < "2026-12"
                    print(rec[0], rec[1], "paid till", rec[3])
                    count = count + 1
        except EOFError:
            pass
    print(count, "members to pay")

# ---- the menu: choice 2 is yours to write
while True:
    print("1 Add a member  2 Pay a fee  3 Fees due  4 Exit")
    print("0 Show every record (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        add_member()
    elif choice == "3":
        month = input("Month (YYYY-MM): ")
        due(month)
    elif choice == "0":
        show_all()
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
'''

PROGRAMS[10] = head('Room booking', ['The tables ROOM and BOOKING of the database guesthouse: run',
                                     'guesthouse.sql in MySQL first.'],
                    ['mysql.connector']) + '''
# ---- Step 1 is in MySQL: the join of the booked rooms of a day
# ---- Step 2: the rooms that are free on a day
def free_rooms(day):
    """All the rooms, less the ones booked on that day."""
    cur = con.cursor()
    cur.execute("SELECT RoomNo, Kind, Rate FROM ROOM"
                " ORDER BY RoomNo")
    rooms = cur.fetchall()
    cur.execute("SELECT ROOM.RoomNo FROM ROOM, BOOKING"
                " WHERE ROOM.RoomNo = BOOKING.RoomNo"
                " AND BDate = %s", (day,))
    booked = []
    for row in cur.fetchall():
        booked.append(row[0])
    for room in rooms:
        if room[0] not in booked:
            print(room[0], room[1], room[2])

''' + CONNECT.format(db='guesthouse') + '''# ---- the menu: choices 1 and 3 are yours to write
while True:
    print("1 Book a room  2 Free rooms of a day  3 Bookings"
          " of a guest  4 Exit")
    choice = input("Choice: ")
    if choice == "2":
        day = input("Date (YYYY-MM-DD): ")
        free_rooms(day)
    elif choice in ("1", "3"):
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 1 to 4")
con.close()
'''

PROGRAMS[11] = head('Undo for notes', ['Notes.txt: one note a line. While the program runs, a stack',
                                       '(a list) keeps a copy of the notes before each change.'],
                    [], 'FILE = "Notes.txt"') + '''
# ---- Step 1: read the notes into a list, and write them back
def load():
    """The notes of the file, one a line, in a list."""
    notes = []
    with open(FILE) as f:
        for line in f:
            notes.append(line.rstrip("\\n"))
    return notes

def save(notes):
    """Write the list back to the file, one note a line."""
    with open(FILE, "w") as f:          # "w": the file made new
        for note in notes:
            f.write(note + "\\n")

def show(notes):
    """Print the notes with their numbers."""
    for i in range(len(notes)):
        print(i + 1, notes[i])

# ---- Step 2: a copy pushed before a change; Undo pops it
def add_note(notes, stack):
    """Push a copy of the notes, then add one."""
    stack.append(notes[:])              # push: the notes as they were
    note = input("Note: ")
    notes.append(note)
    save(notes)

def undo(notes, stack):
    """Pop the notes as they were before the last change."""
    if len(stack) == 0:                 # the stack is empty
        print("Nothing to undo")
        return notes
    notes = stack.pop()                 # pop: the last copy pushed
    save(notes)
    print("Undone")
    return notes

# ---- the menu: choice 2 is yours to write (push first!)
notes = load()
stack = []                              # the copies, newest on top
while True:
    print("1 Add a note  2 Delete a note  3 Undo  4 Show  5 Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_note(notes, stack)
    elif choice == "3":
        notes = undo(notes, stack)
    elif choice == "4":
        show(notes)
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "5":
        break
    else:
        print("Choose 1 to 5")
'''

PROGRAMS[12] = head('Electricity bills', ['Readings.csv: a header row, then the two meter readings of',
                                          'each house: house, previous, current'],
                    ['csv'], 'FILE = "Readings.csv"') + '''
# ---- Step 1: the units of a row, and the bill by slab
def units(row):
    """The units used: the current reading less the previous."""
    return int(row[2]) - int(row[1])

def bill(u):
    """100 units at 3, the next 100 at 5, the rest at 7."""
    if u <= 100:
        return u * 3
    elif u <= 200:
        return 300 + (u - 100) * 5      # 300: the first 100 units
    else:
        return 800 + (u - 200) * 7      # 800: the first 200 units

def test_bill():
    """bill() tried on the slabs: 150, 300, 550 and 1150."""
    for u in (50, 100, 150, 250):
        print(u, "units:", bill(u))

# ---- Step 2: the bill of every house
def all_bills():
    """Each house of the file, its units and its bill."""
    with open(FILE, newline="") as f:
        rows = list(csv.reader(f))
    for row in rows[1:]:                # rows[0] is the header
        u = units(row)
        print(row[0], u, "units, bill", bill(u))

# ---- the menu: choices 1 and 2 are yours to write
while True:
    print("1 Add a reading  2 Bill of a house  3 All bills  4 Exit")
    print("0 Test bill() (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "3":
        all_bills()
    elif choice == "0":
        test_bill()
    elif choice in ("1", "2"):
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
'''

# ------------------------------------------------------------------ what each start is tested with
# fname: the Step 2 function drawn; chart: [(typed, arguments)]; run: the typed values of the run shown;
# tests: [(test, typed, what the screen must show, expected (in the table), the file or table afterwards)]
DB = {3: 'school', 4: 'clinic', 7: 'depot', 10: 'guesthouse'}
SPEC = {
    1: dict(fname='issue', file_name='issue()',
            chart=[(['101', 'Ira'], {}), (['102', 'Om'], {}), (['109', 'Om'], {})],
            run=['0', '1', '104', 'Exam Ready Physics', '2', '101', 'Ira', '0', '3', '5'],
            tests=[('Add book 104', ['1', '104', 'Physics', '0', '5'], ['Added Physics', "[104, 'Physics', '']"],
                    'Added; record 4 is `[104, \'Physics\', \'\']`'),
                   ('Book number `ten`', ['1', 'ten', '104', 'Physics', '5'], ['Type a whole number'],
                    'Asked again; then added'),
                   ('Issue 101 to Ira', ['2', '101', 'Ira', '0', '5'], ['Issued to Ira', "[101, 'Python Basics', 'Ira']"],
                    '`Issued to Ira`; record 1 changed'),
                   ('Issue 102 (already out)', ['2', '102', 'Om', '5'], ['Already issued to Meher'],
                    '`Already issued to Meher`; nothing changed'),
                   ('Issue 109', ['2', '109', 'Om', '5'], ['No such book'], '`No such book`'),
                   ('Choice `3`', ['3', '5'], [LEFT], '`Not written yet`: your Step 3')],
            say1='`add_book()` adds a record with `"ab"`; `show_all()` reads the file back to the end, so that you '
                 'see what Step 1 wrote. `ask_whole()` asks again when a word is typed for a number.',
            say2='`issue()` is the update of section 6.5: every record into a list, one changed, the whole list '
                 'written back with `"wb"`. A book already out is not issued again.'),
    2: dict(fname='item_totals', file_name='item_totals()',
            chart=[([], {})],
            run=['2', '1', '10:20', 'tea', '2', '10', '', '2', '3', '4'],
            tests=[('An order of two items', ['1', '10:30', 'Samosa', '1', '15', 'Tea', '1', '10', '', '0', '4'],
                    ['2 rows added', "['10:30', 'Tea', '1', '10']"], '`2 rows added`; two rows at the end'),
                   ('Qty `two`', ['1', '10:30', 'Tea', 'two', '2', '10', '', '4'], ['Type a whole number',
                                                                                   '1 rows added'],
                    'Asked again; then added'),
                   ('Item totals', ['2', '4'], ['Samosa 75', 'Tea 10'], '`Samosa 75`, `Tea 10`'),
                   ('Choice `3`', ['3', '4'], [LEFT], '`Not written yet`: your Step 3')],
            say1='`add_order()` asks for the items of one order until Enter is pressed alone, and adds a row for each '
                 'with mode `"a"` and `newline=""` (Chapter 6). `show_all()` reads the file back.',
            say2='`item_totals()` adds up the amount of each item in a dictionary, as section 6.7 counts; `get()` '
                 'gives 0 for an item not met yet.'),
    3: dict(fname='report_card', file_name='report_card()',
            chart=[(['1'], {}), (['3'], {}), (['9'], {})],
            run=['2', '1', '2', '9', '3', '4'],
            tests=[('Roll 1', ['2', '1', '4'], ['Aarav Total: 268 Per cent: 89.3 Grade: B'], 'Aarav, 268, 89.3, B'),
                   ('Roll 3', ['2', '3', '4'], ['Kabir Total: 206 Per cent: 68.7 Grade: C'], 'Kabir, 206, 68.7, C'),
                   ('Roll 9', ['2', '9', '4'], ['No such roll number'], '`No such roll number`'),
                   ('Choice `1`', ['1', '4'], [LEFT], '`Not written yet`: your Step 3')],
            step1_sql='SELECT Name, English, Maths, CS,\n  English + Maths + CS AS Total\nFROM MARKS WHERE Roll = 1;',
            say1='Step 1 is in MySQL: run `school.sql` (it makes the database `school`, the table and its three rows), '
                 'then try the `SELECT` of one report card at the `mysql>` prompt before any Python is written.',
            say2='`report_card()` sends the same `SELECT` from Python with `%s` for the roll number, takes the row with '
                 '`fetchone()` (`None` when there is none), and works out the total, the percentage and the grade in '
                 'Python.'),
    4: dict(fname='book', file_name='book()',
            chart=[(['2027-01-04', '10:00'], {}), (['2027-01-04', '10:30', 'Meera', '9000000303'], {})],
            run=['3', '2027-01-04', '1', '2027-01-04', '10:15', '1', '2027-01-04', '10:30', 'Meera', '9000000303',
                 '3', '2027-01-04', '4'],
            tests=[('List of 2027-01-04', ['3', '2027-01-04', '4'], ['10:00 Kiran', '10:15 Lata'], 'Kiran, then Lata'),
                   ('List of 2027-01-05', ['3', '2027-01-05', '4'], ['No appointments on 2027-01-05'],
                    '`No appointments on 2027-01-05`'),
                   ('Book 2027-01-04 10:00', ['1', '2027-01-04', '10:00', '4'], ['That slot is taken'],
                    '`That slot is taken`; no row added'),
                   ('Book 2027-01-04 10:30', ['1', '2027-01-04', '10:30', 'Meera', '9000000303', '4'],
                    ['Booked: appointment 3'], '`Booked: appointment 3`; a third row'),
                   ('Choice `2`', ['2', '4'], [LEFT], '`Not written yet`: your Step 3')],
            say1='`day_list()` is one `SELECT ... WHERE ADate = %s ORDER BY Slot`, and a loop over `fetchall()`.',
            say2='`book()` asks MySQL first whether the date and slot are taken; only a free slot is inserted, with '
                 'the next appointment number, and `commit()` keeps it.'),
    5: dict(fname='sale', file_name='sale()',
            chart=[(['J204', '2'], {}), (['j204', '5'], {}), (['X999', '1'], {})],
            run=['2', 'J204', '2', '2', 'K101', '20', '0', '3', '4'],
            tests=[('Add item S110', ['1', 's110', 'Scarf', '8', '3', '0', '4'], ["['S110', 'Scarf', 8, 3]"],
                    'Added; code stored as `S110`'),
                   ('Sale of 2 J204', ['2', 'J204', '2', '0', '4'], ['Sold; 1 left', "['J204', 'Jeans', 1, 4]"],
                    '`Sold; 1 left`'),
                   ('Sale of 20 K101', ['2', 'K101', '20', '4'], ['Only 12 in stock'],
                    '`Only 12 in stock`; nothing changed'),
                   ('Sale of X999', ['2', 'X999', '1', '4'], ['No such item'], '`No such item`'),
                   ('Choice `3`', ['3', '4'], [LEFT], '`Not written yet`: your Step 3')],
            say1='`add_item()` adds a record with `"ab"`; `show_all()` reads the file back to the end. A code typed '
                 'in small letters is kept in capitals.',
            say2='`sale()` is the update of section 6.5: every record into a list, one changed, the list written back '
                 'with `"wb"`. A sale of more than is in stock is refused.'),
    6: dict(fname='play', file_name='play()',
            chart=[(['Ira', 'a', 'the top'], {}), (['Om', 'w', 'The Top '], {})],
            run=['1', 'Ira', 'a', 'the first', '1', 'Om', 'a', 'the top', '2', '3'],
            tests=[('Show the questions', ['0', '3'], ["['Which file mode adds at the end?', 'r', 'w', 'a', 'a']"],
                    'Two lists of five strings'),
                   ('Ira: both right', ['1', 'Ira', 'a', 'the top', '3'], ['Ira scored 2'],
                    '`Ira scored 2`; a row `Ira,2`'),
                   ('Answer ` The Top` (spaces, capitals)', ['1', 'Om', 'w', ' The Top', '3'], ['Om scored 1'],
                    '`Om scored 1`'),
                   ('Choice `2`', ['2', '3'], [LEFT], '`Not written yet`: your Step 3')],
            say1='`questions()` reads `Questions.txt` and splits each line at `|` into a list of five strings: the '
                 'question, three choices and the answer.',
            say2='`play()` asks each question, counts the right answers (spaces and capitals do not matter), and adds '
                 '`[name, score]` to `Scores.csv` with mode `"a"`; the first game makes the file.'),
    7: dict(fname='run_out', file_name='run_out()',
            chart=[(['2027-01-04'], {}), (['2026-12-01'], {})],
            run=['1', 'bp103', 'Zoya', '14', 'student', '2026-12-15', '3', '2027-01-04', '4'],
            tests=[('Issue BP103', ['1', 'BP103', 'Zoya', '14', 'Student', '2027-06-30', '4'], ['Issued BP103'],
                    '`Issued BP103`; a third row'),
                   ('Issue BP101 again', ['1', 'BP101', 'Zoya', '14', 'Student', '2027-06-30', '4'],
                    ['Not issued: Duplicate entry'], '`Not issued:` and MySQL\'s reason'),
                   ('Run out by 2027-01-04', ['3', '2027-01-04', '4'], ['1 passes have run out', 'BP102 Dev'],
                    'BP102 of Dev'),
                   ('Run out by 2026-12-01', ['3', '2026-12-01', '4'], ['0 passes have run out'], '`0 passes`'),
                   ('Choice `2`', ['2', '4'], [LEFT], '`Not written yet`: your Step 3')],
            say1='`issue()` sends an `INSERT` with `%s` and `commit()`s it. A pass number already in the table, or a '
                 'date MySQL cannot read, is refused by MySQL itself: the `except` prints its reason.',
            say2='`run_out()` is one `SELECT ... WHERE ValidTill < %s`: MySQL compares the dates, and `fetchall()` '
                 'gives every pass that has run out.'),
    8: dict(fname='month_totals', file_name='month_totals()',
            chart=[([], {})],
            run=['1', '2026-12-04', 'travel', '90', 'Metro', '3', '2', '4'],
            tests=[('Add an expense', ['1', '2026-12-04', 'travel', '90', 'Metro', '0', '4'],
                    ['Added 90 for Travel', "['2026-12-04', 'Travel', '90', 'Metro']"], 'A row at the end'),
                   ('Amount `ninety`', ['1', '2026-12-04', 'Travel', 'ninety', '90', 'Metro', '4'],
                    ['Type a whole number', 'Added 90 for Travel'], 'Asked again; then added'),
                   ('Month totals', ['3', '4'], ['2026-11 300', '2026-12 180'], '`2026-11 300`, `2026-12 180`'),
                   ('Choice `2`', ['2', '4'], [LEFT], '`Not written yet`: your Step 3')],
            say1='`add_expense()` asks for the amount by `ask_whole()`, so that a word is never written into the file, '
                 'and adds the row with `"a"` and `newline=""`.',
            say2='`month_totals()` takes the month from the date with a slice, `row[0][:7]`, and adds up the amounts '
                 'of each month in a dictionary.'),
    9: dict(fname='due', file_name='due(month)',
            chart=[([], {'month': '2026-12'}), ([], {'month': '2027-11'})],
            run=['1', '4', 'Kabir', 'monthly', '2026-10', '3', '2026-12', '4'],
            tests=[('Add member 4', ['1', '4', 'Kabir', 'monthly', '2026-10', '0', '4'],
                    ["[4, 'Kabir', 'Monthly', '2026-10']"], 'Added; plan stored as `Monthly`'),
                   ('Due in 2026-12', ['3', '2026-12', '4'], ['3 Neha paid till 2026-11', '1 members to pay'],
                    'Neha only'),
                   ('Due in 2027-11', ['3', '2027-11', '4'], ['3 members to pay'], 'All three'),
                   ('Choice `2`', ['2', '4'], [LEFT], '`Not written yet`: your Step 3')],
            say1='`add_member()` adds a record with `"ab"`; `show_all()` reads the file back to the end.',
            say2='`due(month)` reads the records one by one and prints those paid till a month before the one given. '
                 'Strings of the form YYYY-MM compare in the order of the months.'),
    10: dict(fname='free_rooms', file_name='free_rooms(day)',
             chart=[([], {'day': '2027-01-15'}), ([], {'day': '2027-01-16'})],
             run=['2', '2027-01-15', '2', '2027-01-16', '1', '4'],
             tests=[('Free on 2027-01-15', ['2', '2027-01-15', '4'], ['101 Single 1800', '103 Double 2600'],
                     '101 and 103 (102 is booked)'),
                    ('Free on 2027-01-16', ['2', '2027-01-16', '4'], ['102 Double 2600'], 'All three rooms'),
                    ('Choice `3`', ['3', '4'], [LEFT], '`Not written yet`: your Step 3')],
             step1_sql="SELECT ROOM.RoomNo, Kind, Guest\nFROM ROOM, BOOKING\nWHERE ROOM.RoomNo = BOOKING.RoomNo\n"
                       "  AND BDate = '2027-01-15';",
             say1='Step 1 is in MySQL: run `guesthouse.sql` (the database, both tables and their rows), then try the '
                  'equi-join of the booked rooms of a day (Chapter 12) at the `mysql>` prompt.',
             say2='`free_rooms(day)` reads every room, then the rooms booked that day by the same join, and prints the '
                  'rooms that are not in the list of booked ones.'),
    11: dict(fname='undo', file_name='undo(notes, stack)',
             chart=[([], {'notes': ['Buy a kurta for Diwali', 'Return the library book', 'Pay the phone bill'],
                          'stack': [['Buy a kurta for Diwali', 'Return the library book']]}),
                    ([], {'notes': ['Buy a kurta for Diwali'], 'stack': []})],
             run=['4', '1', 'Pay the phone bill', '4', '3', '4', '3', '5'],
             tests=[('Show', ['4', '5'], ['1 Buy a kurta for Diwali', '2 Return the library book'], 'Two notes, numbered'),
                    ('Add a note', ['1', 'Pay the phone bill', '4', '5'], ['3 Pay the phone bill'],
                     'A third note; the file has three lines'),
                    ('Add, then Undo', ['1', 'Pay the phone bill', '3', '4', '5'], ['Undone'],
                     '`Undone`; two notes again, in the file too'),
                    ('Undo at the start', ['3', '5'], ['Nothing to undo'], '`Nothing to undo`'),
                    ('Choice `2`', ['2', '5'], [LEFT], '`Not written yet`: your Step 3')],
             say1='`load()` reads the lines of `Notes.txt` into a list and `save()` writes the list back with `"w"`; '
                  '`show()` prints the notes with their numbers.',
             say2='`add_note()` pushes a copy of the list (`notes[:]`) before it changes anything; `undo()` pops the '
                  'last copy, saves it and gives it back. The stack is Chapter 7\'s list with `append()` and `pop()`.'),
    12: dict(fname='all_bills', file_name='all_bills()',
             chart=[([], {})],
             run=['0', '3', '2', '4'],
             tests=[('Test bill()', ['0', '4'], ['50 units: 150', '100 units: 300', '150 units: 550',
                                                  '250 units: 1150'], '150, 300, 550, 1150'),
                    ('All bills', ['3', '4'], ['A-101 175 units, bill 675', 'A-102 70 units, bill 210',
                                               'B-201 280 units, bill 1360'], 'A-101 675, A-102 210, B-201 1360'),
                    ('Choice `1`', ['1', '4'], [LEFT], '`Not written yet`: your Step 3')],
             say1='`units(row)` is the current reading less the previous; `bill(u)` works out the bill slab by slab. '
                  '`test_bill()` tries `bill()` on the four amounts of the plan before anything else is written.',
             say2='`all_bills()` reads the file, leaves out the header, and prints each house with its units and its '
                  'bill, using both functions of Step 1.'),
}


# ------------------------------------------------------------------ running
def data_of(i):
    """{file name: bytes} of an idea that keeps a file; {} for MySQL."""
    idea = P15.IDEAS[i - 1]
    if idea[3] == 'mysql':
        return {}
    name, content = idea[4]
    if isinstance(content, list):
        b = io.BytesIO()
        for r in content:
            pickle.dump(r, b)
        return {name: b.getvalue()}
    return {name: content.encode('utf-8')}


def setup_sql(i):
    return f'CREATE DATABASE IF NOT EXISTS {DB[i]};\nUSE {DB[i]};\n' + P15.IDEAS[i - 1][4] + '\n'


def tables(i):
    return re.findall(r'CREATE TABLE (\w+)', P15.IDEAS[i - 1][4])


def fresh_db(i):
    kind, out, _ = R.run(f'DROP DATABASE IF EXISTS {DB[i]};\n' + setup_sql(i), None)
    ok(kind == 'output', (i, out))


def dump_db(i):
    got = []
    for tb in tables(i):
        kind, out, _ = R.run(f'SELECT * FROM {tb};', DB[i], False)
        ok(kind == 'output', (i, tb, out))
        got.append((tb, out))
    return got


@contextlib.contextmanager
def folder(files):
    here, d = os.getcwd(), tempfile.mkdtemp()
    for n, b in files.items():
        Path(d, n).write_bytes(b)
    os.chdir(d)
    try:
        yield Path(d)
    finally:
        os.chdir(here)
        shutil.rmtree(d, ignore_errors=True)


def left_files(d):
    return {p.name: p.read_bytes() for p in sorted(d.iterdir())}


def run_program(i, typed):
    """(screen lines, state afterwards): the whole start, from the data of the start."""
    src = PROGRAMS[i]
    if i in DB:
        fresh_db(i)
        kind, out = quick(src, typed)
        ok(kind == 'output', (i, typed, out))
        return out, dump_db(i)
    feed, buf = list(typed), io.StringIO()

    def ask(prompt=''):
        v = feed.pop(0)
        buf.write(prompt + v + '\n')
        return v
    with folder(data_of(i)) as d:
        with contextlib.redirect_stdout(buf):
            exec(compile(src, f'idea{i}.py', 'exec'), {'input': ask, '__name__': '__main__'})
        after = left_files(d)
    ok(not feed, (i, 'typed values left', typed))
    return buf.getvalue().rstrip('\n').split('\n'), after


def connect_book(db):
    return C13.M.connect(host=C13.P.S.HOST, port=C13.P.S.PORT, user='root', password='', database=db)


def chart_runs(i, al, kinds):
    """Each test of the chart, by Python and by the chart: the same screen and the same files or tables."""
    sp, first = SPEC[i], None
    for typed, args in sp['chart']:
        outs = []
        for mode in ('python', 'chart'):
            if i in DB:
                fresh_db(i)
            with folder(data_of(i)) as d:
                feed = feeder(list(typed))
                g = {'input': feed, '__name__': 'idea', 'pickled': pickled}
                exec(compile(defs_only(PROGRAMS[i]), f'idea{i}.py', 'exec'), g)
                con = None
                if i in DB:
                    con = g['con'] = connect_book(DB[i])
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    if mode == 'python':
                        r = g[sp['fname']](**copy.deepcopy(args))
                        if r is not None:
                            print(r)
                    else:
                        boxes, _ = walk(al, kinds, copy.deepcopy(args),
                                        {k: v for k, v in g.items() if k != sp['fname']})
                        first = first or boxes
                if con:
                    con.close()
                state = dump_db(i) if i in DB else left_files(d)
                outs.append((buf.getvalue(), state))
                try:
                    feed()
                    ok(False, (i, mode, 'typed values left', typed))
                except IndexError:
                    pass
        ok(outs[0] == outs[1], (i, typed, args, outs[0][0][-300:], outs[1][0][-300:]))
        ok(outs[0][0].strip(), (i, typed, 'the chart test shows nothing'))
    return first


def show_state(i, state):
    """The file or the tables after a run, as the page shows them."""
    if i in DB:
        return [(f'After the run, `SELECT * FROM {tb};` gives:', '\n'.join(out)) for tb, out in state]
    out = []
    for n, b in state.items():
        if n.endswith('.dat'):
            recs, f = [], io.BytesIO(b)
            try:
                while True:
                    recs.append(pickle.load(f))
            except EOFError:
                pass
            out.append((f'`{n}` after the run, one record a line:', '\n'.join(map(repr, recs))))
        else:
            out.append((f'`{n}` after the run:', b.decode('utf-8').rstrip('\n')))
    return out


# ------------------------------------------------------------------ the pages
def page(i, chart_name, w):
    idea, sp = P15.IDEAS[i - 1], SPEC[i]
    name, chapters, user, kind = idea[:4]
    s = slug(name)
    folder_dl = DL / f'{i:02d}-{s}'
    folder_dl.mkdir(parents=True, exist_ok=True)
    prog = f'{s.replace("-", "_")}_start.py'
    (folder_dl / prog).write_text(PROGRAMS[i], encoding='utf-8', newline='\n')
    downloads = [prog]
    if i in DB:
        (folder_dl / f'{DB[i]}.sql').write_text(setup_sql(i), encoding='utf-8', newline='\n')
        downloads.append(f'{DB[i]}.sql')
    else:
        for n, b in data_of(i).items():
            (folder_dl / n).write_bytes(b)
            downloads.append(n)
    rel = f'../../../assets/project/ideas/{i:02d}-{s}/'
    t = [f'# Idea {i}: {name}, a start',
         f'*Chapter 15 · Section 15.3 · Idea {i} of Table 15.3 (for {user}; Chapters {chapters}). Steps 1 and 2 of '
         f'its plan on [Twelve ideas](../twelve-ideas.md#{i}-{s}) are written and run here; every other part is '
         'yours. Every output was made by running the program with Python 3.12' +
         (' and MySQL 8.4' if i in DB else '') + '.*',
         '!!! warning "A start, not a project"\n    This page solves only the first two steps, so that you see how a '
         'project begins. The marks are for your own work (section 15.1): change the idea for a real user you have '
         'met, write every other step yourself, and say in the report (heading 8, Sources) that you started from '
         'this page.',
         '**Downloads.** ' + ', '.join(f'[{n}]({rel}{n}){{ download="{n}" }}' for n in downloads) + '. ' +
         (f'Run `{DB[i]}.sql` in MySQL first (`SOURCE {DB[i]}.sql;` at the `mysql>` prompt, or paste it), and put '
          f'your own password in place of `your_password` in the program.' if i in DB else
          'Put them in one folder and run the program (F5 in IDLE).' +
          (' The `.dat` file is a binary file: open it only from Python.' if kind == 'binary' else ''))]
    t += ['## Step 1', sp['say1']]
    if sp.get('step1_sql'):
        kind_r, out, _ = R.run(sp['step1_sql'], DB[i], False)
        ok(kind_r == 'output', (i, out))
        t += [P15.box(sp['step1_sql'], 'sql').rstrip(), P15.box('\n'.join(out)).rstrip()]
    t += ['## Step 2', sp['say2']]
    t += ['## The start program', 'Steps 1 and 2 in full, with the menu. The choices not written yet say so.',
          P15.box(PROGRAMS[i], 'python').rstrip()]
    screen, state = run_program(i, sp['run'])
    t += ['## A run', 'What was typed is shown after each prompt, as on the screen.', P15.box('\n'.join(screen)).rstrip()]
    for label, text in show_state(i, state):
        t += [label, P15.box(text).rstrip()]
    t += [f'## The flowchart of `{sp["file_name"]}`',
          f'Drawn from the program above, one box for each step, and walked box by box with the tests of the table '
          f'below: it prints what `{sp["fname"]}()` prints and leaves the same ' +
          ('tables.' if i in DB else 'files.') + ' The orange path is the first test.',
          f'![Flowchart of {sp["file_name"]}](../../../assets/images/ch15/{chart_name}){{ width="{w}" }}']
    rows = []
    for k, (what, typed, must, exp) in enumerate(sp['tests'], 1):
        screen, _ = run_program(i, typed)
        text = '\n'.join(screen)
        for m in must:
            ok(m in text, (i, what, m, text[-400:]))
        rows.append(f'| {k} | {what} | `{" · ".join(v if v else "Enter" for v in typed)}` | {exp} | |')
    t += ['## The test table',
          'Rows 1 to {} test the start; each was run on its own from the data of the start. Run them yourself '
          'and fill in the last column; then add a row for each step you write, before you write the next one '
          '(section 15.2).'.format(len(rows)),
          '| | Test | Typed | Expected | Got |\n|---|---|---|---|---|\n' + '\n'.join(rows) + '\n' +
          ''.join(f'| {k} | *Your Step {n}* | | | |\n' for k, n in zip(range(len(rows) + 1, len(rows) + 4), (3, 3, 4)))
          .rstrip()]
    m = re.search(r'elif choice (?:== "(\d)"|in \(([^)]*)\)):\n\s+print\("' + LEFT, PROGRAMS[i])
    nums = [m[1]] if m[1] else re.findall(r'"(\d)"', m[2])
    label = {c.split(' ', 1)[0]: c.split(' ', 1)[1] for c in idea[6].split(' · ')}
    ok(all(n in label for n in nums), (i, 'the choices left', nums))
    left = [f'{n} {label[n]}' for n in nums]
    t += ['## What is left for you',
          f'**The rest of the menu.** The whole menu of the plan is {idea[6]}. Not written yet: ' +
          ' and '.join(f'*{x}*' for x in left) + '.',
          f'**Make it yours.** {idea[9]}',
          ('Then take out the test choice `0` of the menu, write' if '"0"' in PROGRAMS[i] else 'Then write') +
          ' the report under the eight headings of section 15.4, and keep the test table with it.',
          '---',
          '**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer '
          'Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.']
    (D / f'{i:02d}-{s}.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')
    for ln in PROGRAMS[i].split('\n'):
        ok(len(ln) <= 72, (i, 'a line of more than 72 characters', ln))
    return f'{i:02d}-{s}.md'


def main():
    D.mkdir(parents=True, exist_ok=True)
    DL.mkdir(parents=True, exist_ok=True)
    ok(len(PROGRAMS) == 12 == len(SPEC), 'twelve starts')
    names = []
    with Server() as srv:
        srv.fresh()
        for i in range(1, 13):
            src = PROGRAMS[i]
            ok('eval(' not in src and 'id(' not in src.replace('_id(', ''), (i, 'eval or id'))
            ok(P15.IDEAS[i - 1][3] == 'mysql' or i not in DB, (i, 'kind'))
            key = f'c15-idea-{i:02d}'
            b = IdeaB(key, src, SPEC[i]['fname'])
            al = b.build()
            al.check()
            ok(not al.crossings(), (key, 'crossings', al.crossings()))
            first = chart_runs(i, al, b.kinds)
            p, w, h = al.draw(IMG, path=first, dpi=600)
            Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
            width = 420 if w < 5.2 else 560
            names.append(page(i, p.name, width))
            print(i, P15.IDEAS[i - 1][0], p.name, round(w, 2), round(h, 2))
        for i in DB:
            R.run(f'DROP DATABASE IF EXISTS {DB[i]};', None)
    (D / '.pages').write_text('title: "The twelve ideas: a start for each"\nnav:\n' +
                              ''.join(f'    - {n}\n' for n in names), encoding='utf-8', newline='\n')
    print(len(names), 'pages;', CHECKS[0], 'checks;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
