# Online for 3.11: programs with functions

*Chapter 3 · section 3.11. The book has four programs; this page adds their flowcharts and three more test runs each, one problem answered both ways, and twenty functions in the shapes of the papers since 2023, with solutions.*

## Explained: The four programs

### Program 1

```python linenums="1"
# add up the positive numbers
def total_received(changes):
    total = 0
    for c in changes:
        if c > 0:
            total = total + c
    print(total)
total_received([10, -5, 20, -3, 7])
```

![Flowchart of Program 1](../../assets/images/ch03/c03-flow-p1.png){ width="420" }

*The flowchart of Program 1: the function starts at its header and ends with its Return or its last box.*

| Changed line | The screen |
| --- | --- |
| `total_received([5, -2, 0, 8])` | `13` |
| `total_received([-4, -1])` | `0` |
| `total_received([])` | `0` |

The second list has no positive number, and the third has no number at all: both give 0, because `total` starts at 0 and nothing is added.

### Program 2

```python linenums="1"
# a new list of capitalised words
def capital_words(words):
    result = []
    for w in words:
        result.append(w.capitalize())
    return result
names = ["shirt", "denim jeans", "cap"]
print(capital_words(names))
print(names)
```

![Flowchart of Program 2](../../assets/images/ch03/c03-flow-p2.png){ width="420" }

*The flowchart of Program 2: the function starts at its header and ends with its Return or its last box.*

| Changed line | The screen |
| --- | --- |
| `names = ["belt"]` | `['Belt']` · `['belt']` |
| `names = ["t-shirt", "JEANS"]` | `['T-shirt', 'Jeans']` · `['t-shirt', 'JEANS']` |
| `names = []` | `[]` · `[]` |

`capitalize()` also makes the **other** letters small: `"JEANS"` becomes `"Jeans"`. An empty list gives an empty list.

### Program 3

```python linenums="1"
# the average length of the words
def avg_len(words):
    total = 0
    count = 0
    for w in words:
        total = total + len(w)
        count = count + 1
    return total / count
items = ["shirt", "jeans", "cap", "belt"]
print("Average length:", avg_len(items))
```

![Flowchart of Program 3](../../assets/images/ch03/c03-flow-p3.png){ width="420" }

*The flowchart of Program 3: the function starts at its header and ends with its Return or its last box.*

| Changed line | The screen |
| --- | --- |
| `items = ["cap"]` | `Average length: 3.0` |
| `items = ["socks", "tie"]` | `Average length: 4.0` |
| `items = []` | `Error on line 8:` · `ZeroDivisionError: division by zero` |

The empty list is the case the book warns about: `count` stays 0, and `total / count` fails. Chapter 4 shows how to catch it.

### Program 4

```python linenums="1"
# look up a price in a dictionary
def price_of(prices, item):
    if item in prices:
        return prices[item]
    return -1
prices = {"Shirt": 799, "Cap": 299}
name = input("Item: ")
price = price_of(prices, name)
if price == -1:
    print("Not sold here")
else:
    print(name, "costs", price)
```

![Flowchart of Program 4](../../assets/images/ch03/c03-flow-p4.png){ width="420" }

*The flowchart of Program 4: the function starts at its header and ends with its Return or its last box.*

| Typed | The screen |
| --- | --- |
| `Shirt` | `Item: Shirt` · `Shirt costs 799` |
| `cap` | `Item: cap` · `Not sold here` |
| `Belt` | `Item: Belt` · `Not sold here` |

`"cap"` with a small c is not the key `"Cap"`: keys are matched exactly. To accept either, the program could look up `name.capitalize()`.

## Explained: Return or display?

**The problem.** Count the prices above a limit. The papers ask it in two ways, and the two answers differ in one line.

"Write a function that **returns** the number of prices above the limit":

```python linenums="1"
# returns: the caller decides what to do with the count
def count_costly(prices, limit):
    """The number of prices above limit."""
    count = 0
    for price in prices:
        if price > limit:
            count = count + 1
    return count
n = count_costly([499, 1299, 1999, 799], 999)
print("Costly items:", n)
```

```text title="Output"
Costly items: 2
```

"Write a function that **displays** the number of prices above the limit":

```python linenums="1"
# displays: the function shows the count itself
def show_costly(prices, limit):
    """Display the number of prices above limit."""
    count = 0
    for price in prices:
        if price > limit:
            count = count + 1
    print("Costly items:", count)
show_costly([499, 1299, 1999, 799], 999)
```

```text title="Output"
Costly items: 2
```

The screens are the same, but the functions are not. The first gives the count back, so it can be used in any way: `if count_costly(prices, 999) > 0:`. The second can only show it. If the question says "returns" and the function prints, or the other way round, that part of the marks is lost: the marking schemes give ½ mark for the `return` or the `print()`.

## Explained: Twenty papers' functions

Almost every "write a function" question of the papers since 2023 has one of a few shapes: go through a list, a string, a tuple or a dictionary; count, add up, pick out or build; then return or display. Here are twenty, each based on a question of the CBSE sample papers and board papers, rewritten in the store and solved. The questions of the book (Q23 to Q29, Q35, Programs 1 to 3) are different instances of some of the same shapes. Questions 13 to 20 are asked in the papers with a **text file**; here the text is a string, and Chapter 5 adds the lines that read it from the file.

### 1. Long names in capitals

*Based on: CBSE sample paper 2023–24*

A dictionary holds the store's product codes as keys and the product names as values. Write a function `show_long(products)` that displays, in capital letters, the names that are longer than 5 characters.

??? success "Solution"

    ```python linenums="1"
    def show_long(products):
        """Display in capitals the names longer than 5 characters."""
        for code in products:
            name = products[code]
            if len(name) > 5:
                print(name.upper())
    products = {101: "Cap", 102: "Jacket", 103: "Socks", 104: "Sweatshirt"}
    show_long(products)
    ```

    ```text title="Output"
    JACKET
    SWEATSHIRT
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 1. Long names in capitals](../../assets/images/ch03/c03-flow-w01.png){ width="420" }

    *1. Long names in capitals: its flowchart.*

### 2. The lengths of the words

*Based on: CBSE sample paper 2023–24*

Write a function `lengths(text)` that returns a tuple of the lengths of the words of a string.

??? success "Solution"

    ```python linenums="1"
    def lengths(text):
        """A tuple of the lengths of the words of text."""
        result = []
        for word in text.split():
            result.append(len(word))
        return tuple(result)  # a list made into a tuple
    print(lengths("Cotton shirt with long sleeves"))
    ```

    ```text title="Output"
    (6, 5, 4, 4, 7)
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 2. The lengths of the words](../../assets/images/ch03/c03-flow-w02.png){ width="420" }

    *2. The lengths of the words: its flowchart.*

### 3. Remove a code, or say it is missing

*Based on: CBSE sample paper 2025–26*

Write a function `remove_code(codes, code)` that removes `code` from the list `codes` if it is there, and otherwise displays "Code not found".

??? success "Solution"

    ```python linenums="1"
    def remove_code(codes, code):
        """Remove code from the list, or report that it is missing."""
        if code in codes:
            codes.remove(code)  # changes the caller's list
        else:
            print("Code not found")
    codes = [101, 102, 103]
    remove_code(codes, 102)
    remove_code(codes, 109)
    print(codes)
    ```

    ```text title="Output"
    Code not found
    [101, 103]
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 3. Remove a code, or say it is missing](../../assets/images/ch03/c03-flow-w03.png){ width="420" }

    *3. Remove a code, or say it is missing: its flowchart.*

### 4. Add a customer to a dictionary

*Based on: CBSE sample paper 2025–26*

Write a function `add_customer(phones, name, number)` that adds the name and the phone number to the dictionary `phones` and then displays the dictionary.

??? success "Solution"

    ```python linenums="1"
    def add_customer(phones, name, number):
        """Add name: number to the dictionary and display it."""
        phones[name] = number  # changes the caller's dictionary
        print(phones)
    phones = {"Riya": "98100 11111"}
    add_customer(phones, "Aman", "98100 22222")
    ```

    ```text title="Output"
    {'Riya': '98100 11111', 'Aman': '98100 22222'}
    ```


### 5. A new list in capitals

*Based on: CBSE sample paper 2026–27*

Write a function `upper_codes(codes)` that takes a list of strings and returns a new list with every string in capital letters. The list given must not change.

??? success "Solution"

    ```python linenums="1"
    def upper_codes(codes):
        """A new list of the codes in capitals."""
        result = []
        for code in codes:
            result.append(code.upper())
        return result
    codes = ["ts-01", "jn-07"]
    print(upper_codes(codes))
    print(codes)
    ```

    ```text title="Output"
    ['TS-01', 'JN-07']
    ['ts-01', 'jn-07']
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 5. A new list in capitals](../../assets/images/ch03/c03-flow-w05.png){ width="420" }

    *5. A new list in capitals: its flowchart.*

### 6. Add up the sales

*Based on: CBSE sample paper 2026–27*

A list holds each day's change in stock: positive for shirts received, negative for shirts sold. Write a function `total_sold(changes)` that displays how many shirts were sold in all.

??? success "Solution"

    ```python linenums="1"
    def total_sold(changes):
        """Display the total of the sales (the negative changes)."""
        sold = 0
        for change in changes:
            if change < 0:
                sold = sold - change  # -(-5) adds 5
        print("Sold:", sold)
    total_sold([10, -5, 20, -3, 7])
    ```

    ```text title="Output"
    Sold: 8
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 6. Add up the sales](../../assets/images/ch03/c03-flow-w06.png){ width="420" }

    *6. Add up the sales: its flowchart.*

### 7. The average price

*Based on: CBSE sample paper 2026–27*

Write a function `avg_price(prices)` that adds up the prices in a list and displays the average price.

??? success "Solution"

    ```python linenums="1"
    def avg_price(prices):
        """Display the average of the prices."""
        total = 0
        for price in prices:
            total = total + price
        print("Average:", total / len(prices))
    avg_price([499, 1299, 299, 799])
    ```

    ```text title="Output"
    Average: 724.0
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 7. The average price](../../assets/images/ch03/c03-flow-w07.png){ width="420" }

    *7. The average price: its flowchart.*

### 8. Pairs with both numbers odd

*Based on: CBSE sample paper 2026–27*

Write a function `count_odd_pairs(pairs)` that returns how many pairs `(a, b)` of a tuple of pairs have both numbers odd.

??? success "Solution"

    ```python linenums="1"
    def count_odd_pairs(pairs):
        """The number of pairs in which both numbers are odd."""
        count = 0
        for a, b in pairs:  # unpack each pair
            if a % 2 == 1 and b % 2 == 1:
                count = count + 1
        return count
    print(count_odd_pairs(((3, 5), (4, 7), (9, 1), (2, 2))))
    ```

    ```text title="Output"
    2
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 8. Pairs with both numbers odd](../../assets/images/ch03/c03-flow-w08.png){ width="420" }

    *8. Pairs with both numbers odd: its flowchart.*

### 9. Hide every nth character

*Based on: CBSE 2024*

Write a function `mask(code, n)` that returns the string with every nth character replaced by `*`.

??? success "Solution"

    ```python linenums="1"
    def mask(code, n):
        """code with every nth character replaced by *."""
        result = ""
        for i in range(len(code)):
            if (i + 1) % n == 0:  # positions n, 2n, ... counted from 1
                result = result + "*"
            else:
                result = result + code[i]
        return result
    print(mask("SALE2026", 2))
    print(mask("SALE2026", 3))
    ```

    ```text title="Output"
    S*L*2*2*
    SA*E2*26
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 9. Hide every nth character](../../assets/images/ch03/c03-flow-w09.png){ width="420" }

    *9. Hide every nth character: its flowchart.*

### 10. A level for every customer

*Based on: CBSE 2024*

A dictionary holds each customer's name as the key and a list of the amounts spent in the last three months as the value. Write a function `show_levels(spent)` that displays each name with a level: Gold for a total of 10000 or more, Silver for 5000 or more, Basic otherwise.

??? success "Solution"

    ```python linenums="1"
    def show_levels(spent):
        """Display each customer with a level by the total spent."""
        for name, amounts in spent.items():
            total = sum(amounts)
            if total >= 10000:
                level = "Gold"
            elif total >= 5000:
                level = "Silver"
            else:
                level = "Basic"
            print(name, total, level)
    show_levels({"Riya": [4000, 3500, 2800], "Aman": [900, 0, 1200], "Zoya": [6000, 2500, 1500]})
    ```

    ```text title="Output"
    Riya 10300 Gold
    Aman 2100 Basic
    Zoya 10000 Gold
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 10. A level for every customer](../../assets/images/ch03/c03-flow-w10.png){ width="420" }

    *10. A level for every customer: its flowchart.*

### 11. Every position of a size

*Based on: CBSE 2024 (supplementary)*

Write a function `show_positions(sizes, size)` that displays every position at which `size` is found in the list `sizes`, or "Not found" if it is not there.

??? success "Solution"

    ```python linenums="1"
    def show_positions(sizes, size):
        """Display each position of size in the list."""
        found = False
        for i in range(len(sizes)):
            if sizes[i] == size:
                print(size, "at", i)
                found = True
        if not found:
            print("Not found")
    show_positions(["M", "L", "S", "L"], "L")
    show_positions(["M", "L"], "XL")
    ```

    ```text title="Output"
    L at 1
    L at 3
    Not found
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 11. Every position of a size](../../assets/images/ch03/c03-flow-w11.png){ width="420" }

    *11. Every position of a size: its flowchart.*

### 12. Copy the round prices

*Based on: CBSE 2024 (supplementary)*

Write a function `copy_round(prices)` that copies the prices that are multiples of 100 into a new list `round_prices`, and displays it.

??? success "Solution"

    ```python linenums="1"
    def copy_round(prices):
        """Copy the multiples of 100 into a new list and display it."""
        round_prices = []
        for price in prices:
            if price % 100 == 0:
                round_prices.append(price)
        print(round_prices)
    copy_round([499, 1200, 300, 799, 2000])
    ```

    ```text title="Output"
    [1200, 300, 2000]
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 12. Copy the round prices](../../assets/images/ch03/c03-flow-w12.png){ width="420" }

    *12. Copy the round prices: its flowchart.*

### 13. Count the vowels

*Based on: CBSE sample paper 2023–24*

Write a function `count_vowels(text)` that counts and displays the number of vowels in a string.

??? success "Solution"

    ```python linenums="1"
    def count_vowels(text):
        """Display the number of vowels in text."""
        count = 0
        for ch in text:
            if ch in "aeiouAEIOU":
                count = count + 1
        print("Vowels:", count)
    count_vowels("Our End of Season Sale")
    ```

    ```text title="Output"
    Vowels: 9
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 13. Count the vowels](../../assets/images/ch03/c03-flow-w13.png){ width="420" }

    *13. Count the vowels: its flowchart.*

### 14. The words with @

*Based on: CBSE sample paper 2024–25*

Write a function `show_emails(text)` that displays the words of a string that contain `@`.

??? success "Solution"

    ```python linenums="1"
    def show_emails(text):
        """Display the words that contain @."""
        for word in text.split():
            if "@" in word:
                print(word)
    show_emails("Write to help@shop.in or sales@shop.in today")
    ```

    ```text title="Output"
    help@shop.in
    sales@shop.in
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 14. The words with @](../../assets/images/ch03/c03-flow-w14.png){ width="420" }

    *14. The words with @: its flowchart.*

### 15. Words longer than five

*Based on: CBSE sample paper 2024–25*

Write a function `long_words(text)` that displays the words of a string longer than 5 characters.

??? success "Solution"

    ```python linenums="1"
    def long_words(text):
        """Display the words longer than 5 characters."""
        for word in text.split():
            if len(word) > 5:
                print(word)
    long_words("Festive offers on cotton kurtas and denim")
    ```

    ```text title="Output"
    Festive
    offers
    cotton
    kurtas
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 15. Words longer than five](../../assets/images/ch03/c03-flow-w15.png){ width="420" }

    *15. Words longer than five: its flowchart.*

### 16. How often a word appears

*Based on: CBSE sample paper 2025–26*

Write a function `count_word(text, word)` that displays the number of times `word` appears in a string as a whole word, in capitals or small letters.

??? success "Solution"

    ```python linenums="1"
    def count_word(text, word):
        """Display how often word appears in text, ignoring case."""
        count = 0
        for w in text.split():
            if w.lower() == word.lower():  # whole words only
                count = count + 1
        print(word, "appears", count, "times")
    count_word("Sale on caps and a SALE on belts but no wholesale", "sale")
    ```

    ```text title="Output"
    sale appears 2 times
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 16. How often a word appears](../../assets/images/ch03/c03-flow-w16.png){ width="420" }

    *16. How often a word appears: its flowchart.*

### 17. Capitals and small letters

*Based on: CBSE 2024*

Write a function `count_cases(text)` that counts and displays, separately, the capital letters and the small letters of a string.

??? success "Solution"

    ```python linenums="1"
    def count_cases(text):
        """Display the numbers of capital and small letters."""
        upper = 0
        lower = 0
        for ch in text:
            if ch.isupper():
                upper = upper + 1
            elif ch.islower():
                lower = lower + 1
        print("Capitals:", upper, "Small:", lower)
    count_cases("New Arrivals at THE Store")
    ```

    ```text title="Output"
    Capitals: 6 Small: 15
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 17. Capitals and small letters](../../assets/images/ch03/c03-flow-w17.png){ width="420" }

    *17. Capitals and small letters: its flowchart.*

### 18. Count the long words

*Based on: CBSE 2024 (supplementary)*

Write a function `count_long(text)` that counts and returns the number of words of a string that have 5 or more characters.

??? success "Solution"

    ```python linenums="1"
    def count_long(text):
        """The number of words with 5 or more characters."""
        count = 0
        for word in text.split():
            if len(word) >= 5:
                count = count + 1
        return count
    print(count_long("Linen shirts are cool in summer"))
    ```

    ```text title="Output"
    3
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 18. Count the long words](../../assets/images/ch03/c03-flow-w18.png){ width="420" }

    *18. Count the long words: its flowchart.*

### 19. Words that start and end with a vowel

*Based on: CBSE 2025*

Write a function `vowel_words(text)` that displays the words of a string that start and end with a vowel, separated by a space.

??? success "Solution"

    ```python linenums="1"
    def vowel_words(text):
        """Display the words that start and end with a vowel."""
        found = []
        for word in text.split():
            w = word.lower()
            if w[0] in "aeiou" and w[-1] in "aeiou":
                found.append(word)
        print(" ".join(found))  # one space between the words
    vowel_words("Every item above one rupee is on sale")
    ```

    ```text title="Output"
    above one
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 19. Words that start and end with a vowel](../../assets/images/ch03/c03-flow-w19.png){ width="420" }

    *19. Words that start and end with a vowel: its flowchart.*

### 20. Count the digits

*Based on: CBSE 2026*

Write a function `count_digits(text)` that counts and returns the number of digits in a string.

??? success "Solution"

    ```python linenums="1"
    def count_digits(text):
        """The number of digits in text."""
        count = 0
        for ch in text:
            if ch.isdigit():
                count = count + 1
        return count
    print(count_digits("Order 2026 has 3 items for 1497 rupees"))
    ```

    ```text title="Output"
    9
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of 20. Count the digits](../../assets/images/ch03/c03-flow-w20.png){ width="420" }

    *20. Count the digits: its flowchart.*

## See it: The function lab

The interactive page [The function lab](see-it-function-lab.md) has every program of this chapter: change the arguments of a call, and see the output Python gives.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
