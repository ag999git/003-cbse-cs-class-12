# Online for 12.7: queries on two tables

*Chapter 12 · section 12.7. Five pairs of tables with four tasks each, as in the 4-mark question.*

## Try it: a query on two tables in your browser

[Try a query with groups and joins](try-groups-and-joins.md) opens a page with the store's three tables and a box for your query. Pairs 1 and 2 below can be done there.

## Practice: five pairs of tables

Give yourself **eight minutes** for each pair, as in the examination: four tasks, one mark each. Before every task ask: which tables, which common column, which rows? **Not every task needs both tables.**

Where we write a natural join, the comma with `WHERE`, or `JOIN … ON`, is just as right, and the other way round.

??? info "The three tables of the store (open them while you practise)"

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

### Pair 1

**1.** The store: `CUSTOMER` and `ORDERS`

(a) The names of the customers who ordered product P201.

(b) The number of orders on each day.

(c) Name, city and quantity of all orders before 10 November 2026.

(d) For each city, the number of pieces that were ordered from there.

??? success "Answer"

    **(a)** Two tables: the name and the product code.

    ```sql
    SELECT Name FROM CUSTOMER C, ORDERS O
    WHERE C.CustID = O.CustID
      AND PCode = 'P201';
    ```

    ```text
    +-------+
    | Name  |
    +-------+
    | Alice |
    | Dave  |
    +-------+
    2 rows in set
    ```

    **(b)** Only `ORDERS`. A join would lose the guest's order.

    ```sql
    SELECT ODate, COUNT(*) FROM ORDERS
    GROUP BY ODate;
    ```

    ```text
    +------------+----------+
    | ODate      | COUNT(*) |
    +------------+----------+
    | 2026-11-02 |        1 |
    | 2026-11-05 |        2 |
    | 2026-11-09 |        1 |
    | 2026-11-14 |        1 |
    | 2026-11-20 |        1 |
    +------------+----------+
    5 rows in set
    ```

    **(c)** After a natural join `WHERE` is free for the date.

    ```sql
    SELECT Name, City, Qty
    FROM CUSTOMER NATURAL JOIN ORDERS
    WHERE ODate < '2026-11-10';
    ```

    ```text
    +-------+-------+------+
    | Name  | City  | Qty  |
    +-------+-------+------+
    | Alice | Kochi |    2 |
    | Carol | Pune  |    1 |
    | Alice | Kochi |    1 |
    +-------+-------+------+
    3 rows in set
    ```

    **(d)** First the join, then the groups. Nobody from Delhi has ordered.

    ```sql
    SELECT City, SUM(Qty)
    FROM CUSTOMER NATURAL JOIN ORDERS
    GROUP BY City;
    ```

    ```text
    +---------+----------+
    | City    | SUM(Qty) |
    +---------+----------+
    | Kochi   |        3 |
    | Pune    |        3 |
    | Kolkata |        1 |
    +---------+----------+
    3 rows in set
    ```

### Pair 2

**2.** The store: `PRODUCT` and `ORDERS`

(a) Order number, product and date of all orders, the latest first.

(b) The average price of the products in each category.

(c) What each order of the Plain T-shirt cost. Heading: `Amount`.

(d) The categories of which more than two pieces were ordered, with the number of pieces.

??? success "Answer"

    **(a)** Two tables, and all the pairs that fit.

    ```sql
    SELECT OrderNo, PName, ODate
    FROM PRODUCT NATURAL JOIN ORDERS
    ORDER BY ODate DESC;
    ```

    ```text
    +---------+-----------------+------------+
    | OrderNo | PName           | ODate      |
    +---------+-----------------+------------+
    |    5006 | Polo T-shirt    | 2026-11-20 |
    |    5005 | Plain T-shirt   | 2026-11-14 |
    |    5004 | Printed T-shirt | 2026-11-09 |
    |    5002 | Slim Jeans      | 2026-11-05 |
    |    5003 | Rain Jacket     | 2026-11-05 |
    |    5001 | Plain T-shirt   | 2026-11-02 |
    +---------+-----------------+------------+
    6 rows in set
    ```

    **(b)** Only `PRODUCT`. With a join, products that were ordered twice would count twice.

    ```sql
    SELECT Category, AVG(Price) FROM PRODUCT
    GROUP BY Category;
    ```

    ```text
    +----------+------------+
    | Category | AVG(Price) |
    +----------+------------+
    | T-shirt  |   699.0000 |
    | Jeans    |  1649.0000 |
    | Jacket   |  2499.0000 |
    +----------+------------+
    3 rows in set
    ```

    **(c)** The price comes from one table, the quantity from the other.

    ```sql
    SELECT OrderNo, Price * Qty AS Amount
    FROM PRODUCT P, ORDERS O
    WHERE P.PCode = O.PCode
      AND PName = 'Plain T-shirt';
    ```

    ```text
    +---------+--------+
    | OrderNo | Amount |
    +---------+--------+
    |    5001 |    998 |
    |    5005 |    499 |
    +---------+--------+
    2 rows in set
    ```

    **(d)** A condition on the group: `HAVING`.

    ```sql
    SELECT Category, SUM(Qty)
    FROM PRODUCT NATURAL JOIN ORDERS
    GROUP BY Category
    HAVING SUM(Qty) > 2;
    ```

    ```text
    +----------+----------+
    | Category | SUM(Qty) |
    +----------+----------+
    | T-shirt  |        8 |
    +----------+----------+
    1 row in set
    ```

### Pair 3

**BOOK**

```text
+--------+--------------+---------+-------+
| BookID | Title        | Subject | Price |
+--------+--------------+---------+-------+
| B01    | Bright Stars | Science |   300 |
| B02    | Deep Sea     | Science |   450 |
| B03    | River Tales  | Fiction |   250 |
| B04    | Night Bus    | Fiction |   320 |
| B05    | Old Forts    | History |   500 |
+--------+--------------+---------+-------+
```

**ISSUE**

```text
+---------+--------+--------+------+
| IssueNo | BookID | Reader | Days |
+---------+--------+--------+------+
|       1 | B01    | Frank  |    7 |
|       2 | B03    | Grace  |   14 |
|       3 | B01    | Judy   |   10 |
|       4 | B04    | Frank  |   21 |
|       5 | B02    | Heidi  |    7 |
|       6 | B03    | Oscar  |    5 |
+---------+--------+--------+------+
```

**3.** A library: `BOOK` and `ISSUE`

(a) The titles that Frank borrowed.

(b) Raise the price of all books on history by ₹50.

(c) For each subject, how often its books were issued.

(d) Reader and title of all issues of 10 days or more, sorted by the reader.

??? success "Answer"

    **(a)** Two tables: the title and the reader.

    ```sql
    SELECT Title FROM BOOK B, ISSUE I
    WHERE B.BookID = I.BookID
      AND Reader = 'Frank';
    ```

    ```text
    +--------------+
    | Title        |
    +--------------+
    | Bright Stars |
    | Night Bus    |
    +--------------+
    2 rows in set
    ```

    **(b)** An older command, on one table. Such a task often stands among the four.

    ```sql
    UPDATE BOOK SET Price = Price + 50
    WHERE Subject = 'History';
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

    **(c)** History is missing: its only book was never issued.

    ```sql
    SELECT Subject, COUNT(*)
    FROM BOOK NATURAL JOIN ISSUE
    GROUP BY Subject;
    ```

    ```text
    +---------+----------+
    | Subject | COUNT(*) |
    +---------+----------+
    | Science |        3 |
    | Fiction |        3 |
    +---------+----------+
    2 rows in set
    ```

    **(d)** You may use `Days` in the condition without showing it.

    ```sql
    SELECT Reader, Title
    FROM BOOK NATURAL JOIN ISSUE
    WHERE Days >= 10
    ORDER BY Reader;
    ```

    ```text
    +--------+--------------+
    | Reader | Title        |
    +--------+--------------+
    | Frank  | Night Bus    |
    | Grace  | River Tales  |
    | Judy   | Bright Stars |
    +--------+--------------+
    3 rows in set
    ```

### Pair 4

**STUDENT**

```text
+-------+-------+-------+-------+-------+
| AdmNo | SName | Class | House | Marks |
+-------+-------+-------+-------+-------+
|     1 | Frank |    11 | Red   |    72 |
|     2 | Grace |    12 | Blue  |    91 |
|     3 | Heidi |    12 | Red   |    85 |
|     4 | Ivan  |    11 | Blue  |  NULL |
|     5 | Judy  |    12 | Red   |    64 |
|     6 | Oscar |    11 | Green |    58 |
+-------+-------+-------+-------+-------+
```

**SCORE**

```text
+------+-------+---------+------+
| ScNo | AdmNo | Subject | Got  |
+------+-------+---------+------+
|    1 |     1 | Maths   |   40 |
|    2 |     1 | CS      |   45 |
|    3 |     2 | CS      |   48 |
|    4 |     3 | Maths   |   38 |
|    5 |     5 | CS      |   30 |
|    6 |     2 | Maths   |   33 |
+------+-------+---------+------+
```

**4.** A school: `STUDENT` and `SCORE`

(a) Name and score of all students in CS, the best first.

(b) The number of students in each house.

(c) The average score in each subject.

(d) For each student with a score, the name and the total of the scores. The numbers `AdmNo` shall be shown too.

??? success "Answer"

    **(a)** The common column is `AdmNo`.

    ```sql
    SELECT SName, Got
    FROM STUDENT NATURAL JOIN SCORE
    WHERE Subject = 'CS'
    ORDER BY Got DESC;
    ```

    ```text
    +-------+------+
    | SName | Got  |
    +-------+------+
    | Grace |   48 |
    | Frank |   45 |
    | Judy  |   30 |
    +-------+------+
    3 rows in set
    ```

    **(b)** Only `STUDENT`. In the join, students with two scores would count twice, and those without a score not at all.

    ```sql
    SELECT House, COUNT(*) FROM STUDENT
    GROUP BY House;
    ```

    ```text
    +-------+----------+
    | House | COUNT(*) |
    +-------+----------+
    | Red   |        3 |
    | Blue  |        2 |
    | Green |        1 |
    +-------+----------+
    3 rows in set
    ```

    **(c)** Only `SCORE`: the subject and the score stand together.

    ```sql
    SELECT Subject, AVG(Got) FROM SCORE
    GROUP BY Subject;
    ```

    ```text
    +---------+----------+
    | Subject | AVG(Got) |
    +---------+----------+
    | Maths   |  37.0000 |
    | CS      |  41.0000 |
    +---------+----------+
    2 rows in set
    ```

    **(d)** Group by both columns that you show. Two students could have the same name, but never the same number.

    ```sql
    SELECT STUDENT.AdmNo, SName, SUM(Got)
    FROM STUDENT, SCORE
    WHERE STUDENT.AdmNo = SCORE.AdmNo
    GROUP BY STUDENT.AdmNo, SName;
    ```

    ```text
    +-------+-------+----------+
    | AdmNo | SName | SUM(Got) |
    +-------+-------+----------+
    |     1 | Frank |       85 |
    |     2 | Grace |       81 |
    |     3 | Heidi |       38 |
    |     5 | Judy  |       30 |
    +-------+-------+----------+
    4 rows in set
    ```

### Pair 5

**DOCTOR**

```text
+-----+----------+-------+------+
| DID | DName    | Field | Fee  |
+-----+----------+-------+------+
| D1  | Dr Ivan  | Skin  |  600 |
| D2  | Dr Judy  | Teeth |  500 |
| D3  | Dr Grace | Eyes  |  700 |
| D4  | Dr Frank | Teeth |  450 |
+-----+----------+-------+------+
```

**VISIT**

```text
+-----+------+---------+------------+
| VNo | DID  | Patient | VDate      |
+-----+------+---------+------------+
|   1 | D2   | Alice   | 2026-12-01 |
|   2 | D1   | Bob     | 2026-12-01 |
|   3 | D2   | Carol   | 2026-12-03 |
|   4 | D4   | Dave    | 2026-12-04 |
|   5 | D2   | Bob     | 2026-12-07 |
|   6 | D1   | Alice   | 2026-12-08 |
+-----+------+---------+------------+
```

**5.** A clinic: `DOCTOR` and `VISIT`

(a) The patients of Dr Judy, with the dates of their visits.

(b) The highest and the lowest fee.

(c) For each doctor with a visit, the name and the money taken: the fee times the number of visits. Heading: `Taken`.

(d) Show the cartesian product of the two tables. How many rows and columns has it?

??? success "Answer"

    **(a)** The common column is `DID`.

    ```sql
    SELECT Patient, VDate
    FROM DOCTOR D, VISIT V
    WHERE D.DID = V.DID
      AND DName = 'Dr Judy';
    ```

    ```text
    +---------+------------+
    | Patient | VDate      |
    +---------+------------+
    | Alice   | 2026-12-01 |
    | Carol   | 2026-12-03 |
    | Bob     | 2026-12-07 |
    +---------+------------+
    3 rows in set
    ```

    **(b)** Only `DOCTOR`, and no groups.

    ```sql
    SELECT MAX(Fee), MIN(Fee) FROM DOCTOR;
    ```

    ```text
    +----------+----------+
    | MAX(Fee) | MIN(Fee) |
    +----------+----------+
    |      700 |      450 |
    +----------+----------+
    1 row in set
    ```

    **(c)** In the join the fee stands beside each visit, so its sum is the money taken.

    ```sql
    SELECT DName, SUM(Fee) AS Taken
    FROM DOCTOR NATURAL JOIN VISIT
    GROUP BY DName;
    ```

    ```text
    +----------+-------+
    | DName    | Taken |
    +----------+-------+
    | Dr Judy  |  1500 |
    | Dr Ivan  |  1200 |
    | Dr Frank |   450 |
    +----------+-------+
    3 rows in set
    ```

    **(d)** 4 × 6 = 24 rows and 4 + 4 = 8 columns.

    ```sql
    SELECT * FROM DOCTOR, VISIT;
    ```

    ```text
    +-----+----------+-------+------+-----+------+---------+------------+
    | DID | DName    | Field | Fee  | VNo | DID  | Patient | VDate      |
    +-----+----------+-------+------+-----+------+---------+------------+
    | D4  | Dr Frank | Teeth |  450 |   1 | D2   | Alice   | 2026-12-01 |
    | D3  | Dr Grace | Eyes  |  700 |   1 | D2   | Alice   | 2026-12-01 |
    | D2  | Dr Judy  | Teeth |  500 |   1 | D2   | Alice   | 2026-12-01 |
    ...
    24 rows in set
    ```

**Count your marks.** 16 or more of 20: you are ready. Fewer: which of the three questions did you forget to ask?

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
