# Chapter 7: Stack: Multiple-choice questions (10)

*Chapter 7 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every output was made by running Python.*

**Q1.** Which operation gives the top item of a stack and leaves it there? *(E · 7.2)*

(a) push (b) pop (c) peek (d) size

**Answer.** (c) peek. *Why:* Peek only reads the top (`stack[-1]`); pop takes it off.

**Q2.** A, B and C are pushed in that order; a pop may come between any two pushes. Which order can **not** come off the stack? *(H · 7.2)*

(a) C, B, A (b) A, B, C (c) B, C, A (d) C, A, B

**Answer.** (d) C, A, B. *Why:* For C to come first, A and B must both be on the stack, B above A; so B must come off before A. Python tried every way of mixing the pushes and pops: five orders can come off, and C, A, B is not one of them.

**Q3.** What is the output? *(M · 7.3)*

```python linenums="1"
S = [[]]
print(len(S) == 0)
```

(a) `True` (b) `False` (c) `None` (d) `[]`

**Answer.** (b) `False`. *Why:* `S` holds one item, an empty list; a stack with one item is not empty.

**Q4.** What is the output? *(E · 7.3)*

```python linenums="1"
S = [3, 7]
a = S[-1]
b = S.pop()
print(a == b, len(S))
```

(a) `True 1` (b) `True 2` (c) `False 1` (d) `False 2`

**Answer.** (a) `True 1`. *Why:* Peek and pop give the same top item, 7; only the pop takes it off, so one item is left.

**Q5.** What is the output? *(M · 7.3)*

```python linenums="1"
S = [4, 9]
S.append(S.pop() + 5)
print(S)
```

(a) `[4, 9, 14]` (b) `[4, 14]` (c) `[14]` (d) `[9, 14]`

**Answer.** (b) `[4, 14]`. *Why:* The pop takes 9 off; 9 + 5 = 14 is pushed back in its place.

**Q6.** 1, 2 and 3 are added to an empty list in that order. Which pair of methods makes it a stack, so that 3 comes out first? *(M · 7.3)*

(a) `append()` and `pop(0)` (b) `insert(0, x)` and `pop()` (c) `append()` and `pop()` (d) `append()` and `insert(0, x)`

**Answer.** (c) `append()` and `pop()`. *Why:* Python gave 3 first for `append()` with `pop()` and for `insert(0, x)` with `pop(0)`: both add and take at the same end. `append()` with `pop(0)`, and `insert(0, x)` with `pop()`, gave 1: a queue. (d) has no way to take an item out.

**Q7.** Which test is `True` for the empty stack `st = []` and `False` for any other stack? *(E · 7.3)*

(a) `st == None` (b) `len(st) == 0` (c) `st[0] == 0` (d) `st == 0`

**Answer.** (b) `len(st) == 0`. *Why:* A list is never `None` or `0`, so (a) and (d) are always `False`; `st[0]` on an empty list stops with `IndexError`.

**Q8.** What does `stack[::-1]` do to `stack`? *(E · 7.3)*

(a) reverses it in place (b) makes a new list, top first, and leaves `stack` as it was (c) pops every item (d) stops with an error on an empty stack

**Answer.** (b) makes a new list, top first, and leaves `stack` as it was. *Why:* For `stack = [6, 2, 9]` it gave `[9, 2, 6]`, and `stack` was still `[6, 2, 9]`. On `[]` it gives `[]`.

**Q9.** What is the output? *(E · 7.5)*

```python linenums="1"
S = []
for n in [5, 2, 8]:
    if n > 3:
        S.append(n)
print(S.pop() if S else "Empty")
```

(a) `5` (b) `2` (c) `8` (d) `Empty`

**Answer.** (c) `8`. *Why:* 5 and 8 pass the test; 8 was pushed last, so it is the top.

**Q10.** A stack with room for four items holds four. A push now causes *(E · 7.2)*

(a) underflow (b) overflow (c) a peek (d) nothing: the stack grows

**Answer.** (b) overflow. *Why:* Overflow is a push with no room left. A stack kept in a Python list would grow, but this one has a fixed size of four.

---

*Every output on this page was made by running Python 3.12.0.*
