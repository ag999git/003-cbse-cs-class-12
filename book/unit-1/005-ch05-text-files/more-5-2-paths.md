# Online for 5.2: paths

*Chapter 5 · section 5.2. The book has the store's folders, as Figure 5.2, and the absolute and relative paths of one file; this page finds the working folder, opens files in other folders, and lists a folder with the `os` module*

![The store's folders](../../assets/images/ch05/c05-folder-tree-v1.png){ width="680" }

*Figure 5.2, larger: the absolute path starts at the drive; the relative path starts at the working folder.*

## More on 5.2: finding the working folder

A relative path such as `"Stock.txt"` or `"Orders/May.txt"` is counted from the **working folder**: the folder Python is working in while the program runs. It is not always the program's own folder, so it is worth knowing where it is in each way of running a program.

| How the program is run | Its working folder |
| --- | --- |
| IDLE: **Run → Run Module** (F5) | the folder the program is saved in: IDLE moves there first |
| A command window: `py app.py` | the folder the window is in when you type the command, which may not be the program's folder |
| A notebook on Colab | the folder `/content`, where the files you upload go |
| Another editor | often the folder that is open in the editor: see where its "Run" starts |

**To see it,** ask Python. `os.getcwd()` ("get the current working directory") gives the working folder's whole path, such as `C:\Store`; `os.path.basename()` keeps only its last part. This program was run in a folder named `Store`:

```python linenums="1"
# which folder is this program working in?
import os
print(os.path.basename(os.getcwd()))
```

```text title="Output"
Store
```

## More on 5.2: opening a file in another folder

The store's folders of Figure 5.2: `Stock.txt` in `C:\Store`, and `May.txt` in `C:\Store\Orders`. The three programs below were run in those folders.

**One folder down.** From `C:\Store`, the path goes into `Orders`. On Windows Python takes `/` or `\` between the folders; in a string a `\` is written `\\` (or the string is a raw string, `r"..."`), because `\` starts an escape sequence such as `\n`.

```python linenums="1"
# from C:\Store: a file one folder down
with open("Orders/May.txt") as f:
    print(f.readline(), end="")
with open("Orders\\May.txt") as f:
    print(f.readline(), end="")
```

```text title="Output"
Order 101 Kurta M
Order 101 Kurta M
```

**One folder up.** From `C:\Store\Orders`, `..` means "the folder above": `../Stock.txt` is `C:\Store\Stock.txt`.

```python linenums="1"
# from C:\Store\Orders: a file one folder up
with open("../Stock.txt") as f:
    print(f.readline(), end="")
```

```text title="Output"
Kurta M 12
```

**The name alone, from the wrong folder.** `Stock.txt` is not in `C:\Store\Orders`, so Python cannot find it, though it is on the disk one folder up:

```python linenums="1"
# from C:\Store\Orders: the name alone
with open("Stock.txt") as f:
    print(f.readline(), end="")
```

```text title="Output"
Error on line 2:
FileNotFoundError: [Errno 2] No such file or directory: 'Stock.txt'
```

When `open()` cannot find a file that is there, look first at the working folder, then at the path. An absolute path, `r"C:\Store\Stock.txt"`, finds the file from any working folder, but only on a computer whose folders are the same; that is why the book's programs keep their files beside them and use the name alone.

## Beyond the syllabus: the `os` module

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

The `os` module ("operating system") lets a program look at folders and files. Two of its functions answer the questions of this section: `os.listdir()` gives the names in the working folder (files and folders alike), and `os.path.exists(path)` says whether a path leads to a file or folder. Run in `C:\Store`, where the program itself is saved as `program.py`:

```python linenums="1"
# what is in this folder?
import os
print(sorted(os.listdir()))
print(os.path.exists("Stock.txt"))
print(os.path.exists("June.txt"))
print(os.path.exists("Orders/May.txt"))
```

```text title="Output"
['Orders', 'Stock.txt', 'program.py']
True
False
True
```

`sorted()` puts the names in order: `os.listdir()` gives them in the order the disk keeps them. `os.path.exists()` gives a second way to avoid `FileNotFoundError`, by asking first; `try` (Chapter 4, and the 5.3 page) asks afterwards:

```python linenums="1"
# open the file only if it is there
import os
if os.path.exists("June.txt"):
    with open("June.txt") as f:
        print(f.read(), end="")
else:
    print("No orders for June yet")
```

```text title="Output"
No orders for June yet
```

The module can also make folders (`os.mkdir()`), rename files (`os.rename()`) and delete them (`os.remove()`). None of this is in the syllabus.

</div>

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
