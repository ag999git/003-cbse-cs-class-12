# Online for 6.4: search

*Chapter 6 · section 6.4. The book has the search with a flag and the copy with a count; this page searches by a name and by part of a name, traces `found`, draws the copy as a filter, shows the "not found" message in the wrong place, and has six search and copy tasks to write*

## More on 6.4: searching by a name, by part of a name, and with a count

**A name** is compared as a whole string, and the case counts: `"ravi"` is not `"Ravi"`. **A part of a name** is found with `in`; turning both into small letters with `lower()` makes the search ignore the case, so `"A"` finds every name with an a in it.

```python linenums="1"
# search by the whole name, and by a part of it
import pickle

def find_name(name):
    found = False
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[1] == name:
                    print(rec)
                    found = True
        except EOFError:
            pass
    if not found:
        print("No customer called", name)

def find_part(part):
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if part.lower() in rec[1].lower():
                    print(rec)
        except EOFError:
            pass

find_name("Ravi")
find_name("ravi")
find_part("A")
```

```text title="Output"
[102, 'Ravi', 80]
No customer called ravi
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

**A count with the records.** A counter in place of the flag does both jobs: it tells how many matched, and 0 means none did.

```python linenums="1"
# show the matches, then how many there were
import pickle

def show_above(limit):
    count = 0
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] > limit:
                    print(rec[1], rec[2])
                    count = count + 1
        except EOFError:
            pass
    print(count, "customer(s) above", limit)

show_above(100)
```

```text title="Output"
Asha 250
Meera 120
2 customer(s) above 100
```

## Explained: `found`, record by record

**`show_above(100)`** (the program of section 6.4):

| Record | The test | Printed | `found` after it |
| --- | --- | --- | --- |
| `[101, 'Asha', 250]` | `250 > 100` is `True` | `Asha 250` | `True` |
| `[102, 'Ravi', 80]` | `80 > 100` is `False` |  | `True` |
| `[103, 'Meera', 120]` | `120 > 100` is `True` | `Meera 120` | `True` |
| after the loop | `not found` is `False` |  | `True` |

**`show_above(500)`** (the program of section 6.4):

| Record | The test | Printed | `found` after it |
| --- | --- | --- | --- |
| `[101, 'Asha', 250]` | `250 > 500` is `False` |  | `False` |
| `[102, 'Ravi', 80]` | `80 > 500` is `False` |  | `False` |
| `[103, 'Meera', 120]` | `120 > 500` is `False` |  | `False` |
| after the loop | `not found` is `True` | `No customer above 500` | `False` |

`found` starts `False` once, before the loop. It becomes `True` at Asha and stays `True`: nothing in the loop sets it back. With 500, no record passes, so it is still `False` after the loop, and only then is the message printed.

## Explained: the copy as a filter

![copy_gold() as a filter](../../assets/images/ch06/c06-copy-filter.png){ width="680" }

*Every record of `Customers.dat` goes through the test; only Asha passes into `Gold.dat`.*

After the run, `Gold.dat` holds one record and `Customers.dat` still holds all three: a copy reads the first file and never changes it.

```text title="Customers.dat · after the run: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 80]
[103, 'Meera', 120]
```

```text title="Gold.dat · after the run: the records in it"
[101, 'Asha', 250]
```

## Explained: the "not found" message in the wrong place

Here the message is the `else` of the test, inside the loop:

```python linenums="1"
# the message in the wrong place
import pickle

def show_above(limit):
    with open("Customers.dat", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] > limit:
                    print(rec[1], rec[2])
                else:
                    print("No customer above", limit)
        except EOFError:
            pass

show_above(100)
```

```text title="Output"
Asha 250
No customer above 100
Meera 120
```

It says "No customer above 100" **between two customers who are above 100**: it was printed for Ravi, the one record that failed. The right program (section 6.4) prints `Asha 250` and `Meera 120` and no message. The `else` of an `if` inside the loop answers "did *this* record match?"; the question asks "did *any* record match?", which only a flag, tested after the loop, can answer.

## Practice: the papers' search and copy tasks, with new files

The papers ask for these shapes: show the records that pass a test, with a message if none; count them; find one by its id; copy the matches to a new file and count them. The files here are new.

**1.** `Books.dat` holds `[book_id, title, author, price]`. Write `show_author(name)`, which displays the books by `name`, and "No book by" and the name if there is none. Call it for Mehta and for Sen.

```text title="Books.dat · the file: the records in it"
[1, 'Python Basics', 'Mehta', 450]
[2, 'Data at Home', 'Rao', 280]
[3, 'Code Club', 'Mehta', 320]
[4, 'Networks', 'Iyer', 520]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def show_author(name):
        found = False
        with open("Books.dat", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[2] == name:
                        print(rec[1], rec[3])
                        found = True
            except EOFError:
                pass
        if not found:
            print("No book by", name)

    show_author("Mehta")
    show_author("Sen")
    ```

    ```text title="Output"
    Python Basics 450
    Code Club 320
    No book by Sen
    ```

    *Why:* the flag is tested once, after the loop

**2.** Write `count_dear()`, which returns the number of books in `Books.dat` priced above 400.

```text title="Books.dat · the file: the records in it"
[1, 'Python Basics', 'Mehta', 450]
[2, 'Data at Home', 'Rao', 280]
[3, 'Code Club', 'Mehta', 320]
[4, 'Networks', 'Iyer', 520]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def count_dear():
        count = 0
        with open("Books.dat", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[3] > 400:
                        count = count + 1
            except EOFError:
                pass
        return count

    print(count_dear())
    ```

    ```text title="Output"
    2
    ```

    *Why:* 450 and 520 are above 400

**3.** Write `search_book(book_id)`, which displays the title of that book, or "Not found".

```text title="Books.dat · the file: the records in it"
[1, 'Python Basics', 'Mehta', 450]
[2, 'Data at Home', 'Rao', 280]
[3, 'Code Club', 'Mehta', 320]
[4, 'Networks', 'Iyer', 520]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def search_book(book_id):
        with open("Books.dat", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[0] == book_id:
                        print(rec[1])
                        return
            except EOFError:
                pass
        print("Not found")

    search_book(3)
    search_book(9)
    ```

    ```text title="Output"
    Code Club
    Not found
    ```

    *Why:* an id is unique, so `return` can stop at the first match; the message comes only when the loop has read every record

**4.** `Tours.dat` holds `[trip_id, city, days, fare]`. Write `copy_city(city)`, which copies the trips to `city` to a new file `City.dat` and returns the number copied. Call it for Jaipur.

```text title="Tours.dat · the file: the records in it"
['T1', 'Jaipur', 3, 9500]
['T2', 'Kochi', 5, 14800]
['T3', 'Jaipur', 6, 16200]
['T4', 'Shimla', 4, 12100]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def copy_city(city):
        count = 0
        with open("Tours.dat", "rb") as f1, open("City.dat", "wb") as f2:
            try:
                while True:
                    rec = pickle.load(f1)
                    if rec[1] == city:
                        pickle.dump(rec, f2)
                        count = count + 1
            except EOFError:
                pass
        return count

    print(copy_city("Jaipur"), "copied")
    ```

    ```text title="Output"
    2 copied
    ```

    ```text title="City.dat · after the run: the records in it"
    ['T1', 'Jaipur', 3, 9500]
    ['T3', 'Jaipur', 6, 16200]
    ```

    *Why:* two files open at once: `rb` for the one read, `wb` for the copy

**5.** Write `show_long()`, which displays the trips of 5 days or more from `Tours.dat`.

```text title="Tours.dat · the file: the records in it"
['T1', 'Jaipur', 3, 9500]
['T2', 'Kochi', 5, 14800]
['T3', 'Jaipur', 6, 16200]
['T4', 'Shimla', 4, 12100]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def show_long():
        with open("Tours.dat", "rb") as f:
            try:
                while True:
                    rec = pickle.load(f)
                    if rec[2] >= 5:
                        print(rec)
            except EOFError:
                pass

    show_long()
    ```

    ```text title="Output"
    ['T2', 'Kochi', 5, 14800]
    ['T3', 'Jaipur', 6, 16200]
    ```

    *Why:* "5 days or more" is `>= 5`, not `> 5`

**6.** Write `copy_cheap()`, which copies the books under 400 from `Books.dat` to `Cheap.dat`, and then displays `Cheap.dat`.

```text title="Books.dat · the file: the records in it"
[1, 'Python Basics', 'Mehta', 450]
[2, 'Data at Home', 'Rao', 280]
[3, 'Code Club', 'Mehta', 320]
[4, 'Networks', 'Iyer', 520]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def copy_cheap():
        with open("Books.dat", "rb") as f1, open("Cheap.dat", "wb") as f2:
            try:
                while True:
                    rec = pickle.load(f1)
                    if rec[3] < 400:
                        pickle.dump(rec, f2)
            except EOFError:
                pass
        with open("Cheap.dat", "rb") as f:
            try:
                while True:
                    print(pickle.load(f))
            except EOFError:
                pass

    copy_cheap()
    ```

    ```text title="Output"
    [2, 'Data at Home', 'Rao', 280]
    [3, 'Code Club', 'Mehta', 320]
    ```

    *Why:* the copy is closed (the first `with` ends) before it is opened again to read

## Trace it yourself

The page [Trace it yourself](practice-trace-it-yourself.md) has a search with `found` and a copy with a count, on a new file, turn by turn, for you to fill in and check (the search of this section is traced above).

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
