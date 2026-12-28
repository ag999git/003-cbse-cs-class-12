# Chapter 1: Python revision 1: how much do you remember?

*Chapter 1 · Practise and revise. Thirty lines in the form of the eight of section 1.1. Write down what each prints, then open the answer. Each answer names the section to read again if you missed it.*

Score yourself at the end: 26 or more right, go straight to the papers' questions; 18 to 25, read the sections of the ones you missed; fewer, read the chapter again, slowly, with its figures.

**1.**

```python
print("Ab" * 3)
```

??? success "Answer"

    ```text title="Output"
    AbAbAb
    ```

    If you missed it, read section 1.5.

**2.**

```python
print(9 / 3)
```

??? success "Answer"

    ```text title="Output"
    3.0
    ```

    If you missed it, read section 1.6.

**3.**

```python
print(-9 // 2)
```

??? success "Answer"

    ```text title="Output"
    -5
    ```

    If you missed it, read section 1.6.

**4.**

```python
print(-9 % 2)
```

??? success "Answer"

    ```text title="Output"
    1
    ```

    If you missed it, read section 1.6.

**5.**

```python
print(3 ** 2 ** 2)
```

??? success "Answer"

    ```text title="Output"
    81
    ```

    If you missed it, read section 1.7.

**6.**

```python
print(-4 ** 2)
```

??? success "Answer"

    ```text title="Output"
    -16
    ```

    If you missed it, read section 1.7.

**7.**

```python
print(0 or "x")
```

??? success "Answer"

    ```text title="Output"
    x
    ```

    If you missed it, read section 1.6.

**8.**

```python
print(4 and 0)
```

??? success "Answer"

    ```text title="Output"
    0
    ```

    If you missed it, read section 1.6.

**9.**

```python
print(bool("0"))
```

??? success "Answer"

    ```text title="Output"
    True
    ```

    If you missed it, read section 1.5.

**10.**

```python
print(bool([]))
```

??? success "Answer"

    ```text title="Output"
    False
    ```

    If you missed it, read section 1.5.

**11.**

```python
print(int(-3.9))
```

??? success "Answer"

    ```text title="Output"
    -3
    ```

    If you missed it, read section 1.5.

**12.**

```python
print(int("7") + 1)
```

??? success "Answer"

    ```text title="Output"
    8
    ```

    If you missed it, read section 1.5.

**13.**

```python
print(type(5 > 2))
```

??? success "Answer"

    ```text title="Output"
    <class 'bool'>
    ```

    If you missed it, read section 1.5.

**14.**

```python
print(list(range(5, 0, -2)))
```

??? success "Answer"

    ```text title="Output"
    [5, 3, 1]
    ```

    If you missed it, read section 1.9.

**15.**

```python
print(list(range(3, 3)))
```

??? success "Answer"

    ```text title="Output"
    []
    ```

    If you missed it, read section 1.9.

**16.**

```python
print(len(range(0, 20, 5)))
```

??? success "Answer"

    ```text title="Output"
    4
    ```

    If you missed it, read section 1.9.

**17.**

```python
print(1, 2, sep="")
```

??? success "Answer"

    ```text title="Output"
    12
    ```

    If you missed it, read section 1.3.

**18.**

```python
print("A", end="")
print("B")
```

??? success "Answer"

    ```text title="Output"
    AB
    ```

    If you missed it, read section 1.3.

**19.**

```python
print(7 // 2 * 2 + 7 % 2)
```

??? success "Answer"

    ```text title="Output"
    7
    ```

    If you missed it, read section 1.7.

**20.**

```python
print(2 + 3 * 4 > 13)
```

??? success "Answer"

    ```text title="Output"
    True
    ```

    If you missed it, read section 1.7.

**21.**

```python
print(not 0 and 3)
```

??? success "Answer"

    ```text title="Output"
    3
    ```

    If you missed it, read section 1.7.

**22.**

```python
print(5 == 5.0)
```

??? success "Answer"

    ```text title="Output"
    True
    ```

    If you missed it, read section 1.6.

**23.**

```python
print("10" < "9")
```

??? success "Answer"

    ```text title="Output"
    True
    ```

    If you missed it, read section 1.6.

**24.**

```python
a = [1]
b = a
b += [2]
print(a)
```

??? success "Answer"

    ```text title="Output"
    [1, 2]
    ```

    If you missed it, read section 1.4.

**25.**

```python
x = 5
y = x
y += 1
print(x)
```

??? success "Answer"

    ```text title="Output"
    5
    ```

    If you missed it, read section 1.4.

**26.**

```python
s = "Cap"
t = s.upper()
print(s)
```

??? success "Answer"

    ```text title="Output"
    Cap
    ```

    If you missed it, read section 1.4.

**27.**

```python
print(10 / 4 == 10 // 4)
```

??? success "Answer"

    ```text title="Output"
    False
    ```

    If you missed it, read section 1.6.

**28.**

```python
print(type(2 ** -1))
```

??? success "Answer"

    ```text title="Output"
    <class 'float'>
    ```

    If you missed it, read section 1.5.

**29.**

```python
print(3 * "-" + "3")
```

??? success "Answer"

    ```text title="Output"
    ---3
    ```

    If you missed it, read section 1.5.

**30.**

```python
n = 0
for k in range(4):
    n += k
print(n)
```

??? success "Answer"

    ```text title="Output"
    6
    ```

    If you missed it, read section 1.9.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
