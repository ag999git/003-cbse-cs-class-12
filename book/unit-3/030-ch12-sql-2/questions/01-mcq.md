# Chapter 12: SQL 2: multiple-choice questions (12)

*Chapter 12 · Questions (online). One mark each. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** The column `Fee` holds 100, NULL, 300 and 200. What does `SUM(Fee) / COUNT(*)` give? (a) 200 (b) 150 (c) 300 (d) NULL *(M · 12.1)*

??? success "Answer"

    (b). *Why:* the sum is 600, and `COUNT(*)` counts all 4 rows. `AVG(Fee)` would give 200, because it divides by the 3 values.

**Q2.** Which of these gives the number of **different** cities? (a) `COUNT(City)` (b) `DISTINCT COUNT(City)` (c) `COUNT(DISTINCT City)` (d) `SUM(City)` *(E · 12.1)*

??? success "Answer"

    (c). *Why:* `DISTINCT` stands inside the brackets, before the column. (a) counts Pune twice.

**Q3.** Which query is refused by MySQL? (a) `SELECT MAX(Price), MIN(Price) FROM PRODUCT;` (b) `SELECT MAX(Price) - MIN(Price) FROM PRODUCT;` (c) `SELECT MAX(ODate) FROM ORDERS;` (d) `SELECT Price, MAX(Price) FROM PRODUCT;` *(M · 12.1)*

??? success "Answer"

    (d). *Why:* the largest price is one value, but `Price` has six. (b) is a calculation with two single values, and `MAX` works on dates.

**Q4.** A table lists 50 students. 49 of them belong to one of 4 houses; one has NULL in `House`. How many rows does a query with `GROUP BY House` give? (a) 4 (b) 5 (c) 49 (d) 50 *(M · 12.2)*

??? success "Answer"

    (b). *Why:* four houses, and one more group for NULL.

**Q5.** In which order does MySQL do the work? (a) `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY` (b) `GROUP BY`, `WHERE`, `HAVING`, `ORDER BY` (c) `HAVING`, `GROUP BY`, `WHERE`, `ORDER BY` (d) `ORDER BY`, `WHERE`, `GROUP BY`, `HAVING` *(E · 12.3)*

??? success "Answer"

    (a). *Why:* first rows are chosen, then groups are made, then groups are chosen, and sorting comes last.

**Q6.** "Show the classes whose average marks are above 75." Which condition is right? (a) `WHERE AVG(Marks) > 75` (b) `WHERE Marks > 75` (c) `HAVING AVG(Marks) > 75` (d) `ORDER BY AVG(Marks) > 75` *(E · 12.3)*

??? success "Answer"

    (c). *Why:* the average belongs to a whole class, so the group is tested. (b) would leave out single students.

**Q7.** A has 3 columns and 10 rows, B has 4 columns and 6 rows. They have one column in common. How many columns has `SELECT * FROM A NATURAL JOIN B;`? (a) 7 (b) 12 (c) 60 (d) 6 *(E · 12.6)*

??? success "Answer"

    (d). *Why:* 3 + 4 − 1. The common column is shown once.

**Q8.** The cartesian product of A and B has 48 rows; A has 8 rows. One row is added to **B**. How many rows has the product now? (a) 49 (b) 56 (c) 54 (d) 96 *(M · 12.4)*

??? success "Answer"

    (b). *Why:* B had 48 ÷ 8 = 6 rows and now has 7. 8 × 7 = 56.

**Q9.** A query has `FROM CUSTOMER C, ORDERS O`. How do you write the city of the customer in it? (a) `C.City` (b) `CUSTOMER.City` (c) `City.C` (d) `C(City)` *(E · 12.5)*

??? success "Answer"

    (a). *Why:* the short name, a dot, the column. With an alias the long name no longer works. `City` alone would be right too.

**Q10.** Why does the equi-join of `CUSTOMER` and `ORDERS` leave out the guest's order? (a) The order has no product. (b) The guest lives in no city. (c) MySQL deletes such rows. (d) Its `CustID` is NULL, and NULL is equal to nothing. *(E · 12.5)*

??? success "Answer"

    (d). *Why:* the join condition is never true for this order. The order itself stays in the table.

**Q11.** Which query shows the pieces ordered of each product, the largest number first? (a) `SELECT PCode, SUM(Qty) FROM ORDERS ORDER BY PCode;` (b) `SELECT PCode, Qty FROM ORDERS GROUP BY SUM(Qty) DESC;` (c) `SELECT PCode, SUM(Qty) FROM ORDERS GROUP BY PCode ORDER BY SUM(Qty) DESC;` (d) `SELECT PCode, COUNT(Qty) FROM ORDERS GROUP BY PCode;` *(M · 12.2)*

??? success "Answer"

    (c). *Why:* `GROUP BY` makes the groups, `SUM` adds the pieces, and `ORDER BY … DESC` sorts. (d) counts orders, not pieces.

**Q12.** No product costs more than ₹5000. What does `SELECT COUNT(*) FROM PRODUCT WHERE Price > 5000;` show? (a) `Empty set` (b) NULL (c) an error (d) 0 *(M · 12.1)*

??? success "Answer"

    (d). *Why:* `COUNT` always answers with a number. The other four functions would give NULL.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
