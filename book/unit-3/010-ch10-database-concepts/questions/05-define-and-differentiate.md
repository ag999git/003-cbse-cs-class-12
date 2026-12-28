# Chapter 10: Database concepts: define and differentiate (5)

*Chapter 10 · Questions (online). The marks are in square brackets. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** Define **candidate key**, and give one example. [1] *(E · 10.3)*

**Answer.** A candidate key is an attribute that can identify every row of a table: no two rows have the same value in it, and it is never NULL. Example: `AdmNo` in a table of the students of a school.

**Q2.** What is the difference between a tuple and an attribute? Give one of each from `CUSTOMER`. [2] *(E · 10.2)*

**Answer.** A tuple is a row: all the facts about one customer, such as the row of C102, Bob. An attribute is a column: one kind of fact about every customer, such as `City`.

**Q3.** What is a composite key? Give an example. [2] *(M · 10.3)*

**Answer.** A composite key is a primary key made of two or more attributes, used when no single attribute can identify a row. Example: in `ATTENDANCE(ADate, RollNo, Status)`, a date repeats and a roll number repeats, but `ADate` and `RollNo` together do not.

**Q4.** Give two differences between keeping data in files and keeping it in a database with a DBMS. [2] *(E · 10.1 · Based on: NCERT, Chapter 8, Exercise 5)*

**Answer.** Any two: (1) The same data is often repeated in several files; in linked tables it is kept once. (2) With files, a new question needs a new program; a DBMS answers questions in SQL. (3) If the format of a file changes, the programs that read it must change; a DBMS stands between the programs and the stored data. (4) A DBMS can let each user see only what they need; this is hard with files.

**Q5.** The `Balance` of one account is 0, and that of another is NULL. What does each of them tell you? [2] *(E · 10.2)*

**Answer.** 0 is a value: there is no money in the account. NULL means that there is no value, or that it is not known: the bank cannot say how much there is.
