---
robots: noindex
---

# Chapter 7: Stack: the Exam Bytes

*Chapter 7 · Practise and revise. The 13 Exam Bytes and the 7 Quick checks of the chapter in one place, in the order of the book. Read them the evening before the paper; for a Quick check, answer before you read the answer. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 7.*

## 7.2 The operations

**1.** *(Quick check)* After step 7 of Figure 7.1, a pop and then a peek: what does each give? **Answer.** The pop gives 3100; the peek then gives 2400, the new top, and leaves it on the stack.

**2.** **"Two characteristics of a stack"** (a 2-mark question): items are added and removed at one end only, the top; and it follows LIFO, so the last item pushed is the first popped.

## 7.3 A stack with a list

**3.** **Push and pop at the same end.** `append()` with `pop(0)` takes the **oldest** item, not the newest: that is a queue (first in, first out), not a stack. CBSE 2026's marking scheme also accepted `insert(0, x)` with `pop(0)`, the top at the front; this book always keeps the top at the end.

**4.** *(Quick check)* What do the three tests give for `stack = [0]`? **Answer.** `False`, `False`, `False`: `[0]` holds one item, a zero, so it is not empty; so do `[None]` and `[[]]`.

**5.** **`S = S.append(x)` loses the stack.** `append()` changes the list and gives `None`, so `S` becomes `None`. Write `S.append(x)` on its own line; the same goes for `S = S.pop()`, which leaves only the item.

**6.** *(Quick check)* `stack = [4]`. What do two calls of `pop_item(stack)` give, in either program? **Answer.** `4`, then `None` after printing `Underflow`: the first call takes the only item.

## 7.4 The stack as functions

**7.** **A string has no `pop()`.** A string cannot change, so its letters are pushed onto a list and popped from there: `"STACK".pop()` stops with `AttributeError: 'str' object has no attribute 'pop'`.

**8.** **`pop()` or `pop(i)`?** `pop()` takes the last item, the top; `pop(i)` takes the item at index `i`. Both give the item back and raise `IndexError` if there is none. A stack uses only `pop()`.

## 7.5 The papers' programs

**9.** **Read the test in the question's words.** "More than 500" is `> 500`; "at least 500" is `>= 500`; "less than" is `<`; "at most" is `<=`. A value on the boundary, such as 500 itself, decides the mark.

**10.** *(Quick check)* For `{"S": 4, "M": 0}` and the test `< 3`, which push of Table 7.8 gives `[0]`? **Answer.** `low.append(sizes_left[size])`: it pushes the value, not the key.

**11.** *(Quick check)* What does `brackets_match(")(")` return? **Answer.** `False`: the first `)` finds the stack empty, before any `(` is pushed.

**12.** *(Quick check)* What does `brackets_match("(()")` return, and at which step of Figure 7.5? **Answer.** `False`, at step 10: one `(` is still on the stack when no character is left.

**13.** **`int()` first.** `input()` gives a string, and `"2400" > 2000` stops with `TypeError`.

## Exam Corner: model answers

**14.** *(Quick check)* (1) Which step of Figure 7.6's pop half is `while stack:`? (2) Which step of its push half changes for a dictionary? (3) For "pop one and return it", what replaces the loop? **Answer.** (1) Step 2. (2) Step 2: the loop goes over the keys, and step 3 tests `d[key]`. (3) An `if`: one test, one `return stack.pop()`.

## Quick practice: objective questions

**15.** **A record is one item.** `stack.append(("Stride", 8, 2499))` pushes one tuple, not three values: `len(stack)` grows by one, and one `pop()` gives the whole record back.

## Questions with answers

**16.** **Bottom on the left.** Write a stack as a Python list, bottom first: in `[10, 30]`, 30 is the top. If a question draws the stack another way, say which end is the top.

**17.** **Comment your code.** In the practical, documentation is 20% of the program's marks; in the theory paper, a short comment on each function helps the examiner follow your answer.

**18.** **A test in one line.** `1000 <= n <= 9999` is `1000 <= n and n <= 9999`: Python reads the two comparisons together, so "between 1000 and 9999" is one test.

**19.** **Words, not letters.** `sentence.split()` gives a list of words, so a stack of the words reverses their order and keeps each word as it is; a stack of the letters reverses the letters too (section 7.4).

**20.** **The size check.** For "the stack after these operations", count: the size at the end is the size at the start, plus the pushes, minus the pops that worked. A pop on an empty stack is underflow and takes nothing off.


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 7.
