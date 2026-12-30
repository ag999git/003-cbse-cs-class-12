# Online for 13.6: a small application

*Chapter 13 · section 13.6. The whole admin program of the store, with two more tasks, and programs for your report file.*

## Download: the whole admin program {#download}

[store_admin.py](../../assets/python/store_admin.py){ download="store_admin.py" }

The program of the book can show the products, change a price and delete a product. This one can do two more things: **add a product**, and **search by a part of the name**. Write your password into it, and run it in IDLE.

### The two new functions

**Add a product.** Five values are typed, so there are five `%s`. The price is a number; the other four are texts.

```python
def add_product():
    code = input("Code: ")
    name = input("Name: ")
    category = input("Category: ")
    size = input("Size: ")
    price = int(input("Price: "))
    query = "INSERT INTO PRODUCT VALUES " \
            "(%s, %s, %s, %s, %s)"
    cur.execute(query, (code, name, category, size, price))
    con.commit()
    print(cur.rowcount, "added")
```

**Search by a part of the name.** The user types `Jeans` and finds both pairs of jeans. You know `LIKE` from Chapter 11: the `%` before and after the word stands for any letters. Here the two `%` belong to the **value**, not to the query. `"%" + part + "%"` puts them round the typed word.

```python
def search_name():
    part = input("Part of the name: ")
    query = "SELECT * FROM PRODUCT WHERE PName LIKE %s"
    cur.execute(query, ("%" + part + "%",))
    rows = cur.fetchall()
    for row in rows:
        print(row[0], row[1], row[4])
    print(len(rows), "found")
```

### One run

```text
1 Show 2 Price 3 Delete 4 Add 5 Search 6 Stop: 5
Part of the name: Jeans
P204 Slim Jeans 1499
P205 Black Jeans 1799
2 found
1 Show 2 Price 3 Delete 4 Add 5 Search 6 Stop: 4
Code: P207
Name: Cotton Kurta
Category: Kurta
Size: M
Price: 999
1 added
1 Show 2 Price 3 Delete 4 Add 5 Search 6 Stop: 2
Code: P999
New price: 100
0 changed
1 Show 2 Price 3 Delete 4 Add 5 Search 6 Stop: 5
Part of the name: kurta
P207 Cotton Kurta 999
1 found
1 Show 2 Price 3 Delete 4 Add 5 Search 6 Stop: 6
```

- 👀 **`0 changed`** is no error: there is no product P999.
- 👀 The last search was `kurta` with a small letter, and *Cotton Kurta* was found. In MySQL, `LIKE` does not distinguish capital and small letters.

### The whole program

??? example "Open the program"

    ```python
    # the store's admin menu, with six choices
    import mysql.connector

    def show_products():
        cur.execute("SELECT * FROM PRODUCT")
        for row in cur.fetchall():
            print(row[0], row[1], row[4])

    def change_price():
        code = input("Code: ")
        price = int(input("New price: "))
        query = "UPDATE PRODUCT SET Price = %s " \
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

    def add_product():
        code = input("Code: ")
        name = input("Name: ")
        category = input("Category: ")
        size = input("Size: ")
        price = int(input("Price: "))
        query = "INSERT INTO PRODUCT VALUES " \
                "(%s, %s, %s, %s, %s)"
        cur.execute(query, (code, name, category, size, price))
        con.commit()
        print(cur.rowcount, "added")

    def search_name():
        part = input("Part of the name: ")
        query = "SELECT * FROM PRODUCT WHERE PName LIKE %s"
        cur.execute(query, ("%" + part + "%",))
        rows = cur.fetchall()
        for row in rows:
            print(row[0], row[1], row[4])
        print(len(rows), "found")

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
        print("MySQL could not do this")
    ```

### Make MySQL say no {#say-no}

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

## Programs for your report file {#report-file}

[Four connectivity programs](report-file-programs.md), each with its table, its output and five viva questions.

---

*Every program on this page was run with Python 3.12 and MySQL 8.4, and every result is what they printed.*
