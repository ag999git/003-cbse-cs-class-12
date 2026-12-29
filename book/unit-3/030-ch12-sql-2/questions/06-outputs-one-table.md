# Chapter 12: SQL 2: write the output, one table (8)

*Chapter 12 · Questions (online). Four marks each, one for each part. Write the headings too; without `ORDER BY` your rows may stand in another order. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** The tickets sold at a zoo. Write the output of (a) to (d). [4] *(E · 12.1–12.3)*

**TICKET**

```text
+-----+-------+--------+-------+
| TNo | Gate  | People | Price |
+-----+-------+--------+-------+
|   1 | North |      2 |   100 |
|   2 | South |      4 |    80 |
|   3 | North |      3 |   100 |
|   4 | South |      1 |   120 |
|   5 | East  |      5 |    90 |
+-----+-------+--------+-------+
```

(a)

```sql
SELECT Gate, SUM(People) FROM TICKET
GROUP BY Gate;
```

(b)

```sql
SELECT COUNT(*), MAX(Price) FROM TICKET;
```

(c)

```sql
SELECT Gate FROM TICKET
GROUP BY Gate
HAVING COUNT(*) > 1;
```

(d)

```sql
SELECT SUM(People * Price) FROM TICKET
WHERE Gate = 'North';
```

??? success "Answer"

    **(a)**

    ```text
    +-------+-------------+
    | Gate  | SUM(People) |
    +-------+-------------+
    | North |           5 |
    | South |           5 |
    | East  |           5 |
    +-------+-------------+
    3 rows in set
    ```

    **(b)**

    ```text
    +----------+------------+
    | COUNT(*) | MAX(Price) |
    +----------+------------+
    |        5 |        120 |
    +----------+------------+
    1 row in set
    ```

    **(c)**

    ```text
    +-------+
    | Gate  |
    +-------+
    | North |
    | South |
    +-------+
    2 rows in set
    ```

    **(d)**

    ```text
    +---------------------+
    | SUM(People * Price) |
    +---------------------+
    |                 500 |
    +---------------------+
    1 row in set
    ```

    (d): 2 × 100 + 3 × 100 = 500.

**Q2.** Points at a sports day. One result is not known yet. Write the output of (a) to (d). [4] *(M · 12.1–12.3)*

**MEDAL**

```text
+-----+-------+-------+--------+
| MNo | House | Event | Points |
+-----+-------+-------+--------+
|   1 | Red   | Run   |     10 |
|   2 | Blue  | Run   |      7 |
|   3 | Red   | Jump  |   NULL |
|   4 | Blue  | Jump  |      5 |
|   5 | Green | Run   |      3 |
+-----+-------+-------+--------+
```

(a)

```sql
SELECT COUNT(*), COUNT(Points) FROM MEDAL;
```

(b)

```sql
SELECT House, AVG(Points) FROM MEDAL
GROUP BY House;
```

(c)

```sql
SELECT Event, COUNT(Points) FROM MEDAL
GROUP BY Event;
```

(d)

```sql
SELECT House, MAX(Points) FROM MEDAL
WHERE Points > 4
GROUP BY House
ORDER BY MAX(Points) DESC;
```

??? success "Answer"

    **(a)**

    ```text
    +----------+---------------+
    | COUNT(*) | COUNT(Points) |
    +----------+---------------+
    |        5 |             4 |
    +----------+---------------+
    1 row in set
    ```

    **(b)**

    ```text
    +-------+-------------+
    | House | AVG(Points) |
    +-------+-------------+
    | Red   |     10.0000 |
    | Blue  |      6.0000 |
    | Green |      3.0000 |
    +-------+-------------+
    3 rows in set
    ```

    **(c)**

    ```text
    +-------+---------------+
    | Event | COUNT(Points) |
    +-------+---------------+
    | Run   |             3 |
    | Jump  |             1 |
    +-------+---------------+
    2 rows in set
    ```

    **(d)**

    ```text
    +-------+-------------+
    | House | MAX(Points) |
    +-------+-------------+
    | Red   |          10 |
    | Blue  |           7 |
    +-------+-------------+
    2 rows in set
    ```

    (b): Red has 10 and NULL, and the average is 10. In (d), Green has no row above 4.

**Q3.** The rain in three towns, in millimetres. Write the output of (a) to (d). [4] *(E · 12.1–12.3)*

**RAIN**

```text
+-----+-------+--------+------+
| RNo | Town  | RMonth | Mm   |
+-----+-------+--------+------+
|   1 | Kochi | June   |  650 |
|   2 | Pune  | June   |  120 |
|   3 | Kochi | July   |  580 |
|   4 | Pune  | July   |  190 |
|   5 | Agra  | July   |  210 |
|   6 | Agra  | June   |   60 |
+-----+-------+--------+------+
```

(a)

```sql
SELECT Town, SUM(Mm) FROM RAIN GROUP BY Town;
```

(b)

```sql
SELECT RMonth, MAX(Mm) FROM RAIN GROUP BY RMonth;
```

(c)

```sql
SELECT Town FROM RAIN
GROUP BY Town
HAVING SUM(Mm) > 300;
```

(d)

```sql
SELECT MIN(Mm), MAX(Mm) FROM RAIN
WHERE Town <> 'Kochi';
```

??? success "Answer"

    **(a)**

    ```text
    +-------+---------+
    | Town  | SUM(Mm) |
    +-------+---------+
    | Kochi |    1230 |
    | Pune  |     310 |
    | Agra  |     270 |
    +-------+---------+
    3 rows in set
    ```

    **(b)**

    ```text
    +--------+---------+
    | RMonth | MAX(Mm) |
    +--------+---------+
    | June   |     650 |
    | July   |     580 |
    +--------+---------+
    2 rows in set
    ```

    **(c)**

    ```text
    +-------+
    | Town  |
    +-------+
    | Kochi |
    | Pune  |
    +-------+
    2 rows in set
    ```

    **(d)**

    ```text
    +---------+---------+
    | MIN(Mm) | MAX(Mm) |
    +---------+---------+
    |      60 |     210 |
    +---------+---------+
    1 row in set
    ```

    (c): the totals are 1230, 310 and 270.

**Q4.** Cameras of three makers. Write the output of (a) to (d). [4] *(M · 12.1–12.3)*

**CAMERA**

```text
+-----+-------+------+-------+
| CNo | Maker | Zoom | Price |
+-----+-------+------+-------+
|   1 | Lumo  |    3 | 12000 |
|   2 | Pixa  |    5 | 18000 |
|   3 | Lumo  |   10 | 30000 |
|   4 | Orba  |    5 | 22000 |
|   5 | Pixa  |    3 | 14000 |
+-----+-------+------+-------+
```

(a)

```sql
SELECT Maker, COUNT(*) FROM CAMERA
GROUP BY Maker
ORDER BY Maker;
```

(b)

```sql
SELECT COUNT(DISTINCT Zoom) FROM CAMERA;
```

(c)

```sql
SELECT Zoom, MIN(Price) FROM CAMERA
GROUP BY Zoom
ORDER BY Zoom;
```

(d)

```sql
SELECT Maker, AVG(Price) FROM CAMERA
WHERE Zoom < 10
GROUP BY Maker
HAVING AVG(Price) < 20000;
```

??? success "Answer"

    **(a)**

    ```text
    +-------+----------+
    | Maker | COUNT(*) |
    +-------+----------+
    | Lumo  |        2 |
    | Orba  |        1 |
    | Pixa  |        2 |
    +-------+----------+
    3 rows in set
    ```

    **(b)**

    ```text
    +----------------------+
    | COUNT(DISTINCT Zoom) |
    +----------------------+
    |                    3 |
    +----------------------+
    1 row in set
    ```

    **(c)**

    ```text
    +------+------------+
    | Zoom | MIN(Price) |
    +------+------------+
    |    3 |      12000 |
    |    5 |      18000 |
    |   10 |      30000 |
    +------+------------+
    3 rows in set
    ```

    **(d)**

    ```text
    +-------+------------+
    | Maker | AVG(Price) |
    +-------+------------+
    | Lumo  | 12000.0000 |
    | Pixa  | 16000.0000 |
    +-------+------------+
    2 rows in set
    ```

    (d): first cross out camera 3. Then Lumo has 12000, Pixa 16000 and Orba 22000.

**Q5.** Days on which students were absent. Write the output of (a) to (d). [4] *(M · 12.1–12.3)*

**ABSENT**

```text
+-----+-------+-------+------+
| ANo | SName | Class | Days |
+-----+-------+-------+------+
|   1 | Frank |    11 |    2 |
|   2 | Judy  |    12 |    4 |
|   3 | Frank |    11 |    1 |
|   4 | Ivan  |    12 |    3 |
|   5 | Judy  |    12 |    2 |
+-----+-------+-------+------+
```

(a)

```sql
SELECT SName, SUM(Days) FROM ABSENT
GROUP BY SName;
```

(b)

```sql
SELECT Class, COUNT(DISTINCT SName) FROM ABSENT
GROUP BY Class;
```

(c)

```sql
SELECT Class, SUM(Days) FROM ABSENT
GROUP BY Class
HAVING SUM(Days) > 5;
```

(d)

```sql
SELECT MAX(Days) - MIN(Days) FROM ABSENT;
```

??? success "Answer"

    **(a)**

    ```text
    +-------+-----------+
    | SName | SUM(Days) |
    +-------+-----------+
    | Frank |         3 |
    | Judy  |         6 |
    | Ivan  |         3 |
    +-------+-----------+
    3 rows in set
    ```

    **(b)**

    ```text
    +-------+-----------------------+
    | Class | COUNT(DISTINCT SName) |
    +-------+-----------------------+
    |    11 |                     1 |
    |    12 |                     2 |
    +-------+-----------------------+
    2 rows in set
    ```

    **(c)**

    ```text
    +-------+-----------+
    | Class | SUM(Days) |
    +-------+-----------+
    |    12 |         9 |
    +-------+-----------+
    1 row in set
    ```

    **(d)**

    ```text
    +-----------------------+
    | MAX(Days) - MIN(Days) |
    +-----------------------+
    |                     3 |
    +-----------------------+
    1 row in set
    ```

    (b): class 11 has two rows, but both are Frank's.

**Q6.** The votes for a school captain. Write the output of (a) to (d). [4] *(E · 12.1–12.3)*

**VOTE**

```text
+-----+-----------+-------+-------+
| VNo | Candidate | Booth | Votes |
+-----+-----------+-------+-------+
|   1 | Alice     | A     |   120 |
|   2 | Bob       | A     |    95 |
|   3 | Alice     | B     |    80 |
|   4 | Bob       | B     |   130 |
|   5 | Carol     | B     |    60 |
+-----+-----------+-------+-------+
```

(a)

```sql
SELECT Candidate, SUM(Votes) FROM VOTE
GROUP BY Candidate
ORDER BY SUM(Votes) DESC;
```

(b)

```sql
SELECT Booth, MAX(Votes) FROM VOTE GROUP BY Booth;
```

(c)

```sql
SELECT Booth, COUNT(*) FROM VOTE
WHERE Votes > 90
GROUP BY Booth;
```

(d)

```sql
SELECT Candidate FROM VOTE
GROUP BY Candidate
HAVING COUNT(*) = 1;
```

??? success "Answer"

    **(a)**

    ```text
    +-----------+------------+
    | Candidate | SUM(Votes) |
    +-----------+------------+
    | Bob       |        225 |
    | Alice     |        200 |
    | Carol     |         60 |
    +-----------+------------+
    3 rows in set
    ```

    **(b)**

    ```text
    +-------+------------+
    | Booth | MAX(Votes) |
    +-------+------------+
    | A     |        120 |
    | B     |        130 |
    +-------+------------+
    2 rows in set
    ```

    **(c)**

    ```text
    +-------+----------+
    | Booth | COUNT(*) |
    +-------+----------+
    | A     |        2 |
    | B     |        1 |
    +-------+----------+
    2 rows in set
    ```

    **(d)**

    ```text
    +-----------+
    | Candidate |
    +-----------+
    | Carol     |
    +-----------+
    1 row in set
    ```

    (a): Bob wins with 225 votes, although Alice was first at booth A. (d): Carol stood at one booth only.

**Q7.** A computer centre plans its courses. Write the output of (a) to (d). [4] *(E · 12.1–12.3)*

**TRAINING**

```text
+-----+---------+--------+------------+-------+
| TNo | Trainer | Topic  | StartOn    | Seats |
+-----+---------+--------+------------+-------+
|   1 | Heidi   | Python | 2026-12-01 |    30 |
|   2 | Oscar   | SQL    | 2026-12-03 |    25 |
|   3 | Heidi   | SQL    | 2026-12-10 |    20 |
|   4 | Judy    | Python | 2026-12-15 |    35 |
+-----+---------+--------+------------+-------+
```

(a)

```sql
SELECT Topic, MIN(StartOn) FROM TRAINING
GROUP BY Topic;
```

(b)

```sql
SELECT Trainer, COUNT(*) FROM TRAINING
GROUP BY Trainer
HAVING COUNT(*) > 1;
```

(c)

```sql
SELECT MAX(StartOn) FROM TRAINING
WHERE Topic = 'SQL';
```

(d)

```sql
SELECT Topic, SUM(Seats), AVG(Seats) FROM TRAINING
GROUP BY Topic;
```

??? success "Answer"

    **(a)**

    ```text
    +--------+--------------+
    | Topic  | MIN(StartOn) |
    +--------+--------------+
    | Python | 2026-12-01   |
    | SQL    | 2026-12-03   |
    +--------+--------------+
    2 rows in set
    ```

    **(b)**

    ```text
    +---------+----------+
    | Trainer | COUNT(*) |
    +---------+----------+
    | Heidi   |        2 |
    +---------+----------+
    1 row in set
    ```

    **(c)**

    ```text
    +--------------+
    | MAX(StartOn) |
    +--------------+
    | 2026-12-10   |
    +--------------+
    1 row in set
    ```

    **(d)**

    ```text
    +--------+------------+------------+
    | Topic  | SUM(Seats) | AVG(Seats) |
    +--------+------------+------------+
    | Python |         65 |    32.5000 |
    | SQL    |         45 |    22.5000 |
    +--------+------------+------------+
    2 rows in set
    ```

    (a): `MIN` of dates is the earliest. (d): averages have four places after the point: 32.5000 and 22.5000.

**Q8.** The snacks of a stall. Nothing is baked: look closely at (a), (b) and (c). Write the output of (a) to (d). [4] *(H · 12.1–12.3)*

**SNACK**

```text
+-----+--------+---------+-------+
| SNo | SName  | Kind    | Price |
+-----+--------+---------+-------+
|   1 | Idli   | Steamed |    40 |
|   2 | Vada   | Fried   |    30 |
|   3 | Samosa | Fried   |    20 |
|   4 | Dhokla | Steamed |    50 |
+-----+--------+---------+-------+
```

(a)

```sql
SELECT COUNT(*) FROM SNACK WHERE Kind = 'Baked';
```

(b)

```sql
SELECT MAX(Price) FROM SNACK WHERE Kind = 'Baked';
```

(c)

```sql
SELECT Kind, COUNT(*) FROM SNACK
WHERE Kind = 'Baked'
GROUP BY Kind;
```

(d)

```sql
SELECT Kind, MAX(Price), MIN(Price) FROM SNACK
GROUP BY Kind;
```

??? success "Answer"

    **(a)**

    ```text
    +----------+
    | COUNT(*) |
    +----------+
    |        0 |
    +----------+
    1 row in set
    ```

    **(b)**

    ```text
    +------------+
    | MAX(Price) |
    +------------+
    |       NULL |
    +------------+
    1 row in set
    ```

    **(c)**

    ```text
    Empty set
    ```

    **(d)**

    ```text
    +---------+------------+------------+
    | Kind    | MAX(Price) | MIN(Price) |
    +---------+------------+------------+
    | Steamed |         50 |         40 |
    | Fried   |         30 |         20 |
    +---------+------------+------------+
    2 rows in set
    ```

    Without a row, `COUNT` gives 0 and `MAX` gives NULL. In (c) there is no row, so there is no group either, and no line in the result.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
