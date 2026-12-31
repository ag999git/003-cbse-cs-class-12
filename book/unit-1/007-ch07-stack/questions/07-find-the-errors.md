# Chapter 7: Stack: Find and correct the errors (6)

*Chapter 7 · Questions (online). Two marks each, ½ or 1 for each correction, as in the papers. Write the corrected code and underline each change. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every output was made by running Python.*

**Q1.** The code below has errors. Rewrite it correctly. *(E · 7.3–7.5)*

```python linenums="1"
stack = []
def push_item(item)
    stack.push(item)
push_item("K4417")
print(stack)
```

??? success "Answer"

    As written: Python stops with `SyntaxError` before any line runs.

    The corrections: line 2: the colon after `def push_item(item)`; line 3: `stack.append(item)`: a list has no `push()`.

    ```python linenums="1"
    stack = []
    def push_item(item):    # the colon
        stack.append(item)  # a list pushes with append()
    push_item("K4417")
    print(stack)
    ```

    ```text title="Output"
    ['K4417']
    ```

**Q2.** The code below has errors. Rewrite it correctly. *(E · 7.3–7.5)*

```python linenums="1"
def pop_item(stack):
    if stack == None:
        print("Underflow")
    else:
        return stack[0]
print(pop_item([5, 9]))
print(pop_item([]))
```

??? success "Answer"

    As written: Python stops with `IndexError` on line 5.

    The corrections: line 2: `len(stack) == 0`: an empty stack is `[]`, not `None`; line 5: `stack.pop()`: `stack[0]` reads the bottom item and takes nothing off.

    ```python linenums="1"
    def pop_item(stack):
        if len(stack) == 0:     # an empty stack is [], never None
            print("Underflow")
        else:
            return stack.pop()  # the top, taken off
    print(pop_item([5, 9]))
    print(pop_item([]))
    ```

    ```text title="Output"
    9
    Underflow
    None
    ```

**Q3.** The code below has errors. Rewrite it correctly. *(E · 7.3–7.5)*

```python linenums="1"
def display(St):
    if len(St) = 0:
        print("Empty Stack")
    for x in St:
        print(x)
display([10, 20, 30])
```

??? success "Answer"

    As written: Python stops with `SyntaxError` before any line runs.

    The corrections: line 2: `==` to compare; line 4: `St[::-1]`, to display from the top.

    ```python linenums="1"
    def display(St):
        if len(St) == 0:    # == compares; = gives a value
            print("Empty Stack")
        for x in St[::-1]:  # from the top: a reversed copy
            print(x)
    display([10, 20, 30])
    ```

    ```text title="Output"
    30
    20
    10
    ```

**Q4.** The code below has errors. Rewrite it correctly. *(M · 7.3–7.5)*

```python linenums="1"
Orders = [2400, 3100]
def pop_all():
    while Orders:
        print(Orders.pop())
        print("Stack Empty")
    Orders = []
pop_all()
```

??? success "Answer"

    As written: Python stops with `UnboundLocalError` on line 3.

    The corrections: line 5: the message after the loop, at the level of `while`; line 6: delete `Orders = []`: the loop has already emptied the list, and the line makes `Orders` a local name, so Python stops at line 3.

    ```python linenums="1"
    Orders = [2400, 3100]
    def pop_all():
        while Orders:         # until the stack is empty
            print(Orders.pop())
        print("Stack Empty")  # once, after the loop
    pop_all()
    ```

    ```text title="Output"
    3100
    2400
    Stack Empty
    ```

**Q5.** The code below has errors. Rewrite it correctly. *(M · 7.3–7.5)*

```python linenums="1"
Stock = {"Kurta": 2, "Cap": 9, "Belt": 1}
Low = []
def push_low():
    for item in Stock.values():
        if Stock[item] < 3:
            Low.append(item)
push_low()
print(Low)
```

??? success "Answer"

    As written: Python stops with `KeyError` on line 5.

    The corrections: line 4: `for item in Stock:`: the loop must give the keys, since line 5 looks each one up.

    ```python linenums="1"
    Stock = {"Kurta": 2, "Cap": 9, "Belt": 1}
    Low = []
    def push_low():
        for item in Stock:       # the keys: the item names
            if Stock[item] < 3:  # test the value
                Low.append(item) # push the key
    push_low()
    print(Low)
    ```

    ```text title="Output"
    ['Kurta', 'Belt']
    ```

**Q6.** The code below has errors. Rewrite it correctly. *(M · 7.3–7.5)*

```python linenums="1"
big = []
for i in range(3):
    amount = input("Amount: ")
    if amount > 2000:
        big.append(amount)
while big:
    print(big.pop(0), end=" ")
print()
```

??? success "Answer"

    As written: Python stops with `TypeError` on line 4.

    The corrections: line 3: `int(input(...))`: `input()` gives a string, and a string cannot be compared with 2000; line 7: `big.pop()`: `pop(0)` takes the oldest item, as a queue does.

    ```python linenums="1"
    big = []
    for i in range(3):
        amount = int(input("Amount: "))  # a number for the test
        if amount > 2000:
            big.append(amount)
    while big:
        print(big.pop(), end=" ")        # the top: newest first
    print()
    ```

    ```text title="Output"
    Amount: 2400
    Amount: 900
    Amount: 3100
    3100 2400
    ```

---

*Every output on this page was made by running Python 3.12.0.*
