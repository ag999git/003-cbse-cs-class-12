# Online for 11.11: changing the data

*Chapter 11 · section 11.11. Twelve changes to write, and eight dangerous commands to judge.*

![What is left after DELETE, ALTER TABLE ... DROP and DROP TABLE](../../assets/images/ch11/c11-left-v1.png){ width="680" }

*Figure 11.8 of the book, larger: three ways to remove something, and what is left.*

## Practice: twelve changes

First choose the command: `UPDATE`, `DELETE` or `ALTER TABLE`. Then write it. Every task begins with the tables as they are printed in the book.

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

**1.** Bob has an e-mail address now: bob@example.com.

??? success "Answer"

    ```sql
    UPDATE CUSTOMER
    SET Email = 'bob@example.com'
    WHERE CustID = 'C102';
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

    A value changes. The key finds exactly one customer; the name would do here, but there may be a second Bob tomorrow.

**2.** The Rain Jacket becomes ₹200 cheaper.

??? success "Answer"

    ```sql
    UPDATE PRODUCT
    SET Price = Price - 200
    WHERE PName = 'Rain Jacket';
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

    On the right side stands the old price. It is 2299 now.

**3.** Order 5004 was cancelled.

??? success "Answer"

    ```sql
    DELETE FROM ORDERS
    WHERE OrderNo = 5004;
    ```

    ```text
    Query OK, 1 row affected
    ```

    The whole row goes. There is no star after `DELETE`.

**4.** The store wants to keep the colour of every product.

??? success "Answer"

    ```sql
    ALTER TABLE PRODUCT ADD Colour VARCHAR(10);
    ```

    A new column is a change of the design. The colours themselves are written later, with `UPDATE`.

**5.** Every product becomes ₹20 dearer.

??? success "Answer"

    ```sql
    UPDATE PRODUCT
    SET Price = Price + 20;
    ```

    ```text
    Query OK, 6 rows affected
    Rows matched: 6  Changed: 6  Warnings: 0
    ```

    Here the missing `WHERE` is **right**: the change is meant for all.

**6.** Order 5006 is for 3 pieces, not for 2.

??? success "Answer"

    ```sql
    UPDATE ORDERS
    SET Qty = 3
    WHERE OrderNo = 5006;
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

    One value in one row.

**7.** The store no longer wants to keep the sizes.

??? success "Answer"

    ```sql
    ALTER TABLE PRODUCT DROP Size;
    ```

    A column goes: `ALTER TABLE`. `DELETE` cannot remove a column.

**8.** All orders before 5 November are to be removed.

??? success "Answer"

    ```sql
    DELETE FROM ORDERS
    WHERE ODate < '2026-11-05';
    ```

    ```text
    Query OK, 1 row affected
    ```

    Only order 5001. With `<=` the two orders of 5 November would go too.

**9.** Dave does not want his e-mail address to be stored any longer.

??? success "Answer"

    ```sql
    UPDATE CUSTOMER
    SET Email = NULL
    WHERE CustID = 'C104';
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

    The trap: "remove" sounds like `DELETE`, but that would remove Dave himself. One value is emptied with `UPDATE`.

**10.** Names of up to 30 letters must fit. A name must still be given.

??? success "Answer"

    ```sql
    ALTER TABLE CUSTOMER MODIFY Name VARCHAR(30) NOT NULL;
    ```

    The type is a part of the design. `NOT NULL` must be written again.

**11.** Slim Jeans now come in size L and cost ₹1399.

??? success "Answer"

    ```sql
    UPDATE PRODUCT
    SET Size = 'L', Price = 1399
    WHERE PCode = 'P204';
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

    Two columns in one command, with a comma, and `SET` only once.

**12.** Black Jeans are no longer sold.

??? success "Answer"

    ```sql
    DELETE FROM PRODUCT
    WHERE PCode = 'P205';
    ```

    ```text
    Query OK, 1 row affected
    ```

    This works, because no order points to P205. For P201 MySQL would refuse: a foreign key constraint fails.

## Practice: how many rows would it change?

Eight commands. None of them gives an error, and none does what the writer meant. Say **how many rows** each changes or removes, and write it correctly.

**1.** *Meant:* Remove order 5003.

```sql
DELETE FROM ORDERS;
```

??? success "Answer"

    **6 rows.** Without `WHERE` all the orders are gone.

    ```text
    Query OK, 6 rows affected
    ```

    **Right** (1 row):

    ```sql
    DELETE FROM ORDERS
    WHERE OrderNo = 5003;
    ```

**2.** *Meant:* Slim Jeans now cost ₹999.

```sql
UPDATE PRODUCT
SET Price = 999;
```

??? success "Answer"

    **6 rows.** Every product costs ₹999 now, the jacket too.

    ```text
    Query OK, 6 rows affected
    Rows matched: 6  Changed: 6  Warnings: 0
    ```

    **Right** (1 row):

    ```sql
    UPDATE PRODUCT
    SET Price = 999
    WHERE PCode = 'P204';
    ```

**3.** *Meant:* Alice from Kochi has moved to Mumbai.

```sql
UPDATE CUSTOMER
SET City = 'Mumbai'
WHERE Name = 'Alice';
```

??? success "Answer"

    **2 rows.** There are two Alices. A name does not find one person; the primary key does.

    ```text
    Query OK, 2 rows affected
    Rows matched: 2  Changed: 2  Warnings: 0
    ```

    **Right** (1 row):

    ```sql
    UPDATE CUSTOMER
    SET City = 'Mumbai'
    WHERE CustID = 'C101';
    ```

**4.** *Meant:* Remove order 5001 of customer C101.

```sql
DELETE FROM ORDERS
WHERE CustID = 'C101';
```

??? success "Answer"

    **2 rows.** Order 5003 of the same customer has gone as well.

    ```text
    Query OK, 2 rows affected
    ```

    **Right** (1 row):

    ```sql
    DELETE FROM ORDERS
    WHERE OrderNo = 5001;
    ```

**5.** *Meant:* Write 'none' where the e-mail address is missing.

```sql
UPDATE CUSTOMER
SET Email = 'none'
WHERE Email = NULL;
```

??? success "Answer"

    **No row.** Too few rows are a mistake as well. `= NULL` is never true.

    ```text
    Query OK, 0 rows affected
    Rows matched: 0  Changed: 0  Warnings: 0
    ```

    **Right** (2 rows):

    ```sql
    UPDATE CUSTOMER
    SET Email = 'none'
    WHERE Email IS NULL;
    ```

**6.** *Meant:* T-shirts of size L become ₹100 cheaper.

```sql
UPDATE PRODUCT
SET Price = Price - 100
WHERE Size = 'L' OR Category = 'T-shirt';
```

??? success "Answer"

    **5 rows.** Both must be true: `AND`. With `OR` the jacket and the Black Jeans become cheaper too.

    ```text
    Query OK, 5 rows affected
    Rows matched: 5  Changed: 5  Warnings: 0
    ```

    **Right** (1 row):

    ```sql
    UPDATE PRODUCT
    SET Price = Price - 100
    WHERE Size = 'L' AND Category = 'T-shirt';
    ```

**7.** *Meant:* Remove the orders of more than 2 pieces.

```sql
DELETE FROM ORDERS
WHERE Qty >= 2;
```

??? success "Answer"

    **3 rows.** "More than 2" does not include the 2.

    ```text
    Query OK, 3 rows affected
    ```

    **Right** (1 row):

    ```sql
    DELETE FROM ORDERS
    WHERE Qty > 2;
    ```

**8.** *Meant:* Order 5002 of 5 November is for 2 pieces.

```sql
UPDATE ORDERS
SET Qty = 2
WHERE ODate = '2026-11-05';
```

??? success "Answer"

    **2 rows.** Two orders came on that day.

    ```text
    Query OK, 2 rows affected
    Rows matched: 2  Changed: 2  Warnings: 0
    ```

    **Right** (1 row):

    ```sql
    UPDATE ORDERS
    SET Qty = 2
    WHERE OrderNo = 5002;
    ```

## Before you change a table that matters

1. Write the condition into a `SELECT` first: `SELECT * FROM ORDERS WHERE OrderNo = 5003;`
2. Look at the rows. Are they exactly those that should change?
3. Now write `UPDATE` or `DELETE` with the **same** condition.
4. Read the answer: how many rows? Is it the number you saw?

**Do programs warn you?** Older versions of MySQL Workbench (8.0) refuse an `UPDATE` or `DELETE` without a key in its condition; this is called *safe updates*. The new MySQL Workbench and the `mysql>` prompt do not: we tried both, and the command runs at once. So the four steps are your only protection.

**Something went wrong while practising?** Load the store again: `source C:/sql/store.sql` ([how](../../get-started/mysql-first-ten-minutes.md#load-store)).

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
