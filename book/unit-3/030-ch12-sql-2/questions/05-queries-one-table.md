# Chapter 12: SQL 2: write the query, one table (8)

*Chapter 12 · Questions (online). Four marks each, one for each part. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** A taxi company writes down its rides. [4] *(E · 12.1–12.3)*

**RIDE**

```text
+--------+--------+-------+------+------+
| RideNo | Driver | City  | Km   | Fare |
+--------+--------+-------+------+------+
|      1 | Frank  | Delhi |   12 |  240 |
|      2 | Grace  | Pune  |    8 |  170 |
|      3 | Frank  | Delhi |   20 |  380 |
|      4 | Heidi  | Pune  |    5 |  110 |
|      5 | Grace  | Pune  |   15 |  300 |
|      6 | Frank  | Agra  |   30 |  560 |
+--------+--------+-------+------+------+
```

(a) The number of rides of each driver.

(b) The city-wise total of the fares.

(c) The length of the longest ride.

(d) The drivers with more than one ride.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Driver, COUNT(*) FROM RIDE
    GROUP BY Driver;
    ```

    ```text
    +--------+----------+
    | Driver | COUNT(*) |
    +--------+----------+
    | Frank  |        3 |
    | Grace  |        2 |
    | Heidi  |        1 |
    +--------+----------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT City, SUM(Fare) FROM RIDE
    GROUP BY City;
    ```

    ```text
    +-------+-----------+
    | City  | SUM(Fare) |
    +-------+-----------+
    | Delhi |       620 |
    | Pune  |       580 |
    | Agra  |       560 |
    +-------+-----------+
    3 rows in set
    ```

    **(c)**

    ```sql
    SELECT MAX(Km) FROM RIDE;
    ```

    ```text
    +---------+
    | MAX(Km) |
    +---------+
    |      30 |
    +---------+
    1 row in set
    ```

    **(d)**

    ```sql
    SELECT Driver FROM RIDE
    GROUP BY Driver
    HAVING COUNT(*) > 1;
    ```

    ```text
    +--------+
    | Driver |
    +--------+
    | Frank  |
    | Grace  |
    +--------+
    2 rows in set
    ```

    In (c) no group is needed: the question is about the whole table.

**Q2.** A cinema club rates its films with 1 to 5 stars. [4] *(M · 12.1–12.3)*

**FILM**

```text
+-----+------------+----------+---------+-------+
| FNo | FName      | Genre    | Minutes | Stars |
+-----+------------+----------+---------+-------+
|   1 | Blue Hills | Drama    |     140 |     4 |
|   2 | Space Cat  | Comedy   |      95 |     3 |
|   3 | Lost Map   | Drama    |     120 |     5 |
|   4 | Tin Robot  | Comedy   |     100 |  NULL |
|   5 | Dark Lake  | Thriller |     110 |     4 |
+-----+------------+----------+---------+-------+
```

(a) The average length of the films of each genre.

(b) The number of films that have a rating.

(c) The genres that have a film with 5 stars.

(d) The shortest and the longest time of a film.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Genre, AVG(Minutes) FROM FILM
    GROUP BY Genre;
    ```

    ```text
    +----------+--------------+
    | Genre    | AVG(Minutes) |
    +----------+--------------+
    | Drama    |     130.0000 |
    | Comedy   |      97.5000 |
    | Thriller |     110.0000 |
    +----------+--------------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT COUNT(Stars) FROM FILM;
    ```

    ```text
    +--------------+
    | COUNT(Stars) |
    +--------------+
    |            4 |
    +--------------+
    1 row in set
    ```

    **(c)**

    ```sql
    SELECT Genre FROM FILM
    GROUP BY Genre
    HAVING MAX(Stars) = 5;
    ```

    ```text
    +-------+
    | Genre |
    +-------+
    | Drama |
    +-------+
    1 row in set
    ```

    **(d)**

    ```sql
    SELECT MIN(Minutes), MAX(Minutes) FROM FILM;
    ```

    ```text
    +--------------+--------------+
    | MIN(Minutes) | MAX(Minutes) |
    +--------------+--------------+
    |           95 |          140 |
    +--------------+--------------+
    1 row in set
    ```

    In (b), Tin Robot has NULL and is not counted. For (c), `SELECT DISTINCT Genre FROM FILM WHERE Stars = 5;` is right too: one row is enough to answer it.

**Q3.** A post office lists its parcels. [4] *(M · 12.1–12.3)*

**PARCEL**

```text
+-----+-------+------+------------+------+
| PNo | Town  | Kg   | SentOn     | Cost |
+-----+-------+------+------------+------+
|   1 | Agra  |    2 | 2026-10-03 |   80 |
|   2 | Kochi |    5 | 2026-10-12 |  210 |
|   3 | Agra  |    1 | 2026-11-02 |   60 |
|   4 | Pune  |    8 | 2026-11-09 |  300 |
|   5 | Kochi |    3 | 2026-11-21 |  150 |
|   6 | Agra  |    4 | 2026-12-01 |  130 |
+-----+-------+------+------------+------+
```

(a) The total weight sent to each town.

(b) The number of parcels sent to each town in November 2026.

(c) The towns whose parcels cost more than ₹280 in all, with the total, the highest first.

(d) The average cost of the parcels that weigh more than 2 kg.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Town, SUM(Kg) FROM PARCEL
    GROUP BY Town;
    ```

    ```text
    +-------+---------+
    | Town  | SUM(Kg) |
    +-------+---------+
    | Agra  |       7 |
    | Kochi |       8 |
    | Pune  |       8 |
    +-------+---------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT Town, COUNT(*) FROM PARCEL
    WHERE SentOn BETWEEN '2026-11-01'
      AND '2026-11-30'
    GROUP BY Town;
    ```

    ```text
    +-------+----------+
    | Town  | COUNT(*) |
    +-------+----------+
    | Agra  |        1 |
    | Pune  |        1 |
    | Kochi |        1 |
    +-------+----------+
    3 rows in set
    ```

    **(c)**

    ```sql
    SELECT Town, SUM(Cost) FROM PARCEL
    GROUP BY Town
    HAVING SUM(Cost) > 280
    ORDER BY SUM(Cost) DESC;
    ```

    ```text
    +-------+-----------+
    | Town  | SUM(Cost) |
    +-------+-----------+
    | Kochi |       360 |
    | Pune  |       300 |
    +-------+-----------+
    2 rows in set
    ```

    **(d)**

    ```sql
    SELECT AVG(Cost) FROM PARCEL
    WHERE Kg > 2;
    ```

    ```text
    +-----------+
    | AVG(Cost) |
    +-----------+
    |  197.5000 |
    +-----------+
    1 row in set
    ```

    In (b) and (d) the condition is about one parcel: `WHERE`. In (c) it is about a total: `HAVING`.

**Q4.** A builder sells plots of land. `Owner` is NULL as long as a plot is not sold; the price is in lakhs of rupees. [4] *(H · 12.1–12.3)*

**PLOT**

```text
+--------+-------+------+-------+-------+
| PlotNo | Block | Area | Price | Owner |
+--------+-------+------+-------+-------+
|      1 | A     |  100 |    40 | Judy  |
|      2 | A     |  150 |    62 | NULL  |
|      3 | B     |  100 |    35 | NULL  |
|      4 | B     |  200 |    70 | Oscar |
|      5 | B     |  120 |    44 | NULL  |
|      6 | C     |  180 |    75 | NULL  |
+--------+-------+------+-------+-------+
```

(a) The number of plots in each block.

(b) The number of plots that are not sold.

(c) The number of **sold** plots in each block, also if it is 0.

(d) The blocks with two or more plots that are not sold.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Block, COUNT(*) FROM PLOT
    GROUP BY Block;
    ```

    ```text
    +-------+----------+
    | Block | COUNT(*) |
    +-------+----------+
    | A     |        2 |
    | B     |        3 |
    | C     |        1 |
    +-------+----------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT COUNT(*) FROM PLOT
    WHERE Owner IS NULL;
    ```

    ```text
    +----------+
    | COUNT(*) |
    +----------+
    |        4 |
    +----------+
    1 row in set
    ```

    **(c)**

    ```sql
    SELECT Block, COUNT(Owner) FROM PLOT
    GROUP BY Block;
    ```

    ```text
    +-------+--------------+
    | Block | COUNT(Owner) |
    +-------+--------------+
    | A     |            1 |
    | B     |            1 |
    | C     |            0 |
    +-------+--------------+
    3 rows in set
    ```

    **(d)**

    ```sql
    SELECT Block FROM PLOT
    WHERE Owner IS NULL
    GROUP BY Block
    HAVING COUNT(*) >= 2;
    ```

    ```text
    +-------+
    | Block |
    +-------+
    | B     |
    +-------+
    1 row in set
    ```

    In (c), `COUNT(Owner)` passes over NULL, so block C shows 0. With `WHERE Owner IS NOT NULL` block C would not be shown at all.

**Q5.** Two teams run a race. `Minutes` is NULL for a runner who did not finish. [4] *(M · 12.1–12.3)*

**RACE**

```text
+-------+-------+--------+---------+
| BibNo | RName | Team   | Minutes |
+-------+-------+--------+---------+
|    11 | Alice | Junior |      52 |
|    12 | Bob   | Senior |      47 |
|    13 | Carol | Junior |      49 |
|    14 | Dave  | Senior |    NULL |
|    15 | Judy  | Junior |      58 |
|    16 | Oscar | Senior |      44 |
+-------+-------+--------+---------+
```

(a) The best time of each team.

(b) In one query: how many started, and how many finished? Headings: `Started`, `Finished`.

(c) The average time of each team, the faster team first.

(d) The teams with more than two runners who finished.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Team, MIN(Minutes) FROM RACE
    GROUP BY Team;
    ```

    ```text
    +--------+--------------+
    | Team   | MIN(Minutes) |
    +--------+--------------+
    | Junior |           49 |
    | Senior |           44 |
    +--------+--------------+
    2 rows in set
    ```

    **(b)**

    ```sql
    SELECT COUNT(*) AS Started, COUNT(Minutes) AS Finished
    FROM RACE;
    ```

    ```text
    +---------+----------+
    | Started | Finished |
    +---------+----------+
    |       6 |        5 |
    +---------+----------+
    1 row in set
    ```

    **(c)**

    ```sql
    SELECT Team, AVG(Minutes) FROM RACE
    GROUP BY Team
    ORDER BY AVG(Minutes);
    ```

    ```text
    +--------+--------------+
    | Team   | AVG(Minutes) |
    +--------+--------------+
    | Senior |      45.5000 |
    | Junior |      53.0000 |
    +--------+--------------+
    2 rows in set
    ```

    **(d)**

    ```sql
    SELECT Team FROM RACE
    GROUP BY Team
    HAVING COUNT(Minutes) > 2;
    ```

    ```text
    +--------+
    | Team   |
    +--------+
    | Junior |
    +--------+
    1 row in set
    ```

    In (a), the best time is the smallest one. In (d), `COUNT(*)` would be wrong: it also counts Dave.

**Q6.** A school collects money for good causes. [4] *(M · 12.1–12.3)*

**DONATION**

```text
+-----+-------+-------+--------+------------+
| DNo | Giver | Cause | Amount | GivenOn    |
+-----+-------+-------+--------+------------+
|   1 | Grace | Books |    500 | 2026-11-02 |
|   2 | Ivan  | Trees |    250 | 2026-11-05 |
|   3 | Grace | Trees |    700 | 2026-11-18 |
|   4 | Heidi | Books |    200 | 2026-12-01 |
|   5 | Ivan  | Books |    400 | 2026-12-04 |
|   6 | Grace | Meals |   1000 | 2026-12-10 |
+-----+-------+-------+--------+------------+
```

(a) The total for each cause, the largest first.

(b) The number of different givers.

(c) The largest single amount of each giver.

(d) The causes that got more than ₹500 in December 2026.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Cause, SUM(Amount) FROM DONATION
    GROUP BY Cause
    ORDER BY SUM(Amount) DESC;
    ```

    ```text
    +-------+-------------+
    | Cause | SUM(Amount) |
    +-------+-------------+
    | Books |        1100 |
    | Meals |        1000 |
    | Trees |         950 |
    +-------+-------------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT COUNT(DISTINCT Giver) FROM DONATION;
    ```

    ```text
    +-----------------------+
    | COUNT(DISTINCT Giver) |
    +-----------------------+
    |                     3 |
    +-----------------------+
    1 row in set
    ```

    **(c)**

    ```sql
    SELECT Giver, MAX(Amount) FROM DONATION
    GROUP BY Giver;
    ```

    ```text
    +-------+-------------+
    | Giver | MAX(Amount) |
    +-------+-------------+
    | Grace |        1000 |
    | Ivan  |         400 |
    | Heidi |         200 |
    +-------+-------------+
    3 rows in set
    ```

    **(d)**

    ```sql
    SELECT Cause FROM DONATION
    WHERE GivenOn BETWEEN '2026-12-01'
      AND '2026-12-31'
    GROUP BY Cause
    HAVING SUM(Amount) > 500;
    ```

    ```text
    +-------+
    | Cause |
    +-------+
    | Books |
    | Meals |
    +-------+
    2 rows in set
    ```

    (d) has two conditions of two kinds: the date is tested on each row, the total on each group.

**Q7.** A nursery sells plants. [4] *(M · 12.1–12.3)*

**NURSERY**

```text
+---------+-----------+--------+-------+-------+
| PlantNo | PlantName | Kind   | Stock | Price |
+---------+-----------+--------+-------+-------+
|       1 | Rose      | Flower |    40 |    60 |
|       2 | Tulsi     | Herb   |    25 |    30 |
|       3 | Lily      | Flower |    15 |    90 |
|       4 | Mint      | Herb   |    50 |    20 |
|       5 | Mango     | Tree   |    10 |   250 |
|       6 | Jasmine   | Flower |     0 |    70 |
+---------+-----------+--------+-------+-------+
```

(a) What all the plants of each kind are worth: stock times price, added up. Heading: `Worth`.

(b) For each kind, the number of plants that cost less than ₹80.

(c) The price of the dearest flower.

(d) The kinds whose average price is more than ₹50.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Kind, SUM(Stock * Price) AS Worth
    FROM NURSERY
    GROUP BY Kind;
    ```

    ```text
    +--------+-------+
    | Kind   | Worth |
    +--------+-------+
    | Flower |  3750 |
    | Herb   |  1750 |
    | Tree   |  2500 |
    +--------+-------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT Kind, COUNT(*) FROM NURSERY
    WHERE Price < 80
    GROUP BY Kind;
    ```

    ```text
    +--------+----------+
    | Kind   | COUNT(*) |
    +--------+----------+
    | Flower |        2 |
    | Herb   |        2 |
    +--------+----------+
    2 rows in set
    ```

    **(c)**

    ```sql
    SELECT MAX(Price) FROM NURSERY
    WHERE Kind = 'Flower';
    ```

    ```text
    +------------+
    | MAX(Price) |
    +------------+
    |         90 |
    +------------+
    1 row in set
    ```

    **(d)**

    ```sql
    SELECT Kind FROM NURSERY
    GROUP BY Kind
    HAVING AVG(Price) > 50;
    ```

    ```text
    +--------+
    | Kind   |
    +--------+
    | Flower |
    | Tree   |
    +--------+
    2 rows in set
    ```

    In (a) the multiplication stands inside the brackets: first each row, then the sum. In (b) the trees are not shown: no tree costs less than ₹80.

**Q8.** A help line writes down its calls. [4] *(E · 12.1–12.3)*

**CALLS**

```text
+--------+--------+------------+---------+
| CallNo | Caller | CDate      | Minutes |
+--------+--------+------------+---------+
|      1 | Bob    | 2026-12-01 |      12 |
|      2 | Carol  | 2026-12-01 |       5 |
|      3 | Bob    | 2026-12-02 |      20 |
|      4 | Dave   | 2026-12-02 |       3 |
|      5 | Carol  | 2026-12-02 |       9 |
|      6 | Bob    | 2026-12-03 |       7 |
+--------+--------+------------+---------+
```

(a) The minutes of all calls, day by day.

(b) The callers in alphabetical order, with the number of their calls.

(c) The days with more than two calls.

(d) For each caller, the total of the calls that were longer than 5 minutes.

??? success "Answer"

    **(a)**

    ```sql
    SELECT CDate, SUM(Minutes) FROM CALLS
    GROUP BY CDate;
    ```

    ```text
    +------------+--------------+
    | CDate      | SUM(Minutes) |
    +------------+--------------+
    | 2026-12-01 |           17 |
    | 2026-12-02 |           32 |
    | 2026-12-03 |            7 |
    +------------+--------------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT Caller, COUNT(*) FROM CALLS
    GROUP BY Caller
    ORDER BY Caller;
    ```

    ```text
    +--------+----------+
    | Caller | COUNT(*) |
    +--------+----------+
    | Bob    |        3 |
    | Carol  |        2 |
    | Dave   |        1 |
    +--------+----------+
    3 rows in set
    ```

    **(c)**

    ```sql
    SELECT CDate FROM CALLS
    GROUP BY CDate
    HAVING COUNT(*) > 2;
    ```

    ```text
    +------------+
    | CDate      |
    +------------+
    | 2026-12-02 |
    +------------+
    1 row in set
    ```

    **(d)**

    ```sql
    SELECT Caller, SUM(Minutes) FROM CALLS
    WHERE Minutes > 5
    GROUP BY Caller;
    ```

    ```text
    +--------+--------------+
    | Caller | SUM(Minutes) |
    +--------+--------------+
    | Bob    |           39 |
    | Carol  |            9 |
    +--------+--------------+
    2 rows in set
    ```

    In (a), "day by day" means "for each day". In (d), Carol's call of exactly 5 minutes is not counted.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
