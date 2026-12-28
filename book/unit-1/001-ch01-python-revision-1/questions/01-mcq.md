# Chapter 1: Python revision 1: Multiple-choice questions (12)

*Chapter 1 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** The value of `25 % 7 * 2 ** 2` is: (a) `16` (b) `4` (c) `1` (d) `12` *(M · 1.7)*

**Answer.** (a). *Why:* `2 ** 2` is 4 first; then `25 % 7` is 4 and 4 × 4 is 16, from the left.

**Q2.** The value of `-11 // 4` is: (a) `-2` (b) `-3` (c) `-2.75` (d) `3` *(M · 1.6)*

**Answer.** (b). *Why:* −2.75 goes down to −3.

**Q3.** The value of `-11 % 4` is: (a) `-3` (b) `3` (c) `1` (d) `2` *(H · 1.6)*

**Answer.** (c). *Why:* `-11 // 4` is −3, and −3 × 4 + 1 = −11.

**Q4.** The value of `"" or "Guest"` is: (a) `True` (b) `""` (c) `'Guest'` (d) `False` *(E · 1.6)*

**Answer.** (c). *Why:* An empty string counts as false, so `or` gives back the second operand.

**Q5.** The value of `not 5 > 3 and 2`: (a) `2` (b) `False` (c) `True` (d) `0` *(M · 1.7)*

**Answer.** (b). *Why:* `5 > 3` is `True`; `not True` is `False`; `False and 2` stops at `False`.

**Q6.** `type(9 / 3)` gives: (a) `<class 'int'>` (b) `<class 'float'>` (c) `<class 'str'>` (d) `Error` *(E · 1.5)*

**Answer.** (b). *Why:* `/` always gives a `float`: 3.0.

**Q7.** Which is **not** a keyword of Python? (a) `None` (b) `pass` (c) `print` (d) `elif` *(E · 1.2)*

**Answer.** (c). *Why:* `print` is the name of a built-in function: an identifier.

**Q8.** Which is a valid name? (a) `total-bill` (b) `1st_bill` (c) `bill_1st` (d) `bill 1` *(E · 1.2)*

**Answer.** (c). *Why:* letters, digits and `_`, not starting with a digit.

**Q9.** How many values has `range(3, 20, 4)`? (a) `4` (b) `5` (c) `6` (d) `17` *(E · 1.9)*

**Answer.** (b). *Why:* 3, 7, 11, 15, 19: five values; 23 would pass 20.

**Q10.** `a = [5, 6]`, then `b = a`, then `b = b + [7]`, then `print(a)`. The output is: (a) `[5, 6, 7]` (b) `[5, 6]` (c) `[7]` (d) An error *(H · 1.4)*

**Answer.** (b). *Why:* `b + [7]` makes a **new** list and moves the name `b` to it; `a` still names the old one. (`b.append(7)` would have changed the one list.)

**Q11.** The value of `int("12") + float("1.5")` is: (a) `13.5` (b) `'121.5'` (c) `13` (d) `Error` *(E · 1.5)*

**Answer.** (a). *Why:* Two numbers after the conversions; one is a `float`.

**Q12.** `x = "5"`, then `print(x * 3 + "0")`. The output is: (a) `150` (b) `5550` (c) `15` (d) An error *(M · 1.5)*

**Answer.** (b). *Why:* a string repeated three times, then joined with "0".

---

*Every output and every error message on this page was made by running Python 3.12.0.*
