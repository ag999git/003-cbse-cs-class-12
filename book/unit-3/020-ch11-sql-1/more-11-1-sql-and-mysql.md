# Online for 11.1: SQL and MySQL

*Chapter 11 · section 11.1. You learn SQL by typing it. So the first thing on this page is a place to type; the second is a practice on the two families of commands.*

**No MySQL yet?** Go to [Where will I type SQL?](../../get-started/where-will-i-type-sql.md) first: it takes you to the right page for your computer.

## Do it yourself: MySQL on your computer

| Step | Page | Time |
|:-:|---|---|
| 1 | [Install MySQL, screen by screen](../../get-started/install-mysql.md) | about 30 minutes |
| 2 | [MySQL: the first ten minutes](../../get-started/mysql-first-ten-minutes.md) | 10 minutes |
| 3 | [MySQL: when things go wrong](../../get-started/mysql-when-things-go-wrong.md) | only when you need it |

**The store's three tables in one file:** [store.sql](../../assets/sql/store.sql){ download="store.sql" }. Put it into the folder `C:\sql` and type at the `mysql>` prompt:

```text
source C:/sql/store.sql
```

You can use this line again at any time: it makes the three tables new, exactly as the book prints them.

![The client and the MySQL server on one laptop, and in a real store](../../assets/images/ch11/c11-server-v1.png){ width="680" }

*Figure 11.1 of the book, larger: the window in which you type is the client; the server works behind it.*

## Practice: DDL or DML

![The map of the SQL commands](../../assets/images/ch11/c11-map-v1.png){ width="680" }

*Figure 11.2 of the book, larger. Use it for the twenty tasks: the left half is DDL, the right half DML.*

Twenty tasks of people who look after the store, a school or a library. For each, ask one question: does it change the **design** of a table, or does it work with the **data** in it? Say DDL or DML, and name the command.

**1.** A new customer, Frank, opens an account.

??? success "Answer"

    **DML**, `INSERT`. A row is added. The columns stay as they are.

**2.** The store wants to keep the date of birth of every customer from now on.

??? success "Answer"

    **DDL**, `ALTER`. The table gets a new **column**.

**3.** Carol has moved from Pune to Delhi.

??? success "Answer"

    **DML**, `UPDATE`. One value in one row changes.

**4.** The manager wants to see all orders of November.

??? success "Answer"

    **DML**, `SELECT`. The data are read. In your syllabus `SELECT` belongs to DML.

**5.** A table for the complaints of customers is needed; there is none yet.

??? success "Answer"

    **DDL**, `CREATE`. A new design is made. It has no rows yet.

**6.** Order 5004 was cancelled and must go.

??? success "Answer"

    **DML**, `DELETE`. A row is removed.

**7.** The table of last year's coupons is no longer needed at all.

??? success "Answer"

    **DDL**, `DROP`. The whole table goes, its design too.

**8.** All coupons of last year are to be removed, but the empty table is kept for the new ones.

??? success "Answer"

    **DML**, `DELETE`. Only the rows go. Compare this with the task before it.

**9.** Names of up to 40 letters must fit into the column `Name`.

??? success "Answer"

    **DDL**, `ALTER`. The type of the column changes: `MODIFY`, inside `ALTER TABLE`.

**10.** Every jacket becomes ₹200 cheaper.

??? success "Answer"

    **DML**, `UPDATE`. Values change, perhaps in many rows. How many does not matter.

**11.** A school no longer wants to store the religion of its students.

??? success "Answer"

    **DDL**, `ALTER`. A column is removed: `ALTER TABLE … DROP …`.

**12.** Twenty students of the new class are entered.

??? success "Answer"

    **DML**, `INSERT`. Twenty rows are added.

**13.** A library was made without a key. `BookNo` shall be the primary key.

??? success "Answer"

    **DDL**, `ALTER`. A constraint is a part of the design: `ADD PRIMARY KEY`.

**14.** Which books cost more than ₹500?

??? success "Answer"

    **DML**, `SELECT`. A question to the data.

**15.** A new, empty database for the school's sports day.

??? success "Answer"

    **DDL**, `CREATE`. `CREATE DATABASE` makes a place for tables; there are no data yet.

**16.** Bob's phone number was typed wrongly.

??? success "Answer"

    **DML**, `UPDATE`. A value is corrected.

**17.** The practice database of the last lesson is to go, with everything in it.

??? success "Answer"

    **DDL**, `DROP`. `DROP DATABASE`: tables, designs and rows, all at once.

**18.** The fine for every late book is set to 0.

??? success "Answer"

    **DML**, `UPDATE`. The value becomes 0. The column `Fine` is still there.

**19.** The column `Fine` itself is no longer wanted.

??? success "Answer"

    **DDL**, `ALTER`. Now the column goes. Compare this with the task before it.

**20.** All members who have left the library are taken out of the table.

??? success "Answer"

    **DML**, `DELETE`. Rows are removed, and the cardinality falls.

**Your score.** 18 or more: go on. Fewer: read the two families in the book again, and look at the pairs 7 and 8, 18 and 19. In each pair almost the same words are used, but one changes the data and the other the design.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
