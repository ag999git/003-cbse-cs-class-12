# Chapter 11: SQL 1: multiple-choice questions (15)

*Chapter 11 · Questions (online). One mark each. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** Which pair has one DDL command and one DML command? (a) `CREATE`, `DROP` (b) `INSERT`, `DELETE` (c) `ALTER`, `UPDATE` (d) `SELECT`, `UPDATE` *(E · 11.1)*

??? success "Answer"

    (c). *Why:* `ALTER` changes the design (DDL), `UPDATE` changes the data (DML). In (a) both are DDL; in (b) and (d) both are DML.

**Q2.** A column shall hold prices such as 249.50. Which data type fits? (a) `INT` (b) `FLOAT` (c) `DATE` (d) `CHAR(6)` *(E · 11.2)*

??? success "Answer"

    (b). *Why:* the price has a decimal point. `INT` keeps only whole numbers, and with `CHAR` the price would be a text.

**Q3.** Which command shows the names of all the databases? (a) `SHOW DATABASE;` (b) `LIST DATABASES;` (c) `DESCRIBE DATABASES;` (d) `SHOW DATABASES;` *(E · 11.3)*

??? success "Answer"

    (d). *Why:* the word is in the plural, with S, because you ask for all of them.

**Q4.** One row of a table is deleted. What stays the same? (a) the cardinality (b) the number of rows (c) the degree (d) the number of records *(E · 11.11 · Based on: CBSE sample paper 2026–27)*

??? success "Answer"

    (c). *Why:* the degree is the number of columns. The other three are names for the same number, and it becomes one less.

**Q5.** Which condition finds the products whose names **end** with Bag? (a) `PName LIKE 'Bag%'` (b) `PName LIKE '%Bag'` (c) `PName = '%Bag'` (d) `PName LIKE '_Bag'` *(E · 11.8 · Based on: CBSE sample paper 2024–25)*

??? success "Answer"

    (b). *Why:* anything may stand before Bag, and nothing after it. (d) allows exactly one character before Bag.

**Q6.** Which query shows every city of `CUSTOMER` only once? (a) `SELECT UNIQUE City FROM CUSTOMER;` (b) `SELECT City DISTINCT FROM CUSTOMER;` (c) `SELECT DISTINCT City FROM CUSTOMER;` (d) `SELECT City FROM DISTINCT CUSTOMER;` *(E · 11.6)*

??? success "Answer"

    (c). *Why:* `DISTINCT` stands directly after `SELECT`. `UNIQUE` is a constraint for a column, not a part of a query.

**Q7.** What stands directly after the word `UPDATE`? (a) `TABLE` (b) the name of the table (c) `SET` (d) the name of the column *(E · 11.11)*

??? success "Answer"

    (b). *Why:* `UPDATE PRODUCT SET …`. The word `TABLE` belongs to `CREATE`, `ALTER` and `DROP`.

**Q8.** Which condition finds the customers who **have** given an e-mail address? (a) `Email <> NULL` (b) `Email = NOT NULL` (c) `Email IS NOT NULL` (d) `NOT Email = NULL` *(E · 11.9)*

??? success "Answer"

    (c). *Why:* NULL is tested only with `IS NULL` and `IS NOT NULL`. A comparison with NULL is never true.

**Q9.** The column `Price` has the values 100, NULL, 300, 0 and 200 in five rows. How many rows does `WHERE Price < 250` find? (a) 2 (b) 3 (c) 4 (d) 5 *(M · 11.9)*

??? success "Answer"

    (b). *Why:* the rows with 100, 0 and 200. Zero is a value and counts; NULL is not a value, so its comparison is not true.

**Q10.** Which command takes the primary key away from the table `ROOM`, and keeps the column? (a) `DELETE PRIMARY KEY FROM ROOM;` (b) `DROP PRIMARY KEY ROOM;` (c) `ALTER TABLE ROOM DROP PRIMARY KEY;` (d) `UPDATE ROOM DROP PRIMARY KEY;` *(M · 11.4 · Based on: CBSE sample paper 2024–25)*

??? success "Answer"

    (c). *Why:* a key belongs to the design, so the command begins with `ALTER TABLE`. The column and its values stay.

**Q11.** Which name fits the pattern `'__a%'` (two underscores, a, percent)? (a) Carol (b) Dave (c) Judy (d) Grace *(M · 11.8)*

??? success "Answer"

    (d). *Why:* the third letter must be a: G-r-**a**-c-e. In Carol and Dave the a is the second letter.

**Q12.** Slim Jeans cost ₹1499. What does `SELECT Price % 100 FROM PRODUCT WHERE PName = 'Slim Jeans';` show? (a) 14 (b) 14.99 (c) 99 (d) 1499 *(M · 11.6)*

??? success "Answer"

    (c). *Why:* `%` in a calculation gives the remainder: 1499 = 14 × 100 + 99. It is a wildcard only inside a pattern.

**Q13.** `WHERE NOT (Qty > 10)` finds the same rows as (a) `Qty < 10` (b) `Qty <= 10` (c) `Qty = 10` (d) `Qty >= 10` *(M · 11.7)*

??? success "Answer"

    (b). *Why:* not more than 10 means 10 or less. The 10 itself must not be lost.

**Q14.** A query ends with `ORDER BY City, Name DESC`. What is sorted from Z to A? (a) only the cities (b) the cities and the names (c) the names, inside each city (d) nothing *(M · 11.10)*

??? success "Answer"

    (c). *Why:* `DESC` holds only for the column before it. The cities run from A to Z.

**Q15.** A student forgets the quotes and types `2026-11-05`. What is this for MySQL? (a) a date (b) a text (c) NULL (d) a subtraction: 2010 *(H · 11.2)*

??? success "Answer"

    (d). *Why:* 2026 − 11 − 5 = 2010. Only the quotes make it a date.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
