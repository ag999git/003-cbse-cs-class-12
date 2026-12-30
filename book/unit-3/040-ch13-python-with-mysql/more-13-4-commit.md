# Online for 13.4: changing data

*Chapter 13 · section 13.4. See when a change becomes visible to others, try it with your own MySQL, and find the missing line in ten programs.*

## See it: two windows on one table {#see-it}

There are two windows. In one runs your Python program. In the second, somebody at the `mysql>` prompt looks at the same table. Choose a change, press *Next line* again and again, and **watch the second window**. When does the change appear there?

<div class="c11box" id="c13-windows">
<noscript>This part needs JavaScript. The picture below shows the same change.</noscript>
</div>

**Look closely**

**1.** After `cur.execute(query)`, who sees the change?

??? success "Answer"

    Only the program itself. The second window still sees the old table.

**2.** Press *commit(): in the program*, so that it is **forgotten**, and go through the lines again. What is left of the change at the end?

??? success "Answer"

    Nothing. The program closed the connection without `commit()`, so MySQL threw the change away. No error message comes.

**3.** Does it matter whether the change is an `INSERT`, an `UPDATE` or a `DELETE`?

??? success "Answer"

    No. All three need `con.commit()`. Try each of them.

![A seventh product is added: who sees it, and when](../../assets/images/ch13/c13-commit-v1.png){ width="680" }

*Figure 13.10 of the book, larger.*

### The same with your own MySQL {#own-windows}

You need two windows: IDLE, and **MySQL 8.4 Command Line Client**. This program stops twice and waits for you. Download [add_slowly.py](../../assets/python/add_slowly.py){ download="add_slowly.py" } and write your password into it.

```python
# add a product slowly, and look at the table in between
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "INSERT INTO PRODUCT VALUES ('P207', " \
        "'Cotton Kurta', 'Kurta', 'M', 999)"
cur.execute(query)
input("Executed. Look in MySQL, then press Enter: ")
con.commit()
input("Committed. Look again, then press Enter: ")
con.close()
```

1. Run it with F5. It stops after `Executed`.
2. At the `mysql>` prompt type `SELECT * FROM Store.PRODUCT;`. There are six products.
3. Go back to IDLE and press Enter. Now the program commits.
4. At the prompt, ask again. There are seven.

To run it a second time, first [load the store again](more-13-1-python-as-client.md#download): the code `P207` can be there only once.

## Change, then look {#change-and-look}

A program that changes something prints only a number, such as `1 changed`. How do you know that the **right** row was changed? Let the same program show the table afterwards. The cursor can do both, one after the other. Download: [change_and_look.py](../../assets/python/change_and_look.py){ download="change_and_look.py" }

```python
# change a price, and look at the table at once
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "UPDATE PRODUCT SET Price = 1599 WHERE PCode = 'P204'"
cur.execute(query)
con.commit()
print(cur.rowcount, "changed")

query = "SELECT PCode, PName, Price FROM PRODUCT"
cur.execute(query)
for row in cur.fetchall():
    print(row)
con.close()
```

*Output:*

```text
1 changed
('P201', 'Plain T-shirt', 499)
('P202', 'Printed T-shirt', 699)
('P203', 'Polo T-shirt', 899)
('P204', 'Slim Jeans', 1599)
('P205', 'Black Jeans', 1799)
('P206', 'Rain Jacket', 2499)
```

- ⚠️ **Careful:** this program sees its own change even **without** `con.commit()`. So a correct list on the screen does not prove that the change is permanent. Number 5 below is about this.

## Practice: ten programs with one line missing {#practice}

In each program **one line is missing**. Which line, and where does it belong? The task tells you what the program should do.

**1.** Change the price of the product P204 to ₹1299.

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "UPDATE PRODUCT SET Price = 1299 WHERE PCode = 'P204'"
cur.execute(query)
print(cur.rowcount, "changed")
con.close()
```

??? success "Answer"

    ```python
    con.commit()
    ```

    After `cur.execute(query)`. Without it the program prints `1 changed` and gives no error, but the old price is still in the table.

    The complete program prints:

    ```text
    1 changed
    ```

**2.** Show the names of the customers in Pune.

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
query = "SELECT * FROM CUSTOMER WHERE City = 'Pune'"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row[1])
con.close()
```

??? success "Answer"

    ```python
    cur = con.cursor()
    ```

    After `connect()`. Without it Python stops: `NameError: name 'cur' is not defined`.

    The complete program prints:

    ```text
    Carol
    Alice
    ```

**3.** Delete the order 5006.

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "DELETE FROM ORDERS WHERE OrderNo = 5006"
con.commit()
print(cur.rowcount, "deleted")
con.close()
```

??? success "Answer"

    ```python
    cur.execute(query)
    ```

    After the query. Without it the query is only a string, and MySQL never sees it. There is no error, but the program prints `-1 deleted`: a sign that nothing was executed.

    The complete program prints:

    ```text
    1 deleted
    ```

**4.** Show all jeans.

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "SELECT * FROM PRODUCT WHERE Category = 'Jeans'"
cur.execute(query)
for row in rows:
    print(row[1], row[4])
con.close()
```

??? success "Answer"

    ```python
    rows = cur.fetchall()
    ```

    After `cur.execute(query)`. Without it there is no `rows`: `NameError: name 'rows' is not defined`.

    The complete program prints:

    ```text
    Slim Jeans 1499
    Black Jeans 1799
    ```

**5.** Add the customer Frank, and show all customers.

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "INSERT INTO CUSTOMER VALUES ('C106', 'Frank', " \
    "'9000000106', NULL, 'Delhi')"
cur.execute(query)
cur.execute("SELECT * FROM CUSTOMER")
rows = cur.fetchall()
for row in rows:
    print(row[0], row[1])
con.close()
```

??? success "Answer"

    ```python
    con.commit()
    ```

    After the first `execute()`. **The trap:** without it, Frank stands in the list on the screen, because the program sees its own change. But after `con.close()` he is gone.

    The complete program prints:

    ```text
    C101 Alice
    C102 Bob
    C103 Carol
    C104 Dave
    C105 Alice
    C106 Frank
    ```

**6.** Show the numbers of all orders of the customer C103.

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "SELECT * FROM ORDERS WHERE CustID = 'C103'"
rows = cur.fetchall()
for row in rows:
    print(row[0])
con.close()
```

??? success "Answer"

    ```python
    cur.execute(query)
    ```

    After the query. Without it there is nothing to fetch: `mysql.connector.errors.InterfaceError: No result set to fetch from`.

    The complete program prints:

    ```text
    5002
    5006
    ```

**7.** Show how many customers there are.

```python
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "SELECT COUNT(*) FROM CUSTOMER"
cur.execute(query)
row = cur.fetchone()
print(row[0])
con.close()
```

??? success "Answer"

    ```python
    import mysql.connector
    ```

    It is the first line. Without it Python does not know the connector: `NameError: name 'mysql' is not defined`.

    The complete program prints:

    ```text
    5
    ```

**8.** Show the codes and prices of all products.

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "SELECT PCode, Price FROM PRODUCT"
cur.execute(query)
rows = cur.fetchall()
    print(row)
con.close()
```

??? success "Answer"

    ```python
    for row in rows:
    ```

    After the fetching. Without it, the indented `print(row)` belongs to nothing: `IndentationError: unexpected indent`.

    The complete program prints:

    ```text
    ('P201', 499)
    ('P202', 699)
    ('P203', 899)
    ('P204', 1499)
    ('P205', 1799)
    ('P206', 2499)
    ```

**9.** Delete the product P205.

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
cur.execute(query)
con.commit()
con.close()
```

??? success "Answer"

    ```python
    query = "DELETE FROM PRODUCT WHERE PCode = 'P205'"
    ```

    Before `cur.execute(query)`. Without it there is no `query`: `NameError: name 'query' is not defined`.

**10.** Change two prices: P201 to ₹450 and P202 to ₹650.

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "UPDATE PRODUCT SET Price = 450 WHERE PCode = 'P201'"
cur.execute(query)
con.commit()
query = "UPDATE PRODUCT SET Price = 650 WHERE PCode = 'P202'"
cur.execute(query)
con.close()
```

??? success "Answer"

    ```python
    con.commit()
    ```

    After the **second** `execute()`. Without it only the first price is kept. A `commit()` makes permanent what was done **before** it, not what comes after. (One `commit()` at the end would be enough for both.)

**In 1, 3, 5 and 10 no error message comes.** These mistakes are the dangerous ones: the program seems to work. So after every change, look at the table.

**And `con.close()`?** It never failed here when it was missing. Write it all the same: it ends the connection properly, and marking schemes give marks for it.

<script type="application/json" id="c13-products">[["P201", "Plain T-shirt", 499], ["P202", "Printed T-shirt", 699], ["P203", "Polo T-shirt", 899], ["P204", "Slim Jeans", 1499], ["P205", "Black Jeans", 1799], ["P206", "Rain Jacket", 2499]]</script>
<script src="../../../assets/javascripts/ch13-see.js"></script>

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
