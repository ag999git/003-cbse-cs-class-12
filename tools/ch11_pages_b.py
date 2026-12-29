"""Chapter 11 online: the pages of sections 11.6 to 11.11 (29 Dec 2026).
Run:  py -3.12 -X utf8 tools/ch11_pages_b.py [11.7 ...]   (from the repository folder)."""
import json
import re

from ch11_common import ROOT, box, count, fig, fold, head, item, make, ok, sql, three_tables, write

STORE_ROWS = json.loads((ROOT / 'tools' / 'ch11_store.json').read_text(encoding='utf-8'))      # read from MySQL by ch11_select_test.py
STORE_COLS = {'CUSTOMER': ['CustID', 'Name', 'Phone', 'Email', 'City'], 'PRODUCT': ['PCode', 'PName', 'Category', 'Size', 'Price']}
TRY = '[Try a SELECT query](try-a-select-query.md)'


# ------------------------------------------------------------------ 11.6
def p6(srv):
    t = head('Online for 11.6: asking for data', '11.6', 'Fifteen questions of a store manager. Each is answered by one query.')
    t += f'''## Try it: a SELECT query in your browser

{TRY} opens a page with the store's three tables and a box for your query. There is nothing to install. Keep it open in a second tab while you work through the fifteen questions.

## Practice: the manager's fifteen questions

Write the query first. Then compare it with the answer: the columns, their order and the heading.

''' + three_tables(srv)
    items = [
        ('"Give me the names and the cities of all our customers."', 'SELECT Name, City FROM CUSTOMER;', 5, 'Two columns, with a comma between them.'),
        ('"Show me everything about the orders."', 'SELECT * FROM ORDERS;', 6, 'The star stands for all the columns.'),
        ('"I want a list of the products: first the category, then the name, then the size."', 'SELECT Category, PName, Size FROM PRODUCT;', 6, 'The columns come in the order in which you write them, not in the order of the table.'),
        ('"A telephone list: name and phone number. The second heading shall be `Contact`."', 'SELECT Name, Phone AS Contact FROM CUSTOMER;', 5, '`AS` gives the heading. The column in the table is still called `Phone`.'),
        ('"What would every product cost if it were ₹100 dearer? Heading: `New`."', 'SELECT PName, Price + 100 AS New FROM PRODUCT;', 6, 'The prices in the table do not change.'),
        ('"And what is half of every price? Heading: `Half`."', 'SELECT PName, Price / 2 AS Half FROM PRODUCT;', 6, 'After `/`, MySQL shows four places after the decimal point.'),
        ('"What do three pieces of each product cost? Heading: `Three`."', 'SELECT PName, Price * 3 AS Three FROM PRODUCT;', 6, 'The sign for "times" is `*`, as in Python.'),
        ('"Show me name, price, and how many rupees a discount of 10% would be. Heading: `Discount`."', 'SELECT PName, Price, Price * 10 / 100 AS Discount\nFROM PRODUCT;', 6, '10% of a price is the price times 10, divided by 100. In SQL the sign `%` means the remainder, not "per cent".'),
        ('"Now name and price after the discount of 10%. The heading shall be two words: `Sale Price`."', "SELECT PName, Price - Price * 10 / 100 AS 'Sale Price'\nFROM PRODUCT;", 6, 'The heading has a space, so it stands in quotes.'),
        ('"Which sizes do we have? Each only once, please."', 'SELECT DISTINCT Size FROM PRODUCT;', 3, 'Six products, but only three different sizes.'),
        ('"Which products were ordered at all? The codes are enough, each once."', 'SELECT DISTINCT PCode FROM ORDERS;', 5, 'P201 was ordered twice and is shown once. P205 is not there: nobody ordered it.'),
        ('"On which days did orders come in?"', 'SELECT DISTINCT ODate FROM ORDERS;', 5, 'Two orders came on 5 November.'),
        ('"Which categories do we have in which sizes?"', 'SELECT DISTINCT Category, Size FROM PRODUCT;', 6, '`DISTINCT` looks at both columns together. Every pair is different here, so all six rows are shown.'),
        ('"How many different first names do our customers have? Show me the names."', 'SELECT DISTINCT Name FROM CUSTOMER;', 4, 'Four rows for five customers. **Careful:** the two Alices are two people. `DISTINCT` hides equal values, it does not find equal persons.'),
        ('"We pack two pieces into a box. How many pieces of each order are left over? Show the order number, the quantity and the rest, with the heading `Loose`."', 'SELECT OrderNo, Qty, Qty % 2 AS Loose FROM ORDERS;', 6, '`%` is the remainder after a division.'),
    ]
    for i, (q, c, n, why) in enumerate(items, 1):
        t += item(i, q, srv.answer(c, n) + why)
    ok(len(items) == 15)
    t += '**The order of the rows.** Without `ORDER BY` MySQL promises no order. If your rows are the same but stand in another order, your query is right.\n'
    write('more-11-6-select.md', t)


# ------------------------------------------------------------------ 11.7
def p7(srv):
    t = head('Online for 11.7: choosing rows', '11.7', 'Twenty conditions, from one comparison to three with brackets.')
    t += fig('c11-select-v1.png', 'SELECT chooses the columns and WHERE chooses the rows', 'Figure 11.5 of the book, larger: the result is where the chosen columns and the chosen rows meet.')
    t += f'''## Practice: twenty conditions

For each query, **write down the rows you expect**. Take the table, go through it row by row, and tick the rows for which the condition is true. Only then open the answer. You can also type the queries on the page {TRY}.

''' + three_tables(srv)
    PR, CU, OR = 'SELECT PName FROM PRODUCT\nWHERE ', 'SELECT CustID, Name, City FROM CUSTOMER\nWHERE ', 'SELECT OrderNo FROM ORDERS\nWHERE '
    groups = [
        ('One comparison', [
            (PR + 'Price < 900;', 3, '899 is less than 900.'),
            (PR + 'Price <= 499;', 1, '`<=` includes the 499 itself. With `<` the result would be empty.'),
            (PR + "Category = 'Jeans';", 2, 'The whole value must be equal.'),
            (PR + "Size <> 'L';", 3, 'Everything but L. `XL` is a different value, so the Polo T-shirt stays.'),
            (CU + "City = 'pune';", 2, 'MySQL does not look at capitals when it compares text.'),
            (OR + 'Qty > 1;', 3, 'Orders with 2, 3 and 2 pieces.'),
            (OR + "ODate >= '2026-11-09';", 3, 'A later date is greater, and `>=` includes 9 November.'),
            (CU + "Name <> 'Alice';", 3, 'Both Alices are left out.')]),
        ('Two conditions', [
            (PR + "Size = 'L' AND Price < 2000;", 2, 'The Rain Jacket has size L but costs ₹2499.'),
            (PR + "Size = 'M' OR Price > 2000;", 3, 'Two products of size M, and the jacket because of its price.'),
            (PR + "NOT Size = 'L';", 3, 'The same rows as with `Size <> \'L\'`.'),
            (PR + 'Price > 500 AND Price < 1500;', 3, 'Both ends of a range: 699, 899 and 1499.'),
            (PR + "Category = 'Jeans' AND Category = 'Jacket';", 0, 'No product is both at once. The result is empty, and there is no error message.'),
            (PR + "Category = 'Jeans' OR Category = 'Jacket';", 3, 'This is what "the jeans and the jackets" means.'),
            (OR + "Qty = 1 AND ODate < '2026-11-10';", 2, 'Order 5005 has 1 piece too, but it came later.')]),
        ('Three conditions, and brackets', [
            (PR + "Category = 'T-shirt' OR Category = 'Jeans'\n  AND Size = 'L';", 4, 'No brackets: `AND` goes first. So these are **all** T-shirts, and the jeans of size L.'),
            (PR + "(Category = 'T-shirt' OR Category = 'Jeans')\n  AND Size = 'L';", 2, 'The same words, with brackets. Now the size must be L for both kinds.'),
            (CU + "(City = 'Pune' OR City = 'Delhi')\n  AND Name <> 'Alice';", 2, 'Three customers live in the two cities; one of them is an Alice.'),
            (PR + "NOT (Category = 'T-shirt' OR Price > 2000);", 2, 'Find the bracket first: three T-shirts and the jacket. `NOT` leaves the others.'),
            (PR + "Size = 'L'\n  AND (Category = 'T-shirt' OR Category = 'Jacket')\n  AND Price > 1000;", 1, 'All three must be true: size L, one of two kinds, and more than ₹1000.')]),
    ]
    i = 0
    for title, items in groups:
        t += f'### {title}\n\n'
        for q, n, why in items:
            i += 1
            kind, out = srv.run(q)
            ok(kind == 'output' and count(out) == n, (q, out))
            t += item(i, '\n\n' + sql(q).rstrip('\n'), box(out) + why).replace(f'**{i}.** \n\n\n', f'**{i}.** Which rows?\n\n')
    ok(i == 20)
    t += '**Where did you lose rows?** In 13 to 17 most mistakes happen. Say the condition for **one** row: "Is this product a T-shirt, or is it jeans of size L?"\n'
    write('more-11-7-where.md', t)


# ------------------------------------------------------------------ 11.8
def p8(srv):
    t = head('Online for 11.8: lists, ranges and patterns', '11.8', 'Test your own patterns, and then write fifteen conditions with `IN`, `BETWEEN` and `LIKE`.')
    t += '''## See it: which names fit the pattern?

Type a pattern, with `%` and `_`. The names that fit light up. Under each of them you see what every sign of your pattern stands for.

<div class="c11box" id="c11-like">
<noscript>This part needs JavaScript. The picture below reads five patterns.</noscript>
</div>

''' + fig('c11-like-v1.png', 'Five patterns and what each finds', 'Figure 11.6 of the book, larger.')
    t += '''**What to try**

1. `P%`, then `%P`, then `%P%`. Where must the P stand each time?
2. `_a%` in the names of the customers. Why is Alice not there?
3. `____` (four underscores), and then `_ _ _ _` with gaps. The second finds nobody: a space is a character too.
4. `Alice` without any sign. A pattern without `%` and `_` is the same as `=`.
5. `%`. It fits every text, also an empty one. It does not fit NULL.

## Practice: fifteen conditions

Write the **condition**, that is the part after `WHERE`. The answer shows the whole query and its rows.

''' + three_tables(srv)
    PR, CU, OR = 'SELECT PName, {} FROM PRODUCT\nWHERE ', 'SELECT CustID, Name, {} FROM CUSTOMER\nWHERE ', 'SELECT OrderNo, {} FROM ORDERS\nWHERE '
    groups = [
        ('Lists: IN', [
            ('The customers from Delhi or Kolkata.', CU.format('City') + "City IN ('Delhi', 'Kolkata');", 2, 'Each text has its own quotes: not `\'Delhi, Kolkata\'`.'),
            ('The products of size S, M or XL.', PR.format('Size') + "Size IN ('S', 'M', 'XL');", 3, 'No product has size S. That is no error.'),
            ('The products that are neither T-shirts nor jeans.', PR.format('Category') + "Category NOT IN ('T-shirt', 'Jeans');", 1, '"Neither … nor" is `NOT IN`.'),
            ('The orders for P201 or P203.', OR.format('PCode') + "PCode IN ('P201', 'P203');", 3, 'P201 was ordered twice.'),
            ('The orders 5001, 5004 and 5006.', OR.format('Qty') + 'OrderNo IN (5001, 5004, 5006);', 3, 'Numbers have no quotes. The question says "and", but one order has only one number: it is a list.')]),
        ('Ranges: BETWEEN', [
            ('The products that cost from ₹899 to ₹1799.', PR.format('Price') + 'Price BETWEEN 899 AND 1799;', 3, 'Both ends are included, and here both ends are found.'),
            ('The orders of the first five days of November 2026.', OR.format('ODate') + "ODate BETWEEN '2026-11-01'\n  AND '2026-11-05';", 3, 'The dates stand in quotes, the year first.'),
            ('The orders of 2 or 3 pieces.', OR.format('Qty') + 'Qty BETWEEN 2 AND 3;', 3, '`Qty IN (2, 3)` finds the same, because a quantity is a whole number.'),
            ('The products that cost less than ₹500 or more than ₹2000.', PR.format('Price') + 'Price NOT BETWEEN 500 AND 2000;', 2, '`NOT` turns the range round. The ends 500 and 2000 would **not** be found.'),
            ('The customers C102 to C104.', CU.format('City') + "CustID BETWEEN 'C102' AND 'C104';", 3, 'Text has a range too, in the order of the alphabet.')]),
        ('Patterns: LIKE', [
            ('The products whose name ends with `Jeans`.', PR.format('Price') + "PName LIKE '%Jeans';", 2, 'The known part is at the end, so `%` stands first.'),
            ('The customers whose name has exactly five letters.', CU.format('City') + "Name LIKE '_____';", 3, 'Five underscores, without gaps. In an examination add in words: "five underscores".'),
            ('The customers whose name has an `o` as the second letter.', CU.format('City') + "Name LIKE '_o%';", 1, 'One underscore holds the first place.'),
            ('The products with `in` anywhere in the name.', PR.format('Price') + "PName LIKE '%in%';", 3, 'Pla**in**, Pr**in**ted, Ra**in**: `%` on both sides.'),
            ('The customers from a city that begins with K and ends with a.', CU.format('City') + "City LIKE 'K%a';", 1, 'Kolkata. Kochi begins with K, but it ends with i.')]),
    ]
    i = 0
    for title, items in groups:
        t += f'### {title}\n\n'
        ok(len(items) == 5)
        for q, c, n, why in items:
            i += 1
            t += item(i, q, srv.answer(c, n) + why)
    ok(i == 15)
    for pat, names in (("'_ _ _ _'", 0), ("'____'", 1), ("'_a%'", 2), ("'Alice'", 2)):
        k, out = srv.run(f'SELECT Name FROM CUSTOMER WHERE Name LIKE {pat};')
        ok(count(out) == names, (pat, out))
    ok(count(srv.run("SELECT Name FROM CUSTOMER WHERE Email LIKE '%';")[1]) == 3)
    names = {}
    for label, tab, col in (('PRODUCT: PName', 'PRODUCT', 'PName'), ('PRODUCT: Size', 'PRODUCT', 'Size'), ('CUSTOMER: Name', 'CUSTOMER', 'Name'), ('CUSTOMER: City', 'CUSTOMER', 'City'), ('CUSTOMER: Email', 'CUSTOMER', 'Email')):
        i = STORE_COLS[tab].index(col)
        names[label] = [r[i] for r in STORE_ROWS[tab]]
    t += '\n<script type="application/json" id="c11-names">' + json.dumps(names) + '</script>\n<script src="../../../assets/javascripts/ch11-see.js"></script>\n'
    write('more-11-8-in-between-like.md', t)


# ------------------------------------------------------------------ 11.9
def p9(srv):
    t = head('Online for 11.9: NULL in a condition', '11.9', 'Ten queries on a table with several NULLs. Four of them try `=` or `<>` with NULL.')
    LOAN = '''CREATE TABLE LOAN (
  LoanNo INT PRIMARY KEY,
  Book VARCHAR(20) NOT NULL,
  Borrower VARCHAR(20),
  ReturnedOn DATE,
  Fine INT);
INSERT INTO LOAN VALUES
  (1, 'Maths Fun', 'Alice', '2026-11-10', NULL),
  (2, 'Space',     'Bob',   NULL,         NULL),
  (3, 'Space',     'Carol', '2026-11-12', 20),
  (4, 'Rivers',    'Dave',  NULL,         NULL),
  (5, 'Chess',     'Frank', '2026-11-15', 0),
  (6, 'Rivers',    NULL,    '2026-11-20', 50);'''
    srv.fresh(LOAN)
    t += '''## Practice: ten queries on a table with NULLs

A small library writes one row for each book it lends.

**LOAN**

''' + box(srv.go_on('SELECT * FROM LOAN;', rows=False)[1]) + '''What NULL means depends on the column. No `ReturnedOn`: the book is **still out**. No `Fine`: **nobody has decided yet**; that is not the same as a fine of 0. No `Borrower`: the name was not written down.

For each query say **which loan numbers** come in the result. Ask of every row: is the condition true, false, or not known? Only "true" counts.

''' + fold('Type this at the `mysql>` prompt, after `USE Store;`, if you want to try the queries in MySQL.\n\n' + sql(LOAN), 'The commands that make this table')
    items = [
        ('ReturnedOn IS NULL', [2, 4], 'The books that are still out.'),
        ('Fine IS NOT NULL', [3, 5, 6], 'The 0 of loan 5 is a value, so it counts.'),
        ('Fine = NULL', [], '`=` cannot compare anything with NULL. No error, no rows. Right: `Fine IS NULL`.'),
        ('Borrower <> NULL', [], '`<>` cannot do it either. Right: `Borrower IS NOT NULL`.'),
        ('Fine = 0', [5], 'Only the value 0. A missing fine is not 0.'),
        ("Borrower <> 'Alice'", [2, 3, 4, 5], 'Loan 6 is missing: nobody knows whether the unknown borrower was Alice.'),
        ('Fine < 30', [3, 5], 'A fine that is not known is neither less than 30 nor more.'),
        ('ReturnedOn IS NULL AND Fine = NULL', [], 'The first half is true for loans 2 and 4, but the second half is never true. With `AND` both must be.'),
        ('Fine > 10 OR Fine IS NULL', [1, 2, 3, 4, 6], 'With `OR` one is enough: loans 3 and 6 by the first half, 1, 2 and 4 by the second.'),
        ('NOT (Borrower = NULL)', [], 'The bracket is "not known" for every row, and the opposite of "not known" is still not known.'),
    ]
    for i, (c, want, why) in enumerate(items, 1):
        q = f'SELECT LoanNo FROM LOAN\nWHERE {c};'
        kind, out = srv.go_on(q)
        got = [int(m[1]) for m in (re.match(r'\|\s+(\d+) \|', l) for l in out) if m]
        ok(kind == 'output' and got == want, (c, got, want))
        t += item(i, 'Which loans?\n\n' + sql(q).rstrip('\n'), ('**Loans ' + ', '.join(map(str, want)) + '.** ' if len(want) > 1 else f'**Loan {want[0]}.** ' if want else '**None:** MySQL answers `Empty set`. ') + why)
    ok(len(items) == 10 and sum(bool(re.search(r'(=|<>) NULL', c)) for c, *_ in items) == 4)
    t += '**One rule is enough:** next to the word NULL stands `IS` or `IS NOT`, never `=` or `<>`. (In `UPDATE … SET Email = NULL` the sign `=` does not compare; it stores.)\n'
    write('more-11-9-null.md', t)


# ------------------------------------------------------------------ 11.10
def p10(srv):
    t = head('Online for 11.10: sorting the result', '11.10', 'Twelve sorting tasks, six with one column and six with two. In an output question the order of the rows carries marks.')
    t += f'''''' + fig('c11-growing-v1.png', 'One query built in three steps', 'Figure 11.7 of the book, larger: first the columns, then the rows, then the order.') + f'''## Practice: put the rows in order

Write the rows on paper **in the order** in which the query shows them, and then compare. You can also type the queries on the page {TRY}.

''' + three_tables(srv)
    one = [
        ('SELECT PName, Price FROM PRODUCT\nORDER BY Price;', 6, 'No word after `Price`: from small to large.'),
        ('SELECT PName FROM PRODUCT\nORDER BY PName DESC;', 6, 'Text from Z to A. Compare letter by letter: Pr, Po, Pl.'),
        ('SELECT Name, Phone FROM CUSTOMER\nORDER BY Phone DESC;', 5, 'The phone numbers are texts of the same length, so they sort like numbers.'),
        ("SELECT PName, Price FROM PRODUCT\nWHERE Category = 'T-shirt'\nORDER BY Price DESC;", 3, 'First `WHERE` chooses the rows, then `ORDER BY` sorts them.'),
        ('SELECT Email FROM CUSTOMER\nORDER BY Email;', 5, 'NULL comes first when the order is ascending.'),
        ('SELECT PName, Price * 2 AS Pair FROM PRODUCT\nWHERE Price > 1000\nORDER BY Pair;', 3, 'You can sort by the alias.'),
    ]
    two = [
        ('SELECT Name, City FROM CUSTOMER\nORDER BY Name, City;', 5, 'The two Alices have the same name, so the city decides: Kochi before Pune.'),
        ('SELECT City, Name FROM CUSTOMER\nORDER BY City DESC, Name;', 5, '`DESC` holds only for `City`. Inside Pune the names go from A to Z.'),
        ('SELECT Size, Price FROM PRODUCT\nORDER BY Size, Price;', 6, 'Sizes are texts: L, M, XL is the order of the alphabet, not of the sizes.'),
        ('SELECT ODate, OrderNo FROM ORDERS\nORDER BY ODate DESC, OrderNo DESC;', 6, 'On 5 November there were two orders. The second column puts 5003 before 5002.'),
        ('SELECT Qty, ODate FROM ORDERS\nORDER BY Qty DESC, ODate;', 6, 'The quantities fall: 3, 2, 2, 1, 1, 1. Inside the same quantity the dates rise.'),
        ('SELECT Category, PName FROM PRODUCT\nORDER BY Category DESC, PName;', 6, 'T-shirt, Jeans, Jacket. Je comes after Ja, so here it stands before it.'),
    ]
    i = 0
    for title, items in (('One column', one), ('Two columns', two)):
        t += f'### {title}\n\n'
        ok(len(items) == 6)
        for q, n, why in items:
            i += 1
            kind, out = srv.run(q)
            ok(kind == 'output' and count(out) == n, (q, out))
            t += item(i, 'In which order?\n\n' + sql(q).rstrip('\n'), box(out) + why)
    t += '**Two columns, in steps.** Sort by the first column only. Draw a line between the groups with different values. Then sort inside each group by the second column. A group of one row is ready.\n'
    write('more-11-10-order-by.md', t)


# ------------------------------------------------------------------ 11.11
def p11(srv):
    t = head('Online for 11.11: changing the data', '11.11', 'Twelve changes to write, and eight dangerous commands to judge.')
    t += fig('c11-left-v1.png', 'What is left after DELETE, ALTER TABLE ... DROP and DROP TABLE', 'Figure 11.8 of the book, larger: three ways to remove something, and what is left.')
    t += '''## Practice: twelve changes

First choose the command: `UPDATE`, `DELETE` or `ALTER TABLE`. Then write it. Every task begins with the tables as they are printed in the book.

''' + three_tables(srv)
    C = 'UPDATE CUSTOMER\nSET '
    P = 'UPDATE PRODUCT\nSET '
    items = [
        ('Bob has an e-mail address now: bob@example.com.', C + "Email = 'bob@example.com'\nWHERE CustID = 'C102';", 1, 'A value changes. The key finds exactly one customer; the name would do here, but there may be a second Bob tomorrow.'),
        ('The Rain Jacket becomes ₹200 cheaper.', P + "Price = Price - 200\nWHERE PName = 'Rain Jacket';", 1, 'On the right side stands the old price. It is 2299 now.'),
        ('Order 5004 was cancelled.', 'DELETE FROM ORDERS\nWHERE OrderNo = 5004;', 1, 'The whole row goes. There is no star after `DELETE`.'),
        ('The store wants to keep the colour of every product.', 'ALTER TABLE PRODUCT ADD Colour VARCHAR(10);', None, 'A new column is a change of the design. The colours themselves are written later, with `UPDATE`.'),
        ('Every product becomes ₹20 dearer.', P + 'Price = Price + 20;', 6, 'Here the missing `WHERE` is **right**: the change is meant for all.'),
        ('Order 5006 is for 3 pieces, not for 2.', 'UPDATE ORDERS\nSET Qty = 3\nWHERE OrderNo = 5006;', 1, 'One value in one row.'),
        ('The store no longer wants to keep the sizes.', 'ALTER TABLE PRODUCT DROP Size;', None, 'A column goes: `ALTER TABLE`. `DELETE` cannot remove a column.'),
        ('All orders before 5 November are to be removed.', "DELETE FROM ORDERS\nWHERE ODate < '2026-11-05';", 1, 'Only order 5001. With `<=` the two orders of 5 November would go too.'),
        ('Dave does not want his e-mail address to be stored any longer.', C + "Email = NULL\nWHERE CustID = 'C104';", 1, 'The trap: "remove" sounds like `DELETE`, but that would remove Dave himself. One value is emptied with `UPDATE`.'),
        ('Names of up to 30 letters must fit. A name must still be given.', 'ALTER TABLE CUSTOMER MODIFY Name VARCHAR(30) NOT NULL;', None, 'The type is a part of the design. `NOT NULL` must be written again.'),
        ('Slim Jeans now come in size L and cost ₹1399.', P + "Size = 'L', Price = 1399\nWHERE PCode = 'P204';", 1, 'Two columns in one command, with a comma, and `SET` only once.'),
        ('Black Jeans are no longer sold.', "DELETE FROM PRODUCT\nWHERE PCode = 'P205';", 1, 'This works, because no order points to P205. For P201 MySQL would refuse: a foreign key constraint fails.'),
    ]
    for i, (q, c, n, why) in enumerate(items, 1):
        if n is None:
            kind, out = srv.run(c)
            ok(kind == 'output', out)
            t += item(i, q, sql(c) + why)
        else:
            t += item(i, q, srv.answer(c, n) + why)
    ok(srv.run("DELETE FROM PRODUCT WHERE PCode = 'P201';")[0] == 'error')
    ok('2299' in '\n'.join(srv.run("UPDATE PRODUCT SET Price = Price - 200 WHERE PName = 'Rain Jacket'; SELECT Price FROM PRODUCT;")[1]))
    ok(len(items) == 12)
    t += '''## Practice: how many rows would it change?

Eight commands. None of them gives an error, and none does what the writer meant. Say **how many rows** each changes or removes, and write it correctly.

'''
    bad = [
        ('Remove order 5003.', 'DELETE FROM ORDERS;', 6, 'DELETE FROM ORDERS\nWHERE OrderNo = 5003;', 1, 'Without `WHERE` all the orders are gone.'),
        ('Slim Jeans now cost ₹999.', P + 'Price = 999;', 6, P + "Price = 999\nWHERE PCode = 'P204';", 1, 'Every product costs ₹999 now, the jacket too.'),
        ('Alice from Kochi has moved to Mumbai.', C + "City = 'Mumbai'\nWHERE Name = 'Alice';", 2, C + "City = 'Mumbai'\nWHERE CustID = 'C101';", 1, 'There are two Alices. A name does not find one person; the primary key does.'),
        ('Remove order 5001 of customer C101.', "DELETE FROM ORDERS\nWHERE CustID = 'C101';", 2, 'DELETE FROM ORDERS\nWHERE OrderNo = 5001;', 1, 'Order 5003 of the same customer has gone as well.'),
        ("Write 'none' where the e-mail address is missing.", C + "Email = 'none'\nWHERE Email = NULL;", 0, C + "Email = 'none'\nWHERE Email IS NULL;", 2, 'Too few rows are a mistake as well. `= NULL` is never true.'),
        ('T-shirts of size L become ₹100 cheaper.', P + "Price = Price - 100\nWHERE Size = 'L' OR Category = 'T-shirt';", 5, P + "Price = Price - 100\nWHERE Size = 'L' AND Category = 'T-shirt';", 1, 'Both must be true: `AND`. With `OR` the jacket and the Black Jeans become cheaper too.'),
        ('Remove the orders of more than 2 pieces.', 'DELETE FROM ORDERS\nWHERE Qty >= 2;', 3, 'DELETE FROM ORDERS\nWHERE Qty > 2;', 1, '"More than 2" does not include the 2.'),
        ('Order 5002 of 5 November is for 2 pieces.', "UPDATE ORDERS\nSET Qty = 2\nWHERE ODate = '2026-11-05';", 2, 'UPDATE ORDERS\nSET Qty = 2\nWHERE OrderNo = 5002;', 1, 'Two orders came on that day.'),
    ]
    for i, (task, wrong, n, right, m, why) in enumerate(bad, 1):
        k, out = srv.run(wrong)
        ok(k == 'output' and count(out) == n, (wrong, out))
        k, out2 = srv.run(right)
        ok(k == 'output' and count(out2) == m, (right, out2))
        said = '1 row' if n == 1 else f'{n} rows' if n else 'No row'
        t += item(i, f'*Meant:* {task}\n\n' + sql(wrong).rstrip('\n'), f'**{said}.** {why}\n\n' + box(out) + f'**Right** ({m} row{"s" if m > 1 else ""}):\n\n' + sql(right).rstrip('\n'))
    ok(len(bad) == 8)
    t += '''## Before you change a table that matters

1. Write the condition into a `SELECT` first: `SELECT * FROM ORDERS WHERE OrderNo = 5003;`
2. Look at the rows. Are they exactly those that should change?
3. Now write `UPDATE` or `DELETE` with the **same** condition.
4. Read the answer: how many rows? Is it the number you saw?

**Do programs warn you?** Older versions of MySQL Workbench (8.0) refuse an `UPDATE` or `DELETE` without a key in its condition; this is called *safe updates*. The new MySQL Workbench and the `mysql>` prompt do not: we tried both, and the command runs at once. So the four steps are your only protection.

**Something went wrong while practising?** Load the store again: `source C:/sql/store.sql` ([how](../../get-started/mysql-first-ten-minutes.md#load-store)).
'''
    write('more-11-11-update-and-delete.md', t)


if __name__ == '__main__':
    make({'11.6': p6, '11.7': p7, '11.8': p8, '11.9': p9, '11.10': p10, '11.11': p11})
