# Chapter 12: SQL 2: assertion and reason (6)

*Chapter 12 · Questions (online). One mark each. (a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is false. (d) A is false, R is true. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** **A:** `SELECT Name, COUNT(*) FROM CUSTOMER;` is refused by MySQL. **R:** `COUNT(*)` is one value, but `Name` has a value in every row. *(M · 12.1)*

??? success "Answer"

    (a). *Why:* the two do not fit into one row, and that is why MySQL refuses.

**Q2.** **A:** `COUNT(Email)` can be smaller than `COUNT(*)`. **R:** `COUNT(Email)` counts every address only once. *(M · 12.1)*

??? success "Answer"

    (c). *Why:* A is true because NULLs are passed over. R is false: repeated values are counted each time, if `DISTINCT` is not written.

**Q3.** **A:** `HAVING COUNT(*) > 2` cannot be written as `WHERE COUNT(*) > 2`. **R:** `WHERE` works before the groups are made. *(E · 12.3)*

??? success "Answer"

    (a). *Why:* without groups there is nothing to count, so the function is not allowed there.

**Q4.** **A:** `GROUP BY` and `ORDER BY` can stand in the same query. **R:** An aggregate function gives one answer for each group. *(M · 12.2)*

??? success "Answer"

    (b). *Why:* both are true, but R says nothing about sorting.

**Q5.** **A:** The cartesian product of tables with 4 and 5 columns has 20 columns. **R:** In a cartesian product every row of one table is paired with every row of the other. *(E · 12.4)*

??? success "Answer"

    (d). *Why:* R is right, but it is about the rows. The columns are added: 9.

**Q6.** **A:** In a natural join you write no join condition. **R:** MySQL compares the columns that have the same name in both tables. *(E · 12.6)*

??? success "Answer"

    (a). *Why:* the names replace the condition.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
