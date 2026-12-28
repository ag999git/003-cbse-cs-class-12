# Chapter 2: Python revision 2: Write the statements (10)

*Chapter 2 · Questions (online). One or two marks each, as marked. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** Write a Python statement, using built-in functions or methods only. `D = {"Riya": 40, "Om": 55}` and `D1 = {"Ira": 30, "Om": 20}`. (i) Display the value of the key `"Om"` in `D`. (ii) Display the number of pairs in `D1`. [2] *(E · 2.5 · Based on: CBSE 2025)*

**Answer.** `print(D["Om"])`; `print(len(D1))`. With `D = {"Riya": 40, "Om": 55}`, `D1 = {"Ira": 30, "Om": 20}`, the result is `55` and `2`.

**Q2.** Write a Python statement, using built-in functions or methods only. Put `"Belt"` at position 1 of the list `cart`. [1] *(E · 2.3)*

**Answer.** `cart.insert(1, "Belt")`. With `cart = ["Tee", "Cap"]`, the result is `['Tee', 'Belt', 'Cap']`.

**Q3.** Write a Python statement, using built-in functions or methods only. Display how many times `"S"` is in the tuple `sizes`. [1] *(E · 2.4)*

**Answer.** `print(sizes.count("S"))`. With `sizes = ("S", "M", "S", "L")`, the result is `2`.

**Q4.** Write a Python statement, using built-in functions or methods only. Display the position of the first `"Cap"` in the list `L`. [1] *(E · 2.3)*

**Answer.** `print(L.index("Cap"))`. With `L = ["Tee", "Cap", "Bag", "Cap"]`, the result is `1`.

**Q5.** Write a Python statement, using built-in functions or methods only. Take away the last item of the list `orders` and display it. [1] *(E · 2.3)*

**Answer.** `print(orders.pop())`. With `orders = [101, 102, 103]`, the result is `103`.

**Q6.** Write a Python statement, using built-in functions or methods only. Display the string `name` in capitals, without the spaces at its two ends. [1] *(E · 2.2)*

**Answer.** `print(name.strip().upper())`. With `name = "  riya sen "`, the result is `RIYA SEN`.

**Q7.** Write a Python statement, using built-in functions or methods only. Join the words of the list `words` into one string with `-` between them, and display it. [1] *(E · 2.2)*

**Answer.** `print("-".join(words))`. With `words = ["red", "cotton", "kurta"]`, the result is `red-cotton-kurta`.

**Q8.** Write a Python statement, using built-in functions or methods only. Display the keys of the dictionary `d` in sorted order. [1] *(E · 2.5)*

**Answer.** `print(sorted(d))`. With `d = {"Tee": 3, "Bag": 1, "Cap": 2}`, the result is `['Bag', 'Cap', 'Tee']`.

**Q9.** Write a Python statement, using built-in functions or methods only. Add 50 to the value of the key `"Cap"` in the dictionary `stock`. [1] *(E · 2.5)*

**Answer.** `stock["Cap"] += 50`. With `stock = {"Cap": 10}`, the result is `{'Cap': 60}`.

**Q10.** Write a Python statement, using built-in functions or methods only. Display the greatest value of the dictionary `prices`. [1] *(E · 2.5)*

**Answer.** `print(max(prices.values()))`. With `prices = {"Tee": 499, "Bag": 999, "Cap": 299}`, the result is `999`.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
