# Online for 12.6: the natural join

*Chapter 12 · section 12.6. Twelve pairs of tables. Does a natural join find the right pairs?*

![The matching pairs as an equi-join and as a natural join](../../assets/images/ch12/c12-joins-v1.png){ width="680" }

*Figure 12.4 of the book, larger: the same rows, but the natural join shows CustID once.*

## Practice: twelve pairs of tables

Only the names of the columns are given. The first column of each table is its primary key, if nothing else is said. Answer two questions:

1. Does `NATURAL JOIN` put the right rows together?
2. How many columns has the result of `SELECT *`?

**1.** `HOTEL(HotelID, HName, City)` and `ROOM(RoomNo, HotelID, Rent)`

??? success "Answer"

    **Yes.** The common column is `HotelID`.

    **Columns:** 3 + 3 − 1 = **5**.

**2.** `AUTHOR(AuthorID, AName)` and `NOVEL(NovelNo, NTitle, WrittenBy)`

??? success "Answer"

    **No.** The author's number has **two names**: `AuthorID` and `WrittenBy`. Use an equi-join: `WHERE AuthorID = WrittenBy`.

    **Columns:** 2 + 3 = **5**, because MySQL gives the cartesian product, without any error.

**3.** `TEAM(TeamID, TName, Coach)` and `PLAYER(PlayerNo, PName, TeamID, Goals)`

??? success "Answer"

    **Yes.** The common column is `TeamID`.

    **Columns:** 3 + 4 − 1 = **6**.

**4.** `FLIGHT(FlightNo, Start, Goal)` and `TICKET(TicketNo, FlightNo, Passenger, Fare)`

??? success "Answer"

    **Yes.** The common column is `FlightNo`.

    **Columns:** 3 + 4 − 1 = **6**.

**5.** `PLANT(PlantID, PName)` and `TOOL(ToolNo, TName, Price)`

??? success "Answer"

    **No.** There is **no common column** at all. The two tables have nothing to do with each other.

    **Columns:** 2 + 3 = **5**, because MySQL gives the cartesian product, without any error.

**6.** `EXAM(RollNo, Subject, Marks)`, key: RollNo and Subject together and `SEAT(RollNo, Subject, Room)`, key: RollNo and Subject together

??? success "Answer"

    **Yes.** **Two** columns are common, and both must be equal. That is right here: the seat of one student in one subject. Both columns are shown once.

    **Columns:** 3 + 3 − 2 = **4**.

**7.** `CAR(RegNo, Model, OwnerID)` and `OWNER(OwnerID, OName, Phone)`

??? success "Answer"

    **Yes.** The common column is `OwnerID`. It need not be the first column.

    **Columns:** 3 + 3 − 1 = **5**.

**8.** `DEPT(DeptNo, DName)` and `WORKER(WorkerNo, WName, Dept, Pay)`

??? success "Answer"

    **No.** `DeptNo` and `Dept` mean the same, but the **names differ**. MySQL compares names, not meanings.

    **Columns:** 2 + 4 = **6**, because MySQL gives the cartesian product, without any error.

**9.** `SONG(SongID, STitle, Singer)` and `PLAYLIST(EntryNo, SongID)`

??? success "Answer"

    **Yes.** The common column is `SongID`.

    **Columns:** 3 + 2 − 1 = **4**.

**10.** `SCHOOL(Code, SName)` and `PUPIL(AdmNo, PName, SchoolCode)`

??? success "Answer"

    **No.** The school's code is called `Code` in one table and `SchoolCode` in the other: **two names**. Use an equi-join: `WHERE Code = SchoolCode`.

    **Columns:** 2 + 3 = **5**, because MySQL gives the cartesian product, without any error.

**11.** `PATIENT(PID, PName, Age, City)` and `TEST(TestNo, PID, Kind, Result, TDate)`

??? success "Answer"

    **Yes.** The common column is `PID`.

    **Columns:** 4 + 5 − 1 = **8**.

**12.** `PRODUCT(PCode, PName, Category, Size, Price)` and `ORDERS(OrderNo, CustID, PCode, Qty, ODate)`

??? success "Answer"

    **Yes.** The store's own tables, with `PCode` in common.

    **Columns:** 5 + 5 − 1 = **9**.

## The trap once more

`CUSTOMER` and `PRODUCT` have no column in common. Look at the number of rows:

```sql
SELECT COUNT(*) FROM CUSTOMER NATURAL JOIN PRODUCT;
```

```text
+----------+
| COUNT(*) |
+----------+
|       30 |
+----------+
1 row in set
```

5 × 6 = 30: every customer beside every product. **No error warns you.** So find the common column before you write `NATURAL JOIN`.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
