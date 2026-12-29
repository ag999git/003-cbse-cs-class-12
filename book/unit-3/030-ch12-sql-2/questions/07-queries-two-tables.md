# Chapter 12: SQL 2: write the query, two tables (8)

*Chapter 12 · Questions (online). Four marks each, one for each part. Not every part needs both tables. The comma with `WHERE` and `JOIN … ON` are equally right; so is a natural join, if the common column has the same name in both tables. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** Three cinemas and their films. [4] *(E · 12.5–12.7)*

**CINEMA**

```text
+-------+---------+-------+
| CinID | CinName | Area  |
+-------+---------+-------+
| C1    | Star    | North |
| C2    | Galaxy  | South |
| C3    | Moon    | North |
+-------+---------+-------+
```

**SCREENING**

```text
+-------+-------+------------+-------+
| ScrNo | CinID | Film       | Price |
+-------+-------+------------+-------+
|     1 | C1    | Lost Map   |   200 |
|     2 | C2    | Lost Map   |   250 |
|     3 | C1    | Space Cat  |   180 |
|     4 | C2    | Blue Hills |   220 |
|     5 | C1    | Blue Hills |   210 |
+-------+-------+------------+-------+
```

(a) The names of the cinemas that show Lost Map.

(b) Every film with the area in which it is shown.

(c) The number of cinemas in each area.

(d) The average ticket price of each cinema, with its name.

??? success "Answer"

    **(a)**

    ```sql
    SELECT CinName FROM CINEMA C, SCREENING S
    WHERE C.CinID = S.CinID
      AND Film = 'Lost Map';
    ```

    ```text
    +---------+
    | CinName |
    +---------+
    | Star    |
    | Galaxy  |
    +---------+
    2 rows in set
    ```

    **(b)**

    ```sql
    SELECT Film, Area FROM CINEMA C, SCREENING S
    WHERE C.CinID = S.CinID;
    ```

    ```text
    +------------+-------+
    | Film       | Area  |
    +------------+-------+
    | Lost Map   | North |
    | Lost Map   | South |
    | Space Cat  | North |
    | Blue Hills | South |
    | Blue Hills | North |
    +------------+-------+
    5 rows in set
    ```

    **(c)**

    ```sql
    SELECT Area, COUNT(*) FROM CINEMA
    GROUP BY Area;
    ```

    ```text
    +-------+----------+
    | Area  | COUNT(*) |
    +-------+----------+
    | North |        2 |
    | South |        1 |
    +-------+----------+
    2 rows in set
    ```

    **(d)**

    ```sql
    SELECT CinName, AVG(Price)
    FROM CINEMA NATURAL JOIN SCREENING
    GROUP BY CinName;
    ```

    ```text
    +---------+------------+
    | CinName | AVG(Price) |
    +---------+------------+
    | Star    |   196.6667 |
    | Galaxy  |   235.0000 |
    +---------+------------+
    2 rows in set
    ```

    (c) needs only `CINEMA`: after a join the Moon, which shows nothing, would be lost.

**Q2.** An animal doctor keeps a list of the pets and their keepers. [4] *(M · 12.5–12.7)*

**KEEPER**

```text
+-----+-------+------------+
| KID | KName | Phone      |
+-----+-------+------------+
|   1 | Alice | 9000000201 |
|   2 | Bob   | NULL       |
|   3 | Carol | 9000000203 |
+-----+-------+------------+
```

**PET**

```text
+-------+------+---------+---------+------+
| PetNo | KID  | PetName | Species | Age  |
+-------+------+---------+---------+------+
|    11 |    1 | Simba   | Cat     |    3 |
|    12 |    3 | Bruno   | Dog     |    5 |
|    13 |    1 | Tara    | Dog     |    2 |
|    14 |    2 | Kiwi    | Parrot  |    1 |
+-------+------+---------+---------+------+
```

(a) The name of every pet with the name of its keeper.

(b) The names and phone numbers of the keepers of dogs.

(c) The average age of each species.

(d) The names of the keepers with more than one pet.

??? success "Answer"

    **(a)**

    ```sql
    SELECT PetName, KName FROM KEEPER K, PET P
    WHERE K.KID = P.KID;
    ```

    ```text
    +---------+-------+
    | PetName | KName |
    +---------+-------+
    | Simba   | Alice |
    | Bruno   | Carol |
    | Tara    | Alice |
    | Kiwi    | Bob   |
    +---------+-------+
    4 rows in set
    ```

    **(b)**

    ```sql
    SELECT KName, Phone FROM KEEPER K, PET P
    WHERE K.KID = P.KID
      AND Species = 'Dog';
    ```

    ```text
    +-------+------------+
    | KName | Phone      |
    +-------+------------+
    | Carol | 9000000203 |
    | Alice | 9000000201 |
    +-------+------------+
    2 rows in set
    ```

    **(c)**

    ```sql
    SELECT Species, AVG(Age) FROM PET
    GROUP BY Species;
    ```

    ```text
    +---------+----------+
    | Species | AVG(Age) |
    +---------+----------+
    | Cat     |   3.0000 |
    | Dog     |   3.5000 |
    | Parrot  |   1.0000 |
    +---------+----------+
    3 rows in set
    ```

    **(d)**

    ```sql
    SELECT KName FROM KEEPER NATURAL JOIN PET
    GROUP BY KName
    HAVING COUNT(*) > 1;
    ```

    ```text
    +-------+
    | KName |
    +-------+
    | Alice |
    +-------+
    1 row in set
    ```

    The common column is `KID`. (c) needs only `PET`.

**Q3.** A company has three bookshops. [4] *(M · 12.5–12.7)*

**SHOP**

```text
+--------+-----------+-------+
| ShopID | ShopName  | City  |
+--------+-----------+-------+
| S1     | Book Nook | Delhi |
| S2     | Page One  | Pune  |
| S3     | Read Well | Delhi |
+--------+-----------+-------+
```

**RECEIPT**

```text
+-------+--------+------------+--------+
| RecNo | ShopID | RDate      | Amount |
+-------+--------+------------+--------+
|     1 | S1     | 2026-12-01 |    800 |
|     2 | S2     | 2026-12-01 |    450 |
|     3 | S1     | 2026-12-02 |   1200 |
|     4 | S3     | 2026-12-02 |    300 |
|     5 | S2     | 2026-12-03 |    950 |
+-------+--------+------------+--------+
```

(a) The total amount of each shop, with the name of the shop.

(b) The dates and amounts of all receipts from Delhi.

(c) The largest amount of a single receipt.

(d) The cities in which more than ₹2000 was taken.

??? success "Answer"

    **(a)**

    ```sql
    SELECT ShopName, SUM(Amount)
    FROM SHOP NATURAL JOIN RECEIPT
    GROUP BY ShopName;
    ```

    ```text
    +-----------+-------------+
    | ShopName  | SUM(Amount) |
    +-----------+-------------+
    | Book Nook |        2000 |
    | Page One  |        1400 |
    | Read Well |         300 |
    +-----------+-------------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT RDate, Amount FROM SHOP S, RECEIPT R
    WHERE S.ShopID = R.ShopID
      AND City = 'Delhi';
    ```

    ```text
    +------------+--------+
    | RDate      | Amount |
    +------------+--------+
    | 2026-12-01 |    800 |
    | 2026-12-02 |   1200 |
    | 2026-12-02 |    300 |
    +------------+--------+
    3 rows in set
    ```

    **(c)**

    ```sql
    SELECT MAX(Amount) FROM RECEIPT;
    ```

    ```text
    +-------------+
    | MAX(Amount) |
    +-------------+
    |        1200 |
    +-------------+
    1 row in set
    ```

    **(d)**

    ```sql
    SELECT City FROM SHOP NATURAL JOIN RECEIPT
    GROUP BY City
    HAVING SUM(Amount) > 2000;
    ```

    ```text
    +-------+
    | City  |
    +-------+
    | Delhi |
    +-------+
    1 row in set
    ```

    In (d) the two shops of Delhi are in one group: 800 + 1200 + 300 = 2300.

**Q4.** A club offers lessons. [4] *(M · 12.5–12.7, 11.11)*

**COACH**

```text
+---------+-----------+----------+
| CoachID | CoachName | Skill    |
+---------+-----------+----------+
|       1 | Grace     | Tennis   |
|       2 | Ivan      | Swimming |
|       3 | Oscar     | Drums    |
+---------+-----------+----------+
```

**LESSON**

```text
+-----+---------+---------+------+
| LNo | CoachID | Learner | Fee  |
+-----+---------+---------+------+
|   1 |       1 | Dave    |  400 |
|   2 |       2 | Carol   |  350 |
|   3 |       2 | Bob     |  350 |
|   4 |       1 | Carol   |  400 |
|   5 |       2 | Dave    |  300 |
+-----+---------+---------+------+
```

(a) The learners who take lessons in Swimming.

(b) The skills and the coaches of Carol.

(c) Raise the fee of all lessons of coach 1 by ₹50.

(d) The number of lessons for each skill.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Learner FROM COACH C, LESSON L
    WHERE C.CoachID = L.CoachID
      AND Skill = 'Swimming';
    ```

    ```text
    +---------+
    | Learner |
    +---------+
    | Carol   |
    | Bob     |
    | Dave    |
    +---------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT Skill, CoachName FROM COACH C, LESSON L
    WHERE C.CoachID = L.CoachID
      AND Learner = 'Carol';
    ```

    ```text
    +----------+-----------+
    | Skill    | CoachName |
    +----------+-----------+
    | Swimming | Ivan      |
    | Tennis   | Grace     |
    +----------+-----------+
    2 rows in set
    ```

    **(c)**

    ```sql
    UPDATE LESSON SET Fee = Fee + 50
    WHERE CoachID = 1;
    ```

    ```text
    Query OK, 2 rows affected
    Rows matched: 2  Changed: 2  Warnings: 0
    ```

    **(d)**

    ```sql
    SELECT Skill, COUNT(*)
    FROM COACH NATURAL JOIN LESSON
    GROUP BY Skill;
    ```

    ```text
    +----------+----------+
    | Skill    | COUNT(*) |
    +----------+----------+
    | Tennis   |        2 |
    | Swimming |        3 |
    +----------+----------+
    2 rows in set
    ```

    (c) is a command, not a query, and works on one table. Drums are not shown in (d): there is no lesson.

**Q5.** A state keeps a list of its wells. `Works` is Y or N. [4] *(M · 12.4–12.7)*

**VILLAGE**

```text
+-------+-----------+----------+
| VCode | VName     | District |
+-------+-----------+----------+
| V1    | Rampur    | East     |
| V2    | Lakhanpur | West     |
| V3    | Devgarh   | East     |
+-------+-----------+----------+
```

**WELL**

```text
+--------+-------+-------+-------+
| WellNo | VCode | Depth | Works |
+--------+-------+-------+-------+
|      1 | V1    |    60 | Y     |
|      2 | V1    |    45 | N     |
|      3 | V2    |    80 | Y     |
|      4 | V3    |    70 | Y     |
|      5 | V2    |    55 | N     |
+--------+-------+-------+-------+
```

(a) The names of the villages that have a well which does not work.

(b) The depth of the deepest well in each district.

(c) All the details of the working wells that are deeper than 65.

(d) The cartesian product of the two tables.

??? success "Answer"

    **(a)**

    ```sql
    SELECT VName FROM VILLAGE V, WELL W
    WHERE V.VCode = W.VCode
      AND Works = 'N';
    ```

    ```text
    +-----------+
    | VName     |
    +-----------+
    | Rampur    |
    | Lakhanpur |
    +-----------+
    2 rows in set
    ```

    **(b)**

    ```sql
    SELECT District, MAX(Depth)
    FROM VILLAGE NATURAL JOIN WELL
    GROUP BY District;
    ```

    ```text
    +----------+------------+
    | District | MAX(Depth) |
    +----------+------------+
    | East     |         70 |
    | West     |         80 |
    +----------+------------+
    2 rows in set
    ```

    **(c)**

    ```sql
    SELECT * FROM WELL
    WHERE Works = 'Y' AND Depth > 65;
    ```

    ```text
    +--------+-------+-------+-------+
    | WellNo | VCode | Depth | Works |
    +--------+-------+-------+-------+
    |      3 | V2    |    80 | Y     |
    |      4 | V3    |    70 | Y     |
    +--------+-------+-------+-------+
    2 rows in set
    ```

    **(d)**

    ```sql
    SELECT * FROM VILLAGE, WELL;
    ```

    ```text
    +-------+-----------+----------+--------+-------+-------+-------+
    | VCode | VName     | District | WellNo | VCode | Depth | Works |
    +-------+-----------+----------+--------+-------+-------+-------+
    | V3    | Devgarh   | East     |      1 | V1    |    60 | Y     |
    | V2    | Lakhanpur | West     |      1 | V1    |    60 | Y     |
    | V1    | Rampur    | East     |      1 | V1    |    60 | Y     |
    ...
    15 rows in set
    ```

    (d) has 3 × 5 = 15 rows and 3 + 4 = 7 columns; only the first rows are shown here.

**Q6.** A magazine prints poems. `Length` is the number of lines. [4] *(M · 12.5–12.7)*

**POET**

```text
+--------+-------+------+
| PoetID | Poet  | Born |
+--------+-------+------+
|      1 | Heidi | 1980 |
|      2 | Frank | 1995 |
|      3 | Judy  | 2001 |
+--------+-------+------+
```

**POEM**

```text
+--------+--------+---------------+--------+
| PoemNo | PoetID | Poem          | Length |
+--------+--------+---------------+--------+
|      1 |      1 | Rain          |     16 |
|      2 |      3 | Kites         |     12 |
|      3 |      1 | The Old Clock |     24 |
|      4 |      2 | Dust          |      8 |
|      5 |      3 | Sunday        |     20 |
+--------+--------+---------------+--------+
```

(a) The poems of the poets who were born after 1990, with the name of the poet.

(b) The number of lines that each poet wrote in all.

(c) The poems with more than 15 lines, the longest first.

(d) The poets with more than one poem.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Poem, Poet FROM POET P, POEM M
    WHERE P.PoetID = M.PoetID
      AND Born > 1990;
    ```

    ```text
    +--------+-------+
    | Poem   | Poet  |
    +--------+-------+
    | Kites  | Judy  |
    | Dust   | Frank |
    | Sunday | Judy  |
    +--------+-------+
    3 rows in set
    ```

    **(b)**

    ```sql
    SELECT Poet, SUM(Length)
    FROM POET NATURAL JOIN POEM
    GROUP BY Poet;
    ```

    ```text
    +-------+-------------+
    | Poet  | SUM(Length) |
    +-------+-------------+
    | Heidi |          40 |
    | Judy  |          32 |
    | Frank |           8 |
    +-------+-------------+
    3 rows in set
    ```

    **(c)**

    ```sql
    SELECT Poem, Length FROM POEM
    WHERE Length > 15
    ORDER BY Length DESC;
    ```

    ```text
    +---------------+--------+
    | Poem          | Length |
    +---------------+--------+
    | The Old Clock |     24 |
    | Sunday        |     20 |
    | Rain          |     16 |
    +---------------+--------+
    3 rows in set
    ```

    **(d)**

    ```sql
    SELECT Poet FROM POET NATURAL JOIN POEM
    GROUP BY Poet
    HAVING COUNT(*) > 1;
    ```

    ```text
    +-------+
    | Poet  |
    +-------+
    | Heidi |
    | Judy  |
    +-------+
    2 rows in set
    ```

    The two aliases are P and M: both tables begin with P, so one of them needs another letter.

**Q7.** A food service and its riders. [4] *(E · 12.5–12.7)*

**RIDER**

```text
+-----+-------+-------+
| RID | RName | Bike  |
+-----+-------+-------+
|   1 | Bob   | Red   |
|   2 | Dave  | Blue  |
|   3 | Oscar | Black |
+-----+-------+-------+
```

**DELIVERY**

```text
+-----+------+-------+-----------+---------+
| DNo | RID  | Food  | Place     | Minutes |
+-----+------+-------+-----------+---------+
|   1 |    1 | Pizza | Park Road |      25 |
|   2 |    2 | Dosa  | Lake View |      18 |
|   3 |    1 | Momos | Lake View |      30 |
|   4 |    2 | Pizza | Hill Top  |      40 |
|   5 |    1 | Dosa  | Park Road |      15 |
+-----+------+-------+-----------+---------+
```

(a) Who delivered a pizza?

(b) The average minutes of each rider, the slower rider first.

(c) The number of deliveries to each place.

(d) The riders and the food of all deliveries to Lake View.

??? success "Answer"

    **(a)**

    ```sql
    SELECT RName FROM RIDER R, DELIVERY D
    WHERE R.RID = D.RID
      AND Food = 'Pizza';
    ```

    ```text
    +-------+
    | RName |
    +-------+
    | Bob   |
    | Dave  |
    +-------+
    2 rows in set
    ```

    **(b)**

    ```sql
    SELECT RName, AVG(Minutes)
    FROM RIDER NATURAL JOIN DELIVERY
    GROUP BY RName
    ORDER BY AVG(Minutes) DESC;
    ```

    ```text
    +-------+--------------+
    | RName | AVG(Minutes) |
    +-------+--------------+
    | Dave  |      29.0000 |
    | Bob   |      23.3333 |
    +-------+--------------+
    2 rows in set
    ```

    **(c)**

    ```sql
    SELECT Place, COUNT(*) FROM DELIVERY
    GROUP BY Place;
    ```

    ```text
    +-----------+----------+
    | Place     | COUNT(*) |
    +-----------+----------+
    | Park Road |        2 |
    | Lake View |        2 |
    | Hill Top  |        1 |
    +-----------+----------+
    3 rows in set
    ```

    **(d)**

    ```sql
    SELECT RName, Food FROM RIDER R, DELIVERY D
    WHERE R.RID = D.RID
      AND Place = 'Lake View';
    ```

    ```text
    +-------+-------+
    | RName | Food  |
    +-------+-------+
    | Dave  | Dosa  |
    | Bob   | Momos |
    +-------+-------+
    2 rows in set
    ```

    In (b) the slower rider has the larger average, so `DESC`. Oscar has not delivered anything.

**Q8.** A school plans which class uses which laboratory. `Room` in the second table is the number of the laboratory. [4] *(H · 12.5–12.7)*

**LAB**

```text
+-------+---------------+-------+
| LabNo | LabName       | Floor |
+-------+---------------+-------+
|     1 | Physics Lab   |     1 |
|     2 | Chemistry Lab |     1 |
|     3 | Computer Lab  |     2 |
+-------+---------------+-------+
```

**SLOT**

```text
+--------+------+-------+-----------+
| SlotNo | Room | Class | Subject   |
+--------+------+-------+-----------+
|      1 |    3 | 12A   | CS        |
|      2 |    1 | 11B   | Physics   |
|      3 |    3 | 11A   | CS        |
|      4 |    2 | 12A   | Chemistry |
+--------+------+-------+-----------+
```

(a) Every class with the name of the laboratory that it uses.

(b) The laboratories that class 12A uses.

(c) The number of slots of each laboratory, with its name.

(d) The classes that must go to floor 2.

??? success "Answer"

    **(a)**

    ```sql
    SELECT Class, LabName FROM LAB, SLOT
    WHERE LabNo = Room;
    ```

    ```text
    +-------+---------------+
    | Class | LabName       |
    +-------+---------------+
    | 12A   | Computer Lab  |
    | 11B   | Physics Lab   |
    | 11A   | Computer Lab  |
    | 12A   | Chemistry Lab |
    +-------+---------------+
    4 rows in set
    ```

    **(b)**

    ```sql
    SELECT LabName FROM LAB, SLOT
    WHERE LabNo = Room
      AND Class = '12A';
    ```

    ```text
    +---------------+
    | LabName       |
    +---------------+
    | Computer Lab  |
    | Chemistry Lab |
    +---------------+
    2 rows in set
    ```

    **(c)**

    ```sql
    SELECT LabName, COUNT(*) FROM LAB, SLOT
    WHERE LabNo = Room
    GROUP BY LabName;
    ```

    ```text
    +---------------+----------+
    | LabName       | COUNT(*) |
    +---------------+----------+
    | Computer Lab  |        2 |
    | Physics Lab   |        1 |
    | Chemistry Lab |        1 |
    +---------------+----------+
    3 rows in set
    ```

    **(d)**

    ```sql
    SELECT Class FROM LAB, SLOT
    WHERE LabNo = Room
      AND Floor = 2;
    ```

    ```text
    +-------+
    | Class |
    +-------+
    | 12A   |
    | 11A   |
    +-------+
    2 rows in set
    ```

    **The trap:** the common column has two names, `LabNo` and `Room`. A natural join would give the cartesian product. No dot is needed, because each name stands in one table only.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
