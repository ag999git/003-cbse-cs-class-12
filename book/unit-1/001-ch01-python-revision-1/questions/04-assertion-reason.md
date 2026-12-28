# Chapter 1: Python revision 1: Assertion and reason (8)

*Chapter 1 · Questions (online). One mark each. For each pair, choose: (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** **Assertion (A):** `-7 // 2` gives −4. **Reason (R):** `//` goes down the number line to the whole number at or below the exact answer. *(M · 1.6)*

**Answer.** (a). *Why:* −3.5 goes down to −4, as R says.

**Q2.** **Assertion (A):** `2 ** 3 ** 2` is 512. **Reason (R):** `**` is worked out from the left. *(M · 1.7)*

**Answer.** (c). *Why:* A is true because `**` goes from the **right**: `3 ** 2` is 9, then `2 ** 9`.

**Q3.** **Assertion (A):** `0 and 1 / 0` gives 0 without an error. **Reason (R):** `and` does not work out its second operand when the first counts as false. *(M · 1.6)*

**Answer.** (a). *Why:* the short-circuit: the division is never done.

**Q4.** **Assertion (A):** `range(1, 5)` includes 5. **Reason (R):** The stop of a range is left out. *(E · 1.9)*

**Answer.** (d). *Why:* A is false (1 to 4); R is true and is the reason A is false.

**Q5.** **Assertion (A):** `10 / 5` gives 2.0. **Reason (R):** `/` always gives a `float`. *(E · 1.6)*

**Answer.** (a).

**Q6.** **Assertion (A):** A string can be changed in place. **Reason (R):** `"Cap" * 2` gives `"CapCap"`. *(E · 1.4)*

**Answer.** (d). *Why:* A is false (a string is immutable); R is true, but it is about repetition.

**Q7.** **Assertion (A):** `int(input())` should be used when a number is typed. **Reason (R):** `input()` always returns a string. *(E · 1.3)*

**Answer.** (a).

**Q8.** **Assertion (A):** A logical error is found by Python before the program runs. **Reason (R):** A program with a logical error runs to its end. *(E · 1.10)*

**Answer.** (d). *Why:* Python cannot find a logical error at all; only testing can. R is true.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
