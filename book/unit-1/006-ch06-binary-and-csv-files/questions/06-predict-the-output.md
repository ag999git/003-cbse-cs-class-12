# Chapter 6: Binary files and CSV files: Predict the output (12)

*Chapter 6 · Questions (online). One to three marks each. Write the output, and what is in the file where one is asked, before you open the answer. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; every program was run on Windows.*

**Q1.** What is the output? *(E · 6.3)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
with open("Customers.dat", "ab") as f:
    pickle.dump([104, "Nisha", 60], f)
    pickle.dump([105, "Kabir", 0], f)
n = 0
with open("Customers.dat", "rb") as f:
    try:
        while True:
            pickle.load(f)
            n = n + 1
    except EOFError:
        pass
print(n)
```

??? success "Answer"

    ```text title="Output"
    5
    ```

    *Why:* `ab` keeps the three records and adds two.

**Q2.** What is the output? *(M · 6.5)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
with open("Customers.dat", "rb") as f:
    rec = pickle.load(f)
rec[2] = 0
with open("Customers.dat", "rb") as f:
    print(pickle.load(f))
```

??? success "Answer"

    ```text title="Output"
    [101, 'Asha', 250]
    ```

    *Why:* The change was made to the list in memory and never dumped, so the file still holds 250.

**Q3.** What is the output? *(M · 6.3)*

```python linenums="1"
import pickle
with open("All.dat", "wb") as f:
    pickle.dump([[1, "Tee"], [2, "Cap"]], f)
with open("All.dat", "rb") as f:
    rec = pickle.load(f)
print(len(rec), rec[1][1])
```

??? success "Answer"

    ```text title="Output"
    2 Cap
    ```

    *Why:* One `dump()` of a list of two lists: one `load()` gives the whole list back.

**Q4.** What is the output? *(M · 6.4)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
with open("Customers.dat", "rb") as f:
    try:
        while True:
            rec = pickle.load(f)
            if rec[1][0] in "AEIOU":
                print(rec[1])
    except EOFError:
        pass
```

??? success "Answer"

    ```text title="Output"
    Asha
    ```

    *Why:* `rec[1][0]` is the first letter of the name.

**Q5.** What is the output? *(M · 6.2)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
with open("Customers.dat", "rb") as f:
    pickle.load(f)
    pickle.load(f)
    print(f.tell())
```

??? success "Answer"

    ```text title="Output"
    54
    ```

    *Why:* After two records of 27 bytes each the pointer is at byte 54.

**Q6.** What is the output? What does `Kit.csv` hold after the run? *(M · 6.6)*

```python linenums="1"
import csv
rows = [["Cap", 399], ["Belt", 450]]
with open("Kit.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)
with open("Kit.csv", newline="") as f:
    back = list(csv.reader(f))
print(back[1][1] == rows[1][1], back[1][1])
```

??? success "Answer"

    ```text title="Output"
    False 450
    ```

    ```text title="Kit.csv · after the run"
    Cap,399
    Belt,450
    ```


    *Why:* The number 450 comes back as the string `'450'`, which is not equal to the number.

**Q7.** What is the output? *(E · 6.7)*

```text title="Sales.csv · the file"
order_id,item,qty,amount
501,Kurta,2,1598
502,Jeans,1,1299
503,Shirt,3,2397
```

```python linenums="1"
import csv
pieces = 0
with open("Sales.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        pieces = pieces + int(row[2])
print(pieces)
```

??? success "Answer"

    ```text title="Output"
    6
    ```

    *Why:* 2 + 1 + 3 pieces, after the header is skipped.

**Q8.** What is the output? *(H · 6.7)*

```text title="Day.csv · the file"
order_id,item,qty,amount
601,Kurta,1,799
602,Jeans,2,2598
603,Kurta,2,1598
604,Scarf,1,349
605,Jeans,1,1299
```

```python linenums="1"
import csv
best = ""
with open("Day.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        if row[3] > best:
            best = row[3]
print(best)
```

??? success "Answer"

    ```text title="Output"
    799
    ```

    *Why:* The amounts are compared as strings, character by character: `"7"` comes after `"2"`, `"1"` and `"3"`, so `"799"` wins. With `int()` the answer would be 2598.

**Q9.** What is the output? *(M · 6.7)*

```text title="Sales.csv · the file"
order_id,item,qty,amount
501,Kurta,2,1598
502,Jeans,1,1299
503,Shirt,3,2397
```

```python linenums="1"
import csv
with open("Sales.csv", newline="") as f:
    reader = csv.reader(f)
    rows = list(reader)
    again = list(reader)
print(len(rows), len(again))
```

??? success "Answer"

    ```text title="Output"
    4 0
    ```

    *Why:* A reader gives each row once: after `list(reader)` it is at the end.

**Q10.** What is the output? *(E · 6.6)*

```python linenums="1"
import csv
with open("Bill.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Cap", 2 * 199])
    w.writerow(["Total", 398 + 450])
with open("Bill.csv") as f:
    print(f.read(), end="")
```

??? success "Answer"

    ```text title="Output"
    Cap,398
    Total,848
    ```

    *Why:* The writer writes the value of each expression, as its digits.

**Q11.** What is the output? What does `One.dat` hold after the run? *(M · 6.5)*

```python linenums="1"
import pickle
with open("One.dat", "wb") as f:
    pickle.dump({"name": "Asha", "points": 250}, f)
with open("One.dat", "rb") as f:
    rec = pickle.load(f)
rec["points"] = rec["points"] + 50
with open("Two.dat", "wb") as f:
    pickle.dump(rec, f)
with open("Two.dat", "rb") as f:
    print(pickle.load(f))
```

??? success "Answer"

    ```text title="Output"
    {'name': 'Asha', 'points': 300}
    ```

    ```text title="One.dat · after the run: the records in it"
    {'name': 'Asha', 'points': 250}
    ```


    *Why:* The changed dictionary went to `Two.dat`; `One.dat` still holds 250.

**Q12.** What is the output? *(E · 6.2)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
count = 0
with open("Customers.dat", "rb") as f:
    try:
        while True:
            rec = pickle.load(f)
            count = count + rec[2]
    except EOFError:
        print("the end after", count)
```

??? success "Answer"

    ```text title="Output"
    the end after 450
    ```

    *Why:* The points are added: 250 + 80 + 120.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
