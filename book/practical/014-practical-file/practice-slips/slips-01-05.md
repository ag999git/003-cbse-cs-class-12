# Practice slips 1 to 5

*Chapter 14 · Section 14.5 · Twenty practice slips as the lab test sets them: one Python problem (8 marks) and four SQL queries on one or two tables (4 marks). Under each slip, a model answer after a button, with the marks of Table 14.5 of the book set out for it. Every program was run with Python 3.12 on the runs shown, and every query in MySQL 8.4 on the tables shown: each result is what it printed.*

Do a slip in the time the test gives: write the steps first, then the program, and test it with a normal, a boundary and a wrong input; then type the queries in MySQL. Open the answers only after that. *Print slip N* prints the slip alone, without the answers.

## Slip 1: Short words of a text file

<div class="slip" id="slip-01" markdown>

**Practice slip 1** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** Write a function `short_words()` that reads the text file `Notice.txt` and displays every word of fewer than four letters, then returns how many there were. The program prints that number. If the file is not there, it says so.

`Notice.txt` holds:

```text
The sale ends on Sunday
Pay by UPI and get a gift
Try it on at the store
```

**B. The SQL queries (4 marks).** On the store's tables:

**PRODUCT**

```text
+-------+-----------------+----------+------+-------+
| PCode | PName           | Category | Size | Price |
+-------+-----------------+----------+------+-------+
| P201  | Plain T-shirt   | T-shirt  | M    |   499 |
| P202  | Printed T-shirt | T-shirt  | L    |   699 |
| P203  | Polo T-shirt    | T-shirt  | XL   |   899 |
| P204  | Slim Jeans      | Jeans    | M    |  1499 |
| P205  | Black Jeans     | Jeans    | L    |  1799 |
| P206  | Rain Jacket     | Jacket   | L    |  2499 |
+-------+-----------------+----------+------+-------+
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

1. Show the code, name and price of the products of size L.
2. Show the name, size and price of the products of the category Jeans, the costliest first.
3. Show each product code with the number of its orders and the total quantity ordered.
4. Show the order number, the name of the product and the quantity of every order.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-01">Print slip 1</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 1: the words of fewer than four letters in Notice.txt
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
    ```

    Run 1, `Notice.txt` as above:

    ```text
    The on Pay by UPI and get a Try it on at the 
    Short words: 13
    ```

    Run 2, an empty `Notice.txt`:

    ```text

    Short words: 0
    ```

    Run 3, no `Notice.txt` at all:

    ```text
    Notice.txt is not there
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | Right for every file: the words of each line by `split()`, `len(word) < 4`, the count returned; an empty file gives 0, and a missing file a message, not a `FileNotFoundError`. |
    | Documentation, 20% (1.6 marks) | A comment says what the program does, and a docstring what the function returns; the output says what the number is. |
    | Code quality, 20% (1.6 marks) | A function with a parameter, so it works for any file; `with` closes the file; names that say what they hold. |

??? success "Model answer: the queries"

    **1.** Show the code, name and price of the products of size L.

    ```sql
    SELECT PCode, PName, Price FROM PRODUCT WHERE Size = 'L';
    ```

    ```text
    +-------+-----------------+-------+
    | PCode | PName           | Price |
    +-------+-----------------+-------+
    | P202  | Printed T-shirt |   699 |
    | P205  | Black Jeans     |  1799 |
    | P206  | Rain Jacket     |  2499 |
    +-------+-----------------+-------+
    ```

    **2.** Show the name, size and price of the products of the category Jeans, the costliest first.

    ```sql
    SELECT PName, Size, Price FROM PRODUCT WHERE Category = 'Jeans'
    ORDER BY Price DESC;
    ```

    ```text
    +-------------+------+-------+
    | PName       | Size | Price |
    +-------------+------+-------+
    | Black Jeans | L    |  1799 |
    | Slim Jeans  | M    |  1499 |
    +-------------+------+-------+
    ```

    **3.** Show each product code with the number of its orders and the total quantity ordered.

    ```sql
    SELECT PCode, COUNT(*), SUM(Qty) FROM ORDERS GROUP BY PCode;
    ```

    ```text
    +-------+----------+----------+
    | PCode | COUNT(*) | SUM(Qty) |
    +-------+----------+----------+
    | P201  |        2 |        3 |
    | P202  |        1 |        3 |
    | P203  |        1 |        2 |
    | P204  |        1 |        1 |
    | P206  |        1 |        1 |
    +-------+----------+----------+
    ```

    **4.** Show the order number, the name of the product and the quantity of every order.

    ```sql
    SELECT OrderNo, PName, Qty FROM ORDERS, PRODUCT
    WHERE ORDERS.PCode = PRODUCT.PCode;
    ```

    ```text
    +---------+-----------------+------+
    | OrderNo | PName           | Qty  |
    +---------+-----------------+------+
    |    5001 | Plain T-shirt   |    2 |
    |    5002 | Slim Jeans      |    1 |
    |    5003 | Rain Jacket     |    1 |
    |    5004 | Printed T-shirt |    3 |
    |    5005 | Plain T-shirt   |    1 |
    |    5006 | Polo T-shirt    |    2 |
    +---------+-----------------+------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 2: Add lines to a text file

<div class="slip" id="slip-02" markdown>

**Practice slip 2** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** Write a function `add_lines()` that asks for lines of feedback, one at a time, until the user presses Enter on an empty line, and adds them at the end of `Feedback.txt`; it returns how many it added. Write a function `show()` that prints every line of the file with its number. The lines already in the file must stay.

`Feedback.txt` holds:

```text
Fast delivery
The kurta fits well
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

1. Show the title and price of the books of Fiction that cost less than 300.
2. Show each subject and the number of its books.
3. Increase the price of every book of Computers by 50, then show the books of Computers.
4. Show the title of each book that is issued and not returned yet, with the member who has it.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-02">Print slip 2</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 2: add feedback lines to Feedback.txt, then show the file
    def add_lines(name):
        """Append the lines typed, until an empty line; return how many."""
        added = 0
        with open(name, "a") as f:          # "a": the old lines stay
            while True:
                line = input("Feedback (Enter to stop): ")
                if line == "":
                    break
                f.write(line + "\n")        # one line of the file
                added = added + 1
        return added

    def show(name):
        """Print every line of the file with its number."""
        number = 0
        with open(name) as f:
            for line in f:
                number = number + 1
                print(number, line.rstrip("\n"))

    n = add_lines("Feedback.txt")
    print("Lines added:", n)
    show("Feedback.txt")
    ```

    Run 1, two new lines:

    ```text
    Feedback (Enter to stop): Easy returns
    Feedback (Enter to stop): Colour as shown
    Feedback (Enter to stop): 
    Lines added: 2
    1 Fast delivery
    2 The kurta fits well
    3 Easy returns
    4 Colour as shown
    ```

    Run 2, no `Feedback.txt` yet: `"a"` makes it:

    ```text
    Feedback (Enter to stop): Good packing
    Feedback (Enter to stop): 
    Lines added: 1
    1 Good packing
    ```

    Run 3, Enter at once:

    ```text
    Feedback (Enter to stop): 
    Lines added: 0
    1 Fast delivery
    2 The kurta fits well
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | Mode `"a"`, so the old lines stay and a missing file is made; the loop stops at an empty line; each line written with `"\n"`; Enter at once adds nothing. |
    | Documentation, 20% (1.6 marks) | The prompt says how to stop; the comment on `"a"` says why that mode; the output numbers the lines. |
    | Code quality, 20% (1.6 marks) | Two functions, one for each task; `rstrip("\n")` so that `print()` does not leave a blank line after each line; clear names. |

??? success "Model answer: the queries"

    **1.** Show the title and price of the books of Fiction that cost less than 300.

    ```sql
    SELECT Title, Price FROM BOOK WHERE Subject = 'Fiction' AND Price < 300;
    ```

    ```text
    +-----------------+-------+
    | Title           | Price |
    +-----------------+-------+
    | The Night Train |   299 |
    | Moon Stories    |   199 |
    +-----------------+-------+
    ```

    **2.** Show each subject and the number of its books.

    ```sql
    SELECT Subject, COUNT(*) FROM BOOK GROUP BY Subject;
    ```

    ```text
    +-----------+----------+
    | Subject   | COUNT(*) |
    +-----------+----------+
    | Computers |        3 |
    | Fiction   |        3 |
    | Geography |        1 |
    +-----------+----------+
    ```

    **3.** Increase the price of every book of Computers by 50, then show the books of Computers.

    ```sql
    UPDATE BOOK SET Price = Price + 50 WHERE Subject = 'Computers';
    SELECT * FROM BOOK WHERE Subject = 'Computers';
    ```

    ```text
    Query OK, 3 rows affected
    Rows matched: 3  Changed: 3  Warnings: 0
    +--------+--------------------+----------+-----------+-------+--------+
    | BookID | Title              | Author   | Subject   | Price | Copies |
    +--------+--------------------+----------+-----------+-------+--------+
    |    101 | Python Basics      | R. Mehta | Computers |   500 |      5 |
    |    102 | Data at Work       | S. Iyer  | Computers |   670 |      2 |
    |    106 | Networks Made Easy | R. Mehta | Computers |   590 |      1 |
    +--------+--------------------+----------+-----------+-------+--------+
    ```

    **4.** Show the title of each book that is issued and not returned yet, with the member who has it.

    ```sql
    SELECT Title, Member FROM BOOK, ISSUE
    WHERE BOOK.BookID = ISSUE.BookID AND ReturnDate IS NULL;
    ```

    ```text
    +--------------------+--------+
    | Title              | Member |
    +--------------------+--------+
    | The Night Train    | Meher  |
    | Python Basics      | Kabir  |
    | Networks Made Easy | Tara   |
    +--------------------+--------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 3: Lines with a digit

<div class="slip" id="slip-03" markdown>

**Practice slip 3** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** Write a function `digit_lines()` that displays every line of the text file `Stock.txt` that has a digit in it, with its line number, and returns how many such lines there are. Write a second function `has_digit()` that returns `True` if a string has a digit, and use it.

`Stock.txt` holds:

```text
Kurta size M arrived
Jeans 32 waist, 12 pieces
Caps sold out
Order 5004 is late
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

1. Show the name and marks of the students of Science whose marks are from 60 to 90.
2. Show each stream with its average marks, only the streams whose average is more than 70.
3. Show the names of the students whose name ends with the letter a.
4. Add a column Phone of ten characters to the table STUDENT, then show its structure.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-03">Print slip 3</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 3: the lines of Stock.txt that have a digit, with their numbers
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
                    print(number, line.rstrip("\n"))
                    count = count + 1
        return count

    try:
        print("Lines with a digit:", digit_lines("Stock.txt"))
    except FileNotFoundError:
        print("Stock.txt is not there")
    ```

    Run 1, `Stock.txt` as above:

    ```text
    2 Jeans 32 waist, 12 pieces
    4 Order 5004 is late
    Lines with a digit: 2
    ```

    Run 2, a file with no digit:

    ```text
    Lines with a digit: 0
    ```

    Run 3, no `Stock.txt`:

    ```text
    Stock.txt is not there
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | The line number counted for every line, not only for the lines printed; `has_digit()` returns at the first digit; no digit gives 0; a missing file a message. |
    | Documentation, 20% (1.6 marks) | A docstring for each function; a comment on the line number; the count printed with its label. |
    | Code quality, 20% (1.6 marks) | Two small functions, each with one job; `has_digit()` returns, so it can be used anywhere; the file closed by `with`. |

??? success "Model answer: the queries"

    **1.** Show the name and marks of the students of Science whose marks are from 60 to 90.

    ```sql
    SELECT Name, Marks FROM STUDENT
    WHERE Stream = 'Science' AND Marks BETWEEN 60 AND 90;
    ```

    ```text
    +--------+-------+
    | Name   | Marks |
    +--------+-------+
    | Kabir  |    64 |
    | Vivaan |    83 |
    +--------+-------+
    ```

    **2.** Show each stream with its average marks, only the streams whose average is more than 70.

    ```sql
    SELECT Stream, AVG(Marks) FROM STUDENT GROUP BY Stream
    HAVING AVG(Marks) > 70;
    ```

    ```text
    +------------+------------+
    | Stream     | AVG(Marks) |
    +------------+------------+
    | Science    |    79.3333 |
    | Humanities |    80.0000 |
    +------------+------------+
    ```

    *Sara's marks are NULL, and `AVG()` leaves a NULL out: Science is (91 + 64 + 83) / 3. Commerce, (78 + 55) / 2 = 66.5, is not shown: `HAVING` tests each group.*

    **3.** Show the names of the students whose name ends with the letter a.

    ```sql
    SELECT Name FROM STUDENT WHERE Name LIKE '%a';
    ```

    ```text
    +------+
    | Name |
    +------+
    | Diya |
    | Sara |
    +------+
    ```

    **4.** Add a column Phone of ten characters to the table STUDENT, then show its structure.

    ```sql
    ALTER TABLE STUDENT ADD Phone CHAR(10);
    DESC STUDENT;
    ```

    ```text
    Query OK, 0 rows affected
    Records: 0  Duplicates: 0  Warnings: 0
    +---------+-------------+------+-----+---------+-------+
    | Field   | Type        | Null | Key | Default | Extra |
    +---------+-------------+------+-----+---------+-------+
    | Roll    | int         | NO   | PRI | NULL    |       |
    | Name    | varchar(10) | NO   |     | NULL    |       |
    | Section | char(1)     | YES  |     | NULL    |       |
    | Stream  | varchar(10) | YES  |     | NULL    |       |
    | Marks   | int         | YES  |     | NULL    |       |
    | City    | varchar(10) | YES  |     | NULL    |       |
    | ClubID  | char(2)     | YES  | MUL | NULL    |       |
    | Phone   | char(10)    | YES  |     | NULL    |       |
    +---------+-------------+------+-----+---------+-------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 4: Split a text file into two

<div class="slip" id="slip-04" markdown>

**Practice slip 4** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** Write a function `split_reviews()` that reads the text file `Reviews.txt` and copies each line that has the word good in it, in small or capital letters, to `Good.txt`, and every other line to `Rest.txt`. It returns the two counts. The program then shows both files.

`Reviews.txt` holds:

```text
Good fit and soft cloth
Delivery was late
The colour is GOOD
Size chart is wrong
Very good price
```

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

1. Show the name and age of the patients older than 60, the oldest first.
2. Show each department with the highest and the lowest fee of its doctors.
3. Show the patients whose charges are not entered yet.
4. Show each patient's name with the name and department of the doctor.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-04">Print slip 4</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 4: the reviews with "good" to Good.txt, the rest to Rest.txt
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
    ```

    Run 1, `Reviews.txt` as above:

    ```text
    Good reviews: 3 Others: 2
    -- Good.txt
    Good fit and soft cloth
    The colour is GOOD
    Very good price
    -- Rest.txt
    Delivery was late
    Size chart is wrong
    ```

    Run 2, an empty `Reviews.txt`:

    ```text
    Good reviews: 0 Others: 0
    -- Good.txt
    -- Rest.txt
    ```

    Run 3, no `Reviews.txt`:

    ```text
    Reviews.txt is not there
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | `line.lower()` so that GOOD and Good are found too; each line goes to one file only; both files are closed before they are read; an empty file gives two empty files; a missing file a message. |
    | Documentation, 20% (1.6 marks) | Comments on the two tests that matter (the small letters, the closing); a label before each file shown. |
    | Code quality, 20% (1.6 marks) | The function returns two values, used together by the caller; a loop over the two names shows both files with the same lines of code. |

??? success "Model answer: the queries"

    **1.** Show the name and age of the patients older than 60, the oldest first.

    ```sql
    SELECT Name, Age FROM PATIENT WHERE Age > 60 ORDER BY Age DESC;
    ```

    ```text
    +-------+------+
    | Name  | Age  |
    +-------+------+
    | Tarun |   72 |
    | Lata  |   67 |
    +-------+------+
    ```

    **2.** Show each department with the highest and the lowest fee of its doctors.

    ```sql
    SELECT Dept, MAX(Fee), MIN(Fee) FROM DOCTOR GROUP BY Dept;
    ```

    ```text
    +--------------+----------+----------+
    | Dept         | MAX(Fee) | MIN(Fee) |
    +--------------+----------+----------+
    | Cardiology   |      900 |      800 |
    | Orthopaedics |      600 |      600 |
    | ENT          |      500 |      500 |
    | Paediatrics  |      550 |      550 |
    +--------------+----------+----------+
    ```

    **3.** Show the patients whose charges are not entered yet.

    ```sql
    SELECT * FROM PATIENT WHERE Charges IS NULL;
    ```

    ```text
    +-----+-------+------+--------+-------+------------+---------+
    | PID | Name  | Age  | Gender | DocID | AdmitDate  | Charges |
    +-----+-------+------+--------+-------+------------+---------+
    |   4 | Pooja |   31 | F      | D03   | 2026-10-11 |    NULL |
    +-----+-------+------+--------+-------+------------+---------+
    ```

    **4.** Show each patient's name with the name and department of the doctor.

    ```sql
    SELECT P.Name, D.Name, Dept FROM PATIENT P, DOCTOR D
    WHERE P.DocID = D.DocID;
    ```

    ```text
    +-------+--------------+--------------+
    | Name  | Name         | Dept         |
    +-------+--------------+--------------+
    | Kiran | Dr Anand     | Cardiology   |
    | Lata  | Dr Dutta     | Cardiology   |
    | Neel  | Dr Fernandes | Paediatrics  |
    | Pooja | Dr Chopra    | ENT          |
    | Rahul | Dr Bhatt     | Orthopaedics |
    | Sneha | Dr Fernandes | Paediatrics  |
    | Tarun | Dr Anand     | Cardiology   |
    +-------+--------------+--------------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 5: Records of one department in a binary file

<div class="slip" id="slip-05" markdown>

**Practice slip 5** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** The binary file `Staff.dat` holds a list `[code, name, department, salary]` for each member of the staff. Write a function `dept_report()` that takes a department, displays the code, name and salary of each member of it, and returns their total salary. The department may be typed in small or capital letters. If no one works there, say so.

`Staff.dat` holds these records. Make it first with these lines:

```python
import pickle
with open("Staff.dat", "wb") as f:
    for rec in [[1, 'Asha', 'Sales', 42000],
                [2, 'Bilal', 'Accounts', 51000],
                [3, 'Chitra', 'Sales', 38000],
                [4, 'Deepak', 'Stores', 30000],
                [5, 'Esha', 'Accounts', 56000]]:
        pickle.dump(rec, f)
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

1. Show the passes of the kind Student or Senior.
2. Show the routes longer than 15 km, with their two stops.
3. Add a pass: BP108, Laila, Student, route 11, 300, valid till 31 March 2027. Then show the passes of route 11.
4. Show each route number with the total amount of its passes.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-05">Print slip 5</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 5: the staff of one department, from Staff.dat, and their total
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
    ```

    Run 1, Sales:

    ```text
    Department: Sales
    1 Asha 42000
    3 Chitra 38000
    Total salary: 80000
    ```

    Run 2, in small letters:

    ```text
    Department: accounts
    2 Bilal 51000
    5 Esha 56000
    Total salary: 107000
    ```

    Run 3, a department with no one:

    ```text
    Department: Garden
    No staff in Garden
    Total salary: 0
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | The reading loop of a binary file: `load()` inside `while True`, stopped by `EOFError`; `lower()` on both sides; `found` gives the message; the total of nobody is 0. |
    | Documentation, 20% (1.6 marks) | The comment on `load()` says what each record holds; the prompt and the label say what is typed and shown. |
    | Code quality, 20% (1.6 marks) | One function that returns the total; `strip()` on the input; the file opened in `"rb"` and closed by `with`. |

??? success "Model answer: the queries"

    **1.** Show the passes of the kind Student or Senior.

    ```sql
    SELECT * FROM PASS WHERE Kind IN ('Student', 'Senior');
    ```

    ```text
    +--------+-------+---------+---------+--------+------------+
    | PassNo | Name  | Kind    | RouteNo | Amount | ValidTill  |
    +--------+-------+---------+---------+--------+------------+
    | BP101  | Anya  | Student |      14 |    300 | 2027-03-31 |
    | BP103  | Farah | Senior  |      11 |    250 | 2026-12-31 |
    | BP105  | Hina  | Student |      21 |    450 | 2027-03-31 |
    | BP107  | Kavya | Senior  |      27 |   NULL | 2027-02-28 |
    +--------+-------+---------+---------+--------+------------+
    ```

    **2.** Show the routes longer than 15 km, with their two stops.

    ```sql
    SELECT RouteNo, FromStop, ToStop FROM ROUTE WHERE KM > 15;
    ```

    ```text
    +---------+------------+-------------+
    | RouteNo | FromStop   | ToStop      |
    +---------+------------+-------------+
    |      21 | Old Market | Tech Park   |
    |      27 | Airport    | City Centre |
    +---------+------------+-------------+
    ```

    **3.** Add a pass: BP108, Laila, Student, route 11, 300, valid till 31 March 2027. Then show the passes of route 11.

    ```sql
    INSERT INTO PASS VALUES
    ('BP108', 'Laila', 'Student', 11, 300, '2027-03-31');
    SELECT * FROM PASS WHERE RouteNo = 11;
    ```

    ```text
    Query OK, 1 row affected
    +--------+-------+---------+---------+--------+------------+
    | PassNo | Name  | Kind    | RouteNo | Amount | ValidTill  |
    +--------+-------+---------+---------+--------+------------+
    | BP103  | Farah | Senior  |      11 |    250 | 2026-12-31 |
    | BP106  | Jay   | General |      11 |    900 | 2027-01-31 |
    | BP108  | Laila | Student |      11 |    300 | 2027-03-31 |
    +--------+-------+---------+---------+--------+------------+
    ```

    **4.** Show each route number with the total amount of its passes.

    ```sql
    SELECT RouteNo, SUM(Amount) FROM PASS GROUP BY RouteNo;
    ```

    ```text
    +---------+-------------+
    | RouteNo | SUM(Amount) |
    +---------+-------------+
    |      11 |        1150 |
    |      14 |         300 |
    |      21 |        1650 |
    |      27 |        1500 |
    +---------+-------------+
    ```

    *`SUM()` leaves out the NULL amount of Kavya's pass, so route 27 is 1500.*

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.
