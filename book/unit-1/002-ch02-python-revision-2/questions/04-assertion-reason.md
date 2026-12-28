# Chapter 2: Python revision 2: Assertion and reason (8)

*Chapter 2 · Questions (online). One mark each. For each pair, choose: (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** **Assertion (A):** After `s = "Cap"`, the line `s[0] = "T"` stops with an error. **Reason (R):** A string is immutable. *(E · 2.2)*

**Answer.** (a). *Why:* an item of a string cannot be given a new value; make a new string, `s = "T" + s[1:]`.

**Q2.** **Assertion (A):** `L.sort()` gives back the sorted list. **Reason (R):** `sort()` changes the list in place. *(M · 2.3)*

**Answer.** (d). *Why:* A is false: `sort()` gives back `None`, **because** it changes the list itself. `sorted(L)` gives back a new list.

**Q3.** **Assertion (A):** `{[1, 2]: "x"}` stops with an error. **Reason (R):** A key of a dictionary must be of an immutable type. *(M · 2.5)*

**Answer.** (a). *Why:* a list can change, so it cannot be a key; the tuple `(1, 2)` can.

**Q4.** **Assertion (A):** `random.randint(1, 5)` can give 5. **Reason (R):** `random.randrange(1, 5)` can give 5. *(E · 2.6)*

**Answer.** (c). *Why:* `randint()` includes both ends; `randrange()` leaves out the stop, so it gives 1 to 4.

**Q5.** **Assertion (A):** `len("A B")` is 3. **Reason (R):** A space is a character too. *(E · 2.2)*

**Answer.** (a).

**Q6.** **Assertion (A):** `(1, 2) * 2` is `(1, 2, 1, 2)`. **Reason (R):** `*` repeats a sequence. *(E · 2.4)*

**Answer.** (a).

**Q7.** **Assertion (A):** `"S-M-L".split("-")` gives a tuple. **Reason (R):** `partition()` gives a tuple. *(M · 2.2)*

**Answer.** (d). *Why:* `split()` gives a **list**, `['S', 'M', 'L']`; R is true, but it is about another method.

**Q8.** **Assertion (A):** For a missing key `"x"`, `D.get("x")` gives `None`. **Reason (R):** For a missing key, `D["x"]` stops with a `KeyError`. *(M · 2.5)*

**Answer.** (b). *Why:* both are true, but R does not explain A: A is about `get()`, which never stops the program.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
