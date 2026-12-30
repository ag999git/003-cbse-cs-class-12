# Online for 6.2: `dump()` and `load()`

*Chapter 6 · section 6.2. The book has the records of `Customers.dat`, each `tell()` and the reading loop, as Figures 6.2 and 6.3; this page shows the file growing and each `load()` as frames, the records as tuples and dictionaries, how each kind of file ends, and eight "what does it print?" questions*

![The records of Customers.dat and each tell()](../../assets/images/ch06/c06-records-v2.png){ width="680" }

*Figure 6.2, larger: one record for each `dump()`, and where each one starts.*

## Explained: the file growing, one `dump()` at a time

![Customers.dat after each dump()](../../assets/images/ch06/c06-file-grows.png){ width="680" }

*Each `dump()` adds one record at the end; `tell()` after it gives the size of the file so far.*

The records take 27, 27 and 28 bytes: Meera's name has one letter more. So the file is 82 bytes, and no record has a fixed size. That is why a program cannot jump to "record 3": it has to `load()` the records before it.

## Explained: each `load()` in turn

![Four load() calls on Customers.dat](../../assets/images/ch06/c06-load-frames.png){ width="680" }

*Each `load()` starts at the pointer and reads one record; the fourth finds the end of the file and raises `EOFError`.*

![The reading loop](../../assets/images/ch06/c06-reading-loop-v1.png){ width="420" }

*Figure 6.3, larger: the reading loop, which ends when `load()` raises `EOFError`.*

## More on 6.2: the same records as tuples and dictionaries

A record can be any Python object. As a **tuple**, it comes back a tuple, read by the same indexes:

```python linenums="1"
# the same customers, as tuples
import pickle
with open("Customers.dat", "wb") as f:
    pickle.dump((101, "Asha", 250), f)
    pickle.dump((102, "Ravi", 80), f)
with open("Customers.dat", "rb") as f:
    rec = pickle.load(f)
    print(rec, type(rec).__name__)
    print(rec[1], rec[2])
```

```text title="Output"
(101, 'Asha', 250) tuple
Asha 250
```

As a **dictionary**, each value has a name, and `rec["points"]` says more than `rec[2]`. The reading loop is the same: only the way a value is taken out changes.

```python linenums="1"
# the same customers, as dictionaries
import pickle
with open("Customers.dat", "wb") as f:
    pickle.dump({"id": 101, "name": "Asha", "points": 250}, f)
    pickle.dump({"id": 102, "name": "Ravi", "points": 80}, f)
with open("Customers.dat", "rb") as f:
    try:
        while True:
            rec = pickle.load(f)
            print(rec["name"], rec["points"])
    except EOFError:
        pass
```

```text title="Output"
Asha 250
Ravi 80
```

**Which to use?** The papers use lists, and some use dictionaries (`{show_no: [title, genre]}`, section 6.5 page). A tuple cannot be changed, so a program that updates a record turns it into a list first.

### A count of the customers with more than 100 points

The reading loop with a test and a counter: Asha (250) and Meera (120) pass, Ravi (80) does not. The function **returns** the count; the call prints it.

```python linenums="1"
# count the customers with more than 100 points
import pickle

def count_loyal():
    count = 0
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] > 100:
                    count = count + 1
        except EOFError:
            pass
    return count

print(count_loyal(), "customers above 100 points")
```

```text title="Output"
2 customers above 100 points
```

## Explained: the end of a file in Chapters 5 and 6

Every way of reading must tell the program that the file is over. Each row below was run on a real file, reading once more after the last line, record or row:

| Reading with | At the end it gives | Seen as |
| --- | --- | --- |
| `read()` (text) | an empty string | `''` |
| `readline()` (text) | an empty string | `''` |
| `readlines()` (text) | an empty list | `[]` |
| `for line in f` (text) | the loop just ends | `the loop ended` |
| `pickle.load(f)` (binary) | the error `EOFError` | `EOFError` |
| `next(reader)` (CSV) | the error `StopIteration` | `StopIteration` |

**The two that raise an error** are the ones a loop must catch or avoid: `load()` with `try` and `except EOFError` (Chapter 4), and `next()`, which a `for` loop over the reader never lets happen.

## See it: the binary file

The interactive page [the binary file](see-it-the-binary-file.md) dumps the records one at a time, shows where each one starts, and then `load()`s them one by one, up to the `EOFError` (part 1).

## Practice: eight "what does it print?" questions on `dump()` and `load()`

Work each out first, then open the answer. Every answer was made by running the program.

**1.** What does it print?

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    pickle.dump([1, 2], f)
    pickle.dump([3, 4], f)
with open("T.dat", "rb") as f:
    print(pickle.load(f))
```

??? success "Answer"

    ```text title="Output"
    [1, 2]
    ```

    *Why:* One `load()` gives one object, the first that was dumped; the second stays in the file, unread.

**2.** What does it print?

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    pickle.dump([4, 5, 6, 7], f)
with open("T.dat", "rb") as f:
    rec = pickle.load(f)
print(len(rec), rec[-1])
```

??? success "Answer"

    ```text title="Output"
    4 7
    ```

    *Why:* One `dump()` of a list of four gives one object back: the list, with all four items.

**3.** What does it print?

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    pickle.dump((5, "Kurta"), f)
with open("T.dat", "rb") as f:
    rec = pickle.load(f)
print(type(rec).__name__, rec[1])
```

??? success "Answer"

    ```text title="Output"
    tuple Kurta
    ```

    *Why:* `pickle` keeps the type: a tuple comes back a tuple.

**4.** What does it print?

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    for n in (10, 20, 30):
        pickle.dump(n, f)
total = 0
with open("T.dat", "rb") as f:
    for i in range(3):
        total = total + pickle.load(f)
print(total)
```

??? success "Answer"

    ```text title="Output"
    60
    ```

    *Why:* Three `dump()` calls write three numbers; three `load()` calls give them back, as numbers.

**5.** What does it print?

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    pickle.dump({"qty": 2}, f)
with open("T.dat", "rb") as f:
    rec = pickle.load(f)
print(rec["qty"] * 3)
```

??? success "Answer"

    ```text title="Output"
    6
    ```

    *Why:* A dictionary comes back a dictionary, and its value a number.

**6.** What does it print?

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    pickle.dump([1], f)
with open("T.dat", "wb") as f:
    pickle.dump([2], f)
with open("T.dat", "rb") as f:
    try:
        while True:
            print(pickle.load(f))
    except EOFError:
        pass
```

??? success "Answer"

    ```text title="Output"
    [2]
    ```

    *Why:* The second `wb` empties the file, so only `[2]` is in it.

**7.** What does it print?

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    pickle.dump([1, 2], f)
with open("T.dat", "rb") as f:
    rec = pickle.load(f)
rec.append(3)
print(rec)
with open("T.dat", "rb") as f:
    print(pickle.load(f))
```

??? success "Answer"

    ```text title="Output"
    [1, 2, 3]
    [1, 2]
    ```

    *Why:* The change is made to the list in memory; the file still holds `[1, 2]` until the list is dumped again.

**8.** What does it print?

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    pass
with open("T.dat", "rb") as f:
    try:
        print(pickle.load(f))
    except EOFError:
        print("empty")
```

??? success "Answer"

    ```text title="Output"
    empty
    ```

    *Why:* `wb` made an empty file; the first `load()` finds no object and raises `EOFError`.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
