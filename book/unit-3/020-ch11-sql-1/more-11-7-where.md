# Online for 11.7: choosing rows

*Chapter 11 · section 11.7. Twenty conditions, from one comparison to three with brackets.*

![SELECT chooses the columns and WHERE chooses the rows](../../assets/images/ch11/c11-select-v1.png){ width="680" }

*Figure 11.5 of the book, larger: the result is where the chosen columns and the chosen rows meet.*

## Practice: twenty conditions

For each query, **write down the rows you expect**. Take the table, go through it row by row, and tick the rows for which the condition is true. Only then open the answer. You can also type the queries on the page [Try a SELECT query](try-a-select-query.md).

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

### One comparison

**1.** 

```sql
SELECT PName FROM PRODUCT
WHERE Price < 900;
```

??? success "Answer"

    ```text
    +-----------------+
    | PName           |
    +-----------------+
    | Plain T-shirt   |
    | Printed T-shirt |
    | Polo T-shirt    |
    +-----------------+
    3 rows in set
    ```

    899 is less than 900.

**2.** 

```sql
SELECT PName FROM PRODUCT
WHERE Price <= 499;
```

??? success "Answer"

    ```text
    +---------------+
    | PName         |
    +---------------+
    | Plain T-shirt |
    +---------------+
    1 row in set
    ```

    `<=` includes the 499 itself. With `<` the result would be empty.

**3.** 

```sql
SELECT PName FROM PRODUCT
WHERE Category = 'Jeans';
```

??? success "Answer"

    ```text
    +-------------+
    | PName       |
    +-------------+
    | Slim Jeans  |
    | Black Jeans |
    +-------------+
    2 rows in set
    ```

    The whole value must be equal.

**4.** 

```sql
SELECT PName FROM PRODUCT
WHERE Size <> 'L';
```

??? success "Answer"

    ```text
    +---------------+
    | PName         |
    +---------------+
    | Plain T-shirt |
    | Polo T-shirt  |
    | Slim Jeans    |
    +---------------+
    3 rows in set
    ```

    Everything but L. `XL` is a different value, so the Polo T-shirt stays.

**5.** 

```sql
SELECT CustID, Name, City FROM CUSTOMER
WHERE City = 'pune';
```

??? success "Answer"

    ```text
    +--------+-------+------+
    | CustID | Name  | City |
    +--------+-------+------+
    | C103   | Carol | Pune |
    | C105   | Alice | Pune |
    +--------+-------+------+
    2 rows in set
    ```

    MySQL does not look at capitals when it compares text.

**6.** 

```sql
SELECT OrderNo FROM ORDERS
WHERE Qty > 1;
```

??? success "Answer"

    ```text
    +---------+
    | OrderNo |
    +---------+
    |    5001 |
    |    5004 |
    |    5006 |
    +---------+
    3 rows in set
    ```

    Orders with 2, 3 and 2 pieces.

**7.** 

```sql
SELECT OrderNo FROM ORDERS
WHERE ODate >= '2026-11-09';
```

??? success "Answer"

    ```text
    +---------+
    | OrderNo |
    +---------+
    |    5004 |
    |    5005 |
    |    5006 |
    +---------+
    3 rows in set
    ```

    A later date is greater, and `>=` includes 9 November.

**8.** 

```sql
SELECT CustID, Name, City FROM CUSTOMER
WHERE Name <> 'Alice';
```

??? success "Answer"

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

    Both Alices are left out.

### Two conditions

**9.** 

```sql
SELECT PName FROM PRODUCT
WHERE Size = 'L' AND Price < 2000;
```

??? success "Answer"

    ```text
    +-----------------+
    | PName           |
    +-----------------+
    | Printed T-shirt |
    | Black Jeans     |
    +-----------------+
    2 rows in set
    ```

    The Rain Jacket has size L but costs ₹2499.

**10.** 

```sql
SELECT PName FROM PRODUCT
WHERE Size = 'M' OR Price > 2000;
```

??? success "Answer"

    ```text
    +---------------+
    | PName         |
    +---------------+
    | Plain T-shirt |
    | Slim Jeans    |
    | Rain Jacket   |
    +---------------+
    3 rows in set
    ```

    Two products of size M, and the jacket because of its price.

**11.** 

```sql
SELECT PName FROM PRODUCT
WHERE NOT Size = 'L';
```

??? success "Answer"

    ```text
    +---------------+
    | PName         |
    +---------------+
    | Plain T-shirt |
    | Polo T-shirt  |
    | Slim Jeans    |
    +---------------+
    3 rows in set
    ```

    The same rows as with `Size <> 'L'`.

**12.** 

```sql
SELECT PName FROM PRODUCT
WHERE Price > 500 AND Price < 1500;
```

??? success "Answer"

    ```text
    +-----------------+
    | PName           |
    +-----------------+
    | Printed T-shirt |
    | Polo T-shirt    |
    | Slim Jeans      |
    +-----------------+
    3 rows in set
    ```

    Both ends of a range: 699, 899 and 1499.

**13.** 

```sql
SELECT PName FROM PRODUCT
WHERE Category = 'Jeans' AND Category = 'Jacket';
```

??? success "Answer"

    ```text
    Empty set
    ```

    No product is both at once. The result is empty, and there is no error message.

**14.** 

```sql
SELECT PName FROM PRODUCT
WHERE Category = 'Jeans' OR Category = 'Jacket';
```

??? success "Answer"

    ```text
    +-------------+
    | PName       |
    +-------------+
    | Slim Jeans  |
    | Black Jeans |
    | Rain Jacket |
    +-------------+
    3 rows in set
    ```

    This is what "the jeans and the jackets" means.

**15.** 

```sql
SELECT OrderNo FROM ORDERS
WHERE Qty = 1 AND ODate < '2026-11-10';
```

??? success "Answer"

    ```text
    +---------+
    | OrderNo |
    +---------+
    |    5002 |
    |    5003 |
    +---------+
    2 rows in set
    ```

    Order 5005 has 1 piece too, but it came later.

### Three conditions, and brackets

**16.** 

```sql
SELECT PName FROM PRODUCT
WHERE Category = 'T-shirt' OR Category = 'Jeans'
  AND Size = 'L';
```

??? success "Answer"

    ```text
    +-----------------+
    | PName           |
    +-----------------+
    | Plain T-shirt   |
    | Printed T-shirt |
    | Polo T-shirt    |
    | Black Jeans     |
    +-----------------+
    4 rows in set
    ```

    No brackets: `AND` goes first. So these are **all** T-shirts, and the jeans of size L.

**17.** 

```sql
SELECT PName FROM PRODUCT
WHERE (Category = 'T-shirt' OR Category = 'Jeans')
  AND Size = 'L';
```

??? success "Answer"

    ```text
    +-----------------+
    | PName           |
    +-----------------+
    | Printed T-shirt |
    | Black Jeans     |
    +-----------------+
    2 rows in set
    ```

    The same words, with brackets. Now the size must be L for both kinds.

**18.** 

```sql
SELECT CustID, Name, City FROM CUSTOMER
WHERE (City = 'Pune' OR City = 'Delhi')
  AND Name <> 'Alice';
```

??? success "Answer"

    ```text
    +--------+-------+-------+
    | CustID | Name  | City  |
    +--------+-------+-------+
    | C102   | Bob   | Delhi |
    | C103   | Carol | Pune  |
    +--------+-------+-------+
    2 rows in set
    ```

    Three customers live in the two cities; one of them is an Alice.

**19.** 

```sql
SELECT PName FROM PRODUCT
WHERE NOT (Category = 'T-shirt' OR Price > 2000);
```

??? success "Answer"

    ```text
    +-------------+
    | PName       |
    +-------------+
    | Slim Jeans  |
    | Black Jeans |
    +-------------+
    2 rows in set
    ```

    Find the bracket first: three T-shirts and the jacket. `NOT` leaves the others.

**20.** 

```sql
SELECT PName FROM PRODUCT
WHERE Size = 'L'
  AND (Category = 'T-shirt' OR Category = 'Jacket')
  AND Price > 1000;
```

??? success "Answer"

    ```text
    +-------------+
    | PName       |
    +-------------+
    | Rain Jacket |
    +-------------+
    1 row in set
    ```

    All three must be true: size L, one of two kinds, and more than ₹1000.

**Where did you lose rows?** In 13 to 17 most mistakes happen. Say the condition for **one** row: "Is this product a T-shirt, or is it jeans of size L?"

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
