# Chapter 13: Python with MySQL: four programs for the report file

*Chapter 13 · Practise and revise. Display and search, add, change, delete: each with its table, its output and five viva questions.*

**For your report file** the syllabus asks for at least **four programs that connect Python with SQL**. Here is one of each kind.

**How to work with a program**

1. Download the table (the file that ends in `.sql`) into the folder `C:\sql`. At the `mysql>` prompt type the `source` line that is given with it.
2. Read the aim, and try to write the program **yourself**. Then open ours, or download it.
3. Write your own MySQL password in the place of `your_password`. In the copy for your file, put `your_password` back: a password is not for a teacher's eyes.
4. Run the program twice, as we did: once with a value that is there, and once with one that is not.
5. For your file, keep the aim, the table, the program and the output of both runs. To begin again with the first table, type the `source` line again.

Make the program your own: another table, other names, one more column. In the viva you must be able to explain **every line**. If the connection does not work, see [Connect Python to MySQL](../../get-started/connect-python-to-mysql.md).

## Program 1: display and search

**Aim.** To display all the novels of a reading club, and to search for the novels of one author.

**The table `NOVEL`** (database `READERS`)

```text
+---------+-----------------+--------+--------+
| NovelNo | Title           | Author | Copies |
+---------+-----------------+--------+--------+
|       1 | The Silent Hill | Frank  |      3 |
|       2 | Hill of Stars   | Grace  |      1 |
|       3 | A Boat for Two  | Heidi  |      4 |
|       4 | Monsoon Letters | Grace  |      2 |
+---------+-----------------+--------+--------+
```

The file: [novel.sql](../../assets/sql/novel.sql){ download="novel.sql" }. At the prompt: `source C:/sql/novel.sql`

??? success "The program"

    ```python
    # display all novels, then search by the author
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="READERS")
    cur = con.cursor()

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
    con.close()
    ```

Download: [report_novels.py](../../assets/python/report_novels.py){ download="report_novels.py" }

**Run 1:** an author with two novels.

```text
All novels:
1 The Silent Hill by Frank - copies: 3
2 Hill of Stars by Grace - copies: 1
3 A Boat for Two by Heidi - copies: 4
4 Monsoon Letters by Grace - copies: 2
Number of novels: 4
Author to search for: Grace
Hill of Stars - copies: 1
Monsoon Letters - copies: 2
```

**Run 2:** an author who is not in the table.

```text
All novels:
1 The Silent Hill by Frank - copies: 3
2 Hill of Stars by Grace - copies: 1
3 A Boat for Two by Heidi - copies: 4
4 Monsoon Letters by Grace - copies: 2
Number of novels: 4
Author to search for: Oscar
No novel by Oscar
```

**Viva questions**

1. What type is `rows`, and what type is `row`?
2. Why is `Copies` `row[3]` in the first loop, but `row[1]` in the second?
3. Why does the program not call `commit()`?
4. Why `fetchall()` for the search, and not `fetchone()`?
5. Why is there a comma in `(author,)`?

??? success "The answers"

    1. `rows` is a list. `row` is a tuple: one row of the table.
    2. The index counts the columns of the **query**. The first query asks for all four columns, the second only for `Title` and `Copies`.
    3. It only reads. `commit()` is for changes.
    4. One author can have several novels. `fetchone()` would bring only the first.
    5. It makes a tuple with one value. `(author)` is only the string.

## Program 2: add records

**Aim.** To add blood donors to a table, as many as the user wants, and to display the table at the end.

**The table `DONOR`** (database `BLOODBANK`)

```text
+---------+-------+--------+------------+
| DonorNo | DName | BGroup | Phone      |
+---------+-------+--------+------------+
|       1 | Alice | A+     | 9000000201 |
|       2 | Bob   | O-     | 9000000202 |
|       3 | Carol | B+     | 9000000203 |
+---------+-------+--------+------------+
```

The file: [donor.sql](../../assets/sql/donor.sql){ download="donor.sql" }. At the prompt: `source C:/sql/donor.sql`

??? success "The program"

    ```python
    # add donors until the user says no
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="BLOODBANK")
    cur = con.cursor()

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
    con.close()
    ```

Download: [report_donors.py](../../assets/python/report_donors.py){ download="report_donors.py" }

**Run 1:** two donors are added.

```text
Donor number: 4
Name: Dave
Blood group: AB+
Phone: 9000000204
Added
Another donor (y/n)? y
Donor number: 5
Name: Heidi
Blood group: O+
Phone: 9000000205
Added
Another donor (y/n)? n
(1, 'Alice', 'A+', '9000000201')
(2, 'Bob', 'O-', '9000000202')
(3, 'Carol', 'B+', '9000000203')
(4, 'Dave', 'AB+', '9000000204')
(5, 'Heidi', 'O+', '9000000205')
```

**Run 2:** the number 2 is used already.

```text
Donor number: 2
Name: Ivan
Blood group: A-
Phone: 9000000206
Not added: is the number 2 used already?
Another donor (y/n)? n
(1, 'Alice', 'A+', '9000000201')
(2, 'Bob', 'O-', '9000000202')
(3, 'Carol', 'B+', '9000000203')
```

**Viva questions**

1. Why does the query stand before the loop?
2. What happens without `con.commit()`?
3. Why does MySQL refuse a second donor with the number 2?
4. Why is the phone number read without `int()`?
5. What is `try` … `except` good for here?

??? success "The answers"

    1. It is the same for every donor. Only the values change.
    2. The list at the end still shows the new donors, because the program sees its own changes. But when it closes, they are lost.
    3. `DonorNo` is the primary key: no value may stand there twice.
    4. Its column has the type `CHAR(10)`. Nobody calculates with a phone number, and as an integer it would lose a 0 at the beginning.
    5. Without it, one wrong number stops the whole program. With it, the user reads a message and can go on.

## Program 3: change a record

**Aim.** To store the new reading of an electricity meter, and to display the units that were used.

**The table `METER`** (database `POWER`)

```text
+---------+-------+---------+
| MeterNo | Owner | Reading |
+---------+-------+---------+
|     501 | Dave  |    1240 |
|     502 | Judy  |     980 |
|     503 | Oscar |    2115 |
+---------+-------+---------+
```

The file: [meter.sql](../../assets/sql/meter.sql){ download="meter.sql" }. At the prompt: `source C:/sql/meter.sql`

??? success "The program"

    ```python
    # store a new meter reading
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="POWER")
    cur = con.cursor()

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
    con.close()
    ```

Download: [report_meters.py](../../assets/python/report_meters.py){ download="report_meters.py" }

**Run 1:** a right reading.

```text
Meter number: 502
Owner: Judy  Old reading: 980
New reading: 1105
Units used: 125
```

**Run 2:** a reading that cannot be.

```text
Meter number: 502
Owner: Judy  Old reading: 980
New reading: 890
The new reading cannot be less. Nothing is changed.
```

**Viva questions**

1. Why does the program search before it changes?
2. Why is `fetchone()` enough here?
3. What would happen without `WHERE` in the `UPDATE`?
4. Why does the tuple begin with `new`?
5. The old reading is still in `row[2]` after the `UPDATE`. Why?

??? success "The answers"

    1. It can say that a meter does not exist, and it needs the old reading to work out the units.
    2. `MeterNo` is the primary key, so one row is found, or none.
    3. Every meter would get the same new reading.
    4. The first `%s` stands after `SET Reading =`, the second after `WHERE MeterNo =`. The values follow this order.
    5. `row` is a tuple in the program. A change in the table does not change what was fetched before.

## Program 4: delete a record

**Aim.** To cancel a booking of a theatre: the program shows the booking first, and deletes it only if the user says yes.

**The table `BOOKING`** (database `THEATRE`)

```text
+--------+-------+-------+------------+
| BookNo | Guest | Seats | ShowDate   |
+--------+-------+-------+------------+
|     21 | Ivan  |     2 | 2027-01-09 |
|     22 | Heidi |     4 | 2027-01-09 |
|     23 | Frank |     1 | 2027-01-10 |
+--------+-------+-------+------------+
```

The file: [booking.sql](../../assets/sql/booking.sql){ download="booking.sql" }. At the prompt: `source C:/sql/booking.sql`

??? success "The program"

    ```python
    # cancel a booking
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="THEATRE")
    cur = con.cursor()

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
    con.close()
    ```

Download: [report_bookings.py](../../assets/python/report_bookings.py){ download="report_bookings.py" }

**Run 1:** a booking is cancelled.

```text
Booking number: 22
Heidi - 4 seats on 2027-01-09
Cancel this booking (y/n)? y
1 booking cancelled
Bookings in the table: 2
```

**Run 2:** a number that is not there.

```text
Booking number: 29
No such booking
Bookings in the table: 3
```

**Viva questions**

1. Why does the program ask "y/n" before it deletes?
2. What does `cur.rowcount` give after the `DELETE`?
3. What does `cur.fetchone()[0]` mean in the last lines?
4. Which method belongs to the connection, and which to the cursor: `commit()`, `execute()`?
5. What is the difference between `DELETE FROM BOOKING` and `DROP TABLE BOOKING`?

??? success "The answers"

    1. After `commit()`, a deleted row cannot be brought back. The question protects the user from a wrong number.
    2. The number of deleted rows; here 1.
    3. `SELECT COUNT(*)` gives one row with one value, a tuple such as `(2,)`. `[0]` takes the number out.
    4. `commit()` belongs to the connection `con`, `execute()` to the cursor `cur`.
    5. `DELETE` without a condition takes out all the rows, and the empty table stays. `DROP TABLE` takes away the table itself.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
