# Online for 5.4: the six modes

*Chapter 5 · section 5.4. The book has the six modes in a table and Figure 5.3; this page runs every mode on the same file, with the file after each run, and adds the `x` mode*

![Which mode?](../../assets/images/ch05/c05-which-mode-v2.png){ width="700" }

*Figure 5.3, larger: four questions lead to each of the six modes.*

## More on 5.4: each mode run on the same file

`Note.txt` holds one line, `Hello`. The same program is run in each mode, on a fresh copy of the file: it opens the file, writes `XY`, goes back to the start with `seek(0)` and reads the whole file. The book's table "One file, six modes" shows the file after the write; here is everything each run gives. The file and what `read()` gives are shown as Python shows a string, so that each `\n` can be seen.

```text title="Note.txt · the file"
Hello
```

| Mode | What happened | `read()` after `seek(0)` | `Note.txt` after the run |
| --- | --- | --- | --- |
| `r` | line 3: `io.UnsupportedOperation: not writable` | — | `'Hello\n'` (unchanged) |
| `r+` | writes, then reads | `'XYllo\n'` | `'XYllo\n'` |
| `w` | writes; then line 5: `io.UnsupportedOperation: not readable` | — | `'XY'` |
| `w+` | writes, then reads | `'XY'` | `'XY'` |
| `a` | writes; then line 5: `io.UnsupportedOperation: not readable` | — | `'Hello\nXY'` |
| `a+` | writes, then reads | `'Hello\nXY'` | `'Hello\nXY'` |

**Reading the table.**

- `r` cannot write at all, and `w` and `a` cannot read: each mode without `+` does one thing.
- `r+` keeps the file and writes **over** its first two characters: `Hello` becomes `XYllo`, and the line end stays.
- `w` and `w+` empty the file as they open it, so only `XY` is left, with no line end.
- `a` and `a+` keep the file and write at its **end**, after its line end, so `XY` is a second line, with no line end of its own. In `a+`, `seek(0)` lets `read()` start at the beginning, but a write would still go to the end.

**When `Note.txt` is not there,** each mode was run again in an empty folder:

| Mode | No `Note.txt` in the folder |
| --- | --- |
| `r` | `FileNotFoundError` |
| `r+` | `FileNotFoundError` |
| `w` | makes an empty `Note.txt` |
| `w+` | makes an empty `Note.txt` |
| `a` | makes an empty `Note.txt` |
| `a+` | makes an empty `Note.txt` |

## See it: which mode?

The interactive page [which mode?](see-it-which-mode.md) asks the questions of Figure 5.3, shows the mode they lead to, with Figure 5.3 lit up along the way, and runs a short program in that mode on `Note.txt`

## Beyond the syllabus: the `x` mode

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

`w` empties a file without a word of warning: one wrong mode, and a day's bills are gone. The mode `x` ("exclusive") makes a **new** file for writing, and refuses if the file is already there.

```python linenums="1"
# x: make a new file, never empty an old one
with open("Bill.txt", "x") as f:
    f.write("Bill 1: Kurta 799\n")
print("Bill.txt made")
```

```text title="Output: the first run"
Bill.txt made
```

```text title="Bill.txt · after the run"
Bill 1: Kurta 799
```

Run it a second time, with `Bill.txt` now in the folder:

```text title="Output: the second run"
Error on line 2:
FileExistsError: [Errno 17] File exists: 'Bill.txt'
```

The file is not touched; its bill is still there. With `try` and `except FileExistsError:` a program can then ask for another name. `x` is not one of the syllabus's six modes, and the papers do not ask it.

</div>

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
