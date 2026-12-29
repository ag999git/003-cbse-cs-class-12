"""Chapter 11 online: the pages of sections 11.1 to 11.5 (29 Dec 2026).
Run:  py -3.12 -X utf8 tools/ch11_pages_a.py   (from the repository folder)."""
import shutil

from ch11_common import CH, IMG, box, fig, fold, head, item, make, ok, sql, table, three_tables, write
from watermark_v1 import verify

for n in ('c11-char-varchar-v1.png', 'c11-create-v1.png', 'c11-select-v1.png', 'c11-like-v1.png', 'c11-left-v1.png',
          'c11-server-v1.png', 'c11-map-v1.png', 'c11-growing-v1.png'):
    ok(verify(CH / 'images' / n)[0], n)
    shutil.copy2(CH / 'images' / n, IMG / n)
GUIDE = '../../get-started/'


# ------------------------------------------------------------------ 11.1
def p1(srv):
    t = head('Online for 11.1: SQL and MySQL', '11.1',
             'You learn SQL by typing it. So the first thing on this page is a place to type; the second is a practice on the two families of commands.')
    t += f'''**No MySQL yet?** Go to [Where will I type SQL?]({GUIDE}where-will-i-type-sql.md) first: it takes you to the right page for your computer.

## Do it yourself: MySQL on your computer

| Step | Page | Time |
|:-:|---|---|
| 1 | [Install MySQL, screen by screen]({GUIDE}install-mysql.md) | about 30 minutes |
| 2 | [MySQL: the first ten minutes]({GUIDE}mysql-first-ten-minutes.md) | 10 minutes |
| 3 | [MySQL: when things go wrong]({GUIDE}mysql-when-things-go-wrong.md) | only when you need it |

**The store's three tables in one file:** [store.sql](../../assets/sql/store.sql){{ download="store.sql" }}. Put it into the folder `C:\\sql` and type at the `mysql>` prompt:

```text
source C:/sql/store.sql
```

You can use this line again at any time: it makes the three tables new, exactly as the book prints them.

''' + fig('c11-server-v1.png', 'The client and the MySQL server on one laptop, and in a real store', 'Figure 11.1 of the book, larger: the window in which you type is the client; the server works behind it.') + '''## Practice: DDL or DML

''' + fig('c11-map-v1.png', 'The map of the SQL commands', 'Figure 11.2 of the book, larger. Use it for the twenty tasks: the left half is DDL, the right half DML.') + '''Twenty tasks of people who look after the store, a school or a library. For each, ask one question: does it change the **design** of a table, or does it work with the **data** in it? Say DDL or DML, and name the command.

'''
    items = [
        ('A new customer, Frank, opens an account.', 'DML', 'INSERT', 'A row is added. The columns stay as they are.'),
        ('The store wants to keep the date of birth of every customer from now on.', 'DDL', 'ALTER', 'The table gets a new **column**.'),
        ('Carol has moved from Pune to Delhi.', 'DML', 'UPDATE', 'One value in one row changes.'),
        ('The manager wants to see all orders of November.', 'DML', 'SELECT', 'The data are read. In your syllabus `SELECT` belongs to DML.'),
        ('A table for the complaints of customers is needed; there is none yet.', 'DDL', 'CREATE', 'A new design is made. It has no rows yet.'),
        ('Order 5004 was cancelled and must go.', 'DML', 'DELETE', 'A row is removed.'),
        ('The table of last year\'s coupons is no longer needed at all.', 'DDL', 'DROP', 'The whole table goes, its design too.'),
        ('All coupons of last year are to be removed, but the empty table is kept for the new ones.', 'DML', 'DELETE', 'Only the rows go. Compare this with the task before it.'),
        ('Names of up to 40 letters must fit into the column `Name`.', 'DDL', 'ALTER', 'The type of the column changes: `MODIFY`, inside `ALTER TABLE`.'),
        ('Every jacket becomes ₹200 cheaper.', 'DML', 'UPDATE', 'Values change, perhaps in many rows. How many does not matter.'),
        ('A school no longer wants to store the religion of its students.', 'DDL', 'ALTER', 'A column is removed: `ALTER TABLE … DROP …`.'),
        ('Twenty students of the new class are entered.', 'DML', 'INSERT', 'Twenty rows are added.'),
        ('A library was made without a key. `BookNo` shall be the primary key.', 'DDL', 'ALTER', 'A constraint is a part of the design: `ADD PRIMARY KEY`.'),
        ('Which books cost more than ₹500?', 'DML', 'SELECT', 'A question to the data.'),
        ('A new, empty database for the school\'s sports day.', 'DDL', 'CREATE', '`CREATE DATABASE` makes a place for tables; there are no data yet.'),
        ('Bob\'s phone number was typed wrongly.', 'DML', 'UPDATE', 'A value is corrected.'),
        ('The practice database of the last lesson is to go, with everything in it.', 'DDL', 'DROP', '`DROP DATABASE`: tables, designs and rows, all at once.'),
        ('The fine for every late book is set to 0.', 'DML', 'UPDATE', 'The value becomes 0. The column `Fine` is still there.'),
        ('The column `Fine` itself is no longer wanted.', 'DDL', 'ALTER', 'Now the column goes. Compare this with the task before it.'),
        ('All members who have left the library are taken out of the table.', 'DML', 'DELETE', 'Rows are removed, and the cardinality falls.'),
    ]
    fam = {'DDL': {'CREATE', 'ALTER', 'DROP'}, 'DML': {'INSERT', 'UPDATE', 'DELETE', 'SELECT'}}
    for i, (q, f, c, why) in enumerate(items, 1):
        ok(c in fam[f], q)
        t += item(i, q, f'**{f}**, `{c}`. {why}')
    ok(len(items) == 20 and sum(f == 'DDL' for _, f, *_ in items) == 9)
    t += '**Your score.** 18 or more: go on. Fewer: read the two families in the book again, and look at the pairs 7 and 8, 18 and 19. In each pair almost the same words are used, but one changes the data and the other the design.\n'
    write('more-11-1-sql-and-mysql.md', t)


# ------------------------------------------------------------------ 11.2
def p2(srv):
    t = head('Online for 11.2: data types and constraints', '11.2', 'First watch what `CHAR` and `VARCHAR` do with a word; then choose the types and rules for fifteen columns.')
    t += '''## See it: a word in CHAR(10) and VARCHAR(10)

Type a word. The boxes show the places it takes in each type.

<div class="c11box" id="c11-char" data-n="10">
<noscript>This part needs JavaScript. The picture below shows the same for one word.</noscript>
</div>

''' + fig('c11-char-varchar-v1.png', 'The city Pune in CHAR(10) and in VARCHAR(10)', 'Figure 11.3 of the book, larger.') + '''**What to try**

1. A short word such as `Pune`. How many places stay empty in `CHAR(10)`?
2. A word of exactly ten letters, such as `Chandigarh`. Now both types take the same.
3. A longer word, such as `Visakhapatnam`. Both refuse it.
4. Two words, such as `New Delhi`. The space between them counts too.

## Practice: type and constraints

Fifteen columns. For each, write the name, the type and the constraints it needs, as you would write them inside `CREATE TABLE`. Read every word: "must be given", "no two" and "need not" decide.

'''
    groups = [
        ('A school: the table STUDENT', 'STUDENT', [
            ('The admission number, always five characters, such as `A1042`. It finds one student.', 'AdmNo CHAR(5) PRIMARY KEY', 'All values have the same length: `CHAR`. It finds the row, so it is the primary key, and `NOT NULL UNIQUE` need not be written.'),
            ('The student\'s name. It must be given.', 'SName VARCHAR(30) NOT NULL', 'Names have different lengths. No `UNIQUE`: two students may have the same name.'),
            ('The date of birth. It must be given.', 'DOB DATE NOT NULL', 'A date is not a text: with `DATE`, MySQL refuses a day that does not exist, such as 31 February.'),
            ('The percentage in the last examination, such as 82.5. A new student may have none.', 'Percentage FLOAT', 'There is a decimal point. No constraint: a missing percentage is NULL, not 0.'),
            ('The mobile number of a parent, ten digits. It must be given. Brothers and sisters may have the same.', 'Mobile CHAR(10) NOT NULL', 'You never calculate with it, so it is a text of fixed length. **No `UNIQUE`:** a sister could not be entered.')]),
        ('A clinic: the table VISIT', 'VISIT', [
            ('The number of the visit: 1, 2, 3 and so on. It finds one visit.', 'VisitNo INT PRIMARY KEY', 'A whole number that finds the row.'),
            ('The blood group, such as `O+` or `AB-`. It may not be known.', 'BloodGroup VARCHAR(3)', 'Two or three characters: the lengths differ. NULL means "not known".'),
            ('The temperature, such as 98.6. The nurse must always write it down.', 'Temperature FLOAT NOT NULL', 'A decimal point, and it must be given.'),
            ('The doctor\'s remarks, at most 100 characters. Often there are none.', 'Remarks VARCHAR(100)', '`CHAR(100)` would fill every short remark up to 100 places.'),
            ('The receipt number, exactly 8 letters and digits. Every visit gets one, and no two are the same. `VisitNo` is the primary key already.', 'ReceiptNo CHAR(8) NOT NULL UNIQUE', 'It is a candidate key too, but a table has only one primary key. For the other one write both constraints.')]),
        ('A railway: the table TICKET', 'TICKET', [
            ('The PNR, exactly ten digits. It finds one ticket.', 'PNR CHAR(10) PRIMARY KEY', 'It looks like a number, but nobody adds PNRs, and a zero at the start would be lost in a number.'),
            ('The train number, always five digits, such as `02951`. It must be given, and many tickets have the same one.', 'TrainNo CHAR(5) NOT NULL', 'As an `INT`, `02951` would become 2951. Many tickets are for one train: no `UNIQUE`.'),
            ('The date of the journey. It must be given.', 'JDate DATE NOT NULL', 'With `DATE` the tickets can be compared and sorted by day.'),
            ('The number of passengers on the ticket. It must be given.', 'Passengers INT NOT NULL', 'A whole number, and the railway adds these numbers up.'),
            ('The e-mail address, at most 40 characters. It need not be given, but one address may stand on only one ticket.', 'Email VARCHAR(40) UNIQUE', '`UNIQUE` without `NOT NULL`: several tickets without an address are allowed, two with the same address are not.')]),
    ]
    i = 0
    for title, name, cols in groups:
        t += f'### {title}\n\n'
        for q, d, why in cols:
            i += 1
            t += item(i, q, sql(d) + why)
        q = f'CREATE TABLE {name} (\n  ' + ',\n  '.join(d for _, d, _ in cols) + ');'
        kind, out = srv.run(q)
        ok(kind == 'output', out)
        t += '**The whole table.** Put the five columns together:\n\n' + fold(sql(q) + box(srv.go_on(f'DESCRIBE {name};', rows=False)[1]) + 'Look at the columns `Null` and `Key`: they show the constraints you chose.', 'The command, and what DESCRIBE shows')
    ok(i == 15)
    # facts said above
    ok(srv.run("CREATE TABLE T (D DATE); INSERT INTO T VALUES ('2026-02-31');")[0] == 'error')
    ok(srv.run("CREATE TABLE T (A INT PRIMARY KEY, E VARCHAR(40) UNIQUE); INSERT INTO T VALUES (1, NULL), (2, NULL);")[0] == 'output')
    ok(srv.run("CREATE TABLE T (A INT PRIMARY KEY, E VARCHAR(40) UNIQUE); INSERT INTO T VALUES (1, 'a'), (2, 'a');")[0] == 'error')
    ok('| 2951 |' in '\n'.join(srv.run("CREATE TABLE T (N INT); INSERT INTO T VALUES ('02951'); SELECT * FROM T;")[1]))
    for w, good in (('Chandigarh', True), ('Visakhapatnam', False), ('New Delhi', True)):
        for ty in ('CHAR(10)', 'VARCHAR(10)'):
            k, o = srv.run(f"CREATE TABLE T (C {ty}); INSERT INTO T VALUES ('{w}');")
            ok((k == 'output') == good and (good or "Data too long for column 'C'" in o[-1]), (w, ty, o))
    t += '**A length is your choice.** `VARCHAR(30)` or `VARCHAR(40)` for a name are both right. A `CHAR` must have exactly the length of its values.\n'
    t += '\n<script src="../../../assets/javascripts/ch11-see.js"></script>\n'
    write('more-11-2-data-types-and-constraints.md', t)


# ------------------------------------------------------------------ 11.3
def p3(srv):
    t = head('Online for 11.3: database commands', '11.3', 'Ten short tasks. Write each command on paper, open the answer, and compare letter by letter.')
    t += '## Practice: ten tasks with databases\n\nThe tasks follow each other: what you made in one is there in the next.\n\n'
    items = [
        ('Make a database with the name `School`.', 'CREATE DATABASE School;', '`CREATE`, then what is made, then its name.'),
        ('Make a second one for the library, with the name `Library`.', 'CREATE DATABASE Library;', 'One MySQL can hold many databases.'),
        ('Show the names of all databases.', 'SHOW DATABASES;', '`DATABASES` with an S: you ask for all of them. The names you did not make belong to MySQL.'),
        ('You want to work with the tables of `School`. Go into it.', 'USE School;', 'Only `USE` and the name. `USE DATABASE School;` is wrong.'),
        ('Which tables does it have?', 'SHOW TABLES;', 'None yet, so MySQL answers `Empty set`. That is not an error.'),
        ('Change over to `Library`.', 'USE Library;', 'You need not leave `School` first. One database is in use at a time.'),
        ('Make a database for the project **My Shop**.', 'CREATE DATABASE My_Shop;', 'A name has no space. `MyShop` is right too.'),
        ('The library project is over. Remove its database.', 'DROP DATABASE Library;', '`DROP`, not `DELETE`. Everything in it goes, and MySQL does not ask first.'),
        ('Look whether it has gone.', 'SHOW DATABASES;', '`library` is no longer in the list.'),
        ('Your friend has filled `School` with test tables. You want it empty again, under the same name, and ready to work in.', 'DROP DATABASE School;\nCREATE DATABASE School;\nUSE School;', 'Three commands. `CREATE` alone would fail: `database exists`. And after `DROP` no database is in use, so `USE` is needed again.'),
    ]
    from ch11_common import R  # the tasks run one after the other on an empty server
    R.empty_server()
    db = None
    for i, (q, c, why) in enumerate(items, 1):
        kind, out, db = R.run(c, db)
        ok(kind == 'output', (c, out))
        res = box(out) if out and c.startswith(('SHOW', 'CREATE', 'DROP DATABASE L')) and '\n' not in c else ''
        t += item(i, q, sql(c) + res + why)
    ok(db.lower() == 'school')
    ok(R.run('CREATE DATABASE School;', None)[1][-1].endswith('database exists'))
    ok(R.run('CREATE DATABASE My Shop2;', None)[0] == 'error')
    R.run('DROP DATABASE School;', 'school')
    srv.dirty = True
    ok(len(items) == 10)
    t += '''## The small things that cost marks

| Wrong | Right | Why |
|---|---|---|
| `SHOW DATABASE;` | `SHOW DATABASES;` | you list all of them |
| `USE DATABASE Store;` | `USE Store;` | only the name follows `USE` |
| `DELETE DATABASE Store;` | `DROP DATABASE Store;` | `DELETE` removes only rows |
| `CREATE Store;` | `CREATE DATABASE Store;` | MySQL must know what to make |
| `DROP DATABASE;` | `DROP DATABASE Store;` | it must know which one |
'''
    for w in ('SHOW DATABASE;', 'DELETE DATABASE Store;', 'CREATE Store;', 'DROP DATABASE;'):
        ok(srv.run(w)[0] == 'error', w)
    srv.dirty = True
    write('more-11-3-database-commands.md', t)


# ------------------------------------------------------------------ 11.4
def p4(srv):
    t = head('Online for 11.4: table commands', '11.4', 'Four tables to make and change, and fifteen `ALTER TABLE` commands with a mistake in each.')
    t += fig('c11-create-v1.png', 'The parts of CREATE TABLE', 'Figure 11.4 of the book, larger: each column has a name, a type and, if needed, a constraint.')
    t += '''## Practice: four tables to make and change

First write `CREATE TABLE`. Then write one command for each wish of the owner. Different lengths for `VARCHAR` are right too.

'''
    four = [
        ('**A parcel service: PARCEL.** Each parcel has a parcel number (a whole number, which finds the parcel), the name of the receiver (must be given), its weight in kg, such as 2.5, and the date on which it was sent.\n\n'
         '*The owner\'s wishes:* (a) the phone number of the receiver is needed too; (b) names of up to 50 letters must fit, and a name must still be given; (c) the weight is no longer stored.',
         'CREATE TABLE PARCEL (\n  ParcelNo INT PRIMARY KEY,\n  Receiver VARCHAR(30) NOT NULL,\n  Weight FLOAT,\n  SentOn DATE);',
         ['ALTER TABLE PARCEL ADD Phone CHAR(10);', 'ALTER TABLE PARCEL MODIFY Receiver VARCHAR(50) NOT NULL;', 'ALTER TABLE PARCEL DROP Weight;'], 'PARCEL',
         'In (b) the words `NOT NULL` are written again. Without them the rule would be lost.'),
        ('**A garden shop: PLANT.** Each plant has a code of four characters, a name (must be given), its height in whole centimetres and its price in whole rupees. The table is made **without** a primary key.\n\n'
         '*The owner\'s wishes:* (a) the code shall be the primary key; (b) the colour of the flowers is needed; (c) the height shall have a decimal point.',
         'CREATE TABLE PLANT (\n  PlantCode CHAR(4),\n  PlantName VARCHAR(20) NOT NULL,\n  Height INT,\n  Price INT);',
         ['ALTER TABLE PLANT ADD PRIMARY KEY (PlantCode);', 'ALTER TABLE PLANT ADD Colour VARCHAR(10);', 'ALTER TABLE PLANT MODIFY Height FLOAT;'], 'PLANT',
         'In (a) the column stands in brackets. `DESCRIBE` now shows `PRI`, and `NO` under `Null`.'),
        ('**An animal doctor: PET.** Each pet has a number (which finds it), a name (must be given), its kind, such as Dog or Parrot, and a chip number of exactly 15 digits. Many pets have no chip, but no two have the same.\n\n'
         '*The owner\'s wishes:* (a) the kind must always be given; (b) the date of birth is needed; (c) the primary key is removed, because a new numbering is planned.',
         'CREATE TABLE PET (\n  PetNo INT PRIMARY KEY,\n  PetName VARCHAR(15) NOT NULL,\n  Kind VARCHAR(10),\n  ChipNo CHAR(15) UNIQUE);',
         ['ALTER TABLE PET MODIFY Kind VARCHAR(10) NOT NULL;', 'ALTER TABLE PET ADD DOB DATE;', 'ALTER TABLE PET DROP PRIMARY KEY;'], 'PET',
         'In (c) the name of the column is not written: a table has only one primary key. The column `PetNo` stays, and so does its `NO` under `Null`.'),
        ('**A school that lends its halls: two tables.** `HALL`: the hall number (a whole number, finds the hall) and the number of seats (must be given). `BOOKING`: the booking number (a whole number, finds the booking), the hall number (must be given, and must be a hall that exists), the date (must be given).\n\n'
         '*The owner\'s wishes:* (a) the name of the person who books is needed; (b) all of this was only a test: remove both tables.',
         'CREATE TABLE HALL (\n  HallNo INT PRIMARY KEY,\n  Seats INT NOT NULL);\nCREATE TABLE BOOKING (\n  BookingNo INT PRIMARY KEY,\n  HallNo INT NOT NULL,\n  BDate DATE NOT NULL,\n  FOREIGN KEY (HallNo)\n    REFERENCES HALL(HallNo));',
         ['ALTER TABLE BOOKING ADD BookedBy VARCHAR(20);', 'DROP TABLE BOOKING;\nDROP TABLE HALL;'], None,
         '`HALL` is made first and removed last. While `BOOKING` points to it, MySQL refuses `DROP TABLE HALL;`.'),
    ]
    for i, (q, make, changes, desc, why) in enumerate(four, 1):
        kind, out = srv.run(make)
        ok(kind == 'output', out)
        a = '**Make it**\n\n' + sql(make) + '**Change it**\n\n'
        for letter, c in zip('abc', changes):
            if c.startswith('DROP TABLE BOOKING'):
                ok(srv.go_on('DROP TABLE HALL;')[0] == 'error')
            kind, out = srv.go_on(c)
            ok(kind == 'output', (c, out))
            a += f'({letter})\n\n' + sql(c)
        if desc:
            a += f'**The table at the end:** `DESCRIBE {desc};`\n\n' + box(srv.go_on(f'DESCRIBE {desc};', rows=False)[1])
        t += item(i, q, a + why)
    t += '''## Practice: find the mistake in ALTER TABLE

Fifteen commands. Each has **one** mistake. The task stands before the command; find the mistake and write the command correctly. `COUPON` has the columns `Code CHAR(6)`, `Percent INT` and `Serial INT`; whether it has a primary key is said in the task.

'''
    C0 = 'CREATE TABLE COUPON (Code CHAR(6), Percent INT, Serial INT);'
    C1 = 'CREATE TABLE COUPON (Code CHAR(6) PRIMARY KEY, Percent INT, Serial INT);'
    P = 'ALTER TABLE PRODUCT '
    K = 'ALTER TABLE CUSTOMER '
    bad = [
        ('', 'Add a column `DOB` to `CUSTOMER`.', 'ALTER CUSTOMER ADD DOB DATE;', K + 'ADD DOB DATE;', 'The word `TABLE` is missing.'),
        ('', 'Add a column `DOB` to `CUSTOMER`.', K + 'ADD DOB;', K + 'ADD DOB DATE;', 'The type is missing. A new column always needs one.'),
        ('', 'Add a column `DOB` to `CUSTOMER`.', K + 'ADD DATE DOB;', K + 'ADD DOB DATE;', 'First the name, then the type, as in `CREATE TABLE`.'),
        ('', 'Remove the column `Size` from `PRODUCT`.', P + 'DELETE Size;', P + 'DROP Size;', '`DELETE` removes rows. A column is taken out with `DROP`.'),
        ('', 'Add a column `Colour` to `PRODUCT`.', P + 'INSERT Colour VARCHAR(10);', P + 'ADD Colour VARCHAR(10);', '`INSERT` adds rows. A column is added with `ADD`.'),
        ('', 'Cities of up to 25 letters must fit.', K + 'UPDATE City VARCHAR(25);', K + 'MODIFY City VARCHAR(25);', '`UPDATE` changes values. The type of a column is changed with `MODIFY`.'),
        ('', 'Cities of up to 25 letters must fit.', K + 'MODIFY City 25;', K + 'MODIFY City VARCHAR(25);', 'The whole type is written, not only the new length.'),
        ('', 'Add a column `Colour` to `PRODUCT`.', P + 'ADD Colour VARCHAR;', P + 'ADD Colour VARCHAR(10);', '`VARCHAR` needs its length.'),
        (C0, '`COUPON` has no primary key. Make `Code` the primary key.', 'ALTER TABLE COUPON ADD PRIMARY KEY Code;', 'ALTER TABLE COUPON ADD PRIMARY KEY (Code);', 'The column must stand in brackets.'),
        (C1, '`COUPON` has the primary key `Code`. Remove the key.', 'ALTER TABLE COUPON DROP PRIMARY KEY (Code);', 'ALTER TABLE COUPON DROP PRIMARY KEY;', 'When the key is removed, its column is not named: there is only one key.'),
        (C1, '`COUPON` has the primary key `Code`. From now on `Serial` shall be the primary key.', 'ALTER TABLE COUPON ADD PRIMARY KEY (Serial);', 'ALTER TABLE COUPON DROP PRIMARY KEY;\nALTER TABLE COUPON ADD PRIMARY KEY (Serial);', 'A table has only one primary key. The old one must go first.'),
        ('', 'Remove the column `Size` from `PRODUCT`.', P + 'DROP COLUMN Size VARCHAR(3);', P + 'DROP COLUMN Size;', 'To remove a column its name is enough. The word `COLUMN` is allowed.'),
        ('', 'Add a column `Colour` to `PRODUCT`.', P + "ADD 'Colour' VARCHAR(10);", P + 'ADD Colour VARCHAR(10);', 'Quotes are for values. The names of columns and tables have none.'),
        ('', 'Add two columns to `PRODUCT`, `Weight` and `Colour`.', P + 'ADD Weight FLOAT, Colour VARCHAR(10);', P + 'ADD Weight FLOAT;\n' + P + 'ADD Colour VARCHAR(10);', 'One `ADD` does not serve two columns written like this. Two commands are always right.'),
        ('', 'Names of up to 30 letters must fit in `CUSTOMER`. A name must still be given.', K + 'MODIFY Name VARCHAR(30);', K + 'MODIFY Name VARCHAR(30) NOT NULL;', '**This one gives no error**, and so it is the most dangerous. But `NOT NULL` has gone: `MODIFY` writes the whole rule anew.'),
    ]
    for i, (setup, task, wrong, right, why) in enumerate(bad, 1):
        srv.fresh(setup)
        kind, out = srv.go_on(wrong)
        ok((kind == 'error') == (i != 15), (wrong, out))
        said = f'MySQL says: `{out[-1]}`\n\n' if i != 15 else ''
        if i == 15:
            ok(any('Name' in l and '| YES' in l for l in srv.go_on('DESCRIBE CUSTOMER;')[1]))
        srv.fresh(setup)
        kind, out = srv.go_on(right)
        ok(kind == 'output', (right, out))
        t += item(i, f'{task}\n\n' + sql(wrong).rstrip('\n'), f'{why}\n\n' + sql(right) + said)
    ok(len(bad) == 15 and len(four) == 4)
    t += '**Four words to keep apart.** For **columns**: `ADD`, `MODIFY`, `DROP`, always inside `ALTER TABLE`. For **rows**: `INSERT`, `UPDATE`, `DELETE`. Seven of the fifteen mistakes above mix them up or leave out a type.\n'.replace('Four words to keep apart', 'Two sets of words to keep apart').replace('Seven of the fifteen mistakes above mix them up or leave out a type.', 'Commands 4, 5 and 6 mix the two sets.')
    write('more-11-4-table-commands.md', t)


# ------------------------------------------------------------------ 11.5
def p5(srv):
    t = head('Online for 11.5: adding rows', '11.5', 'Twelve rows for the store\'s tables. MySQL checks each one against the rules, and so do you, before you look.')
    t += '''## Practice: is the row accepted?

For each row say: **accepted or refused?** If it is refused, which constraint refuses it? Then write the command. Every task begins with the tables as they are printed in the book; the rows of the other tasks are not in them.

The rules, once more:

| Table | Rules |
|---|---|
| `CUSTOMER` | `CustID` primary key · `Name` not null · `Phone` not null and unique · `Email`, `City` free |
| `PRODUCT` | `PCode` primary key · `PName` not null · the others free |
| `ORDERS` | `OrderNo` primary key · `CustID` must be a customer, or NULL · `PCode` not null, must be a product · the others free |

''' + three_tables(srv)
    I = 'INSERT INTO {} VALUES\n  ({});'.format
    rows = [
        ('Customer C106: Frank, phone 9000000106, no e-mail address, Delhi.', I('CUSTOMER', "'C106', 'Frank', '9000000106', NULL, 'Delhi'"), None, 'C106 is new, the phone number is new, and `Email` may be NULL.'),
        ('Customer C103: Grace, phone 9000000107, grace@example.com, Pune.', I('CUSTOMER', "'C103', 'Grace', '9000000107',\n   'grace@example.com', 'Pune'"), 'PRIMARY KEY', 'C103 is Carol already.'),
        ('Customer C106: Heidi, phone 9000000102, no e-mail address, Delhi.', I('CUSTOMER', "'C106', 'Heidi', '9000000102', NULL, 'Delhi'"), 'UNIQUE', 'Bob has this phone number.'),
        ('Customer C106: the name was not asked; phone 9000000108, no e-mail address, Pune.', I('CUSTOMER', "'C106', NULL, '9000000108', NULL, 'Pune'"), 'NOT NULL', '`Name` must be given.'),
        ('Customer C107: Ivan, phone 9000000109, alice@example.com (he uses his sister\'s address), Kochi.', I('CUSTOMER', "'C107', 'Ivan', '9000000109',\n   'alice@example.com', 'Kochi'"), None, 'Alice has the same address, but `Email` is not `UNIQUE` in this table. MySQL checks only the rules you gave it.'),
        ('Product P207: White Shirt, category Shirt, size M; the price is not fixed yet.', I('PRODUCT', "'P207', 'White Shirt', 'Shirt', 'M', NULL"), None, '`Price` has no `NOT NULL`. Don\'t write 0: that would mean "free of charge".'),
        ('Order 5007: customer C109, product P201, 1 piece, 1 December 2026.', I('ORDERS', "5007, 'C109', 'P201', 1, '2026-12-01'"), 'FOREIGN KEY', 'There is no customer C109.'),
        ('Order 5007: a guest without an account, product P205, 2 pieces, 1 December 2026.', I('ORDERS', "5007, NULL, 'P205', 2, '2026-12-01'"), None, 'A foreign key may be NULL, unless `NOT NULL` forbids it.'),
        ('Order 5007: customer C102, but the product was forgotten; 1 piece, 1 December 2026.', I('ORDERS', "5007, 'C102', NULL, 1, '2026-12-01'"), 'NOT NULL', '`PCode` is a foreign key too, but it has `NOT NULL`. Compare it with order 8.'.replace('order 8', 'task 8')),
        ('Order 5006: customer C104, product P202, 1 piece, 2 December 2026.', I('ORDERS', "5006, 'C104', 'P202', 1, '2026-12-02'"), 'PRIMARY KEY', 'Order number 5006 is used already.'),
        ('Order 5007: customer C102, product P209, 1 piece, 2 December 2026.', I('ORDERS', "5007, 'C102', 'P209', 1, '2026-12-02'"), 'FOREIGN KEY', 'There is no product P209. The product must be added first, and then its order.'),
        ('Customer C108: Judy, no phone, judy@example.com, Kolkata.', I('CUSTOMER', "'C108', 'Judy', NULL,\n   'judy@example.com', 'Kolkata'"), 'NOT NULL', '`UNIQUE` alone would allow NULL. It is `NOT NULL` that refuses the row.'),
    ]
    says = {'PRIMARY KEY': ('Duplicate entry', '.PRIMARY'), 'UNIQUE': ('Duplicate entry', 'customer.Phone'), 'NOT NULL': ('cannot be null',), 'FOREIGN KEY': ('foreign key constraint fails',)}
    for i, (q, c, rule, why) in enumerate(rows, 1):
        kind, out = srv.run(c)
        ok((kind == 'output') == (rule is None), (c, out))
        if rule:
            ok(all(w in out[-1] for w in says[rule]), (rule, out))
            msg = out[-1].split(' (`store`')[0]
            a = f'**Refused** by `{rule}`. {why}\n\n' + sql(c) + box([msg])
        else:
            a = f'**Accepted.** {why}\n\n' + sql(c) + box(out)
        t += item(i, q, a)
    ok(sum(r[2] is None for r in rows) == 4 and len(rows) == 12)
    t += '**Four are accepted, eight are refused.** In an examination write the name of the constraint **and** the reason from the table: "refused by `UNIQUE`: Bob has this phone number".\n'
    write('more-11-5-insert.md', t)


if __name__ == '__main__':
    make({'11.1': p1, '11.2': p2, '11.3': p3, '11.4': p4, '11.5': p5})
