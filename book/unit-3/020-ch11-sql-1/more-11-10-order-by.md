# Online for 11.10: sorting the result

*Chapter 11 · section 11.10. Twelve sorting tasks, six with one column and six with two. In an output question the order of the rows carries marks.*

![One query built in three steps](../../assets/images/ch11/c11-growing-v1.png){ width="680" }

*Figure 11.7 of the book, larger: first the columns, then the rows, then the order.*

## Practice: put the rows in order

Write the rows on paper **in the order** in which the query shows them, and then compare. You can also type the queries on the page [Try a SELECT query](try-a-select-query.md).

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

### One column

**1.** In which order?

```sql
SELECT PName, Price FROM PRODUCT
ORDER BY Price;
```

??? success "Answer"

    ```text
    +-----------------+-------+
    | PName           | Price |
    +-----------------+-------+
    | Plain T-shirt   |   499 |
    | Printed T-shirt |   699 |
    | Polo T-shirt    |   899 |
    | Slim Jeans      |  1499 |
    | Black Jeans     |  1799 |
    | Rain Jacket     |  2499 |
    +-----------------+-------+
    6 rows in set
    ```

    No word after `Price`: from small to large.

**2.** In which order?

```sql
SELECT PName FROM PRODUCT
ORDER BY PName DESC;
```

??? success "Answer"

    ```text
    +-----------------+
    | PName           |
    +-----------------+
    | Slim Jeans      |
    | Rain Jacket     |
    | Printed T-shirt |
    | Polo T-shirt    |
    | Plain T-shirt   |
    | Black Jeans     |
    +-----------------+
    6 rows in set
    ```

    Text from Z to A. Compare letter by letter: Pr, Po, Pl.

**3.** In which order?

```sql
SELECT Name, Phone FROM CUSTOMER
ORDER BY Phone DESC;
```

??? success "Answer"

    ```text
    +-------+------------+
    | Name  | Phone      |
    +-------+------------+
    | Alice | 9000000105 |
    | Dave  | 9000000104 |
    | Carol | 9000000103 |
    | Bob   | 9000000102 |
    | Alice | 9000000101 |
    +-------+------------+
    5 rows in set
    ```

    The phone numbers are texts of the same length, so they sort like numbers.

**4.** In which order?

```sql
SELECT PName, Price FROM PRODUCT
WHERE Category = 'T-shirt'
ORDER BY Price DESC;
```

??? success "Answer"

    ```text
    +-----------------+-------+
    | PName           | Price |
    +-----------------+-------+
    | Polo T-shirt    |   899 |
    | Printed T-shirt |   699 |
    | Plain T-shirt   |   499 |
    +-----------------+-------+
    3 rows in set
    ```

    First `WHERE` chooses the rows, then `ORDER BY` sorts them.

**5.** In which order?

```sql
SELECT Email FROM CUSTOMER
ORDER BY Email;
```

??? success "Answer"

    ```text
    +-------------------+
    | Email             |
    +-------------------+
    | NULL              |
    | NULL              |
    | alice@example.com |
    | carol@example.com |
    | dave@example.com  |
    +-------------------+
    5 rows in set
    ```

    NULL comes first when the order is ascending.

**6.** In which order?

```sql
SELECT PName, Price * 2 AS Pair FROM PRODUCT
WHERE Price > 1000
ORDER BY Pair;
```

??? success "Answer"

    ```text
    +-------------+------+
    | PName       | Pair |
    +-------------+------+
    | Slim Jeans  | 2998 |
    | Black Jeans | 3598 |
    | Rain Jacket | 4998 |
    +-------------+------+
    3 rows in set
    ```

    You can sort by the alias.

### Two columns

**7.** In which order?

```sql
SELECT Name, City FROM CUSTOMER
ORDER BY Name, City;
```

??? success "Answer"

    ```text
    +-------+---------+
    | Name  | City    |
    +-------+---------+
    | Alice | Kochi   |
    | Alice | Pune    |
    | Bob   | Delhi   |
    | Carol | Pune    |
    | Dave  | Kolkata |
    +-------+---------+
    5 rows in set
    ```

    The two Alices have the same name, so the city decides: Kochi before Pune.

**8.** In which order?

```sql
SELECT City, Name FROM CUSTOMER
ORDER BY City DESC, Name;
```

??? success "Answer"

    ```text
    +---------+-------+
    | City    | Name  |
    +---------+-------+
    | Pune    | Alice |
    | Pune    | Carol |
    | Kolkata | Dave  |
    | Kochi   | Alice |
    | Delhi   | Bob   |
    +---------+-------+
    5 rows in set
    ```

    `DESC` holds only for `City`. Inside Pune the names go from A to Z.

**9.** In which order?

```sql
SELECT Size, Price FROM PRODUCT
ORDER BY Size, Price;
```

??? success "Answer"

    ```text
    +------+-------+
    | Size | Price |
    +------+-------+
    | L    |   699 |
    | L    |  1799 |
    | L    |  2499 |
    | M    |   499 |
    | M    |  1499 |
    | XL   |   899 |
    +------+-------+
    6 rows in set
    ```

    Sizes are texts: L, M, XL is the order of the alphabet, not of the sizes.

**10.** In which order?

```sql
SELECT ODate, OrderNo FROM ORDERS
ORDER BY ODate DESC, OrderNo DESC;
```

??? success "Answer"

    ```text
    +------------+---------+
    | ODate      | OrderNo |
    +------------+---------+
    | 2026-11-20 |    5006 |
    | 2026-11-14 |    5005 |
    | 2026-11-09 |    5004 |
    | 2026-11-05 |    5003 |
    | 2026-11-05 |    5002 |
    | 2026-11-02 |    5001 |
    +------------+---------+
    6 rows in set
    ```

    On 5 November there were two orders. The second column puts 5003 before 5002.

**11.** In which order?

```sql
SELECT Qty, ODate FROM ORDERS
ORDER BY Qty DESC, ODate;
```

??? success "Answer"

    ```text
    +------+------------+
    | Qty  | ODate      |
    +------+------------+
    |    3 | 2026-11-09 |
    |    2 | 2026-11-02 |
    |    2 | 2026-11-20 |
    |    1 | 2026-11-05 |
    |    1 | 2026-11-05 |
    |    1 | 2026-11-14 |
    +------+------------+
    6 rows in set
    ```

    The quantities fall: 3, 2, 2, 1, 1, 1. Inside the same quantity the dates rise.

**12.** In which order?

```sql
SELECT Category, PName FROM PRODUCT
ORDER BY Category DESC, PName;
```

??? success "Answer"

    ```text
    +----------+-----------------+
    | Category | PName           |
    +----------+-----------------+
    | T-shirt  | Plain T-shirt   |
    | T-shirt  | Polo T-shirt    |
    | T-shirt  | Printed T-shirt |
    | Jeans    | Black Jeans     |
    | Jeans    | Slim Jeans      |
    | Jacket   | Rain Jacket     |
    +----------+-----------------+
    6 rows in set
    ```

    T-shirt, Jeans, Jacket. Je comes after Ja, so here it stands before it.

**Two columns, in steps.** Sort by the first column only. Draw a line between the groups with different values. Then sort inside each group by the second column. A group of one row is ready.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
