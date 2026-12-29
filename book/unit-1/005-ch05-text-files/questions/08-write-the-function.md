# Chapter 5: Files and text files: Write the function (12)

*Chapter 5 · Questions (online). Three marks each, as in the papers. As the book says in 5.8, the marking schemes give about ½ mark to each step of the method and 1 mark to the test. Write your function, then open the answer: it is one correct answer, run on the file shown. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. The files are written as Python on Windows writes them, so a line end is two bytes on the disk.*

**Q1.** Write a function `count_starts()` that counts and displays, separately, the lines of the text file `Comments.txt` that start with a capital letter and those that start with a small letter. Blank lines are not counted. *(E · 5.8 · Based on: CBSE 2024)*

```text title="Comments.txt · the file"
Great fit
soft fabric
Fast delivery

loved the colour
Will buy again
```

??? success "Answer"

    The test: `line[0].isupper()`, `line[0].islower()`.

    ```python linenums="1"
    def count_starts():
        capital = 0
        small = 0
        with open("Comments.txt") as f:
            for line in f:
                if line[0].isupper():
                    capital += 1
                elif line[0].islower():
                    small += 1
        print("Capital:", capital)
        print("Small:", small)

    count_starts()
    ```

    ```text title="Output"
    Capital: 3
    Small: 2
    ```

**Q2.** Write a function `short_lines()` that displays the lines of the text file `Notes.txt` that have fewer than 4 words. *(E · 5.8 · Based on: CBSE 2024 (supplementary))*

```text title="Notes.txt · the file"
Sale ends Sunday
All kurtas are thirty per cent off
Visit us soon
New jeans in every size
```

??? success "Answer"

    The test: `len(line.split()) < 4`.

    ```python linenums="1"
    def short_lines():
        with open("Notes.txt") as f:
            for line in f:
                if len(line.split()) < 4:
                    print(line, end="")

    short_lines()
    ```

    ```text title="Output"
    Sale ends Sunday
    Visit us soon
    ```

**Q3.** Write a function `lines_with_digit()` that displays the lines of the text file `Updates.txt` that have at least one digit in them. *(M · 5.8 · Based on: CBSE sample paper 2026–27)*

```text title="Updates.txt · the file"
Stock checked on Monday
Order 45 shirts
New bags came in
Sale from 5 May
```

??? success "Answer"

    The test: `ch.isdigit()`, then `break`.

    ```python linenums="1"
    def lines_with_digit():
        with open("Updates.txt") as f:
            for line in f:
                for ch in line:
                    if ch.isdigit():
                        print(line, end="")
                        break

    lines_with_digit()
    ```

    ```text title="Output"
    Order 45 shirts
    Sale from 5 May
    ```

**Q4.** Write a function `same_ends()` that displays the words of the text file `Tags.txt` that start and end with the same letter, small or capital. The words are shown on one line, separated by a space. *(M · 5.8 · Based on: CBSE 2025)*

```text title="Tags.txt · the file"
Trendy tshirts at Stores
Anna loved the sandals
Kayak print kurta
```

??? success "Answer"

    The test: `w[0] == w[-1]`.

    ```python linenums="1"
    def same_ends():
        with open("Tags.txt") as f:
            for word in f.read().split():
                w = word.lower()
                if w[0] == w[-1]:
                    print(word, end=" ")

    same_ends()
    ```

    ```text title="Output"
    Stores Anna sandals Kayak
    ```

**Q5.** Write a function `count_in_on()` that counts and displays, separately, how many times the words `in` and `on` (in small letters) appear in the text file `Delivery.txt`. *(E · 5.8 · Based on: CBSE sample paper 2025–26)*

```text title="Delivery.txt · the file"
Your order is on the way
It comes in two days
Pay on delivery or online
in stock in all sizes
```

??? success "Answer"

    The test: `word == "in"`, `word == "on"`.

    ```python linenums="1"
    def count_in_on():
        n_in = 0
        n_on = 0
        with open("Delivery.txt") as f:
            for word in f.read().split():
                if word == "in":
                    n_in += 1
                elif word == "on":
                    n_on += 1
        print("in:", n_in)
        print("on:", n_on)

    count_in_on()
    ```

    ```text title="Output"
    in: 3
    on: 2
    ```

**Q6.** Write a function `most_words()` that displays the line of the text file `Range.txt` that has the most words. If two lines have the same number, show the first. *(H · 5.8 · Based on: CBSE 2025 (supplementary))*

```text title="Range.txt · the file"
Cotton kurtas
Soft denim jeans for every day
Linen shirts for summer
```

??? success "Answer"

    The test: `len(line.split()) > len(best.split())`.

    ```python linenums="1"
    def most_words():
        best = ""
        with open("Range.txt") as f:
            for line in f:
                if len(line.split()) > len(best.split()):
                    best = line
        print(best, end="")

    most_words()
    ```

    ```text title="Output"
    Soft denim jeans for every day
    ```

**Q7.** Write a function `capital_words()` that displays the words of the text file `Poster.txt` that are written all in capital letters, such as `SALE`, one on each line. *(E · 5.8 · Based on: CBSE sample paper 2024–25)*

```text title="Poster.txt · the file"
BIG SALE this week
Kurtas in M and XL
Call 98100 for HELP
```

??? success "Answer"

    The test: `word.isupper()`.

    ```python linenums="1"
    def capital_words():
        with open("Poster.txt") as f:
            for word in f.read().split():
                if word.isupper():
                    print(word)

    capital_words()
    ```

    ```text title="Output"
    BIG
    SALE
    M
    XL
    HELP
    ```

**Q8.** Write a function `no_full_stop()` that counts and returns the number of lines of the text file `Reply.txt` that do not end with a full stop. Blank lines are not counted. *(M · 5.8 · Based on: CBSE 2025 (supplementary))*

```text title="Reply.txt · the file"
Thank you for shopping.
Your bill is attached

Visit again soon!
We value you.
```

??? success "Answer"

    The test: `line != "" and not line.endswith(".")`.

    ```python linenums="1"
    def no_full_stop():
        count = 0
        with open("Reply.txt") as f:
            for line in f:
                line = line.rstrip()
                if line != "" and not line.endswith("."):
                    count += 1
        return count

    print(no_full_stop())
    ```

    ```text title="Output"
    2
    ```

**Q9.** Write a function `average_words()` that returns the average number of words in a line of the text file `Shelf.txt`, rounded to 2 decimal places. *(M · 5.8)*

```text title="Shelf.txt · the file"
Kurtas from 499
Jeans in all sizes
Caps
```

??? success "Answer"

    The test: none: every line is counted.

    ```python linenums="1"
    def average_words():
        lines = 0
        words = 0
        with open("Shelf.txt") as f:
            for line in f:
                lines += 1
                words += len(line.split())
        return round(words / lines, 2)

    print(average_words())
    ```

    ```text title="Output"
    2.67
    ```

**Q10.** Write and call a function `last_first()` that displays the lines of the text file `Stock.txt` from the last line to the first. *(M · 5.8)*

```text title="Stock.txt · the file"
Kurta M 12
Jeans L 5
Shirt S 8
```

??? success "Answer"

    The test: none: `lines[::-1]`.

    ```python linenums="1"
    def last_first():
        with open("Stock.txt") as f:
            lines = f.readlines()
        for line in lines[::-1]:
            print(line, end="")

    last_first()
    ```

    ```text title="Output"
    Shirt S 8
    Jeans L 5
    Kurta M 12
    ```

**Q11.** Write a function `copy_long()` that copies the lines of the text file `Notes.txt` that have more than 3 words into a new file `Long.txt`, and returns the number of lines copied. *(H · 5.8)*

```text title="Notes.txt · the file"
Free delivery today
All shirts in cotton and linen
New
Bags and belts for the festive season
```

??? success "Answer"

    The test: `len(line.split()) > 3`.

    ```python linenums="1"
    def copy_long():
        count = 0
        with open("Notes.txt") as src:
            with open("Long.txt", "w") as dst:
                for line in src:
                    if len(line.split()) > 3:
                        dst.write(line)
                        count += 1
        return count

    print(copy_long())
    ```

    ```text title="Output"
    2
    ```

    ```text title="Long.txt · after the run"
    All shirts in cotton and linen
    Bags and belts for the festive season
    ```

**Q12.** Write a function `same_both_ways()` that displays the words of more than one letter in the text file `Names.txt` that read the same from both ends, small or capital (such as `Noon`), one on each line. *(H · 5.8)*

```text title="Names.txt · the file"
Anna and Bob bought kayaks
Noon sale on Level 3
```

??? success "Answer"

    The test: `len(w) > 1 and w == w[::-1]`.

    ```python linenums="1"
    def same_both_ways():
        with open("Names.txt") as f:
            for word in f.read().split():
                w = word.lower()
                if len(w) > 1 and w == w[::-1]:
                    print(word)

    same_both_ways()
    ```

    ```text title="Output"
    Anna
    Bob
    Noon
    Level
    ```

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
