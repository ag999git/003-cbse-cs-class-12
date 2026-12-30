# Chapter 6: Binary files and CSV files: Multiple-choice questions (12)

*Chapter 6 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; every program was run on Windows.*

**Q1.** `Customers.dat` holds three records. Which mode keeps them, adds a record at the end, and can also read the file? *(M · 6.1)*

(a) `"rb"` (b) `"wb+"` (c) `"ab+"` (d) `"a"`

**Answer.** (c) `"ab+"`. *Why:* `rb` cannot write (`io.UnsupportedOperation`); `wb+` empties the file first, so only the new record was left; `a` is a text mode, and `pickle.dump()` stopped with a `TypeError`. `ab+` left four records.

**Q2.** What is the output? *(E · 6.2)*

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    pickle.dump((7, "Cap"), f)
with open("T.dat", "rb") as f:
    x = pickle.load(f)
print(type(x).__name__)
```

(a) `list` (b) `tuple` (c) `str` (d) `bytes`

**Answer.** (b) `tuple`. *Why:* `pickle` gives back an object of the same type.

**Q3.** What is the output? *(E · 6.2)*

```text title="Customers.dat · the file: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```python linenums="1"
import pickle
n = 0
with open("Customers.dat", "rb") as f:
    try:
        while True:
            pickle.load(f)
            n = n + 1
    except EOFError:
        print(n, "loaded")
```

(a) `2 loaded` (b) `3 loaded` (c) `4 loaded` (d) `0 loaded`

**Answer.** (b) `3 loaded`. *Why:* Three `load()` calls work; the fourth raises `EOFError`, and the `except` prints the count.

**Q4.** Which error does `pickle.load()` raise when no record is left in the file? *(E · 6.2)*

(a) `StopIteration` (b) `EOFError` (c) `ValueError` (d) `FileNotFoundError`

**Answer.** (b) `EOFError`. *Why:* The reading loop catches it to stop. `StopIteration` is what `next()` raises at the end of a CSV reader.

**Q5.** What happens when this program runs? *(M · 6.2)*

```python linenums="1"
import pickle
rec = [104, "Nisha", 60]
with open("New.dat", "wb") as f:
    pickle.dump(f, rec)
```

(a) it writes the record (b) `TypeError`: the arguments are the wrong way round (c) it writes the file's name (d) `EOFError`

**Answer.** (b) `TypeError`: the arguments are the wrong way round. *Why:* `dump()` takes the object first and the file second. Here the list was taken as the file, and a list cannot be written to: `TypeError: file must have a 'write' attribute`.

**Q6.** Which call writes a whole list of rows to a CSV file at once? *(E · 6.6)*

(a) `writer.writerow()` (b) `writer.writerows()` (c) `pickle.dump()` (d) `csv.reader()`

**Answer.** (b) `writer.writerows()`. *Why:* `writerow()` writes one row; `writerows()` one row for each inner list.

**Q7.** `Sales.csv` is the file of section 6.6. What is the output? *(M · 6.7)*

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
    next(reader)
    first = next(reader)
print(first[2] * 2)
```

(a) `4` (b) `22` (c) `2` (d) `2 2`

**Answer.** (b) `22`. *Why:* The quantity is the string `'2'`; a string times 2 is the string twice.

**Q8.** What is the output? *(M · 6.6)*

```python linenums="1"
import csv
with open("T.csv", "w", newline="") as f:
    print(csv.writer(f).writerows([[7, "Tee"], [9, "Cap"]]))
```

(a) `2` (b) `14` (c) `[7, 9]` (d) `None`

**Answer.** (d) `None`. *Why:* Unlike `writerow()`, `writerows()` gives back nothing: `None`. The two rows are still written.

**Q9.** Which `open()` is right for `csv.reader()`? *(M · 6.7)*

(a) `open("Sales.csv", "rb")` (b) `open("Sales.csv", newline="")` (c) `open("Sales.csv", "wb")` (d) `open("Sales.csv", "w")`

**Answer.** (b) `open("Sales.csv", newline="")`. *Why:* A CSV file is a text file. Opened in `rb`, the reader stops at once: `_csv.Error: iterator should return strings, not bytes (the file should be opened in text mode)`; `wb` and `w` empty the file.

**Q10.** `Day.csv` has a header and five orders. What is the output? *(M · 6.7)*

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
with open("Day.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    n = 0
    for row in reader:
        if row[1] == "Kurta":
            n = n + int(row[2])
print(n)
```

(a) `2` (b) `3` (c) `12` (d) `5`

**Answer.** (b) `3`. *Why:* Two Kurta orders, of 1 and 2 pieces: `int()` makes the sum 3.

**Q11.** `Customers.dat` holds three records. What happens when this program runs? *(M · 6.3)*

```python linenums="1"
import pickle
open("Customers.dat", "wb").close()
with open("Customers.dat", "rb") as f:
    print(pickle.load(f))
```

(a) it prints the first record (b) it prints `[]` (c) `EOFError` (d) it prints the three records

**Answer.** (c) `EOFError`. *Why:* Opening in `wb` emptied the file, so the first `load()` finds nothing.

**Q12.** Which of these is true of a CSV file? *(E · 6.6)*

(a) it is opened in `rb` (b) a text editor shows it as lines of text (c) it is written with `pickle` (d) its numbers come back as `int`

**Answer.** (b) a text editor shows it as lines of text. *Why:* A CSV file is a text file; every field comes back as a string.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
