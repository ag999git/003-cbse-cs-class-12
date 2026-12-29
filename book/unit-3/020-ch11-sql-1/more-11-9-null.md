# Online for 11.9: NULL in a condition

*Chapter 11 · section 11.9. Ten queries on a table with several NULLs. Four of them try `=` or `<>` with NULL.*

## Practice: ten queries on a table with NULLs

A small library writes one row for each book it lends.

**LOAN**

```text
+--------+-----------+----------+------------+------+
| LoanNo | Book      | Borrower | ReturnedOn | Fine |
+--------+-----------+----------+------------+------+
|      1 | Maths Fun | Alice    | 2026-11-10 | NULL |
|      2 | Space     | Bob      | NULL       | NULL |
|      3 | Space     | Carol    | 2026-11-12 |   20 |
|      4 | Rivers    | Dave     | NULL       | NULL |
|      5 | Chess     | Frank    | 2026-11-15 |    0 |
|      6 | Rivers    | NULL     | 2026-11-20 |   50 |
+--------+-----------+----------+------------+------+
```

What NULL means depends on the column. No `ReturnedOn`: the book is **still out**. No `Fine`: **nobody has decided yet**; that is not the same as a fine of 0. No `Borrower`: the name was not written down.

For each query say **which loan numbers** come in the result. Ask of every row: is the condition true, false, or not known? Only "true" counts.

??? success "The commands that make this table"

    Type this at the `mysql>` prompt, after `USE Store;`, if you want to try the queries in MySQL.

    ```sql
    CREATE TABLE LOAN (
      LoanNo INT PRIMARY KEY,
      Book VARCHAR(20) NOT NULL,
      Borrower VARCHAR(20),
      ReturnedOn DATE,
      Fine INT);
    INSERT INTO LOAN VALUES
      (1, 'Maths Fun', 'Alice', '2026-11-10', NULL),
      (2, 'Space',     'Bob',   NULL,         NULL),
      (3, 'Space',     'Carol', '2026-11-12', 20),
      (4, 'Rivers',    'Dave',  NULL,         NULL),
      (5, 'Chess',     'Frank', '2026-11-15', 0),
      (6, 'Rivers',    NULL,    '2026-11-20', 50);
    ```

**1.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE ReturnedOn IS NULL;
```

??? success "Answer"

    **Loans 2, 4.** The books that are still out.

**2.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE Fine IS NOT NULL;
```

??? success "Answer"

    **Loans 3, 5, 6.** The 0 of loan 5 is a value, so it counts.

**3.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE Fine = NULL;
```

??? success "Answer"

    **None:** MySQL answers `Empty set`. `=` cannot compare anything with NULL. No error, no rows. Right: `Fine IS NULL`.

**4.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE Borrower <> NULL;
```

??? success "Answer"

    **None:** MySQL answers `Empty set`. `<>` cannot do it either. Right: `Borrower IS NOT NULL`.

**5.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE Fine = 0;
```

??? success "Answer"

    **Loan 5.** Only the value 0. A missing fine is not 0.

**6.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE Borrower <> 'Alice';
```

??? success "Answer"

    **Loans 2, 3, 4, 5.** Loan 6 is missing: nobody knows whether the unknown borrower was Alice.

**7.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE Fine < 30;
```

??? success "Answer"

    **Loans 3, 5.** A fine that is not known is neither less than 30 nor more.

**8.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE ReturnedOn IS NULL AND Fine = NULL;
```

??? success "Answer"

    **None:** MySQL answers `Empty set`. The first half is true for loans 2 and 4, but the second half is never true. With `AND` both must be.

**9.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE Fine > 10 OR Fine IS NULL;
```

??? success "Answer"

    **Loans 1, 2, 3, 4, 6.** With `OR` one is enough: loans 3 and 6 by the first half, 1, 2 and 4 by the second.

**10.** Which loans?

```sql
SELECT LoanNo FROM LOAN
WHERE NOT (Borrower = NULL);
```

??? success "Answer"

    **None:** MySQL answers `Empty set`. The bracket is "not known" for every row, and the opposite of "not known" is still not known.

**One rule is enough:** next to the word NULL stands `IS` or `IS NOT`, never `=` or `<>`. (In `UPDATE … SET Email = NULL` the sign `=` does not compare; it stores.)

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
