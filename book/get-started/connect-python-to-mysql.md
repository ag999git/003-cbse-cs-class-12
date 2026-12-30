---
syllabus_note: "Setting up your computer for the programs of Chapter 13. The set-up is not asked in the theory paper; the programs are."
---
# Connect Python to MySQL, step by step

*Get started. You have Python, and you have MySQL. In four short steps you join them, and a Python program shows the products of the book's clothing store. About 15 minutes.*

!!! abstract "The whole flow"

    ![The whole flow](../assets/images/get-started/gs-flow-python-mysql.png){ width="380" }

    1. **Box 2** → [Step 1: Is everything ready?](#step-ready)
    2. **Box 3** → [Step 2: Install the connector](#step-connector)
    3. **Boxes 4 and 5** → [Step 3: Test the connection](#step-test)
    4. **Box 6** → [Step 4: Show the products](#step-products)

    **Something went wrong?** [Go to "If things go wrong"](#if-things-go-wrong)

**Why a connector?** Python does not know how to talk to MySQL. The **connector** is a module that knows it. You install it **once**; after that, every program can import it. It is free.

**On a Mac or Linux** the steps are the same, but type `python3` for `python` and `pip3` for `pip`. **In a school lab** steps 1 and 2 are usually done already: begin with step 3, and ask your teacher for MySQL's password.

## Step 1 (box 2): Is everything ready? {#step-ready}

You need three things. Try each one:

| You need | How to see that it is there | Not there? |
|---|---|---|
| **Python** | open a terminal (Windows key, type **PowerShell**, Enter) and type `python --version`. A number comes: 3.12 or later | [Install Python](install-python.md) |
| **MySQL** | open **MySQL 8.4 Command Line Client** and type root's password. The sign `mysql>` comes | [Install MySQL](install-mysql.md) |
| the database **Store** | at `mysql>` type `USE Store;`. The answer is `Database changed` | [Load the store's tables](mysql-first-ten-minutes.md#load-store) |

- ✅ **Do:** have root's password beside you. Your programs will need it.
- ⚠️ **Watch out:** there are two windows now, and each understands only its own language. `python` and `pip` belong in the **terminal**; SQL belongs after **`mysql>`**.

## Step 2 (box 3): Install the connector {#step-connector}

In the **terminal**, with the internet on, type this line and press Enter:

```text
pip install mysql-connector-python
```

[![installing the connector](../assets/images/get-started/gs-pm-1-install.png){ width="690" }](../assets/images/get-started/gs-pm-1-install.png)

*A real screen of Windows 10; yours may look a little different.* *Click the picture to see it larger.*

| Part | What it is |
|:-:|---|
| **A** | Python answers with its version |
| **B** | the line you type. **pip** is Python's own installer for extra modules |
| **C** | **Successfully installed**: this is the line you want to see |
| **D** | a *notice* about a newer pip. It is not an error, and you need not do anything |

- 👀 **On your screen** the word *Downloading* may stand in place of *Using cached*, and the line may begin with your own folder in place of `C:\sql`. Both are fine.
- 👀 **"Requirement already satisfied"?** The connector is there already. Go on with step 3.
- ❌ **Don't** type this line in IDLE after `>>>`, or after `mysql>`. Neither of them understands it.
- ⚠️ **Watch out:** install `mysql-connector-python`, the whole name. There are other packages with similar names.

*Problem at this step?* [pip is not recognized](#p-pm-pip)

## Step 3 (boxes 4 and 5): Test the connection {#step-test}

**Get the test program.** Download [test_connection.py](../assets/python/test_connection.py){ download="test_connection.py" } into the folder `C:\sql`, the one with `store.sql`. Open IDLE, choose **File → Open**, and open the file. Or type it yourself:

```python
# Can Python talk to MySQL?
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
print("Connected:", con.is_connected())
con.close()
```

![the test program in IDLE](../assets/images/get-started/gs-pm-2-program.png){ width="640" }

*A real screen of IDLE on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the name of the file |
| **B** | **change this:** delete `your_password` and type root's password. Keep the two quotes |
| **C** | the database to work in |

Now save with **Ctrl+S** and run with **F5**. The answer comes in the other window, the shell:

![the test program has connected](../assets/images/get-started/gs-pm-3-connected.png){ width="640" }

*A real screen of IDLE on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | IDLE's own line: "I am running this file" |
| **B** | **Connected: True.** Python and MySQL can talk to each other |

- ❌ **Don't** call any program of yours `mysql.py`. Python would then open **your** file and not the connector. [What happens then](#p-pm-own-name)
- ⚠️ **Watch out:** your password now stands in this file, for everybody to read. Before you give the file to a friend or print it, write `your_password` there again.

*Problem at this step?* Red text? Read its **last line**, then look [here](#if-things-go-wrong).

## Step 4 (box 6): Show the products {#step-products}

The last program only opened the line and closed it. This one also sends a query and shows the rows that come back. Download [show_products.py](../assets/python/show_products.py){ download="show_products.py" } into `C:\sql`, open it in IDLE, write your password into it, and press **F5**.

```python
# show the products of the store
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "SELECT PCode, PName, Price FROM PRODUCT"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row[0], row[1], row[2])
print("Products found:", len(rows))
con.close()
```

![the products of the store](../assets/images/get-started/gs-pm-4-products.png){ width="640" }

*A real screen of IDLE on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the rows of the table `PRODUCT`, printed by Python |
| **B** | how many rows came |

**Six products? Then you are ready for Chapter 13.** You don't understand every line yet, and you need not: sections 13.2 and 13.3 explain them one by one.

- ✅ **Try this:** in the query, write `Size` in the place of `Price`. Save, press F5, and look at the last word of each line.

## If things go wrong {#if-things-go-wrong}

An error message of Python can be long. **Read its last line first**; the lines above it only say where Python was at that moment.

![a wrong password in IDLE](../assets/images/get-started/gs-pm-5-denied.png){ width="640" }

*A real screen of IDLE on Windows 10, after a wrong password; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | lines from inside the connector. You did not write them; leave them alone |
| **B** | the **last line**: the number and the reason |

| The last line has | Go to |
|---|---|
| *pip … is not recognized* | [pip](#p-pm-pip) |
| `No module named 'mysql'` | [No module](#p-pm-no-module) |
| `'mysql' is not a package` | [Your own mysql.py](#p-pm-own-name) |
| `1045 … Access denied` | [1045](#p-pm-1045) |
| `1049 … Unknown database` | [1049](#p-pm-1049) |
| `2003 … Can't connect` | [2003](#p-pm-2003) |

### pip is not recognized {#p-pm-pip}

- **What you see:** in the terminal, a message that *pip* is *not recognized*.
- **Why:** Windows does not know the folder of pip.
- **Fix:** let Python itself call pip:

```text
python -m pip install mysql-connector-python
```

*python* is not recognized either? Write `py` for `python`, or look at [Install Python](install-python.md#p-not-recognized).

### No module named 'mysql' {#p-pm-no-module}

- **What you see:** `ModuleNotFoundError: No module named 'mysql'`
- **Why:** this Python has no connector. Either step 2 was left out, or the computer has **two Pythons**: pip gave the connector to one, and IDLE uses the other.
- **Fix:** look at the title of IDLE's shell. It has a number, for example **IDLE Shell 3.12.7**. Install the connector for the Python with this number, using its first two parts:

```text
py -3.12 -m pip install mysql-connector-python
```

### 'mysql' is not a package {#p-pm-own-name}

- **What you see:** `ModuleNotFoundError: No module named 'mysql.connector'; 'mysql' is not a package`
- **Why:** in the folder of your program there is a file called `mysql.py`. Python looks into this folder first, finds your file, and stops looking.
- **Fix:** give your file another name, such as `my_first.py`.

### 1045: Access denied {#p-pm-1045}

- **What you see:** `1045 (28000): Access denied for user 'root'@'localhost' (using password: YES)`
- **Why:** MySQL answered, but the password in the program is wrong. Often `your_password` is still there.
- **Fix:** open **MySQL 8.4 Command Line Client** and log in there. The password that works there must stand in your program: the same capitals, no extra space inside the quotes.

### 1049: Unknown database {#p-pm-1049}

- **What you see:** `1049 (42000): Unknown database 'stor'`
- **Why:** MySQL has no database of this name.
- **Fix:** at `mysql>` type `SHOW DATABASES;` and compare. No *store* in the list? [Load the store's tables](mysql-first-ten-minutes.md#load-store).

### 2003: Can't connect to MySQL server {#p-pm-2003}

- **What you see:** a last line with `2003` and `Can't connect to MySQL server on 'localhost:3306'`
- **Why:** nobody answers. The MySQL server is not running, or the word `localhost` is misspelt.
- **Fix:** look at the spelling. Then see [whether the server is running](mysql-when-things-go-wrong.md#p-my-service), and start it.

## Still stuck? {#still-stuck}

Write down three things: **what you did, the last line of the message, and the number in the title of IDLE's shell.** With these, your teacher can help you quickly.

Next: [Make your own database](../unit-3/040-ch13-python-with-mysql/make-your-own-database.md), and use it from Python.

---

*MySQL is a trademark of Oracle Corporation. This book is not connected with Oracle.*
