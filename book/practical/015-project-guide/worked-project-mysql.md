# The worked project with MySQL

*Chapter 15 · Section 15.2 · The same project as the book's, with a MySQL table, `ORDERLINE`, in place of the file `Orders.csv`: the same menu, the same invoices, the same test table. Every output was made by running the program with Python 3.12 and MySQL 8.4.*

**What changes.** `lines_of()` is gone: one `SELECT ... WHERE OrderNo = %s` gives the lines of an order, and the totals of the categories come from one `GROUP BY` (Chapters 12 and 13). A new line is an `INSERT` with `commit()`. The connection is made once, before the menu, and closed after it. Each line of the table has a line number, its primary key: the program gives the next one, from `MAX(LineNo)`.

**Downloads.** [invoice_mysql.py](../../assets/project/invoice_mysql.py){ download="invoice_mysql.py" } and [orderline.sql](../../assets/project/orderline.sql){ download="orderline.sql" }, which makes the table in the store's database (run the store's file of Chapter 11 first, then `source` this one, as [MySQL: the first ten minutes](../../get-started/mysql-first-ten-minutes.md) shows). Put your own password in place of `your_password`.

## The table

```sql
DROP TABLE IF EXISTS ORDERLINE;
CREATE TABLE ORDERLINE (
  LineNo INT PRIMARY KEY,           -- the program gives the next one
  OrderNo INT NOT NULL,
  Item VARCHAR(20) NOT NULL,
  Category VARCHAR(10) NOT NULL,
  Qty INT,
  Price INT);
INSERT INTO ORDERLINE VALUES
  (1, 1001, 'Kurta',    'Clothing', 2,  899),
  (2, 1001, 'Sneakers', 'Footwear', 1, 2299),
  (3, 1001, 'Tote bag', 'Bags',     1,  650),
  (4, 1002, 'Jeans',    'Clothing', 1, 1499);
```

`SELECT * FROM ORDERLINE;` at the start:

```text
+--------+---------+----------+----------+------+-------+
| LineNo | OrderNo | Item     | Category | Qty  | Price |
+--------+---------+----------+----------+------+-------+
|      1 |    1001 | Kurta    | Clothing |    2 |   899 |
|      2 |    1001 | Sneakers | Footwear |    1 |  2299 |
|      3 |    1001 | Tote bag | Bags     |    1 |   650 |
|      4 |    1002 | Jeans    | Clothing |    1 |  1499 |
+--------+---------+----------+----------+------+-------+
```

## The program

```python
# The store's orders and GST invoice, with MySQL (a Class XII project)
# The table ORDERLINE has one row for each line of an order:
# line number, order number, item, category, quantity, price
import mysql.connector

GST = {"Clothing": 5, "Footwear": 12, "Bags": 18}  # per cent

def add_line(con):
    """Ask for one line of an order and add it to the table."""
    try:
        order = int(input("Order no: "))
        item = input("Item: ")
        category = input("Category: ").title()   # bags -> Bags
        if category not in GST:
            print("Category must be one of", list(GST))
            return
        qty = int(input("Quantity: "))
        price = int(input("Price: "))
    except ValueError:                       # a word, not a number
        print("Order no, quantity and price must be whole numbers")
        return
    cur = con.cursor()
    cur.execute("SELECT MAX(LineNo) FROM ORDERLINE")
    last = cur.fetchone()[0]                 # None: no line yet
    line = 1 if last is None else last + 1
    cur.execute("INSERT INTO ORDERLINE VALUES"
                " (%s, %s, %s, %s, %s, %s)",
                (line, order, item, category, qty, price))
    con.commit()                             # keep the new row
    print("Added to order", order)

def invoice(con):
    """Print the invoice of one order, grouped by category."""
    order = input("Order no: ")
    cur = con.cursor()
    cur.execute("SELECT Item, Qty, Price FROM ORDERLINE"
                " WHERE OrderNo = %s ORDER BY LineNo", (order,))
    rows = cur.fetchall()                    # a list of tuples
    if len(rows) == 0:
        print("No such order")
        return
    print("Invoice for order", order)
    for item, qty, price in rows:
        print(" ", item, qty, "x", price, "=", qty * price)
    cur.execute("SELECT Category, SUM(Qty * Price) FROM ORDERLINE"
                " WHERE OrderNo = %s GROUP BY Category"
                " ORDER BY MIN(LineNo)", (order,))
    to_pay = 0
    for category, amount in cur.fetchall():
        amount = int(amount)                 # SUM() gives a Decimal
        tax = amount * GST[category] / 100
        print(" ", category, amount, "+ GST",
              GST[category], "% =", round(tax, 2))
        to_pay = to_pay + amount + tax
    print("To pay:", round(to_pay, 2))

con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="store")
while True:                                  # the menu
    print("1 Add a line  2 Invoice  3 Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_line(con)
    elif choice == "2":
        invoice(con)
    elif choice == "3":
        break
    else:
        print("Choose 1 to 3")
con.close()
```

**Why `int(amount)`.** MySQL's `SUM()` gives a `Decimal`, a number type of its own; `int()` makes it a whole number again, so the GST is worked out and printed as in the CSV version.

**Why `ORDER BY MIN(LineNo)`.** It keeps the categories in the order their first line was added, as the CSV version prints them; without it, MySQL may give the groups in any order.

## The run of the book

The same entries as section 15.2. The invoices are the same as the CSV version's, number for number:

```text
1 Add a line  2 Invoice  3 Exit
Choice: 2
Order no: 1001
Invoice for order 1001
  Kurta 2 x 899 = 1798
  Sneakers 1 x 2299 = 2299
  Tote bag 1 x 650 = 650
  Clothing 1798 + GST 5 % = 89.9
  Footwear 2299 + GST 12 % = 275.88
  Bags 650 + GST 18 % = 117.0
To pay: 5229.78
1 Add a line  2 Invoice  3 Exit
Choice: 1
Order no: 1002
Item: Belt
Category: Bags
Quantity: one
Order no, quantity and price must be whole numbers
1 Add a line  2 Invoice  3 Exit
Choice: 1
Order no: 1002
Item: Socks
Category: clothing
Quantity: 3
Price: 99
Added to order 1002
1 Add a line  2 Invoice  3 Exit
Choice: 2
Order no: 1002
Invoice for order 1002
  Jeans 1 x 1499 = 1499
  Socks 3 x 99 = 297
  Clothing 1796 + GST 5 % = 89.8
To pay: 1885.8
1 Add a line  2 Invoice  3 Exit
Choice: 2
Order no: 1009
No such order
1 Add a line  2 Invoice  3 Exit
Choice: 7
Choose 1 to 3
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

`SELECT * FROM ORDERLINE;` after the run:

```text
+--------+---------+----------+----------+------+-------+
| LineNo | OrderNo | Item     | Category | Qty  | Price |
+--------+---------+----------+----------+------+-------+
|      1 |    1001 | Kurta    | Clothing |    2 |   899 |
|      2 |    1001 | Sneakers | Footwear |    1 |  2299 |
|      3 |    1001 | Tote bag | Bags     |    1 |   650 |
|      4 |    1002 | Jeans    | Clothing |    1 |  1499 |
|      5 |    1002 | Socks    | Clothing |    3 |    99 |
+--------+---------+----------+----------+------+-------+
```

## Every row of the test table, run on its own

Each run starts with the four lines above (row 6 with an empty table).

**Test 1: Invoice of 1001.** Expected: 3 categories, 5229.78.

```text
1 Add a line  2 Invoice  3 Exit
Choice: 2
Order no: 1001
Invoice for order 1001
  Kurta 2 x 899 = 1798
  Sneakers 1 x 2299 = 2299
  Tote bag 1 x 650 = 650
  Clothing 1798 + GST 5 % = 89.9
  Footwear 2299 + GST 12 % = 275.88
  Bags 650 + GST 18 % = 117.0
To pay: 5229.78
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

**Test 2: Quantity `one`.** Expected: Refused, nothing written.

```text
1 Add a line  2 Invoice  3 Exit
Choice: 1
Order no: 1002
Item: Belt
Category: Bags
Quantity: one
Order no, quantity and price must be whole numbers
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

**Test 3: Category `clothing`.** Expected: Accepted as `Clothing`.

```text
1 Add a line  2 Invoice  3 Exit
Choice: 1
Order no: 1002
Item: Socks
Category: clothing
Quantity: 3
Price: 99
Added to order 1002
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

The table after it:

```text
+--------+---------+----------+----------+------+-------+
| LineNo | OrderNo | Item     | Category | Qty  | Price |
+--------+---------+----------+----------+------+-------+
|      1 |    1001 | Kurta    | Clothing |    2 |   899 |
|      2 |    1001 | Sneakers | Footwear |    1 |  2299 |
|      3 |    1001 | Tote bag | Bags     |    1 |   650 |
|      4 |    1002 | Jeans    | Clothing |    1 |  1499 |
|      5 |    1002 | Socks    | Clothing |    3 |    99 |
+--------+---------+----------+----------+------+-------+
```

**Test 4: Category `Toys`.** Expected: Refused.

```text
1 Add a line  2 Invoice  3 Exit
Choice: 1
Order no: 1002
Item: Teddy
Category: Toys
Category must be one of ['Clothing', 'Footwear', 'Bags']
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

**Test 5: Order 1009.** Expected: `No such order`.

```text
1 Add a line  2 Invoice  3 Exit
Choice: 2
Order no: 1009
No such order
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

**Test 6: An empty ORDERLINE.** Expected: `No such order`.

```text
1 Add a line  2 Invoice  3 Exit
Choice: 2
Order no: 1001
No such order
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

**Test 7: Choice `7`.** Expected: `Choose 1 to 3`.

```text
1 Add a line  2 Invoice  3 Exit
Choice: 7
Choose 1 to 3
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

## The test table

| Input | Expected | Got |
|---|---|---|
| Invoice of 1001 | 3 categories, 5229.78 | Yes |
| Quantity `one` | Refused, nothing written | Refused |
| Category `clothing` | Accepted as `Clothing` | Yes |
| Category `Toys` | Refused | Refused |
| Order 1009 | `No such order` | Yes |
| An empty ORDERLINE | `No such order` | Yes |
| Choice `7` | `Choose 1 to 3` | Yes |
