# Idea 1: Library returns, a start

*Chapter 15 · Section 15.3 · Idea 1 of Table 15.3 (for the school library; Chapters 3, 4, 6). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#1-library-returns) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [library_returns_start.py](../../../assets/project/ideas/01-library-returns/library_returns_start.py){ download="library_returns_start.py" }, [Library.dat](../../../assets/project/ideas/01-library-returns/Library.dat){ download="Library.dat" }. Put them in one folder and run the program (F5 in IDLE). The `.dat` file is a binary file: open it only from Python.

## Step 1

`add_book()` adds a record with `"ab"`; `show_all()` reads the file back to the end, so that you see what Step 1 wrote. `ask_whole()` asks again when a word is typed for a number.

## Step 2

`issue()` is the update of section 6.5: every record into a list, one changed, the whole list written back with `"wb"`. A book already out is not issued again.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
# Library returns: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# Library.dat: one pickled record for each book:
# [book number, title, issued to]; "" when the book is in
import pickle

FILE = "Library.dat"

def ask_whole(prompt):
    """Ask until a whole number is typed, and return it."""
    while True:
        text = input(prompt)
        if text.isdigit():              # only the digits 0 to 9
            return int(text)
        print("Type a whole number, such as 3")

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
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Add a book  2 Issue  3 Return  4 Books in  5 Exit
0 Show every record (a test: take it out at the end)
Choice: 0
[101, 'Python Basics', '']
[102, 'The Night Train', 'Meher']
[103, 'Small Wonders', '']
1 Add a book  2 Issue  3 Return  4 Books in  5 Exit
0 Show every record (a test: take it out at the end)
Choice: 1
Book number: 104
Title: Exam Ready Physics
Added Exam Ready Physics
1 Add a book  2 Issue  3 Return  4 Books in  5 Exit
0 Show every record (a test: take it out at the end)
Choice: 2
Book number: 101
Issued to: Ira
Issued to Ira
1 Add a book  2 Issue  3 Return  4 Books in  5 Exit
0 Show every record (a test: take it out at the end)
Choice: 0
[101, 'Python Basics', 'Ira']
[102, 'The Night Train', 'Meher']
[103, 'Small Wonders', '']
[104, 'Exam Ready Physics', '']
1 Add a book  2 Issue  3 Return  4 Books in  5 Exit
0 Show every record (a test: take it out at the end)
Choice: 3
Not written yet: this part is yours
1 Add a book  2 Issue  3 Return  4 Books in  5 Exit
0 Show every record (a test: take it out at the end)
Choice: 5
```

`Library.dat` after the run, one record a line:

```text
[101, 'Python Basics', 'Ira']
[102, 'The Night Train', 'Meher']
[103, 'Small Wonders', '']
[104, 'Exam Ready Physics', '']
```

## The flowchart of `issue()`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `issue()` prints and leaves the same files. The orange path is the first test.

![Flowchart of issue()](../../../assets/images/ch15/c15-idea-01.png){ width="560" }

## The test table

Rows 1 to 6 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Add book 104 | `1 · 104 · Physics · 0 · 5` | Added; record 4 is `[104, 'Physics', '']` | |
| 2 | Book number `ten` | `1 · ten · 104 · Physics · 5` | Asked again; then added | |
| 3 | Issue 101 to Ira | `2 · 101 · Ira · 0 · 5` | `Issued to Ira`; record 1 changed | |
| 4 | Issue 102 (already out) | `2 · 102 · Om · 5` | `Already issued to Meher`; nothing changed | |
| 5 | Issue 109 | `2 · 109 · Om · 5` | `No such book` | |
| 6 | Choice `3` | `3 · 5` | `Not written yet`: your Step 3 | |
| 7 | *Your Step 3* | | | |
| 8 | *Your Step 3* | | | |
| 9 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Add a book · 2 Issue · 3 Return (with the days late) · 4 Books that are in · 5 Exit. Not written yet: *3 Return (with the days late)* and *4 Books that are in*.

**Make it yours.** The fine for each day late, kept as one constant at the top, so that the librarian can change it.

Then take out the test choice `0` of the menu, write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
