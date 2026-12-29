# Online for 5.7: `seek()` and `tell()`

*Chapter 5 · section 5.7. The book has the pointer program and Figure 5.5 on Windows; this page sets the numbers that Colab and Linux give beside them, and shows `seek()` in a binary file*

![The file pointer in Stock.txt](../../assets/images/ch05/c05-file-pointer-v1.png){ width="680" }

*Figure 5.5, larger: where the pointer is after each call, on Windows.*

## More on 5.7: the Windows numbers and the Linux numbers

The program of section 5.7, run twice on `Stock.txt`: once as written by Python on Windows, where each line end is two bytes on the disk, and once as written on Linux, where it is one byte. Google Colab runs on Linux, so a notebook gives the second column.

```python linenums="1"
# move through the stock list and back
with open("Stock.txt") as stock_file:
    print(stock_file.tell())
    print(stock_file.read(5))
    print(stock_file.tell())
    stock_file.readline()
    print(stock_file.tell())
    stock_file.seek(0)
    print(stock_file.read(5))
    print(stock_file.seek(0, 2))
```

| Line | Prints | Windows | Linux, Colab |  |
| :-: | --- | :-: | :-: | --- |
| 3 | `print(stock_file.tell())` | `0` | `0` | the same |
| 4 | `print(stock_file.read(5))` | `Kurta` | `Kurta` | the same |
| 5 | `print(stock_file.tell())` | `5` | `5` | the same |
| 7 | `print(stock_file.tell())` | `12` | `11` | one byte less for each line end passed |
| 9 | `print(stock_file.read(5))` | `Kurta` | `Kurta` | the same |
| 10 | `print(stock_file.seek(0, 2))` | `34` | `31` | one byte less for each line end passed |

Only the numbers that count **past a line end** differ. After `readline()` the pointer is past one line end: 12 on Windows, 11 on Linux. At the end of the file it is past three: 34 and 31. The characters read are the same, `Kurta` each time, because Python reads either line end as one `\n`. Both numbers are right for their computer. In a written answer about `tell()` after a line end, say which you count: a line end is two bytes on Windows and one on Linux.

## See it: the file pointer

The interactive page [the file pointer](see-it-the-file-pointer.md) also steps through this program a line at a time: the pointer moves along a strip of `Stock.txt`, with what `tell()` gives after each step

## Beyond the syllabus: `seek()` in a binary file

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

In a text file `seek()` takes only a place counted from the start, or 0 from the pointer or the end (section 5.7): a character may be more than one byte, so Python will not count back over bytes it would have to turn into characters. A file opened in **binary** mode, `"rb"`, gives bytes, not characters, and there `seek()` can count from anywhere:

```python linenums="1"
# the same file, opened as bytes
with open("Stock.txt", "rb") as f:
    f.seek(-3, 2)
    print(f.read())
    f.seek(6)
    f.seek(2, 1)
    print(f.tell(), f.read(2))
```

```text title="Output"
b'8\r\n'
8 b'12'
```

`seek(-3, 2)` goes three bytes back from the end; `read()` gives the bytes `8`, `\r` and `\n`, the last number and the two-byte line end of Windows, as a **bytes** value, written `b'...'`. `seek(6)` and then `seek(2, 1)` go to byte 6 and two bytes on, to 8, where `12` starts. The same first move in a text file:

```python linenums="1"
# the same moves in a text file
with open("Stock.txt") as f:
    f.seek(-3, 2)
```

```text title="Output"
Error on line 3:
io.UnsupportedOperation: can't do nonzero end-relative seeks
```

Chapter 6 opens binary files to keep lists and dictionaries with `pickle`; moving by bytes in them is not in the syllabus.

</div>

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
