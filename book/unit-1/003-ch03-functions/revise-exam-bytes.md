# Chapter 3: Functions: the Exam Bytes

*Chapter 3 · Practise and revise. The 14 Exam Bytes of the chapter in one place, in the order of the book. Read them the evening before the paper.*

**1.** *(section 3.3)* **Comments earn marks.** In the practical examination, 20% of the marks for your program are for documentation. Write one comment at the top that says what the program does, a docstring in every function, and a short comment on any line that is not obvious. Keep each one short. A bad comment repeats the code; a good comment explains it.

**Bad:** `saving = amount * 10 // 100  # multiply by 10, divide by 100`

**Good:** `saving = amount * 10 // 100  # the 10% saving, in whole rupees`

**2.** *(section 3.4)* **A `def` prints nothing.** In an output question, a function that is defined but never called adds nothing to the output. Find the calls first, then follow each one.

**3.** *(section 3.6)* **A default is replaced, not added to.** `discount(1500, 20)` uses 20 instead of 10, never 10 + 20.

**4.** *(section 3.7)* **`None` is printed without quotes.** `print(f())` for a function without `return` prints `None`, not `'None'` and not an empty line.

**5.** *(section 3.7)* **`return a, b` is one tuple.** `print(f())` shows `(a, b)` with brackets; `x, y = f()` unpacks it.

**6.** *(section 3.8)* **Reading needs no `global`.** Only an assignment (`=`, `+=`) to a global name needs `global`. Reading it, or changing the list it refers to with `append()`, does not.

**7.** *(section 3.11)* **`end=` and `sep=` in output questions.** `print(x, end="#")` puts `#` instead of the new line; `print(a, b, sep="@")` puts `@` instead of the space. Read them before you write any output.

**8.** *(the questions)* **Work out the output before you read the options.** Follow the program line by line and write what it prints; then find it among the options. The wrong options are built from the usual mistakes.

**9.** *(the questions)* **Spaces in the output.** `print(b, "#", a)` prints `120 # 50`, with spaces; `print(b, a, sep="#")` prints `120#50`. Copy them exactly: the marking schemes take off ½ mark for wrong separators.

**10.** *(the questions)* **A default is worked out once.** A default is calculated when the `def` line runs, not at each call. For a number this never matters. For a list, `def add(item, cart=[])`, every call that leaves out `cart` shares **the same list**, which keeps growing; write `cart=None` instead (online for 3.6).

**11.** *(the questions)* **Returns or displays?** "Returns" in a question asks for a `return` statement; "displays" or "prints" asks for `print()`. A function that does the other loses that part of the marks.

**12.** *(the questions)* **Never remove from a list while looping over it.** `for x in L: L.remove(x)` skips items, because the positions move. Loop over a copy: `for x in L[:]:`.

**13.** *(the questions)* **Small functions first.** In a longer program, write and test each small function before the one that uses it: `line_total()` before `checkout()`.

**14.** *(the questions)* **Underline every correction.** A "correct the code" question gives ½ mark for each correction, so write the whole corrected code and underline (or list) every change.
