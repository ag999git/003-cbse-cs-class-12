---
robots: noindex
---

# The worked project: the CSV version

*Chapter 15 · Section 15.2 · The program and the run are the book's own, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15; here every row of the test table is run on its own. Every output was made by running the program with Python 3.12.*

**Downloads.** [invoice.py](../../assets/project/invoice.py){ download="invoice.py" } and the file it starts with, [Orders.csv](../../assets/project/Orders.csv){ download="Orders.csv" }. Put both in one folder and run `invoice.py` (F5 in IDLE).

## The program

```python
# The store's orders and GST invoice (a Class XII project)
# Orders.csv has one row for each line of an order:
# order number, item, category, quantity, price
import csv

FILE = "Orders.csv"
GST = {"Clothing": 5, "Footwear": 12, "Bags": 18}  # per cent

def add_line():
    """Ask for one line of an order and add it to the file."""
    order = input("Order no: ")
    item = input("Item: ")
    category = input("Category: ").title()   # bags -> Bags
    if category not in GST:
        print("Category must be one of", list(GST))
        return
    try:
        qty = int(input("Quantity: "))
        price = int(input("Price: "))
    except ValueError:                       # a word, not a number
        print("Quantity and price must be whole numbers")
        return
    with open(FILE, "a", newline="") as f:   # a: add at the end
        csv.writer(f).writerow([order, item, category, qty, price])
    print("Added to order", order)

def lines_of(order):
    """The rows of one order, as lists; [] if there are none."""
    rows = []
    try:
        with open(FILE, newline="") as f:
            for row in csv.reader(f):
                if row[0] == order:
                    rows.append(row)
    except FileNotFoundError:                # no order made yet
        print("No orders yet")
    return rows

def invoice():
    """Print the invoice of one order, grouped by category."""
    order = input("Order no: ")
    rows = lines_of(order)
    if len(rows) == 0:
        print("No such order")
        return
    print("Invoice for order", order)
    totals = {}                              # category: amount
    for no, item, category, qty, price in rows:
        amount = int(qty) * int(price)       # the file holds text
        print(" ", item, qty, "x", price, "=", amount)
        totals[category] = totals.get(category, 0) + amount
    to_pay = 0
    for category in totals:
        tax = totals[category] * GST[category] / 100
        print(" ", category, totals[category], "+ GST",
              GST[category], "% =", round(tax, 2))
        to_pay = to_pay + totals[category] + tax
    print("To pay:", round(to_pay, 2))

while True:                                  # the menu
    print("1 Add a line  2 Invoice  3 Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_line()
    elif choice == "2":
        invoice()
    elif choice == "3":
        break
    else:
        print("Choose 1 to 3")
```

## The file at the start

```text
1001,Kurta,Clothing,2,899
1001,Sneakers,Footwear,1,2299
1001,Tote bag,Bags,1,650
1002,Jeans,Clothing,1,1499
```

## The flowcharts

One flowchart for each part of the program, drawn with the box numbers of the book's other flowcharts. Each one was checked by walking it box by box with the same typed values as the runs below: it prints what the program prints and leaves the same file.

**The menu (the main part of the program).** Boxes 4, 6 and 8 test the choice one after another. After 5, 7 or 9 the line goes back up to box 2, so the menu is shown again; only `3` reaches box 10, where `break` ends the loop.

![Flowchart: The menu (the main part of the program) of invoice.py](../../assets/images/ch15/c15-flow-menu.png){ width="640" }

**`add_line()`.** Three tests guard the file: box 4 the category, boxes 7 and 9 the quantity and the price. A No at any of them ends the function at box 13 without writing; only the path through box 10 adds a row to `Orders.csv`. The grey boxes are the two messages of refusal.

![Flowchart: add_line() of invoice.py](../../assets/images/ch15/c15-flow-add-line.png){ width="420" }

**`lines_of(order)`.** Boxes 6 to 9 are the loop over the rows of the file: a row whose first field is the order number is kept (box 9). With no file at all, box 3 goes to box 11, and box 12 returns the empty list.

![Flowchart: lines_of(order) of invoice.py](../../assets/images/ch15/c15-flow-lines-of.png){ width="420" }

**`invoice()`.** Two loops, one after the other. Boxes 9 to 13 go over the lines of the order, print each one and add its amount to the total of its category. Boxes 16 to 19 go over the categories, add the GST of each and build `to_pay`, printed at box 20.

![Flowchart: invoice() of invoice.py](../../assets/images/ch15/c15-flow-invoice.png){ width="420" }

## The run of the book

The same eleven entries as section 15.2, one after another:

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
Quantity and price must be whole numbers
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

`Orders.csv` after the run:

```text
1001,Kurta,Clothing,2,899
1001,Sneakers,Footwear,1,2299
1001,Tote bag,Bags,1,650
1002,Jeans,Clothing,1,1499
1002,Socks,Clothing,3,99
```

## Every row of the test table, run on its own

Each run starts with the file as above (or, for row 6, with no file at all), so that one test does not change the next.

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
Quantity and price must be whole numbers
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

`Orders.csv` after it is the same as at the start: nothing was written.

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

`Orders.csv` after it, with the new line at the end:

```text
1001,Kurta,Clothing,2,899
1001,Sneakers,Footwear,1,2299
1001,Tote bag,Bags,1,650
1002,Jeans,Clothing,1,1499
1002,Socks,Clothing,3,99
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

`Orders.csv` after it is the same as at the start: nothing was written.

**Test 5: Order 1009.** Expected: `No such order`.

```text
1 Add a line  2 Invoice  3 Exit
Choice: 2
Order no: 1009
No such order
1 Add a line  2 Invoice  3 Exit
Choice: 3
```

**Test 6: No `Orders.csv` yet.** Expected: `No orders yet`.

```text
1 Add a line  2 Invoice  3 Exit
Choice: 2
Order no: 1001
No orders yet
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

## The test table, as the runs filled it

| Input | Expected | Got |
|---|---|---|
| Invoice of 1001 | 3 categories, 5229.78 | Yes |
| Quantity `one` | Refused, nothing written | Refused |
| Category `clothing` | Accepted as `Clothing` | Yes |
| Category `Toys` | Refused | Refused |
| Order 1009 | `No such order` | Yes |
| No `Orders.csv` yet | `No orders yet` | Yes |
| Choice `7` | `Choose 1 to 3` | Yes |

The MySQL version of the same project: [The worked project with MySQL](worked-project-mysql.md). The report of this project, written out as a model: [The model report](model-report.md).

---

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.2.
