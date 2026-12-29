# Chapter 12: SQL 2: find and correct the error (6)

*Chapter 12 · Questions (online). Two marks each, on the tables of the store. Say what is wrong, and write the query correctly. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** *Meant:* The number of customers in each city. [2] *(E · 12.2)*

```sql
SELECT City, COUNT(Name)
FROM CUSTOMER
GROUP BY Name;
```

??? success "Answer"

    ```sql
    SELECT City, COUNT(*)
    FROM CUSTOMER
    GROUP BY City;
    ```

    ```text
    +---------+----------+
    | City    | COUNT(*) |
    +---------+----------+
    | Kochi   |        1 |
    | Delhi   |        1 |
    | Pune    |        2 |
    | Kolkata |        1 |
    +---------+----------+
    4 rows in set
    ```

    "In each city": the groups are made by `City`, the column that stands after `SELECT`. MySQL refuses the wrong query, because the two Alices live in different cities.

**Q2.** *Meant:* The products of which more than 2 pieces were ordered. [2] *(E · 12.3)*

```sql
SELECT PCode, SUM(Qty)
FROM ORDERS
WHERE SUM(Qty) > 2
GROUP BY PCode;
```

??? success "Answer"

    ```sql
    SELECT PCode, SUM(Qty)
    FROM ORDERS
    GROUP BY PCode
    HAVING SUM(Qty) > 2;
    ```

    ```text
    +-------+----------+
    | PCode | SUM(Qty) |
    +-------+----------+
    | P201  |        3 |
    | P202  |        3 |
    +-------+----------+
    2 rows in set
    ```

    A sum belongs to a group, so the condition goes into `HAVING`, after `GROUP BY`.

**Q3.** *Meant:* How many pieces were ordered in all. [2] *(M · 12.1)*

```sql
SELECT COUNT(Qty)
FROM ORDERS;
```

??? success "Answer"

    ```sql
    SELECT SUM(Qty)
    FROM ORDERS;
    ```

    ```text
    +----------+
    | SUM(Qty) |
    +----------+
    |       10 |
    +----------+
    1 row in set
    ```

    `COUNT` tells how many values there are: 6. The pieces must be added: 10. **There is no error message,** so you must know what the number means.

**Q4.** *Meant:* The highest price of each category, the lowest of them first. [2] *(E · 12.3)*

```sql
SELECT Category, MAX(Price)
FROM PRODUCT
ORDER BY MAX(Price)
GROUP BY Category;
```

??? success "Answer"

    ```sql
    SELECT Category, MAX(Price)
    FROM PRODUCT
    GROUP BY Category
    ORDER BY MAX(Price);
    ```

    ```text
    +----------+------------+
    | Category | MAX(Price) |
    +----------+------------+
    | T-shirt  |        899 |
    | Jeans    |       1799 |
    | Jacket   |       2499 |
    +----------+------------+
    3 rows in set
    ```

    `ORDER BY` is always the last clause.

**Q5.** *Meant:* Each product that was ordered, with the date. [2] *(E · 12.5)*

```sql
SELECT PName, ODate
FROM PRODUCT, ORDERS
WHERE PCode = PCode;
```

??? success "Answer"

    ```sql
    SELECT PName, ODate
    FROM PRODUCT, ORDERS
    WHERE PRODUCT.PCode = ORDERS.PCode;
    ```

    ```text
    +-----------------+------------+
    | PName           | ODate      |
    +-----------------+------------+
    | Plain T-shirt   | 2026-11-02 |
    | Slim Jeans      | 2026-11-05 |
    | Rain Jacket     | 2026-11-05 |
    | Printed T-shirt | 2026-11-09 |
    | Plain T-shirt   | 2026-11-14 |
    | Polo T-shirt    | 2026-11-20 |
    +-----------------+------------+
    6 rows in set
    ```

    `PCode` stands in both tables, so each needs the name of its table and a dot.

**Q6.** *Meant:* How many pieces each customer has ordered. [2] *(H · 12.5, 12.7)*

```sql
SELECT Name, SUM(Qty)
FROM CUSTOMER, ORDERS
GROUP BY Name;
```

??? success "Answer"

    ```sql
    SELECT Name, SUM(Qty)
    FROM CUSTOMER, ORDERS
    WHERE CUSTOMER.CustID = ORDERS.CustID
    GROUP BY Name;
    ```

    ```text
    +-------+----------+
    | Name  | SUM(Qty) |
    +-------+----------+
    | Alice |        3 |
    | Carol |        3 |
    | Dave  |        1 |
    +-------+----------+
    3 rows in set
    ```

    The join condition is missing. MySQL adds up the pieces of **all** orders for every customer, and gives no error. Even Bob, who ordered nothing, gets 10 pieces, and Alice gets 20, because two customers have this name.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
