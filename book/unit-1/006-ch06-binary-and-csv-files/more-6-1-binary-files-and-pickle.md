# Online for 6.1: binary files and `pickle`

*Chapter 6 · section 6.1. The book shows one record pickled into `Customers.dat` and back, as Figure 6.1; this page tries three ways to keep the record, reads the bytes of a pickled list, tuple and dictionary, and goes beyond the syllabus to unsafe pickles and JSON*

![Pickling and unpickling one record](../../assets/images/ch06/c06-pickling-v1.png){ width="680" }

*Figure 6.1, larger: `dump()` turns the list into bytes in the file; `load()` turns the bytes back into an equal list.*

## Explained: three routes for one list

A program holds the record `[101, "Asha", 250]` and must keep it in a file. There are three ways to try. Each is run below; the table after them puts the three side by side.

**Route: `write(customer)`**

```python linenums="1"
# route 1: write the list itself
customer = [101, "Asha", 250]
with open("Customer.txt", "w") as f:
    f.write(customer)
```

```text title="Output and error"
Error on line 4:
TypeError: write() argument must be str, not list
```

**Route: `write(str(customer))`**

```python linenums="1"
# route 2: write the list as a string
customer = [101, "Asha", 250]
with open("Customer.txt", "w") as f:
    f.write(str(customer))
with open("Customer.txt") as f:
    back = f.read()
print(back, type(back))
print(back[2])
```

```text title="Output"
[101, 'Asha', 250] <class 'str'>
0
```

**Route: `pickle.dump(customer, f)`**

```python linenums="1"
# route 3: pickle the list
import pickle
customer = [101, "Asha", 250]
with open("Customer.dat", "wb") as f:
    pickle.dump(customer, f)
with open("Customer.dat", "rb") as f:
    back = pickle.load(f)
print(back, type(back))
print(back[2])
```

```text title="Output"
[101, 'Asha', 250] <class 'list'>
250
```

| Route | What happens | What comes back | `back[2]` |
| --- | --- | --- | --- |
| `write(customer)` | `TypeError`: a text file takes only strings | nothing: the file stays empty | — |
| `write(str(customer))` | the 18 characters of the list are written | a **string** that looks like a list | `'0'`, the third character |
| `pickle.dump(customer, f)` | the list is pickled into bytes | an equal **list** | `250`, the points |

**Only the third route gives the list back.** The second looks right when printed, but `back[2]` is the third character of a string, `0`, not the points; to use the values the program would have to cut the string up again. That is the work `pickle` does for us.

## More on 6.1: the bytes of a pickled list, a tuple and a dictionary

`pickle.dumps(obj)` (with an **s**, for "string of bytes") gives the bytes that `dump()` would write, without a file. `pickletools`, a module that comes with Python, names each code in them. Here is the same customer three ways.

### A list: `[101, 'Asha', 250]`, 27 bytes

| Byte | Hex | Code | What it says |
| --: | --- | --- | --- |
| 0 | `80 04` | `PROTO` | the version of the pickle format |
| 2 | `95 10 00 00 00 00 00 00 00` | `FRAME` | how many bytes the object takes after this |
| 11 | `5D` | `EMPTY_LIST` | make a new, empty list |
| 12 | `94` | `MEMOIZE` | remember the object just made |
| 13 | `28` | `MARK` | the items start here |
| 14 | `4B 65` | `BININT1` | a whole number from 0 to 255, in one byte 101 |
| 16 | `8C 04 41 73 68 61` | `SHORT_BINUNICODE` | a string; the next byte gives its length 'Asha' |
| 22 | `94` | `MEMOIZE` | remember the object just made |
| 23 | `4B FA` | `BININT1` | a whole number from 0 to 255, in one byte 250 |
| 25 | `65` | `APPENDS` | put the items since the mark into the list |
| 26 | `2E` | `STOP` | the object is complete |

### A tuple: `(101, 'Asha', 250)`, 25 bytes

| Byte | Hex | Code | What it says |
| --: | --- | --- | --- |
| 0 | `80 04` | `PROTO` | the version of the pickle format |
| 2 | `95 0E 00 00 00 00 00 00 00` | `FRAME` | how many bytes the object takes after this |
| 11 | `4B 65` | `BININT1` | a whole number from 0 to 255, in one byte 101 |
| 13 | `8C 04 41 73 68 61` | `SHORT_BINUNICODE` | a string; the next byte gives its length 'Asha' |
| 19 | `94` | `MEMOIZE` | remember the object just made |
| 20 | `4B FA` | `BININT1` | a whole number from 0 to 255, in one byte 250 |
| 22 | `87` | `TUPLE3` | make a tuple of the three items above |
| 23 | `94` | `MEMOIZE` | remember the object just made |
| 24 | `2E` | `STOP` | the object is complete |

### A dictionary: `{'id': 101, 'name': 'Asha', 'points': 250}`, 48 bytes

| Byte | Hex | Code | What it says |
| --: | --- | --- | --- |
| 0 | `80 04` | `PROTO` | the version of the pickle format |
| 2 | `95 25 00 00 00 00 00 00 00` | `FRAME` | how many bytes the object takes after this |
| 11 | `7D` | `EMPTY_DICT` | make a new, empty dictionary |
| 12 | `94` | `MEMOIZE` | remember the object just made |
| 13 | `28` | `MARK` | the items start here |
| 14 | `8C 02 69 64` | `SHORT_BINUNICODE` | a string; the next byte gives its length 'id' |
| 18 | `94` | `MEMOIZE` | remember the object just made |
| 19 | `4B 65` | `BININT1` | a whole number from 0 to 255, in one byte 101 |
| 21 | `8C 04 6E 61 6D 65` | `SHORT_BINUNICODE` | a string; the next byte gives its length 'name' |
| 27 | `94` | `MEMOIZE` | remember the object just made |
| 28 | `8C 04 41 73 68 61` | `SHORT_BINUNICODE` | a string; the next byte gives its length 'Asha' |
| 34 | `94` | `MEMOIZE` | remember the object just made |
| 35 | `8C 06 70 6F 69 6E 74 73` | `SHORT_BINUNICODE` | a string; the next byte gives its length 'points' |
| 43 | `94` | `MEMOIZE` | remember the object just made |
| 44 | `4B FA` | `BININT1` | a whole number from 0 to 255, in one byte 250 |
| 46 | `75` | `SETITEMS` | put the key–value pairs since the mark into the dictionary |
| 47 | `2E` | `STOP` | the object is complete |

**What the tables show.** The three hold the same values, `101`, `Asha` and `250`, each kept the same way: a small number in two bytes (the code `K` and the number), a short string as its code, its length and its letters. They differ in the codes that build the object around them: a list is made empty and filled (`APPENDS`); a tuple is made from the three items at once (`TUPLE3`); a dictionary also keeps its keys, so it takes 48 bytes against 27. The last code, `STOP` (`2E`, a full stop), tells `load()` where the object ends: that is how each `load()` knows where to stop.

## Beyond the syllabus: why an unknown pickled file is unsafe

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

A pickled file holds codes, and one kind of code says "call this function". `load()` follows the codes, so it can run a function while it reads. The program below makes such a pickle; here the function is only `print()`:

```python linenums="1"
# a pickle that runs code when it is loaded (here it only prints)
import pickle

class Trick:
    def __reduce__(self):
        return (print, ("This line ran inside load()!",))

data = pickle.dumps(Trick())
print("Loading ...")
obj = pickle.loads(data)
print(obj)
```

```text title="Output"
Loading ...
This line ran inside load()!
None
```

The line was printed **by `loads()`**, before the program printed anything itself. A file from a stranger could name a function that deletes files in place of `print()`. So **load only the files your own program wrote**. A school program does: it writes `Customers.dat` and reads it back.

</div>

## Beyond the syllabus: JSON, a text form of the same data

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

**JSON** keeps lists, dictionaries, strings and numbers as **text**, in a form close to Python's. A JSON file can be read in a text editor and by programs in other languages, and loading it runs no code.

```python linenums="1"
# the same record as JSON, a text form
import json
customer = [101, "Asha", 250]
with open("Customer.json", "w") as f:
    json.dump(customer, f)
with open("Customer.json") as f:
    back = json.load(f)
print(back, back[2] + 50)
print(json.loads(json.dumps((101, "Asha", 250))))
```

```text title="Output"
[101, 'Asha', 250] 300
[101, 'Asha', 250]
```

```text title="Customer.json · after the run"
[101, "Asha", 250]
```

The file is text: the string is in double quotes, as JSON writes it. Two things are lost: a tuple comes back as a list (the last line), and only simple values can be kept. `pickle` keeps any Python object, tuples as tuples; JSON is for data that other programs, or people, will read.

</div>

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
