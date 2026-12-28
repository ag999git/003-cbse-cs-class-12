---
robots: noindex
---

# From the Class XI book: the Exam Bytes

*Chapter 2 · From the Class XI book. The Exam Bytes of the Class XI chapters 12 to 16, which this chapter revises. These are the book's own words, from *Computer Science with Python, Class XI* (Trividya), the first book of this series. A few are lightly edited where the printed box points to a program beside it. A section or chapter number inside a box is one of the Class XI book. They are grouped by the section of this chapter that revises their topic.*

## 2.1 Sequences: positions and slices {#s2-1}

**1.** **Count before you write.** With step 1, `s[a:b]` has b − a characters: `"COMPUTER"[2:6]` is `'MPUT'`, 4 characters. If your answer has a different number, look again at the stop.

*Class XI, Chapter 12 (Strings), section 12.6: Slicing.*

**2.** **Backward, one or two at a time.** `s[::-1]` is the whole string reversed; `s[::-2]` takes every second character from the end. For `s = "Computer"`: `s[::-1]` is `'retupmoC'` and `s[::-2]` is `'rtpo'`. Questions on slices ask both.

*Class XI, Chapter 12 (Strings), section 12.7: Traversing a string.*

**3.** **`L[len(L)]` is always an `IndexError`.** The last position is `len(L) - 1`, one less than the count, and `L[-len(L)]` is the first item: for a list `cart` of three items, `cart[2]` is the last and `cart[-3]` the first.

*Class XI, Chapter 13 (Lists), section 13.2: Positions and slices.*

**4.** **A slice never gives an error.** `(10, 20, 30)[5:9]` is `()`, the empty tuple, although position 5 does not exist; the position alone, `(10, 20, 30)[5]`, stops with `IndexError: tuple index out of range`.

*Class XI, Chapter 14 (Tuples), questions with answers.*

## 2.2 Strings {#s2-2}

**5.** **Which types are immutable?** Of the types you have met, `int`, `float`, `bool`, `str` and `tuple` are immutable; `list` and `dict` are mutable (Chapter 7).

*Class XI, Chapter 12 (Strings), section 12.4: Special characters: escape sequences.*

**6.** **A loop over `s` cannot change `s`.** In `for ch in s:`, giving `ch` a new value changes only `ch`; to get a changed string, build a new one, as Program 1 of 12.9 does.

*Class XI, Chapter 12 (Strings), section 12.7: Traversing a string.*

**7.** **`print()` or the shell?** `print("Hi")` shows `Hi`, without quotes; the shell shows the string `"Hi"` as `'Hi'`. In a "predict the output" answer, write what `print()` shows.

*Class XI, Chapter 12 (Strings), quick practice: objective questions.*

**8.** **`isupper()`, not `ch.upper() == ch`.** `"5".upper() == "5"` is `True`, because a digit has no capital, but `"5".isupper()` is `False`: to test for a capital letter, use `isupper()`.

*Class XI, Chapter 12 (Strings), questions with answers.*

**9.** **A digit in a string is not a number.** `"7" * 2` is `"77"` and `"7" + "1"` is `"71"`; turn it into a number first: `int("7") * 2` is 14.

*Class XI, Chapter 12 (Strings), questions with answers.*

**10.** **`ord()` takes one character, `chr()` one whole number.** `ord("A")` is 65 and `chr(65)` is `"A"`; `ord("AB")` gives `TypeError: ord() expected a character, but string of length 2 found`.

*Class XI, Chapter 12 (Strings), questions with answers.*

**11.** **`elif` when the kinds cannot overlap.** A character is a capital, a small letter or a digit, never two of these; with `elif`, Python stops testing at the first true test, so each character is counted once.

*Class XI, Chapter 12 (Strings), questions with answers.*

**12.** **`startswith()` matches capitals exactly.** `"Online".startswith("on")` is `False`; to ignore capitals, make the string small first: `s.lower().startswith("on")`.

*Class XI, Chapter 12 (Strings), questions with answers.*

**13.** **`split()` or `split(" ")`?** With nothing in the brackets, `split()` treats any run of spaces as one cut: `"a  b".split()` is `['a', 'b']`. With `" "` it cuts at every single space, so two spaces leave an empty piece: `"a  b".split(" ")` is `['a', '', 'b']`. To read words, write `split()`.

*Class XI, Chapter 13 (Lists), questions with answers.*

## 2.3 Lists {#s2-3}

**14.** **A `while` loop moves only if you move it.** `while i < len(L):` needs `i = i + 1` inside the loop: without it, `i` stays 0 and the loop never ends. A `for` loop moves to the next item by itself.

*Class XI, Chapter 13 (Lists), section 13.6: Traversing a list.*

**15.** **`len()` is a function, not a method.** Write `len(L)`; `L.len()` stops the program with `AttributeError: 'list' object has no attribute 'len'`.

*Class XI, Chapter 13 (Lists), section 13.7: Functions and methods for lists.*

**16.** **A list has no `find()`.** `find()` is a string method; for a list use `index()`, and test with `in` first: `[1, 2].index(5)` is `ValueError: 5 is not in list`.

*Class XI, Chapter 13 (Lists), section 13.7: Functions and methods for lists.*

**17.** **`count()` counts whole items.** `[[1, 2], 1].count(1)` is 1: the 1 inside the inner list is not an item of the outer list, as with `in` in section 13.5.

*Class XI, Chapter 13 (Lists), section 13.7: Functions and methods for lists.*

**18.** **`del` is a statement, not a function.** It gives nothing back, so `x = del L[0]` stops the program with `SyntaxError: invalid syntax`. To keep the item as you remove it, write `x = L.pop(0)`.

*Class XI, Chapter 13 (Lists), section 13.7: Functions and methods for lists.*

**19.** **A row is a list too.** `marks[1].append(70)` adds an item to row 1 only; `marks.append(["Dev", 70, 81])` adds a whole new row, a fourth inner list.

*Class XI, Chapter 13 (Lists), section 13.8: Nested lists.*

**20.** **Rows first.** For a table `marks`, `len(marks)` counts the **rows** and `len(marks[0])` the items of row 0; `marks[1][2]` is row 1, item 2, never column 1, row 2.

*Class XI, Chapter 13 (Lists), section 13.8: Nested lists.*

**21.** **Four programs to know well.** The syllabus names them: the maximum, minimum and mean of a list, linear search, and the frequency of each item. They are Programs 1 to 3 of section 13.10, and the papers ask them for 3 or 4 marks.

*Class XI, Chapter 13 (Lists), section 13.10: Programs with lists.*

**22.** **A mean needs `/`, not `//`.** `73 / 7` is 10.428…, but `73 // 7` is 10: a mean worked out with `//` loses its decimal part.

*Class XI, Chapter 13 (Lists), section 13.10: Programs with lists.*

**23.** **A search that stops, and one that does not.** With `break`, a linear search ends at the **first** match, as `index()` does: 15 is found at position 2 of `[12, 7, 15, 9, 15, 4, 11]`. Without `break`, every item is looked at, and a program can print every position where the value appears (2 and 4).

*Class XI, Chapter 13 (Lists), section 13.10: Programs with lists.*

**24.** **Even and odd positions.** `range(0, len(L), 2)` gives the even positions 0, 2, 4 …; `range(1, len(L), 2)` the odd ones. The slice `L[::2]` gives the items at the even positions as a new list, `L[1::2]` those at the odd ones.

*Class XI, Chapter 13 (Lists), questions with answers.*

**25.** **Positions backwards.** `range(len(L) - 1, -1, -1)` gives the positions from the last down to 0: for a list of 4 items, 3, 2, 1, 0. The stop is -1 because the stop itself is never reached; `range(3, 0, -1)` stops at 1.

*Class XI, Chapter 13 (Lists), questions with answers.*

**26.** **Write a printed list exactly.** Python prints a list in square brackets, with a comma and a space between items and strings in single quotes: `[1, 2]`, `['S', 'M']`. A "predict the output" answer is written the same way.

*Class XI, Chapter 13 (Lists), questions with answers.*

## 2.4 Tuples {#s2-4}

**27.** **Four programs to know well.** The syllabus asks for four tuple programs: the largest, smallest and mean; a linear search; the frequency of each item; and reading values into a tuple. All four are in section 14.9.

*Class XI, Chapter 14 (Tuples), section 14.2: Creating a tuple.*

**28.** **NCERT's own form.** After `t = (1, 2, 3, [8, 9])`, the line `t[3][1] = 10` works: `t[3]` is the list, and `[1] = 10` changes the **list**, not the tuple. `t` is now `(1, 2, 3, [8, 10])`.

*Class XI, Chapter 14 (Tuples), section 14.4: A tuple cannot change.*

**29.** **The old values are used.** In `x, y = y, x + 2` the right side is worked out first, with the old `x`: after `x, y = 4, 2` it gives `x` the value 2 and `y` the value 6, not 4.

*Class XI, Chapter 14 (Tuples), section 14.7: Nested tuples.*

**30.** **Three names too.** After `a, b, c = 1, 2, 3`, the line `c, b, a = a, b, c` makes `a` 3 and `c` 1.

*Class XI, Chapter 14 (Tuples), questions with answers.*

**31.** **An inner tuple is one item.** For `marks = ((70, 80, 75), (60, 65, 90))`, two students with three marks each, `len(marks)` is 2, not 6, and `sum(marks[0])` is 225, the first student's total; `sum(marks)` would be a `TypeError`.

*Class XI, Chapter 14 (Tuples), summarise · visualise · remember.*

## 2.5 Dictionaries {#s2-5}

**32.** **The key comes before the colon.** In `{"Cap": 299}`, `"Cap"` is the key and 299 the value: `prices["Cap"]` gives 299, but `prices[299]` looks for a key 299 and stops with `KeyError: 299`.

*Class XI, Chapter 15 (Dictionaries), section 15.1: Why a dictionary?.*

**33.** **1, 1.0 and True are one key.** They are equal (`1 == 1.0 == True`), so `{1: "a", 1.0: "b", True: "c"}` is `{1: 'c'}`: one pair, the first form of the key and the last value.

*Class XI, Chapter 15 (Dictionaries), section 15.3: Reading a value.*

**34.** **`in` on a view.** `"Cap" in prices.keys()` is the same test as `"Cap" in prices`. To ask about a value, ask the values view: `149 in prices.values()` is `True`, while `149 in prices` is `False`.

*Class XI, Chapter 15 (Dictionaries), section 15.5: Traversing a dictionary.*

**35.** **103 is not "103".** In `marks = {103: ("Riya", 91)}` the key is the number 103: `marks["103"]` looks for a string and stops with `KeyError: '103'`. Keys read with `input()` are strings: convert them with `int()` first.

*Class XI, Chapter 15 (Dictionaries), section 15.8: Records as values.*

**36.** **Two different counts.** After Program 1 of Class XI section 15.9, which counts the characters of `review = "good fit good price"` in a dictionary `counts`, `len(counts)` is 11, the number of **different** characters; `sum(counts.values())` is 19, the number of **all** the characters, the same as `len(review)`.

*Class XI, Chapter 15 (Dictionaries), section 15.9: Programs with dictionaries.*

**37.** **A space is a character too.** In the same program, `counts[" "]` is 3: the review has three spaces. To leave them out, test `if ch != " ":` before counting.

*Class XI, Chapter 15 (Dictionaries), section 15.9: Programs with dictionaries.*

**38.** **Two empty dictionaries.** `{}` and `dict()` are equal, and `len({})` is 0.

*Class XI, Chapter 15 (Dictionaries), quick practice: objective questions.*

**39.** **`sorted()` never gives a dictionary.** `sorted({"b": 2, "a": 1})` is the list `['a', 'b']`. For the pairs in key order, `sorted(d.items())` gives a list of tuples.

*Class XI, Chapter 15 (Dictionaries), questions with answers.*

**40.** **Values in the order of their keys.** `list(d.values())` lists the values in the order in which their keys were added: `[299, 349]` for `{"Cap": 299, "Belt": 349}`.

*Class XI, Chapter 15 (Dictionaries), questions with answers.*

**41.** **`d[0]` is not "the first pair".** A dictionary has no positions: on `{"Cap": 299}`, `d[0]` looks for the key 0 and stops with `KeyError: 0`. The first key is `list(d)[0]`.

*Class XI, Chapter 15 (Dictionaries), questions with answers.*

**42.** **`get()` only reads; `setdefault()` may add.** After `d.get("Hat", 0)`, `d` is unchanged; after `d.setdefault("Hat", 0)`, `d` has a new pair `"Hat": 0`. Both give back 0.

*Class XI, Chapter 15 (Dictionaries), questions with answers.*

**43.** **Two ways to copy.** `d.copy()` and `dict(d)` both make a new dictionary with the same pairs; `e = d` makes none, only a second name.

*Class XI, Chapter 15 (Dictionaries), questions with answers.*

**44.** **Two loops, one output.** `for k in d: print(k, d[k])` and `for k, v in d.items(): print(k, v)` print the same lines: NCERT shows both ways of going through a dictionary.

*Class XI, Chapter 15 (Dictionaries), questions with answers.*

## 2.6 Modules {#s2-6}

**45.** **Items on one line.** `print(x, end="#")` puts a `#` after each item instead of a new line, so a loop prints its items side by side, `S#M#L#`. Read the `end=` and `sep=` of every `print()` before you choose an option.

*Class XI, Chapter 16 (Python modules), section 16.6: "What possible outputs?".*

**46.** **An int or a float?** `math.ceil(4.2)` is the int 5 and `math.floor(4.7)` the int 4; but `math.sqrt(16)`, `math.pow(2, 3)` and `math.fabs(-4)` are the floats 4.0, 8.0 and 4.0. When a question asks for the output, write 4.0, not 4: Python prints a float with its `.0`.

*Class XI, Chapter 16 (Python modules), section 16.6: "What possible outputs?".*

**47.** **`ceil()` and `floor()` of a whole number.** `math.ceil(5)` and `math.floor(5)` are both 5: there is nothing to go up or down to. `math.ceil(5.0)` is also the int 5, not 5.0.

*Class XI, Chapter 16 (Python modules), section 16.7: The `statistics` module.*

**48.** **`math.sin(math.pi)` is not 0.0.** It prints `1.2246467991473532e-16`, a tiny float: `math.pi` is only close to π, as floats are close to their values (Chapter 7). Expect such tiny numbers in trigonometry outputs.

*Class XI, Chapter 16 (Python modules), section 16.7: The `statistics` module.*

**49.** **Each function in its own module.** After `import math`, `math.randint(1, 6)` stops with `AttributeError: module 'math' has no attribute 'randint'`: `randint()` is in `random`. Learn which module holds each name (Figure 16.1 of the Class XI book).

*Class XI, Chapter 16 (Python modules), questions with answers.*

**50.** **Give one list, not separate numbers.** `statistics.mean(4, 8)` stops with `TypeError: mean() takes 1 positional argument but 2 were given`; write `statistics.mean([4, 8])`. The same holds for `median()` and `mode()`.

*Class XI, Chapter 16 (Python modules), questions with answers.*

**51.** **A tie in `mode()`.** `statistics.mode([1, 1, 2, 2])` is 1: when two values are equally common, the one met first wins (Python 3.8 and later).

*Class XI, Chapter 16 (Python modules), summarise · visualise · remember.*

**52.** **`from` adds no module name.** After `from math import sqrt`, `math.sqrt(4)` is a `NameError`: write `sqrt(4)`.

*Class XI, Chapter 16 (Python modules), summarise · visualise · remember.*


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, Class XI* (Trividya).

---

*Copied from the Class XI book. Every program on this page was run again in Python 3.12.0, and each value written beside a `print()` is what it printed; where a box says what an expression gives, Python worked it out again.*
