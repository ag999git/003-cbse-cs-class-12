# Online for 7.3: a stack with a list

*Chapter 7 · section 7.3. The book keeps the stack in a list with its top at the end, and guards every pop (Figures 7.2 and 7.3); this page puts whole records on the stack, times `pop(0)` against `pop()`, draws why the end is the right end, and has ten "what does it print?" questions*

![The list orders standing up, index 0 at the bottom](../../assets/images/ch07/c07-list-upright-v1.png){ width="300" }

*Figure 7.2, larger: the list `orders` standing up; index 0 at the bottom, `[-1]` always at the top.*

![Test first, or try and catch: two flowcharts](../../assets/images/ch07/c07-guard-v4.png){ width="680" }

*Figure 7.3, larger: test first asks before it pops; try and catch pops at once and catches the IndexError of an empty stack.*

## More on 7.3: a stack of records

The items of a stack need not be single numbers. A **record**, a tuple or a dictionary that holds the fields of one order or one product, goes on and comes off **whole**: `append()` pushes the whole record and `pop()` gives the whole record back. A field is read after the record is reached, as `stack[-1][1]` for a tuple or `stack[-1]["code"]` for a dictionary.

### Tuples

```python linenums="1"
# a stack of orders, each a tuple (order ID, amount)
orders = []                           # the stack
orders.append(("A101", 2400))         # push whole records
orders.append(("A102", 3100))
orders.append(("A103", 1800))
top = orders[-1]                      # peek: the newest order
print("Top:", top, "amount", top[1])  # one field of the top record
order_id, amount = orders.pop()       # pop gives the record: unpack it
print("Popped", order_id, amount)
print(orders)                         # two records are left
```

```text title="Output"
Top: ('A103', 1800) amount 1800
Popped A103 1800
[('A101', 2400), ('A102', 3100)]
```

Line 8 **unpacks** the record that `pop()` gives into two names in one step (Chapter 2). The same lines, done one at a time on the three records of lines 3 to 5:

| The line, on the three records | What it gives | `orders` after it |
| --- | --- | --- |
| `orders[-1]` | `('A103', 1800)` | unchanged |
| `orders[-1][1]` | `1800` | unchanged |
| `orders[0][0]` | `'A101'`: the bottom record, which a stack does not reach | unchanged |
| `orders.pop()` | `('A103', 1800)` | two records |
| `len(orders)` | `3` | unchanged |

### Dictionaries

```python linenums="1"
# a stack of returns, each a dictionary
returns = []                              # the stack
returns.append({"code": "K4417", "size": "M"})  # push a record
returns.append({"code": "K2210", "size": "L"})
print(returns[-1]["code"])                # peek, then read one field
item = returns.pop()                      # pop the whole dictionary
print(item["size"], len(returns))         # its field, and the size left
```

```text title="Output"
K2210
L 1
```

CBSE 2026 asked for exactly this: a stack of gadgets, each a dictionary, with a push only when `gadget["Price"]` passes a test. The field is read by its key; what is pushed is the whole record.

## More on 7.3: `pop(0)` timed against `pop()` on a long list

The book says that `pop()` at the end moves no other item, while `pop(0)` at the front must move every other item one place. For three orders the difference is too small to see. The program below empties a long list both ways and measures the time each takes.

```python linenums="1"
# pop() against pop(0): the time to empty a long list
import time

def time_to_empty(end, n):  # pop n items from one end of n items
    items = list(range(n))  # a list of n numbers
    start = time.perf_counter()
    while items:
        if end == "top":
            items.pop()     # the end: nothing else moves
        else:
            items.pop(0)    # the front: all the rest move down
    return time.perf_counter() - start

for n in [20000, 80000]:
    top = time_to_empty("top", n)
    front = time_to_empty("front", n)
    print(n, "items:  pop()", round(top, 4), "s   pop(0)",
          round(front, 4), "s")
```

```text title="Output (the times on the computer that made this page)"
20000 items:  pop() 0.0016 s   pop(0) 0.0448 s
80000 items:  pop() 0.0065 s   pop(0) 0.8615 s
```

With four times as many items, `pop()` took 4 times as long here: it does about the same small step for each item. `pop(0)` took 19 times as long, because every pop also moves all the items left behind it, and the longer the list, the more there are to move. Your times will differ from these; the pattern will not. That is why the top of a list stack is its **end**.

## Explained: `pop()` against `pop(0)`: what moves

![pop() takes the top and nothing moves; pop(0) takes the bottom and the others move down](../../assets/images/ch07/c07-pop-ends.png){ width="680" }

*`pop()`: the top leaves and nothing else moves. `pop(0)`: the bottom leaves and every other item moves down one place.*

```python linenums="1"
# append() with pop(): a stack; append() with pop(0): a queue
items = []
for amount in [2400, 3100, 1800]:
    items.append(amount)  # the same three pushes
print(items.pop())        # the end: the last one in
items.append(1800)        # put it back on the top
print(items.pop(0))       # the front: the first one in
print(items)              # the rest moved down one place
```

```text title="Output"
1800
2400
[3100, 1800]
```

Line 5 pops from the end and gives 1800, the last one in: a stack. Line 7 pops from the front and gives 2400, the first one in: a **queue** (the Beyond of section 7.1). Pushing and popping must work at the **same end**, or the list is not a stack.

## Explained: a stack is a list used with discipline

A list allows a great deal: reading any index, putting an item in the middle, sorting. A stack allows only three things at its top: push, pop and peek. **The list becomes a stack because the program promises to use only those three.** Each other line in the table is legal Python, and each breaks the promise.

| The line | Allowed on a list? | Allowed on a stack? | Why |
| --- | --- | --- | --- |
| `orders.append(x)` | yes | yes | push |
| `orders.pop()` | yes | yes | pop |
| `orders[-1]` | yes | yes | peek |
| `orders[0]` | yes | no | reads the bottom item |
| `orders.insert(1, x)` | yes | no | puts an item in the middle |
| `orders.pop(0)` | yes | no | takes the bottom item: a queue |
| `orders.remove(3100)` | yes | no | takes an item from wherever it is |
| `orders.sort()` | yes | no | changes the order of the items |

```python linenums="1"
# one line in the middle breaks the stack's rule
orders = [2400, 3100]
orders.insert(1, 1800)            # put in the middle: not a push
orders.append(2750)               # a real push
while orders:                     # pop them all
    print(orders.pop(), end=" ")  # in the order they come out
print()
```

```text title="Output"
2750 3100 1800 2400
```

1800 was added third, yet it comes out third, not second: the `insert()` of line 3 put it under 3100. Kept as a stack, with `append(1800)`, the pops would give `2750 1800 3100 2400`. One line in the middle and the last-in, first-out order is gone.

## See it: the stack

The interactive page [See it: the stack](see-it-the-stack.md) pushes and pops with buttons and shows the stack and the Python list side by side, `[-1]` marked at the top, with the underflow message on an empty stack. Its switch `pop()` / `pop(0)` shows the queue of the section above.

## Practice: what does it print?

Work out each output by hand first, then open the answer. The code has no comments here: a comment would give the answer away. Every output was made by Python.

**1.** What does this print?

```python linenums="1"
S = [5, 10, 15]
S.append(S.pop() + S.pop())
print(S)
```

??? success "Answer"

    ```text title="Output"
    [5, 25]
    ```

    *Why:* the first `pop()` gives 15 and the second 10; their sum, 25, is pushed onto the 5 that is left.

**2.** What does this print?

```python linenums="1"
S = []
for n in range(1, 5):
    S.append(n * n)
print(S.pop(), S[-1], len(S))
```

??? success "Answer"

    ```text title="Output"
    16 9 3
    ```

    *Why:* the loop pushes 1, 4, 9 and 16. The pop gives 16; then the top is 9 and three items are left.

**3.** What does this print?

```python linenums="1"
S = ["S", "M", "L"]
x = S.pop()
S.append("XL")
S.append(x)
print(S)
```

??? success "Answer"

    ```text title="Output"
    ['S', 'M', 'XL', 'L']
    ```

    *Why:* "L" is popped and kept in `x`; "XL" is pushed, then "L" again, on the top.

**4.** What does this print?

```python linenums="1"
S = [1, 2, 3]
print(S.append(4), S)
```

??? success "Answer"

    ```text title="Output"
    None [1, 2, 3, 4]
    ```

    *Why:* `append()` changes the list and gives `None`; by the time `S` is printed, 4 is on it.

**5.** What does this print?

```python linenums="1"
S = [2400, 3100]
S = S.append(1800)
print(S)
```

??? success "Answer"

    ```text title="Output"
    None
    ```

    *Why:* `append()` gives `None`, and `S =` keeps that `None`: the stack is lost (the Exam Byte of section 7.3).

**6.** What does this print?

```python linenums="1"
S = [3, 6, 9]
while len(S) > 1:
    S.pop()
print(S, S[-1])
```

??? success "Answer"

    ```text title="Output"
    [3] 3
    ```

    *Why:* the loop pops while more than one item is left, so it stops with one item, the bottom.

**7.** What does this print?

```python linenums="1"
S = []
for ch in "POP":
    S.append(ch)
print(S.pop() + S.pop() + S.pop())
```

??? success "Answer"

    ```text title="Output"
    POP
    ```

    *Why:* the pops give the letters last first, "P", "O", "P": the word reversed, which for "POP" is the same word.

**8.** What does this print?

```python linenums="1"
S = [4, 8]
S.append(S[-1] * 2)
S.append(len(S))
print(S)
```

??? success "Answer"

    ```text title="Output"
    [4, 8, 16, 3]
    ```

    *Why:* `S[-1] * 2` is 16, pushed; then `len(S)` is 3, pushed.

**9.** What does this print?

```python linenums="1"
S = [1, 2, 3, 4]
for item in S[::-1]:
    print(item, end=" ")
print(len(S))
```

??? success "Answer"

    ```text title="Output"
    4 3 2 1 4
    ```

    *Why:* `S[::-1]` is a reversed copy, so the loop shows the top first and pops nothing: `len(S)` is still 4.

**10.** What does this print?

```python linenums="1"
S = [7]
print(S.pop())
print(S.pop())
```

??? success "Answer"

    ```text title="Output and error"
    7
    Error on line 3:
    IndexError: pop from empty list
    ```

    *Why:* the first pop takes the only item; the second finds the list empty and Python stops with `IndexError` on line 3. A test for empty before the pop would prevent it.

---

*Every output on this page was made by running Python 3.12.0.*
