---
robots: noindex
---

# From the Class XI book: the common mistakes

*Chapter 1 · From the Class XI book. The common-mistake boxes of the Class XI chapters 6 to 11, which this chapter revises. These are the book's own words, from *Computer Science with Python, Class XI* (Trividya), the first book of this series. A few are lightly edited where the printed box points to a program beside it. A section or chapter number inside a box is one of the Class XI book. They are grouped by the section of this chapter that revises their topic.*

## Python, the shell and scripts {#s0}

> **Common mistake: thinking that a script shows every value, as the shell does**
>
> **The wrong idea:** a line `7 + 5` in a script will print 12.
>
> **Why it is wrong:** in a **script**, a value is shown only when you `print` it. The shell, and a notebook cell such as Colab's, show the value of a bare expression; a script works it out and shows nothing.
>
> **The right form:** `print(7 + 5)`. If a script prints less than you expected, look for a missing `print`.

*Class XI, Chapter 6 (Getting started with Python), section 6.3: Your first program and the two modes.*

## 1.2 Tokens {#s1-2}

> **Common mistake: thinking that `//` starts a comment, as in C, C++, Java and JavaScript**
>
> **Why it is wrong:** in Python, `//` is the floor-division operator (Chapter 8), so `// note` gives an error. Every language has comments; only the symbol differs (SQL, in Class XII, uses `--`).
>
> **The right form:** start every comment with `#`.

*Class XI, Chapter 6 (Getting started with Python), section 6.8: Comments.*

## 1.3 Data types, input and output {#s1-3}

> **Common mistake: thinking that `round(2.5)` is 3**
>
> **The wrong idea:** `round(2.5)` is 3, as at school. **Why it is wrong:** when a number is exactly halfway, Python rounds to the **even** neighbour, so that halves do not always push totals up: `round(2.5)` is 2 and `round(3.5)` is 4. **The right form:** expect the even neighbour for exact halves; other numbers round as usual (`round(2.6)` is 3).

*Class XI, Chapter 7 (Data types, input and output), section 7.1: Functions: what they are and how to call one.*

> **Common mistake: thinking that a number in quotes is still a number**
>
> **The wrong idea:** `"42"` and `42` are the same, because both show 42. **Why it is wrong:** the quotes make a `str`, text made of the characters 4 and 2; `"42" + 3` is a `TypeError`, and `"42" * 2` gives `4242`, not 84. **The right form:** write numbers without quotes, `42`; to turn text into a number, convert it: `int("42")` (section 7.9).

*Class XI, Chapter 7 (Data types, input and output), section 7.2: Why data types? A store owner's questions.*

> **Common mistake: thinking that Python keeps the zeros you type**
>
> **The wrong idea:** Carol's amount, typed as `22999.00`, is printed as `22999.00`. **Why it is wrong:** a `float` stores a value, not the way you typed it; `22999.00` and `22999.0` are the same number, and Python shows it the shortest way. **The right form:** to show two places after the point, format the output (Chapter 12).

*Class XI, Chapter 7 (Data types, input and output), section 7.3: Numbers: int, float and complex.*

> **Common mistakes with floats**
>
> - **Thinking that a float is always exact.** **The wrong idea:** `0.1 + 0.2` must be exactly 0.3. **Why it is wrong:** 0.1 and 0.2 have no exact binary form, so both are stored as approximations, and the sum is 0.30000000000000004. **The right form:** round a float result before you show it, `round(0.1 + 0.2, 2)`; keep amounts of money as whole paise.
> - **Thinking that round(2.675, 2) is 2.68.** **Why it is wrong:** 2.675 is a float, stored as an approximation a little **below** 2.675, so it rounds down: the result is 2.67. **The right form:** remember that a float may sit just below or above the value you typed; when the last digit matters, as in money, work in whole paise.

*Class XI, Chapter 7 (Data types, input and output), section 7.3: Numbers: int, float and complex.*

> **Common mistake: thinking that `None` is the same as `0`**
>
> **The wrong idea:** `None`, `0`, `""` and `False` all mean "nothing", so they are the same. **Why it is wrong:** `0` is an `int` you can add; `""` is a `str` you can join; `False` is a `bool` answer; `None` is the absence of any value, of type `NoneType`, and `None + 1` is a `TypeError`. **The right form:** use `None` only for "no value", and give the name a real value before you calculate with it.

*Class XI, Chapter 7 (Data types, input and output), section 7.4: True, False and None.*

> **Common mistake: thinking that a key can be spelt in any way**
>
> **The wrong idea:** `alice_dict["Sales"]` gives the sales, like `alice_dict["sales"]`. **Why it is wrong:** a key must match exactly, capital letters included; there is no key `"Sales"` in the dictionary. **The right form:** write the key exactly as it was written in the dictionary: `alice_dict["sales"]`.

*Class XI, Chapter 7 (Data types, input and output), section 7.5: Collections: a first look at str, list, tuple and dict.*

> **Common mistake: thinking that `print()` gives back what it shows**
>
> **The wrong idea:** after `result = print("Hi")`, `result` is `"Hi"`. **Why it is wrong:** showing a value is not returning it; `print()` writes *Hi* in the shell and returns `None`. **The right form:** to keep a value, assign it, `result = "Hi"`, and then show it with `print(result)`.

*Class XI, Chapter 7 (Data types, input and output), section 7.7: Output: print().*

> **Common mistake: thinking that you can calculate with what `input()` returns**
>
> **The wrong idea:** if the user types 16, `age + 1` is 17. **Why it is wrong:** `age` is the string "16", and `+` cannot join a string and a number: `TypeError`. **The right form:** convert first, `age = int(input("Enter your age: "))` (section 7.9). *Good practice:* end every prompt with a space, `"Enter your age: "`, so the typed answer does not touch the colon.

*Class XI, Chapter 7 (Data types, input and output), section 7.8: Input: input().*

## 1.4 Names and objects {#s1-4}

> **Common mistake: thinking that Python is weakly (loosely) typed**
>
> **The wrong idea:** a name may change its type, so Python must be weakly typed.
>
> **Why it is wrong:** changing the type of the value a name is tied to is **dynamic** typing; **weak** typing means mixing two types quietly, which Python never does (`"5" + 3` stops with `TypeError`).
>
> **The right form:** Python is **dynamic and strong**. In an exam, the pair to write is **static** (C++, Java) and **dynamic** (Python).

*Class XI, Chapter 6 (Getting started with Python), section 6.7: Variables, L-value and R-value.*

> **Common mistakes with variables**
>
> **Thinking that `=` means "equals".** *Wrong idea:* `x = 10` says that x and 10 are equal. *Why it is wrong:* `=` is the assignment operator; Python works out the right side and ties the name on the left to it. *Right form:* read `=` as "becomes"; test equality with `==` (Chapter 8).
>
> **Thinking that the value may stand on the left, as in `92 = marks`.** *Why it is wrong:* the left side must be a name, because Python ties it to the value; `92` is a value, so Python stops with `SyntaxError`. *Right form:* `marks = 92`.
>
> **Thinking that a name has a type.** *Why it is wrong:* only the object has a type; the name is only tied to it. *Right form:* `type(marks)` reports the type of the object `marks` is tied to at that moment.
> **Thinking that a name exists before it is given a value.** *Why it is wrong:* a Python name is made only by an assignment, so `print(totl)` stops with `NameError: name 'totl' is not defined`. *Right form:* assign a value first, and check the spelling (`totl` for `total` is the usual cause).
>
> **Thinking that `score = marks` makes a copy, as in Java.** *Why it is wrong:* it ties a second name to the same object; nothing is copied. *Right form:* a later `marks = …` moves only `marks`; `score` stays tied to the old object.

*Class XI, Chapter 6 (Getting started with Python), section 6.7: Variables, L-value and R-value.*

> **Common mistake: thinking that an immutable `int` cannot be given a new value**
>
> **The wrong idea:** `sales` is an `int`, an `int` is immutable, so `sales = 50` should be refused, or `sales = sales + 5` turns the object 45 into 50. **Why it is wrong:** "immutable" describes the **object**, not the name. Both lines make a new object and tie the name to it; the object 45 is never changed, as the `id()` test shows. **The right form:** say "`sales` is now tied to a new object, 50".

*Class XI, Chapter 7 (Data types, input and output), section 7.6: Mutable and immutable types.*

> **Common mistake: thinking that every collection is mutable**
>
> **The wrong idea:** single values cannot be changed, and collections can. **Why it is wrong:** a `str` is a collection of characters and cannot be changed; a `tuple` (Chapter 14) holds many items and cannot be changed either. **The right form:** ask the question of each type separately: `list` and `dict` are mutable; `int`, `float`, `bool`, `str` and `tuple` are immutable.

*Class XI, Chapter 7 (Data types, input and output), section 7.6: Mutable and immutable types.*

> **Common mistake: thinking that `is` and `==` are the same**
>
> **The wrong idea:** `a is c` is `True` because both lists hold 499 and 999.
>
> **Why it is wrong:** `is` asks about the object, not the value; `a` and `c` are two lists.
>
> **The right form:** use `==` to compare values; use `is` for `None` (`x is None`) and when you mean "the same object".

*Class XI, Chapter 8 (Operators and expressions), section 8.6: Identity and membership.*

## 1.5 Type conversion {#s1-5}

> **Common mistakes with conversion**
>
> - **Thinking that int("12.5") gives 12.** **Why it is wrong:** `int()` of a string accepts only digits of a whole number; a point makes it a `ValueError`. **The right form:** `float("12.5")` gives 12.5; if you need a whole number, `int(float("12.5"))` gives 12.
> - **Thinking that int(7.9) is 8.** **Why it is wrong:** `int()` cuts off the fraction; it never rounds. **The right form:** `round(7.9)` gives 8.
> - **Thinking that int("Enter value for x:") reads a number.** **Why it is wrong:** without `input()`, the prompt itself is given to `int()`, and its letters are not a number: `ValueError`. **The right form:** `x = int(input("Enter value for x: "))`.
> - **Thinking that bool("False") is False.** **Why it is wrong:** `bool()` of a string asks only whether it is empty. **The right form:** only `bool("")` is False.

*Class XI, Chapter 7 (Data types, input and output), section 7.9: Type conversion.*

## 1.6 Operators {#s1-6}

> **Common mistake: thinking that `-7 // 2` is −3**
>
> **The wrong idea:** `//` drops the fraction, so −3.5 becomes −3.
>
> **Why it is wrong:** `//` goes down to the next whole number, and below −3.5 that is −4. Only `int()` cuts towards 0.
>
> **The right form:** `-7 // 2` is −4 and `-7 % 2` is 1; for positive numbers the two ways agree.

*Class XI, Chapter 8 (Operators and expressions), section 8.2: Arithmetic operators.*

> **Common mistake: thinking that `=` and `==` mean the same**
>
> **The wrong idea:** `total = 1500` checks whether the total is 1500.
>
> **Why it is wrong:** `=` ties the name to the value and gives no answer; only `==` compares.
>
> **The right form:** write `==` to ask "is it equal?", and `=` only to give a name a value.

*Class XI, Chapter 8 (Operators and expressions), section 8.3: Relational operators.*

> **Common mistake: thinking that `and` and `or` always give `True` or `False`**
>
> **The wrong idea:** `0 or 5` is `True`. (It is `5`.)
>
> **Why it is wrong:** `or` gives back the operand that decided the answer, here `5`, not `True`. Only three kinds of operator always give `True` or `False`: comparisons (`>`, `==` …), `not`, and `is`/`in`.
>
> **The right form:**
>
> - **`and`** looks at the operands from the left and gives back the **first one that counts as false**. If all count as true, it gives back the last one.
> - **`or`** gives back the **first one that counts as true**. If all count as false, it gives back the last one.

*Class XI, Chapter 8 (Operators and expressions), section 8.4: Logical operators.*

> **Common mistake: thinking that Python has `x++`**
>
> **The wrong idea:** `x++` adds 1 to `x`, as in C, Java and JavaScript.
>
> **Why it is wrong:** Python has no `++` or `--` operator; `x++` is a `SyntaxError`.
>
> **The right form:** `x += 1`.

*Class XI, Chapter 8 (Operators and expressions), section 8.5: Assignment and augmented assignment.*

## 1.7 Precedence and evaluation {#s1-7}

> **Common mistake: thinking that a power of a power is worked out from the left**
>
> **The wrong idea:** `2 ** 3 ** 2` is `8 ** 2`, which is 64.
>
> **Why it is wrong:** `**` is the one operator that groups from the right, so `3 ** 2` is worked out first.
>
> **The right form:** `2 ** 9`, which is 512; write `(2 ** 3) ** 2` when you mean 64. When you chain `**`, use brackets to show which power is worked out first.

*Class XI, Chapter 8 (Operators and expressions), section 8.7: Precedence and evaluation.*

## 1.8 Conditions {#s1-8}

> **Common mistake: thinking that a tab and four spaces are the same**
>
> **The wrong idea:** a tab looks like four spaces on the screen, so it does not matter which one you type.
>
> **Why it is wrong:** Python counts the characters. A tab is one character, four spaces are four, and a block that mixes them stops with `TabError`. Code copied from a website often brings tabs with it.
>
> **The right form:** indent with four spaces everywhere; IDLE and most editors turn the Tab key into four spaces.

*Class XI, Chapter 9 (Conditional statements), section 9.2: Blocks and indentation.*

> **Common mistake: thinking that `else` takes a condition**
>
> **The wrong idea:** writing `else n % 2 == 1:` to say which case the `else` is for.
>
> **Why it is wrong:** `else` means "every case the `if` did not take", so a condition after it has no meaning, and Python stops with `SyntaxError`.
>
> **The right form:** `else:` alone. For a second condition, use `elif` (section 9.5).

*Class XI, Chapter 9 (Conditional statements), section 9.4: `if`–`else`: one of two ways.*

> **Common mistake: thinking that the order of `elif`s does not matter**
>
> **The wrong idea:** every condition is checked, so any order gives the same answer.
>
> **Why it is wrong:** Python stops at the first true condition. If `marks > 50` is tested before `marks > 90`, then for 95 the test `95 > 50` is true first, so the A can never be printed: its block is dead code.
>
> **The right form:** when one range lies inside another (every mark above 90 is also above 50), test the narrower one first.

*Class XI, Chapter 9 (Conditional statements), section 9.5: `if`–`elif`–`else`: one of many ways.*

> **Common mistake: thinking that an `else` belongs to the nearest `if`**
>
> **The wrong idea:** the `else` is for whichever `if` is just above it.
>
> **Why it is wrong:** in Python an `else` belongs to the `if` at its own indentation. Moving it four spaces changes the question it answers.
>
> **The right form:** line the `else` up exactly with the `if` it answers; with nesting, check it from the left edge.

*Class XI, Chapter 9 (Conditional statements), section 9.6: Nested `if`: a decision inside a decision.*

> **Common mistake: thinking that `if x == 1 or 2:` asks whether x is 1 or 2**
>
> **The wrong idea:** Python reads it as English: "x equals 1 or 2".
>
> **Why it is wrong:** `or` joins two whole conditions: `(x == 1) or 2`. When `x == 1` is false, `or` gives back `2`, which counts as true, so the block runs for every `x`.
>
> **The right form:** `if x == 1 or x == 2:`, or `if x in (1, 2):` with the membership operator of section 8.6.

*Class XI, Chapter 9 (Conditional statements), section 9.7: Conditions in practice.*

> **Common mistake: thinking that "greater than both the others" finds the largest**
>
> **The wrong idea:** for each number, ask whether it is greater than both the others, as in the program below.
>
> ```python
> a, b, c = 5, 5, 2
> if a > b and a > c:
>     print(a)  # (not run)
> elif b > a and b > c:
>     print(b)  # (not run)
> else:
>     print(c)  # 2
> ```
>
> **Why it is wrong:** when the two largest numbers are equal, neither is *greater* than the other. For 5, 5, 2, `a > b` asks "is 5 > 5?": `False`; `b > a` asks the same: `False`; so the `else` runs and prints 2, the smallest. 7, 7, 2 and 7, 7, 5 go wrong the same way.
>
> **The right form:** use `>=` in both conditions, or keep the largest so far (`big = a`, then `if b > big: big = b`, and the same for `c`), which is right for every input. Test every program with two equal numbers.

*Class XI, Chapter 9 (Conditional statements), section 9.8: Complete programs.*

> **Common mistake: thinking that the square root of a negative `d` stops the program**
>
> **The wrong idea:** work out the roots first and test d afterwards, because "Python will stop if d is negative".
>
> **Why it is wrong:** Python does not stop. `(-4) ** 0.5` gives `(1.2246467991473532e-16+2j)`, a complex number (section 7.3): no error message appears, and the program prints strange numbers as if they were roots.
>
> **The right form:** test d first, and take the square root only inside `if d > 0:`, as lines 8 to 10 of quadratic.py do.

*Class XI, Chapter 9 (Conditional statements), section 9.8: Complete programs.*

## 1.9 Loops {#s1-9}

> **Common mistake: thinking that a loop counting by 0.1 stops at the number it counts to**
>
> **The wrong idea:** `x = 0.0` and `while x != 1.0:` with `x = x + 0.1` in the body runs ten times.
>
> **Why it is wrong:** 0.1 cannot be stored exactly in binary (section 7.3), so after ten additions `x` is 0.9999999999999999 and then 1.0999999999999999: it jumps past 1.0, `x != 1.0` stays true, and the loop never stops.
>
> **The right form:** never test a float with `==` or `!=` (section 8.3); write `while x < 1.0:`, or count with whole numbers and divide.

*Class XI, Chapter 10 (Loops), section 10.3: Counting and adding up.*

> **Common mistake: thinking that `range(1, 10)` includes 10**
>
> **The wrong idea:** `range(1, 10)` gives 1 to 10.
>
> **Why it is wrong:** the stop is left out: `range(1, 10)` is 1 to 9, nine values. Missing the last value by one is called an off-by-one error, the most common loop bug of all.
>
> **The right form:** for 1 to n, write `range(1, n + 1)`.

*Class XI, Chapter 10 (Loops), section 10.4: `range()`.*

> **Common mistake: thinking that changing the loop variable inside a `for` changes the next iteration**
>
> **The wrong idea:** `i = i + 5` inside `for i in range(10):` makes the loop skip five values.
>
> **Why it is wrong:** at the start of every iteration the `for` gives `i` the next value of the range, whatever the body did to it. The loop still makes 10 iterations.
>
> **The right form:** to skip values, use the step of `range()`, or `continue` (section 10.7).

*Class XI, Chapter 10 (Loops), section 10.5: The `for` loop.*

> **Common mistake: thinking that `continue` ends the loop**
>
> **The wrong idea:** `continue` and `break` do the same.
>
> **Why it is wrong:** `continue` ends only the **current iteration**; the loop goes on. Only `break` ends the loop. A line written straight after either of them in the same block can never run.
>
> **The right form:** `break` to stop the loop, `continue` to skip the rest of one iteration.

*Class XI, Chapter 10 (Loops), section 10.7: `break` and `continue`.*

> **Common mistake: thinking that `break` in an inner loop ends both loops**
>
> **The wrong idea:** Pattern 3 would stop after its first row.
>
> **Why it is wrong:** `break` leaves only the loop it is written in, the nearest one.
>
> **The right form:** to stop the outer loop as well, test again in the outer loop after the inner one ends.

*Class XI, Chapter 10 (Loops), section 10.8: Nested loops and patterns.*

> **Common mistake: thinking that `range(2, n // 2)` tries every divisor up to half of `n`**
>
> **The wrong idea:** for 4, `range(2, 4 // 2)` tries 2.
>
> **Why it is wrong:** the stop is left out: `range(2, 2)` is empty, no divisor is tried, and 4 is reported prime. A prime program with this range is wrong for 4 (and right for every other number below 50), which is why the mistake hides.
>
> **The right form:** `range(2, n // 2 + 1)`, or a `while d * d <= n:` loop. Always test the small cases: 0, 1, 2, 3, 4.

*Class XI, Chapter 10 (Loops), section 10.9: Complete programs.*

## 1.10 Kinds of error {#s1-10}

> **Common mistake: thinking that `Print` with a capital P is a syntax error**
>
> **The wrong idea:** `Print("Hi")` breaks a writing rule, so Python stops before it runs.
>
> **Why it is wrong:** `print` is the name of a function, not a keyword. When you write `Print`, Python does not take it as the `print()` function: it takes it as a variable named `Print` that was never given a value. So the line is written correctly and fails only when it runs: `NameError`, a run-time error. A capitalised **keyword**, such as `If x > 2:`, is a syntax error.
>
> **The right form:** a misspelt keyword is a syntax error; a misspelt name (of a variable or a function) is a `NameError` when its line runs.
>
> **Watch:** a keyword with one letter's case changed is a different word, and so an ordinary name: `while true:` stops with `NameError: name 'true' is not defined. Did you mean: 'True'?`. And never give a variable the name of a built-in function: after `print = 5`, the line `print("Hi")` stops with `TypeError: 'int' object is not callable`.

*Class XI, Chapter 11 (Errors and debugging), section 11.5: The three kinds compared.*


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, Class XI* (Trividya).

---

*Copied from the Class XI book. Every program on this page was run again in Python 3.12.0, and each value written beside a `print()` is what it printed; where a box says what an expression gives, Python worked it out again.*
