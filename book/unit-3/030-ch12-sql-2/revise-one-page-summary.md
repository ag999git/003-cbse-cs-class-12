# Chapter 12: SQL 2: one-page summary

*Chapter 12 · Practise and revise. The whole chapter on one page, in the book's own words. Read it the evening before the paper.*

## Learn these by heart

- `MAX( )` `MIN( )` `SUM( )` `AVG( )` `COUNT( )`
- `COUNT(*)` counts every row; `COUNT(x)` counts the rows in which `x` has a value
- The order of the clauses: `SELECT`, `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `ORDER BY`
- `WHERE` chooses rows; `HAVING` chooses groups
- Cartesian product: `FROM A, B`; rows multiplied, columns added
- Equi-join: `FROM A, B WHERE A.x = B.x`; common column twice
- Natural join: `FROM A NATURAL JOIN B`; common column once

## Map 1: the order of the clauses

![The order in which MySQL works out a query with WHERE, GROUP BY, HAVING and ORDER BY](../../assets/images/ch12/c12-order-v1.png){ width="680" }

*You write `SELECT` first, but MySQL works it out almost last (Figure 12.2 of the book).*

## Map 2: three ways to put two tables together

| | Cartesian product | Equi-join | Natural join |
|---|---|---|---|
| Written with | `FROM A, B` | `FROM A, B WHERE A.x = B.x` | `FROM A NATURAL JOIN B` |
| Keeps | every pair | the pairs in which the named columns are equal | the pairs in which the columns with the same name are equal |
| The common column | shown twice | shown twice | shown **once** |
| Rows for `CUSTOMER` and `ORDERS` | 30 | 5 | 5 |
| Columns with `SELECT *` | 10 | 10 | 9 |

## Two tables: three questions before you write

- **Which tables?** Find the table of every column that the task names. If all of them are in one table, you need no join.
- **Which common column?** It gives the join condition, or the natural join.
- **Which rows, and then?** Add the other conditions with `AND`. Then come `GROUP BY` and `ORDER BY`, as always.

## Do not mix them up

| The pair | The first | The second |
|---|---|---|
| `COUNT(*)` and `COUNT(column)` | counts rows | counts values, without NULL |
| `COUNT` and `SUM` | how many | how much in all |
| `WHERE` and `HAVING` | tests rows, before the grouping | tests groups, after it |
| `GROUP BY` and `ORDER BY` | makes one row for each group | sorts the rows of the result |
| `DISTINCT` and `GROUP BY` | shows each value once | shows each value once, with a count or total beside it |
| Degree and cardinality of a product | added | multiplied |
| Equi-join and natural join | you write the condition; common column twice | no condition; common column once |

## Every section in one line

| Section | In one line |
| --- | --- |
| 12.1 Aggregate functions | `MAX`, `MIN`, `SUM`, `AVG` and `COUNT` make one answer from many rows; they leave out NULL, and only `COUNT(*)` counts every row, NULL or not. |
| 12.2 GROUP BY: one answer for each group | `GROUP BY` puts the rows with the same value together and gives one row for each group; "each" in the question names its column. |
| 12.3 HAVING: choosing groups | `WHERE` chooses rows before the grouping, and `HAVING` chooses groups after it; a condition with an aggregate function belongs in `HAVING`. |
| 12.4 The cartesian product: every pair | the cartesian product pairs every row with every row; rows are multiplied, columns are added. |
| 12.5 Equi-join: the pairs that match | an equi-join keeps the pairs whose common column is equal; write `Table.Column` for a column that is in both tables, and never forget the join condition. |
| 12.6 Natural join: the common column once | a natural join compares every column with the same name in both tables, and shows it once. |
| 12.7 Queries on two tables | find the tables, then the common column, then the rows; after the join, a query goes on as on one table. |
