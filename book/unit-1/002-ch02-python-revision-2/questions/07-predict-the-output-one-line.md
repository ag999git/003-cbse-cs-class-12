# Chapter 2: Python revision 2: Predict the output: one or two lines (15)

*Chapter 2 · Questions (online). One or two marks each, the papers' first questions. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** What is the output? *(M · 2.2 · Based on: CBSE 2025 (supplementary))*

```python linenums="1"
s = "a cap and a bag"
print(s.find("a", 2))
```

??? success "Answer"

    ```text title="Output"
    3
    ```

**Q2.** What is the output? *(E · 2.3 · Based on: CBSE sample paper 2026–27)*

```python linenums="1"
L1 = [5, 15, 20]
L1.insert(2, 10)
print(L1)
```

??? success "Answer"

    ```text title="Output"
    [5, 15, 10, 20]
    ```

**Q3.** What is the output? *(M · 2.1 · Based on: CBSE sample paper 2026–27)*

```python linenums="1"
print("Metro Card"[-3::-3])
```

??? success "Answer"

    ```text title="Output"
    aoe
    ```

**Q4.** What is the output? *(M · 2.2 · Based on: CBSE sample paper 2023–24)*

```python linenums="1"
w = "trendy summer look".split()
print("-".join([w[0].upper(), w[1], w[2].capitalize()]))
```

??? success "Answer"

    ```text title="Output"
    TRENDY-summer-Look
    ```

**Q5.** What is the output? *(M · 2.2 · Based on: CBSE sample paper 2025–26)*

```python linenums="1"
text = "Shop the best of the season"
print(text.partition("the"))
print(text.count("e"))
```

??? success "Answer"

    ```text title="Output"
    ('Shop ', 'the', ' best of the season')
    4
    ```

**Q6.** What is the output? *(E · 2.2 · Based on: CBSE sample paper 2026–27)*

```python linenums="1"
text = "Cotton Kurta"
print(text.replace("t", "T"))
print(text.find("x"))
```

??? success "Answer"

    ```text title="Output"
    CoTTon KurTa
    -1
    ```

**Q7.** What is the output? *(E · 2.1)*

```python linenums="1"
print(["S", "M", "L"][::-1][0])
```

??? success "Answer"

    ```text title="Output"
    L
    ```

**Q8.** What is the output? *(E · 2.4)*

```python linenums="1"
print(tuple("abc")[1:])
```

??? success "Answer"

    ```text title="Output"
    ('b', 'c')
    ```

**Q9.** What is the output? *(M · 2.2)*

```python linenums="1"
print(len("Tee,Cap,,Bag".split(",")))
```

??? success "Answer"

    ```text title="Output"
    4
    ```

**Q10.** What is the output? *(E · 2.2)*

```python linenums="1"
print("  Cap ".strip() + "|")
```

??? success "Answer"

    ```text title="Output"
    Cap|
    ```

**Q11.** What is the output? *(E · 2.2)*

```python linenums="1"
print("cotton".title(), "COTTON".isupper())
```

??? success "Answer"

    ```text title="Output"
    Cotton True
    ```

**Q12.** What is the output? *(E · 2.3)*

```python linenums="1"
print(sorted([3, 1, 2], reverse=True))
```

??? success "Answer"

    ```text title="Output"
    [3, 2, 1]
    ```

**Q13.** What is the output? *(M · 2.5)*

```python linenums="1"
print({"a": 1, "b": 2}.pop("b"))
```

??? success "Answer"

    ```text title="Output"
    2
    ```

**Q14.** What is the output? *(E · 2.1)*

```python linenums="1"
print(list(range(5))[1::2])
```

??? success "Answer"

    ```text title="Output"
    [1, 3]
    ```

**Q15.** What is the output? *(M · 2.3)*

```python linenums="1"
print("Ram" in ["Ramesh", "Om"], "Ram" in "Ramesh")
```

??? success "Answer"

    ```text title="Output"
    False True
    ```

---

*Every output and every error message on this page was made by running Python 3.12.0.*
