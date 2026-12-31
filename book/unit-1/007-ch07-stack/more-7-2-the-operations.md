# Online for 7.2: the operations

*Chapter 7 · section 7.2. The book runs ten operations on the store's order amounts, in Figure 7.1 and Table 7.3; this page draws the height of the stack through those ten steps, puts underflow beside overflow, and has ten "the stack after these operations" questions*

![Seven operations on a stack of order amounts](../../assets/images/ch07/c07-push-pop-v3.png){ width="680" }

*Figure 7.1, larger: each push puts the new item (shaded) on the top and gives None; each pop gives the top item back; the peek gives the top item (outlined) and leaves it there.*

## See it: the stack

The interactive page [See it: the stack](see-it-the-stack.md) has the buttons push, pop, peek, "is it empty?" and size. It draws the stack standing up beside the Python list, writes under each step what it gives, and shows the underflow message when you pop an empty stack.

## Explained: the height of the stack

Count the items on the stack after each step of Table 7.3 and draw the counts as a graph. Every push lifts the line by one, every pop lowers it by one, and the peek leaves it level. The line can never go below 0: the pop of step 10 finds nothing to give, and the height stays 0. **That flat end is underflow.**

![The number of items on the stack after each of the ten steps](../../assets/images/ch07/c07-height-graph.png){ width="680" }

*The height of the stack through the ten steps of Table 7.3, from a run of the steps.*

**1.** What is the most items the stack ever holds, and after which steps?

??? success "Answer"

    3, after steps 3 and 5: the two highest points of the graph.

**2.** At which two steps does the line stay level, although an operation is done? Why?

??? success "Answer"

    Steps 7 and 10. Step 7 is a peek, which takes nothing off; step 10 is a pop on an empty stack, which has nothing to take.

**3.** How many items are on the stack after step 6, and which is the top?

??? success "Answer"

    2: 2400 and 3100, with 3100 on the top (Table 7.3, row 6).

**4.** Four pushes and four pops leave the stack empty. Why does the fifth pop not take the height to −1?

??? success "Answer"

    A stack cannot hold fewer than no items. The fifth pop finds the stack empty: that is underflow, and a program must test for it before it pops.

**5.** If step 10 were "push 900" instead of "pop", how high would the line end?

??? success "Answer"

    At 1: the stack was empty after step 9, and a push lifts the line by one.

## Explained: underflow and overflow, side by side

![Underflow: pop on an empty stack; overflow: push on a full stack](../../assets/images/ch07/c07-under-over.png){ width="680" }

*Underflow is a pop (or a peek) with no item to give; overflow is a push with no room left.*

|  | Underflow | Overflow |
| --- | --- | --- |
| The operation | a pop or a peek | a push |
| When | the stack is empty | the stack is full |
| On a stack kept in a Python list | `IndexError`, unless the program tests first | does not happen: the list grows while the computer has memory |
| The test before it | `if len(stack) == 0:` | `if len(stack) == MAX:`, only for a stack of a fixed size |
| In the papers | every 3-mark stack question: the message for an empty stack | only as a definition |

## Beyond the syllabus: a stack of fixed size, which can overflow

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

A Python list never fills up, so a stack kept in one cannot overflow. A stack with a fixed number of places can: a shelf with room for three boxes, or the memory a small device sets aside. The program below gives its stack a size, `MAX = 3`, and tests both ends: `len(stack) == MAX` before a push, and `len(stack) == 0` before a pop.

```python linenums="1"
# a stack with room for MAX items, like a shelf for three boxes
MAX = 3                    # the most items the stack can hold

def push(stack, item):     # push only if there is room
    if len(stack) == MAX:  # full: no room for one more
        print("Overflow:", item, "not pushed")
    else:
        stack.append(item)

def pop_item(stack):       # pop only if there is an item
    if len(stack) == 0:    # empty: nothing to give
        print("Underflow")
        return None
    return stack.pop()

shelf = []                 # the stack, empty at the start
for amount in [2400, 3100, 1800, 2750]:
    push(shelf, amount)    # four pushes, room for three
print(shelf)
for turn in range(4):      # four pops, three items
    print(pop_item(shelf))
```

```text title="Output"
Overflow: 2750 not pushed
[2400, 3100, 1800]
1800
3100
2400
Underflow
None
```

The fourth push finds the shelf full: overflow (line 6). The fourth pop finds it empty: underflow (line 12), and the function returns `None`, which line 21 prints.

</div>

## Practice: the stack after these operations

Work each list of operations by hand, from left to right, then open the answer. Write the stack from the bottom to the top, and what each pop, peek, size or "is it empty?" gave, in order. Every answer below was worked by Python.

**1.** Start with an empty stack. Then: `push 5`, `push 8`, `pop`, `push 2`, `push 7`, `pop`.

??? success "Answer"

    The stack: `5`, `2` (the top is `2`). In order, they gave: `8`, `7`.

**2.** Start with an empty stack. Then: `push 'S'`, `push 'M'`, `push 'L'`, `pop`, `pop`, `push 'XL'`.

??? success "Answer"

    The stack: `'S'`, `'XL'` (the top is `'XL'`). In order, they gave: `'L'`, `'M'`.

**3.** Start with the stack `10`, `20`, `30` (bottom to top). Then: `pop`, `pop`, `push 40`, `peek`.

??? success "Answer"

    The stack: `10`, `40` (the top is `40`). In order, they gave: `30`, `20`, `40`.

**4.** Start with an empty stack. Then: `push 2400`, `pop`, `pop`.

??? success "Answer"

    The stack: empty. In order, they gave: `2400`, underflow. The underflow is a pop or a peek on an empty stack: it gives nothing and changes nothing.

**5.** Start with the stack `7` (bottom to top). Then: `push 3`, `push 9`, `size`, `pop`, `peek`.

??? success "Answer"

    The stack: `7`, `3` (the top is `3`). In order, they gave: `3`, `9`, `3`.

**6.** Start with the stack `'K4417'`, `'K2210'` (bottom to top). Then: `push 'K1001'`, `pop`, `pop`, `push 'K3003'`, `peek`.

??? success "Answer"

    The stack: `'K4417'`, `'K3003'` (the top is `'K3003'`). In order, they gave: `'K1001'`, `'K2210'`, `'K3003'`.

**7.** Start with an empty stack. Then: `push 1`, `push 2`, `push 3`, `pop`, `push 4`, `pop`, `pop`, `empty?`.

??? success "Answer"

    The stack: `1` (the top is `1`). In order, they gave: `3`, `4`, `2`, `False`.

**8.** Start with the stack `100`, `200` (bottom to top). Then: `pop`, `pop`, `pop`, `push 300`.

??? success "Answer"

    The stack: `300` (the top is `300`). In order, they gave: `200`, `100`, underflow. The underflow is a pop or a peek on an empty stack: it gives nothing and changes nothing.

**9.** Start with an empty stack. Then: `push 'A'`, `push 'B'`, `push 'C'`, `push 'D'`, `pop`, `pop`, `push 'E'`.

??? success "Answer"

    The stack: `'A'`, `'B'`, `'E'` (the top is `'E'`). In order, they gave: `'D'`, `'C'`.

**10.** Start with an empty stack. Then: `push 5`, `push 10`, `pop`, `push 15`, `push 20`, `pop`, `size`.

??? success "Answer"

    The stack: `5`, `15` (the top is `15`). In order, they gave: `10`, `20`, `2`.

---

*Every output on this page was made by running Python 3.12.0.*
