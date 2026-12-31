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
