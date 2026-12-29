# Try a SELECT query

*Chapter 11 · sections 11.6 to 11.10. Type a query and see its result, here in your browser. Nothing to install; it works on a phone too.*

## Try it

<div class="c11box" id="c11-try" data-base="../../../assets/javascripts/">
<noscript>This page needs JavaScript.</noscript>
</div>

**Examples.** Press one: it is put into the box and run. Then change something in it, and run it again.

<p><button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT Price, PName FROM PRODUCT;">Chosen columns</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT PName, Price - 50 AS Offer&#10;FROM PRODUCT;">A calculation with a heading</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT DISTINCT Category&#10;FROM PRODUCT;">No repeats</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT PName, Price FROM PRODUCT&#10;WHERE Category = &#x27;T-shirt&#x27;&#10;  AND Price &lt; 800;">Two conditions</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT Name, City FROM CUSTOMER&#10;WHERE City IN (&#x27;Kochi&#x27;, &#x27;Pune&#x27;);">A list</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT PName, Price FROM PRODUCT&#10;WHERE Price BETWEEN 699 AND 1499;">A range</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT PName FROM PRODUCT&#10;WHERE PName LIKE &#x27;P%&#x27;;">A pattern</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT CustID, Name FROM CUSTOMER&#10;WHERE Email IS NULL;">Missing values</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT PName, Price FROM PRODUCT&#10;ORDER BY Price DESC;">Sorted</button> <button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="SELECT * FORM PRODUCT;">A mistake</button></p>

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

**1.** The name and size of every product.

??? success "Answer"

    ```sql
    SELECT PName, Size FROM PRODUCT;
    ```

    ```text
    +-----------------+------+
    | PName           | Size |
    +-----------------+------+
    | Plain T-shirt   | M    |
    | Printed T-shirt | L    |
    | Polo T-shirt    | XL   |
    | Slim Jeans      | M    |
    | Black Jeans     | L    |
    | Rain Jacket     | L    |
    +-----------------+------+
    6 rows in set
    ```

**2.** The orders of customer C101.

??? success "Answer"

    ```sql
    SELECT * FROM ORDERS
    WHERE CustID = 'C101';
    ```

    ```text
    +---------+--------+-------+------+------------+
    | OrderNo | CustID | PCode | Qty  | ODate      |
    +---------+--------+-------+------+------------+
    |    5001 | C101   | P201  |    2 | 2026-11-02 |
    |    5003 | C101   | P206  |    1 | 2026-11-05 |
    +---------+--------+-------+------+------------+
    2 rows in set
    ```

**3.** The names of the customers who gave an e-mail address, from A to Z.

??? success "Answer"

    ```sql
    SELECT Name FROM CUSTOMER
    WHERE Email IS NOT NULL
    ORDER BY Name;
    ```

    ```text
    +-------+
    | Name  |
    +-------+
    | Alice |
    | Carol |
    | Dave  |
    +-------+
    3 rows in set
    ```

**4.** The jeans and the jackets, the dearest first: name and price.

??? success "Answer"

    ```sql
    SELECT PName, Price FROM PRODUCT
    WHERE Category IN ('Jeans', 'Jacket')
    ORDER BY Price DESC;
    ```

    ```text
    +-------------+-------+
    | PName       | Price |
    +-------------+-------+
    | Rain Jacket |  2499 |
    | Black Jeans |  1799 |
    | Slim Jeans  |  1499 |
    +-------------+-------+
    3 rows in set
    ```

**5.** The price of every T-shirt with 5% added. Heading: `NewPrice`.

??? success "Answer"

    ```sql
    SELECT PName, Price + Price * 5 / 100 AS NewPrice
    FROM PRODUCT
    WHERE Category = 'T-shirt';
    ```

    ```text
    +-----------------+----------+
    | PName           | NewPrice |
    +-----------------+----------+
    | Plain T-shirt   | 523.9500 |
    | Printed T-shirt | 733.9500 |
    | Polo T-shirt    | 943.9500 |
    +-----------------+----------+
    3 rows in set
    ```

More tasks: the practice of [11.6](more-11-6-select.md), [11.7](more-11-7-where.md), [11.8](more-11-8-in-between-like.md) and [11.10](more-11-10-order-by.md).

## What this page can do, and what it cannot

- It knows **`SELECT` on one table**, as in Chapter 11: calculations, `AS`, `DISTINCT`, `WHERE` with all its operators, `ORDER BY`.
- It does **not** change the tables: for `INSERT`, `UPDATE`, `DELETE` and the commands of 11.3 and 11.4 you need [MySQL itself](../../get-started/where-will-i-type-sql.md).
- Inside this page works a small free database program, SQLite (by way of sql.js), not MySQL. We compared the two on more than 200 queries, and made this page answer as MySQL does. If you ever see a difference, believe MySQL.

<script type="application/json" id="c11-store">{"CUSTOMER": [["C101", "Alice", "9000000101", "alice@example.com", "Kochi"], ["C102", "Bob", "9000000102", null, "Delhi"], ["C103", "Carol", "9000000103", "carol@example.com", "Pune"], ["C104", "Dave", "9000000104", "dave@example.com", "Kolkata"], ["C105", "Alice", "9000000105", null, "Pune"]], "PRODUCT": [["P201", "Plain T-shirt", "T-shirt", "M", 499], ["P202", "Printed T-shirt", "T-shirt", "L", 699], ["P203", "Polo T-shirt", "T-shirt", "XL", 899], ["P204", "Slim Jeans", "Jeans", "M", 1499], ["P205", "Black Jeans", "Jeans", "L", 1799], ["P206", "Rain Jacket", "Jacket", "L", 2499]], "ORDERS": [[5001, "C101", "P201", 2, "2026-11-02"], [5002, "C103", "P204", 1, "2026-11-05"], [5003, "C101", "P206", 1, "2026-11-05"], [5004, null, "P202", 3, "2026-11-09"], [5005, "C104", "P201", 1, "2026-11-14"], [5006, "C103", "P203", 2, "2026-11-20"]]}</script>
<script src="../../../assets/javascripts/sqljs/sql-wasm.js"></script>
<script src="../../../assets/javascripts/ch11-select.js"></script>
<script src="../../../assets/javascripts/ch11-try.js"></script>
