# Online for 13.5: values from the user

*Chapter 13 · section 13.5. Twelve queries with values that the user types. Write each in two ways.*

## Practice: twelve queries, each in two ways {#practice}

The values are already in variables, as after `input()`. Write **two lines**: the query, and `cur.execute(...)`. Do it first with `%s`, then with `format()`.

| | `%s` | `format()` |
|---|---|---|
| Quotes round a text or a date | never | **always**: `'{}'` |
| Quotes round a number | never | never |
| How the values are given | a tuple; for one value `(x,)` | inside `format(...)` |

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
    | P201  | Plain T-shirt   | T-shirt  | M    |   450 |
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

**1.** Find the product with the code in `code`. For example: `code = "P203"`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "SELECT * FROM PRODUCT WHERE PCode = %s"
    cur.execute(query, (code,))
    ```

    **With `format()`:**

    ```python
    query = "SELECT * FROM PRODUCT WHERE PCode = '{}'"
    cur.execute(query.format(code))
    ```

    The code is a text. One value: remember the comma.

    Rows found:

    ```text
    P203 Polo T-shirt T-shirt XL 899
    ```

**2.** Find the products that cost less than `limit`. For example: `limit = 700`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "SELECT * FROM PRODUCT WHERE Price < %s"
    cur.execute(query, (limit,))
    ```

    **With `format()`:**

    ```python
    query = "SELECT * FROM PRODUCT WHERE Price < {}"
    cur.execute(query.format(limit))
    ```

    A number: no quotes in either way. The comma is still needed.

    Rows found:

    ```text
    P201 Plain T-shirt T-shirt M 499
    P202 Printed T-shirt T-shirt L 699
    ```

**3.** Find the orders of the day in `day`. For example: `day = "2026-11-05"`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "SELECT * FROM ORDERS WHERE ODate = %s"
    cur.execute(query, (day,))
    ```

    **With `format()`:**

    ```python
    query = "SELECT * FROM ORDERS WHERE ODate = '{}'"
    cur.execute(query.format(day))
    ```

    A date is written like a text.

    Rows found:

    ```text
    5002 C103 P204 1 2026-11-05
    5003 C101 P206 1 2026-11-05
    ```

**4.** Find the customers with the name in `name` in the city in `city`. For example: `name = "Alice"`, `city = "Pune"`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "SELECT * FROM CUSTOMER " \
        "WHERE Name = %s AND City = %s"
    cur.execute(query, (name, city))
    ```

    **With `format()`:**

    ```python
    query = "SELECT * FROM CUSTOMER " \
        "WHERE Name = '{}' AND City = '{}'"
    cur.execute(query.format(name, city))
    ```

    Two values, in the order of the marks.

    Rows found:

    ```text
    C105 Alice 9000000105 None Pune
    ```

**5.** Find the products of the category `cat` that cost more than `least`. For example: `cat = "T-shirt"`, `least = 600`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "SELECT * FROM PRODUCT " \
        "WHERE Category = %s AND Price > %s"
    cur.execute(query, (cat, least))
    ```

    **With `format()`:**

    ```python
    query = "SELECT * FROM PRODUCT " \
        "WHERE Category = '{}' AND Price > {}"
    cur.execute(query.format(cat, least))
    ```

    With `format()`, the text has quotes and the number has none.

    Rows found:

    ```text
    P202 Printed T-shirt T-shirt L 699
    P203 Polo T-shirt T-shirt XL 899
    ```

**6.** Find the orders from the day `first` to the day `last`. For example: `first = "2026-11-05"`, `last = "2026-11-14"`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "SELECT * FROM ORDERS " \
        "WHERE ODate BETWEEN %s AND %s"
    cur.execute(query, (first, last))
    ```

    **With `format()`:**

    ```python
    query = "SELECT * FROM ORDERS " \
        "WHERE ODate BETWEEN '{}' AND '{}'"
    cur.execute(query.format(first, last))
    ```

    `AND` belongs to `BETWEEN`; it stays in the query.

    Rows found:

    ```text
    5002 C103 P204 1 2026-11-05
    5003 C101 P206 1 2026-11-05
    5004 None P202 3 2026-11-09
    5005 C104 P201 1 2026-11-14
    ```

**7.** Delete the order with the number in `num`. For example: `num = 5002`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "DELETE FROM ORDERS WHERE OrderNo = %s"
    cur.execute(query, (num,))
    ```

    **With `format()`:**

    ```python
    query = "DELETE FROM ORDERS WHERE OrderNo = {}"
    cur.execute(query.format(num))
    ```

    A change, so `con.commit()` follows.

    `rowcount` is 1.

**8.** Change the price of the product `code` to `price`. For example: `code = "P206"`, `price = 2199`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "UPDATE PRODUCT SET Price = %s WHERE PCode = %s"
    cur.execute(query, (price, code))
    ```

    **With `format()`:**

    ```python
    query = "UPDATE PRODUCT SET Price = {} WHERE PCode = '{}'"
    cur.execute(query.format(price, code))
    ```

    **The order:** the price comes first in the query, so it comes first in the tuple.

    `rowcount` is 1.

**9.** Raise the price of all products of the category `cat` by `more` rupees. For example: `cat = "Jeans"`, `more = 100`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "UPDATE PRODUCT SET Price = Price + %s " \
        "WHERE Category = %s"
    cur.execute(query, (more, cat))
    ```

    **With `format()`:**

    ```python
    query = "UPDATE PRODUCT SET Price = Price + {} " \
        "WHERE Category = '{}'"
    cur.execute(query.format(more, cat))
    ```

    "By" 100: `Price + %s`. Again the number comes first.

    `rowcount` is 2.

**10.** Change the city of the customer `cid` to `city`. For example: `cid = "C102"`, `city = "Kochi"`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "UPDATE CUSTOMER SET City = %s WHERE CustID = %s"
    cur.execute(query, (city, cid))
    ```

    **With `format()`:**

    ```python
    query = "UPDATE CUSTOMER SET City = '{}' WHERE CustID = '{}'"
    cur.execute(query.format(city, cid))
    ```

    Two texts: two pairs of quotes with `format()`.

    `rowcount` is 1.

**11.** Add a customer. The values are in `cid`, `name`, `phone`, `email` and `city`. For example: `cid = "C106"`, `name = "Frank"`, `phone = "9000000106"`, `email = "frank@example.com"`, `city = "Delhi"`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "INSERT INTO CUSTOMER VALUES " \
        "(%s, %s, %s, %s, %s)"
    cur.execute(query, (cid, name, phone, email, city))
    ```

    **With `format()`:**

    ```python
    query = "INSERT INTO CUSTOMER VALUES " \
        "('{}', '{}', '{}', '{}', '{}')"
    cur.execute(query.format(cid, name, phone, email, city))
    ```

    Five columns, five marks, five values. The phone number has only digits, but its column is a `CHAR`: a text.

    `rowcount` is 1.

**12.** Find the products with the word in `word` anywhere in the name. For example: `word = "Jeans"`

??? success "Answer"

    **With `%s`:**

    ```python
    query = "SELECT * FROM PRODUCT WHERE PName LIKE %s"
    cur.execute(query, ("%" + word + "%",))
    ```

    **With `format()`:**

    ```python
    query = "SELECT * FROM PRODUCT WHERE PName LIKE '%{}%'"
    cur.execute(query.format(word))
    ```

    The two `%` of `LIKE` belong to the **value** in the first way, and to the query in the second.

    Rows found:

    ```text
    P204 Slim Jeans Jeans M 1499
    P205 Black Jeans Jeans L 1799
    ```

**Forgot the quotes with `format()`?** For `City = {}` and the city Pune, MySQL says:

```text
1054 (42S22): Unknown column 'Pune' in 'where clause'
```

Without quotes, MySQL takes `Pune` for the name of a column. So this message often means: *a text has no quotes*.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
