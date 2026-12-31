# Practice slips 11 to 15

*Chapter 14 · Section 14.5 · Twenty practice slips as the lab test sets them: one Python problem (8 marks) and four SQL queries on one or two tables (4 marks). Under each slip, a model answer after a button, with the marks of Table 14.5 of the book set out for it. Every program was run with Python 3.12 on the runs shown, and every query in MySQL 8.4 on the tables shown: each result is what it printed.*

Do a slip in the time the test gives: write the steps first, then the program, and test it with a normal, a boundary and a wrong input; then type the queries in MySQL. Open the answers only after that. *Print slip N* prints the slip alone, without the answers.

## Slip 11: Count by a value in a CSV file

<div class="slip" id="slip-11" markdown>

**Practice slip 11** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** The CSV file `Customers.csv` has a header row CustID, Name, City and one row for each customer. Write a function `city_counts()` that returns a dictionary of each city and the number of its customers. Print the cities in alphabetical order with their counts, and the number of cities.

`Customers.csv` holds:

```text
CustID,Name,City
C101,Alice,Kochi
C102,Bob,Delhi
C103,Carol,Pune
C104,Dave,Kolkata
C105,Alice,Pune
C106,Farhan,Delhi
C107,Gita,Pune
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

1. Show the products whose price is from 600 to 1500.
2. Show each category with the highest, the lowest and the average price.
3. Change the price of P202 to 749, then show that product.
4. Show the number of rows in the cartesian product of PRODUCT with itself.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-11">Print slip 11</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 11: how many customers of Customers.csv live in each city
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
    ```

    Run 1, `Customers.csv` as above:

    ```text
    Delhi 2
    Kochi 1
    Kolkata 1
    Pune 3
    Cities: 4
    ```

    Run 2, only the header row:

    ```text
    Cities: 0
    ```

    Run 3, no `Customers.csv`:

    ```text
    Customers.csv is not there
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | A dictionary as a counter: a new city starts at 1, an old one adds 1; `sorted()` on the keys gives the order asked; a file with only its header gives 0 cities. |
    | Documentation, 20% (1.6 marks) | The docstring says what the dictionary holds; comments on the header and the first customer of a city. |
    | Code quality, 20% (1.6 marks) | The function returns the dictionary, and the caller prints it; one name, `counts`, for one thing. |

??? success "Model answer: the queries"

    **1.** Show the products whose price is from 600 to 1500.

    ```sql
    SELECT * FROM PRODUCT WHERE Price BETWEEN 600 AND 1500;
    ```

    ```text
    +-------+-----------------+----------+------+-------+
    | PCode | PName           | Category | Size | Price |
    +-------+-----------------+----------+------+-------+
    | P202  | Printed T-shirt | T-shirt  | L    |   699 |
    | P203  | Polo T-shirt    | T-shirt  | XL   |   899 |
    | P204  | Slim Jeans      | Jeans    | M    |  1499 |
    +-------+-----------------+----------+------+-------+
    ```

    **2.** Show each category with the highest, the lowest and the average price.

    ```sql
    SELECT Category, MAX(Price), MIN(Price), AVG(Price) FROM PRODUCT
    GROUP BY Category;
    ```

    ```text
    +----------+------------+------------+------------+
    | Category | MAX(Price) | MIN(Price) | AVG(Price) |
    +----------+------------+------------+------------+
    | T-shirt  |        899 |        499 |   699.0000 |
    | Jeans    |       1799 |       1499 |  1649.0000 |
    | Jacket   |       2499 |       2499 |  2499.0000 |
    +----------+------------+------------+------------+
    ```

    **3.** Change the price of P202 to 749, then show that product.

    ```sql
    UPDATE PRODUCT SET Price = 749 WHERE PCode = 'P202';
    SELECT * FROM PRODUCT WHERE PCode = 'P202';
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    +-------+-----------------+----------+------+-------+
    | PCode | PName           | Category | Size | Price |
    +-------+-----------------+----------+------+-------+
    | P202  | Printed T-shirt | T-shirt  | L    |   749 |
    +-------+-----------------+----------+------+-------+
    ```

    **4.** Show the number of rows in the cartesian product of PRODUCT with itself.

    ```sql
    SELECT COUNT(*) FROM PRODUCT A, PRODUCT B;
    ```

    ```text
    +----------+
    | COUNT(*) |
    +----------+
    |       36 |
    +----------+
    ```

    *Each of the 6 rows is paired with each of the 6: 6 x 6 = 36. The aliases A and B name the two copies.*

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 12: Write a changed copy of a CSV file

<div class="slip" id="slip-12" markdown>

**Practice slip 12** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** The CSV file `Prices.csv` has a header row Code, Name, Price. Write a function `raise_prices()` that takes a percent and writes `NewPrices.csv`, the same rows with every price raised by that percent, rounded to a whole number; it returns the number of prices changed. Then show the new file. Refuse a percent less than 0, and an entry that is not a whole number.

`Prices.csv` holds:

```text
Code,Name,Price
K101,Kurta,899
J204,Jeans,1499
T112,T-shirt,499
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

1. Show the title and author of every book, in the alphabetical order of the title.
2. Show each subject with the total number of copies of its books.
3. Add a column Shelf of three characters to BOOK, put C1 in it for the books of Computers, then show the code, the title and the shelf of the books of Computers.
4. Show the members who have been issued the book Python Basics, with the date.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-12">Print slip 12</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 12: NewPrices.csv: every price of Prices.csv raised by a percent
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
    ```

    Run 1, 10 percent:

    ```text
    Raise by what percent? 10
    Prices changed: 3
    ['Code', 'Name', 'Price']
    ['K101', 'Kurta', '989']
    ['J204', 'Jeans', '1649']
    ['T112', 'T-shirt', '549']
    ```

    Run 2, less than 0:

    ```text
    Raise by what percent? -5
    A raise cannot be less than 0
    ```

    Run 3, a word:

    ```text
    Raise by what percent? ten
    Type the percent in digits
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | The header copied once, then every other row with its new price; `int()` on the price read; the new price by `(100 + percent) / 100`; a wrong percent refused before any file is written. |
    | Documentation, 20% (1.6 marks) | A comment on each of the three places the rows are handled; a prompt; a message for each wrong entry. |
    | Code quality, 20% (1.6 marks) | The old file is read and closed before the new one is written; the rows unpacked into names. |

??? success "Model answer: the queries"

    **1.** Show the title and author of every book, in the alphabetical order of the title.

    ```sql
    SELECT Title, Author FROM BOOK ORDER BY Title;
    ```

    ```text
    +--------------------+----------+
    | Title              | Author   |
    +--------------------+----------+
    | Data at Work       | S. Iyer  |
    | Moon Stories       | NULL     |
    | Networks Made Easy | R. Mehta |
    | Python Basics      | R. Mehta |
    | Rivers of India    | P. Das   |
    | Small Wonders      | A. Khan  |
    | The Night Train    | A. Khan  |
    +--------------------+----------+
    ```

    **2.** Show each subject with the total number of copies of its books.

    ```sql
    SELECT Subject, SUM(Copies) FROM BOOK GROUP BY Subject;
    ```

    ```text
    +-----------+-------------+
    | Subject   | SUM(Copies) |
    +-----------+-------------+
    | Computers |           8 |
    | Fiction   |          13 |
    | Geography |           0 |
    +-----------+-------------+
    ```

    **3.** Add a column Shelf of three characters to BOOK, put C1 in it for the books of Computers, then show the code, the title and the shelf of the books of Computers.

    ```sql
    ALTER TABLE BOOK ADD Shelf CHAR(3);
    UPDATE BOOK SET Shelf = 'C1' WHERE Subject = 'Computers';
    SELECT BookID, Title, Shelf FROM BOOK WHERE Subject = 'Computers';
    ```

    ```text
    Query OK, 0 rows affected
    Records: 0  Duplicates: 0  Warnings: 0
    Query OK, 3 rows affected
    Rows matched: 3  Changed: 3  Warnings: 0
    +--------+--------------------+-------+
    | BookID | Title              | Shelf |
    +--------+--------------------+-------+
    |    101 | Python Basics      | C1    |
    |    102 | Data at Work       | C1    |
    |    106 | Networks Made Easy | C1    |
    +--------+--------------------+-------+
    ```

    **4.** Show the members who have been issued the book Python Basics, with the date.

    ```sql
    SELECT Member, IssueDate FROM BOOK, ISSUE
    WHERE BOOK.BookID = ISSUE.BookID AND Title = 'Python Basics';
    ```

    ```text
    +--------+------------+
    | Member | IssueDate  |
    +--------+------------+
    | Ishaan | 2026-11-03 |
    | Kabir  | 2026-11-12 |
    +--------+------------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 13: A stack from a list of records

<div class="slip" id="slip-13" markdown>

**Practice slip 13** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** A list `customers` holds `[name, city, points]` for each customer. Write a function `push_gold()` that pushes onto a stack `gold` the name of every customer with more than 300 points, and a function `pop_gold()` that pops and displays the names one by one and then displays Stack empty.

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

1. Show the name and roll number of the students who are in no club.
2. Show each section with the highest marks in it.
3. Show the students whose name has exactly four letters.
4. Show each club name with the number of its students.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-13">Print slip 13</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 13: push the names of the customers with more than 300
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
    ```

    Run 1, the list as above: Dave has exactly 300:

    ```text
    Stack: ['Alice', 'Carol', 'Esha']
    Esha
    Carol
    Alice
    Stack empty
    ```

    Run 2, an empty list of customers:

    ```text
    Stack: []
    Stack empty
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | `> 300`, so Dave with 300 is not pushed; the names come out in the opposite order (the last pushed first); `len(gold) > 0` before every `pop()`, so an empty stack never gives an `IndexError`. |
    | Documentation, 20% (1.6 marks) | Comments name the two stack operations; a docstring for each function. |
    | Code quality, 20% (1.6 marks) | The two functions of the question, with the names it gives; the stack is one list, `gold`. |

??? success "Model answer: the queries"

    **1.** Show the name and roll number of the students who are in no club.

    ```sql
    SELECT Roll, Name FROM STUDENT WHERE ClubID IS NULL;
    ```

    ```text
    +------+-------+
    | Roll | Name  |
    +------+-------+
    |    5 | Rohan |
    +------+-------+
    ```

    **2.** Show each section with the highest marks in it.

    ```sql
    SELECT Section, MAX(Marks) FROM STUDENT GROUP BY Section;
    ```

    ```text
    +---------+------------+
    | Section | MAX(Marks) |
    +---------+------------+
    | A       |         91 |
    | B       |         83 |
    | C       |         88 |
    +---------+------------+
    ```

    **3.** Show the students whose name has exactly four letters.

    ```sql
    SELECT * FROM STUDENT WHERE Name LIKE '____';
    ```

    ```text
    +------+------+---------+----------+-------+-------+--------+
    | Roll | Name | Section | Stream   | Marks | City  | ClubID |
    +------+------+---------+----------+-------+-------+--------+
    |    2 | Diya | B       | Commerce |    78 | Pune  | C2     |
    |    6 | Sara | A       | Science  |  NULL | Kochi | C1     |
    +------+------+---------+----------+-------+-------+--------+
    ```

    **4.** Show each club name with the number of its students.

    ```sql
    SELECT ClubName, COUNT(*) FROM STUDENT, CLUB
    WHERE STUDENT.ClubID = CLUB.ClubID
    GROUP BY ClubName;
    ```

    ```text
    +----------+----------+
    | ClubName | COUNT(*) |
    +----------+----------+
    | Coding   |        3 |
    | Music    |        2 |
    | Robotics |        1 |
    | Drama    |        1 |
    +----------+----------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 14: A stack of words

<div class="slip" id="slip-14" markdown>

**Practice slip 14** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** Write a function `push_vowel_words()` that takes a sentence and a stack and pushes every word of the sentence that starts with a vowel. Write a function `pop_all()` that pops and displays the words on one line; if there are none, it says so. Read the sentence from the user.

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

1. Show the name, age and charges of the patients younger than 13.
2. Show each doctor's name with the total charges of the doctor's patients.
3. Raise the fee of every doctor of Cardiology by 10%, then show the table DOCTOR.
4. Show the departments of the doctors, each once.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-14">Print slip 14</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 14: push the words of a sentence that start with a vowel,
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
    ```

    Run 1, a sentence:

    ```text
    Sentence: An offer on every item ends in an hour
    an in ends item every on offer An 
    ```

    Run 2, no word with a vowel first:

    ```text
    Sentence: Shop now
    No word starts with a vowel
    ```

    Run 3, an empty sentence:

    ```text
    Sentence: 
    No word starts with a vowel
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | `word[0].lower()` so that An is found too; `split()` gives no word for an empty sentence, so `word[0]` is never tried on `""`; the stack tested before the first `pop()`. |
    | Documentation, 20% (1.6 marks) | The comment at the top says why the words come out reversed; a docstring for each function. |
    | Code quality, 20% (1.6 marks) | The stack passed as a parameter, so the functions work on any list; `return` ends `pop_all()` early. |

??? success "Model answer: the queries"

    **1.** Show the name, age and charges of the patients younger than 13.

    ```sql
    SELECT Name, Age, Charges FROM PATIENT WHERE Age < 13;
    ```

    ```text
    +-------+------+---------+
    | Name  | Age  | Charges |
    +-------+------+---------+
    | Neel  |    9 |    4200 |
    | Sneha |   12 |    3600 |
    +-------+------+---------+
    ```

    **2.** Show each doctor's name with the total charges of the doctor's patients.

    ```sql
    SELECT D.Name, SUM(Charges) FROM DOCTOR D, PATIENT P
    WHERE D.DocID = P.DocID GROUP BY D.Name;
    ```

    ```text
    +--------------+--------------+
    | Name         | SUM(Charges) |
    +--------------+--------------+
    | Dr Anand     |        27400 |
    | Dr Dutta     |        18500 |
    | Dr Fernandes |         7800 |
    | Dr Chopra    |         NULL |
    | Dr Bhatt     |         9800 |
    +--------------+--------------+
    ```

    **3.** Raise the fee of every doctor of Cardiology by 10%, then show the table DOCTOR.

    ```sql
    UPDATE DOCTOR SET Fee = Fee * 1.1 WHERE Dept = 'Cardiology';
    SELECT * FROM DOCTOR;
    ```

    ```text
    Query OK, 2 rows affected
    Rows matched: 2  Changed: 2  Warnings: 0
    +-------+--------------+--------------+------+
    | DocID | Name         | Dept         | Fee  |
    +-------+--------------+--------------+------+
    | D01   | Dr Anand     | Cardiology   |  880 |
    | D02   | Dr Bhatt     | Orthopaedics |  600 |
    | D03   | Dr Chopra    | ENT          |  500 |
    | D04   | Dr Dutta     | Cardiology   |  990 |
    | D05   | Dr Fernandes | Paediatrics  |  550 |
    +-------+--------------+--------------+------+
    ```

    *Fee is an INT column, so 880.0 and 990.0 are kept as 880 and 990.*

    **4.** Show the departments of the doctors, each once.

    ```sql
    SELECT DISTINCT Dept FROM DOCTOR;
    ```

    ```text
    +--------------+
    | Dept         |
    +--------------+
    | Cardiology   |
    | Orthopaedics |
    | ENT          |
    | Paediatrics  |
    +--------------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 15: A stack for undo

<div class="slip" id="slip-15" markdown>

**Practice slip 15** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** A shopping cart keeps the items added on a stack, so that undo takes away the last one. Write a program that reads commands until stop: add followed by an item pushes it; undo pops the last item (or says there is nothing to undo); show displays the cart. Any other command is refused. At the end display the number of items.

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

1. Show the routes, the longest first.
2. Show each kind of pass with the number of passes of it.
3. The pass BP103 is renewed: change its date to 31 December 2027, then show it.
4. Show the passes of route 21 whose amount is more than 400.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-15">Print slip 15</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 15: a cart with undo: each item added is pushed on a stack,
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
    ```

    Run 1, three items and one undo:

    ```text
    add <item>, undo, show or stop: add Kurta
    Added Kurta
    add <item>, undo, show or stop: add Jeans
    Added Jeans
    add <item>, undo, show or stop: add Cap
    Added Cap
    add <item>, undo, show or stop: undo
    Removed Cap
    add <item>, undo, show or stop: show
    Cart: ['Kurta', 'Jeans']
    add <item>, undo, show or stop: stop
    Items in the cart: 2
    ```

    Run 2, undo on an empty cart:

    ```text
    add <item>, undo, show or stop: undo
    Nothing to undo
    add <item>, undo, show or stop: stop
    Items in the cart: 0
    ```

    Run 3, a command that is not there:

    ```text
    add <item>, undo, show or stop: buy Kurta
    Type add <item>, undo, show or stop
    add <item>, undo, show or stop: stop
    Items in the cart: 0
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | A stack, because undo must take away the last item first; the empty cart tested before `pop()`; the item taken from the command by slicing after `"add "`. |
    | Documentation, 20% (1.6 marks) | The prompt lists the commands; a message for a wrong one; a docstring for each function. |
    | Code quality, 20% (1.6 marks) | One loop that reads every command, with `elif`; the two operations of the stack in their own functions. |

??? success "Model answer: the queries"

    **1.** Show the routes, the longest first.

    ```sql
    SELECT * FROM ROUTE ORDER BY KM DESC;
    ```

    ```text
    +---------+-----------------+-------------+------+
    | RouteNo | FromStop        | ToStop      | KM   |
    +---------+-----------------+-------------+------+
    |      27 | Airport         | City Centre |   31 |
    |      21 | Old Market      | Tech Park   |   22 |
    |      11 | Sector 12       | City Centre |   14 |
    |      14 | Railway Station | University  |    9 |
    +---------+-----------------+-------------+------+
    ```

    **2.** Show each kind of pass with the number of passes of it.

    ```sql
    SELECT Kind, COUNT(*) FROM PASS GROUP BY Kind;
    ```

    ```text
    +---------+----------+
    | Kind    | COUNT(*) |
    +---------+----------+
    | Student |        2 |
    | General |        3 |
    | Senior  |        2 |
    +---------+----------+
    ```

    **3.** The pass BP103 is renewed: change its date to 31 December 2027, then show it.

    ```sql
    UPDATE PASS SET ValidTill = '2027-12-31' WHERE PassNo = 'BP103';
    SELECT * FROM PASS WHERE PassNo = 'BP103';
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    +--------+-------+--------+---------+--------+------------+
    | PassNo | Name  | Kind   | RouteNo | Amount | ValidTill  |
    +--------+-------+--------+---------+--------+------------+
    | BP103  | Farah | Senior |      11 |    250 | 2027-12-31 |
    +--------+-------+--------+---------+--------+------------+
    ```

    **4.** Show the passes of route 21 whose amount is more than 400.

    ```sql
    SELECT * FROM PASS WHERE RouteNo = 21 AND Amount > 400;
    ```

    ```text
    +--------+------+---------+---------+--------+------------+
    | PassNo | Name | Kind    | RouteNo | Amount | ValidTill  |
    +--------+------+---------+---------+--------+------------+
    | BP102  | Dev  | General |      21 |   1200 | 2027-01-31 |
    | BP105  | Hina | Student |      21 |    450 | 2027-03-31 |
    +--------+------+---------+---------+--------+------------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.
