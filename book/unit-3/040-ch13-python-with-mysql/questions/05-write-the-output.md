# Chapter 13: Python with MySQL: write the output (6)

*Chapter 13 · Questions (online). Two marks each. To try a program, save the table file in `C:\sql` and type `source C:/sql/bird.sql` at the `mysql>` prompt. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

*The table for all six questions:*

**BIRD** (database `GARDEN`; to try the programs: [bird.sql](../../../assets/sql/bird.sql){ download="bird.sql" })

```text
+-----+--------+------+
| BNo | BName  | Seen |
+-----+--------+------+
|   1 | Myna   |    9 |
|   2 | Parrot |    4 |
|   3 | Owl    |    1 |
|   4 | Koel   |    6 |
+-----+--------+------+
```

Every question begins with this table as it stands here.

**Q1.** What does this program print? [2] *(E · 13.3)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="GARDEN")
cur = con.cursor()
cur.execute("SELECT * FROM BIRD WHERE Seen > 3")
total = 0
for row in cur.fetchall():
    print(row[1])
    total = total + row[2]
print("Total:", total)
con.close()
```

??? success "Answer"

    ```text
    Myna
    Parrot
    Koel
    Total: 19
    ```

    Three birds were seen more than 3 times. `row[2]` is the number in the third column: 9 + 4 + 6.

**Q2.** What does this program print? [2] *(M · 13.3)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="GARDEN")
cur = con.cursor()
cur.execute("SELECT BName, Seen FROM BIRD")
a = cur.fetchone()
b = cur.fetchone()
c = cur.fetchall()
print(a[0], b[1])
print(len(c), c[0][0])
con.close()
```

??? success "Answer"

    ```text
    Myna 4
    2 Owl
    ```

    `a` is the first row and `b` the second. Two rows are left for `c`, and the first of them is the owl. Look at the query: here index 0 is the name.

**Q3.** What does this program print? [2] *(M · 13.4)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="GARDEN")
cur = con.cursor()
cur.execute("UPDATE BIRD SET Seen = Seen + 1 WHERE Seen < 5")
con.commit()
print(cur.rowcount)
cur.execute("SELECT * FROM BIRD WHERE Seen = 5")
print(cur.fetchone())
con.close()
```

??? success "Answer"

    ```text
    2
    (2, 'Parrot', 5)
    ```

    Parrot (4) and owl (1) are below 5, so two rows change. After that only the parrot has 5.

**Q4.** What does this program print? [2] *(M · 13.3)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="GARDEN")
cur = con.cursor()
cur.execute("SELECT BName FROM BIRD WHERE Seen < 7")
row = cur.fetchone()
while row is not None:
    print(row[0], end=" ")
    row = cur.fetchone()
print("end")
con.close()
```

??? success "Answer"

    ```text
    Parrot Owl Koel end
    ```

    The loop takes one row after the other. When no row is left, `fetchone()` gives `None`, and the loop ends.

**Q5.** What does this program print? The user types **10**. [2] *(M · 13.5)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="GARDEN")
cur = con.cursor()
least = int(input("Seen at least: "))
cur.execute("SELECT * FROM BIRD WHERE Seen >= %s", (least,))
rows = cur.fetchall()
if rows == []:
    print("No bird")
else:
    print(len(rows), "birds, first", rows[0][1])
con.close()
```

??? success "Answer"

    ```text
    Seen at least: 10
    No bird
    ```

    No bird was seen ten times, so the list is empty. Suppose the user types 6: then the program prints `2 birds, first Myna`.

**Q6.** What does this program print? [2] *(H · 13.4)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="GARDEN")
cur = con.cursor()
cur.execute("DELETE FROM BIRD WHERE Seen = 1")
cur.execute("SELECT COUNT(*) FROM BIRD")
print("Now", cur.fetchone()[0])
con.close()
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="GARDEN")
cur = con.cursor()
cur.execute("SELECT COUNT(*) FROM BIRD")
print("Later", cur.fetchone()[0])
con.close()
```

??? success "Answer"

    ```text
    Now 3
    Later 4
    ```

    `commit()` is missing. The program sees its own deletion, so it prints 3 first. But closing throws the change away, and the new connection finds all four birds.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
