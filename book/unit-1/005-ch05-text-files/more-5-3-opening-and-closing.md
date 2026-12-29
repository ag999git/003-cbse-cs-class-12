# Online for 5.3: opening and closing a file

*Chapter 5 · section 5.3. The book has `open()`, `close()` and `with`; this page looks inside the file object, shows what a file left open does, catches `FileNotFoundError` with `try`, and shows what `with` does inside*

## More on 5.3: the file object, and a file left open

`open()` gives a **file object**, and the object keeps three facts about the file it is joined to. They are **attributes**: names after a dot, with no brackets, because they are values, not methods that do something.

```python linenums="1"
# what a file object knows about itself
stock_file = open("Stock.txt", "r")
print(stock_file.name)
print(stock_file.mode)
print(stock_file.closed)
stock_file.close()
print(stock_file.closed)
```

```text title="Output"
Stock.txt
r
False
True
```

| Attribute | What it gives | Here |
| --- | --- | :-: |
| `name` | the name or path given to `open()` | `Stock.txt` |
| `mode` | the mode given to `open()` (`r` when none was given) | `r` |
| `closed` | `True` once the file is closed | `False`, then `True` |

**What a file left open does.** `write()` does not go to the disk at once. Python keeps what is written in a part of memory, the **buffer**, and puts it on the disk in one go when the buffer is full or the file is closed: one large write is far quicker than many small ones. Until then, the file on the disk does not have it. Here a second file object reads `Note.txt` before and after `close()`:

```python linenums="1"
# write, but do not close yet
note = open("Note.txt", "w")
note.write("Hello")

check = open("Note.txt")
print(repr(check.read()))
check.close()

note.close()
check = open("Note.txt")
print(repr(check.read()))
check.close()
```

```text title="Output"
''
'Hello'
```

Before `close()` the file on the disk is still empty (`''`): `Hello` was only in the buffer. After `close()` it is there. A program that ends normally closes its files itself, but one that stops with an error, or is stopped, may leave the last writes unwritten; and on Windows a file that one program has open may not be renamed or deleted by another. So every file is closed as soon as the program has done with it, or opened with `with`, which closes it by itself.

## Explained: `try` with files

Chapter 4 promised this part: the exceptions a file brings, caught with `try`. The full programs are here; Chapter 4's page has the short version ([Online for 4.6: `try` with files](../004-ch04-exception-handling/more-4-6-putting-it-together.md#explained-try-with-files)).

### A file that is not there

Run twice: first with no `Stock.txt` in the folder, then with the stock list of the book.

```python linenums="1"
# the stock list may not be there
try:
    with open("Stock.txt") as stock_file:
        print(stock_file.read(), end="")
except FileNotFoundError:
    print("Stock.txt is not in the folder")
print("Done")
```

```text title="Output: no Stock.txt"
Stock.txt is not in the folder
Done
```

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

```text title="Output: with Stock.txt"
Kurta M 12
Jeans L 5
Shirt S 8
Done
```

Without the file, `open()` throws `FileNotFoundError` on line 3; the `with` block never starts, the `except` block runs, and the program goes on to line 7. With the file, the `except` block is left out. Either way `Done` is printed: the program did not stop.

### `finally` that closes the file

The stock list has gained a fourth line, typed by hand with a word in place of the count.

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
Cap S ten
```

```python linenums="1"
# add up the stock; a count may not be a number
stock_file = open("Stock.txt")
total = 0
try:
    for line in stock_file:
        words = line.split()
        total = total + int(words[2])
except ValueError:
    print("A count is not a number:", words[2])
finally:
    stock_file.close()
print("Total so far:", total)
print("Closed:", stock_file.closed)
```

```text title="Output"
A count is not a number: ten
Total so far: 25
Closed: True
```

`int("ten")` on line 7 throws `ValueError` in the fourth turn of the loop. The loop stops, the `except` block says which count was wrong, and then **`finally` closes the file**, as it would whether anything failed or not: with the first three lines alone the program prints `Total so far: 25` and `Closed: True` too. The counts added before the error, 12 + 5 + 8, are kept.

`with` would close the file by itself; `finally` does the same work for a file opened with `open()` alone, and the next part shows that the two are one idea. Chapter 6 adds the third exception of files, `EOFError`, which `pickle.load()` throws at the end of a binary file.

## Beyond the syllabus: what `with` does inside

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

A `with` statement is a short way of writing `try` and `finally`. These two programs do exactly the same thing:

```python linenums="1" title="with"
# with
with open("Stock.txt") as stock_file:
    print(stock_file.readline(), end="")
print(stock_file.closed)
```

```python linenums="1" title="try and finally"
# the same, written out
stock_file = open("Stock.txt")
try:
    print(stock_file.readline(), end="")
finally:
    stock_file.close()
print(stock_file.closed)
```

```text title="Output"
Kurta M 12
True
```

When the block starts, `with` calls a method of the file object, `__enter__()`, which gives the object its name, `stock_file`. When the block ends, in any way (its last line, a `return`, or an exception), `with` calls `__exit__()`, which closes the file. Any object with these two methods can be used in a `with` statement; Python's own locks, network connections and database connections have them, so they are released as a file is closed. The names with two underscores are not in the syllabus.

</div>

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
