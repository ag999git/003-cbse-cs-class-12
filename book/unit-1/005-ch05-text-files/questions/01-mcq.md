# Chapter 5: Files and text files: Multiple-choice questions (12)

*Chapter 5 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. The files are written as Python on Windows writes them, so a line end is two bytes on the disk.*

**Q1.** `F = open("Bag.txt", "a")` has run, and `Bag.txt` was there. Which statement stops the program with an error? *(E · 5.4 · Based on: CBSE 2024)*

(a) `F.write("Sling\n")` (b) `F.read()` (c) `F.tell()` (d) `F.close()`

**Answer.** (b) `F.read()`. *Why:* Mode `a` only writes: `F.read()` gives `io.UnsupportedOperation: not readable`. `tell()` and `close()` work in every mode.

**Q2.** `Label.txt` holds one line: `Fresh cotton kurtas for May`. What is the output? *(M · 5.6 · Based on: CBSE 2025 (supplementary))*

```python linenums="1"
f = open("Label.txt", "r")
s1 = f.read(6)
s2 = f.readline(7)
s3 = f.read(5)
print(s1, s3, sep="|")
f.close()
```

(a) `Fresh |kurta` (b) `Fresh|cotton` (c) `Fresh |cotton |kurta` (d) `cotton |kurta`

**Answer.** (a) `Fresh |kurta`. *Why:* `read(6)` takes `Fresh ` (with its space); `readline(7)` takes the next seven characters, `cotton `, though they are not printed; `read(5)` goes on from there: `kurta`.

**Q3.** `F = open("Sizes.txt")` has run. Which statement is not allowed on this text file? *(M · 5.7 · Based on: CBSE 2024)*

(a) `F.seek(0)` (b) `F.seek(0, 2)` (c) `F.seek(-2, 2)` (d) `F.seek(0, 1)`

**Answer.** (c) `F.seek(-2, 2)`. *Why:* In a text file, counting back from the end is refused: `io.UnsupportedOperation`. From the end or from the pointer, only an offset of 0 is allowed.

**Q4.** Which method gives the place of the file pointer, in bytes from the start of the file? *(E · 5.7 · Based on: CBSE sample paper 2023–24)*

(a) `seek()` (b) `tell()` (c) `read()` (d) `flush()`

**Answer.** (b) `tell()`. *Why:* `tell()` only tells; `seek()` moves the pointer; `read()` reads from it.

**Q5.** `Gone.txt` is not in the folder. Which mode can write to a file, yet stops with `FileNotFoundError` here? *(E · 5.4)*

(a) `"w"` (b) `"a"` (c) `"r+"` (d) `"a+"`

**Answer.** (c) `"r+"`. *Why:* Every mode with `r` needs the file. `w`, `a` and `a+` make a file that is not there.

**Q6.** The file `new.txt` is in the folder `Data`, inside the working folder. Which string opens it? *(M · 5.2)*

(a) `"Data\new.txt"` (b) `"Data\\new.txt"` (c) `"Data/new.txt"` (d) both (b) and (c)

**Answer.** (d) both (b) and (c). *Why:* In (a), `\n` is a line end, not a backslash and an `n`, so Python looks for a name with a line end in it: `OSError`. A doubled backslash is one backslash, and Windows takes `/` too.

**Q7.** What happens when this program is run on `Stock.txt`? *(M · 5.3)*

```python linenums="1"
with open("Stock.txt") as f:
    first = f.readline()
print(f.read())
```

(a) it prints the last two lines (b) it prints nothing (c) `ValueError`: the file is closed (d) `FileNotFoundError`

**Answer.** (c) `ValueError`: the file is closed. *Why:* Line 3 is outside the `with` block, so the file was closed there: `ValueError: I/O operation on closed file.`.

**Q8.** `Stock.txt` holds three lines of 31 characters in all, written on Windows. What does this program print? *(M · 5.7)*

```python linenums="1"
f = open("Stock.txt", "a")
print(f.tell())
f.close()
```

(a) `0` (b) `31` (c) `34` (d) `3`

**Answer.** (c) `34`. *Why:* Mode `a` puts the pointer at the end, and `tell()` counts bytes: each of the three line ends is two bytes on Windows, so 31 + 3 = 34. On Linux or Colab it prints 31.

**Q9.** `Sizes.txt` holds four lines: `S`, `M`, `L` and `XL`, each with its line end. What is the output? *(E · 5.6)*

```python linenums="1"
with open("Sizes.txt") as f:
    for line in f:
        print(len(line), end=" ")
```

(a) `1 1 1 2` (b) `2 2 2 3` (c) `2 2 2 2` (d) `4`

**Answer.** (b) `2 2 2 3`. *Why:* Each line keeps its `\n`, which is one character when read: `"S\n"` has length 2.

**Q10.** What is the output? *(M · 5.5)*

```python linenums="1"
f = open("Bags.txt", "w")
f.writelines(("Tote\n", "Sling\n", "Clutch"))
f.close()
f = open("Bags.txt")
lines = f.readlines()
print(len(lines), lines[-1])
f.close()
```

(a) `2 Clutch` (b) `3 Clutch` (c) `3 Clutch\n` (d) `1 ToteSlingClutch`

**Answer.** (b) `3 Clutch`. *Why:* `writelines()` takes a tuple as well as a list, and writes the strings as they are: three lines, the last with no line end, so `lines[-1]` is `"Clutch"`.

**Q11.** `Trio.txt` holds three lines, `Kurta`, `Jeans` and `Shirt`, with no line end after `Shirt`. What is the output? *(M · 5.6)*

```python linenums="1"
f = open("Trio.txt")
print(f.read().count("\n"))
f.close()
```

(a) `3` (b) `2` (c) `0` (d) `1`

**Answer.** (b) `2`. *Why:* Only the first two lines end with `\n`. Counting the line ends counts the lines only when the last one has its line end too.

**Q12.** A photo saved by a shopping app on a phone is stored as: *(E · 5.1 · Based on: CBSE 2024 (supplementary))*

(a) a text file (b) a binary file (c) a CSV file (d) a relative path

**Answer.** (b) a binary file. *Why:* A photo is bytes in a form only a program can show; it has no lines of characters.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
