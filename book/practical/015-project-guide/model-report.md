# The model report

*Chapter 15 · Section 15.4 · The report of the worked project of section 15.2, written out under the eight headings of section 15.4, as a group might hand it in. Use it to see how much goes under each heading; write your own about your own project. The names in brackets are for you to fill in.*

## 1. Title page

**The store's orders and GST invoice**  
A project in Computer Science (083), Class XII, session 2026–27  
By [name], [name] and [name], Class XII [section], roll numbers [ ], [ ], [ ]  
[School]  
Guide teacher: [name]

## 2. The problem

A clothing store near our school sells clothes, footwear and bags. The GST rate is different for each of the three, and the staff worked out each invoice by hand, which was slow and sometimes wrong. Our program keeps every line of every order in a file and prints the invoice of any order, with the total and the GST of each category and the amount to pay.

## 3. The plan

**The data.** Each line of an order is one row of a CSV file, `Orders.csv`: the order number, the item, the category, the quantity and the price. We chose a CSV file because the store can also open it in a spreadsheet, and because the rows are all of one shape. The GST rates are in a dictionary in the program, with the category as the key, so that a new rate is one change in one place.

**The functions.**



| Function | What it does |
|---|---|
| `add_line()` | Asks for one line of an order, checks the category and the numbers, and adds it at the end of the file (mode `a`) |
| `lines_of(order)` | Returns the rows of one order as a list; `[]` if there are none, with a message if the file is not there yet |
| `invoice()` | Asks for an order number and prints each line, the total and GST of each category, and the amount to pay |

**The menu.** 1 Add a line, 2 Invoice, 3 Exit, repeated by `while True` until 3; any other choice gives a message.

## 4. The program

The program in full, with its comments, as in [the worked project](worked-project.md) (about 70 lines). The file it uses, with its first rows:

```text
1001,Kurta,Clothing,2,899
1001,Sneakers,Footwear,1,2299
1001,Tote bag,Bags,1,650
1002,Jeans,Clothing,1,1499
```

## 5. Test runs

We tested each part with a normal input, a boundary input and a wrong one. Each test was run on its own, on the file above.

| Input | Expected | Got |
|---|---|---|
| Invoice of 1001 | 3 categories, 5229.78 | Yes |
| Quantity `one` | Refused, nothing written | Refused |
| Category `clothing` | Accepted as `Clothing` | Yes |
| Category `Toys` | Refused | Refused |
| Order 1009 | `No such order` | Yes |
| No `Orders.csv` yet | `No orders yet` | Yes |
| Choice `7` | `Choose 1 to 3` | Yes |

One run, copied from the screen (test 1):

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

## 6. Who did what

- [Name 1]: the plan of the data and `add_line()`, with its checks.
- [Name 2]: `lines_of()` and `invoice()`, and the GST arithmetic.
- [Name 3]: the menu, the test table and this report.
- All three: we ran each other's parts and can explain every line.

## 7. What we would add next

- A way to change or delete a line typed wrongly; now it can only be corrected in the file.
- The date of each order, so that the store can see the sales of a day or a month.
- The invoice saved to a text file, so that it can be printed or sent.
- The same program with a MySQL table in place of the file, which we have tried (the MySQL version).

## 8. Sources

- Chapter 15 of our textbook gave the idea and the shape of the menu.
- The store's manager told us how the invoices were made.
- The GST rates in the program are only examples: the real rates are fixed by the government.

---

*How long is it?* Typed, this report is about eight pages with the program: the shortest a report may be (section 15.4). A bigger project needs more under 3 and 5, not more pages of program.
