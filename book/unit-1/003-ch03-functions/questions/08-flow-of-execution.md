# Chapter 3: Functions: Flow of execution (6)

*Chapter 3 · Questions (online). Two marks each. Write the line numbers in the order they run, then the output. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** Write the flow of execution and the output. *(E · 3.4)*

```python linenums="1"
def price_with_tax(p):
    return p + p * 12 // 100
print("Bill")
print(price_with_tax(500))
```

??? success "Answer"

    Flow of execution: **3, 4, 1, 2, 4**

    ```text title="Output"
    Bill
    560
    ```


**Q2.** Write the flow of execution and the output. *(M · 3.4)*

```python linenums="1"
def square(n):
    return n * n
def sum_squares(a, b):
    return square(a) + square(b)
print(sum_squares(2, 3))
```

??? success "Answer"

    Flow of execution: **5, 3, 4, 1, 2, 4, 1, 2, 4, 5**

    ```text title="Output"
    13
    ```


**Q3.** Write the flow of execution and the output. *(M · 3.4)*

```python linenums="1"
def show(msg):
    print(msg)
def twice(msg):
    show(msg)
    show(msg)
twice("Sale")
print("End")
```

??? success "Answer"

    Flow of execution: **6, 3, 4, 1, 2, 4, 5, 1, 2, 5, 6, 7**

    ```text title="Output"
    Sale
    Sale
    End
    ```


**Q4.** Write the flow of execution and the output. *(M · 3.4)*

```python linenums="1"
def is_free(amount):
    return amount > 999
for amt in [1200, 500]:
    print(is_free(amt))
```

??? success "Answer"

    Flow of execution: **3, 4, 1, 2, 4, 3, 4, 1, 2, 4, 3**

    ```text title="Output"
    True
    False
    ```


**Q5.** Write the flow of execution and the output. *(H · 3.4)*

```python linenums="1"
def half(n):
    return n // 2
def quarter(n):
    return half(half(n))
print(quarter(100))
```

??? success "Answer"

    Flow of execution: **5, 3, 4, 1, 2, 4, 1, 2, 4, 5**

    ```text title="Output"
    25
    ```


**Q6.** Write the flow of execution and the output. *(E · 3.4)*

```python linenums="1"
def label(p, cut=10):
    new = p - p * cut // 100
    return new
x = label(1000)
y = label(1000, 20)
print(x, y)
```

??? success "Answer"

    Flow of execution: **4, 1, 2, 3, 4, 5, 1, 2, 3, 5, 6**

    ```text title="Output"
    900 800
    ```

---

*Every output and every error message on this page was made by running Python 3.12.0.*
