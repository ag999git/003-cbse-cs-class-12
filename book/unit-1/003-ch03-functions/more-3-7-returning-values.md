# Online for 3.7: returning values

*Chapter 3 · section 3.7. The book has the round trip, `None`, several values and the early `return`; this page draws three more round trips, writes one function both ways, and runs every way to get `None` and every unpacking error.*

## Explained: The round trip

In each figure the call is boxed in orange. The value goes in, the body works, and the value that comes back **replaces the call** in the line. Only then does `=` store it.

![The round trip of discount(2000, 20)](../../assets/images/ch03/c03-trip-1.png){ width="680" }

*Two arguments go in; 400 comes back, and the line becomes `saving = 400`.*

![The round trip of delivery(800)](../../assets/images/ch03/c03-trip-2.png){ width="680" }

*One argument; `free_above` keeps its default. The `if` is false, so the last line returns 49.*

![A call inside a call](../../assets/images/ch03/c03-trip-3.png){ width="680" }

*The inner call runs first and is replaced by 1498; only then can the outer call run. The line becomes `bill = 1349`.*

## Explained: `return` and `print()`

![A function that prints and a function that returns, called with the same values](../../assets/images/ch03/c03-print-return-v11.png){ width="680" }

*In the book, section 3.7: the same call `(499, 2)`. `print()` sends 998 to the screen and `x` gets `None`; `return` sends 998 back to `x`, and nothing appears on the screen.*

Both functions work out price × quantity. Only one of them gives the answer back.

```python linenums="1"
# the same job, written two ways
def total_r(price, qty):
    return price * qty  # sends it back
def total_p(price, qty):
    print(price * qty)   # shows it, sends back None
a = total_r(499, 2)
b = total_p(499, 2)
print("a =", a, "| b =", b)
print(total_r(299, 1) + 1)
print(total_p(299, 1) + 1)
```

```text title="Output"
998
a = 998 | b = None
300
299
Error on line 10:
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

|  | `total_r()`: returns | `total_p()`: prints |
| --- | --- | --- |
| Lines 6 and 7: the call | nothing on the screen; `a` gets 998 | prints 998; `b` gets `None` |
| Line 8: the stored value | 998 | `None` |
| Lines 9 and 10: used in `+ 1` | 300 | prints 299, then `TypeError`: `None + 1` |

So `total_p()` is useless inside a calculation. The rule of the book: a function returns its answer, and only a function whose job is to show something prints. A question that says "displays" asks for `print()`; one that says "returns" asks for `return`.

## Explained: `None`

A call always gives something back. When there is nothing to give, it gives `None`. Five ways:

```python linenums="1"
def no_return():
    saving = 100        # no return at all
def bare_return():
    return              # return with no value
def only_if(n):
    if n > 0:
        return "positive"  # no return when n <= 0
print(no_return())
print(bare_return())
print(only_if(5), only_if(-5))
print(print("Hi"))
cart = ["Shirt"]
cart = cart.append("Cap")
print(cart)
```

```text title="Output"
None
None
positive None
Hi
None
None
```

| Line | Why `None` |
| :-: | --- |
| 8 | the body ends without a `return` |
| 9 | `return` with no value |
| 10 | for −5 the `if` is false, and the body ends without reaching a `return` |
| 11 | `print()` is a function too: it shows `Hi` and returns `None`, which the outer `print()` shows |
| 13, 14 | `append()` changes the list and returns `None`; `cart =` then throws the list away |

The last one is a favourite bug: `cart = cart.append("Cap")` loses the whole cart. Write `cart.append("Cap")` alone. The same is true of `sort()`: `prices.sort()` sorts in place and returns `None`, while `sorted(prices)` returns a new list.

## Explained: Returning several values

The function `bill()` of the book returns three values, `subtotal, saving, subtotal - saving`: one tuple. Everything that works on a tuple works on its result:

| Expression | Python gives |
| --- | --- |
| `bill(riya_cart)` | `(2297, 229, 2068)` |
| `type(bill(riya_cart))` | `<class 'tuple'>` |
| `bill(riya_cart)[0]` | `2297` |
| `bill(riya_cart)[-1]` | `2068` |
| `len(bill(riya_cart))` | `3` |

Unpacking needs as many names as there are items:

| Statement | Python gives |  |
| --- | --- | --- |
| `subtotal, saving, pay = bill(riya_cart)` | works | three names, three items |
| `subtotal, saving = bill(riya_cart)` | `ValueError: too many values to unpack (expected 2)` | two names for three items |
| `a, b, c, d = bill(riya_cart)` | `ValueError: not enough values to unpack (expected 4, got 3)` | four names for three items |
| `result = bill(riya_cart)` | works | one name: it gets the whole tuple |

A common 2-mark shape: return two results at once and unpack them at the call.

```python linenums="1"
# the lowest and the highest price
def cheapest_and_costliest(prices):
    return min(prices), max(prices)
low, high = cheapest_and_costliest([799, 299, 1299, 499])
print("From", low, "to", high)
```

```text title="Output"
From 299 to 1299
```

With square brackets, `return [low, high]` would return a **list** of two items; it can be unpacked in the same way. Without brackets, the commas make a tuple.

## Explained: An early `return`

![The price tags of first_costly(prices, 999)](../../assets/images/ch03/c03-price-tags-v11.png){ width="680" }

*In the book, section 3.7: the loop checks 299 and 499, returns 1299, and never looks at 1999.*

A `return` inside a loop ends the loop and the function together. That is exactly what a search needs: stop at the first match.

```python linenums="1"
# the position of the first item with this name, or -1
def position_of(items, wanted):
    for i in range(len(items)):
        if items[i] == wanted:
            return i  # found: stop at once
    return -1             # the loop ended: not there
cart = ["Shirt", "Cap", "Belt", "Cap"]
print(position_of(cart, "Cap"))
print(position_of(cart, "Socks"))
```

```text title="Output"
1
-1
```

`"Cap"` is at positions 1 and 3; the function stops at 1, the first. For `"Socks"` the loop runs to the end, and only then does line 6 return −1. The `return -1` must be **after** the loop. Put it inside, in an `else`, and the function gives up at the first item that does not match:

```python linenums="1"
# the same search, with the second return in the wrong place
def position_of(items, wanted):
    for i in range(len(items)):
        if items[i] == wanted:
            return i
        else:
            return -1  # stops at the first item that is not wanted
cart = ["Shirt", "Cap", "Belt", "Cap"]
print(position_of(cart, "Cap"))
print(position_of(cart, "Shirt"))
```

```text title="Output"
-1
0
```

The cap is in the cart, yet the answer is −1: the first item, `"Shirt"`, was not the cap, so the `else` returned at once, and the loop never reached position 1. This is the bug of question Q34 in the book. Rule: a "not found" `return` goes after the loop, never in an `else` inside it.

## Explained: The return statement, the 2-mark answer

**Question.** What does the `return` statement do in a function? Explain with the help of an example. [2] *(Based on: CBSE 2025)*

**Answer.** The `return` statement ends the function and sends a value back to the statement that called it; the call is then replaced by that value, which can be stored, printed or used in a calculation. A function without `return` gives `None`.

```python linenums="1"
def line_total(price, qty):
    return price * qty  # sends the product back
shirts = line_total(499, 2)  # the call is replaced by 998
print(shirts)
```

```text title="Output"
998
```

**How the marks are given.** 1 mark for the explanation and 1 mark for a correct example; a correct example that is fully explained earns both. Two points make the explanation complete: the value **goes back to the caller**, and the function **ends**. An example that only prints inside the function shows no `return` and earns nothing for the example.
## Explained: Flowcharts of this section's programs

The programs of this section that have an `if` or a loop, as flowcharts. Each box has a number; the arrows show the order in which Python runs the boxes, and the path of the example call is drawn in orange. Every chart was drawn by a program from the code itself, and checked: walking it box by box gives exactly what Python gives.

### first_costly(prices, limit)

![Flowchart of Section 3.7: first_costly(prices, limit)](../../assets/images/ch03/c03-flow-t37a.png){ width="420" }

*Section 3.7: first_costly(prices, limit): its flowchart.*

### bill(cart, rate=10)

![Flowchart of Section 3.7: bill(cart, rate=10)](../../assets/images/ch03/c03-flow-t37b.png){ width="420" }

*Section 3.7: bill(cart, rate=10): its flowchart.*

---

*Every output and every error message on this page was made by running Python 3.12.0.*
