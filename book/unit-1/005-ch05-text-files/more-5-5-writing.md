# Online for 5.5: writing to a text file

*Chapter 5 · section 5.5. The book has `write()` and `writelines()`, the line end they do not add, and `a` to append; this page writes what the user types and a list of numbers, has ten programs to work out, and runs the sample paper's error log*

## More on 5.5: what the user types, and a list of numbers

A program often writes what someone types. `input()` gives a string with no line end, so the program adds one to each; an empty string, the Enter key alone, ends the loop.

```python linenums="1"
# write the new products the user types, until a blank line
with open("New.txt", "w") as new:
    item = input("Product (Enter to stop): ")
    while item != "":
        new.write(item + "\n")
        item = input("Product (Enter to stop): ")
print("Saved")
```

```text title="What the screen shows"
Product (Enter to stop): Kurta M 12
Product (Enter to stop): Cap S 20
Product (Enter to stop):
Saved
```

```text title="New.txt · after the run"
Kurta M 12
Cap S 20
```

**Numbers go in as strings, and come out as strings.** `write(12)` is a `TypeError`, so each number is turned into a string with `str()`, and given its line end. Reading them back, `int()` turns each line into a number again; it does not mind the `\n` at the end of the line.

```python linenums="1"
# write the day's sales, one number a line
sales = [12, 5, 8]
with open("Sales.txt", "w") as f:
    for n in sales:
        f.write(str(n) + "\n")

# read them back and add them up
total = 0
with open("Sales.txt") as f:
    for line in f:
        total = total + int(line)
print("Total sold:", total)
```

```text title="Sales.txt · after the run"
12
5
8
```

```text title="Output"
Total sold: 25
```

## Practice: what is in the file?

Ten short programs. Work out what is in `A.txt` after each, line by line, then open the answer. Each was run in a folder of its own.

**1.**

```python linenums="1"
f = open("A.txt", "w")
f.write("Red")
f.write("Blue")
f.close()
```

??? success "Answer"

    ```text title="A.txt · after the run"
    RedBlue
    ```


    *The last line has no line end.*
    *Why:* neither `write()` adds a line end, so the two strings are side by side on one line, and the line has no line end.

**2.**

```python linenums="1"
f = open("A.txt", "w")
f.write("Red\n")
f.write("Blue\n")
f.close()
```

??? success "Answer"

    ```text title="A.txt · after the run"
    Red
    Blue
    ```

    *Why:* each string ends with `\n`, so each is a line of its own.

**3.**

```python linenums="1"
f = open("A.txt", "w")
f.write("One\n")
f.close()
f = open("A.txt", "w")
f.write("Two\n")
f.close()
```

??? success "Answer"

    ```text title="A.txt · after the run"
    Two
    ```

    *Why:* the second `open()` in `w` empties the file first, so only the second write is left.

**4.**

```python linenums="1"
f = open("A.txt", "w")
f.write("One\n")
f.close()
f = open("A.txt", "a")
f.write("Two\n")
f.close()
```

??? success "Answer"

    ```text title="A.txt · after the run"
    One
    Two
    ```

    *Why:* `a` keeps the file and adds at its end.

**5.**

```python linenums="1"
with open("A.txt", "w") as f:
    n = f.write("Kurta\n")
print(n)
```

??? success "Answer"

    ```text title="The screen"
    6
    ```

    ```text title="A.txt · after the run"
    Kurta
    ```

    *Why:* `write()` gives the number of characters it wrote: 5 letters and the line end make 6.

**6.**

```python linenums="1"
with open("A.txt", "w") as f:
    f.writelines(["S", "M", "L"])
```

??? success "Answer"

    ```text title="A.txt · after the run"
    SML
    ```


    *The last line has no line end.*
    *Why:* `writelines()` puts nothing between the strings.

**7.**

```python linenums="1"
with open("A.txt", "w") as f:
    for size in ["S", "M", "L"]:
        f.write(size + "\n")
```

??? success "Answer"

    ```text title="A.txt · after the run"
    S
    M
    L
    ```

    *Why:* the loop adds `\n` to each size, so each is a line.

**8.**

```python linenums="1"
# A.txt holds one line: Hello
with open("A.txt", "r+") as f:
    f.write("J")
```

??? success "Answer"

    ```text title="A.txt · after the run"
    Jello
    ```

    *Why:* `r+` keeps the file and writes over its first character.

**9.**

```python linenums="1"
# there is no A.txt yet
with open("A.txt", "a") as f:
    f.write("New\n")
```

??? success "Answer"

    ```text title="A.txt · after the run"
    New
    ```

    *Why:* `a` makes the file when it is not there, as `w` does.

**10.**

```python linenums="1"
total = 12 + 5
with open("A.txt", "w") as f:
    f.write("Total " + str(total))
```

??? success "Answer"

    ```text title="A.txt · after the run"
    Total 17
    ```


    *The last line has no line end.*
    *Why:* `str(17)` makes the number a string; there is no `\n`, so the line has no line end.

## Explained: the error log

The sample paper of 2026–27 asked what a program leaves in `errorlog.txt` (Q7 in the book). The program writes to a file only when something goes wrong: that is what a **log** is for, a record of what happened while no one was watching.

```python linenums="1"
def share(friends):
    try:
        return 1200 / (friends - 4)
    except ZeroDivisionError:
        log = open("errorlog.txt", "w")
        log.write("Friends were 4")
        log.close()

share(4)
print("Done")
```

```text title="Output"
Done
```

```text title="errorlog.txt · after the run"
Friends were 4
```


*The last line has no line end.*
`share(4)` divides by `4 - 4`, which is 0, so the `except` block runs and writes the line. Run with `share(6)` instead, nothing goes wrong: `1200 / 2` is returned, the `except` block never runs, and `errorlog.txt` is **never made**. A file opened in `w` is made only when `open()` runs.

**A log that keeps every error.** In `w`, each error would empty the file and leave only the last one. A real log is opened in `a`, and each entry ends with `\n`:

```python linenums="1"
# keep every error, one line each
def share(friends):
    try:
        return 1200 / (friends - 4)
    except ZeroDivisionError:
        with open("errorlog.txt", "a") as log:
            log.write("Friends were " + str(friends) + "\n")

for n in [4, 6, 4]:
    share(n)
print("Done")
```

```text title="Output"
Done
```

```text title="errorlog.txt · after the run"
Friends were 4
Friends were 4
```

Two errors, two lines. With `"w"` on line 6 the file would hold one line only: the second error's write emptied the file first.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
