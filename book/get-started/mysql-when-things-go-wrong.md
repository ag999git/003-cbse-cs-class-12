---
syllabus_note: "Setting up MySQL for your practical work. The set-up is not asked in the theory paper; SQL itself is."
---
# MySQL: when things go wrong

*Get started. Find the message you see; under it stands why it came and what to do. Nothing on this page can damage your computer, and an error message never spoils your tables.*

**First, always:** read the message to its end. It has a number, such as 1045, and it names the place. **Don't** install MySQL a second time: that seldom helps, and it often makes a second problem.

| What you see | Go to |
|---|---|
| **While installing** | |
| the download breaks off or is blocked | [Download](#p-my-download) |
| Windows asks for an administrator's password | [Administrator](#p-my-admin) |
| a message about *Visual C++* | [Visual C++](#p-my-vcredist) |
| a red sign beside the port | [The port 3306](#p-my-port) |
| a red cross in *Apply Configuration* | [A red cross](#p-my-red-cross) |
| **While logging in** | |
| the black window closes after the password | [The window closes](#p-my-window-closes) |
| `ERROR 1045`: Access denied | [1045](#p-my-1045) |
| Workbench asks for the password again and again | [1045](#p-my-1045) |
| `ERROR 2003`: Can't connect | [2003](#p-my-2003) |
| *'mysql' is not recognized* | [Not recognized](#p-my-not-recognized) |
| you have forgotten the password | [Forgotten](#p-my-forgotten) |
| **While typing SQL** | |
| `->` or `'>` again and again | [The other signs](#p-my-signs) |
| `ERROR` with another number | [Messages about a statement](#sql-messages) |
| Workbench: *Lost connection*, *Not connected*, or nothing at all | [Lost connection](#p-my-wb-silent) |

## While installing

### The download breaks off or is blocked {#p-my-download}

- **What you see:** the download stops, or the installer says that the file is damaged, or the browser refuses the file.
- **Why:** the file is large, and a weak connection breaks it; a school network may block installers.
- **Fix:** delete the unfinished file and download it again from **dev.mysql.com**. Blocked at school? Ask your teacher; do it at home.

### Windows asks for an administrator's password {#p-my-admin}

- **What you see:** the permission window asks for a password that you don't know.
- **Why:** on a family or school computer only one person may install programs. This is **not** a MySQL password.
- **Fix:** ask the owner of the computer to type it. Not possible? See [Where will I type SQL?](where-will-i-type-sql.md)

### It asks for "Visual C++" {#p-my-vcredist}

- **What you see:** the installer stops and says that the *Microsoft Visual C++ Redistributable* is missing.
- **Why:** MySQL uses some ready-made parts of Microsoft. Most computers have them already; yours has not.
- **Fix:** get *Visual C++ Redistributable* (x64) from **microsoft.com**, install it, and start MySQL's installer again.

### The port 3306 is already in use {#p-my-port}

- **What you see:** in *Type and Networking*, a red sign beside the port, and **Next** stays grey.
- **Why:** another program already listens at 3306. Most often it is an older MySQL.
- **Fix:** press Cancel, and look in the Start menu for **MySQL**. If an older MySQL is there and you know its password, use that one. Want the new one? Remove the old one first in Windows' **Installed apps**, but only if nobody needs its databases.

### A line has a red cross in Apply Configuration {#p-my-red-cross}

- **What you see:** one line gets a red cross in place of a green tick.
- **Why:** the tab **Log**, beside *Configuration Steps*, tells the reason.
- **Fix:** read the last lines of **Log**. If it was *Starting the server*, restart the computer, open **MySQL Configurator** from the Start menu and go through the screens once more. Does it fail again? Show the Log to your teacher.

## While logging in

### The black window closes after the password {#p-my-window-closes}

- **What you see:** you type the password, press Enter, and the window is gone.
- **Why:** the password was wrong, or the server is not running. The message came, but the window closed with the program before you could read it.
- **Fix:** open it again and type slowly; look at Caps Lock. If it closes again, check [whether the server is running](#p-my-service).

### ERROR 1045: Access denied {#p-my-1045}

- **What you see:** `ERROR 1045 (28000): Access denied for user 'root'@'localhost' (using password: YES)`
- **Why:** the server is running, but the password is wrong. *Using password: NO* means that you gave none.
- **Fix:** Caps Lock? Capitals and small letters? Compare with your paper. In Workbench, type `root` as the user name.
- **In Workbench** it looks different: after a wrong password the same window simply **comes back, empty**. That means *wrong*, not *nothing happened*. The message itself is small, at the bottom right:

![the message after a wrong password](../assets/images/get-started/gs-my-29c-wb-denied.png){ width="690" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Access denied**: the password was wrong. Press **Test Connection** and try again |

### ERROR 2003: Can't connect to MySQL server {#p-my-2003}

- **What you see:** `ERROR 2003 (HY000): Can't connect to MySQL server on 'localhost:3306' (10061)`
- **Why:** nobody answers at that port: the server is not running, or the port is wrong.
- **Fix:** start the server, as shown next. In Workbench, look at the port too: it must be the number from the Configurator.

### Is the server running? {#p-my-service}

Open the Start menu, type **Services** and open it. The list is long; press **M** to jump to the names with M, and click **MySQL84**.

![the service is running](../assets/images/get-started/gs-my-50-service-running.png){ width="690" }

*The MySQL part of a real Services window on Windows 10; the other services are left out.*

| Part | What it is |
|:-:|---|
| **A** | the line of your server |
| **B** | **Running**: the server works. Look for another reason |
| **C** | Stop, Pause and Restart |

![the service is stopped](../assets/images/get-started/gs-my-51-service-stopped.png){ width="690" }

*The same, when the server is stopped.*

| Part | What it is |
|:-:|---|
| **A** | the Status is **empty**: the server is **not** running. Windows does not write *Stopped* |
| **B** | press the blue **Start**, and wait until *Running* comes |

**Must you do this after every start of the computer?** Double-click the line **MySQL84**:

![the startup type](../assets/images/get-started/gs-my-52-service-startup.png){ width="420" }

*A real screen of Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Startup type**. *Automatic*: the server starts with the computer. Choose this |
| **B** | *Manual*: it starts only when you press Start here. *Disabled*: it does not start at all |
| **C** | **OK** |

- ❌ **Don't** stop or change any other service in this list: Windows needs them.

### 'mysql' is not recognized {#p-my-not-recognized}

- **What you see:** in a terminal: `'mysql' is not recognized as an internal or external command, operable program or batch file.`
- **Why:** the installer does not tell the terminal where the program is.
- **Fix:** nothing is broken. Open **MySQL 8.4 Command Line Client** from the Start menu instead.

### I have forgotten root's password {#p-my-forgotten}

- **What you see:** 1045, whatever you try.
- **Why:** nobody can look the password up, not even MySQL: it does not keep the password itself, only something made from it.
- **Fix:** it can be set anew, but that is work for an experienced person: show your teacher MySQL's page [How to reset the root password](https://dev.mysql.com/doc/refman/8.4/en/resetting-permissions.html). Next time, write it on paper.

## While typing SQL

### The signs `->` and `'>` {#p-my-signs}

- **What you see:** you press Enter, and no answer comes, only one of these signs.
- **Why:** `->` means that the semicolon is missing. `'>` means that a quote is open, and `">` the same for a double quote.
- **Fix:** at `->` type the rest of the statement, or only `;` if nothing else is missing. At `'>` type `';` first. To give up: `\c` at `->`; at `'>` type `'\c`.

!!! example "This really happened"

    While we tested this guide, someone typed `SHOW DATABASE`, without the last S and without the semicolon. MySQL showed `->`. They went on with the next two commands. MySQL took all three lines as **one** statement and answered with error 1064, near *DATABASE*. So look at the sign **before** you type the next line: only after `mysql>` does a new statement begin.

### Messages about a statement {#sql-messages}

Each message was produced on purpose with the store's tables.

| Message | What it means | What to do |
|---|---|---|
| `ERROR 1064 (42000): You have an error in your SQL syntax; … near 'FORM PRODUCT' at line 1` | a word is misspelt, missing or in the wrong place | look at the word after *near*, and at the word **before** it |
| `ERROR 1046 (3D000): No database selected` {#p-my-1046} | you did not say which database | `USE Store;` |
| `ERROR 1049 (42000): Unknown database 'stor'` | there is no database of this name | `SHOW DATABASES;` shows the names. No *store* there? [Load it](mysql-first-ten-minutes.md#load-store) |
| `ERROR 1146 (42S02): Table 'store.products' doesn't exist` | the table's name is wrong | `SHOW TABLES;` shows the names |
| `ERROR 1054 (42S22): Unknown column 'PNam' in 'field list'` | the column's name is wrong, **or `FROM` is missing** | `DESCRIBE PRODUCT;` shows the columns |
| `ERROR 1007 (HY000): Can't create database 'store'; database exists` | it is there already | go on with `USE Store;` |
| `ERROR 1062 (23000): Duplicate entry 'P201' for key 'product.PRIMARY'` | a row with this primary key is there already | give the new row another key |
| `Empty set` | no error: no row fits the condition | look at the spelling inside the quotes |

### Failed to open file {#p-my-source}

- **What you see:** `ERROR: Failed to open file 'C:\sql\stor.sql', error: 2`
- **Why:** there is no file of this name in this folder.
- **Fix:** look into `C:\sql` in File Explorer. Is the file still in *Downloads*? Is it called `store.sql.txt`? (View → tick **File name extensions** to see the whole name.) Type the path with `/`.

### Workbench: "Lost connection" or "Not connected" {#p-my-wb-silent}

- **What you see:** you press Run, and no table comes back. The first time: `MySQL Error (2013): Lost connection to MySQL server during query`. The next time: `LogicError: Not connected.` Once, in our tests, the lower part only stayed empty.
- **Why:** the server is not running any more.
- **Fix:** [start the server](#p-my-service), go back to Workbench and press **Run** once. You need not log in again.

[![Run while the server is stopped](../assets/images/get-started/gs-my-49-server-stopped.png){ width="690" }](../assets/images/get-started/gs-my-49-server-stopped.png)

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.* *Click the picture to see it larger.*

| Part | What it is |
|:-:|---|
| **A** | ⚠️ it still says **Connected**, but that is not true any more. Believe the message below |
| **B** | the statement turns red. It is not wrong; it only could not be sent |
| **C** | the message, in the tab *Output* |

- 👀 **Was it an `UPDATE`, an `INSERT` or a `DELETE`?** Look at the table with `SELECT` first. Run the change again only if it was not made.

## Still stuck? {#still-stuck}

Write down three things: **what you typed, the whole message, and which program you used.** With these, your teacher can help you quickly; without them, nobody can.

MySQL's own pages: [the tutorial](https://dev.mysql.com/doc/refman/8.4/en/tutorial.html) · [the commands of the prompt](https://dev.mysql.com/doc/refman/8.4/en/mysql-commands.html). For Python's problems: [When things go wrong](when-things-go-wrong.md).

---

*MySQL is a trademark of Oracle Corporation. This book is not connected with Oracle.*
