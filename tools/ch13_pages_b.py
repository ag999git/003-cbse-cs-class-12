"""Chapter 13 online: the pages of sections 13.4, 13.5 and 13.6 (30 Dec 2026; online plan O13-1, O13-5).
Every program is run while the page is made: the complete ones, and those with a line missing.
Run:  py -3.12 -X utf8 tools/ch13_pages_b.py [13.4 ...]   (from the repository folder)."""
import json

from ch11_common import three_tables
from ch13_common import D, P, box, code, download, fig, fold, head, item, make, ok, program, quick, run, write

CON = '''con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")'''
START = f'import mysql.connector\n{CON}\ncur = con.cursor()\n'


def scripts(srv):
    rows = [[r[0], r[1], r[4]] for r in P.tables()['store', 'product']]
    ok(len(rows) == 6)
    return f'\n<script type="application/json" id="c13-products">{json.dumps(rows)}</script>\n<script src="../../../assets/javascripts/ch13-see.js"></script>\n'


# ------------------------------------------------------------------ 13.4
def p4(srv):
    t = head('Online for 13.4: changing data', '13.4', 'See when a change becomes visible to others, try it with your own MySQL, and find the missing line in ten programs.')
    srv.fresh()
    data = scripts(srv)
    t += '''## See it: two windows on one table {#see-it}

There are two windows. In one runs your Python program. In the second, somebody at the `mysql>` prompt looks at the same table. Choose a change, press *Next line* again and again, and **watch the second window**. When does the change appear there?

<div class="c11box" id="c13-windows">
<noscript>This part needs JavaScript. The picture below shows the same change.</noscript>
</div>

**Look closely**

**1.** After `cur.execute(query)`, who sees the change?

''' + fold('Only the program itself. The second window still sees the old table.')
    t += '**2.** Press *commit(): in the program*, so that it is **forgotten**, and go through the lines again. What is left of the change at the end?\n\n' + fold('Nothing. The program closed the connection without `commit()`, so MySQL threw the change away. No error message comes.')
    t += '**3.** Does it matter whether the change is an `INSERT`, an `UPDATE` or a `DELETE`?\n\n' + fold('No. All three need `con.commit()`. Try each of them.')
    t += fig('c13-commit-v1.png', 'A seventh product is added: who sees it, and when', 'Figure 13.10 of the book, larger.')
    slow = '# add a product slowly, and look at the table in between\n' + START + '''query = "INSERT INTO PRODUCT VALUES ('P207', " \\
        "'Cotton Kurta', 'Kurta', 'M', 999)"
cur.execute(query)
input("Executed. Look in MySQL, then press Enter: ")
con.commit()
input("Committed. Look again, then press Enter: ")
con.close()'''
    out = run(slow, ['', ''], changes=True, own_process=True)
    ok(len(out) == 2, out)
    t += '''### The same with your own MySQL {#own-windows}

You need two windows: IDLE, and **MySQL 8.4 Command Line Client**. This program stops twice and waits for you. Download ''' + download('add_slowly.py', slow) + ''' and write your password into it.

''' + code(slow) + '''1. Run it with F5. It stops after `Executed`.
2. At the `mysql>` prompt type `SELECT * FROM Store.PRODUCT;`. There are six products.
3. Go back to IDLE and press Enter. Now the program commits.
4. At the prompt, ask again. There are seven.

To run it a second time, first [load the store again](more-13-1-python-as-client.md#download): the code `P207` can be there only once.

'''
    srv.fresh()
    look = '# change a price, and look at the table at once\n' + START + '''query = "UPDATE PRODUCT SET Price = 1599 WHERE PCode = 'P204'"
cur.execute(query)
con.commit()
print(cur.rowcount, "changed")

query = "SELECT PCode, PName, Price FROM PRODUCT"
cur.execute(query)
for row in cur.fetchall():
    print(row)
con.close()'''
    download('change_and_look.py', look)
    ok(run(look, changes=True, own_process=True)[4] == "('P204', 'Slim Jeans', 1599)")
    srv.fresh()
    t += '''## Change, then look {#change-and-look}

A program that changes something prints only a number, such as `1 changed`. How do you know that the **right** row was changed? Let the same program show the table afterwards. The cursor can do both, one after the other. Download: [change_and_look.py](../../assets/python/change_and_look.py){ download="change_and_look.py" }

''' + program(look, changes=True) + '''- ⚠️ **Careful:** this program sees its own change even **without** `con.commit()`. So a correct list on the screen does not prove that the change is permanent. Number 5 below is about this.

## Practice: ten programs with one line missing {#practice}

In each program **one line is missing**. Which line, and where does it belong? The task tells you what the program should do.

'''
    show = ['for row in rows:', '    print({})']
    q = lambda s: f'query = "{s}"'
    ex, fe, cm, cl = 'cur.execute(query)', 'rows = cur.fetchall()', 'con.commit()', 'con.close()'
    base = ['import mysql.connector', CON, 'cur = con.cursor()']
    full = lambda *l: base + list(l)
    S = lambda a: [show[0], show[1].format(a)]
    Qs = [('Change the price of the product P204 to ₹1299.', full(q("UPDATE PRODUCT SET Price = 1299 WHERE PCode = 'P204'"), ex, cm, 'print(cur.rowcount, "changed")', cl), cm, True,
           'After `cur.execute(query)`. Without it the program prints `1 changed` and gives no error, but the old price is still in the table.'),
          ('Show the names of the customers in Pune.', full(q("SELECT * FROM CUSTOMER WHERE City = 'Pune'"), ex, fe, *S('row[1]'), cl), base[2], False,
           'After `connect()`. Without it Python stops: `{}`.'),
          ('Delete the order 5006.', full(q('DELETE FROM ORDERS WHERE OrderNo = 5006'), ex, cm, 'print(cur.rowcount, "deleted")', cl), ex, True,
           'After the query. Without it the query is only a string, and MySQL never sees it. There is no error, but the program prints `{}`: a sign that nothing was executed.'),
          ('Show all jeans.', full(q("SELECT * FROM PRODUCT WHERE Category = 'Jeans'"), ex, fe, *S('row[1], row[4]'), cl), fe, False,
           'After `cur.execute(query)`. Without it there is no `rows`: `{}`.'),
          ('Add the customer Frank, and show all customers.', full("query = \"INSERT INTO CUSTOMER VALUES ('C106', 'Frank', \" \\\n    \"'9000000106', NULL, 'Delhi')\"", ex, cm, 'cur.execute("SELECT * FROM CUSTOMER")', fe, *S('row[0], row[1]'), cl), cm, True,
           'After the first `execute()`. **The trap:** without it, Frank stands in the list on the screen, because the program sees its own change. But after `con.close()` he is gone.'),
          ('Show the numbers of all orders of the customer C103.', full(q("SELECT * FROM ORDERS WHERE CustID = 'C103'"), ex, fe, *S('row[0]'), cl), ex, False,
           'After the query. Without it there is nothing to fetch: `{}`.'),
          ('Show how many customers there are.', full(q('SELECT COUNT(*) FROM CUSTOMER'), ex, 'row = cur.fetchone()', 'print(row[0])', cl), base[0], False,
           'It is the first line. Without it Python does not know the connector: `{}`.'),
          ('Show the codes and prices of all products.', full(q('SELECT PCode, Price FROM PRODUCT'), ex, fe, *S('row'), cl), show[0], False,
           'After the fetching. Without it, the indented `print(row)` belongs to nothing: `{}`.'),
          ('Delete the product P205.', full(q("DELETE FROM PRODUCT WHERE PCode = 'P205'"), ex, cm, cl), q("DELETE FROM PRODUCT WHERE PCode = 'P205'"), True,
           'Before `cur.execute(query)`. Without it there is no `query`: `{}`.'),
          ('Change two prices: P201 to ₹450 and P202 to ₹650.', full(q("UPDATE PRODUCT SET Price = 450 WHERE PCode = 'P201'"), ex, cm, q("UPDATE PRODUCT SET Price = 650 WHERE PCode = 'P202'"), ex, cm, cl), cm, True,
           'After the **second** `execute()`. Without it only the first price is kept. A `commit()` makes permanent what was done **before** it, not what comes after. (One `commit()` at the end would be enough for both.)')]
    silent = []
    for i, (task, lines, gone, changes, why) in enumerate(Qs, 1):
        srv.fresh()
        good = run('\n'.join(lines), changes=changes)
        after = P.tables()
        k = max(j for j, l in enumerate(lines) if l == gone)
        cut = lines[:k] + lines[k + 1:]
        srv.fresh()
        before = P.tables()
        kind, out = quick('\n'.join(cut))
        same = P.tables() == before
        ok(kind == 'error' or (changes and P.tables() != after), (task, kind, out))
        ok(same or i == 10, task)
        if kind == 'output':
            silent.append(i)
        if '{}' in why:
            why = why.format(out[-1])
        if i == 5:
            ok('C106 Frank' in out and ('C106', 'Frank') in [r[:2] for r in after['store', 'customer']], out)
        if i == 10:
            p = {r[0]: r[4] for r in P.tables()['store', 'product']}
            ok((p['P201'], p['P202']) == (450, 699), p)
        t += f'**{i}.** {task}\n\n' + code('\n'.join(cut)) + fold(f'```python\n{gone}\n```\n\n{why}' + (('\n\nThe complete program prints:\n\n' + box(good)) if good else ''))
    ok(len(Qs) == 10 and silent == [1, 3, 5, 10], silent)
    t += '''**In 1, 3, 5 and 10 no error message comes.** These mistakes are the dangerous ones: the program seems to work. So after every change, look at the table.

**And `con.close()`?** It never failed here when it was missing. Write it all the same: it ends the connection properly, and marking schemes give marks for it.
'''
    write('more-13-4-commit.md', t + data)


# ------------------------------------------------------------------ 13.5
def p5(srv):
    t = head('Online for 13.5: values from the user', '13.5', 'Twelve queries with values that the user types. Write each in two ways.')
    t += '''## Practice: twelve queries, each in two ways {#practice}

The values are already in variables, as after `input()`. Write **two lines**: the query, and `cur.execute(...)`. Do it first with `%s`, then with `format()`.

| | `%s` | `format()` |
|---|---|---|
| Quotes round a text or a date | never | **always**: `'{}'` |
| Quotes round a number | never | never |
| How the values are given | a tuple; for one value `(x,)` | inside `format(...)` |

''' + three_tables(srv)
    # task, variables, query with %s, values, text or number, why, changes
    Qs = [('Find the product with the code in `code`.', {'code': 'P203'}, 'SELECT * FROM PRODUCT WHERE PCode = %s', 'The code is a text. One value: remember the comma.', False),
          ('Find the products that cost less than `limit`.', {'limit': 700}, 'SELECT * FROM PRODUCT WHERE Price < %s', 'A number: no quotes in either way. The comma is still needed.', False),
          ('Find the orders of the day in `day`.', {'day': '2026-11-05'}, 'SELECT * FROM ORDERS WHERE ODate = %s', 'A date is written like a text.', False),
          ('Find the customers with the name in `name` in the city in `city`.', {'name': 'Alice', 'city': 'Pune'}, 'SELECT * FROM CUSTOMER WHERE Name = %s AND City = %s', 'Two values, in the order of the marks.', False),
          ('Find the products of the category `cat` that cost more than `least`.', {'cat': 'T-shirt', 'least': 600}, 'SELECT * FROM PRODUCT WHERE Category = %s AND Price > %s', 'With `format()`, the text has quotes and the number has none.', False),
          ('Find the orders from the day `first` to the day `last`.', {'first': '2026-11-05', 'last': '2026-11-14'}, 'SELECT * FROM ORDERS WHERE ODate BETWEEN %s AND %s', '`AND` belongs to `BETWEEN`; it stays in the query.', False),
          ('Delete the order with the number in `num`.', {'num': 5002}, 'DELETE FROM ORDERS WHERE OrderNo = %s', 'A change, so `con.commit()` follows.', True),
          ('Change the price of the product `code` to `price`.', {'code': 'P206', 'price': 2199}, 'UPDATE PRODUCT SET Price = %s WHERE PCode = %s', '**The order:** the price comes first in the query, so it comes first in the tuple.', True),
          ('Raise the price of all products of the category `cat` by `more` rupees.', {'cat': 'Jeans', 'more': 100}, 'UPDATE PRODUCT SET Price = Price + %s WHERE Category = %s', '"By" 100: `Price + %s`. Again the number comes first.', True),
          ('Change the city of the customer `cid` to `city`.', {'cid': 'C102', 'city': 'Kochi'}, 'UPDATE CUSTOMER SET City = %s WHERE CustID = %s', 'Two texts: two pairs of quotes with `format()`.', True),
          ('Add a customer. The values are in `cid`, `name`, `phone`, `email` and `city`.', {'cid': 'C106', 'name': 'Frank', 'phone': '9000000106', 'email': 'frank@example.com', 'city': 'Delhi'}, 'INSERT INTO CUSTOMER VALUES (%s, %s, %s, %s, %s)', 'Five columns, five marks, five values. The phone number has only digits, but its column is a `CHAR`: a text.', True),
          ('Find the products with the word in `word` anywhere in the name.', {'word': 'Jeans'}, 'SELECT * FROM PRODUCT WHERE PName LIKE %s', 'The two `%` of `LIKE` belong to the **value** in the first way, and to the query in the second.', False)]
    order = {8: ['price', 'code'], 9: ['more', 'cat'], 10: ['city', 'cid']}
    for i, (task, var, q, why, changes) in enumerate(Qs, 1):
        names = order.get(i, list(var))
        ok(sorted(names) == sorted(var) and q.count('%s') == len(names), task)
        short = q if len(q) < 48 else q.replace(' WHERE', ' " \\\n    "WHERE').replace(' VALUES (', ' VALUES " \\\n    "(')
        f = short
        for n in names:
            f = f.replace('%s', "'{}'" if isinstance(var[n], str) else '{}', 1)
        vals = [f'{n}' for n in names]
        if i == 12:
            vals, f = ['"%" + word + "%"'], short.replace('%s', "'%{}%'")
        tup = '(' + ', '.join(vals) + (',)' if len(vals) == 1 else ')')
        one = f'query = "{short}"\ncur.execute(query, {tup})'
        two = f'query = "{f}"\ncur.execute(query.format({", ".join(names)}))'
        end = '\ncon.commit()\nprint(cur.rowcount, "changed")' if changes else '\nfor row in cur.fetchall():\n    print(*row)'
        given = '\n'.join(f'{n} = {json.dumps(v)}' for n, v in var.items())
        srv.fresh()
        a = run(START + given + '\n' + one + end, changes=changes)
        ta = P.tables()
        srv.fresh()
        b = run(START + given + '\n' + two + end, changes=changes)
        ok(a == b and ta == P.tables() and a and a[0] != '0 changed', (task, a, b))
        res = f'`rowcount` is {a[0].split()[0]}.' if changes else 'Rows found:\n\n' + box(a)
        ex = ', '.join(f'`{n} = {json.dumps(v)}`' for n, v in var.items())
        t += item(i, f'{task} For example: {ex}', '**With `%s`:**\n\n' + code(one) + '**With `format()`:**\n\n' + code(two) + f'{why}\n\n{res}')
    ok(len(Qs) == 12)
    srv.fresh()
    k, out = quick(START + 'city = "Pune"\nquery = "SELECT * FROM CUSTOMER WHERE City = {}"\ncur.execute(query.format(city))')
    ok(k == 'error' and "Unknown column 'Pune'" in out[-1], out)
    t += f'''**Forgot the quotes with `format()`?** For `City = {{}}` and the city Pune, MySQL says:

```text
{out[-1].split(': ', 1)[1]}
```

Without quotes, MySQL takes `Pune` for the name of a column. So this message often means: *a text has no quotes*.
'''
    write('more-13-5-values-from-the-user.md', t)


# ------------------------------------------------------------------ 13.6
ADMIN = '''# the store's admin menu, with six choices
import mysql.connector

def show_products():
    cur.execute("SELECT * FROM PRODUCT")
    for row in cur.fetchall():
        print(row[0], row[1], row[4])

def change_price():
    code = input("Code: ")
    price = int(input("New price: "))
    query = "UPDATE PRODUCT SET Price = %s " \\
            "WHERE PCode = %s"
    cur.execute(query, (price, code))
    con.commit()
    print(cur.rowcount, "changed")

def delete_product():
    code = input("Code: ")
    query = "DELETE FROM PRODUCT WHERE PCode = %s"
    cur.execute(query, (code,))
    con.commit()
    print(cur.rowcount, "deleted")

@@ADD@@

@@FIND@@

try:
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    menu = "1 Show 2 Price 3 Delete 4 Add 5 Search 6 Stop: "
    choice = ""
    while choice != "6":
        choice = input(menu)
        if choice == "1":
            show_products()
        elif choice == "2":
            change_price()
        elif choice == "3":
            delete_product()
        elif choice == "4":
            add_product()
        elif choice == "5":
            search_name()
    con.close()
except mysql.connector.Error:
    print("MySQL could not do this")'''
ADD = '''def add_product():
    code = input("Code: ")
    name = input("Name: ")
    category = input("Category: ")
    size = input("Size: ")
    price = int(input("Price: "))
    query = "INSERT INTO PRODUCT VALUES " \\
            "(%s, %s, %s, %s, %s)"
    cur.execute(query, (code, name, category, size, price))
    con.commit()
    print(cur.rowcount, "added")'''
FIND = '''def search_name():
    part = input("Part of the name: ")
    query = "SELECT * FROM PRODUCT WHERE PName LIKE %s"
    cur.execute(query, ("%" + part + "%",))
    rows = cur.fetchall()
    for row in rows:
        print(row[0], row[1], row[4])
    print(len(rows), "found")'''


def p6(srv):
    admin = ADMIN.replace('@@ADD@@', ADD).replace('@@FIND@@', FIND)
    link = download('store_admin.py', admin)
    # the functions of the book are in the program, unchanged
    from ch13_common import MD
    for f in ('show_products', 'change_price', 'delete_product'):
        a = MD.index(f'def {f}():')
        body = MD[a:].split('\n\n')[0].split('\n```')[0]
        ok(body in admin, f)
    t = head('Online for 13.6: a small application', '13.6', 'The whole admin program of the store, with two more tasks, and programs for your report file.')
    t += f'''## Download: the whole admin program {{#download}}

{link}

The program of the book can show the products, change a price and delete a product. This one can do two more things: **add a product**, and **search by a part of the name**. Write your password into it, and run it in IDLE.

### The two new functions

**Add a product.** Five values are typed, so there are five `%s`. The price is a number; the other four are texts.

''' + code(ADD) + '''**Search by a part of the name.** The user types `Jeans` and finds both pairs of jeans. You know `LIKE` from Chapter 11: the `%` before and after the word stands for any letters. Here the two `%` belong to the **value**, not to the query. `"%" + part + "%"` puts them round the typed word.

''' + code(FIND)
    typed = ['5', 'Jeans', '4', 'P207', 'Cotton Kurta', 'Kurta', 'M', '999', '2', 'P999', '100', '5', 'kurta', '6']
    srv.fresh()
    out = run(admin, typed, changes=True, own_process=True)
    ok('2 found' in out and '1 added' in out and '0 changed' in out and '1 found' in out, out)
    t += '### One run\n\n' + box(out)
    t += '- 👀 **`0 changed`** is no error: there is no product P999.\n- 👀 The last search was `kurta` with a small letter, and *Cotton Kurta* was found. In MySQL, `LIKE` does not distinguish capital and small letters.\n\n'
    t += '### The whole program\n\n??? example "Open the program"\n\n' + ''.join('    ' + l + '\n' if l else '\n' for l in code(admin).rstrip('\n').split('\n')) + '\n'
    srv.fresh()
    no1 = run(admin, ['3', 'P201'], own_process=True)
    srv.fresh()
    no2 = run(admin, ['4', 'P201', 'Cap', 'Cap', 'M', '299'], own_process=True)
    ok(no1[-1] == no2[-1] == 'MySQL could not do this', (no1, no2))
    t += '''### Make MySQL say no {#say-no}

Load the store again, and try these two:

| You do | What happens | Why |
|---|---|---|
| choose 3 and delete `P201` | `MySQL could not do this` | `P201` stands in the orders. The foreign key protects it |
| choose 4 and add a product with the code `P201` | `MySQL could not do this` | the primary key: this code is there already |

After the message the program ends, because `try` and `except` stand round the whole menu.

### Change it for your own table {#your-own}

1. Take [your own database](make-your-own-database.md), and write its name after `database=`.
2. Change the name of the table in every query.
3. Count the columns. `INSERT` needs one `%s` for each.
4. Change the questions in `input()`, and use `int()` only for number columns.
5. Test one choice at a time, and look at the table at the `mysql>` prompt after each.

'''
    if (D / 'report-file-programs.md').exists():
        t += '''## Programs for your report file {#report-file}

[Four connectivity programs](report-file-programs.md), each with its table, its output and five viva questions.
'''
    write('more-13-6-small-application.md', t)


make({'13.4': p4, '13.5': p5, '13.6': p6})
