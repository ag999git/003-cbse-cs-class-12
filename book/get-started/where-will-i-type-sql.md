---
syllabus_note: "Setting up MySQL for your practical work. The set-up is not asked in the theory paper; SQL itself is."
---
# Where will I type SQL?

*Get started. SQL is the language of Chapters 11 to 13. You learn it by typing it and looking at what comes back, so you need a place that answers. Answer one question, then follow the page it points to.*

![Where will I type SQL?](../assets/images/get-started/gs-flow-mysql-where.png){ width="460" }

| Your situation | Do this | Then |
|---|---|---|
| Your own **Windows** laptop or desktop | [Install MySQL](install-mysql.md) (about 30 minutes) | [MySQL: the first ten minutes](mysql-first-ten-minutes.md) |
| A **Mac** or **Linux** computer | [Install MySQL: Mac and Linux](install-mysql.md#mac-linux) | [MySQL: the first ten minutes](mysql-first-ten-minutes.md) |
| A **school lab** | nothing: ask your teacher how MySQL is opened there, and for the password | [MySQL: the first ten minutes](mysql-first-ten-minutes.md) |
| A **phone**, a **tablet**, or a computer where you may not install | the page [Try a SELECT query](../unit-3/020-ch11-sql-1/try-a-select-query.md) of Chapter 11: it runs in the browser | do the full work in the school lab |

## Two programs, and which one you need {#two-programs}

MySQL comes in two parts. First comes the **server**: the program that keeps the databases and answers the statements. It has no window of its own; it works in the background. To talk to it, you need a second program with a place to type. There are two of these:

| | The `mysql>` prompt | MySQL Workbench |
|---|---|---|
| What it looks like | a black window; you type one statement at a time | a window with menus, a place to type and a table of results |
| How you get it | comes with the server | a second download, 274 MB |
| Best for | learning; it is what books and question papers show | longer work: a whole file of statements, looking at the tables |
| Do you need it? | **yes, begin here** | no, only if you like it |

- ✅ **Do:** begin with the prompt. It shows every message of MySQL plainly, and the outputs look like those in the book.
- ❌ **Don't** install both on the same evening. Let the first one work before you add the second.

## The pages of this guide {#pages}

1. [Install MySQL](install-mysql.md): the server, screen by screen
2. [MySQL: the first ten minutes](mysql-first-ten-minutes.md): log in, load the store's tables, type a query, save your work
3. [Install MySQL Workbench](install-mysql-workbench.md): only if you want it
4. [The window of MySQL Workbench](mysql-workbench.md): what every part is for
5. [MySQL: when things go wrong](mysql-when-things-go-wrong.md): look up the message you see
6. [Connect Python to MySQL](connect-python-to-mysql.md): for Chapter 13; not needed before

---

*MySQL is a trademark of Oracle Corporation. This book is not connected with Oracle.*
