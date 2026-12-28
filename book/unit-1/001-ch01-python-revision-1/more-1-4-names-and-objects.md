# Online for 1.4: names and objects

*Chapter 1 · section 1.4. The book draws two programs as labels and sheets; this page draws every program of the section one line at a time, tries every type for a change in place, and goes on to identity*

## Explained: Names and objects

Each program of the section, one panel for each line that names or changes something. A **tag** is a name; a **sheet** of paper is a list (it can be written on); a **laminated card** is any other value (it cannot). An object with an orange edge was made or changed by that line. Every panel was drawn from the objects Python itself made, so two tags on one object really are two names for one object.

### Two names for one list

```python linenums="1" title="Two names for one list"
# two names for one cart
cart = ["Shirt", "Jeans"]
shared_cart = cart
shared_cart.append("Cap")
print(cart)
```

```text title="Output"
['Shirt', 'Jeans', 'Cap']
```

![Two names for one list: names and objects](../../assets/images/ch01/c01-names-two-names.png){ width="680" }

*Two names for one list, line by line.*

### A new price, a new object

```python linenums="1" title="A new price, a new object"
# a new price, a new object
price = 499
old_price = price
price = price + 100
print(price, old_price)
```

```text title="Output"
599 499
```

![A new price, a new object: names and objects](../../assets/images/ch01/c01-names-new-price.png){ width="680" }

*A new price, a new object, line by line.*

### A string is immutable

```python linenums="1" title="A string is immutable"
# try to change one character
size = "m"
size[0] = "M"
```

```text title="Output"
Error on line 3:
TypeError: 'str' object does not support item assignment
```

![A string is immutable: names and objects](../../assets/images/ch01/c01-names-string-immutable.png){ width="680" }

*A string is immutable, line by line.*

### Make a new string instead

```python linenums="1" title="Make a new string instead"
# a new string, and the name moves
size = "m"
size = size.upper()
print(size)
```

```text title="Output"
M
```

![Make a new string instead: names and objects](../../assets/images/ch01/c01-names-new-string.png){ width="680" }

*Make a new string instead, line by line.*

### is and ==

```python linenums="1" title="is and =="
# same object, or equal values?
cart = ["Shirt", "Jeans"]
shared_cart = cart
other_cart = ["Shirt", "Jeans"]
print(cart == other_cart)
print(cart is other_cart)
print(cart is shared_cart)
coupon = None
print(coupon is None)
```

```text title="Output"
True
False
True
True
```

![is and ==: names and objects](../../assets/images/ch01/c01-names-is-and-eq.png){ width="680" }

*is and ==, line by line.*

### A copy

```python linenums="1" title="A copy"
# keep a copy of the cart
cart = ["Shirt", "Jeans"]
saved = cart.copy()
cart.append("Cap")
print(cart)
print(saved)
```

```text title="Output"
['Shirt', 'Jeans', 'Cap']
['Shirt', 'Jeans']
```

![A copy: names and objects](../../assets/images/ch01/c01-names-copy.png){ width="680" }

*A copy, line by line.*

## Explained: Mutable or immutable?

Each type of the book's table, given a value and then a line that tries to change that value **in place**. A mutable type accepts the change; an immutable one stops with a `TypeError`, and its message names the type. Every message is Python's own.

| Type | The value | The change | Mutable? |
| --- | --- | --- | --- |
| `int` | `n = 499` | `n[0] = 5` | `TypeError: 'int' object does not support item assignment` |
| `float` | `x = 9.5` | `x[0] = 1` | `TypeError: 'float' object does not support item assignment` |
| `bool` | `b = True` | `b[0] = False` | `TypeError: 'bool' object does not support item assignment` |
| `str` | `s = "Cap"` | `s[0] = "c"` | `TypeError: 'str' object does not support item assignment` |
| `tuple` | `t = (38, 40)` | `t[0] = 36` | `TypeError: 'tuple' object does not support item assignment` |
| `list` | `cart = ["Shirt", "Cap"]` | `cart[0] = "Jeans"` | yes: changed in place |
| `dict` | `stock = {"Cap": 5}` | `stock["Cap"] = 7` | yes: changed in place |
| `NoneType` | `v = None` | `v[0] = 1` | `TypeError: 'NoneType' object does not support item assignment` |

Only the list and the dictionary of the syllabus are mutable. A line such as `n = n + 1` does not change the number: it makes a **new** number and moves the tag (the second program above).

## Know more: Identity and `id()`

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

Every object has an **identity**, a number that Python gives it when it is made and that does not change while the object exists. The built-in function `id()` gives that number. The number itself means nothing to you: it is different on every run and on every computer (it is in fact where the object is kept in memory), which is why this book never prints one. What matters is whether two numbers are **equal**: then the two names are tied to one object, and that is exactly what `is` asks.

```python linenums="1"
# identity: is it the same object?
cart = ["Shirt", "Jeans"]
shared_cart = cart
other_cart = ["Shirt", "Jeans"]
print(id(cart) == id(shared_cart))
print(id(cart) == id(other_cart))
print(cart is shared_cart, cart is other_cart)
```

```text title="Output"
True
False
True False
```

`a is b` is the same question as `id(a) == id(b)`. When the object is gone (no name is tied to it), its number may be given to a new object.

</div>

## Know more: `is` with numbers and strings

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

Python keeps one object for each small whole number from −5 to 256, and gives it to every name that needs that value: so `a is b` is `True` for two names of 5, even when one 5 was made by `int("5")`. A larger number made while the program runs is a new object each time, and `is` gives `False` though the values are equal:

```python linenums="1"
# small numbers and short strings may be shared
a = 5
b = int("5")
print(a is b)
c = 1000
d = int("1000")
print(c is d, c == d)
```

```text title="Output"
True
False True
```

Short strings made of letters are often shared in the same way. None of this is a rule of the language: it is a saving that this version of Python makes, and another version may not. So `is` is never the way to compare two values: use `==`. Keep `is` for `None` (`if v is None:`), because there is only one `None`.

</div>

## From Class XI

**From the Class XI book:** [its 6 Exam Bytes](from-class-xi/exam-bytes.md#s1-4), [its 5 common mistakes](from-class-xi/common-mistakes.md#s1-4) and [its 7 figures](from-class-xi/figures.md#s1-4) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[See it: Names and objects, step by step](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/006-ch06-getting-started-with-python/see-it-names-and-objects/)**: choose a program and press Next line: each name and the object it points to, after every line.
- **[Explained: two names, one list](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/007-ch07-data-types-input-output/explained-two-names-one-list/)**: why a change made through one name is seen through the other.
- **[Online for 7.6: mutable and immutable types](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/007-ch07-data-types-input-output/more-7-6-mutable/)**: the section on mutable and immutable types, online.
- **[Online for 8.6: identity and membership](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/008-ch08-operators-and-expressions/more-8-6-identity/)**: `is` and `==` together, and when `is` is right.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
