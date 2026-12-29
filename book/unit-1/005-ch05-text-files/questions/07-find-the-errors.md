# Chapter 5: Files and text files: Find and correct the errors (6)

*Chapter 5 · Questions (online). Two marks each, ½ or 1 for each correction. Each program works on `Stock.txt`. Write the corrected code and underline each change. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. The files are written as Python on Windows writes them, so a line end is two bytes on the disk.*

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

**Q1.** The code below has errors. Rewrite it correctly. *(E · 5.3–5.8)*

```python linenums="1"
with open("Stock.txt") as f
    for line in f:
        print(line.strip)
```

??? success "Answer"

    As written: Python stops with `SyntaxError` before any line runs.

    The corrections: line 1: the colon at the end of the `with` line; line 3: `strip()` needs its brackets; without them, Python prints the method itself, not the line.

    ```python linenums="1"
    with open("Stock.txt") as f:
        for line in f:
            print(line.strip())
    ```

    ```text title="Output"
    Kurta M 12
    Jeans L 5
    Shirt S 8
    ```

**Q2.** The code below has errors. Rewrite it correctly. *(E · 5.3–5.8)*

```python linenums="1"
f = open(Stock.txt, "r")
print(f.readline())
f.Close()
```

??? success "Answer"

    As written: Python stops with `NameError` on line 1.

    The corrections: line 1: the file name is a string, in quotes (without them, `Stock` is taken as a name); line 3: `close()` in small letters.

    ```python linenums="1"
    f = open("Stock.txt", "r")
    print(f.readline())
    f.close()
    ```

    ```text title="Output"
    Kurta M 12
    ```

**Q3.** The code below has errors. Rewrite it correctly. *(M · 5.3–5.8)*

```python linenums="1"
with open("Stock.txt") as f:
    for line in f:
        count = 0
        count = count + len(line.split)
print(count)
```

??? success "Answer"

    As written: Python stops with `TypeError` on line 4.

    The corrections: line 3: `count = 0` goes before the loop, or each turn starts the count again; line 4: `split()` needs its brackets.

    ```python linenums="1"
    count = 0
    with open("Stock.txt") as f:
        for line in f:
            count = count + len(line.split())
    print(count)
    ```

    ```text title="Output"
    9
    ```

**Q4.** The code below has errors. Rewrite it correctly. *(M · 5.3–5.8)*

```python linenums="1"
def count_lines():
    f = open("Stock.txt", "w")
    n = len(f.readlines())
    f.close()
count_lines()
```

??? success "Answer"

    As written: Python stops with `io.UnsupportedOperation` on line 3. And `Stock.txt` is left empty.

    The corrections: line 2: mode `"r"`: `"w"` cannot read, and it has already emptied the file; the function must `return n`, and the call must print what it gives.

    ```python linenums="1"
    def count_lines():
        f = open("Stock.txt", "r")
        n = len(f.readlines())
        f.close()
        return n
    print(count_lines())
    ```

    ```text title="Output"
    3
    ```

**Q5.** The code below has errors. Rewrite it correctly. *(M · 5.3–5.8)*

```python linenums="1"
f = open("Log.txt", "a")
f.write("Sold", 3, "kurtas\n")
f.close
```

??? success "Answer"

    As written: Python stops with `TypeError` on line 2.

    The corrections: line 2: `write()` takes one string: join the parts, with `str()` for the number; line 3: `close()` needs its brackets, or the file is not closed by that line.

    ```python linenums="1"
    f = open("Log.txt", "a")
    f.write("Sold " + str(3) + " kurtas\n")
    f.close()
    ```


    ```text title="Log.txt · after the run"
    Sold 3 kurtas
    ```

**Q6.** The code below has errors. Rewrite it correctly. *(M · 5.3–5.8)*

```python linenums="1"
with open("Stock.txt") as f:
    first = f.readline()
f.seek(0)
print(f.read())
```

??? success "Answer"

    As written: Python stops with `ValueError` on line 3.

    The corrections: lines 3 and 4 go inside the `with` block (indented): after the block the file is closed.

    ```python linenums="1"
    with open("Stock.txt") as f:
        first = f.readline()
        f.seek(0)
        print(f.read())
    ```

    ```text title="Output"
    Kurta M 12
    Jeans L 5
    Shirt S 8
    ```

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
