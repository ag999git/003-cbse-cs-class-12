"""Chapter 13 online: four connectivity programs for the report file (30 Dec 2026; online plan section 5, O13-7): display and search, add, change, delete.
Each with its table (assets/sql), its program (assets/python), two runs and five viva questions. Every run is a program of its own.
Run:  py -3.12 -X utf8 tools/ch13_report_programs.py   (from the repository folder)."""
import re

from ch13_common import MD, P, Server, box, checks, code, download, fold, ok, run, write
from ch13_tables import T, file, load, table_now

CON = '''con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="{}")
cur = con.cursor()
'''
# table, file, title, aim, program, runs (typed values, does it change the table?, what it shows), five viva questions
SETS = [
    ('NOVEL', 'report_novels.py', 'display and search', 'To display all the novels of a reading club, and to search for the novels of one author.',
     '''# display all novels, then search by the author
import mysql.connector
''' + CON.format('READERS') + '''
# display all
cur.execute("SELECT * FROM NOVEL")
rows = cur.fetchall()
print("All novels:")
for row in rows:
    print(row[0], row[1], "by", row[2], "- copies:", row[3])
print("Number of novels:", len(rows))

# search
author = input("Author to search for: ")
query = "SELECT Title, Copies FROM NOVEL WHERE Author = %s"
cur.execute(query, (author,))
found = cur.fetchall()
if found == []:
    print("No novel by", author)
else:
    for row in found:
        print(row[0], "- copies:", row[1])
con.close()''',
     [(('Grace',), False, 'an author with two novels'), (('Oscar',), False, 'an author who is not in the table')],
     [('What type is `rows`, and what type is `row`?', '`rows` is a list. `row` is a tuple: one row of the table.'),
      ('Why is `Copies` `row[3]` in the first loop, but `row[1]` in the second?', 'The index counts the columns of the **query**. The first query asks for all four columns, the second only for `Title` and `Copies`.'),
      ('Why does the program not call `commit()`?', 'It only reads. `commit()` is for changes.'),
      ('Why `fetchall()` for the search, and not `fetchone()`?', 'One author can have several novels. `fetchone()` would bring only the first.'),
      ('Why is there a comma in `(author,)`?', 'It makes a tuple with one value. `(author)` is only the string.')]),
    ('DONOR', 'report_donors.py', 'add records', 'To add blood donors to a table, as many as the user wants, and to display the table at the end.',
     '''# add donors until the user says no
import mysql.connector
''' + CON.format('BLOODBANK') + '''
query = "INSERT INTO DONOR VALUES (%s, %s, %s, %s)"
again = "y"
while again == "y":
    num = int(input("Donor number: "))
    name = input("Name: ")
    group = input("Blood group: ")
    phone = input("Phone: ")
    try:
        cur.execute(query, (num, name, group, phone))
        con.commit()
        print("Added")
    except mysql.connector.Error:
        print("Not added: is the number", num, "used already?")
    again = input("Another donor (y/n)? ")

cur.execute("SELECT * FROM DONOR")
for row in cur.fetchall():
    print(row)
con.close()''',
     [(('4', 'Dave', 'AB+', '9000000204', 'y', '5', 'Heidi', 'O+', '9000000205', 'n'), True, 'two donors are added'), (('2', 'Ivan', 'A-', '9000000206', 'n'), False, 'the number 2 is used already')],
     [('Why does the query stand before the loop?', 'It is the same for every donor. Only the values change.'),
      ('What happens without `con.commit()`?', 'The list at the end still shows the new donors, because the program sees its own changes. But when it closes, they are lost.'),
      ('Why does MySQL refuse a second donor with the number 2?', '`DonorNo` is the primary key: no value may stand there twice.'),
      ('Why is the phone number read without `int()`?', 'Its column has the type `CHAR(10)`. Nobody calculates with a phone number, and as an integer it would lose a 0 at the beginning.'),
      ('What is `try` … `except` good for here?', 'Without it, one wrong number stops the whole program. With it, the user reads a message and can go on.')]),
    ('METER', 'report_meters.py', 'change a record', 'To store the new reading of an electricity meter, and to display the units that were used.',
     '''# store a new meter reading
import mysql.connector
''' + CON.format('POWER') + '''
num = int(input("Meter number: "))
cur.execute("SELECT * FROM METER WHERE MeterNo = %s", (num,))
row = cur.fetchone()
if row is None:
    print("No such meter")
else:
    print("Owner:", row[1], " Old reading:", row[2])
    new = int(input("New reading: "))
    if new < row[2]:
        print("The new reading cannot be less. Nothing is changed.")
    else:
        query = "UPDATE METER SET Reading = %s WHERE MeterNo = %s"
        cur.execute(query, (new, num))
        con.commit()
        print("Units used:", new - row[2])
con.close()''',
     [(('502', '1105'), True, 'a right reading'), (('502', '890'), False, 'a reading that cannot be')],
     [('Why does the program search before it changes?', 'It can say that a meter does not exist, and it needs the old reading to work out the units.'),
      ('Why is `fetchone()` enough here?', '`MeterNo` is the primary key, so one row is found, or none.'),
      ('What would happen without `WHERE` in the `UPDATE`?', 'Every meter would get the same new reading.'),
      ('Why does the tuple begin with `new`?', 'The first `%s` stands after `SET Reading =`, the second after `WHERE MeterNo =`. The values follow this order.'),
      ('The old reading is still in `row[2]` after the `UPDATE`. Why?', '`row` is a tuple in the program. A change in the table does not change what was fetched before.')]),
    ('BOOKING', 'report_bookings.py', 'delete a record', 'To cancel a booking of a theatre: the program shows the booking first, and deletes it only if the user says yes.',
     '''# cancel a booking
import mysql.connector
''' + CON.format('THEATRE') + '''
num = int(input("Booking number: "))
cur.execute("SELECT * FROM BOOKING WHERE BookNo = %s", (num,))
row = cur.fetchone()
if row is None:
    print("No such booking")
else:
    print(row[1], "-", row[2], "seats on", row[3])
    sure = input("Cancel this booking (y/n)? ")
    if sure == "y":
        cur.execute("DELETE FROM BOOKING WHERE BookNo = %s", (num,))
        con.commit()
        print(cur.rowcount, "booking cancelled")
    else:
        print("Nothing is changed")
cur.execute("SELECT COUNT(*) FROM BOOKING")
print("Bookings in the table:", cur.fetchone()[0])
con.close()''',
     [(('22', 'y'), True, 'a booking is cancelled'), (('29',), False, 'a number that is not there')],
     [('Why does the program ask "y/n" before it deletes?', 'After `commit()`, a deleted row cannot be brought back. The question protects the user from a wrong number.'),
      ('What does `cur.rowcount` give after the `DELETE`?', 'The number of deleted rows; here 1.'),
      ('What does `cur.fetchone()[0]` mean in the last lines?', '`SELECT COUNT(*)` gives one row with one value, a tuple such as `(2,)`. `[0]` takes the number out.'),
      ('Which method belongs to the connection, and which to the cursor: `commit()`, `execute()`?', '`commit()` belongs to the connection `con`, `execute()` to the cursor `cur`.'),
      ('What is the difference between `DELETE FROM BOOKING` and `DROP TABLE BOOKING`?', '`DELETE` without a condition takes out all the rows, and the empty table stays. `DROP TABLE` takes away the table itself.')]),
]

if __name__ == '__main__':
    t = '''# Chapter 13: Python with MySQL: four programs for the report file

*Chapter 13 · Practise and revise. Display and search, add, change, delete: each with its table, its output and five viva questions.*

**For your report file** the syllabus asks for at least **four programs that connect Python with SQL**. Here is one of each kind.

**How to work with a program**

1. Download the table (the file that ends in `.sql`) into the folder `C:\\sql`. At the `mysql>` prompt type the `source` line that is given with it.
2. Read the aim, and try to write the program **yourself**. Then open ours, or download it.
3. Write your own MySQL password in the place of `your_password`. In the copy for your file, put `your_password` back: a password is not for a teacher's eyes.
4. Run the program twice, as we did: once with a value that is there, and once with one that is not.
5. For your file, keep the aim, the table, the program and the output of both runs. To begin again with the first table, type the `source` line again.

Make the program your own: another table, other names, one more column. In the viva you must be able to explain **every line**. If the connection does not work, see [Connect Python to MySQL](../../get-started/connect-python-to-mysql.md).

'''
    viva = 0
    with Server() as srv:
        srv.fresh()
        for i, (tb, name, title, aim, src, runs, qs) in enumerate(SETS, 1):
            db = T[tb][0]
            ok(not re.search(rf'\b({tb}|{db})\b', MD) and len(qs) == 5, tb)
            ok(max(map(len, src.split('\n'))) <= 72, name)
            load(srv, tb)
            f = file(tb)
            t += (f'## Program {i}: {title}\n\n**Aim.** {aim}\n\n**The table `{tb}`** (database `{db}`)\n\n' + table_now(srv, tb)
                  + f'The file: [{f}](../../assets/sql/{f}){{ download="{f}" }}. At the prompt: `source C:/sql/{f}`\n\n'
                  + fold(code(src), f'The program') + f'Download: {download(name, src)}\n\n')
            for j, (typed, changes, what) in enumerate(runs, 1):
                load(srv, tb)
                t += f'**Run {j}:** {what}.\n\n' + box(run(src, typed, changes, own_process=True))
            t += '**Viva questions**\n\n' + ''.join(f'{k}. {q}\n' for k, (q, _) in enumerate(qs, 1)) + '\n' + fold(''.join(f'{k}. {a}\n' for k, (_, a) in enumerate(qs, 1)), 'The answers')
            viva += len(qs)
        # what two viva answers say
        load(srv, 'DONOR')
        no = SETS[1][4].replace('        con.commit()\n', '')
        out = run(no, ('4', 'Dave', 'AB+', '9000000204', 'n'), False)
        ok("(4, 'Dave', 'AB+', '9000000204')" in out, out)
        load(srv, 'METER')
        run(SETS[2][4].replace(' WHERE MeterNo = %s"\n        cur.execute(query, (new, num))', '"\n        cur.execute(query, (new,))'), ('502', '1105'), True)
        ok({r[2] for r in P.tables()['power', 'meter']} == {1105}, 'without WHERE')
    write('report-file-programs.md', t)
    print(len(SETS), 'programs,', viva, 'viva questions;', checks[0], 'checks passed')
