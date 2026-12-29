# Chapter 11: SQL 1: write the query (8)

*Chapter 11 · Questions (online). Four marks each, one for each part. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** A bus company keeps its routes. [4] *(E · 11.6–11.9)*

**BUSROUTE**

```text
+-----+----------+--------+------+------+
| RNo | FromCity | ToCity | Km   | Fare |
+-----+----------+--------+------+------+
|   1 | Delhi    | Agra   |  230 |  450 |
|   2 | Delhi    | Jaipur |  280 |  600 |
|   3 | Pune     | Mumbai |  150 |  350 |
|   4 | Pune     | Nashik |  210 | NULL |
|   5 | Kochi    | Munnar |  130 |  300 |
|   6 | Delhi    | Manali |  540 | 1200 |
+-----+----------+--------+------+------+
```

(a) The cities that you can reach from Delhi, with the fare.

(b) All the details of the routes from 150 to 280 km long, both included.

(c) The numbers of the routes whose fare is not fixed yet.

(d) The number of each route and the fare for going and coming back, with the heading `BothWays`.

??? success "Answer"

    **(a)**

    ```sql
    SELECT ToCity, Fare FROM BUSROUTE
    WHERE FromCity = 'Delhi';
    ```

    ```text
    +--------+------+
    | ToCity | Fare |
    +--------+------+
    | Agra   |  450 |
    | Jaipur |  600 |
    | Manali | 1200 |
    +--------+------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT * FROM BUSROUTE
    WHERE Km BETWEEN 150 AND 280;
    ```

    ```text
    +-----+----------+--------+------+------+
    | RNo | FromCity | ToCity | Km   | Fare |
    +-----+----------+--------+------+------+
    |   1 | Delhi    | Agra   |  230 |  450 |
    |   2 | Delhi    | Jaipur |  280 |  600 |
    |   3 | Pune     | Mumbai |  150 |  350 |
    |   4 | Pune     | Nashik |  210 | NULL |
    +-----+----------+--------+------+------+
    4 rows in set
    ```

    **(c)**

    ```sql
    SELECT RNo FROM BUSROUTE
    WHERE Fare IS NULL;
    ```

    ```text
    +-----+
    | RNo |
    +-----+
    |   4 |
    +-----+
    1 row in set
    ```

    **(d)**

    ```sql
    SELECT RNo, Fare * 2 AS BothWays
    FROM BUSROUTE;
    ```

    ```text
    +-----+----------+
    | RNo | BothWays |
    +-----+----------+
    |   1 |      900 |
    |   2 |     1200 |
    |   3 |      700 |
    |   4 |     NULL |
    |   5 |      600 |
    |   6 |     2400 |
    +-----+----------+
    6 rows in set
    ```

    In (d), route 4 shows NULL: twice an unknown fare is unknown.

**Q2.** These songs are in a playlist. [4] *(E · 11.6–11.10)*

**SONG**

```text
+-----+-------------+--------+---------+------------+
| SNo | Title       | Singer | Minutes | AddedOn    |
+-----+-------------+--------+---------+------------+
|   1 | Monsoon     | Alice  |     3.5 | 2026-06-10 |
|   2 | Night Train | Bob    |     4.2 | 2026-05-02 |
|   3 | Moonlight   | Alice  |     5.1 | 2026-07-21 |
|   4 | City Lights | Carol  |     2.8 | 2026-06-30 |
|   5 | Morning     | Dave   |     4.6 | 2026-04-15 |
+-----+-------------+--------+---------+------------+
```

(a) The titles that begin with M.

(b) The titles added in June 2026.

(c) The names of the singers, each only once.

(d) The titles with their minutes, the longest song first.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Title FROM SONG
    WHERE Title LIKE 'M%';
    ```

    ```text
    +-----------+
    | Title     |
    +-----------+
    | Monsoon   |
    | Moonlight |
    | Morning   |
    +-----------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT Title FROM SONG
    WHERE AddedOn BETWEEN '2026-06-01'
      AND '2026-06-30';
    ```

    ```text
    +-------------+
    | Title       |
    +-------------+
    | Monsoon     |
    | City Lights |
    +-------------+
    2 rows in set
    ```

    **(c)**

    ```sql
    SELECT DISTINCT Singer FROM SONG;
    ```

    ```text
    +--------+
    | Singer |
    +--------+
    | Alice  |
    | Bob    |
    | Carol  |
    | Dave   |
    +--------+
    4 rows in set
    ```

    **(d)**

    ```sql
    SELECT Title, Minutes FROM SONG
    ORDER BY Minutes DESC;
    ```

    ```text
    +-------------+---------+
    | Title       | Minutes |
    +-------------+---------+
    | Moonlight   |     5.1 |
    | Morning     |     4.6 |
    | Night Train |     4.2 |
    | Monsoon     |     3.5 |
    | City Lights |     2.8 |
    +-------------+---------+
    5 rows in set
    ```

    In (b), the song of 30 June is included: both ends count.

**Q3.** A school plans its summer camps. [4] *(M · 11.7–11.10)*

**CAMP**

```text
+--------+-----------+------------+-------+------+
| CampID | Place     | StartDate  | Seats | Fee  |
+--------+-----------+------------+-------+------+
| C01    | Manali    | 2027-05-10 |    40 | 6500 |
| C02    | Ooty      | 2027-05-18 |    30 | 5200 |
| C03    | Munnar    | 2027-06-01 |    25 | 5800 |
| C04    | Rishikesh | 2027-05-10 |    50 | 4500 |
| C05    | Coorg     | 2027-06-12 |    30 | 4900 |
+--------+-----------+------------+-------+------+
```

(a) The places where the fee is less than 5500 and there are more than 25 seats.

(b) All the details of the camps in Ooty, Munnar and Coorg.

(c) The places and dates of the camps that start after 31 May 2027.

(d) The place, start and fee of every camp, by date; camps of the same day with the lower fee first.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Place FROM CAMP
    WHERE Fee < 5500 AND Seats > 25;
    ```

    ```text
    +-----------+
    | Place     |
    +-----------+
    | Ooty      |
    | Rishikesh |
    | Coorg     |
    +-----------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT * FROM CAMP
    WHERE Place IN ('Ooty', 'Munnar', 'Coorg');
    ```

    ```text
    +--------+--------+------------+-------+------+
    | CampID | Place  | StartDate  | Seats | Fee  |
    +--------+--------+------------+-------+------+
    | C02    | Ooty   | 2027-05-18 |    30 | 5200 |
    | C03    | Munnar | 2027-06-01 |    25 | 5800 |
    | C05    | Coorg  | 2027-06-12 |    30 | 4900 |
    +--------+--------+------------+-------+------+
    3 rows in set
    ```

    **(c)**

    ```sql
    SELECT Place, StartDate FROM CAMP
    WHERE StartDate > '2027-05-31';
    ```

    ```text
    +--------+------------+
    | Place  | StartDate  |
    +--------+------------+
    | Munnar | 2027-06-01 |
    | Coorg  | 2027-06-12 |
    +--------+------------+
    2 rows in set
    ```

    **(d)**

    ```sql
    SELECT Place, StartDate, Fee FROM CAMP
    ORDER BY StartDate, Fee;
    ```

    ```text
    +-----------+------------+------+
    | Place     | StartDate  | Fee  |
    +-----------+------------+------+
    | Rishikesh | 2027-05-10 | 4500 |
    | Manali    | 2027-05-10 | 6500 |
    | Ooty      | 2027-05-18 | 5200 |
    | Munnar    | 2027-06-01 | 5800 |
    | Coorg     | 2027-06-12 | 4900 |
    +-----------+------------+------+
    5 rows in set
    ```

    "Ooty, Munnar **and** Coorg" is a list for one column: `IN` or `OR`, never `AND`.

**Q4.** A sports club gives points to its players. [4] *(M · 11.6–11.9)*

**PLAYER**

```text
+-----+-------+---------+--------+-------+
| PNo | PName | Game    | Points | Coach |
+-----+-------+---------+--------+-------+
|  11 | Alice | Chess   |     82 | Grace |
|  12 | Bob   | Kabaddi |     64 | NULL  |
|  13 | Carol | Chess   |     91 | Grace |
|  14 | Dave  | Carrom  |     58 | Heidi |
|  15 | Frank | Kabaddi |     77 | NULL  |
|  16 | Ivan  | Carrom  |     69 | Heidi |
+-----+-------+---------+--------+-------+
```

(a) The names of the players who have a coach.

(b) The names of the players who play chess or have more than 75 points.

(c) The names whose second letter is a.

(d) For the chess players: the name, and the points still missing to 100, with the heading `ToGo`.

??? success "Answer"

    **(a)**

    ```sql
    SELECT PName FROM PLAYER
    WHERE Coach IS NOT NULL;
    ```

    ```text
    +-------+
    | PName |
    +-------+
    | Alice |
    | Carol |
    | Dave  |
    | Ivan  |
    +-------+
    4 rows in set
    ```

    **(b)**

    ```sql
    SELECT PName FROM PLAYER
    WHERE Game = 'Chess' OR Points > 75;
    ```

    ```text
    +-------+
    | PName |
    +-------+
    | Alice |
    | Carol |
    | Frank |
    +-------+
    3 rows in set
    ```

    **(c)**

    ```sql
    SELECT PName FROM PLAYER
    WHERE PName LIKE '_a%';
    ```

    ```text
    +-------+
    | PName |
    +-------+
    | Carol |
    | Dave  |
    +-------+
    2 rows in set
    ```

    **(d)**

    ```sql
    SELECT PName, 100 - Points AS ToGo
    FROM PLAYER
    WHERE Game = 'Chess';
    ```

    ```text
    +-------+------+
    | PName | ToGo |
    +-------+------+
    | Alice |   18 |
    | Carol |    9 |
    +-------+------+
    2 rows in set
    ```

    In (c), Frank is not found: his second letter is r.

**Q5.** The flats of three houses, A, B and C, are for rent. `FreeFrom` is NULL when a flat is not free. [4] *(M · 11.6–11.9)*

**FLAT**

```text
+--------+--------+-------+-------+------------+
| FlatNo | Storey | Rooms | Rent  | FreeFrom   |
+--------+--------+-------+-------+------------+
| A101   |      1 |     2 | 14000 | 2027-01-01 |
| A203   |      2 |     3 | 19000 | NULL       |
| B102   |      1 |     1 |  9000 | 2027-02-15 |
| B304   |      3 |     3 | 21000 | 2027-01-20 |
| C201   |      2 |     2 | 15500 | NULL       |
| C302   |      3 |     2 | 16000 | 2027-03-01 |
+--------+--------+-------+-------+------------+
```

(a) The numbers and rents of the flats with two rooms that will be free.

(b) All the details of the flats in the houses A and C.

(c) The number of each flat on storey 3 and its rent for a year, with the heading `Yearly`.

(d) The numbers and rents of the flats that cost less than 10000 or more than 20000.

??? success "Answer"

    **(a)**

    ```sql
    SELECT FlatNo, Rent FROM FLAT
    WHERE Rooms = 2 AND FreeFrom IS NOT NULL;
    ```

    ```text
    +--------+-------+
    | FlatNo | Rent  |
    +--------+-------+
    | A101   | 14000 |
    | C302   | 16000 |
    +--------+-------+
    2 rows in set
    ```

    **(b)**

    ```sql
    SELECT * FROM FLAT
    WHERE FlatNo LIKE 'A%'
      OR FlatNo LIKE 'C%';
    ```

    ```text
    +--------+--------+-------+-------+------------+
    | FlatNo | Storey | Rooms | Rent  | FreeFrom   |
    +--------+--------+-------+-------+------------+
    | A101   |      1 |     2 | 14000 | 2027-01-01 |
    | A203   |      2 |     3 | 19000 | NULL       |
    | C201   |      2 |     2 | 15500 | NULL       |
    | C302   |      3 |     2 | 16000 | 2027-03-01 |
    +--------+--------+-------+-------+------------+
    4 rows in set
    ```

    **(c)**

    ```sql
    SELECT FlatNo, Rent * 12 AS Yearly
    FROM FLAT
    WHERE Storey = 3;
    ```

    ```text
    +--------+--------+
    | FlatNo | Yearly |
    +--------+--------+
    | B304   | 252000 |
    | C302   | 192000 |
    +--------+--------+
    2 rows in set
    ```

    **(d)**

    ```sql
    SELECT FlatNo, Rent FROM FLAT
    WHERE Rent NOT BETWEEN 10000 AND 20000;
    ```

    ```text
    +--------+-------+
    | FlatNo | Rent  |
    +--------+-------+
    | B102   |  9000 |
    | B304   | 21000 |
    +--------+-------+
    2 rows in set
    ```

    In (b), write `FlatNo LIKE` again after `OR`. In (d), `Rent < 10000 OR Rent > 20000` is just as good.

**Q6.** A club holds workshops in the holidays. [4] *(M · 11.6–11.10)*

**WORKSHOP**

```text
+-------+-------------+---------+-------+------+
| WCode | Topic       | Trainer | Hours | Fee  |
+-------+-------------+---------+-------+------+
| W01   | Robotics    | Heidi   |    12 | 1800 |
| W02   | Painting    | Ivan    |     8 |  900 |
| W03   | Photography | Heidi   |    10 | 1500 |
| W04   | Pottery     | Judy    |     6 |  750 |
| W05   | Web Design  | Grace   |    15 | 2100 |
+-------+-------------+---------+-------+------+
```

(a) The topics that begin with P and end with y.

(b) The topics and hours of the workshops that take less than 10 hours and are not held by Judy.

(c) The topics and fees, from A to Z.

(d) The topic and the new fee of every workshop, if each fee becomes ₹100 less; heading `Offer`.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Topic FROM WORKSHOP
    WHERE Topic LIKE 'P%y';
    ```

    ```text
    +-------------+
    | Topic       |
    +-------------+
    | Photography |
    | Pottery     |
    +-------------+
    2 rows in set
    ```

    **(b)**

    ```sql
    SELECT Topic, Hours FROM WORKSHOP
    WHERE Hours < 10 AND Trainer <> 'Judy';
    ```

    ```text
    +----------+-------+
    | Topic    | Hours |
    +----------+-------+
    | Painting |     8 |
    +----------+-------+
    1 row in set
    ```

    **(c)**

    ```sql
    SELECT Topic, Fee FROM WORKSHOP
    ORDER BY Topic;
    ```

    ```text
    +-------------+------+
    | Topic       | Fee  |
    +-------------+------+
    | Painting    |  900 |
    | Photography | 1500 |
    | Pottery     |  750 |
    | Robotics    | 1800 |
    | Web Design  | 2100 |
    +-------------+------+
    5 rows in set
    ```

    **(d)**

    ```sql
    SELECT Topic, Fee - 100 AS Offer
    FROM WORKSHOP;
    ```

    ```text
    +-------------+-------+
    | Topic       | Offer |
    +-------------+-------+
    | Robotics    |  1700 |
    | Painting    |   800 |
    | Photography |  1400 |
    | Pottery     |   650 |
    | Web Design  |  2000 |
    +-------------+-------+
    5 rows in set
    ```

    In (d) nothing is changed in the table: the question asks only what the fee **would** be.

**Q7.** Three cities send their weather every day. `Rain` is in millimetres. [4] *(M · 11.6–11.10)*

**WEATHER**

```text
+-------+--------+------------+---------+---------+------+
| RecNo | City   | WDate      | MaxTemp | MinTemp | Rain |
+-------+--------+------------+---------+---------+------+
|     1 | Delhi  | 2026-12-01 |      24 |       9 |    0 |
|     2 | Kochi  | 2026-12-01 |      31 |      23 | 12.5 |
|     3 | Shimla | 2026-12-01 |      11 |       2 | NULL |
|     4 | Delhi  | 2026-12-02 |      23 |       8 |    0 |
|     5 | Kochi  | 2026-12-02 |      30 |      24 |  4.5 |
|     6 | Shimla | 2026-12-02 |       9 |      -1 |    0 |
+-------+--------+------------+---------+---------+------+
```

(a) The city, the date and the difference between the two temperatures, with the heading `Spread`.

(b) The city and date of the records with rain.

(c) The city and date of the records in which the rain was not measured.

(d) The cities and the highest temperatures of 2 December 2026, the warmest first.

??? success "Answer"

    **(a)**

    ```sql
    SELECT City, WDate, MaxTemp - MinTemp AS Spread
    FROM WEATHER;
    ```

    ```text
    +--------+------------+--------+
    | City   | WDate      | Spread |
    +--------+------------+--------+
    | Delhi  | 2026-12-01 |     15 |
    | Kochi  | 2026-12-01 |      8 |
    | Shimla | 2026-12-01 |      9 |
    | Delhi  | 2026-12-02 |     15 |
    | Kochi  | 2026-12-02 |      6 |
    | Shimla | 2026-12-02 |     10 |
    +--------+------------+--------+
    6 rows in set
    ```

    **(b)**

    ```sql
    SELECT City, WDate FROM WEATHER
    WHERE Rain > 0;
    ```

    ```text
    +-------+------------+
    | City  | WDate      |
    +-------+------------+
    | Kochi | 2026-12-01 |
    | Kochi | 2026-12-02 |
    +-------+------------+
    2 rows in set
    ```

    **(c)**

    ```sql
    SELECT City, WDate FROM WEATHER
    WHERE Rain IS NULL;
    ```

    ```text
    +--------+------------+
    | City   | WDate      |
    +--------+------------+
    | Shimla | 2026-12-01 |
    +--------+------------+
    1 row in set
    ```

    **(d)**

    ```sql
    SELECT City, MaxTemp FROM WEATHER
    WHERE WDate = '2026-12-02'
    ORDER BY MaxTemp DESC;
    ```

    ```text
    +--------+---------+
    | City   | MaxTemp |
    +--------+---------+
    | Kochi  |      30 |
    | Delhi  |      23 |
    | Shimla |       9 |
    +--------+---------+
    3 rows in set
    ```

    No rain is 0; not measured is NULL. Record 3 is in (c) but not in (b).

**Q8.** A school enters its students for a computer festival. [4] *(M · 11.6–11.11 · Based on: CBSE sample paper 2026–27)*

**ENTRY**

```text
+---------+-------+---------------+-------+--------+
| EntryNo | PName | EventName     | Class | RegFee |
+---------+-------+---------------+-------+--------+
|       1 | Alice | Web Challenge |    11 |    200 |
|       2 | Bob   | Quiz          |    12 |    100 |
|       3 | Carol | Robo Race     |    12 |    300 |
|       4 | Dave  | Quiz          |    11 |    100 |
|       5 | Grace | App Challenge |    12 |    200 |
|       6 | Heidi | Robo Race     |    11 |    300 |
+---------+-------+---------------+-------+--------+
```

(a) The different events.

(b) All the details of the participants whose name contains an a.

(c) The names and fees of class 12, the highest fee first.

(d) The quiz now costs 150. Change the table.

??? success "Answer"

    **(a)**

    ```sql
    SELECT DISTINCT EventName FROM ENTRY;
    ```

    ```text
    +---------------+
    | EventName     |
    +---------------+
    | Web Challenge |
    | Quiz          |
    | Robo Race     |
    | App Challenge |
    +---------------+
    4 rows in set
    ```

    **(b)**

    ```sql
    SELECT * FROM ENTRY
    WHERE PName LIKE '%a%';
    ```

    ```text
    +---------+-------+---------------+-------+--------+
    | EntryNo | PName | EventName     | Class | RegFee |
    +---------+-------+---------------+-------+--------+
    |       1 | Alice | Web Challenge |    11 |    200 |
    |       3 | Carol | Robo Race     |    12 |    300 |
    |       4 | Dave  | Quiz          |    11 |    100 |
    |       5 | Grace | App Challenge |    12 |    200 |
    +---------+-------+---------------+-------+--------+
    4 rows in set
    ```

    **(c)**

    ```sql
    SELECT PName, RegFee FROM ENTRY
    WHERE Class = 12
    ORDER BY RegFee DESC;
    ```

    ```text
    +-------+--------+
    | PName | RegFee |
    +-------+--------+
    | Carol |    300 |
    | Grace |    200 |
    | Bob   |    100 |
    +-------+--------+
    3 rows in set
    ```

    **(d)**

    ```sql
    UPDATE ENTRY SET RegFee = 150
    WHERE EventName = 'Quiz';
    ```

    ```text
    Query OK, 2 rows affected
    Rows matched: 2  Changed: 2  Warnings: 0
    ```

    In (b), Alice is found too: for `LIKE`, `A` and `a` are the same letter in MySQL.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
