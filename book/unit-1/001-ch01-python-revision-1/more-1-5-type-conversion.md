# Online for 1.5: type conversion

*Chapter 1 · section 1.5. The book has two programs and a table of conversions; this page gives thirty expressions to sort into implicit and explicit, and every conversion that fails, with Python's message*

## Explained: Implicit or explicit?

Thirty expressions. For each, say the type of the answer, and whether a conversion happened by itself (**implicit**: Python turns an `int` or a `bool` into a `float` or a `complex` to match the other operand) or was asked for by a function (**explicit**: `int()`, `float()`, `str()`, `bool()`). Then open the answer. Each answer was made by Python.

**1.** `2 + 0.5`

??? success "Answer"

    `2.5`, a `float`. **Implicit:** the `int` 2 becomes the `float` 2.0.

**2.** `10 / 2`

??? success "Answer"

    `5.0`, a `float`. **No conversion:** `/` always gives a `float`, even for two `int`s.

**3.** `7 * 1.0`

??? success "Answer"

    `7.0`, a `float`. **Implicit:** the `int` 7 becomes 7.0.

**4.** `True + 2`

??? success "Answer"

    `3`, a `int`. **Implicit:** the `bool` `True` counts as the `int` 1.

**5.** `True + True`

??? success "Answer"

    `2`, a `int`. **Implicit:** both `bool`s count as 1.

**6.** `3 + 4`

??? success "Answer"

    `7`, a `int`. **No conversion:** two `int`s give an `int`.

**7.** `9 // 2`

??? success "Answer"

    `4`, a `int`. **No conversion:** two `int`s give an `int`.

**8.** `9.0 // 2`

??? success "Answer"

    `4.0`, a `float`. **Implicit:** the 2 becomes 2.0: `//` with a `float` gives a `float`.

**9.** `7 % 2.0`

??? success "Answer"

    `1.0`, a `float`. **Implicit:** the 7 becomes 7.0.

**10.** `2 ** 3`

??? success "Answer"

    `8`, a `int`. **No conversion:** two `int`s, a positive power: an `int`.

**11.** `2 ** -1`

??? success "Answer"

    `0.5`, a `float`. **No conversion:** a negative power of an `int` gives a `float`.

**12.** `2 ** 0.5`

??? success "Answer"

    `1.4142135623730951`, a `float`. **Implicit:** the 2 becomes 2.0.

**13.** `4 ** 0.5`

??? success "Answer"

    `2.0`, a `float`. **Implicit:** the 4 becomes 4.0: the square root, a `float` even when it is whole.

**14.** `1 + 2j`

??? success "Answer"

    `(1+2j)`, a `complex`. **Implicit:** the `int` 1 becomes the `complex` (1+0j).

**15.** `0.1 + 0.2`

??? success "Answer"

    `0.30000000000000004`, a `float`. **No conversion:** two `float`s (and not exactly 0.3).

**16.** `False * 10`

??? success "Answer"

    `0`, a `int`. **Implicit:** the `bool` `False` counts as 0.

**17.** `3 * "ab"`

??? success "Answer"

    `'ababab'`, a `str`. **No conversion:** an `int` and a `str`: the string is repeated.

**18.** `5 > 3`

??? success "Answer"

    `True`, a `bool`. **No conversion:** a comparison gives a `bool`.

**19.** `5 > 3.0`

??? success "Answer"

    `True`, a `bool`. **Implicit:** the 5 is compared as 5.0; the answer is a `bool`.

**20.** `"5" + "3"`

??? success "Answer"

    `'53'`, a `str`. **No conversion:** two strings are joined, not added.

**21.** `int("5") + 3`

??? success "Answer"

    `8`, a `int`. **Explicit:** `int()` turns the string into 5.

**22.** `float(3)`

??? success "Answer"

    `3.0`, a `float`. **Explicit:** `float()` asks for a `float`.

**23.** `int(7.9)`

??? success "Answer"

    `7`, a `int`. **Explicit:** `int()` drops the part after the point.

**24.** `str(7) + "-"`

??? success "Answer"

    `'7-'`, a `str`. **Explicit:** `str()` turns 7 into "7", so the strings can be joined.

**25.** `bool(0.0)`

??? success "Answer"

    `False`, a `bool`. **Explicit:** `bool()` of zero is `False`.

**26.** `round(7.5)`

??? success "Answer"

    `8`, a `int`. **No conversion:** `round()` of a `float` gives an `int`.

**27.** `abs(-4)`

??? success "Answer"

    `4`, a `int`. **No conversion:** the size of an `int` is an `int`.

**28.** `abs(-4.0)`

??? success "Answer"

    `4.0`, a `float`. **No conversion:** the size of a `float` is a `float`.

**29.** `6 / 3 == 2`

??? success "Answer"

    `True`, a `bool`. **Implicit:** `6 / 3` is 2.0, and 2 is compared as 2.0: equal.

**30.** `1 + True * 2.0`

??? success "Answer"

    `3.0`, a `float`. **Implicit:** `True` counts as 1, then 1 becomes 1.0.

## Explained: Conversions that fail

Every conversion of this kind stops with an error. Read the last line of each message: its first word names the error, and the rest says what Python could not do. A `ValueError` means the type was right but the value was not (a string that holds no whole number); a `TypeError` means the type itself was wrong.

| Expression | Python stops with | Why |
| --- | --- | --- |
| `int("3.5")` | `ValueError: invalid literal for int() with base 10: '3.5'` | a decimal string is not a whole number |
| `int("")` | `ValueError: invalid literal for int() with base 10: ''` | an empty string is no number |
| `int("12a")` | `ValueError: invalid literal for int() with base 10: '12a'` | letters in the string |
| `float("abc")` | `ValueError: could not convert string to float: 'abc'` | no number in the string |
| `int("one")` | `ValueError: invalid literal for int() with base 10: 'one'` | a word, not digits |
| `7 + "-"` | `TypeError: unsupported operand type(s) for +: 'int' and 'str'` | no implicit conversion of a number to a string |
| `"Total " + 499` | `TypeError: can only concatenate str (not "int") to str` | the same, the other way round |
| `int([1, 2])` | `TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'` | a list has no single number |
| `int(None)` | `TypeError: int() argument must be a string, a bytes-like object or a real number, not 'NoneType'` | `None` is no number |
| `"5" * "3"` | `TypeError: can't multiply sequence by non-int of type 'str'` | a string can be repeated only by an `int` |
| `"Ab" * 2.0` | `TypeError: can't multiply sequence by non-int of type 'float'` | repeat by a `float`? |
| `len(499)` | `TypeError: object of type 'int' has no len()` | a number has no length |

## Class XI: Chapter 7, section 7.9

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 7, section 7.9: Type conversion](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/007-ch07-data-types-input-output/more-7-9-conversion/)**. The whole of section 7.9, with more conversions and the questions of that chapter.

## From Class XI

**From the Class XI book:** [its one common mistake](from-class-xi/common-mistakes.md#s1-5) and [its one figure](from-class-xi/figures.md#s1-5) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[See it: Type detective](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/007-ch07-data-types-input-output/see-it-type-detective/)**: type a value and see what `int()`, `float()`, `str()` and `bool()` make of it.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
