# Online for 4.2: the built-in exceptions

*Chapter 4 · section 4.2. The book has fourteen built-in exceptions, one line each; this page has three more lines for every one of them with everything Python prints, twenty lines to name, and the family the exceptions belong to*

## Explained: Every exception of the table

For each exception of the book's table: what makes Python throw it, then three more lines that do, each run in Python with everything it printed. The last line of each message is the one to know.

### `SyntaxError`

Python throws it when a rule of Python's grammar is broken, so Python refuses to start the program.

**1.**

```python linenums="1"
print("Sale" 50)
```

```text title="What the screen shows"
  File "program.py", line 1
    print("Sale" 50)
          ^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

**2.**

```python linenums="1"
price = = 499
```

```text title="What the screen shows"
  File "program.py", line 1
    price = = 499
            ^
SyntaxError: invalid syntax
```

**3.**

```python linenums="1"
while True print("Next")
```

```text title="What the screen shows"
  File "program.py", line 1
    while True print("Next")
               ^^^^^
SyntaxError: invalid syntax
```

### `IndentationError`

Python throws it when the spaces at the start of a line do not fit the block it belongs to; it is a kind of `SyntaxError`, found before the program starts.

**1.**

```python linenums="1"
for size in ["S", "M"]:
print(size)
```

```text title="What the screen shows"
  File "program.py", line 2
    print(size)
    ^^^^^
IndentationError: expected an indented block after 'for' statement on line 1
```

**2.**

```python linenums="1"
bill = 1200
    print(bill)
```

```text title="What the screen shows"
  File "program.py", line 2
    print(bill)
IndentationError: unexpected indent
```

**3.**

```python linenums="1"
if True:
        a = 1
    b = 2
```

```text title="What the screen shows"
  File "program.py", line 3
    b = 2
         ^
IndentationError: unindent does not match any outer indentation level
```

### `NameError`

Python throws it when a name is used that has no value yet: misspelt, in the wrong case, or used before it is given a value.

**1.**

```python linenums="1"
bill = 1200
print(Bill)
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(Bill)
          ^^^^
NameError: name 'Bill' is not defined. Did you mean: 'bill'?
```

**2.**

```python linenums="1"
total = total + 5
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    total = total + 5
            ^^^^^
NameError: name 'total' is not defined
```

**3.**

```python linenums="1"
Print("Thank you")
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    Print("Thank you")
    ^^^^^
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

### `TypeError`

Python throws it when a value of the wrong type is used: two types that an operator cannot join, a function given a type it does not take, or a change to a value that cannot be changed.

**1.**

```python linenums="1"
print("Total: " + 500)
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print("Total: " + 500)
          ~~~~~~~~~~^~~~~
TypeError: can only concatenate str (not "int") to str
```

**2.**

```python linenums="1"
print(len(1200))
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print(len(1200))
          ^^^^^^^^^
TypeError: object of type 'int' has no len()
```

**3.**

```python linenums="1"
item = "kurta"
item[0] = "K"
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    item[0] = "K"
    ~~~~^^^
TypeError: 'str' object does not support item assignment
```

### `ValueError`

Python throws it when the type is right, but the value is not: a string that `int()` or `float()` cannot read as a number.

**1.**

```python linenums="1"
print(int("4.5"))
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print(int("4.5"))
          ^^^^^^^^^^
ValueError: invalid literal for int() with base 10: '4.5'
```

**2.**

```python linenums="1"
print(int(""))
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print(int(""))
          ^^^^^^^
ValueError: invalid literal for int() with base 10: ''
```

**3.**

```python linenums="1"
print(float("12,50"))
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print(float("12,50"))
          ^^^^^^^^^^^^^^
ValueError: could not convert string to float: '12,50'
```

### `ZeroDivisionError`

Python throws it when a number is divided by 0, with `/`, `//` or `%`; each gives its own message.

**1.**

```python linenums="1"
print(1200 // 0)
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print(1200 // 0)
          ~~~~~^^~~
ZeroDivisionError: integer division or modulo by zero
```

**2.**

```python linenums="1"
print(1200 % 0)
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print(1200 % 0)
          ~~~~~^~~
ZeroDivisionError: integer modulo by zero
```

**3.**

```python linenums="1"
print(0.5 / 0)
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print(0.5 / 0)
          ~~~~^~~
ZeroDivisionError: float division by zero
```

### `IndexError`

Python throws it when a position is outside a list, a tuple or a string, or an item is taken from an empty list.

**1.**

```python linenums="1"
sizes = ["S", "M", "L"]
print(sizes[-4])
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(sizes[-4])
          ~~~~~^^^^
IndexError: list index out of range
```

**2.**

```python linenums="1"
print("Kurta"[5])
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print("Kurta"[5])
          ~~~~~~~^^^
IndexError: string index out of range
```

**3.**

```python linenums="1"
orders = []
print(orders.pop())
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(orders.pop())
          ^^^^^^^^^^^^
IndexError: pop from empty list
```

### `KeyError`

Python throws it when a key is not in the dictionary: keys must match exactly, capital letters too.

**1.**

```python linenums="1"
stock = {"tee": 40}
print(stock["Tee"])
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(stock["Tee"])
          ~~~~~^^^^^^^
KeyError: 'Tee'
```

**2.**

```python linenums="1"
stock = {"tee": 40}
del stock["cap"]
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    del stock["cap"]
        ~~~~~^^^^^^^
KeyError: 'cap'
```

**3.**

```python linenums="1"
sold = {}
sold["tee"] += 1
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    sold["tee"] += 1
    ~~~~^^^^^^^
KeyError: 'tee'
```

### `OverflowError`

Python throws it when a decimal (float) result is too large to be stored; whole numbers never overflow.

**1.**

```python linenums="1"
print(10.0 ** 400)
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print(10.0 ** 400)
          ~~~~~^^~~~~
OverflowError: (34, 'Result too large')
```

**2.**

```python linenums="1"
import math
print(math.exp(1000))
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(math.exp(1000))
          ^^^^^^^^^^^^^^
OverflowError: math range error
```

**3.**

```python linenums="1"
print(float(10 ** 400))
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    print(float(10 ** 400))
          ^^^^^^^^^^^^^^^^
OverflowError: int too large to convert to float
```

### `ImportError`

Python throws it when a module, or a name inside it, cannot be imported; a module that is not there at all gives `ModuleNotFoundError`, a kind of `ImportError`.

**1.**

```python linenums="1"
from math import squareroot
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    from math import squareroot
ImportError: cannot import name 'squareroot' from 'math' (unknown location)
```

**2.**

```python linenums="1"
import Random
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    import Random
ModuleNotFoundError: No module named 'Random'
```

**3.**

```python linenums="1"
from math import Pi
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    from math import Pi
ImportError: cannot import name 'Pi' from 'math' (unknown location). Did you mean: 'pi'?
```

### `IOError`

Python throws it when a file cannot be opened, read or written. In Python 3 `IOError` is another name for `OSError`, so the message names the kind of `OSError` that happened.

**1.**

```python linenums="1"
menu = open("prices.txt")
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    menu = open("prices.txt")
           ^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'prices.txt'
```

**2.**

```python linenums="1"
log = open("shop/bills.txt", "w")
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    log = open("shop/bills.txt", "w")
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'shop/bills.txt'
```

**3.**

```python linenums="1"
folder = open(".")
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    folder = open(".")
             ^^^^^^^^^
PermissionError: [Errno 13] Permission denied: '.'
```

The first two are `FileNotFoundError`: one file is not there; for the other, the folder `shop` is not there, so the file cannot be made. The third tries to open a folder as if it were a file: on this computer, with Windows, Python said `PermissionError`; on Colab or another Linux computer it says `IsADirectoryError`. All three are kinds of `OSError`, and `IOError is OSError` is `True`, so one `except IOError:` catches every one of them:

```python linenums="1"
try:
    menu = open("prices.txt")
except IOError:
    print("Cannot open the price list")
```

```text title="Output"
Cannot open the price list
```

### `FileNotFoundError`

Python throws it when a file opened for reading is not in the folder named (a kind of `OSError`).

**1.**

```python linenums="1"
stock = open("data/stock.csv")
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    stock = open("data/stock.csv")
            ^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'data/stock.csv'
```

**2.**

```python linenums="1"
orders = open("orders.dat", "rb")
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    orders = open("orders.dat", "rb")
             ^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'orders.dat'
```

**3.**

```python linenums="1"
menu = open("Price list.txt", "r")
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    menu = open("Price list.txt", "r")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'Price list.txt'
```

### `EOFError`

Python throws it when `input()` finds the end of the input: there is nothing more to read. At a keyboard the input is ended with Ctrl+Z then Enter (Windows) or Ctrl+D (Linux, macOS); it also happens when a program reads its input from a file that has no more lines.

**1.**

```python linenums="1"
bill = input("Bill: ")
```

```text title="What the screen shows"
Bill: Traceback (most recent call last):
  File "program.py", line 1, in <module>
    bill = input("Bill: ")
           ^^^^^^^^^^^^^^^
EOFError: EOF when reading a line
```

**2.**

```python linenums="1"
friends = int(input("Friends: "))
```

```text title="What the screen shows"
Friends: Traceback (most recent call last):
  File "program.py", line 1, in <module>
    friends = int(input("Friends: "))
                  ^^^^^^^^^^^^^^^^^^
EOFError: EOF when reading a line
```

**3.**

```python linenums="1"
bill = input("Bill: ")
friends = input("Friends: ")
```

```text title="What the screen shows"
Bill: 1200
Friends: Traceback (most recent call last):
  File "program.py", line 2, in <module>
    friends = input("Friends: ")
              ^^^^^^^^^^^^^^^^^^
EOFError: EOF when reading a line
```

In the first two, nothing at all was typed, so the prompt is printed and the input is already at its end. In the third, `1200` was typed for the bill, and then the input ended: line 1 worked, and line 2 threw `EOFError`.

### `KeyboardInterrupt`

Python throws it when the user presses Ctrl+C while the program runs. No line is wrong, so it cannot be shown by running a line: here each program was stopped with Ctrl+C after a moment, and the message is the one Python printed. The line it names is the line the program was on.

**1.**

```python linenums="1"
import time
print("Waiting for the payment")
while True:
    time.sleep(1)
```

```text title="What the screen shows"
Waiting for the payment
Traceback (most recent call last):
  File "program.py", line 4, in <module>
    time.sleep(1)
KeyboardInterrupt
```

**2.**

```python linenums="1"
import time
for n in range(10, 0, -1):
    print(n)
    time.sleep(1)
```

```text title="What the screen shows"
10
Traceback (most recent call last):
  File "program.py", line 4, in <module>
    time.sleep(1)
KeyboardInterrupt
```

**3.**

```python linenums="1"
import time

def wait():
    while True:
        time.sleep(1)

wait()
print("Ready")
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 7, in <module>
    wait()
  File "program.py", line 5, in wait
    time.sleep(1)
KeyboardInterrupt
```

## Practice: Name the exception

Twenty lines of the kind the papers ask: "which of these raises an exception?" For each, name the exception it throws, or say that it throws none and what it prints. Then open the answer.

**1.**

```python linenums="1"
print("15" + 3)
```

??? success "Answer"

    **`TypeError`**: `+` cannot join a string and a number.

    Python's last line: `TypeError: can only concatenate str (not "int") to str`

**2.**

```python linenums="1"
L = [10, 20, 30]
print(L.pop(6))
```

??? success "Answer"

    **`IndexError`**: there is no position 6 in a list of three; `pop()` gives `IndexError` as `L[6]` would.

    Python's last line: `IndexError: pop index out of range`

**3.**

```python linenums="1"
d = {"a": 1, "b": 2}
print(d["a", "b"])
```

??? success "Answer"

    **`KeyError`**: `d["a", "b"]` looks for one key, the tuple `("a", "b")`, which is not in the dictionary.

    Python's last line: `KeyError: ('a', 'b')`

**4.**

```python linenums="1"
print(int("12.5"))
```

??? success "Answer"

    **`ValueError`**: `int()` reads only whole numbers from a string.

    Python's last line: `ValueError: invalid literal for int() with base 10: '12.5'`

**5.**

```python linenums="1"
print(float("12.5"))
```

??? success "Answer"

    **None.** It prints `12.5`: `float()` reads a decimal point.

**6.**

```python linenums="1"
print(10 // 0)
```

??? success "Answer"

    **`ZeroDivisionError`**: `//` divides too.

    Python's last line: `ZeroDivisionError: integer division or modulo by zero`

**7.**

```python linenums="1"
print(len(5))
```

??? success "Answer"

    **`TypeError`**: a number has no length; `len()` takes a string, list, tuple or dictionary.

    Python's last line: `TypeError: object of type 'int' has no len()`

**8.**

```python linenums="1"
s = "Kurta"
s[0] = "k"
```

??? success "Answer"

    **`TypeError`**: a string cannot be changed in place.

    Python's last line: `TypeError: 'str' object does not support item assignment`

**9.**

```python linenums="1"
print("Kurta"[5])
```

??? success "Answer"

    **`IndexError`**: "Kurta" has positions 0 to 4.

    Python's last line: `IndexError: string index out of range`

**10.**

```python linenums="1"
print("Kurta"[1:9])
```

??? success "Answer"

    **None.** It prints `urta`: a slice never throws: it stops at the end of the string.

**11.**

```python linenums="1"
total = 0
total = totl + 5
```

??? success "Answer"

    **`NameError`**: `totl` is misspelt: it has no value.

    Python's last line: `NameError: name 'totl' is not defined. Did you mean: 'total'?`

**12.**

```python linenums="1"
print(int(" 7 "))
```

??? success "Answer"

    **None.** It prints `7`: `int()` ignores spaces at both ends.

**13.**

```python linenums="1"
import Math
```

??? success "Answer"

    **`ModuleNotFoundError`**: the module is `math`, in small letters; `ModuleNotFoundError` is a kind of `ImportError`.

    Python's last line: `ModuleNotFoundError: No module named 'Math'`

**14.**

```python linenums="1"
price = {"tee": 799}
print(price.get("cap"))
```

??? success "Answer"

    **None.** It prints `None`: `get()` gives `None` for a missing key instead of throwing `KeyError`.

**15.**

```python linenums="1"
print(2 ** 2000.0)
```

??? success "Answer"

    **`OverflowError`**: `2000.0` makes the result a float, and 2 to the power 2000 is far too large for one (`2 ** 2000`, with whole numbers, prints all 603 digits).

    Python's last line: `OverflowError: (34, 'Result too large')`

**16.**

```python linenums="1"
print(max([]))
```

??? success "Answer"

    **`ValueError`**: an empty list has no largest item.

    Python's last line: `ValueError: max() iterable argument is empty`

**17.**

```python linenums="1"
L = [5, 10]
print(L.index(7))
```

??? success "Answer"

    **`ValueError`**: `index()` cannot find 7: the type is right, the value is not there.

    Python's last line: `ValueError: 7 is not in list`

**18.**

```python linenums="1"
menu = open("stock.txt")
```

??? success "Answer"

    **`FileNotFoundError`**: there is no `stock.txt` in the folder.

    Python's last line: `FileNotFoundError: [Errno 2] No such file or directory: 'stock.txt'`

**19.**

```python linenums="1"
print("Total: " + str(500))
```

??? success "Answer"

    **None.** It prints `Total: 500`: `str(500)` makes a string, so `+` joins two strings.

**20.**

```python linenums="1"
d = {"apple": 10}
d["mango"] += 1
```

??? success "Answer"

    **`KeyError`**: `+=` must first read `d["mango"]`, which is not there.

    Python's last line: `KeyError: 'mango'`

## Beyond the syllabus: The family of exceptions

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

The exceptions are not a flat list: each one belongs to a larger one, as a family tree. `ZeroDivisionError` is a kind of `ArithmeticError`; `FileNotFoundError` is a kind of `OSError`; and nearly all of them are kinds of `Exception`. Every link in the figure was read from Python itself.

![The family of exceptions](../../assets/images/ch04/c04-family-of-exceptions.png){ width="680" }

*The family of the exceptions of the book's table: each one belongs to the one it hangs from.*

`issubclass(A, B)` asks Python whether A belongs to B:

```python linenums="1"
print(issubclass(ZeroDivisionError, ArithmeticError))
print(issubclass(FileNotFoundError, OSError))
print(issubclass(KeyError, LookupError))
print(issubclass(KeyboardInterrupt, Exception))
```

```text title="Output"
True
True
True
False
```

**What it means for a handler.** An `except` catches the exception it names **and every exception below it in the tree**. A `KeyError` is a kind of `LookupError`, so `except LookupError:` catches it:

```python linenums="1"
stock = {"tee": 40}
try:
    print(stock["cap"])
except LookupError:
    print("Not in stock")
```

```text title="Output"
Not in stock
```

This is also why `except Exception:` catches nearly everything (section 4.4), and why the book says "nearly": `KeyboardInterrupt` hangs beside `Exception`, not under it, so `except Exception:` still lets Ctrl+C stop a program, as the user wants. A bare `except:` catches even Ctrl+C: one more reason to avoid it.

</div>

---

*Every output and every error message on this page was made by running Python 3.12.0.*
