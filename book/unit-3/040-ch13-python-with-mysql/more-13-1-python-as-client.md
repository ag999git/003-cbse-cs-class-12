# Online for 13.1: get ready, and the eight steps

*Chapter 13 · section 13.1. Put the store on your computer, install the connector, and then bring six mixed-up programs into order.*

## Download: the store's three tables {#download}

The programs of the chapter work with the database `Store`. One file makes it, with its three tables and all their rows: [store.sql](../../assets/sql/store.sql){ download="store.sql" }

1. Put the file into the folder `C:\sql`.
2. Open **MySQL 8.4 Command Line Client** and log in.
3. At the `mysql>` prompt type:

```text
source C:/sql/store.sql
```

**Your rows are not those of the book any more?** Some programs change a price or delete a product. Load the file again, and the first rows are back. More help: [Load the store's tables](../../get-started/mysql-first-ten-minutes.md#load-store).

## Guide: install the connector, and test it {#guide}

[Connect Python to MySQL, step by step](../../get-started/connect-python-to-mysql.md) shows every screen. It ends with a program that prints the six products of the store. You do this **once** on each computer.

## Practice: six mixed-up programs {#practice}

The lines of each program are in the wrong order. Write the letters in the right order. Think of the eight steps: **import, connect, cursor, query, execute, commit or fetch, display, close.**

**1.** The program shows the names of the customers in Pune.

```text
A   con.close()
B   rows = cur.fetchall()
C   con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
D   cur.execute(query)
E   import mysql.connector
F   cur = con.cursor()
G   query = "SELECT * FROM CUSTOMER WHERE City = 'Pune'"
H   for row in rows:
        print(row[1])
```

??? success "Answer"

    **E · C · F · G · D · B · H · A**

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    query = "SELECT * FROM CUSTOMER WHERE City = 'Pune'"
    cur.execute(query)
    rows = cur.fetchall()
    for row in rows:
        print(row[1])
    con.close()
    ```

    *Output:*

    ```text
    Carol
    Alice
    ```

    The query may also stand earlier: anywhere before `cur.execute(query)`.

**2.** The program shows how many orders there are.

```text
A   cur = con.cursor()
B   rows = cur.fetchall()
C   cur.execute(query)
D   con.close()
E   con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
F   query = "SELECT * FROM ORDERS"
G   import mysql.connector
H   print("Orders:", len(rows))
```

??? success "Answer"

    **G · E · A · F · C · B · H · D**

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    query = "SELECT * FROM ORDERS"
    cur.execute(query)
    rows = cur.fetchall()
    print("Orders:", len(rows))
    con.close()
    ```

    *Output:*

    ```text
    Orders: 6
    ```

    Here one `print()` is enough, so there is no loop.

**3.** The program only tests the connection. It has no query and no cursor.

```text
A   con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
B   print("Open:", con.is_connected())
C   import mysql.connector
D   print("Open:", con.is_connected())
E   con.close()
```

??? success "Answer"

    **C · A · B · E · D** B and D may change places: they are equal.

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    print("Open:", con.is_connected())
    con.close()
    print("Open:", con.is_connected())
    ```

    *Output:*

    ```text
    Open: True
    Open: False
    ```

    Two lines are the same. The first `print()` comes before `con.close()`, the second after it: `True`, then `False`.

**4.** The program shows the products that cost more than ₹1500.

```text
A   rows = cur.fetchall()
B   query = "SELECT * FROM PRODUCT WHERE Price > 1500"
C   for row in rows:
        print(row[1], row[4])
D   con.close()
E   import mysql.connector
F   cur.execute(query)
G   con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
H   cur = con.cursor()
```

??? success "Answer"

    **E · G · H · B · F · A · D · C**

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    query = "SELECT * FROM PRODUCT WHERE Price > 1500"
    cur.execute(query)
    rows = cur.fetchall()
    con.close()
    for row in rows:
        print(row[1], row[4])
    ```

    *Output:*

    ```text
    Black Jeans 1799
    Rain Jacket 2499
    ```

    Did you close the connection **after** the loop? That is right too. Once the rows are fetched, they are in your program.

**5.** The program changes the price of the product P206. (It needs `commit()`, section 13.4.)

```text
A   query = "UPDATE PRODUCT SET Price = 2299 WHERE PCode = 'P206'"
B   cur.execute(query)
C   con.close()
D   con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
E   cur = con.cursor()
F   print(cur.rowcount, "changed")
G   import mysql.connector
H   con.commit()
```

??? success "Answer"

    **G · D · E · A · B · H · F · C**

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    query = "UPDATE PRODUCT SET Price = 2299 WHERE PCode = 'P206'"
    cur.execute(query)
    con.commit()
    print(cur.rowcount, "changed")
    con.close()
    ```

    *Output:*

    ```text
    1 changed
    ```

    `con.commit()` stands after `cur.execute(query)` and before `con.close()`. The `print()` may also come before the commit.

**6.** The program deletes order 5006, and then shows the numbers of the orders that are left.

```text
A   cur.execute("SELECT * FROM ORDERS")
B   import mysql.connector
C   con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
D   con.commit()
E   cur.execute("DELETE FROM ORDERS WHERE OrderNo = 5006")
F   con.close()
G   cur = con.cursor()
H   rows = cur.fetchall()
I   for row in rows:
        print(row[0])
```

??? success "Answer"

    **B · C · G · E · D · A · H · I · F**

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    cur.execute("DELETE FROM ORDERS WHERE OrderNo = 5006")
    con.commit()
    cur.execute("SELECT * FROM ORDERS")
    rows = cur.fetchall()
    for row in rows:
        print(row[0])
    con.close()
    ```

    *Output:*

    ```text
    5001
    5002
    5003
    5004
    5005
    ```

    One cursor executes two statements, one after the other. First the change with its commit, then the `SELECT` with its fetching.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
