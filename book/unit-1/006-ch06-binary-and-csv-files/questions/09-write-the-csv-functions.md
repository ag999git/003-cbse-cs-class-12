# Chapter 6: Binary files and CSV files: Write the CSV functions (10)

*Chapter 6 · Questions (online). Two to four marks each, the shape of the 4-mark question of the papers. Write your answer, then open it: it is one correct answer, run on the file shown, and the marking schemes accept other correct ones. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; every program was run on Windows.*

**Q1.** `TICKETS.CSV` has the header `ticket_id,movie,seats,amount`. Write `add_ticket()`, which accepts a ticket from the user and adds it to the file. *(E · 6.6–6.7 · Based on: CBSE 2024)*

```text title="TICKETS.CSV · the file"
ticket_id,movie,seats,amount
T1,Rocket Run,2,500
T2,Sea Song,4,960
T3,Rocket Run,1,250
T4,Hill Top,3,780
```

??? success "Answer"

    The test: none: mode `a`, one `writerow()`.

    ```python linenums="1"
    import csv

    def add_ticket():
        row = [input("Ticket id: "), input("Movie: "), int(input("Seats: ")), int(input("Amount: "))]
        with open("TICKETS.CSV", "a", newline="") as f:
            csv.writer(f).writerow(row)

    add_ticket()
    ```

    ```text title="Output"
    Ticket id: T5
    Movie: Sea Song
    Seats: 2
    Amount: 480
    ```

    ```text title="TICKETS.CSV · after the run"
    ticket_id,movie,seats,amount
    T1,Rocket Run,2,500
    T2,Sea Song,4,960
    T3,Rocket Run,1,250
    T4,Hill Top,3,780
    T5,Sea Song,2,480
    ```

**Q2.** Write `count_movie(movie)`, which returns the number of tickets sold for `movie`. *(E · 6.6–6.7)*

```text title="TICKETS.CSV · the file"
ticket_id,movie,seats,amount
T1,Rocket Run,2,500
T2,Sea Song,4,960
T3,Rocket Run,1,250
T4,Hill Top,3,780
```

??? success "Answer"

    The test: `row[1] == movie`, after `next(reader)`.

    ```python linenums="1"
    import csv

    def count_movie(movie):
        count = 0
        with open("TICKETS.CSV", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if row[1] == movie:
                    count = count + 1
        return count

    print(count_movie("Rocket Run"))
    ```

    ```text title="Output"
    2
    ```

**Q3.** Write `total_amount()`, which returns the total amount of all the tickets. *(E · 6.6–6.7 · Based on: CBSE sample papers 2025–26 and 2026–27)*

```text title="TICKETS.CSV · the file"
ticket_id,movie,seats,amount
T1,Rocket Run,2,500
T2,Sea Song,4,960
T3,Rocket Run,1,250
T4,Hill Top,3,780
```

??? success "Answer"

    The test: none: `int(row[3])` added for every row.

    ```python linenums="1"
    import csv

    def total_amount():
        total = 0
        with open("TICKETS.CSV", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                total = total + int(row[3])
        return total

    print(total_amount())
    ```

    ```text title="Output"
    2490
    ```

**Q4.** Write `show_big()`, which displays the tickets whose amount is more than 500. *(E · 6.6–6.7)*

```text title="TICKETS.CSV · the file"
ticket_id,movie,seats,amount
T1,Rocket Run,2,500
T2,Sea Song,4,960
T3,Rocket Run,1,250
T4,Hill Top,3,780
```

??? success "Answer"

    The test: `int(row[3]) > 500` (500 itself is not more than 500).

    ```python linenums="1"
    import csv

    def show_big():
        with open("TICKETS.CSV", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if int(row[3]) > 500:
                    print(row)

    show_big()
    ```

    ```text title="Output"
    ['T2', 'Sea Song', '4', '960']
    ['T4', 'Hill Top', '3', '780']
    ```

**Q5.** Write a program that reads `TICKETS.CSV` and appends every ticket for "Rocket Run" to `ROCKET.CSV`. The header row must not be copied. *(M · 6.6–6.7 · Based on: CBSE 2026)*

```text title="TICKETS.CSV · the file"
ticket_id,movie,seats,amount
T1,Rocket Run,2,500
T2,Sea Song,4,960
T3,Rocket Run,1,250
T4,Hill Top,3,780
```

??? success "Answer"

    The test: `row[1] == "Rocket Run"`; `next(reader)` keeps the header out.

    ```python linenums="1"
    import csv

    with open("TICKETS.CSV", newline="") as src, open("ROCKET.CSV", "a", newline="") as dst:
        reader = csv.reader(src)
        writer = csv.writer(dst)
        next(reader)
        for row in reader:
            if row[1] == "Rocket Run":
                writer.writerow(row)
    ```

    ```text title="Output"
    (nothing is printed)
    ```

    ```text title="ROCKET.CSV · after the run"
    T1,Rocket Run,2,500
    T3,Rocket Run,1,250
    ```

**Q6.** A quiz app keeps its attempts in `QUIZ.CSV`, with the column headings `attempt_id,name,level,status` on top. Write `add_attempt()`, which accepts an attempt from the user and adds the row, writing the headings only when the file is new. Call it twice. *(M · 6.6–6.7 · Based on: CBSE sample paper 2023–24)*

??? success "Answer"

    The test: `f.tell() == 0` only for a new, empty file.

    ```python linenums="1"
    import csv

    def add_attempt():
        row = [input("Id: "), input("Name: "), input("Game: "), input("Result: ")]
        with open("QUIZ.CSV", "a", newline="") as f:
            writer = csv.writer(f)
            if f.tell() == 0:
                writer.writerow(["attempt_id", "name", "level", "status"])
            writer.writerow(row)

    add_attempt()
    add_attempt()
    ```

    ```text title="Output"
    Id: A1
    Name: Anu
    Game: Easy
    Result: Pass
    Id: A2
    Name: Dev
    Game: Hard
    Result: Fail
    ```

    ```text title="QUIZ.CSV · after the run"
    attempt_id,name,level,status
    A1,Anu,Easy,Pass
    A2,Dev,Hard,Fail
    ```

**Q7.** `ATTEMPTS.CSV` has **no header**; each row is `attempt_id, name, level, status`, the status `"Pass"` or `"Fail"`. Write `pass_count(level)`, which returns the number of attempts passed at that level. *(M · 6.6–6.7 · Based on: CBSE sample paper 2023–24)*

```text title="ATTEMPTS.CSV · the file"
A1,Anu,Easy,Pass
A2,Dev,Hard,Fail
A3,Sara,Hard,Pass
A4,Ali,Easy,Fail
A5,Ira,Hard,Pass
```

??? success "Answer"

    The test: `row[2] == level and row[3] == "Pass"`; no header, so no `next()`.

    ```python linenums="1"
    import csv

    def pass_count(level):
        count = 0
        with open("ATTEMPTS.CSV", newline="") as f:
            for row in csv.reader(f):
                if row[2] == level and row[3] == "Pass":
                    count = count + 1
        return count

    print(pass_count("Hard"))
    ```

    ```text title="Output"
    2
    ```

**Q8.** Write `average_seats()`, which displays the average number of seats in a ticket of `TICKETS.CSV`. *(M · 6.6–6.7)*

```text title="TICKETS.CSV · the file"
ticket_id,movie,seats,amount
T1,Rocket Run,2,500
T2,Sea Song,4,960
T3,Rocket Run,1,250
T4,Hill Top,3,780
```

??? success "Answer"

    The test: none: the total of seats and the count.

    ```python linenums="1"
    import csv

    def average_seats():
        seats = 0
        count = 0
        with open("TICKETS.CSV", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                seats = seats + int(row[2])
                count = count + 1
        print("Average seats:", seats / count)

    average_seats()
    ```

    ```text title="Output"
    Average seats: 2.5
    ```

**Q9.** Write `best_ticket()`, which displays the id and the movie of the ticket with the largest amount. *(H · 6.6–6.7)*

```text title="TICKETS.CSV · the file"
ticket_id,movie,seats,amount
T1,Rocket Run,2,500
T2,Sea Song,4,960
T3,Rocket Run,1,250
T4,Hill Top,3,780
```

??? success "Answer"

    The test: `int(row[3]) > int(best[3])`: compare numbers, not strings.

    ```python linenums="1"
    import csv

    def best_ticket():
        best = None
        with open("TICKETS.CSV", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if best is None or int(row[3]) > int(best[3]):
                    best = row
        print(best[0], best[1])

    best_ticket()
    ```

    ```text title="Output"
    T2 Sea Song
    ```

**Q10.** Write `find_ticket(tid)`, which displays the movie and the seats of ticket `tid`, or "Not found". *(E · 6.6–6.7)*

```text title="TICKETS.CSV · the file"
ticket_id,movie,seats,amount
T1,Rocket Run,2,500
T2,Sea Song,4,960
T3,Rocket Run,1,250
T4,Hill Top,3,780
```

??? success "Answer"

    The test: `row[0] == tid`, and a flag tested after the loop.

    ```python linenums="1"
    import csv

    def find_ticket(tid):
        found = False
        with open("TICKETS.CSV", newline="") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                if row[0] == tid:
                    print(row[1], row[2])
                    found = True
        if not found:
            print("Not found")

    find_ticket("T3")
    find_ticket("T9")
    ```

    ```text title="Output"
    Rocket Run 1
    Not found
    ```

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
