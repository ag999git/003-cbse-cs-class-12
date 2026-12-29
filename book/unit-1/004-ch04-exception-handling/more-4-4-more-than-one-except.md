# Online for 4.4: more than one `except`

*Chapter 4 · section 4.4. The book has one handler for each exception, two in one, and a general handler written first; this page runs the same program with the handlers in both orders, shows what a general handler hides, and, beyond the syllabus, `except ... as e`, `raise` and `assert`*

## Explained: The order of the handlers

The papers like to ask what a program prints when its `except Exception:` comes first. Here is one program written both ways. Each `try` runs three times, once for each string in the list.

### The general handler first

```python linenums="1"
for typed in ["four", "0", "4"]:
    try:
        print(1200 / int(typed))
    except Exception:
        print("Something went wrong")
    except ValueError:
        print("Type a number")
    except ZeroDivisionError:
        print("At least one friend")
```

```text title="Output"
Something went wrong
Something went wrong
300.0
```

| `typed` | In `try` | `except Exception` | `except ValueError` | `except ZeroDivisionError` | Then |
| --- | --- | :-: | :-: | :-: | --- |
| `"four"` | line 3 throws `ValueError` | runs | — | — | goes on |
| `"0"` | line 3 throws `ZeroDivisionError` | runs | — | — | goes on |
| `"4"` | nothing fails | — | — | — | goes on |

Both `ValueError` and `ZeroDivisionError` are kinds of `Exception` (the family on the 4.2 page), so the first handler matches both, and the two useful handlers below it **never run**, whatever is typed. Python does not warn you: the program runs, and the user is told only that something went wrong.

### The general handler last

```python linenums="1"
for typed in ["four", "0", "4"]:
    try:
        print(1200 / int(typed))
    except ValueError:
        print("Type a number")
    except ZeroDivisionError:
        print("At least one friend")
    except Exception:
        print("Something went wrong")
```

```text title="Output"
Type a number
At least one friend
300.0
```

| `typed` | In `try` | `except ValueError` | `except ZeroDivisionError` | `except Exception` | Then |
| --- | --- | :-: | :-: | :-: | --- |
| `"four"` | line 3 throws `ValueError` | runs | — | — | goes on |
| `"0"` | line 3 throws `ZeroDivisionError` | — | runs | — | goes on |
| `"4"` | nothing fails | — | — | — | goes on |

Now each exception meets its own handler first. `except Exception:` is still there for anything unexpected, but it is reached only when neither named handler matches.

### A bare `except:` first

With `except Exception:` first, Python lets the program run. With a bare `except:` first, it refuses to start it at all:

```python linenums="1"
try:
    print(1200 / 0)
except:
    print("Something went wrong")
except ZeroDivisionError:
    print("At least one friend")
```

```text title="What the screen shows"
  File "program.py", line 3
    except:
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: default 'except:' must be last
```

A bare `except:` catches **every** exception, so a handler below it could never be reached, and Python treats that as a mistake in the grammar. The rule for an answer: **named handlers first; a general one, if any, last.**

## Explained: What a general handler hides

Line 4 has a slip: `freinds` for `friends`. Run with a bare `except:`, the program hides it:

```python linenums="1"
def split(bill, friends_typed):
    try:
        friends = int(friends_typed)
        print("Each pays", bill / freinds)
    except:
        print("Something went wrong")

split(1200, "4")
split(1200, "four")
```

```text title="Output"
Something went wrong
Something went wrong
```

Both calls print the same thing, though they went wrong for different reasons. The first was typed correctly, `"4"`, and failed only because of the slip in **your own code**, a `NameError`; the second failed because the user typed a word. The handler cannot tell them apart, so neither can you. With `except Exception:` in place of `except:` the screen is exactly the same.

Now name the exceptions you expect, and nothing else:

```python linenums="1"
def split(bill, friends_typed):
    try:
        friends = int(friends_typed)
        print("Each pays", bill / freinds)
    except ValueError:
        print("Type a whole number")
    except ZeroDivisionError:
        print("At least one friend, please")

split(1200, "4")
split(1200, "four")
```

```text title="Output"
Error on line 4:
NameError: name 'freinds' is not defined. Did you mean: 'friends'?
```

The `NameError` is not caught, so Python shows its message, with the line and even the right spelling. Correct line 4, and the program does what it should:

```text title="Output"
Each pays 300.0
Type a whole number
```

**So:** a general handler is a blanket over every fault, the user's and yours. Name the exceptions that the user can cause; let the others show themselves while you test the program.

## Beyond the syllabus: `except ... as e`

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

An exception is an object that carries its own message (the 4.1 page). `as e` gives that object a name in the handler, so the handler can show what went wrong in Python's own words. `print(e)` prints the message; `type(e).__name__` is the name of the exception.

```python linenums="1"
for typed in ["four", "0", "4"]:
    try:
        print("Each pays", 1200 / int(typed))
    except (ValueError, ZeroDivisionError) as e:
        print(type(e).__name__ + ":", e)
```

```text title="Output"
ValueError: invalid literal for int() with base 10: 'four'
ZeroDivisionError: division by zero
Each pays 300.0
```

This helps the person who wrote the program more than the user, who would rather read "type a number". Many programs do both: a plain message on the screen, and Python's message written to a log file.

</div>

## Beyond the syllabus: `raise` and `assert`

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

So far only Python has thrown exceptions. A program can throw one too. NCERT's chapter shows both ways, though the syllabus does not name them.

**`raise`** throws the exception you name, with your own message. A count of -2 friends is not an error to Python, but it is to the app, so `split()` says so; the caller catches it like any other `ValueError`:

```python linenums="1"
def split(bill, friends):
    if friends < 1:
        raise ValueError("at least one friend is needed")
    return bill / friends

for n in [4, -2]:
    try:
        print("Each pays", split(1200, n))
    except ValueError as e:
        print("Not done:", e)
```

```text title="Output"
Each pays 300.0
Not done: at least one friend is needed
```

**`assert`** checks a condition that must be true. If it is false, it throws `AssertionError` with the message after the comma; if it is true, nothing happens:

```python linenums="1"
friends = -2
assert friends > 0, "friends must be above 0"
print("Each pays", 1200 / friends)
```

```text title="What the screen shows"
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    assert friends > 0, "friends must be above 0"
AssertionError: friends must be above 0
```

Programmers use `assert` while testing, to stop at once when something that must never happen has happened; `raise` is for an error the program means to report.

</div>

---

*Every output and every error message on this page was made by running Python 3.12.0.*
