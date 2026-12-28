# Chapter 1: Python revision 1: Short-answer questions (6)

*Chapter 1 · Questions (online). Two or three marks each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** Differentiate between `/`, `//` and `%`, with an example of each. [2] *(E · 1.6)*

**Answer.** `/` divides and always gives a `float`: `7 / 2` is 3.5. `//` gives the whole number at or below the exact answer: `7 // 2` is 3. `%` gives the remainder that fits with `//`: `7 % 2` is 1.

**Q2.** What is the difference between `=` and `==`? Give an example of each. [2] *(E · 1.6)*

**Answer.** `=` stores a value in a name: `qty = 2`. `==` compares two values and gives `True` or `False`: `qty == 2`. Writing `=` in a condition (`if qty = 2:`) is a syntax error.

**Q3.** What is the difference between `break` and `continue`? [2] *(E · 1.9)*

**Answer.** `break` ends the whole loop at once; the program goes on after the loop. `continue` ends only this iteration; the loop goes on with the next value.

**Q4.** Differentiate between a mutable and an immutable type, with an example of each. [2] *(E · 1.4)*

**Answer.** A mutable value can be changed in place: a list (`cart.append("Cap")`) or a dictionary. An immutable value cannot: an `int`, a `float`, a `str`, a tuple; a change makes a new object (`s = s + "!"`).

**Q5.** Give one example each of a syntax error, a run-time error and a logical error. [3] *(E · 1.10)*

**Answer.** Syntax: `if x > 5` (no colon). Run-time: `print(5 / 0)` (`ZeroDivisionError`). Logical: `avg = a + b / 2` for the average (it should be `(a + b) / 2`).

**Q6.** What is the difference between implicit and explicit conversion? [2] *(E · 1.5)*

**Answer.** Implicit: Python converts by itself, as in `2 + 0.5`, where the `int` 2 becomes 2.0. Explicit: the programmer asks for it with `int()`, `float()`, `str()` or `bool()`, as in `int("42")`.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
