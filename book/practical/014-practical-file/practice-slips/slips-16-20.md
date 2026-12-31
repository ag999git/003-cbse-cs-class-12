# Practice slips 16 to 20

*Chapter 14 · Section 14.5 · Twenty practice slips as the lab test sets them: one Python problem (8 marks) and four SQL queries on one or two tables (4 marks). Under each slip, a model answer after a button, with the marks of Table 14.5 of the book set out for it. Every program was run with Python 3.12 on the runs shown, and every query in MySQL 8.4 on the tables shown: each result is what it printed.*

Do a slip in the time the test gives: write the steps first, then the program, and test it with a normal, a boundary and a wrong input; then type the queries in MySQL. Open the answers only after that. *Print slip N* prints the slip alone, without the answers.

## Slip 16: A function that checks a password

<div class="slip" id="slip-16" markdown>

**Practice slip 16** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** Write a function `missing()` that takes a password and returns a list of what it still needs: 8 characters, a digit, a capital letter (an empty list if it has all three). The program asks for a new password up to three times, says what is missing each time, and stops when the password is strong.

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

1. Show the customers of Pune in the order of their names.
2. Show each customer ID with the total quantity ordered, leaving out the orders without an account.
3. Add a customer: C106, Esha, phone 9000000106, no e-mail ID, Kochi. Then show the customers of Kochi.
4. Show the number of each order with the name and city of the customer.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-16">Print slip 16</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 16: ask for a new password until it is strong, three tries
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
    ```

    Run 1, a weak one, then a strong one:

    ```text
    New password: kurta
    It needs: 8 characters, a digit, a capital letter
    New password: Kurta2026
    Password set
    ```

    Run 2, exactly 8 characters:

    ```text
    New password: Abcdefg1
    Password set
    ```

    Run 3, three weak ones:

    ```text
    New password: abc
    It needs: 8 characters, a digit, a capital letter
    New password: ABCDEFGH
    It needs: a digit
    New password: 12345678
    It needs: a capital letter
    Three tries over: try again later
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | All three tests made, so the user is told everything at once; `< 8`, so 8 characters pass (run 2); the loop stops at a strong password or after three tries. |
    | Documentation, 20% (1.6 marks) | A docstring says what the list holds; the messages name what is missing. |
    | Code quality, 20% (1.6 marks) | The function returns a list and does not print, so it can be tested alone; a flag `done` ends the loop. |

??? success "Model answer: the queries"

    **1.** Show the customers of Pune in the order of their names.

    ```sql
    SELECT * FROM CUSTOMER WHERE City = 'Pune' ORDER BY Name;
    ```

    ```text
    +--------+-------+------------+-------------------+------+
    | CustID | Name  | Phone      | Email             | City |
    +--------+-------+------------+-------------------+------+
    | C105   | Alice | 9000000105 | NULL              | Pune |
    | C103   | Carol | 9000000103 | carol@example.com | Pune |
    +--------+-------+------------+-------------------+------+
    ```

    **2.** Show each customer ID with the total quantity ordered, leaving out the orders without an account.

    ```sql
    SELECT CustID, SUM(Qty) FROM ORDERS WHERE CustID IS NOT NULL
    GROUP BY CustID;
    ```

    ```text
    +--------+----------+
    | CustID | SUM(Qty) |
    +--------+----------+
    | C101   |        3 |
    | C103   |        3 |
    | C104   |        1 |
    +--------+----------+
    ```

    **3.** Add a customer: C106, Esha, phone 9000000106, no e-mail ID, Kochi. Then show the customers of Kochi.

    ```sql
    INSERT INTO CUSTOMER VALUES
    ('C106', 'Esha', '9000000106', NULL, 'Kochi');
    SELECT * FROM CUSTOMER WHERE City = 'Kochi';
    ```

    ```text
    Query OK, 1 row affected
    +--------+-------+------------+-------------------+-------+
    | CustID | Name  | Phone      | Email             | City  |
    +--------+-------+------------+-------------------+-------+
    | C101   | Alice | 9000000101 | alice@example.com | Kochi |
    | C106   | Esha  | 9000000106 | NULL              | Kochi |
    +--------+-------+------------+-------------------+-------+
    ```

    **4.** Show the number of each order with the name and city of the customer.

    ```sql
    SELECT OrderNo, Name, City FROM ORDERS, CUSTOMER
    WHERE ORDERS.CustID = CUSTOMER.CustID;
    ```

    ```text
    +---------+-------+---------+
    | OrderNo | Name  | City    |
    +---------+-------+---------+
    |    5001 | Alice | Kochi   |
    |    5003 | Alice | Kochi   |
    |    5002 | Carol | Pune    |
    |    5006 | Carol | Pune    |
    |    5005 | Dave  | Kolkata |
    +---------+-------+---------+
    ```

    *Five orders, not six: order 5004 has no CustID (NULL), and NULL is equal to nothing.*

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 17: Numbers from a text file, with exceptions

<div class="slip" id="slip-17" markdown>

**Practice slip 17** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** The text file `Readings.txt` holds the temperatures of a cold store, one a line; some lines are blank, and some were typed wrongly. Write a function `read_numbers()` that returns a list of the numbers and the count of the wrong lines (blank lines are not counted). Show the number of readings, their total and average, and the number of lines left out.

`Readings.txt` holds:

```text
42.5
40
forty
38.25

41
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

1. Show the books that cost from 300 to 500, the cheapest first.
2. Show each author of more than one book with the average price of the author's books.
3. Show the issues of the books not returned yet.
4. Delete issue number 4, then show the table ISSUE.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-17">Print slip 17</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 17: total and average the temperatures of Readings.txt;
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
    ```

    Run 1, `Readings.txt` as above:

    ```text
    Readings: 4 Total: 161.75
    Average: 40.44
    Lines left out: 1
    ```

    Run 2, no good line:

    ```text
    No readings
    Lines left out: 2
    ```

    Run 3, no `Readings.txt`:

    ```text
    Readings.txt is not there
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | `float()` in a `try` for each line, so one wrong line does not stop the program; blank lines skipped before the test; no good line gives a message, not a `ZeroDivisionError`. |
    | Documentation, 20% (1.6 marks) | Comments on the blank line and on the wrong line; every number printed with its label. |
    | Code quality, 20% (1.6 marks) | The function returns the list and the count together; `sum()` and `len()` do the arithmetic. |

??? success "Model answer: the queries"

    **1.** Show the books that cost from 300 to 500, the cheapest first.

    ```sql
    SELECT * FROM BOOK WHERE Price BETWEEN 300 AND 500 ORDER BY Price;
    ```

    ```text
    +--------+-----------------+----------+-----------+-------+--------+
    | BookID | Title           | Author   | Subject   | Price | Copies |
    +--------+-----------------+----------+-----------+-------+--------+
    |    105 | Small Wonders   | A. Khan  | Fiction   |   350 |      3 |
    |    104 | Rivers of India | P. Das   | Geography |   380 |      0 |
    |    101 | Python Basics   | R. Mehta | Computers |   450 |      5 |
    +--------+-----------------+----------+-----------+-------+--------+
    ```

    **2.** Show each author of more than one book with the average price of the author's books.

    ```sql
    SELECT Author, AVG(Price) FROM BOOK GROUP BY Author
    HAVING COUNT(*) > 1;
    ```

    ```text
    +----------+------------+
    | Author   | AVG(Price) |
    +----------+------------+
    | R. Mehta |   495.0000 |
    | A. Khan  |   324.5000 |
    +----------+------------+
    ```

    **3.** Show the issues of the books not returned yet.

    ```sql
    SELECT * FROM ISSUE WHERE ReturnDate IS NULL;
    ```

    ```text
    +---------+--------+--------+------------+------------+
    | IssueNo | BookID | Member | IssueDate  | ReturnDate |
    +---------+--------+--------+------------+------------+
    |       2 |    103 | Meher  | 2026-11-04 | NULL       |
    |       3 |    101 | Kabir  | 2026-11-12 | NULL       |
    |       5 |    106 | Tara   | 2026-11-18 | NULL       |
    +---------+--------+--------+------------+------------+
    ```

    **4.** Delete issue number 4, then show the table ISSUE.

    ```sql
    DELETE FROM ISSUE WHERE IssueNo = 4;
    SELECT * FROM ISSUE;
    ```

    ```text
    Query OK, 1 row affected
    +---------+--------+--------+------------+------------+
    | IssueNo | BookID | Member | IssueDate  | ReturnDate |
    +---------+--------+--------+------------+------------+
    |       1 |    101 | Ishaan | 2026-11-03 | 2026-11-10 |
    |       2 |    103 | Meher  | 2026-11-04 | NULL       |
    |       3 |    101 | Kabir  | 2026-11-12 | NULL       |
    |       5 |    106 | Tara   | 2026-11-18 | NULL       |
    +---------+--------+--------+------------+------------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 18: A week of sales with functions

<div class="slip" id="slip-18" markdown>

**Practice slip 18** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** Read the sale of each day of a week, Monday to Sunday, from the user; a wrong entry or a sale less than 0 is asked again. Write functions `average()` and `above()` (the names of the days whose sale is above the average). Show the best day with its sale, the average, and the days above the average.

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

1. Show the students of Delhi or Jaipur.
2. Show the number of students, and the number whose marks are entered.
3. Delete the students of Humanities with marks below 75, then show the table STUDENT.
4. Show the names of the students of the Coding club.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-18">Print slip 18</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 18: a week of sales: the best day, the average and the days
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
    ```

    Run 1, a week:

    ```text
    Mon: 12000
    Tue: 8500
    Wed: 9100
    Thu: 7600
    Fri: 15400
    Sat: 21800
    Sun: 19300
    Best day: Sat 21800
    Average: 13385.71
    Above the average: ['Fri', 'Sat', 'Sun']
    ```

    Run 2, the same sale every day:

    ```text
    Mon: 5000
    Tue: 5000
    Wed: 5000
    Thu: 5000
    Fri: 5000
    Sat: 5000
    Sun: 5000
    Best day: Mon 5000
    Average: 5000.0
    Above the average: []
    ```

    Run 3, two wrong entries on Monday:

    ```text
    Mon: abc
    Type the amount in digits
    Mon: -5
    A sale cannot be less than 0
    Mon: 12000
    Tue: 8500
    Wed: 9100
    Thu: 7600
    Fri: 15400
    Sat: 21800
    Sun: 19300
    Best day: Sat 21800
    Average: 13385.71
    Above the average: ['Fri', 'Sat', 'Sun']
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | The day and its sale kept at the same place of the tuple and the list; `index(max())` finds the best day; `> avg`, so equal sales give no day above the average (run 2); a wrong entry asked again. |
    | Documentation, 20% (1.6 marks) | A docstring for each function; prompts name the day; every result with its label. |
    | Code quality, 20% (1.6 marks) | Three functions; `above()` uses `average()`, not the same arithmetic twice; the days in a tuple, because they never change. |

??? success "Model answer: the queries"

    **1.** Show the students of Delhi or Jaipur.

    ```sql
    SELECT * FROM STUDENT WHERE City IN ('Delhi', 'Jaipur');
    ```

    ```text
    +------+--------+---------+------------+-------+--------+--------+
    | Roll | Name   | Section | Stream     | Marks | City   | ClubID |
    +------+--------+---------+------------+-------+--------+--------+
    |    1 | Aarav  | A       | Science    |    91 | Delhi  | C1     |
    |    3 | Kabir  | A       | Science    |    64 | Delhi  | C3     |
    |    4 | Meher  | C       | Humanities |    88 | Jaipur | C4     |
    |    7 | Tanvi  | C       | Humanities |    72 | Delhi  | C2     |
    |    8 | Vivaan | B       | Science    |    83 | Jaipur | C1     |
    +------+--------+---------+------------+-------+--------+--------+
    ```

    **2.** Show the number of students, and the number whose marks are entered.

    ```sql
    SELECT COUNT(*), COUNT(Marks) FROM STUDENT;
    ```

    ```text
    +----------+--------------+
    | COUNT(*) | COUNT(Marks) |
    +----------+--------------+
    |        8 |            7 |
    +----------+--------------+
    ```

    *`COUNT(*)` counts the rows; `COUNT(Marks)` leaves out the NULL marks of Sara.*

    **3.** Delete the students of Humanities with marks below 75, then show the table STUDENT.

    ```sql
    DELETE FROM STUDENT WHERE Stream = 'Humanities' AND Marks < 75;
    SELECT * FROM STUDENT;
    ```

    ```text
    Query OK, 1 row affected
    +------+--------+---------+------------+-------+--------+--------+
    | Roll | Name   | Section | Stream     | Marks | City   | ClubID |
    +------+--------+---------+------------+-------+--------+--------+
    |    1 | Aarav  | A       | Science    |    91 | Delhi  | C1     |
    |    2 | Diya   | B       | Commerce   |    78 | Pune   | C2     |
    |    3 | Kabir  | A       | Science    |    64 | Delhi  | C3     |
    |    4 | Meher  | C       | Humanities |    88 | Jaipur | C4     |
    |    5 | Rohan  | B       | Commerce   |    55 | Pune   | NULL   |
    |    6 | Sara   | A       | Science    |  NULL | Kochi  | C1     |
    |    8 | Vivaan | B       | Science    |    83 | Jaipur | C1     |
    +------+--------+---------+------------+-------+--------+--------+
    ```

    **4.** Show the names of the students of the Coding club.

    ```sql
    SELECT Name FROM STUDENT, CLUB
    WHERE STUDENT.ClubID = CLUB.ClubID AND ClubName = 'Coding';
    ```

    ```text
    +--------+
    | Name   |
    +--------+
    | Aarav  |
    | Sara   |
    | Vivaan |
    +--------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 19: A function on a dictionary

<div class="slip" id="slip-19" markdown>

**Practice slip 19** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** A dictionary `marks` holds each student's name and marks. Write a function `grade()` that returns A for 75 and above, B for 50 to 74 and C below 50, and a function `count_grades()` that displays each student with the grade and returns a dictionary of how many got each grade. Then read a name and show that student's grade.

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

1. Show the patients whose name ends with the letter a.
2. Show the number of patients of each gender.
3. Add a patient: 8, Uma, 38, F, D03, admitted 2 November 2026, charges 2500. Then show the patients of D03.
4. Show the name of the patients of the doctors of Cardiology.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-19">Print slip 19</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 19: the grade of each student, and how many got each grade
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
    ```

    Run 1, Tanvi, with exactly 75, typed in small letters:

    ```text
    Aarav 91 A
    Diya 78 A
    Kabir 64 B
    Meher 88 A
    Rohan 45 C
    Tanvi 75 A
    Count: {'A': 4, 'B': 1, 'C': 1}
    Whose grade? tanvi
    Tanvi has grade A
    ```

    Run 2, Rohan:

    ```text
    Aarav 91 A
    Diya 78 A
    Kabir 64 B
    Meher 88 A
    Rohan 45 C
    Tanvi 75 A
    Count: {'A': 4, 'B': 1, 'C': 1}
    Whose grade? Rohan
    Rohan has grade C
    ```

    Run 3, a name that is not there:

    ```text
    Aarav 91 A
    Diya 78 A
    Kabir 64 B
    Meher 88 A
    Rohan 45 C
    Tanvi 75 A
    Count: {'A': 4, 'B': 1, 'C': 1}
    Whose grade? Zara
    No student Zara
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | `>=` for the lower ends, so 75 is A and 50 is B; `elif` tests in order; `counts[g] + 1` counts each grade; `in` tests the keys before `marks[name]`, so no `KeyError`. |
    | Documentation, 20% (1.6 marks) | The docstring of `grade()` states the three limits; a comment on `title()`. |
    | Code quality, 20% (1.6 marks) | `grade()` is used twice, by `count_grades()` and for the name typed; the counts start at 0 for all three grades, so a grade nobody got shows 0. |

??? success "Model answer: the queries"

    **1.** Show the patients whose name ends with the letter a.

    ```sql
    SELECT * FROM PATIENT WHERE Name LIKE '%a';
    ```

    ```text
    +-----+-------+------+--------+-------+------------+---------+
    | PID | Name  | Age  | Gender | DocID | AdmitDate  | Charges |
    +-----+-------+------+--------+-------+------------+---------+
    |   2 | Lata  |   67 | F      | D04   | 2026-10-05 |   18500 |
    |   4 | Pooja |   31 | F      | D03   | 2026-10-11 |    NULL |
    |   6 | Sneha |   12 | F      | D05   | 2026-10-20 |    3600 |
    +-----+-------+------+--------+-------+------------+---------+
    ```

    **2.** Show the number of patients of each gender.

    ```sql
    SELECT Gender, COUNT(*) FROM PATIENT GROUP BY Gender;
    ```

    ```text
    +--------+----------+
    | Gender | COUNT(*) |
    +--------+----------+
    | M      |        4 |
    | F      |        3 |
    +--------+----------+
    ```

    **3.** Add a patient: 8, Uma, 38, F, D03, admitted 2 November 2026, charges 2500. Then show the patients of D03.

    ```sql
    INSERT INTO PATIENT VALUES
    (8, 'Uma', 38, 'F', 'D03', '2026-11-02', 2500);
    SELECT * FROM PATIENT WHERE DocID = 'D03';
    ```

    ```text
    Query OK, 1 row affected
    +-----+-------+------+--------+-------+------------+---------+
    | PID | Name  | Age  | Gender | DocID | AdmitDate  | Charges |
    +-----+-------+------+--------+-------+------------+---------+
    |   4 | Pooja |   31 | F      | D03   | 2026-10-11 |    NULL |
    |   8 | Uma   |   38 | F      | D03   | 2026-11-02 |    2500 |
    +-----+-------+------+--------+-------+------------+---------+
    ```

    **4.** Show the name of the patients of the doctors of Cardiology.

    ```sql
    SELECT P.Name FROM PATIENT P, DOCTOR D
    WHERE P.DocID = D.DocID AND Dept = 'Cardiology';
    ```

    ```text
    +-------+
    | Name  |
    +-------+
    | Kiran |
    | Lata  |
    | Tarun |
    +-------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.

## Slip 20: A one-time password with random

<div class="slip" id="slip-20" markdown>

**Practice slip 20** · Python program 8 marks · SQL queries 4 marks

**A. The Python program (8 marks).** Write a function `make_otp()` that returns a one-time password (OTP) of six random digits, as a string. The program shows the OTP (as the app would send it to the phone) and asks the user to type it, three tries at most. A wrong OTP gives the number of tries left; an entry that is not six digits says so.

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

1. Show the passes valid after 31 January 2027.
2. Show each kind of pass with its highest amount, only the kinds whose highest is more than 400.
3. Add a column Phone of ten characters to PASS, then show its structure.
4. Show the name of each pass holder of route 27 with the two stops, by a natural join.

</div>

<p class="slip-tools"><button class="md-button slip-print" data-slip="slip-20">Print slip 20</button></p>

??? success "Model answer: the program"

    **The program.**

    ```python
    # Slip 20: a one-time password (OTP) of six digits, three tries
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
    ```

    Run 1, the right OTP:

    ```text
    OTP sent to your phone: 526018
    Type the OTP: 526018
    Verified
    ```

    Run 2, a wrong one, then the right one:

    ```text
    OTP sent to your phone: 266473
    Type the OTP: 266474
    Wrong OTP; tries left: 2
    Type the OTP: 266473
    Verified
    ```

    Run 3, three wrong entries:

    ```text
    OTP sent to your phone: 398259
    Type the OTP: abc
    An OTP is six digits
    Type the OTP: 398260
    Wrong OTP; tries left: 1
    Type the OTP: 1234
    An OTP is six digits
    Three tries over: ask for a new OTP
    ```

    **The marks of this answer (Table 14.5 of the book).**

    | Part | What this answer does for it |
    |---|---|
    | Logic, 60% (4.8 marks) | The OTP built as a string, so a 0 in front is kept (`randint(100000, 999999)` never gives 012345); the string typed compared with the string made; the loop ends at the right OTP or after three tries. |
    | Documentation, 20% (1.6 marks) | The docstring says why a string; a different message for a wrong OTP and for a wrong entry. |
    | Code quality, 20% (1.6 marks) | A flag `done` and a counter `tries` end the loop; `strip()` on the entry; one function that returns. |

??? success "Model answer: the queries"

    **1.** Show the passes valid after 31 January 2027.

    ```sql
    SELECT * FROM PASS WHERE ValidTill > '2027-01-31';
    ```

    ```text
    +--------+--------+---------+---------+--------+------------+
    | PassNo | Name   | Kind    | RouteNo | Amount | ValidTill  |
    +--------+--------+---------+---------+--------+------------+
    | BP101  | Anya   | Student |      14 |    300 | 2027-03-31 |
    | BP104  | Gautam | General |      27 |   1500 | 2027-02-28 |
    | BP105  | Hina   | Student |      21 |    450 | 2027-03-31 |
    | BP107  | Kavya  | Senior  |      27 |   NULL | 2027-02-28 |
    +--------+--------+---------+---------+--------+------------+
    ```

    **2.** Show each kind of pass with its highest amount, only the kinds whose highest is more than 400.

    ```sql
    SELECT Kind, MAX(Amount) FROM PASS GROUP BY Kind
    HAVING MAX(Amount) > 400;
    ```

    ```text
    +---------+-------------+
    | Kind    | MAX(Amount) |
    +---------+-------------+
    | Student |         450 |
    | General |        1500 |
    +---------+-------------+
    ```

    *Senior is not shown: its highest is 250, because `MAX()` leaves out the NULL of Kavya.*

    **3.** Add a column Phone of ten characters to PASS, then show its structure.

    ```sql
    ALTER TABLE PASS ADD Phone CHAR(10);
    DESC PASS;
    ```

    ```text
    Query OK, 0 rows affected
    Records: 0  Duplicates: 0  Warnings: 0
    +-----------+-------------+------+-----+---------+-------+
    | Field     | Type        | Null | Key | Default | Extra |
    +-----------+-------------+------+-----+---------+-------+
    | PassNo    | char(5)     | NO   | PRI | NULL    |       |
    | Name      | varchar(10) | NO   |     | NULL    |       |
    | Kind      | varchar(8)  | YES  |     | NULL    |       |
    | RouteNo   | int         | YES  | MUL | NULL    |       |
    | Amount    | int         | YES  |     | NULL    |       |
    | ValidTill | date        | YES  |     | NULL    |       |
    | Phone     | char(10)    | YES  |     | NULL    |       |
    +-----------+-------------+------+-----+---------+-------+
    ```

    **4.** Show the name of each pass holder of route 27 with the two stops, by a natural join.

    ```sql
    SELECT Name, FromStop, ToStop FROM PASS NATURAL JOIN ROUTE
    WHERE RouteNo = 27;
    ```

    ```text
    +--------+----------+-------------+
    | Name   | FromStop | ToStop      |
    +--------+----------+-------------+
    | Gautam | Airport  | City Centre |
    | Kavya  | Airport  | City Centre |
    +--------+----------+-------------+
    ```

    Each query is one mark: the query, and the output MySQL gives. After a change, the `SELECT` shows it was made.
