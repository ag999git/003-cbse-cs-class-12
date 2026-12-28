# Chapter 2: Python revision 2: Multiple-choice questions (12)

*Chapter 2 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** `t = (10, 20)`, `l = [30]`, then `print(t + l)`. What happens? (a) `[10, 20, 30]` (b) `(10, 20, 30)` (c) An error: a tuple cannot be joined with a list (d) `((10, 20), [30])` *(E · 2.4 · Based on: CBSE sample paper 2026–27)*

**Answer.** (c). *Why:* `+` joins two sequences only when they are of the same type; turn one into the other first, as in `t + tuple(l)`. Python says `TypeError: can only concatenate tuple (not "list") to tuple`.

**Q2.** `a = (5, 6)`, `b = a`, `a += (7,)`, then `print(a == b)`. The output is: (a) `True` (b) `False` (c) `(5, 6, 7)` (d) An error *(M · 2.4 · Based on: CBSE sample paper 2024–25)*

**Answer.** (b). *Why:* a tuple cannot change, so `a += (7,)` makes a **new** tuple `(5, 6, 7)` and moves the name `a` to it; `b` still names `(5, 6)`.

**Q3.** `L = ["Tee"]`, `M = ["Cap", "Bag"]`, `L.extend(M)`, then `print(L)`. The output is: (a) `['Tee', ['Cap', 'Bag']]` (b) `['Tee', 'Cap', 'Bag']` (c) `['Cap', 'Bag', 'Tee']` (d) `None` *(E · 2.3 · Based on: CBSE 2026 (supplementary))*

**Answer.** (b). *Why:* `extend()` adds the items of `M` one by one at the end; `append(M)` would have added the list as one item.

**Q4.** What is the output of `print("Diamond Ring Combo".split("m"))`? (a) `['Dia', 'm', 'ond Ring Co', 'm', 'bo']` (b) `('Dia', 'ond Ring Co', 'bo')` (c) `['Dia', 'ond Ring Co', 'bo']` (d) `['Dia', 'ond Ring Combo']` *(E · 2.2 · Based on: CBSE 2025 (supplementary))*

**Answer.** (c). *Why:* every `m` is a cut, and the cuts are not kept; `split()` always gives a list.

**Q5.** What is the output of `print("Pressed shirts".split("s"))`? (a) `['Pre', 'ed ', 'hirt']` (b) `['Pre', '', 'ed ', 'hirt', '']` (c) `['Pre', '', 'ed ', 'hirt']` (d) `['Pre', 's', 's', 'ed ', 's', 'hirt', 's']` *(H · 2.2 · Based on: CBSE sample paper 2025–26)*

**Answer.** (b). *Why:* two `s` side by side leave an empty string between them, and the `s` at the very end leaves one after it.

**Q6.** `stock = {"Tee": 5, "Cap": 0}`, then `print("Bag" in stock, "Cap" in stock)`. The output is: (a) `False True` (b) `True True` (c) `False False` (d) `0 1` *(E · 2.5 · Based on: CBSE 2026 (supplementary))*

**Answer.** (a). *Why:* `in` asks about the **keys**: `"Bag"` is not a key; `"Cap"` is, even though its value is 0.

**Q7.** `D = {"T01": 499, "T02": 799}`, then `for k in D: print(k, end="#")`. The output is: (a) `T01#T02#` (b) `499#799#` (c) `T01,499#T02,799#` (d) `T01#499#T02#799#` *(E · 2.5 · Based on: CBSE 2025)*

**Answer.** (a). *Why:* a loop over a dictionary takes its keys, in the order they were put in.

**Q8.** What is the type of the value of `len([4, 5, 6]) / 3`? (a) `float` (b) `int` (c) `list` (d) `None` *(E · 2.3 · Based on: CBSE sample paper 2026–27)*

**Answer.** (a). *Why:* `len()` gives the `int` 3, but `/` always gives a `float`: 1.0.

**Q9.** What is the output of `print(list("Cap") + ["!"])`? (a) `['Cap', '!']` (b) `['C', 'a', 'p', '!']` (c) `Cap!` (d) An error *(E · 2.3)*

**Answer.** (b). *Why:* `list()` of a string makes one item of each character.

**Q10.** `kit = ("Box", ["Pen"])`, `kit[1].append("Ink")`, then `print(kit)`: (a) An error: a tuple cannot change (b) `('Box', ['Pen', 'Ink'])` (c) `('Box', ['Pen'])` (d) `['Box', ['Pen', 'Ink']]` *(H · 2.4)*

**Answer.** (b). *Why:* the tuple keeps the same two items; the list inside it is mutable, and `append()` changes that list.

**Q11.** `d = {"a": 1}`, `d.update({"a": 5, "b": 2})`, then `print(d)`: (a) `{'a': 1, 'b': 2}` (b) `{'a': 5, 'b': 2}` (c) `{'a': 1, 'a': 5, 'b': 2}` (d) `None` *(M · 2.5)*

**Answer.** (b). *Why:* for a key already there, `update()` changes the value; a new key is added.

**Q12.** After `import math`, what does `print(math.ceil(-2.5), math.floor(-2.5))` show? (a) `-2 -3` (b) `-3 -2` (c) `-3 -3` (d) `-2 -2` *(M · 2.6)*

**Answer.** (a). *Why:* `ceil()` goes up the number line (to −2), `floor()` goes down (to −3).

---

*Every output and every error message on this page was made by running Python 3.12.0.*
