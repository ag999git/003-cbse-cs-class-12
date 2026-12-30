# Online for 13.2: connecting

*Chapter 13 · section 13.2. Your own database, ten error messages with their cures, and `connect()` for eight exam questions.*

## Step by step: your own database {#own-database}

[Make your own database](make-your-own-database.md), and use it from Python: first at the `mysql>` prompt, then with one whole Python program.

![Who does what: from the connector to the data](../../assets/images/ch13/c13-who-v2.png){ width="680" }

*Figure 13.4 of the book, larger. When a message comes, ask first: which of these four was at work?*

## Explained: ten error messages and their cures {#errors}

Python's message can be twenty lines long. **Read the last line first.** Then look at the last line number of **your own** file: there the program stopped. Each message below was caused on purpose; long ones stand on two or more lines here.

### While connecting

**1. No module**

```text
ModuleNotFoundError: No module named 'mysql'
```

- **Comes from a line like:** `import mysql.connector`
- **Why:** This Python has no connector.
- **Cure:** `pip install mysql-connector-python`. Installed already? Then the computer has two Pythons: [how to find out](../../get-started/connect-python-to-mysql.md#p-pm-no-module).

**2. 1045: Access denied**

```text
mysql.connector.errors.ProgrammingError: 1045 (28000): Access
denied for user 'root'@'localhost' (using password: YES)
```

- **Comes from a line like:** `password="your_password"`
- **Why:** MySQL answered, but the user or the password is wrong. Often `your_password` is still in the program.
- **Cure:** Log in at the `mysql>` prompt. The password that works there belongs into your program.

**3. 1049: Unknown database**

```text
mysql.connector.errors.ProgrammingError: 1049 (42000): Unknown
database 'stor'
```

- **Comes from a line like:** `database="Stor"`
- **Why:** MySQL has no database of this name.
- **Cure:** `SHOW DATABASES;` at the prompt shows the names. Correct the name, or [load the store](more-13-1-python-as-client.md#download).

**4. 2003: Can't connect**

```text
… 2003 … Can't connect to MySQL server on 'localhost:3306' …
```

- **Comes from a line like:** `host="localhost"`
- **Why:** Nobody answers: the server is not running, or `localhost` is misspelt.
- **Cure:** Look at the spelling. Then [start the server](../../get-started/mysql-when-things-go-wrong.md#p-my-service).

### While executing a query

**5. 1146: Table doesn't exist**

```text
mysql.connector.errors.ProgrammingError: 1146 (42S02): Table
'store.products' doesn't exist
```

- **Comes from a line like:** `query = "SELECT * FROM PRODUCTS"`
- **Why:** You are connected, but the table has another name.
- **Cure:** `SHOW TABLES;` shows the names. Here it is `PRODUCT`, without S.

**6. 1054: Unknown column**

```text
mysql.connector.errors.ProgrammingError: 1054 (42S22): Unknown
column 'Cost' in 'field list'
```

- **Comes from a line like:** `query = "SELECT Cost FROM PRODUCT"`
- **Why:** The table has no column of this name.
- **Cure:** `DESCRIBE PRODUCT;` shows the columns. Here it is `Price`.

**7. 1064: SQL syntax**

```text
mysql.connector.errors.ProgrammingError: 1064 (42000): You
have an error in your SQL syntax; check the manual that
corresponds to your MySQL server version for the right syntax
to use near 'FORM PRODUCT' at line 1
```

- **Comes from a line like:** `query = "SELECT * FORM PRODUCT"`
- **Why:** The Python is correct; the SQL in the string is not.
- **Cure:** Look at the words after *near*, and at the word **before** them. Try the query alone at the `mysql>` prompt.

### While working with the rows

**8. The cursor has no commit**

```text
AttributeError: '…Cursor…' object has no attribute 'commit'
```

- **Comes from a line like:** `cur.commit()`
- **Why:** `commit()` belongs to the connection.
- **Cure:** `con.commit()`.

**9. None**

```text
TypeError: 'NoneType' object is not subscriptable
```

- **Comes from a line like:** `print(row[1])`
- **Why:** No row was found, so `fetchone()` gave `None`, and `None` has no index.
- **Cure:** Ask first: `if row is None:`.

**10. Not a tuple**

```text
mysql.connector.errors.ProgrammingError: Could not process
parameters: str(Pune), it must be of type list, tuple or dict
```

- **Comes from a line like:** `cur.execute(query, (city))`
- **Why:** The comma is missing: `(city)` is only a string in brackets.
- **Cure:** `cur.execute(query, (city,))`.

**Is there a number?** With a number, such as 1049 or 2003, the trouble is between your program and MySQL: look at the four facts of `connect()`, or at the SQL. Without a number, as in `TypeError`, look at the Python.

## Practice: connect() for eight exam questions {#practice}

From each question, write **only the line with `connect()`**. The question also names a table. It does not belong in `connect()`: don't let it mislead you.

**1.** The table `TREE` is in the MySQL database `FOREST`. Username is `root`, password is `leaf`, host is `localhost`.

??? success "Answer"

    ```python
    con = mysql.connector.connect(host="localhost",
        user="root", password="leaf",
        database="FOREST")
    ```

    All four facts, letter by letter.

**2.** Alice has created a table `ALBUM` in the database `PHOTOS`. Write a program to display its records. Note the following: username `root`; password `click2026`; host `localhost`.

??? success "Answer"

    ```python
    con = mysql.connector.connect(host="localhost",
        user="root", password="click2026",
        database="PHOTOS")
    ```

    `PHOTOS` is the database, `ALBUM` the table.

**3.** Host: `localhost`, database: `HOSTEL`, user: `warden`, password: `Room12`. The table is `ROOM`.

??? success "Answer"

    ```python
    con = mysql.connector.connect(host="localhost",
        user="warden", password="Room12",
        database="HOSTEL")
    ```

    The user is not always `root`.

**4.** MySQL runs on the same computer as the program. User `root`, password `2026`. The table `MATCHES` is in the database `CRICKET`.

??? success "Answer"

    ```python
    con = mysql.connector.connect(host="localhost",
        user="root", password="2026",
        database="CRICKET")
    ```

    "The same computer" is `localhost`. The password looks like a number, but it stands in quotes: a password is text.

**5.** Bob wants to add a record to the table `BOAT`. The password of the user `captain` is `Sea@Blue`. The database is `HARBOUR`, on the host `localhost`.

??? success "Answer"

    ```python
    con = mysql.connector.connect(host="localhost",
        user="captain", password="Sea@Blue",
        database="HARBOUR")
    ```

    Special signs such as `@` are copied as they stand.

**6.** Write a function `ShowAll()` that displays the table `SHOP` of the database `MARKET`. Host `localhost`, user `admin`, password `admin`.

??? success "Answer"

    ```python
    con = mysql.connector.connect(host="localhost",
        user="admin", password="admin",
        database="MARKET")
    ```

    User and password can be the same word. Inside a function, the line is the same, only indented.

**7.** The username is `root`, and there is **no password**. The host is `localhost`; the table `SEED` is in the database `FARM`.

??? success "Answer"

    ```python
    con = mysql.connector.connect(host="localhost",
        user="root", password="",
        database="FARM")
    ```

    No password: an empty string, `""`.

**8.** Database `bakery`, table `CAKE`, password `Oven 9` (with a space), user `baker`, host `localhost`.

??? success "Answer"

    ```python
    con = mysql.connector.connect(host="localhost",
        user="baker", password="Oven 9",
        database="bakery")
    ```

    The space belongs to the password.

**Another order is right too:** `connect()` finds each value by its name. So `database=` may come first.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
