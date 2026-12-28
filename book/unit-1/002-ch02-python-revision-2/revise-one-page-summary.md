# Chapter 2: Python revision 2: one-page summary

*Chapter 2 · Practise and revise. The whole chapter on one page: the ten facts to learn by heart, the "In one line" sentence of every section, the errors and traps of the Spot-the-error table, and what the papers ask. All of it is the book's own text. At the end, the cheat sheets of the five Class XI chapters that this chapter revises.*

## Ten facts for 1-mark answers

- **A slice** takes the start, stops **before** the stop, never fails.
- **A negative start**: `len + start`, then walk.
- **A string method** gives back a new value.
- **`split()`** a list; **`partition()`** a tuple of three.
- **`find()`** −1; **`index()`** `ValueError`.
- **`append()`** one item; **`extend()`** each item.
- **`sort()`** gives `None`; **`sorted()`** a new list.
- **`(25)`** an `int`; **`(25,)`** a tuple.
- **`in` on a dictionary**: the keys only.
- **`randint(a, b)`** includes b; **`randrange(a, b)`** does not.

## Every section in one line

| Section | In one line |
| --- | --- |
| 2.1 Sequences: positions and slices | a string, a list and a tuple number their items forward from 0 and backward from −1; `s[start:stop:step]` takes the start and stops **before** the stop, never gives an `IndexError`, and is of the same type as `s`; with a negative step, turn a negative start into `len + start` and walk left. |
| 2.2 Strings | a string cannot be changed: its methods give back a new value; `capitalize()` makes the rest small, `find()` gives −1 where `index()` fails, `split()` gives a list (with empty strings between neighbouring separators), `partition()` a tuple of three, and `strip("t")` removes characters, not a word. |
| 2.3 Lists | a list can be changed in place; `append()` adds one item, `extend()` each item, `insert(i, x)` at position `i`; `pop()` gives back the item it takes, `remove(x)` takes the first `x`; `sort()` gives back `None`, `sorted()` a new list; `b = a` is two names, `a.copy()` a second list. |
| 2.4 Tuples | a tuple is ordered and cannot be changed; the comma makes it (`(25)` is an `int`, `(25,)` a tuple); `+` and `+=` make a new tuple, and join only tuples; `sorted()` of a tuple is a list; packing, unpacking and the swap work by position. |
| 2.5 Dictionaries | a dictionary finds values by keys, which are unique, immutable and spelt exactly; `d[k]` is a `KeyError` for a missing key, `get()` gives `None` or a default; `in` and a loop look at the keys; `setdefault()` adds only if missing, `update()` adds and changes, `pop(k)` gives back the value, `clear()` empties. |
| 2.6 Modules: `math`, `random` and `statistics` | `import math` needs the dot, `from math import sqrt` does not; `sqrt()` and `pow()` give a `float`; `randint(a, b)` includes b, `randrange(a, b)` does not; possible outputs are found turn by turn, and one impossible item rules an option out; `median()` sorts first, `mode()` gives the most common value. |

## Spot the error

| Wrong | Right | Why | In |
|---|---|---|---|
| ✗ `code[0] = "P"` | ✓ `code = "P" + code[1:]` | a string is immutable (`TypeError`) | 2.2 |
| ✗ `cart = cart + "Cap"` | ✓ `cart = cart + ["Cap"]` | a list joins only a list (`TypeError`) | Q4 |
| ✗ `t.append(5)` | ✓ `t = t + (5,)` | a tuple has no `append()` (`AttributeError`) | 2.4 |
| ✗ `s.index("z")` | ✓ `s.find("z")` | `index()` stops with a `ValueError`; `find()` gives −1 | Q15 |
| ✗ `prices["cap"]` | ✓ `prices.get("cap", 0)` | a missing key is a `KeyError`; keys must match exactly | 2.5 |
| ✗ `for i in range(L, -1, -1):` | ✓ `for i in range(L - 1, -1, -1):` | the last position is `L − 1` (`IndexError`) | Q35 |
| ✗ `x = math.sqrt(49)` | ✓ `import math` | a module is imported before it is used (`NameError`) | 2.6 |
| ✗ `if n % 7 = = 0:` | ✓ `if n % 7 == 0:` | `==` is one operator, without a space | Q36 |
| ✗ `for i in range(5)` | ✓ `for i in range(5):` | a header ends with a colon | Q35, Q36 |
| ✗ `prices = prices.sort()` | ✓ `prices.sort()` | `sort()` gives back `None`: the list is lost | 2.3 |
| ✗ `N = (25)` | ✓ `N = (25,)` | the comma makes a tuple; `(25)` is an `int` | 2.4 |

## What the exam asks

| Topic | Typical question | Marks | How often |
|---|---|:-:|:-:|
| Output of a slice or a method | `print(s[-2::-4])`; `s.split("m")`; `s.partition("by")` | 1 | ★★★ |
| A fact about the types | which type is mutable; `(25)` is an `int`; a tuple plus a list | 1 | ★★★ |
| Possible outputs with `random` | which outputs can a loop with `randint()` print; the least and greatest value | 1–2 | ★★★ |
| Statements with built-in methods | add a key if it is missing; sort a list; count a word in a string | 2 | ★★ |
| Output of a loop over a collection | a string built letter by letter; a dictionary filled in a loop | 2–3 | ★★★ |
| Differentiate | `find()` and `index()`; `append()` and `extend()`; a list and a tuple | 2 | ★ |
| Correct the code | a loop over a list with a wrong `range()` | 2 | ★ |

The stars: ★★★ asked in most papers, ★★ often, ★ sometimes.

## The Class XI cheat sheets

Each chapter that this chapter revises on one A4 page, to print and keep; every example on them was run in Python.

- **[Chapter 12: Strings](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/revise-cheat-sheet/)**
- **[Chapter 13: Lists](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/013-ch13-lists/revise-cheat-sheet/)**
- **[Chapter 14: Tuples](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/014-ch14-tuples/revise-cheat-sheet/)**
- **[Chapter 15: Dictionaries](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/015-ch15-dictionaries/revise-cheat-sheet/)**
- **[Chapter 16: Python modules](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/016-ch16-python-modules/revise-cheat-sheet/)**
