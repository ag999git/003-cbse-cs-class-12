# Chapter 2: Python revision 2: True or false (8)

*Chapter 2 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** `"abc" < "abd"` is `True`. *(E · 2.2)*

**Answer.** True: the first two characters are equal, and `"c"` comes before `"d"`.

**Q2.** `[1, 2] == [2, 1]` is `True`. *(E · 2.3)*

**Answer.** False: two lists are equal only when their items are equal **in order**.

**Q3.** After `d = {"a": 1}`, `d.keys()[0]` gives `"a"`. *(H · 2.5)*

**Answer.** False: a dictionary has no positions; Python says `TypeError: 'dict_keys' object is not subscriptable`. `list(d.keys())[0]` would give `"a"`.

**Q4.** `statistics.mean([2, 4, 9])` is 5. *(E · 2.6)*

**Answer.** True: (2 + 4 + 9) / 3 = 5.

**Q5.** `"Sale".find("s")` is 0. *(M · 2.2)*

**Answer.** False: it is −1. The string has a capital `S`, and `find()` matches capitals exactly.

**Q6.** `max("apple", "Bat")` is `"apple"`. *(H · 2.2)*

**Answer.** True: strings are compared by their characters' codes, and every small letter comes after every capital: `"a"` (97) is greater than `"B"` (66).

**Q7.** `(5,)` is a tuple, but `(5)` is not. *(E · 2.4)*

**Answer.** True: the comma makes the tuple; `(5)` is the number 5 in brackets.

**Q8.** `math.sqrt(16)` is the `int` 4. *(E · 2.6)*

**Answer.** False: `math.sqrt()` always gives a `float`: `4.0`.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
