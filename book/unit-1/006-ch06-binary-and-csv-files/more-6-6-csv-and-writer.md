# Online for 6.6: CSV files and `writer()`

*Chapter 6 · section 6.6. The book writes the day's orders with `writerow()` and `writerows()`, and shows `newline=""` as Figures 6.5 and 6.6; this page opens the file as a spreadsheet does, keeps a comma inside a value, sends one order through `pickle` and through `csv`, sorts out what `writerow()` takes, goes beyond the syllabus to other delimiters and `DictWriter`, and has five "write the rows" tasks*

![Sales.csv three ways](../../assets/images/ch06/c06-csv-three-v1.png){ width="680" }

*Figure 6.5, larger: `Sales.csv` in Notepad, in a spreadsheet, and as the lists that `csv.reader()` gives.*

## More on 6.6: `Sales.csv` opened in a spreadsheet, and a value with a comma in it

A spreadsheet opens a CSV file by splitting each line at its commas: line 1 goes into row 1, each field into the next column. `Sales.csv` becomes this grid (the letters and numbers are the spreadsheet's):

|  | A | B | C | D |
| :-: | --- | --- | --- | --: |
| **1** | order_id | item | qty | amount |
| **2** | 501 | Kurta | 2 | 1598 |
| **3** | 502 | Jeans | 1 | 1299 |
| **4** | 503 | Shirt | 3 | 2397 |

The spreadsheet shows the numbers at the right of their cells, because it turns digits into numbers as it reads them. Python's reader does not: to it, `1598` stays the string `'1598'`. Saved from the spreadsheet as CSV, the file is again plain lines with commas.

**A comma inside a value** would split it in two. The writer sees the comma and puts the whole value in double quotes; the reader takes everything inside the quotes as one field. **A quote inside a value** is written twice, `""`, so that it is not taken as the end of the quotes. Neither needs any code from us:

```python linenums="1"
# values with a comma and with quotes in them
import csv
with open("Items.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["item", "price"])
    writer.writerow(["Kurta, cotton", 799])
    writer.writerow(['Shirt "slim fit"', 999])
with open("Items.csv", newline="") as f:
    for row in csv.reader(f):
        print(row)
```

```text title="Output"
['item', 'price']
['Kurta, cotton', '799']
['Shirt "slim fit"', '999']
```

```text title="Items.csv · after the run"
item,price
"Kurta, cotton",799
"Shirt ""slim fit""",999
```

![The same rows with and without newline=""](../../assets/images/ch06/c06-newline-v1.png){ width="680" }

*Figure 6.6, larger: without `newline=""` the disk holds `\r\r\n`, and the reader gives an empty list after every row.*

On Colab and on Linux a line ends with `\n` alone, so the doubled line ends of Figure 6.6 happen only on Windows. `newline=""` is right on every computer, and the papers expect it.

## Explained: one order, two round trips

![One order through pickle and through csv](../../assets/images/ch06/c06-round-trips.png){ width="680" }

*`pickle` gives back an equal list; `csv` gives back strings.*

Read back, the binary order is equal to the one written: `a[3] + 1` is `1599`. The CSV order is not: its amount is the string `'1598'`, and `+ "1"` joins it to `'15981'`. That one difference decides most CSV answers: every number field is turned back with `int()` or `float()` before it is used.

## Explained: what `writerow()` takes

`writerow()` goes over what it is given, item by item, and writes each item as a field. So what matters is what one item is. Each call was run on a new file:

| The call | It gets | The file holds |
| --- | --- | --- |
| `writerow("ABC")` | a string: each character becomes a field | `A,B,C` |
| `writerow(["ABC"])` | a list of one string: one field | `ABC` |
| `writerow(["A", "B", "C"])` | a list of three strings: three fields | `A,B,C` |
| `writerows(["AB", "CD"])` | a list of strings: each string is a row, each character a field | `A,B / C,D` |
| `writerow([[1, 2], [3, 4]])` | a list of lists: each inner list becomes one field | `"[1, 2]","[3, 4]"` |

**The first and the third give the same line**, `A,B,C`, for different reasons: a string is a sequence of characters. The last shows what `writerow()` does with a list of lists: each inner list is written as its text, in quotes, because it has commas in it. For many rows, use `writerows()`.

## Beyond the syllabus: other delimiters, and `DictWriter`

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

**Other delimiters.** In countries that write a decimal comma (`12,5`), CSV files often use `;` between the fields, and some files use a tab. `delimiter=` tells the writer and the reader which character to use:

```python linenums="1"
# the same rows with other delimiters
import csv
rows = [["item", "qty"], ["Kurta", 2], ["Jeans", 1]]
with open("Semi.csv", "w", newline="") as f:
    csv.writer(f, delimiter=";").writerows(rows)
with open("Tab.txt", "w", newline="") as f:
    csv.writer(f, delimiter="\t").writerows(rows)
with open("Semi.csv", newline="") as f:
    print(list(csv.reader(f, delimiter=";")))
with open("Semi.csv", newline="") as f:
    print(list(csv.reader(f)))
```

```text title="Output"
[['item', 'qty'], ['Kurta', '2'], ['Jeans', '1']]
[['item;qty'], ['Kurta;2'], ['Jeans;1']]
```

Read with the wrong delimiter (the second list), each line is one field, `'item;qty'`. A file in the examination uses commas, so `delimiter=` is never needed there.

**`DictWriter`** writes each row from a dictionary, the columns named in `fieldnames`; `writeheader()` writes those names as the header. `DictReader` gives each row back as a dictionary, the header as its keys:

```python linenums="1"
# DictWriter: each row a dictionary, the header from its keys
import csv
orders = [{"order_id": 501, "item": "Kurta", "amount": 1598},
          {"order_id": 502, "item": "Jeans", "amount": 1299}]
with open("Orders.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["order_id", "item", "amount"])
    writer.writeheader()
    writer.writerows(orders)
with open("Orders.csv", newline="") as f:
    for row in csv.DictReader(f):
        print(row["item"], row["amount"])
```

```text title="Output"
Kurta 1598
Jeans 1299
```

```text title="Orders.csv · after the run"
order_id,item,amount
501,Kurta,1598
502,Jeans,1299
```

Neither is in the syllabus; `writer()` and `reader()` are.

</div>

## Practice: "write the rows" tasks

Each answer was run; the file it left is shown below it.

**1.** Write `make_staff()`, which writes the header `id,name,dept` and these three rows to a new file `Staff.csv`: `[1, "Neha", "Sales"]`, `[2, "Arjun", "Stock"]`, `[3, "Farah", "Sales"]`.

??? success "Answer"

    ```python linenums="1"
    import csv

    def make_staff():
        rows = [[1, "Neha", "Sales"], [2, "Arjun", "Stock"], [3, "Farah", "Sales"]]
        with open("Staff.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "name", "dept"])
            writer.writerows(rows)

    make_staff()
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="Staff.csv · after the run"
    id,name,dept
    1,Neha,Sales
    2,Arjun,Stock
    3,Farah,Sales
    ```

    *Why:* one `writerow()` for the header, one `writerows()` for the list of lists

**2.** Write `add_staff()`, which asks for an id, a name and a department and adds the row to `Staff.csv`.

```text title="Staff.csv · the file"
id,name,dept
1,Neha,Sales
2,Arjun,Stock
3,Farah,Sales
```

??? success "Answer"

    ```python linenums="1"
    import csv

    def add_staff():
        row = [int(input("Id: ")), input("Name: "), input("Dept: ")]
        with open("Staff.csv", "a", newline="") as f:
            csv.writer(f).writerow(row)

    add_staff()
    ```

    ```text title="Output"
    Id: 4
    Name: Kiran
    Dept: Stock
    ```

    ```text title="Staff.csv · after the run"
    id,name,dept
    1,Neha,Sales
    2,Arjun,Stock
    3,Farah,Sales
    4,Kiran,Stock
    ```

    *Why:* `a` keeps the four lines and adds the fifth

**3.** Write `log_sale(item, amount)`, which adds a row to `Log.csv` and writes the header `item,amount` only when the file is new. Call it twice.

??? success "Answer"

    ```python linenums="1"
    import csv

    def log_sale(item, amount):
        with open("Log.csv", "a", newline="") as f:
            writer = csv.writer(f)
            if f.tell() == 0:
                writer.writerow(["item", "amount"])
            writer.writerow([item, amount])

    log_sale("Cap", 399)
    log_sale("Belt", 450)
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="Log.csv · after the run"
    item,amount
    Cap,399
    Belt,450
    ```

    *Why:* the file is empty only at the first call, so the header is written once

**4.** Write `save_marks(marks)`, which writes a dictionary such as `{"Ira": 78, "Om": 64}` to `Marks.csv` as rows `name,marks`, with that header.

??? success "Answer"

    ```python linenums="1"
    import csv

    def save_marks(marks):
        with open("Marks.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "marks"])
            for name in marks:
                writer.writerow([name, marks[name]])

    save_marks({"Ira": 78, "Om": 64})
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="Marks.csv · after the run"
    name,marks
    Ira,78
    Om,64
    ```

    *Why:* a loop over a dictionary gives its keys; each row is a list of the key and its value

**5.** Write `add_users()`, which asks how many users, then a user id and a city for each, and adds every row to `Users.csv` with one `writerows()`.

??? success "Answer"

    ```python linenums="1"
    import csv

    def add_users():
        rows = []
        n = int(input("How many? "))
        for i in range(n):
            rows.append([input("User id: "), input("City: ")])
        with open("Users.csv", "a", newline="") as f:
            csv.writer(f).writerows(rows)

    add_users()
    ```

    ```text title="Output"
    How many? 2
    User id: neha5
    City: Pune
    User id: om12
    City: Agra
    ```

    ```text title="Users.csv · after the run"
    neha5,Pune
    om12,Agra
    ```

    *Why:* the rows are collected in a list first, then written at once

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
