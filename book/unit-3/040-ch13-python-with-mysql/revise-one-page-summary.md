# Chapter 13: Python with MySQL: one-page summary

*Chapter 13 · Practise and revise. The whole chapter on one page, in the book's own words. Read it the evening before the paper.*

## Learn these by heart: the eight steps

**`con` connects, `cur` executes, `rows` holds the data.** And it is the connection that commits.

| Step | What | The line |
| :-: | --- | --- |
| 1 | import | `import mysql.connector` |
| 2 | connect | `con = mysql.connector.connect(host=…, user=…, password=…, database=…)` |
| 3 | cursor | `cur = con.cursor()` |
| 4 | query | `query = "…"` |
| 5 | execute | `cur.execute(query)` or `cur.execute(query, (value,))` |
| 6 | commit or fetch | `con.commit()` or `rows = cur.fetchall()` |
| 7 | display | `for row in rows: print(row)` |
| 8 | close | `con.close()` |

## Commit or fetch?

![Commit after a change, fetch after a SELECT](../../assets/images/ch13/c13-choice-v1.png){ width="680" }

*Step 6 is the only one that differs (Figure 13.9 of the book).*

## Who does what

![Who does what: from the connector to the data](../../assets/images/ch13/c13-who-v2.png){ width="680" }

*Figure 13.4 of the book.*

## Do not mix them up

| The pair | The first | The second |
|---|---|---|
| `con` and `cur` | the connection: `cursor()`, `commit()`, `close()` | the cursor: `execute()`, `fetchone()`, `fetchall()`, `rowcount` |
| `execute()` and `commit()` | sends the statement | makes the change permanent |
| `fetchone()` and `fetchall()` | one tuple, or `None` | a list of tuples, or `[]` |
| `commit()` and `fetchall()` | after a change | after a `SELECT` |
| `%s` and `{}` | no quotes; values in a tuple | quotes for a text or a date; values in `format()` |
| `mysql-connector-python` and `mysql.connector` | the name for `pip install` | the name for `import` |

## Every section in one line

| Section | In one line |
| --- | --- |
| 13.1 Python as the client | the connector lets a Python program be a client of MySQL; every program imports, connects, makes a cursor, writes a query, executes it, commits or fetches, displays, and closes. |
| 13.2 Connecting to a database | `connect()` needs `host`, `user`, `password` and `database`, and gives the connection; `con.cursor()` makes the cursor, and `con.close()` ends the connection. |
| 13.3 Reading data: fetchall() and fetchone() | `execute()` sends the `SELECT`; `fetchall()` gives a list of tuples, and `fetchone()` gives one tuple, or `None` when no row is left. |
| 13.4 Changing data: commit() | after `INSERT`, `UPDATE` or `DELETE`, call `con.commit()`; without it the change is lost, and no message tells you. |
| 13.5 Values from the user: %s and format() | with `%s`, write no quotes and give the values in a tuple; with `format()`, write `{}`, and put quotes round it for a text or a date. |
| 13.6 A small application | an application connects once, shows a menu in a loop, and has one function for each task; `except mysql.connector.Error` catches what MySQL refuses. |
