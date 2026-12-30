# Chapter 6: Binary files and CSV files: Short-answer questions (8)

*Chapter 6 · Questions (online). Two marks each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; every program was run on Windows.*

**Q1.** Differentiate between the modes `rb` and `rb+`. [2] *(E · 6.1)*

**Answer.** Both need the file, keep its records and start at byte 0. **`rb`** only reads. **`rb+`** can also write, over the bytes at the pointer: that is how a record is changed in place (section 6.5), and why it is risky.

```python linenums="1"
import pickle
with open("Customers.dat", "rb+") as f:
    rec = pickle.load(f)
    print(rec, f.tell())
```

```text title="Output"
[101, 'Asha', 250] 27
```

**Q2.** Why can a binary file not be read in Notepad? What does Python show when it reads one as bytes? [2] *(E · 6.1)*

**Answer.** Its bytes are the codes of `pickle`, not characters: a text editor turns each byte into a letter or an odd sign, so the record cannot be read. Opened in `rb`, `read(12)` gives a `bytes` object, written `b'…'`, with each byte that is not a letter shown as `\x` and two hex digits.

```python linenums="1"
with open("Customers.dat", "rb") as f:
    print(f.read(12))
```

```text title="Output"
b'\x80\x04\x95\x10\x00\x00\x00\x00\x00\x00\x00]'
```

**Q3.** Why does the reading loop of a binary file need `try` and `except`? What happens without them? [2] *(E · 6.2)*

**Answer.** A program does not know how many records the file holds, so it loads until `load()` raises `EOFError` at the end. Without `try` and `except EOFError`, that error stops the program after the last record, as below.

```python linenums="1"
import pickle
with open("Customers.dat", "rb") as f:
    while True:
        print(pickle.load(f)[1])
```

```text title="Output and error"
Asha
Ravi
Meera
Error on line 4:
EOFError: Ran out of input
```

**Q4.** Why is every CSV file opened with an empty newline argument? What happens without it on Windows? [2] *(M · 6.6)*

**Answer.** The writer ends every row with `\r\n` itself. Without `newline=""`, Python turns the `\n` into `\r\n` once more, so the disk holds `\r\r\n`, and the reader then gives an empty list after every row.

```python linenums="1"
import csv
with open("Two.csv", "w") as f:
    csv.writer(f).writerows([["Cap", 1], ["Belt", 2]])
with open("Two.csv", newline="") as f:
    print(list(csv.reader(f)))
```

```text title="Output"
[['Cap', '1'], [], ['Belt', '2'], []]
```

**Q5.** Why is a binary file updated by reading all the records, changing the list, and writing it all back? [2] *(M · 6.5)*

**Answer.** The records lie end to end with no gaps, each as long as its bytes, so a changed record may not fit its old place. Rewriting the whole file from the list works whatever the change: `wb` empties the file, and the list puts every record back, the changed one with the rest.

**Q6.** What do `pickle.dump()` and `pickle.load()` give back? [2] *(E · 6.2)*

**Answer.** `dump()` gives `None`: it only writes. `load()` gives the next object of the file, equal to the one dumped, of the same type.

```python linenums="1"
import pickle
with open("T.dat", "wb") as f:
    print(pickle.dump([1, 2], f))
with open("T.dat", "rb") as f:
    print(pickle.load(f))
```

```text title="Output"
None
[1, 2]
```

**Q7.** A program to add records is run twice. What is in the file after the two runs if it opens the file in `wb`, and if it opens it in `ab`? [2] *(E · 6.3)*

**Answer.** With `wb`, only the records of the second run: each run empties the file first. With `ab`, the records of both runs, the second after the first. So `wb` is for a function that creates the file, `ab` for one that adds to it (the [page for 6.3](../more-6-3-create-add-show.md) runs a program three times each way).

**Q8.** Write the lines that read `Day.csv`, which has a header, and make a list of the ids of the orders above 1000. [2] *(M · 6.7)*

**Answer.** `next(reader)` skips the header; `int()` makes the amount a number for the test; the id is kept as the string it is.

```python linenums="1"
import csv
with open("Day.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    big = [row[0] for row in reader if int(row[3]) > 1000]
print(big)
```

```text title="Output"
['602', '603', '605']
```

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
