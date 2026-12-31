# Online for 7.4: the stack as functions

*Chapter 7 · section 7.4. The book writes the practical as five functions and a menu (Figure 7.4), then the stack as a global list; this page builds the practical one function at a time, traces its printed run, runs it on a stack of records, writes the five functions for a global stack, and draws the two names of one list*

![The menu loop of the practical as a flowchart](../../assets/images/ch07/c07-menu-v4.png){ width="680" }

*Figure 7.4, larger: the menu loop of the practical; every choice but 5 comes back to the next input().*

## Explained: the practical, built one function at a time

Write the practical in this order and test each function before the next. Each step below shows the new function from the printed program and three or four test lines; the steps run with the functions of the steps before them.

### Step 1: The stack and the empty test

An empty list is the stack. `is_empty()` is asked before every pop and peek, so it is written first.

```python linenums="1"
# Practical: a stack of product codes, using a list
def is_empty(stack):    # True when nothing is on the stack
    return len(stack) == 0

codes = []              # the stack, empty
print(is_empty(codes))  # nothing on it yet
codes.append("K4417")   # one item, pushed by hand for the test
print(is_empty(codes))
```

```text title="Output"
True
False
```

### Step 2: Push

`push()` only appends; it returns nothing, and the caller's list grows.

```python linenums="1"
def push(stack, item):  # put item on the top
    stack.append(item)  # the top is the end of the list

codes = []
push(codes, "K4417")    # two pushes
push(codes, "K2210")
print(codes)            # the top is the end of the list
```

```text title="Output"
['K4417', 'K2210']
```

### Step 3: Pop, after the test

`pop_item()` asks `is_empty()` first, so an empty stack prints `Underflow` and gives `None` instead of stopping with `IndexError`.

```python linenums="1"
def pop_item(stack):        # take off the top item, give it back
    if is_empty(stack):     # test first
        print("Underflow")  # a pop on an empty stack
        return None         # nothing to give back
    return stack.pop()      # remove and return the top

codes = ["K4417", "K2210"]
print(pop_item(codes))      # the top comes off
print(pop_item(codes))
print(pop_item(codes))      # a third pop: the stack is empty
```

```text title="Output"
K2210
K4417
Underflow
None
```

### Step 4: Peek

`peek()` gives the top and leaves it there; on an empty stack it gives `None`.

```python linenums="1"
def peek(stack):      # look at the top, leave it
    if is_empty(stack):
        return None
    return stack[-1]  # [-1] is the top

codes = ["K4417", "K2210"]
print(peek(codes))    # the top, left on the stack
print(codes)          # not changed
print(peek([]))       # an empty stack
```

```text title="Output"
K2210
['K4417', 'K2210']
None
```

### Step 5: Display from the top

`display()` loops over a reversed copy, so the top comes first and the stack is not changed.

```python linenums="1"
def display(stack):           # show the items, top first
    if is_empty(stack):
        print("Stack is empty")
    for item in stack[::-1]:  # a reversed copy: top first
        print(item)

codes = ["K4417", "K2210"]
display(codes)                # top first
display([])                   # an empty stack
```

```text title="Output"
K2210
K4417
Stack is empty
```

### Step 6: the menu

Last, the loop of Figure 7.4 calls the five functions. The whole program, with the run of the book:

```python linenums="1"
# Practical: a stack of product codes, using a list
def is_empty(stack):               # True when nothing is on the stack
    return len(stack) == 0

def push(stack, item):             # put item on the top
    stack.append(item)             # the top is the end of the list

def pop_item(stack):               # take off the top item, give it back
    if is_empty(stack):            # test first
        print("Underflow")         # a pop on an empty stack
        return None                # nothing to give back
    return stack.pop()             # remove and return the top

def peek(stack):                   # look at the top, leave it
    if is_empty(stack):
        return None
    return stack[-1]               # [-1] is the top

def display(stack):                # show the items, top first
    if is_empty(stack):
        print("Stack is empty")
    for item in stack[::-1]:       # a reversed copy: top first
        print(item)

codes = []                         # the stack, empty at the start
print("1 Push  2 Pop  3 Peek  4 Display  5 Exit")  # the menu, once
while True:                        # repeat until choice 5
    choice = int(input("Choice: "))  # the choice as a number
    if choice == 1:
        push(codes, input("Product code: "))  # push the code typed
    elif choice == 2:
        item = pop_item(codes)     # None if the stack was empty
        if item is not None:       # print only a real item
            print("Popped", item)
    elif choice == 3:
        print("Top:", peek(codes))  # look, do not remove
    elif choice == 4:
        display(codes)
    elif choice == 5:
        break                      # leave the loop
    else:
        print("Choose 1 to 5")     # any other number
print("Bye")
```

```text title="Output"
1 Push  2 Pop  3 Peek  4 Display  5 Exit
Choice: 1
Product code: K4417
Choice: 1
Product code: K2210
Choice: 3
Top: K2210
Choice: 4
K2210
K4417
Choice: 2
Popped K2210
Choice: 2
Popped K4417
Choice: 2
Underflow
Choice: 5
Bye
```

**The run, turn by turn.** Each row is one choice; the stack is written from the bottom to the top.

| Turn | Typed | What it does | `codes` after it | Printed |
| :-: | --- | --- | --- | --- |
| 1 | `1`, `K4417` | push `K4417` | K4417 | nothing |
| 2 | `1`, `K2210` | push `K2210` | K4417, K2210 | nothing |
| 3 | `3` | peek | K4417, K2210 | `Top: K2210` |
| 4 | `4` | display | K4417, K2210 | `K2210`<br>`K4417` |
| 5 | `2` | pop | K4417 | `Popped K2210` |
| 6 | `2` | pop | empty | `Popped K4417` |
| 7 | `2` | pop | empty | `Underflow` |
| 8 | `5` | exit | empty | `Bye` |

### Peek on an empty stack

Choose 3 before anything is pushed and the program prints `Top: None`: `peek()` returns `None` for an empty stack, and line 36 prints whatever it gets. It does not stop, but the message is not clear. Three more lines in the menu say what happened:

```python linenums="1" title="The new choice 3"
        top = peek(codes)            # None if the stack is empty
        if top is None:
            print("Stack is empty")  # rather than "Top: None"
        else:
            print("Top:", top)       # look, do not remove
```

```text title="Output, choosing 3, then 1, then 3"
1 Push  2 Pop  3 Peek  4 Display  5 Exit
Choice: 3
Stack is empty
Choice: 1
Product code: K4417
Choice: 3
Top: K4417
Choice: 5
Bye
```

### A choice that is not a number

Type `two` instead of `2` and `int()` cannot turn it into a number: the program stops with `ValueError`, and the stack is lost.

```text title="Output and error, typing 1, K4417, two"
1 Push  2 Pop  3 Peek  4 Display  5 Exit
Choice: 1
Product code: K4417
Choice: two
Error on line 28:
ValueError: invalid literal for int() with base 10: 'two'
```

A `try` around that one line (Chapter 4, section 4.3) catches it, and `continue` goes back to the next `input()`:

```python linenums="1" title="The new line 28"
    try:
        choice = int(input("Choice: "))  # the choice as a number
    except ValueError:                   # letters, or nothing typed
        print("Type a number from 1 to 5")
        continue                         # ask again
```

```text title="Output, typing 1, K4417, two, 2, 5"
1 Push  2 Pop  3 Peek  4 Display  5 Exit
Choice: 1
Product code: K4417
Choice: two
Type a number from 1 to 5
Choice: 2
Popped K4417
Choice: 5
Bye
```

The practical of the syllabus does not ask for this; it is the kind of care that the 20% for documentation and code quality rewards.

## More on 7.4: the practical with a stack of records

The same five functions work for any item. Here each item is a **record**, a tuple of a product's code, name and price. Only two places change: choice 1 asks for three fields and pushes them as one tuple (line 33), and `display()` unpacks each record to print it (line 22).

```python linenums="1"
# Practical: a stack of products, each a record (code, name, price)
def is_empty(stack):                       # True when nothing is on it
    return len(stack) == 0

def push(stack, item):                     # put a record on the top
    stack.append(item)

def pop_item(stack):                       # take off the top record
    if is_empty(stack):                    # test first
        print("Underflow")
        return None
    return stack.pop()

def peek(stack):                           # the top record, left on
    if is_empty(stack):
        return None
    return stack[-1]

def display(stack):                        # the records, top first
    if is_empty(stack):
        print("Stack is empty")
    for code, name, price in stack[::-1]:  # unpack each record
        print(code, name, "Rs", price)

products = []                              # the stack of records
print("1 Push  2 Pop  3 Peek  4 Display  5 Exit")
while True:
    choice = int(input("Choice: "))
    if choice == 1:
        code = input("Code: ")
        name = input("Name: ")
        price = int(input("Price: "))      # a number, for the record
        push(products, (code, name, price))  # one tuple: a record
    elif choice == 2:
        item = pop_item(products)          # None if the stack was empty
        if item is not None:
            print("Popped", item)
    elif choice == 3:
        print("Top:", peek(products))
    elif choice == 4:
        display(products)
    elif choice == 5:
        break
    else:
        print("Choose 1 to 5")
print("Bye")
```

```text title="Output"
1 Push  2 Pop  3 Peek  4 Display  5 Exit
Choice: 1
Code: K4417
Name: Kurta
Price: 1299
Choice: 1
Code: J2210
Name: Jeans
Price: 1899
Choice: 4
J2210 Jeans Rs 1899
K4417 Kurta Rs 1299
Choice: 2
Popped ('J2210', 'Jeans', 1899)
Choice: 3
Top: ('K4417', 'Kurta', 1299)
Choice: 5
Bye
```

## More on 7.4: the same five functions for a global stack

Many papers keep the stack in a global list, and the functions take no stack parameter. Each function reads or changes `codes` directly. None of them needs `global`, because none gives `codes` a new value: `append()` and `pop()` change the list the name already holds.

```python linenums="1"
# the five functions for a global stack: no stack parameter
codes = []                    # the stack, made outside every function

def is_empty():
    return len(codes) == 0    # reads the global list

def push(item):
    codes.append(item)        # changes the list: no global needed

def pop_item():
    if is_empty():            # test first
        print("Underflow")
        return None
    return codes.pop()

def peek():
    if is_empty():
        return None
    return codes[-1]

def display():
    if is_empty():
        print("Stack is empty")
    for item in codes[::-1]:  # top first
        print(item)

push("K4417")
push("K2210")
print("Top:", peek())
display()
print("Popped", pop_item())
print("Popped", pop_item())
print("Popped", pop_item())   # the stack is empty by now
```

```text title="Output"
Top: K2210
K2210
K4417
Popped K2210
Popped K4417
Underflow
Popped None
```

|  | The stack as a parameter | A global stack |
| --- | --- | --- |
| A call | `push(codes, "K4417")` | `push("K4417")` |
| More than one stack | yes: pass the one you mean | no: every function uses `codes` |
| In the papers | `push_movie(MovieStack, new_movie)` (CBSE sample paper 2024–25) | `PushBig()`, `Push_element(NList)` with a global `nearby` |
| Write it | when the question names the stack as a parameter | when it does not |

The last `Popped None` shows one more point: the global `pop_item()` printed `Underflow` and returned `None`, and the caller printed that `None`. The printed practical tests `item is not None` before it prints, for this reason.

## Explained: two names for one list

![codes and stack, two names for one list](../../assets/images/ch07/c07-two-names.png){ width="680" }

*During `push(codes, "K2210")`, `codes` and `stack` are two names for the same list, so `append()` changes the list the program holds.*

```python linenums="1"
# push() is given the list itself: two names, one list
def push(stack, item):  # stack: a second name for the list
    stack.append(item)  # changes that one list

codes = ["K4417"]
push(codes, "K2210")    # no return, yet codes grows
print(codes)
```

```text title="Output"
['K4417', 'K2210']
```

More in Chapter 3: [lists and dictionaries as arguments](../003-ch03-functions/more-3-9-lists-and-dictionaries.md).

## Explained: the global list against a new local name

![big_orders = [] inside a function makes a new local name](../../assets/images/ch07/c07-global-local.png){ width="680" }

*Inside `clear_stack()`, `big_orders = []` makes a second, local `big_orders`; the global stack keeps its items.*

```python linenums="1"
big_orders = [2400, 3100]

def clear_stack():
    big_orders = []  # a new local name

clear_stack()
print(big_orders)
```

```text title="Output"
[2400, 3100]
```

Two ways that do empty the global stack:

```python linenums="1"
# two ways to empty the global stack inside a function
big_orders = [2400, 3100]

def clear_stack():
    big_orders.clear()   # changes the global list itself

def reset_stack():
    global big_orders    # the name now means the global one
    big_orders = []      # so the global name gets a new list

clear_stack()
print(big_orders)
big_orders.append(1800)  # one item again
reset_stack()
print(big_orders)
```

```text title="Output"
[]
[]
```

`clear()` changes the list itself, as `append()` does. `global` makes `big_orders = []` give the **global** name a new, empty list. More in Chapter 3: [global and local names](../003-ch03-functions/more-3-8-scope.md).

## Practise: the 3-mark stack question

The page [Practise: the 3-mark stack question](practise-the-3-mark-stack-question.md) has new tasks in the papers' shapes, from the five functions of the practical to the push and pop pairs of section 7.5, each answer commented and run.

## Trace it yourself

The page [Trace it yourself](practice-trace-it-yourself.md) works the pop-all loop of the global-stack program turn by turn, with a table to check your own against.

---

*Every output on this page was made by running Python 3.12.0.*
