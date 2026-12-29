# Chapter 11: SQL 1: write the output (8)

*Chapter 11 · Questions (online). Four marks each, one for each part. Write the headings too. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** Five hotels: Write the output of (a) to (d). [4] *(E · 11.6–11.8)*

**HOTEL**

```text
+-----+------------+---------+-------+------+
| HNo | HName      | City    | Rooms | Rate |
+-----+------------+---------+-------+------+
|   1 | Sea View   | Kochi   |    40 | 2500 |
|   2 | Hill Top   | Shimla  |    25 | 3200 |
|   3 | Lake Side  | Udaipur |    60 | 4100 |
|   4 | Green Park | Delhi   |    80 | 2800 |
|   5 | Palm Grove | Kochi   |    35 | 2200 |
+-----+------------+---------+-------+------+
```

(a)

```sql
SELECT HName FROM HOTEL WHERE Rate BETWEEN 2500 AND 3200;
```

(b)

```sql
SELECT City, Rooms FROM HOTEL
WHERE HName LIKE 'G%' OR Rooms < 30;
```

(c)

```sql
SELECT DISTINCT City FROM HOTEL;
```

(d)

```sql
SELECT HName, Rate * 2 AS TwoNights FROM HOTEL
WHERE City = 'Kochi';
```

??? success "Answer"

    **(a)**

    ```text
    +------------+
    | HName      |
    +------------+
    | Sea View   |
    | Hill Top   |
    | Green Park |
    +------------+
    3 rows in set
    ```

    **(b)**

    ```text
    +--------+-------+
    | City   | Rooms |
    +--------+-------+
    | Shimla |    25 |
    | Delhi  |    80 |
    +--------+-------+
    2 rows in set
    ```

    **(c)**

    ```text
    +---------+
    | City    |
    +---------+
    | Kochi   |
    | Shimla  |
    | Udaipur |
    | Delhi   |
    +---------+
    4 rows in set
    ```

    **(d)**

    ```text
    +------------+-----------+
    | HName      | TwoNights |
    +------------+-----------+
    | Sea View   |      5000 |
    | Palm Grove |      4400 |
    +------------+-----------+
    2 rows in set
    ```

    (a) Both ends count. (c) Kochi comes only once. (d) The heading is the alias.

**Q2.** A race; `Secs` is NULL for a runner who did not finish. Write the output of (a) to (d). [4] *(M · 11.7–11.10)*

**RUNNER**

```text
+-----+-------+-------+------+
| Bib | RName | Team  | Secs |
+-----+-------+-------+------+
|  21 | Alice | Red   | 14.2 |
|  22 | Bob   | Blue  | 13.8 |
|  23 | Carol | Red   | NULL |
|  24 | Dave  | Green | 13.5 |
|  25 | Heidi | Blue  | 15.1 |
+-----+-------+-------+------+
```

(a)

```sql
SELECT RName, Secs FROM RUNNER
WHERE Secs < 14
ORDER BY Secs;
```

(b)

```sql
SELECT RName FROM RUNNER WHERE Secs IS NULL;
```

(c)

```sql
SELECT Bib FROM RUNNER WHERE Team <> 'Red';
```

(d)

```sql
SELECT RName, Team FROM RUNNER ORDER BY Team, RName DESC;
```

??? success "Answer"

    **(a)**

    ```text
    +-------+------+
    | RName | Secs |
    +-------+------+
    | Dave  | 13.5 |
    | Bob   | 13.8 |
    +-------+------+
    2 rows in set
    ```

    **(b)**

    ```text
    +-------+
    | RName |
    +-------+
    | Carol |
    +-------+
    1 row in set
    ```

    **(c)**

    ```text
    +-----+
    | Bib |
    +-----+
    |  22 |
    |  24 |
    |  25 |
    +-----+
    3 rows in set
    ```

    **(d)**

    ```text
    +-------+-------+
    | RName | Team  |
    +-------+-------+
    | Heidi | Blue  |
    | Bob   | Blue  |
    | Dave  | Green |
    | Carol | Red   |
    | Alice | Red   |
    +-------+-------+
    5 rows in set
    ```

    (d) The teams run from A to Z; inside a team the names run from Z to A: Heidi before Bob, Carol before Alice.

**Q3.** Seeds in a garden shop; `Packs` is the number in stock. Write the output of (a) to (d). [4] *(M · 11.7–11.10)*

**SEED**

```text
+-------+---------+--------+------+-------+
| SCode | SName   | Season | Days | Packs |
+-------+---------+--------+------+-------+
| S1    | Tomato  | Summer |   75 |   120 |
| S2    | Spinach | Winter |   40 |   200 |
| S3    | Carrot  | Winter |   70 |    90 |
| S4    | Okra    | Summer |   55 |     0 |
| S5    | Peas    | Winter |   60 |  NULL |
+-------+---------+--------+------+-------+
```

(a)

```sql
SELECT SName FROM SEED WHERE Packs < 100;
```

(b)

```sql
SELECT SName FROM SEED WHERE SName LIKE '____';
```

(c)

```sql
SELECT SName, Days FROM SEED
WHERE Season = 'Winter'
ORDER BY Days DESC;
```

(d)

```sql
SELECT SCode FROM SEED WHERE NOT Season = 'Winter';
```

??? success "Answer"

    **(a)**

    ```text
    +--------+
    | SName  |
    +--------+
    | Carrot |
    | Okra   |
    +--------+
    2 rows in set
    ```

    **(b)**

    ```text
    +-------+
    | SName |
    +-------+
    | Okra  |
    | Peas  |
    +-------+
    2 rows in set
    ```

    **(c)**

    ```text
    +---------+------+
    | SName   | Days |
    +---------+------+
    | Carrot  |   70 |
    | Peas    |   60 |
    | Spinach |   40 |
    +---------+------+
    3 rows in set
    ```

    **(d)**

    ```text
    +-------+
    | SCode |
    +-------+
    | S1    |
    | S4    |
    +-------+
    2 rows in set
    ```

    (a) Okra has 0, and 0 is less than 100. Peas has NULL and is left out. (b) Four underscores: exactly four letters.

**Q4.** The commands are typed **one after another**, so each one works on the table as the last one left it. Write the output of (a) to (d). [4] *(M · 11.7, 11.11)*

**TOY**

```text
+-----+--------+------+-------+
| TNo | TName  | Age  | Price |
+-----+--------+------+-------+
|   1 | Kite   |    6 |    80 |
|   2 | Puzzle |    8 |   250 |
|   3 | Robot  |   10 |   900 |
|   4 | Ball   |    4 |   120 |
+-----+--------+------+-------+
```

(a)

```sql
UPDATE TOY SET Price = Price - 20 WHERE Price > 100;
```

(b)

```sql
SELECT TName, Price FROM TOY;
```

(c)

```sql
DELETE FROM TOY WHERE Age > 8;
```

(d)

```sql
SELECT * FROM TOY WHERE Price >= 80;
```

??? success "Answer"

    **(a)**

    ```text
    Query OK, 3 rows affected
    Rows matched: 3  Changed: 3  Warnings: 0
    ```

    **(b)**

    ```text
    +--------+-------+
    | TName  | Price |
    +--------+-------+
    | Kite   |    80 |
    | Puzzle |   230 |
    | Robot  |   880 |
    | Ball   |   100 |
    +--------+-------+
    4 rows in set
    ```

    **(c)**

    ```text
    Query OK, 1 row affected
    ```

    **(d)**

    ```text
    +-----+--------+------+-------+
    | TNo | TName  | Age  | Price |
    +-----+--------+------+-------+
    |   1 | Kite   |    6 |    80 |
    |   2 | Puzzle |    8 |   230 |
    |   4 | Ball   |    4 |   100 |
    +-----+--------+------+-------+
    3 rows in set
    ```

    (a) Three rows change; the kite is not above 100. (c) Only the robot goes: 8 is not more than 8. For (a) and (c), say how many rows are changed or removed.

**Q5.** Paintings in an art gallery: Write the output of (a) to (d). [4] *(M · 11.6–11.10)*

**PAINTING**

```text
+-----+-----------+--------+------+------+
| PID | Title     | Artist | Made | Cost |
+-----+-----------+--------+------+------+
| P1  | Sunrise   | Grace  | 2021 | 5000 |
| P2  | River     | Ivan   | 2023 | 7500 |
| P3  | Sunflower | Grace  | 2024 | 6200 |
| P4  | Rainy Day | Judy   | 2023 | 4800 |
| P5  | Sunset    | Ivan   | 2025 | 9000 |
+-----+-----------+--------+------+------+
```

(a)

```sql
SELECT Title FROM PAINTING WHERE Title LIKE 'Sun%';
```

(b)

```sql
SELECT Title FROM PAINTING
WHERE Artist IN ('Judy', 'Ivan') AND Cost > 5000;
```

(c)

```sql
SELECT Title, Cost FROM PAINTING
WHERE Made = 2023
ORDER BY Cost;
```

(d)

```sql
SELECT DISTINCT Artist FROM PAINTING WHERE Cost > 6000;
```

??? success "Answer"

    **(a)**

    ```text
    +-----------+
    | Title     |
    +-----------+
    | Sunrise   |
    | Sunflower |
    | Sunset    |
    +-----------+
    3 rows in set
    ```

    **(b)**

    ```text
    +--------+
    | Title  |
    +--------+
    | River  |
    | Sunset |
    +--------+
    2 rows in set
    ```

    **(c)**

    ```text
    +-----------+------+
    | Title     | Cost |
    +-----------+------+
    | Rainy Day | 4800 |
    | River     | 7500 |
    +-----------+------+
    2 rows in set
    ```

    **(d)**

    ```text
    +--------+
    | Artist |
    +--------+
    | Ivan   |
    | Grace  |
    +--------+
    2 rows in set
    ```

    (b) Rainy Day is by Judy, but it costs only 4800. (d) First the rows are chosen, then the repeats go: Ivan has two such paintings.

**Q6.** Tickets of a car park. The fee of ticket 3 is not known yet. Write the output of (a) to (d). [4] *(H · 11.6–11.9)*

**PARKING**

```text
+-----+------+------------+------+
| TNo | Kind | InDate     | Fee  |
+-----+------+------------+------+
|   1 | Car  | 2026-12-20 |   60 |
|   2 | Bike | 2026-12-20 |   20 |
|   3 | Car  | 2026-12-21 | NULL |
|   4 | Van  | 2026-12-22 |   90 |
|   5 | Bike | 2026-12-23 |   30 |
+-----+------+------------+------+
```

(a)

```sql
SELECT TNo, Kind FROM PARKING WHERE InDate > '2026-12-21';
```

(b)

```sql
SELECT TNo, Fee FROM PARKING WHERE Fee <> 20;
```

(c)

```sql
SELECT Kind FROM PARKING
WHERE InDate = '2026-12-20' AND Fee IS NOT NULL;
```

(d)

```sql
SELECT TNo, Fee + 10 AS NewFee FROM PARKING
WHERE Kind = 'Car';
```

??? success "Answer"

    **(a)**

    ```text
    +-----+------+
    | TNo | Kind |
    +-----+------+
    |   4 | Van  |
    |   5 | Bike |
    +-----+------+
    2 rows in set
    ```

    **(b)**

    ```text
    +-----+------+
    | TNo | Fee  |
    +-----+------+
    |   1 |   60 |
    |   4 |   90 |
    |   5 |   30 |
    +-----+------+
    3 rows in set
    ```

    **(c)**

    ```text
    +------+
    | Kind |
    +------+
    | Car  |
    | Bike |
    +------+
    2 rows in set
    ```

    **(d)**

    ```text
    +-----+--------+
    | TNo | NewFee |
    +-----+--------+
    |   1 |     70 |
    |   3 |   NULL |
    +-----+--------+
    2 rows in set
    ```

    (b) Ticket 3 is not shown: NULL <> 20 is not true. (d) In this query ticket 3 is shown, because its kind is Car; NULL + 10 is NULL.

**Q7.** Bags in a shop. Compare (a) and (b): only the brackets are different. Write the output of (a) to (d). [4] *(H · 11.7, 11.10)*

**BAG**

```text
+-----+--------+--------+-------+
| BNo | BType  | Colour | Price |
+-----+--------+--------+-------+
|   1 | School | Blue   |   900 |
|   2 | Laptop | Black  |  1500 |
|   3 | School | Red    |   700 |
|   4 | Travel | Black  |  2200 |
|   5 | Laptop | Blue   |  1300 |
+-----+--------+--------+-------+
```

(a)

```sql
SELECT BNo FROM BAG
WHERE BType = 'School' OR BType = 'Laptop' AND Colour = 'Blue';
```

(b)

```sql
SELECT BNo FROM BAG
WHERE (BType = 'School' OR BType = 'Laptop') AND Colour = 'Blue';
```

(c)

```sql
SELECT BNo FROM BAG WHERE NOT (Price > 1000);
```

(d)

```sql
SELECT BNo, Colour, Price FROM BAG
ORDER BY Colour, Price DESC;
```

??? success "Answer"

    **(a)**

    ```text
    +-----+
    | BNo |
    +-----+
    |   1 |
    |   3 |
    |   5 |
    +-----+
    3 rows in set
    ```

    **(b)**

    ```text
    +-----+
    | BNo |
    +-----+
    |   1 |
    |   5 |
    +-----+
    2 rows in set
    ```

    **(c)**

    ```text
    +-----+
    | BNo |
    +-----+
    |   1 |
    |   3 |
    +-----+
    2 rows in set
    ```

    **(d)**

    ```text
    +-----+--------+-------+
    | BNo | Colour | Price |
    +-----+--------+-------+
    |   4 | Black  |  2200 |
    |   2 | Black  |  1500 |
    |   5 | Blue   |  1300 |
    |   1 | Blue   |   900 |
    |   3 | Red    |   700 |
    +-----+--------+-------+
    5 rows in set
    ```

    (a) `AND` goes first: all the school bags, and the blue laptop bags. So the red school bag 3 is there. (b) The brackets go first: school and laptop bags, and only the blue ones.

**Q8.** Marks out of 100. Carol was absent in Physics. Write the output of (a) to (d). [4] *(H · 11.6–11.9)*

**RESULT**

```text
+--------+-------+-------+---------+
| RollNo | SName | Maths | Physics |
+--------+-------+-------+---------+
|      1 | Alice |    78 |      82 |
|      2 | Bob   |    45 |      60 |
|      3 | Carol |    91 |    NULL |
|      4 | Dave  |    60 |      55 |
+--------+-------+-------+---------+
```

(a)

```sql
SELECT SName, Maths + Physics AS Total FROM RESULT;
```

(b)

```sql
SELECT SName FROM RESULT WHERE Maths > Physics;
```

(c)

```sql
SELECT SName FROM RESULT
WHERE Maths >= 60 AND Physics >= 60;
```

(d)

```sql
SELECT SName, Maths % 10 FROM RESULT WHERE RollNo < 3;
```

??? success "Answer"

    **(a)**

    ```text
    +-------+-------+
    | SName | Total |
    +-------+-------+
    | Alice |   160 |
    | Bob   |   105 |
    | Carol |  NULL |
    | Dave  |   115 |
    +-------+-------+
    4 rows in set
    ```

    **(b)**

    ```text
    +-------+
    | SName |
    +-------+
    | Dave  |
    +-------+
    1 row in set
    ```

    **(c)**

    ```text
    +-------+
    | SName |
    +-------+
    | Alice |
    +-------+
    1 row in set
    ```

    **(d)**

    ```text
    +-------+------------+
    | SName | Maths % 10 |
    +-------+------------+
    | Alice |          8 |
    | Bob   |          5 |
    +-------+------------+
    2 rows in set
    ```

    (a) Carol's total is NULL. (b) Only Dave: 91 > NULL is not true. (d) The remainder after division by 10; without an alias the heading is the calculation as it was typed.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
