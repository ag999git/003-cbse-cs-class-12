# Chapter 2: Python revision 2: Differentiate (6)

*Chapter 2 · Questions (online). Two marks each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** Differentiate between a list and a tuple, with an example of each. [2] *(E · 2.3, 2.4)*

**Answer.** A list is mutable: its items can be changed, added or taken away in place (`L = [1, 2]`, then `L[0] = 5`). A tuple is immutable: `t = (1, 2)`, then `t[0] = 5` stops with a `TypeError`. A list is written in square brackets, a tuple in round brackets (or with commas alone).

**Q2.** Differentiate between `sort()` and `sorted()`. [2] *(E · 2.3)*

**Answer.** `L.sort()` is a method of a list: it sorts that list in place and gives back `None`. `sorted(x)` is a function: it takes any sequence (a list, a tuple, a string) and gives back a **new** sorted list, leaving `x` as it was: `sorted([3, 1, 2])` is `[1, 2, 3]`.

**Q3.** Differentiate between `pop()` and `remove()` for a list, with an example. [2] *(M · 2.3)*

**Answer.** For `M = [5, 2, 9, 2]`: `M.pop(2)` takes away the item at **position** 2 and gives it back (9); `M.remove(2)` takes away the first item **equal to** 2 and gives back `None`, leaving `[5, 9, 2]`. `pop()` with no position takes the last item.

**Q4.** Differentiate between `del L` and `L.clear()`. [2] *(M · 2.3)*

**Answer.** `L.clear()` empties the list: `L` is still there, as `[]`. `del L` takes away the **name** `L`: a later `print(L)` stops with a `NameError`. (`del L[i]` takes away one item.)

**Q5.** Differentiate between `split()` and `partition()`, with an example. [2] *(M · 2.2)*

**Answer.** For `s = "S-M-L"`: `s.split("-")` cuts at **every** `-` and gives a list, `['S', 'M', 'L']`; `s.partition("-")` cuts at the **first** `-` only and gives a tuple of three strings, the separator kept: `('S', '-', 'M-L')`.

**Q6.** Differentiate between `d["Hat"]` and `d.get("Hat")` for a dictionary `d` without the key `"Hat"`. [2] *(E · 2.5)*

**Answer.** `d["Hat"]` stops the program with `KeyError: 'Hat'`. `d.get("Hat")` gives `None`, and `d.get("Hat", 0)` gives the default 0; neither changes `d`.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
