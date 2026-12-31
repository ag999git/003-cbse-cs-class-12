# Online for 7.5: the papers' programs

*Chapter 7 · section 7.5. The book gives the two halves of a 3-mark answer, pushes from a dictionary and a string, and matches parentheses (Figures 7.5 and 7.6); this page works the papers' push from a nested list, the last five items of a list and a dictionary's values, draws the parentheses as a graph, and goes beyond the syllabus to postfix, three kinds of bracket and `deque`*

![brackets_match() as a flowchart](../../assets/images/ch07/c07-brackets-v4.png){ width="680" }

*Figure 7.5, larger: a ( is pushed, a ) pops one, and a ) on an empty stack ends it with False.*

![The two halves of a 3-mark stack answer as flowcharts](../../assets/images/ch07/c07-steps-v2.png){ width="680" }

*Figure 7.6, larger: push the items that pass a test; pop until empty, then the message.*

## More on 7.5: the papers' push from a nested list

A **nested list** holds one list per record, and a field is reached by its index: `rec[3]` is the fourth field. The papers then push either the whole record or a few of its fields, as a new list. Here the stack gets the code and the name of every product with no pieces left.

```python linenums="1"
# push [code, name] of every product out of stock, then pop them all
Products = [["K4417", "Kurta", 1299, 0], ["J2210", "Jeans", 1899, 6],
            ["S1001", "Sneakers", 2999, 0], ["C3003", "Cap", 399, 12]]
OutStock = []                         # the stack

def push_out(NList):                  # each: [code, name, price, stock]
    for rec in NList:
        if rec[3] == 0:               # field 3: the pieces in stock
            OutStock.append([rec[0], rec[1]])  # push two fields only

def pop_out():
    while OutStock:                   # until the stack is empty
        print(OutStock.pop())
    print("Stack Empty")              # once, after the loop

push_out(Products)
pop_out()
```

```text title="Output"
['S1001', 'Sneakers']
['K4417', 'Kurta']
Stack Empty
```

Line 9 builds a new list of two fields for each record that passes. Writing `OutStock.append(rec)` would push all four fields: right only if the question asks for the whole record.

## More on 7.5: the last five items of a list

CBSE 2025 asked for `push_trail(N, myStack)`, which pushes the last five elements of the list `N`, with a pop that returns the top and a display that does not delete. `N[-5:]` is the slice of the last five (Chapter 2), pushed in the order they stand in the list.

```python linenums="1"
# push the last five items of a list, then pop one and display the rest
def push_trail(N, myStack):  # N and myStack are lists
    for x in N[-5:]:         # the slice of the last five
        myStack.append(x)    # pushed in the list's order

def pop_one(myStack):        # pop and return the top
    if len(myStack) == 0:
        print("Stack Underflow")
        return None
    return myStack.pop()

def display_all(myStack):    # display without deleting
    if len(myStack) == 0:
        print("Empty Stack")
    for x in myStack[::-1]:  # top first
        print(x, end=" ")
    print()

S = []
push_trail([1, 2, 3, 4, 5, 6, 7], S)
print(S)
print(pop_one(S))
display_all(S)
```

```text title="Output"
[3, 4, 5, 6, 7]
7
6 5 4 3
```

If the list holds fewer than five items, the slice gives all of them, and nothing stops:

```python linenums="1"
# a slice never fails: a shorter list gives all its items
print([10, 20, 30][-5:])              # only three items
print([10, 20, 30, 40, 50, 60][-5:])  # six items: the last five
```

```text title="Output"
[10, 20, 30]
[20, 30, 40, 50, 60]
```

## More on 7.5: a dictionary's values

When the question asks for the **values**, push `d[key]`, or go through `d.values()` and push each one. Both give the same stack, in the order of the keys.

```python linenums="1"
# push the prices above 1500 from {product: price}, two ways
prices = {"Kurta": 1299, "Jeans": 1899, "Sneakers": 2999, "Cap": 399}
costly = []                             # the stack
for product in prices:                  # the keys, in order
    if prices[product] > 1500:          # test the value
        costly.append(prices[product])  # push the value, not the key
print(costly)

costly2 = []
for price in prices.values():           # the values alone
    if price > 1500:
        costly2.append(price)
print(costly2, costly == costly2)
```

```text title="Output"
[1899, 2999]
[1899, 2999] True
```

Use the first form when the test or the push also needs the key; the second when only the values matter.

## Explained: the parentheses as a graph

Draw the number of `(` on the stack after each character of the two expressions of the book. A `(` lifts the line, a `)` lowers it. The parentheses match when the line **never needs to go below 0** and **ends at 0**.

![The height of the stack after each character of two expressions](../../assets/images/ch07/c07-brackets-height.png){ width="680" }

*The stack of `brackets_match()` after each character: the first expression ends at 0 (True); the second meets a `)` with nothing to pop (False).*

The first line climbs to 2, the most `(` open at once, and comes back to 0. The second comes back to 0 after five characters, and the sixth, a `)`, has nothing to pop.

## Practise: the 3-mark stack question

The page [Practise: the 3-mark stack question](practise-the-3-mark-stack-question.md) has new tasks in each shape of Table 7.7 and each kind of second half of Table 7.9, and the test tables of three printed questions.

## Beyond the syllabus: postfix expressions worked with a stack

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

In **postfix** form an operator comes after its two numbers: `2 3 +` means 2 + 3, and `2 3 + 4 *` means (2 + 3) × 4, with no brackets needed. A stack works it out: push each number; at an operator, pop two, work them, and push the result. One value is left at the end.

| Token | What happens | The stack after it |
| --- | --- | --- |
| `2` | push 2 | 2 |
| `3` | push 3 | 2, 3 |
| `+` | pop 3 and 2; push 2 + 3 = 5 | 5 |
| `4` | push 4 | 5, 4 |
| `*` | pop 4 and 5; push 5 * 4 = 20 | 20 |

```python linenums="1"
# the value of a postfix expression: "2 3 + 4 *" means (2 + 3) * 4
def postfix_value(expression):
    stack = []                        # the numbers waiting
    for token in expression.split():  # numbers and signs, by spaces
        if token in "+-*/":
            right = stack.pop()       # the top is the right number
            left = stack.pop()
            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            else:
                stack.append(left / right)
        else:
            stack.append(int(token))  # a number: push it
    return stack.pop()                # the one value left

print(postfix_value("2 3 + 4 *"))
print(postfix_value("10 2 8 * + 3 -"))
```

```text title="Output"
20
23
```

The first number popped is the **right-hand** one (line 6): for `10 2 -` the pops give 2, then 10, and the result is 10 − 2.

</div>

## Beyond the syllabus: three kinds of bracket

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

With `()`, `[]` and `{}` together, every closer must match the **kind** of opener on the top. The dictionary `PAIRS` gives each closer its opener, and a pop that gives the wrong kind ends it at once.

```python linenums="1"
# three kinds of bracket: each closer must match the opener on top
PAIRS = {")": "(", "]": "[", "}": "{"}  # each closer and its opener

def all_match(expression):
    stack = []
    for ch in expression:
        if ch in "([{":
            stack.append(ch)         # push every opener
        elif ch in PAIRS:
            if len(stack) == 0 or stack.pop() != PAIRS[ch]:
                return False         # nothing to pop, or the wrong kind
    return len(stack) == 0           # True if every opener was closed

for e in ["{[()]}", "{[(])}", "([)", "a[b{c}d]e"]:
    print(e, all_match(e))
```

```text title="Output"
{[()]} True
{[(])} False
([) False
a[b{c}d]e True
```

In `{[(])}` the `]` arrives while `(` is on the top: right in number, wrong in kind, so `False`.

</div>

## Beyond the syllabus: keeping only the last five with `deque`, and `LifoQueue`

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

An app's "recently viewed" row keeps a few items only. A `deque` (a double-ended queue, from the `collections` module) with `maxlen=5` does that by itself: when a sixth item is pushed, the oldest falls off the other end. `append()` and `pop()` still work at the top, as on a list.

```python linenums="1"
# "recently viewed": keep only the last five with deque(maxlen=5)
from collections import deque

recent = deque(maxlen=5)   # holds five; a sixth pushes one out
for code in ["K1", "K2", "K3", "K4", "K5", "K6", "K7"]:
    recent.append(code)    # the oldest falls off the bottom
print(list(recent))
print(recent.pop())        # pop() still takes the newest
print(list(recent)[::-1])  # shown top first
```

```text title="Output"
['K3', 'K4', 'K5', 'K6', 'K7']
K7
['K6', 'K5', 'K4', 'K3']
```

The `queue` module has a ready-made stack too, `LifoQueue`, named after LIFO:

```python linenums="1"
# LifoQueue: a ready-made stack in the queue module
from queue import LifoQueue

bills = LifoQueue()                  # a stack
for b in ["Bill 1", "Bill 2", "Bill 3"]:
    bills.put(b)                     # put() pushes
print(bills.get())                   # get() pops: the last one in
print(bills.qsize(), bills.empty())  # the size, and "is it empty?"
```

```text title="Output"
Bill 3
2 False
```

Neither is in the syllabus. In the exam, the stack is always a list, `append()` and `pop()`.

</div>

---

*Every output on this page was made by running Python 3.12.0.*
