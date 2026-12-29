# Chapter 4: Exception handling: Find and correct the errors (5)

*Chapter 4 · Questions (online). Two marks each, ½ for each correction. Write the corrected code and underline each change. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question is rewritten from a CBSE paper, that paper are given in brackets. None repeats a question printed in the book.*

**Q1.** The code below has errors. Rewrite it correctly. *(M · 4.3–4.5)*

```python linenums="1"
try:
    share = 900 / 0
except ZeroDivisonError:
    print("No friends")
```

??? success "Answer"

    As written: Python stops with `NameError`.

    The corrections: line 3: the name is `ZeroDivisionError` (an `i` was missing); a misspelt name in an `except` is only found when that handler is checked, and then it is a `NameError`.

    ```python linenums="1"
    try:
        share = 900 / 0
    except ZeroDivisionError:
        print("No friends")
    ```

    ```text title="Output"
    No friends
    ```

**Q2.** The code below has errors. Rewrite it correctly. *(E · 4.3–4.5)*

```python linenums="1"
try:
    qty = int("two")
except ValueError
print("Type digits")
```

??? success "Answer"

    As written: Python stops with `SyntaxError` before any line runs.

    The corrections: line 3: the colon at the end of the `except` line; line 4: the handler's line must be indented under it.

    ```python linenums="1"
    try:
        qty = int("two")
    except ValueError:
        print("Type digits")
    ```

    ```text title="Output"
    Type digits
    ```

**Q3.** The code below has errors. Rewrite it correctly. *(E · 4.3–4.5)*

```python linenums="1"
try
    print(5 / 0)
except ZeroDivisionError:
    print("zero")
Finally:
    print("done")
```

??? success "Answer"

    As written: Python stops with `SyntaxError` before any line runs.

    The corrections: line 1: the colon after `try`; line 5: `finally` in small letters.

    ```python linenums="1"
    try:
        print(5 / 0)
    except ZeroDivisionError:
        print("zero")
    finally:
        print("done")
    ```

    ```text title="Output"
    zero
    done
    ```

**Q4.** The code below has errors. Rewrite it correctly. *(E · 4.3–4.5)*

```python linenums="1"
try:
    n = int("8")
else:
    print("read", n)
except ValueError:
    print("not a number")
```

??? success "Answer"

    As written: Python stops with `SyntaxError` before any line runs.

    The corrections: `else` must come after every `except` block.

    ```python linenums="1"
    try:
        n = int("8")
    except ValueError:
        print("not a number")
    else:
        print("read", n)
    ```

    ```text title="Output"
    read 8
    ```

**Q5.** The code below has errors. Rewrite it correctly. *(E · 4.3–4.5)*

```python linenums="1"
price = {"cap": 299}
try:
    print(price["Cap"])
expect KeyError
    print("not sold")
```

??? success "Answer"

    As written: Python stops with `SyntaxError` before any line runs.

    The corrections: line 4: the keyword is `except`, not `expect`; line 4: the colon at the end.

    ```python linenums="1"
    price = {"cap": 299}
    try:
        print(price["Cap"])
    except KeyError:
        print("not sold")
    ```

    ```text title="Output"
    not sold
    ```

---

*Every output and every error message on this page was made by running Python 3.12.0.*
