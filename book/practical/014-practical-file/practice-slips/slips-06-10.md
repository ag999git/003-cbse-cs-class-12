# Practice slips 6 to 10

*Chapter 14 · Section 14.5 · Twenty practice slips as the lab test sets them: one Python problem (8 marks) and four SQL queries on one or two tables (4 marks). Under each slip, a model answer after a button, with the marks of Table 14.5 of the book set out for it. Every program was run with Python 3.12 on the runs shown, and every query in MySQL 8.4 on the tables shown: each result is what it printed.*

Do a slip in the time the test gives: write the steps first, then the program, and test it with a normal, a boundary and a wrong input; then type the queries in MySQL. Open the answers only after that. *Print slip N* prints the slip alone, without the answers.

## Slip 6: Remove a record from a binary file

<div class="slip" id="slip-06" markdown>

**Practice slip 6** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** The binary file `Books.dat` holds a list `[number, title, price]` for each book. Write a function `remove_book()` that takes a book number and writes the file again without that book; it returns `True` if the book was there. Read the number from the user, say what happened, and show the file.

`Books.dat` holds these records. Make it first with these lines:

```python
import pickle
with open("Books.dat", "wb") as f:
    for rec in [[11, 'Python Basics', 450],
                [12, 'Data at Work', 620],
                [13, 'The Night Train', 299],
                [14, 'Small Wonders', 350]]:
        pickle.dump(rec, f)
```

**B. The SQL queries (4 marks).** On the store's tables:

**CUSTOMER**

```text
+--------+-------+------------+-------------------+---------+
| CustID | Name  | Phone      | Email             | City    |
+--------+-------+------------+-------------------+---------+
| C101   | Alice | 9000000101 | alice@example.com | Kochi   |
| C102   | Bob   | 9000000102 | NULL              | Delhi   |
| C103   | Carol | 9000000103 | carol@example.com | Pune    |
| C104   | Dave  | 9000000104 | dave@example.com  | Kolkata |
| C105   | Alice | 9000000105 | NULL              | Pune    |
+--------+-------+------------+-------------------+---------+
```

**ORDERS**

```text
+---------+--------+-------+------+------------+
| OrderNo | CustID | PCode | Qty  | ODate      |
+---------+--------+-------+------+------------+
|    5001 | C101   | P201  |    2 | 2026-11-02 |
|    5002 | C103   | P204  |    1 | 2026-11-05 |
|    5003 | C101   | P206  |    1 | 2026-11-05 |
|    5004 | NULL   | P202  |    3 | 2026-11-09 |
|    5005 | C104   | P201  |    1 | 2026-11-14 |
|    5006 | C103   | P203  |    2 | 2026-11-20 |
+---------+--------+-------+------+------------+
```

1. Show the cities of the customers, each city once.
2. Show the orders placed from 5 November 2026 to 15 November 2026.
3. Show the number of orders and the total quantity of the orders placed without an account.
4. Show the name of each customer with the number of each order, by a natural join.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-06">Print slip 6</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 6: remove a book from Books.dat by its number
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
    ```

    Run 1, a book that is there:

    ```text
    Book number to remove: 13
    Removed 13
    [11, 'Python Basics', 450]
    [12, 'Data at Work', 620]
    [14, 'Small Wonders', 350]
    ```

    Run 2, a number that is not there: the file is not written:

    ```text
    Book number to remove: 99
    No book 99
    [11, 'Python Basics', 450]
    [12, 'Data at Work', 620]
    [13, 'The Night Train', 299]
    [14, 'Small Wonders', 350]
    ```

    Run 3, a wrong entry:

    ```text
    Book number to remove: thirteen
    Type the book number in digits
    [11, 'Python Basics', 450]
    [12, 'Data at Work', 620]
    [13, 'The Night Train', 299]
    [14, 'Small Wonders', 350]
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | Every record read into a list first, then the file written again with `"wb"` from the list without that book; for a number not there, the file is not touched; `int()` in a `try`. |
    | Documentation, 20% (1.6 marks) | Docstrings for the two functions; comments on the two places that matter (`EOFError`, `"wb"`); a message for each case. |
    | Code quality, 20% (1.6 marks) | `read_all()` is used twice, to remove and to show; `remove_book()` returns `True` or `False` and the caller prints: one job each. |

??? success "Model answer: the queries"

    **1.** Show the cities of the customers, each city once.

    ```sql
    SELECT DISTINCT City FROM CUSTOMER;
    ```

    ```text
    +---------+
    | City    |
    +---------+
    | Kochi   |
    | Delhi   |
    | Pune    |
    | Kolkata |
    +---------+
    ```

    **2.** Show the orders placed from 5 November 2026 to 15 November 2026.

    ```sql
    SELECT * FROM ORDERS WHERE ODate BETWEEN '2026-11-05' AND '2026-11-15';
    ```

    ```text
    +---------+--------+-------+------+------------+
    | OrderNo | CustID | PCode | Qty  | ODate      |
    +---------+--------+-------+------+------------+
    |    5002 | C103   | P204  |    1 | 2026-11-05 |
    |    5003 | C101   | P206  |    1 | 2026-11-05 |
    |    5004 | NULL   | P202  |    3 | 2026-11-09 |
    |    5005 | C104   | P201  |    1 | 2026-11-14 |
    +---------+--------+-------+------+------------+
    ```

    **3.** Show the number of orders and the total quantity of the orders placed without an account.

    ```sql
    SELECT COUNT(*), SUM(Qty) FROM ORDERS WHERE CustID IS NULL;
    ```

    ```text
    +----------+----------+
    | COUNT(*) | SUM(Qty) |
    +----------+----------+
    |        1 |        3 |
    +----------+----------+
    ```

    **4.** Show the name of each customer with the number of each order, by a natural join.

    ```sql
    SELECT Name, OrderNo FROM CUSTOMER NATURAL JOIN ORDERS;
    ```

    ```text
    +-------+---------+
    | Name  | OrderNo |
    +-------+---------+
    | Alice |    5001 |
    | Alice |    5003 |
    | Carol |    5002 |
    | Carol |    5006 |
    | Dave  |    5005 |
    +-------+---------+
    ```

    *The two tables have one column of the same name, CustID, so the join is on it. Order 5004 was placed without an account: its CustID is NULL, it matches no customer, and it is not shown.*

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 7: Copy some records to another binary file

<div class="slip" id="slip-07" markdown>

**Practice slip 7** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** The binary file `Stock.dat` holds a dictionary `{"code": ..., "name": ..., "qty": ...}` for each item of the store. Write a function `make_reorder()` that copies every item with fewer than 5 in stock to a new binary file `Reorder.dat`, and returns how many it copied. Then show `Reorder.dat`.

`Stock.dat` holds these records. Make it first with these lines:

```python
import pickle
with open("Stock.dat", "wb") as f:
    for rec in [{'code': 'K101', 'name': 'Kurta', 'qty': 12},
                {'code': 'J204', 'name': 'Jeans', 'qty': 3},
                {'code': 'C330', 'name': 'Cap', 'qty': 0},
                {'code': 'S410', 'name': 'Saree', 'qty': 7},
                {'code': 'B520', 'name': 'Belt', 'qty': 4}]:
        pickle.dump(rec, f)
```

**B. The SQL queries (4 marks).** On the library:

**BOOK**

```text
+--------+--------------------+----------+-----------+-------+--------+
| BookID | Title              | Author   | Subject   | Price | Copies |
+--------+--------------------+----------+-----------+-------+--------+
|    101 | Python Basics      | R. Mehta | Computers |   450 |      5 |
|    102 | Data at Work       | S. Iyer  | Computers |   620 |      2 |
|    103 | The Night Train    | A. Khan  | Fiction   |   299 |      4 |
|    104 | Rivers of India    | P. Das   | Geography |   380 |      0 |
|    105 | Small Wonders      | A. Khan  | Fiction   |   350 |      3 |
|    106 | Networks Made Easy | R. Mehta | Computers |   540 |      1 |
|    107 | Moon Stories       | NULL     | Fiction   |   199 |      6 |
+--------+--------------------+----------+-----------+-------+--------+
```

**ISSUE**

```text
+---------+--------+--------+------------+------------+
| IssueNo | BookID | Member | IssueDate  | ReturnDate |
+---------+--------+--------+------------+------------+
|       1 |    101 | Ishaan | 2026-11-03 | 2026-11-10 |
|       2 |    103 | Meher  | 2026-11-04 | NULL       |
|       3 |    101 | Kabir  | 2026-11-12 | NULL       |
|       4 |    105 | Ishaan | 2026-11-15 | 2026-11-22 |
|       5 |    106 | Tara   | 2026-11-18 | NULL       |
+---------+--------+--------+------------+------------+
```

1. Show the books written by A. Khan or R. Mehta.
2. Show the title of the books whose author is not known.
3. Delete the books that have no copies left, then show the table BOOK.
4. Show the title of each book issued more than once, with the number of times.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-07">Print slip 7</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 7: copy the items with fewer than 5 in stock to Reorder.dat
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
    ```

    Run 1, `Stock.dat` as above:

    ```text
    Items to reorder: 3
    J204 Jeans 3
    C330 Cap 0
    B520 Belt 4
    ```

    Run 2, every item with 5 or more:

    ```text
    Items to reorder: 0
    ```

    Run 3, no `Stock.dat`:

    ```text
    Stock.dat is not there
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | One record at a time from one file to the other; `< 5`, so 5 itself is not copied (the boundary of run 2); a missing file a message before `Reorder.dat` is made. |
    | Documentation, 20% (1.6 marks) | The comments say what a record is and where the loop ends; the count printed with its label. |
    | Code quality, 20% (1.6 marks) | Two functions; the values of a record by their keys, not by places; the two files closed by `with`. |

??? success "Model answer: the queries"

    **1.** Show the books written by A. Khan or R. Mehta.

    ```sql
    SELECT * FROM BOOK WHERE Author IN ('A. Khan', 'R. Mehta');
    ```

    ```text
    +--------+--------------------+----------+-----------+-------+--------+
    | BookID | Title              | Author   | Subject   | Price | Copies |
    +--------+--------------------+----------+-----------+-------+--------+
    |    101 | Python Basics      | R. Mehta | Computers |   450 |      5 |
    |    103 | The Night Train    | A. Khan  | Fiction   |   299 |      4 |
    |    105 | Small Wonders      | A. Khan  | Fiction   |   350 |      3 |
    |    106 | Networks Made Easy | R. Mehta | Computers |   540 |      1 |
    +--------+--------------------+----------+-----------+-------+--------+
    ```

    **2.** Show the title of the books whose author is not known.

    ```sql
    SELECT Title FROM BOOK WHERE Author IS NULL;
    ```

    ```text
    +--------------+
    | Title        |
    +--------------+
    | Moon Stories |
    +--------------+
    ```

    **3.** Delete the books that have no copies left, then show the table BOOK.

    ```sql
    DELETE FROM BOOK WHERE Copies = 0;
    SELECT * FROM BOOK;
    ```

    ```text
    Query OK, 1 row affected
    +--------+--------------------+----------+-----------+-------+--------+
    | BookID | Title              | Author   | Subject   | Price | Copies |
    +--------+--------------------+----------+-----------+-------+--------+
    |    101 | Python Basics      | R. Mehta | Computers |   450 |      5 |
    |    102 | Data at Work       | S. Iyer  | Computers |   620 |      2 |
    |    103 | The Night Train    | A. Khan  | Fiction   |   299 |      4 |
    |    105 | Small Wonders      | A. Khan  | Fiction   |   350 |      3 |
    |    106 | Networks Made Easy | R. Mehta | Computers |   540 |      1 |
    |    107 | Moon Stories       | NULL     | Fiction   |   199 |      6 |
    +--------+--------------------+----------+-----------+-------+--------+
    ```

    **4.** Show the title of each book issued more than once, with the number of times.

    ```sql
    SELECT Title, COUNT(*) FROM BOOK, ISSUE
    WHERE BOOK.BookID = ISSUE.BookID
    GROUP BY Title HAVING COUNT(*) > 1;
    ```

    ```text
    +---------------+----------+
    | Title         | COUNT(*) |
    +---------------+----------+
    | Python Basics |        2 |
    +---------------+----------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 8: Search a binary file by a part of a name

<div class="slip" id="slip-08" markdown>

**Practice slip 8** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** The binary file `Members.dat` holds a list `[id, name, phone]` for each member of the store's club. Write a function `search()` that takes a part of a name and displays every member whose name has it, in small or capital letters, and returns how many were found. Read the part from the user; an empty entry is refused.

`Members.dat` holds these records. Make it first with these lines:

```python
import pickle
with open("Members.dat", "wb") as f:
    for rec in [[1, 'Riya Sharma', '9000000201'],
                [2, 'Arjun Rao', '9000000202'],
                [3, 'Riyaan Khan', '9000000203'],
                [4, 'Neha Sharma', '9000000204']]:
        pickle.dump(rec, f)
```

**B. The SQL queries (4 marks).** On the school:

**STUDENT**

```text
+------+--------+---------+------------+-------+--------+--------+
| Roll | Name   | Section | Stream     | Marks | City   | ClubID |
+------+--------+---------+------------+-------+--------+--------+
|    1 | Aarav  | A       | Science    |    91 | Delhi  | C1     |
|    2 | Diya   | B       | Commerce   |    78 | Pune   | C2     |
|    3 | Kabir  | A       | Science    |    64 | Delhi  | C3     |
|    4 | Meher  | C       | Humanities |    88 | Jaipur | C4     |
|    5 | Rohan  | B       | Commerce   |    55 | Pune   | NULL   |
|    6 | Sara   | A       | Science    |  NULL | Kochi  | C1     |
|    7 | Tanvi  | C       | Humanities |    72 | Delhi  | C2     |
|    8 | Vivaan | B       | Science    |    83 | Jaipur | C1     |
+------+--------+---------+------------+-------+--------+--------+
```

**CLUB**

```text
+--------+----------+---------+
| ClubID | ClubName | Teacher |
+--------+----------+---------+
| C1     | Coding   | Ms Rao  |
| C2     | Music    | Mr Paul |
| C3     | Robotics | Ms Sen  |
| C4     | Drama    | Mr Bose |
+--------+----------+---------+
```

1. Show the students of section A in the order of their names.
2. Show each city with the number of its students.
3. Sara (roll 6) has taken the test: change her marks to 69, then show her row.
4. Show the name of each student with the name of the club, by a natural join.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-08">Print slip 8</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 8: search Members.dat for a name, or a part of one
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
    ```

    Run 1, a part of two names:

    ```text
    Name to search: riya
    1 Riya Sharma 9000000201
    3 Riyaan Khan 9000000203
    2 found
    ```

    Run 2, a name that is not there:

    ```text
    Name to search: Zoya
    No member has Zoya in the name
    ```

    Run 3, Enter at once:

    ```text
    Name to search: 
    Type at least one letter
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | `in` on two strings finds a part anywhere in the name; `lower()` on both; the empty entry refused, because `""` is in every string and would show every member. |
    | Documentation, 20% (1.6 marks) | The comment on the empty entry says why it is refused; a message for no match. |
    | Code quality, 20% (1.6 marks) | The function returns the count and the caller chooses the message; `strip()` so that spaces alone count as empty. |

??? success "Model answer: the queries"

    **1.** Show the students of section A in the order of their names.

    ```sql
    SELECT * FROM STUDENT WHERE Section = 'A' ORDER BY Name;
    ```

    ```text
    +------+-------+---------+---------+-------+-------+--------+
    | Roll | Name  | Section | Stream  | Marks | City  | ClubID |
    +------+-------+---------+---------+-------+-------+--------+
    |    1 | Aarav | A       | Science |    91 | Delhi | C1     |
    |    3 | Kabir | A       | Science |    64 | Delhi | C3     |
    |    6 | Sara  | A       | Science |  NULL | Kochi | C1     |
    +------+-------+---------+---------+-------+-------+--------+
    ```

    **2.** Show each city with the number of its students.

    ```sql
    SELECT City, COUNT(*) FROM STUDENT GROUP BY City;
    ```

    ```text
    +--------+----------+
    | City   | COUNT(*) |
    +--------+----------+
    | Delhi  |        3 |
    | Pune   |        2 |
    | Jaipur |        2 |
    | Kochi  |        1 |
    +--------+----------+
    ```

    **3.** Sara (roll 6) has taken the test: change her marks to 69, then show her row.

    ```sql
    UPDATE STUDENT SET Marks = 69 WHERE Roll = 6;
    SELECT * FROM STUDENT WHERE Roll = 6;
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    +------+------+---------+---------+-------+-------+--------+
    | Roll | Name | Section | Stream  | Marks | City  | ClubID |
    +------+------+---------+---------+-------+-------+--------+
    |    6 | Sara | A       | Science |    69 | Kochi | C1     |
    +------+------+---------+---------+-------+-------+--------+
    ```

    **4.** Show the name of each student with the name of the club, by a natural join.

    ```sql
    SELECT Name, ClubName FROM STUDENT NATURAL JOIN CLUB;
    ```

    ```text
    +--------+----------+
    | Name   | ClubName |
    +--------+----------+
    | Aarav  | Coding   |
    | Diya   | Music    |
    | Kabir  | Robotics |
    | Meher  | Drama    |
    | Sara   | Coding   |
    | Tanvi  | Music    |
    | Vivaan | Coding   |
    +--------+----------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 9: Write a CSV file, then read it

<div class="slip" id="slip-09" markdown>

**Practice slip 9** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** Write a program that asks how many students there are, then the name and marks of each, and writes them to `Marks.csv` with a header row Roll, Name, Marks (the roll numbers 1, 2, 3 ...). Marks must be whole numbers from 0 to 100: ask again for any other entry. Then read the file back and show the topper and the average.

**B. The SQL queries (4 marks).** On the hospital:

**DOCTOR**

```text
+-------+--------------+--------------+------+
| DocID | Name         | Dept         | Fee  |
+-------+--------------+--------------+------+
| D01   | Dr Anand     | Cardiology   |  800 |
| D02   | Dr Bhatt     | Orthopaedics |  600 |
| D03   | Dr Chopra    | ENT          |  500 |
| D04   | Dr Dutta     | Cardiology   |  900 |
| D05   | Dr Fernandes | Paediatrics  |  550 |
+-------+--------------+--------------+------+
```

**PATIENT**

```text
+-----+-------+------+--------+-------+------------+---------+
| PID | Name  | Age  | Gender | DocID | AdmitDate  | Charges |
+-----+-------+------+--------+-------+------------+---------+
|   1 | Kiran |   54 | M      | D01   | 2026-10-02 |   12000 |
|   2 | Lata  |   67 | F      | D04   | 2026-10-05 |   18500 |
|   3 | Neel  |    9 | M      | D05   | 2026-10-09 |    4200 |
|   4 | Pooja |   31 | F      | D03   | 2026-10-11 |    NULL |
|   5 | Rahul |   45 | M      | D02   | 2026-10-15 |    9800 |
|   6 | Sneha |   12 | F      | D05   | 2026-10-20 |    3600 |
|   7 | Tarun |   72 | M      | D01   | 2026-10-28 |   15400 |
+-----+-------+------+--------+-------+------------+---------+
```

1. Show the doctors of Cardiology whose fee is 850 or more.
2. Show each doctor's ID with the number of patients, only for doctors with more than one patient.
3. Show the name and the date of the patients admitted from 10 to 20 October 2026.
4. Make a table WARD: WardNo, a whole number and the primary key; Name, up to 15 characters, never empty; Beds, a whole number. Then show its structure.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-09">Print slip 9</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 9: write Marks.csv from the marks typed, then read it back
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
    ```

    Run 1, three students:

    ```text
    How many students? 3
    Student 1
      Name: Aarav
      Marks: 91
    Student 2
      Name: Diya
      Marks: 78
    Student 3
      Name: Kabir
      Marks: 64
    Topper: Aarav 91
    Average: 77.7
    ```

    Run 2, two wrong entries of marks:

    ```text
    How many students? 1
    Student 1
      Name: Meher
      Marks: ninety
      Type the marks in digits
      Marks: 120
      Marks are from 0 to 100
      Marks: 88
    Topper: Meher 88
    Average: 88.0
    ```

    Run 3, no students: the file has only its header:

    ```text
    How many students? 0
    No students
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | `newline=""` when the file is written and read; the header written once and skipped by `next()`; `int()` on the marks read back; the topper kept as a whole row; no rows gives a message, not a `ZeroDivisionError`. |
    | Documentation, 20% (1.6 marks) | Prompts say what to type; a docstring for each function; the comment that a CSV gives strings. |
    | Code quality, 20% (1.6 marks) | Three functions, one for each job; `read_marks()` keeps asking, so the file never holds a wrong mark. |

??? success "Model answer: the queries"

    **1.** Show the doctors of Cardiology whose fee is 850 or more.

    ```sql
    SELECT * FROM DOCTOR WHERE Dept = 'Cardiology' AND Fee >= 850;
    ```

    ```text
    +-------+----------+------------+------+
    | DocID | Name     | Dept       | Fee  |
    +-------+----------+------------+------+
    | D04   | Dr Dutta | Cardiology |  900 |
    +-------+----------+------------+------+
    ```

    **2.** Show each doctor's ID with the number of patients, only for doctors with more than one patient.

    ```sql
    SELECT DocID, COUNT(*) FROM PATIENT GROUP BY DocID HAVING COUNT(*) > 1;
    ```

    ```text
    +-------+----------+
    | DocID | COUNT(*) |
    +-------+----------+
    | D01   |        2 |
    | D05   |        2 |
    +-------+----------+
    ```

    **3.** Show the name and the date of the patients admitted from 10 to 20 October 2026.

    ```sql
    SELECT Name, AdmitDate FROM PATIENT
    WHERE AdmitDate BETWEEN '2026-10-10' AND '2026-10-20';
    ```

    ```text
    +-------+------------+
    | Name  | AdmitDate  |
    +-------+------------+
    | Pooja | 2026-10-11 |
    | Rahul | 2026-10-15 |
    | Sneha | 2026-10-20 |
    +-------+------------+
    ```

    **4.** Make a table WARD: WardNo, a whole number and the primary key; Name, up to 15 characters, never empty; Beds, a whole number. Then show its structure.

    ```sql
    CREATE TABLE WARD (WardNo INT PRIMARY KEY,
      Name VARCHAR(15) NOT NULL, Beds INT);
    DESC WARD;
    ```

    ```text
    Query OK, 0 rows affected
    +--------+-------------+------+-----+---------+-------+
    | Field  | Type        | Null | Key | Default | Extra |
    +--------+-------------+------+-----+---------+-------+
    | WardNo | int         | NO   | PRI | NULL    |       |
    | Name   | varchar(15) | NO   |     | NULL    |       |
    | Beds   | int         | YES  |     | NULL    |       |
    +--------+-------------+------+-----+---------+-------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 10: Search a CSV file in a range

<div class="slip" id="slip-10" markdown>

**Practice slip 10** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** The CSV file `Items.csv` has a header row Code, Name, Price and one row for each item. Write a function `in_range()` that displays the items whose price is from a lowest to a highest price, and returns how many. Read the two prices from the user. Refuse a lowest price more than the highest, and an entry that is not a number.

`Items.csv` holds:

```text
Code,Name,Price
K101,Kurta,899
J204,Jeans,1499
T112,T-shirt,499
S310,Sneakers,2299
C330,Cap,249
```

**B. The SQL queries (4 marks).** On the bus pass office:

**ROUTE**

```text
+---------+-----------------+-------------+------+
| RouteNo | FromStop        | ToStop      | KM   |
+---------+-----------------+-------------+------+
|      11 | Sector 12       | City Centre |   14 |
|      14 | Railway Station | University  |    9 |
|      21 | Old Market      | Tech Park   |   22 |
|      27 | Airport         | City Centre |   31 |
+---------+-----------------+-------------+------+
```

**PASS**

```text
+--------+--------+---------+---------+--------+------------+
| PassNo | Name   | Kind    | RouteNo | Amount | ValidTill  |
+--------+--------+---------+---------+--------+------------+
| BP101  | Anya   | Student |      14 |    300 | 2027-03-31 |
| BP102  | Dev    | General |      21 |   1200 | 2027-01-31 |
| BP103  | Farah  | Senior  |      11 |    250 | 2026-12-31 |
| BP104  | Gautam | General |      27 |   1500 | 2027-02-28 |
| BP105  | Hina   | Student |      21 |    450 | 2027-03-31 |
| BP106  | Jay    | General |      11 |    900 | 2027-01-31 |
| BP107  | Kavya  | Senior  |      27 |   NULL | 2027-02-28 |
+--------+--------+---------+---------+--------+------------+
```

1. Show the passes of the holders whose name begins with H or K.
2. Show the passes whose amount is not fixed yet.
3. Show the name and kind of each pass with the two stops of its route.
4. Delete the passes that end on or before 31 December 2026, then show the table PASS.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-10">Print slip 10</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 10: the items of Items.csv whose price is in a range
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
    ```

    Run 1, from 499 to 1499: both ends are in:

    ```text
    Lowest price: 499
    Highest price: 1499
    K101 Kurta 899
    J204 Jeans 1499
    T112 T-shirt 499
    Items: 3
    ```

    Run 2, the two prices the wrong way round:

    ```text
    Lowest price: 1500
    Highest price: 400
    The lowest price cannot be more than the highest
    ```

    Run 3, a word:

    ```text
    Lowest price: five hundred
    Type the prices in digits
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | `<=` at both ends, so 499 and 1499 are in (the boundary of run 1); the header skipped; `int(price)` before comparing, because `"899" < "1499"` is `False` as strings. |
    | Documentation, 20% (1.6 marks) | Prompts for both prices; a message for each wrong entry; the count with its label. |
    | Code quality, 20% (1.6 marks) | The row unpacked into three names that say what they hold; one function that returns the count. |

??? success "Model answer: the queries"

    **1.** Show the passes of the holders whose name begins with H or K.

    ```sql
    SELECT * FROM PASS WHERE Name LIKE 'H%' OR Name LIKE 'K%';
    ```

    ```text
    +--------+-------+---------+---------+--------+------------+
    | PassNo | Name  | Kind    | RouteNo | Amount | ValidTill  |
    +--------+-------+---------+---------+--------+------------+
    | BP105  | Hina  | Student |      21 |    450 | 2027-03-31 |
    | BP107  | Kavya | Senior  |      27 |   NULL | 2027-02-28 |
    +--------+-------+---------+---------+--------+------------+
    ```

    **2.** Show the passes whose amount is not fixed yet.

    ```sql
    SELECT PassNo, Name FROM PASS WHERE Amount IS NULL;
    ```

    ```text
    +--------+-------+
    | PassNo | Name  |
    +--------+-------+
    | BP107  | Kavya |
    +--------+-------+
    ```

    **3.** Show the name and kind of each pass with the two stops of its route.

    ```sql
    SELECT Name, Kind, FromStop, ToStop FROM PASS, ROUTE
    WHERE PASS.RouteNo = ROUTE.RouteNo;
    ```

    ```text
    +--------+---------+-----------------+-------------+
    | Name   | Kind    | FromStop        | ToStop      |
    +--------+---------+-----------------+-------------+
    | Anya   | Student | Railway Station | University  |
    | Dev    | General | Old Market      | Tech Park   |
    | Farah  | Senior  | Sector 12       | City Centre |
    | Gautam | General | Airport         | City Centre |
    | Hina   | Student | Old Market      | Tech Park   |
    | Jay    | General | Sector 12       | City Centre |
    | Kavya  | Senior  | Airport         | City Centre |
    +--------+---------+-----------------+-------------+
    ```

    **4.** Delete the passes that end on or before 31 December 2026, then show the table PASS.

    ```sql
    DELETE FROM PASS WHERE ValidTill <= '2026-12-31';
    SELECT * FROM PASS;
    ```

    ```text
    Query OK, 1 row affected
    +--------+--------+---------+---------+--------+------------+
    | PassNo | Name   | Kind    | RouteNo | Amount | ValidTill  |
    +--------+--------+---------+---------+--------+------------+
    | BP101  | Anya   | Student |      14 |    300 | 2027-03-31 |
    | BP102  | Dev    | General |      21 |   1200 | 2027-01-31 |
    | BP104  | Gautam | General |      27 |   1500 | 2027-02-28 |
    | BP105  | Hina   | Student |      21 |    450 | 2027-03-31 |
    | BP106  | Jay    | General |      11 |    900 | 2027-01-31 |
    | BP107  | Kavya  | Senior  |      27 |   NULL | 2027-02-28 |
    +--------+--------+---------+---------+--------+------------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.
