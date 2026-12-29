# Online for 11.5: adding rows

*Chapter 11 · section 11.5. Twelve rows for the store's tables. MySQL checks each one against the rules, and so do you, before you look.*

## Practice: is the row accepted?

For each row say: **accepted or refused?** If it is refused, which constraint refuses it? Then write the command. Every task begins with the tables as they are printed in the book; the rows of the other tasks are not in them.

The rules, once more:

| Table | Rules |
|---|---|
| `CUSTOMER` | `CustID` primary key · `Name` not null · `Phone` not null and unique · `Email`, `City` free |
| `PRODUCT` | `PCode` primary key · `PName` not null · the others free |
| `ORDERS` | `OrderNo` primary key · `CustID` must be a customer, or NULL · `PCode` not null, must be a product · the others free |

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

**1.** Customer C106: Frank, phone 9000000106, no e-mail address, Delhi.

??? success "Answer"

    **Accepted.** C106 is new, the phone number is new, and `Email` may be NULL.

    ```sql
    INSERT INTO CUSTOMER VALUES
      ('C106', 'Frank', '9000000106', NULL, 'Delhi');
    ```

    ```text
    Query OK, 1 row affected
    ```

**2.** Customer C103: Grace, phone 9000000107, grace@example.com, Pune.

??? success "Answer"

    **Refused** by `PRIMARY KEY`. C103 is Carol already.

    ```sql
    INSERT INTO CUSTOMER VALUES
      ('C103', 'Grace', '9000000107',
       'grace@example.com', 'Pune');
    ```

    ```text
    ERROR 1062 (23000): Duplicate entry 'C103' for key 'customer.PRIMARY'
    ```

**3.** Customer C106: Heidi, phone 9000000102, no e-mail address, Delhi.

??? success "Answer"

    **Refused** by `UNIQUE`. Bob has this phone number.

    ```sql
    INSERT INTO CUSTOMER VALUES
      ('C106', 'Heidi', '9000000102', NULL, 'Delhi');
    ```

    ```text
    ERROR 1062 (23000): Duplicate entry '9000000102' for key 'customer.Phone'
    ```

**4.** Customer C106: the name was not asked; phone 9000000108, no e-mail address, Pune.

??? success "Answer"

    **Refused** by `NOT NULL`. `Name` must be given.

    ```sql
    INSERT INTO CUSTOMER VALUES
      ('C106', NULL, '9000000108', NULL, 'Pune');
    ```

    ```text
    ERROR 1048 (23000): Column 'Name' cannot be null
    ```

**5.** Customer C107: Ivan, phone 9000000109, alice@example.com (he uses his sister's address), Kochi.

??? success "Answer"

    **Accepted.** Alice has the same address, but `Email` is not `UNIQUE` in this table. MySQL checks only the rules you gave it.

    ```sql
    INSERT INTO CUSTOMER VALUES
      ('C107', 'Ivan', '9000000109',
       'alice@example.com', 'Kochi');
    ```

    ```text
    Query OK, 1 row affected
    ```

**6.** Product P207: White Shirt, category Shirt, size M; the price is not fixed yet.

??? success "Answer"

    **Accepted.** `Price` has no `NOT NULL`. Don't write 0: that would mean "free of charge".

    ```sql
    INSERT INTO PRODUCT VALUES
      ('P207', 'White Shirt', 'Shirt', 'M', NULL);
    ```

    ```text
    Query OK, 1 row affected
    ```

**7.** Order 5007: customer C109, product P201, 1 piece, 1 December 2026.

??? success "Answer"

    **Refused** by `FOREIGN KEY`. There is no customer C109.

    ```sql
    INSERT INTO ORDERS VALUES
      (5007, 'C109', 'P201', 1, '2026-12-01');
    ```

    ```text
    ERROR 1452 (23000): Cannot add or update a child row: a foreign key constraint fails
    ```

**8.** Order 5007: a guest without an account, product P205, 2 pieces, 1 December 2026.

??? success "Answer"

    **Accepted.** A foreign key may be NULL, unless `NOT NULL` forbids it.

    ```sql
    INSERT INTO ORDERS VALUES
      (5007, NULL, 'P205', 2, '2026-12-01');
    ```

    ```text
    Query OK, 1 row affected
    ```

**9.** Order 5007: customer C102, but the product was forgotten; 1 piece, 1 December 2026.

??? success "Answer"

    **Refused** by `NOT NULL`. `PCode` is a foreign key too, but it has `NOT NULL`. Compare it with task 8.

    ```sql
    INSERT INTO ORDERS VALUES
      (5007, 'C102', NULL, 1, '2026-12-01');
    ```

    ```text
    ERROR 1048 (23000): Column 'PCode' cannot be null
    ```

**10.** Order 5006: customer C104, product P202, 1 piece, 2 December 2026.

??? success "Answer"

    **Refused** by `PRIMARY KEY`. Order number 5006 is used already.

    ```sql
    INSERT INTO ORDERS VALUES
      (5006, 'C104', 'P202', 1, '2026-12-02');
    ```

    ```text
    ERROR 1062 (23000): Duplicate entry '5006' for key 'orders.PRIMARY'
    ```

**11.** Order 5007: customer C102, product P209, 1 piece, 2 December 2026.

??? success "Answer"

    **Refused** by `FOREIGN KEY`. There is no product P209. The product must be added first, and then its order.

    ```sql
    INSERT INTO ORDERS VALUES
      (5007, 'C102', 'P209', 1, '2026-12-02');
    ```

    ```text
    ERROR 1452 (23000): Cannot add or update a child row: a foreign key constraint fails
    ```

**12.** Customer C108: Judy, no phone, judy@example.com, Kolkata.

??? success "Answer"

    **Refused** by `NOT NULL`. `UNIQUE` alone would allow NULL. It is `NOT NULL` that refuses the row.

    ```sql
    INSERT INTO CUSTOMER VALUES
      ('C108', 'Judy', NULL,
       'judy@example.com', 'Kolkata');
    ```

    ```text
    ERROR 1048 (23000): Column 'Phone' cannot be null
    ```

**Four are accepted, eight are refused.** In an examination write the name of the constraint **and** the reason from the table: "refused by `UNIQUE`: Bob has this phone number".

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
