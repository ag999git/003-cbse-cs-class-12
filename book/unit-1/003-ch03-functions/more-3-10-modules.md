# Online for 3.10: modules of your own

*Chapter 3 · section 3.10. The book has `store.py` and `checkout.py`; this page runs them, shows `__name__` at work, and compares the ways of importing.*

## Explained: The store's module

![store.py and checkout.py in one folder](../../assets/images/ch03/c03-two-files-v11.png){ width="680" }

*In the book, section 3.10: each call `store.name()` in `checkout.py` runs that function of `store.py`; the program prints `Pay 769`.*

Save the two files in **one folder**. The first only defines; running it prints nothing.

```python linenums="1" title="store.py"
"""The store's checkout functions."""
def discount(amount, rate=10):
    return amount * rate // 100
def delivery(amount, free_above=999):
    if amount > free_above:
        return 0
    return 49
```

Running `store.py` itself: the screen stays empty, because a module of definitions only remembers them.

```python linenums="1" title="checkout.py"
# uses the functions of store.py
import store
amount = 800
saving = store.discount(amount)
pay = amount - saving
pay = pay + store.delivery(pay)
print("Pay", pay)
```

```text title="Output"
Pay 769
```

Running `checkout.py`: line 2 runs `store.py` once, and its two functions become `store.discount` and `store.delivery`. 800 − 80 = 720, which is ₹999 or less, so ₹49 is added: 769.

## Explained: `__name__`

Every file that Python runs has a name `__name__`. When the file is **run itself**, `__name__` is `"__main__"`; when it is **imported**, `__name__` is the module's own name, here `"store"`.

```python linenums="1" title="store.py, run itself"
"""The store's checkout functions, with their tests."""
def discount(amount, rate=10):
    return amount * rate // 100
print("store.py: __name__ is", __name__)
if __name__ == "__main__":
    # the tests: run only when store.py is run itself
    print(discount(1500) == 150)
    print(discount(1500, 20) == 300)
```

```text title="Output"
store.py: __name__ is __main__
True
True
```

```python linenums="1" title="checkout.py, which imports it"
import store
print("checkout:", store.discount(800))
```

```text title="Output"
store.py: __name__ is store
checkout: 80
```

Run itself, `store.py` runs its tests. Imported, it does not: the test of line 5 is false, so the tests stay out of the way of the program that uses the module. (A real module would not print its `__name__`; line 4 is here only to show it.)

## Explained: `import` or `from … import`?

Class XI, Chapter 16, gave four forms of `import`. With the store's module:

| The import | The call | Gives | Note |
| --- | --- | --- | --- |
| `import store` | `store.discount(800)` | `80` | the module's name and a dot, always |
| `import store as s` | `s.discount(800)` | `80` | a shorter name for the module |
| `from store import discount` | `discount(800)` | `80` | only the names listed come in, without the dot |
| `from store import *` | `discount(800), delivery(800)` | `80 49` | every name comes in; it may hide a name of your own |

After `import store`, the name `discount` alone is not known; only `store.discount` is:

```python linenums="1"
import store
print(discount(800))
```

```text title="Output"
Error on line 2:
NameError: name 'discount' is not defined
```

For your report file, `import store` is the clearest: every call says which file its function comes from.
## Explained: Flowcharts of this section's programs

The programs of this section that have an `if` or a loop, as flowcharts. Each box has a number; the arrows show the order in which Python runs the boxes, and the path of the example call is drawn in orange. Every chart was drawn by a program from the code itself, and checked: walking it box by box gives exactly what Python gives.

### delivery(amount, free_above=999) of store.py

![Flowchart of Section 3.10: delivery(amount, free_above=999) of store.py](../../assets/images/ch03/c03-flow-t310.png){ width="420" }

*Section 3.10: delivery(amount, free_above=999) of store.py: its flowchart.*

---

*Every output and every error message on this page was made by running Python 3.12.0.*
