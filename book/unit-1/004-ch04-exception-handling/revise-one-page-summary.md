---
robots: noindex
---

# Chapter 4: Exception handling: one-page summary

*Chapter 4 · Practise and revise. The whole chapter on one page: the ten points to learn by heart, the "In one line" sentences, the method for every output question, the three cases of a `try` statement, and what the papers ask. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 4.*

## Ten points to learn by heart

- **Exception**: a run-time error, thrown at the line that fails.
- **Built-in exceptions**: `ValueError`, `TypeError`, `ZeroDivisionError`, `IndexError`, `KeyError`, `NameError` …
- **`try`**: the lines that may fail.
- **`except Name:`**: runs when `try` throws that exception.
- **The rest of `try`** is skipped after the line that fails.
- **Only one `except`** runs: the first that matches, from the top.
- **A bare `except:`** catches all; it must be last.
- **`else`**: only when nothing failed.
- **`finally`**: always, even after `return`, even when nothing caught the error.
- **Not caught by `try`**: syntax errors and logical errors.

## In one line

| Section | In one line |
| --- | --- |
| 4.1 When a program stops | an exception is thrown at the line that fails while a program runs; unless the program catches it, the program stops there. |
| 4.3 `try` and `except` | the risky lines go in `try`; when one throws the exception named after `except`, the rest of `try` is skipped, the `except` block runs, and the program goes on. |
| 4.4 More than one `except` | the `except` blocks are checked from the top, and only the first that matches runs; a general handler goes last. |
| 4.5 `else` and `finally` | `else` runs only when no line of `try` failed; `finally` runs at the end every time: with an error, without one, when no `except` matches, and even after `return`. |


## Which blocks run? The method

- **Find the first line of `try` that fails**, and what it throws. Write down what the lines above it printed: it stays printed.
- **Skip the rest of `try`.**
- **Find the first `except`, from the top, that names the exception** (or `Exception`, or a bare `except:`). Run it. If none matches, remember that the program will stop.
- **Then `else`** (only if nothing failed) **and `finally`** (always); then go on after the statement, or stop with Python's message.

## The three cases, in the three calls of `split()` (section 4.5)

| Call | In `try` | `except ZeroDivisionError` | `else` | `finally` | Then |
|---|---|:-:|:-:|:-:|---|
| `split(1200, 4)` | nothing fails | — | runs | runs | the program goes on |
| `split(1200, 0)` | `ZeroDivisionError` | runs | — | runs | the program goes on |
| `split("1200", 4)` | `TypeError`: no `except` for it | — | — | runs | the program stops with the error |

## What the exam asks

| Topic | Typical question | Marks | How often |
|---|---|:-:|:-:|
| Output of a `try` statement | Which blocks run: a line that fails, a bare `except:`, `finally`; `print(..., end="#")` | 1 | ★★★ |
| True or false | "`finally` runs only if no exception occurs"; "the name of the exception must follow `except`"; "logical errors can be handled by `try`" | 1 | ★★★ |
| Which line raises an exception | `"15" + 3`; a key or an index that is not there | 1 | ★★ |
| The order of `except` blocks | `except Exception:` written before `except ZeroDivisionError:` | 1 | ★★ |
| Define or explain | Exception handling; throwing and catching; the use of `finally`; built-in exceptions with examples | 2–3 | ★ |

The stars: ★★★ asked in most papers, ★★ often, ★ sometimes.

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 4.
