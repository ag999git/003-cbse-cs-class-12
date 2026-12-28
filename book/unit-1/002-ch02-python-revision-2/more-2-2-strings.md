# Online for 2.2: strings

*Chapter 2 · section 2.2. The book has the table of methods and four with a trap; this page draws where `split()` and `partition()` cut, follows a string built letter by letter, and has thirty one-mark outputs, each with its trap*

## See it: Method lab

The interactive page **[See it: the Method lab](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/see-it-method-lab/)** of the Class XI site lets you try any method on any string and see what it gives back. It opens in the Class XI book's website.

## Explained: where `split()` and `partition()` cut

![S,,M,L.split(,)](../../assets/images/ch02/c02-web-split-1.png){ width="680" }

*`"S,,M,L".split(",")` gives `['S', '', 'M', 'L']`.*

![summer camp.split(m)](../../assets/images/ch02/c02-web-split-2.png){ width="680" }

*`"summer camp".split("m")` gives `['su', '', 'er ca', 'p']`.*

![Red-Cap-M.partition(-)](../../assets/images/ch02/c02-web-split-3.png){ width="680" }

*`"Red-Cap-M".partition("-")` gives `('Red', '-', 'Cap-M')`.*

![Cotton Saree.partition(by)](../../assets/images/ch02/c02-web-split-4.png){ width="680" }

*`"Cotton Saree".partition("by")` gives `('Cotton Saree', '', '')`.*

## Explained: a string built letter by letter

A string cannot change, so a program that "changes" one builds a **new** string, one piece a turn. The tables below were made by tracing each program while it ran: each row is one turn that added something.

### Build a new string

```python linenums="1"
# capitals to small, digits doubled
code = "TSH-4M"
new = ""
for ch in code:
    if ch.isupper():
        new = new + ch.lower()
    elif ch.isdigit():
        new = new + str(int(ch) * 2)
    else:
        new = new + "*"
print(new)
```

```text title="Output"
tsh*8m
```

![Build a new string](../../assets/images/ch02/c02-web-build-1.png){ width="680" }

*Build a new string: the string after each turn that added to it.*

### Every second letter in capitals

```python linenums="1"
word = "denim"
new = ""
for ch in word:
    if len(new) % 2 == 0:
        new = new + ch.upper()
    else:
        new = new + ch
print(new)
```

```text title="Output"
DeNiM
```

![Every second letter in capitals](../../assets/images/ch02/c02-web-build-2.png){ width="680" }

*Every second letter in capitals: the string after each turn that added to it.*

### Vowels out

```python linenums="1"
word = "Kurta Set"
new = ""
for ch in word:
    if ch.lower() in "aeiou":
        new = new + "*"
    elif ch != " ":
        new = new + ch
print(new)
```

```text title="Output"
K*rt*S*t
```

![Vowels out](../../assets/images/ch02/c02-web-build-3.png){ width="680" }

*Vowels out: the string after each turn that added to it.*

## Practice: Methods with a trap

Thirty one-mark outputs of the papers' kind. Each hides one rule that a wrong option breaks. Write what `print()` shows, then open the answer: it gives the output and the rule.

**1.** What is `print("Sale Today".lower().count("a"))`?

??? success "Answer"

    `2`. `lower()` makes a new string first, and `count()` works on it.

**2.** What is `print("kurta set".capitalize())`?

??? success "Answer"

    `Kurta set`. Only the first character becomes a capital.

**3.** What is `print("KURTA sET".capitalize())`?

??? success "Answer"

    `Kurta set`. Every other letter becomes **small**, even the capitals.

**4.** What is `print("kurta set".title())`?

??? success "Answer"

    `Kurta Set`. The first letter of **every** word.

**5.** What is `print("free-delivery".title())`?

??? success "Answer"

    `Free-Delivery`. A letter after any character that is not a letter starts a new word.

**6.** What is `print("denim".find("n"))`?

??? success "Answer"

    `2`. The first position: counting starts at 0.

**7.** What is `print("denim jeans".find("n", 3))`?

??? success "Answer"

    `9`. The search starts at position 3, so the `n` at 2 is passed by.

**8.** What is `print("denim".find("N"))`?

??? success "Answer"

    `-1`. The search is case-sensitive: no capital `N`, so −1.

**9.** What is `print("denim".index("x"))`?

??? success "Answer"

    It stops with an error: `ValueError: substring not found`. `index()` stops the program when the part is not there; `find()` would give −1.

**10.** What is `print("banana".count("ana"))`?

??? success "Answer"

    `1`. Counted without overlaps: after one `ana`, the search goes on after it.

**11.** What is `print("S,M,L".split(","))`?

??? success "Answer"

    `['S', 'M', 'L']`. The commas are left out.

**12.** What is `print("S,,M".split(","))`?

??? success "Answer"

    `['S', '', 'M']`. Two commas side by side leave an empty string between them.

**13.** What is `print(",S,M,".split(","))`?

??? success "Answer"

    `['', 'S', 'M', '']`. A cut at an end leaves an empty string at that end.

**14.** What is `print("  Track   Pants ".split())`?

??? success "Answer"

    `['Track', 'Pants']`. With no argument: any run of spaces is one cut, and there is never an empty string.

**15.** What is `print("Mississippi".split("ss"))`?

??? success "Answer"

    `['Mi', 'i', 'ippi']`. The separator can be longer than one character.

**16.** What is `print("a  b".split(" "))`?

??? success "Answer"

    `['a', '', 'b']`. With `" "` given, **every** single space is a cut, so two spaces leave `''`.

**17.** What is `print("Gift Card 500".partition(" "))`?

??? success "Answer"

    `('Gift', ' ', 'Card 500')`. At the **first** space only; always three items.

**18.** What is `print("Gift Card".partition("x"))`?

??? success "Answer"

    `('Gift Card', '', '')`. Not found: the whole string, then two empty strings.

**19.** What is `print("Order#4471".partition("#")[2])`?

??? success "Answer"

    `4471`. Item 2 of the tuple is the part after the separator.

**20.** What is `print("xxSalexx".strip("x"))`?

??? success "Answer"

    `Sale`. From both ends, as many as there are.

**21.** What is `print("abcSALEcba".strip("abc"))`?

??? success "Answer"

    `SALE`. Any of the characters given, in any order, not the word `abc`.

**22.** What is `print("Sale!!".rstrip("!"))`?

??? success "Answer"

    `Sale`. `rstrip()`: the right end only.

**23.** What is `print("  Cap ".lstrip())`?

??? success "Answer"

    `Cap `. `lstrip()`: the left end only; the space at the right stays.

**24.** What is `print("PAPAYA".replace("A", ""))`?

??? success "Answer"

    `PPY`. Replacing with the empty string takes the part away.

**25.** What is `print("aaaa".replace("aa", "b"))`?

??? success "Answer"

    `bb`. From the left, without overlaps.

**26.** What is `print("-".join("SML"))`?

??? success "Answer"

    `S-M-L`. A string is a sequence of characters, so `join()` puts `-` between them.

**27.** What is `print(" ".join(["Red", "Cap"]))`?

??? success "Answer"

    `Red Cap`. The string the method is called on goes **between** the items.

**28.** What is `print("Size 9".isalnum())`?

??? success "Answer"

    `False`. The space is neither a letter nor a digit.

**29.** What is `print("12.5".isdigit())`?

??? success "Answer"

    `False`. The point is not a digit.

**30.** What is `print("Sale2026".startswith("sale"))`?

??? success "Answer"

    `False`. Case-sensitive: `S` is not `s`.

## From the Class XI book

The Class XI book's own Exam Bytes and mistake boxes on strings, in its words: [Exam Bytes](from-class-xi/exam-bytes.md#s2-2) and [common mistakes](from-class-xi/common-mistakes.md#s2-2).

## Class XI: Chapter 12

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 12: Strings](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/)**. The sections named in the book: [Online for 12.8: string methods](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/more-12-8-methods/), [Online for 12.9: programs with strings](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/more-12-9-programs/). Every method, including those the papers do not ask, and seven complete programs with strings.

## From Class XI

**From the Class XI book:** [its 9 Exam Bytes](from-class-xi/exam-bytes.md#s2-2), [its 4 common mistakes](from-class-xi/common-mistakes.md#s2-2) and [its 2 figures](from-class-xi/figures.md#s2-2) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[Online for 12.7: traversing a string](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/more-12-7-traversing/)**: loops over a string, by item and by position.
- **[More string methods: sometimes asked](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/sometimes-asked-more-methods/)**: the methods that are asked only sometimes.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
