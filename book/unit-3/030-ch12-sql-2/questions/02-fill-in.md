# Chapter 12: SQL 2: fill in the blanks (6)

*Chapter 12 · Questions (online). One mark each. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** Inside the brackets of `COUNT( )`, the word \_\_\_\_\_\_\_\_ leaves out repeated values. *(E · 12.1)*

??? success "Answer"

    `DISTINCT`. *Why:* `COUNT(DISTINCT City)` counts Pune once.

**Q2.** The column `Marks` holds 40, NULL, 60 and 80. `AVG(Marks)` gives \_\_\_\_\_\_\_\_. *(E · 12.1)*

??? success "Answer"

    60 (MySQL shows `60.0000`). *Why:* 180 ÷ 3. The NULL is passed over.

**Q3.** Complete the query for the number of students in each house: `SELECT House, COUNT(*) FROM STUDENT ________ House;` *(E · 12.2)*

??? success "Answer"

    `GROUP BY`. *Why:* "each house" names the column of the groups.

**Q4.** "The subject-wise average price": the column after `GROUP BY` is \_\_\_\_\_\_\_\_. *(E · 12.2)*

??? success "Answer"

    `Subject`. *Why:* the word before "-wise" makes the groups; the price goes into `AVG( )`.

**Q5.** Table A has 7 rows and table B has 9. Their cartesian product has \_\_\_\_\_\_\_\_ rows. *(E · 12.4)*

??? success "Answer"

    63. *Why:* 7 × 9: every row of A meets every row of B.

**Q6.** A join condition usually compares the primary key of one table with the \_\_\_\_\_\_\_\_ of the other. *(E · 12.5)*

??? success "Answer"

    foreign key. *Why:* `CustID` is the primary key of `CUSTOMER` and a foreign key in `ORDERS`.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
