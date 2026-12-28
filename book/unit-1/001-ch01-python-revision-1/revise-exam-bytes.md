# Chapter 1: Python revision 1: the Exam Bytes

*Chapter 1 · Practise and revise. The Exam Bytes of the chapter in one place, and the traps table that every 1-mark output question hides one of. Read them the evening before the paper.*

**1.** *(section 1.3)* **A string is shown without its quotes, except inside a collection.** `print("Cap")` shows `Cap`, not `"Cap"`; but a string **inside a list**, a tuple or a dictionary is shown with its quotes: `print(["Cap"])` shows `['Cap']`. Check which one an option of a multiple-choice question shows.

**2.** *(section 1.7)* **Look at the last operator for the type.** If an expression has a `/` anywhere, or a `float` such as 2.0, the answer is a `float`: `-244.0`, not `-244`. A multiple-choice question always offers both.

## The twelve traps of the 1-mark outputs

Cover the last two columns and work out each example.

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
