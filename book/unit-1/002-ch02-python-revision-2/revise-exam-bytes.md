# Chapter 2: Python revision 2: the Exam Bytes

*Chapter 2 · Practise and revise. The Exam Bytes of the chapter in one place, and the Spot-the-error table: the errors the correct-the-code questions hide, and the traps of the 1-mark outputs. Read them the evening before the paper.*

**1.** *(section 2.1)* **Turn a negative start into a forward one first.** In a slice with a negative step, rewrite the start as `len + start` before you count: in `"WinterSale"` (10 characters), `[-3::-3]` starts at 7. Most wrong options of the paper come from counting from the wrong end.

**2.** *(section 2.2)* **Count the brackets in the options.** `split()` gives a list, `[...]`; `partition()` gives a tuple, `(...)`; `find()` and `count()` give a number; `strip()`, `replace()` and the case methods give a string, printed without quotes. One option of each kind is usually offered.

**3.** *(section 2.3)* **`append()` adds one item, always.** `L.append([4, 5])` makes `len(L)` one bigger, not two; `L.extend([4, 5])` makes it two bigger. A paper that asks for "the elements of L2 at the end of L1" wants `L1.extend(L2)`.

**4.** *(section 2.5)* **`setdefault()` adds only when the key is missing.** "Add the pair `'RNo': 12` if the key is not present", in one statement, is `D1.setdefault("RNo", 12)`. `D1["RNo"] = 12` would also replace a value that is already there.

**5.** *(section 2.5)* **`len()` of a dictionary counts pairs.** `len({"S": 2, "M": 5})` is 2, not 4 and not 7. `max()` and `sorted()` work on the keys too: `max({"S": 2, "M": 5})` is `'S'`, the key that comes last in alphabetical order.

**6.** *(section 2.6)* **Check all four options.** "Identify the correct possible output(s)" may have more than one right option, and "which will NOT be displayed" asks for the impossible ones. Test every option against the ranges, turn by turn, and write each one that passes.

**7.** *(the questions)* **Write a list as Python prints it.** Keep the brackets, the commas and the space after each comma: `[4, 6, 4, 8, 5, 12, 7]`. Strings inside a list keep their quotes, `['Ira', 'Sam']`; a string printed alone has none.

**8.** *(the questions)* **`sep=` goes between the items; `end=` comes after the last.** `print(17, 15, sep="$")` prints `17$15` and then a new line; `print(17, end="$")` prints `17$` and stays on the same line.

## Spot the error

Cover the right-hand columns and correct each line yourself first.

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
