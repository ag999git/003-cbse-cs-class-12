# Chapter 2: Python revision 2: Fill in the blanks (6)

*Chapter 2 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** `len({"S": 1, "M": 2, "S": 3})` gives ______. *(M · 2.5)*

**Answer.** `2`: a key can appear only once, so the second `"S"` replaces the first value.

**Q2.** `"banana".count("an")` gives ______. *(E · 2.2)*

**Answer.** `2`: `count()` counts parts that do not overlap.

**Q3.** `sorted("cab")` gives ______. *(M · 2.3)*

**Answer.** `['a', 'b', 'c']`: `sorted()` always gives back a **list**.

**Q4.** The dictionary method that gives back the value of a key, or a default value when the key is missing, without changing the dictionary, is ______. *(E · 2.5)*

**Answer.** `get()`.

**Q5.** `random.randrange(2, 10, 3)` can give ______, ______ or ______. *(M · 2.6)*

**Answer.** `2`, `5` or `8`: from 2 in steps of 3, the stop 10 left out.

**Q6.** `("S",) * 3` gives ______. *(E · 2.4)*

**Answer.** `('S', 'S', 'S')`: `*` repeats a tuple.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
