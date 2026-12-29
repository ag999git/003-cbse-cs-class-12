# Chapter 4: Exception handling: Write the program (5)

*Chapter 4 · Questions (online). Two or three marks each. Write your program, then open the answer: it is one correct answer, run with the inputs shown. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question is rewritten from a CBSE paper, that paper are given in brackets. None repeats a question printed in the book.*

**Q1.** Write a program that reads the price and the quantity of an item and prints the total. If either is not a number, print "Type numbers only". Always print "Thank you" at the end. *(E · 4.6)*

??? success "Answer"

    ```python linenums="1"
    try:
        price = float(input("Price: "))
        qty = int(input("Quantity: "))
    except ValueError:
        print("Type numbers only")
    else:
        print("Total", price * qty)
    finally:
        print("Thank you")
    ```

    Typed `499` and `2`:

    ```text title="Output"
    Price: 499
    Quantity: 2
    Total 998.0
    Thank you
    ```

    Typed `499` and `two`:

    ```text title="Output"
    Price: 499
    Quantity: two
    Type numbers only
    Thank you
    ```

**Q2.** Write a function `safe_divide(a, b)` that returns `a / b`, or `None` when `b` is 0. Call it twice. *(E · 4.6)*

??? success "Answer"

    ```python linenums="1"
    def safe_divide(a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return None
    print(safe_divide(12, 4))
    print(safe_divide(12, 0))
    ```

    ```text title="Output"
    3.0
    None
    ```

**Q3.** Write a program that asks for marks until the user types a whole number from 0 to 100, then prints it. *(M · 4.6)*

??? success "Answer"

    ```python linenums="1"
    while True:
        try:
            marks = int(input("Marks: "))
        except ValueError:
            print("Type a whole number")
            continue
        if 0 <= marks <= 100:
            break
        print("From 0 to 100 only")
    print("Marks:", marks)
    ```

    Typed `ninety` and `120` and `88`:

    ```text title="Output"
    Marks: ninety
    Type a whole number
    Marks: 120
    From 0 to 100 only
    Marks: 88
    Marks: 88
    ```

**Q4.** A list holds quantities typed by shop staff, some of them wrong: `["12", "x", "7", "", "5"]`. Write a program that adds the numbers and counts the entries that are not numbers. *(M · 4.6)*

??? success "Answer"

    ```python linenums="1"
    entries = ["12", "x", "7", "", "5"]
    total = 0
    bad = 0
    for e in entries:
        try:
            total += int(e)
        except ValueError:
            bad += 1
    print("Total", total)
    print("Not numbers", bad)
    ```

    ```text title="Output"
    Total 24
    Not numbers 2
    ```

**Q5.** A dictionary holds the stock of a store: `{"tee": 12, "cap": 0, "bag": 4}`. Write a program that reads an item and prints its stock; if the store does not sell it, print "Not sold here". Always print "Search over". *(M · 4.6)*

??? success "Answer"

    ```python linenums="1"
    stock = {"tee": 12, "cap": 0, "bag": 4}
    item = input("Item: ")
    try:
        n = stock[item.lower()]
    except KeyError:
        print("Not sold here")
    else:
        print("In stock:", n)
    finally:
        print("Search over")
    ```

    Typed `Bag`:

    ```text title="Output"
    Item: Bag
    In stock: 4
    Search over
    ```

    Typed `belt`:

    ```text title="Output"
    Item: belt
    Not sold here
    Search over
    ```

---

*Every output and every error message on this page was made by running Python 3.12.0.*
