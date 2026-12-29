# Online for 11.8: lists, ranges and patterns

*Chapter 11 · section 11.8. Test your own patterns, and then write fifteen conditions with `IN`, `BETWEEN` and `LIKE`.*

## See it: which names fit the pattern?

Type a pattern, with `%` and `_`. The names that fit light up. Under each of them you see what every sign of your pattern stands for.

<div class="c11box" id="c11-like">
<noscript>This part needs JavaScript. The picture below reads five patterns.</noscript>
</div>

![Five patterns and what each finds](../../assets/images/ch11/c11-like-v1.png){ width="680" }

*Figure 11.6 of the book, larger.*

**What to try**

1. `P%`, then `%P`, then `%P%`. Where must the P stand each time?
2. `_a%` in the names of the customers. Why is Alice not there?
3. `____` (four underscores), and then `_ _ _ _` with gaps. The second finds nobody: a space is a character too.
4. `Alice` without any sign. A pattern without `%` and `_` is the same as `=`.
5. `%`. It fits every text, also an empty one. It does not fit NULL.

## Practice: fifteen conditions

Write the **condition**, that is the part after `WHERE`. The answer shows the whole query and its rows.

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

### Lists: IN

**1.** The customers from Delhi or Kolkata.

??? success "Answer"

    ```sql
    SELECT CustID, Name, City FROM CUSTOMER
    WHERE City IN ('Delhi', 'Kolkata');
    ```

    ```text
    +--------+------+---------+
    | CustID | Name | City    |
    +--------+------+---------+
    | C102   | Bob  | Delhi   |
    | C104   | Dave | Kolkata |
    +--------+------+---------+
    2 rows in set
    ```

    Each text has its own quotes: not `'Delhi, Kolkata'`.

**2.** The products of size S, M or XL.

??? success "Answer"

    ```sql
    SELECT PName, Size FROM PRODUCT
    WHERE Size IN ('S', 'M', 'XL');
    ```

    ```text
    +---------------+------+
    | PName         | Size |
    +---------------+------+
    | Plain T-shirt | M    |
    | Polo T-shirt  | XL   |
    | Slim Jeans    | M    |
    +---------------+------+
    3 rows in set
    ```

    No product has size S. That is no error.

**3.** The products that are neither T-shirts nor jeans.

??? success "Answer"

    ```sql
    SELECT PName, Category FROM PRODUCT
    WHERE Category NOT IN ('T-shirt', 'Jeans');
    ```

    ```text
    +-------------+----------+
    | PName       | Category |
    +-------------+----------+
    | Rain Jacket | Jacket   |
    +-------------+----------+
    1 row in set
    ```

    "Neither … nor" is `NOT IN`.

**4.** The orders for P201 or P203.

??? success "Answer"

    ```sql
    SELECT OrderNo, PCode FROM ORDERS
    WHERE PCode IN ('P201', 'P203');
    ```

    ```text
    +---------+-------+
    | OrderNo | PCode |
    +---------+-------+
    |    5001 | P201  |
    |    5005 | P201  |
    |    5006 | P203  |
    +---------+-------+
    3 rows in set
    ```

    P201 was ordered twice.

**5.** The orders 5001, 5004 and 5006.

??? success "Answer"

    ```sql
    SELECT OrderNo, Qty FROM ORDERS
    WHERE OrderNo IN (5001, 5004, 5006);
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

    Numbers have no quotes. The question says "and", but one order has only one number: it is a list.

### Ranges: BETWEEN

**6.** The products that cost from ₹899 to ₹1799.

??? success "Answer"

    ```sql
    SELECT PName, Price FROM PRODUCT
    WHERE Price BETWEEN 899 AND 1799;
    ```

    ```text
    +--------------+-------+
    | PName        | Price |
    +--------------+-------+
    | Polo T-shirt |   899 |
    | Slim Jeans   |  1499 |
    | Black Jeans  |  1799 |
    +--------------+-------+
    3 rows in set
    ```

    Both ends are included, and here both ends are found.

**7.** The orders of the first five days of November 2026.

??? success "Answer"

    ```sql
    SELECT OrderNo, ODate FROM ORDERS
    WHERE ODate BETWEEN '2026-11-01'
      AND '2026-11-05';
    ```

    ```text
    +---------+------------+
    | OrderNo | ODate      |
    +---------+------------+
    |    5001 | 2026-11-02 |
    |    5002 | 2026-11-05 |
    |    5003 | 2026-11-05 |
    +---------+------------+
    3 rows in set
    ```

    The dates stand in quotes, the year first.

**8.** The orders of 2 or 3 pieces.

??? success "Answer"

    ```sql
    SELECT OrderNo, Qty FROM ORDERS
    WHERE Qty BETWEEN 2 AND 3;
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

    `Qty IN (2, 3)` finds the same, because a quantity is a whole number.

**9.** The products that cost less than ₹500 or more than ₹2000.

??? success "Answer"

    ```sql
    SELECT PName, Price FROM PRODUCT
    WHERE Price NOT BETWEEN 500 AND 2000;
    ```

    ```text
    +---------------+-------+
    | PName         | Price |
    +---------------+-------+
    | Plain T-shirt |   499 |
    | Rain Jacket   |  2499 |
    +---------------+-------+
    2 rows in set
    ```

    `NOT` turns the range round. The ends 500 and 2000 would **not** be found.

**10.** The customers C102 to C104.

??? success "Answer"

    ```sql
    SELECT CustID, Name, City FROM CUSTOMER
    WHERE CustID BETWEEN 'C102' AND 'C104';
    ```

    ```text
    +--------+-------+---------+
    | CustID | Name  | City    |
    +--------+-------+---------+
    | C102   | Bob   | Delhi   |
    | C103   | Carol | Pune    |
    | C104   | Dave  | Kolkata |
    +--------+-------+---------+
    3 rows in set
    ```

    Text has a range too, in the order of the alphabet.

### Patterns: LIKE

**11.** The products whose name ends with `Jeans`.

??? success "Answer"

    ```sql
    SELECT PName, Price FROM PRODUCT
    WHERE PName LIKE '%Jeans';
    ```

    ```text
    +-------------+-------+
    | PName       | Price |
    +-------------+-------+
    | Slim Jeans  |  1499 |
    | Black Jeans |  1799 |
    +-------------+-------+
    2 rows in set
    ```

    The known part is at the end, so `%` stands first.

**12.** The customers whose name has exactly five letters.

??? success "Answer"

    ```sql
    SELECT CustID, Name, City FROM CUSTOMER
    WHERE Name LIKE '_____';
    ```

    ```text
    +--------+-------+-------+
    | CustID | Name  | City  |
    +--------+-------+-------+
    | C101   | Alice | Kochi |
    | C103   | Carol | Pune  |
    | C105   | Alice | Pune  |
    +--------+-------+-------+
    3 rows in set
    ```

    Five underscores, without gaps. In an examination add in words: "five underscores".

**13.** The customers whose name has an `o` as the second letter.

??? success "Answer"

    ```sql
    SELECT CustID, Name, City FROM CUSTOMER
    WHERE Name LIKE '_o%';
    ```

    ```text
    +--------+------+-------+
    | CustID | Name | City  |
    +--------+------+-------+
    | C102   | Bob  | Delhi |
    +--------+------+-------+
    1 row in set
    ```

    One underscore holds the first place.

**14.** The products with `in` anywhere in the name.

??? success "Answer"

    ```sql
    SELECT PName, Price FROM PRODUCT
    WHERE PName LIKE '%in%';
    ```

    ```text
    +-----------------+-------+
    | PName           | Price |
    +-----------------+-------+
    | Plain T-shirt   |   499 |
    | Printed T-shirt |   699 |
    | Rain Jacket     |  2499 |
    +-----------------+-------+
    3 rows in set
    ```

    Pla**in**, Pr**in**ted, Ra**in**: `%` on both sides.

**15.** The customers from a city that begins with K and ends with a.

??? success "Answer"

    ```sql
    SELECT CustID, Name, City FROM CUSTOMER
    WHERE City LIKE 'K%a';
    ```

    ```text
    +--------+------+---------+
    | CustID | Name | City    |
    +--------+------+---------+
    | C104   | Dave | Kolkata |
    +--------+------+---------+
    1 row in set
    ```

    Kolkata. Kochi begins with K, but it ends with i.


<script type="application/json" id="c11-names">{"PRODUCT: PName": ["Plain T-shirt", "Printed T-shirt", "Polo T-shirt", "Slim Jeans", "Black Jeans", "Rain Jacket"], "PRODUCT: Size": ["M", "L", "XL", "M", "L", "L"], "CUSTOMER: Name": ["Alice", "Bob", "Carol", "Dave", "Alice"], "CUSTOMER: City": ["Kochi", "Delhi", "Pune", "Kolkata", "Pune"], "CUSTOMER: Email": ["alice@example.com", null, "carol@example.com", "dave@example.com", null]}</script>
<script src="../../../assets/javascripts/ch11-see.js"></script>

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
