---
syllabus_note: "Setting up MySQL for your practical work. The set-up is not asked in the theory paper; SQL itself is."
---
# MySQL: the first ten minutes

*Get started. You log in, load the three tables of the book's clothing store, ask your first questions, make two mistakes on purpose, and save your work. MySQL must be [installed](install-mysql.md) first.*

## 1. Log in {#login}

Open the Start menu, type **MySQL 8.4 Command Line Client** and open it. Type root's password and press Enter.

[![the first prompt](../assets/images/get-started/gs-my-30-first-prompt.png){ width="690" }](../assets/images/get-started/gs-my-30-first-prompt.png)

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.* *Click the picture to see it larger.*

| Part | What it is |
|:-:|---|
| **A** | the password, shown as stars |
| **B** | the rule of the semicolon: a statement ends with `;` |
| **C** | the **prompt**: MySQL has finished and waits for your next statement |

*Problem at this step?* [The window closes after the password](mysql-when-things-go-wrong.md#p-my-window-closes)

## 2. Your first statement {#first-statement}

Type this line, with the semicolon, and press Enter:

```sql
SHOW DATABASES;
```

On a new installation MySQL answers:

```text
+--------------------+
| Database           |
+--------------------+
| information_schema |
| mysql              |
| performance_schema |
| sys                |
+--------------------+
4 rows in set (0.01 sec)
```

These four belong to MySQL itself. It keeps its own records in databases too:

| Database | What MySQL keeps in it |
|---|---|
| `information_schema` | a description of every database, table and column: the **data dictionary** of section 10.1 |
| `mysql` | the users, their scrambled passwords, and what each user may do |
| `performance_schema` | notes on how the server is working |
| `sys` | the same notes in a form that is easier to read |

You need not learn these names. The database for your own work is `store`, and you make it in the next step.

- ❌ **Don't** change or delete anything in these four. The time in brackets will be different on your computer.

## 3. Load the store's tables {#load-store}

The book works with an online clothing store: the tables `CUSTOMER`, `PRODUCT` and `ORDERS`. You need not type them. One file makes all three.

1. In File Explorer, open drive **C:** and make a new folder called **sql**.
2. Download this file into that folder: [store.sql](../assets/sql/store.sql){ download="store.sql" }. (If the browser put it into *Downloads*, move it to `C:\sql`.)
3. At the `mysql>` prompt type:

```text
source C:/sql/store.sql
```

`source` means: read this file and run every statement in it. Many lines beginning with `Query OK` run past.

- ⚠️ **Watch out:** in this line the strokes lean forward: `/`, not `\`. And `source` is an order to the prompt, not an SQL statement, so it needs no semicolon.
- ✅ **Do:** use the same line again whenever you want the tables fresh. The file first removes the old database `Store`, with everything you changed in it, and then makes it new.

Check it:

```sql
SHOW TABLES;
```

```text
+-----------------+
| Tables_in_store |
+-----------------+
| customer        |
| orders          |
| product         |
+-----------------+
3 rows in set (0.01 sec)
```

MySQL on Windows writes the names of tables in small letters. In your statements you may write `PRODUCT` or `product`.

*Problem at this step?* [Failed to open file](mysql-when-things-go-wrong.md#p-my-source)

!!! note "The next time you log in"

    The tables are still there: you don't load them again. But you must say which database you want, every time:

    ```sql
    USE Store;
    ```

    *Forgot it?* [No database selected](mysql-when-things-go-wrong.md#p-my-1046)

## 4. Ask a question and read the answer {#read-result}

```sql
SELECT * FROM PRODUCT;
```

![a result at the prompt](../assets/images/get-started/gs-my-31-result.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | your statement: "show all columns of the table PRODUCT" |
| **B** | the names of the columns |
| **C** | the rows. Text stands at the left of its column, numbers at the right |
| **D** | how many rows came. Always look here first: is it the number you expected? |

## 5. The sign `->`: MySQL waits for the rest {#continue}

A long statement may stand on two lines. Type the first line and press Enter, then the second:

```sql
SELECT PName, Price
FROM PRODUCT WHERE Price < 700;
```

After the first line the prompt changes to `->`. That is not an error. It says: "no semicolon yet, so I wait for the rest." After the second line comes the answer:

```text
+-----------------+-------+
| PName           | Price |
+-----------------+-------+
| Plain T-shirt   |   499 |
| Printed T-shirt |   699 |
+-----------------+-------+
2 rows in set (0.00 sec)
```

**You see `->` and did not expect it?** There are three ways out:

| What is missing | What you type |
|---|---|
| the rest of the statement | the rest, with `;` at the end |
| only the semicolon | `;` |
| you want to give up and begin again | `\c` (a backslash and a small c) |

## 6. Two mistakes on purpose {#mistakes}

You will make mistakes, as everybody does. Make these two now, so that you know them later.

**First:** forget the closing quote. Type:

```text
SELECT * FROM CUSTOMER WHERE City = 'Pune;
```

The prompt becomes `'>`: MySQL is still inside the text that began with the quote. Even the semicolon has become part of that text. Close it with a quote and a semicolon:

```text
';
```

**Second:** write `FORM` in place of `FROM`:

```text
SELECT * FORM PRODUCT;
```

[![the two mistakes at the prompt](../assets/images/get-started/gs-my-32-signs.png){ width="690" }](../assets/images/get-started/gs-my-32-signs.png)

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.* *Click the picture to see it larger.*

| Part | What it is |
|:-:|---|
| **A** | the sign `'>`: a quote is open |
| **B** | **Empty set**: the statement was correct but no row fits. No city is called *Pune;* with a semicolon and a line break in it |
| **C** | an **error**. Read the end of the message: *near 'FORM PRODUCT'*. The mistake is at that place or just before it |
| **D** | `\c` gives up a statement that you have begun |

- ✅ **Do:** press the **up arrow** key. Your last line comes back; correct it with the arrow keys and press Enter. You need not type it again.
- 👀 **Remember:** an error changes nothing in your tables. Read, correct, try again.

## 7. Save your work for the report file {#save-work}

The report file needs your statements **and** their outputs. MySQL can write both into a text file while you work:

```text
tee C:/sql/my-work.txt
```

From now on everything on the screen also goes into `my-work.txt`. Type your statements. At the end:

```text
notee
```

Open the file in Notepad, and copy what you need.

- ✅ **Do:** use a new file name for each set of questions, such as `set-1.txt`. With the same name, the new work is added at the end of the old.
- ⚠️ **Watch out:** the folder `C:\sql` must exist already.

## 8. Leave {#leave}

```text
exit
```

The window closes. Your tables stay in the database; the server goes on working in the background.

## On one card {#card}

| You want to | Type |
|---|---|
| choose the store's database | `USE Store;` |
| see its tables | `SHOW TABLES;` |
| see the columns of a table | `DESCRIBE PRODUCT;` |
| make the store's tables fresh | `source C:/sql/store.sql` |
| give up a statement | `\c` |
| get the last line back | the up arrow key |
| write everything into a file, and stop | `tee C:/sql/my-work.txt` and `notee` |
| leave | `exit` |

Next: [Install MySQL Workbench](install-mysql-workbench.md), if you want it · [MySQL: when things go wrong](mysql-when-things-go-wrong.md)

---

*MySQL is a trademark of Oracle Corporation. This book is not connected with Oracle.*
