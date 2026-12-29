# Chapter 11: SQL 1: fill in the blanks (8)

*Chapter 11 · Questions (online). One mark each. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** `ALTER TABLE CUSTOMER ________ Name VARCHAR(40) NOT NULL;` lets the column hold longer names. *(E · 11.4)*

??? success "Answer"

    `MODIFY`. *Why:* the column exists already; its type is changed. `ADD` would make a new column.

**Q2.** `INSERT INTO CUSTOMER ________ ('C106', 'Frank', '9000000106', NULL, 'Delhi');` *(E · 11.5)*

??? success "Answer"

    `VALUES`. *Why:* after it come the values, in brackets, in the order of the columns.

**Q3.** The wildcard that stands for exactly one character is called the \_\_\_\_\_\_\_\_. *(E · 11.8)*

??? success "Answer"

    underscore. *Why:* the other wildcard, `%`, stands for any number of characters, also for none.

**Q4.** `SELECT PName FROM PRODUCT ORDER BY Price ________;` shows the dearest product first. *(E · 11.10)*

??? success "Answer"

    `DESC`. *Why:* descending: from large to small. Without it the cheapest comes first.

**Q5.** The constraint \_\_\_\_\_\_\_\_ forbids both NULL and repeated values, and a table can have only one of it. *(E · 11.2)*

??? success "Answer"

    `PRIMARY KEY`. *Why:* `NOT NULL` and `UNIQUE` each forbid one of the two, and may be used for many columns.

**Q6.** `Price BETWEEN 500 AND 900` means `Price ________ 500 AND Price <= 900`. *(E · 11.8)*

??? success "Answer"

    `>=`. *Why:* both ends are included, so the sign has `=` on both sides.

**Q7.** To remove the table `ORDERS`, its design and its rows, write `________ TABLE ORDERS;`. *(E · 11.4)*

??? success "Answer"

    `DROP`. *Why:* `DELETE FROM ORDERS;` would leave the empty table.

**Q8.** In MySQL, 3 February 2027 is written `'________'`. *(E · 11.2 · Based on: CBSE 2025 (supplementary))*

??? success "Answer"

    `2027-02-03`. *Why:* the year, the month with two digits, the day with two digits.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
