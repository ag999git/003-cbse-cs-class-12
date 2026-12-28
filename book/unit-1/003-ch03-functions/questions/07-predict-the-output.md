# Chapter 3: Functions: Predict the output (16)

*Chapter 3 · Questions (online). One to three marks each. Write the output before you open the answer. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** What is the output? *(E · 3.6)*

```python linenums="1"
def greet(name, msg="Hi"):
    print(msg, name)
greet("Riya")
greet("Aman", "Hello")
```

??? success "Answer"

    ```text title="Output"
    Hi Riya
    Hello Aman
    ```


    *Why:* The first call uses the default message; the second replaces it.

**Q2.** What is the output? *(M · 3.7)*

```python linenums="1"
def f(x):
    return x * 2
def g(x):
    return f(x) + 1
print(g(5), f(g(1)))
```

??? success "Answer"

    ```text title="Output"
    11 6
    ```


    *Why:* `g(5)` is 10 + 1; `g(1)` is 3, and `f(3)` is 6.

**Q3.** What is the output? *(M · 3.9)*

```python linenums="1"
def change(n):
    n = n * 10
    return n
k = 4
change(k)
print(k)
k = change(k)
print(k)
```

??? success "Answer"

    ```text title="Output"
    4
    40
    ```


    *Why:* The first call's result is not kept; the second is stored in `k`.

**Q4.** What is the output? *(M · 3.9)*

```python linenums="1"
def add(item, cart):
    cart.append(item)
    return len(cart)
bag = ["Cap"]
print(add("Belt", bag), bag)
```

??? success "Answer"

    ```text title="Output"
    2 ['Cap', 'Belt']
    ```


    *Why:* `append()` changes the caller's list, and the function returns its new length.

**Q5.** What is the output? *(M · 3.8)*

```python linenums="1"
x = 10
def show():
    x = 20
    print(x, end="#")
show()
print(x)
```

??? success "Answer"

    ```text title="Output"
    20#10
    ```


    *Why:* The local `x` is printed first, with `#` instead of a new line; then the global `x`.

**Q6.** What is the output? *(E · 3.8)*

```python linenums="1"
total = 5
def add(n):
    global total
    total = total + n
add(3)
add(2)
print(total)
```

??? success "Answer"

    ```text title="Output"
    10
    ```


    *Why:* `global` lets both calls change the global `total`: 5 + 3 + 2.

**Q7.** What is the output? *(M · 3.6)*

```python linenums="1"
def calc(a, b=2, c=3):
    return a + b * c
print(calc(1), calc(1, 4), calc(1, c=1))
```

??? success "Answer"

    ```text title="Output"
    7 13 3
    ```


    *Why:* 1 + 2 × 3; 1 + 4 × 3; 1 + 2 × 1.

**Q8.** What is the output? *(E · 3.7)*

```python linenums="1"
def info():
    return "Shirt", 799
item = info()
print(item)
name, price = info()
print(name, price)
```

??? success "Answer"

    ```text title="Output"
    ('Shirt', 799)
    Shirt 799
    ```


    *Why:* One tuple, printed with brackets; then unpacked into two names.

**Q9.** What is the output? *(M · 3.7)*

```python linenums="1"
def check(p):
    if p > 500:
        return "costly"
print(check(799), check(299))
```

??? success "Answer"

    ```text title="Output"
    costly None
    ```


    *Why:* For 299 the `if` is false and the body ends with no `return`: `None`.

**Q10.** What is the output? *(M · 3.7)*

```python linenums="1"
def first_even(nums):
    for n in nums:
        if n % 2 == 0:
            return n
    return -1
print(first_even([3, 8, 4]), first_even([5, 7]))
```

??? success "Answer"

    ```text title="Output"
    8 -1
    ```


    *Why:* The loop stops at the first even number, 8; with no even number the loop ends and −1 is returned.

**Q11.** What is the output? *(M · 3.9)*

```python linenums="1"
def double_all(L):
    for i in range(len(L)):
        L[i] = L[i] * 2
sizes = [1, 2, 3]
double_all(sizes)
print(sizes)
```

??? success "Answer"

    ```text title="Output"
    [2, 4, 6]
    ```


    *Why:* Each item is changed in place through `L[i] =`, so the caller sees all three.

**Q12.** What is the output? *(M · 3.9)*

```python linenums="1"
def reset(L):
    L = [0, 0]
    print(L, end=" ")
marks = [5, 9]
reset(marks)
print(marks)
```

??? success "Answer"

    ```text title="Output"
    [0, 0] [5, 9]
    ```


    *Why:* The assignment gives `L` a new list; `marks` is not changed.

**Q13.** What is the output? *(H · 3.9)*

```python linenums="1"
def update(d, k):
    d[k] = d.get(k, 0) + 1
stock = {}
for item in ["Cap", "Belt", "Cap"]:
    update(stock, item)
print(stock)
```

??? success "Answer"

    ```text title="Output"
    {'Cap': 2, 'Belt': 1}
    ```


    *Why:* The dictionary is changed in place at each call; the cap is counted twice.

**Q14.** What is the output? *(H · 3.8)*

```python linenums="1"
a = 1
def outer():
    a = 2
    def inner():
        return a * 10
    return inner()
print(outer(), a)
```

??? success "Answer"

    ```text title="Output"
    20 1
    ```


    *Why:* `inner()` has no `a`, so it finds the `a` of `outer()`, 2 (LEGB). The global `a` is still 1.

**Q15.** What is the output? *(M · 3.11)*

```python linenums="1"
def tag(item, price):
    print(item, price, sep=":", end="|")
tag("Cap", 299)
tag("Belt", 499)
print()
print("End")
```

??? success "Answer"

    ```text title="Output"
    Cap:299|Belt:499|
    End
    ```


    *Why:* `sep=":"` puts a colon between the two values, and `end="|"` a bar instead of the new line, so both calls print on one line; the empty `print()` ends that line.

**Q16.** What is the output? *(M · 3.6 · Based on: CBSE sample paper 2023–24)*

```python linenums="1"
def share(P, Q=10):
    P = P / Q
    Q = P % Q
    return P
A = 300
B = 30
A = share(A, B)
print(A, B, sep="$")
B = share(B)
print(A, B, sep="$", end="###")
```

??? success "Answer"

    ```text title="Output"
    10.0$30
    10.0$3.0###
    ```


    *Why:* The first call divides 300 by the 30 passed for `Q`: 10.0, a `float` because `/` always gives one. `B` is not changed by the call: the `Q = P % Q` inside changes only the local `Q`. The second call passes only `P`, so `Q` takes its default 10: 30 / 10 is 3.0. The last `print()` ends with `###` instead of a new line.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
