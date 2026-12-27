# Online for 3.1 and 3.2: why functions, and their types

*Chapter 3 · sections 3.1 and 3.2. The book shows two bills with and without functions, and the three types of function; this page runs both programs for five customers, prints the list of built-in functions, and cuts the store's app into its functions.*

## Explained: The checkout, with and without functions

The book wrote two bills. Here are five, for Riya, Aman, Sana, Kabir and Zoya, written both ways. This time the long program remembers the delivery charge for every customer, so the two programs print the same five bills.

```python linenums="1" title="Without functions"
# five bills, written out line by line
total1 = 499 * 2 + 1299 * 1
saving1 = total1 * 10 // 100
pay1 = total1 - saving1
if pay1 <= 999:
    pay1 = pay1 + 49
print("Riya pays", pay1)
total2 = 299 * 1
saving2 = total2 * 10 // 100
pay2 = total2 - saving2
if pay2 <= 999:
    pay2 = pay2 + 49
print("Aman pays", pay2)
total3 = 799 * 1
saving3 = total3 * 10 // 100
pay3 = total3 - saving3
if pay3 <= 999:
    pay3 = pay3 + 49
print("Sana pays", pay3)
total4 = 1499 * 1 + 149 * 2
saving4 = total4 * 10 // 100
pay4 = total4 - saving4
if pay4 <= 999:
    pay4 = pay4 + 49
print("Kabir pays", pay4)
total5 = 999 * 1
saving5 = total5 * 10 // 100
pay5 = total5 - saving5
if pay5 <= 999:
    pay5 = pay5 + 49
print("Zoya pays", pay5)
```

```text title="Output"
Riya pays 2068
Aman pays 319
Sana pays 769
Kabir pays 1618
Zoya pays 949
```

```python linenums="1" title="With functions"
# the same five bills, with functions
def discount(amount):
    return amount * 10 // 100
def delivery(amount):
    if amount <= 999:
        return 49
    return 0
def to_pay(amount):
    pay = amount - discount(amount)
    return pay + delivery(pay)
print("Riya pays", to_pay(499 * 2 + 1299))
print("Aman pays", to_pay(299))
print("Sana pays", to_pay(799))
print("Kabir pays", to_pay(1499 + 149 * 2))
print("Zoya pays", to_pay(999))
```

```text title="Output"
Riya pays 2068
Aman pays 319
Sana pays 769
Kabir pays 1618
Zoya pays 949
```

|  | Without functions | With functions |
| --- | :-: | :-: |
| Lines | 31 | 15 |
| A sixth customer costs | 6 more lines | 1 more line |
| Places to change for a 15% discount | 5 | 1 |

Look at Zoya. Her jeans cost ₹999; after the 10% discount she owes ₹900, which is ₹999 or less, so ₹49 is added: ₹949. In the long program that rule is written five times, and every copy had to be right. In the short one it is written once, in `delivery()`, and every call uses it. This is the whole case for functions in one example: **write once, call often, change in one place.**

## Explained: How many built-in functions?

Python can list its own built-in functions. The module `builtins` holds them, and `dir()` gives their names. The program keeps the names in small letters (the names with capitals are mostly the error types of Chapter 4) and prints them eight to a line:

```python linenums="1"
# the names of the built-in functions
import builtins
names = [n for n in dir(builtins) if n.islower() and not n.startswith("_")]
print(len(names), "names")
for start in range(0, len(names), 8):
    print(", ".join(names[start:start + 8]))
```

```text title="Output"
75 names
abs, aiter, all, anext, any, ascii, bin, bool
breakpoint, bytearray, bytes, callable, chr, classmethod, compile, complex
copyright, credits, delattr, dict, dir, divmod, enumerate, eval
exec, exit, filter, float, format, frozenset, getattr, globals
hasattr, hash, help, hex, id, input, int, isinstance
issubclass, iter, len, license, list, locals, map, max
memoryview, min, next, object, oct, open, ord, pow
print, property, quit, range, repr, reversed, round, set
setattr, slice, sorted, staticmethod, str, sum, super, tuple
type, vars, zip
```

Python 3.12 prints 75 names. Six of them, `copyright`, `credits`, `exit`, `help`, `license`, `quit`, are added when Python starts for you to type in, in IDLE or a terminal; a program can use the rest anywhere. Some, such as `int`, `str`, `list` and `range`, are really types, but they are called like functions and the syllabus counts them as built-in functions. You need only a few of them for the examination: those of Class XI and this book.

| Built-in function | Gives |
| --- | --- |
| `print("Hi")` | shows `Hi`, gives back `None` |
| `len("Jeans")` | `5` |
| `int("42")` | `42` |
| `float("2.5")` | `2.5` |
| `str(499)` | `'499'` |
| `type(499)` | `<class 'int'>` |
| `max(299, 1299)` | `1299` |
| `min([799, 299, 1299])` | `299` |
| `sum([499, 1299])` | `1798` |
| `round(4.25)` | `4` |
| `abs(-5)` | `5` |
| `sorted([799, 299, 1299])` | `[299, 799, 1299]` |
| `list(range(3))` | `[0, 1, 2]` |
| `divmod(27, 6)` | `(4, 3)` |

## Explained: Modular programming

**Modular programming** means building a program out of small parts, each with one job. Here is the store's checkout app cut into five functions. Each has a docstring that says its one job, and the main program is only three lines: a comment and two calls.

```python linenums="1"
# the checkout app, cut into its functions
def line_total(price, qty):
    """Price times quantity."""
    return price * qty
def cart_total(cart):
    """The sum of the line totals of a cart of (price, quantity) tuples."""
    total = 0
    for price, qty in cart:
        total = total + line_total(price, qty)
    return total
def discount(amount, rate=10):
    """The saving, in whole rupees."""
    return amount * rate // 100
def delivery(amount):
    """49 up to 999 rupees, free above."""
    if amount <= 999:
        return 49
    return 0
def show_bill(name, cart):
    """Print the bill of one customer."""
    subtotal = cart_total(cart)
    pay = subtotal - discount(subtotal)
    pay = pay + delivery(pay)
    print(name, "| subtotal", subtotal, "| pays", pay)
# the main program: three lines
show_bill("Riya", [(499, 2), (1299, 1)])
show_bill("Aman", [(299, 1)])
```

```text title="Output"
Riya | subtotal 2297 | pays 2068
Aman | subtotal 299 | pays 319
```

| Function | Its one job | Called by |
| --- | --- | --- |
| `line_total()` | price × quantity | `cart_total()` |
| `cart_total()` | add up the line totals of a cart | `show_bill()` |
| `discount()` | the saving, 10% unless a rate is given | `show_bill()` |
| `delivery()` | ₹49 up to ₹999, free above | `show_bill()` |
| `show_bill()` | print one customer's bill | the main program |

Aman's cap costs ₹299; the discount is ₹29, so he owes ₹270, and with the delivery charge ₹319. Each part can be **tested on its own** before the parts are joined, with numbers whose answer you already know. If every line below prints `True`, each function does its job:

```python linenums="1"
# testing each function on its own, with answers known in advance
def line_total(price, qty):
    """Price times quantity."""
    return price * qty
def cart_total(cart):
    """The sum of the line totals of a cart of (price, quantity) tuples."""
    total = 0
    for price, qty in cart:
        total = total + line_total(price, qty)
    return total
def discount(amount, rate=10):
    """The saving, in whole rupees."""
    return amount * rate // 100
def delivery(amount):
    """49 up to 999 rupees, free above."""
    if amount <= 999:
        return 49
    return 0
def show_bill(name, cart):
    """Print the bill of one customer."""
    subtotal = cart_total(cart)
    pay = subtotal - discount(subtotal)
    pay = pay + delivery(pay)
    print(name, "| subtotal", subtotal, "| pays", pay)
print(line_total(499, 2) == 998)
print(cart_total([(100, 2), (50, 1)]) == 250)
print(discount(1500) == 150, discount(1500, 20) == 300)
print(delivery(999) == 49, delivery(1000) == 0)
```

```text title="Output"
True
True
True True
True True
```

This is how your report-file programs and your project should be built: a few small functions, each tested, and a short main program that calls them.
## Explained: Flowcharts of this section's programs

The programs of this section that have an `if` or a loop, as flowcharts. Each box has a number; the arrows show the order in which Python runs the boxes, and the path of the example call is drawn in orange. Every chart was drawn by a program from the code itself, and checked: walking it box by box gives exactly what Python gives.

### two bills without functions

![Flowchart of Section 3.1: two bills without functions](../../assets/images/ch03/c03-flow-t31a.png){ width="420" }

*Section 3.1: two bills without functions: its flowchart.*

### delivery(amount)

![Flowchart of Section 3.1: delivery(amount)](../../assets/images/ch03/c03-flow-t31b.png){ width="420" }

*Section 3.1: delivery(amount): its flowchart.*

---

*Every output and every error message on this page was made by running Python 3.12.0.*
