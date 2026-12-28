# Chapter 2: Python revision 2: Find and correct the errors (8)

*Chapter 2 · Questions (online). Two marks each. Rewrite the code correctly and underline each correction, as the papers ask. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** The program below has errors. Rewrite it correctly. *(M · 2.3)*

```python linenums="1"
cart = ["Tee", "Cap"]
cart.add("Bag")
print(cart)
```

??? success "Answer"

    ```python linenums="1"
    cart = ["Tee", "Cap"]
    cart.append("Bag")
    print(cart)
    ```

    ```text title="Output"
    ['Tee', 'Cap', 'Bag']
    ```

    **The corrections:** `append()`: a list has no method `add()` (`AttributeError`).


**Q2.** The program below has errors. Rewrite it correctly. *(M · 2.4)*

```python linenums="1"
sizes = ("S", "M", "L")
sizes[0] = "XS"
print(sizes)
```

??? success "Answer"

    ```python linenums="1"
    sizes = ["S", "M", "L"]
    sizes[0] = "XS"
    print(sizes)
    ```

    ```text title="Output"
    ['XS', 'M', 'L']
    ```

    **The corrections:** a list, in square brackets: an item of a tuple cannot be given a new value (`TypeError`).


**Q3.** The program below has errors. Rewrite it correctly. *(M · 2.5)*

```python linenums="1"
d = {"Tee": 499, "Cap": 299}
for k, v in d:
    print(k, v)
```

??? success "Answer"

    ```python linenums="1"
    d = {"Tee": 499, "Cap": 299}
    for k, v in d.items():
        print(k, v)
    ```

    ```text title="Output"
    Tee 499
    Cap 299
    ```

    **The corrections:** `d.items()`: a loop over `d` itself gives only the keys, and the key `"Tee"` cannot be unpacked into two names (`ValueError`).


**Q4.** The program below has errors. Rewrite it correctly. *(M · 2.2)*

```python linenums="1"
s = "summer"
s[0] = "S"
print(s)
```

??? success "Answer"

    ```python linenums="1"
    s = "summer"
    s = "S" + s[1:]
    print(s)
    ```

    ```text title="Output"
    Summer
    ```

    **The corrections:** a new string made and given the name `s`: a string cannot change (`TypeError`). (`s.capitalize()` works too.)


**Q5.** The program below has errors. Rewrite it correctly. *(M · 2.6)*

```python linenums="1"
import math
print(sqrt(25))
```

??? success "Answer"

    ```python linenums="1"
    import math
    print(math.sqrt(25))
    ```

    ```text title="Output"
    5.0
    ```

    **The corrections:** `math.sqrt`: after `import math` only the name `math` is known (`NameError`).


**Q6.** The program below has errors. Rewrite it correctly. *(M · 2.3)*

```python linenums="1"
L = [4, 7, 1]
L = L.sort()
print(L)
```

??? success "Answer"

    ```python linenums="1"
    L = [4, 7, 1]
    L.sort()
    print(L)
    ```

    ```text title="Output"
    [1, 4, 7]
    ```

    **The corrections:** `L.sort()` on its own: `sort()` gives back `None`, and `L = L.sort()` loses the list (a logical error: the program prints `None`).


**Q7.** The program below has errors. Rewrite it correctly. *(M · 2.5)*

```python linenums="1"
stock = {"S": 2}
stock["M"] += 1
print(stock)
```

??? success "Answer"

    ```python linenums="1"
    stock = {"S": 2}
    stock["M"] = stock.get("M", 0) + 1
    print(stock)
    ```

    ```text title="Output"
    {'S': 2, 'M': 1}
    ```

    **The corrections:** `get("M", 0)`: `stock["M"]` cannot be read before the key is there (`KeyError`).


**Q8.** The program below has errors. Rewrite it correctly. *(M · 2.2)*

```python linenums="1"
words = ["Tee" "Cap", "Bag"]
for w in words
    print(w.upper)
```

??? success "Answer"

    ```python linenums="1"
    words = ["Tee", "Cap", "Bag"]
    for w in words:
        print(w.upper())
    ```

    ```text title="Output"
    TEE
    CAP
    BAG
    ```

    **The corrections:** (1) the comma between `"Tee"` and `"Cap"` (without it the two strings are joined into one, `"TeeCap"`); (2) the colon after the `for` header; (3) the brackets of `upper()`, which call the method.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
