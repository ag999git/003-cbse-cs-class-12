# Chapter 3: Functions: Write the function (10)

*Chapter 3 · Questions (online). Two or three marks each. Read whether the question says "returns" or "displays", and give exactly that. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. None repeats a question printed in the book.*

**Q1.** Write a function `count_above(prices, limit)` that returns how many prices are above `limit`. *(E · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def count_above(prices, limit):
        """How many prices are above limit."""
        count = 0
        for p in prices:
            if p > limit:
                count = count + 1
        return count
    print(count_above([499, 1299, 999, 1599], 999))
    ```

    ```text title="Output"
    2
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of Q1: count_above()](../../../assets/images/ch03/c03-flow-o01.png){ width="420" }

    *Q1: count_above(): its flowchart.*

**Q2.** Write a function `reverse_words(text)` that returns the string with the order of its words reversed. *(E · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def reverse_words(text):
        """The words of text in the reverse order."""
        words = text.split()
        return " ".join(words[::-1])
    print(reverse_words("big summer sale"))
    ```

    ```text title="Output"
    sale summer big
    ```


**Q3.** Write a function `apply_sale(prices, rate)` that changes every price in the list to its sale price (rate per cent off, in whole rupees). It returns nothing. *(M · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def apply_sale(prices, rate):
        """Change each price in the list to its sale price."""
        for i in range(len(prices)):
            prices[i] = prices[i] - prices[i] * rate // 100
    tags = [1000, 499]
    apply_sale(tags, 20)
    print(tags)
    ```

    ```text title="Output"
    [800, 400]
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of Q3: apply_sale()](../../../assets/images/ch03/c03-flow-o03.png){ width="420" }

    *Q3: apply_sale(): its flowchart.*

**Q4.** Write a function `stock_value(stock, prices)` for two dictionaries, item: quantity and item: price, that returns the total value of the stock. *(M · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def stock_value(stock, prices):
        """The sum of quantity × price over the items."""
        total = 0
        for item in stock:
            total = total + stock[item] * prices[item]
        return total
    print(stock_value({"Cap": 3, "Belt": 2}, {"Cap": 299, "Belt": 499}))
    ```

    ```text title="Output"
    1895
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of Q4: stock_value()](../../../assets/images/ch03/c03-flow-o04.png){ width="420" }

    *Q4: stock_value(): its flowchart.*

**Q5.** Write a function `initials(name)` that returns the initials of a full name, in capitals, with dots. *(E · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def initials(name):
        """R.K. for "riya kapoor"."""
        result = ""
        for word in name.split():
            result = result + word[0].upper() + "."
        return result
    print(initials("riya kapoor"))
    ```

    ```text title="Output"
    R.K.
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of Q5: initials()](../../../assets/images/ch03/c03-flow-o05.png){ width="420" }

    *Q5: initials(): its flowchart.*

**Q6.** Write a function `split_sizes(sizes)` that returns two lists: the sizes that are in the list `["S", "M"]` and all the others. *(M · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def split_sizes(sizes):
        """Two lists: small and medium sizes, and the rest."""
        small, other = [], []
        for s in sizes:
            if s in ["S", "M"]:
                small.append(s)
            else:
                other.append(s)
        return small, other
    print(split_sizes(["M", "XL", "S", "L"]))
    ```

    ```text title="Output"
    (['M', 'S'], ['XL', 'L'])
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of Q6: split_sizes()](../../../assets/images/ch03/c03-flow-o06.png){ width="420" }

    *Q6: split_sizes(): its flowchart.*

**Q7.** Write a function `costliest(prices)` for a dictionary item: price that returns the item with the highest price, without using `max()`. *(M · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def costliest(prices):
        """The item with the highest price."""
        best = None
        for item in prices:
            if best is None or prices[item] > prices[best]:
                best = item
        return best
    print(costliest({"Cap": 299, "Jacket": 2499, "Belt": 499}))
    ```

    ```text title="Output"
    Jacket
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of Q7: costliest()](../../../assets/images/ch03/c03-flow-o07.png){ width="420" }

    *Q7: costliest(): its flowchart.*

**Q8.** Write a function `is_palindrome(word)` that returns `True` if a word reads the same both ways, ignoring capitals. *(E · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def is_palindrome(word):
        """True if word reads the same backwards."""
        w = word.lower()
        return w == w[::-1]
    print(is_palindrome("Level"), is_palindrome("Shirt"))
    ```

    ```text title="Output"
    True False
    ```


**Q9.** Write a function `bill_line(item, qty, price=499)` that returns a string such as `"Cap x 2 = 998"`; then call it with and without the price. *(E · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def bill_line(item, qty, price=499):
        """One line of a bill as a string."""
        return item + " x " + str(qty) + " = " + str(qty * price)
    print(bill_line("Cap", 2))
    print(bill_line("Belt", 1, 699))
    ```

    ```text title="Output"
    Cap x 2 = 998
    Belt x 1 = 699
    ```


**Q10.** Write a function `running_totals(sales)` that returns a new list in which each item is the total of the sales so far. *(H · 3.11)*

??? success "Answer"

    ```python linenums="1"
    def running_totals(sales):
        """The total so far after each sale."""
        result = []
        total = 0
        for s in sales:
            total = total + s
            result.append(total)
        return result
    print(running_totals([100, 250, 50]))
    ```

    ```text title="Output"
    [100, 350, 400]
    ```


    **The flowchart.** The path of this call is in orange.

    ![Flowchart of Q10: running_totals()](../../../assets/images/ch03/c03-flow-o10.png){ width="420" }

    *Q10: running_totals(): its flowchart.*

---

*Every output and every error message on this page was made by running Python 3.12.0.*
