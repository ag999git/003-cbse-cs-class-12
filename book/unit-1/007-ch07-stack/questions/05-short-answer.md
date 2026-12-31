# Chapter 7: Stack: Short-answer questions (5)

*Chapter 7 · Questions (online). Two marks each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every output was made by running Python.*

**Q1.** What does LIFO mean? Show it with three pushes and the pops that follow. [2] *(E · 7.1)*

**Answer.** **LIFO** is *last in, first out*: the item pushed last is the first one popped, because a stack is reached only at its top. Pushed as Cap, Belt, Scarf, the items come off as Scarf, Belt, Cap.

```python linenums="1"
# LIFO: three pushes, then three pops
bag = []
for item in ["Cap", "Belt", "Scarf"]:
    bag.append(item)  # pushed in this order
while bag:
    print(bag.pop())  # the last one in comes out first
```

```text title="Output"
Scarf
Belt
Cap
```

**Q2.** Write the Python lines for push, pop and peek on a list `bag` used as a stack, and say what each gives. [2] *(E · 7.3)*

**Answer.** `bag.append(x)` pushes and gives `None`; `bag.pop()` takes the top off and gives it; `bag[-1]` gives the top and leaves it on.

```python linenums="1"
bag = [2400, 3100]
print(bag.append(1800))  # push: gives None
print(bag[-1])           # peek: the top, which stays
print(bag.pop())         # pop: the top, taken off
print(bag)
```

```text title="Output"
None
1800
1800
[2400, 3100]
```

**Q3.** Why must a pop function test for an empty stack? Show what happens without the test, and name two ways to guard the pop. [2] *(M · 7.3)*

**Answer.** Popping an empty list is underflow: Python stops the program with `IndexError`, so nothing after it runs. Guard it by testing first (`if len(bag) == 0:` and a message) or by `try` with `except IndexError:`.

```python linenums="1"
# without the test, a pop on an empty stack stops the program
bag = []
print(bag.pop())  # no test first
print("this line never runs")
```

```text title="Output and error"
Error on line 3:
IndexError: pop from empty list
```

**Q4.** Name three uses of a stack in software, and say what is pushed in each. [2] *(E · 7.1)*

**Answer.** The **Back** button pushes each screen you open; **Undo** pushes each change you make; checking **brackets** pushes each `(` of an expression. In each, the newest item is the one needed first.

**Q5.** Differentiate between a stack and a queue, with the list methods of each. [2] *(M · 7.1)*

**Answer.** A **stack** adds and removes at one end, so the last in is the first out (LIFO): `append()` and `pop()`. A **queue** adds at one end and removes from the other, so the first in is the first out (FIFO): `append()` and `pop(0)`. The queue is not in this year's syllabus.

```python linenums="1"
# the same three print jobs: a stack, then a queue
jobs = ["J1", "J2", "J3"]
stack, queue = list(jobs), list(jobs)
print(stack.pop(), queue.pop(0))  # J3 and J1
```

```text title="Output"
J3 J1
```

---

*Every output on this page was made by running Python 3.12.0.*
