# Chapter 11: SQL 1: five sets for the report file

*Chapter 11 · Practise and revise. Five small tables with eight tasks each. Every set uses `SELECT` with different conditions, and changes the table too.*

**What is the report file?** For the practical examination you hand in a file with your own work. The syllabus asks for at least fifteen Python programs, at least **five sets of SQL queries** on one or two tables, and at least four programs that join Python with SQL. Here are five sets on **one** table. Sets on two tables, and with `GROUP BY`, come with Chapter 12; choose from both.

**How to work through a set**

1. Download the file of the set into the folder `C:\sql`. At the `mysql>` prompt type the line that is given there. It makes a database `ReportFile` with the table in it.
2. Do the tasks **in order**: from the first change on, every task works on the table as the last one left it. To begin again, type the `source` line again.
3. Write each query yourself, run it, and only then open the answer.
4. For your file, keep three things for each task: the task in words, your command, and the result. How to save them is on the page [The first ten minutes](../../get-started/mysql-first-ten-minutes.md#save-work).

Make the set your own: change the names and the values in the table, and add two or three rows. Then the results are yours too. Ask your teacher in which form the file shall be written.

## Set 1: The school canteen

The canteen writes down what it sold in one week.

The file: [set1-dish.sql](../../assets/sql/set1-dish.sql){ download="set1-dish.sql" }. At the prompt: `source C:/sql/set1-dish.sql`

**DISH**

```text
+-----+------------+-----------+-------+------+
| DNo | DName      | Kind      | Price | Sold |
+-----+------------+-----------+-------+------+
|   1 | Idli       | Breakfast |    40 |  120 |
|   2 | Dosa       | Breakfast |    60 |   95 |
|   3 | Rajma Rice | Lunch     |    90 |   80 |
|   4 | Fried Rice | Lunch     |   100 |  110 |
|   5 | Samosa     | Snack     |    20 |  240 |
|   6 | Fruit Bowl | Snack     |    50 | NULL |
+-----+------------+-----------+-------+------+
```

??? success "The commands that make this table"

    ```sql
    CREATE TABLE DISH (
      DNo INT PRIMARY KEY,
      DName VARCHAR(20) NOT NULL,
      Kind VARCHAR(10),
      Price INT,
      Sold INT);
    INSERT INTO DISH VALUES
      (1, 'Idli', 'Breakfast', 40, 120),
      (2, 'Dosa', 'Breakfast', 60, 95),
      (3, 'Rajma Rice', 'Lunch', 90, 80),
      (4, 'Fried Rice', 'Lunch', 100, 110),
      (5, 'Samosa', 'Snack', 20, 240),
      (6, 'Fruit Bowl', 'Snack', 50, NULL);
    ```

**1.1** Show all the details of the lunch dishes.

??? success "Answer"

    ```sql
    SELECT * FROM DISH
    WHERE Kind = 'Lunch';
    ```

    ```text
    +-----+------------+-------+-------+------+
    | DNo | DName      | Kind  | Price | Sold |
    +-----+------------+-------+-------+------+
    |   3 | Rajma Rice | Lunch |    90 |   80 |
    |   4 | Fried Rice | Lunch |   100 |  110 |
    +-----+------------+-------+-------+------+
    2 rows in set
    ```

**1.2** Show the different kinds of dishes.

??? success "Answer"

    ```sql
    SELECT DISTINCT Kind FROM DISH;
    ```

    ```text
    +-----------+
    | Kind      |
    +-----------+
    | Breakfast |
    | Lunch     |
    | Snack     |
    +-----------+
    3 rows in set
    ```

**1.3** Show the name and price of the dishes that cost from ₹40 to ₹60.

??? success "Answer"

    ```sql
    SELECT DName, Price FROM DISH
    WHERE Price BETWEEN 40 AND 60;
    ```

    ```text
    +------------+-------+
    | DName      | Price |
    +------------+-------+
    | Idli       |    40 |
    | Dosa       |    60 |
    | Fruit Bowl |    50 |
    +------------+-------+
    3 rows in set
    ```

**1.4** Show the names that end with Rice.

??? success "Answer"

    ```sql
    SELECT DName FROM DISH
    WHERE DName LIKE '%Rice';
    ```

    ```text
    +------------+
    | DName      |
    +------------+
    | Rajma Rice |
    | Fried Rice |
    +------------+
    2 rows in set
    ```

**1.5** Show the name and the income (price multiplied by the number sold) of each dish. Heading: `Income`.

??? success "Answer"

    ```sql
    SELECT DName, Price * Sold AS Income
    FROM DISH;
    ```

    ```text
    +------------+--------+
    | DName      | Income |
    +------------+--------+
    | Idli       |   4800 |
    | Dosa       |   5700 |
    | Rajma Rice |   7200 |
    | Fried Rice |  11000 |
    | Samosa     |   4800 |
    | Fruit Bowl |   NULL |
    +------------+--------+
    6 rows in set
    ```

**1.6** Show the name and the number sold, for the dishes where it is known, the most sold first.

??? success "Answer"

    ```sql
    SELECT DName, Sold FROM DISH
    WHERE Sold IS NOT NULL
    ORDER BY Sold DESC;
    ```

    ```text
    +------------+------+
    | DName      | Sold |
    +------------+------+
    | Samosa     |  240 |
    | Idli       |  120 |
    | Fried Rice |  110 |
    | Dosa       |   95 |
    | Rajma Rice |   80 |
    +------------+------+
    5 rows in set
    ```

**1.7** The number for the Fruit Bowl is found: 35. Write it into the table.

??? success "Answer"

    ```sql
    UPDATE DISH SET Sold = 35
    WHERE DName = 'Fruit Bowl';
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

**1.8** Every snack becomes ₹5 dearer. Change the table, and show it.

??? success "Answer"

    ```sql
    UPDATE DISH SET Price = Price + 5
    WHERE Kind = 'Snack';
    ```

    ```text
    Query OK, 2 rows affected
    Rows matched: 2  Changed: 2  Warnings: 0
    ```

    ```sql
    SELECT * FROM DISH;
    ```

    ```text
    +-----+------------+-----------+-------+------+
    | DNo | DName      | Kind      | Price | Sold |
    +-----+------------+-----------+-------+------+
    |   1 | Idli       | Breakfast |    40 |  120 |
    |   2 | Dosa       | Breakfast |    60 |   95 |
    |   3 | Rajma Rice | Lunch     |    90 |   80 |
    |   4 | Fried Rice | Lunch     |   100 |  110 |
    |   5 | Samosa     | Snack     |    25 |  240 |
    |   6 | Fruit Bowl | Snack     |    55 |   35 |
    +-----+------------+-----------+-------+------+
    6 rows in set
    ```

## Set 2: The electricity bills

The bills of six houses for October. `PaidOn` is NULL as long as a bill is not paid.

The file: [set2-bill.sql](../../assets/sql/set2-bill.sql){ download="set2-bill.sql" }. At the prompt: `source C:/sql/set2-bill.sql`

**BILL**

```text
+--------+---------+-------+--------+------------+
| BillNo | HouseNo | Units | Amount | PaidOn     |
+--------+---------+-------+--------+------------+
|    101 | H001    |   120 |    720 | 2026-11-08 |
|    102 | H002    |    85 |    510 | 2026-11-12 |
|    103 | H003    |   240 |   1560 | NULL       |
|    104 | H004    |   160 |    960 | 2026-11-20 |
|    105 | H005    |   310 |   2170 | NULL       |
|    106 | H006    |    95 |    570 | 2026-11-09 |
+--------+---------+-------+--------+------------+
```

??? success "The commands that make this table"

    ```sql
    CREATE TABLE BILL (
      BillNo INT PRIMARY KEY,
      HouseNo CHAR(4) NOT NULL,
      Units INT,
      Amount INT,
      PaidOn DATE);
    INSERT INTO BILL VALUES
      (101, 'H001', 120, 720, '2026-11-08'),
      (102, 'H002', 85, 510, '2026-11-12'),
      (103, 'H003', 240, 1560, NULL),
      (104, 'H004', 160, 960, '2026-11-20'),
      (105, 'H005', 310, 2170, NULL),
      (106, 'H006', 95, 570, '2026-11-09');
    ```

**2.1** Show all the details of the bills that are not paid.

??? success "Answer"

    ```sql
    SELECT * FROM BILL
    WHERE PaidOn IS NULL;
    ```

    ```text
    +--------+---------+-------+--------+--------+
    | BillNo | HouseNo | Units | Amount | PaidOn |
    +--------+---------+-------+--------+--------+
    |    103 | H003    |   240 |   1560 | NULL   |
    |    105 | H005    |   310 |   2170 | NULL   |
    +--------+---------+-------+--------+--------+
    2 rows in set
    ```

**2.2** Show the bills paid from 8 to 12 November 2026.

??? success "Answer"

    ```sql
    SELECT * FROM BILL
    WHERE PaidOn BETWEEN '2026-11-08'
      AND '2026-11-12';
    ```

    ```text
    +--------+---------+-------+--------+------------+
    | BillNo | HouseNo | Units | Amount | PaidOn     |
    +--------+---------+-------+--------+------------+
    |    101 | H001    |   120 |    720 | 2026-11-08 |
    |    102 | H002    |    85 |    510 | 2026-11-12 |
    |    106 | H006    |    95 |    570 | 2026-11-09 |
    +--------+---------+-------+--------+------------+
    3 rows in set
    ```

**2.3** Show the house and the units of the paid bills with more than 100 units.

??? success "Answer"

    ```sql
    SELECT HouseNo, Units FROM BILL
    WHERE Units > 100 AND PaidOn IS NOT NULL;
    ```

    ```text
    +---------+-------+
    | HouseNo | Units |
    +---------+-------+
    | H001    |   120 |
    | H004    |   160 |
    +---------+-------+
    2 rows in set
    ```

**2.4** Show the bill number and amount for the houses H002, H003 and H005.

??? success "Answer"

    ```sql
    SELECT BillNo, Amount FROM BILL
    WHERE HouseNo IN ('H002', 'H003', 'H005');
    ```

    ```text
    +--------+--------+
    | BillNo | Amount |
    +--------+--------+
    |    102 |    510 |
    |    103 |   1560 |
    |    105 |   2170 |
    +--------+--------+
    3 rows in set
    ```

**2.5** Show the houses and amounts, the highest amount first.

??? success "Answer"

    ```sql
    SELECT HouseNo, Amount FROM BILL
    ORDER BY Amount DESC;
    ```

    ```text
    +---------+--------+
    | HouseNo | Amount |
    +---------+--------+
    | H005    |   2170 |
    | H003    |   1560 |
    | H004    |    960 |
    | H001    |    720 |
    | H006    |    570 |
    | H002    |    510 |
    +---------+--------+
    6 rows in set
    ```

**2.6** H003 pays on 2 December 2026. Change the table.

??? success "Answer"

    ```sql
    UPDATE BILL SET PaidOn = '2026-12-02'
    WHERE HouseNo = 'H003';
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

**2.7** Add ₹50 to every bill that is still not paid, and show the table.

??? success "Answer"

    ```sql
    UPDATE BILL SET Amount = Amount + 50
    WHERE PaidOn IS NULL;
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

    ```sql
    SELECT * FROM BILL;
    ```

    ```text
    +--------+---------+-------+--------+------------+
    | BillNo | HouseNo | Units | Amount | PaidOn     |
    +--------+---------+-------+--------+------------+
    |    101 | H001    |   120 |    720 | 2026-11-08 |
    |    102 | H002    |    85 |    510 | 2026-11-12 |
    |    103 | H003    |   240 |   1560 | 2026-12-02 |
    |    104 | H004    |   160 |    960 | 2026-11-20 |
    |    105 | H005    |   310 |   2220 | NULL       |
    |    106 | H006    |    95 |    570 | 2026-11-09 |
    +--------+---------+-------+--------+------------+
    6 rows in set
    ```

**2.8** Add a column `Reader` for the name of the person who read the meter, and show the structure of the table.

??? success "Answer"

    ```sql
    ALTER TABLE BILL ADD Reader VARCHAR(20);
    ```

    ```text
    Query OK, 0 rows affected
    Records: 0  Duplicates: 0  Warnings: 0
    ```

    ```sql
    DESCRIBE BILL;
    ```

    ```text
    +---------+-------------+------+-----+---------+-------+
    | Field   | Type        | Null | Key | Default | Extra |
    +---------+-------------+------+-----+---------+-------+
    | BillNo  | int         | NO   | PRI | NULL    |       |
    | HouseNo | char(4)     | NO   |     | NULL    |       |
    | Units   | int         | YES  |     | NULL    |       |
    | Amount  | int         | YES  |     | NULL    |       |
    | PaidOn  | date        | YES  |     | NULL    |       |
    | Reader  | varchar(20) | YES  |     | NULL    |       |
    +---------+-------------+------+-----+---------+-------+
    6 rows in set
    ```

## Set 3: The zoo

A small zoo keeps a list of its animals. `FoodKg` is the food for one day, in kilograms.

The file: [set3-animal.sql](../../assets/sql/set3-animal.sql){ download="set3-animal.sql" }. At the prompt: `source C:/sql/set3-animal.sql`

**ANIMAL**

```text
+-----+-------+----------+------------+--------+
| ANo | AName | Species  | ArrivedOn  | FoodKg |
+-----+-------+----------+------------+--------+
|   1 | Raja  | Tiger    | 2023-03-14 |    7.5 |
|   2 | Moti  | Elephant | 2019-08-02 |    150 |
|   3 | Chiku | Monkey   | 2025-01-20 |    1.5 |
|   4 | Rani  | Tiger    | 2024-06-11 |    6.5 |
|   5 | Gaja  | Elephant | 2021-12-05 |    130 |
|   6 | Mithu | Parrot   | 2025-05-30 |    0.2 |
+-----+-------+----------+------------+--------+
```

??? success "The commands that make this table"

    ```sql
    CREATE TABLE ANIMAL (
      ANo INT PRIMARY KEY,
      AName VARCHAR(15),
      Species VARCHAR(15) NOT NULL,
      ArrivedOn DATE,
      FoodKg FLOAT);
    INSERT INTO ANIMAL VALUES
      (1, 'Raja', 'Tiger', '2023-03-14', 7.5),
      (2, 'Moti', 'Elephant', '2019-08-02', 150),
      (3, 'Chiku', 'Monkey', '2025-01-20', 1.5),
      (4, 'Rani', 'Tiger', '2024-06-11', 6.5),
      (5, 'Gaja', 'Elephant', '2021-12-05', 130),
      (6, 'Mithu', 'Parrot', '2025-05-30', 0.2);
    ```

**3.1** Show the names and dates of the animals that arrived after 2023.

??? success "Answer"

    ```sql
    SELECT AName, ArrivedOn FROM ANIMAL
    WHERE ArrivedOn > '2023-12-31';
    ```

    ```text
    +-------+------------+
    | AName | ArrivedOn  |
    +-------+------------+
    | Chiku | 2025-01-20 |
    | Rani  | 2024-06-11 |
    | Mithu | 2025-05-30 |
    +-------+------------+
    3 rows in set
    ```

**3.2** Show the names with exactly four letters.

??? success "Answer"

    ```sql
    SELECT AName FROM ANIMAL
    WHERE AName LIKE '____';
    ```

    ```text
    +-------+
    | AName |
    +-------+
    | Raja  |
    | Moti  |
    | Rani  |
    | Gaja  |
    +-------+
    4 rows in set
    ```

    In the pattern: four underscores.

**3.3** Show all the details of the animals that are neither tigers nor elephants.

??? success "Answer"

    ```sql
    SELECT * FROM ANIMAL
    WHERE Species NOT IN ('Tiger', 'Elephant');
    ```

    ```text
    +-----+-------+---------+------------+--------+
    | ANo | AName | Species | ArrivedOn  | FoodKg |
    +-----+-------+---------+------------+--------+
    |   3 | Chiku | Monkey  | 2025-01-20 |    1.5 |
    |   6 | Mithu | Parrot  | 2025-05-30 |    0.2 |
    +-----+-------+---------+------------+--------+
    2 rows in set
    ```

**3.4** Show the name of each elephant and its food for a week. Heading: `PerWeek`.

??? success "Answer"

    ```sql
    SELECT AName, FoodKg * 7 AS PerWeek
    FROM ANIMAL
    WHERE Species = 'Elephant';
    ```

    ```text
    +-------+---------+
    | AName | PerWeek |
    +-------+---------+
    | Moti  |    1050 |
    | Gaja  |     910 |
    +-------+---------+
    2 rows in set
    ```

**3.5** Show the species, name and date of all the animals: the species from A to Z, and in each species the newest animal first.

??? success "Answer"

    ```sql
    SELECT Species, AName, ArrivedOn FROM ANIMAL
    ORDER BY Species, ArrivedOn DESC;
    ```

    ```text
    +----------+-------+------------+
    | Species  | AName | ArrivedOn  |
    +----------+-------+------------+
    | Elephant | Gaja  | 2021-12-05 |
    | Elephant | Moti  | 2019-08-02 |
    | Monkey   | Chiku | 2025-01-20 |
    | Parrot   | Mithu | 2025-05-30 |
    | Tiger    | Rani  | 2024-06-11 |
    | Tiger    | Raja  | 2023-03-14 |
    +----------+-------+------------+
    6 rows in set
    ```

**3.6** The bear Bholu, number 7, arrives on 15 December 2026. Its food is not decided. Add it.

??? success "Answer"

    ```sql
    INSERT INTO ANIMAL
    VALUES (7, 'Bholu', 'Bear', '2026-12-15', NULL);
    ```

    ```text
    Query OK, 1 row affected
    ```

**3.7** Raja now gets 8 kg. Change the table.

??? success "Answer"

    ```sql
    UPDATE ANIMAL SET FoodKg = 8
    WHERE ANo = 1;
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

**3.8** The parrot Mithu goes to another zoo. Take it out, and show the table.

??? success "Answer"

    ```sql
    DELETE FROM ANIMAL
    WHERE ANo = 6;
    ```

    ```text
    Query OK, 1 row affected
    ```

    ```sql
    SELECT * FROM ANIMAL;
    ```

    ```text
    +-----+-------+----------+------------+--------+
    | ANo | AName | Species  | ArrivedOn  | FoodKg |
    +-----+-------+----------+------------+--------+
    |   1 | Raja  | Tiger    | 2023-03-14 |      8 |
    |   2 | Moti  | Elephant | 2019-08-02 |    150 |
    |   3 | Chiku | Monkey   | 2025-01-20 |    1.5 |
    |   4 | Rani  | Tiger    | 2024-06-11 |    6.5 |
    |   5 | Gaja  | Elephant | 2021-12-05 |    130 |
    |   7 | Bholu | Bear     | 2026-12-15 |   NULL |
    +-----+-------+----------+------------+--------+
    6 rows in set
    ```

## Set 4: The hostel

The rooms of a hostel; `Rent` is for one bed and one month. Some rooms have no warden yet.

The file: [set4-room.sql](../../assets/sql/set4-room.sql){ download="set4-room.sql" }. At the prompt: `source C:/sql/set4-room.sql`

**ROOM**

```text
+--------+-------+------+------+--------+
| RoomNo | Block | Beds | Rent | Warden |
+--------+-------+------+------+--------+
|    101 | A     |    2 | 4000 | Grace  |
|    102 | A     |    3 | 3200 | Grace  |
|    201 | B     |    2 | 4500 | NULL   |
|    202 | B     |    1 | 6000 | Ivan   |
|    301 | C     |    3 | 3000 | Judy   |
|    302 | C     |    2 | 4200 | NULL   |
+--------+-------+------+------+--------+
```

??? success "The commands that make this table"

    ```sql
    CREATE TABLE ROOM (
      RoomNo INT PRIMARY KEY,
      Block CHAR(1),
      Beds INT,
      Rent INT,
      Warden VARCHAR(15));
    INSERT INTO ROOM VALUES
      (101, 'A', 2, 4000, 'Grace'),
      (102, 'A', 3, 3200, 'Grace'),
      (201, 'B', 2, 4500, NULL),
      (202, 'B', 1, 6000, 'Ivan'),
      (301, 'C', 3, 3000, 'Judy'),
      (302, 'C', 2, 4200, NULL);
    ```

**4.1** Show the numbers of the rooms without a warden.

??? success "Answer"

    ```sql
    SELECT RoomNo FROM ROOM
    WHERE Warden IS NULL;
    ```

    ```text
    +--------+
    | RoomNo |
    +--------+
    |    201 |
    |    302 |
    +--------+
    2 rows in set
    ```

**4.2** Show the number and rent of the rooms with two beds and a rent below 4400.

??? success "Answer"

    ```sql
    SELECT RoomNo, Rent FROM ROOM
    WHERE Beds = 2 AND Rent < 4400;
    ```

    ```text
    +--------+------+
    | RoomNo | Rent |
    +--------+------+
    |    101 | 4000 |
    |    302 | 4200 |
    +--------+------+
    2 rows in set
    ```

**4.3** Show the number and rent of the rooms whose rent is **not** from 3500 to 5000.

??? success "Answer"

    ```sql
    SELECT RoomNo, Rent FROM ROOM
    WHERE Rent NOT BETWEEN 3500 AND 5000;
    ```

    ```text
    +--------+------+
    | RoomNo | Rent |
    +--------+------+
    |    102 | 3200 |
    |    202 | 6000 |
    |    301 | 3000 |
    +--------+------+
    3 rows in set
    ```

**4.4** Show the rent of each room when all its beds are taken. Heading: `FullRoom`.

??? success "Answer"

    ```sql
    SELECT RoomNo, Beds * Rent AS FullRoom
    FROM ROOM;
    ```

    ```text
    +--------+----------+
    | RoomNo | FullRoom |
    +--------+----------+
    |    101 |     8000 |
    |    102 |     9600 |
    |    201 |     9000 |
    |    202 |     6000 |
    |    301 |     9000 |
    |    302 |     8400 |
    +--------+----------+
    6 rows in set
    ```

**4.5** Show the block, number and rent of the rooms of blocks A and C, the lowest rent first.

??? success "Answer"

    ```sql
    SELECT Block, RoomNo, Rent FROM ROOM
    WHERE Block = 'A' OR Block = 'C'
    ORDER BY Rent;
    ```

    ```text
    +-------+--------+------+
    | Block | RoomNo | Rent |
    +-------+--------+------+
    | C     |    301 | 3000 |
    | A     |    102 | 3200 |
    | A     |    101 | 4000 |
    | C     |    302 | 4200 |
    +-------+--------+------+
    4 rows in set
    ```

**4.6** Heidi becomes the warden of the rooms that have none. Change the table.

??? success "Answer"

    ```sql
    UPDATE ROOM SET Warden = 'Heidi'
    WHERE Warden IS NULL;
    ```

    ```text
    Query OK, 2 rows affected
    Rows matched: 2  Changed: 2  Warnings: 0
    ```

**4.7** Names of up to 30 letters must fit into `Warden`. Change the column, and show the structure of the table.

??? success "Answer"

    ```sql
    ALTER TABLE ROOM MODIFY Warden VARCHAR(30);
    ```

    ```text
    Query OK, 0 rows affected
    Records: 0  Duplicates: 0  Warnings: 0
    ```

    ```sql
    DESCRIBE ROOM;
    ```

    ```text
    +--------+-------------+------+-----+---------+-------+
    | Field  | Type        | Null | Key | Default | Extra |
    +--------+-------------+------+-----+---------+-------+
    | RoomNo | int         | NO   | PRI | NULL    |       |
    | Block  | char(1)     | YES  |     | NULL    |       |
    | Beds   | int         | YES  |     | NULL    |       |
    | Rent   | int         | YES  |     | NULL    |       |
    | Warden | varchar(30) | YES  |     | NULL    |       |
    +--------+-------------+------+-----+---------+-------+
    5 rows in set
    ```

**4.8** Take out the column `Block`, and show the table.

??? success "Answer"

    ```sql
    ALTER TABLE ROOM DROP Block;
    ```

    ```text
    Query OK, 0 rows affected
    Records: 0  Duplicates: 0  Warnings: 0
    ```

    ```sql
    SELECT * FROM ROOM;
    ```

    ```text
    +--------+------+------+--------+
    | RoomNo | Beds | Rent | Warden |
    +--------+------+------+--------+
    |    101 |    2 | 4000 | Grace  |
    |    102 |    3 | 3200 | Grace  |
    |    201 |    2 | 4500 | Heidi  |
    |    202 |    1 | 6000 | Ivan   |
    |    301 |    3 | 3000 | Judy   |
    |    302 |    2 | 4200 | Heidi  |
    +--------+------+------+--------+
    6 rows in set
    ```

## Set 5: The repair shop

Here you do **everything** yourself, from the empty table to the last change. A repair shop writes down each device that it gets.

Go into a database of your own first, for example `CREATE DATABASE ReportFile;` and `USE ReportFile;`. (Only to compare, or if you want to skip tasks 1 and 2: [set5-repair.sql](../../assets/sql/set5-repair.sql){ download="set5-repair.sql" }.)

**5.1** Make the table `REPAIR` with the columns `RNo` (whole number, primary key), `Device` (up to 15 characters, must be given), `Owner` (up to 15 characters), `GivenOn` (a date) and `Charge` (whole number). Show its structure.

??? success "Answer"

    ```sql
    CREATE TABLE REPAIR (
      RNo INT PRIMARY KEY,
      Device VARCHAR(15) NOT NULL,
      Owner VARCHAR(15),
      GivenOn DATE,
      Charge INT);
    ```

    ```text
    Query OK, 0 rows affected
    ```

    ```sql
    DESCRIBE REPAIR;
    ```

    ```text
    +---------+-------------+------+-----+---------+-------+
    | Field   | Type        | Null | Key | Default | Extra |
    +---------+-------------+------+-----+---------+-------+
    | RNo     | int         | NO   | PRI | NULL    |       |
    | Device  | varchar(15) | NO   |     | NULL    |       |
    | Owner   | varchar(15) | YES  |     | NULL    |       |
    | GivenOn | date        | YES  |     | NULL    |       |
    | Charge  | int         | YES  |     | NULL    |       |
    +---------+-------------+------+-----+---------+-------+
    5 rows in set
    ```

**5.2** Add four repairs with one command: 1, phone of Alice, 1 December 2026, ₹800; 2, laptop of Bob, 4 December, ₹2500; 3, phone of Carol, 7 December, ₹1200; 4, watch of Dave, 9 December, ₹300.

??? success "Answer"

    ```sql
    INSERT INTO REPAIR VALUES
      (1, 'Phone', 'Alice', '2026-12-01', 800),
      (2, 'Laptop', 'Bob', '2026-12-04', 2500),
      (3, 'Phone', 'Carol', '2026-12-07', 1200),
      (4, 'Watch', 'Dave', '2026-12-09', 300);
    ```

    ```text
    Query OK, 4 rows affected
    Records: 4  Duplicates: 0  Warnings: 0
    ```

**5.3** Add repair 5: a tablet of Frank, given on 10 December 2026. The charge is not known. Name the columns, and show the table.

??? success "Answer"

    ```sql
    INSERT INTO REPAIR (RNo, Device, Owner, GivenOn)
    VALUES (5, 'Tablet', 'Frank', '2026-12-10');
    ```

    ```text
    Query OK, 1 row affected
    ```

    ```sql
    SELECT * FROM REPAIR;
    ```

    ```text
    +-----+--------+-------+------------+--------+
    | RNo | Device | Owner | GivenOn    | Charge |
    +-----+--------+-------+------------+--------+
    |   1 | Phone  | Alice | 2026-12-01 |    800 |
    |   2 | Laptop | Bob   | 2026-12-04 |   2500 |
    |   3 | Phone  | Carol | 2026-12-07 |   1200 |
    |   4 | Watch  | Dave  | 2026-12-09 |    300 |
    |   5 | Tablet | Frank | 2026-12-10 |   NULL |
    +-----+--------+-------+------------+--------+
    5 rows in set
    ```

**5.4** Show the devices and owners whose charge is not known.

??? success "Answer"

    ```sql
    SELECT Device, Owner FROM REPAIR
    WHERE Charge IS NULL;
    ```

    ```text
    +--------+-------+
    | Device | Owner |
    +--------+-------+
    | Tablet | Frank |
    +--------+-------+
    1 row in set
    ```

**5.5** Show the owner and charge of the phones, the higher charge first.

??? success "Answer"

    ```sql
    SELECT Owner, Charge FROM REPAIR
    WHERE Device = 'Phone'
    ORDER BY Charge DESC;
    ```

    ```text
    +-------+--------+
    | Owner | Charge |
    +-------+--------+
    | Carol |   1200 |
    | Alice |    800 |
    +-------+--------+
    2 rows in set
    ```

**5.6** Show the device and the charge with 18% tax added, where the charge is known. Heading: `ToPay`.

??? success "Answer"

    ```sql
    SELECT Device, Charge + Charge * 18 / 100 AS ToPay
    FROM REPAIR
    WHERE Charge IS NOT NULL;
    ```

    ```text
    +--------+-----------+
    | Device | ToPay     |
    +--------+-----------+
    | Phone  |  944.0000 |
    | Laptop | 2950.0000 |
    | Phone  | 1416.0000 |
    | Watch  |  354.0000 |
    +--------+-----------+
    4 rows in set
    ```

**5.7** The charge for repair 5 is ₹950. Change the table.

??? success "Answer"

    ```sql
    UPDATE REPAIR SET Charge = 950
    WHERE RNo = 5;
    ```

    ```text
    Query OK, 1 row affected
    Rows matched: 1  Changed: 1  Warnings: 0
    ```

**5.8** The repairs given before 5 December 2026 are finished. Take them out, and show the table.

??? success "Answer"

    ```sql
    DELETE FROM REPAIR
    WHERE GivenOn < '2026-12-05';
    ```

    ```text
    Query OK, 2 rows affected
    ```

    ```sql
    SELECT * FROM REPAIR;
    ```

    ```text
    +-----+--------+-------+------------+--------+
    | RNo | Device | Owner | GivenOn    | Charge |
    +-----+--------+-------+------------+--------+
    |   3 | Phone  | Carol | 2026-12-07 |   1200 |
    |   4 | Watch  | Dave  | 2026-12-09 |    300 |
    |   5 | Tablet | Frank | 2026-12-10 |    950 |
    +-----+--------+-------+------------+--------+
    3 rows in set
    ```

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
