# Online for 6.3: create, add and show

*Chapter 6 · section 6.3. The book has the functions that create a file, add records and show them; this page draws a list of records as a grid, runs the same program three times with `wb` and with `ab`, writes the functions with tuples and dictionaries, adds to a file written as one dictionary, and has five functions to write*

## Explained: the indexes of a list of records

A program that reads all the records into a list holds a list of lists. Two indexes reach one value: the first picks the record, the second the field in it.

![The records as a grid](../../assets/images/ch06/c06-records-grid.png){ width="560" }

*`records[1][2]` is record 1 (Ravi), field 2 (the points): 80.*

```python linenums="1"
# a list of records, and one value in it
records = [[101, "Asha", 250], [102, "Ravi", 80], [103, "Meera", 120]]
print(records[1])
print(records[1][2])
print(records[2][1])
```

```text title="Output"
[102, 'Ravi', 80]
80
Meera
```

## Explained: run it three times: `wb` and `ab`

The program below adds two customers. It was run three times in the same folder, once with `"wb"` in place of `{mode}` and once with `"ab"`:

```python linenums="1"
# add two customers
import pickle
with open("New.dat", "wb") as f:
    pickle.dump([104, "Nisha", 40], f)
    pickle.dump([105, "Kabir", 60], f)
```

|  | With `wb` | With `ab` |
| --- | --- | --- |
| Run 1 | 2 records, 56 bytes | 2 records, 56 bytes |
| Run 2 | 2 records, 56 bytes | 4 records, 112 bytes |
| Run 3 | 2 records, 56 bytes | 6 records, 168 bytes |

**`wb` starts the file again at every run,** so it always holds the two new records. **`ab` keeps what is there** and adds two at each run: after three runs Nisha and Kabir are in it three times. So a function that *creates* a file uses `wb`, and one that *adds* to it uses `ab`; a program run twice with the wrong one shows it at once.

```text title="New.dat · after three runs with ab: the records in it"
[104, 'Nisha', 40]
[105, 'Kabir', 60]
[104, 'Nisha', 40]
[105, 'Kabir', 60]
[104, 'Nisha', 40]
[105, 'Kabir', 60]
```

## More on 6.3: the same functions with tuples and with dictionaries as records

**Tuples.** `cid, name, points = pickle.load(f)` unpacks each record into three names (Class XI): the program reads as plain words.

```text title="Customers.dat · the file: the records in it"
(101, 'Asha', 250)
(102, 'Ravi', 80)
(103, 'Meera', 120)
```

```python linenums="1"
# add and show, with each record a tuple
import pickle

def add_customer(cid, name, points):
    with open("Customers.dat", "ab") as f:
        pickle.dump((cid, name, points), f)

def show_all():
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                cid, name, points = pickle.load(f)
                print(cid, name, points)
        except EOFError:
            pass

add_customer(104, "Nisha", 40)
show_all()
```

```text title="Output"
101 Asha 250
102 Ravi 80
103 Meera 120
104 Nisha 40
```

**Dictionaries.** The same output, each value taken out by its key.

```text title="Customers.dat · the file: the records in it"
{'id': 101, 'name': 'Asha', 'points': 250}
{'id': 102, 'name': 'Ravi', 'points': 80}
{'id': 103, 'name': 'Meera', 'points': 120}
```

```python linenums="1"
# add and show, with each record a dictionary
import pickle

def add_customer(cid, name, points):
    rec = {"id": cid, "name": name, "points": points}
    with open("Customers.dat", "ab") as f:
        pickle.dump(rec, f)

def show_all():
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                print(rec["id"], rec["name"], rec["points"])
        except EOFError:
            pass

add_customer(104, "Nisha", 40)
show_all()
```

```text title="Output"
101 Asha 250
102 Ravi 80
103 Meera 120
104 Nisha 40
```

### Adding to a file written as one dictionary

Some files are written by **one** `dump()` of a whole dictionary, with the ids as keys. Then the file is one object: `ab` would add a second dictionary after it, which the program's single `load()` would never read. So the program loads the dictionary, adds the key, and dumps it all back with `wb`, as an update does (section 6.5).

```text title="Points.dat · the file: the records in it"
{101: ['Asha', 250], 102: ['Ravi', 80], 103: ['Meera', 120]}
```

```python linenums="1"
# Points.dat holds ONE dictionary: {id: [name, points]}
import pickle

def add_customer(cid, name, points):
    with open("Points.dat", "rb") as f:
        book = pickle.load(f)              # the whole file is one object
    book[cid] = [name, points]
    with open("Points.dat", "wb") as f:
        pickle.dump(book, f)               # the whole dictionary back

add_customer(104, "Nisha", 40)
with open("Points.dat", "rb") as f:
    print(pickle.load(f))
```

```text title="Output"
{101: ['Asha', 250], 102: ['Ravi', 80], 103: ['Meera', 120], 104: ['Nisha', 40]}
```

```text title="Points.dat · after the run: the records in it"
{101: ['Asha', 250], 102: ['Ravi', 80], 103: ['Meera', 120], 104: ['Nisha', 40]}
```

## See it: the binary file

The interactive page [the binary file](see-it-the-binary-file.md) adds Nisha and Kabir with `ab`, or opens the file with `wb` by mistake, and shows the file after each (part 2).

## Practice: five "write the function" tasks

The file `Goods.dat` holds the items of the store, each `[code, name, price]`.

**1.** Write `create_items()`, which asks for the code, the name and the price of items and writes each as a list `[code, name, price]` to a new file `Goods.dat`, until the user answers `n` to "More (y/n)?".

??? success "Answer"

    ```python linenums="1"
    import pickle

    def create_items():
        with open("Goods.dat", "wb") as f:
            while True:
                code = int(input("Code: "))
                name = input("Name: ")
                price = int(input("Price: "))
                pickle.dump([code, name, price], f)
                if input("More (y/n)? ") != "y":
                    break

    create_items()
    ```

    ```text title="Output"
    Code: 11
    Name: Kurta
    Price: 799
    More (y/n)? y
    Code: 12
    Name: Jeans
    Price: 1299
    More (y/n)? n
    ```

    ```text title="Goods.dat · after the run: the records in it"
    [11, 'Kurta', 799]
    [12, 'Jeans', 1299]
    ```

    *Why:* `wb` makes the file new; `int()` keeps the code and the price numbers

**2.** Write `add_item(code, name, price)`, which adds one item to the end of `Goods.dat`, and call it for the item 14, Belt, 450.

```text title="Goods.dat · the file: the records in it"
[11, 'Kurta', 799]
[12, 'Jeans', 1299]
[13, 'Scarf', 349]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def add_item(code, name, price):
        with open("Goods.dat", "ab") as f:
            pickle.dump([code, name, price], f)

    add_item(14, "Belt", 450)
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="Goods.dat · after the run: the records in it"
    [11, 'Kurta', 799]
    [12, 'Jeans', 1299]
    [13, 'Scarf', 349]
    [14, 'Belt', 450]
    ```

    *Why:* `ab` keeps the three items and adds the fourth after them

**3.** Write `show_items()`, which displays every item of `Goods.dat` as "code name price".

```text title="Goods.dat · the file: the records in it"
[11, 'Kurta', 799]
[12, 'Jeans', 1299]
[13, 'Scarf', 349]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def show_items():
        with open("Goods.dat", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    print(rec[0], rec[1], rec[2])
            except EOFError:
                pass

    show_items()
    ```

    ```text title="Output"
    11 Kurta 799
    12 Jeans 1299
    13 Scarf 349
    ```

    *Why:* the reading loop, with one `print()` for each record

**4.** Write `count_items()`, which returns the number of items in `Goods.dat`.

```text title="Goods.dat · the file: the records in it"
[11, 'Kurta', 799]
[12, 'Jeans', 1299]
[13, 'Scarf', 349]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def count_items():
        count = 0
        with open("Goods.dat", "rb") as f:
            try:
                while True:
                    pickle.load(f)
                    count = count + 1
            except EOFError:
                pass
        return count

    print(count_items())
    ```

    ```text title="Output"
    3
    ```

    *Why:* each `load()` that works is one item; `return` after the loop

**5.** Write `total_value()`, which returns the total of the prices in `Goods.dat`.

```text title="Goods.dat · the file: the records in it"
[11, 'Kurta', 799]
[12, 'Jeans', 1299]
[13, 'Scarf', 349]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def total_value():
        total = 0
        with open("Goods.dat", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    total = total + rec[2]
            except EOFError:
                pass
        return total

    print(total_value())
    ```

    ```text title="Output"
    2447
    ```

    *Why:* the prices were pickled as numbers, so they add without `int()`

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
