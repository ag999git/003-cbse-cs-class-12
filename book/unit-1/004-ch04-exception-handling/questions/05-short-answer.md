# Chapter 4: Exception handling: Short-answer questions (6)

*Chapter 4 · Questions (online). Two marks each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question is rewritten from a CBSE paper, that paper are given in brackets. None repeats a question printed in the book.*

**Q1.** What does the `else` block of a `try` statement do? Why are its lines not simply written at the end of `try`? [2] *(M · 4.5)*

**Answer.** `else` runs only when no line of `try` threw an exception. Its lines are kept out of `try` so that an error in them is not caught by a handler meant for the lines of `try`: only the risky lines go in `try`.

```python linenums="1"
try:
    qty = int("3")
    print("Total", qty * 499)
except ValueError:
    print("Type a whole number")
else:
    print("Added to the cart")
```

```text title="Output"
Total 1497
Added to the cart
```

**Q2.** Name the exception each line throws: (i) `L[5]` for `L = [1, 2]` (ii) `d["x"]` for `d = {}` (iii) `int("x")` (iv) a name that was never assigned. [2] *(E · 4.2)*

**Answer.** (i) `IndexError`: no position 5. (ii) `KeyError`: no such key. (iii) `ValueError`: a string that is not a whole number. (iv) `NameError`.

**Q3.** Give one difference between `ValueError` and `TypeError`, with an example of each. [2] *(M · 4.2)*

**Answer.** `ValueError`: the type is right, the value is not: `int("abc")` throws `ValueError`. `TypeError`: the type itself is wrong: `int([4])` throws `TypeError`, and so does `"A" + 5`.

**Q4.** What happens to the lines of `try` after the line that throws an exception? Show with an example. [2] *(E · 4.3)*

**Answer.** They are skipped: Python jumps from the failing line to the matching handler, then goes on after the statement. Lines before the failing line have already run.

```python linenums="1"
try:
    print("Step 1")
    print(10 // 0)
    print("Step 3")
except ZeroDivisionError:
    print("Caught")
print("Go on")
```

```text title="Output"
Step 1
Caught
Go on
```

**Q5.** Why should a program name the exceptions it expects, rather than use a bare `except:`? [2] *(M · 4.4)*

**Answer.** A bare `except:` also catches mistakes in the code itself and hides them. Below, the misspelt `totl` makes `total` unknown, a `NameError`, but the user only sees `Something went wrong`. With named handlers, Python would show the `NameError` and the line, and the mistake would be found.

```python linenums="1"
try:
    totl = 0
    print(total + 5)
except:
    print("Something went wrong")
```

```text title="Output"
Something went wrong
```

**Q6.** Differentiate between `except` and `finally`. [2] *(E · 4.5)*

**Answer.** `except` runs only when the exception it names (or any, if bare) is thrown in `try`; there can be many. `finally` runs in every case, after the other blocks, even when nothing is caught; there is at most one, and it comes last.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
