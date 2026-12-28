---
robots: noindex
---

# From the Class XI book: the common mistakes

*Chapter 2 · From the Class XI book. The common-mistake boxes of the Class XI chapters 12 to 16, which this chapter revises. These are the book's own words, from *Computer Science with Python, Class XI* (Trividya), the first book of this series. A few are lightly edited where the printed box points to a program beside it. A section or chapter number inside a box is one of the Class XI book. They are grouped by the section of this chapter that revises their topic.*

## 2.1 Sequences: positions and slices {#s2-1}

> **Common mistake: thinking that `s[len(s)]` is the last character**
>
> **The wrong idea:** a string of length 14 ends at position 14.
>
> **Why it is wrong:** positions start at 0, so the 14 characters stand at positions 0 to 13. Position 14 does not exist, and `code[14]` stops the program with an `IndexError`.
>
> **The right form:** the last character is `s[len(s) - 1]`, or more simply `s[-1]`.

*Class XI, Chapter 12 (Strings), section 12.2: Positions: indexing.*

> **Common mistake: thinking that a slice past the end is an error**
>
> **The wrong idea:** `code[10:100]` stops the program, as `code[100]` does.
>
> **Why it is wrong:** a position must exist; a slice only marks where to cut, and Python cuts what is there. `code[10:100]` gives `"0499"`.
>
> **The right form:** expect an `IndexError` from a position (`s[n]`), never from a slice (`s[a:b]`).

*Class XI, Chapter 12 (Strings), section 12.6: Slicing.*

## 2.2 Strings {#s2-2}

> **Common mistake: thinking that a backslash is always printed as it is written**
>
> **The wrong idea:** `print("C:\new")` prints `C:\new`.
>
> **Why it is wrong:** `\n` is an escape sequence, so Python prints `C:`, starts a new line, and prints `ew`.
>
> **The right form:** write the backslash twice, `"C:\\new"`, to get one backslash.

*Class XI, Chapter 12 (Strings), section 12.4: Special characters: escape sequences.*

> **Common mistake: thinking that the counter can start inside the loop**
>
> **The wrong idea:** `digits = 0` can go inside the loop, just above the test.
>
> **Why it is wrong:** a line inside the loop runs again on every iteration, so the count goes back to 0 each time; at the end it is 0 or 1, never the real count.
>
> **The right form:** give the counter its first value **before** the loop.

*Class XI, Chapter 12 (Strings), section 12.7: Traversing a string.*

> **Common mistake: thinking that `s.upper()` changes `s`**
>
> **The wrong idea:** after `coupon.upper()`, `coupon` is in capitals.
>
> **Why it is wrong:** a string cannot change; `upper()` makes a new string, and if no name keeps it, it is lost.
>
> **The right form:** `coupon = coupon.upper()`: assign the result.

*Class XI, Chapter 12 (Strings), section 12.8: String methods.*

> **Common mistake: thinking that the last position is `len(w)`**
>
> **The wrong idea:** start the back position with `j = len(w)`.
>
> **Why it is wrong:** for `"madam"`, `len(w)` is 5, and positions run from 0 to 4; the first comparison, `w[0] != w[5]`, stops the program with `IndexError: string index out of range`. One step too far is the commonest mistake with positions.
>
> **The right form:** `j = len(w) - 1`, the last position that exists.

*Class XI, Chapter 12 (Strings), section 12.9: Programs with strings.*

## 2.3 Lists {#s2-3}

> **Common mistake: thinking that `wish = cart` makes a copy**
>
> **The wrong idea:** after `wish = cart`, there are two lists, and changing one leaves the other alone.
>
> **Why it is wrong:** an assignment only ties a second name to the same list; nothing is copied, so every change through one name is seen through the other.
>
> **The right form:** `wish = cart[:]`, `wish = list(cart)` or `wish = cart.copy()`.

*Class XI, Chapter 13 (Lists), section 13.4: Two names and copies.*

> **Common mistake: thinking that changing the loop's name changes the list**
>
> **The wrong idea:** `for p in prices: p = p + 50` adds 50 to every price.
>
> **Why it is wrong:** `p` is a name tied to one item in turn; `p = p + 50` ties `p` to a new number and leaves the list as it was.
>
> **The right form:** loop over the positions and assign to the item: `for i in range(len(prices)): prices[i] = prices[i] + 50`.

*Class XI, Chapter 13 (Lists), section 13.6: Traversing a list.*

> **Common mistake: thinking that a backward loop starts at `len(L)`**
>
> **The wrong idea:** `for i in range(len(c), 0, -1): print(c[i])` prints the list backward.
>
> **Why it is wrong:** its first position is `len(c)`, one past the last item, so the first `c[i]` is an `IndexError`; and it stops before 0, so it would miss the first item anyway.
>
> **The right form:** `for i in range(len(c) - 1, -1, -1):`, from the last position down to 0.

*Class XI, Chapter 13 (Lists), section 13.6: Traversing a list.*

> **Common mistake: thinking that `s = s.sort()` keeps the sorted list**
>
> **The wrong idea:** `s = s.sort()` sorts `s` and keeps it.
>
> **Why it is wrong:** `sort()` sorts the list in place and gives back `None`; the assignment then ties `s` to `None`, and the list is lost.
>
> **The right form:** `s.sort()` on a line by itself, or `s = sorted(s)`.

*Class XI, Chapter 13 (Lists), section 13.7: Functions and methods for lists.*

> **Common mistake: thinking that `remove(2)` removes the item at position 2**
>
> **The wrong idea:** `[5, 2, 9].remove(2)` removes `9`, the item at position 2.
>
> **Why it is wrong:** `remove()` takes a **value**: it removes the first item equal to 2, giving `[5, 9]`.
>
> **The right form:** to remove by position, use `pop(2)` or `del L[2]`.

*Class XI, Chapter 13 (Lists), section 13.7: Functions and methods for lists.*

> **Common mistake: thinking that "the smallest so far" can start at 0**
>
> **The wrong idea:** start with `small = 0`, as a total starts.
>
> **Why it is wrong:** with the prices `[499, 299, 1299]`, no price is smaller than 0, so `small` stays 0, which is not a price at all. (A largest that starts at 0 fails in the same way for a list of negative numbers.)
>
> **The right form:** start both at the first item, `small = prices[0]`. An empty list has no first item, and no smallest: `min([])` is a `ValueError`.

*Class XI, Chapter 13 (Lists), section 13.10: Programs with lists.*

## 2.4 Tuples {#s2-4}

> **Common mistake: thinking that a tuple can be named `tuple`**
>
> **The wrong idea:** `tuple = (1, 2, 3)` is a good name for a tuple.
>
> **Why it is wrong:** `tuple` is the name of Python's function `tuple()`. After `tuple = (1, 2, 3)`, the name is tied to a tuple instead (Chapter 6: a name is tied to one value at a time), and a later `tuple("abc")` stops with `TypeError: 'tuple' object is not callable`: a tuple cannot be called like a function. The same happens with `list`, `str`, `max` and the other names of functions.
>
> **The right form:** a name that says what the tuple holds: `sizes`, `order`, `marks`.

*Class XI, Chapter 14 (Tuples), section 14.2: Creating a tuple.*

> **Common mistake: thinking that `t += (4,)` changes the tuple**
>
> **The wrong idea:** after `t = (1, 2, 3)` and `t += (4,)`, the same tuple has a fourth item, so a tuple can change after all.
>
> **Why it is wrong:** for a tuple, `t += (4,)` means `t = t + (4,)`: `+` makes a new tuple `(1, 2, 3, 4)`, and the name `t` is moved to it. The old tuple `(1, 2, 3)` is unchanged; a second name tied to it still shows three items.
>
> **The right form:** say "`t` now names a new tuple", not "the tuple changed".

*Class XI, Chapter 14 (Tuples), section 14.4: A tuple cannot change.*

> **Common mistake: thinking that `sorted(t)` gives a tuple**
>
> **The wrong idea:** `s = sorted((3, 1, 2))` makes `s` the tuple `(1, 2, 3)`.
>
> **Why it is wrong:** `sorted()` always gives back a **list**, whatever it sorts: `s` is `[1, 2, 3]`.
>
> **The right form:** `s = tuple(sorted((3, 1, 2)))` gives the tuple `(1, 2, 3)`.

*Class XI, Chapter 14 (Tuples), section 14.5: Functions and methods.*

> **Common mistake: thinking that numbers read with `input()` are numbers**
>
> **The wrong idea:** `prices = prices + (input("Price: "),)` keeps prices.
>
> **Why it is wrong:** `input()` always gives a **string** (Chapter 7). A tuple of strings looks almost the same when printed, but `sum()` of it stops with a `TypeError`, and `max(("9", "10"))` gives `'9'`, because strings are compared character by character, and `"9"` comes after `"1"`.
>
> **The right form:** convert each value as it is read: `int(input("Price: "))`.

*Class XI, Chapter 14 (Tuples), section 14.9: Programs with tuples.*

## 2.5 Dictionaries {#s2-5}

> **Common mistake: thinking that `in` searches the values**
>
> **The wrong idea:** `299 in prices` asks whether some item costs 299.
>
> **Why it is wrong:** on a dictionary, `in` looks only at the keys. `299` is not a key, so the answer is `False`, though the cap costs 299.
>
> **The right form:** `299 in prices.values()` for a value; `"Cap" in prices` for a key.

*Class XI, Chapter 15 (Dictionaries), section 15.3: Reading a value.*

> **Common mistake: thinking that `update()` and `clear()` give back the dictionary**
>
> **The wrong idea:** `prices = prices.update(new)` or `prices = prices.clear()` keeps the changed dictionary in `prices`.
>
> **Why it is wrong:** both change the dictionary in place and give back `None`; the assignment then ties `prices` to `None`, and the dictionary is lost.
>
> **The right form:** call them on their own line: `prices.update(new)`, `prices.clear()`.

*Class XI, Chapter 15 (Dictionaries), section 15.4: Changing a dictionary.*

> **Common mistake: thinking that `max(prices)` gives the dearest item**
>
> **The wrong idea:** `max(prices)` is the item with the highest price.
>
> **Why it is wrong:** `max()` compares the keys, the item names, as strings, and gives the last in alphabetical order, `'T-shirt'`.
>
> **The right form:** `max(prices.values())` for the highest price; a loop over `prices.items()` for its item.

*Class XI, Chapter 15 (Dictionaries), section 15.6: Functions on a dictionary.*

> **Common mistake: thinking that `counts[ch] = counts[ch] + 1` works for a new character**
>
> **The wrong idea:** the first `g` gets the count 1 by itself.
>
> **Why it is wrong:** `counts[ch]` on the right reads a key that is not there yet: `KeyError: 'g'`.
>
> **The right form:** test `if ch in counts:` first, as in `count.py`, or use `counts.get(ch, 0) + 1`.

*Class XI, Chapter 15 (Dictionaries), section 15.9: Programs with dictionaries.*

## 2.6 Modules {#s2-6}

> **Common mistake: thinking that `math.sqrt()` still works after `from math import sqrt`**
>
> **The wrong idea:** `from math import sqrt` imports the module `math` as well.
>
> **Why it is wrong:** it adds only the name `sqrt` to the program; the name `math` is not added, so `math.sqrt(16)` is `NameError: name 'math' is not defined`.
>
> **The right form:** write `sqrt(16)` after `from math import sqrt`, or `math.sqrt(16)` after `import math`.

*Class XI, Chapter 16 (Python modules), section 16.2: Importing a module.*

> **Common mistake: thinking that `math.pi` is a function**
>
> **The wrong idea:** `math.pi()`, with brackets, like `math.sqrt(16)`.
>
> **Why it is wrong:** `pi` is a value, a float; brackets call a function, and a float cannot be called: `TypeError: 'float' object is not callable`.
>
> **The right form:** `math.pi` and `math.e` without brackets; `math.sqrt(16)` with them.

*Class XI, Chapter 16 (Python modules), section 16.4: The `math` module.*

> **Common mistake: thinking that `floor()` just drops the fraction**
>
> **The wrong idea:** `math.floor(-7.99)` is −7, as `int(-7.99)` is.
>
> **Why it is wrong:** `floor()` goes **down** the number line, and down from −7.99 is −8; `int()` goes towards 0.
>
> **The right form:** for negative numbers, `floor()` and `int()` differ: `math.floor(-7.99)` is −8, `int(-7.99)` is −7.

*Class XI, Chapter 16 (Python modules), section 16.4: The `math` module.*

> **Common mistake: thinking that `randint(1, 6)` stops before 6, like `range(1, 6)`**
>
> **The wrong idea:** `randint(1, 6)` gives 1 to 5.
>
> **Why it is wrong:** `randint()` includes **both** ends; it is `randrange()` that leaves the end out, as `range()` does.
>
> **The right form:** `randint(1, 6)` for a dice (1 to 6); `randrange(1, 7)` gives the same numbers.

*Class XI, Chapter 16 (Python modules), section 16.5: The `random` module.*

> **Common mistake: thinking that one run of the program answers the question**
>
> **The wrong idea:** run the program, and the option it prints is the answer.
>
> **Why it is wrong:** one run shows one pair of values; the question asks about every pair that **could** happen, and usually two options are possible.
>
> **The right form:** list each variable's range (step 1), then test each option against it (step 3).

*Class XI, Chapter 16 (Python modules), section 16.6: "What possible outputs?".*

> **Common mistake: thinking that `high + 1` grows each time round the loop**
>
> **The wrong idea:** on the first pass the loop goes up to `high`, on the second up to `high + 1`, and so on, so later passes reach further.
>
> **Why it is wrong:** `low` and `high` are picked once, in lines 3 and 4, and `range(low, high + 1)` is worked out once, when the loop starts. The `+ 1` only makes the range include `high`, because `range()` stops before its end.
>
> **The right form:** the loop runs for `i` = `low`, `low + 1`, …, `high`, and nothing else changes.

*Class XI, Chapter 16 (Python modules), section 16.6: "What possible outputs?".*

> **Common mistake: thinking that `median()` takes the middle of the list as it is written**
>
> **The wrong idea:** `statistics.median([12, 7, 15])` is 7, the middle item.
>
> **Why it is wrong:** the median is the middle of the **sorted** values, 7, 12, 15; `median()` sorts first.
>
> **The right form:** `statistics.median([12, 7, 15])` is 12.

*Class XI, Chapter 16 (Python modules), section 16.7: The `statistics` module.*


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, Class XI* (Trividya).

---

*Copied from the Class XI book. Every program on this page was run again in Python 3.12.0, and each value written beside a `print()` is what it printed; where a box says what an expression gives, Python worked it out again.*
