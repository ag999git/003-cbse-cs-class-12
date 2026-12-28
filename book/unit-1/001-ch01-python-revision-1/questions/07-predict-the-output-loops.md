# Chapter 1: Python revision 1: Predict the output: a loop (12)

*Chapter 1 · Questions (online). Two or three marks each. Trace the loop in a table, as the book does, then write the output. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** Predict the output. *(E · 1.9)*

```python linenums="1"
for k in range(2, 12, 3):
    print(k, end="-")
```

??? success "Answer"

    ```text title="Output"
    2-5-8-11-
    ```


**Q2.** Predict the output. *(E · 1.9)*

```python linenums="1"
s = 0
for k in range(1, 6):
    if k % 2 == 0:
        continue
    s += k
print(s)
```

??? success "Answer"

    ```text title="Output"
    9
    ```


**Q3.** Predict the output. *(E · 1.9)*

```python linenums="1"
n = 1
while n < 50:
    n *= 3
print(n)
```

??? success "Answer"

    ```text title="Output"
    81
    ```


**Q4.** Predict the output. *(M · 1.9)*

```python linenums="1"
for ch in "SHIRT":
    if ch == "R":
        break
    print(ch, end="")
```

??? success "Answer"

    ```text title="Output"
    SHI
    ```


**Q5.** Predict the output. *(M · 1.9)*

```python linenums="1"
x = 10
while x > 0:
    x -= 4
    print(x, end=" ")
```

??? success "Answer"

    ```text title="Output"
    6 2 -2
    ```


**Q6.** Predict the output. *(H · 1.9)*

```python linenums="1"
for i in range(1, 4):
    for j in range(i, 4):
        print(j, end="")
    print()
```

??? success "Answer"

    ```text title="Output"
    123
    23
    3
    ```


**Q7.** Predict the output. *(M · 1.8)*

```python linenums="1"
total = 0
for p in [120, 450, 99, 800]:
    if p > 100:
        total += p
    else:
        total -= p
print(total)
```

??? success "Answer"

    ```text title="Output"
    1271
    ```


**Q8.** Predict the output. *(H · 1.9)*

```python linenums="1"
n, c = 7, 0
while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    c += 1
print(c)
```

??? success "Answer"

    ```text title="Output"
    16
    ```


**Q9.** Predict the output. *(M · 1.6)*

```python linenums="1"
a, b = 3, 8
a, b = b, a + b
print(a, b)
a = a + b
b = a - b
print(a, b)
```

??? success "Answer"

    ```text title="Output"
    8 11
    19 8
    ```


**Q10.** Predict the output. *(M · 1.5)*

```python linenums="1"
for v in [0, 3, "", "A", [], [0]]:
    if v:
        print(v, end=" ")
```

??? success "Answer"

    ```text title="Output"
    3 A [0]
    ```


**Q11.** Predict the output. *(M · 1.9)*

```python linenums="1"
n = 5
fact = 1
while n > 1:
    fact *= n
    n -= 2
print(fact)
```

??? success "Answer"

    ```text title="Output"
    15
    ```


**Q12.** Predict the output. *(M · 1.9)*

```python linenums="1"
word = ""
for k in range(3):
    word = str(k) + word
print(word)
```

??? success "Answer"

    ```text title="Output"
    210
    ```

---

*Every output and every error message on this page was made by running Python 3.12.0.*
