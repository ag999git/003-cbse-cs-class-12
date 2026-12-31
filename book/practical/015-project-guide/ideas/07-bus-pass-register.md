# Idea 7: Bus pass register, a start

*Chapter 15 · Section 15.3 · Idea 7 of Table 15.3 (for a bus depot; Chapters 11, 13). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#7-bus-pass-register) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12 and MySQL 8.4.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [bus_pass_register_start.py](../../../assets/project/ideas/07-bus-pass-register/bus_pass_register_start.py){ download="bus_pass_register_start.py" }, [depot.sql](../../../assets/project/ideas/07-bus-pass-register/depot.sql){ download="depot.sql" }. Run `depot.sql` in MySQL first (`SOURCE depot.sql;` at the `mysql>` prompt, or paste it), and put your own password in place of `your_password` in the program.

## Step 1

`issue()` sends an `INSERT` with `%s` and `commit()`s it. A pass number already in the table, or a date MySQL cannot read, is refused by MySQL itself: the `except` prints its reason.

## Step 2

`run_out()` is one `SELECT ... WHERE ValidTill < %s`: MySQL compares the dates, and `fetchall()` gives every pass that has run out.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
# Bus pass register: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# The table BUSPASS of the database depot: run depot.sql in
# MySQL first. One row for each pass.
import mysql.connector

# ---- Step 1: issue a pass
def issue():
    """Add a pass to the table; MySQL refuses a number taken."""
    pass_no = input("Pass no (such as BP103): ").upper()
    name = input("Name: ")
    route = input("Route no: ")
    kind = input("Student or General: ").title()
    till = input("Valid till (YYYY-MM-DD): ")
    cur = con.cursor()
    try:
        cur.execute("INSERT INTO BUSPASS VALUES"
                    " (%s, %s, %s, %s, %s)",
                    (pass_no, name, route, kind, till))
        con.commit()                    # keep the new row
        print("Issued", pass_no)
    except mysql.connector.Error as e:  # a number taken, a bad date
        print("Not issued:", e.msg)

# ---- Step 2: the passes that have run out
def run_out():
    """The passes valid only till a day before the date typed."""
    day = input("Today's date (YYYY-MM-DD): ")
    cur = con.cursor()
    cur.execute("SELECT PassNo, Name, ValidTill FROM BUSPASS"
                " WHERE ValidTill < %s ORDER BY ValidTill", (day,))
    rows = cur.fetchall()
    print(len(rows), "passes have run out")
    for row in rows:
        print(row[0], row[1], row[2])

con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="depot")
# ---- the menu: choice 2 is yours to write
while True:
    print("1 Issue  2 Renew  3 Passes run out  4 Exit")
    choice = input("Choice: ")
    if choice == "1":
        issue()
    elif choice == "3":
        run_out()
    elif choice == "2":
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
1 Issue  2 Renew  3 Passes run out  4 Exit
Choice: 1
Pass no (such as BP103): bp103
Name: Zoya
Route no: 14
Student or General: student
Valid till (YYYY-MM-DD): 2026-12-15
Issued BP103
1 Issue  2 Renew  3 Passes run out  4 Exit
Choice: 3
Today's date (YYYY-MM-DD): 2027-01-04
2 passes have run out
BP103 Zoya 2026-12-15
BP102 Dev 2026-12-31
1 Issue  2 Renew  3 Passes run out  4 Exit
Choice: 4
```

After the run, `SELECT * FROM BUSPASS;` gives:

```text
+--------+------+---------+---------+------------+
| PassNo | Name | RouteNo | Kind    | ValidTill  |
+--------+------+---------+---------+------------+
| BP101  | Anya |      14 | Student | 2027-03-31 |
| BP102  | Dev  |      21 | General | 2026-12-31 |
| BP103  | Zoya |      14 | Student | 2026-12-15 |
+--------+------+---------+---------+------------+
```

## The flowchart of `run_out()`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `run_out()` prints and leaves the same tables. The orange path is the first test.

![Flowchart of run_out()](../../../assets/images/ch15/c15-idea-07.png){ width="420" }

## The test table

Rows 1 to 5 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Issue BP103 | `1 · BP103 · Zoya · 14 · Student · 2027-06-30 · 4` | `Issued BP103`; a third row | |
| 2 | Issue BP101 again | `1 · BP101 · Zoya · 14 · Student · 2027-06-30 · 4` | `Not issued:` and MySQL's reason | |
| 3 | Run out by 2027-01-04 | `3 · 2027-01-04 · 4` | BP102 of Dev | |
| 4 | Run out by 2026-12-01 | `3 · 2026-12-01 · 4` | `0 passes` | |
| 5 | Choice `2` | `2 · 4` | `Not written yet`: your Step 3 | |
| 6 | *Your Step 3* | | | |
| 7 | *Your Step 3* | | | |
| 8 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Issue · 2 Renew · 3 Passes that have run out · 4 Exit. Not written yet: *2 Renew*.

**Make it yours.** The passes of a route, and the amount of each kind.

Then write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
