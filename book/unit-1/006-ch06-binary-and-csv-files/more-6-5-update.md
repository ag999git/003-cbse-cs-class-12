# Online for 6.5: update

*Chapter 6 · section 6.5. The book has the update in three steps, as Figure 6.4, and the warning about `rb+`; this page draws memory and disk in five steps, runs the `rb+` update in full, shows why a record's size changes, reads the dictionary records of `SHOWS.DAT` key by key, and has six updates to write*

![Updating a binary file](../../assets/images/ch06/c06-update-v1.png){ width="680" }

*Figure 6.4, larger: read all, change in the list, write all back; below, the same change in place with `rb+`.*

## Explained: memory and disk in five steps

![The update in five steps](../../assets/images/ch06/c06-memory-and-disk.png){ width="620" }

*What is in memory and on the disk after each step of the update of section 6.5 (Ravi, 80 to 130).*

| Step | Lines of the program | In memory: `customers` | On the disk: `Customers.dat` |
| --- | --- | --- | --- |
| 1. Open the file | 4 | an empty list | 3 records, Ravi 80 |
| 2. Read all | 5–9 | 3 records, Ravi 80 | 3 records, Ravi 80 |
| 3. Change | 12–15 | 3 records, **Ravi 130** | 3 records, Ravi 80 |
| 4. Open with `wb` | 17 | 3 records, Ravi 130 | **empty**, 0 bytes |
| 5. Write all | 18–19 | 3 records, Ravi 130 | 3 records, **Ravi 130** |

**Step 4 is the one to fear and to trust.** For a moment the file is empty; only the list holds the customers. That is why step 4 comes after step 1 has read everything, and why a program must never open the file with `wb` before it has read it.

## More on 6.5: the `rb+` update in full

Section 6.5 warns against changing a record in place. Here is the whole method, run on three changes, so that you can see when it works and when it breaks the file. `rb+` opens the file to read and write without emptying it; `tell()` notes where each record starts; `seek()` goes back there, and `dump()` writes the changed record over the old bytes.

```python linenums="1"
# change one customer's record in place (for study only)
import pickle

def change_in_place(cid, new_name, new_points):
    with open("Customers.dat", "rb+") as f:
        try:
            while True:
                place = f.tell()
                rec = pickle.load(f)
                if rec[0] == cid:
                    rec[1], rec[2] = new_name, new_points
                    f.seek(place)
                    pickle.dump(rec, f)
                    return
        except EOFError:
            pass

# called below with three changes
```
**Ravi: 80 to 130.**

```text title="Customers.dat · after the run: the records in it"
[101, 'Asha', 250]
[102, 'Ravi', 130]
[103, 'Meera', 120]
```

**Asha: 250 to 300.**

```text title="Customers.dat · after the run: the reading loop gives"
[101, 'Asha', 300]
then load() stops: pickle.UnpicklingError: invalid load key, '\x04'.
```

**Asha to "Asa".**

```text title="Customers.dat · after the run: the reading loop gives"
[101, 'Asa', 250]
then load() stops: pickle.UnpicklingError: unpickling stack underflow
```

| The change | Bytes of the record | The file | Size after |
| --- | --- | --- | --- |
| Ravi: 80 to 130 | 27 → 27 | works | 82 bytes |
| Asha: 250 to 300 | 27 → 28 | broken | 82 bytes |
| Asha to "Asa" | 27 → 26 | broken | 82 bytes |

**When the record keeps its size**, the new bytes cover the old ones exactly, and the file is right. **When it grows**, its last byte covers the first byte of the next record; **when it shrinks**, the old record's last byte is left in front of the next one. Either way the next `load()` meets a byte that is not the start of a record.

### Why a record's size changes

`pickle` keeps a whole number in as few bytes as it can: the bigger the number, the more bytes. The table gives the code it uses and the size of the record `[101, "Asha", points]`:

| points | Kept as | Bytes of the record |
| --: | --- | --: |
| `80` | `BININT1` | 27 |
| `130` | `BININT1` | 27 |
| `255` | `BININT1` | 27 |
| `256` | `BININT2` | 28 |
| `300` | `BININT2` | 28 |
| `65535` | `BININT2` | 28 |
| `65536` | `BININT` | 30 |

So 80 → 130 keeps 27 bytes, but 250 → 300 crosses 255 and takes one byte more. A string grows or shrinks with every letter. A program cannot know in advance, which is why the papers' answers read all, change and write all back.

## Beyond the syllabus: a second file, then a rename

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

Between step 4 and step 5 the file is empty. If the computer lost power just then, every record would be lost. Real apps therefore write the new records to a **second** file and then put it in the old one's place with `os.replace()`, which is done in one step:

```python linenums="1"
# write the new records to a second file, then put it in the old one's place
import os
import pickle

customers = []
with open("Customers.dat", "rb") as f:
    try:
        while True:
            customers.append(pickle.load(f))
    except EOFError:
        pass
for rec in customers:
    if rec[0] == 101:
        rec[2] = rec[2] + 50
with open("Customers.new", "wb") as f:
    for rec in customers:
        pickle.dump(rec, f)
os.replace("Customers.new", "Customers.dat")
print(os.listdir())
```

```text title="Output"
['Customers.dat', 'program.py']
```

At every moment one complete file is on the disk. The papers do not ask for this; their answer is the update of section 6.5.

</div>

## Explained: the dictionary record of `SHOWS.DAT`, key by key

Q31 of the book stores each show as `{show_no: [title, genre]}`. The first record, taken apart:

| Expression | Value | What it is |
| --- | --- | --- |
| `rec` | `{1: ['Space Race', 'Science']}` | what one `load()` gives: a dictionary of one item |
| `list(rec)` | `[1]` | its keys: one show number |
| `show_no` | `1` | what `for show_no in rec` gives |
| `rec[show_no]` | `['Space Race', 'Science']` | the value: a list `[title, genre]` |
| `rec[show_no][0]` | `'Space Race'` | the title |
| `rec[show_no][1]` | `'Science'` | the genre, which Q31 tests |

## See it: the binary file

The interactive page [the binary file](see-it-the-binary-file.md) changes a record the right way, with the list and the file side by side, and then in place with `rb+`, where 80 → 130 works and 250 → 300 breaks the next record (part 3).

## Practice: six updates to write, each with its file

Six papers ask for an update, and only the test and the change differ (Table 6.6 of the book). These six have new files; each answer was run, and the file after the run is shown.

**1.** `Tours.dat` holds `[trip_id, city, days, fare]`. Write `raise_fares()`, which raises every fare by 5%.

```text title="Tours.dat · the file: the records in it"
['T1', 'Jaipur', 3, 9500]
['T2', 'Kochi', 5, 14800]
['T3', 'Jaipur', 6, 16200]
['T4', 'Shimla', 4, 12100]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def raise_fares():
        trips = []
        with open("Tours.dat", "rb") as f:
            try:
                while True:
                    trips.append(pickle.load(f))
            except EOFError:
                pass
        for rec in trips:
            rec[3] = rec[3] * 1.05
        with open("Tours.dat", "wb") as f:
            for rec in trips:
                pickle.dump(rec, f)

    raise_fares()
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="Tours.dat · after the run: the records in it"
    ['T1', 'Jaipur', 3, 9975.0]
    ['T2', 'Kochi', 5, 15540.0]
    ['T3', 'Jaipur', 6, 17010.0]
    ['T4', 'Shimla', 4, 12705.0]
    ```

    *Why:* every record is changed, so there is no test; "by 5%" multiplies by 1.05

**2.** Write `rename_city(old, new)`, which changes the city `old` to `new` in every trip of `Tours.dat`, and prints how many trips changed. Call it with "Jaipur" and "Jaipur (Pink City)".

```text title="Tours.dat · the file: the records in it"
['T1', 'Jaipur', 3, 9500]
['T2', 'Kochi', 5, 14800]
['T3', 'Jaipur', 6, 16200]
['T4', 'Shimla', 4, 12100]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def rename_city(old, new):
        trips = []
        with open("Tours.dat", "rb") as f:
            try:
                while True:
                    trips.append(pickle.load(f))
            except EOFError:
                pass
        count = 0
        for rec in trips:
            if rec[1] == old:
                rec[1] = new
                count = count + 1
        with open("Tours.dat", "wb") as f:
            for rec in trips:
                pickle.dump(rec, f)
        print(count, "trip(s) changed")

    rename_city("Jaipur", "Jaipur (Pink City)")
    ```

    ```text title="Output"
    2 trip(s) changed
    ```

    ```text title="Tours.dat · after the run: the records in it"
    ['T1', 'Jaipur (Pink City)', 3, 9500]
    ['T2', 'Kochi', 5, 14800]
    ['T3', 'Jaipur (Pink City)', 6, 16200]
    ['T4', 'Shimla', 4, 12100]
    ```

    *Why:* a longer name is safe here: the whole file is written again

**3.** `Books.dat` holds `[book_id, title, author, price]`. Write `cut_price(author)`, which takes 50 off the price of every book by `author`, and prints "No book by" and the name if there is none. Call it for Mehta.

```text title="Books.dat · the file: the records in it"
[1, 'Python Basics', 'Mehta', 450]
[2, 'Data at Home', 'Rao', 280]
[3, 'Code Club', 'Mehta', 320]
[4, 'Networks', 'Iyer', 520]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def cut_price(author):
        books = []
        with open("Books.dat", "rb") as f:
            try:
                while True:
                    books.append(pickle.load(f))
            except EOFError:
                pass
        found = False
        for rec in books:
            if rec[2] == author:
                rec[3] = rec[3] - 50
                found = True
        if found:
            with open("Books.dat", "wb") as f:
                for rec in books:
                    pickle.dump(rec, f)
        else:
            print("No book by", author)

    cut_price("Mehta")
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="Books.dat · after the run: the records in it"
    [1, 'Python Basics', 'Mehta', 400]
    [2, 'Data at Home', 'Rao', 280]
    [3, 'Code Club', 'Mehta', 270]
    [4, 'Networks', 'Iyer', 520]
    ```

    *Why:* the file is written only when something changed

**4.** Write `set_days()`, which asks for a trip id and a new number of days, and updates that trip in `Tours.dat`.

```text title="Tours.dat · the file: the records in it"
['T1', 'Jaipur', 3, 9500]
['T2', 'Kochi', 5, 14800]
['T3', 'Jaipur', 6, 16200]
['T4', 'Shimla', 4, 12100]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def set_days():
        trips = []
        with open("Tours.dat", "rb") as f:
            try:
                while True:
                    trips.append(pickle.load(f))
            except EOFError:
                pass
        tid = input("Trip id: ")
        for rec in trips:
            if rec[0] == tid:
                rec[2] = int(input("New days: "))
        with open("Tours.dat", "wb") as f:
            for rec in trips:
                pickle.dump(rec, f)

    set_days()
    ```

    ```text title="Output"
    Trip id: T4
    New days: 5
    ```

    ```text title="Tours.dat · after the run: the records in it"
    ['T1', 'Jaipur', 3, 9500]
    ['T2', 'Kochi', 5, 14800]
    ['T3', 'Jaipur', 6, 16200]
    ['T4', 'Shimla', 5, 12100]
    ```

    *Why:* the trip ids are strings (`"T4"`), so the typed id needs no `int()`; the days do

**5.** `Marks.dat` holds `[roll, name, marks]`. Write `add_grace()`, which adds 5 marks to every student below 33.

```text title="Marks.dat · the file: the records in it"
[1, 'Ira', 31]
[2, 'Om', 58]
[3, 'Zoya', 29]
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def add_grace():
        students = []
        with open("Marks.dat", "rb") as f:
            try:
                while True:
                    students.append(pickle.load(f))
            except EOFError:
                pass
        for rec in students:
            if rec[2] < 33:
                rec[2] = rec[2] + 5
        with open("Marks.dat", "wb") as f:
            for rec in students:
                pickle.dump(rec, f)

    add_grace()
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="Marks.dat · after the run: the records in it"
    [1, 'Ira', 36]
    [2, 'Om', 58]
    [3, 'Zoya', 34]
    ```

    *Why:* two records pass the test; the third is written back as it was

**6.** `SHOWS.DAT` holds one dictionary per record, `{show_no: [title, genre]}`. Write `set_genre(no, genre)`, which changes the genre of show `no`. Call it for show 2 and "Cooking".

```text title="SHOWS.DAT · the file: the records in it"
{1: ['Space Race', 'Science']}
{2: ['Kitchen Stars', 'Food']}
{3: ['Deep Sea', 'Science']}
```

??? success "Answer"

    ```python linenums="1"
    import pickle

    def set_genre(no, genre):
        shows = []
        with open("SHOWS.DAT", "rb") as f:
            try:
                while True:
                    shows.append(pickle.load(f))
            except EOFError:
                pass
        for rec in shows:
            if no in rec:
                rec[no][1] = genre
        with open("SHOWS.DAT", "wb") as f:
            for rec in shows:
                pickle.dump(rec, f)

    set_genre(2, "Cooking")
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="SHOWS.DAT · after the run: the records in it"
    {1: ['Space Race', 'Science']}
    {2: ['Kitchen Stars', 'Cooking']}
    {3: ['Deep Sea', 'Science']}
    ```

    *Why:* `no in rec` asks whether the dictionary has that key; `rec[no]` is the list, and `[1]` its genre

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
