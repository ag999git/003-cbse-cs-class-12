# Online for 4.6: putting it together

*Chapter 4 · section 4.6. The book has the bill-split app with every block, and a look ahead at a missing file; this page runs the app with eight inputs, has five programs to make safe, and the `try` statements of the file chapters*

## Explained: The bill-split app

The app of section 4.6 again, with its flowchart, numbered as the lines of the program. Below it, the app is run with eight different inputs; for each, the blocks that ran, made by running it.

```python linenums="1"
# the bill-split app, with every block
try:
    bill = float(input("Bill: "))
    friends = int(input("Friends: "))
    share = bill / friends
except ValueError:
    print("Type numbers only")
except ZeroDivisionError:
    print("At least one friend, please")
else:
    print("Each pays", round(share, 2))
finally:
    print("Split over")
```

![The bill-split app: the flowchart](../../assets/images/ch04/c04-bill-split-app-flow.png){ width="560" }

*The bill-split app as a flowchart.*

**1. Typed `1250` and `3`.** Both numbers are read, the share is worked out, and `else` shows it to two places.

The blocks: `try` → `else` → `finally`; then the program goes on.

```text title="What the screen shows"
Bill: 1250
Friends: 3
Each pays 416.67
Split over
```

**2. Typed `1250` and `four`.** `int("four")` cannot be read.

The blocks: `try` (line 4 throws `ValueError`) → `except ValueError` → `finally`; then the program goes on.

```text title="What the screen shows"
Bill: 1250
Friends: four
Type numbers only
Split over
```

**3. Typed `1250` and `0`.** The division by 0 is caught by the second handler.

The blocks: `try` (line 5 throws `ZeroDivisionError`) → `except ZeroDivisionError` → `finally`; then the program goes on.

```text title="What the screen shows"
Bill: 1250
Friends: 0
At least one friend, please
Split over
```

**4. Typed `twelve hundred`.** Line 3 throws at once, so the number of friends is **never asked**: the rest of `try` is skipped.

The blocks: `try` (line 3 throws `ValueError`) → `except ValueError` → `finally`; then the program goes on.

```text title="What the screen shows"
Bill: twelve hundred
Type numbers only
Split over
```

**5. Typed `1200` and `4.5`.** `int()` does not read a decimal point; `float()` on line 3 would have.

The blocks: `try` (line 4 throws `ValueError`) → `except ValueError` → `finally`; then the program goes on.

```text title="What the screen shows"
Bill: 1200
Friends: 4.5
Type numbers only
Split over
```

**6. Typed `1200` and `-3`.** No exception, and a share that makes no sense. The app needs an `if`, as the loop that refuses 0 on the 4.3 page.

The blocks: `try` → `else` → `finally`; then the program goes on.

```text title="What the screen shows"
Bill: 1200
Friends: -3
Each pays -400.0
Split over
```

**7. Typed `1e3` and `4`.** `float()` reads `1e3` as 1 × 10³, that is 1000.0.

The blocks: `try` → `else` → `finally`; then the program goes on.

```text title="What the screen shows"
Bill: 1e3
Friends: 4
Each pays 250.0
Split over
```

**8. Typed nothing.** Nothing was typed at all and the input ended: `input()` throws `EOFError`, which no handler names. `finally` prints its line, on the same line as the prompt, which is still waiting, and the program stops.

The blocks: `try` (line 3 throws `EOFError`) → `finally`; then the program stops with `EOFError`.

```text title="What the screen shows"
Bill: Split over
Error on line 3:
EOFError: EOF when reading a line
```

## Practice: Make it safe

Five short programs of the kind Classes XI and XII write. Each works when the user types what it expects, and stops with Python's message when the user does not. Protect each with `try`, so that it tells the user what to correct and never stops with a message. Then open the answer.

**1. A percentage.**

```python linenums="1"
marks = int(input("Marks: "))
total = int(input("Out of: "))
print("Percentage", marks / total * 100)
```

Typed `45` and `0`, it stops:

```text title="What the screen shows"
Marks: 45
Out of: 0
Error on line 3:
ZeroDivisionError: division by zero
```

??? success "Answer"

    ```python linenums="1"
    try:
        marks = int(input("Marks: "))
        total = int(input("Out of: "))
        percent = marks / total * 100
    except ValueError:
        print("Type whole numbers only")
    except ZeroDivisionError:
        print("The total cannot be 0")
    else:
        print("Percentage", round(percent, 2))
    ```

    ```text title="Typed 45 and 60"
    Marks: 45
    Out of: 60
    Percentage 75.0
    ```

    ```text title="Typed 45 and sixty"
    Marks: 45
    Out of: sixty
    Type whole numbers only
    ```

    ```text title="Typed 45 and 0"
    Marks: 45
    Out of: 0
    The total cannot be 0
    ```

    **How.** Only the lines that can fail go in `try`; each exception the user can cause has its own handler with a message that says what to type; the result is shown in `else`, so it is shown only when everything worked.

**2. A position in a list.**

```python linenums="1"
sizes = ["S", "M", "L", "XL"]
n = int(input("Position (0 to 3): "))
print("Size", sizes[n])
```

Typed `4`, it stops:

```text title="What the screen shows"
Position (0 to 3): 4
Error on line 3:
IndexError: list index out of range
```

??? success "Answer"

    ```python linenums="1"
    sizes = ["S", "M", "L", "XL"]
    try:
        n = int(input("Position (0 to 3): "))
        size = sizes[n]
    except ValueError:
        print("Type a whole number")
    except IndexError:
        print("Choose 0 to 3")
    else:
        print("Size", size)
    ```

    ```text title="Typed 3"
    Position (0 to 3): 3
    Size XL
    ```

    ```text title="Typed 4"
    Position (0 to 3): 4
    Choose 0 to 3
    ```

    ```text title="Typed two"
    Position (0 to 3): two
    Type a whole number
    ```

    **How.** Only the lines that can fail go in `try`; each exception the user can cause has its own handler with a message that says what to type; the result is shown in `else`, so it is shown only when everything worked.

**3. A price from a dictionary.**

```python linenums="1"
price = {"tee": 499, "cap": 299, "bag": 999}
item = input("Item: ")
print("Price", price[item])
```

Typed `belt`, it stops:

```text title="What the screen shows"
Item: belt
Error on line 3:
KeyError: 'belt'
```

??? success "Answer"

    ```python linenums="1"
    price = {"tee": 499, "cap": 299, "bag": 999}
    item = input("Item: ")
    try:
        p = price[item.lower()]
    except KeyError:
        print("We do not sell", item)
    else:
        print("Price", p)
    ```

    ```text title="Typed Cap"
    Item: Cap
    Price 299
    ```

    ```text title="Typed belt"
    Item: belt
    We do not sell belt
    ```

    **How.** Only the lines that can fail go in `try`; each exception the user can cause has its own handler with a message that says what to type; the result is shown in `else`, so it is shown only when everything worked.

**4. An average.**

```python linenums="1"
typed = input("Marks, separated by commas: ")
marks = typed.split(",")
total = 0
for m in marks:
    total += int(m)
print("Average", total / len(marks))
```

Typed `70,80,,90`, it stops:

```text title="What the screen shows"
Marks, separated by commas: 70,80,,90
Error on line 5:
ValueError: invalid literal for int() with base 10: ''
```

??? success "Answer"

    ```python linenums="1"
    typed = input("Marks, separated by commas: ")
    marks = typed.split(",")
    total = 0
    try:
        for m in marks:
            total += int(m)
    except ValueError:
        print("Every mark must be a whole number")
    else:
        print("Average", total / len(marks))
    ```

    ```text title="Typed 70, 80, 90"
    Marks, separated by commas: 70, 80, 90
    Average 80.0
    ```

    ```text title="Typed 70,80,,90"
    Marks, separated by commas: 70,80,,90
    Every mark must be a whole number
    ```

    ```text title="Typed 70,eighty"
    Marks, separated by commas: 70,eighty
    Every mark must be a whole number
    ```

    **How.** Only the lines that can fail go in `try`; each exception the user can cause has its own handler with a message that says what to type; the result is shown in `else`, so it is shown only when everything worked.

**5. The price of one piece.**

```python linenums="1"
cost = float(input("Pack price: "))
pieces = int(input("Pieces in the pack: "))
print("Each piece costs", round(cost / pieces, 2))
```

Typed `250` and `0`, it stops:

```text title="What the screen shows"
Pack price: 250
Pieces in the pack: 0
Error on line 3:
ZeroDivisionError: float division by zero
```

??? success "Answer"

    ```python linenums="1"
    try:
        cost = float(input("Pack price: "))
        pieces = int(input("Pieces in the pack: "))
        each = cost / pieces
    except ValueError:
        print("Type numbers only")
    except ZeroDivisionError:
        print("A pack has at least one piece")
    else:
        print("Each piece costs", round(each, 2))
    finally:
        print("Thank you for shopping")
    ```

    ```text title="Typed 250 and 6"
    Pack price: 250
    Pieces in the pack: 6
    Each piece costs 41.67
    Thank you for shopping
    ```

    ```text title="Typed 250 and six"
    Pack price: 250
    Pieces in the pack: six
    Type numbers only
    Thank you for shopping
    ```

    ```text title="Typed 250 and 0"
    Pack price: 250
    Pieces in the pack: 0
    A pack has at least one piece
    Thank you for shopping
    ```

    **How.** Only the lines that can fail go in `try`; each exception the user can cause has its own handler with a message that says what to type; the result is shown in `else`, so it is shown only when everything worked.

## Explained: `try` with files

Chapters 5 and 6 read and write files, and a file brings exceptions of its own: it may not be there, it may hold something the program does not expect, or it may come to an end. Come back to this part when you reach those chapters.

**Now that Chapter 5 is written,** the full programs, with the store's `Stock.txt`, are on its page [Online for 5.3: `try` with files](../005-ch05-text-files/more-5-3-opening-and-closing.md#explained-try-with-files). The short version stays here.

### A file that is not there

The program of section 4.6, run twice: first with no `prices.txt` in the folder, then with one that holds two lines.

```python linenums="1"
# the price list is missing (Chapter 5)
try:
    menu = open("prices.txt")
    print(menu.read())
    menu.close()
except FileNotFoundError:
    print("The price list is missing")
```

```text title="With no prices.txt"
The price list is missing
```

```text title="With prices.txt"
Tee 499
Cap 299
```

### `finally` closes the file

`prices.txt` holds three lines, `Tee,499`, `Cap,299` and `Bag,nine hundred`. The third price is not a number:

```python linenums="1"
menu = open("prices.txt")
try:
    for line in menu:
        name, price = line.split(",")
        print(name, int(price))
finally:
    menu.close()
    print("File closed:", menu.closed)
```

```text title="What the screen shows"
Tee 499
Cap 299
File closed: True
Error on line 5:
ValueError: invalid literal for int() with base 10: 'nine hundred\n'
```

The program stops at the third line, but not before `finally` has closed the file.

### `EOFError` ends the reading of a binary file

A binary file (Chapter 6) holds records written by `pickle.dump()`. A program cannot know how many there are, so it reads with `pickle.load()` until there are no more; then `pickle.load()` throws `EOFError`, and the handler ends the reading. Here the first lines write two orders, and the rest read them back:

```python linenums="1"
import pickle
with open("orders.dat", "wb") as f:
    pickle.dump({"id": 1, "total": 1250}, f)
    pickle.dump({"id": 2, "total": 800}, f)

f = open("orders.dat", "rb")
try:
    while True:
        order = pickle.load(f)
        print(order)
except EOFError:
    print("All orders read")
finally:
    f.close()
```

```text title="Output"
{'id': 1, 'total': 1250}
{'id': 2, 'total': 800}
All orders read
```

Here `EOFError` is not a mistake at all: it is how the program learns that the file has ended.

### A handler that writes to a file

A handler can do more than print. This one writes the error into a log file, so that it can be read later, and the last line shows what the file holds:

```python linenums="1"
try:
    bill = float("twelve hundred")
except ValueError:
    log = open("errors.txt", "a")
    log.write("The bill was not a number\n")
    log.close()
print(open("errors.txt").read(), end="")
```

```text title="Output"
The bill was not a number
```

---

*Every output and every error message on this page was made by running Python 3.12.0.*
