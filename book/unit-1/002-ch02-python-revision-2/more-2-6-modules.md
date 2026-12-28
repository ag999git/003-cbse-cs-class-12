# Online for 2.6: modules

*Chapter 2 · section 2.6. The book has the functions and the four steps for "possible outputs"; this page draws the range of every turn of the book's questions Q22 to Q26, and has fifteen questions of the papers' kind, each worked out in the four steps*

## See it: the Possible outputs explorer

The interactive page **[See it: the Possible outputs explorer](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/016-ch16-python-modules/see-it-possible-outputs-explorer/)** of the Class XI site runs a program with `random` many times and lists every output that came. It opens in the Class XI book's website.

## See it: Random lab

The interactive page **[See it: Random lab, throw a dice 600 times](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/016-ch16-python-modules/see-it-random-lab/)** of the Class XI site throws a dice six hundred times and counts each face. It opens in the Class XI book's website.

## See it: mean, median, mode

The interactive page **[See it: mean, median, mode](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/016-ch16-python-modules/see-it-mean-median-mode/)** of the Class XI site works the three out for any list of numbers, step by step. It opens in the Class XI book's website.

![The values of randint and randrange](../../assets/images/ch02/c02-random-ranges-v1.png){ width="680" }

*Figure 2.5 of the book, larger.*

## Explained: the turns of the book's questions

Each picture shows, for one question of the book, the values that each random call can give. Step 3 of the method is then easy: an option with one item outside its range is ruled out.

### Q22

```python
import random
Sizes = ["S", "M", "L"]
for K in range(2, 0, -1):
    R = random.randrange(K)
    print(Sizes[R], end="#")
```

![The ranges of Q22](../../assets/images/ch02/c02-web-turns-q22.png){ width="680" }

*Q22: the values of each call.*

### Q23

```python
import random
L = [15, 25, 35, 45]
Lower = random.randint(1, 1)
Upper = random.randint(2, 3)
for K in range(Lower, Upper + 1):
    print(L[K], end="@")
```

![The ranges of Q23](../../assets/images/ch02/c02-web-turns-q23.png){ width="680" }

*Q23: the values of each call.*

### Q24

```python
import random
s = "Happy Diwali"
a = len(s) // 2
for i in range(4):
    b = random.randrange(i, a)
    print(s[b], end="+")
```

![The ranges of Q24](../../assets/images/ch02/c02-web-turns-q24.png){ width="680" }

*Q24: the values of each call.*

### Q25

```python
import random
a = [2, 4, 6, 8, 10, 12]
for i in range(3):
    j = random.randrange(i, 4)
    print(a[j], end="-")
```

![The ranges of Q25](../../assets/images/ch02/c02-web-turns-q25.png){ width="680" }

*Q25: the values of each call.*

### Q26

```python
import random
ITEMS = {1: "CAP", 2: "TIE", 3: "BELT"}
for i in range(len(ITEMS)):
    print(ITEMS[random.randint(0, i) + 1], end="*")
```

![The ranges of Q26](../../assets/images/ch02/c02-web-turns-q26.png){ width="680" }

*Q26: the values of each call.*

## Practice: Possible outputs

Fifteen questions of the papers' kind. For each, say which options **can** appear (more than one may), and answer the other part if there is one. Every answer below was checked by running the program 20 000 times.

**1.** Which output(s) can the program give?

```python
import random
sizes = ["S", "M", "L", "XL"]
for i in range(3):
    k = random.randint(1, i + 1)
    print(sizes[k], end="-")
```

(A) `M-M-L-`  (B) `S-M-L-`  (C) `M-L-XL-`  (D) `M-M-M-`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 1)`: 1
    - **call 2**, `randint(1, 2)`: 1, 2
    - **call 3**, `randint(1, 3)`: 1, 2, 3

    At `i = 0` the range is only 1, so the first size is always `M`; `S` (position 0) is never printed.

    - **(A)** `M-M-L-`: **can** appear.
    - **(B)** `S-M-L-`: cannot: it fails at its first item.
    - **(C)** `M-L-XL-`: **can** appear.
    - **(D)** `M-M-M-`: **can** appear.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p01.png){ width="680" }

    *The values each random call can give, call by call.*

**2.** Which output(s) can the program give?

```python
import random
p = [100, 200, 300, 400, 500]
a = random.randrange(1, 3)
b = random.randint(3, 4)
for i in range(a, b + 1):
    print(p[i], end="#")
```

(A) `200#300#400#`  (B) `100#200#300#`  (C) `300#400#500#`  (D) `200#300#400#500#`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randrange(1, 3)`: 1, 2
    - **call 2**, `randint(3, 4)`: 3, 4

    `a` is 1 or 2 (the stop 3 is left out); `b` is 3 or 4; so 100 is never printed, and 400 always is.

    - **(A)** `200#300#400#`: **can** appear.
    - **(B)** `100#200#300#`: cannot: it fails at its first item.
    - **(C)** `300#400#500#`: **can** appear.
    - **(D)** `200#300#400#500#`: **can** appear.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p02.png){ width="680" }

    *The values each random call can give, call by call.*

**3.** Which output(s) can the program give? Also write the least and the greatest value of `x * y`.

```python
import random
x = random.randint(2, 5)
y = random.randrange(10, 20, 5)
print(x * y)
```

(A) `20`  (B) `30`  (C) `75`  (D) `100`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(2, 5)`: 2, 3, 4, 5
    - **call 2**, `randrange(10, 20, 5)`: 10, 15

    `x` is 2 to 5 and `y` is 10 or 15 (20 is the stop), so the product is at least 2 × 10 and at most 5 × 15.

    - **(A)** `20`: **can** appear.
    - **(B)** `30`: **can** appear.
    - **(C)** `75`: **can** appear.
    - **(D)** `100`: cannot: no run prints it.

    The least value of `x * y` is **20**, the greatest **75**.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p03.png){ width="680" }

    *The values each random call can give, call by call.*

**4.** Which output(s) can the program give?

```python
import random
word = "DELHI"
for i in range(len(word) - 1, 1, -1):
    j = random.randrange(i)
    print(word[j], end="")
```

(A) `LED`  (B) `HID`  (C) `EEL`  (D) `ELD`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randrange(4)`: 0, 1, 2, 3
    - **call 2**, `randrange(3)`: 0, 1, 2
    - **call 3**, `randrange(2)`: 0, 1

    `i` is 4, 3 and 2, so `j` is 0–3, then 0–2, then 0–1: the last letter is always `D` or `E`.

    - **(A)** `LED`: **can** appear.
    - **(B)** `HID`: cannot: it fails at its second item.
    - **(C)** `EEL`: cannot: it fails at its third item.
    - **(D)** `ELD`: **can** appear.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p04.png){ width="680" }

    *The values each random call can give, call by call.*

**5.** Which output(s) can the program give?

```python
import random
codes = {1: "A", 2: "B", 3: "C", 4: "D"}
for i in range(1, 4):
    print(codes[random.randint(i, i + 1)], end="")
```

(A) `ABC`  (B) `CCD`  (C) `BBD`  (D) `ABB`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 2)`: 1, 2
    - **call 2**, `randint(2, 3)`: 2, 3
    - **call 3**, `randint(3, 4)`: 3, 4

    Each turn has two keys: 1 or 2, then 2 or 3, then 3 or 4.

    - **(A)** `ABC`: **can** appear.
    - **(B)** `CCD`: cannot: it fails at its first item.
    - **(C)** `BBD`: **can** appear.
    - **(D)** `ABB`: cannot: it fails at its third item.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p05.png){ width="680" }

    *The values each random call can give, call by call.*

**6.** Which output(s) can the program give?

```python
import random
L = [11, 22, 33, 44, 55]
start = random.randint(0, 2)
for v in L[start:start + 2]:
    print(v, end=",")
```

(A) `11,22,`  (B) `33,44,`  (C) `44,55,`  (D) `22,44,`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(0, 2)`: 0, 1, 2

    The slice always takes two neighbours, starting at position 0, 1 or 2.

    - **(A)** `11,22,`: **can** appear.
    - **(B)** `33,44,`: **can** appear.
    - **(C)** `44,55,`: cannot: it fails at its first item.
    - **(D)** `22,44,`: cannot: it fails at its second item.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p06.png){ width="680" }

    *The values each random call can give, call by call.*

**7.** Which output(s) can the program give?

```python
import random
s = "SUMMER"
for i in range(3):
    print(s[random.randrange(i, i + 3)], end="*")
```

(A) `S*U*M*`  (B) `U*M*E*`  (C) `M*S*R*`  (D) `S*M*M*`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randrange(0, 3)`: 0, 1, 2
    - **call 2**, `randrange(1, 4)`: 1, 2, 3
    - **call 3**, `randrange(2, 5)`: 2, 3, 4

    The positions are 0–2, then 1–3, then 2–4: `R` (position 5) is never printed.

    - **(A)** `S*U*M*`: **can** appear.
    - **(B)** `U*M*E*`: **can** appear.
    - **(C)** `M*S*R*`: cannot: it fails at its second item.
    - **(D)** `S*M*M*`: **can** appear.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p07.png){ width="680" }

    *The values each random call can give, call by call.*

**8.** Which output(s) can the program give?

```python
import random
price = [499, 299, 1299]
for k in range(2):
    i = random.randint(0, k)
    price[i] += 1
print(price)
```

(A) `[501, 299, 1299]`  (B) `[500, 300, 1299]`  (C) `[499, 301, 1299]`  (D) `[500, 299, 1300]`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(0, 0)`: 0
    - **call 2**, `randint(0, 1)`: 0, 1

    The first turn always adds 1 to `price[0]`; the second adds 1 to `price[0]` or `price[1]`.

    - **(A)** `[501, 299, 1299]`: **can** appear.
    - **(B)** `[500, 300, 1299]`: **can** appear.
    - **(C)** `[499, 301, 1299]`: cannot: no run prints it.
    - **(D)** `[500, 299, 1300]`: cannot: no run prints it.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p08.png){ width="680" }

    *The values each random call can give, call by call.*

**9.** Which output(s) can the program give? Also write the least and the greatest value of `n`.

```python
import random
n = random.randint(1, 3)
for i in range(n):
    print("Sale", end="!")
```

(A) `Sale!`  (B) `Sale!Sale!Sale!Sale!`  (C) `Sale!Sale!`  (D) `Sale!Sale!Sale!`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 3)`: 1, 2, 3

    `n` is 1, 2 or 3, so the word is printed once, twice or three times.

    - **(A)** `Sale!`: **can** appear.
    - **(B)** `Sale!Sale!Sale!Sale!`: cannot: it fails at its fourth item.
    - **(C)** `Sale!Sale!`: **can** appear.
    - **(D)** `Sale!Sale!Sale!`: **can** appear.

    The least value of `n` is **1**, the greatest **3**.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p09.png){ width="680" }

    *The values each random call can give, call by call.*

**10.** Which output(s) can the program give?

```python
import random
a = random.randrange(5)
b = random.randrange(a, 6)
print(a, b, sep="-")
```

(A) `0-5`  (B) `3-2`  (C) `4-4`  (D) `5-5`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randrange(5)`: 0, 1, 2, 3, 4
    - **call 2**, `randrange(…) (its range changes from run to run)`: 0, 1, 2, 3, 4, 5

    The range of `b` depends on `a`: `b` is never less than `a`, and `a` is never 5.

    - **(A)** `0-5`: **can** appear.
    - **(B)** `3-2`: cannot: it fails at its second item.
    - **(C)** `4-4`: **can** appear.
    - **(D)** `5-5`: cannot: it fails at its first item.

**11.** Which output(s) can the program give?

```python
import random
colours = ["Red", "Blue", "Black"]
for c in colours:
    if random.randint(0, 1):
        print(c, end=";")
```

(A) `Red;Black;`  (B) `Black;Red;`  (C) `Blue;`  (D) `Red;Blue;Black;`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(0, 1)`: 0, 1
    - **call 2**, `randint(0, 1)`: 0, 1
    - **call 3**, `randint(0, 1)`: 0, 1

    Each colour is printed or not, but always in the order of the list.

    - **(A)** `Red;Black;`: **can** appear.
    - **(B)** `Black;Red;`: cannot: it fails at its second item.
    - **(C)** `Blue;`: **can** appear.
    - **(D)** `Red;Blue;Black;`: **can** appear.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p11.png){ width="680" }

    *The values each random call can give, call by call.*

**12.** Which output(s) can the program give?

```python
import random
for i in range(1, 4):
    print(random.randrange(i, 10, i), end=",")
```

(A) `5,4,9,`  (B) `1,3,6,`  (C) `9,8,3,`  (D) `2,2,3,`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randrange(1, 10, 1)`: 1, 2, 3, 4, 5, 6, 7, 8, 9
    - **call 2**, `randrange(2, 10, 2)`: 2, 4, 6, 8
    - **call 3**, `randrange(3, 10, 3)`: 3, 6, 9

    The second number is 2, 4, 6 or 8, and the third 3, 6 or 9.

    - **(A)** `5,4,9,`: **can** appear.
    - **(B)** `1,3,6,`: cannot: it fails at its second item.
    - **(C)** `9,8,3,`: **can** appear.
    - **(D)** `2,2,3,`: **can** appear.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p12.png){ width="680" }

    *The values each random call can give, call by call.*

**13.** Which output(s) can the program give? Also write the least and the greatest value of `high`.

```python
import random
VALUES = [10, 20, 30, 40, 50]
low = random.randint(0, 2)
high = random.randint(2, 4)
for i in range(low, high + 1):
    print(VALUES[i], end="#")
```

(A) `30#40#50#`  (B) `10#20#`  (C) `20#30#`  (D) `40#50#`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(0, 2)`: 0, 1, 2
    - **call 2**, `randint(2, 4)`: 2, 3, 4

    `high` is at least 2, so 30 (position 2) is always printed.

    - **(A)** `30#40#50#`: **can** appear.
    - **(B)** `10#20#`: cannot: every run that starts like it prints more: it ends too soon.
    - **(C)** `20#30#`: **can** appear.
    - **(D)** `40#50#`: cannot: it fails at its first item.

    The least value of `high` is **2**, the greatest **4**.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p13.png){ width="680" }

    *The values each random call can give, call by call.*

**14.** Which output(s) can the program give? Also write the least and the greatest value of `a`.

```python
import random
name = "KOLKATA"
a = random.randint(1, 3)
print(name[a:a + 3])
```

(A) `OLK`  (B) `KOL`  (C) `KAT`  (D) `LKA`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 3)`: 1, 2, 3

    The slice starts at position 1, 2 or 3, never at 0.

    - **(A)** `OLK`: **can** appear.
    - **(B)** `KOL`: cannot: no run prints it.
    - **(C)** `KAT`: **can** appear.
    - **(D)** `LKA`: **can** appear.

    The least value of `a` is **1**, the greatest **3**.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p14.png){ width="680" }

    *The values each random call can give, call by call.*

**15.** Which output(s) can the program give? Also write the least and the greatest value of `total`.

```python
import random
total = 0
for i in range(3):
    total += random.randint(1, 2)
print(total)
```

(A) `2`  (B) `3`  (C) `5`  (D) `6`

??? success "Answer"

    Step by step (the four steps of the book):

    - **call 1**, `randint(1, 2)`: 1, 2
    - **call 2**, `randint(1, 2)`: 1, 2
    - **call 3**, `randint(1, 2)`: 1, 2

    Three numbers, each 1 or 2: at least 3, at most 6.

    - **(A)** `2`: cannot: no run prints it.
    - **(B)** `3`: **can** appear.
    - **(C)** `5`: **can** appear.
    - **(D)** `6`: **can** appear.

    The least value of `total` is **3**, the greatest **6**.

    ![The values of each call](../../assets/images/ch02/c02-web-turns-p15.png){ width="680" }

    *The values each random call can give, call by call.*

## Bridge to Class XII

The Class XI book ends its modules with **[Bridge to Class XII: a module of your own with functions](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/016-ch16-python-modules/bridge-to-class-xii/)**: Chapter 3 of this book, section 3.10, writes it.

## From Class XI

**From the Class XI book:** [its 8 Exam Bytes](from-class-xi/exam-bytes.md#s2-6), [its 7 common mistakes](from-class-xi/common-mistakes.md#s2-6) and [its 8 figures](from-class-xi/figures.md#s2-6) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[Online for 16.5: the `random` module](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/016-ch16-python-modules/more-16-5-random/)**: every function of `random`, with programs.
- **[Online for 16.6: "What possible outputs?"](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/016-ch16-python-modules/more-16-6-possible-outputs/)**: more possible-outputs questions, step by step.
- **[Online for 16.7: the `statistics` module](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/016-ch16-python-modules/more-16-7-statistics/)**: `mean()`, `median()` and `mode()` in full.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
