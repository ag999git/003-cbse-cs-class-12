# Online for 11.6: asking for data

*Chapter 11 · section 11.6. Fifteen questions of a store manager. Each is answered by one query.*

## Try it: a SELECT query in your browser

[Try a SELECT query](try-a-select-query.md) opens a page with the store's three tables and a box for your query. There is nothing to install. Keep it open in a second tab while you work through the fifteen questions.

## Practice: the manager's fifteen questions

Write the query first. Then compare it with the answer: the columns, their order and the heading.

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

**1.** "Give me the names and the cities of all our customers."

??? success "Answer"

    ```sql
    SELECT Name, City FROM CUSTOMER;
    ```

    ```text
    +-------+---------+
    | Name  | City    |
    +-------+---------+
    | Alice | Kochi   |
    | Bob   | Delhi   |
    | Carol | Pune    |
    | Dave  | Kolkata |
    | Alice | Pune    |
    +-------+---------+
    5 rows in set
    ```

    Two columns, with a comma between them.

**2.** "Show me everything about the orders."

??? success "Answer"

    ```sql
    SELECT * FROM ORDERS;
    ```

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
    6 rows in set
    ```

    The star stands for all the columns.

**3.** "I want a list of the products: first the category, then the name, then the size."

??? success "Answer"

    ```sql
    SELECT Category, PName, Size FROM PRODUCT;
    ```

    ```text
    +----------+-----------------+------+
    | Category | PName           | Size |
    +----------+-----------------+------+
    | T-shirt  | Plain T-shirt   | M    |
    | T-shirt  | Printed T-shirt | L    |
    | T-shirt  | Polo T-shirt    | XL   |
    | Jeans    | Slim Jeans      | M    |
    | Jeans    | Black Jeans     | L    |
    | Jacket   | Rain Jacket     | L    |
    +----------+-----------------+------+
    6 rows in set
    ```

    The columns come in the order in which you write them, not in the order of the table.

**4.** "A telephone list: name and phone number. The second heading shall be `Contact`."

??? success "Answer"

    ```sql
    SELECT Name, Phone AS Contact FROM CUSTOMER;
    ```

    ```text
    +-------+------------+
    | Name  | Contact    |
    +-------+------------+
    | Alice | 9000000101 |
    | Bob   | 9000000102 |
    | Carol | 9000000103 |
    | Dave  | 9000000104 |
    | Alice | 9000000105 |
    +-------+------------+
    5 rows in set
    ```

    `AS` gives the heading. The column in the table is still called `Phone`.

**5.** "What would every product cost if it were ₹100 dearer? Heading: `New`."

??? success "Answer"

    ```sql
    SELECT PName, Price + 100 AS New FROM PRODUCT;
    ```

    ```text
    +-----------------+------+
    | PName           | New  |
    +-----------------+------+
    | Plain T-shirt   |  599 |
    | Printed T-shirt |  799 |
    | Polo T-shirt    |  999 |
    | Slim Jeans      | 1599 |
    | Black Jeans     | 1899 |
    | Rain Jacket     | 2599 |
    +-----------------+------+
    6 rows in set
    ```

    The prices in the table do not change.

**6.** "And what is half of every price? Heading: `Half`."

??? success "Answer"

    ```sql
    SELECT PName, Price / 2 AS Half FROM PRODUCT;
    ```

    ```text
    +-----------------+-----------+
    | PName           | Half      |
    +-----------------+-----------+
    | Plain T-shirt   |  249.5000 |
    | Printed T-shirt |  349.5000 |
    | Polo T-shirt    |  449.5000 |
    | Slim Jeans      |  749.5000 |
    | Black Jeans     |  899.5000 |
    | Rain Jacket     | 1249.5000 |
    +-----------------+-----------+
    6 rows in set
    ```

    After `/`, MySQL shows four places after the decimal point.

**7.** "What do three pieces of each product cost? Heading: `Three`."

??? success "Answer"

    ```sql
    SELECT PName, Price * 3 AS Three FROM PRODUCT;
    ```

    ```text
    +-----------------+-------+
    | PName           | Three |
    +-----------------+-------+
    | Plain T-shirt   |  1497 |
    | Printed T-shirt |  2097 |
    | Polo T-shirt    |  2697 |
    | Slim Jeans      |  4497 |
    | Black Jeans     |  5397 |
    | Rain Jacket     |  7497 |
    +-----------------+-------+
    6 rows in set
    ```

    The sign for "times" is `*`, as in Python.

**8.** "Show me name, price, and how many rupees a discount of 10% would be. Heading: `Discount`."

??? success "Answer"

    ```sql
    SELECT PName, Price, Price * 10 / 100 AS Discount
    FROM PRODUCT;
    ```

    ```text
    +-----------------+-------+----------+
    | PName           | Price | Discount |
    +-----------------+-------+----------+
    | Plain T-shirt   |   499 |  49.9000 |
    | Printed T-shirt |   699 |  69.9000 |
    | Polo T-shirt    |   899 |  89.9000 |
    | Slim Jeans      |  1499 | 149.9000 |
    | Black Jeans     |  1799 | 179.9000 |
    | Rain Jacket     |  2499 | 249.9000 |
    +-----------------+-------+----------+
    6 rows in set
    ```

    10% of a price is the price times 10, divided by 100. In SQL the sign `%` means the remainder, not "per cent".

**9.** "Now name and price after the discount of 10%. The heading shall be two words: `Sale Price`."

??? success "Answer"

    ```sql
    SELECT PName, Price - Price * 10 / 100 AS 'Sale Price'
    FROM PRODUCT;
    ```

    ```text
    +-----------------+------------+
    | PName           | Sale Price |
    +-----------------+------------+
    | Plain T-shirt   |   449.1000 |
    | Printed T-shirt |   629.1000 |
    | Polo T-shirt    |   809.1000 |
    | Slim Jeans      |  1349.1000 |
    | Black Jeans     |  1619.1000 |
    | Rain Jacket     |  2249.1000 |
    +-----------------+------------+
    6 rows in set
    ```

    The heading has a space, so it stands in quotes.

**10.** "Which sizes do we have? Each only once, please."

??? success "Answer"

    ```sql
    SELECT DISTINCT Size FROM PRODUCT;
    ```

    ```text
    +------+
    | Size |
    +------+
    | M    |
    | L    |
    | XL   |
    +------+
    3 rows in set
    ```

    Six products, but only three different sizes.

**11.** "Which products were ordered at all? The codes are enough, each once."

??? success "Answer"

    ```sql
    SELECT DISTINCT PCode FROM ORDERS;
    ```

    ```text
    +-------+
    | PCode |
    +-------+
    | P201  |
    | P202  |
    | P203  |
    | P204  |
    | P206  |
    +-------+
    5 rows in set
    ```

    P201 was ordered twice and is shown once. P205 is not there: nobody ordered it.

**12.** "On which days did orders come in?"

??? success "Answer"

    ```sql
    SELECT DISTINCT ODate FROM ORDERS;
    ```

    ```text
    +------------+
    | ODate      |
    +------------+
    | 2026-11-02 |
    | 2026-11-05 |
    | 2026-11-09 |
    | 2026-11-14 |
    | 2026-11-20 |
    +------------+
    5 rows in set
    ```

    Two orders came on 5 November.

**13.** "Which categories do we have in which sizes?"

??? success "Answer"

    ```sql
    SELECT DISTINCT Category, Size FROM PRODUCT;
    ```

    ```text
    +----------+------+
    | Category | Size |
    +----------+------+
    | T-shirt  | M    |
    | T-shirt  | L    |
    | T-shirt  | XL   |
    | Jeans    | M    |
    | Jeans    | L    |
    | Jacket   | L    |
    +----------+------+
    6 rows in set
    ```

    `DISTINCT` looks at both columns together. Every pair is different here, so all six rows are shown.

**14.** "How many different first names do our customers have? Show me the names."

??? success "Answer"

    ```sql
    SELECT DISTINCT Name FROM CUSTOMER;
    ```

    ```text
    +-------+
    | Name  |
    +-------+
    | Alice |
    | Bob   |
    | Carol |
    | Dave  |
    +-------+
    4 rows in set
    ```

    Four rows for five customers. **Careful:** the two Alices are two people. `DISTINCT` hides equal values, it does not find equal persons.

**15.** "We pack two pieces into a box. How many pieces of each order are left over? Show the order number, the quantity and the rest, with the heading `Loose`."

??? success "Answer"

    ```sql
    SELECT OrderNo, Qty, Qty % 2 AS Loose FROM ORDERS;
    ```

    ```text
    +---------+------+-------+
    | OrderNo | Qty  | Loose |
    +---------+------+-------+
    |    5001 |    2 |     0 |
    |    5002 |    1 |     1 |
    |    5003 |    1 |     1 |
    |    5004 |    3 |     1 |
    |    5005 |    1 |     1 |
    |    5006 |    2 |     0 |
    +---------+------+-------+
    6 rows in set
    ```

    `%` is the remainder after a division.

**The order of the rows.** Without `ORDER BY` MySQL promises no order. If your rows are the same but stand in another order, your query is right.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
