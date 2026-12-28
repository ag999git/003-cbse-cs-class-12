# Online for 1.2: tokens

*Chapter 1 · section 1.2. The book draws the tokens of two lines and sorts eleven names; this page breaks every line of the section into tokens and sorts forty names, each with its reason*

## Explained: Tokens

Python reads each line as tokens before it runs anything. Each picture below was made by Python's own `tokenize` module, so it shows exactly the pieces Python sees. Read the letter under each tile: **K** keyword, **I** identifier, **L** literal, **O** operator, **P** punctuator. A dashed tile is a comment, which is thrown away and is not a token.

### The lines of section 1.2

![The lines of section 1.2](../../assets/images/ch01/c01-tok-sec.png){ width="680" }

*The lines of section 1.2: each tile is one token, made by `tokenize`.*

How many tokens: line 1: 5; line 2: 5; line 3: 8; line 4: 5; line 5: 6.

### A whole program: the delivery charge of section 1.8

![The tokens of the delivery program](../../assets/images/ch01/c01-tok-delivery.png){ width="680" }

*The delivery program of section 1.8, line by line. The spaces at the start of an indented line are not drawn: Python reads them as the start and end of a block.*

The program has 32 tokens: 3 keywords, 9 identifiers, 7 literals, 7 operators and 6 punctuators. Notice `print`: an identifier, the name of a function, not a keyword.

## Explained: Valid names

Forty names, as the papers give them. Cover the last two columns, decide for each name, then check. Each answer was decided by Python: a name is valid if `str.isidentifier()` says it can be a name and `keyword.iskeyword()` says it is not a keyword.

| Name | Valid? | Why |
| --- | :-: | --- |
| `user_2` | yes | letters, a digit and `_` |
| `_total` | yes | may start with `_` |
| `Price2` | yes | capital letters are allowed |
| `2user` | no | starts with a digit |
| `user@2` | no | `@` is not allowed |
| `user 2` | no | a space is not allowed |
| `net-price` | no | `-` is not allowed |
| `for` | no | a keyword |
| `For` | yes | `for` is the keyword, not `For` |
| `print` | yes | allowed, but it hides the built-in `print()` |
| `Class` | yes | `class` is the keyword, not `Class` |
| `total_amount` | yes | letters and `_` |
| `TotalAmount` | yes | capitals inside a name are fine |
| `__init__` | yes | only `_` and letters |
| `_` | yes | a single underscore is a name |
| `x1y2z3` | yes | letters and digits, a letter first |
| `9lives` | no | starts with a digit |
| `price$` | no | `$` is not allowed |
| `rate%` | no | `%` is an operator |
| `first.name` | no | `.` is a punctuator |
| `my-cart` | no | `-` is the minus operator |
| `cart#2` | no | `#` starts a comment |
| `True` | no | a keyword |
| `true` | yes | `True` is the keyword, not `true` |
| `None` | no | a keyword |
| `none` | yes | not a keyword |
| `if_` | yes | not the keyword `if` |
| `elif` | no | a keyword |
| `pass` | no | a keyword |
| `Pass` | yes | not a keyword |
| `len` | yes | allowed, but it hides the built-in `len()` |
| `input` | yes | allowed, but it hides the built-in `input()` |
| `is` | no | a keyword (an operator) |
| `in` | no | a keyword (an operator) |
| `import` | no | a keyword |
| `qty_in_stock` | yes | letters and `_` |
| `2` | no | a number is a literal, not a name |
| `"name"` | no | quotes make a string literal |
| `naïve` | yes | Python 3 allows letters of any language |
| `lambda` | no | a keyword |

Of the forty, 19 are valid and 21 are not. Two kinds of "yes" are traps: `print`, `len` and `input` are valid names, but using one hides the built-in function for the rest of the program; and `For`, `Class`, `true` and `none` are valid because Python is case-sensitive.

## Class XI: Chapter 6

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 6: Getting started with Python](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/006-ch06-getting-started-with-python/)**. Its sections 6.4 to 6.6 teach the character set, the five kinds of token and the rules for names, with the token explorer and the identifier checker to try your own lines.

## From Class XI

**From the Class XI book:** [its 4 Exam Bytes](from-class-xi/exam-bytes.md#s1-2), [its one common mistake](from-class-xi/common-mistakes.md#s1-2) and [its 6 figures](from-class-xi/figures.md#s1-2) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[See it: Token explorer](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/006-ch06-getting-started-with-python/see-it-token-explorer/)**: type any line of Python and see it cut into tokens, each named by its kind.
- **[See it: Identifier checker](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/006-ch06-getting-started-with-python/see-it-identifier-checker/)**: type a name and see whether Python accepts it.
- **[Online for 6.5: keywords and identifiers](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/006-ch06-getting-started-with-python/more-6-5-keywords-and-identifiers/)**: all 35 keywords with examples, and the rules for a name with the reason for each.
- **[Online for 6.6: literals, operators and punctuators](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/006-ch06-getting-started-with-python/more-6-6-literals-operators-punctuators/)**: thirty literals to judge, each decided by Python.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
