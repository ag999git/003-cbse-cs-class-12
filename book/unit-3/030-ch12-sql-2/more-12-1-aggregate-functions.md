# Online for 12.1: the five functions

*Chapter 12 · section 12.1. Fifteen questions of the store's owner. Each is answered by one row.*

## Practice: the owner's fifteen questions

For each question: choose the function, write the query, and **say the answer** from the tables. Then open ours. You can also type your query on the page [Try a query with groups and joins](try-groups-and-joins.md).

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

### Without NULL

**1.** "How many products do we sell?"

??? success "Answer"

    ```sql
    SELECT COUNT(*) FROM PRODUCT;
    ```

    ```text
    +----------+
    | COUNT(*) |
    +----------+
    |        6 |
    +----------+
    1 row in set
    ```

    "How many" means `COUNT`. Every row is one product.

**2.** "What does our dearest product cost?"

??? success "Answer"

    ```sql
    SELECT MAX(Price) FROM PRODUCT;
    ```

    ```text
    +------------+
    | MAX(Price) |
    +------------+
    |       2499 |
    +------------+
    1 row in set
    ```

    Only the price is asked for, not the name.

**3.** "What does our cheapest pair of jeans cost?"

??? success "Answer"

    ```sql
    SELECT MIN(Price) FROM PRODUCT
    WHERE Category = 'Jeans';
    ```

    ```text
    +------------+
    | MIN(Price) |
    +------------+
    |       1499 |
    +------------+
    1 row in set
    ```

    `WHERE` works first: only the two pairs of jeans reach the function.

**4.** "I buy one piece of everything. What do I pay?"

??? success "Answer"

    ```sql
    SELECT SUM(Price) FROM PRODUCT;
    ```

    ```text
    +------------+
    | SUM(Price) |
    +------------+
    |       7894 |
    +------------+
    1 row in set
    ```

    All six prices are added.

**5.** "What does a T-shirt cost on average? Heading: `Average`."

??? success "Answer"

    ```sql
    SELECT AVG(Price) AS Average FROM PRODUCT
    WHERE Category = 'T-shirt';
    ```

    ```text
    +----------+
    | Average  |
    +----------+
    | 699.0000 |
    +----------+
    1 row in set
    ```

    (499 + 699 + 899) ÷ 3 = 699. MySQL shows an average with four places after the point.

**6.** "How many orders came in from 9 November on?"

??? success "Answer"

    ```sql
    SELECT COUNT(*) FROM ORDERS
    WHERE ODate >= '2026-11-09';
    ```

    ```text
    +----------+
    | COUNT(*) |
    +----------+
    |        3 |
    +----------+
    1 row in set
    ```

    Orders 5004, 5005 and 5006. "From … on" includes the day itself.

**7.** "How many pieces were ordered in all?"

??? success "Answer"

    ```sql
    SELECT SUM(Qty) FROM ORDERS;
    ```

    ```text
    +----------+
    | SUM(Qty) |
    +----------+
    |       10 |
    +----------+
    1 row in set
    ```

    **Careful:** `COUNT(*)` gives 6, the number of orders. The pieces must be added.

**8.** "On which day did the first order come, and on which the last?"

??? success "Answer"

    ```sql
    SELECT MIN(ODate), MAX(ODate) FROM ORDERS;
    ```

    ```text
    +------------+------------+
    | MIN(ODate) | MAX(ODate) |
    +------------+------------+
    | 2026-11-02 | 2026-11-20 |
    +------------+------------+
    1 row in set
    ```

    `MIN` and `MAX` work on dates too: the earliest and the latest.

**9.** "How many different products were ordered?"

??? success "Answer"

    ```sql
    SELECT COUNT(DISTINCT PCode) FROM ORDERS;
    ```

    ```text
    +-----------------------+
    | COUNT(DISTINCT PCode) |
    +-----------------------+
    |                     5 |
    +-----------------------+
    1 row in set
    ```

    Six orders, but P201 was ordered twice.

**10.** "How many pieces of P201 did we sell, and in how many orders?"

??? success "Answer"

    ```sql
    SELECT SUM(Qty), COUNT(*) FROM ORDERS
    WHERE PCode = 'P201';
    ```

    ```text
    +----------+----------+
    | SUM(Qty) | COUNT(*) |
    +----------+----------+
    |        3 |        2 |
    +----------+----------+
    1 row in set
    ```

    Two functions in one query: 2 + 1 pieces, in 2 orders.

### With a NULL in the column

**11.** "How many customers gave us an e-mail address?"

??? success "Answer"

    ```sql
    SELECT COUNT(Email) FROM CUSTOMER;
    ```

    ```text
    +--------------+
    | COUNT(Email) |
    +--------------+
    |            3 |
    +--------------+
    1 row in set
    ```

    `COUNT(Email)` passes over the NULLs of Bob and the second Alice.

**12.** "And how many did not?"

??? success "Answer"

    ```sql
    SELECT COUNT(*) FROM CUSTOMER
    WHERE Email IS NULL;
    ```

    ```text
    +----------+
    | COUNT(*) |
    +----------+
    |        2 |
    +----------+
    1 row in set
    ```

    Here the rows are counted, so `COUNT(*)`. **Careful:** `COUNT(Email)` with this condition gives 0, because every address that is left is NULL.

**13.** "How many orders came from customers with an account?"

??? success "Answer"

    ```sql
    SELECT COUNT(CustID) FROM ORDERS;
    ```

    ```text
    +---------------+
    | COUNT(CustID) |
    +---------------+
    |             5 |
    +---------------+
    1 row in set
    ```

    The guest's order 5004 has NULL in `CustID`.

**14.** "How many different customers have ordered something?"

??? success "Answer"

    ```sql
    SELECT COUNT(DISTINCT CustID) FROM ORDERS;
    ```

    ```text
    +------------------------+
    | COUNT(DISTINCT CustID) |
    +------------------------+
    |                      3 |
    +------------------------+
    1 row in set
    ```

    C101, C103 and C104. NULL is not counted as a value of its own.

**15.** "Look only at 9 November. What do `COUNT(*)` and `COUNT(CustID)` give?"

??? success "Answer"

    ```sql
    SELECT COUNT(*), COUNT(CustID) FROM ORDERS
    WHERE ODate = '2026-11-09';
    ```

    ```text
    +----------+---------------+
    | COUNT(*) | COUNT(CustID) |
    +----------+---------------+
    |        1 |             0 |
    +----------+---------------+
    1 row in set
    ```

    One order, but no customer number: the order is the guest's.

**Which function?** "How many" is `COUNT`; "in all" or "total" is `SUM`; "on average" is `AVG`; "most", "last" or "dearest" is `MAX`; "least", "first" or "cheapest" is `MIN`.

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
