# Chapter 6: Binary files and CSV files: Write the binary-file functions (12)

*Chapter 6 · Questions (online). Three to five marks each, the shape of the 5-mark question of the papers. Write your answer, then open it: it is one correct answer, run on the file shown, and the marking schemes accept other correct ones. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; every program was run on Windows.*

**Q1.** `PHONES.DAT` holds `[phone_id, model, brand, price]`. Write `add_phone()`, which accepts a phone from the user and adds it to the file, keeping the phones already there. *(E · 6.3–6.5 · Based on: CBSE 2024 (supplementary))*

```text title="PHONES.DAT · the file: the records in it"
[1, 'Nova 5', 'Zen', 18999]
[2, 'Edge X', 'Volt', 32999]
[3, 'Lite 2', 'Zen', 9999]
[4, 'Pro Max', 'Volt', 54999]
```

??? success "Answer"

    The test: none: one record is added with `ab`.

    ```python linenums="1"
    import pickle

    def add_phone():
        pid = int(input("Phone id: "))
        model = input("Model: ")
        brand = input("Brand: ")
        price = int(input("Price: "))
        with open("PHONES.DAT", "ab") as f:
            pickle.dump([pid, model, brand, price], f)

    add_phone()
    ```

    ```text title="Output"
    Phone id: 5
    Model: Air 3
    Brand: Zen
    Price: 14999
    ```

    ```text title="PHONES.DAT · after the run: the records in it"
    [1, 'Nova 5', 'Zen', 18999]
    [2, 'Edge X', 'Volt', 32999]
    [3, 'Lite 2', 'Zen', 9999]
    [4, 'Pro Max', 'Volt', 54999]
    [5, 'Air 3', 'Zen', 14999]
    ```

**Q2.** Write `show_brand(brand)`, which displays the model and the price of every phone of that brand in `PHONES.DAT`. *(E · 6.3–6.5 · Based on: CBSE 2024)*

```text title="PHONES.DAT · the file: the records in it"
[1, 'Nova 5', 'Zen', 18999]
[2, 'Edge X', 'Volt', 32999]
[3, 'Lite 2', 'Zen', 9999]
[4, 'Pro Max', 'Volt', 54999]
```

??? success "Answer"

    The test: `rec[2] == brand`.

    ```python linenums="1"
    import pickle

    def show_brand(brand):
        with open("PHONES.DAT", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[2] == brand:
                        print(rec[1], rec[3])
            except EOFError:
                pass

    show_brand("Volt")
    ```

    ```text title="Output"
    Edge X 32999
    Pro Max 54999
    ```

**Q3.** Write `count_costly()`, which returns the number of phones in `PHONES.DAT` priced above 20000. *(E · 6.3–6.5)*

```text title="PHONES.DAT · the file: the records in it"
[1, 'Nova 5', 'Zen', 18999]
[2, 'Edge X', 'Volt', 32999]
[3, 'Lite 2', 'Zen', 9999]
[4, 'Pro Max', 'Volt', 54999]
```

??? success "Answer"

    The test: `rec[3] > 20000`, and `return` after the loop.

    ```python linenums="1"
    import pickle

    def count_costly():
        count = 0
        with open("PHONES.DAT", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[3] > 20000:
                        count = count + 1
            except EOFError:
                pass
        return count

    print(count_costly())
    ```

    ```text title="Output"
    2
    ```

**Q4.** Write `copy_brand(brand)`, which copies the phones of that brand from `PHONES.DAT` to a new file `BRAND.DAT` and returns the number copied. *(M · 6.3–6.5 · Based on: CBSE sample paper 2023–24)*

```text title="PHONES.DAT · the file: the records in it"
[1, 'Nova 5', 'Zen', 18999]
[2, 'Edge X', 'Volt', 32999]
[3, 'Lite 2', 'Zen', 9999]
[4, 'Pro Max', 'Volt', 54999]
```

??? success "Answer"

    The test: `rec[2] == brand`; `dump()` to the second file.

    ```python linenums="1"
    import pickle

    def copy_brand(brand):
        count = 0
        with open("PHONES.DAT", "rb") as f1, open("BRAND.DAT", "wb") as f2:
            try:
                while True:
                    rec = pickle.load(f1)
                    if rec[2] == brand:
                        pickle.dump(rec, f2)
                        count = count + 1
            except EOFError:
                pass
        return count

    print(copy_brand("Zen"), "copied")
    ```

    ```text title="Output"
    2 copied
    ```

    ```text title="BRAND.DAT · after the run: the records in it"
    [1, 'Nova 5', 'Zen', 18999]
    [3, 'Lite 2', 'Zen', 9999]
    ```

**Q5.** `MEMBERS.DAT` holds `[member_id, name, plan, fee]`. Write `raise_fee(plan)`, which raises by 10% the fee of every member on that plan, in whole rupees. *(M · 6.3–6.5)*

```text title="MEMBERS.DAT · the file: the records in it"
['M1', 'Ira', 'Gold', 2400]
['M2', 'Om', 'Basic', 900]
['M3', 'Zoya', 'Gold', 2400]
['M4', 'Kabir', 'Silver', 1500]
```

??? success "Answer"

    The test: read all; `rec[2] == plan`, then `rec[3] = rec[3] + rec[3] // 10` (10%, in whole rupees); write all back.

    ```python linenums="1"
    import pickle

    def raise_fee(plan):
        members = []
        with open("MEMBERS.DAT", "rb") as f:
            try:
                while True:
                    members.append(pickle.load(f))
            except EOFError:
                pass
        for rec in members:
            if rec[2] == plan:
                rec[3] = rec[3] + rec[3] // 10
        with open("MEMBERS.DAT", "wb") as f:
            for rec in members:
                pickle.dump(rec, f)

    raise_fee("Silver")
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="MEMBERS.DAT · after the run: the records in it"
    ['M1', 'Ira', 'Gold', 2400]
    ['M2', 'Om', 'Basic', 900]
    ['M3', 'Zoya', 'Gold', 2400]
    ['M4', 'Kabir', 'Silver', 1650]
    ```

**Q6.** `ORDERS.DAT` holds one dictionary per record, `{order_no: [item, amount]}`. Write `show_big(n)`, which displays every record whose amount is more than `n`. *(H · 6.3–6.5 · Based on: CBSE sample paper 2023–24)*

```text title="ORDERS.DAT · the file: the records in it"
{9001: ['Kurta', 1598]}
{9002: ['Cap', 399]}
{9003: ['Jacket', 3499]}
```

??? success "Answer"

    The test: a loop over the dictionary's key; `rec[order_no][1] > n`.

    ```python linenums="1"
    import pickle

    def show_big(n):
        with open("ORDERS.DAT", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    for order_no in rec:
                        if rec[order_no][1] > n:
                            print(order_no, rec[order_no])
            except EOFError:
                pass

    show_big(1000)
    ```

    ```text title="Output"
    9001 ['Kurta', 1598]
    9003 ['Jacket', 3499]
    ```

**Q7.** `COURSES.DAT` holds tuples `(course_id, title, hours, fee)`. Write `long_courses(h)`, which displays the title and the fee for an hour of every course longer than `h` hours. *(M · 6.3–6.5 · Based on: CBSE 2026)*

```text title="COURSES.DAT · the file: the records in it"
(11, 'Python Basics', 20, 4000)
(12, 'Web Design', 35, 6500)
(13, 'Data Charts', 12, 2500)
```

??? success "Answer"

    The test: `rec[2] > h`; a tuple is read by its indexes like a list.

    ```python linenums="1"
    import pickle

    def long_courses(h):
        with open("COURSES.DAT", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[2] > h:
                        print(rec[1], rec[3] / rec[2])
            except EOFError:
                pass

    long_courses(15)
    ```

    ```text title="Output"
    Python Basics 200.0
    Web Design 185.71428571428572
    ```

**Q8.** `STOCK.DAT` holds **one dictionary**, written by one `dump()`: `{code: [item, qty]}`. Write `copy_low()`, which copies every item with fewer than 5 pieces to a new file `LOW.DAT`, as one dictionary, and displays it. *(H · 6.3–6.5 · Based on: CBSE 2024)*

```text title="STOCK.DAT · the file: the records in it"
{'K1': ['Kurta', 12], 'S2': ['Scarf', 3], 'B3': ['Belt', 4], 'J4': ['Jeans', 9]}
```

??? success "Answer"

    The test: one `load()` gives the whole dictionary; `stock[code][1] < 5`; one `dump()` of the new dictionary.

    ```python linenums="1"
    import pickle

    def copy_low():
        with open("STOCK.DAT", "rb") as f:
            stock = pickle.load(f)
        low = {}
        for code in stock:
            if stock[code][1] < 5:
                low[code] = stock[code]
        with open("LOW.DAT", "wb") as f:
            pickle.dump(low, f)
        print(low)

    copy_low()
    ```

    ```text title="Output"
    {'S2': ['Scarf', 3], 'B3': ['Belt', 4]}
    ```

    ```text title="LOW.DAT · after the run: the records in it"
    {'S2': ['Scarf', 3], 'B3': ['Belt', 4]}
    ```

**Q9.** Write a program that asks how many members to enter, writes their records `[member_id, name, plan, fee]` to a new file `CLUB.DAT`, and then reads the file and displays each record as "id name plan fee". *(E · 6.3–6.5 · Based on: NCERT, Chapter 2, Exercise 10)*

??? success "Answer"

    The test: none: `wb` to make the file, then the reading loop.

    ```python linenums="1"
    import pickle

    n = int(input("How many members? "))
    with open("CLUB.DAT", "wb") as f:
        for i in range(n):
            mid = input("Id: ")
            name = input("Name: ")
            plan = input("Plan: ")
            fee = int(input("Fee: "))
            pickle.dump([mid, name, plan, fee], f)

    with open("CLUB.DAT", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                print(rec[0], rec[1], rec[2], rec[3])
        except EOFError:
            pass
    ```

    ```text title="Output"
    How many members? 2
    Id: C1
    Name: Neha
    Plan: Gold
    Fee: 2400
    Id: C2
    Name: Arjun
    Plan: Basic
    Fee: 900
    C1 Neha Gold 2400
    C2 Arjun Basic 900
    ```

**Q10.** Write `average_fee()`, which returns the average fee of the members in `MEMBERS.DAT`. *(M · 6.3–6.5)*

```text title="MEMBERS.DAT · the file: the records in it"
['M1', 'Ira', 'Gold', 2400]
['M2', 'Om', 'Basic', 900]
['M3', 'Zoya', 'Gold', 2400]
['M4', 'Kabir', 'Silver', 1500]
```

??? success "Answer"

    The test: none: the total and the count, one division after the loop.

    ```python linenums="1"
    import pickle

    def average_fee():
        total = 0
        count = 0
        with open("MEMBERS.DAT", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    total = total + rec[3]
                    count = count + 1
            except EOFError:
                pass
        return total / count

    print(average_fee())
    ```

    ```text title="Output"
    1800.0
    ```

**Q11.** Write `remove_member(mid)`, which takes the member with that id out of `MEMBERS.DAT`, and displays "Not found" if there is none. *(H · 6.3–6.5)*

```text title="MEMBERS.DAT · the file: the records in it"
['M1', 'Ira', 'Gold', 2400]
['M2', 'Om', 'Basic', 900]
['M3', 'Zoya', 'Gold', 2400]
['M4', 'Kabir', 'Silver', 1500]
```

??? success "Answer"

    The test: `rec[0] != mid` keeps every other record; write the kept ones back.

    ```python linenums="1"
    import pickle

    def remove_member(mid):
        members = []
        with open("MEMBERS.DAT", "rb") as f:
            try:
                while True:
                    members.append(pickle.load(f))
            except EOFError:
                pass
        keep = [rec for rec in members if rec[0] != mid]
        if len(keep) == len(members):
            print("Not found")
        else:
            with open("MEMBERS.DAT", "wb") as f:
                for rec in keep:
                    pickle.dump(rec, f)

    remove_member("M2")
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="MEMBERS.DAT · after the run: the records in it"
    ['M1', 'Ira', 'Gold', 2400]
    ['M3', 'Zoya', 'Gold', 2400]
    ['M4', 'Kabir', 'Silver', 1500]
    ```

**Q12.** Write `set_price(pid, price)`, which changes the price of phone `pid` in `PHONES.DAT`, and displays "No such phone" if the id is not in the file. *(M · 6.3–6.5)*

```text title="PHONES.DAT · the file: the records in it"
[1, 'Nova 5', 'Zen', 18999]
[2, 'Edge X', 'Volt', 32999]
[3, 'Lite 2', 'Zen', 9999]
[4, 'Pro Max', 'Volt', 54999]
```

??? success "Answer"

    The test: `rec[0] == pid`, a flag, and the write-back only when found.

    ```python linenums="1"
    import pickle

    def set_price(pid, price):
        phones = []
        with open("PHONES.DAT", "rb") as f:
            try:
                while True:
                    phones.append(pickle.load(f))
            except EOFError:
                pass
        found = False
        for rec in phones:
            if rec[0] == pid:
                rec[3] = price
                found = True
        if found:
            with open("PHONES.DAT", "wb") as f:
                for rec in phones:
                    pickle.dump(rec, f)
        else:
            print("No such phone")

    set_price(3, 8999)
    set_price(9, 100)
    ```

    ```text title="Output"
    No such phone
    ```

    ```text title="PHONES.DAT · after the run: the records in it"
    [1, 'Nova 5', 'Zen', 18999]
    [2, 'Edge X', 'Volt', 32999]
    [3, 'Lite 2', 'Zen', 8999]
    [4, 'Pro Max', 'Volt', 54999]
    ```

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
