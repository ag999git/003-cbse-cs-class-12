# Online for 5.6: reading

*Chapter 5 · section 5.6. The book has `read()`, `read(n)`, `readline()`, `readlines()`, the loop on `Stock.txt` and Figure 5.4; this page runs the four calls on three more files, sets a `while` loop beside the `for` loop, and has eight questions on what a call reads*

![read(15) against readline(15)](../../assets/images/ch05/c05-read-n-v1.png){ width="680" }

*Figure 5.4, larger: `read(15)` runs on into the next line; `readline(15)` stops at the end of the first line, after 11 characters.*

## More on 5.6: the four calls on three more files

The files that cause mistakes are the unusual ones: a blank line, a last line with no line end, and an empty file. Each call was run on each, on a freshly opened file, by one program (in the box below the table). The results are shown as Python shows them with `repr()`, so that every `\n` can be seen.

```text title="Blank.txt · the file"
Kurta

Shirt
```

```text title="NoEnd.txt · the file"
Kurta
Shirt
```


*The last line has no line end.*
*`Empty.txt`: nothing at all (0 bytes).*

| Call | `Blank.txt` | `NoEnd.txt` | `Empty.txt` |
| --- | --- | --- | --- |
| `read()` | `'Kurta\n\nShirt\n'` | `'Kurta\nShirt'` | `''` |
| `readlines()` | `['Kurta\n', '\n', 'Shirt\n']` | `['Kurta\n', 'Shirt']` | `[]` |
| `readline()` once | `'Kurta\n'` | `'Kurta\n'` | `''` |
| the second `readline()` | `'\n'` | `'Shirt'` | `''` |
| the third `readline()` | `'Shirt\n'` | `''` | `''` |
| turns of `for line in f` | 3 | 2 | 0 |

**Reading the table.**

- A **blank line** is not the end of the file: `readline()` gives `'\n'`, a string of one character, and only the end gives `''`. A loop that stops at the first `'\n'` stops too early.
- A **last line with no line end** comes back without `\n`: `'Shirt'`. A program that cuts off the last character of each line with `line[:-1]` would cut the `t`; `rstrip()` is safe on every line.
- An **empty file** gives `''` to `read()` and `readline()`, `[]` to `readlines()`, and the loop never turns. No call throws an error.

??? success "The program that made the table (with each file's name in turn)"

    ```python linenums="1"
    name = "Blank.txt"
    with open(name) as f:
        print(repr(f.read()))
    with open(name) as f:
        print(repr(f.readlines()))
    with open(name) as f:
        print(repr(f.readline()))
        print(repr(f.readline()))
        print(repr(f.readline()))
    with open(name) as f:
        n = 0
        for line in f:
            n = n + 1
        print(n)
    ```

**A `while` loop with `readline()`.** Older programs read a file this way, and some books still do, so it is worth being able to read. The two programs give the same output:

```python linenums="1" title="for"
# for: one turn a line
with open("Stock.txt") as f:
    for line in f:
        print(line.rstrip())
```

```python linenums="1" title="while"
# while: readline() until the end
with open("Stock.txt") as f:
    line = f.readline()
    while line != "":
        print(line.rstrip())
        line = f.readline()
```

```text title="Output"
Kurta M 12
Jeans L 5
Shirt S 8
```

The `while` loop reads the first line before it starts (line 3), tests it (line 4), and reads the next line at the end of each turn (line 6); the test fails only at the end of the file, where `readline()` gives `''`. On `Blank.txt` it prints all three lines, the blank one too, because `'\n'` is not `''`. Forget line 6 and the loop never ends: `line` is never read again. That is why the `for` loop is the one to write; the `while` loop is the one to be able to read.

## See it: the file pointer

The interactive page [the file pointer](see-it-the-file-pointer.md) lets you choose `read()`, `read(n)`, `readline()` or `readlines()` one after another on `Stock.txt`, and shows what each gives, with its `\n`s, and where the next read starts

## Practice: what does it read?

Each program starts with `f = open("Stock.txt")`. Work out what it prints, then open the answer.

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

**1.** What does `f.read(3)` give, just after `f = open("Stock.txt")`?

```python linenums="1"
f = open("Stock.txt")
print(repr(f.read(3)))
f.close()
```

??? success "Answer"

    ```text title="Output"
    'Kur'
    ```

    *Why:* `read(n)` gives n characters from the pointer, here the start.

**2.** What does the second `readline()` give?

```python linenums="1"
f = open("Stock.txt")
f.readline()
print(repr(f.readline()))
f.close()
```

??? success "Answer"

    ```text title="Output"
    'Jeans L 5\n'
    ```

    *Why:* the first call took the whole first line, with its `\n`; the second starts at `Jeans`.

**3.** `read(5)`, and then `readline()`: what does the `readline()` give?

```python linenums="1"
f = open("Stock.txt")
f.read(5)
print(repr(f.readline()))
f.close()
```

??? success "Answer"

    ```text title="Output"
    ' M 12\n'
    ```

    *Why:* the pointer is after `Kurta`, so `readline()` gives the rest of that line, from the space.

**4.** How many items are in `f.readlines()`?

```python linenums="1"
f = open("Stock.txt")
print(len(f.readlines()))
f.close()
```

??? success "Answer"

    ```text title="Output"
    3
    ```

    *Why:* one string for each line.

**5.** What is the last item of `f.readlines()`?

```python linenums="1"
f = open("Stock.txt")
print(repr(f.readlines()[-1]))
f.close()
```

??? success "Answer"

    ```text title="Output"
    'Shirt S 8\n'
    ```

    *Why:* each line keeps its `\n`, the last one too in this file.

**6.** `read()` twice: what does the second give?

```python linenums="1"
f = open("Stock.txt")
f.read()
print(repr(f.read()))
f.close()
```

??? success "Answer"

    ```text title="Output"
    ''
    ```

    *Why:* the first `read()` took everything; the pointer is at the end, and the end gives `''`.

**7.** What does `len(f.read())` give?

```python linenums="1"
f = open("Stock.txt")
print(len(f.read()))
f.close()
```

??? success "Answer"

    ```text title="Output"
    31
    ```

    *Why:* lines of 11, 10 and 10 characters, each line end read as one `\n` (on the disk the file is 34 bytes).

**8.** `readlines()`, and then `readline()`: what does the `readline()` give?

```python linenums="1"
f = open("Stock.txt")
f.readlines()
print(repr(f.readline()))
f.close()
```

??? success "Answer"

    ```text title="Output"
    ''
    ```

    *Why:* `readlines()` left the pointer at the end, so `readline()` finds nothing: `''`.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
