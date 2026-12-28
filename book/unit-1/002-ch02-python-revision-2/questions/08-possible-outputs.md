# Chapter 2: Python revision 2: Possible outputs (8)

*Chapter 2 · Questions (online). One or two marks each. Say which options **can** appear (more than one may), or which can **not** where the question asks it, and answer the other part if there is one. Every answer below was checked by running the program 20 000 times, and is worked out in the four steps of the book. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** Which output will **never** be obtained? *(M · 2.6 · Based on: CBSE 2024 (supplementary))*

```python linenums="1"
import random
a = random.randrange(5) + 1
b = 5 * random.randrange(4)
print("Size", a, end="#")
print("Box", b)
```

(A) `Size 1#Box 0`  (B) `Size 5#Box 15`  (C) `Size 6#Box 20`  (D) `Size 5#Box 0`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randrange(5)`: 0, 1, 2, 3, 4
    - **call 2**, `randrange(4)`: 0, 1, 2, 3

    `a` is 0 to 4, plus 1: 1 to 5. `b` is 5 times 0 to 3: 0, 5, 10 or 15. The question asks which output can **never** come: (C), with `Size 6` and `Box 20`.

    - **(A)** `Size 1#Box 0`: **can** appear.
    - **(B)** `Size 5#Box 15`: **can** appear.
    - **(C)** `Size 6#Box 20`: cannot: it fails at its first item.
    - **(D)** `Size 5#Box 0`: **can** appear.

    ![The values of each call](../../../assets/images/ch02/c02-web-turns-q08-1.png){ width="680" }

    *The values each random call can give, call by call.*

**Q2.** Which output(s) can the program give? *(M · 2.6 · Based on: CBSE 2025)*

```python linenums="1"
import random
bags = ["Tote", "Sling", "Clutch", "Duffel"]
for i in range(2):
    print(bags[random.randint(1, i + 2)], end="#")
```

(A) `Sling#Duffel#`  (B) `Sling#Tote#`  (C) `Duffel#Clutch#`  (D) `Tote#Sling#`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 2)`: 1, 2
    - **call 2**, `randint(1, 3)`: 1, 2, 3

    At `i = 0` the position is 1 or 2; at `i = 1` it is 1, 2 or 3. `Tote` (position 0) is never printed.

    - **(A)** `Sling#Duffel#`: **can** appear.
    - **(B)** `Sling#Tote#`: cannot: it fails at its second item.
    - **(C)** `Duffel#Clutch#`: cannot: it fails at its first item.
    - **(D)** `Tote#Sling#`: cannot: it fails at its first item.

    ![The values of each call](../../../assets/images/ch02/c02-web-turns-q08-2.png){ width="680" }

    *The values each random call can give, call by call.*

**Q3.** Which output(s) can the program give? Also write the least and the greatest value of `b`. *(M · 2.6 · Based on: CBSE sample paper 2024–25)*

```python linenums="1"
import random
a = "Kurtas"
b = random.randint(1, 6)
for i in range(0, b, 2):
    print(a[i], end="#")
```

(A) `K#`  (B) `K#u#`  (C) `K#r#`  (D) `K#r#t#`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 6)`: 1, 2, 3, 4, 5, 6

    The loop takes the positions 0, 2, 4 that are less than `b`: the letters `K`, `r`, `a`, never `u` or `t`.

    - **(A)** `K#`: **can** appear.
    - **(B)** `K#u#`: cannot: it fails at its second item.
    - **(C)** `K#r#`: **can** appear.
    - **(D)** `K#r#t#`: cannot: it fails at its third item.

    ![The values of each call](../../../assets/images/ch02/c02-web-turns-q08-3.png){ width="680" }

    *The values each random call can give, call by call.*


    The least value of `b` is **1**, the greatest **6**.

**Q4.** Which output(s) can the program give? *(M · 2.6 · Based on: CBSE sample paper 2026–27)*

```python linenums="1"
import random
brands = {0: "Zing", 1: "Aura", 2: "Vibe", 3: "Nova", 4: "Peak"}
start = random.randint(1, 2)
end = random.randrange(3, 4)
for k in range(start, end + 1):
    print(brands[k], end="@@")
```

(A) `Vibe@@Nova@@Peak@@`  (B) `Aura@@Vibe@@Nova@@`  (C) `Zing@@Aura@@Nova@@`  (D) `Aura@@Nova@@`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 2)`: 1, 2
    - **call 2**, `randrange(3, 4)`: 3

    `start` is 1 or 2; `randrange(3, 4)` can give only 3, so the loop always ends at key 3 (`Nova`).

    - **(A)** `Vibe@@Nova@@Peak@@`: cannot: it fails at its third item.
    - **(B)** `Aura@@Vibe@@Nova@@`: **can** appear.
    - **(C)** `Zing@@Aura@@Nova@@`: cannot: it fails at its first item.
    - **(D)** `Aura@@Nova@@`: cannot: it fails at its second item.

    ![The values of each call](../../../assets/images/ch02/c02-web-turns-q08-4.png){ width="680" }

    *The values each random call can give, call by call.*

**Q5.** Which output(s) can the program give? *(M · 2.6 · Based on: CBSE sample paper 2023–24)*

```python linenums="1"
import random
shades = ["NAVY", "GREY", "BLACK"]
start = random.randint(1, 2)
for i in range(start, 3):
    print(shades[i], end="*")
```

(A) `NAVY*GREY*BLACK*`  (B) `GREY*BLACK*`  (C) `GREY*GREY*BLACK*`  (D) `BLACK*`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 2)`: 1, 2

    `start` is 1 or 2, and the loop runs from `start` to 2 once each: `NAVY` is never printed, and no shade twice.

    - **(A)** `NAVY*GREY*BLACK*`: cannot: it fails at its first item.
    - **(B)** `GREY*BLACK*`: **can** appear.
    - **(C)** `GREY*GREY*BLACK*`: cannot: it fails at its second item.
    - **(D)** `BLACK*`: **can** appear.

    ![The values of each call](../../../assets/images/ch02/c02-web-turns-q08-5.png){ width="680" }

    *The values each random call can give, call by call.*

**Q6.** Which output(s) can the program give? Also write the least and the greatest value of `a`. *(M · 2.6)*

```python linenums="1"
import random
L = [5, 10, 15, 20, 25]
a = random.randint(1, 3)
print(L[a:], L[-a])
```

(A) `[10, 15, 20, 25] 25`  (B) `[15, 20, 25] 20`  (C) `[5, 10, 15, 20, 25] 5`  (D) `[20, 25] 20`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 3)`: 1, 2, 3

    For `a` = 1, 2, 3 the slice starts at position 1, 2, 3, and `L[-a]` is 25, 20, 15.

    - **(A)** `[10, 15, 20, 25] 25`: **can** appear.
    - **(B)** `[15, 20, 25] 20`: **can** appear.
    - **(C)** `[5, 10, 15, 20, 25] 5`: cannot: no run prints it.
    - **(D)** `[20, 25] 20`: cannot: no run prints it.

    ![The values of each call](../../../assets/images/ch02/c02-web-turns-q08-6.png){ width="680" }

    *The values each random call can give, call by call.*


    The least value of `a` is **1**, the greatest **3**.

**Q7.** Which output(s) can the program give? *(M · 2.6)*

```python linenums="1"
import random
word = "MARKET"
for i in range(3):
    j = random.randint(i, 2 * i)
    print(word[j], end="")
```

(A) `MAR`  (B) `MRE`  (C) `AAK`  (D) `MAT`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(0, 0)`: 0
    - **call 2**, `randint(1, 2)`: 1, 2
    - **call 3**, `randint(2, 4)`: 2, 3, 4

    `j` is 0, then 1 or 2, then 2, 3 or 4: the first letter is always `M`, and `T` (position 5) never comes.

    - **(A)** `MAR`: **can** appear.
    - **(B)** `MRE`: **can** appear.
    - **(C)** `AAK`: cannot: it fails at its first item.
    - **(D)** `MAT`: cannot: it fails at its third item.

    ![The values of each call](../../../assets/images/ch02/c02-web-turns-q08-7.png){ width="680" }

    *The values each random call can give, call by call.*

**Q8.** Which output(s) can the program give? *(M · 2.6)*

```python linenums="1"
import random
stock = {"S": 4, "M": 7, "L": 2}
keys = list(stock)
i = random.randrange(len(keys))
stock[keys[i]] -= 1
print(stock)
```

(A) `{'S': 3, 'M': 7, 'L': 2}`  (B) `{'S': 4, 'M': 6, 'L': 2}`  (C) `{'S': 4, 'M': 7, 'L': 1}`  (D) `{'S': 3, 'M': 6, 'L': 2}`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randrange(3)`: 0, 1, 2

    `i` is 0, 1 or 2: one key, only one, loses 1.

    - **(A)** `{'S': 3, 'M': 7, 'L': 2}`: **can** appear.
    - **(B)** `{'S': 4, 'M': 6, 'L': 2}`: **can** appear.
    - **(C)** `{'S': 4, 'M': 7, 'L': 1}`: **can** appear.
    - **(D)** `{'S': 3, 'M': 6, 'L': 2}`: cannot: no run prints it.

    ![The values of each call](../../../assets/images/ch02/c02-web-turns-q08-8.png){ width="680" }

    *The values each random call can give, call by call.*

---

*Every output and every error message on this page was made by running Python 3.12.0.*
