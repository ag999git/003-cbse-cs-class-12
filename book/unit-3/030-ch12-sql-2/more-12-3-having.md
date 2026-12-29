# Online for 12.3: choosing groups

*Chapter 12 · section 12.3. Try your own queries with groups, and then decide fifteen times: `WHERE` or `HAVING`?*

## Try it: GROUP BY and HAVING in your browser

[Try a query with groups and joins](try-groups-and-joins.md) opens a page with the store's three tables and a box for your query. If MySQL would refuse your query, the page shows MySQL's error.

![The order in which MySQL works out a query with WHERE, GROUP BY, HAVING and ORDER BY](../../assets/images/ch12/c12-order-v1.png){ width="680" }

*Figure 12.2 of the book, larger. WHERE works before the groups are made, HAVING after it.*

## Practice: WHERE or HAVING?

Ask one question each time: **can I test the condition on one single row?** If yes, it belongs in `WHERE`. If I need the whole group for it, it belongs in `HAVING`.

??? info "The three tables of the store (open them while you practise)"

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

**1.** The products that cost more than ₹1000.

??? success "Answer"

    **`WHERE`.** One product has one price. There are no groups at all.

    ```sql
    SELECT PName, Price FROM PRODUCT
    WHERE Price > 1000;
    ```

    ```text
    +-------------+-------+
    | PName       | Price |
    +-------------+-------+
    | Slim Jeans  |  1499 |
    | Black Jeans |  1799 |
    | Rain Jacket |  2499 |
    +-------------+-------+
    3 rows in set
    ```

**2.** The categories whose average price is more than ₹1000.

??? success "Answer"

    **`HAVING`.** An average needs the whole group.

    ```sql
    SELECT Category, AVG(Price) FROM PRODUCT
    GROUP BY Category
    HAVING AVG(Price) > 1000;
    ```

    ```text
    +----------+------------+
    | Category | AVG(Price) |
    +----------+------------+
    | Jeans    |  1649.0000 |
    | Jacket   |  2499.0000 |
    +----------+------------+
    2 rows in set
    ```

**3.** The cities with exactly one customer.

??? success "Answer"

    **`HAVING`.** You must count first.

    ```sql
    SELECT City FROM CUSTOMER
    GROUP BY City
    HAVING COUNT(*) = 1;
    ```

    ```text
    +---------+
    | City    |
    +---------+
    | Kochi   |
    | Delhi   |
    | Kolkata |
    +---------+
    3 rows in set
    ```

**4.** How many customers live in Pune?

??? success "Answer"

    **`WHERE`.** The city stands in every row. The function stands after `SELECT`, not in the condition.

    ```sql
    SELECT COUNT(*) FROM CUSTOMER
    WHERE City = 'Pune';
    ```

    ```text
    +----------+
    | COUNT(*) |
    +----------+
    |        2 |
    +----------+
    1 row in set
    ```

**5.** The codes of the products that were ordered more than once.

??? success "Answer"

    **`HAVING`.** One order does not know how many others there are.

    ```sql
    SELECT PCode FROM ORDERS
    GROUP BY PCode
    HAVING COUNT(*) > 1;
    ```

    ```text
    +-------+
    | PCode |
    +-------+
    | P201  |
    +-------+
    1 row in set
    ```

**6.** The orders of more than one piece.

??? success "Answer"

    **`WHERE`.** The words are almost the same as in 5. But `Qty` stands in each row.

    ```sql
    SELECT OrderNo, Qty FROM ORDERS
    WHERE Qty > 1;
    ```

    ```text
    +---------+------+
    | OrderNo | Qty  |
    +---------+------+
    |    5001 |    2 |
    |    5004 |    3 |
    |    5006 |    2 |
    +---------+------+
    3 rows in set
    ```

**7.** The customers who ordered more than two pieces in all.

??? success "Answer"

    **`HAVING`.** "In all" is a sum. The guest's order makes a group too, with NULL.

    ```sql
    SELECT CustID, SUM(Qty) FROM ORDERS
    GROUP BY CustID
    HAVING SUM(Qty) > 2;
    ```

    ```text
    +--------+----------+
    | CustID | SUM(Qty) |
    +--------+----------+
    | NULL   |        3 |
    | C101   |        3 |
    | C103   |        3 |
    +--------+----------+
    3 rows in set
    ```

**8.** The days with more than one order.

??? success "Answer"

    **`HAVING`.** Only 5 November.

    ```sql
    SELECT ODate, COUNT(*) FROM ORDERS
    GROUP BY ODate
    HAVING COUNT(*) > 1;
    ```

    ```text
    +------------+----------+
    | ODate      | COUNT(*) |
    +------------+----------+
    | 2026-11-05 |        2 |
    +------------+----------+
    1 row in set
    ```

**9.** The categories whose cheapest product costs less than ₹1000.

??? success "Answer"

    **`HAVING`.** "Cheapest" is `MIN`, a function on the group.

    ```sql
    SELECT Category, MIN(Price) FROM PRODUCT
    GROUP BY Category
    HAVING MIN(Price) < 1000;
    ```

    ```text
    +----------+------------+
    | Category | MIN(Price) |
    +----------+------------+
    | T-shirt  |        499 |
    +----------+------------+
    1 row in set
    ```

**10.** For each size, the number of T-shirts.

??? success "Answer"

    **`WHERE`.** The jeans and the jacket go out before the groups are made.

    ```sql
    SELECT Size, COUNT(*) FROM PRODUCT
    WHERE Category = 'T-shirt'
    GROUP BY Size;
    ```

    ```text
    +------+----------+
    | Size | COUNT(*) |
    +------+----------+
    | M    |        1 |
    | L    |        1 |
    | XL   |        1 |
    +------+----------+
    3 rows in set
    ```

**11.** The sizes in which there are at least two products.

??? success "Answer"

    **`HAVING`.** "At least two" includes the two: `>=`.

    ```sql
    SELECT Size, COUNT(*) FROM PRODUCT
    GROUP BY Size
    HAVING COUNT(*) >= 2;
    ```

    ```text
    +------+----------+
    | Size | COUNT(*) |
    +------+----------+
    | M    |        2 |
    | L    |        3 |
    +------+----------+
    2 rows in set
    ```

**12.** For each category, the number of products that cost more than ₹500.

??? success "Answer"

    **`WHERE`.** ₹500 is compared with the price of one product.

    ```sql
    SELECT Category, COUNT(*) FROM PRODUCT
    WHERE Price > 500
    GROUP BY Category;
    ```

    ```text
    +----------+----------+
    | Category | COUNT(*) |
    +----------+----------+
    | T-shirt  |        2 |
    | Jeans    |        2 |
    | Jacket   |        1 |
    +----------+----------+
    3 rows in set
    ```

**13.** The same, but only the categories in which at least two products are left.

??? success "Answer"

    **Both.** First choose the rows, then the groups. The jacket is alone in its group.

    ```sql
    SELECT Category, COUNT(*) FROM PRODUCT
    WHERE Price > 500
    GROUP BY Category
    HAVING COUNT(*) >= 2;
    ```

    ```text
    +----------+----------+
    | Category | COUNT(*) |
    +----------+----------+
    | T-shirt  |        2 |
    | Jeans    |        2 |
    +----------+----------+
    2 rows in set
    ```

**14.** For each customer with an account, the pieces ordered from 5 November on.

??? success "Answer"

    **`WHERE`.** Both conditions can be tested on one order.

    ```sql
    SELECT CustID, SUM(Qty) FROM ORDERS
    WHERE CustID IS NOT NULL
      AND ODate >= '2026-11-05'
    GROUP BY CustID;
    ```

    ```text
    +--------+----------+
    | CustID | SUM(Qty) |
    +--------+----------+
    | C101   |        1 |
    | C103   |        3 |
    | C104   |        1 |
    +--------+----------+
    3 rows in set
    ```

**15.** The first names that more than one customer has.

??? success "Answer"

    **`HAVING`.** There are two Alices.

    ```sql
    SELECT Name, COUNT(*) FROM CUSTOMER
    GROUP BY Name
    HAVING COUNT(*) > 1;
    ```

    ```text
    +-------+----------+
    | Name  | COUNT(*) |
    +-------+----------+
    | Alice |        2 |
    +-------+----------+
    1 row in set
    ```

**If you mix them up,** a function in `WHERE` gives this error:

```text
ERROR 1111 (HY000): Invalid use of group function
```

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
