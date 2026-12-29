# Try a query with groups and joins

*Chapter 12 · sections 12.1 to 12.7. Type a query and see its result, here in your browser. Nothing to install; it works on a phone too.*

## Try it

<div class="c11box" id="c11-try" data-base="../../../assets/javascripts/" data-level="12" data-start="SELECT Category, COUNT(*), AVG(Price)&#10;FROM PRODUCT&#10;GROUP BY Category;">
<noscript>This page needs JavaScript.</noscript>
</div>

**Examples.** Press one: it is put into the box and run. Then change something in it, and run it again.

<p><button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT COUNT(*), SUM(Price), AVG(Price),&#10;       MAX(Price), MIN(Price)&#10;FROM PRODUCT;">All five functions</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT COUNT(*), COUNT(Email),&#10;       COUNT(DISTINCT City)&#10;FROM CUSTOMER;">Three ways to count</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT Category, COUNT(*), AVG(Price)&#10;FROM PRODUCT&#10;GROUP BY Category;">Groups</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT City, COUNT(*) FROM CUSTOMER&#10;GROUP BY City&#10;HAVING COUNT(*) &gt; 1;">Groups with a condition</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT Category, AVG(Price) FROM PRODUCT&#10;WHERE Price &gt; 500&#10;GROUP BY Category&#10;HAVING COUNT(*) &gt; 1&#10;ORDER BY AVG(Price) DESC;">WHERE and HAVING</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT Name, OrderNo&#10;FROM CUSTOMER, ORDERS;">Every pair</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT OrderNo, Name&#10;FROM CUSTOMER, ORDERS&#10;WHERE CUSTOMER.CustID = ORDERS.CustID;">Equi-join</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT OrderNo, Name&#10;FROM CUSTOMER C JOIN ORDERS O&#10;ON C.CustID = O.CustID;">JOIN … ON</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT * FROM CUSTOMER NATURAL JOIN ORDERS;">Natural join</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT Category, SUM(Qty)&#10;FROM PRODUCT NATURAL JOIN ORDERS&#10;GROUP BY Category;">A join with groups</button></p>

**Mistakes.** These four are refused, as MySQL refuses them. Read the message, and put the query right.

<p><button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT PName, MAX(Price) FROM PRODUCT;">A name beside a function</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT Category FROM PRODUCT&#10;WHERE COUNT(*) &gt; 1&#10;GROUP BY Category;">A function in WHERE</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT Category, COUNT(*) FROM PRODUCT&#10;HAVING COUNT(*) &gt; 1&#10;GROUP BY Category;">HAVING too early</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT CustID, Name&#10;FROM CUSTOMER, ORDERS&#10;WHERE CUSTOMER.CustID = ORDERS.CustID;">Which CustID?</button></p>

## The three tables

**CUSTOMER**

```text
+--------+-------+------------+-------------------+---------+
| CustID | Name  | Phone      | Email             | City    |
+--------+-------+------------+-------------------+---------+
| C101   | Alice | 9000000101 | alice@example.com | Kochi   |
| C102   | Bob   | 9000000102 | NULL              | Delhi   |
| C103   | Carol | 9000000103 | carol@example.com | Pune    |
| C104   | Dave  | 9000000104 | dave@example.com  | Kolkata |
| C105   | Alice | 9000000105 | NULL              | Pune    |
+--------+-------+------------+-------------------+---------+
```

**PRODUCT**

```text
+-------+-----------------+----------+------+-------+
| PCode | PName           | Category | Size | Price |
+-------+-----------------+----------+------+-------+
| P201  | Plain T-shirt   | T-shirt  | M    |   499 |
| P202  | Printed T-shirt | T-shirt  | L    |   699 |
| P203  | Polo T-shirt    | T-shirt  | XL   |   899 |
| P204  | Slim Jeans      | Jeans    | M    |  1499 |
| P205  | Black Jeans     | Jeans    | L    |  1799 |
| P206  | Rain Jacket     | Jacket   | L    |  2499 |
+-------+-----------------+----------+------+-------+
```

**ORDERS**

```text
+---------+--------+-------+------+------------+
| OrderNo | CustID | PCode | Qty  | ODate      |
+---------+--------+-------+------+------------+
|    5001 | C101   | P201  |    2 | 2026-11-02 |
|    5002 | C103   | P204  |    1 | 2026-11-05 |
|    5003 | C101   | P206  |    1 | 2026-11-05 |
|    5004 | NULL   | P202  |    3 | 2026-11-09 |
|    5005 | C104   | P201  |    1 | 2026-11-14 |
|    5006 | C103   | P203  |    2 | 2026-11-20 |
+---------+--------+-------+------+------------+
```

## Five tasks

Write each query in the box above, and only then open the answer.

**1.** The number of products in each size.

??? success "Answer"

    ```sql
    SELECT Size, COUNT(*) FROM PRODUCT
    GROUP BY Size;
    ```

    ```text
    +------+----------+
    | Size | COUNT(*) |
    +------+----------+
    | M    |        2 |
    | L    |        3 |
    | XL   |        1 |
    +------+----------+
    3 rows in set
    ```

**2.** The categories whose dearest product costs more than ₹1000, with that price.

??? success "Answer"

    ```sql
    SELECT Category, MAX(Price) FROM PRODUCT
    GROUP BY Category
    HAVING MAX(Price) > 1000;
    ```

    ```text
    +----------+------------+
    | Category | MAX(Price) |
    +----------+------------+
    | Jeans    |       1799 |
    | Jacket   |       2499 |
    +----------+------------+
    2 rows in set
    ```

**3.** Each order number with the name of its product, sorted by the order number.

??? success "Answer"

    ```sql
    SELECT OrderNo, PName
    FROM PRODUCT, ORDERS
    WHERE PRODUCT.PCode = ORDERS.PCode
    ORDER BY OrderNo;
    ```

    ```text
    +---------+-----------------+
    | OrderNo | PName           |
    +---------+-----------------+
    |    5001 | Plain T-shirt   |
    |    5002 | Slim Jeans      |
    |    5003 | Rain Jacket     |
    |    5004 | Printed T-shirt |
    |    5005 | Plain T-shirt   |
    |    5006 | Polo T-shirt    |
    +---------+-----------------+
    6 rows in set
    ```

**4.** The names of the customers who ordered something on 5 November 2026.

??? success "Answer"

    ```sql
    SELECT Name
    FROM CUSTOMER NATURAL JOIN ORDERS
    WHERE ODate = '2026-11-05';
    ```

    ```text
    +-------+
    | Name  |
    +-------+
    | Carol |
    | Alice |
    +-------+
    2 rows in set
    ```

**5.** For each customer number, the money spent: price times quantity, added up. Heading: `Spent`. The largest first.

??? success "Answer"

    ```sql
    SELECT CustID, SUM(Price * Qty) AS Spent
    FROM PRODUCT NATURAL JOIN ORDERS
    GROUP BY CustID
    ORDER BY Spent DESC;
    ```

    ```text
    +--------+-------+
    | CustID | Spent |
    +--------+-------+
    | C101   |  3497 |
    | C103   |  3297 |
    | NULL   |  2097 |
    | C104   |   499 |
    +--------+-------+
    4 rows in set
    ```

More tasks: the practice of [12.1](more-12-1-aggregate-functions.md), [12.3](more-12-3-having.md) and [12.7](more-12-7-two-tables.md).

## What this page can do, and what it cannot

- It knows **`SELECT` on one or two tables**, as in Chapters 11 and 12: the five functions, `GROUP BY`, `HAVING`, the comma, `JOIN … ON` and `NATURAL JOIN`.
- It does **not** change the tables: for `INSERT`, `UPDATE` and the other commands you need [MySQL itself](../../get-started/where-will-i-type-sql.md).
- Inside this page works a small free database program, SQLite (by way of sql.js), not MySQL. We compared the two on more than 200 queries, and made this page answer, and refuse, as MySQL does. If you ever see a difference, believe MySQL.

<script type="application/json" id="c11-store">{"CUSTOMER": [["C101", "Alice", "9000000101", "alice@example.com", "Kochi"], ["C102", "Bob", "9000000102", null, "Delhi"], ["C103", "Carol", "9000000103", "carol@example.com", "Pune"], ["C104", "Dave", "9000000104", "dave@example.com", "Kolkata"], ["C105", "Alice", "9000000105", null, "Pune"]], "PRODUCT": [["P201", "Plain T-shirt", "T-shirt", "M", 499], ["P202", "Printed T-shirt", "T-shirt", "L", 699], ["P203", "Polo T-shirt", "T-shirt", "XL", 899], ["P204", "Slim Jeans", "Jeans", "M", 1499], ["P205", "Black Jeans", "Jeans", "L", 1799], ["P206", "Rain Jacket", "Jacket", "L", 2499]], "ORDERS": [[5001, "C101", "P201", 2, "2026-11-02"], [5002, "C103", "P204", 1, "2026-11-05"], [5003, "C101", "P206", 1, "2026-11-05"], [5004, null, "P202", 3, "2026-11-09"], [5005, "C104", "P201", 1, "2026-11-14"], [5006, "C103", "P203", 2, "2026-11-20"]]}</script>
<script src="../../../assets/javascripts/sqljs/sql-wasm.js"></script>
<script src="../../../assets/javascripts/ch11-select.js"></script>
<script src="../../../assets/javascripts/ch11-try.js"></script>
