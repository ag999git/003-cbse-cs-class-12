# Online for 12.5: the pairs that match

*Chapter 12 · section 12.5. Fifteen joins: twelve to write, three with an error to find.*

## Practice: fifteen joins

First **name the common column**: it stands in both tables. Then write the query. Our answers use the comma and `WHERE`; `JOIN … ON` is just as right. To see the pairs themselves, go to the [grid of section 12.4](more-12-4-cartesian-product.md).

### The store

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

**1.** Every order with the name of its product and the number of pieces: `OrderNo`, `PName`, `Qty`.

??? success "Answer"

    **The common column:** `PCode`.

    ```sql
    SELECT OrderNo, PName, Qty
    FROM PRODUCT, ORDERS
    WHERE PRODUCT.PCode = ORDERS.PCode;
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
    6 rows in set
    ```

    Every order has a product, so all six are there.

**2.** The names of the customers and the dates of their orders.

??? success "Answer"

    **The common column:** `CustID`.

    ```sql
    SELECT Name, ODate
    FROM CUSTOMER, ORDERS
    WHERE CUSTOMER.CustID = ORDERS.CustID;
    ```

    ```text
    +-------+------------+
    | Name  | ODate      |
    +-------+------------+
    | Alice | 2026-11-02 |
    | Carol | 2026-11-05 |
    | Alice | 2026-11-05 |
    | Dave  | 2026-11-14 |
    | Carol | 2026-11-20 |
    +-------+------------+
    5 rows in set
    ```

    The guest's order has no customer and is missing.

**3.** The orders that went to Pune: order number and name.

??? success "Answer"

    **The common column:** `CustID`.

    ```sql
    SELECT OrderNo, Name
    FROM CUSTOMER C, ORDERS O
    WHERE C.CustID = O.CustID
      AND City = 'Pune';
    ```

    ```text
    +---------+-------+
    | OrderNo | Name  |
    +---------+-------+
    |    5002 | Carol |
    |    5006 | Carol |
    +---------+-------+
    2 rows in set
    ```

    The join condition and the city are joined by `AND`. The second Alice of Pune has not ordered.

**4.** The names of the products that were ordered after 8 November 2026.

??? success "Answer"

    **The common column:** `PCode`.

    ```sql
    SELECT PName
    FROM PRODUCT P, ORDERS O
    WHERE P.PCode = O.PCode
      AND ODate > '2026-11-08';
    ```

    ```text
    +-----------------+
    | PName           |
    +-----------------+
    | Printed T-shirt |
    | Plain T-shirt   |
    | Polo T-shirt    |
    +-----------------+
    3 rows in set
    ```

    The name is in one table, the date in the other.

**5.** The customer number, the name and the quantity of every order of 2 or more pieces.

??? success "Answer"

    **The common column:** `CustID`.

    ```sql
    SELECT C.CustID, Name, Qty
    FROM CUSTOMER C, ORDERS O
    WHERE C.CustID = O.CustID
      AND Qty >= 2;
    ```

    ```text
    +--------+-------+------+
    | CustID | Name  | Qty  |
    +--------+-------+------+
    | C101   | Alice |    2 |
    | C103   | Carol |    2 |
    +--------+-------+------+
    2 rows in set
    ```

    `CustID` needs its table, `Name` and `Qty` do not.

### The library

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

**6.** Every title with its reader.

??? success "Answer"

    **The common column:** `BookID`.

    ```sql
    SELECT Title, Reader
    FROM BOOK, ISSUE
    WHERE BOOK.BookID = ISSUE.BookID;
    ```

    ```text
    +--------------+--------+
    | Title        | Reader |
    +--------------+--------+
    | Bright Stars | Frank  |
    | River Tales  | Grace  |
    | Bright Stars | Judy   |
    | Night Bus    | Frank  |
    | Deep Sea     | Heidi  |
    | River Tales  | Oscar  |
    +--------------+--------+
    6 rows in set
    ```

    Old Forts was never issued, so it is not there.

**7.** Who borrowed a book on science?

??? success "Answer"

    **The common column:** `BookID`.

    ```sql
    SELECT Reader
    FROM BOOK B, ISSUE I
    WHERE B.BookID = I.BookID
      AND Subject = 'Science';
    ```

    ```text
    +--------+
    | Reader |
    +--------+
    | Frank  |
    | Judy   |
    | Heidi  |
    +--------+
    3 rows in set
    ```

    The subject is in `BOOK`, the reader in `ISSUE`.

**8.** The titles that were issued for more than 10 days.

??? success "Answer"

    **The common column:** `BookID`.

    ```sql
    SELECT Title, Days
    FROM BOOK B, ISSUE I
    WHERE B.BookID = I.BookID
      AND Days > 10;
    ```

    ```text
    +-------------+------+
    | Title       | Days |
    +-------------+------+
    | River Tales |   14 |
    | Night Bus   |   21 |
    +-------------+------+
    2 rows in set
    ```

    Judy's 10 days are not more than 10.

**9.** Reader, title and price of every issued book that costs ₹300 or more, the dearest first.

??? success "Answer"

    **The common column:** `BookID`.

    ```sql
    SELECT Reader, Title, Price
    FROM BOOK B, ISSUE I
    WHERE B.BookID = I.BookID
      AND Price >= 300
    ORDER BY Price DESC;
    ```

    ```text
    +--------+--------------+-------+
    | Reader | Title        | Price |
    +--------+--------------+-------+
    | Heidi  | Deep Sea     |   450 |
    | Frank  | Night Bus    |   320 |
    | Frank  | Bright Stars |   300 |
    | Judy   | Bright Stars |   300 |
    +--------+--------------+-------+
    4 rows in set
    ```

    `ORDER BY` stands last, as always.

### The school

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

**10.** Each student's name with the subject and what the student got in it.

??? success "Answer"

    **The common column:** `AdmNo`.

    ```sql
    SELECT SName, Subject, Got
    FROM STUDENT, SCORE
    WHERE STUDENT.AdmNo = SCORE.AdmNo;
    ```

    ```text
    +-------+---------+------+
    | SName | Subject | Got  |
    +-------+---------+------+
    | Frank | Maths   |   40 |
    | Frank | CS      |   45 |
    | Grace | CS      |   48 |
    | Heidi | Maths   |   38 |
    | Judy  | CS      |   30 |
    | Grace | Maths   |   33 |
    +-------+---------+------+
    6 rows in set
    ```

    Frank and Grace stand twice: they have two scores each.

**11.** The names of the students who got more than 40 in CS.

??? success "Answer"

    **The common column:** `AdmNo`.

    ```sql
    SELECT SName, Got
    FROM STUDENT S, SCORE R
    WHERE S.AdmNo = R.AdmNo
      AND Subject = 'CS' AND Got > 40;
    ```

    ```text
    +-------+------+
    | SName | Got  |
    +-------+------+
    | Frank |   45 |
    | Grace |   48 |
    +-------+------+
    2 rows in set
    ```

    Three conditions, all joined by `AND`. The letter of an alias is your choice.

**12.** Admission number, name and score in Maths of the students of class 12.

??? success "Answer"

    **The common column:** `AdmNo`.

    ```sql
    SELECT S.AdmNo, SName, Got
    FROM STUDENT S, SCORE R
    WHERE S.AdmNo = R.AdmNo
      AND Subject = 'Maths' AND Class = 12;
    ```

    ```text
    +-------+-------+------+
    | AdmNo | SName | Got  |
    +-------+-------+------+
    |     3 | Heidi |   38 |
    |     2 | Grace |   33 |
    +-------+-------+------+
    2 rows in set
    ```

    `AdmNo` alone would be ambiguous.

### Find the error

The three queries work on the store. What goes wrong, and how is it put right?

**13.** *Meant:* Each order with the name of its customer.

```sql
SELECT OrderNo, Name
FROM CUSTOMER, ORDERS;
```

??? success "Answer"

    There is **no join condition**. MySQL gives no error, but 30 rows: every customer beside every order.

    ```text
    +---------+-------+
    | OrderNo | Name  |
    +---------+-------+
    |    5001 | Alice |
    |    5001 | Dave  |
    |    5001 | Carol |
    |    5001 | Bob   |
    ...
    30 rows in set
    ```

    **Right:**

    ```sql
    SELECT OrderNo, Name
    FROM CUSTOMER, ORDERS
    WHERE CUSTOMER.CustID = ORDERS.CustID;
    ```

    ```text
    +---------+-------+
    | OrderNo | Name  |
    +---------+-------+
    |    5001 | Alice |
    |    5003 | Alice |
    |    5002 | Carol |
    |    5006 | Carol |
    |    5005 | Dave  |
    +---------+-------+
    5 rows in set
    ```

**14.** *Meant:* Number and name of the customers who ordered.

```sql
SELECT CustID, Name
FROM CUSTOMER, ORDERS
WHERE CUSTOMER.CustID = ORDERS.CustID;
```

??? success "Answer"

    `CustID` after `SELECT` stands **without its table**. It is in both, and MySQL does not choose.

    ```text
    ERROR 1052 (23000): Column 'CustID' in field list is ambiguous
    ```

    **Right:**

    ```sql
    SELECT CUSTOMER.CustID, Name
    FROM CUSTOMER, ORDERS
    WHERE CUSTOMER.CustID = ORDERS.CustID;
    ```

    ```text
    +--------+-------+
    | CustID | Name  |
    +--------+-------+
    | C101   | Alice |
    | C101   | Alice |
    | C103   | Carol |
    | C103   | Carol |
    | C104   | Dave  |
    +--------+-------+
    5 rows in set
    ```

**15.** *Meant:* The products that were ordered on 5 November 2026.

```sql
SELECT PName
FROM PRODUCT P, ORDERS O
WHERE PRODUCT.PCode = O.PCode
  AND ODate = '2026-11-05';
```

??? success "Answer"

    The table has the short name `P`. In this query the **long name no longer works**.

    ```text
    ERROR 1054 (42S22): Unknown column 'PRODUCT.PCode' in 'where clause'
    ```

    **Right:**

    ```sql
    SELECT PName
    FROM PRODUCT P, ORDERS O
    WHERE P.PCode = O.PCode
      AND ODate = '2026-11-05';
    ```

    ```text
    +-------------+
    | PName       |
    +-------------+
    | Slim Jeans  |
    | Rain Jacket |
    +-------------+
    2 rows in set
    ```

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
