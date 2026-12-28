# Chapter 10: Database concepts: one-page summary

*Chapter 10 · Practise and revise. The whole chapter on one page, in the book's own words. Read it the evening before the paper.*

## Ten points for 1-mark answers

- **Relation** = table; **attribute** = column; **tuple** = row.
- **Domain**: all the values an attribute may take.
- **Degree**: the number of columns.
- **Cardinality**: the number of rows, without the headings.
- **Rows** change the cardinality; **columns** change the degree.
- **Candidate key**: can identify every row; no repeats, no NULL.
- **Primary key**: the candidate key chosen; only one.
- **Alternate key**: a candidate key not chosen.
- **Foreign key**: from the primary key of another table; can repeat, can be NULL.
- **Candidate keys** = the primary key + the alternate keys.

## Every section in one line

| Section | In one line |
| --- | --- |
| 10.1 Why databases | one table for one kind of thing, linked by a matching value, stores each fact once; a DBMS looks after the tables, and SQL asks the questions. |
| 10.2 The relational model | relation = table, attribute = column, tuple = row; degree counts the attributes, cardinality counts the tuples, and the domain is the set of values an attribute may take. |
| 10.3 Keys | a candidate key can identify every row (no repeats, no NULL); the one chosen is the primary key and the others are alternate keys; a foreign key takes its values from the primary key of another table, and it can repeat and can be NULL. |
| 10.4 When the table changes | rows change the cardinality, columns change the degree, and changing a value changes neither. |

## The four keys

| Key | What it is | In the store | Can it repeat? | Can it be NULL? | How many in a table |
|---|---|---|:-:|:-:|---|
| Candidate key | can identify every row | `CustID`, `Phone` in `CUSTOMER` | no | no | one or more |
| Primary key | the candidate key chosen | `CustID` in `CUSTOMER` | no | no | only one |
| Alternate key | a candidate key not chosen | `Phone` in `CUSTOMER` | no | no | none, one or more |
| Foreign key | points to the primary key of another table | `CustID` and `PCode` in `ORDERS` | **yes** | **yes** | none, one or more |

## What each change does

| The change | Degree | Cardinality |
|---|:-:|:-:|
| A row is added | same | **+1** |
| A row is removed | same | **−1** |
| A column is added | **+1** | same |
| A column is removed | **−1** | same |
| A value in a cell is changed | same | same |

## Wrong sentences and right ones

| Wrong | Right | In |
|---|---|:-:|
| ✗ A candidate key that is not chosen is a foreign key. | ✓ It is an **alternate** key. | 10.3 |
| ✗ A foreign key cannot repeat. | ✓ It can repeat: one customer, many orders. | 10.3 |
| ✗ A foreign key cannot be NULL. | ✓ It can be NULL. A **primary** key cannot. | 10.3 |
| ✗ The number of rows is the degree. | ✓ It is the **cardinality**. | 10.2 |
| ✗ The domain is the values now in the column. | ✓ It is all the values the column **may** take. | 10.2 |
| ✗ A new column changes the cardinality. | ✓ It changes the **degree**. | 10.4 |

## The four Exam Bytes

- **A DBMS is not a database.** MySQL is a DBMS, the software. The store's data, kept in tables by MySQL, is a database.
- **Count the primary key too.** "A table has one primary key and two alternate keys. How many candidate keys?" The answer is 3, not 2: the primary key was a candidate before it was chosen.
- **Read which count is asked.** A question may change both the rows and the columns and then ask for only one count. Underline "degree" or "cardinality" first.
- **A definition and an example.** When a question says "define", give the definition in one sentence and then a small example of your own, even if it is not asked for.
