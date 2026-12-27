# Chapter 3: Functions: True or false (8)

*Chapter 3 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** A function must be defined before it is called. *(E · 3.3)*

**Answer.** True. *Why:* When the call runs, the `def` must already have run, or the name is not known: `NameError`.

**Q2.** A line written after `return` in the same block runs when the function ends. *(E · 3.7)*

**Answer.** False. *Why:* `return` ends the function at once; the line never runs.

**Q3.** A header in which every parameter has a default, such as `def f(a=1, b=2):`, is correct. *(M · 3.6)*

**Answer.** True. *Why:* No default comes before a non-default; `f()` gives 3.

**Q4.** A function can read a global variable without the `global` statement. *(E · 3.8)*

**Answer.** True. *Why:* `global` is needed only to assign to it.

**Q5.** A function can return only one value. *(E · 3.7)*

**Answer.** False. *Why:* `return a, b` returns two values, as one tuple.

**Q6.** A change made with `append()` to a list parameter is seen by the caller. *(M · 3.9)*

**Answer.** True. *Why:* The parameter and the caller's name refer to one list.

**Q7.** If a function adds 1 to its number parameter, the caller's variable also grows by 1. *(M · 3.9)*

**Answer.** False. *Why:* A number cannot be changed: `n = n + 1` makes a new number for the local name; the caller still has 3.

**Q8.** `print()` and `return` do the same job in a function. *(E · 3.7)*

**Answer.** False. *Why:* `print()` shows a value; `return` sends it back to the caller, who can store or use it.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
