---
robots: noindex
---

# Chapter 7: Stack: one-page summary

*Chapter 7 · Practise and revise. The whole chapter on one page: the ten points to learn by heart, the "In one line" sentences, the operations in Python, the steps of the 3-mark answer, the messages, and what the papers ask. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 7.*

## Ten points to learn by heart

- **Stack:** a linear data structure; items added and removed at one end, the **top**.
- **LIFO:** last in, first out.
- **Push** adds at the top; **pop** removes the top item and gives it; **peek** only reads it.
- **Underflow:** pop or peek on an empty stack; **overflow:** push on a full stack.
- A list stack grows: no overflow while there is memory.
- **Push:** `stack.append(x)`; **pop:** `stack.pop()`; **peek:** `stack[-1]`.
- **Empty?** `len(stack) == 0` (or `not stack`, or `stack == []`), before every pop and peek.
- `pop()` on `[]`: `IndexError: pop from empty list`.
- **From the top:** `for item in stack[::-1]:`.
- `append()` with `pop(0)` is a **queue**, not a stack.

## In one line

| Section | In one line |
| --- | --- |
| 7.1 Data structures and the stack | a data structure keeps data with its own operations; a stack adds and removes only at its top, so the last item in is the first out (LIFO). |
| 7.2 The operations | push puts an item on the top, pop takes the top item off and gives it, peek only looks; a pop or peek on an empty stack is underflow, a push on a full stack overflow. |
| 7.3 A stack with a list | a list is a stack when only its end is used: `append()` pushes, `pop()` pops, `stack[-1]` peeks, `len(stack) == 0` asks "is it empty?" before every pop and peek, and `stack[::-1]` displays from the top. |
| 7.4 The stack as functions | the papers' stack is a few small functions: push with `append()`, pop after the empty test, display top first; the stack is passed to each function or kept as a global list, which `append()` and `pop()` change without `global`. |
| 7.5 The papers' programs | a 3-mark stack answer is a push that goes through the data and appends what passes the test, and a pop that tests for empty and then pops and displays, pops and returns, or only displays, with the question's own message. |


## The operations of a stack kept in a list (Table 7.4)

| Operation | In Python | What it gives |
|---|---|---|
| Push `x` | `stack.append(x)` | `None`; `x` is the new top |
| Pop | `stack.pop()` | the top item, which is taken off (`IndexError` on `[]`) |
| Peek | `stack[-1]` | the top item, which stays (`IndexError` on `[]`) |
| Is it empty? | `len(stack) == 0` | `True` or `False` |
| Size | `len(stack)` | the number of items |
| Display from the top | `stack[::-1]` | a new list, top first; `stack` is not changed |

## The 3-mark stack answer in steps (Figure 7.6)

**Push the items that pass a test:**

1. `def` with the name the question gives; the stack and the data as parameters only if the question names them.
2. Another item? A `for` loop over the list, the string or the dictionary.
3. Does it pass the test? `if`, with the field: `rec[1] > 1000`, `d[key] >= 90`.
4. `append()` the item, the fields asked, or the key; back to step 2.
5. End when no item is left.

**Pop until empty, then the message:**

1. `def` with the name the question gives.
2. Is the stack empty? `while stack:` goes on while it is not.
3. `print(stack.pop())`; back to step 2.
4. When it is empty, the message, once.
5. End.

For "pop one and return it", step 2 is an `if`, step 3 is `return stack.pop()`, and step 4 the message.

## The messages

**Write each message exactly as the question spells it:** "Stack Empty", "Underflow", 'EMPTY STACK'. The schemes give a half mark to the empty test with its message.

## What the exam asks

| Topic | Typical question | Marks | How often |
|---|---|:-:|:-:|
| The stack program | Push the items that pass a test; pop them with "Stack Empty" or "Underflow"; display from the top | 3 | ★★★ |
| List methods of a stack | Which statement raises an exception; which method takes two arguments | 1 | ★★ |
| The stack and its operations | Two characteristics of a stack; underflow; the stack after some operations | 1–2 | ★ |
| A stack program to complete | Fill in the blanks of push and pop | 4–5 | ★ |

The stars: ★★★ asked in most papers, ★★ often, ★ sometimes.

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 7.
