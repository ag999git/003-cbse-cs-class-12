# Practise: the 3-mark stack question

*Chapter 7 · sections 7.4 and 7.5. The book gives the two halves of a 3-mark answer (Figure 7.6) and fifteen questions of the papers' kind; this page draws the other two answer patterns, has twelve new tasks in the papers' shapes, and the test tables of three printed questions*

## The four answer patterns

Every second half of a 3-mark answer is one of three: **pop all**, **pop one**, or **display without deleting**. With the push, that makes four patterns. Figure 7.6 of the book draws two; the other two are below.

![Push the items that pass; pop all, then the message](../../assets/images/ch07/c07-steps-v2.png){ width="680" }

*Figure 7.6 of the book: (1) push the items that pass a test; (2) pop until empty, then the message.*

![Pop one and return it, as a flowchart](../../assets/images/ch07/c07-pattern-pop-one.png){ width="360" }

*(3) Pop one and return it: one test, then the message or `return stack.pop()`.*

![Display without deleting, as a flowchart](../../assets/images/ch07/c07-pattern-display.png){ width="380" }

*(4) Display without deleting: the test, then a loop over `stack[::-1]` that pops nothing.*

| The question says | The pattern | The key line |
| --- | --- | --- |
| "push … every … that …" | (1) push the items that pass | `if test:` then `stack.append(...)` |
| "pop … and display … then display 'Stack Empty'" | (2) pop all | `while stack:` `print(stack.pop())` |
| "pop … and return …" | (3) pop one | `if len(stack) == 0:` … `return stack.pop()` |
| "display … without deleting" | (4) display | `for item in stack[::-1]:` |

## Twelve tasks

Write each answer on paper first, then open it. Every answer is commented and was run; the output is below it. The first ten have the shapes of the papers' questions; the last two, a sum and a program with `input()`, are the kind CBSE 2026 asked.

### 1. Push from a list of numbers

A list `Ratings` holds the stars (1 to 5) that customers gave a product. Write `push_low()`, which pushes every rating below 3 onto the global stack `Low`, and `pop_low()`, which pops and displays them, then displays "Stack Empty".

??? success "Answer"

    ```python linenums="1"
    Ratings = [5, 2, 4, 1, 3, 2, 5]
    Low = []                  # the stack

    def push_low():           # push the ratings below 3
        for r in Ratings:
            if r < 3:         # "below 3": 3 itself is not pushed
                Low.append(r)

    def pop_low():            # pop all, then the message
        while Low:
            print(Low.pop())
        print("Stack Empty")  # once, after the loop

    push_low()
    pop_low()
    ```

    ```text title="Output"
    2
    1
    2
    Stack Empty
    ```

### 2. Push whole records

A list `Orders` holds tuples `(order_id, city, amount)`. Write `push_big(Orders, St)`, which pushes every order of 2500 or more, and `pop_order(St)`, which pops the top order and returns it, or displays "Underflow" and returns `None` if the stack is empty.

??? success "Answer"

    ```python linenums="1"
    def push_big(Orders, St):   # push the whole record
        for rec in Orders:
            if rec[2] >= 2500:  # "2500 or more": >=
                St.append(rec)

    def pop_order(St):          # pop one and return it
        if len(St) == 0:
            print("Underflow")
            return None
        return St.pop()

    St = []
    push_big([("A1", "Pune", 2400), ("A2", "Agra", 3100),
              ("A3", "Pune", 2500)], St)
    print(pop_order(St))
    print(pop_order(St))
    print(pop_order(St))
    ```

    ```text title="Output"
    ('A3', 'Pune', 2500)
    ('A2', 'Agra', 3100)
    Underflow
    None
    ```

### 3. Push the keys of a dictionary

A dictionary `Scores` holds `{name: marks}`. Write `push_toppers(Scores, St)`, which pushes the name of every student with 90 or more, and `show(St)`, which displays the names from the top without deleting them, or displays "Empty" if there are none.

??? success "Answer"

    ```python linenums="1"
    def push_toppers(Scores, St):   # push the keys that pass
        for name in Scores:         # the keys: the names
            if Scores[name] >= 90:  # test the value
                St.append(name)     # push the key

    def show(St):                   # display without deleting
        if len(St) == 0:
            print("Empty")
        for name in St[::-1]:       # top first
            print(name)

    St = []
    push_toppers({"Asha": 94, "Dev": 81, "Meera": 90, "Ravi": 67}, St)
    show(St)
    print(St)                       # not changed by show()
    show([])
    ```

    ```text title="Output"
    Meera
    Asha
    ['Asha', 'Meera']
    Empty
    ```

### 4. Push the values of a dictionary

A dictionary `Fares` holds `{mode: fare}` for a trip to the store. Write `push_fares(Fares)`, which pushes onto the global stack `High` every fare above 100, and `pop_fares()`, which pops and displays them on one line, then displays "Stack Empty".

??? success "Answer"

    ```python linenums="1"
    High = []                 # the stack

    def push_fares(Fares):    # push the values that pass
        for fare in Fares.values():
            if fare > 100:
                High.append(fare)

    def pop_fares():          # pop all on one line
        while High:
            print(High.pop(), end=" ")
        print("Stack Empty")  # ends the line too

    push_fares({"Auto": 120, "Cab": 340, "Metro": 60, "Bus": 25})
    pop_fares()
    ```

    ```text title="Output"
    340 120 Stack Empty
    ```

### 5. Push from a string

Write `push_digits(text)`, which pushes every digit of the string `text` onto a stack, and returns the digits popped, joined into one string.

??? success "Answer"

    ```python linenums="1"
    def push_digits(text):    # the digits, reversed by the stack
        stack = []
        for ch in text:
            if ch.isdigit():  # "0" to "9" only
                stack.append(ch)
        result = ""
        while stack:          # pop all: last first
            result = result + stack.pop()
        return result

    print(push_digits("Order 4417 at 10:30"))
    ```

    ```text title="Output"
    03017144
    ```

### 6. Push the capital letters

Write `push_caps(S, St)`, which pushes every capital letter of the string `S` onto the stack `St`, and displays how many were pushed.

??? success "Answer"

    ```python linenums="1"
    def push_caps(S, St):     # push the capitals, then count
        for ch in S:
            if ch.isupper():  # "A" to "Z" only
                St.append(ch)
        print(len(St), "pushed")

    St = []
    push_caps("Big Diwali Sale at Trends Mall", St)
    print(St)
    ```

    ```text title="Output"
    5 pushed
    ['B', 'D', 'S', 'T', 'M']
    ```

### 7. Pop all with the message

Write `pop_all(St)`, which pops and displays every element of the stack `St`, then displays "Stack Empty". Call it on a stack of three and on an empty stack.

??? success "Answer"

    ```python linenums="1"
    def pop_all(St):          # pop and display all, then the message
        while len(St) > 0:    # until the stack is empty
            print(St.pop())
        print("Stack Empty")  # after the loop, once

    pop_all(["S", "M", "L"])
    pop_all([])               # only the message
    ```

    ```text title="Output"
    L
    M
    S
    Stack Empty
    Stack Empty
    ```

### 8. Pop one and return it

Write `pop_top(St)`, which pops the top element and returns it; if the stack is empty, it displays "Stack Underflow" and returns `None`.

??? success "Answer"

    ```python linenums="1"
    def pop_top(St):      # pop one and return it
        if len(St) == 0:  # test first
            print("Stack Underflow")
            return None
        return St.pop()   # the top item

    St = [1299]
    print(pop_top(St))
    print(pop_top(St))    # now empty
    ```

    ```text title="Output"
    1299
    Stack Underflow
    None
    ```

### 9. Display without deleting

A stack `Cart` holds `[item, price]` lists. Write `show_cart(Cart)`, which displays every list from the top without deleting it, then the total of the prices, or displays "Cart empty".

??? success "Answer"

    ```python linenums="1"
    def show_cart(Cart):                # display without deleting
        if len(Cart) == 0:
            print("Cart empty")
            return
        total = 0
        for item, price in Cart[::-1]:  # top first; unpack each list
            print(item, price)
            total = total + price
        print("Total", total)

    show_cart([["Kurta", 1299], ["Cap", 399]])
    show_cart([])
    ```

    ```text title="Output"
    Cap 399
    Kurta 1299
    Total 1698
    Cart empty
    ```

### 10. A global stack, push and pop

A global stack `Basket` holds item names. Write `add_item(item)`, which pushes the name of a tuple `(name, price)` if the price is below 1000, and `remove_item()`, which pops the top name and returns it, or displays "Basket empty".

??? success "Answer"

    ```python linenums="1"
    Basket = []                     # the global stack

    def add_item(item):             # item: (name, price)
        if item[1] < 1000:
            Basket.append(item[0])  # push the name only

    def remove_item():              # pop one and return it
        if len(Basket) == 0:
            print("Basket empty")
            return None
        return Basket.pop()

    for it in [("Cap", 399), ("Jeans", 1899), ("Belt", 549)]:
        add_item(it)
    print(Basket)
    print(remove_item(), remove_item())
    remove_item()
    ```

    ```text title="Output"
    ['Cap', 'Belt']
    Belt Cap
    Basket empty
    ```

### 11. The stack as a parameter, push and add up

Write `push_even(N, St)`, which pushes every even number of the list `N`, and `pop_sum(St)`, which pops all the elements and returns their sum.

??? success "Answer"

    ```python linenums="1"
    def push_even(N, St):  # push the even numbers
        for x in N:
            if x % 2 == 0:
                St.append(x)

    def pop_sum(St):       # pop all, add them up
        total = 0
        while St:
            total = total + St.pop()
        return total

    St = []
    push_even([12, 7, 30, 15, 8], St)
    print(St)
    print(pop_sum(St), St)
    ```

    ```text title="Output"
    [12, 30, 8]
    50 []
    ```

### 12. A whole program with input()

Write a program that reads five product codes, pushes those that start with "K", and then pops and displays them on one line.

??? success "Answer"

    ```python linenums="1"
    # read five codes; push those that start with "K"; pop them all
    kurtas = []                   # the stack
    for count in range(5):
        code = input("Code: ")
        if code.startswith("K"):  # or: code[0] == "K"
            kurtas.append(code)
    while kurtas:                 # pop all
        print(kurtas.pop(), end=" ")
    print()                       # end the line
    ```

    ```text title="Output"
    Code: K4417
    Code: J2210
    Code: K1001
    Code: S3003
    Code: K2020
    K2020 K1001 K4417
    ```

## Test tables for three printed questions

A test table runs an answer on values chosen to catch the usual slips: a value **on the boundary**, a value that passes **one test of two**, and the **order** in which items are pushed. Each row below is a run of the book's answer.

### Q15: "10000 or more"

| `Steps` | `Active` with `>= 10000` (the answer) | `Active` with `> 10000` |
| --- | --- | --- |
| `[9999]` | `[]` | `[]` |
| `[10000]` | `[10000]` | `[]` |
| `[10001]` | `[10001]` | `[10001]` |

Only the boundary value, 10000, tells the two apart: "10000 or more" includes it. Test the boundary every time.

### Q17: two tests, two fields pushed

| One delivery | `nearby` with `and` (the answer) | `nearby` with `or` |
| --- | --- | --- |
| `['D1', 'Noida', 18]` | `[['D1', 'Noida']]` | `[['D1', 'Noida']]` |
| `['D2', 'Delhi', 9]` | `[]` | `[['D2', 'Delhi']]` |
| `['D3', 'Agra', 210]` | `[]` | `[['D3', 'Agra']]` |
| `['D4', 'Delhi', 60]` | `[]` | `[]` |
| `['D5', 'Gurugram', 50]` | `[]` | `[['D5', 'Gurugram']]` |
| `['D6', 'Faridabad', 49]` | `[['D6', 'Faridabad']]` | `[['D6', 'Faridabad']]` |

With `and`, a delivery is pushed only when **both** tests pass; with `or`, either one is enough, and Delhi at 9 km and Agra at 210 km get in. 50 km is not "less than 50", and 49 is. Every row pushes two fields, `[order_id, city]`, never the km.

### Q22: the last three, in which order?

| The loop goes over | `St` after `push_last3([4, 8, 15, 16, 23, 42], St)` | The first `pop_one(St)` gives |
| --- | --- | --- |
| `N[-3:]` | `[16, 23, 42]` | `42` |
| `N[-3:][::-1]` | `[42, 23, 16]` | `16` |

`N[-3:]` pushes the three in the order they stand, so the last element of `N` is the top. Reversing the slice puts 16 on the top instead. CBSE 2025's example pushes the elements in the list's order; read the question's example to be sure.

## Where next

The printed Q15 to Q29 are the papers' questions with their answers. More of the 3-mark kind are on the question page [Write the stack functions](questions/08-write-the-stack-functions.md), and the other kinds on the [questions with answers](questions/index.md).

---

*Every output on this page was made by running Python 3.12.0.*
