# Chapter 11: SQL 1: assertion and reason (8)

*Chapter 11 · Questions (online). One mark each. (a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is false. (d) A is false, R is true. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** **A:** `City IN ('Kochi', 'Pune')` can also be written with `OR`. **R:** `IN` is true when the value is equal to any one value of the list. *(E · 11.8)*

??? success "Answer"

    (a). *Why:* "equal to any one" is what `OR` says: `City = 'Kochi' OR City = 'Pune'`.

**Q2.** **A:** `SELECT DISTINCT Category, Size FROM PRODUCT;` can show T-shirt more than once. **R:** `DISTINCT` leaves out a row only when all the values shown are repeated. *(M · 11.6)*

??? success "Answer"

    (a). *Why:* T-shirt with M and T-shirt with L are two different rows of the result.

**Q3.** **A:** For the names of people, `VARCHAR(30)` is better than `CHAR(30)`. **R:** `CHAR(30)` cannot hold a name of fewer than 30 letters. *(M · 11.2)*

??? success "Answer"

    (c). *Why:* A is true: names have different lengths, and `VARCHAR` wastes no places. R is false: `CHAR(30)` holds a shorter name and fills it up with spaces.

**Q4.** **A:** `UPDATE PRODUCT SET Price = 0;` changes only the first row. **R:** An `UPDATE` without `WHERE` works on every row. *(E · 11.11)*

??? success "Answer"

    (d). *Why:* R is true, and it shows that A is false: every price becomes 0.

**Q5.** **A:** `SELECT Name FROM CUSTOMER WHERE Email IS NULL;` shows the customers without an e-mail address. **R:** `WHERE Email = NULL` finds the same customers. *(M · 11.9 · Based on: CBSE sample paper 2026–27)*

??? success "Answer"

    (c). *Why:* R is false: a comparison with NULL is never true, so `= NULL` finds nobody.

**Q6.** **A:** A table with a primary key can also have a `UNIQUE` column. **R:** A primary key is never NULL. *(M · 11.2)*

??? success "Answer"

    (b). *Why:* both are true. But the reason for A is that `UNIQUE` can be used for any number of columns, not that a key is never NULL.

**Q7.** **A:** `DROP TABLE` is a DDL command. **R:** `DROP TABLE` removes the design of a table, and not only its rows. *(E · 11.4)*

??? success "Answer"

    (a). *Why:* DDL is about the design, and the design goes.

**Q8.** **A:** A new column is added with `ALTER TABLE`. **R:** A new row is added with `INSERT INTO`. *(E · 11.4)*

??? success "Answer"

    (b). *Why:* both are true, but they are two different works; one does not explain the other.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
