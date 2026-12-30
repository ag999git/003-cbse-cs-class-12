# Chapter 13: Python with MySQL: write a program or a function (10)

*Chapter 13 · Questions (online). Four marks each, as in the examination. To try a program, save its table file in `C:\sql` and type, for example, `source C:/sql/lighthouse.sql` at the `mysql>` prompt. In your own MySQL, write your own user and password in the place of those in the question. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** The table `LIGHTHOUSE` in the MySQL database `COASTS` has the columns `LNo` (integer), `LName` (string), `Coast` (string) and `Height` (integer). Write a Python program to display the records of the lighthouses that are higher than 40. Host `localhost`, user `root`, password `waves`. [4] *(E · 13.3)*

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

To try your program: [lighthouse.sql](../../../assets/sql/lighthouse.sql){ download="lighthouse.sql" }

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="waves",
        database="COASTS")
    cur = con.cursor()
    query = "SELECT * FROM LIGHTHOUSE WHERE Height > 40"
    cur.execute(query)
    rows = cur.fetchall()
    for row in rows:
        print(row)
    con.close()
    ```

    *Output:*

    ```text
    (2, 'Long Point', 'East', 47)
    (4, 'Red Cliff', 'West', 55)
    ```

    "Higher than 40" is `>`, not `>=`.

**Q2.** The table `TRIP` in the MySQL database `METRO` has the columns `TripNo` (integer), `Line` (string), `Minutes` (integer) and `Delay` (integer). Write a function `ShowLate()` in Python to display all the records of the trips with a delay of more than 5 minutes, and then the number of these trips. Host `localhost`, user `root`, password `Rail26`. [4] *(E · 13.3)*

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

To try your program: [trip.sql](../../../assets/sql/trip.sql){ download="trip.sql" }

??? success "Answer"

    ```python
    import mysql.connector

    def ShowLate():
        con = mysql.connector.connect(host="localhost",
            user="root", password="Rail26",
            database="METRO")
        cur = con.cursor()
        query = "SELECT * FROM TRIP WHERE Delay > 5"
        cur.execute(query)
        rows = cur.fetchall()
        for row in rows:
            print(row)
        print("Late trips:", len(rows))
        con.close()

    ShowLate()
    ```

    *Output:*

    ```text
    (12, 'Blue', 55, 13)
    (13, 'Green', 31, 6)
    Late trips: 2
    ```

    `cur.rowcount` in the place of `len(rows)` is right too.

**Q3.** The table `CAMERA` in the MySQL database `STUDIO` has the columns `CamID` (integer), `Model` (string), `Price` (integer) and `Stock` (integer). Write a Python program to lower the price by 500 for all the cameras of which more than 10 are in stock. Host `localhost`, user `admin`, password `Lens50`. [4] *(M · 13.4)*

```text
+-------+--------+-------+-------+
| CamID | Model  | Price | Stock |
+-------+--------+-------+-------+
|   301 | Snap 2 |  8500 |    14 |
|   302 | Zoom X | 15500 |     4 |
|   303 | Pocket |  6200 |    21 |
+-------+--------+-------+-------+
```

To try your program: [camera.sql](../../../assets/sql/camera.sql){ download="camera.sql" }

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="admin", password="Lens50",
        database="STUDIO")
    cur = con.cursor()
    query = "UPDATE CAMERA SET Price = Price - 500 WHERE Stock > 10"
    cur.execute(query)
    con.commit()
    con.close()
    ```

    **The table afterwards:**

    ```text
    +-------+--------+-------+-------+
    | CamID | Model  | Price | Stock |
    +-------+--------+-------+-------+
    |   301 | Snap 2 |  8000 |    14 |
    |   302 | Zoom X | 15500 |     4 |
    |   303 | Pocket |  5700 |    21 |
    +-------+--------+-------+-------+
    ```

    "**By** 500" is `Price - 500`. `SET Price = 500` would give all these cameras away for ₹500.

**Q4.** The table `FLIGHT` in the MySQL database `AIRPORT` has the columns `FNo` (string), `Dest` (string), `Gate` (string) and `Status` (string). Write a Python program to change the status to `Delayed` for all the flights at gate B4. Host `localhost`, user `tower`, password `Sky2026`. [4] *(E · 13.4)*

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

To try your program: [flight.sql](../../../assets/sql/flight.sql){ download="flight.sql" }

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="tower", password="Sky2026",
        database="AIRPORT")
    cur = con.cursor()
    query = "UPDATE FLIGHT SET Status = 'Delayed' WHERE Gate = 'B4'"
    cur.execute(query)
    con.commit()
    con.close()
    ```

    **The table afterwards:**

    ```text
    +------+-------+------+----------+
    | FNo  | Dest  | Gate | Status   |
    +------+-------+------+----------+
    | F101 | Goa   | A1   | On time  |
    | F102 | Leh   | B4   | Delayed  |
    | F103 | Pune  | B4   | Delayed  |
    | F104 | Kochi | C2   | Boarding |
    +------+-------+------+----------+
    ```

    Both values are texts, so both have quotes in the query.

**Q5.** The table `COURSE` in the MySQL database `ACADEMY` has the columns `CNo` (integer), `CName` (string), `Fee` (integer) and `Seats` (integer). Write a function `NewFee()` in Python that asks for the number of a course and its new fee, and changes the fee in the table. Host `localhost`, user `root`, password `study`. [4] *(M · 13.5)*

```text
+-----+---------+------+-------+
| CNo | CName   | Fee  | Seats |
+-----+---------+------+-------+
|   1 | Pottery | 1800 |    12 |
|   2 | Guitar  | 2400 |     8 |
|   3 | Origami |  900 |    20 |
+-----+---------+------+-------+
```

To try your program: [course.sql](../../../assets/sql/course.sql){ download="course.sql" }

??? success "Answer"

    ```python
    import mysql.connector

    def NewFee():
        con = mysql.connector.connect(host="localhost",
            user="root", password="study",
            database="ACADEMY")
        cur = con.cursor()
        num = int(input("Course number: "))
        fee = int(input("New fee: "))
        query = "UPDATE COURSE SET Fee = %s WHERE CNo = %s"
        cur.execute(query, (fee, num))
        con.commit()
        con.close()

    NewFee()
    ```

    *Output:*

    ```text
    Course number: 2
    New fee: 2600
    ```

    **The table afterwards:**

    ```text
    +-----+---------+------+-------+
    | CNo | CName   | Fee  | Seats |
    +-----+---------+------+-------+
    |   1 | Pottery | 1800 |    12 |
    |   2 | Guitar  | 2600 |     8 |
    |   3 | Origami |  900 |    20 |
    +-----+---------+------+-------+
    ```

    The number was typed first, but the fee comes first in the query. So the tuple is `(fee, num)`.

**Q6.** The table `COUPON` in the MySQL database `OFFERS` has the columns `CCode` (string), `Shop` (string), `Worth` (integer) and `Expiry` (date). Write a Python program to delete the coupons whose expiry date is before 1 October 2026. Host `localhost`, user `root`, password `save`. [4] *(M · 13.4)*

```text
+-------+------------+-------+------------+
| CCode | Shop       | Worth | Expiry     |
+-------+------------+-------+------------+
| BK100 | Book House |   100 | 2026-08-31 |
| FR050 | Fruit Bowl |    50 | 2026-12-31 |
| SH200 | Shoe Tree  |   200 | 2026-09-15 |
+-------+------------+-------+------------+
```

To try your program: [coupon.sql](../../../assets/sql/coupon.sql){ download="coupon.sql" }

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="save",
        database="OFFERS")
    cur = con.cursor()
    query = "DELETE FROM COUPON WHERE Expiry < '2026-10-01'"
    cur.execute(query)
    con.commit()
    con.close()
    ```

    **The table afterwards:**

    ```text
    +-------+------------+-------+------------+
    | CCode | Shop       | Worth | Expiry     |
    +-------+------------+-------+------------+
    | FR050 | Fruit Bowl |    50 | 2026-12-31 |
    +-------+------------+-------+------------+
    ```

    A date stands in quotes, in the order year, month, day. "Before" is `<`.

**Q7.** The table `PUPPY` in the MySQL database `SHELTER` has the columns `TagNo` (integer), `PetName` (string), `Breed` (string) and `Age` (integer). Write a function `Adopted()` in Python. It asks for the tag number of a puppy that has found a home, and deletes its record. If there is no such number, it displays `No such tag`. Host `localhost`, user `root`, password `woof`. [4] *(M · 13.5)*

```text
+-------+---------+----------+------+
| TagNo | PetName | Breed    | Age  |
+-------+---------+----------+------+
|    71 | Bruno   | Beagle   |    2 |
|    72 | Coco    | Pug      |    1 |
|    73 | Simba   | Labrador |    3 |
+-------+---------+----------+------+
```

To try your program: [puppy.sql](../../../assets/sql/puppy.sql){ download="puppy.sql" }

??? success "Answer"

    ```python
    import mysql.connector

    def Adopted():
        con = mysql.connector.connect(host="localhost",
            user="root", password="woof",
            database="SHELTER")
        cur = con.cursor()
        tag = int(input("Tag number: "))
        query = "DELETE FROM PUPPY WHERE TagNo = %s"
        cur.execute(query, (tag,))
        con.commit()
        if cur.rowcount == 0:
            print("No such tag")
        con.close()

    Adopted()
    ```

    *Output:*

    ```text
    Tag number: 71
    ```

    **The table afterwards:**

    ```text
    +-------+---------+----------+------+
    | TagNo | PetName | Breed    | Age  |
    +-------+---------+----------+------+
    |    72 | Coco    | Pug      |    1 |
    |    73 | Simba   | Labrador |    3 |
    +-------+---------+----------+------+
    ```

    `rowcount` tells how many rows were deleted. You could also search with a `SELECT` first, but this is shorter.

**Q8.** The table `STAMP` in the MySQL database `ALBUMS` has the columns `StampNo` (integer), `Country` (string), `SYear` (integer) and `Worth` (float). Write a Python program to insert a record. The values of all four columns are accepted from the user. Host `localhost`, user `admin`, password `Post1`. [4] *(M · 13.5)*

```text
+---------+---------+-------+-------+
| StampNo | Country | SYear | Worth |
+---------+---------+-------+-------+
|       1 | Japan   |  1964 | 120.5 |
|       2 | Kenya   |  1978 |    45 |
+---------+---------+-------+-------+
```

To try your program: [stamp.sql](../../../assets/sql/stamp.sql){ download="stamp.sql" }

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="admin", password="Post1",
        database="ALBUMS")
    cur = con.cursor()
    num = int(input("Stamp number: "))
    country = input("Country: ")
    year = int(input("Year: "))
    worth = float(input("Worth: "))
    query = "INSERT INTO STAMP VALUES (%s, %s, %s, %s)"
    cur.execute(query, (num, country, year, worth))
    con.commit()
    con.close()
    ```

    *Output:*

    ```text
    Stamp number: 3
    Country: Peru
    Year: 1985
    Worth: 30.25
    ```

    **The table afterwards:**

    ```text
    +---------+---------+-------+-------+
    | StampNo | Country | SYear | Worth |
    +---------+---------+-------+-------+
    |       1 | Japan   |  1964 | 120.5 |
    |       2 | Kenya   |  1978 |    45 |
    |       3 | Peru    |  1985 | 30.25 |
    +---------+---------+-------+-------+
    ```

    The type decides the function: `int()` for an integer, `float()` for a float, and nothing for a string.

**Q9.** The table `CONCERT` in the MySQL database `TOWNHALL` has the columns `CNo` (integer), `Artist` (string), `CDate` (date) and `Tickets` (integer). Write a function `AddConcert()` in Python that inputs the details of a concert and stores them in the table. Host `localhost`, user `root`, password `music`. [4] *(M · 13.5)*

```text
+-----+--------+------------+---------+
| CNo | Artist | CDate      | Tickets |
+-----+--------+------------+---------+
|   1 | Grace  | 2027-01-16 |     250 |
|   2 | Oscar  | 2027-02-06 |     180 |
+-----+--------+------------+---------+
```

To try your program: [concert.sql](../../../assets/sql/concert.sql){ download="concert.sql" }

??? success "Answer"

    ```python
    import mysql.connector

    def AddConcert():
        con = mysql.connector.connect(host="localhost",
            user="root", password="music",
            database="TOWNHALL")
        cur = con.cursor()
        num = int(input("Number: "))
        artist = input("Artist: ")
        day = input("Date (yyyy-mm-dd): ")
        tickets = int(input("Tickets: "))
        query = "INSERT INTO CONCERT VALUES (%s, %s, %s, %s)"
        cur.execute(query, (num, artist, day, tickets))
        con.commit()
        con.close()

    AddConcert()
    ```

    *Output:*

    ```text
    Number: 3
    Artist: Frank
    Date (yyyy-mm-dd): 2027-03-20
    Tickets: 300
    ```

    **The table afterwards:**

    ```text
    +-----+--------+------------+---------+
    | CNo | Artist | CDate      | Tickets |
    +-----+--------+------------+---------+
    |   1 | Grace  | 2027-01-16 |     250 |
    |   2 | Oscar  | 2027-02-06 |     180 |
    |   3 | Frank  | 2027-03-20 |     300 |
    +-----+--------+------------+---------+
    ```

    The date is typed as a text, in the form that MySQL knows. The message of `input()` tells the user that form.

**Q10.** The table `RUNNER` in the MySQL database `MARATHON` has the columns `RunNo` (integer), `RName` (string), `Town` (string) and `Minutes` (float). Write a function `AddAndList()` in Python that inputs the details of a runner and stores them in the table. It should then display all the records of the runners who needed less than 60 minutes. Host `localhost`, user `coach`, password `Run42`. [4] *(H · 13.5)*

```text
+-------+-------+-------+---------+
| RunNo | RName | Town  | Minutes |
+-------+-------+-------+---------+
|     5 | Heidi | Agra  |    58.5 |
|     6 | Ivan  | Surat |    63.2 |
|     7 | Judy  | Agra  |   49.75 |
+-------+-------+-------+---------+
```

To try your program: [runner.sql](../../../assets/sql/runner.sql){ download="runner.sql" }

??? success "Answer"

    ```python
    import mysql.connector

    def AddAndList():
        con = mysql.connector.connect(host="localhost",
            user="coach", password="Run42",
            database="MARATHON")
        cur = con.cursor()
        num = int(input("Number: "))
        name = input("Name: ")
        town = input("Town: ")
        minutes = float(input("Minutes: "))
        query = "INSERT INTO RUNNER VALUES (%s, %s, %s, %s)"
        cur.execute(query, (num, name, town, minutes))
        con.commit()
        cur.execute("SELECT * FROM RUNNER WHERE Minutes < 60")
        for row in cur.fetchall():
            print(row)
        con.close()

    AddAndList()
    ```

    *Output:*

    ```text
    Number: 8
    Name: Alice
    Town: Kochi
    Minutes: 55.5
    (5, 'Heidi', 'Agra', 58.5)
    (7, 'Judy', 'Agra', 49.75)
    (8, 'Alice', 'Kochi', 55.5)
    ```

    **The table afterwards:**

    ```text
    +-------+-------+-------+---------+
    | RunNo | RName | Town  | Minutes |
    +-------+-------+-------+---------+
    |     5 | Heidi | Agra  |    58.5 |
    |     6 | Ivan  | Surat |    63.2 |
    |     7 | Judy  | Agra  |   49.75 |
    |     8 | Alice | Kochi |    55.5 |
    +-------+-------+-------+---------+
    ```

    Two tasks, one connection and one cursor. The first task ends with `commit()`, the second with the loop.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
