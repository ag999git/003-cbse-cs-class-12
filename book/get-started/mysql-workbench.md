---
syllabus_note: "Setting up MySQL for your practical work. The set-up is not asked in the theory paper; SQL itself is."
---
# The window of MySQL Workbench

*Get started. What every part of the window is for, and which parts you can leave alone. Workbench must be [installed](install-mysql-workbench.md), and the store's tables [loaded](mysql-first-ten-minutes.md#load-store).*

Open Workbench and double-click the connection **My MySQL**. Type these two statements in the large white space and press the blue **Run** button:

```sql
USE Store;
SELECT * FROM PRODUCT;
```

## The whole window {#window}

[![the whole window of Workbench](../assets/images/get-started/gs-my-40-window.png){ width="690" }](../assets/images/get-started/gs-my-40-window.png)

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different. Workbench 8.0 looks quite different.* *Click the picture to see it larger.*

| Part | What it is |
|:-:|---|
| **A** | the [menus](#menus) |
| **B** | the connection: you are `root` on this computer. *AUTO-COMMIT ON* means that every change is kept at once |
| **C** | the name of the open file. A dot beside it: not saved yet |
| **D** | the **editor**: here you type your statements |
| **E** | **Run**, with a small arrow for [more choices](#run) |
| **F** | two tabs: *Output* for messages, *Result* for the table that came back |
| **G** | the **result** of the `SELECT` |
| **H** | how many rows (*records*) came, and how long it took |
| **I** | **SCHEMAS**: [your databases and tables](#schemas). *Schema* is MySQL's other word for *database* |
| **J** | ADMINISTRATION: tools for people who look after large servers; you don't need them |

## Run: all statements or only one {#run}

![the list beside Run](../assets/images/get-started/gs-my-41-run.png){ width="560" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Run Script** (Ctrl+Enter): runs **all** statements in the editor, from the top. The blue button does the same |
| **B** | **Run Current Statement** (Ctrl+Shift+Enter): runs only the statement in which the cursor stands |
| **C** | Run (Results as Text) (Alt+Enter): the result as plain text, good for copying into the report file |
| **D** | the four *Explain* lines show how the server searches; not needed in Class XII |

- ✅ **Do:** use **B** when the editor holds several statements. Otherwise an old `UPDATE` or `INSERT` higher up runs a second time.

## SCHEMAS: look at your tables {#schemas}

![the list of databases](../assets/images/get-started/gs-my-42-schemas.png){ width="312" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the round arrow reads the list again. It shows when the mouse is over the line |
| **B** | a database: press the small arrow at its left to open it |
| **C** | its tables |
| **D** | one table, `PRODUCT` |
| **E** | its columns |

- ⚠️ **Watch out:** you made a new table and it is not in the list? Press the round arrow (**A**).

## Change a value: read the message {#update}

![an UPDATE and its message](../assets/images/get-started/gs-my-43-update.png){ width="640" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | an `UPDATE` with `WHERE`: only the Slim Jeans get the new price. `Store.PRODUCT` means *the table PRODUCT in the database Store*; written this way it works without `USE` |
| **B** | the message: **1 row affected**. One was expected, one was changed |

- ❌ **Don't** forget `WHERE`. Without it, `UPDATE` changes and `DELETE` removes **every** row, and this Workbench does **not** stop to warn you.
- ✅ **Do:** try the condition with `SELECT` first: `SELECT * FROM Store.PRODUCT WHERE PName = 'Slim Jeans';` shows the rows that would change.
- ✅ **Too late?** Load the file `store.sql` again at the `mysql>` prompt ([how](mysql-first-ten-minutes.md#load-store)): the tables are as new.

## An error {#error}

[![an error in Workbench](../assets/images/get-started/gs-my-44-error.png){ width="690" }](../assets/images/get-started/gs-my-44-error.png)

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.* *Click the picture to see it larger.*

| Part | What it is |
|:-:|---|
| **A** | the statement gets a pink background, and the wrong word a red line: `FORM` in place of `FROM` |
| **B** | the message, the same as at the prompt: error 1064. Move the bar under it to the right to read the end; the end says *near* which word |

The other messages: [MySQL: when things go wrong](mysql-when-things-go-wrong.md#sql-messages).

## Save your statements {#save}

Open the menu **File**:

![the File menu](../assets/images/get-started/gs-my-45-file-menu.png){ width="600" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **New SQL Script** (Ctrl+N): an empty page for new statements |
| **B** | **Open** (Ctrl+O): a file that you saved earlier |
| **C** | **Save** (Ctrl+S): press this now |
| **D** | Close Tab (Ctrl+W): closes this file; the connection stays |

![the window for saving](../assets/images/get-started/gs-my-46-save-as.png){ width="640" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the folder: `C:\sql`, the one with `store.sql` |
| **B** | the name of the file. End it with `.sql` |
| **C** | **Save** |

![the tab after saving](../assets/images/get-started/gs-my-47-saved-tab.png){ width="640" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the tab shows the file's name, and the dot has gone: it is saved |

- ⚠️ **Watch out:** the file holds your **statements**, not their results. For the report file copy the results too: run with *Results as Text*.

## The menus: what a student needs {#menus}

[![all menus of Workbench](../assets/images/get-started/gs-my-48-menus.png){ width="690" }](../assets/images/get-started/gs-my-48-menus.png)

*The seven menus of MySQL Workbench 26.10, side by side.* *Click the picture to see it larger.*

| Menu | You need | You can leave alone |
|---|---|---|
| **File** | New SQL Script, Open, Save, Save As, Close Tab | the three *Notebook* lines |
| **Edit** | Undo (Ctrl+Z), Copy, Paste, Find; *Reformat* arranges a long statement in lines | the rest |
| **View** | Zoom In and Zoom Out (Ctrl and + or −), if the letters are too small; *Toggle Sidebar* hides the left part | the rest |
| **Run** | Execute, Execute One: the same as the Run button. Keep **Stop on Error** ticked | the *Explain* lines; *Auto-commit*: leave it ticked |
| **Database** | nothing | all of it: tools for looking after a server |
| **Window** | nothing | Minimize, Close |
| **Help** | *Preferences*, if you want to change the look | the rest |

## Do's and don'ts {#dos-and-donts}

| ✅ Do | ❌ Don't |
|---|---|
| Look at the message or the number of rows after every Run | press Run again because "nothing happened": first read the message |
| Run one statement with Ctrl+Shift+Enter | run the whole file when only the last line is new |
| Save your statements in `C:\sql` | close Workbench with the dot still in the tab |
| Test a `WHERE` with `SELECT` before `UPDATE` or `DELETE` | expect a warning |

---

*MySQL is a trademark of Oracle Corporation. This book is not connected with Oracle.*
