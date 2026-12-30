# Online for 13.3: fetching

*Chapter 13 · section 13.3. Watch the rows move out of the cursor, and then say fifteen times what a program gets back.*

## See it: which rows are left? {#see-it}

The program has executed `SELECT PCode, PName, Price FROM PRODUCT`. Six rows wait in the cursor. Press a button, and watch two things: **which rows are left**, and **what Python prints**.

<div class="c11box" id="c13-fetch">
<noscript>This part needs JavaScript. The picture below shows the same with three rows.</noscript>
</div>

**Try these four**

**1.** Press *fetchone()* twice and then *fetchall()*. How many rows are in the list?

??? success "Answer"

    **Four.** `fetchall()` gives all the rows that are **left**, not all the rows of the table.

**2.** Start again. Press *fetchall()* twice. What does the second call give?

??? success "Answer"

    An empty list, `[]`. The first call took everything.

**3.** Start again. Press *fetchone()* seven times. What does the seventh call give?

??? success "Answer"

    `None`. There are only six rows.

**4.** Did the table in MySQL lose any rows?

??? success "Answer"

    No. Fetching brings a **copy** of the rows into your program. The table stays as it is.

![The same three rows: fetchone gives one tuple at each call, fetchall gives one list](../../assets/images/ch13/c13-fetch-v1.png){ width="680" }

*Figure 13.8 of the book, larger.*

!!! warning "Unread result found"

    Rows still wait, and your program executes the next query with the same cursor. Then it stops with `Unread result found`. Fetch all the rows of the first query before you execute the second.

## Practice: what does the program get back? {#practice}

Every program begins in the same way, up to `cur = con.cursor()`. Only the next lines are shown. Say **what `x` is**: a list, a tuple, `None` or a number, **and what is in it**.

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

**1.** One product costs more than ₹2000.

```python
cur.execute("SELECT PCode, Price FROM PRODUCT WHERE Price > 2000")
x = cur.fetchall()
```

??? success "Answer"

    `[('P206', 2499)]`

    A **list** with one tuple. `fetchall()` gives a list even for one row.

**2.** The same query, another function.

```python
cur.execute("SELECT PCode, Price FROM PRODUCT WHERE Price > 2000")
x = cur.fetchone()
```

??? success "Answer"

    `('P206', 2499)`

    A **tuple**: the row itself, without a list round it.

**3.** No product costs more than ₹5000.

```python
cur.execute("SELECT PCode, Price FROM PRODUCT WHERE Price > 5000")
x = cur.fetchall()
```

??? success "Answer"

    `[]`

    An **empty list**. A loop over it does nothing.

**4.** The same query, another function.

```python
cur.execute("SELECT PCode, Price FROM PRODUCT WHERE Price > 5000")
x = cur.fetchone()
```

??? success "Answer"

    `None`

    **`None`**: there is no row to hand over.

**5.** Only one column is asked for.

```python
cur.execute("SELECT Price FROM PRODUCT WHERE PCode = 'P206'")
x = cur.fetchone()
```

??? success "Answer"

    `(2499,)`

    A **tuple** with one value. The comma shows that it is a tuple.

**6.** The same, with an index.

```python
cur.execute("SELECT Price FROM PRODUCT WHERE PCode = 'P206'")
x = cur.fetchone()[0]
```

??? success "Answer"

    `2499`

    A **number**. Index 0 takes the value out of the tuple.

**7.** A function of SQL.

```python
cur.execute("SELECT COUNT(*) FROM CUSTOMER")
x = cur.fetchone()
```

??? success "Answer"

    `(5,)`

    A **tuple**. The answer of `COUNT(*)` is a row too, with one value.

**8.** The same function, fetched in the other way.

```python
cur.execute("SELECT COUNT(*) FROM CUSTOMER")
x = cur.fetchall()
```

??? success "Answer"

    `[(5,)]`

    A **list** with one tuple with one value. To reach the number: `x[0][0]`.

**9.** How many rows?

```python
cur.execute("SELECT * FROM ORDERS")
rows = cur.fetchall()
x = len(rows)
```

??? success "Answer"

    `6`

    A **number**: the length of the list is the number of rows.

**10.** How long is one row?

```python
cur.execute("SELECT * FROM ORDERS")
row = cur.fetchone()
x = len(row)
```

??? success "Answer"

    `5`

    A **number**: the length of a tuple is the number of **columns**.

**11.** Three products cost less than ₹1000.

```python
cur.execute("SELECT PCode FROM PRODUCT WHERE Price < 1000")
first = cur.fetchone()
x = cur.fetchall()
```

??? success "Answer"

    `[('P202',), ('P203',)]`

    A **list** with the two rows that are left.

**12.** First all, then one.

```python
cur.execute("SELECT PCode FROM PRODUCT WHERE Price < 1000")
rows = cur.fetchall()
x = cur.fetchone()
```

??? success "Answer"

    `None`

    **`None`**: `fetchall()` has taken every row.

**13.** After the fetching.

```python
cur.execute("SELECT * FROM CUSTOMER WHERE City = 'Pune'")
rows = cur.fetchall()
x = cur.rowcount
```

??? success "Answer"

    `2`

    A **number**: two customers live in Pune.

**14.** Two indexes.

```python
cur.execute("SELECT OrderNo, Qty FROM ORDERS WHERE Qty > 1")
rows = cur.fetchall()
x = rows[1][1]
```

??? success "Answer"

    `3`

    A **number**: the second row, and in it the second value. Order 5004 has 3 pieces.

**15.** Bob has given no e-mail address.

```python
cur.execute("SELECT Name, Email FROM CUSTOMER WHERE CustID = 'C102'")
row = cur.fetchone()
x = row[1]
```

??? success "Answer"

    `None`

    **`None`**, but for another reason than in 4. The row is there, and its `Email` is NULL.

**Three questions to ask each time:** `fetchall()` or `fetchone()`? Is any row left? Is there an index at the end?

<script type="application/json" id="c13-products">[["P201", "Plain T-shirt", 499], ["P202", "Printed T-shirt", 699], ["P203", "Polo T-shirt", 899], ["P204", "Slim Jeans", 1499], ["P205", "Black Jeans", 1799], ["P206", "Rain Jacket", 2499]]</script>
<script src="../../../assets/javascripts/ch13-see.js"></script>

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
