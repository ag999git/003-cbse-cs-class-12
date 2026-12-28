# Chapter 1: Python revision 1: Find and correct the errors (10)

*Chapter 1 · Questions (online). Two marks each. Rewrite the code correctly and underline each correction, as the papers ask. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
n = int(input("n: ")
if n % 2 = 0
    print("even")
else:
    print("odd")
```

??? success "Answer"

    ```python linenums="1"
    n = int(input("n: "))
    if n % 2 == 0:
        print("even")
    else:
        print("odd")
    ```

    ```text title="Output"
    n: 8
    even
    ```

    **The corrections:** (1) the bracket of `int(` closed; (2) `==` to compare; (3) the colon after the condition.


**Q2.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
total = 0
for p in [499, 250, 120]
total = total + p
print("Total" total)
```

??? success "Answer"

    ```python linenums="1"
    total = 0
    for p in [499, 250, 120]:
        total = total + p
    print("Total", total)
    ```

    ```text title="Output"
    Total 869
    ```

    **The corrections:** (1) the colon after the `for` header; (2) the body indented; (3) a comma between the items of `print()`.


**Q3.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
Mark = 85
If Mark >= 90:
    print("A")
Elif Mark >= 75:
    print("B")
```

??? success "Answer"

    ```python linenums="1"
    Mark = 85
    if Mark >= 90:
        print("A")
    elif Mark >= 75:
        print("B")
    ```

    ```text title="Output"
    B
    ```

    **The corrections:** `if` and `elif` in small letters: keywords are case-sensitive. (`Mark` with a capital is a valid name.)


**Q4.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
qty = input("Qty: ")
print("Pay", qty * 499)
```

??? success "Answer"

    ```python linenums="1"
    qty = int(input("Qty: "))
    print("Pay", qty * 499)
    ```

    ```text title="Output"
    Qty: 2
    Pay 998
    ```

    **The corrections:** `int()` around `input()`: without it, `qty * 499` repeats the string 499 times (a logical error).


**Q5.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
i = 1
while i <= 5:
    print(i)
```

??? success "Answer"

    ```python linenums="1"
    i = 1
    while i <= 5:
        print(i)
        i += 1
    ```

    ```text title="Output"
    1
    2
    3
    4
    5
    ```

    **The corrections:** the update `i += 1` inside the body: without it, `i` stays 1 and the loop never ends.


**Q6.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
for k in range(10, 0):
    print(k, end=" ")
```

??? success "Answer"

    ```python linenums="1"
    for k in range(10, 0, -1):
        print(k, end=" ")
    ```

    ```text title="Output"
    10 9 8 7 6 5 4 3 2 1
    ```

    **The corrections:** a step of −1: with the step 1, `range(10, 0)` has no values, so nothing is printed (a logical error).


**Q7.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
price = 499
print("Price: " + price)
```

??? success "Answer"

    ```python linenums="1"
    price = 499
    print("Price: " + str(price))
    ```

    ```text title="Output"
    Price: 499
    ```

    **The corrections:** `str(price)`: a string and an `int` cannot be joined by `+` (`TypeError`).


**Q8.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
a = 5
b = 2
if a > b:
print("a is bigger")
```

??? success "Answer"

    ```python linenums="1"
    a = 5
    b = 2
    if a > b:
        print("a is bigger")
    ```

    ```text title="Output"
    a is bigger
    ```

    **The corrections:** the body of the `if` indented.


**Q9.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
cart = ("Shirt", "Cap")
cart[1] = "Belt"
print(cart)
```

??? success "Answer"

    ```python linenums="1"
    cart = ["Shirt", "Cap"]
    cart[1] = "Belt"
    print(cart)
    ```

    ```text title="Output"
    ['Shirt', 'Belt']
    ```

    **The corrections:** a list, in square brackets: a tuple cannot be changed in place (`TypeError`).


**Q10.** The program below has errors. Rewrite it correctly. *(E · 1.10)*

```python linenums="1"
s = 0
for n in range(1, 11):
    if n % 2 == 0:
        s = n
print("Sum of evens", s)
```

??? success "Answer"

    ```python linenums="1"
    s = 0
    for n in range(1, 11):
        if n % 2 == 0:
            s += n
    print("Sum of evens", s)
    ```

    ```text title="Output"
    Sum of evens 30
    ```

    **The corrections:** `s += n` to add: `s = n` keeps only the last even number (a logical error).

---

*Every output and every error message on this page was made by running Python 3.12.0.*
