# Chapter 2: Python revision 2: Predict the output: a loop over a string, a list or a dictionary (12)

*Chapter 2 · Questions (online). Two or three marks each, as marked. Trace the loop in a table, as the book does, then write the output. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a question rewritten from a paper names it. None repeats a question printed in the book.*

**Q1.** Predict the output. [3] *(H · 2.2–2.5 · Based on: CBSE 2024 (supplementary))*

```python linenums="1"
s = "Delhi Metro"
n = len(s)
m = ""
for i in range(0, n):
    if s[i] >= "a" and s[i] <= "m":
        m = m + s[i].upper()
    elif s[i] >= "n" and s[i] <= "z":
        m = m + s[i - 1]
    elif s[i].isupper():
        m = m + s[i].lower()
    else:
        m = m + "@"
print(m)
```

??? success "Answer"

    ```text title="Output"
    dELHI@mEetr
    ```

**Q2.** Predict the output. [2] *(E · 2.2–2.5 · Based on: CBSE sample paper 2025–26)*

```python linenums="1"
cities = ["Agra", "Pune", "Delhi", "Surat", "Kochi", "Indore"]
out = []
for c in cities:
    if c[-1] in "aeiou":
        out.append(c[0].lower())
print(out)
```

??? success "Answer"

    ```text title="Output"
    ['a', 'p', 'd', 'k', 'i']
    ```

**Q3.** Predict the output. [3] *(M · 2.2–2.5 · Based on: CBSE sample paper 2024–25)*

```python linenums="1"
d = {"Tee": 12, "Cap": 5, "Bag": 8}
str1 = ""
for key in d:
    str1 = str1 + str(d[key]) + "@" + "\n"
str2 = str1[:-1]
print(str2)
```

??? success "Answer"

    ```text title="Output"
    12@
    5@
    8@
    ```

**Q4.** Predict the output. [2] *(E · 2.2–2.5 · Based on: CBSE 2024 (supplementary))*

```python linenums="1"
d = {"IN": "DEL", "JP": "TYO", "UK": "LON"}
s1 = ""
for k in d:
    s1 = s1 + k + ":" + d[k] + "@"
s2 = s1[:-1]
print(s2)
```

??? success "Answer"

    ```text title="Output"
    IN:DEL@JP:TYO@UK:LON
    ```

**Q5.** Predict the output. [3] *(M · 2.2–2.5 · Based on: CBSE sample paper 2023–24)*

```python linenums="1"
text = "SHOP-48"
out = ""
i = 0
while i < len(text):
    if text[i] >= "0" and text[i] <= "9":
        out = out + str(int(text[i]) + 1)
    elif text[i] >= "A" and text[i] <= "Z":
        out = out + text[i + 1]
    else:
        out = out + "*"
    i = i + 1
print(out)
```

??? success "Answer"

    ```text title="Output"
    HOP-*59
    ```

**Q6.** Predict the output. [2] *(E · 2.2–2.5)*

```python linenums="1"
marks = [[45, 38], [29, 50], [41, 47]]
for row in marks:
    print(sum(row), max(row), sep=":")
```

??? success "Answer"

    ```text title="Output"
    83:45
    79:50
    88:47
    ```

**Q7.** Predict the output. [2] *(M · 2.2–2.5)*

```python linenums="1"
s = "banana"
d = {}
for ch in s:
    d[ch] = d.get(ch, 0) + 1
print(d)
```

??? success "Answer"

    ```text title="Output"
    {'b': 1, 'a': 3, 'n': 2}
    ```

**Q8.** Predict the output. [2] *(M · 2.2–2.5)*

```python linenums="1"
L = [3, 6, 9, 12]
for i in range(1, len(L)):
    L[i] = L[i] + L[i - 1]
print(L)
```

??? success "Answer"

    ```text title="Output"
    [3, 9, 18, 30]
    ```

**Q9.** Predict the output. [2] *(E · 2.2–2.5)*

```python linenums="1"
orders = (("Tee", 2), ("Cap", 3))
total = 0
for item, q in orders:
    total += q
    print(item, q * 10)
print(total)
```

??? success "Answer"

    ```text title="Output"
    Tee 20
    Cap 30
    5
    ```

**Q10.** Predict the output. [2] *(E · 2.2–2.5)*

```python linenums="1"
w = "kurta"
out = ""
for i in range(len(w)):
    if i % 2 == 0:
        out = out + w[i].upper()
    else:
        out = out + w[i]
print(out)
```

??? success "Answer"

    ```text title="Output"
    KuRtA
    ```

**Q11.** Predict the output. [2] *(M · 2.2–2.5)*

```python linenums="1"
prices = {"Tee": 499, "Cap": 299, "Bag": 999}
for k, v in prices.items():
    if v > 400:
        prices[k] = v - 100
print(prices)
```

??? success "Answer"

    ```text title="Output"
    {'Tee': 399, 'Cap': 299, 'Bag': 899}
    ```

**Q12.** Predict the output. [2] *(E · 2.2–2.5)*

```python linenums="1"
line = "red blue red green blue red"
words = line.split()
for w in ["red", "blue", "green"]:
    print(w, words.count(w))
```

??? success "Answer"

    ```text title="Output"
    red 3
    blue 2
    green 1
    ```

---

*Every output and every error message on this page was made by running Python 3.12.0.*
