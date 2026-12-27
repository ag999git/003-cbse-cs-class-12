# Chapter 3: Functions: one-page summary

*Chapter 3 · Practise and revise. The whole chapter on one page: the ten definitions to learn by heart, the "In one line" sentence of every section, and what the papers ask. All of it is the book's own text.*

## Ten definitions

- **Function**: a named block of code that does one job.
- **Types**: built-in, in a module, user-defined.
- **Header**: `def name(parameters):`
- **Parameter / argument**: name in the header / value in the call.
- **Positional**: matched by place; must be given.
- **Default**: `rate=10`; written after the positional ones.
- **`return`**: sends a value back and ends the function.
- **No `return`**: the call gives `None`.
- **Local / global**: made inside / outside a function.
- **`global x`**: lets a function change the global `x`.

## Every section in one line

| Section | In one line |
| --- | --- |
| 3.1 Why functions? | a **function** is a named block of code that does one job; it is written once and **called** by its name wherever the job is needed. |
| 3.2 Types of function | functions are **built-in** (always there), **defined in a module** (`import` first) or **user-defined** (written with `def`). |
| 3.3 Creating and calling a function | a definition is a **header** (`def`, name, brackets with parameters, colon) and an indented **body**; `def` only remembers the function, a **call** with brackets runs its body; define before you call. |
| 3.4 Flow of execution | Python **reads** a definition and runs nothing in it; running starts at the first statement outside the definitions; a **call** is a detour: it jumps to the header and runs the body, and `return` (or the body's end) comes **back** to the calling line. |
| 3.5 Parameters and arguments | **parameters** are the names in the header, **arguments** the values in the call; **positional** arguments are matched by place, and their number must match. |
| 3.6 Default parameters | a **default parameter** (`rate=10`) takes its value from the header when the call leaves it out; in the header, defaults come **after** all the positional parameters; a positional argument goes to the next parameter in order, so name a later default, `fee=29`, a **keyword argument**, to change only it. |
| 3.7 Returning values | `return` sends a value back to the call, which is **replaced** by it, **and ends** the function; a function without `return` gives **`None`**; `return a, b, c` sends back **one tuple**, which the caller may **unpack**: `x, y, z = f()`. |
| 3.8 Scope: local and global | a name made in a function (a parameter, an assignment) is **local**: seen only inside, gone after the call; a name made outside is **global**: read everywhere; to **change** a global name in a function, write `global name` first; without it, `x = x + 1` is an `UnboundLocalError`. |
| 3.9 Passing lists and dictionaries | a function is always given **the object itself**, with a second label on it. If the object **can be changed** (a list, a dictionary), a change made in place under the function's label (`append()`, `L[i] =`, `d[k] =`) is seen by the caller. If it **cannot** (a number, a string, a tuple), the function can only make a **new** object: to get it, the function must `return` it **and** the caller must keep it with `=`; otherwise it is lost. (`L = …` inside a function also makes a new object, so it does not change the caller's list.) |
| 3.10 Modules of your own | a module of your own is a `.py` file of functions; `import store` then `store.discount(800)`; tests go under `if __name__ == "__main__":`. |

## What the exam asks

| Topic | Typical question | Marks | How often |
|---|---|:-:|:-:|
| Output of a program with functions | A function with default parameters called twice; a function that changes a list or a dictionary; `print(..., end="$")` | 2–3 | ★★★ |
| Scope | The output when a function uses `global`; `x = x + 1` inside a function without `global` (an error) | 1 | ★★★ |
| Write a function | "Write a function that takes a list (string, dictionary) and returns (displays) …" | 2–3 | ★★ |
| Correct the code | A function with four errors: a missing colon, a wrong `range()`, `=+`, the wrong value returned | 2 | ★★★ |
| Define or differentiate | `return`; default and positional parameters; global and local variables | 2 | ★★★ |
| `None` | The output of `print()` of a function that has no `return` | 1 | ★★ |
| Assertion and reason | Positional arguments and their order; global and local variables; modules | 1 | ★★ |
| True or false | "Positional parameters must be written after the default parameters" | 1 | ★ |

The stars: ★★★ asked in most papers, ★★ often, ★ sometimes.
