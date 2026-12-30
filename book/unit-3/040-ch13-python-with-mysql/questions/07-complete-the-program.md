# Chapter 13: Python with MySQL: complete the program (8)

*Chapter 13 · Questions (online). Three marks each. The number after `#` tells which gap it is. The files of these tables are on the page *Write a program or a function*. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** The program shows the lighthouses of the east coast. Fill in the five gaps. [3] *(E · 13.3)*

**LIGHTHOUSE**

```text
+-----+------------+-------+--------+
| LNo | LName      | Coast | Height |
+-----+------------+-------+--------+
|   1 | White Rock | West  |     32 |
|   2 | Long Point | East  |     47 |
|   3 | Palm Bay   | East  |     28 |
|   4 | Red Cliff  | West  |     55 |
+-----+------------+-------+--------+
```

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="waves",
    database="COASTS")
cur = con.________   # 1
query = "SELECT * FROM LIGHTHOUSE WHERE Coast = ________"   # 2
cur.________(query)   # 3
rows = cur.________   # 4
for row in ________:   # 5
    print(row[1], row[3])
con.close()
```

??? success "Answer"

    **1** `cursor()` · **2** `'East'` · **3** `execute` · **4** `fetchall()` · **5** `rows`

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="waves",
        database="COASTS")
    cur = con.cursor()
    query = "SELECT * FROM LIGHTHOUSE WHERE Coast = 'East'"
    cur.execute(query)
    rows = cur.fetchall()
    for row in rows:
        print(row[1], row[3])
    con.close()
    ```

    *Output:*

    ```text
    Long Point 47
    Palm Bay 28
    ```

    The text in the query has single quotes, because the string has double ones.

**Q2.** The program sets the stock of the camera 302 to 10. Fill in the six gaps. [3] *(E · 13.4)*

**CAMERA**

```text
+-------+--------+-------+-------+
| CamID | Model  | Price | Stock |
+-------+--------+-------+-------+
|   301 | Snap 2 |  8500 |    14 |
|   302 | Zoom X | 15500 |     4 |
|   303 | Pocket |  6200 |    21 |
+-------+--------+-------+-------+
```

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="admin", password="Lens50",
    database="STUDIO")
cur = con.cursor()
query = "________ CAMERA ________ Stock = 10 ________ CamID = 302"   # 1, 2, 3
cur.execute(________)   # 4
con.________   # 5
print(cur.________, "changed")   # 6
con.close()
```

??? success "Answer"

    **1** `UPDATE` · **2** `SET` · **3** `WHERE` · **4** `query` · **5** `commit()` · **6** `rowcount`

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="admin", password="Lens50",
        database="STUDIO")
    cur = con.cursor()
    query = "UPDATE CAMERA SET Stock = 10 WHERE CamID = 302"
    cur.execute(query)
    con.commit()
    print(cur.rowcount, "changed")
    con.close()
    ```

    *Output:*

    ```text
    1 changed
    ```

    Without the third gap, `WHERE`, every camera would get the stock 10.

**Q3.** The program asks for a tag number and shows the puppy, or says that there is none. Fill in the five gaps. [3] *(M · 13.5)*

**PUPPY**

```text
+-------+---------+----------+------+
| TagNo | PetName | Breed    | Age  |
+-------+---------+----------+------+
|    71 | Bruno   | Beagle   |    2 |
|    72 | Coco    | Pug      |    1 |
|    73 | Simba   | Labrador |    3 |
+-------+---------+----------+------+
```

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="woof",
    database="SHELTER")
cur = con.cursor()
tag = ________(input("Tag number: "))   # 1
query = "SELECT * FROM PUPPY WHERE TagNo = ________"   # 2
cur.execute(query, ________)   # 3
row = cur.________   # 4
if row is ________:   # 5
    print("No such puppy")
else:
    print(row[1], row[2])
con.close()
```

??? success "Answer"

    **1** `int` · **2** `%s` · **3** `(tag,)` · **4** `fetchone()` · **5** `None`

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="woof",
        database="SHELTER")
    cur = con.cursor()
    tag = int(input("Tag number: "))
    query = "SELECT * FROM PUPPY WHERE TagNo = %s"
    cur.execute(query, (tag,))
    row = cur.fetchone()
    if row is None:
        print("No such puppy")
    else:
        print(row[1], row[2])
    con.close()
    ```

    *Output:*

    ```text
    Tag number: 72
    Coco Pug
    ```

    The tag number is the primary key, so there is one row or none. That is why `fetchone()` fits, and why the program asks for `None`.

**Q4.** The program adds a course. Its four values are typed. Fill in the five gaps. [3] *(M · 13.5)*

**COURSE**

```text
+-----+---------+------+-------+
| CNo | CName   | Fee  | Seats |
+-----+---------+------+-------+
|   1 | Pottery | 1800 |    12 |
|   2 | Guitar  | 2400 |     8 |
|   3 | Origami |  900 |    20 |
+-----+---------+------+-------+
```

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="study",
    database="ACADEMY")
cur = con.cursor()
cno = int(input("Number: "))
name = input("Name: ")
fee = int(input("Fee: "))
seats = int(input("Seats: "))
query = "________ COURSE VALUES (________)"   # 1, 2
values = ________   # 3
cur.execute(query, ________)   # 4
________.commit()   # 5
con.close()
```

??? success "Answer"

    **1** `INSERT INTO` · **2** `%s, %s, %s, %s` · **3** `(cno, name, fee, seats)` · **4** `values` · **5** `con`

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="study",
        database="ACADEMY")
    cur = con.cursor()
    cno = int(input("Number: "))
    name = input("Name: ")
    fee = int(input("Fee: "))
    seats = int(input("Seats: "))
    query = "INSERT INTO COURSE VALUES (%s, %s, %s, %s)"
    values = (cno, name, fee, seats)
    cur.execute(query, values)
    con.commit()
    con.close()
    ```

    *Output:*

    ```text
    Number: 4
    Name: Chess
    Fee: 700
    Seats: 16
    ```

    Four columns, four marks, four values in the order of the columns.

**Q5.** The function shows how many trips the blue line has. Fill in the three gaps. [3] *(M · 13.3)*

**TRIP**

```text
+--------+-------+---------+-------+
| TripNo | Line  | Minutes | Delay |
+--------+-------+---------+-------+
|     11 | Blue  |      42 |     0 |
|     12 | Blue  |      55 |    13 |
|     13 | Green |      31 |     6 |
|     14 | Red   |      38 |     2 |
+--------+-------+---------+-------+
```

```python
import mysql.connector

def CountTrips():
    con = mysql.connector.connect(host="localhost",
        user="root", password="Rail26",
        database="METRO")
    cur = con.cursor()
    cur.execute("SELECT ________ FROM TRIP WHERE Line = 'Blue'")   # 1
    row = cur.________   # 2
    print("Trips:", row________)   # 3
    con.close()

CountTrips()
```

??? success "Answer"

    **1** `COUNT(*)` · **2** `fetchone()` · **3** `[0]`

    ```python
    import mysql.connector

    def CountTrips():
        con = mysql.connector.connect(host="localhost",
            user="root", password="Rail26",
            database="METRO")
        cur = con.cursor()
        cur.execute("SELECT COUNT(*) FROM TRIP WHERE Line = 'Blue'")
        row = cur.fetchone()
        print("Trips:", row[0])
        con.close()

    CountTrips()
    ```

    *Output:*

    ```text
    Trips: 2
    ```

    The answer is one row with one value, a tuple. `[0]` takes the number out of it.

**Q6.** The program deletes a flight. It uses `format()`. Fill in the three gaps. [3] *(H · 13.5)*

**FLIGHT**

```text
+------+-------+------+----------+
| FNo  | Dest  | Gate | Status   |
+------+-------+------+----------+
| F101 | Goa   | A1   | On time  |
| F102 | Leh   | B4   | On time  |
| F103 | Pune  | B4   | On time  |
| F104 | Kochi | C2   | Boarding |
+------+-------+------+----------+
```

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="tower", password="Sky2026",
    database="AIRPORT")
cur = con.cursor()
fno = input("Flight: ")
query = "DELETE FROM FLIGHT WHERE FNo = ________"   # 1
cur.execute(query.________)   # 2
con.commit()
if cur.rowcount ________:   # 3
    print("No such flight")
else:
    print("Deleted")
con.close()
```

??? success "Answer"

    **1** `'{}'` · **2** `format(fno)` · **3** `== 0`

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="tower", password="Sky2026",
        database="AIRPORT")
    cur = con.cursor()
    fno = input("Flight: ")
    query = "DELETE FROM FLIGHT WHERE FNo = '{}'"
    cur.execute(query.format(fno))
    con.commit()
    if cur.rowcount == 0:
        print("No such flight")
    else:
        print("Deleted")
    con.close()
    ```

    *Output:*

    ```text
    Flight: F104
    Deleted
    ```

    `FNo` is a text such as F104, so `{}` needs quotes. A `rowcount` of 0 means that no row had this number.

**Q7.** The program shows the stamps from before 1970, but closes the connection before it prints. Fill in the three gaps. [3] *(M · 13.3)*

**STAMP**

```text
+---------+---------+-------+-------+
| StampNo | Country | SYear | Worth |
+---------+---------+-------+-------+
|       1 | Japan   |  1964 | 120.5 |
|       2 | Kenya   |  1978 |    45 |
+---------+---------+-------+-------+
```

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="admin", password="Post1",
    database="ALBUMS")
cur = con.cursor()
cur.execute("SELECT Country, Worth FROM STAMP WHERE SYear < 1970")
________ = cur.fetchall()   # 1
________   # 2
for row in rows:
    print(________, row[1])   # 3
```

??? success "Answer"

    **1** `rows` · **2** `con.close()` · **3** `row[0]`

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="admin", password="Post1",
        database="ALBUMS")
    cur = con.cursor()
    cur.execute("SELECT Country, Worth FROM STAMP WHERE SYear < 1970")
    rows = cur.fetchall()
    con.close()
    for row in rows:
        print(row[0], row[1])
    ```

    *Output:*

    ```text
    Japan 120.5
    ```

    The rows are fetched, so the connection is not needed any more. The query asks for two columns only: the country has index 0.

**Q8.** The program changes the date of a concert. If MySQL refuses the date, the user reads a short message. Fill in the three gaps. [3] *(H · 13.6)*

**CONCERT**

```text
+-----+--------+------------+---------+
| CNo | Artist | CDate      | Tickets |
+-----+--------+------------+---------+
|   1 | Grace  | 2027-01-16 |     250 |
|   2 | Oscar  | 2027-02-06 |     180 |
+-----+--------+------------+---------+
```

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="music",
    database="TOWNHALL")
cur = con.cursor()
day = input("New date (yyyy-mm-dd): ")
________:   # 1
    query = "UPDATE CONCERT SET CDate = %s WHERE CNo = 2"
    cur.execute(query, (________,))   # 2
    con.commit()
    print("Changed")
except mysql.connector.________:   # 3
    print("MySQL could not do this")
con.close()
```

??? success "Answer"

    **1** `try` · **2** `day` · **3** `Error`

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="music",
        database="TOWNHALL")
    cur = con.cursor()
    day = input("New date (yyyy-mm-dd): ")
    try:
        query = "UPDATE CONCERT SET CDate = %s WHERE CNo = 2"
        cur.execute(query, (day,))
        con.commit()
        print("Changed")
    except mysql.connector.Error:
        print("MySQL could not do this")
    con.close()
    ```

    *Output:*

    ```text
    New date (yyyy-mm-dd): 2027-02-13
    Changed
    ```

    For a day such as `2027-02-31`, which does not exist, MySQL gives an error, and the message is printed.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
