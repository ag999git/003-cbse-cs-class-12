# Chapter 10: Database concepts: true or false (6)

*Chapter 10 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** An alternate key can be NULL in some rows. *(M · 10.3)*

**Answer.** False. *Why:* an alternate key is a candidate key, and a candidate key is never NULL.

**Q2.** Two tables of a database can both have an attribute called `CustID`. *(E · 10.2)*

**Answer.** True. *Why:* attribute names must be different inside **one** table. `CUSTOMER` and `ORDERS` both have `CustID`, and that is how they are linked.

**Q3.** The primary key of a table must always be a number. *(E · 10.3)*

**Answer.** False. *Why:* it can be text, such as C101. It must only be different in every row, and never NULL.

**Q4.** Removing a column changes the schema of the database. *(E · 10.4)*

**Answer.** True. *Why:* the schema is the design, and the columns are part of it.

**Q5.** Splitting one table into two linked tables removes every repeated value. *(M · 10.1)*

**Answer.** False. *Why:* the linking value still repeats: C101 is in two orders. It is the **facts** about the customer that are no longer repeated.

**Q6.** One attribute can be a foreign key and also a part of the primary key of the same table. *(H · 10.3)*

**Answer.** True. *Why:* in a table of the items on each bill, `BillNo` points to the bills, and `BillNo` with `Item` identifies a row.
