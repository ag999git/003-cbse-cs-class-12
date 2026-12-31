# Chapter 7: Stack: questions

*Chapter 7 · Questions (online). 60 questions with answers, by type: "More are online, sorted by type", as the book says before its own questions. None repeats a question printed in the book.*

| Page | Questions |
| --- | :-: |
| [Multiple-choice questions](01-mcq.md) | 10 |
| [Fill in the blanks](02-fill-in.md) | 5 |
| [True or false](03-true-false.md) | 6 |
| [Assertion and reason](04-assertion-reason.md) | 6 |
| [Short-answer questions](05-short-answer.md) | 5 |
| [Predict the output](06-predict-the-output.md) | 10 |
| [Find and correct the errors](07-find-the-errors.md) | 6 |
| [Write the stack functions](08-write-the-stack-functions.md) | 12 |
| **All** | **60** |


Every CBSE paper of 2023–24 to 2026–27 asks a 3-mark stack question (Table 7.10 of the book), so *Write the stack functions* has the most questions, each in a paper's shape with new data and a new test, and *Predict the output* comes next: output questions on `append()` and `pop()` are the 1- and 2-mark kind. In the pages of programs the answer is folded: write yours first, then open it. More tasks in the papers' shapes are on [Practise: the 3-mark stack question](../practise-the-3-mark-stack-question.md).

## Change one thing

Each row changes one line of a program of the book. Say what will happen, then open the answer: the changed program was run.

**1.** *A global stack* (the book's program). In `print(big_orders.pop())`, write `print(big_orders.pop(0))`.

??? success "Answer"

    ```text title="Output"
    [2400, 3100, 2750]
    2400
    3100
    2750
    Stack Empty
    ```

    *What happened:* The bottom comes off first: 2400, 3100, 2750, the order they were pushed. That is a queue.

**2.** *A global stack* (the book's program). In `while big_orders:`, write `if big_orders:`.

??? success "Answer"

    ```text title="Output"
    [2400, 3100, 2750]
    2750
    Stack Empty
    ```

    *What happened:* An `if` runs once: one pop, and then "Stack Empty" is printed although two items are still on the stack.

**3.** *A global stack* (the book's program). Indent `print("Stack Empty")` four more spaces, so that it is inside the loop above it.

??? success "Answer"

    ```text title="Output"
    [2400, 3100, 2750]
    2750
    Stack Empty
    3100
    Stack Empty
    2400
    Stack Empty
    ```

    *What happened:* Inside the loop, the message follows every item, and it is wrong the first two times.

**4.** *Push from a dictionary and a string* (the book's program). In `if sizes_left[size] < 3:`, write `if sizes_left[size] <= 4:`.

??? success "Answer"

    ```text title="Output"
    ['S', 'M', 'XL']
    ['E', 'a', 'e', 'u']
    ```

    *What happened:* S, with 4 left, now passes too; it comes first because the keys are gone through in order.

**5.** *Test first* (the book's program). In `return stack.pop()`, write `print(stack.pop())`.

??? success "Answer"

    ```text title="Output"
    7
    None
    Underflow
    None
    ```

    *What happened:* The item is printed inside the function, which then returns nothing: the caller prints `None` after 7.

**6.** *Reverse a string with a stack* (the book's program). In `backwards = backwards + stack.pop()`, write `backwards = stack.pop() + backwards`.

??? success "Answer"

    ```text title="Output"
    STACK
    Kurta
    ```

    *What happened:* Each popped letter now goes in front, which turns the order back again: the word comes out as it went in.

**7.** *Matching parentheses with a stack* (the book's program). In `return len(stack) == 0`, write `return True`. Then add the line `print(brackets_match("(()"))`.

??? success "Answer"

    ```text title="Output"
    ( push ['(']
    ( push ['(', '(']
    ) pop  ['(']
    ( push ['(', '(']
    ) pop  ['(']
    ) pop  []
    True
    ( push ['(']
    ) pop  []
    ) nothing to pop
    False
    ( push ['(']
    ( push ['(', '(']
    ) pop  ['(']
    True
    ```

    *What happened:* The book's two expressions give the same answers, so the change hides; one more call, on `(()`, shows it: a `(` left open now gives `True`.

**8.** *The list as a stack* (the book's program). In `orders.append(1800)`, write `orders.insert(0, 1800)`.

??? success "Answer"

    ```text title="Output"
    [1800, 2400, 3100]
    3100
    3
    3100
    [1800, 2400]
    False
    ```

    *What happened:* 1800 goes to the bottom, not the top: the peek and the pop now give 3100.

## The 60-second recall

Say the twelve answers aloud in a minute, then open the fold to check.

1. What does LIFO stand for?
2. Which end of a list is the top of a stack?
3. Push with which method?
4. What does a push give back?
5. Pop with which method?
6. Peek with what?
7. What is underflow?
8. What error does `pop()` on `[]` raise?
9. The test before every pop?
10. Display from the top without deleting?
11. Where does "Stack Empty" go in a pop-all?
12. `append()` with `pop(0)` makes what?

??? success "The answers"

    1. last in, first out
    2. the end: `stack[-1]`
    3. `append()`
    4. `None`
    5. `pop()`, with no index
    6. `stack[-1]`
    7. a pop or a peek on an empty stack
    8. `IndexError`
    9. `len(stack) == 0`
    10. `for item in stack[::-1]:`
    11. after the `while` loop, once
    12. a queue

---

*Every output on this page was made by running Python 3.12.0.*
