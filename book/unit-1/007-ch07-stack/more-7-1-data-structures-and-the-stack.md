# Online for 7.1: data structures and the stack

*Chapter 7 · section 7.1. The book names the stack, its one open end and LIFO, with a shelf of T-shirts and a pile of plates; this page shows three stacks inside a shopping app, each as a picture and a short program, and goes beyond the syllabus to the queue and to Undo with Redo*

## More on 7.1: stacks in an app

An app keeps many small stacks that you never see. Three of them are below. For each, ask the two questions of every stack: **where does a new item go, and which item comes out first?** The answer is always the same: a new item goes on the top, and the top item comes out first.

### The Back button

Every screen you open is **pushed** onto a stack, and the screen on the top is the one you see. **Back pops** the top screen, and the screen under it shows again. So Back takes you through the screens in the reverse of the order you opened them: the last one opened is the first one closed.

![Four screens of a shopping app on a stack; Back pops the top one](../../assets/images/ch07/c07-back-screens.png){ width="680" }

*Four screens opened, numbered in the order they were opened; Back pops screen 4, and screen 3 is on the screen again.*

```python linenums="1"
# the Back button of a shopping app: a stack of screens
screens = []                      # the stack: empty when the app starts
for name in ["Home", "Kurtas", "Kurta K4417", "Size chart"]:
    screens.append(name)          # opening a screen pushes it
print("On the screen:", screens[-1])  # the top is the screen you see
print("Back leaves:", screens.pop())  # Back pops the top screen
print("On the screen:", screens[-1])  # the screen under it shows again
print("Back leaves:", screens.pop())
print("On the screen:", screens[-1])
```

```text title="Output"
On the screen: Size chart
Back leaves: Size chart
On the screen: Kurta K4417
Back leaves: Kurta K4417
On the screen: Kurtas
```

**Try it.** You open Home, Kurtas and Kurta K4417, press Back, then open Jeans, and press Back again. Which screen do you see?

??? success "Answer"

    ```python linenums="1"
    # Home, Kurtas, Kurta K4417; Back; then Jeans; Back again
    screens = []
    for name in ["Home", "Kurtas", "Kurta K4417"]:
        screens.append(name)              # three screens opened: pushed
    screens.pop()                         # Back
    screens.append("Jeans")               # a new screen opened: pushed
    screens.pop()                         # Back again
    print("On the screen:", screens[-1])  # the top is the screen you see
    ```

    ```text title="Output"
    On the screen: Kurtas
    ```

    *Why:* the first Back pops Kurta K4417; Jeans is pushed onto Kurtas and the second Back pops it, so Kurtas is the top again.

### Undo

An editor pushes **every change** you make. **Undo pops** the newest change and takes it back; press it again and the change before that goes. The changes come off in the reverse of the order they were made, which is why Undo can never skip a change in the middle.

![Three changes on a stack; Undo pops the last one](../../assets/images/ch07/c07-undo.png){ width="680" }

*Three changes to a poster, the last one on the top; Undo pops "colour it red".*

```python linenums="1"
# Undo in a poster editor: a stack of changes
changes = []                   # the changes made, oldest first
for change in ['type "Sale"', "make it bold", "colour it red"]:
    changes.append(change)     # every change is pushed
    print("Done:", change)
print("Undo:", changes.pop())  # Undo takes back the newest first
print("Undo:", changes.pop())
print("Left:", changes)        # only the oldest change remains
```

```text title="Output"
Done: type "Sale"
Done: make it bold
Done: colour it red
Undo: colour it red
Undo: make it bold
Left: ['type "Sale"']
```

### The recently viewed list

A shopping app **pushes** every product you look at. Its "Recently viewed" row shows the stack **from the top**: the product viewed last comes first. Showing the row pops nothing, so the stack stays as it was; that is the "display from the top" of section 7.3.

![Four products viewed, shown top first](../../assets/images/ch07/c07-recently-viewed.png){ width="680" }

*Four products pushed in the order they were viewed; the app shows the stack from the top, three at a time.*

```python linenums="1"
# "Recently viewed": products pushed as they are viewed
viewed = []                       # the stack of products viewed
for product in ["Kurta", "Jeans", "Sneakers", "Cap"]:
    viewed.append(product)        # viewing a product pushes it
for product in viewed[::-1][:3]:  # from the top: the newest first
    print(product)                # the app shows three of them
print(viewed)                     # the stack itself is not changed
```

```text title="Output"
Cap
Sneakers
Jeans
['Kurta', 'Jeans', 'Sneakers', 'Cap']
```

| The stack | What is pushed | What comes off, or is shown, first | The operation |
| --- | --- | --- | --- |
| Back | each screen opened | the screen opened last | pop |
| Undo | each change made | the newest change | pop |
| Recently viewed | each product looked at | the product viewed last | display from the top |

## Beyond the syllabus: the queue, first in, first out, beside the stack

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

A **queue** is the other everyday line of items: the customers at a billing counter, or the bills sent to a printer. Items join at one end, the **rear**, and leave from the other, the **front**, so the item that came **first** goes **first**: **FIFO**, first in, first out. A stack is the opposite: one end only, and the last in goes first.

|  | Stack | Queue |
| --- | --- | --- |
| The rule | LIFO: last in, first out | FIFO: first in, first out |
| Items are added at | the top | the rear |
| Items leave from | the top, the same end | the front, the other end |
| With a Python list | `append()` and `pop()` | `append()` and `pop(0)` |
| In the store | the plates in the café: the top one is used first | the print jobs at the billing printer: the first sent is the first printed |

The same three print jobs, kept both ways:

```python linenums="1"
# the same three print jobs, kept as a stack and as a queue
jobs = ["Bill 1", "Bill 2", "Bill 3"]   # sent to the printer in order
stack = list(jobs)                      # a copy, used as a stack
queue = list(jobs)                      # a copy, used as a queue
print("The stack gives:", stack.pop())  # the last in comes out first
print("The queue gives:", queue.pop(0)) # the first in comes out first
print("Left:", stack, queue)
```

```text title="Output"
The stack gives: Bill 3
The queue gives: Bill 1
Left: ['Bill 1', 'Bill 2'] ['Bill 2', 'Bill 3']
```

The queue is not in this year's syllabus; it is here so that you can tell the two apart. When a program pairs `append()` with `pop(0)`, it has made a queue, not a stack (the Exam Byte of section 7.3).

</div>

## Beyond the syllabus: Undo and Redo with two stacks

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

Redo brings back a change that Undo took away. It needs a **second stack**. Undo pops the newest change from the Undo stack and **pushes it onto the Redo stack**; Redo pops it from there and pushes it back. A new change after an Undo empties the Redo stack: what was undone can no longer be redone. Each letter typed below is one change.

![The Undo and Redo stacks after typing, two Undos and one Redo](../../assets/images/ch07/c07-undo-redo.png){ width="680" }

*The two stacks after typing A, B and C; after two Undos; after one Redo.*

```python linenums="1"
# Undo and Redo: two stacks
undo_stack, redo_stack = [], []      # changes done; changes taken back
for letter in "ABC":
    undo_stack.append(letter)        # typing pushes onto Undo
print(undo_stack, redo_stack)
for turn in range(2):                # Undo, twice:
    redo_stack.append(undo_stack.pop()) # pop from Undo, push onto Redo
print(undo_stack, redo_stack)
undo_stack.append(redo_stack.pop())  # Redo: pop Redo, push Undo
print(undo_stack, redo_stack)
undo_stack.append("D")               # a new change ...
redo_stack.clear()                   # ... empties Redo: no more Redo
print(undo_stack, redo_stack)
```

```text title="Output"
['A', 'B', 'C'] []
['A'] ['C', 'B']
['A', 'B'] ['C']
['A', 'B', 'D'] []
```

Line 7 is the whole of Undo, and line 9 the whole of Redo: one pop and one push, between two stacks. The printed chapter needs only one stack; this is how the apps you use keep both.

</div>

---

*Every output on this page was made by running Python 3.12.0.*
