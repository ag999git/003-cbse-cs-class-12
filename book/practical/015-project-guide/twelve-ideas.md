# Twelve ideas for the project

*Chapter 15 · Section 15.3 · Each idea of Table 15.3 of the book, with the data to keep (its file or table, with a few rows), the menu, the first two steps of its plan, and the chapters it uses. Every table was made in MySQL 8.4 and every file checked by Python 3.12. Each idea has a page of its own with Steps 1 and 2 solved, run and drawn as a flowchart. Take an idea only as a start: change it for a real user you have met.*

| Idea | Kept in | Chapters |
|---|---|---|
| [Library returns](#1-library-returns) | a binary file | 3, 4, 6 |
| [Canteen orders](#2-canteen-orders) | a CSV file | 3, 6 |
| [Report cards](#3-report-cards) | MySQL | 11, 12, 13 |
| [Clinic appointments](#4-clinic-appointments) | MySQL | 11, 13 |
| [Stock and reorder list](#5-stock-and-reorder-list) | a binary file | 3, 6 |
| [Quiz with a leaderboard](#6-quiz-with-a-leaderboard) | a text file and a CSV file | 4, 5, 6 |
| [Bus pass register](#7-bus-pass-register) | MySQL | 11, 13 |
| [Expense tracker](#8-expense-tracker) | a CSV file | 3, 6 |
| [Gym members](#9-gym-members) | a binary file | 3, 6 |
| [Room booking](#10-room-booking) | MySQL | 12, 13 |
| [Undo for notes](#11-undo-for-notes) | a text file | 5, 7 |
| [Electricity bills](#12-electricity-bills) | a CSV file | 3, 6 |

## 1. Library returns

*For the school library. Chapters 3, 4, 6.*

**The data.** Each record is `[book number, title, issued to]`; `""` when the book is in.

`Library.dat` holds, one `pickle.dump()` for each:

```python
[101, 'Python Basics', '']
[102, 'The Night Train', 'Meher']
[103, 'Small Wonders', '']
```

**The menu.** 1 Add a book · 2 Issue · 3 Return (with the days late) · 4 Books that are in · 5 Exit.

**Step 1.** Write `add_book()` and `show_all()`, and test them with three books.

**Step 2.** Write `issue()`: read every record into a list, change the one whose number matches, and write the list back with `"wb"` (Chapter 6, section 6.5).

**Make it yours.** The fine for each day late, kept as one constant at the top, so that the librarian can change it.

**Steps 1 and 2, solved and run:** [Library returns: a start](ideas/01-library-returns.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 2. Canteen orders

*For the school canteen. Chapters 3, 6.*

**The data.** A header row, then one row for each item of an order.

`Canteen.csv`:

```text
Time,Item,Qty,Price
10:05,Samosa,2,15
10:07,Tea,1,10
10:12,Samosa,3,15
```

**The menu.** 1 Add an order · 2 Total of each item · 3 Total of the day · 4 Exit.

**Step 1.** Write `add_order()`, which adds rows in mode `"a"` with `newline=""`, and read the file back to see them.

**Step 2.** Write `item_totals()`, which adds up the amount of each item in a dictionary, as section 6.7 counts.

**Make it yours.** The item sold most, and the busiest half hour.

**Steps 1 and 2, solved and run:** [Canteen orders: a start](ideas/02-canteen-orders.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 3. Report cards

*For a class teacher. Chapters 11, 12, 13.*

**The data.** One row for each student, a column for each subject.

```sql
CREATE TABLE MARKS (Roll INT PRIMARY KEY, Name VARCHAR(15) NOT NULL,
  Stream VARCHAR(10), English INT, Maths INT, CS INT);
INSERT INTO MARKS VALUES (1, 'Aarav', 'Science', 82, 91, 95),
  (2, 'Diya', 'Commerce', 88, 76, 84),
  (3, 'Kabir', 'Science', 70, 64, 72);
```

`SELECT * FROM MARKS;`

```text
+------+-------+----------+---------+-------+------+
| Roll | Name  | Stream   | English | Maths | CS   |
+------+-------+----------+---------+-------+------+
|    1 | Aarav | Science  |      82 |    91 |   95 |
|    2 | Diya  | Commerce |      88 |    76 |   84 |
|    3 | Kabir | Science  |      70 |    64 |   72 |
+------+-------+----------+---------+-------+------+
```

**The menu.** 1 Add a student · 2 Report card of a roll number · 3 Average of each stream · 4 Exit.

**Step 1.** Make the table and insert three students in MySQL; write the `SELECT` of the report card and try it there.

**Step 2.** Write `report_card()` in Python: `%s` for the roll number, `fetchone()`, the total and the grade worked out in Python (Chapter 13).

**Make it yours.** The rank of each student in the class, by `ORDER BY` the total.

**Steps 1 and 2, solved and run:** [Report cards: a start](ideas/03-report-cards.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 4. Clinic appointments

*For a doctor's clinic. Chapters 11, 13.*

**The data.** One row for each appointment: the date and the time slot.

```sql
CREATE TABLE APPOINTMENT (ApptNo INT PRIMARY KEY,
  Patient VARCHAR(15) NOT NULL, Phone CHAR(10),
  ADate DATE, Slot CHAR(5));
INSERT INTO APPOINTMENT VALUES
  (1, 'Kiran', '9000000301', '2027-01-04', '10:00'),
  (2, 'Lata', '9000000302', '2027-01-04', '10:15');
```

`SELECT * FROM APPOINTMENT;`

```text
+--------+---------+------------+------------+-------+
| ApptNo | Patient | Phone      | ADate      | Slot  |
+--------+---------+------------+------------+-------+
|      1 | Kiran   | 9000000301 | 2027-01-04 | 10:00 |
|      2 | Lata    | 9000000302 | 2027-01-04 | 10:15 |
+--------+---------+------------+------------+-------+
```

**The menu.** 1 Book · 2 Cancel · 3 The list of one day · 4 Exit.

**Step 1.** Make the table; write `day_list()`, a `SELECT ... WHERE ADate = %s ORDER BY Slot`, and test it.

**Step 2.** Write `book()`: before the `INSERT`, a `SELECT` of the same date and slot, so that a slot is never given twice; then `commit()`.

**Make it yours.** A message when a day is full, and the first free slot.

**Steps 1 and 2, solved and run:** [Clinic appointments: a start](ideas/04-clinic-appointments.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 5. Stock and reorder list

*For a small shop. Chapters 3, 6.*

**The data.** Each record is `[code, name, in stock, reorder level]`.

`Stock.dat` holds, one `pickle.dump()` for each:

```python
['K101', 'Kurta', 12, 5]
['J204', 'Jeans', 3, 4]
['C330', 'Cap', 0, 6]
```

**The menu.** 1 Add an item · 2 A sale (the stock goes down) · 3 The reorder list · 4 Exit.

**Step 1.** Write `add_item()` and `show_all()`; test them with three items.

**Step 2.** Write `sale()`: find the item, refuse a sale of more than is in stock, and write the list back with `"wb"`.

**Make it yours.** A purchase that raises the stock, and the value of the stock.

**Steps 1 and 2, solved and run:** [Stock and reorder list: a start](ideas/05-stock-and-reorder-list.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 6. Quiz with a leaderboard

*For a class quiz. Chapters 4, 5, 6.*

**The data.** Each line: the question, three choices and the answer, separated by `|`; the scores in `Scores.csv` (Name, Score).

`Questions.txt`:

```text
Which file mode adds at the end?|r|w|a|a
What does pop() take?|the first|the top|every one|the top
```

**The menu.** 1 Play · 2 The top five · 3 Exit.

**Step 1.** Write `questions()`, which reads `Questions.txt` and splits each line at `|` into a list; print them to check.

**Step 2.** Write `play()`: ask each question, count the right answers, and add `[name, score]` to `Scores.csv`.

**Make it yours.** A time limit for each answer, and the questions in a random order (`random.shuffle()`).

**Steps 1 and 2, solved and run:** [Quiz with a leaderboard: a start](ideas/06-quiz-with-a-leaderboard.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 7. Bus pass register

*For a bus depot. Chapters 11, 13.*

**The data.** One row for each pass.

```sql
CREATE TABLE BUSPASS (PassNo CHAR(5) PRIMARY KEY,
  Name VARCHAR(15) NOT NULL, RouteNo INT, Kind VARCHAR(8),
  ValidTill DATE);
INSERT INTO BUSPASS VALUES
  ('BP101', 'Anya', 14, 'Student', '2027-03-31'),
  ('BP102', 'Dev', 21, 'General', '2026-12-31');
```

`SELECT * FROM BUSPASS;`

```text
+--------+------+---------+---------+------------+
| PassNo | Name | RouteNo | Kind    | ValidTill  |
+--------+------+---------+---------+------------+
| BP101  | Anya |      14 | Student | 2027-03-31 |
| BP102  | Dev  |      21 | General | 2026-12-31 |
+--------+------+---------+---------+------------+
```

**The menu.** 1 Issue · 2 Renew · 3 Passes that have run out · 4 Exit.

**Step 1.** Make the table; write `issue()`, an `INSERT` with `%s` and `commit()`, and look at the table in MySQL.

**Step 2.** Write `run_out()`: `SELECT ... WHERE ValidTill < %s`, with today's date typed, and `fetchall()`.

**Make it yours.** The passes of a route, and the amount of each kind.

**Steps 1 and 2, solved and run:** [Bus pass register: a start](ideas/07-bus-pass-register.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 8. Expense tracker

*For a family, or a student. Chapters 3, 6.*

**The data.** A header row, then one row for each expense; the date as YYYY-MM-DD.

`Expenses.csv`:

```text
Date,Category,Amount,Note
2026-11-02,Food,240,Lunch
2026-11-05,Travel,60,Bus
2026-12-01,Food,180,Dinner
```

**The menu.** 1 Add an expense · 2 Total of each category · 3 Total of each month · 4 Exit.

**Step 1.** Write `add_expense()`, which checks that the amount is a number (Chapter 4) and adds the row.

**Step 2.** Write `month_totals()`: the month is `row[0][:7]`, such as `2026-11`, the key of a dictionary.

**Make it yours.** A monthly limit for each category, and a warning when it is passed.

**Steps 1 and 2, solved and run:** [Expense tracker: a start](ideas/08-expense-tracker.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 9. Gym members

*For a gym. Chapters 3, 6.*

**The data.** Each record is `[id, name, plan, paid till]`; the month as YYYY-MM.

`Members.dat` holds, one `pickle.dump()` for each:

```python
[1, 'Riya', 'Monthly', '2026-12']
[2, 'Arjun', 'Yearly', '2027-10']
[3, 'Neha', 'Monthly', '2026-11']
```

**The menu.** 1 Add a member · 2 Pay a fee · 3 Members whose fee is due · 4 Exit.

**Step 1.** Write `add_member()` and `show_all()`; test them with three members.

**Step 2.** Write `due(month)`: the members whose "paid till" comes before the month typed. Strings of the form YYYY-MM compare in the order of the months, so `"2026-11" < "2026-12"` is `True`.

**Make it yours.** The fee of each plan, and the amount the gym should collect this month.

**Steps 1 and 2, solved and run:** [Gym members: a start](ideas/09-gym-members.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 10. Room booking

*For a guest house. Chapters 12, 13.*

**The data.** Two tables: the rooms, and the bookings of a room for a date.

```sql
CREATE TABLE ROOM (RoomNo INT PRIMARY KEY, Kind VARCHAR(8), Rate INT);
CREATE TABLE BOOKING (BookingNo INT PRIMARY KEY, RoomNo INT,
  Guest VARCHAR(15), BDate DATE,
  FOREIGN KEY (RoomNo) REFERENCES ROOM(RoomNo));
INSERT INTO ROOM VALUES (101, 'Single', 1800),
  (102, 'Double', 2600), (103, 'Double', 2600);
INSERT INTO BOOKING VALUES (1, 102, 'Farah', '2027-01-15');
```

`SELECT * FROM ROOM;`

```text
+--------+--------+------+
| RoomNo | Kind   | Rate |
+--------+--------+------+
|    101 | Single | 1800 |
|    102 | Double | 2600 |
|    103 | Double | 2600 |
+--------+--------+------+
```

`SELECT * FROM BOOKING;`

```text
+-----------+--------+-------+------------+
| BookingNo | RoomNo | Guest | BDate      |
+-----------+--------+-------+------------+
|         1 |    102 | Farah | 2027-01-15 |
+-----------+--------+-------+------------+
```

**The menu.** 1 Book a room · 2 The free rooms of a day · 3 The bookings of a guest · 4 Exit.

**Step 1.** Make both tables; write the join that shows the booked rooms of a day with their guests, and try it in MySQL.

**Step 2.** Write `free_rooms(day)`: read all the rooms, then the booked ones of that day by the join, and print the rooms that are not booked.

**Make it yours.** The bill of a stay: the rate times the number of nights.

**Steps 1 and 2, solved and run:** [Room booking: a start](ideas/10-room-booking.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 11. Undo for notes

*For anyone who keeps notes. Chapters 5, 7.*

**The data.** One note a line; while the program runs, a stack of the notes as they were before each change.

`Notes.txt`:

```text
Buy a kurta for Diwali
Return the library book
```

**The menu.** 1 Add a note · 2 Delete a note · 3 Undo · 4 Show · 5 Exit.

**Step 1.** Write `load()` and `save()`: read the lines of `Notes.txt` into a list, and write the list back with `"w"`.

**Step 2.** Before each change, push a copy of the list (`notes[:]`) on the stack; Undo pops it and saves it (Chapter 7).

**Make it yours.** Redo, with a second stack.

**Steps 1 and 2, solved and run:** [Undo for notes: a start](ideas/11-undo-for-notes.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

## 12. Electricity bills

*For a housing society. Chapters 3, 6.*

**The data.** A header row, then the two meter readings of each house.

`Readings.csv`:

```text
House,Previous,Current
A-101,4210,4385
A-102,3120,3190
B-201,5600,5880
```

**The menu.** 1 Add a reading · 2 The bill of a house · 3 Bills of all houses · 4 Exit.

**Step 1.** Write `units(row)` (current − previous) and `bill(u)` by slab, and test `bill()` with 50, 100, 150 and 250 units before anything else.

**Step 2.** Write `all_bills()`, which reads the file and prints each house, its units and its bill.

**Make it yours.** The slabs in a list at the top, so that new rates are one change.

**Steps 1 and 2, solved and run:** [Electricity bills: a start](ideas/12-electricity-bills.md), with the program, its data, a run, the flowchart of Step 2 and a test table to fill in.

---

*The rates, fees and fines in these ideas are only examples. A project is your own work: plan the rest of the steps yourself (section 15.1).*
