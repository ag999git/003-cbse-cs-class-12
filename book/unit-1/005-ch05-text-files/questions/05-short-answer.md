# Chapter 5: Files and text files: Short-answer questions (8)

*Chapter 5 · Questions (online). Two marks each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. The files are written as Python on Windows writes them, so a line end is two bytes on the disk.*

**Q1.** Differentiate between `read()` and `read(n)`, with an example on `Stock.txt`. [2] *(E · 5.6)*

**Answer.** **`read()`** reads everything from the pointer to the end of the file and gives it as one string. **`read(n)`** reads at most `n` characters from the pointer. Both leave the pointer after what they read, so a `read()` after `read(5)` gives the rest.

```python linenums="1"
f = open("Stock.txt")
print(repr(f.read(5)))
print(repr(f.read()))
f.close()
```

```text title="Output"
'Kurta'
' M 12\nJeans L 5\nShirt S 8\n'
```

**Q2.** Differentiate between an absolute path and a relative path, with one example of each. [2] *(E · 5.2)*

**Answer.** An **absolute path** starts at the drive, such as `C:\Store\Stock.txt`: it names the same file from any folder. A **relative path** starts at the working folder, such as `Orders\May.txt` (a folder down) or `..\Stock.txt` (a folder up): it works only when the program is run from the right folder.

**Q3.** Differentiate between the modes `a` and `a+`. [2] *(M · 5.4)*

**Answer.** Both keep the file, make it if it is not there, and write every string at the end. **`a`** only writes. **`a+`** can also read; to read from the start, move the pointer with `seek(0)`, since it starts at the end. Below, the new line went to the end, and the first line was read back.

```python linenums="1"
f = open("Stock.txt", "a+")
f.write("Cap S 20\n")
f.seek(0)
print(f.readline().strip())
f.close()
```

```text title="Output"
Kurta M 12
```

```text title="Stock.txt · after the run"
Kurta M 12
Jeans L 5
Shirt S 8
Cap S 20
```


**Q4.** What does `for line in f:` give on each turn? Why is it often better than `f.readlines()` for a large file? [2] *(E · 5.6)*

**Answer.** On each turn it gives the next line as a string, with its `\n`. It reads one line at a time, while `readlines()` holds every line of the file in memory at once, as a list; for a large file the loop needs far less memory. Use `readlines()` when the lines are needed together, such as the last line or a count.

```python linenums="1"
with open("Stock.txt") as f:
    for line in f:
        print(line.split()[0])
```

```text title="Output"
Kurta
Jeans
Shirt
```

**Q5.** Differentiate between the modes `r` and `r+`. [2] *(M · 5.4)*

**Answer.** Both need the file (else `FileNotFoundError`), keep its data, and start at the start. **`r`** only reads. **`r+`** can also write: what it writes replaces the characters at the pointer, one for one. Below, `Kurti` was written over `Kurta`.

```python linenums="1"
f = open("Stock.txt", "r+")
f.write("Kurti")
f.close()
```

```text title="Stock.txt · after the run"
Kurti M 12
Jeans L 5
Shirt S 8
```


**Q6.** What is the file pointer? Where is it just after a file is opened in `r`, `w` and `a`? [2] *(E · 5.7)*

**Answer.** The file pointer is the place in the file where the next read or write happens; `tell()` gives it, in bytes from the start. In `r` and `w` it is at the start (`w` has also emptied the file); in `a` it is at the end. Opening `Stock.txt` (34 bytes on Windows) in each mode in turn, on a fresh copy each time, printed:

```text title="Output"
r 0
w 0
a 34
```

**Q7.** Give two differences between opening a file with `with` and opening it with `open()` and `close()`. [2] *(E · 5.3)*

**Answer.** (1) `with` closes the file by itself at the end of its block; with `open()` alone the program must call `close()`, and may forget. (2) `with` closes the file even when an error stops the block, so the written data reaches the disk; a `close()` after the failing line is never reached. The file is used the same way in both.

**Q8.** What does `f.write()` give back? Write the lines that save the total 1497 as `Total 1497` on a line of `Bill.txt`, and print what `write()` gives. [2] *(E · 5.5)*

**Answer.** `write()` gives the number of characters it wrote, the line end counted as one. A number is turned into a string with `str()` first.

```python linenums="1"
total = 1497
with open("Bill.txt", "w") as f:
    n = f.write("Total " + str(total) + "\n")
print(n)
```

```text title="Output"
11
```

```text title="Bill.txt · after the run"
Total 1497
```

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
