# Online for 3.4: flow of execution

*Chapter 3 · section 3.4. The book traces two programs; this page links the step-through, solves five flow-of-execution questions in the papers' style, and draws the flowchart of a function call.*

## Explained: Step through a program

The interactive page [Step through a program](see-it-step-through.md) runs the two programs of this section, `flow.py` and "Two levels", and three more programs of the chapter, one step at a time: press **Next**, and the line that runs lights up, with the value of every name at that moment, in the main program and inside each call that is running.

Here is the second program of the section drawn in the form of the book's figure: the step numbers in orange discs beside the lines, a calling line in full orange.

![Two levels, with the order of the steps](../../assets/images/ch03/c03-flow-two-levels.png){ width="680" }

*Two levels: line 7 calls `to_pay()`, whose line 4 calls `discount()`. Steps 7 and 9 are the two comebacks.*

## Explained: Flow-of-execution questions

The papers ask: "Write the flow of execution (the line numbers in the order they run) and the output." Use the method of the book: number the lines, skip the definitions, start at the main program, and at each call write the calling line, the header, the body, and the calling line again.

### Question 1: A function called twice

```python linenums="1"
def greet(name):
    print("Hello,", name)
greet("Riya")
greet("Aman")
print("Done")
```
**Answer.** Flow of execution: **3, 1, 2, 3, 4, 1, 2, 4, 5**.

```text title="Output"
Hello, Riya
Hello, Aman
Done
```

*Why:* Lines 1 and 2 are read. Each call runs the header and the body, then comes back to its own line: 3, 1, 2, 3, then 4, 1, 2, 4, then 5.

![Question 1 with its steps](../../assets/images/ch03/c03-flow-q1.png){ width="680" }

*Question 1: each disc is a step; a full orange disc is a calling line.*

### Question 2: A call inside a loop

```python linenums="1"
def with_tax(price):
    return price + price * 5 // 100
for price in [100, 400]:
    print(with_tax(price))
```
**Answer.** Flow of execution: **3, 4, 1, 2, 4, 3, 4, 1, 2, 4, 3**.

```text title="Output"
105
420
```

*Why:* Line 3 runs three times: twice it gives the loop a price, and the third time it finds no more prices, so the loop ends. Each time round, line 4 calls the function and comes back to print.

![Question 2 with its steps](../../assets/images/ch03/c03-flow-q2.png){ width="680" }

*Question 2: each disc is a step; a full orange disc is a calling line.*

### Question 3: A default parameter

```python linenums="1"
def delivery(amount, fee=49):
    if amount > 999:
        return 0
    return fee
print(delivery(800))
print(delivery(1500, 29))
```
**Answer.** Flow of execution: **5, 1, 2, 4, 5, 6, 1, 2, 3, 6**.

```text title="Output"
49
0
```

*Why:* In the first call 800 is not above 999, so line 3 is skipped and line 4 returns the default fee. In the second call line 3 returns 0, so line 4 is not reached.

![Question 3 with its steps](../../assets/images/ch03/c03-flow-q3.png){ width="680" }

*Question 3: each disc is a step; a full orange disc is a calling line.*

### Question 4: A function that calls another

```python linenums="1"
def line_total(price, qty):
    return price * qty
def bill(p1, q1, p2, q2):
    total = line_total(p1, q1) + line_total(p2, q2)
    return total
print(bill(499, 2, 299, 1))
```
**Answer.** Flow of execution: **6, 3, 4, 1, 2, 4, 1, 2, 4, 5, 6**.

```text title="Output"
1297
```

*Why:* Line 4 calls `line_total()` twice, one after the other; after each call the flow comes back to line 4. Only then can the sum be stored and returned.

![Question 4 with its steps](../../assets/images/ch03/c03-flow-q4.png){ width="680" }

*Question 4: each disc is a step; a full orange disc is a calling line.*

### Question 5: A call in a condition

```python linenums="1"
def is_costly(price):
    return price > 999
def label(price):
    if is_costly(price):
        return "Premium"
    return "Regular"
print(label(1299))
print(label(499))
```
**Answer.** Flow of execution: **7, 3, 4, 1, 2, 4, 5, 7, 8, 3, 4, 1, 2, 4, 6, 8**.

```text title="Output"
Premium
Regular
```

*Why:* The `if` in line 4 needs the value of `is_costly(price)` first, so it calls it. For 1299 the value is `True` and line 5 returns; for 499 it is `False`, and line 6 returns.

![Question 5 with its steps](../../assets/images/ch03/c03-flow-q5.png){ width="680" }

*Question 5: each disc is a step; a full orange disc is a calling line.*

## Explained: Trace it yourself

The book traces ten of its output questions in tables, below their answers. Here are the method and the ten tables together, each with its program. Every table was made by running the program with Python's line tracing, so it can never disagree with the code.

Most of this chapter's marks come from predicting the output. Do not guess: trace the program, as the book's tables below Q1, Q3, Q4, Q8, Q9, Q10, Q12, Q14, Q15 and Q17 do.

- Draw a table: a column **Line**, one column for each name, and a column **Printed**. Say in the heading whose name it is: `x` for a global name, `x` in `f()` for a function's.
- Start at the first line outside the definitions. Write a row for each line that changes a name or prints; a call is a row too, with the parameters filled in.
- A function's names exist only while its call lasts: leave their cells empty before the call and after it returns.
- Write a value in **bold** where it changes, and copy the others down.
- At the end, read the output from the Printed column, top to bottom.

### Q1 of the book

```python linenums="1"
n = 5
def show(k=15):
    n = 40
    t = n + k
    print(n, t)
show(20)
print(n)
```

*Q1 traced: two names `n`, the global one and the local one*

| Line | `n` | `k` in `show()` | `n` in `show()` | `t` in `show()` | Printed | What happens |
|:-:|---|---|---|---|---|---|
| 1 | **`5`** |  |  |  |  |  |
| 6 | `5` | **`20`** |  |  |  | calls `show()`; `k` = 20: the argument replaces the default 15 |
| 3 | `5` | `20` | **`40`** |  |  | a new local `n` |
| 4 | `5` | `20` | `40` | **`60`** |  |  |
| 5 | `5` | `20` | `40` | `60` | `40 60` |  |
| 6 | `5` |  |  |  |  | `show()` returns `None` |
| 7 | `5` |  |  |  | `5` |  |

### Q3 of the book

```python linenums="1"
s = 8
def step(t=12):
    global s
    s = t - 12
    t += s
    print(s, t)
step(s)
```

*Q3 traced: `s` is global, so line 4 changes it; `t` gets the value of `s`, 8, at the call*

| Line | `s` | `t` in `step()` | Printed | What happens |
|:-:|---|---|---|---|
| 1 | **`8`** |  |  |  |
| 7 | `8` | **`8`** |  | calls `step()`; `t` = 8: the argument, not the default 12 |
| 4 | **`-4`** | `8` |  |  |
| 5 | `-4` | **`4`** |  |  |
| 6 | `-4` | `4` | `-4 4` |  |
| 7 | `-4` |  |  | `step()` returns `None` |

### Q4 of the book

```python linenums="1"
def g(x, y=2):
    print(x * y, end="-")
r = g(3, 4)
print(r)
```

*Q4 traced: `g()` prints, then returns `None`, which line 4 prints*

| Line | `r` | `x` in `g()` | `y` in `g()` | Printed | What happens |
|:-:|---|---|---|---|---|
| 3 |  | **`3`** | **`4`** |  | calls `g()`; `y` = 4, not the default 2 |
| 2 |  | `3` | `4` | `12-` |  |
| 3 | **`None`** |  |  |  | `g()` returns `None` |
| 4 | `None` |  |  | `None` |  |

### Q8 of the book

```python linenums="1"
def swap_add(b=30, a=5):
    b = b + a
    a = b - a
    print(b, "#", a)
    return b
x = 50
y = 70
x = swap_add(x, y)
print(x, "@", y)
y = swap_add(y)
print(x, "@", y)
```

*Q8 traced: in the second call, `a` takes its default, 5*

| Line | `x` | `y` | `b` in `swap_add()` | `a` in `swap_add()` | Printed | What happens |
|:-:|---|---|---|---|---|---|
| 6 | **`50`** |  |  |  |  |  |
| 7 | `50` | **`70`** |  |  |  |  |
| 8 | `50` | `70` | **`50`** | **`70`** |  | calls `swap_add()` |
| 2 | `50` | `70` | **`120`** | `70` |  |  |
| 3 | `50` | `70` | `120` | **`50`** |  |  |
| 4 | `50` | `70` | `120` | `50` | `120 # 50` |  |
| 8 | **`120`** | `70` |  |  |  | `swap_add()` returns `120` |
| 9 | `120` | `70` |  |  | `120 @ 70` |  |
| 10 | `120` | `70` | **`70`** | **`5`** |  | calls `swap_add()`; `a` is left out: its default, 5 |
| 2 | `120` | `70` | **`75`** | `5` |  |  |
| 3 | `120` | `70` | `75` | **`70`** |  |  |
| 4 | `120` | `70` | `75` | `70` | `75 # 70` |  |
| 10 | `120` | **`75`** |  |  |  | `swap_add()` returns `75` |
| 11 | `120` | `75` |  |  | `120 @ 75` |  |

### Q9 of the book

```python linenums="1"
def even_sum(n=8):
    s = 0
    for c in range(1, n + 1):
        if c % 2 != 0:
            continue
        s += c
    return s
print(even_sum(6), end="$")
print(even_sum())
```

*Q9 traced, the first call: `continue` jumps back to the `for` line, so an odd `c` is never added*

| Line | `n` in `even_sum()` | `s` in `even_sum()` | `c` in `even_sum()` | Printed | What happens |
|:-:|---|---|---|---|---|
| 8 | **`6`** |  |  |  | calls `even_sum()` |
| 2 | `6` | **`0`** |  |  |  |
| 3 | `6` | `0` | **`1`** |  |  |
| 3 | `6` | `0` | **`2`** |  |  |
| 6 | `6` | **`2`** | `2` |  |  |
| 3 | `6` | `2` | **`3`** |  |  |
| 3 | `6` | `2` | **`4`** |  |  |
| 6 | `6` | **`6`** | `4` |  |  |
| 3 | `6` | `6` | **`5`** |  |  |
| 3 | `6` | `6` | **`6`** |  |  |
| 6 | `6` | **`12`** | `6` |  |  |
| 8 |  |  |  | `12$` | `even_sum()` returns `12` |

The second call, `even_sum()`, has no argument, so `n` is the default 8, and it goes the same way: 2 + 4 + 6 + 8 = 20. The output is `12$20`.

### Q10 of the book

```python linenums="1"
def mix(word):
    new = ""
    count = 0
    for ch in word:
        if count % 2 != 0:
            new = new + str(count - 1)
        else:
            new = new + ch.lower()
        count += 1
    new = new + word[:2]
    print("The new string is:", new)
mix("SALE")
```

*Q10 traced: an odd `count` adds `count - 1` as a digit, an even one adds the letter in small*

| Line | `ch` in `mix()` | `count` in `mix()` | `new` in `mix()` | Printed | What happens |
|:-:|---|---|---|---|---|
| 12 |  |  |  |  | calls `mix()` |
| 3 |  | **`0`** |  |  |  |
| 4 | **`'S'`** | `0` |  |  |  |
| 8 | `'S'` | `0` | **`'s'`** |  |  |
| 9 | `'S'` | **`1`** | `'s'` |  |  |
| 4 | **`'A'`** | `1` | `'s'` |  |  |
| 6 | `'A'` | `1` | **`'s0'`** |  |  |
| 9 | `'A'` | **`2`** | `'s0'` |  |  |
| 4 | **`'L'`** | `2` | `'s0'` |  |  |
| 8 | `'L'` | `2` | **`'s0l'`** |  |  |
| 9 | `'L'` | **`3`** | `'s0l'` |  |  |
| 4 | **`'E'`** | `3` | `'s0l'` |  |  |
| 6 | `'E'` | `3` | **`'s0l2'`** |  |  |
| 9 | `'E'` | **`4`** | `'s0l2'` |  |  |
| 10 | `'E'` | `4` | **`'s0l2SA'`** |  |  |
| 11 | `'E'` | `4` | `'s0l2SA'` | `The new string is: s0l2SA` |  |
| 12 |  |  |  |  | `mix()` returns `None` |

### Q12 of the book

```python linenums="1"
def alter(q=20):
    global p
    q += p
    p += q
    print(p, q, sep="#")
p = 4; q = 10
alter(q)
alter()
print(p, q, sep="@")
```

*Q12 traced: `p` is the global one (line 2), but `q` in `alter()` is a parameter*

| Line | `p` | `q` | `q` in `alter()` | Printed | What happens |
|:-:|---|---|---|---|---|
| 6 | **`4`** | **`10`** |  |  |  |
| 7 | `4` | `10` | **`10`** |  | calls `alter()`; the argument `q` (10) goes to the parameter `q` |
| 3 | `4` | `10` | **`14`** |  |  |
| 4 | **`18`** | `10` | `14` |  |  |
| 5 | `18` | `10` | `14` | `18#14` |  |
| 7 | `18` | `10` |  |  | `alter()` returns `None` |
| 8 | `18` | `10` | **`20`** |  | calls `alter()`; no argument: the default, 20 |
| 3 | `18` | `10` | **`38`** |  |  |
| 4 | **`56`** | `10` | `38` |  |  |
| 5 | `56` | `10` | `38` | `56#38` |  |
| 8 | `56` | `10` |  |  | `alter()` returns `None` |
| 9 | `56` | `10` |  | `56@10` |  |

### Q14 of the book

```python linenums="1"
def digits(n):
    new = 0
    while n:
        if new % 2:
            new += n % 10
        else:
            new += n % 5
        print(new, end="-")
        n //= 10
digits(4738)
```

*Q14 traced: one turn of the loop is three rows: `new`, the print, `n`*

| Line | `n` in `digits()` | `new` in `digits()` | Printed | What happens |
|:-:|---|---|---|---|
| 10 | **`4738`** |  |  | calls `digits()` |
| 2 | `4738` | **`0`** |  |  |
| 7 | `4738` | **`3`** |  |  |
| 8 | `4738` | `3` | `3-` |  |
| 9 | **`473`** | `3` |  |  |
| 5 | `473` | **`6`** |  |  |
| 8 | `473` | `6` | `6-` |  |
| 9 | **`47`** | `6` |  |  |
| 7 | `47` | **`8`** |  |  |
| 8 | `47` | `8` | `8-` |  |
| 9 | **`4`** | `8` |  |  |
| 7 | `4` | **`12`** |  |  |
| 8 | `4` | `12` | `12-` |  |
| 9 | **`0`** | `12` |  |  |
| 10 |  |  |  | `digits()` returns `None` |

### Q15 of the book

```python linenums="1"
def merge(A, B):
    C = {}
    C.update(A)
    A.update(B)
    B.update(C)
    return C
old = {"Shirt": 40, "Cap": 25}
new = {"Cap": 30, "Shirt": 55}
T = merge(old, new)
print(old)
print(new)
print(T)
```

*Q15 traced: `A` and `old` are one dictionary, so are `B` and `new`*

| Line | `old`, and `A` in `merge()` | `new`, and `B` in `merge()` | `C` in `merge()`, then `T` | What happens |
|:-:|---|---|---|---|
| 7 | **`{'Shirt': 40, 'Cap': 25}`** |  |  |  |
| 8 | `{'Shirt': 40, 'Cap': 25}` | **`{'Cap': 30, 'Shirt': 55}`** |  |  |
| 9 | `{'Shirt': 40, 'Cap': 25}` | `{'Cap': 30, 'Shirt': 55}` |  | calls `merge()` |
| 2 | `{'Shirt': 40, 'Cap': 25}` | `{'Cap': 30, 'Shirt': 55}` | **`{}`** |  |
| 3 | `{'Shirt': 40, 'Cap': 25}` | `{'Cap': 30, 'Shirt': 55}` | **`{'Shirt': 40, 'Cap': 25}`** |  |
| 4 | **`{'Shirt': 55, 'Cap': 30}`** | `{'Cap': 30, 'Shirt': 55}` | `{'Shirt': 40, 'Cap': 25}` | `A` is `old`: changed in place |
| 5 | `{'Shirt': 55, 'Cap': 30}` | **`{'Cap': 25, 'Shirt': 40}`** | `{'Shirt': 40, 'Cap': 25}` | `B` is `new`: changed in place |
| 9 | `{'Shirt': 55, 'Cap': 30}` | `{'Cap': 25, 'Shirt': 40}` | `{'Shirt': 40, 'Cap': 25}` | `merge()` returns; its `C` is now `T`; lines 10 to 12 print the three dictionaries |

### Q17 of the book

```python linenums="1"
def square(x):
    return x * x
def total(a, b):
    return square(a) + square(b)
print(total(2, 3))
```

*Q17 traced: every line run, in the order of the answer*

| Line | `a` in `total()` | `b` in `total()` | `x` in `square()` | Printed | What happens |
|:-:|---|---|---|---|---|
| 5 |  |  |  |  | calls `total()` |
| 3 | **`2`** | **`3`** |  |  | the jump to the header |
| 4 | `2` | `3` |  |  | calls `square()` |
| 1 | `2` | `3` | **`2`** |  | the jump to the header |
| 2 | `2` | `3` | `2` |  |  |
| 4 | `2` | `3` |  |  | `square()` returns `4`; calls `square()` |
| 1 | `2` | `3` | **`3`** |  | the jump to the header |
| 2 | `2` | `3` | `3` |  |  |
| 4 | `2` | `3` |  |  | `square()` returns `9` |
| 5 |  |  |  | `13` | `total()` returns `13` |

Ten more programs to trace yourself, each with its table to finish: [Trace it yourself](questions/11-trace-it-yourself.md).

## Explained: The flowchart of a function call

A flowchart shows a call with a box with **double sides**, the flowchart sign of a process that is described somewhere else. The function then has a flowchart of its own: it starts at its header, with the values of its parameters, and ends with Return. The call jumps across, and the value comes back to the box that made the call.

![The flowchart of a function call](../../assets/images/ch03/c03-callchart.png){ width="680" }

*The main program of `flow.py` at the left, the function at the right.*

The flowcharts of every program of the chapter, drawn in this way, are on the page [Flowcharts of the programs](practice-flowcharts-of-the-programs.md).

---

*Every output and every error message on this page was made by running Python 3.12.0.*
