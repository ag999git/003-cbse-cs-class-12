# Online for 12.2: one answer for each group

*Chapter 12 · section 12.2. Fifteen questions of a store, a school and a library.*

![Six products in three trays: each tray gives one row of the result](../../assets/images/ch12/c12-trays-v1.png){ width="680" }

*Figure 12.1 of the book, larger: one tray for each category, one row for each tray.*

## Practice: fifteen questions

Do two things for each question. First **find the column of `GROUP BY`** in the words: it stands after "each", "every" or "per", or before "-wise". Then write the query.

Without `ORDER BY` the rows may come in another order on your computer. That is no mistake.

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

**1.** How many products are there in each size?

??? success "Answer"

    **The group:** `Size`.

    ```sql
    SELECT Size, COUNT(*) FROM PRODUCT
    GROUP BY Size;
    ```

    ```text
    +------+----------+
    | Size | COUNT(*) |
    +------+----------+
    | M    |        2 |
    | L    |        3 |
    | XL   |        1 |
    +------+----------+
    3 rows in set
    ```

    Three sizes, three rows.

**2.** What does the dearest product of every category cost?

??? success "Answer"

    **The group:** `Category`.

    ```sql
    SELECT Category, MAX(Price) FROM PRODUCT
    GROUP BY Category;
    ```

    ```text
    +----------+------------+
    | Category | MAX(Price) |
    +----------+------------+
    | T-shirt  |        899 |
    | Jeans    |       1799 |
    | Jacket   |       2499 |
    +----------+------------+
    3 rows in set
    ```

    One largest price for each tray.

**3.** How often was each product ordered?

??? success "Answer"

    **The group:** `PCode`.

    ```sql
    SELECT PCode, COUNT(*) FROM ORDERS
    GROUP BY PCode;
    ```

    ```text
    +-------+----------+
    | PCode | COUNT(*) |
    +-------+----------+
    | P201  |        2 |
    | P202  |        1 |
    | P203  |        1 |
    | P204  |        1 |
    | P206  |        1 |
    +-------+----------+
    5 rows in set
    ```

    P205 is not shown: it is in no order, so it has no tray.

**4.** How many pieces were ordered per day? The latest day first.

??? success "Answer"

    **The group:** `ODate`.

    ```sql
    SELECT ODate, SUM(Qty) FROM ORDERS
    GROUP BY ODate
    ORDER BY ODate DESC;
    ```

    ```text
    +------------+----------+
    | ODate      | SUM(Qty) |
    +------------+----------+
    | 2026-11-20 |        2 |
    | 2026-11-14 |        1 |
    | 2026-11-09 |        3 |
    | 2026-11-05 |        2 |
    | 2026-11-02 |        2 |
    +------------+----------+
    5 rows in set
    ```

    Two orders came on 5 November, with one piece each.

**5.** How many e-mail addresses do we have, city-wise?

??? success "Answer"

    **The group:** `City`.

    ```sql
    SELECT City, COUNT(Email) FROM CUSTOMER
    GROUP BY City;
    ```

    ```text
    +---------+--------------+
    | City    | COUNT(Email) |
    +---------+--------------+
    | Kochi   |            1 |
    | Delhi   |            0 |
    | Pune    |            1 |
    | Kolkata |            1 |
    +---------+--------------+
    4 rows in set
    ```

    Delhi has a customer but no address, so its count is 0. In Pune only Carol gave one.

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

**6.** How many students are there in each class?

??? success "Answer"

    **The group:** `Class`.

    ```sql
    SELECT Class, COUNT(*) FROM STUDENT
    GROUP BY Class;
    ```

    ```text
    +-------+----------+
    | Class | COUNT(*) |
    +-------+----------+
    |    11 |        3 |
    |    12 |        3 |
    +-------+----------+
    2 rows in set
    ```

    Two classes, two rows.

**7.** What are the average marks, house-wise?

??? success "Answer"

    **The group:** `House`.

    ```sql
    SELECT House, AVG(Marks) FROM STUDENT
    GROUP BY House;
    ```

    ```text
    +-------+------------+
    | House | AVG(Marks) |
    +-------+------------+
    | Red   |    73.6667 |
    | Blue  |    91.0000 |
    | Green |    58.0000 |
    +-------+------------+
    3 rows in set
    ```

    Ivan of Blue has NULL. He is passed over, so the average of Blue is 91 and not 45.5.

**8.** What are the highest marks in each class?

??? success "Answer"

    **The group:** `Class`.

    ```sql
    SELECT Class, MAX(Marks) FROM STUDENT
    GROUP BY Class;
    ```

    ```text
    +-------+------------+
    | Class | MAX(Marks) |
    +-------+------------+
    |    11 |         72 |
    |    12 |         91 |
    +-------+------------+
    2 rows in set
    ```

    Only the marks. The name cannot stand beside them: it is not the same in the whole class.

**9.** How many students of each house have marks?

??? success "Answer"

    **The group:** `House`.

    ```sql
    SELECT House, COUNT(Marks) FROM STUDENT
    GROUP BY House;
    ```

    ```text
    +-------+--------------+
    | House | COUNT(Marks) |
    +-------+--------------+
    | Red   |            3 |
    | Blue  |            1 |
    | Green |            1 |
    +-------+--------------+
    3 rows in set
    ```

    `COUNT(Marks)` does not count Ivan. `COUNT(*)` would give 2 for Blue.

**10.** Show the lowest marks per house, the lowest of all first.

??? success "Answer"

    **The group:** `House`.

    ```sql
    SELECT House, MIN(Marks) FROM STUDENT
    GROUP BY House
    ORDER BY MIN(Marks);
    ```

    ```text
    +-------+------------+
    | House | MIN(Marks) |
    +-------+------------+
    | Green |         58 |
    | Red   |         64 |
    | Blue  |         91 |
    +-------+------------+
    3 rows in set
    ```

    `ORDER BY` may contain the function too.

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

**11.** How many books are there for each subject?

??? success "Answer"

    **The group:** `Subject`.

    ```sql
    SELECT Subject, COUNT(*) FROM BOOK
    GROUP BY Subject;
    ```

    ```text
    +---------+----------+
    | Subject | COUNT(*) |
    +---------+----------+
    | Science |        2 |
    | Fiction |        2 |
    | History |        1 |
    +---------+----------+
    3 rows in set
    ```

    Five books, three subjects.

**12.** What did the books of every subject cost together? Heading: `Total`.

??? success "Answer"

    **The group:** `Subject`.

    ```sql
    SELECT Subject, SUM(Price) AS Total
    FROM BOOK
    GROUP BY Subject;
    ```

    ```text
    +---------+-------+
    | Subject | Total |
    +---------+-------+
    | Science |   750 |
    | Fiction |   570 |
    | History |   500 |
    +---------+-------+
    3 rows in set
    ```

    The heading belongs to the function, not to the group.

**13.** How often was each book issued?

??? success "Answer"

    **The group:** `BookID`.

    ```sql
    SELECT BookID, COUNT(*) FROM ISSUE
    GROUP BY BookID;
    ```

    ```text
    +--------+----------+
    | BookID | COUNT(*) |
    +--------+----------+
    | B01    |        2 |
    | B03    |        2 |
    | B04    |        1 |
    | B02    |        1 |
    +--------+----------+
    4 rows in set
    ```

    B05 was never issued and is not shown.

**14.** For how many days did each reader borrow books, all issues together?

??? success "Answer"

    **The group:** `Reader`.

    ```sql
    SELECT Reader, SUM(Days) FROM ISSUE
    GROUP BY Reader;
    ```

    ```text
    +--------+-----------+
    | Reader | SUM(Days) |
    +--------+-----------+
    | Frank  |        28 |
    | Grace  |        14 |
    | Judy   |        10 |
    | Heidi  |         7 |
    | Oscar  |         5 |
    +--------+-----------+
    5 rows in set
    ```

    Frank has two issues: 7 + 21 = 28 days.

**15.** Show the average price of a book, subject-wise, the highest first.

??? success "Answer"

    **The group:** `Subject`.

    ```sql
    SELECT Subject, AVG(Price) FROM BOOK
    GROUP BY Subject
    ORDER BY AVG(Price) DESC;
    ```

    ```text
    +---------+------------+
    | Subject | AVG(Price) |
    +---------+------------+
    | History |   500.0000 |
    | Science |   375.0000 |
    | Fiction |   285.0000 |
    +---------+------------+
    3 rows in set
    ```

    First the groups, then the averages, and sorting comes last.

**After `SELECT`** stood only the column of `GROUP BY` and functions, fifteen times. If MySQL gave you an error, look there first.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
