"""Chapter 12 online: the pages of sections 12.1 to 12.7 (29 Dec 2026; online plan O12-1, O12-2).
Every query runs in MySQL while the page is made, and the number of its rows is checked.
Run:  py -3.12 -X utf8 tools/ch12_pages.py [12.3 ...]   (from the repository folder)."""
import json
import re

from ch12_common import ROOT, box, count, fig, fold, head, item, make, ok, shown, sql, three_tables, write

TRY = '[Try a query with groups and joins](try-groups-and-joins.md)'
STORE = json.loads((ROOT / 'tools' / 'ch11_store.json').read_text(encoding='utf-8'))      # read from MySQL by ch11_select_test.py

SCHOOL = '''CREATE TABLE STUDENT (AdmNo INT PRIMARY KEY, SName VARCHAR(12), Class INT, House VARCHAR(8), Marks INT);
INSERT INTO STUDENT VALUES (1, 'Frank', 11, 'Red', 72), (2, 'Grace', 12, 'Blue', 91), (3, 'Heidi', 12, 'Red', 85),
 (4, 'Ivan', 11, 'Blue', NULL), (5, 'Judy', 12, 'Red', 64), (6, 'Oscar', 11, 'Green', 58);
CREATE TABLE SCORE (ScNo INT PRIMARY KEY, AdmNo INT, Subject VARCHAR(8), Got INT);
INSERT INTO SCORE VALUES (1, 1, 'Maths', 40), (2, 1, 'CS', 45), (3, 2, 'CS', 48), (4, 3, 'Maths', 38), (5, 5, 'CS', 30), (6, 2, 'Maths', 33);
'''
LIBRARY = '''CREATE TABLE BOOK (BookID CHAR(3) PRIMARY KEY, Title VARCHAR(15), Subject VARCHAR(10), Price INT);
INSERT INTO BOOK VALUES ('B01', 'Bright Stars', 'Science', 300), ('B02', 'Deep Sea', 'Science', 450), ('B03', 'River Tales', 'Fiction', 250),
 ('B04', 'Night Bus', 'Fiction', 320), ('B05', 'Old Forts', 'History', 500);
CREATE TABLE ISSUE (IssueNo INT PRIMARY KEY, BookID CHAR(3), Reader VARCHAR(12), Days INT);
INSERT INTO ISSUE VALUES (1, 'B01', 'Frank', 7), (2, 'B03', 'Grace', 14), (3, 'B01', 'Judy', 10), (4, 'B04', 'Frank', 21), (5, 'B02', 'Heidi', 7), (6, 'B03', 'Oscar', 5);
'''
CLINIC = '''CREATE TABLE DOCTOR (DID CHAR(2) PRIMARY KEY, DName VARCHAR(12), Field VARCHAR(10), Fee INT);
INSERT INTO DOCTOR VALUES ('D1', 'Dr Ivan', 'Skin', 600), ('D2', 'Dr Judy', 'Teeth', 500), ('D3', 'Dr Grace', 'Eyes', 700), ('D4', 'Dr Frank', 'Teeth', 450);
CREATE TABLE VISIT (VNo INT PRIMARY KEY, DID CHAR(2), Patient VARCHAR(12), VDate DATE);
INSERT INTO VISIT VALUES (1, 'D2', 'Alice', '2026-12-01'), (2, 'D1', 'Bob', '2026-12-01'), (3, 'D2', 'Carol', '2026-12-03'), (4, 'D4', 'Dave', '2026-12-04'),
 (5, 'D2', 'Bob', '2026-12-07'), (6, 'D1', 'Alice', '2026-12-08');
'''


def run(srv, q, n):
    """The query and its result box, on the tables as they stand; n: the number of rows it must give."""
    kind, out = srv.go_on(q)
    ok(kind == 'output' and count(out) == n, (q, n, out))
    return sql(q) + box(out)


# ------------------------------------------------------------------ 12.1
def p1(srv):
    t = head('Online for 12.1: the five functions', '12.1', 'Fifteen questions of the store\'s owner. Each is answered by one row.')
    t += f'''## Practice: the owner's fifteen questions

For each question: choose the function, write the query, and **say the answer** from the tables. Then open ours. You can also type your query on the page {TRY}.

''' + three_tables(srv)
    groups = [('Without NULL', [
        ('"How many products do we sell?"', 'SELECT COUNT(*) FROM PRODUCT;', '"How many" means `COUNT`. Every row is one product.'),
        ('"What does our dearest product cost?"', 'SELECT MAX(Price) FROM PRODUCT;', 'Only the price is asked for, not the name.'),
        ('"What does our cheapest pair of jeans cost?"', "SELECT MIN(Price) FROM PRODUCT\nWHERE Category = 'Jeans';", '`WHERE` works first: only the two pairs of jeans reach the function.'),
        ('"I buy one piece of everything. What do I pay?"', 'SELECT SUM(Price) FROM PRODUCT;', 'All six prices are added.'),
        ('"What does a T-shirt cost on average? Heading: `Average`."', "SELECT AVG(Price) AS Average FROM PRODUCT\nWHERE Category = 'T-shirt';", '(499 + 699 + 899) ÷ 3 = 699. MySQL shows an average with four places after the point.'),
        ('"How many orders came in from 9 November on?"', "SELECT COUNT(*) FROM ORDERS\nWHERE ODate >= '2026-11-09';", 'Orders 5004, 5005 and 5006. "From … on" includes the day itself.'),
        ('"How many pieces were ordered in all?"', 'SELECT SUM(Qty) FROM ORDERS;', '**Careful:** `COUNT(*)` gives 6, the number of orders. The pieces must be added.'),
        ('"On which day did the first order come, and on which the last?"', 'SELECT MIN(ODate), MAX(ODate) FROM ORDERS;', '`MIN` and `MAX` work on dates too: the earliest and the latest.'),
        ('"How many different products were ordered?"', 'SELECT COUNT(DISTINCT PCode) FROM ORDERS;', 'Six orders, but P201 was ordered twice.'),
        ('"How many pieces of P201 did we sell, and in how many orders?"', "SELECT SUM(Qty), COUNT(*) FROM ORDERS\nWHERE PCode = 'P201';", 'Two functions in one query: 2 + 1 pieces, in 2 orders.')]),
        ('With a NULL in the column', [
        ('"How many customers gave us an e-mail address?"', 'SELECT COUNT(Email) FROM CUSTOMER;', '`COUNT(Email)` passes over the NULLs of Bob and the second Alice.'),
        ('"And how many did not?"', 'SELECT COUNT(*) FROM CUSTOMER\nWHERE Email IS NULL;', 'Here the rows are counted, so `COUNT(*)`. **Careful:** `COUNT(Email)` with this condition gives 0, because every address that is left is NULL.'),
        ('"How many orders came from customers with an account?"', 'SELECT COUNT(CustID) FROM ORDERS;', 'The guest\'s order 5004 has NULL in `CustID`.'),
        ('"How many different customers have ordered something?"', 'SELECT COUNT(DISTINCT CustID) FROM ORDERS;', 'C101, C103 and C104. NULL is not counted as a value of its own.'),
        ('"Look only at 9 November. What do `COUNT(*)` and `COUNT(CustID)` give?"', "SELECT COUNT(*), COUNT(CustID) FROM ORDERS\nWHERE ODate = '2026-11-09';", 'One order, but no customer number: the order is the guest\'s.')])]
    i = 0
    for title, items in groups:
        t += f'### {title}\n\n'
        for q, c, why in items:
            i += 1
            t += item(i, q, srv.answer(c, 1) + why)
    ok(i == 15 and len(groups[1][1]) == 5)
    t += '**Which function?** "How many" is `COUNT`; "in all" or "total" is `SUM`; "on average" is `AVG`; "most", "last" or "dearest" is `MAX`; "least", "first" or "cheapest" is `MIN`.\n'
    write('more-12-1-aggregate-functions.md', t)


# ------------------------------------------------------------------ 12.2
def p2(srv):
    t = head('Online for 12.2: one answer for each group', '12.2', 'Fifteen questions of a store, a school and a library.')
    t += fig('c12-trays-v1.png', 'Six products in three trays: each tray gives one row of the result', 'Figure 12.1 of the book, larger: one tray for each category, one row for each tray.')
    t += '''## Practice: fifteen questions

Do two things for each question. First **find the column of `GROUP BY`** in the words: it stands after "each", "every" or "per", or before "-wise". Then write the query.

Without `ORDER BY` the rows may come in another order on your computer. That is no mistake.

### The store

''' + three_tables(srv)
    parts = [[('How many products are there in each size?', 'Size', 'SELECT Size, COUNT(*) FROM PRODUCT\nGROUP BY Size;', 3, 'Three sizes, three rows.'),
              ('What does the dearest product of every category cost?', 'Category', 'SELECT Category, MAX(Price) FROM PRODUCT\nGROUP BY Category;', 3, 'One largest price for each tray.'),
              ('How often was each product ordered?', 'PCode', 'SELECT PCode, COUNT(*) FROM ORDERS\nGROUP BY PCode;', 5, 'P205 is not shown: it is in no order, so it has no tray.'),
              ('How many pieces were ordered per day? The latest day first.', 'ODate', 'SELECT ODate, SUM(Qty) FROM ORDERS\nGROUP BY ODate\nORDER BY ODate DESC;', 5, 'Two orders came on 5 November, with one piece each.'),
              ('How many e-mail addresses do we have, city-wise?', 'City', 'SELECT City, COUNT(Email) FROM CUSTOMER\nGROUP BY City;', 4, 'Delhi has a customer but no address, so its count is 0. In Pune only Carol gave one.')],
             [('How many students are there in each class?', 'Class', 'SELECT Class, COUNT(*) FROM STUDENT\nGROUP BY Class;', 2, 'Two classes, two rows.'),
              ('What are the average marks, house-wise?', 'House', 'SELECT House, AVG(Marks) FROM STUDENT\nGROUP BY House;', 3, 'Ivan of Blue has NULL. He is passed over, so the average of Blue is 91 and not 45.5.'),
              ('What are the highest marks in each class?', 'Class', 'SELECT Class, MAX(Marks) FROM STUDENT\nGROUP BY Class;', 2, 'Only the marks. The name cannot stand beside them: it is not the same in the whole class.'),
              ('How many students of each house have marks?', 'House', 'SELECT House, COUNT(Marks) FROM STUDENT\nGROUP BY House;', 3, '`COUNT(Marks)` does not count Ivan. `COUNT(*)` would give 2 for Blue.'),
              ('Show the lowest marks per house, the lowest of all first.', 'House', 'SELECT House, MIN(Marks) FROM STUDENT\nGROUP BY House\nORDER BY MIN(Marks);', 3, '`ORDER BY` may contain the function too.')],
             [('How many books are there for each subject?', 'Subject', 'SELECT Subject, COUNT(*) FROM BOOK\nGROUP BY Subject;', 3, 'Five books, three subjects.'),
              ('What did the books of every subject cost together? Heading: `Total`.', 'Subject', 'SELECT Subject, SUM(Price) AS Total\nFROM BOOK\nGROUP BY Subject;', 3, 'The heading belongs to the function, not to the group.'),
              ('How often was each book issued?', 'BookID', 'SELECT BookID, COUNT(*) FROM ISSUE\nGROUP BY BookID;', 4, 'B05 was never issued and is not shown.'),
              ('For how many days did each reader borrow books, all issues together?', 'Reader', 'SELECT Reader, SUM(Days) FROM ISSUE\nGROUP BY Reader;', 5, 'Frank has two issues: 7 + 21 = 28 days.'),
              ('Show the average price of a book, subject-wise, the highest first.', 'Subject', 'SELECT Subject, AVG(Price) FROM BOOK\nGROUP BY Subject\nORDER BY AVG(Price) DESC;', 3, 'First the groups, then the averages, and sorting comes last.')]]
    i = 0
    srv.fresh(SCHOOL + LIBRARY)
    for k, items in enumerate(parts):
        if k:
            t += f'### The {"school" if k == 1 else "library"}\n\n' + shown(srv, ['STUDENT'] if k == 1 else ['BOOK', 'ISSUE'], '')
        for q, col, c, n, why in items:
            i += 1
            ok(f'GROUP BY {col}' in c and re.search(r'\b(each|every|per|-?wise)\b', q), q)
            t += item(i, q, f'**The group:** `{col}`.\n\n' + run(srv, c, n) + why)
    ok(i == 15)
    t += '**After `SELECT`** stood only the column of `GROUP BY` and functions, fifteen times. If MySQL gave you an error, look there first.\n'
    write('more-12-2-group-by.md', t)


# ------------------------------------------------------------------ 12.3
def p3(srv):
    t = head('Online for 12.3: choosing groups', '12.3', 'Try your own queries with groups, and then decide fifteen times: `WHERE` or `HAVING`?')
    t += f'''## Try it: GROUP BY and HAVING in your browser

{TRY} opens a page with the store's three tables and a box for your query. If MySQL would refuse your query, the page shows MySQL's error.

''' + fig('c12-order-v1.png', 'The order in which MySQL works out a query with WHERE, GROUP BY, HAVING and ORDER BY', 'Figure 12.2 of the book, larger. WHERE works before the groups are made, HAVING after it.')
    t += '''## Practice: WHERE or HAVING?

Ask one question each time: **can I test the condition on one single row?** If yes, it belongs in `WHERE`. If I need the whole group for it, it belongs in `HAVING`.

''' + three_tables(srv)
    W, H, B = '`WHERE`', '`HAVING`', 'Both'
    items = [
        ('The products that cost more than ₹1000.', W, 'SELECT PName, Price FROM PRODUCT\nWHERE Price > 1000;', 3, 'One product has one price. There are no groups at all.'),
        ('The categories whose average price is more than ₹1000.', H, 'SELECT Category, AVG(Price) FROM PRODUCT\nGROUP BY Category\nHAVING AVG(Price) > 1000;', 2, 'An average needs the whole group.'),
        ('The cities with exactly one customer.', H, 'SELECT City FROM CUSTOMER\nGROUP BY City\nHAVING COUNT(*) = 1;', 3, 'You must count first.'),
        ('How many customers live in Pune?', W, "SELECT COUNT(*) FROM CUSTOMER\nWHERE City = 'Pune';", 1, 'The city stands in every row. The function stands after `SELECT`, not in the condition.'),
        ('The codes of the products that were ordered more than once.', H, 'SELECT PCode FROM ORDERS\nGROUP BY PCode\nHAVING COUNT(*) > 1;', 1, 'One order does not know how many others there are.'),
        ('The orders of more than one piece.', W, 'SELECT OrderNo, Qty FROM ORDERS\nWHERE Qty > 1;', 3, 'The words are almost the same as in 5. But `Qty` stands in each row.'),
        ('The customers who ordered more than two pieces in all.', H, 'SELECT CustID, SUM(Qty) FROM ORDERS\nGROUP BY CustID\nHAVING SUM(Qty) > 2;', 3, '"In all" is a sum. The guest\'s order makes a group too, with NULL.'),
        ('The days with more than one order.', H, 'SELECT ODate, COUNT(*) FROM ORDERS\nGROUP BY ODate\nHAVING COUNT(*) > 1;', 1, 'Only 5 November.'),
        ('The categories whose cheapest product costs less than ₹1000.', H, 'SELECT Category, MIN(Price) FROM PRODUCT\nGROUP BY Category\nHAVING MIN(Price) < 1000;', 1, '"Cheapest" is `MIN`, a function on the group.'),
        ('For each size, the number of T-shirts.', W, "SELECT Size, COUNT(*) FROM PRODUCT\nWHERE Category = 'T-shirt'\nGROUP BY Size;", 3, 'The jeans and the jacket go out before the groups are made.'),
        ('The sizes in which there are at least two products.', H, 'SELECT Size, COUNT(*) FROM PRODUCT\nGROUP BY Size\nHAVING COUNT(*) >= 2;', 2, '"At least two" includes the two: `>=`.'),
        ('For each category, the number of products that cost more than ₹500.', W, 'SELECT Category, COUNT(*) FROM PRODUCT\nWHERE Price > 500\nGROUP BY Category;', 3, '₹500 is compared with the price of one product.'),
        ('The same, but only the categories in which at least two products are left.', B, 'SELECT Category, COUNT(*) FROM PRODUCT\nWHERE Price > 500\nGROUP BY Category\nHAVING COUNT(*) >= 2;', 2, 'First choose the rows, then the groups. The jacket is alone in its group.'),
        ('For each customer with an account, the pieces ordered from 5 November on.', W, "SELECT CustID, SUM(Qty) FROM ORDERS\nWHERE CustID IS NOT NULL\n  AND ODate >= '2026-11-05'\nGROUP BY CustID;", 3, 'Both conditions can be tested on one order.'),
        ('The first names that more than one customer has.', H, 'SELECT Name, COUNT(*) FROM CUSTOMER\nGROUP BY Name\nHAVING COUNT(*) > 1;', 1, 'There are two Alices.'),
    ]
    for i, (q, w, c, n, why) in enumerate(items, 1):
        ok(('WHERE' in c) == (w != H) and ('HAVING' in c) == (w != W), c)
        t += item(i, q, f'**{w}.** {why}\n\n' + srv.answer(c, n))
    ok(len(items) == 15)
    kind, out = srv.run('SELECT Category FROM PRODUCT\nWHERE COUNT(*) > 1\nGROUP BY Category;')
    ok(kind == 'error' and '1111' in out[0], out)
    t += '**If you mix them up,** a function in `WHERE` gives this error:\n\n' + box(out)
    write('more-12-3-having.md', t)


# ------------------------------------------------------------------ 12.4
def p4(srv):
    t = head('Online for 12.4: every pair', '12.4', 'See all the pairs of two small tables, and then count without seeing them.')
    t += '''## See it: the pairs of CUSTOMER and ORDERS

At the side stand the five customers, at the top the six orders with the `CustID` in them. **Every square is one pair,** that is one row of the cartesian product. Press *Join condition*, and watch the wrong pairs fade.

<div class="c11box" id="c12-pairs">
<noscript>This part needs JavaScript. The picture below shows six pairs.</noscript>
</div>

**Look closely**

**1.** Switch the condition on. Two customers have no pair left in their line. Who are they, and why?

''' + fold('Bob and the second Alice (C105). No order has their number, so none of their pairs fits.')
    t += '**2.** One order has no pair left in its column. Which one?\n\n' + fold('Order 5004, the guest\'s. Its `CustID` is NULL, and NULL is equal to nothing.')
    k, a = srv.run('SELECT COUNT(*) FROM CUSTOMER, ORDERS;')
    b = srv.go_on("INSERT INTO ORDERS VALUES (5007, 'C103', 'P205', 1, '2026-11-22');")
    c = [srv.go_on(q)[1] for q in ('SELECT COUNT(*) FROM CUSTOMER, ORDERS;', 'SELECT COUNT(*) FROM CUSTOMER, ORDERS WHERE CUSTOMER.CustID = ORDERS.CustID;')]
    ok('30' in a[3] and b[0] == 'output' and '35' in c[0][3] and ' 6 ' in c[1][3], (a, b, c))
    t += '**3.** Carol orders once more. How many pairs are there now, and how many of them fit? Say it first, then press the button.\n\n' + fold('5 × 7 = 35 pairs: every customer meets the new order. But only **one** more pair fits, so there are 6.')
    t += '**4.** Switch *Natural join* on. What changes in the result, and what does not?\n\n' + fold('The rows are the same five. One column has gone: `CustID` stands once, so there are 9 columns and not 10. Section 12.6 explains it.')
    t += fig('c12-pairs-v1.png', 'Every customer with every order: only two of the six pairs belong together', 'Figure 12.3 of the book, larger: the same with three customers and two orders.')
    t += '## Practice: ten questions on degree and cardinality\n\nThe degree is the number of columns, the cardinality the number of rows. No computer is needed: work with paper.\n\n'

    def product(r1, c1, r2, c2):        # made and counted in MySQL
        mk = 'DROP TABLE IF EXISTS A, B, J;\n'
        for n, r, c in (('A', r1, c1), ('B', r2, c2)):
            mk += f'CREATE TABLE {n} (' + ', '.join(f'{n}{i} INT' for i in range(c)) + ');\n' + ''.join(f'INSERT INTO {n} VALUES (' + ', '.join(str(j) for _ in range(c)) + ');\n' for j in range(r))
        kind, out = srv.go_on(mk + 'CREATE TABLE J AS SELECT * FROM A, B;')
        ok(kind == 'output', out)
        rows = int(re.search(r'\d+', srv.go_on('SELECT COUNT(*) FROM J;')[1][3])[0])
        ok(rows == r1 * r2 and count(srv.go_on('DESCRIBE J;')[1]) == c1 + c2, (r1, c1, r2, c2))
    for x in ((3, 4, 5, 2), (5, 5, 6, 5), (4, 6, 9, 3), (6, 4, 4, 5), (5, 2, 7, 2), (8, 3, 0, 4), (7, 5, 6, 5), (6, 5, 6, 6), (4, 3, 3, 4)):
        product(*x)
    items = [('A has 3 rows and 4 columns, B has 5 rows and 2 columns. Give the degree and the cardinality of their cartesian product.', 'Degree 4 + 2 = **6**, cardinality 3 × 5 = **15**.'),
             ('How many rows and columns has `SELECT * FROM CUSTOMER, PRODUCT;`?', '5 × 6 = **30** rows and 5 + 5 = **10** columns.'),
             ('A has degree 6 and cardinality 4; B has degree 3 and cardinality 9. Give the degree and the cardinality of `SELECT * FROM B, A;`', 'Degree **9**, cardinality **36**. The order of the two tables changes the order of the columns, but not their number.'),
             ('**Backwards.** The cartesian product of A and B has 24 rows. A has 6 rows. How many has B?', '24 ÷ 6 = **4** rows.'),
             ('**Backwards.** The product has degree 9. A has degree 4. What is the degree of B?', '9 − 4 = **5**. Columns are added, so here you subtract and do not divide.'),
             ('**Backwards.** The product has 35 rows, and neither table has only one row. How many rows have the two tables?', '**5 and 7.** 35 = 5 × 7 is the only way without a 1.'),
             ('A has 8 rows and B is empty. How many rows has the product?', '**None:** 8 × 0 = 0. There is nothing to pair with. MySQL shows `Empty set`.'),
             ('`PRODUCT` and `ORDERS` give 36 pairs. One new product comes in. How many pairs are there now?', '7 × 6 = **42**. The new product is paired with all six orders.'),
             ('`ORDERS` gets one more column with `ALTER TABLE`. What happens to the degree and the cardinality of `SELECT * FROM PRODUCT, ORDERS;`?', 'The degree grows from 10 to **11**. The cardinality stays **36**, because no row was added.'),
             ('**Backwards.** The product has 12 rows and 7 columns. A has 4 rows and 3 columns. Describe B.', 'B has 12 ÷ 4 = **3 rows** and 7 − 3 = **4 columns**.')]
    for i, (q, a) in enumerate(items, 1):
        t += item(i, q, a)
    ok(len(items) == 10)
    t += '**Rows times, columns plus.** If you mixed them up, think of the grid above: the squares are the rows, and squares are counted by multiplying.\n'
    data = {k: STORE[k] for k in ('CUSTOMER', 'ORDERS')}
    t += f'\n<script type="application/json" id="c12-store">{json.dumps(data)}</script>\n<script src="../../../assets/javascripts/ch12-see.js"></script>\n'
    write('more-12-4-cartesian-product.md', t)


# ------------------------------------------------------------------ 12.5
def p5(srv):
    t = head('Online for 12.5: the pairs that match', '12.5', 'Fifteen joins: twelve to write, three with an error to find.')
    t += f'''## Practice: fifteen joins

First **name the common column**: it stands in both tables. Then write the query. Our answers use the comma and `WHERE`; `JOIN … ON` is just as right. To see the pairs themselves, go to the [grid of section 12.4](more-12-4-cartesian-product.md).

### The store

''' + three_tables(srv)
    parts = [[('Every order with the name of its product and the number of pieces: `OrderNo`, `PName`, `Qty`.', 'PCode', 'SELECT OrderNo, PName, Qty\nFROM PRODUCT, ORDERS\nWHERE PRODUCT.PCode = ORDERS.PCode;', 6, 'Every order has a product, so all six are there.'),
              ('The names of the customers and the dates of their orders.', 'CustID', 'SELECT Name, ODate\nFROM CUSTOMER, ORDERS\nWHERE CUSTOMER.CustID = ORDERS.CustID;', 5, 'The guest\'s order has no customer and is missing.'),
              ('The orders that went to Pune: order number and name.', 'CustID', "SELECT OrderNo, Name\nFROM CUSTOMER C, ORDERS O\nWHERE C.CustID = O.CustID\n  AND City = 'Pune';", 2, 'The join condition and the city are joined by `AND`. The second Alice of Pune has not ordered.'),
              ('The names of the products that were ordered after 8 November 2026.', 'PCode', "SELECT PName\nFROM PRODUCT P, ORDERS O\nWHERE P.PCode = O.PCode\n  AND ODate > '2026-11-08';", 3, 'The name is in one table, the date in the other.'),
              ('The customer number, the name and the quantity of every order of 2 or more pieces.', 'CustID', 'SELECT C.CustID, Name, Qty\nFROM CUSTOMER C, ORDERS O\nWHERE C.CustID = O.CustID\n  AND Qty >= 2;', 2, '`CustID` needs its table, `Name` and `Qty` do not.')],
             [('Every title with its reader.', 'BookID', 'SELECT Title, Reader\nFROM BOOK, ISSUE\nWHERE BOOK.BookID = ISSUE.BookID;', 6, 'Old Forts was never issued, so it is not there.'),
              ('Who borrowed a book on science?', 'BookID', "SELECT Reader\nFROM BOOK B, ISSUE I\nWHERE B.BookID = I.BookID\n  AND Subject = 'Science';", 3, 'The subject is in `BOOK`, the reader in `ISSUE`.'),
              ('The titles that were issued for more than 10 days.', 'BookID', 'SELECT Title, Days\nFROM BOOK B, ISSUE I\nWHERE B.BookID = I.BookID\n  AND Days > 10;', 2, 'Judy\'s 10 days are not more than 10.'),
              ('Reader, title and price of every issued book that costs ₹300 or more, the dearest first.', 'BookID', 'SELECT Reader, Title, Price\nFROM BOOK B, ISSUE I\nWHERE B.BookID = I.BookID\n  AND Price >= 300\nORDER BY Price DESC;', 4, '`ORDER BY` stands last, as always.')],
             [('Each student\'s name with the subject and what the student got in it.', 'AdmNo', 'SELECT SName, Subject, Got\nFROM STUDENT, SCORE\nWHERE STUDENT.AdmNo = SCORE.AdmNo;', 6, 'Frank and Grace stand twice: they have two scores each.'),
              ('The names of the students who got more than 40 in CS.', 'AdmNo', "SELECT SName, Got\nFROM STUDENT S, SCORE R\nWHERE S.AdmNo = R.AdmNo\n  AND Subject = 'CS' AND Got > 40;", 2, 'Three conditions, all joined by `AND`. The letter of an alias is your choice.'),
              ('Admission number, name and score in Maths of the students of class 12.', 'AdmNo', "SELECT S.AdmNo, SName, Got\nFROM STUDENT S, SCORE R\nWHERE S.AdmNo = R.AdmNo\n  AND Subject = 'Maths' AND Class = 12;", 2, '`AdmNo` alone would be ambiguous.')]]
    i = 0
    srv.fresh(SCHOOL + LIBRARY)
    for k, items in enumerate(parts):
        if k:
            t += f'### The {"library" if k == 1 else "school"}\n\n' + shown(srv, ['BOOK', 'ISSUE'] if k == 1 else ['STUDENT', 'SCORE'], '')
        for q, col, c, n, why in items:
            i += 1
            ok(re.search(rf'\.{col} = \w+\.{col}\b', c), c)
            t += item(i, q, f'**The common column:** `{col}`.\n\n' + run(srv, c, n) + why)
    ok(i == 12)
    t += '### Find the error\n\nThe three queries work on the store. What goes wrong, and how is it put right?\n\n'
    bad = [('Each order with the name of its customer.', 'SELECT OrderNo, Name\nFROM CUSTOMER, ORDERS;', 30, 'There is **no join condition**. MySQL gives no error, but 30 rows: every customer beside every order.', 'SELECT OrderNo, Name\nFROM CUSTOMER, ORDERS\nWHERE CUSTOMER.CustID = ORDERS.CustID;', 5),
           ('Number and name of the customers who ordered.', 'SELECT CustID, Name\nFROM CUSTOMER, ORDERS\nWHERE CUSTOMER.CustID = ORDERS.CustID;', '1052', '`CustID` after `SELECT` stands **without its table**. It is in both, and MySQL does not choose.', 'SELECT CUSTOMER.CustID, Name\nFROM CUSTOMER, ORDERS\nWHERE CUSTOMER.CustID = ORDERS.CustID;', 5),
           ('The products that were ordered on 5 November 2026.', "SELECT PName\nFROM PRODUCT P, ORDERS O\nWHERE PRODUCT.PCode = O.PCode\n  AND ODate = '2026-11-05';", '1054', 'The table has the short name `P`. In this query the **long name no longer works**.', "SELECT PName\nFROM PRODUCT P, ORDERS O\nWHERE P.PCode = O.PCode\n  AND ODate = '2026-11-05';", 2)]
    for q, wrong, what, why, right, n in bad:
        i += 1
        kind, out = srv.go_on(wrong)
        ok((kind == 'output' and count(out) == what) if isinstance(what, int) else (kind == 'error' and what in out[0]), out)
        t += item(i, f'*Meant:* {q}\n\n' + sql(wrong).rstrip('\n'), why + '\n\n' + (box(out[:7] + ['...', out[-1]]) if kind == 'output' else box(out)) + '**Right:**\n\n' + run(srv, right, n))
    ok(i == 15)
    write('more-12-5-equi-join.md', t)


# ------------------------------------------------------------------ 12.6
def p6(srv):
    t = head('Online for 12.6: the natural join', '12.6', 'Twelve pairs of tables. Does a natural join find the right pairs?')
    t += fig('c12-joins-v1.png', 'The matching pairs as an equi-join and as a natural join', 'Figure 12.4 of the book, larger: the same rows, but the natural join shows CustID once.')
    t += '''## Practice: twelve pairs of tables

Only the names of the columns are given. The first column of each table is its primary key, if nothing else is said. Answer two questions:

1. Does `NATURAL JOIN` put the right rows together?
2. How many columns has the result of `SELECT *`?

'''
    pairs = [('HOTEL(HotelID, HName, City)', 'ROOM(RoomNo, HotelID, Rent)', 1, 'The common column is `HotelID`.'),
             ('AUTHOR(AuthorID, AName)', 'NOVEL(NovelNo, NTitle, WrittenBy)', 0, 'The author\'s number has **two names**: `AuthorID` and `WrittenBy`. Use an equi-join: `WHERE AuthorID = WrittenBy`.'),
             ('TEAM(TeamID, TName, Coach)', 'PLAYER(PlayerNo, PName, TeamID, Goals)', 1, 'The common column is `TeamID`.'),
             ('FLIGHT(FlightNo, Start, Goal)', 'TICKET(TicketNo, FlightNo, Passenger, Fare)', 1, 'The common column is `FlightNo`.'),
             ('PLANT(PlantID, PName)', 'TOOL(ToolNo, TName, Price)', 0, 'There is **no common column** at all. The two tables have nothing to do with each other.'),
             ('EXAM(RollNo, Subject, Marks), key: RollNo and Subject together', 'SEAT(RollNo, Subject, Room), key: RollNo and Subject together', 2, '**Two** columns are common, and both must be equal. That is right here: the seat of one student in one subject. Both columns are shown once.'),
             ('CAR(RegNo, Model, OwnerID)', 'OWNER(OwnerID, OName, Phone)', 1, 'The common column is `OwnerID`. It need not be the first column.'),
             ('DEPT(DeptNo, DName)', 'WORKER(WorkerNo, WName, Dept, Pay)', 0, '`DeptNo` and `Dept` mean the same, but the **names differ**. MySQL compares names, not meanings.'),
             ('SONG(SongID, STitle, Singer)', 'PLAYLIST(EntryNo, SongID)', 1, 'The common column is `SongID`.'),
             ('SCHOOL(Code, SName)', 'PUPIL(AdmNo, PName, SchoolCode)', 0, 'The school\'s code is called `Code` in one table and `SchoolCode` in the other: **two names**. Use an equi-join: `WHERE Code = SchoolCode`.'),
             ('PATIENT(PID, PName, Age, City)', 'TEST(TestNo, PID, Kind, Result, TDate)', 1, 'The common column is `PID`.'),
             ('PRODUCT(PCode, PName, Category, Size, Price)', 'ORDERS(OrderNo, CustID, PCode, Qty, ODate)', 1, 'The store\'s own tables, with `PCode` in common.')]
    for i, (a, b, common, why) in enumerate(pairs, 1):
        ta, tb = [(m[1], [c.strip() for c in m[2].split(',')]) for m in (re.match(r'(\w+)\((.*?)\)', x) for x in (a, b))]
        both = [c for c in ta[1] if c in tb[1]]
        ok(len(both) == common, (a, b))
        mk = 'DROP DATABASE IF EXISTS pairs;\nCREATE DATABASE pairs;\nUSE pairs;\n' + ''.join(f'CREATE TABLE {n} (' + ', '.join(f'{c} INT' for c in cs) + ');\n' for n, cs in (ta, tb))
        kind, out = srv.go_on(mk + f'CREATE TABLE J AS SELECT * FROM {ta[0]} NATURAL JOIN {tb[0]};')
        ok(kind == 'output', out)
        n = count(srv.go_on('DESCRIBE pairs.J;')[1])
        ok(n == len(ta[1]) + len(tb[1]) - common, (a, n))
        x, y = len(ta[1]), len(tb[1])
        ans = f'**Yes.** {why}\n\n**Columns:** {x} + {y} − {common} = **{n}**.' if common else f'**No.** {why}\n\n**Columns:** {x} + {y} = **{n}**, because MySQL gives the cartesian product, without any error.'

        def show(s):
            m = re.match(r'(\w+\(.*?\))(.*)', s)
            return f'`{m[1]}`' + m[2]
        t += item(i, show(a) + ' and ' + show(b), ans)
    srv.go_on('DROP DATABASE pairs;')
    ok(len(pairs) == 12 and sum(p[2] == 0 for p in pairs) == 4)
    a, b = 'SELECT * FROM CUSTOMER NATURAL JOIN PRODUCT;', 'SELECT COUNT(*) FROM CUSTOMER NATURAL JOIN PRODUCT;'
    ok(count(srv.run(a)[1]) == 30)
    t += '## The trap once more\n\n`CUSTOMER` and `PRODUCT` have no column in common. Look at the number of rows:\n\n' + srv.answer(b, 1)
    t += '5 × 6 = 30: every customer beside every product. **No error warns you.** So find the common column before you write `NATURAL JOIN`.\n'
    write('more-12-6-natural-join.md', t)


# ------------------------------------------------------------------ 12.7
def p7(srv):
    t = head('Online for 12.7: queries on two tables', '12.7', 'Five pairs of tables with four tasks each, as in the 4-mark question.')
    t += f'''## Try it: a query on two tables in your browser

{TRY} opens a page with the store's three tables and a box for your query. Pairs 1 and 2 below can be done there.

## Practice: five pairs of tables

Give yourself **eight minutes** for each pair, as in the examination: four tasks, one mark each. Before every task ask: which tables, which common column, which rows? **Not every task needs both tables.**

Where we write a natural join, the comma with `WHERE`, or `JOIN … ON`, is just as right, and the other way round.

''' + three_tables(srv)
    sets = [('The store: `CUSTOMER` and `ORDERS`', '', [], [
                ('The names of the customers who ordered product P201.', "SELECT Name FROM CUSTOMER C, ORDERS O\nWHERE C.CustID = O.CustID\n  AND PCode = 'P201';", 2, 'Two tables: the name and the product code.'),
                ('The number of orders on each day.', 'SELECT ODate, COUNT(*) FROM ORDERS\nGROUP BY ODate;', 5, 'Only `ORDERS`. A join would lose the guest\'s order.'),
                ('Name, city and quantity of all orders before 10 November 2026.', "SELECT Name, City, Qty\nFROM CUSTOMER NATURAL JOIN ORDERS\nWHERE ODate < '2026-11-10';", 3, 'After a natural join `WHERE` is free for the date.'),
                ('For each city, the number of pieces that were ordered from there.', 'SELECT City, SUM(Qty)\nFROM CUSTOMER NATURAL JOIN ORDERS\nGROUP BY City;', 3, 'First the join, then the groups. Nobody from Delhi has ordered.')]),
            ('The store: `PRODUCT` and `ORDERS`', '', [], [
                ('Order number, product and date of all orders, the latest first.', 'SELECT OrderNo, PName, ODate\nFROM PRODUCT NATURAL JOIN ORDERS\nORDER BY ODate DESC;', 6, 'Two tables, and all the pairs that fit.'),
                ('The average price of the products in each category.', 'SELECT Category, AVG(Price) FROM PRODUCT\nGROUP BY Category;', 3, 'Only `PRODUCT`. With a join, products that were ordered twice would count twice.'),
                ('What each order of the Plain T-shirt cost. Heading: `Amount`.', "SELECT OrderNo, Price * Qty AS Amount\nFROM PRODUCT P, ORDERS O\nWHERE P.PCode = O.PCode\n  AND PName = 'Plain T-shirt';", 2, 'The price comes from one table, the quantity from the other.'),
                ('The categories of which more than two pieces were ordered, with the number of pieces.', 'SELECT Category, SUM(Qty)\nFROM PRODUCT NATURAL JOIN ORDERS\nGROUP BY Category\nHAVING SUM(Qty) > 2;', 1, 'A condition on the group: `HAVING`.')]),
            ('A library: `BOOK` and `ISSUE`', LIBRARY, ['BOOK', 'ISSUE'], [
                ('The titles that Frank borrowed.', "SELECT Title FROM BOOK B, ISSUE I\nWHERE B.BookID = I.BookID\n  AND Reader = 'Frank';", 2, 'Two tables: the title and the reader.'),
                ('Raise the price of all books on history by ₹50.', "UPDATE BOOK SET Price = Price + 50\nWHERE Subject = 'History';", 1, 'An older command, on one table. Such a task often stands among the four.'),
                ('For each subject, how often its books were issued.', 'SELECT Subject, COUNT(*)\nFROM BOOK NATURAL JOIN ISSUE\nGROUP BY Subject;', 2, 'History is missing: its only book was never issued.'),
                ('Reader and title of all issues of 10 days or more, sorted by the reader.', 'SELECT Reader, Title\nFROM BOOK NATURAL JOIN ISSUE\nWHERE Days >= 10\nORDER BY Reader;', 3, 'You may use `Days` in the condition without showing it.')]),
            ('A school: `STUDENT` and `SCORE`', SCHOOL, ['STUDENT', 'SCORE'], [
                ('Name and score of all students in CS, the best first.', "SELECT SName, Got\nFROM STUDENT NATURAL JOIN SCORE\nWHERE Subject = 'CS'\nORDER BY Got DESC;", 3, 'The common column is `AdmNo`.'),
                ('The number of students in each house.', 'SELECT House, COUNT(*) FROM STUDENT\nGROUP BY House;', 3, 'Only `STUDENT`. In the join, students with two scores would count twice, and those without a score not at all.'),
                ('The average score in each subject.', 'SELECT Subject, AVG(Got) FROM SCORE\nGROUP BY Subject;', 2, 'Only `SCORE`: the subject and the score stand together.'),
                ('For each student with a score, the name and the total of the scores. The numbers `AdmNo` shall be shown too.', 'SELECT STUDENT.AdmNo, SName, SUM(Got)\nFROM STUDENT, SCORE\nWHERE STUDENT.AdmNo = SCORE.AdmNo\nGROUP BY STUDENT.AdmNo, SName;', 4, 'Group by both columns that you show. Two students could have the same name, but never the same number.')]),
            ('A clinic: `DOCTOR` and `VISIT`', CLINIC, ['DOCTOR', 'VISIT'], [
                ('The patients of Dr Judy, with the dates of their visits.', "SELECT Patient, VDate\nFROM DOCTOR D, VISIT V\nWHERE D.DID = V.DID\n  AND DName = 'Dr Judy';", 3, 'The common column is `DID`.'),
                ('The highest and the lowest fee.', 'SELECT MAX(Fee), MIN(Fee) FROM DOCTOR;', 1, 'Only `DOCTOR`, and no groups.'),
                ('For each doctor with a visit, the name and the money taken: the fee times the number of visits. Heading: `Taken`.', 'SELECT DName, SUM(Fee) AS Taken\nFROM DOCTOR NATURAL JOIN VISIT\nGROUP BY DName;', 3, 'In the join the fee stands beside each visit, so its sum is the money taken.'),
                ('Show the cartesian product of the two tables. How many rows and columns has it?', 'SELECT * FROM DOCTOR, VISIT;', 24, '4 × 6 = 24 rows and 4 + 4 = 8 columns.')])]
    for i, (title, make_it, names, tasks) in enumerate(sets, 1):
        srv.fresh(make_it) if make_it else srv.fresh()
        t += f'### Pair {i}\n\n' + (shown(srv, names, '') if names else '')
        ok(len(tasks) == 4)
        ask, ans = '', ''
        for k, (q, c, n, why) in zip('abcd', tasks):
            ask += f'({k}) {q}\n\n'
            kind, out = srv.go_on(c)
            ok(kind == 'output' and count(out) == n, (c, n, out))
            ans += f'**({k})** {why}\n\n' + sql(c) + box(out[:6] + ['...', out[-1]] if n > 10 else out)
        t += f'**{i}.** {title}\n\n' + ask + fold(ans, 'Answer')
    ok(len(sets) == 5)
    t += '**Count your marks.** 16 or more of 20: you are ready. Fewer: which of the three questions did you forget to ask?\n'
    write('more-12-7-two-tables.md', t)


if __name__ == '__main__':
    make({'12.1': p1, '12.2': p2, '12.3': p3, '12.4': p4, '12.5': p5, '12.6': p6, '12.7': p7})
