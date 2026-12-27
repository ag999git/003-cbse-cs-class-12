# Chapter 3: Functions: Find and correct the errors (8)

*Chapter 3 · Questions (online). Two marks each, ½ for each correction. Write the corrected code and underline each change. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** The code below has errors. Rewrite it correctly. *(E · 3.3–3.8)*

```python linenums="1"
def area(l, b)
    return l * b
print(area(4, 5))
```

??? success "Answer"

    As written: Python stops: `SyntaxError: expected ':'`.

    The corrections: line 1: the colon at the end of the header.

    ```python linenums="1"
    def area(l, b):
        return l * b
    print(area(4, 5))
    ```

    ```text title="Output"
    20
    ```


**Q2.** The code below has errors. Rewrite it correctly. *(M · 3.3–3.8)*

```python linenums="1"
def total(L):
    s = 0
    for x in L:
        s =+ x
    return s
print(total([2, 3, 4]))
```

??? success "Answer"

    As written: It runs, but prints `4` instead of `9`.

    The corrections: line 4: `=+` makes `s` equal to `+x`; adding is `+=`.

    ```python linenums="1"
    def total(L):
        s = 0
        for x in L:
            s += x
        return s
    print(total([2, 3, 4]))
    ```

    ```text title="Output"
    9
    ```


**Q3.** The code below has errors. Rewrite it correctly. *(E · 3.3–3.8)*

```python linenums="1"
Def discount(amount, rate=10):
    return amount * rate // 100
print(discount(1500))
```

??? success "Answer"

    As written: Python stops: `SyntaxError: invalid syntax`.

    The corrections: line 1: the keyword is `def`, in small letters.

    ```python linenums="1"
    def discount(amount, rate=10):
        return amount * rate // 100
    print(discount(1500))
    ```

    ```text title="Output"
    150
    ```


**Q4.** The code below has errors. Rewrite it correctly. *(M · 3.3–3.8)*

```python linenums="1"
def bill(rate=10, amount):
    return amount - amount * rate // 100
print(bill(2000))
```

??? success "Answer"

    As written: Python stops: `SyntaxError: parameter without a default follows parameter with a default`.

    The corrections: line 1: the default parameter must come after the positional one.

    ```python linenums="1"
    def bill(amount, rate=10):
        return amount - amount * rate // 100
    print(bill(2000))
    ```

    ```text title="Output"
    1800
    ```


**Q5.** The code below has errors. Rewrite it correctly. *(M · 3.3–3.8)*

```python linenums="1"
count = 0
def add_sale():
    count = count + 1
add_sale()
print(count)
```

??? success "Answer"

    As written: Python stops: `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value`.

    The corrections: add `global count` as the first line of the body.

    ```python linenums="1"
    count = 0
    def add_sale():
        global count
        count = count + 1
    add_sale()
    print(count)
    ```

    ```text title="Output"
    1
    ```


**Q6.** The code below has errors. Rewrite it correctly. *(H · 3.3–3.8)*

```python linenums="1"
def evens(L):
    result = []
    for x in L:
        if x % 2 = 0:
            result.append(x)
        return result
print(evens([1, 2, 3, 4]))
```

??? success "Answer"

    As written: Python stops: `SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?`.

    The corrections: line 4: comparison is `==`, not `=`; line 6: `return` belongs after the loop, not inside it.

    ```python linenums="1"
    def evens(L):
        result = []
        for x in L:
            if x % 2 == 0:
                result.append(x)
        return result
    print(evens([1, 2, 3, 4]))
    ```

    ```text title="Output"
    [2, 4]
    ```


**Q7.** The code below has errors. Rewrite it correctly. *(E · 3.3–3.8)*

```python linenums="1"
def show(name):
    print("Hello", name)
show()
```

??? success "Answer"

    As written: Python stops: `TypeError: show() missing 1 required positional argument: 'name'`.

    The corrections: line 3: the call must give the argument for `name`.

    ```python linenums="1"
    def show(name):
        print("Hello", name)
    show("Riya")
    ```

    ```text title="Output"
    Hello Riya
    ```


**Q8.** The code below has errors. Rewrite it correctly. *(E · 3.3–3.8)*

```python linenums="1"
def avg(L):
    s = sum(L)
    return s / len[L]
print(avg([3, 4, 5]))
```

??? success "Answer"

    As written: Python stops: `TypeError: 'builtin_function_or_method' object is not subscriptable`.

    The corrections: line 3: a function is called with round brackets: `len(L)`.

    ```python linenums="1"
    def avg(L):
        s = sum(L)
        return s / len(L)
    print(avg([3, 4, 5]))
    ```

    ```text title="Output"
    4.0
    ```

---

*Every output and every error message on this page was made by running Python 3.12.0.*
