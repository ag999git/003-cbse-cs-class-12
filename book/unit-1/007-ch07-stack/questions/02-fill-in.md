# Chapter 7: Stack: Fill in the blanks (5)

*Chapter 7 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every output was made by running Python.*

**Q1.** The one end of a stack where items go on and come off is called its ______. *(E · 7.1)*

**Answer.** top. *Why:* The item there is the top item; in a list stack it is `stack[-1]`.

**Q2.** `stack.append(x)` gives back ______. *(E · 7.3)*

**Answer.** `None`. *Why:* `print(stack.append(5))` printed `None`: `append()` changes the list and gives nothing.

**Q3.** A peek on an empty list, `stack[-1]`, stops with `IndexError: ______`. *(M · 7.3)*

**Answer.** `list index out of range`. *Why:* A pop on an empty list gives a different message: `pop from empty list`.

**Q4.** In `stack = [12, 7, 30]`, the item that `pop()` takes is at index ______. *(E · 7.3)*

**Answer.** 2 (or −1). *Why:* The top is the last index, `len(stack) - 1`; Python gave 2.

**Q5.** A list used with `append()` to add and `pop(0)` to take out works as a ______. *(M · 7.3)*

**Answer.** queue. *Why:* The first item added, `T1`, came out first: first in, first out.

---

*Every output on this page was made by running Python 3.12.0.*
