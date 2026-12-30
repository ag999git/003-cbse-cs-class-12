"""Chapter 13 online: 60 new questions by type (30 Dec 2026; online plan section 6, O13-6). The answer is folded below each question.
Every program is run while the page is made. In "find the errors" each error is also tried alone: it must stop the program or spoil its result.
Run:  py -3.12 -X utf8 tools/ch13_questions.py   (from the repository folder)."""
import difflib
import re

from ch13_common import D, MD, P, Server, box, checks, code, fold, ok, quick, run, table, write
from ch13_tables import T, columns, file, load, table_now, whole

(D / 'questions').mkdir(exist_ok=True)
STORE = '''import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
'''
# question, answer, why, difficulty, section
MCQ = [
    ('A program begins with `import mysql.connector as db`. Which call connects? (a) `mysql.connect(…)` (b) `connector.connect(…)` (c) `db.connect(…)` (d) `con.connect(…)`', '(c)', 'after `as db`, the module has the short name `db`, and the function is called with it.', 'M', '13.2'),
    ('Which object has the method `cursor()`? (a) the list of rows (b) the connection (c) the query (d) the cursor itself', '(b)', 'the cursor is made **from** the connection: `con.cursor()`.', 'E', '13.2'),
    ('Which of these does `connect()` **not** need? (a) the host (b) the user (c) the password (d) the name of the table', '(d)', 'the table is named in the query. `connect()` needs the database.', 'E', '13.2'),
    ('A `SELECT` finds 4 rows. The program calls `cur.fetchone()` once. What does `len(cur.fetchall())` give then? (a) 4 (b) 3 (c) 1 (d) 0', '(b)', 'one row is already taken; `fetchall()` gives the three that are left.', 'M', '13.3'),
    ("After `row = cur.fetchone()`, `row` is `('Kochi', 3)`. Which expression gives 3? (a) `row[1]` (b) `row[0][1]` (c) `row(1)` (d) `row[2]`", '(a)', '`row` is one tuple, so one index is enough, and it begins with 0. (b) would give the letter `o`.', 'E', '13.3'),
    ('An `UPDATE` has changed 4 rows. Which expression gives 4? (a) `cur.rowcount()` (b) `con.rowcount` (c) `len(cur)` (d) `cur.rowcount`', '(d)', '`rowcount` belongs to the cursor, and it is a value: no brackets.', 'M', '13.4'),
    ('A program adds a row, and ends with `con.close()`. `con.commit()` was forgotten. What happens? (a) Python shows an error (b) the row is added (c) the row is lost, and no message comes (d) the whole table is lost', '(c)', 'the change was only on trial, and closing throws it away.', 'E', '13.4'),
    ('The query is `"DELETE FROM ORDERS WHERE OrderNo = %s"`, and the number is in `num`. Which line is right? (a) `cur.execute(query, num)` (b) `cur.execute(query, (num,))` (c) `cur.execute(query, (num))` (d) `cur.execute(query), (num,)`', '(b)', 'the values stand in a tuple, inside the brackets of `execute()`. In (c) the comma is missing.', 'M', '13.5'),
    ("The query is `\"SELECT * FROM PRODUCT WHERE PCode = '{}'\"`. Which line is right? (a) `cur.execute(query.format(code))` (b) `cur.execute(query, (code,))` (c) `cur.execute(query, code)` (d) `cur.execute(format(query, code))`", '(a)', '`{}` is filled by the method `format()` of the string. A tuple belongs to `%s`.', 'M', '13.5'),
    ('A program has the line `rows = cur.fetchall()`, and later `for row in cur.fetchall():`. What does this loop print? (a) all rows again (b) only the last row (c) nothing (d) `None`', '(c)', 'the first call took every row, so the second gives `[]`. The loop should use `rows`.', 'H', '13.3'),
    ('Which line catches the errors of MySQL? (a) `except ValueError:` (b) `except mysql.connector.Error:` (c) `except con.error:` (d) `except MySQL:`', '(b)', 'all errors of MySQL belong to this exception of the connector.', 'E', '13.6'),
    ('A query has three `%s`. How many values must the tuple have? (a) one (b) two (c) as many as the table has columns (d) three', '(d)', 'one value for each mark. Only an `INSERT` of a whole row has as many marks as the table has columns.', 'E', '13.5'),
]
FILL = [
    ('To install the connector, you type `pip install` and the name ________.', '`mysql-connector-python`', 'in the program it is called `mysql.connector`. The two names are different.', 'E', '13.1'),
    ('`fetchall()` gives a list, and each item of this list is a ________.', 'tuple', 'one tuple is one row of the table.', 'E', '13.3'),
    ('The number of rows that a `DELETE` has removed stands in `cur.`________.', '`rowcount`', 'after a change, it counts the changed rows.', 'E', '13.4'),
    ('The city is in the variable `city`. As a tuple with one value it is written ________.', '`(city,)`', 'the comma makes the tuple, not the brackets.', 'M', '13.5'),
    ('In a query for `format()`, the place of a value is marked with ________.', '`{}`', 'for a text or a date, with quotes round it.', 'E', '13.5'),
    ('`con.`________`()` ends the connection of the program.', '`close`', 'the server goes on working for other clients.', 'E', '13.2'),
]
TF = [
    ('After `con.close()`, a program can still print the list `rows` that it fetched before.', 'True', 'the rows are already in the program, in an ordinary list.', 'M', '13.3'),
    ('After an `UPDATE`, `cur.fetchall()` gives the rows that were changed.', 'False', 'a change gives no rows, so there is nothing to fetch. To see the changed rows, send a `SELECT` afterwards.', 'H', '13.4'),
    ('One `con.commit()` can make several changes permanent.', 'True', 'it keeps everything that was executed since the last commit.', 'M', '13.4'),
    ('With `%s`, a date needs single quotes in the query.', 'False', 'the connector writes the quotes. They are your work only with `format()`.', 'M', '13.5'),
    ('The value of `host` can only be `localhost`.', 'False', '`host` names the computer on which the server runs. It is `localhost` when that is your own.', 'M', '13.2'),
    ('A query in a Python string must end with a semicolon.', 'False', 'the semicolon is for the `mysql>` prompt. In a program it is not needed.', 'E', '13.3'),
]
AR = [
    ('A program that only displays rows does not call `con.commit()`.', 'A `SELECT` does not change the table.', '(a)', 'there is nothing to make permanent, because nothing was changed.', 'E', '13.4'),
    ('The cursor is made after the connection.', 'One cursor can execute several queries.', '(b)', 'both are true. But the cursor comes later because it is made **from** the connection.', 'M', '13.2'),
    ('A program can display `rows` after `con.close()`.', '`con.close()` stops the MySQL server.', '(c)', 'A is true: the rows are in the program. R is false: only this one connection ends.', 'M', '13.3'),
    ('A `DELETE` whose condition fits no row stops the program with an error.', 'After such a `DELETE`, `cur.rowcount` is 0.', '(d)', 'A is false: the statement is correct, it only finds nothing. R is true.', 'M', '13.4'),
    ('`fetchone()` is enough when you search by the primary key.', 'A value of the primary key stands in at most one row.', '(a)', 'one row or none can be found, so one call gets it all.', 'E', '13.3'),
    ('In `WHERE City = %s`, no quotes stand round `%s`.', 'The connector adds the quotes when the value is a text.', '(a)', 'with quotes of your own there would be two pairs, and MySQL would give error 1064.', 'M', '13.5'),
]
# table, the middle of the program, typed values, does it change the table?, why, difficulty, section
OUT = [
    ('BIRD', '''cur.execute("SELECT * FROM BIRD WHERE Seen > 3")
total = 0
for row in cur.fetchall():
    print(row[1])
    total = total + row[2]
print("Total:", total)''', (), False, 'Three birds were seen more than 3 times. `row[2]` is the number in the third column: 9 + 4 + 6.', 'E', '13.3'),
    ('BIRD', '''cur.execute("SELECT BName, Seen FROM BIRD")
a = cur.fetchone()
b = cur.fetchone()
c = cur.fetchall()
print(a[0], b[1])
print(len(c), c[0][0])''', (), False, '`a` is the first row and `b` the second. Two rows are left for `c`, and the first of them is the owl. Look at the query: here index 0 is the name.', 'M', '13.3'),
    ('BIRD', '''cur.execute("UPDATE BIRD SET Seen = Seen + 1 WHERE Seen < 5")
con.commit()
print(cur.rowcount)
cur.execute("SELECT * FROM BIRD WHERE Seen = 5")
print(cur.fetchone())''', (), True, 'Parrot (4) and owl (1) are below 5, so two rows change. After that only the parrot has 5.', 'M', '13.4'),
    ('BIRD', '''cur.execute("SELECT BName FROM BIRD WHERE Seen < 7")
row = cur.fetchone()
while row is not None:
    print(row[0], end=" ")
    row = cur.fetchone()
print("end")''', (), False, 'The loop takes one row after the other. When no row is left, `fetchone()` gives `None`, and the loop ends.', 'M', '13.3'),
    ('BIRD', '''least = int(input("Seen at least: "))
cur.execute("SELECT * FROM BIRD WHERE Seen >= %s", (least,))
rows = cur.fetchall()
if rows == []:
    print("No bird")
else:
    print(len(rows), "birds, first", rows[0][1])''', ('10',), False, 'No bird was seen ten times, so the list is empty. Suppose the user types 6: then the program prints `2 birds, first Myna`.', 'M', '13.5'),
    ('BIRD', '''cur.execute("DELETE FROM BIRD WHERE Seen = 1")
cur.execute("SELECT COUNT(*) FROM BIRD")
print("Now", cur.fetchone()[0])
con.close()
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="GARDEN")
cur = con.cursor()
cur.execute("SELECT COUNT(*) FROM BIRD")
print("Later", cur.fetchone()[0])''', (), False, '`commit()` is missing. The program sees its own deletion, so it prints 3 first. But closing throws the change away, and the new connection finds all four birds.', 'H', '13.4'),
]
# meant, the right program, the two mistakes (right part, wrong part, what is wrong), typed, changes, difficulty, section
ERR = [
    ('Show all products.', STORE + 'cur.execute("SELECT * FROM PRODUCT")\nrows = cur.fetchall()\nfor row in rows:\n    print(row)\ncon.close()',
     [('import mysql.connector\n', 'import mysql-connector\n', 'The module is `mysql.connector`, with a point. The name with hyphens is only for `pip install`.'),
      ('rows = cur.fetchall()', 'rows = cur.fetchall', 'Without brackets nothing is fetched: `rows` is then the function itself, and the loop stops with an error.')], (), False, 'E', '13.1, 13.3'),
    ('Delete the order 5006.', STORE + 'query = "DELETE FROM ORDERS WHERE OrderNo = 5006"\ncur.execute(query)\ncon.commit()\ncon.close()',
     [('cur.execute(query)', 'con.execute(query)', 'The **cursor** executes; the connection has no `execute()`.'),
      ('con.commit()', 'con.commit', 'Without brackets `commit` is only named and not called. **No error comes**, and the order is still there.')], (), True, 'M', '13.4'),
    ('Show the customers of the city that is typed.', STORE + 'city = input("City: ")\nquery = "SELECT * FROM CUSTOMER WHERE City = %s"\ncur.execute(query, (city,))\nfor row in cur.fetchall():\n    print(row[1])\ncon.close()',
     [('City = %s"', "City = '%s'\"", '`%s` never has quotes when a tuple follows.'),
      ('(city,)', '(city)', 'The comma makes the tuple.')], ('Pune',), False, 'M', '13.5'),
    ('Show the name of the product P203.', STORE + 'query = "SELECT * FROM PRODUCT WHERE PCode = \'P203\'"\ncur.execute(query)\nrow = cur.fetchone()\nprint(row[1])\ncon.close()',
     [("PCode = 'P203'", 'PCode = P203', "The code is a text. Without quotes, MySQL looks for a column called `P203`."),
      ('print(row[1])', 'print(row[0][1])', 'After `fetchone()`, `row` is one tuple. `row[0]` is the code, and `row[0][1]` is only its second sign.')], (), False, 'M', '13.3'),
    ('Change the price of a product. The code and the new price are typed.', STORE + 'code = input("Code: ")\nprice = int(input("Price: "))\nquery = "UPDATE PRODUCT SET Price = %s WHERE PCode = %s"\ncur.execute(query, (price, code))\ncon.commit()\nprint(cur.rowcount, "changed")\ncon.close()',
     [('(price, code)', '(code, price)', 'The values stand in the order of the marks: first the price, then the code.'),
      ('cur.rowcount,', 'cur.rowcount(),', '`rowcount` is a value, not a function. It has no brackets.')], ('P204', '1399'), True, 'M', '13.5'),
    ('Add the customer C107 with `format()`. The name is typed.', STORE + 'name = input("Name: ")\nquery = "INSERT INTO CUSTOMER VALUES " \\\n    "(\'C107\', \'{}\', \'9000000107\', NULL, \'Kochi\')"\ncur.execute(query.format(name))\ncon.commit()\ncon.close()',
     [("'{}'", '{}', 'A name is a text: with `format()` the quotes are your work.'),
      ('query.format(name)', 'query, (name,)', 'A tuple of values belongs to `%s`. For `{}`, call `format()`.')], ('Grace',), True, 'H', '13.5'),
]
# table, function name, task, program with the gaps in brackets, typed, changes, why, difficulty, section
GAPS = [
    ('LIGHTHOUSE', '', 'The program shows the lighthouses of the east coast.', '''cur = con.⟦cursor()⟧
query = "SELECT * FROM LIGHTHOUSE WHERE Coast = ⟦'East'⟧"
cur.⟦execute⟧(query)
rows = cur.⟦fetchall()⟧
for row in ⟦rows⟧:
    print(row[1], row[3])''', (), False, 'The text in the query has single quotes, because the string has double ones.', 'E', '13.3'),
    ('CAMERA', '', 'The program sets the stock of the camera 302 to 10.', '''cur = con.cursor()
query = "⟦UPDATE⟧ CAMERA ⟦SET⟧ Stock = 10 ⟦WHERE⟧ CamID = 302"
cur.execute(⟦query⟧)
con.⟦commit()⟧
print(cur.⟦rowcount⟧, "changed")''', (), True, 'Without the third gap, `WHERE`, every camera would get the stock 10.', 'E', '13.4'),
    ('PUPPY', '', 'The program asks for a tag number and shows the puppy, or says that there is none.', '''cur = con.cursor()
tag = ⟦int⟧(input("Tag number: "))
query = "SELECT * FROM PUPPY WHERE TagNo = ⟦%s⟧"
cur.execute(query, ⟦(tag,)⟧)
row = cur.⟦fetchone()⟧
if row is ⟦None⟧:
    print("No such puppy")
else:
    print(row[1], row[2])''', ('72',), False, 'The tag number is the primary key, so there is one row or none. That is why `fetchone()` fits, and why the program asks for `None`.', 'M', '13.5'),
    ('COURSE', '', 'The program adds a course. Its four values are typed.', '''cur = con.cursor()
cno = int(input("Number: "))
name = input("Name: ")
fee = int(input("Fee: "))
seats = int(input("Seats: "))
query = "⟦INSERT INTO⟧ COURSE VALUES (⟦%s, %s, %s, %s⟧)"
values = ⟦(cno, name, fee, seats)⟧
cur.execute(query, ⟦values⟧)
⟦con⟧.commit()''', ('4', 'Chess', '700', '16'), True, 'Four columns, four marks, four values in the order of the columns.', 'M', '13.5'),
    ('TRIP', 'CountTrips', 'The function shows how many trips the blue line has.', '''cur = con.cursor()
cur.execute("SELECT ⟦COUNT(*)⟧ FROM TRIP WHERE Line = 'Blue'")
row = cur.⟦fetchone()⟧
print("Trips:", row⟦[0]⟧)''', (), False, 'The answer is one row with one value, a tuple. `[0]` takes the number out of it.', 'M', '13.3'),
    ('FLIGHT', '', 'The program deletes a flight. It uses `format()`.', '''cur = con.cursor()
fno = input("Flight: ")
query = "DELETE FROM FLIGHT WHERE FNo = ⟦'{}'⟧"
cur.execute(query.⟦format(fno)⟧)
con.commit()
if cur.rowcount ⟦== 0⟧:
    print("No such flight")
else:
    print("Deleted")''', ('F104',), True, '`FNo` is a text such as F104, so `{}` needs quotes. A `rowcount` of 0 means that no row had this number.', 'H', '13.5'),
    ('STAMP', '', 'The program shows the stamps from before 1970, but closes the connection before it prints.', '''cur = con.cursor()
cur.execute("SELECT Country, Worth FROM STAMP WHERE SYear < 1970")
⟦rows⟧ = cur.fetchall()
⟦con.close()⟧
for row in rows:
    print(⟦row[0]⟧, row[1])''', (), False, 'The rows are fetched, so the connection is not needed any more. The query asks for two columns only: the country has index 0.', 'M', '13.3'),
    ('CONCERT', '', 'The program changes the date of a concert. If MySQL refuses the date, the user reads a short message.', '''cur = con.cursor()
day = input("New date (yyyy-mm-dd): ")
⟦try⟧:
    query = "UPDATE CONCERT SET CDate = %s WHERE CNo = 2"
    cur.execute(query, (⟦day⟧,))
    con.commit()
    print("Changed")
except mysql.connector.⟦Error⟧:
    print("MySQL could not do this")''', ('2027-02-13',), True, 'For a day such as `2027-02-31`, which does not exist, MySQL gives an error, and the message is printed.', 'H', '13.6'),
]
# table, function name, the task, middle of the program, typed, changes, notes, difficulty, section
WRITE = [
    ('LIGHTHOUSE', '', 'Write a Python program to display the records of the lighthouses that are higher than 40.', '''query = "SELECT * FROM LIGHTHOUSE WHERE Height > 40"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row)''', (), False, '"Higher than 40" is `>`, not `>=`.', 'E', '13.3'),
    ('TRIP', 'ShowLate', 'Write a function `ShowLate()` in Python to display all the records of the trips with a delay of more than 5 minutes, and then the number of these trips.', '''query = "SELECT * FROM TRIP WHERE Delay > 5"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row)
print("Late trips:", len(rows))''', (), False, '`cur.rowcount` in the place of `len(rows)` is right too.', 'E', '13.3'),
    ('CAMERA', '', 'Write a Python program to lower the price by 500 for all the cameras of which more than 10 are in stock.', '''query = "UPDATE CAMERA SET Price = Price - 500 WHERE Stock > 10"
cur.execute(query)
con.commit()''', (), True, '"**By** 500" is `Price - 500`. `SET Price = 500` would give all these cameras away for ₹500.', 'M', '13.4'),
    ('FLIGHT', '', 'Write a Python program to change the status to `Delayed` for all the flights at gate B4.', '''query = "UPDATE FLIGHT SET Status = 'Delayed' WHERE Gate = 'B4'"
cur.execute(query)
con.commit()''', (), True, 'Both values are texts, so both have quotes in the query.', 'E', '13.4'),
    ('COURSE', 'NewFee', 'Write a function `NewFee()` in Python that asks for the number of a course and its new fee, and changes the fee in the table.', '''num = int(input("Course number: "))
fee = int(input("New fee: "))
query = "UPDATE COURSE SET Fee = %s WHERE CNo = %s"
cur.execute(query, (fee, num))
con.commit()''', ('2', '2600'), True, 'The number was typed first, but the fee comes first in the query. So the tuple is `(fee, num)`.', 'M', '13.5'),
    ('COUPON', '', 'Write a Python program to delete the coupons whose expiry date is before 1 October 2026.', '''query = "DELETE FROM COUPON WHERE Expiry < '2026-10-01'"
cur.execute(query)
con.commit()''', (), True, 'A date stands in quotes, in the order year, month, day. "Before" is `<`.', 'M', '13.4'),
    ('PUPPY', 'Adopted', 'Write a function `Adopted()` in Python. It asks for the tag number of a puppy that has found a home, and deletes its record. If there is no such number, it displays `No such tag`.', '''tag = int(input("Tag number: "))
query = "DELETE FROM PUPPY WHERE TagNo = %s"
cur.execute(query, (tag,))
con.commit()
if cur.rowcount == 0:
    print("No such tag")''', ('71',), True, '`rowcount` tells how many rows were deleted. You could also search with a `SELECT` first, but this is shorter.', 'M', '13.5'),
    ('STAMP', '', 'Write a Python program to insert a record. The values of all four columns are accepted from the user.', '''num = int(input("Stamp number: "))
country = input("Country: ")
year = int(input("Year: "))
worth = float(input("Worth: "))
query = "INSERT INTO STAMP VALUES (%s, %s, %s, %s)"
cur.execute(query, (num, country, year, worth))
con.commit()''', ('3', 'Peru', '1985', '30.25'), True, 'The type decides the function: `int()` for an integer, `float()` for a float, and nothing for a string.', 'M', '13.5'),
    ('CONCERT', 'AddConcert', 'Write a function `AddConcert()` in Python that inputs the details of a concert and stores them in the table.', '''num = int(input("Number: "))
artist = input("Artist: ")
day = input("Date (yyyy-mm-dd): ")
tickets = int(input("Tickets: "))
query = "INSERT INTO CONCERT VALUES (%s, %s, %s, %s)"
cur.execute(query, (num, artist, day, tickets))
con.commit()''', ('3', 'Frank', '2027-03-20', '300'), True, 'The date is typed as a text, in the form that MySQL knows. The message of `input()` tells the user that form.', 'M', '13.5'),
    ('RUNNER', 'AddAndList', 'Write a function `AddAndList()` in Python that inputs the details of a runner and stores them in the table. It should then display all the records of the runners who needed less than 60 minutes.', '''num = int(input("Number: "))
name = input("Name: ")
town = input("Town: ")
minutes = float(input("Minutes: "))
query = "INSERT INTO RUNNER VALUES (%s, %s, %s, %s)"
cur.execute(query, (num, name, town, minutes))
con.commit()
cur.execute("SELECT * FROM RUNNER WHERE Minutes < 60")
for row in cur.fetchall():
    print(row)''', ('8', 'Alice', 'Kochi', '55.5'), True, 'Two tasks, one connection and one cursor. The first task ends with `commit()`, the second with the loop.', 'H', '13.5'),
]
ALL = []


def tag(d, sec):
    return f'*({d} · {sec})*'


def blanks(s):
    return '`'.join(x.replace('_' * 8, r'\_' * 8) if i % 2 == 0 else x for i, x in enumerate(s.split('`')))


def page(name, title, note, items):
    write(f'questions/{name}.md', f'# Chapter 13: Python with MySQL: {title} ({len(items)})\n\n*Chapter 13 · Questions (online). {note} Write your answer first, then open ours. In brackets: '
          'the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*\n\n' + ''.join(items))
    ALL.append((name, title, len(items)))


def one(items):
    return [blanks(f'**Q{i}.** {q} {tag(d, s)}\n\n') + fold(f'{a}. *Why:* {w}') for i, (q, a, w, d, s) in enumerate(items, 1)]


def link(t):
    n = file(t)
    return f'[{n}](../../../assets/sql/{n}){{ download="{n}" }}'


def outputs(srv):
    load(srv, 'BIRD')
    first = '*The table for all six questions:*\n\n**BIRD** (database `GARDEN`; to try the programs: ' + link('BIRD') + ')\n\n' + table_now(srv, 'BIRD')
    first += 'Every question begins with this table as it stands here.\n\n'
    out = []
    for i, (t, body, typed, changes, why, d, s) in enumerate(OUT, 1):
        load(srv, t)
        src = whole(t, body)
        r = run(src, typed, changes)
        ask = f' The user types **{typed[0]}**.' if typed else ''
        out.append((first if i == 1 else '') + f'**Q{i}.** What does this program print?{ask} [2] {tag(d, s)}\n\n' + code(src) + fold(box(r) + why))
        if i == 5:
            ok(run(src, ('6',))[-1] == '2 birds, first Myna')
    return out


def errors(srv):
    out = []
    for i, (meant, good, bad, typed, changes, d, s) in enumerate(ERR, 1):
        srv.fresh()
        want = run(good, typed, changes)
        after = P.tables()
        wrong = good
        for right, false, _ in bad:
            ok(good.count(right) == 1, right)
            wrong = wrong.replace(right, false)
            srv.fresh()
            k, r = quick_safe(good.replace(right, false), typed)
            ok(k == 'error' or r != want or P.tables() != after, ('this mistake does no harm', false, r))
        t = f'**Q{i}.** *Meant:* {meant} Two errors. [2] {tag(d, s)}\n\n' + code(wrong)
        a = code(good) + ''.join(f'- `{false.strip()}` → `{right.strip()}`: {why}\n' for right, false, why in bad)
        out.append(t + fold(a + ('\n*Output:*\n\n' + box(want) if want else '')))
    return out


def quick_safe(src, typed):
    try:
        return quick(src, typed)
    except AssertionError:                      # it stopped before it asked for all the values
        return 'error', []


def gaps(srv):
    out = []
    for i, (t, fn, task, body, typed, changes, why, d, s) in enumerate(GAPS, 1):
        load(srv, t)
        closed = 'con.close()' in body.replace('⟦', '')
        src = whole(t, '@@' + body, fn)
        src = re.sub(r'( *)cur = con\.cursor\(\)\n *@@', r'\1', src, count=1)      # the cursor line is in the body
        if closed:
            src = src[:src.rindex('\n')]
        ok('@@' not in src)
        n, lines = 0, []
        for l in src.split('\n'):
            m = re.findall(r'⟦(.+?)⟧', l)
            nums = [str(n + j + 1) for j in range(len(m))]
            n += len(m)
            l = re.sub(r'⟦.+?⟧', '_' * 8, l)
            lines.append(l + ('   # ' + ', '.join(nums) if m else ''))
        answers = re.findall(r'⟦(.+?)⟧', src)
        full = src.replace('⟦', '').replace('⟧', '')
        r = run(full, typed, changes)
        gap = {3: 'three', 4: 'four', 5: 'five', 6: 'six'}[n]
        a = ''.join(f'**{j}** `{x}`' + (' · ' if j < n else '\n\n') for j, x in enumerate(answers, 1)) + code(full) + (('*Output:*\n\n' + box(r)) if r else '')
        out.append(f'**Q{i}.** {task} Fill in the {gap} gaps. [3] {tag(d, s)}\n\n**{t}**\n\n' + (load(srv, t) or '') + table_now(srv, t) + code('\n'.join(lines)) + fold(a + why))
        if i == 8:
            load(srv, t)
            ok(run(full, ('2027-02-31',)) [-1] == 'MySQL could not do this')
    return out


def programs(srv):
    out = []
    for i, (t, fn, task, body, typed, changes, why, d, s) in enumerate(WRITE, 1):
        db, user, pw = T[t][:3]
        load(srv, t)
        q = (f'**Q{i}.** The table `{t}` in the MySQL database `{db}` has the columns {columns(t)}. {task} Host `localhost`, user `{user}`, password `{pw}`. [4] {tag(d, s)}\n\n'
             + table_now(srv, t) + 'To try your program: ' + link(t) + '\n\n')
        src = whole(t, body, fn)
        r = run(src, typed, changes)
        a = code(src) + (('*Output:*\n\n' + box(r)) if r else '') + (('**The table afterwards:**\n\n' + table_now(srv, t)) if changes else '')
        out.append(q + fold(a + why))
        if i == 7:
            ok(run(src, ('99',))[-1] == 'No such tag')
    return out


def facts(srv):
    """what the 1-mark answers say, asked of Python and MySQL"""
    srv.fresh()
    ok(run(STORE.replace('import mysql.connector\n', 'import mysql.connector as db\n').replace('mysql.connector.connect', 'db.connect') + 'print(con.is_connected())') == ['True'])
    ok(run("row = ('Kochi', 3)\nprint(row[1], row[0][1])") == ['3 o'])
    S4 = STORE + 'cur.execute("SELECT * FROM PRODUCT WHERE Price > 800")\n'
    ok(run(S4 + 'cur.fetchone()\nprint(len(cur.fetchall()))') == ['3'])
    ok(run(S4 + 'rows = cur.fetchall()\nfor row in cur.fetchall():\n    print(row)\nprint("x")') == ['x'])
    ok(run(S4 + 'rows = cur.fetchall()\ncon.close()\nprint(len(rows))') == ['4'])
    bad = lambda x: ok(quick(STORE + x)[0] == 'error', x)
    U = 'cur.execute("UPDATE PRODUCT SET Price = Price + 1")\n'
    for x in (U + 'print(cur.rowcount())', U + 'print(con.rowcount)', U + 'print(len(cur))', 'num = 5006\ncur.execute("DELETE FROM ORDERS WHERE OrderNo = %s", num)',
              'num = 5006\ncur.execute("DELETE FROM ORDERS WHERE OrderNo = %s", (num))', 'num = 5006\ncur.execute("DELETE FROM ORDERS WHERE OrderNo = %s"), (num,)',
              'cur.execute(format("SELECT * FROM PRODUCT WHERE PCode = \'{}\'", "P201"))'):
        bad(x)
    k, r = quick(STORE + U + 'print(cur.fetchall())')
    print('fetchall after an UPDATE:', k, r)
    ok(k == 'error' or r == ['[]'], r)
    k, r = quick(STORE + 'cur.execute("SELECT * FROM PRODUCT WHERE PCode = \'{}\'", ("P201",))\nprint(cur.fetchall())')
    ok(k == 'error' or r == ['[]'], r)
    ok(run(STORE + 'cur.execute("DELETE FROM PRODUCT WHERE PCode = \'P999\'")\nprint(cur.rowcount)') == ['0'])
    ok(run(STORE + 'cur.execute("SELECT * FROM ORDERS WHERE ODate = %s", ("2026-11-05",))\nprint(len(cur.fetchall()))') == ['2'])
    srv.dirty = True
    srv.fresh()
    ok(run(STORE + U + 'cur.execute("DELETE FROM ORDERS WHERE OrderNo = 5006")\ncon.commit()\nprint("two")', changes=True) == ['two'])


if __name__ == '__main__':
    with Server() as srv:
        facts(srv)
        o6, e6, g8, w10 = outputs(srv), errors(srv), gaps(srv), programs(srv)
    page('01-mcq', 'multiple-choice questions', 'One mark each.', one(MCQ))
    page('02-fill-in', 'fill in the blanks', 'One mark each.', one(FILL))
    page('03-true-false', 'true or false', 'One mark each.', one(TF))
    page('04-assertion-reason', 'assertion and reason', 'One mark each. (a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is false. (d) A is false, R is true.',
         [f'**Q{i}.** **A:** {a} **R:** {r} {tag(d, s)}\n\n' + fold(f'{x}. *Why:* {w}') for i, (a, r, x, w, d, s) in enumerate(AR, 1)])
    page('05-write-the-output', 'write the output', 'Two marks each. To try a program, save the table file in `C:\\sql` and type `source C:/sql/bird.sql` at the `mysql>` prompt.', o6)
    page('06-find-the-errors', 'find and correct the errors', 'Two marks each, one for each error; on the tables of the store.', e6)
    page('07-complete-the-program', 'complete the program', 'Three marks each. The number after `#` tells which gap it is. The files of these tables are on the page *Write a program or a function*.', g8)
    page('08-write-the-program', 'write a program or a function', 'Four marks each, as in the examination. To try a program, save its table file in `C:\\sql` and type, for example, `source C:/sql/lighthouse.sql` at the `mysql>` prompt. In your own MySQL, write your own user and password in the place of those in the question.', w10)
    total = sum(n for *_, n in ALL)
    ok([n for *_, n in ALL] == [12, 6, 6, 6, 6, 6, 8, 10] and total == 60, ALL)
    for q, a, *_ in MCQ:
        ok(all(f'({x})' in q for x in 'abcd') and a in q, q)
    ok({a for _, a, *_ in MCQ} == {'(a)', '(b)', '(c)', '(d)'} and {x[2] for x in AR} == {'(a)', '(b)', '(c)', '(d)'})
    for t in T:
        ok(len(re.findall(rf'\b({t}|{T[t][0]})\b', MD)) == 0, ('a table or database of the book', t))
    plain = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`]|\([a-dA-D]\).*', '', s)).strip().lower()
    printed = [plain(x) for x in re.findall(r'^\*\*(?:Q?\d+\.)\*\* (.+)$', MD, re.M)] + [plain(x) for x in re.findall(r'^\((?:\d|[a-g])\) (.+)$', MD, re.M)]
    practice = [plain(x) for p in D.glob('more-13-*.md') for x in re.findall(r'^\*\*\d+\.\*\* (.+)$', p.read_text(encoding='utf-8'), re.M)]
    ok(len(printed) >= 35 and len(practice) >= 51, (len(printed), len(practice)))
    mine = [x[0] for x in MCQ + FILL + TF] + [f'A: {a} R: {r}' for a, r, *_ in AR]
    near = sorted(((difflib.SequenceMatcher(None, plain(a), b).ratio(), plain(a)[:100], b[:100]) for a in mine for b in printed + practice if len(b) > 25), reverse=True)[:5]
    for x in near:
        print(round(x[0], 2), '|', x[1], '|', x[2])
    ok(near[0][0] < 0.85, near[0])
    write('questions/index.md', '# Chapter 13: Python with MySQL: questions\n\n*Chapter 13 · Questions (online). '
          f'{total} questions with answers, by type: "More are online, sorted by type", as the book says before its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], [[f'[{t[0].upper() + t[1:]}]({n}.md)', k] for n, t, k in ALL] + [['**All**', f'**{total}**']], 'lc')
          + 'All of them are new. The questions that are based on the CBSE papers stand in the book, each with its paper.\n\n'
          '**The most important page** is *Write a program or a function*: every recent paper has such a question, for 4 marks. Do *Complete the program* first: it has the same programs with some words left out.\n')
    print(total, 'questions;', checks[0], 'checks passed')
