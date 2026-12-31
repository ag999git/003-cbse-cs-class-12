# Chapter 7: Stack: True or false (6)

*Chapter 7 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every output was made by running Python.*

**Q1.** State whether the following statement is True or False: For a stack that is not empty, `stack[-1]` and `stack.pop()` give the same item. *(E · 7.3)*

**Answer.** True. *Why:* Both give the top; only `pop()` takes it off.

**Q2.** State whether the following statement is True or False: After two pops of a stack of two items, the stack is `None`. *(E · 7.3)*

**Answer.** False. *Why:* It is still a list, an empty one: Python printed `[] False`.

**Q3.** State whether the following statement is True or False: `while stack:` stops as soon as the stack is empty. *(E · 7.4)*

**Answer.** True. *Why:* An empty list counts as false; the loop popped three items and stopped.

**Q4.** State whether the following statement is True or False: `S.append(1, 2)` pushes two items in one step. *(M · 7.3)*

**Answer.** False. *Why:* `append()` takes one item: `TypeError: list.append() takes exactly one argument (2 given)`.

**Q5.** State whether the following statement is True or False: A function that pushes onto a global list must say `global` first. *(M · 7.4)*

**Answer.** False. *Why:* `append()` changes the list the name already holds; `global` is needed only to give the name a new value.

**Q6.** State whether the following statement is True or False: The item at the bottom of a stack is the earliest pushed of the items on it. *(E · 7.2)*

**Answer.** True. *Why:* Every later item went on above it; after `"A"`, `"B"`, `"C"` and one pop, the bottom is still `A`.

---

*Every output on this page was made by running Python 3.12.0.*
