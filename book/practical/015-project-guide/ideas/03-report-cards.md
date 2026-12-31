# Idea 3: Report cards, a start

*Chapter 15 · Section 15.3 · Idea 3 of Table 15.3 (for a class teacher; Chapters 11, 12, 13). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#3-report-cards) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12 and MySQL 8.4.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [report_cards_start.py](../../../assets/project/ideas/03-report-cards/report_cards_start.py){ download="report_cards_start.py" }, [school.sql](../../../assets/project/ideas/03-report-cards/school.sql){ download="school.sql" }. Run `school.sql` in MySQL first (`SOURCE school.sql;` at the `mysql>` prompt, or paste it), and put your own password in place of `your_password` in the program.

## Step 1

Step 1 is in MySQL: run `school.sql` (it makes the database `school`, the table and its three rows), then try the `SELECT` of one report card at the `mysql>` prompt before any Python is written.

```sql
SELECT Name, English, Maths, CS,
  English + Maths + CS AS Total
FROM MARKS WHERE Roll = 1;
```

```text
+-------+---------+-------+------+-------+
| Name  | English | Maths | CS   | Total |
+-------+---------+-------+------+-------+
| Aarav |      82 |    91 |   95 |   268 |
+-------+---------+-------+------+-------+
```

## Step 2

`report_card()` sends the same `SELECT` from Python with `%s` for the roll number, takes the row with `fetchone()` (`None` when there is none), and works out the total, the percentage and the grade in Python.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
# Report cards: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# The table MARKS of the database school: run school.sql in MySQL
# first. One row for each student, a column for each subject.
import mysql.connector

# ---- Step 1 is in MySQL: the table, and the SELECT of a card
# ---- Step 2: the report card of one roll number
def report_card():
    """The total, the percentage and the grade of a student."""
    roll = input("Roll number: ")
    cur = con.cursor()
    cur.execute("SELECT Name, English, Maths, CS FROM MARKS"
                " WHERE Roll = %s", (roll,))
    row = cur.fetchone()                # None: no such roll number
    if row is None:
        print("No such roll number")
    else:
        total = row[1] + row[2] + row[3]
        percent = round(total / 3, 1)
        if percent >= 90:               # grades: an example only
            grade = "A"
        elif percent >= 75:
            grade = "B"
        elif percent >= 60:
            grade = "C"
        else:
            grade = "D"
        print(row[0], "Total:", total, "Per cent:", percent,
              "Grade:", grade)

con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="school")
# ---- the menu: choices 1 and 3 are yours to write
while True:
    print("1 Add a student  2 Report card  3 Averages  4 Exit")
    choice = input("Choice: ")
    if choice == "2":
        report_card()
    elif choice in ("1", "3"):
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 1 to 4")
con.close()
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Add a student  2 Report card  3 Averages  4 Exit
Choice: 2
Roll number: 1
Aarav Total: 268 Per cent: 89.3 Grade: B
1 Add a student  2 Report card  3 Averages  4 Exit
Choice: 2
Roll number: 9
No such roll number
1 Add a student  2 Report card  3 Averages  4 Exit
Choice: 3
Not written yet: this part is yours
1 Add a student  2 Report card  3 Averages  4 Exit
Choice: 4
```

After the run, `SELECT * FROM MARKS;` gives:

```text
+------+-------+----------+---------+-------+------+
| Roll | Name  | Stream   | English | Maths | CS   |
+------+-------+----------+---------+-------+------+
|    1 | Aarav | Science  |      82 |    91 |   95 |
|    2 | Diya  | Commerce |      88 |    76 |   84 |
|    3 | Kabir | Science  |      70 |    64 |   72 |
+------+-------+----------+---------+-------+------+
```

## The flowchart of `report_card()`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `report_card()` prints and leaves the same tables. The orange path is the first test.

![Flowchart of report_card()](../../../assets/images/ch15/c15-idea-03.png){ width="560" }

## The test table

Rows 1 to 4 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Roll 1 | `2 · 1 · 4` | Aarav, 268, 89.3, B | |
| 2 | Roll 3 | `2 · 3 · 4` | Kabir, 206, 68.7, C | |
| 3 | Roll 9 | `2 · 9 · 4` | `No such roll number` | |
| 4 | Choice `1` | `1 · 4` | `Not written yet`: your Step 3 | |
| 5 | *Your Step 3* | | | |
| 6 | *Your Step 3* | | | |
| 7 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Add a student · 2 Report card of a roll number · 3 Average of each stream · 4 Exit. Not written yet: *1 Add a student* and *3 Average of each stream*.

**Make it yours.** The rank of each student in the class, by `ORDER BY` the total.

Then write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
