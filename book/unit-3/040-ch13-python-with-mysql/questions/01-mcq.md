# Chapter 13: Python with MySQL: multiple-choice questions (12)

*Chapter 13 · Questions (online). One mark each. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** A program begins with `import mysql.connector as db`. Which call connects? (a) `mysql.connect(…)` (b) `connector.connect(…)` (c) `db.connect(…)` (d) `con.connect(…)` *(M · 13.2)*

??? success "Answer"

    (c). *Why:* after `as db`, the module has the short name `db`, and the function is called with it.

**Q2.** Which object has the method `cursor()`? (a) the list of rows (b) the connection (c) the query (d) the cursor itself *(E · 13.2)*

??? success "Answer"

    (b). *Why:* the cursor is made **from** the connection: `con.cursor()`.

**Q3.** Which of these does `connect()` **not** need? (a) the host (b) the user (c) the password (d) the name of the table *(E · 13.2)*

??? success "Answer"

    (d). *Why:* the table is named in the query. `connect()` needs the database.

**Q4.** A `SELECT` finds 4 rows. The program calls `cur.fetchone()` once. What does `len(cur.fetchall())` give then? (a) 4 (b) 3 (c) 1 (d) 0 *(M · 13.3)*

??? success "Answer"

    (b). *Why:* one row is already taken; `fetchall()` gives the three that are left.

**Q5.** After `row = cur.fetchone()`, `row` is `('Kochi', 3)`. Which expression gives 3? (a) `row[1]` (b) `row[0][1]` (c) `row(1)` (d) `row[2]` *(E · 13.3)*

??? success "Answer"

    (a). *Why:* `row` is one tuple, so one index is enough, and it begins with 0. (b) would give the letter `o`.

**Q6.** An `UPDATE` has changed 4 rows. Which expression gives 4? (a) `cur.rowcount()` (b) `con.rowcount` (c) `len(cur)` (d) `cur.rowcount` *(M · 13.4)*

??? success "Answer"

    (d). *Why:* `rowcount` belongs to the cursor, and it is a value: no brackets.

**Q7.** A program adds a row, and ends with `con.close()`. `con.commit()` was forgotten. What happens? (a) Python shows an error (b) the row is added (c) the row is lost, and no message comes (d) the whole table is lost *(E · 13.4)*

??? success "Answer"

    (c). *Why:* the change was only on trial, and closing throws it away.

**Q8.** The query is `"DELETE FROM ORDERS WHERE OrderNo = %s"`, and the number is in `num`. Which line is right? (a) `cur.execute(query, num)` (b) `cur.execute(query, (num,))` (c) `cur.execute(query, (num))` (d) `cur.execute(query), (num,)` *(M · 13.5)*

??? success "Answer"

    (b). *Why:* the values stand in a tuple, inside the brackets of `execute()`. In (c) the comma is missing.

**Q9.** The query is `"SELECT * FROM PRODUCT WHERE PCode = '{}'"`. Which line is right? (a) `cur.execute(query.format(code))` (b) `cur.execute(query, (code,))` (c) `cur.execute(query, code)` (d) `cur.execute(format(query, code))` *(M · 13.5)*

??? success "Answer"

    (a). *Why:* `{}` is filled by the method `format()` of the string. A tuple belongs to `%s`.

**Q10.** A program has the line `rows = cur.fetchall()`, and later `for row in cur.fetchall():`. What does this loop print? (a) all rows again (b) only the last row (c) nothing (d) `None` *(H · 13.3)*

??? success "Answer"

    (c). *Why:* the first call took every row, so the second gives `[]`. The loop should use `rows`.

**Q11.** Which line catches the errors of MySQL? (a) `except ValueError:` (b) `except mysql.connector.Error:` (c) `except con.error:` (d) `except MySQL:` *(E · 13.6)*

??? success "Answer"

    (b). *Why:* all errors of MySQL belong to this exception of the connector.

**Q12.** A query has three `%s`. How many values must the tuple have? (a) one (b) two (c) as many as the table has columns (d) three *(E · 13.5)*

??? success "Answer"

    (d). *Why:* one value for each mark. Only an `INSERT` of a whole row has as many marks as the table has columns.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
