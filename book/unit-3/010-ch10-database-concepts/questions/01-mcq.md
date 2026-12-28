# Chapter 10: Database concepts: multiple-choice questions (10)

*Chapter 10 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** In a table of results, `Grade` can only be one of {A, B, C, D, E}. This set of values is called the \_\_\_\_\_\_\_\_ of `Grade`. (a) tuple (b) degree (c) domain (d) schema *(E · 10.2 · Based on: CBSE sample paper 2026–27)*

**Answer.** (c). *Why:* the domain is every value the attribute may take, even if no student has an E today.

**Q2.** A table has five candidate keys. One of them is chosen as the primary key. How many alternate keys are there? (a) 1 (b) 4 (c) 5 (d) 6 *(E · 10.3 · Based on: CBSE 2026)*

**Answer.** (b). *Why:* the candidate keys that are not chosen are the alternate keys: 5 − 1 = 4.

**Q3.** A relation has 7 columns and 12 rows. One column is removed and 5 rows are added. Its degree is now (a) 6 (b) 8 (c) 11 (d) 17 *(E · 10.4 · Based on: CBSE sample paper 2025–26)*

**Answer.** (a). *Why:* the degree counts only columns: 7 − 1 = 6. (17 is the new cardinality.)

**Q4.** A relation has 9 tuples and 3 attributes. 2 tuples are removed and 2 attributes are added. Its cardinality is now (a) 5 (b) 7 (c) 9 (d) 11 *(E · 10.4 · Based on: CBSE 2026)*

**Answer.** (b). *Why:* the cardinality counts only tuples: 9 − 2 = 7. (5 is the new degree.)

**Q5.** `TeamID` is the primary key of `TEAM`. The table `PLAYER` has a column `TeamID` that says which team each player is in. In `PLAYER`, `TeamID` is (a) a primary key (b) an alternate key (c) a composite key (d) a foreign key *(E · 10.3 · Based on: CBSE sample paper 2026–27)*

**Answer.** (d). *Why:* its values come from the primary key of another table. It repeats, because a team has many players.

**Q6.** A customer's address is in two rows. It is changed in one row only. The table now has (a) data isolation (b) inconsistent data (c) a new schema (d) a higher degree *(E · 10.1)*

**Answer.** (b). *Why:* two copies of one fact no longer agree. The redundancy was there before; the change made it an inconsistency.

**Q7.** Which of these can be NULL? (a) a primary key (b) a candidate key (c) an alternate key (d) a foreign key *(M · 10.3 · Based on: CBSE 2025 (supplementary))*

**Answer.** (d). *Why:* the first three must be able to identify every row. A foreign key may have nothing to point to.

**Q8.** Each product of the store comes in several colours. Where should the colours be kept? (a) in one cell of `PRODUCT`, with commas (b) in columns `Colour1`, `Colour2`, `Colour3` (c) in a new table with `PCode` and `Colour` (d) in the name of the product *(M · 10.1)*

**Answer.** (c). *Why:* one product can have many colours, so they need a table of their own, linked by `PCode`.

**Q9.** Which of these breaks a rule of a relation? (a) a cell that holds `Red, Blue` (b) a cell that holds NULL (c) two rows with the same city (d) a table with one column *(M · 10.2)*

**Answer.** (a). *Why:* each cell holds one value, never a list. The other three are all allowed.

**Q10.** The DBMS keeps, for its own use, a description of the tables and their columns. This is the (a) data dictionary (b) domain (c) state (d) foreign key *(E · 10.1 · Based on: NCERT, Chapter 8, Exercise 1)*

**Answer.** (a). *Why:* the state is the data in the tables; the data dictionary describes the tables.
