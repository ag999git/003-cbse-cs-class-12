# Chapter 12: SQL 2: true or false (6)

*Chapter 12 · Questions (online). One mark each. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** A query may have a function in `HAVING` that does not stand after `SELECT`. *(M · 12.3)*

??? success "Answer"

    True. *Why:* `SELECT City FROM CUSTOMER GROUP BY City HAVING COUNT(*) > 1;` is right.

**Q2.** For the table `PRODUCT`, `COUNT(*)` and `COUNT(PCode)` always give the same number. *(M · 12.1)*

??? success "Answer"

    True. *Why:* `PCode` is the primary key, so it is never NULL.

**Q3.** If no row fits the condition, `SUM(Price)` gives 0. *(M · 12.1)*

??? success "Answer"

    False. *Why:* it gives NULL: there was nothing to add. Only `COUNT` gives 0.

**Q4.** `GROUP BY City` also sorts the result by the city. *(M · 12.2)*

??? success "Answer"

    False. *Why:* the groups come in no promised order. To sort, add `ORDER BY City`.

**Q5.** In a query on two tables, every column must have the name of its table before it. *(E · 12.5)*

??? success "Answer"

    False. *Why:* only a column that is in both tables needs it.

**Q6.** The equi-join of `PRODUCT` and `ORDERS` over `PCode` has as many rows as `ORDERS`. *(M · 12.5)*

??? success "Answer"

    True. *Why:* every order has exactly one product, so each order finds one partner: six rows.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
