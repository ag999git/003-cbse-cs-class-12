# Chapter 4: Exception handling: Multiple-choice questions (12)

*Chapter 4 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question is rewritten from a CBSE paper, that paper are given in brackets. None repeats a question printed in the book.*

**Q1.** Which of these lines throws an exception? *(E · 4.2 · Based on: CBSE 2024)*

(a) `print("ab" * 2)` (b) `print(4 * 2)` (c) `print("40" + 2)` (d) `print("40" + "2")`

**Answer.** (c) `print("40" + 2)`. *Why:* `+` cannot join a string and a number: `TypeError`. A string times a number repeats it, and two strings join.

**Q2.** `stock = {'tee': 12, 'cap': 5, 'belt': 8}`. Which statement throws an exception? *(M · 4.2 · Based on: CBSE sample paper 2024–25)*

(a) `stock.get('belt')` (b) `stock['cap'] = 9` (c) `print(stock['tee', 'cap'])` (d) `print(len(stock))`

**Answer.** (c) `print(stock['tee', 'cap'])`. *Why:* `stock['tee', 'cap']` looks for **one** key, the tuple `('tee', 'cap')`, which is not there: `KeyError`. Assigning to a key that exists only changes its value.

**Q3.** What is the output? *(M · 4.5 · Based on: CBSE 2025)*

```python linenums="1"
code = "XL"
try:
    print("SIZE-" + code, end="|")
except:
    print("ERROR", end="|")
finally:
    print("END")
```

(a) `ERROR|END` (b) `SIZE-XL|` (c) `SIZE-XL|END` (d) `ERROR|`

**Answer.** (c) `SIZE-XL|END`. *Why:* `code` is a string, so line 3 works and prints `SIZE-XL|`, the line kept open by `end`. Nothing failed, so `except` is skipped; `finally` always runs and prints `END`.

**Q4.** What is the output? *(M · 4.4 · Based on: CBSE sample paper 2025–26)*

```python linenums="1"
prices = {"cap": 299}
try:
    print(prices["tee"])
except Exception:
    print("Something failed")
except KeyError:
    print("No such item")
```

(a) `No such item` (b) `Something failed` (c) `KeyError` (d) `299`

**Answer.** (b) `Something failed`. *Why:* `prices["tee"]` throws `KeyError`, a kind of `Exception`; the first handler from the top that matches runs, so `except KeyError` is never reached.

**Q5.** What is the output? *(E · 4.3 · Based on: CBSE 2026 (supplementary))*

```python linenums="1"
try:
    pieces = 2
    pack = "50"
    print(pack + str(pieces))
except:
    print("Error")
```

(a) `Error` (b) `502` (c) `52` (d) `100`

**Answer.** (b) `502`. *Why:* `str(pieces)` is `"2"`, so two strings are joined: `"502"`. Nothing fails, so `except` is skipped.

**Q6.** `int("12.5")` throws: *(E · 4.2)*

(a) `TypeError` (b) `ValueError` (c) `NameError` (d) `SyntaxError`

**Answer.** (b) `ValueError`. *Why:* `int()` is given a string, the right type, but a value it cannot read as a whole number.

**Q7.** In a `try` statement, the block that runs **only when no exception** was thrown in `try` is: *(E · 4.5)*

(a) `except` (b) `else` (c) `finally` (d) the `try` block itself

**Answer.** (b) `else`. *Why:* `except` runs when an exception is caught, `finally` in every case; `else` only when nothing failed.

**Q8.** What is the output? *(E · 4.5)*

```python linenums="1"
sizes = ["S", "M"]
try:
    print(sizes[1], end=" ")
except IndexError:
    print("I", end=" ")
else:
    print("E")
```

(a) `M E` (b) `M I` (c) `I E` (d) `M I E`

**Answer.** (a) `M E`. *Why:* `sizes[1]` is `"M"`, so nothing fails: `except` is skipped and `else` runs.

**Q9.** A `try` block must be followed by: *(M · 4.3)*

(a) at least one `except` block, or a `finally` block (b) an `else` block (c) an `except` that names an exception (d) nothing: `try:` alone is correct

**Answer.** (a) at least one `except` block, or a `finally` block. *Why:* Without an `except` or a `finally`, Python stops at once with a `SyntaxError`. `else` is optional, and a bare `except:` is allowed.

**Q10.** `open("price-list.txt")`, when no such file is in the folder, throws: *(E · 4.6)*

(a) `NameError` (b) `FileNotFoundError` (c) `EOFError` (d) `ValueError`

**Answer.** (b) `FileNotFoundError`. *Why:* Reading a file that is not there: `FileNotFoundError`. `EOFError` is for `input()` (and `pickle.load()`) when there is nothing more to read.

**Q11.** How many times is `done` printed, and what then? *(H · 4.5)*

```python linenums="1"
for n in [2, 0, "a"]:
    try:
        x = 10 / n
    except ZeroDivisionError:
        pass
    finally:
        print("done")
```

(a) once (b) twice, and the program goes on (c) three times, and then the program stops with `TypeError` (d) never: the program stops at once

**Answer.** (c) three times, and then the program stops with `TypeError`. *Why:* `2`: nothing fails. `0`: caught. `"a"`: `10 / "a"` is a `TypeError`, which no handler names, so `finally` prints `done` a third time and then the program stops.

**Q12.** A bare `except:` (with no name after it) catches: *(E · 4.4)*

(a) only `SyntaxError` (b) only the exception named in the next `except` (c) every exception thrown in `try` (d) nothing, until a name is added

**Answer.** (c) every exception thrown in `try`. *Why:* With no name, it matches every exception. That is why it must be the last handler.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
