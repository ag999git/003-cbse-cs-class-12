# Online for 3.3: creating and calling a function

*Chapter 3 · section 3.3. The book has the parts of a definition, docstrings, and the rule "define before you call"; this page shows the headers that fail and why, `help()` at work, a body that calls a later function, and the names a function may have.*

## Explained: The parts of a definition

![The parts of a function definition](../../assets/images/ch03/print-c03-anatomy-v5.png){ width="680" }

*The figure of the book: the header with its five parts, and the indented body.*

A header has five parts, and each one can be missed. These are the faults that "correct the code" questions put into headers, each run by Python. All of them are found **before** the program runs: not even a line above the fault is run.

| The header | The fault | What Python says |
| --- | --- | --- |
| `def bill(cart)` | no colon | `SyntaxError: expected ':'` |
| `def bill:` | no brackets | `SyntaxError: expected '('` |
| `bill(cart):` | no `def` | `SyntaxError: invalid syntax` |
| `Def bill(cart):` | `Def` with a capital: not the keyword | `SyntaxError: invalid syntax` |
| `def bill(cart):`<br>`return len(cart)` | the body is not indented | `IndentationError: expected an indented block after function definition on line 1` |
| `def bill("cart"):` | a value, not a name, in the header | `SyntaxError: invalid syntax` |
| `def bill(cart, cart):` | the same parameter twice | `SyntaxError: duplicate argument 'cart' in function definition` |
| `def bill(cart);` | a semicolon instead of the colon | `SyntaxError: expected ':'` |

Notice that `def bill(cart)` and `def bill(cart);` give the same message: Python says what it expected, a colon, not what was written instead. And a capital `D` gives only "invalid syntax": Python does not know that `Def` was meant to be `def`. In an answer, write the corrected line in full, and underline what you changed.

## Explained: Docstrings and `help()`

A docstring may run over several lines. Its first line says what the function does; after a blank line come the details. `help()` prints the header, then the whole docstring:

```python linenums="1"
def discount(amount, rate=10):
    """Return the saving on amount, in whole rupees.

    rate is the discount in per cent; 10 unless a coupon gives more.
    """
    return amount * rate // 100
help(discount)
```

```text title="Output"
Help on function discount in module __main__:

discount(amount, rate=10)
    Return the saving on amount, in whole rupees.

    rate is the discount in per cent; 10 unless a coupon gives more.
```

A **comment** is not a docstring. Python throws comments away, so `help()` has nothing to show:

```python linenums="1"
def discount(amount, rate=10):
    # Return the saving on amount: a comment, not a docstring
    return amount * rate // 100
help(discount)
```

```text title="Output"
Help on function discount in module __main__:

discount(amount, rate=10)
```

And a docstring must be the **first** line of the body. A string written further down is only a string that does nothing:

```python linenums="1"
def discount(amount, rate=10):
    saving = amount * rate // 100
    """Return the saving on amount."""
    return saving
help(discount)
```

```text title="Output"
Help on function discount in module __main__:

discount(amount, rate=10)
```

## Explained: Define before you call

The rule of the book, run: the call in line 1 comes before the `def` in line 2.

```python linenums="1"
print(line_total(499, 2))
def line_total(price, qty):
    return price * qty
```

```text title="Output"
Error on line 1:
NameError: name 'line_total' is not defined
```

**A body may call a function that is defined below it.** Here `to_pay()` uses `discount()`, which is defined after it. This works, because line 3 runs only when line 6 calls `to_pay()`, and by then Python has read both definitions:

```python linenums="1"
# a body may call a function defined below it
def to_pay(amount):
    return amount - discount(amount)
def discount(amount):
    return amount * 10 // 100
print(to_pay(1500))
```

```text title="Output"
1350
```

Move the call above the second definition, and the same body fails. Python reports the error **in line 3**, inside `to_pay()`, because that is where the name `discount` was needed; but the cause is line 4, which called `to_pay()` before line 5 had defined `discount()`:

```python linenums="1"
# the call comes before discount() is defined
def to_pay(amount):
    return amount - discount(amount)
print(to_pay(1500))
def discount(amount):
    return amount * 10 // 100
```

```text title="Output"
Error on line 3:
NameError: name 'discount' is not defined
```

So the rule is about **time**, not about the order on the page: a function must be defined before the moment it is called. The simplest way to keep the rule: all the definitions first, then the main program.

## Explained: A function's name

A function's name follows the rules of every name in Python (Class XI, Chapter 6). Each name below was tried by Python in the header `def name():`.

| Name | Result | What Python says |
| --- | --- | --- |
| `line_total` | allowed | — |
| `bill2` | allowed | — |
| `_total` | allowed | — |
| `showBill` | allowed | — |
| `2bill` | not allowed | `SyntaxError: invalid decimal literal` |
| `line-total` | not allowed | `SyntaxError: expected '('` |
| `line total` | not allowed | `SyntaxError: expected '('` |
| `def` | not allowed | `SyntaxError: invalid syntax` |
| `class` | not allowed | `SyntaxError: invalid syntax` |
| `total$` | not allowed | `SyntaxError: expected '('` |

A name may even be the name of a built-in function, but then the built-in is hidden. After line 3 below, `len` means the new function, and the real `len()` cannot be reached any more in this program:

```python linenums="1"
# a function that takes the name of a built-in
print(len("Cap"))
def len(x):
    return 0
print(len("Cap"))
```

```text title="Output"
3
0
```

So never name your function `len`, `max`, `sum`, `list` or `print`. Name it by its job: `count_vowels`, `show_bill`.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
