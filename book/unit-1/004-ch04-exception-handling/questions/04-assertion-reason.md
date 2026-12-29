# Chapter 4: Exception handling: Assertion and reason (6)

*Chapter 4 · Questions (online). One mark each. For each pair, choose: (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question is rewritten from a CBSE paper, that paper are given in brackets. None repeats a question printed in the book.*

**Q1.** **Assertion (A):** With `except Exception:` written before `except ValueError:`, the second handler never runs. **Reason (R):** Python checks the handlers from the top and runs only the first one that matches. *(M · 4.4)*

**Answer.** (a). *Why:* Every `ValueError` is an `Exception`, so the first handler takes it: `general` is printed.

**Q2.** **Assertion (A):** `float("7,5")` throws `ValueError`. **Reason (R):** In a number written for Python, the decimal point is a point, not a comma. *(E · 4.2)*

**Answer.** (a). *Why:* The string is the right type, but `float()` cannot read the comma: `float("7.5")` works.

**Q3.** **Assertion (A):** `finally` is the place to close a file that `try` opened. **Reason (R):** `finally` runs only when an exception was thrown. *(E · 4.5)*

**Answer.** (c). *Why:* R is false: `finally` runs in every case, which is exactly why closing work goes there.

**Q4.** **Assertion (A):** A `try` statement can catch a syntax error in the same program. **Reason (R):** Python reads the whole program before it runs any line of it. *(H · 4.1)*

**Answer.** (d). *Why:* A is false, and R is why: the program stops while being read, so not even the `try` line has run.

**Q5.** **Assertion (A):** `len(5)` throws `TypeError`. **Reason (R):** A number has no length: `len()` needs a string, a list, a tuple or a dictionary. *(E · 4.2)*

**Answer.** (a). *Why:* The type of the value is wrong for `len()`; `len("5")` is 1.

**Q6.** **Assertion (A):** An exception is an error that happens while the program runs. **Reason (R):** Every exception comes from a mistake in the code. *(E · 4.1)*

**Answer.** (c). *Why:* R is false: a user who types a word for a number causes one in code that is correct.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
