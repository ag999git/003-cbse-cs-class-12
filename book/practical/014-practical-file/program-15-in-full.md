# Program 15 in full: the order ID

*Chapter 14 · Section 14.2 · Program 15 of Table 14.2 as one whole entry of the practical file, parts A to H, in the shape of Program 14 in the book. Every output below was made by running the program with Python 3.12. Do the entry yourself first, in the [workbook](workbook/t15-case-order-id.md); then compare.*

> **A · Program 15: a case program on an order ID.** Date: 13-08-2026
>
> **B · Aim.** The store's app gives every order an ID such as `APP-2026-DEL-0457-XL`: where the order came from, the year, the city, the order number and the size, joined by `-`. To do seven tasks on the ID with the string methods of Class XI, and to write a function, `valid()`, that says whether an ID has the right shape.
>
> **C · Input and output.** Input: an order ID. Output: its length, its parts, the city and the size, the order number and the next one, the counts of letters and digits, whether it came from the app, the ID with the size L; or a message if the ID is not valid. Then `valid()` on the three IDs of task 8.
>
> **D · Steps.** (1) Write `valid()`: split the ID at each `-`; it is valid only if there are five parts and the second and fourth are four digits. (2) Read the ID; if it is not valid, say so and do no task. (3) Tasks 1 to 4: `len()`, `split()`, two parts by index, the order number by `int()`. (4) Task 5: one loop with `isalpha()` and `isdigit()`. (5) Task 6 by `startswith()`; task 7: the first four parts and `"L"`, joined again by `"-".join()`. (6) Test `valid()` on the three IDs of task 8.

**E · Program.**

```python
# Program 15: a case program on an order ID
# An ID is five parts joined by "-": where the order came from,
# the year, the city, the order number and the size.

def valid(oid):                         # task 8: is its shape right?
    parts = oid.split("-")
    return (len(parts) == 5
            and len(parts[1]) == 4 and parts[1].isdigit()
            and len(parts[3]) == 4 and parts[3].isdigit())

order_id = input("Order ID: ").strip().upper()
if not valid(order_id):                 # test the shape before indexing
    print("Not a valid order ID:", order_id)
else:
    print("Length:", len(order_id))                  # task 1
    parts = order_id.split("-")                      # task 2
    print("Parts:", parts)
    print("City:", parts[2], "Size:", parts[4])      # task 3
    number = int(parts[3])                           # task 4: "0457"
    print("Order number:", number, "Next:", number + 1)
    letters = digits = 0                             # task 5: one loop
    for ch in order_id:
        if ch.isalpha():
            letters = letters + 1
        elif ch.isdigit():
            digits = digits + 1
    print("Letters:", letters, "Digits:", digits)
    print("From the app:", order_id.startswith("APP"))     # task 6
    print("Size L:", "-".join(parts[:4] + ["L"]))          # task 7
print("Task 8:")
for test in ["WEB-2027-BOM-0012-M", "WEB-2027-BOM-12-M", "hello"]:
    print(test, valid(test))
```

**F · Output.** Three runs. The workbook's data is one fixed ID; this entry reads the ID instead, so that it can be tested on a normal input and an unusual one, as part F asks.

Run 1, the store's own ID:

```text
Order ID: APP-2026-DEL-0457-XL
Length: 20
Parts: ['APP', '2026', 'DEL', '0457', 'XL']
City: DEL Size: XL
Order number: 457 Next: 458
Letters: 8 Digits: 8
From the app: True
Size L: APP-2026-DEL-0457-L
Task 8:
WEB-2027-BOM-0012-M True
WEB-2027-BOM-12-M False
hello False
```

Run 2, an ID typed in small letters, with a space after it:

```text
Order ID: web-2027-bom-0012-m 
Length: 19
Parts: ['WEB', '2027', 'BOM', '0012', 'M']
City: BOM Size: M
Order number: 12 Next: 13
Letters: 7 Digits: 8
From the app: False
Size L: WEB-2027-BOM-0012-L
Task 8:
WEB-2027-BOM-0012-M True
WEB-2027-BOM-12-M False
hello False
```

Run 3, an unusual input: an order number of three digits:

```text
Order ID: APP-2026-DEL-457-XL
Not a valid order ID: APP-2026-DEL-457-XL
Task 8:
WEB-2027-BOM-0012-M True
WEB-2027-BOM-12-M False
hello False
```

> **G · What I learnt.** `split()` gives strings, so the order number `"0457"` must go through `int()` before 1 can be added, and `int()` drops the zero in front. Testing the shape first with `valid()` means a wrong ID never reaches the tasks: run 3 gets a message, and an ID such as `hello`, one part only, can never stop the program with an `IndexError` at `parts[2]`. `strip()` and `upper()` make run 2's ID match.
>
> **H · Teacher's remark and sign.** ______________________

**The flowchart of task 8**, `valid()`, is on the page [The flowcharts of the 15 programs](flowcharts.md#15-program-15-task-8-is-an-order-id-valid).

**Why the program is written this way.**

- **Each task under a comment with its number.** The examiner may set one task; the comment shows where it is, and documentation is 20% of the program's marks (Table 14.5 of the book).
- **`valid()` returns, it does not print.** Its answer is used twice: to guard the tasks, and in the test of task 8.
- **One loop for two counts** (task 5), with `elif`: a character is a letter or a digit, never both, and `-` is neither.

