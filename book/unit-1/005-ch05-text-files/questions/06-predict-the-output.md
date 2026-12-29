# Chapter 5: Files and text files: Predict the output (12)

*Chapter 5 · Questions (online). One to three marks each. Write the output, and what is in the file where one is shown, before you open the answer. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. The files are written as Python on Windows writes them, so a line end is two bytes on the disk.*

**Q1.** What is the output? *(E · 5.6)*

```text title="Sizes.txt · the file"
S
M
L
XL
```

```python linenums="1"
with open("Sizes.txt") as f:
    lines = f.readlines()
print(len(lines))
print(lines[-1].strip() + lines[0].strip())
```

??? success "Answer"

    ```text title="Output"
    4
    XLS
    ```

    *Why:* `readlines()` gives four strings; `strip()` takes the line ends off before they are joined.

**Q2.** What is the output? *(M · 5.6)*

```text title="Notes.txt · the file"
Kurta

Jeans

Shirt
```

```python linenums="1"
lines = 0
full = 0
with open("Notes.txt") as f:
    for line in f:
        lines += 1
        if line.strip():
            full += 1
print(lines, full)
```

??? success "Answer"

    ```text title="Output"
    5 3
    ```

    *Why:* A blank line is `"\n"`: it is a line, but `strip()` makes it `""`, which is false.

**Q3.** What is the output? *(M · 5.6)*

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

```python linenums="1"
f = open("Stock.txt")
print(f.read(4))
print(f.readline(), end="")
print(f.readlines())
f.close()
```

??? success "Answer"

    ```text title="Output"
    Kurt
    a M 12
    ['Jeans L 5\n', 'Shirt S 8\n']
    ```

    *Why:* `read(4)` stops inside the first line; `readline()` gives the rest of that line; `readlines()` the two lines left, each with its `\n`.

**Q4.** What is the output? What does `Log.txt` hold after the run? *(E · 5.5)*

```text title="Log.txt · the file"
Mon 3
```

```python linenums="1"
f = open("Log.txt", "a")
f.write("Tue 5\n")
f.close()
f = open("Log.txt")
print(f.read().split())
f.close()
```

??? success "Answer"

    ```text title="Output"
    ['Mon', '3', 'Tue', '5']
    ```

    ```text title="Log.txt · after the run"
    Mon 3
    Tue 5
    ```


    *Why:* `a` keeps `Mon 3` and writes after it; `split()` breaks the whole text at spaces and line ends.

**Q5.** What is the output? What does `Cart.txt` hold after the run? *(H · 5.7)*

```python linenums="1"
f = open("Cart.txt", "w+")
f.write("Tee 2\nCap 1\n")
print(len(f.read()))
f.seek(0)
print(f.readline().split()[0])
f.close()
```

??? success "Answer"

    ```text title="Output"
    0
    Tee
    ```

    ```text title="Cart.txt · after the run"
    Tee 2
    Cap 1
    ```


    *Why:* After the write the pointer is at the end, so `read()` finds nothing; `seek(0)` goes back to the start.

**Q6.** What is the output? *(E · 5.8)*

```text title="Tag.txt · the file"
New kurtas in
all sizes
```

```python linenums="1"
with open("Tag.txt") as f:
    words = f.read().split()
print(len(words), words[-1], words[1][0])
```

??? success "Answer"

    ```text title="Output"
    5 sizes k
    ```

    *Why:* `split()` with no argument breaks at line ends too: five words.

**Q7.** What is the output? *(M · 5.6)*

```text title="Offer.txt · the file"
Free gifts on every order
```

```python linenums="1"
f = open("Offer.txt")
s = f.read()
print(s.count("e"), s.lower().count("f"))
f.close()
```

??? success "Answer"

    ```text title="Output"
    5 2
    ```

    *Why:* `count("e")` counts small `e`s only: two in `Free`, two in `every`, one in `order`. In small letters, `Free` and `gifts` have an `f` each.

**Q8.** What is the output? What does `Word.txt` hold after the run? *(H · 5.4)*

```text title="Word.txt · the file"
Hello
World
```

```python linenums="1"
with open("Word.txt", "r+") as f:
    f.write("Jo")
    print(f.read())
```

??? success "Answer"

    ```text title="Output"
    llo
    World
    ```

    ```text title="Word.txt · after the run"
    Jollo
    World
    ```


    *Why:* `r+` starts at the start: `Jo` is written over `He`, and the read goes on from there.

**Q9.** What is the output? *(M · 5.6)*

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

```python linenums="1"
f = open("Stock.txt")
line = f.readline()
while line:
    print(len(line.strip()), end=" ")
    line = f.readline()
f.close()
```

??? success "Answer"

    ```text title="Output"
    10 9 9
    ```

    *Why:* The loop stops when `readline()` gives `""` at the end of the file; `strip()` takes off each `\n` before counting.

**Q10.** What is the output? *(E · 5.7 · Based on: CBSE sample paper 2024–25)*

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

```python linenums="1"
f = open("Stock.txt")
print(f.read(3))
f.seek(0)
print(f.read(5))
print(f.tell())
f.close()
```

??? success "Answer"

    ```text title="Output"
    Kur
    Kurta
    5
    ```

    *Why:* `seek(0)` goes back to the start, so `read(5)` begins at `K` again; `tell()` then counts five bytes, with no line end before them.

**Q11.** What is the output? *(M · 5.8)*

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

```python linenums="1"
def stock_total():
    total = 0
    with open("Stock.txt") as f:
        for line in f:
            total += int(line.split()[2])
    return total
print(stock_total())
```

??? success "Answer"

    ```text title="Output"
    25
    ```

    *Why:* The third word of each line is the number in stock: 12 + 5 + 8.

**Q12.** What is the output? What does `Size.txt` hold after the run? *(H · 5.5)*

```python linenums="1"
sizes = ["S", "M", "L"]
with open("Size.txt", "w") as f:
    f.write("\n".join(sizes))
with open("Size.txt") as f:
    print(f.readlines())
```

??? success "Answer"

    ```text title="Output"
    ['S\n', 'M\n', 'L']
    ```

    ```text title="Size.txt · after the run"
    S
    M
    L
    ```


    *The last line has no line end.*

    *Why:* `join()` puts `\n` only between the items, so the last line has no line end.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
