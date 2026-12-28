# Chapter 10: Database concepts: assertion and reason (6)

*Chapter 10 · Questions (online). One mark each. (a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is false. (d) A is false, R is true. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** **A:** `Name` is a poor primary key for a table of customers. **R:** Two customers can have the same name. *(E · 10.3)*

**Answer.** (a). *Why:* both are true, and R is exactly the reason.

**Q2.** **A:** The order of the rows of a relation does not matter. **R:** No two tuples of a relation are exactly the same. *(M · 10.2)*

**Answer.** (b). *Why:* both are rules of a relation, but one is not the reason for the other.

**Q3.** **A:** Adding a column to a table increases its cardinality. **R:** When a column is added, every row gets a new cell. *(M · 10.4)*

**Answer.** (d). *Why:* A is false: no row is added, so the degree grows and the cardinality does not. R is true.

**Q4.** **A:** A table can have two foreign keys. **R:** A table can have two primary keys. *(E · 10.3)*

**Answer.** (c). *Why:* A is true: `ORDERS` has two. R is false: only one candidate key is chosen as the primary key.

**Q5.** **A:** Keeping the same data in two files can lead to inconsistency. **R:** One copy may be changed while the other is not. *(E · 10.1)*

**Answer.** (a). *Why:* both are true, and R says how it happens.

**Q6.** **A:** A primary key can be NULL when its value is not known yet. **R:** NULL marks a value that is missing or not known. *(M · 10.3 · Based on: CBSE 2025 (supplementary))*

**Answer.** (d). *Why:* R is the meaning of NULL. A is false: a primary key must identify every row, so it is never NULL.
