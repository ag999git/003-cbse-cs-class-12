# Chapter 7: Stack: Write the stack functions (12)

*Chapter 7 · Questions (online). Three marks each, as Question 30 of the papers. Write your answer, then open it: it is one correct answer, run, and the marking schemes accept other correct ones. Try each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question printed in the book. Every output was made by running Python.*

**Q1.** A list `Temps` holds the highest temperatures of the days of a month, for example `Temps = [33, 36, 31, 35, 40, 29, 38]`. Write `push_hot()`, which pushes every temperature of 35 or more onto the stack `Hot`, and `pop_hot()`, which pops and displays them, then displays "Stack Empty". [3] *(E · 7.4–7.5 · Based on: CBSE 2024)*

??? success "Answer"

    The test: `>=` keeps the boundary day, 35.

    ```python linenums="1"
    Temps = [33, 36, 31, 35, 40, 29, 38]
    Hot = []                  # the stack

    def push_hot():           # push the days of 35 or more
        for t in Temps:
            if t >= 35:       # "35 or more": >=
                Hot.append(t)

    def pop_hot():            # pop all, then the message
        while Hot:
            print(Hot.pop())
        print("Stack Empty")  # once, after the loop

    push_hot()
    pop_hot()
    ```

    ```text title="Output"
    38
    40
    35
    36
    Stack Empty
    ```

**Q2.** A dictionary `Seats` holds the seats left for each show of a cinema app, `{show: seats}`. Write `push_full(Seats)`, which pushes onto the stack `Full` every show with no seats left, and `pop_full()`, which pops and displays the shows, then displays "Stack empty". [3] *(E · 7.4–7.5 · Based on: CBSE 2024 (supplementary))*

??? success "Answer"

    The test: the loop goes over the keys and tests each value.

    ```python linenums="1"
    Full = []                      # the stack

    def push_full(Seats):          # Seats: {show: seats left}
        for show in Seats:         # the keys: the shows
            if Seats[show] == 0:   # test the value
                Full.append(show)  # push the key

    def pop_full():                # pop all, then the message
        while Full:
            print(Full.pop())
        print("Stack empty")

    push_full({"10 AM": 4, "1 PM": 0, "4 PM": 0, "7 PM": 12})
    pop_full()
    ```

    ```text title="Output"
    4 PM
    1 PM
    Stack empty
    ```

**Q3.** A nested list `Students` holds `[roll, name, house, marks]`. Write `Push_element(Students)`, which pushes `[roll, name]` onto the stack `RedTop` for every student of the house "Red" with marks above 80, and `Pop_element()`, which pops and displays them, then displays "Stack Empty". [3] *(M · 7.4–7.5 · Based on: CBSE sample paper 2023–24)*

??? success "Answer"

    The test: two tests joined by `and`; two fields pushed.

    ```python linenums="1"
    RedTop = []                                 # the stack

    def Push_element(Students):                 # [roll, name, house, marks]
        for rec in Students:
            if rec[2] == "Red" and rec[3] > 80:  # both tests must pass
                RedTop.append([rec[0], rec[1]])  # two fields only

    def Pop_element():                          # pop all, then the message
        while RedTop:
            print(RedTop.pop())
        print("Stack Empty")

    Students = [[1, "Ira", "Red", 91], [2, "Om", "Blue", 88],
                [3, "Zoya", "Red", 79], [4, "Dev", "Red", 85]]
    Push_element(Students)
    Pop_element()
    ```

    ```text title="Output"
    [4, 'Dev']
    [1, 'Ira']
    Stack Empty
    ```

**Q4.** A stack `BookStack` holds records `[title, author, price]`. Write `push_book(BookStack, new_book)`, `pop_book(BookStack)`, which pops the top record and returns it, or displays "Underflow" if the stack is empty, and `peep(BookStack)`, which displays the top record without deleting it, or displays "None". [3] *(E · 7.4–7.5 · Based on: CBSE sample paper 2024–25)*

??? success "Answer"

    The test: peek is `[-1]`; pop is `pop()` after the test.

    ```python linenums="1"
    def push_book(BookStack, new_book):  # push one record
        BookStack.append(new_book)

    def pop_book(BookStack):             # pop one and return it
        if len(BookStack) == 0:
            print("Underflow")
        else:
            return BookStack.pop()

    def peep(BookStack):                 # show the top, keep it
        if len(BookStack) == 0:
            print("None")
        else:
            print(BookStack[-1])

    B = []
    push_book(B, ["Wings of Fire", "A P J Abdul Kalam", 299])
    push_book(B, ["Malgudi Days", "R K Narayan", 199])
    peep(B)
    print(pop_book(B))
    print(len(B))
    ```

    ```text title="Output"
    ['Malgudi Days', 'R K Narayan', 199]
    ['Malgudi Days', 'R K Narayan', 199]
    1
    ```

**Q5.** Write `push_first4(N, St)`, which pushes the first four elements of the list `N` onto the stack `St`; `remove_one(St)`, which pops an element and returns it, or displays "Stack Underflow" and returns `None`; and `show_all(St)`, which displays every element from the top without deleting it, or displays "Empty Stack". [3] *(M · 7.4–7.5 · Based on: CBSE 2025 and CBSE 2025 (supplementary))*

??? success "Answer"

    The test: `N[:4]` is the slice of the first four.

    ```python linenums="1"
    def push_first4(N, St):  # the first four: N[:4]
        for x in N[:4]:
            St.append(x)

    def remove_one(St):      # pop one and return it
        if len(St) == 0:
            print("Stack Underflow")
            return None
        return St.pop()

    def show_all(St):        # display without deleting
        if len(St) == 0:
            print("Empty Stack")
        for x in St[::-1]:   # top first
            print(x)

    St = []
    push_first4([7, 14, 21, 28, 35, 42], St)
    print(remove_one(St))
    show_all(St)
    ```

    ```text title="Output"
    28
    21
    14
    7
    ```

**Q6.** A stack `AppStack` holds records of apps, each a dictionary with the keys `"App"` and `"Size"` (in MB). Write `push_app(AppStack, app)`, which pushes `app` if its size is under 100; `pop_app(AppStack)`, which pops the top record and returns it, or displays "UNDERFLOW"; and `display(AppStack)`, which displays the records from the top, or displays "EMPTY STACK". [3] *(M · 7.4–7.5 · Based on: CBSE 2026)*

??? success "Answer"

    The test: the size is read by its key, `app["Size"]`.

    ```python linenums="1"
    def push_app(AppStack, app):  # push if under 100 MB
        if app["Size"] < 100:     # read the field by its key
            AppStack.append(app)

    def pop_app(AppStack):        # pop one and return it
        if len(AppStack) == 0:
            print("UNDERFLOW")
        else:
            return AppStack.pop()

    def display(AppStack):        # from the top
        if len(AppStack) == 0:
            print("EMPTY STACK")
        for rec in AppStack[::-1]:
            print(rec["App"], rec["Size"])

    A = []
    for a in [{"App": "Notes", "Size": 40}, {"App": "Maps", "Size": 180},
              {"App": "Pay", "Size": 75}]:
        push_app(A, a)
    display(A)
    print(pop_app(A)["App"])
    ```

    ```text title="Output"
    Pay 75
    Notes 40
    Pay
    ```

**Q7.** Write a program that accepts 6 positive integers from the user and pushes onto a stack every number that is a multiple of 7. Then it pops them all and displays them on one line. [3] *(M · 7.4–7.5 · Based on: CBSE 2026)*

??? success "Answer"

    The test: `n % 7 == 0`; `int()` first.

    ```python linenums="1"
    # read 6 numbers; push the multiples of 7; pop them all
    sevens = []                     # the stack
    for count in range(6):
        n = int(input("Number: "))  # a number, not a string
        if n % 7 == 0:              # a multiple of 7
            sevens.append(n)
    while sevens:                   # pop all, on one line
        print(sevens.pop(), end=" ")
    print()
    ```

    ```text title="Output, typing 14, 5, 49, 20, 70, 9"
    Number: 14
    Number: 5
    Number: 49
    Number: 20
    Number: 70
    Number: 9
    70 49 14
    ```

**Q8.** A dictionary `Prices` holds `{item: price}`. Write `push_mid(Prices)`, which pushes onto the stack `Mid` the items priced from 500 to 1500, both included, and `pop_mid()`, which pops and displays them, then displays "Stack Empty". [3] *(M · 7.4–7.5 · Based on: CBSE 2024 (supplementary))*

??? success "Answer"

    The test: the two boundary items, 500 and 1500, are in.

    ```python linenums="1"
    Mid = []                                 # the stack

    def push_mid(Prices):                    # {item: price}
        for item in Prices:
            if 500 <= Prices[item] <= 1500:  # both ends included
                Mid.append(item)

    def pop_mid():
        while Mid:
            print(Mid.pop())
        print("Stack Empty")

    push_mid({"Cap": 399, "Belt": 500, "Kurta": 1299, "Jeans": 1500,
              "Jacket": 2499})
    pop_mid()
    ```

    ```text title="Output"
    Jeans
    Kurta
    Belt
    Stack Empty
    ```

**Q9.** Write `push_consonants(text, St)`, which pushes onto the stack `St` every letter of `text` that is not a vowel, and returns how many were pushed. Spaces and digits are not letters. [3] *(M · 7.4–7.5 · Based on: CBSE 2025 and CBSE 2025 (supplementary))*

??? success "Answer"

    The test: `isalpha()` keeps out the space and the digits.

    ```python linenums="1"
    def push_consonants(text, St):         # push the consonants, count them
        count = 0
        for ch in text:
            if ch.isalpha() and ch not in "aeiouAEIOU":  # no vowel
                St.append(ch)
                count = count + 1
        return count

    St = []
    print(push_consonants("Big Sale 2026", St))
    print(St)
    ```

    ```text title="Output"
    4
    ['B', 'g', 'S', 'l']
    ```

**Q10.** Write `reverse_list(L)`, which uses a stack to return a new list with the items of `L` in the reverse order, without slicing. `L` must not change. [3] *(E · 7.4–7.5)*

??? success "Answer"

    The test: push all, then pop all.

    ```python linenums="1"
    def reverse_list(L):                # reverse with a stack, no slice
        stack = []
        for x in L:
            stack.append(x)             # push every item
        result = []
        while stack:
            result.append(stack.pop())  # pop: last first
        return result

    codes = ["K1", "K2", "K3"]
    print(reverse_list(codes))
    print(codes)                        # not changed
    ```

    ```text title="Output"
    ['K3', 'K2', 'K1']
    ['K1', 'K2', 'K3']
    ```

**Q11.** Write `transfer(Src, Dst)`, which pops every item of the stack `Src` and pushes it onto the stack `Dst`, and returns how many items it moved. [3] *(M · 7.4–7.5)*

??? success "Answer"

    The test: the top of `Src` lands first, so the order turns over.

    ```python linenums="1"
    def transfer(Src, Dst):        # move every item, count them
        moved = 0
        while len(Src) > 0:
            Dst.append(Src.pop())  # pop from one, push onto the other
            moved = moved + 1
        return moved

    A, B = [10, 20, 30], [5]
    print(transfer(A, B))
    print(A, B)
    ```

    ```text title="Output"
    3
    [] [5, 30, 20, 10]
    ```

**Q12.** Write `deepest(expression)`, which uses a stack to return the largest number of `(` open at one time, or `-1` if the parentheses do not match. [3] *(H · 7.4–7.5)*

??? success "Answer"

    The test: the height of the stack after each push.

    ```python linenums="1"
    def deepest(expression):                  # the most "(" open at once
        stack = []
        most = 0
        for ch in expression:
            if ch == "(":
                stack.append(ch)
                most = max(most, len(stack))  # the height after a push
            elif ch == ")":
                if len(stack) == 0:           # nothing to match
                    return -1
                stack.pop()
        if len(stack) > 0:                    # a "(" left open
            return -1
        return most

    print(deepest("((2+3)*(4/2))+2"))
    print(deepest("(a+(b*(c)))"))
    print(deepest("(2+3))"))
    ```

    ```text title="Output"
    2
    3
    -1
    ```

---

*Every output on this page was made by running Python 3.12.0.*
