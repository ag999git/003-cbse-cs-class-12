# Chapter 13: Python with MySQL: find and correct the errors (6)

*Chapter 13 · Questions (online). Two marks each, one for each error; on the tables of the store. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium, H hard) and the section of the book. None repeats a question printed in the book.*

**Q1.** *Meant:* Show all products. Two errors. [2] *(E · 13.1, 13.3)*

```python
import mysql-connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
cur.execute("SELECT * FROM PRODUCT")
rows = cur.fetchall
for row in rows:
    print(row)
con.close()
```

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    cur.execute("SELECT * FROM PRODUCT")
    rows = cur.fetchall()
    for row in rows:
        print(row)
    con.close()
    ```

    - `import mysql-connector` → `import mysql.connector`: The module is `mysql.connector`, with a point. The name with hyphens is only for `pip install`.
    - `rows = cur.fetchall` → `rows = cur.fetchall()`: Without brackets nothing is fetched: `rows` is then the function itself, and the loop stops with an error.

    *Output:*

    ```text
    ('P201', 'Plain T-shirt', 'T-shirt', 'M', 499)
    ('P202', 'Printed T-shirt', 'T-shirt', 'L', 699)
    ('P203', 'Polo T-shirt', 'T-shirt', 'XL', 899)
    ('P204', 'Slim Jeans', 'Jeans', 'M', 1499)
    ('P205', 'Black Jeans', 'Jeans', 'L', 1799)
    ('P206', 'Rain Jacket', 'Jacket', 'L', 2499)
    ```

**Q2.** *Meant:* Delete the order 5006. Two errors. [2] *(M · 13.4)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "DELETE FROM ORDERS WHERE OrderNo = 5006"
con.execute(query)
con.commit
con.close()
```

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    query = "DELETE FROM ORDERS WHERE OrderNo = 5006"
    cur.execute(query)
    con.commit()
    con.close()
    ```

    - `con.execute(query)` → `cur.execute(query)`: The **cursor** executes; the connection has no `execute()`.
    - `con.commit` → `con.commit()`: Without brackets `commit` is only named and not called. **No error comes**, and the order is still there.

**Q3.** *Meant:* Show the customers of the city that is typed. Two errors. [2] *(M · 13.5)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
city = input("City: ")
query = "SELECT * FROM CUSTOMER WHERE City = '%s'"
cur.execute(query, (city))
for row in cur.fetchall():
    print(row[1])
con.close()
```

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    city = input("City: ")
    query = "SELECT * FROM CUSTOMER WHERE City = %s"
    cur.execute(query, (city,))
    for row in cur.fetchall():
        print(row[1])
    con.close()
    ```

    - `City = '%s'"` → `City = %s"`: `%s` never has quotes when a tuple follows.
    - `(city)` → `(city,)`: The comma makes the tuple.

    *Output:*

    ```text
    City: Pune
    Carol
    Alice
    ```

**Q4.** *Meant:* Show the name of the product P203. Two errors. [2] *(M · 13.3)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "SELECT * FROM PRODUCT WHERE PCode = P203"
cur.execute(query)
row = cur.fetchone()
print(row[0][1])
con.close()
```

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    query = "SELECT * FROM PRODUCT WHERE PCode = 'P203'"
    cur.execute(query)
    row = cur.fetchone()
    print(row[1])
    con.close()
    ```

    - `PCode = P203` → `PCode = 'P203'`: The code is a text. Without quotes, MySQL looks for a column called `P203`.
    - `print(row[0][1])` → `print(row[1])`: After `fetchone()`, `row` is one tuple. `row[0]` is the code, and `row[0][1]` is only its second sign.

    *Output:*

    ```text
    Polo T-shirt
    ```

**Q5.** *Meant:* Change the price of a product. The code and the new price are typed. Two errors. [2] *(M · 13.5)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
code = input("Code: ")
price = int(input("Price: "))
query = "UPDATE PRODUCT SET Price = %s WHERE PCode = %s"
cur.execute(query, (code, price))
con.commit()
print(cur.rowcount(), "changed")
con.close()
```

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    code = input("Code: ")
    price = int(input("Price: "))
    query = "UPDATE PRODUCT SET Price = %s WHERE PCode = %s"
    cur.execute(query, (price, code))
    con.commit()
    print(cur.rowcount, "changed")
    con.close()
    ```

    - `(code, price)` → `(price, code)`: The values stand in the order of the marks: first the price, then the code.
    - `cur.rowcount(),` → `cur.rowcount,`: `rowcount` is a value, not a function. It has no brackets.

    *Output:*

    ```text
    Code: P204
    Price: 1399
    1 changed
    ```

**Q6.** *Meant:* Add the customer C107 with `format()`. The name is typed. Two errors. [2] *(H · 13.5)*

```python
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
name = input("Name: ")
query = "INSERT INTO CUSTOMER VALUES " \
    "('C107', {}, '9000000107', NULL, 'Kochi')"
cur.execute(query, (name,))
con.commit()
con.close()
```

??? success "Answer"

    ```python
    import mysql.connector
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    name = input("Name: ")
    query = "INSERT INTO CUSTOMER VALUES " \
        "('C107', '{}', '9000000107', NULL, 'Kochi')"
    cur.execute(query.format(name))
    con.commit()
    con.close()
    ```

    - `{}` → `'{}'`: A name is a text: with `format()` the quotes are your work.
    - `query, (name,)` → `query.format(name)`: A tuple of values belongs to `%s`. For `{}`, call `format()`.

    *Output:*

    ```text
    Name: Grace
    ```

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
