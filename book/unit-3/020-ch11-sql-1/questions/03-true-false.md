# Chapter 11: SQL 1: true or false (8)

*Chapter 11 · Questions (online). One mark each. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** `SELECT PName FROM PRODUCT;` and `select pname from PRODUCT;` show the same rows. *(E · 11.1)*

??? success "Answer"

    True. *Why:* capital and small letters are the same in the words of SQL and in the names of columns.

**Q2.** `SELECT Price + 100 FROM PRODUCT;` makes every product ₹100 dearer in the table. *(E · 11.6)*

??? success "Answer"

    False. *Why:* a query only shows a result. The table is changed by `UPDATE`.

**Q3.** `WHERE Email = ''` finds the customers whose e-mail address is NULL. *(M · 11.9)*

??? success "Answer"

    False. *Why:* `''` is an empty text, and that is a value. NULL is no value: `WHERE Email IS NULL`.

**Q4.** One `UPDATE` command can change two columns. *(E · 11.11)*

??? success "Answer"

    True. *Why:* write both after `SET`, with a comma: `SET Size = 'L', Price = 1399`.

**Q5.** `City IN ('Pune')` means the same as `City = 'Pune'`. *(E · 11.8)*

??? success "Answer"

    True. *Why:* the list has only one value, so the city must be equal to it.

**Q6.** In a column with the constraint `NOT NULL`, all the values must be different. *(E · 11.2)*

??? success "Answer"

    False. *Why:* `NOT NULL` only says that a value must be there. `UNIQUE` forbids repeated values.

**Q7.** `ALTER TABLE PRODUCT DROP Size;` removes the sizes, and all the products stay. *(E · 11.4)*

??? success "Answer"

    True. *Why:* one column goes, with its values. No row goes.

**Q8.** `WHERE NOT City = 'Pune'` also finds a customer whose city is NULL. *(H · 11.9)*

??? success "Answer"

    False. *Why:* nobody knows whether that city is Pune. The condition is not true, so the row is left out.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
