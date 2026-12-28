# Chapter 10: Database concepts: case studies (4)

*Chapter 10 · Questions (online). Four marks each, one for each part. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** A music school keeps two tables. Every teacher must give a phone number, and no two give the same one. A new course may wait for its teacher. [4] *(M · 10.3 · Based on: NCERT, Chapter 8, Exercises 12 and 13)*

**TEACHER**

| TID | TName | Phone |
| --- | --- | --- |
| T1 | Grace | 9000000401 |
| T2 | Heidi | 9000000402 |

**COURSE**

| CNo | Instrument | TID | Fee |
| --- | --- | --- | --- |
| 1 | Guitar | T1 | 1500 |
| 2 | Piano | T2 | 2000 |
| 3 | Violin | T1 | 1800 |
| 4 | Drums | NULL | 1600 |

(a) Name the candidate keys of `TEACHER`. (b) `TID` is its primary key. What is `Phone` then? (c) Name the foreign key of `COURSE`. Why is it NULL in the last row? (d) Can the row 5, Flute, T3, 1500 be added to `COURSE`?

**Answer.** (a) `TID` and `Phone`. (b) An alternate key. (c) `TID`; the Drums course has no teacher yet, and a foreign key can be NULL. (d) No: there is no teacher T3 in `TEACHER`.

**Q2.** A park hires out cycles. Each cycle has a number painted on it, and a frame number that no other cycle has. Each hire gets a new number. [4] *(M · 10.3, 10.4)*

**CYCLE**

| CycleNo | FrameNo | Kind |
| --- | --- | --- |
| 1 | F880 | City |
| 2 | F881 | Mountain |
| 3 | F917 | City |

**HIRE**

| HireNo | CycleNo | HDate | Hours |
| --- | --- | --- | --- |
| 51 | 1 | 2026-11-07 | 2 |
| 52 | 3 | 2026-11-07 | 1 |
| 53 | 1 | 2026-11-08 | 4 |

(a) Give the degree and the cardinality of `HIRE`. (b) Why can `CycleNo` not be the primary key of `HIRE`? (c) What is `CycleNo` called in `HIRE`? (d) The park adds a column `Paid` and two new hires. Give the new degree and cardinality of `HIRE`.

**Answer.** (a) Degree 4, cardinality 3. (b) It repeats: cycle 1 was hired twice. (c) A foreign key; it points to the primary key of `CYCLE`. (d) Degree 5, cardinality 5.

**Q3.** A dance class writes one row for every payment. [4] *(M · 10.1)*

**PAYMENT**

| SID | SName | Phone | PayDate | Amount |
| --- | --- | --- | --- | --- |
| S1 | Alice | 9000000411 | 2026-09-01 | 3000 |
| S2 | Bob | 9000000412 | 2026-09-01 | 3000 |
| S1 | Alice | 9000000411 | 2026-10-01 | 3000 |
| S1 | Alice | 9000000411 | 2026-11-01 | 3000 |

(a) Which facts about Alice are stored three times? What is this called? (b) Alice gets a new phone number, and it is changed in two of the rows. What is the problem now? (c) Design two tables that store each fact once. (d) Name the attribute that links them, and say where it can repeat.

**Answer.** (a) Her name and phone number: redundancy. (b) Inconsistency: her rows do not agree about her number. (c) `STUDENT(SID, SName, Phone)` and `PAID(PayNo, SID, PayDate, Amount)`. (d) `SID`. It comes once in `STUDENT`, and it can repeat in `PAID`, because a student pays many times.

**Q4.** One row holds the marks of one student in one subject, out of 100. A student who was absent has NULL. [4] *(M · 10.2, 10.3)*

**MARKS**

| RollNo | Subject | Marks |
| --- | --- | --- |
| 11 | Physics | 71 |
| 11 | Maths | 88 |
| 12 | Physics | 64 |
| 12 | Maths | NULL |

(a) Can `RollNo` be the primary key? Give the reason. (b) Which attributes together make the primary key, and what is such a key called? (c) What is the domain of `Marks`? (d) Can the row 12, Physics, 70 be added?

**Answer.** (a) No: each roll number comes once for every subject, so it repeats. (b) `RollNo` and `Subject` together: a composite key. (c) The whole numbers from 0 to 100. (d) No: 12 with Physics is there already, and a primary key cannot repeat.
