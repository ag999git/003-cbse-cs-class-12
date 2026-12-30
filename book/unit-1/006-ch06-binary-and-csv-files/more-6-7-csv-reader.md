# Online for 6.7: reading a CSV file with `reader()`

*Chapter 6 · section 6.7. The book counts the orders and totals them, skips the header with `next()`, and copies the big orders; this page finds the largest order, the orders of one item and the total for each item, traces the running total, shows why a value must be converted first, and has six CSV tasks to write*

## More on 6.7: the largest order, the orders of one item, and the total for each item

These three use a longer day, `Day.csv`, with two orders of some items:

```text title="Day.csv · the file"
order_id,item,qty,amount
601,Kurta,1,799
602,Jeans,2,2598
603,Kurta,2,1598
604,Scarf,1,349
605,Jeans,1,1299
```

**The largest order.** `best` keeps the row with the largest amount so far; `None` means "no row yet", so the first row is always kept. The test compares numbers: as strings, `'799'` would beat `'2598'`.

```python linenums="1"
# the largest order of the day
import csv

def largest_order():
    best = None
    with open("Day.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if best is None or int(row[3]) > int(best[3]):
                best = row
    print("Largest:", best[0], best[1], best[3])

largest_order()
```

```text title="Output"
Largest: 602 Jeans 2598
```

**The orders of one item.** A test on the item, and a sum of the quantities:

```python linenums="1"
# the orders of one item, and how many pieces
import csv

def orders_of(item):
    pieces = 0
    with open("Day.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[1] == item:
                print(row[0], row[2], row[3])
                pieces = pieces + int(row[2])
    print(pieces, item, "in all")

orders_of("Kurta")
```

```text title="Output"
601 1 799
603 2 1598
3 Kurta in all
```

**The total for each item.** A dictionary keeps one total for each item. `totals.get(item, 0)` gives the total so far, or 0 for an item not seen yet (Class XI, dictionaries):

```python linenums="1"
# the total for each item, in a dictionary
import csv

def total_per_item():
    totals = {}
    with open("Day.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            item = row[1]
            totals[item] = totals.get(item, 0) + int(row[3])
    for item in totals:
        print(item, totals[item])

total_per_item()
```

```text title="Output"
Kurta 2397
Jeans 3897
Scarf 349
```

## Explained: the running total, row by row

The function `total_sales()` of section 6.7, after `next(reader)` has taken the header:

| `row` | The amount | `count` | `total` |
| --- | --- | --- | --- |
| before the loop |  | `0` | `0` |
| `['501', 'Kurta', '2', '1598']` | `int('1598')` is `1598` | `1` | `1598` |
| `['502', 'Jeans', '1', '1299']` | `int('1299')` is `1299` | `2` | `2897` |
| `['503', 'Shirt', '3', '2397']` | `int('2397')` is `2397` | `3` | `5294` |

Each turn adds one to `count` and the amount, as a number, to `total`. Without `int()`, line 12 would add a string to the number 0 and stop with a `TypeError` at the first row.

```text title="Without int(): the error"
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

## Explained: convert before you calculate

A field from the reader is a string, and the string operators do something different from the number ones (Class XI, strings):

```python linenums="1"
# convert before you calculate
row = ["501", "Kurta", "2", "1598"]
print(row[3] + "50")
print(int(row[3]) + 50)
print(row[2] * 3)
print(int(row[2]) * 3)
print(int("007"))
```

```text title="Output"
159850
1648
222
6
7
```

| Line | Strings | Numbers |
| --- | --- | --- |
| 3 and 4 | `+` joins: `'1598' + '50'` is `'159850'` | `+` adds: 1648 |
| 5 and 6 | `*` repeats: `'2' * 3` is `'222'` | `*` multiplies: 6 |
| 7 | `"007"` keeps its zeros | `int("007")` is 7: the zeros are gone |

So convert a field just before a sum, a product or a `>` test, and leave ids such as `"007"` as strings: they are only compared, and their zeros matter.

## Beyond the syllabus: `next(reader, None)`, and a line break inside a field

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

**An empty file.** `next(reader)` on a file with no rows raises `StopIteration`. Given a second value, `next(reader, None)` returns that value in place of the error, so a program can test for an empty file:

```python linenums="1"
# a file with nothing in it: next(reader) and next(reader, None)
import csv
with open("Empty.csv", newline="") as f:
    reader = csv.reader(f)
    print(next(reader, None))
with open("Empty.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
```

```text title="Output and error"
None
Error on line 8:
StopIteration
```

**A line break inside a field.** The writer puts such a value in quotes; the reader joins the two lines back into one field. The file has two lines but one row:

```python linenums="1"
# a value with a line break in it
import csv
with open("Notes.csv", "w", newline="") as f:
    csv.writer(f).writerow(["Kurta", "wash cold\ndry in shade"])
with open("Notes.csv", newline="") as f:
    for row in csv.reader(f):
        print(row)
with open("Notes.csv") as f:
    print(len(f.readlines()), "lines in the file")
```

```text title="Output"
['Kurta', 'wash cold\ndry in shade']
2 lines in the file
```

This is why the `csv` module, and not `split(",")`, should read a CSV file. The papers' files have neither case.

</div>

## See it: the CSV reader

The interactive page [the CSV reader](see-it-the-csv-reader.md) moves down `Sales.csv` a row at a time; choose whether the file has a header and whether `next(reader)` is used, and watch the count and the total.

## Practice: the papers' CSV tasks, with new files

The papers ask for these shapes: count the rows that pass a test, total or average a column, find the largest, search by an id, copy the matches; some files have a header and some do not. The files here are new.

**1.** `Marks.csv` has the header `roll,name,marks`. Write `count_above(m)`, which returns the number of students with more than `m` marks. Call it with 60.

```text title="Marks.csv · the file"
roll,name,marks
1,Ira,78
2,Om,64
3,Zoya,91
4,Kabir,58
```

??? success "Answer"

    ```python linenums="1"
    import csv

    def count_above(m):
        count = 0
        with open("Marks.csv", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if int(row[2]) > m:
                    count = count + 1
        return count

    print(count_above(60))
    ```

    ```text title="Output"
    3
    ```

    *Why:* 78, 64 and 91 are above 60; `int()` before the comparison

**2.** Write `average_marks()`, which displays the average marks of `Marks.csv`.

```text title="Marks.csv · the file"
roll,name,marks
1,Ira,78
2,Om,64
3,Zoya,91
4,Kabir,58
```

??? success "Answer"

    ```python linenums="1"
    import csv

    def average_marks():
        total = 0
        count = 0
        with open("Marks.csv", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                total = total + int(row[2])
                count = count + 1
        print("Average:", total / count)

    average_marks()
    ```

    ```text title="Output"
    Average: 72.75
    ```

    *Why:* the total and the count, then one division after the loop

**3.** Write `show_topper()`, which displays the name and the marks of the student with the highest marks.

```text title="Marks.csv · the file"
roll,name,marks
1,Ira,78
2,Om,64
3,Zoya,91
4,Kabir,58
```

??? success "Answer"

    ```python linenums="1"
    import csv

    def show_topper():
        top = None
        with open("Marks.csv", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if top is None or int(row[2]) > int(top[2]):
                    top = row
        print(top[1], top[2])

    show_topper()
    ```

    ```text title="Output"
    Zoya 91
    ```

    *Why:* keep the best row so far; compare numbers, not strings

**4.** `Rentals.csv` has **no header**; each row is `[rental_id, vehicle, charge]`. Write `count_cars()`, which displays the number of rentals of a Car and their total charge.

```text title="Rentals.csv · the file"
R1,Scooter,450
R2,Car,2200
R3,Bike,300
R4,Car,2600
```

??? success "Answer"

    ```python linenums="1"
    import csv

    def count_cars():
        count = 0
        total = 0
        with open("Rentals.csv", newline="") as f:
            for row in csv.reader(f):
                if row[1] == "Car":
                    count = count + 1
                    total = total + int(row[2])
        print(count, "cars, total", total)

    count_cars()
    ```

    ```text title="Output"
    2 cars, total 4800
    ```

    *Why:* no header, so no `next()`: with it, the first rental would be lost

**5.** Write `copy_toppers()`, which copies the rows of `Marks.csv` with 75 marks or more to a new file `Top.csv`, with the same header.

```text title="Marks.csv · the file"
roll,name,marks
1,Ira,78
2,Om,64
3,Zoya,91
4,Kabir,58
```

??? success "Answer"

    ```python linenums="1"
    import csv

    def copy_toppers():
        with open("Marks.csv", newline="") as src, \
             open("Top.csv", "w", newline="") as dst:
            reader = csv.reader(src)
            writer = csv.writer(dst)
            writer.writerow(next(reader))
            for row in reader:
                if int(row[2]) >= 75:
                    writer.writerow(row)

    copy_toppers()
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="Top.csv · after the run"
    roll,name,marks
    1,Ira,78
    3,Zoya,91
    ```

    *Why:* `next(reader)` gives the header row, and `writerow()` writes it to the copy

**6.** Write `find_roll(r)`, which displays the name of roll number `r` in `Marks.csv`, or "Not found".

```text title="Marks.csv · the file"
roll,name,marks
1,Ira,78
2,Om,64
3,Zoya,91
4,Kabir,58
```

??? success "Answer"

    ```python linenums="1"
    import csv

    def find_roll(r):
        found = False
        with open("Marks.csv", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if row[0] == str(r):
                    print(row[1])
                    found = True
        if not found:
            print("Not found")

    find_roll(3)
    find_roll(8)
    ```

    ```text title="Output"
    Zoya
    Not found
    ```

    *Why:* the roll in the file is a string; `str(r)` makes the two sides the same type

## Trace it yourself

The page [Trace it yourself](practice-trace-it-yourself.md) has three CSV loops on a new file, row by row, with `int()` and a total, a largest value and a count, for you to fill in and check (the total of this section is traced above).

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
