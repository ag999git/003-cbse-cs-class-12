# Online for 5.8: the text-file function

*Chapter 5 · section 5.8. The book has the method in steps, Figures 5.6 and 5.7 and the three practicals; this page copies a file, deletes a line and puts one in, has twenty new tests in the papers' shape, and traces two functions turn by turn*

![The text-file function](../../assets/images/ch05/c05-function-steps-v2.png){ width="460" }

*Figure 5.6, larger: the shape is the same in every question.*

![One line through split(), [2], int() and < 10](../../assets/images/ch05/c05-split-chain-v1.png){ width="680" }

*Figure 5.7, larger: the first line of `Stock.txt` through each step of the test, with the type of each value.*

## More on 5.8: copying a file, deleting a line, putting in a line

Three programs that change a whole file, from the author's own book of 2019 (section 15.4.3 and 15.6), written here in this book's way. Each one reads, changes and writes; each flowchart has the numbers of its program's steps.

### Copying a file

![Copy a file](../../assets/images/ch05/c05-copy-flow.png){ width="380" }

*Copy a file: steps 2 to 4 are lines 3 to 6.*

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

```python linenums="1"
# copy a file, line by line
def copy_file(source, target):
    with open(source) as old:
        with open(target, "w") as new:
            for line in old:
                new.write(line)

copy_file("Stock.txt", "Stock-copy.txt")
print("Copied")
```

```text title="Output"
Copied
```

```text title="Stock-copy.txt · after the run"
Kurta M 12
Jeans L 5
Shirt S 8
```

Two files are open at once, one to read (step 2, line 3) and one to write (line 4). The loop (step 3) reads a line at a time, and each line keeps its `\n`, so `write()` (step 4) needs none. A file of any size is copied this way using the memory of one line.

### Deleting a line by its number

![Delete a line by its number](../../assets/images/ch05/c05-delete-line-flow.png){ width="460" }

*Delete a line: step 2 is lines 3–4, step 3 line 5, step 4 line 8, step 5 lines 9–11, step 6 line 6.*

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
Cap S 20
```

```python linenums="1"
# delete a line by its number (1 is the first line)
def delete_line(name, number):
    with open(name) as f:
        lines = f.readlines()
    if number < 1 or number > len(lines):
        print("The file has only", len(lines), "lines")
    else:
        gone = lines.pop(number - 1)
        with open(name, "w") as f:
            f.writelines(lines)
        print("Deleted:", gone.rstrip())

delete_line("Stock.txt", 2)
delete_line("Stock.txt", 9)
```

```text title="Output"
Deleted: Jeans L 5
The file has only 3 lines
```

```text title="Stock.txt · after the run"
Kurta M 12
Shirt S 8
Cap S 20
```

A text file cannot lose a line in the middle while it is open: the bytes after it would all have to move. So the program reads every line into a list (step 2), takes the line out of the **list** with `pop()` (step 4), and writes the whole list back in `w` (step 5), which empties the file first. Line 2 of the user is position 1 of the list, so `pop(number - 1)`. The test of step 3 stops a number the file does not have: the second call asks for line 9 of a file that now has three, and nothing is changed.

### Putting in a new line

![Put in a new line](../../assets/images/ch05/c05-insert-line-flow.png){ width="380" }

*Put in a line: step 2 is lines 3–4, step 3 line 5, step 4 lines 6–7.*

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

```python linenums="1"
# put in a new line, so that it becomes line number `number`
def insert_line(name, number, text):
    with open(name) as f:
        lines = f.readlines()
    lines.insert(number - 1, text + "\n")
    with open(name, "w") as f:
        f.writelines(lines)

insert_line("Stock.txt", 2, "Top XL 7")
print("Put in")
```

```text title="Output"
Put in
```

```text title="Stock.txt · after the run"
Kurta M 12
Top XL 7
Jeans L 5
Shirt S 8
```

The same idea: read the list, change the list, write the list. `insert(1, …)` puts `Top XL 7` before position 1, so it becomes line 2, and the `\n` added to it keeps it a line of its own. The 2019 book shows a second way, for a file too large to hold in a list: read the old file a line at a time into a new one, writing the new line on the way, then put the new file in place of the old.

## Practice: the text-file function

Twenty new questions in the shape of the papers' 3-mark question: "Write a function that …". Every one reads `Shop.txt`. For each, decide first what to read (characters, words or lines) and the test of step 5, then write the function; the answer shows the test, a function that gives the marks, and what it prints for this file.

```text title="Shop.txt · the file"
Delivery was quick and the kurta fits well.
The jeans are too long for me.
Excellent quality at a fair price!
Size M was out of stock again.
Will order again in 2025.
```

**1.** Write a function that reads `Shop.txt` and counts the lines that start with `The`.

??? success "Answer"

    Read it as **lines**; the test: `line.startswith("The")`.

    ```python linenums="1"
    def count_the():
        count = 0
        with open("Shop.txt") as f:
            for line in f:
                if line.startswith("The"):
                    count = count + 1
        return count

    print(count_the())
    ```

    ```text title="Output"
    1
    ```

**2.** Write a function that reads `Shop.txt` and counts the words that start with a vowel.

??? success "Answer"

    Read it as **words**; the test: `word[0] in "aeiouAEIOU"`.

    ```python linenums="1"
    def vowel_words():
        count = 0
        with open("Shop.txt") as f:
            for word in f.read().split():
                if word[0] in "aeiouAEIOU":
                    count = count + 1
        return count

    print(vowel_words())
    ```

    ```text title="Output"
    11
    ```

**3.** Write a function that reads `Shop.txt` and counts the digits.

??? success "Answer"

    Read it as **characters**; the test: `ch.isdigit()`.

    ```python linenums="1"
    def count_digits():
        count = 0
        with open("Shop.txt") as f:
            for ch in f.read():
                if ch.isdigit():
                    count = count + 1
        return count

    print(count_digits())
    ```

    ```text title="Output"
    4
    ```

**4.** Write a function that reads `Shop.txt` and displays the lines with more than 6 words.

??? success "Answer"

    Read it as **lines**; the test: `len(line.split()) > 6`.

    ```python linenums="1"
    def long_lines():
        with open("Shop.txt") as f:
            for line in f:
                if len(line.split()) > 6:
                    print(line.rstrip())

    long_lines()
    ```

    ```text title="Output"
    Delivery was quick and the kurta fits well.
    The jeans are too long for me.
    Size M was out of stock again.
    ```

**5.** Write a function that reads `Shop.txt` and counts the word `the`, in capital or small letters.

??? success "Answer"

    Read it as **words**; the test: `word.lower() == "the"`.

    ```python linenums="1"
    def count_word_the():
        count = 0
        with open("Shop.txt") as f:
            for word in f.read().split():
                if word.lower() == "the":
                    count = count + 1
        return count

    print(count_word_the())
    ```

    ```text title="Output"
    2
    ```

**6.** Write a function that reads `Shop.txt` and displays the words longer than 6 characters.

??? success "Answer"

    Read it as **words**; the test: `len(word) > 6`.

    ```python linenums="1"
    def long_words():
        with open("Shop.txt") as f:
            for word in f.read().split():
                if len(word) > 6:
                    print(word)

    long_words()
    ```

    ```text title="Output"
    Delivery
    Excellent
    quality
    ```

**7.** Write a function that reads `Shop.txt` and counts the capital letters.

??? success "Answer"

    Read it as **characters**; the test: `ch.isupper()`.

    ```python linenums="1"
    def count_capitals():
        count = 0
        with open("Shop.txt") as f:
            for ch in f.read():
                if ch.isupper():
                    count = count + 1
        return count

    print(count_capitals())
    ```

    ```text title="Output"
    6
    ```

**8.** Write a function that reads `Shop.txt` and displays the lines that end with `!`.

??? success "Answer"

    Read it as **lines**; the test: `line.rstrip().endswith("!")`.

    ```python linenums="1"
    def show_exclaim():
        with open("Shop.txt") as f:
            for line in f:
                if line.rstrip().endswith("!"):
                    print(line.rstrip())

    show_exclaim()
    ```

    ```text title="Output"
    Excellent quality at a fair price!
    ```

**9.** Write a function that reads `Shop.txt` and counts the spaces.

??? success "Answer"

    Read it as **characters**; the test: `ch == " "`.

    ```python linenums="1"
    def count_spaces():
        count = 0
        with open("Shop.txt") as f:
            for ch in f.read():
                if ch == " ":
                    count = count + 1
        return count

    print(count_spaces())
    ```

    ```text title="Output"
    28
    ```

**10.** Write a function that reads `Shop.txt` and displays the longest line.

??? success "Answer"

    Read it as **lines**; the test: `len(line) > len(longest)`.

    ```python linenums="1"
    def longest_line():
        longest = ""
        with open("Shop.txt") as f:
            for line in f:
                if len(line) > len(longest):
                    longest = line
        print(longest.rstrip())

    longest_line()
    ```

    ```text title="Output"
    Delivery was quick and the kurta fits well.
    ```

**11.** Write a function that reads `Shop.txt` and counts the lines that have the word `stock` in them.

??? success "Answer"

    Read it as **lines**; the test: `"stock" in line`.

    ```python linenums="1"
    def stock_lines():
        count = 0
        with open("Shop.txt") as f:
            for line in f:
                if "stock" in line:
                    count = count + 1
        return count

    print(stock_lines())
    ```

    ```text title="Output"
    1
    ```

**12.** Write a function that reads `Shop.txt` and displays every line with its number in front.

??? success "Answer"

    Read it as **lines**; the test: none: every line is shown, with `number = number + 1`.

    ```python linenums="1"
    def numbered():
        number = 0
        with open("Shop.txt") as f:
            for line in f:
                number = number + 1
                print(number, line.rstrip())

    numbered()
    ```

    ```text title="Output"
    1 Delivery was quick and the kurta fits well.
    2 The jeans are too long for me.
    3 Excellent quality at a fair price!
    4 Size M was out of stock again.
    5 Will order again in 2025.
    ```

**13.** Write a function that reads `Shop.txt` and counts the words that end with `s`.

??? success "Answer"

    Read it as **words**; the test: `word.endswith("s")`.

    ```python linenums="1"
    def s_words():
        count = 0
        with open("Shop.txt") as f:
            for word in f.read().split():
                if word.endswith("s"):
                    count = count + 1
        return count

    print(s_words())
    ```

    ```text title="Output"
    4
    ```

**14.** Write a function that reads `Shop.txt` and displays the words of exactly four characters.

??? success "Answer"

    Read it as **words**; the test: `len(word) == 4`.

    ```python linenums="1"
    def four_words():
        with open("Shop.txt") as f:
            for word in f.read().split():
                if len(word) == 4:
                    print(word)

    four_words()
    ```

    ```text title="Output"
    fits
    long
    fair
    Size
    Will
    ```

**15.** Write a function that reads `Shop.txt` and counts the vowels.

??? success "Answer"

    Read it as **characters**; the test: `ch in "aeiouAEIOU"`.

    ```python linenums="1"
    def count_vowels():
        count = 0
        with open("Shop.txt") as f:
            for ch in f.read():
                if ch in "aeiouAEIOU":
                    count = count + 1
        return count

    print(count_vowels())
    ```

    ```text title="Output"
    51
    ```

**16.** Write a function that reads `Shop.txt` and displays the lines that start with a capital `S` or `W`.

??? success "Answer"

    Read it as **lines**; the test: `line[0] in "SW"`.

    ```python linenums="1"
    def s_or_w():
        with open("Shop.txt") as f:
            for line in f:
                if line[0] in "SW":
                    print(line.rstrip())

    s_or_w()
    ```

    ```text title="Output"
    Size M was out of stock again.
    Will order again in 2025.
    ```

**17.** Write a function that reads `Shop.txt` and counts the lines of the file.

??? success "Answer"

    Read it as **lines**; the test: none: every line is counted.

    ```python linenums="1"
    def count_lines():
        count = 0
        with open("Shop.txt") as f:
            for line in f:
                count = count + 1
        return count

    print(count_lines())
    ```

    ```text title="Output"
    5
    ```

**18.** Write a function that reads `Shop.txt` and displays the first word of each line.

??? success "Answer"

    Read it as **lines**; the test: none: `line.split()[0]` of every line.

    ```python linenums="1"
    def first_words():
        with open("Shop.txt") as f:
            for line in f:
                print(line.split()[0])

    first_words()
    ```

    ```text title="Output"
    Delivery
    The
    Excellent
    Size
    Will
    ```

**19.** Write a function that reads `Shop.txt` and displays the words with `e` in them twice or more.

??? success "Answer"

    Read it as **words**; the test: `word.count("e") >= 2`.

    ```python linenums="1"
    def two_e():
        with open("Shop.txt") as f:
            for word in f.read().split():
                if word.count("e") >= 2:
                    print(word)

    two_e()
    ```

    ```text title="Output"
    Delivery
    Excellent
    ```

**20.** Write a function that reads `Shop.txt` and counts the characters that are not spaces or line ends.

??? success "Answer"

    Read it as **characters**; the test: `ch not in " \n"`.

    ```python linenums="1"
    def count_marks():
        count = 0
        with open("Shop.txt") as f:
            for ch in f.read():
                if ch not in " \n":
                    count = count + 1
        return count

    print(count_marks())
    ```

    ```text title="Output"
    134
    ```

## Trace it yourself

Two functions run on a small file, a turn at a time. Copy the table, fill in each row by hand, then open the answer. This is how the book's table of `count_low_stock()` was made: by running the function and writing down the loop variable and `count` at each turn.

### 1. `long_words()`

```text title="Tag.txt · the file"
New kurtas in
sizes S to XL
```

```python linenums="1"
def long_words():
    count = 0
    with open("Tag.txt") as f:
        for word in f.read().split():
            if len(word) > 4:
                count = count + 1
    return count

print(long_words())
```

| Turn | `word` | `len(word) > 4` | `count` after |
| :-: | --- | :-: | :-: |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |
| 6 |  |  |  |
| 7 |  |  |  |

??? success "Answer"

    | Turn | `word` | `len(word) > 4` | `count` after |
    | :-: | --- | :-: | :-: |
    | 1 | `New` | False | 0 |
    | 2 | `kurtas` | True | 1 |
    | 3 | `in` | False | 1 |
    | 4 | `sizes` | True | 2 |
    | 5 | `S` | False | 2 |
    | 6 | `to` | False | 2 |
    | 7 | `XL` | False | 2 |

    The function returns `2`, and `print()` shows it.

### 2. `lines_with_capital_s()`

```text title="Tag.txt · the file"
New kurtas in
sizes S to XL
```

```python linenums="1"
def lines_with_capital_s():
    count = 0
    with open("Tag.txt") as f:
        for line in f:
            if "S" in line:
                count = count + 1
    return count

print(lines_with_capital_s())
```

| Turn | `line` | `"S" in line` | `count` after |
| :-: | --- | :-: | :-: |
| 1 |  |  |  |
| 2 |  |  |  |

??? success "Answer"

    | Turn | `line` | `"S" in line` | `count` after |
    | :-: | --- | :-: | :-: |
    | 1 | `'New kurtas in\n'` | False | 0 |
    | 2 | `'sizes S to XL\n'` | True | 1 |

    The function returns `1`, and `print()` shows it.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
