# Chapter 7: Stack: Assertion and reason (6)

*Chapter 7 · Questions (online). One mark each. For each pair, choose: (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every output was made by running Python.*

**Q1.** **Assertion (A):** The practical's `pop_item()` gives `None` for an empty stack. **Reason (R):** A list's own `pop()` gives `None` when the list is empty. *(M · 7.4)*

**Answer.** (c). *Why:* R is false: `[].pop()` stops with `IndexError: pop from empty list`. `pop_item()` gives `None` because it tests first and `return None` is its own line.

**Q2.** **Assertion (A):** `brackets_match("((a)")` returns `False`. **Reason (R):** One `(` is still on the stack when no character is left. *(E · 7.5)*

**Answer.** (a). *Why:* The last line returns `len(stack) == 0`, which is `False` with one `(` left.

**Q3.** **Assertion (A):** A stack kept in a Python list can underflow. **Reason (R):** A Python list has no fixed size. *(M · 7.2)*

**Answer.** (b). *Why:* Both are true, but R explains why a list stack cannot overflow; underflow comes from popping an empty list.

**Q4.** **Assertion (A):** `S = S.append(5)` pushes 5 and keeps the stack. **Reason (R):** `append()` gives back `None`. *(E · 7.3)*

**Answer.** (d). *Why:* A is false: `S` became `None`, and the stack was lost. R is true, and it is why A is false.

**Q5.** **Assertion (A):** `for x in S[::-1]:` with `print(x)` shows the stack from the top and leaves it whole. **Reason (R):** A slice makes a new list. *(E · 7.3)*

**Answer.** (a). *Why:* The loop reads the reversed copy; `S` itself is never changed.

**Q6.** **Assertion (A):** In a pop-all function, "Stack Empty" is printed after the `while` loop, not inside it. **Reason (R):** The message should appear once, when no item is left. *(E · 7.5)*

**Answer.** (a). *Why:* Inside the loop it would follow every item.

---

*Every output on this page was made by running Python 3.12.0.*
