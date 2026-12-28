# Chapter 1: Python revision 1: one-page summary

*Chapter 1 · Practise and revise. The whole chapter on one page: the ten facts to learn by heart, the "In one line" sentence of every section, the twelve traps of the 1-mark outputs, and what the papers ask. All of it is the book's own text. At the end, the cheat sheets of the six Class XI chapters that this chapter revises.*

## Ten facts for 1-mark answers

- **Five tokens**: keyword, identifier, literal, operator, punctuator.
- **A name**: letters, digits, `_`; no digit first; not a keyword.
- **74 / 74.0**: `int` / `float`; `/` always gives a `float`.
- **`input()`**: always a `str`.
- **`b = a`**: two names, one object.
- **Mutable**: list, dict. **Immutable**: int, float, str, tuple.
- **`//`** goes down: `-7 // 2` is −4.
- **Power, from the right**: `2 ** 3 ** 2` is 512.
- **`and` / `or`**: give back the deciding operand.
- **`range(a, b)`**: from `a`, stops before `b`.

## Every section in one line

| Section | In one line |
| --- | --- |
| 1.2 Tokens | Python reads a line as tokens: keywords (reserved, all in small letters except `True`, `False`, `None`), identifiers (letters, digits and `_`, not starting with a digit, not a keyword), literals (values), operators and punctuators. |
| 1.3 Data types, input and output | every value has a type (`int`, `float`, `complex`, `bool`, `str`, `list`, `tuple`, `dict`, `NoneType`), shown by `type()`; 74 is an `int` and 74.0 a `float`; `print()` puts `sep` (a space) between its items and `end` (a new line) after them; `input()` always returns a `str`. |
| 1.4 Names and objects | a name is a label tied to an object, not a box. `b = a` ties a second label to **the same** object. A mutable object (a list, a dictionary) can be changed in place, and every name tied to it sees the change; an immutable object (a number, a string, a tuple) is never changed: a new object is made and the name moves to it. `==` compares values; `is` asks whether two names share one object. |
| 1.5 Type conversion | Python converts `int` to `float` by itself when the two are mixed, and `/` always gives a `float` (implicit); `int()`, `float()`, `str()` and `bool()` convert when you ask (explicit); `int("3.5")` is a `ValueError` and a number plus a string is a `TypeError`. |
| 1.6 Operators | `/` gives a `float`; `//` goes down; `%` is the remainder that fits with `//`; `**` is power; `and` and `or` give back the operand that decided, and stop early; `=` stores, `==` compares, and `=+` is not `+=`. |
| 1.7 Precedence and evaluation | brackets, then `**` (from the right), then the unary minus, then `*` `/` `//` `%`, then `+` `-`, then the comparisons, then `not`, `and`, `or`; on one step, from the left; write the expression again after every operator. |
| 1.8 Conditions | an `if` header ends with a colon and its block is indented; `if`–`elif`–`else` runs the block of the first true condition only, so order the conditions from the strongest; an `else` belongs to the `if` at its own indent. |
| 1.9 Loops | `range()` starts at the start and stops before the stop; `for` goes through a sequence, `while` repeats while its condition is true; `break` ends the loop, `continue` ends the iteration, `pass` does nothing; an inner loop runs completely for each turn of the outer one, and its `break` ends only itself. |
| 1.10 Kinds of error | a syntax error stops the program before it starts; a run-time error stops it on the line that cannot be done; a logical error stops nothing and gives a wrong answer, which only testing finds. |

## The twelve traps

| The trap | Example | Gives | The wrong answer |
|---|---|---|---|
| `/` always gives a `float` | `8 / 2` | `4.0` | 4 |
| `//` goes down | `-7 // 2` | `-4` | -3 |
| `%` fits with `//` | `-7 % 2` | `1` | -1 |
| `**` from the right | `2 ** 3 ** 2` | `512` | 64 |
| `**` before the unary minus | `-3 ** 2` | `-9` | 9 |
| one `float` makes a `float` | `3 + 3.00` | `6.0` | 6 |
| `and` gives back an operand | `5 and 0` | `0` | False |
| `or` gives back an operand | `0 or 7` | `7` | True |
| `not` before `and` before `or` | `not 0 or 0 and 1` | `True` |  |
| equal values, different types | `7 / 7 == 7 // 7` | `True` |  |
| `int()` drops the decimals | `int(-2.9)` | `-2` | -3 |
| a comma makes a tuple | `1 + 1, 2 * 2` | `(2, 4)` |  |

## What the exam asks

| Topic | Typical question | Marks | How often |
|---|---|:-:|:-:|
| Output of one line | `print(10-3**2**2+144/12)`; `print("X"*2, "Y", sep="#")` | 1 | ★★★ |
| A fact about Python | a valid identifier; a keyword; the type of 74 and of 74.0 | 1 | ★★★ |
| Output of a loop | a `for` or `while` loop with `if`, `break` or `continue` | 2–3 | ★★ |
| Differentiate, with an example | `=` and `==`; mutable and immutable; implicit and explicit conversion | 2 | ★★ |
| Correct the code | a loop with a missing colon, `=` for `==`, a wrong `range()` | 2 | ★ |
| Assertion and reason | identity; `break` in a nested loop | 1 | ★ |

The stars: ★★★ asked in most papers, ★★ often, ★ sometimes.

## The Class XI cheat sheets

Each chapter that this chapter revises on one A4 page, to print and keep; every example on them was run in Python.

- **[Chapter 6: Getting started with Python](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/006-ch06-getting-started-with-python/revise-cheat-sheet/)**
- **[Chapter 7: Data types, input and output](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/007-ch07-data-types-input-output/revise-cheat-sheet/)**
- **[Chapter 8: Operators and expressions](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/008-ch08-operators-and-expressions/revise-cheat-sheet/)**
- **[Chapter 9: Conditional statements](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/009-ch09-conditional-statements/revise-cheat-sheet/)**
- **[Chapter 10: Loops](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/010-ch10-loops/revise-cheat-sheet/)**
- **[Chapter 11: Errors and debugging](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/011-ch11-errors-and-debugging/revise-cheat-sheet/)**
