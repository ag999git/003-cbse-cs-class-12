"""Chapter 13 online: the pages of sections 13.1, 13.2 and 13.3 (30 Dec 2026; online plan O13-1 to O13-4).
Every program is run while the page is made, also those with a mistake.
Run:  py -3.12 -X utf8 tools/ch13_pages_a.py [13.1 ...]   (from the repository folder)."""
import json
import random
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

from ch11_common import three_tables
from ch13_common import P, box, code, fig, fold, head, item, make, ok, quick, run, write

CON = '''con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")'''
START = f'import mysql.connector\n{CON}\ncur = con.cursor()\n'
GUIDE = '../../get-started/connect-python-to-mysql.md'
PRODUCTS = 'SELECT PCode, PName, Price FROM PRODUCT;'


def scripts(srv):
    rows = [[r[0], r[1], r[4]] for r in P.tables()['store', 'product']]
    ok(len(rows) == 6)
    return f'\n<script type="application/json" id="c13-products">{json.dumps(rows)}</script>\n<script src="../../../assets/javascripts/ch13-see.js"></script>\n'


# ------------------------------------------------------------------ 13.1
def p1(srv):
    t = head('Online for 13.1: get ready, and the eight steps', '13.1', 'Put the store on your computer, install the connector, and then bring six mixed-up programs into order.')
    t += f'''## Download: the store's three tables {{#download}}

The programs of the chapter work with the database `Store`. One file makes it, with its three tables and all their rows: [store.sql](../../assets/sql/store.sql){{ download="store.sql" }}

1. Put the file into the folder `C:\\sql`.
2. Open **MySQL 8.4 Command Line Client** and log in.
3. At the `mysql>` prompt type:

```text
source C:/sql/store.sql
```

**Your rows are not those of the book any more?** Some programs change a price or delete a product. Load the file again, and the first rows are back. More help: [Load the store's tables](../../get-started/mysql-first-ten-minutes.md#load-store).

## Guide: install the connector, and test it {{#guide}}

[Connect Python to MySQL, step by step]({GUIDE}) shows every screen. It ends with a program that prints the six products of the store. You do this **once** on each computer.

## Practice: six mixed-up programs {{#practice}}

The lines of each program are in the wrong order. Write the letters in the right order. Think of the eight steps: **import, connect, cursor, query, execute, commit or fetch, display, close.**

'''
    show = 'for row in rows:\n    print({})'
    items = [
        ('The program shows the names of the customers in Pune.', ['import mysql.connector', CON, 'cur = con.cursor()', "query = \"SELECT * FROM CUSTOMER WHERE City = 'Pune'\"", 'cur.execute(query)', 'rows = cur.fetchall()', show.format('row[1]'), 'con.close()'], False,
         'The query may also stand earlier: anywhere before `cur.execute(query)`.'),
        ('The program shows how many orders there are.', ['import mysql.connector', CON, 'cur = con.cursor()', 'query = "SELECT * FROM ORDERS"', 'cur.execute(query)', 'rows = cur.fetchall()', 'print("Orders:", len(rows))', 'con.close()'], False,
         'Here one `print()` is enough, so there is no loop.'),
        ('The program only tests the connection. It has no query and no cursor.', ['import mysql.connector', CON, 'print("Open:", con.is_connected())', 'con.close()', 'print("Open:", con.is_connected())'], False,
         'Two lines are the same. The first `print()` comes before `con.close()`, the second after it: `True`, then `False`.'),
        ('The program shows the products that cost more than ₹1500.', ['import mysql.connector', CON, 'cur = con.cursor()', 'query = "SELECT * FROM PRODUCT WHERE Price > 1500"', 'cur.execute(query)', 'rows = cur.fetchall()', 'con.close()', show.format('row[1], row[4]')], False,
         'Did you close the connection **after** the loop? That is right too. Once the rows are fetched, they are in your program.'),
        ('The program changes the price of the product P206. (It needs `commit()`, section 13.4.)', ['import mysql.connector', CON, 'cur = con.cursor()', "query = \"UPDATE PRODUCT SET Price = 2299 WHERE PCode = 'P206'\"", 'cur.execute(query)', 'con.commit()', 'print(cur.rowcount, "changed")', 'con.close()'], True,
         '`con.commit()` stands after `cur.execute(query)` and before `con.close()`. The `print()` may also come before the commit.'),
        ('The program deletes order 5006, and then shows the numbers of the orders that are left.', ['import mysql.connector', CON, 'cur = con.cursor()', 'cur.execute("DELETE FROM ORDERS WHERE OrderNo = 5006")', 'con.commit()', 'cur.execute("SELECT * FROM ORDERS")', 'rows = cur.fetchall()', show.format('row[0]'), 'con.close()'], True,
         'One cursor executes two statements, one after the other. First the change with its commit, then the `SELECT` with its fetching.')]
    for i, (what, parts, changes, why) in enumerate(items, 1):
        srv.fresh()
        out = run('\n'.join(parts), changes=changes)
        rnd = random.Random(1300 + i)
        while True:
            mix = parts[:]
            rnd.shuffle(mix)
            if all(a != b for a, b in zip(mix, parts)):
                break
        used, order = set(), []
        for p in parts:                                   # equal lines: the first free letter
            k = next(j for j, m in enumerate(mix) if m == p and j not in used)
            used.add(k)
            order.append(chr(65 + k))
        lines = '\n'.join(chr(65 + j) + '   ' + m.replace('\n', '\n    ') for j, m in enumerate(mix))
        twice = [chr(65 + j) for j, m in enumerate(mix) if mix.count(m) > 1]
        extra = f' {" and ".join(twice)} may change places: they are equal.' if twice else ''
        t += f'**{i}.** {what}\n\n```text\n{lines}\n```\n\n' + fold(f'**{" · ".join(order)}**{extra}\n\n' + code('\n'.join(parts)) + '*Output:*\n\n' + box(out) + why)
    ok(len(items) == 6)
    srv.dirty = True
    write('more-13-1-python-as-client.md', t)


# ------------------------------------------------------------------ 13.2
def last(src, name='program.py', opts=()):
    """The last line of a program that cannot connect; run as a program of its own"""
    with tempfile.TemporaryDirectory() as d:
        Path(d, name).write_text(src + '\n', encoding='utf-8')
        p = subprocess.run([sys.executable, *opts, name], capture_output=True, text=True, cwd=d, timeout=30)
    return p.stderr.strip().split('\n')[-1]


def p2(srv):
    t = head('Online for 13.2: connecting', '13.2', 'Your own database, ten error messages with their cures, and `connect()` for eight exam questions.')
    t += '''## Step by step: your own database {#own-database}

[Make your own database](make-your-own-database.md), and use it from Python: first at the `mysql>` prompt, then with one whole Python program.

''' + fig('c13-who-v2.png', 'Who does what: from the connector to the data', 'Figure 13.4 of the book, larger. When a message comes, ask first: which of these four was at work?')
    t += '''## Explained: ten error messages and their cures {#errors}

Python's message can be twenty lines long. **Read the last line first.** Then look at the last line number of **your own** file: there the program stopped. Each message below was caused on purpose; long ones stand on two or more lines here.

'''
    srv.fresh()
    test = f'import mysql.connector\n{CON}'
    Q = START + 'query = "{}"\ncur.execute(query)\n'
    msgs = []

    def err(title, line, msg, why, cure):
        msgs.append((title, msg, line, why, cure))

    def got(src):
        k, out = quick(src)
        ok(k == 'error', (src, out))
        return out[-1]
    err('No module', 'import mysql.connector', last(test, opts=('-I', '-S')), 'This Python has no connector.', f'`pip install mysql-connector-python`. Installed already? Then the computer has two Pythons: [how to find out]({GUIDE}#p-pm-no-module).')
    err('Access denied', 'password="your_password"', got(test.replace('your_password', 'wrong_password')), 'MySQL answered, but the user or the password is wrong. Often `your_password` is still in the program.', 'Log in at the `mysql>` prompt. The password that works there belongs into your program.')
    err('Unknown database', 'database="Stor"', got(test.replace('"Store"', '"Stor"')), 'MySQL has no database of this name.', '`SHOW DATABASES;` at the prompt shows the names. Correct the name, or [load the store](more-13-1-python-as-client.md#download).')
    m = last(test.replace('host="localhost"', 'host="localhost", port=3399'))
    ok('2003' in m and "Can't connect to MySQL server on 'localhost:3399'" in m, m)
    err('Can\'t connect', 'host="localhost"', "… 2003 … Can't connect to MySQL server on 'localhost:3306' …", 'Nobody answers: the server is not running, or `localhost` is misspelt.', 'Look at the spelling. Then [start the server](../../get-started/mysql-when-things-go-wrong.md#p-my-service).')
    err('Table doesn\'t exist', 'query = "SELECT * FROM PRODUCTS"', got(Q.format('SELECT * FROM PRODUCTS')), 'You are connected, but the table has another name.', '`SHOW TABLES;` shows the names. Here it is `PRODUCT`, without S.')
    err('Unknown column', 'query = "SELECT Cost FROM PRODUCT"', got(Q.format('SELECT Cost FROM PRODUCT')), 'The table has no column of this name.', '`DESCRIBE PRODUCT;` shows the columns. Here it is `Price`.')
    err('SQL syntax', 'query = "SELECT * FORM PRODUCT"', got(Q.format('SELECT * FORM PRODUCT')), 'The Python is correct; the SQL in the string is not.', 'Look at the words after *near*, and at the word **before** them. Try the query alone at the `mysql>` prompt.')
    err('The cursor has no commit', 'cur.commit()', re.sub(r"'\w*MySQL\w*'", "'…Cursor…'", got(Q.format("UPDATE PRODUCT SET Price = 1 WHERE PCode = 'P999'") + 'cur.commit()')), '`commit()` belongs to the connection.', '`con.commit()`.')
    err('None', 'print(row[1])', got(Q.format("SELECT * FROM PRODUCT WHERE PCode = 'P999'") + 'row = cur.fetchone()\nprint(row[1])'), 'No row was found, so `fetchone()` gave `None`, and `None` has no index.', 'Ask first: `if row is None:`.')
    err('Not a tuple', 'cur.execute(query, (city))', got(START + 'city = "Pune"\nquery = "SELECT * FROM CUSTOMER WHERE City = %s"\ncur.execute(query, (city))'), 'The comma is missing: `(city)` is only a string in brackets.', '`cur.execute(query, (city,))`.')
    ok(len(msgs) == 10)
    ok('commit' in msgs[7][1] and 'NoneType' in msgs[8][1], msgs[7:9])
    names = ['While connecting'] * 4 + ['While executing a query'] * 3 + ['While working with the rows'] * 3
    for i, (title, msg, line, why, cure) in enumerate(msgs):
        if i == 0 or names[i] != names[i - 1]:
            t += f'### {names[i]}\n\n'
        n = re.search(r'\b(1\d\d\d|2003)\b', msg)
        t += f'**{i + 1}. {(n[1] + ": ") if n else ""}{title}**\n\n```text\n{chr(10).join(textwrap.wrap(msg, 62))}\n```\n\n- **Comes from a line like:** `{line}`\n- **Why:** {why}\n- **Cure:** {cure}\n\n'
    t += '''**Is there a number?** With a number, such as 1049 or 2003, the trouble is between your program and MySQL: look at the four facts of `connect()`, or at the SQL. Without a number, as in `TypeError`, look at the Python.

## Practice: connect() for eight exam questions {#practice}

From each question, write **only the line with `connect()`**. The question also names a table. It does not belong in `connect()`: don't let it mislead you.

'''
    Qs = [('The table `TREE` is in the MySQL database `FOREST`. Username is `root`, password is `leaf`, host is `localhost`.', 'root', 'leaf', 'FOREST', 'All four facts, letter by letter.'),
          ('Alice has created a table `ALBUM` in the database `PHOTOS`. Write a program to display its records. Note the following: username `root`; password `click2026`; host `localhost`.', 'root', 'click2026', 'PHOTOS', '`PHOTOS` is the database, `ALBUM` the table.'),
          ('Host: `localhost`, database: `HOSTEL`, user: `warden`, password: `Room12`. The table is `ROOM`.', 'warden', 'Room12', 'HOSTEL', 'The user is not always `root`.'),
          ('MySQL runs on the same computer as the program. User `root`, password `2026`. The table `MATCHES` is in the database `CRICKET`.', 'root', '2026', 'CRICKET', '"The same computer" is `localhost`. The password looks like a number, but it stands in quotes: a password is text.'),
          ('Bob wants to add a record to the table `BOAT`. The password of the user `captain` is `Sea@Blue`. The database is `HARBOUR`, on the host `localhost`.', 'captain', 'Sea@Blue', 'HARBOUR', 'Special signs such as `@` are copied as they stand.'),
          ('Write a function `ShowAll()` that displays the table `SHOP` of the database `MARKET`. Host `localhost`, user `admin`, password `admin`.', 'admin', 'admin', 'MARKET', 'User and password can be the same word. Inside a function, the line is the same, only indented.'),
          ('The username is `root`, and there is **no password**. The host is `localhost`; the table `SEED` is in the database `FARM`.', 'root', '', 'FARM', 'No password: an empty string, `""`.'),
          ('Database `bakery`, table `CAKE`, password `Oven 9` (with a space), user `baker`, host `localhost`.', 'baker', 'Oven 9', 'bakery', 'The space belongs to the password.')]
    for i, (q, u, p, db, why) in enumerate(Qs, 1):
        srv.go_on(f'DROP DATABASE IF EXISTS {db};\nCREATE DATABASE {db};')
        c = f'con = mysql.connector.connect(host="localhost",\n    user="{u}", password="{p}",\n    database="{db}")'
        ok(quick(f'import mysql.connector\n{c}\nprint(con.is_connected())\ncon.close()') == ('output', ['True']), c)
        for w in (u, p, db):
            ok(not w or f'`{w}`' in q, (w, q))
        srv.go_on(f'DROP DATABASE {db};')
        t += item(i, q, code(c) + why)
    ok(len(Qs) == 8)
    t += '**Another order is right too:** `connect()` finds each value by its name. So `database=` may come first.\n'
    write('more-13-2-connecting.md', t)


# ------------------------------------------------------------------ 13.3
def p3(srv):
    t = head('Online for 13.3: fetching', '13.3', 'Watch the rows move out of the cursor, and then say fifteen times what a program gets back.')
    srv.fresh()
    t += '''## See it: which rows are left? {#see-it}

The program has executed `SELECT PCode, PName, Price FROM PRODUCT`. Six rows wait in the cursor. Press a button, and watch two things: **which rows are left**, and **what Python prints**.

<div class="c11box" id="c13-fetch">
<noscript>This part needs JavaScript. The picture below shows the same with three rows.</noscript>
</div>

**Try these four**

**1.** Press *fetchone()* twice and then *fetchall()*. How many rows are in the list?

'''
    see = START + 'cur.execute("SELECT PCode, PName, Price FROM PRODUCT")\n'
    ok(run(see + 'cur.fetchone()\ncur.fetchone()\nprint(len(cur.fetchall()))') == ['4'])
    t += fold('**Four.** `fetchall()` gives all the rows that are **left**, not all the rows of the table.')
    ok(run(see + 'cur.fetchall()\nprint(cur.fetchall())') == ['[]'])
    t += '**2.** Start again. Press *fetchall()* twice. What does the second call give?\n\n' + fold('An empty list, `[]`. The first call took everything.')
    ok(run(see + 'for i in range(6):\n    cur.fetchone()\nprint(cur.fetchone())') == ['None'])
    t += '**3.** Start again. Press *fetchone()* seven times. What does the seventh call give?\n\n' + fold('`None`. There are only six rows.')
    ok(run(see + 'r = cur.fetchall()\nprint(r[0] == ("P201", "Plain T-shirt", 499))') == ['True'])
    t += '**4.** Did the table in MySQL lose any rows?\n\n' + fold('No. Fetching brings a **copy** of the rows into your program. The table stays as it is.')
    t += fig('c13-fetch-v1.png', 'The same three rows: fetchone gives one tuple at each call, fetchall gives one list', 'Figure 13.8 of the book, larger.')
    k, out = quick(see + 'row = cur.fetchone()\ncur.execute("SELECT * FROM ORDERS")')
    ok(k == 'error' and 'Unread result found' in out[-1], out)
    ok(run(see + 'row = cur.fetchone()\nrest = cur.fetchall()\ncur.execute("SELECT * FROM ORDERS")\nprint(len(cur.fetchall()))') == ['6'])
    t += '''!!! warning "Unread result found"

    Rows still wait, and your program executes the next query with the same cursor. Then it stops with `Unread result found`. Fetch all the rows of the first query before you execute the second.

## Practice: what does the program get back? {#practice}

Every program begins in the same way, up to `cur = con.cursor()`. Only the next lines are shown. Say **what `x` is**: a list, a tuple, `None` or a number, **and what is in it**.

''' + three_tables(srv)
    L = lambda q, *r: f'cur.execute("{q}")\n' + '\n'.join(r)
    Qs = [('One product costs more than ₹2000.', L('SELECT PCode, Price FROM PRODUCT WHERE Price > 2000', 'x = cur.fetchall()'), 'A **list** with one tuple. `fetchall()` gives a list even for one row.'),
          ('The same query, another function.', L('SELECT PCode, Price FROM PRODUCT WHERE Price > 2000', 'x = cur.fetchone()'), 'A **tuple**: the row itself, without a list round it.'),
          ('No product costs more than ₹5000.', L('SELECT PCode, Price FROM PRODUCT WHERE Price > 5000', 'x = cur.fetchall()'), 'An **empty list**. A loop over it does nothing.'),
          ('The same query, another function.', L('SELECT PCode, Price FROM PRODUCT WHERE Price > 5000', 'x = cur.fetchone()'), '**`None`**: there is no row to hand over.'),
          ('Only one column is asked for.', L("SELECT Price FROM PRODUCT WHERE PCode = 'P206'", 'x = cur.fetchone()'), 'A **tuple** with one value. The comma shows that it is a tuple.'),
          ('The same, with an index.', L("SELECT Price FROM PRODUCT WHERE PCode = 'P206'", 'x = cur.fetchone()[0]'), 'A **number**. Index 0 takes the value out of the tuple.'),
          ('A function of SQL.', L('SELECT COUNT(*) FROM CUSTOMER', 'x = cur.fetchone()'), 'A **tuple**. The answer of `COUNT(*)` is a row too, with one value.'),
          ('The same function, fetched in the other way.', L('SELECT COUNT(*) FROM CUSTOMER', 'x = cur.fetchall()'), 'A **list** with one tuple with one value. To reach the number: `x[0][0]`.'),
          ('How many rows?', L('SELECT * FROM ORDERS', 'rows = cur.fetchall()', 'x = len(rows)'), 'A **number**: the length of the list is the number of rows.'),
          ('How long is one row?', L('SELECT * FROM ORDERS', 'row = cur.fetchone()', 'x = len(row)'), 'A **number**: the length of a tuple is the number of **columns**.'),
          ('Three products cost less than ₹1000.', L('SELECT PCode FROM PRODUCT WHERE Price < 1000', 'first = cur.fetchone()', 'x = cur.fetchall()'), 'A **list** with the two rows that are left.'),
          ('First all, then one.', L('SELECT PCode FROM PRODUCT WHERE Price < 1000', 'rows = cur.fetchall()', 'x = cur.fetchone()'), '**`None`**: `fetchall()` has taken every row.'),
          ('After the fetching.', L("SELECT * FROM CUSTOMER WHERE City = 'Pune'", 'rows = cur.fetchall()', 'x = cur.rowcount'), 'A **number**: two customers live in Pune.'),
          ('Two indexes.', L('SELECT OrderNo, Qty FROM ORDERS WHERE Qty > 1', 'rows = cur.fetchall()', 'x = rows[1][1]'), 'A **number**: the second row, and in it the second value. Order 5004 has 3 pieces.'),
          ("Bob has given no e-mail address.", L("SELECT Name, Email FROM CUSTOMER WHERE CustID = 'C102'", 'row = cur.fetchone()', 'x = row[1]'), '**`None`**, but for another reason than in 4. The row is there, and its `Email` is NULL.')]
    want = ['list', 'tuple', 'list', 'NoneType', 'tuple', 'int', 'tuple', 'list', 'int', 'int', 'list', 'NoneType', 'int', 'int', 'NoneType']
    for i, (q, c, why) in enumerate(Qs, 1):
        out = run(START + c + '\nprint(repr(x))\nprint(type(x).__name__)')
        ok(out[1] == want[i - 1], (i, out))
        t += f'**{i}.** {q}\n\n' + code(c) + fold(f'`{out[0]}`\n\n' + why)
    ok(len(Qs) == 15)
    t += '**Three questions to ask each time:** `fetchall()` or `fetchone()`? Is any row left? Is there an index at the end?\n' + scripts(srv)
    write('more-13-3-fetching.md', t)


make({'13.1': p1, '13.2': p2, '13.3': p3})
