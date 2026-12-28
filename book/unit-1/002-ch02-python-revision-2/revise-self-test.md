# Chapter 2: Python revision 2: how much do you remember?

*Chapter 2 · Practise and revise. Thirty lines in the form of the eight at the start of the chapter, four to six for each section. Write down what each prints, then open the answer. Each answer names the section to read again if you missed it.*

Score yourself at the end: 26 or more right, go straight to the papers' questions; 18 to 25, read the sections of the ones you missed; fewer, read the chapter again, slowly, with its figures.

**1.**

```python
print("Kurta"[1:4])
```

??? success "Answer"

    ```text title="Output"
    urt
    ```


    If you missed it, read section 2.1.

**2.**

```python
print("Kurta"[-2:])
```

??? success "Answer"

    ```text title="Output"
    ta
    ```


    If you missed it, read section 2.1.

**3.**

```python
print("Kurta"[::-1])
```

??? success "Answer"

    ```text title="Output"
    atruK
    ```


    If you missed it, read section 2.1.

**4.**

```python
print("Kurta"[5:9])
```

??? success "Answer"

    ```text title="Output"

    ```

    An empty line: the slice is the empty string, `""`, and a slice never fails.

    If you missed it, read section 2.1.

**5.**

```python
print([1, 2, 3, 4, 5][::2])
```

??? success "Answer"

    ```text title="Output"
    [1, 3, 5]
    ```


    If you missed it, read section 2.1.

**6.**

```python
print((7, 8, 9)[-1])
```

??? success "Answer"

    ```text title="Output"
    9
    ```


    If you missed it, read section 2.1.

**7.**

```python
print("cap".upper())
```

??? success "Answer"

    ```text title="Output"
    CAP
    ```


    If you missed it, read section 2.2.

**8.**

```python
print("a,b,,c".split(","))
```

??? success "Answer"

    ```text title="Output"
    ['a', 'b', '', 'c']
    ```


    If you missed it, read section 2.2.

**9.**

```python
print("Mango".find("g"))
```

??? success "Answer"

    ```text title="Output"
    3
    ```


    If you missed it, read section 2.2.

**10.**

```python
print("S-M".partition("-"))
```

??? success "Answer"

    ```text title="Output"
    ('S', '-', 'M')
    ```


    If you missed it, read section 2.2.

**11.**

```python
print("Tee Cap".title())
```

??? success "Answer"

    ```text title="Output"
    Tee Cap
    ```


    If you missed it, read section 2.2.

**12.**

```python
L = [1, 2]
L.append([3])
print(L)
```

??? success "Answer"

    ```text title="Output"
    [1, 2, [3]]
    ```


    If you missed it, read section 2.3.

**13.**

```python
L = [1, 2]
L.extend("ab")
print(L)
```

??? success "Answer"

    ```text title="Output"
    [1, 2, 'a', 'b']
    ```


    If you missed it, read section 2.3.

**14.**

```python
L = [5, 3, 9]
print(L.pop(0), L)
```

??? success "Answer"

    ```text title="Output"
    5 [3, 9]
    ```


    If you missed it, read section 2.3.

**15.**

```python
print(sorted([3, 1, 2]))
```

??? success "Answer"

    ```text title="Output"
    [1, 2, 3]
    ```


    If you missed it, read section 2.3.

**16.**

```python
L = [1, 2, 3]
M = L
M.append(4)
print(L)
```

??? success "Answer"

    ```text title="Output"
    [1, 2, 3, 4]
    ```


    If you missed it, read section 2.3.

**17.**

```python
print(type((5,)))
```

??? success "Answer"

    ```text title="Output"
    <class 'tuple'>
    ```


    If you missed it, read section 2.4.

**18.**

```python
t = (1, 2, 3)
print(t.index(3))
```

??? success "Answer"

    ```text title="Output"
    2
    ```


    If you missed it, read section 2.4.

**19.**

```python
a, b = (4, 5)
print(b, a)
```

??? success "Answer"

    ```text title="Output"
    5 4
    ```


    If you missed it, read section 2.4.

**20.**

```python
print(len(((1, 2), (3, 4))))
```

??? success "Answer"

    ```text title="Output"
    2
    ```


    If you missed it, read section 2.4.

**21.**

```python
d = {"S": 1}
d["M"] = 2
print(d)
```

??? success "Answer"

    ```text title="Output"
    {'S': 1, 'M': 2}
    ```


    If you missed it, read section 2.5.

**22.**

```python
d = {"S": 1}
print(d.get("L", 0))
```

??? success "Answer"

    ```text title="Output"
    0
    ```


    If you missed it, read section 2.5.

**23.**

```python
d = {"a": 1, "b": 2}
print(list(d.keys()))
```

??? success "Answer"

    ```text title="Output"
    ['a', 'b']
    ```


    If you missed it, read section 2.5.

**24.**

```python
d = {"a": 1, "b": 2}
print(d.pop("a"), d)
```

??? success "Answer"

    ```text title="Output"
    1 {'b': 2}
    ```


    If you missed it, read section 2.5.

**25.**

```python
print(len(dict.fromkeys("aab")))
```

??? success "Answer"

    ```text title="Output"
    2
    ```


    If you missed it, read section 2.5.

**26.**

```python
import math
print(math.ceil(4.1))
```

??? success "Answer"

    ```text title="Output"
    5
    ```


    If you missed it, read section 2.6.

**27.**

```python
import math
print(math.pow(2, 3))
```

??? success "Answer"

    ```text title="Output"
    8.0
    ```


    If you missed it, read section 2.6.

**28.**

```python
from math import sqrt
print(sqrt(9))
```

??? success "Answer"

    ```text title="Output"
    3.0
    ```


    If you missed it, read section 2.6.

**29.**

```python
import statistics
print(statistics.median([3, 1, 2, 8]))
```

??? success "Answer"

    ```text title="Output"
    2.5
    ```


    If you missed it, read section 2.6.

**30.**

```python
import random
print(random.randrange(3, 4))
```

??? success "Answer"

    ```text title="Output"
    3
    ```


    If you missed it, read section 2.6.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
