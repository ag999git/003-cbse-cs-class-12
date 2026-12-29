# Online for 4.5: `else` and `finally`

*Chapter 4 · section 4.5. The book has Figure 4.1, the three calls of `split()` and `finally` after `return`; this page has the figure larger and drawn once for each path, twelve more `try` statements with `else` and `finally`, each traced, and, beyond the syllabus, `with`*

![Figure 4.1: the try statement step by step](../../assets/images/ch04/c04-try-blocks-v1.png){ width="620" }

*Figure 4.1 of the book, larger: the steps of a `try` statement, numbered as in the book.*

## Figure 4.1, one path at a time

Every run of a `try` statement takes one path through Figure 4.1. Here are the three paths, each drawn in orange, with the call of `split()` from the book that takes it.

### When nothing fails: `split(1200, 4)`

![The path when nothing fails](../../assets/images/ch04/c04-try-blocks-v1-path-else.png){ width="560" }

*`split(1200, 4)`: the path when nothing fails.*

Steps 1 (start), 2 (run the `try` lines), 3 (did a line fail?), 6 (run `else`), 7 (run `finally`), 10 (go on after the statement), 11 (end). The blocks: `try` → `else` → `finally`; then the program goes on.

### When an exception is thrown and caught: `split(1200, 0)`

![The path when an exception is thrown and caught](../../assets/images/ch04/c04-try-blocks-v1-path-caught.png){ width="560" }

*`split(1200, 0)`: the path when an exception is thrown and caught.*

Steps 1 (start), 2 (run the `try` lines), 3 (did a line fail?), 4 (is there an `except` for it?), 5 (run that `except` block), 7 (run `finally`), 10 (go on after the statement), 11 (end). The blocks: `try` (line 4 throws `ZeroDivisionError`) → `except ZeroDivisionError` → `finally`; then the program goes on.

### When an exception is thrown and not caught: `split("1200", 4)`

![The path when an exception is thrown and not caught](../../assets/images/ch04/c04-try-blocks-v1-path-not-caught.png){ width="560" }

*`split("1200", 4)`: the path when an exception is thrown and not caught.*

Steps 1 (start), 2 (run the `try` lines), 3 (did a line fail?), 4 (is there an `except` for it?), 8 (run `finally`), 9 (stop with Python's message), 11 (end). The blocks: `try` (line 4 throws `TypeError`) → `finally`; then the program stops with `TypeError`.

Steps 7 and 8 both run `finally`. They are two boxes because what comes **after** `finally` differs: the program goes on (step 10) or stops (step 9).

## See it: which blocks run

On the page [See it: which blocks run](see-it-which-blocks-run.md), choose a program, the bill and the number of friends, and press **Run**. The path through Figure 4.1 lights up in orange, the steps are listed by number, the blocks that ran are named, and the screen shows what was printed or Python's message. Every result there was made by running Python.

## More on 4.5

Twelve more `try` statements with `else` and `finally`. Write down what each prints, and which blocks ran; if the program stops, the error it stops with. The answer has the screen and a table of the blocks that ran, made by running the program.

**1.** What is printed?

```python linenums="1"
try:
    print("A")
except:
    print("B")
else:
    print("C")
finally:
    print("D")
```

??? success "Answer"

    ```text title="Output"
    A
    C
    D
    ```

    | In `try` | `except` | `else` | `finally` | Then |
    | --- | :-: | :-: | :-: | --- |
    | nothing fails | — | runs | runs | goes on |

    **Why.** Nothing fails, so the handler is skipped, `else` runs, then `finally`.

**2.** What is printed?

```python linenums="1"
try:
    print(1 / 0)
except ZeroDivisionError:
    print("Z")
else:
    print("E")
finally:
    print("F")
```

??? success "Answer"

    ```text title="Output"
    Z
    F
    ```

    | In `try` | `except ZeroDivisionError` | `else` | `finally` | Then |
    | --- | :-: | :-: | :-: | --- |
    | line 2 throws `ZeroDivisionError` | runs | — | runs | goes on |

    **Why.** Line 2 throws before it prints; the handler runs, so `else` does not; `finally` always does.

**3.** What is printed?

```python linenums="1"
try:
    print(int("x"))
except ZeroDivisionError:
    print("Z")
finally:
    print("F")
print("After")
```

??? success "Answer"

    ```text title="Output"
    F
    Error on line 2:
    ValueError: invalid literal for int() with base 10: 'x'
    ```

    | In `try` | `except ZeroDivisionError` | `finally` | Then |
    | --- | :-: | :-: | --- |
    | line 2 throws `ValueError` | — | runs | stops with `ValueError` |

    **Why.** `int("x")` throws `ValueError`, which no handler names: `finally` runs, then the program stops, so `After` is never printed.

**4.** What is printed?

```python linenums="1"
try:
    print("Open")
    x = [1][3]
finally:
    print("Close")
```

??? success "Answer"

    ```text title="Output"
    Open
    Close
    Error on line 3:
    IndexError: list index out of range
    ```

    | In `try` | `finally` | Then |
    | --- | :-: | --- |
    | line 3 throws `IndexError` | runs | stops with `IndexError` |

    **Why.** A `try` with only `finally` catches nothing, but its closing work is still done before the program stops.

**5.** What is printed?

```python linenums="1"
def f():
    try:
        return "T"
    finally:
        print("F", end=" ")

print(f())
```

??? success "Answer"

    ```text title="Output"
    F T
    ```

    | In `try` | `finally` | Then |
    | --- | :-: | --- |
    | nothing fails | runs | goes on |

    **Why.** `return` gets `"T"` ready; `finally` prints `F` and a space first; then `print()` prints the value.

**6.** What is printed?

```python linenums="1"
def f(n):
    try:
        r = 10 / n
    except ZeroDivisionError:
        return 0
    else:
        return r
    finally:
        print("checked", end=" ")

print(f(5))
print(f(0))
```

??? success "Answer"

    ```text title="Output"
    checked 2.0
    checked 0
    ```

    | Run | In `try` | `except ZeroDivisionError` | `else` | `finally` | Then |
    | --- | --- | :-: | :-: | :-: | --- |
    | `f(5)` | nothing fails | — | runs | runs | goes on |
    | `f(0)` | line 3 throws `ZeroDivisionError` | runs | — | runs | goes on |

    **Why.** Both calls print `checked` before their value: `finally` runs before the `return` of `else` and before the `return` of the handler.

**7.** What is printed?

```python linenums="1"
for v in [2, 0, "a"]:
    try:
        x = 10 / v
    except ZeroDivisionError:
        print("Z", end="#")
    except TypeError:
        print("T", end="#")
    else:
        print(x, end="#")
    finally:
        print("F", end="#")
```

??? success "Answer"

    ```text title="Output"
    5.0#F#Z#F#T#F#
    ```

    | Run | In `try` | `except ZeroDivisionError` | `except TypeError` | `else` | `finally` | Then |
    | --- | --- | :-: | :-: | :-: | :-: | --- |
    | `2` | nothing fails | — | — | runs | runs | goes on |
    | `0` | line 3 throws `ZeroDivisionError` | runs | — | — | runs | goes on |
    | `"a"` | line 3 throws `TypeError` | — | runs | — | runs | goes on |

    **Why.** Three times through the statement: `else` for 2, the first handler for 0, the second for `"a"`; `finally` every time.

**8.** What is printed?

```python linenums="1"
try:
    n = int("4")
except ValueError:
    print("V")
else:
    print(10 / (n - 4))
finally:
    print("F")
```

??? success "Answer"

    ```text title="Output"
    F
    Error on line 6:
    ZeroDivisionError: division by zero
    ```

    | In `try` | `except ValueError` | `else` | `finally` | Then |
    | --- | :-: | :-: | :-: | --- |
    | nothing fails | — | runs | runs | stops with `ZeroDivisionError`, thrown in `else` |

    **Why.** Nothing in `try` fails, so `else` runs, and **its** line divides by 0. The handlers belong to the `try` block only, so nothing catches it: `finally` runs, and the program stops. This is why the book keeps the `try` block small and the lines that follow in `else`: an error there is not mistaken for the one `except` expects.

**9.** What is printed?

```python linenums="1"
try:
    print(1 / 0)
except ZeroDivisionError:
    print(total)
finally:
    print("F")
```

??? success "Answer"

    ```text title="Output"
    F
    Error on line 4:
    NameError: name 'total' is not defined
    ```

    | In `try` | `except ZeroDivisionError` | `finally` | Then |
    | --- | :-: | :-: | --- |
    | line 2 throws `ZeroDivisionError` | runs | runs | stops with `NameError`, thrown in `except ZeroDivisionError` |

    **Why.** The handler runs, but `total` has no value: a `NameError` inside the handler. `finally` still runs, and then the program stops with the `NameError`.

**10.** What is printed?

```python linenums="1"
total = 0
for s in ["10", "x", "5"]:
    try:
        n = int(s)
    except ValueError:
        total -= 1
    else:
        total += n
    finally:
        total += 100
print(total)
```

??? success "Answer"

    ```text title="Output"
    314
    ```

    | Run | In `try` | `except ValueError` | `else` | `finally` | Then |
    | --- | --- | :-: | :-: | :-: | --- |
    | `"10"` | nothing fails | — | runs | runs | goes on |
    | `"x"` | line 4 throws `ValueError` | runs | — | runs | goes on |
    | `"5"` | nothing fails | — | runs | runs | goes on |

    **Why.** 10 + 100, then −1 + 100, then 5 + 100: 110 + 99 + 105 = 314.

**11.** What is printed?

```python linenums="1"
while True:
    try:
        print("In the loop")
        break
    finally:
        print("F")
print("Out")
```

??? success "Answer"

    ```text title="Output"
    In the loop
    F
    Out
    ```

    | In `try` | `finally` | Then |
    | --- | :-: | --- |
    | nothing fails | runs | goes on |

    **Why.** `break` leaves the loop, but the `try` statement must finish first: `finally` runs on the way out.

**12.** What is printed?

```python linenums="1"
prices = {"tee": 500}
for item in ["tee", "cap"]:
    try:
        p = prices[item]
    except KeyError:
        print(item, "not sold")
    else:
        print(item, p)
    finally:
        print("--")
```

??? success "Answer"

    ```text title="Output"
    tee 500
    --
    cap not sold
    --
    ```

    | Run | In `try` | `except KeyError` | `else` | `finally` | Then |
    | --- | --- | :-: | :-: | :-: | --- |
    | `"tee"` | nothing fails | — | runs | runs | goes on |
    | `"cap"` | line 4 throws `KeyError` | runs | — | runs | goes on |

    **Why.** `"tee"` is a key, so `else` prints its price; `"cap"` is not, so the handler runs; `--` after each.

## Beyond the syllabus: `with`

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

Chapter 5 opens files, and a file that is opened must be closed, whatever happens while it is read. That is work for `finally`. Here the folder holds a file `prices.txt` with two lines:

```python linenums="1"
menu = open("prices.txt")
try:
    print(menu.read(), end="")
finally:
    menu.close()
print("Closed:", menu.closed)
```

```text title="Output"
Tee 499
Cap 299
Closed: True
```

Python has a shorter way that does the same: `with`. The file is closed by itself when the `with` block ends, by any way at all, as if a `finally` with `close()` were written for you:

```python linenums="1"
with open("prices.txt") as menu:
    print(menu.read(), end="")
print("Closed:", menu.closed)
```

```text title="Output"
Tee 499
Cap 299
Closed: True
```

Even when a line inside `with` throws, the file is closed before the handler runs:

```python linenums="1"
try:
    with open("prices.txt") as menu:
        total = int(menu.read())
except ValueError:
    print("Not a number; closed:", menu.closed)
```

```text title="Output"
Not a number; closed: True
```

The syllabus names `with` for files (Chapter 5); the link to `finally` is the idea behind it.

</div>

---

*Every output and every error message on this page was made by running Python 3.12.0.*
