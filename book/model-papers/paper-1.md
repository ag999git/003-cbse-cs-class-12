---
robots: noindex
---

# Model paper 1

*Model papers · Model paper 1 is printed in the book, with its marking scheme after it. This page has what the paper covers, the kind of question in each slot, and the files and tables its questions use, so that you can run your own answers.*

**How to use it.** Write the paper in three hours, as in the examination, without the book. Then run your programs on the files below and your queries on the tables below, and only then check your answers against the marking scheme in the book.

## What it covers

Thirty-seven questions, 70 marks, in the pattern of the CBSE sample question paper 2026–27: Section A of 1 mark each, B of 2, C of 3, D of 4 and E of 5, with an internal choice (OR) in some questions.

| Section | Questions | Marks each | Marks | Unit 1 | Unit 2 | Unit 3 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| A | 1–21 | 21 × 1 | 21 | 12 | 3 | 6 |
| B | 22–28 | 7 × 2 | 14 | 10 | 2 | 2 |
| C | 29–31 | 3 × 3 | 9 | 9 | 0 | 0 |
| D | 32–35 | 4 × 4 | 16 | 4 | 0 | 12 |
| E | 36–37 | 2 × 5 | 10 | 5 | 5 | 0 |
| **All** | 37 | | **70** | **40** | **10** | **20** |

## The kind of question in each slot

For each question: its section, its marks, its unit, the kind of question and how hard it is. An OR row is the internal choice of the question above it, for the same marks.

| Q | Section | Marks | Unit | Kind of question | Difficulty |
|:-:|:-:|:-:|---|---|---|
| 1 | A | 1 | Unit 1 · Python | True or false | Easy |
| 2 | A | 1 | Unit 1 · Python | MCQ: evaluate | Medium |
| 3 | A | 1 | Unit 1 · Python | MCQ: predict the output | Medium |
| 4 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 5 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 6 | A | 1 | Unit 1 · Python | MCQ: predict the output | Medium |
| 7 | A | 1 | Unit 1 · Python | MCQ: predict the output | Medium |
| 8 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 9 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 10 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 11 | A | 1 | Unit 1 · Python | MCQ | Easy |
| 12 | A | 1 | Unit 3 · Databases | MCQ | Easy |
| 13 | A | 1 | Unit 3 · Databases | MCQ | Easy |
| 14 | A | 1 | Unit 3 · Databases | MCQ | Easy |
| 15 | A | 1 | Unit 3 · Databases | MCQ: predict the output | Medium |
| 16 | A | 1 | Unit 3 · Databases | MCQ | Medium |
| 17 | A | 1 | Unit 2 · Networks | MCQ | Easy |
| 18 | A | 1 | Unit 2 · Networks | MCQ | Easy |
| 19 | A | 1 | Unit 2 · Networks | Fill in the blank | Easy |
| 20 | A | 1 | Unit 1 · Python | Assertion and reason | Medium |
| 21 | A | 1 | Unit 3 · Databases | Assertion and reason | Medium |
| 22 | B | 2 | Unit 1 · Python | Differentiate | Easy |
| 22 OR |  | 2 | Unit 1 · Python | Differentiate |  |
| 23 | B | 2 | Unit 1 · Python | Correct the code | Medium |
| 24 | B | 2 | Unit 1 · Python | Write statements | Easy |
| 24 OR |  | 2 | Unit 1 · Python | Write statements |  |
| 25 | B | 2 | Unit 1 · Python | Possible outputs + values | Medium |
| 25 OR |  | 2 | Unit 1 · Python | Possible outputs + values |  |
| 26 | B | 2 | Unit 1 · Python | Predict the output | Hard |
| 27 | B | 2 | Unit 3 · Databases | Write commands | Easy |
| 27 OR |  | 2 | Unit 3 · Databases | Differentiate |  |
| 28 | B | 2 | Unit 2 · Networks | Expand and explain | Easy |
| 28 OR |  | 2 | Unit 2 · Networks | Advantage and limitation |  |
| 29 | C | 3 | Unit 1 · Python | Write a function | Medium |
| 29 OR |  | 3 | Unit 1 · Python | Write a function |  |
| 30 | C | 3 | Unit 1 · Python | Write two functions | Medium |
| 31 | C | 3 | Unit 1 · Python | Predict the output | Hard |
| 31 OR |  | 3 | Unit 1 · Python | Write a function |  |
| 32 | D | 4 | Unit 3 · Databases | Write queries | Medium |
| 32 OR |  | 4 | Unit 3 · Databases | Predict the output |  |
| 33 | D | 4 | Unit 1 · Python | Write two functions | Medium |
| 34 | D | 4 | Unit 3 · Databases | Write queries | Medium |
| 35 | D | 4 | Unit 3 · Databases | Write a program | Hard |
| 36 | E | 5 | Unit 1 · Python | Write two functions | Hard |
| 37 | E | 5 | Unit 2 · Networks | Case: five parts | Medium |

## The files of the paper

- **Question 29** (a text file): [Notes.txt](../assets/model-papers/Notes.txt){ download="Notes.txt" }.
- **Question 33** (a CSV file): [Items.csv](../assets/model-papers/Items.csv){ download="Items.csv" }.
- **Question 36** (a binary file of records `[PCode, PName, Price]`): [Products.dat](../assets/model-papers/Products.dat){ download="Products.dat" }, or make it yourself with [make_products.py](../assets/model-papers/make_products.py){ download="make_products.py" }.

Put each file in the folder of your program before you run it. Each answer changes its file: download it again for a fresh start.

`Notes.txt`:

```text
Kurta sizes S to XL are back in stock
Jeans: the new slim fit sells fast
Kurtas for the festival sale
Kurta in silk, 1999
```

`Items.csv`:

```text
I101,Cotton Kurta,899,12
I102,Silk Kurta,1999,3
I103,Denim Jeans,1499,0
```

`make_products.py`:

```python
# Makes Products.dat, the file of Model paper 1, Question 36
import pickle

records = [['P101', 'Cotton Kurta', 899],
           ['P105', 'Sneakers', 2299]]
with open("Products.dat", "wb") as f:
    for rec in records:
        pickle.dump(rec, f)
print(len(records), "records written")
```

## The tables of the paper

[paper-1-tables.sql](../assets/model-papers/paper-1-tables.sql){ download="paper-1-tables.sql" } makes the database `STOREDB` with the tables of Questions 15, 16, 32, 34 and 35: PRODUCT (8 rows), SUPPLIER (4 rows), CUSTOMER (6 rows), ORDERS (3 rows). In MySQL, `source` the file, as [MySQL: the first ten minutes](../get-started/mysql-first-ten-minutes.md) shows; run it again to undo the changes of an `UPDATE` or an `INSERT`. Question 27 makes a new `SUPPLIER` table: try it in an empty database of its own, since `STOREDB` already has one.

---

*The files and tables are those the marking scheme of the book runs on: the book's answers were run on these downloads with Python 3.12 and MySQL 8.4, and print what the marking scheme prints.*

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Model paper 1.
