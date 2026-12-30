# Chapter 6: Binary files and CSV files: Find and correct the errors (6)

*Chapter 6 · Questions (online). Two marks each, ½ or 1 for each correction, as in the papers. Write the corrected code and underline each change. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; every program was run on Windows.*

**Q1.** The code below has errors. Rewrite it correctly. *(E · 6.2–6.7)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
def show():
    f = open("Customers.dat", "r")
    try:
        while True:
            rec = pickle.load(f)
            print(rec[1])
    except EOFError
        f.close()
show()
```

??? success "Answer"

    As written: Python stops with `SyntaxError` before any line runs.

    The corrections: line 3: mode `"rb"`: `pickle` reads bytes, not text; line 8: the colon after `except EOFError`.

    ```python linenums="1"
    import pickle
    def show():
        f = open("Customers.dat", "rb")
        try:
            while True:
                rec = pickle.load(f)
                print(rec[1])
        except EOFError:
            f.close()
    show()
    ```

    ```text title="Output"
    Asha
    Ravi
    Meera
    ```

**Q2.** The code below has errors. Rewrite it correctly. *(E · 6.2–6.7)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
def add(rec):
    with open("Customers.dat", "wb") as f:
        pickle.dump(f, rec)
add([104, "Nisha", 60])
```

??? success "Answer"

    As written: Python stops with `TypeError` on line 4.

    *`Customers.dat`, after the faulty run: the file is empty (0 bytes).*



    The corrections: line 3: mode `"ab"`, to keep the records already there (`wb` empties the file); line 4: `dump(rec, f)`: the record first, the file second.

    ```python linenums="1"
    import pickle
    def add(rec):
        with open("Customers.dat", "ab") as f:
            pickle.dump(rec, f)
    add([104, "Nisha", 60])
    ```


    ```text title="Customers.dat · after the run: the records in it"
    [101, 'Asha', 250]
    [102, 'Ravi', 80]
    [103, 'Meera', 120]
    [104, 'Nisha', 60]
    ```

**Q3.** The code below has errors. Rewrite it correctly. *(E · 6.2–6.7)*

```text title="Sales.csv · the file"
order_id,item,qty,amount
501,Kurta,2,1598
502,Jeans,1,1299
503,Shirt,3,2397
```

```python linenums="1"
import csv
with open("Sales.csv", "a", newline="") as f:
    w = csv.writer("Sales.csv")
    w.writerow(504, "Cap", 1, 399)
```

??? success "Answer"

    As written: Python stops with `TypeError` on line 3.

    ```text title="Sales.csv · after the faulty run"
    order_id,item,qty,amount
    501,Kurta,2,1598
    502,Jeans,1,1299
    503,Shirt,3,2397
    ```



    The corrections: line 3: `csv.writer(f)` takes the file object, not its name; line 4: `writerow()` takes one list.

    ```python linenums="1"
    import csv
    with open("Sales.csv", "a", newline="") as f:
        w = csv.writer(f)
        w.writerow([504, "Cap", 1, 399])
    ```


    ```text title="Sales.csv · after the run"
    order_id,item,qty,amount
    501,Kurta,2,1598
    502,Jeans,1,1299
    503,Shirt,3,2397
    504,Cap,1,399
    ```

**Q4.** The code below has errors. Rewrite it correctly. *(M · 6.2–6.7)*

```text title="Sales.csv · the file"
order_id,item,qty,amount
501,Kurta,2,1598
502,Jeans,1,1299
503,Shirt,3,2397
```

```python linenums="1"
import csv
def total():
    t = 0
    with open("Sales.csv", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            t = t + row[3]
    return t
print(total())
```

??? success "Answer"

    As written: Python stops with `TypeError` on line 7.

    The corrections: after line 5: `next(reader)`, to skip the header row; line 7: `int(row[3])`: the amount is a string.

    ```python linenums="1"
    import csv
    def total():
        t = 0
        with open("Sales.csv", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                t = t + int(row[3])
        return t
    print(total())
    ```

    ```text title="Output"
    5294
    ```

**Q5.** The code below has errors. Rewrite it correctly. *(M · 6.2–6.7)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
def show_above(limit):
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                found = False
                rec = pickle.load(f)
                if rec[2] > limit:
                    print(rec[1])
                    found = True
        except EOFError:
            pass
    if not found:
        print("None above", limit)
show_above(200)
```

??? success "Answer"

    As written: It runs, but wrongly.

    ```text title="Output"
    Asha
    None above 200
    ```


    The corrections: line 6: `found = False` goes before the loop (line 3): inside, it goes back to `False` at every record, so only the last record decides.

    ```python linenums="1"
    import pickle
    def show_above(limit):
        found = False
        with open("Customers.dat", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[2] > limit:
                        print(rec[1])
                        found = True
            except EOFError:
                pass
        if not found:
            print("None above", limit)
    show_above(200)
    ```

    ```text title="Output"
    Asha
    ```

**Q6.** The code below has errors. Rewrite it correctly. *(M · 6.2–6.7)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
customers = []
with open("Customers.dat", "rb") as f:
    try:
        while True:
            customers.append(pickle.load(f))
    except EOFError:
        pass
for rec in customers:
    if rec[0] == 103:
        rec[2] =+ 50
with open("Customers.dat", "ab") as f:
    for rec in customers:
        pickle.dump(rec, f)
```

??? success "Answer"

    As written: It runs, but wrongly.

    ```text title="Customers.dat · after the faulty run: the records in it"
    [101, 'Asha', 250]
    [102, 'Ravi', 80]
    [103, 'Meera', 120]
    [101, 'Asha', 250]
    [102, 'Ravi', 80]
    [103, 'Meera', 50]
    ```



    The corrections: line 11: `rec[2] = rec[2] + 50` (`=+ 50` sets the points to 50); line 12: mode `"wb"` for the write-back (`ab` adds every record a second time).

    ```python linenums="1"
    import pickle
    customers = []
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                customers.append(pickle.load(f))
        except EOFError:
            pass
    for rec in customers:
        if rec[0] == 103:
            rec[2] = rec[2] + 50
    with open("Customers.dat", "wb") as f:
        for rec in customers:
            pickle.dump(rec, f)
    ```


    ```text title="Customers.dat · after the run: the records in it"
    [101, 'Asha', 250]
    [102, 'Ravi', 80]
    [103, 'Meera', 170]
    ```

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
