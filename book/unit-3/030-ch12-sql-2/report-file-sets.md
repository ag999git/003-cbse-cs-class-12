# Chapter 12: SQL 2: five sets on two tables for the report file

*Chapter 12 · Practise and revise. Five pairs of linked tables with eight tasks each: functions, `GROUP BY`, `HAVING`, joins, and one or two changes.*

**For your report file** the syllabus asks for at least **five sets of SQL queries** on one or two tables. Chapter 11 has [five sets on one table](../020-ch11-sql-1/report-file-sets.md); here are sets 6 to 10, on **two**. Choose from both.

**How to work through a set**

1. Download the file of the set into the folder `C:\sql`. At the `mysql>` prompt type the line that is given there. It makes a database `ReportFile` with the two tables in it.
2. Do the tasks **in order**: a change in the table stays for the tasks after it. To begin again, type the `source` line again.
3. For each task ask first: **one table or two?** Write the query, run it, and only then open the answer. Without `ORDER BY`, your rows may stand in another order than ours.
4. For your file, keep three things for each task: the task in words, your command, and the result. How to save them is on the page [The first ten minutes](../../get-started/mysql-first-ten-minutes.md#save-work).

Make the set your own: change the names and the values, and add two or three rows to each table. Then the results are yours too. Ask your teacher in which form the file shall be written.

## Set 6: The trains

A railway keeps its trains, and the passengers of one day.

The file: [set6-train.sql](../../assets/sql/set6-train.sql){ download="set6-train.sql" }. At the prompt: `source C:/sql/set6-train.sql`

**TRAIN**

```text
+-----+---------------+----------+--------+
| TNo | TName         | FromCity | ToCity |
+-----+---------------+----------+--------+
|  12 | River Express | Delhi    | Agra   |
|  15 | Hill Mail     | Delhi    | Shimla |
|  21 | Coast Express | Mumbai   | Goa    |
|  30 | Desert Queen  | Jaipur   | Delhi  |
+-----+---------------+----------+--------+
```

**PASSENGER**

```text
+-----+-------+------+------+------+
| PNo | PName | TNo  | Age  | Fare |
+-----+-------+------+------+------+
| 501 | Alice |   12 |   34 |  450 |
| 502 | Bob   |   15 |   61 |  820 |
| 503 | Carol |   12 |   16 |  450 |
| 504 | Dave  |   21 |   45 |  990 |
| 505 | Grace |   15 |   67 |  820 |
| 506 | Heidi |   12 |    8 |  225 |
+-----+-------+------+------+------+
```

??? success "The commands that make these tables"

    ```sql
    CREATE TABLE TRAIN (
      TNo INT PRIMARY KEY,
      TName VARCHAR(20) NOT NULL,
      FromCity VARCHAR(15),
      ToCity VARCHAR(15));
    CREATE TABLE PASSENGER (
      PNo INT PRIMARY KEY,
      PName VARCHAR(15),
      TNo INT,
      Age INT,
      Fare INT,
      FOREIGN KEY (TNo)
        REFERENCES TRAIN(TNo));
    INSERT INTO TRAIN VALUES
      (12, 'River Express', 'Delhi', 'Agra'),
      (15, 'Hill Mail', 'Delhi', 'Shimla'),
      (21, 'Coast Express', 'Mumbai', 'Goa'),
      (30, 'Desert Queen', 'Jaipur', 'Delhi');
    INSERT INTO PASSENGER VALUES
      (501, 'Alice', 12, 34, 450),
      (502, 'Bob', 15, 61, 820),
      (503, 'Carol', 12, 16, 450),
      (504, 'Dave', 21, 45, 990),
      (505, 'Grace', 15, 67, 820),
      (506, 'Heidi', 12, 8, 225);
    ```

**6.1** Show the name of every passenger with the name of the train.

??? success "Answer"

    ```sql
    SELECT PName, TName
    FROM TRAIN T, PASSENGER P
    WHERE T.TNo = P.TNo;
    ```

    ```text
    +-------+---------------+
    | PName | TName         |
    +-------+---------------+
    | Alice | River Express |
    | Bob   | Hill Mail     |
    | Carol | River Express |
    | Dave  | Coast Express |
    | Grace | Hill Mail     |
    | Heidi | River Express |
    +-------+---------------+
    6 rows in set
    ```

**6.2** Show the names and ages of the passengers to Agra.

??? success "Answer"

    ```sql
    SELECT PName, Age
    FROM TRAIN T, PASSENGER P
    WHERE T.TNo = P.TNo
      AND ToCity = 'Agra';
    ```

    ```text
    +-------+------+
    | PName | Age  |
    +-------+------+
    | Alice |   34 |
    | Carol |   16 |
    | Heidi |    8 |
    +-------+------+
    3 rows in set
    ```

**6.3** Show the number of passengers for each train number.

??? success "Answer"

    ```sql
    SELECT TNo, COUNT(*) FROM PASSENGER
    GROUP BY TNo;
    ```

    ```text
    +------+----------+
    | TNo  | COUNT(*) |
    +------+----------+
    |   12 |        3 |
    |   15 |        2 |
    |   21 |        1 |
    +------+----------+
    3 rows in set
    ```

    One table is enough. Train 30 is not shown: it has no passenger.

**6.4** Show the total of the fares for each train, with the name of the train, the highest total first.

??? success "Answer"

    ```sql
    SELECT TName, SUM(Fare)
    FROM TRAIN NATURAL JOIN PASSENGER
    GROUP BY TName
    ORDER BY SUM(Fare) DESC;
    ```

    ```text
    +---------------+-----------+
    | TName         | SUM(Fare) |
    +---------------+-----------+
    | Hill Mail     |      1640 |
    | River Express |      1125 |
    | Coast Express |       990 |
    +---------------+-----------+
    3 rows in set
    ```

**6.5** Show the age of the oldest passenger and the average fare.

??? success "Answer"

    ```sql
    SELECT MAX(Age), AVG(Fare) FROM PASSENGER;
    ```

    ```text
    +----------+-----------+
    | MAX(Age) | AVG(Fare) |
    +----------+-----------+
    |       67 |  625.8333 |
    +----------+-----------+
    1 row in set
    ```

**6.6** Show the names of the trains with more than one passenger.

??? success "Answer"

    ```sql
    SELECT TName
    FROM TRAIN NATURAL JOIN PASSENGER
    GROUP BY TName
    HAVING COUNT(*) > 1;
    ```

    ```text
    +---------------+
    | TName         |
    +---------------+
    | River Express |
    | Hill Mail     |
    +---------------+
    2 rows in set
    ```

**6.7** How many rows has the cartesian product of the two tables? Work it out first, then ask MySQL.

??? success "Answer"

    ```sql
    SELECT COUNT(*) FROM TRAIN, PASSENGER;
    ```

    ```text
    +----------+
    | COUNT(*) |
    +----------+
    |       24 |
    +----------+
    1 row in set
    ```

    4 × 6 = 24.

**6.8** Passengers over 60 now pay half the fare. Change the table, and show it.

??? success "Answer"

    ```sql
    UPDATE PASSENGER SET Fare = Fare / 2
    WHERE Age > 60;
    ```

    ```text
    Query OK, 2 rows affected
    Rows matched: 2  Changed: 2  Warnings: 0
    ```

    ```sql
    SELECT * FROM PASSENGER;
    ```

    ```text
    +-----+-------+------+------+------+
    | PNo | PName | TNo  | Age  | Fare |
    +-----+-------+------+------+------+
    | 501 | Alice |   12 |   34 |  450 |
    | 502 | Bob   |   15 |   61 |  410 |
    | 503 | Carol |   12 |   16 |  450 |
    | 504 | Dave  |   21 |   45 |  990 |
    | 505 | Grace |   15 |   67 |  410 |
    | 506 | Heidi |   12 |    8 |  225 |
    +-----+-------+------+------+------+
    6 rows in set
    ```

## Set 7: The concerts

Four bands and their concerts. `Tickets` is the number of tickets sold; for one concert it is not known yet.

The file: [set7-band.sql](../../assets/sql/set7-band.sql){ download="set7-band.sql" }. At the prompt: `source C:/sql/set7-band.sql`

**BAND**

```text
+--------+------------+-------+---------+
| BandNo | BandName   | Style | Members |
+--------+------------+-------+---------+
|      1 | Red Kites  | Rock  |       5 |
|      2 | Quiet Rain | Folk  |       3 |
|      3 | Loud Owls  | Rock  |       4 |
|      4 | Blue Lamp  | Jazz  |       6 |
+--------+------------+-------+---------+
```

**CONCERT**

```text
+-----+--------+-------+------------+---------+
| CNo | BandNo | City  | CDate      | Tickets |
+-----+--------+-------+------------+---------+
|   1 |      1 | Delhi | 2026-10-03 |     800 |
|   2 |      2 | Pune  | 2026-10-10 |     350 |
|   3 |      1 | Pune  | 2026-10-24 |     650 |
|   4 |      3 | Delhi | 2026-11-07 |    NULL |
|   5 |      4 | Kochi | 2026-11-14 |     420 |
|   6 |      2 | Delhi | 2026-11-21 |     500 |
+-----+--------+-------+------------+---------+
```

??? success "The commands that make these tables"

    ```sql
    CREATE TABLE BAND (
      BandNo INT PRIMARY KEY,
      BandName VARCHAR(15) NOT NULL,
      Style VARCHAR(10),
      Members INT);
    CREATE TABLE CONCERT (
      CNo INT PRIMARY KEY,
      BandNo INT,
      City VARCHAR(15),
      CDate DATE,
      Tickets INT,
      FOREIGN KEY (BandNo)
        REFERENCES BAND(BandNo));
    INSERT INTO BAND VALUES
      (1, 'Red Kites', 'Rock', 5),
      (2, 'Quiet Rain', 'Folk', 3),
      (3, 'Loud Owls', 'Rock', 4),
      (4, 'Blue Lamp', 'Jazz', 6);
    INSERT INTO CONCERT VALUES
      (1, 1, 'Delhi', '2026-10-03', 800),
      (2, 2, 'Pune', '2026-10-10', 350),
      (3, 1, 'Pune', '2026-10-24', 650),
      (4, 3, 'Delhi', '2026-11-07', NULL),
      (5, 4, 'Kochi', '2026-11-14', 420),
      (6, 2, 'Delhi', '2026-11-21', 500);
    ```

**7.1** Show the band, the city and the date of every concert, the latest first.

??? success "Answer"

    ```sql
    SELECT BandName, City, CDate
    FROM BAND B, CONCERT C
    WHERE B.BandNo = C.BandNo
    ORDER BY CDate DESC;
    ```

    ```text
    +------------+-------+------------+
    | BandName   | City  | CDate      |
    +------------+-------+------------+
    | Quiet Rain | Delhi | 2026-11-21 |
    | Blue Lamp  | Kochi | 2026-11-14 |
    | Loud Owls  | Delhi | 2026-11-07 |
    | Red Kites  | Pune  | 2026-10-24 |
    | Quiet Rain | Pune  | 2026-10-10 |
    | Red Kites  | Delhi | 2026-10-03 |
    +------------+-------+------------+
    6 rows in set
    ```

**7.2** Show the names of the rock bands with the cities where they play.

??? success "Answer"

    ```sql
    SELECT BandName, City
    FROM BAND B, CONCERT C
    WHERE B.BandNo = C.BandNo
      AND Style = 'Rock';
    ```

    ```text
    +-----------+-------+
    | BandName  | City  |
    +-----------+-------+
    | Red Kites | Delhi |
    | Red Kites | Pune  |
    | Loud Owls | Delhi |
    +-----------+-------+
    3 rows in set
    ```

**7.3** Show the number of concerts in each city.

??? success "Answer"

    ```sql
    SELECT City, COUNT(*) FROM CONCERT
    GROUP BY City;
    ```

    ```text
    +-------+----------+
    | City  | COUNT(*) |
    +-------+----------+
    | Delhi |        3 |
    | Pune  |        2 |
    | Kochi |        1 |
    +-------+----------+
    3 rows in set
    ```

**7.4** For how many concerts is the number of tickets known?

??? success "Answer"

    ```sql
    SELECT COUNT(Tickets) FROM CONCERT;
    ```

    ```text
    +----------------+
    | COUNT(Tickets) |
    +----------------+
    |              5 |
    +----------------+
    1 row in set
    ```

    `COUNT(*)` would give 6.

**7.5** Show the number of tickets sold for each style of music.

??? success "Answer"

    ```sql
    SELECT Style, SUM(Tickets)
    FROM BAND NATURAL JOIN CONCERT
    GROUP BY Style;
    ```

    ```text
    +-------+--------------+
    | Style | SUM(Tickets) |
    +-------+--------------+
    | Rock  |         1450 |
    | Folk  |          850 |
    | Jazz  |          420 |
    +-------+--------------+
    3 rows in set
    ```

**7.6** Show the names of the bands that sold more than 700 tickets in all.

??? success "Answer"

    ```sql
    SELECT BandName
    FROM BAND NATURAL JOIN CONCERT
    GROUP BY BandName
    HAVING SUM(Tickets) > 700;
    ```

    ```text
    +------------+
    | BandName   |
    +------------+
    | Red Kites  |
    | Quiet Rain |
    +------------+
    2 rows in set
    ```

**7.7** Show the bands that play in November 2026, each with the number of its concerts in that month.

??? success "Answer"

    ```sql
    SELECT BandName, COUNT(*)
    FROM BAND NATURAL JOIN CONCERT
    WHERE CDate BETWEEN '2026-11-01'
      AND '2026-11-30'
    GROUP BY BandName;
    ```

    ```text
    +------------+----------+
    | BandName   | COUNT(*) |
    +------------+----------+
    | Loud Owls  |        1 |
    | Blue Lamp  |        1 |
    | Quiet Rain |        1 |
    +------------+----------+
    3 rows in set
    ```

**7.8** Concert 4 sold 610 tickets. Write the number into the table, and answer task 5 again.

??? success "Answer"

    ```sql
    UPDATE CONCERT SET Tickets = 610
    WHERE CNo = 4;
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

    ```sql
    SELECT Style, SUM(Tickets)
    FROM BAND NATURAL JOIN CONCERT
    GROUP BY Style;
    ```

    ```text
    +-------+--------------+
    | Style | SUM(Tickets) |
    +-------+--------------+
    | Rock  |         2060 |
    | Folk  |          850 |
    | Jazz  |          420 |
    +-------+--------------+
    3 rows in set
    ```

## Set 8: The fruit market

Farmers bring crates of fruit to a market. `Rate` is the price of one kilogram.

The file: [set8-farmer.sql](../../assets/sql/set8-farmer.sql){ download="set8-farmer.sql" }. At the prompt: `source C:/sql/set8-farmer.sql`

**FARMER**

```text
+-----+-------+---------+------------+
| FID | FName | Village | Phone      |
+-----+-------+---------+------------+
|   1 | Frank | Rampur  | 9000000301 |
|   2 | Grace | Devgarh | NULL       |
|   3 | Ivan  | Rampur  | 9000000303 |
|   4 | Judy  | Sitapur | 9000000304 |
+-----+-------+---------+------------+
```

**CRATE**

```text
+---------+------+-------+------+------+
| CrateNo | FID  | Fruit | Kg   | Rate |
+---------+------+-------+------+------+
|       1 |    1 | Mango |   20 |   80 |
|       2 |    2 | Apple |   15 |  120 |
|       3 |    1 | Guava |   12 |   50 |
|       4 |    3 | Mango |   25 |   75 |
|       5 |    2 | Mango |   10 |   90 |
|       6 |    4 | Apple |   18 |  110 |
+---------+------+-------+------+------+
```

??? success "The commands that make these tables"

    ```sql
    CREATE TABLE FARMER (
      FID INT PRIMARY KEY,
      FName VARCHAR(15) NOT NULL,
      Village VARCHAR(15),
      Phone CHAR(10));
    CREATE TABLE CRATE (
      CrateNo INT PRIMARY KEY,
      FID INT,
      Fruit VARCHAR(10),
      Kg INT,
      Rate INT,
      FOREIGN KEY (FID)
        REFERENCES FARMER(FID));
    INSERT INTO FARMER VALUES
      (1, 'Frank', 'Rampur', '9000000301'),
      (2, 'Grace', 'Devgarh', NULL),
      (3, 'Ivan', 'Rampur', '9000000303'),
      (4, 'Judy', 'Sitapur', '9000000304');
    INSERT INTO CRATE VALUES
      (1, 1, 'Mango', 20, 80),
      (2, 2, 'Apple', 15, 120),
      (3, 1, 'Guava', 12, 50),
      (4, 3, 'Mango', 25, 75),
      (5, 2, 'Mango', 10, 90),
      (6, 4, 'Apple', 18, 110);
    ```

**8.1** Show the names and phone numbers of the farmers who bring mangoes.

??? success "Answer"

    ```sql
    SELECT FName, Phone
    FROM FARMER F, CRATE C
    WHERE F.FID = C.FID
      AND Fruit = 'Mango';
    ```

    ```text
    +-------+------------+
    | FName | Phone      |
    +-------+------------+
    | Frank | 9000000301 |
    | Ivan  | 9000000303 |
    | Grace | NULL       |
    +-------+------------+
    3 rows in set
    ```

**8.2** Show the farmer, the fruit and the worth (weight multiplied by rate) of every crate. Heading: `Worth`.

??? success "Answer"

    ```sql
    SELECT FName, Fruit, Kg * Rate AS Worth
    FROM FARMER NATURAL JOIN CRATE;
    ```

    ```text
    +-------+-------+-------+
    | FName | Fruit | Worth |
    +-------+-------+-------+
    | Frank | Mango |  1600 |
    | Grace | Apple |  1800 |
    | Frank | Guava |   600 |
    | Ivan  | Mango |  1875 |
    | Grace | Mango |   900 |
    | Judy  | Apple |  1980 |
    +-------+-------+-------+
    6 rows in set
    ```

**8.3** Show the total weight and the highest rate of each fruit.

??? success "Answer"

    ```sql
    SELECT Fruit, SUM(Kg), MAX(Rate) FROM CRATE
    GROUP BY Fruit;
    ```

    ```text
    +-------+---------+-----------+
    | Fruit | SUM(Kg) | MAX(Rate) |
    +-------+---------+-----------+
    | Mango |      55 |        90 |
    | Apple |      33 |       120 |
    | Guava |      12 |        50 |
    +-------+---------+-----------+
    3 rows in set
    ```

**8.4** Show the fruits of which there are more than 30 kg in all.

??? success "Answer"

    ```sql
    SELECT Fruit FROM CRATE
    GROUP BY Fruit
    HAVING SUM(Kg) > 30;
    ```

    ```text
    +-------+
    | Fruit |
    +-------+
    | Mango |
    | Apple |
    +-------+
    2 rows in set
    ```

**8.5** How many different fruits are there?

??? success "Answer"

    ```sql
    SELECT COUNT(DISTINCT Fruit) FROM CRATE;
    ```

    ```text
    +-----------------------+
    | COUNT(DISTINCT Fruit) |
    +-----------------------+
    |                     3 |
    +-----------------------+
    1 row in set
    ```

**8.6** Show the village-wise total of the weight.

??? success "Answer"

    ```sql
    SELECT Village, SUM(Kg)
    FROM FARMER NATURAL JOIN CRATE
    GROUP BY Village;
    ```

    ```text
    +---------+---------+
    | Village | SUM(Kg) |
    +---------+---------+
    | Rampur  |      57 |
    | Devgarh |      25 |
    | Sitapur |      18 |
    +---------+---------+
    3 rows in set
    ```

    The two farmers of Rampur are in one group.

**8.7** Show the names of the farmers whose phone number is not known.

??? success "Answer"

    ```sql
    SELECT FName FROM FARMER
    WHERE Phone IS NULL;
    ```

    ```text
    +-------+
    | FName |
    +-------+
    | Grace |
    +-------+
    1 row in set
    ```

    One table is enough.

**8.8** The rate of apples falls by ₹10. Change the table, and show it.

??? success "Answer"

    ```sql
    UPDATE CRATE SET Rate = Rate - 10
    WHERE Fruit = 'Apple';
    ```

    ```text
    Query OK, 2 rows affected
    Rows matched: 2  Changed: 2  Warnings: 0
    ```

    ```sql
    SELECT * FROM CRATE;
    ```

    ```text
    +---------+------+-------+------+------+
    | CrateNo | FID  | Fruit | Kg   | Rate |
    +---------+------+-------+------+------+
    |       1 |    1 | Mango |   20 |   80 |
    |       2 |    2 | Apple |   15 |  110 |
    |       3 |    1 | Guava |   12 |   50 |
    |       4 |    3 | Mango |   25 |   75 |
    |       5 |    2 | Mango |   10 |   90 |
    |       6 |    4 | Apple |   18 |  100 |
    +---------+------+-------+------+------+
    6 rows in set
    ```

## Set 9: The language classes

Four tutors and their batches. `Seats` is the number of places in a batch, `Taken` the number of learners, and `Fee` is for one learner.

The file: [set9-tutor.sql](../../assets/sql/set9-tutor.sql){ download="set9-tutor.sql" }. At the prompt: `source C:/sql/set9-tutor.sql`

**TUTOR**

```text
+---------+-----------+----------+------+
| TutorID | TutorName | Language | Fee  |
+---------+-----------+----------+------+
| T1      | Alice     | French   | 3000 |
| T2      | Bob       | German   | 3500 |
| T3      | Carol     | French   | 2800 |
| T4      | Dave      | Japanese | 4000 |
+---------+-----------+----------+------+
```

**BATCH**

```text
+-----+---------+------------+-------+-------+
| BNo | TutorID | StartOn    | Seats | Taken |
+-----+---------+------------+-------+-------+
|   1 | T1      | 2027-01-04 |    20 |    18 |
|   2 | T2      | 2027-01-04 |    15 |     9 |
|   3 | T1      | 2027-02-01 |    20 |    11 |
|   4 | T3      | 2027-01-11 |    25 |    25 |
|   5 | T4      | 2027-02-01 |    10 |     4 |
|   6 | T2      | 2027-03-01 |    15 |     0 |
+-----+---------+------------+-------+-------+
```

??? success "The commands that make these tables"

    ```sql
    CREATE TABLE TUTOR (
      TutorID CHAR(2) PRIMARY KEY,
      TutorName VARCHAR(15) NOT NULL,
      Language VARCHAR(10),
      Fee INT);
    CREATE TABLE BATCH (
      BNo INT PRIMARY KEY,
      TutorID CHAR(2),
      StartOn DATE,
      Seats INT,
      Taken INT,
      FOREIGN KEY (TutorID)
        REFERENCES TUTOR(TutorID));
    INSERT INTO TUTOR VALUES
      ('T1', 'Alice', 'French', 3000),
      ('T2', 'Bob', 'German', 3500),
      ('T3', 'Carol', 'French', 2800),
      ('T4', 'Dave', 'Japanese', 4000);
    INSERT INTO BATCH VALUES
      (1, 'T1', '2027-01-04', 20, 18),
      (2, 'T2', '2027-01-04', 15, 9),
      (3, 'T1', '2027-02-01', 20, 11),
      (4, 'T3', '2027-01-11', 25, 25),
      (5, 'T4', '2027-02-01', 10, 4),
      (6, 'T2', '2027-03-01', 15, 0);
    ```

**9.1** Show the tutor and the language of the batches that start on 4 January 2027: once by an equi-join, and once by a natural join.

??? success "Answer"

    ```sql
    SELECT TutorName, Language
    FROM TUTOR T, BATCH B
    WHERE T.TutorID = B.TutorID
      AND StartOn = '2027-01-04';
    ```

    ```text
    +-----------+----------+
    | TutorName | Language |
    +-----------+----------+
    | Alice     | French   |
    | Bob       | German   |
    +-----------+----------+
    2 rows in set
    ```

    ```sql
    SELECT TutorName, Language
    FROM TUTOR NATURAL JOIN BATCH
    WHERE StartOn = '2027-01-04';
    ```

    ```text
    +-----------+----------+
    | TutorName | Language |
    +-----------+----------+
    | Alice     | French   |
    | Bob       | German   |
    +-----------+----------+
    2 rows in set
    ```

**9.2** Show the number, the tutor and the free places of every batch. Heading: `FreeSeats`.

??? success "Answer"

    ```sql
    SELECT BNo, TutorName, Seats - Taken AS FreeSeats
    FROM TUTOR NATURAL JOIN BATCH;
    ```

    ```text
    +-----+-----------+-----------+
    | BNo | TutorName | FreeSeats |
    +-----+-----------+-----------+
    |   1 | Alice     |         2 |
    |   2 | Bob       |         6 |
    |   3 | Alice     |         9 |
    |   4 | Carol     |         0 |
    |   5 | Dave      |         6 |
    |   6 | Bob       |        15 |
    +-----+-----------+-----------+
    6 rows in set
    ```

**9.3** Show the names of the tutors who have a full batch.

??? success "Answer"

    ```sql
    SELECT TutorName
    FROM TUTOR T, BATCH B
    WHERE T.TutorID = B.TutorID
      AND Seats = Taken;
    ```

    ```text
    +-----------+
    | TutorName |
    +-----------+
    | Carol     |
    +-----------+
    1 row in set
    ```

**9.4** Show the number of learners of each language.

??? success "Answer"

    ```sql
    SELECT Language, SUM(Taken)
    FROM TUTOR NATURAL JOIN BATCH
    GROUP BY Language;
    ```

    ```text
    +----------+------------+
    | Language | SUM(Taken) |
    +----------+------------+
    | French   |         54 |
    | German   |          9 |
    | Japanese |          4 |
    +----------+------------+
    3 rows in set
    ```

    `COUNT(*)` would give the number of batches.

**9.5** Show the ID of the tutors with two or more batches.

??? success "Answer"

    ```sql
    SELECT TutorID FROM BATCH
    GROUP BY TutorID
    HAVING COUNT(*) >= 2;
    ```

    ```text
    +---------+
    | TutorID |
    +---------+
    | T1      |
    | T2      |
    +---------+
    2 rows in set
    ```

    One table is enough.

**9.6** Show the number, the tutor and the income (fee multiplied by the learners) of every batch, the highest income first. Heading: `Income`.

??? success "Answer"

    ```sql
    SELECT BNo, TutorName, Fee * Taken AS Income
    FROM TUTOR NATURAL JOIN BATCH
    ORDER BY Income DESC;
    ```

    ```text
    +-----+-----------+--------+
    | BNo | TutorName | Income |
    +-----+-----------+--------+
    |   4 | Carol     |  70000 |
    |   1 | Alice     |  54000 |
    |   3 | Alice     |  33000 |
    |   2 | Bob       |  31500 |
    |   5 | Dave      |  16000 |
    |   6 | Bob       |      0 |
    +-----+-----------+--------+
    6 rows in set
    ```

**9.7** Nobody came to batch 6. Take it out, and show the table.

??? success "Answer"

    ```sql
    DELETE FROM BATCH
    WHERE BNo = 6;
    ```

    ```text
    Query OK, 1 row affected
    ```

    ```sql
    SELECT * FROM BATCH;
    ```

    ```text
    +-----+---------+------------+-------+-------+
    | BNo | TutorID | StartOn    | Seats | Taken |
    +-----+---------+------------+-------+-------+
    |   1 | T1      | 2027-01-04 |    20 |    18 |
    |   2 | T2      | 2027-01-04 |    15 |     9 |
    |   3 | T1      | 2027-02-01 |    20 |    11 |
    |   4 | T3      | 2027-01-11 |    25 |    25 |
    |   5 | T4      | 2027-02-01 |    10 |     4 |
    +-----+---------+------------+-------+-------+
    5 rows in set
    ```

**9.8** Take only the batches that start in January 2027, and show the average number of learners in a batch for each language.

??? success "Answer"

    ```sql
    SELECT Language, AVG(Taken)
    FROM TUTOR NATURAL JOIN BATCH
    WHERE StartOn BETWEEN '2027-01-01'
      AND '2027-01-31'
    GROUP BY Language;
    ```

    ```text
    +----------+------------+
    | Language | AVG(Taken) |
    +----------+------------+
    | French   |    21.5000 |
    | German   |     9.0000 |
    +----------+------------+
    2 rows in set
    ```

    Japanese is not shown: its batch starts in February.

## Set 10: The cycle hire

Here you do **everything** yourself, from the two empty tables to the last change. A shop hires out cycles by the hour.

Go into the database first: `CREATE DATABASE IF NOT EXISTS ReportFile;` and `USE ReportFile;`. (Only to compare, or if you want to skip tasks 1 and 2: [set10-cycle.sql](../../assets/sql/set10-cycle.sql){ download="set10-cycle.sql" }.)

**10.1** Make the table `CYCLE` with `CycleNo` (whole number, primary key), `Model` (up to 10 characters, must be given) and `PerHour` (whole number). Then make `HIRE` with `HireNo` (whole number, primary key), `CycleNo` (foreign key to `CYCLE`), `Hirer` (up to 15 characters), `HDate` (a date) and `Hours` (whole number).

??? success "Answer"

    ```sql
    CREATE TABLE CYCLE (
      CycleNo INT PRIMARY KEY,
      Model VARCHAR(10) NOT NULL,
      PerHour INT);
    CREATE TABLE HIRE (
      HireNo INT PRIMARY KEY,
      CycleNo INT,
      Hirer VARCHAR(15),
      HDate DATE,
      Hours INT,
      FOREIGN KEY (CycleNo)
        REFERENCES CYCLE(CycleNo));
    ```

    ```text
    Query OK, 0 rows affected
    Query OK, 0 rows affected
    ```

    ```sql
    DESCRIBE HIRE;
    ```

    ```text
    +---------+-------------+------+-----+---------+-------+
    | Field   | Type        | Null | Key | Default | Extra |
    +---------+-------------+------+-----+---------+-------+
    | HireNo  | int         | NO   | PRI | NULL    |       |
    | CycleNo | int         | YES  | MUL | NULL    |       |
    | Hirer   | varchar(15) | YES  |     | NULL    |       |
    | HDate   | date        | YES  |     | NULL    |       |
    | Hours   | int         | YES  |     | NULL    |       |
    +---------+-------------+------+-----+---------+-------+
    5 rows in set
    ```

**10.2** Fill both tables with the rows below.

**CYCLE**

```text
+---------+----------+---------+
| CycleNo | Model    | PerHour |
+---------+----------+---------+
|       1 | City     |      30 |
|       2 | Mountain |      50 |
|       3 | City     |      30 |
|       4 | Kids     |      20 |
+---------+----------+---------+
```

**HIRE**

```text
+--------+---------+-------+------------+-------+
| HireNo | CycleNo | Hirer | HDate      | Hours |
+--------+---------+-------+------------+-------+
|    101 |       1 | Grace | 2026-12-12 |     3 |
|    102 |       2 | Oscar | 2026-12-12 |     2 |
|    103 |       1 | Heidi | 2026-12-13 |     1 |
|    104 |       3 | Grace | 2026-12-13 |     4 |
|    105 |       2 | Ivan  | 2026-12-14 |     5 |
+--------+---------+-------+------------+-------+
```

??? success "Answer"

    ```sql
    INSERT INTO CYCLE VALUES
      (1, 'City', 30),
      (2, 'Mountain', 50),
      (3, 'City', 30),
      (4, 'Kids', 20);
    INSERT INTO HIRE VALUES
      (101, 1, 'Grace', '2026-12-12', 3),
      (102, 2, 'Oscar', '2026-12-12', 2),
      (103, 1, 'Heidi', '2026-12-13', 1),
      (104, 3, 'Grace', '2026-12-13', 4),
      (105, 2, 'Ivan', '2026-12-14', 5);
    ```

    ```text
    Query OK, 4 rows affected
    Records: 4  Duplicates: 0  Warnings: 0
    Query OK, 5 rows affected
    Records: 5  Duplicates: 0  Warnings: 0
    ```

**10.3** Show the name of every hirer with the model of the cycle.

??? success "Answer"

    ```sql
    SELECT Hirer, Model
    FROM CYCLE C, HIRE H
    WHERE C.CycleNo = H.CycleNo;
    ```

    ```text
    +-------+----------+
    | Hirer | Model    |
    +-------+----------+
    | Grace | City     |
    | Oscar | Mountain |
    | Heidi | City     |
    | Grace | City     |
    | Ivan  | Mountain |
    +-------+----------+
    5 rows in set
    ```

**10.4** Show the hire number, the hirer and the amount to pay (the price of an hour multiplied by the hours). Heading: `ToPay`.

??? success "Answer"

    ```sql
    SELECT HireNo, Hirer, PerHour * Hours AS ToPay
    FROM CYCLE NATURAL JOIN HIRE;
    ```

    ```text
    +--------+-------+-------+
    | HireNo | Hirer | ToPay |
    +--------+-------+-------+
    |    101 | Grace |    90 |
    |    102 | Oscar |   100 |
    |    103 | Heidi |    30 |
    |    104 | Grace |   120 |
    |    105 | Ivan  |   250 |
    +--------+-------+-------+
    5 rows in set
    ```

**10.5** Show the total of the hours for each model.

??? success "Answer"

    ```sql
    SELECT Model, SUM(Hours)
    FROM CYCLE NATURAL JOIN HIRE
    GROUP BY Model;
    ```

    ```text
    +----------+------------+
    | Model    | SUM(Hours) |
    +----------+------------+
    | City     |          8 |
    | Mountain |          7 |
    +----------+------------+
    2 rows in set
    ```

    The two City cycles are in one group. The Kids cycle was not hired.

**10.6** Show the hirers who came more than once.

??? success "Answer"

    ```sql
    SELECT Hirer FROM HIRE
    GROUP BY Hirer
    HAVING COUNT(*) > 1;
    ```

    ```text
    +-------+
    | Hirer |
    +-------+
    | Grace |
    +-------+
    1 row in set
    ```

**10.7** Try to add hire 106: Judy, cycle 9, 14 December 2026, 2 hours. What does MySQL answer, and why?

??? success "Answer"

    ```sql
    INSERT INTO HIRE
    VALUES (106, 9, 'Judy', '2026-12-14', 2);
    ```

    ```text
    ERROR 1452 (23000): Cannot add or update a child row: a foreign key constraint fails (`store`.`hire`, CONSTRAINT `hire_ibfk_1` FOREIGN KEY (`CycleNo`) REFERENCES `cycle` (`CycleNo`))
    ```

    There is no cycle 9 in `CYCLE`. The foreign key keeps the wrong row out. (Our database had the name `store`; your message says `reportfile` in its place.)

**10.8** Take out the hires made before 13 December 2026, and show the number of hires left for each day.

??? success "Answer"

    ```sql
    DELETE FROM HIRE
    WHERE HDate < '2026-12-13';
    ```

    ```text
    Query OK, 2 rows affected
    ```

    ```sql
    SELECT HDate, COUNT(*) FROM HIRE
    GROUP BY HDate;
    ```

    ```text
    +------------+----------+
    | HDate      | COUNT(*) |
    +------------+----------+
    | 2026-12-13 |        2 |
    | 2026-12-14 |        1 |
    +------------+----------+
    2 rows in set
    ```

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
