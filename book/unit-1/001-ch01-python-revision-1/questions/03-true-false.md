# Chapter 1: Python revision 1: True or false (6)

*Chapter 1 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** `5 == 5.0` is `True`. *(E · 1.6)*

**Answer.** True: the values are equal, though the types differ.

**Q2.** `"10" < "9"` is `True`. *(M · 1.6)*

**Answer.** True: strings are compared letter by letter, and "1" comes before "9".

**Q3.** `bool("False")` is `False`. *(M · 1.5)*

**Answer.** False: it is a string with five letters, so it counts as true.

**Q4.** `3 ** 2 ** 0` is 1. *(H · 1.7)*

**Answer.** False: `**` goes from the right: `2 ** 0` is 1, and `3 ** 1` is 3.

**Q5.** A tuple is mutable. *(E · 1.4)*

**Answer.** False: a tuple cannot be changed in place; a list can.

**Q6.** A syntax error stops the program before its first line runs. *(E · 1.10)*

**Answer.** True: Python checks the whole program first.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
