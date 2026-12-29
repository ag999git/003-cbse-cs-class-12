# Chapter 11: SQL 1: one-page summary

*Chapter 11 · Practise and revise. The whole chapter on one page, in the book's own words. Read it the evening before the paper.*

## The commands

Here `d` is a database and `t` a table.

- `CREATE DATABASE d;` `USE d;` `DROP DATABASE d;`
- `SHOW DATABASES;` `SHOW TABLES;` `DESCRIBE t;`
- `CREATE TABLE t (column type constraint, …);`
- `ALTER TABLE t ADD column type;`
- `ALTER TABLE t MODIFY column type;`
- `ALTER TABLE t DROP column;`
- `ALTER TABLE t ADD PRIMARY KEY (column);`
- `ALTER TABLE t DROP PRIMARY KEY;`
- `DROP TABLE t;`
- `INSERT INTO t VALUES (…);`
- `INSERT INTO t (columns) VALUES (…);`
- `UPDATE t SET column = value WHERE …;`
- `DELETE FROM t WHERE …;`
- `SELECT columns FROM t WHERE … ORDER BY …;`
- `IN (…)`; `BETWEEN a AND b`, both included
- `LIKE`: `%` any number, `_` exactly one
- `IS NULL`, never `= NULL`
- Text and dates in quotes; dates YYYY-MM-DD

## Write any query in four questions

- **What is to be shown?** These columns go after `SELECT`; "all the details" is `*`; "different" or "unique" is `DISTINCT`.
- **From which table?** It goes after `FROM`.
- **Which rows?** The condition goes after `WHERE`. If the question names no condition, there is no `WHERE`.
- **In what order?** `ORDER BY` comes last. Then put the semicolon.

## Write an output in four steps

- **Tick the rows.** Test the condition after `WHERE` on each row, and tick the rows for which it is true.
- **Take the columns** after `SELECT`, in that order. Work out a calculation for each ticked row.
- **Repeats and order.** With `DISTINCT`, cross out repeated rows. With `ORDER BY`, put the rows in order.
- **Write the headings** exactly as they stand after `SELECT`, or the alias after `AS`.

## Do not mix them up

| The pair | The first | The second |
|---|---|---|
| DDL and DML | works on the design | works on the data |
| `ALTER` and `UPDATE` | changes a column or a key | changes values in rows |
| `DROP` and `DELETE` | removes the table | removes rows; the table stays |
| `CHAR` and `VARCHAR` | fixed length, filled with spaces | variable length |
| `PRIMARY KEY` and `UNIQUE` | never NULL; one in a table | may be NULL; any number |
| `DISTINCT` and `UNIQUE` | hides repeats in a result | stops repeats in a table |
| `ADD` and `INSERT` | a new column | a new row |
| `IN` and `BETWEEN` | one of the values in a list | any value from one end to the other |
| `%` and `_` | any number of characters, or none | exactly one character |
| `WHERE` and `SELECT` | chooses rows | chooses columns |
| `SHOW TABLES` and `DESCRIBE` | the names of all the tables | the columns of one table |

## Wrong commands and right ones

| Wrong | Right | In |
|---|---|:-:|
| ✗ `INSERT PRODUCT VALUES (…);` | ✓ `INSERT INTO PRODUCT VALUES (…);` | 11.5 |
| ✗ `UPDATE TABLE ORDERS SET Qty = 2 WHERE …;` | ✓ `UPDATE ORDERS SET Qty = 2 WHERE …;` | 11.11 |
| ✗ `DELETE * FROM ORDERS;` | ✓ `DELETE FROM ORDERS;` | 11.11 |
| ✗ `DROP CUSTOMER;` | ✓ `DROP TABLE CUSTOMER;` | 11.4 |
| ✗ `WHERE Email = NULL` | ✓ `WHERE Email IS NULL` | 11.9 |
| ✗ `WHERE Price => 500` | ✓ `WHERE Price >= 500` | 11.7 |
| ✗ `ORDER BY Price WHERE Size = 'M'` | ✓ `WHERE Size = 'M' ORDER BY Price` | 11.10 |

## Every section in one line

| Section | In one line |
| --- | --- |
| 11.1 SQL and MySQL | in SQL you say what you want and end with `;`; `CREATE`, `ALTER` and `DROP` change the design (DDL), and `INSERT`, `UPDATE`, `DELETE` and `SELECT` work with the data (DML). |
| 11.2 Data types and constraints | text and dates stand in quotes and numbers do not; `CHAR` has a fixed length and `VARCHAR` a variable one; `NOT NULL` forbids a missing value, `UNIQUE` forbids a repeated one, and `PRIMARY KEY` forbids both. |
| 11.3 Database commands | `CREATE DATABASE` makes it, `SHOW DATABASES` lists them all, `USE` goes into one, and `DROP DATABASE` removes one with everything in it. |
| 11.4 Table commands | `CREATE TABLE` makes a table, `DESCRIBE` shows its structure, `ALTER TABLE` adds, modifies or drops a column or the primary key, and `DROP TABLE` removes the table with its rows. |
| 11.5 INSERT: adding rows | `INSERT INTO` table `VALUES (…)` adds a row with a value for every column; name the columns to fill only some of them, and the others become NULL. |
| 11.6 SELECT: asking for data | `SELECT` columns `FROM` table; `*` is every column, `AS` gives a heading, and `DISTINCT` leaves out the repeats. |
| 11.7 WHERE: choosing rows | `WHERE` keeps the rows for which its condition is true; `=` and `<>` test equal and not equal, `AND` needs both conditions, `OR` needs one, and brackets go round the `OR`. |
| 11.8 Lists, ranges and patterns: IN, BETWEEN, LIKE | `IN` tests a list, `BETWEEN` tests a range with both ends included, and `LIKE` tests a pattern, where `%` is any number of characters and `_` is exactly one. |
| 11.9 NULL in a condition | test a missing value with `IS NULL` or `IS NOT NULL`; `= NULL` and `<> NULL` find nothing. |
| 11.10 ORDER BY: sorting the result | `ORDER BY` stands last and sorts the result; `ASC` is the default, `DESC` turns it round, and a second column decides between equal values of the first. |
| 11.11 UPDATE and DELETE: changing the data | `UPDATE … SET … WHERE` changes values, `DELETE FROM … WHERE` removes rows, and without `WHERE` both work on every row. |
