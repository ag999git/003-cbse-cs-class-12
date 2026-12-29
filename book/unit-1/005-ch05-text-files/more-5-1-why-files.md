# Online for 5.1: why files

*Chapter 5 · section 5.1. The book has one record written three ways, as Figure 5.1; this page shows the three files byte by byte, and why a ₹ takes three bytes*

![One record written three ways](../../assets/images/ch05/c05-three-ways-v1.png){ width="680" }

*Figure 5.1, larger: one record written three ways, by a real program.*

## More on 5.1: the three files, byte by byte

A text editor and a **hex viewer** look at the same bytes. The editor turns each byte into a character; the hex viewer shows each byte as a number, in base 16 (`4B` is 75, the code of `K`). Here is the record "a kurta of size M, 12 in stock" in the three files of Figure 5.1, byte by byte. The files were written by the program in the box at the end of this part, on Windows.

### `Stock.txt`: a text file, 12 bytes

| Byte | Hex | Decimal | Shows as |
| :-: | :-: | --: | --- |
| 1 | `4B` | 75 | `K` |
| 2 | `75` | 117 | `u` |
| 3 | `72` | 114 | `r` |
| 4 | `74` | 116 | `t` |
| 5 | `61` | 97 | `a` |
| 6 | `20` | 32 | a space |
| 7 | `4D` | 77 | `M` |
| 8 | `20` | 32 | a space |
| 9 | `31` | 49 | `1` |
| 10 | `32` | 50 | `2` |
| 11 | `0D` | 13 | `\r`, carriage return |
| 12 | `0A` | 10 | `\n`, line feed |

Every byte is one character. The number 12 is **two characters**, `1` (`31`) and `2` (`32`). The line ends with **two** bytes, `0D 0A`: a carriage return and a line feed. That is how Windows ends a line on the disk; Python reads the pair as one `\n`, and writes `\n` as the pair (section 5.7 counts them). On Linux and on Colab a line ends with `0A` alone, so the same file is 11 bytes there.

### `Stock.csv`: a CSV file, 12 bytes

The same twelve bytes, but bytes 6 and 8 are `2C`, a comma, in place of `20`, a space: `4B 75 72 74 61 2C 4D 2C 31 32 0D 0A`. A CSV file is a text file whose values are split by commas, so a spreadsheet can put each value in a column of its own. Chapter 6 reads and writes CSV files with the `csv` module.

### `Stock.dat`: a binary file, 30 bytes

| From byte | Hex | What a text editor shows |
| --- | --- | --- |
| 1 | `80 04 95 13 00 00 00 00` | `········` |
| 9 | `00 00 00 5D 94 28 8C 05` | `···]·(··` |
| 17 | `4B 75 72 74 61 94 8C 01` | `Kurta···` |
| 25 | `4D 94 4B 0C 65 2E` | `M·K·e.` |

The words `Kurta` and `M` can still be found in it, but between them are bytes that are not letters at all: the codes that `pickle` (Chapter 6) writes to say "a list starts here", "a string of 5 characters follows". The 12 is **one byte**, `0C`, at byte 28, after the code `K` (`4B`), which says "a small whole number follows". A text editor turns each such byte into an odd character or a dot. Only a program that knows the codes, `pickle.load()`, can read the list back.

|  | `Stock.txt` | `Stock.csv` | `Stock.dat` |
| --- | :-: | :-: | :-: |
| Bytes on Windows | 12 | 12 | 30 |
| The number 12 is | two characters, `31 32` | two characters, `31 32` | one byte, `0C` |
| A text editor shows | the record | the record, with commas | dots and odd characters |
| Read back with | `read()`, `readline()` … | the `csv` module (Chapter 6) | `pickle.load()` (Chapter 6) |

??? success "The program that wrote the three files"

    ```python linenums="1"
    # write one record of the store three ways
    import pickle

    with open("Stock.txt", "w") as f:
        f.write("Kurta M 12\n")
    with open("Stock.csv", "w") as f:
        f.write("Kurta,M,12\n")
    with open("Stock.dat", "wb") as f:
        pickle.dump(["Kurta", "M", 12], f)
    ```

    It prints nothing; it leaves the three files in its folder.

## Beyond the syllabus: why a ₹ takes three bytes

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

The files of this book hold only English letters, digits and signs: each is one byte, from a table of 128 codes called **ASCII**. A text file can hold any character of any language, `₹`, `é` or `क`, but there are far more of them than one byte can number. The usual way to store them, **UTF-8**, keeps the ASCII characters as one byte each and gives every other character two, three or four bytes. `₹` takes three: `E2 82 B9`.

```python linenums="1"
# a price with the rupee sign
with open("Price.txt", "w", encoding="utf-8") as f:
    f.write("Kurta ₹799\n")

with open("Price.txt", encoding="utf-8") as f:
    text = f.read()
print(text, end="")
print(len(text), "characters")
print(len("₹".encode("utf-8")), "bytes for ₹")
```

```text title="Output"
Kurta ₹799
11 characters
3 bytes for ₹
```

`Kurta ₹799` and its line end are 11 characters but 14 bytes on the disk: 8 for the ASCII characters, 3 for `₹`, 2 for the line end on Windows. That is one more reason why `tell()` counts bytes, and why the book keeps to ASCII files.

**The encoding must be the same when the file is read.** `encoding="utf-8"` says which table to use. Read the same file with another table, `cp1252` (an old Windows one), and each of the three bytes of `₹` becomes a character of its own:

```python linenums="1"
# the same file read with another encoding
with open("Price.txt", encoding="cp1252") as f:
    print(f.read(), end="")
```

```text title="Output"
Kurta â‚¹799
```

So a file with characters beyond ASCII is written and read with the same `encoding="utf-8"`. `encoding` is not in the syllabus; the examination files are plain English text.

</div>

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
