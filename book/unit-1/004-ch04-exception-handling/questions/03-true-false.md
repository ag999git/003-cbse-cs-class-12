# Chapter 4: Exception handling: True or false (8)

*Chapter 4 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question is rewritten from a CBSE paper, that paper are given in brackets. None repeats a question printed in the book.*

**Q1.** State whether the following statement is True or False: An `except` clause may be written without the name of any exception. *(E · 4.4 · Based on: CBSE 2024)*

**Answer.** True. *Why:* A bare `except:` is correct Python; it catches every exception, so it must come last.

**Q2.** State whether the following statement is True or False: The same program, unchanged, can stop with an exception when it is run once and not when it is run again. *(M · 4.1 · Based on: CBSE sample paper 2023–24)*

**Answer.** True. *Why:* An exception can depend on what the user types: `bill / friends` works for `4` and stops the program for `0`. The code has no syntax error either time.

**Q3.** State whether the following statement is True or False: A `try` statement can find a logical error, such as a wrong formula for a discount. *(E · 4.1 · Based on: CBSE 2026)*

**Answer.** False. *Why:* A logical error throws nothing: the program runs and gives a wrong answer, so there is nothing to catch.

**Q4.** State whether the following statement is True or False: When no line of `try` fails, every `except` block is skipped. *(E · 4.3)*

**Answer.** True. *Why:* A handler runs only when its exception is thrown. With `x = 1 / 1`, only `else` (the `else` line) is printed.

**Q5.** State whether the following statement is True or False: In a `try` block, the lines after the line that failed are skipped. *(E · 4.3)*

**Answer.** True. *Why:* In `print("one")`, `print(1 / 0)`, `print("two")`, the output is `one`, then the handler: `two` is never printed.

**Q6.** State whether the following statement is True or False: The `finally` block is skipped when an `except` block has caught the exception. *(E · 4.5 · Based on: CBSE sample paper 2024–25)*

**Answer.** False. *Why:* `finally` runs in every case: with a division by 0 caught, the output is `caught, finally`.

**Q7.** State whether the following statement is True or False: `finally` runs even when the function returns from inside `try`. *(M · 4.5)*

**Answer.** True. *Why:* `finally` runs before the function hands its value back: `finally` is printed, then `sent`.

**Q8.** State whether the following statement is True or False: `7 % 0` throws `ZeroDivisionError`. *(E · 4.2)*

**Answer.** True. *Why:* The remainder also divides; so do `/` and `//`.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
