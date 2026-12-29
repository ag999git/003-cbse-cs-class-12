---
syllabus_note: "Setting up MySQL for your practical work. The set-up is not asked in the theory paper; SQL itself is."
---
# Install MySQL Workbench, step by step

*Get started. MySQL Workbench is a window for typing SQL and looking at tables. You don't need it for this book; the `mysql>` prompt is enough. About 15 minutes, a download of 274 MB and about 1 GB of free space.*

!!! abstract "The whole flow"

    ![The whole flow](../assets/images/get-started/gs-flow-mysql-workbench.png){ width="380" }

    1. **Box 2** → [Step 1: Download Workbench](#step-download)
    2. **Box 3** → [Step 2: Run the installer](#step-install)
    3. **Boxes 4 and 5** → [Step 3: Make the connection and test it](#step-connect)

    **Something went wrong?** [MySQL: when things go wrong](mysql-when-things-go-wrong.md)

**Before you start.** The **server** must be installed and working: [Install MySQL](install-mysql.md). Workbench keeps no databases itself; without the server it has nobody to talk to. Keep root's password ready.

## Step 1 (box 2): Download Workbench {#step-download}

Open **[dev.mysql.com/downloads/workbench](https://dev.mysql.com/downloads/workbench/)**.

![the download page of Workbench](../assets/images/get-started/gs-my-20-wb-download.png){ width="560" }

*The real page on 29 December 2026; the numbers and the look may have changed since.*

| Part | What it is |
|:-:|---|
| **A** | the version. This page was made with 26.10; the older Workbench 8.0 looks quite different |
| **B** | **Microsoft Windows** |
| **C** | **MSI Installer**: press this **Download** |

On the next page press **No thanks, just start my download**, as you did for the server.

- ✅ **Do:** check that the address begins with **dev.mysql.com**.
- 👀 **You should now see:** a file like `mysql-workbench-26.10.0.1-winx64.msi` in your Downloads folder.

*Problem at this step?* [The download breaks off or is blocked](mysql-when-things-go-wrong.md#p-my-download)

## Step 2 (box 3): Run the installer {#step-install}

Double-click the file.

### Screen 1: Welcome

![the welcome screen](../assets/images/get-started/gs-my-21-wb-welcome.png){ width="560" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Next** |

### Screen 2: Installation Scope

![the installation scope screen](../assets/images/get-started/gs-my-22-wb-scope.png){ width="560" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Install just for you**: only your own Windows user finds the program; no administrator is needed |
| **B** | **Install for all users of this machine**: everybody who uses the computer finds it. We chose this one |

- ✅ **Do:** choose **B** on your own computer. Choose **A** if you don't have an administrator's password.

### Screen 3: Destination Folder

![the destination folder screen](../assets/images/get-started/gs-my-23-wb-folder.png){ width="560" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the folder of the program. Change nothing; press **Next** |

### Screen 4: Ready to install

![the ready screen](../assets/images/get-started/gs-my-24-wb-ready.png){ width="560" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Install**. Windows asks for permission: the publisher is again **Oracle America, Inc.**; press **Yes** |

Then a bar fills, as it did for the server. Wait for it.

### Screen 5: Completed

![the last screen of the installer](../assets/images/get-started/gs-my-25-wb-completed.png){ width="560" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | leave **Run MySQL Workbench** ticked |
| **B** | **Finish** |

- ⚠️ **Watch out:** the first start is slow. On our computer an almost empty window stood there for more than half a minute. Wait; don't open it a second time.

## Step 3 (boxes 4 and 5): Make the connection {#step-connect}

Workbench does not know yet which server to talk to, or as which user. You tell it once, and it remembers this under a name: a **connection**.

### Screen 1: Welcome to MySQL Workbench

[![the first window of Workbench](../assets/images/get-started/gs-my-26-wb-first.png){ width="690" }](../assets/images/get-started/gs-my-26-wb-first.png)

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.* *Click the picture to see it larger.*

| Part | What it is |
|:-:|---|
| **A** | the list of connections: still empty |
| **B** | the small **+** in the line *Database Connections*: press it |

### Screen 2: The connection

[![the connection form](../assets/images/get-started/gs-my-27-wb-connection.png){ width="690" }](../assets/images/get-started/gs-my-27-wb-connection.png)

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.* *Click the picture to see it larger.*

| Part | What it is |
|:-:|---|
| **A** | **Caption**: a name for you. Type `My MySQL`. (The description beside it is free.) |
| **B** | **Connection Method**: `mysql`. Keep it |
| **C** | **User Name**: type `root` |
| **D** | **Host Name**: `localhost`, which means *this computer*. Keep it |
| **E** | **Port**: `3306`, the number from the Configurator. Keep it |
| **F** | Factor 2 and Factor 3: more kinds of password; leave them at None |
| **G** | **Test Connection**: press this first |
| **H** | **OK**: only after the test succeeded |

### Screen 3: The password

![the password window](../assets/images/get-started/gs-my-28-wb-password.png){ width="480" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | root's password, the one you wrote down |
| **B** | **OK** |

- ⚠️ **Watch out:** does this window come back empty? Then the password was [wrong](mysql-when-things-go-wrong.md#p-my-1045). Type it again, slowly.

### Screen 4: Save the password?

![the question about saving the password](../assets/images/get-started/gs-my-29-wb-save-password.png){ width="480" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **No**: Workbench asks for it again. Best on a computer that others use too |
| **B** | **Yes**: Workbench remembers it. Only on your own computer |
| **C** | **Never**: don't save it, and don't ask again |

### Screen 5: The test

![the message of the test](../assets/images/get-started/gs-my-29b-wb-succeeded.png){ width="640" }

*A real screen of MySQL Workbench 26.10 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Connection test succeeded.** The message is small, at the bottom right |
| **B** | now press **OK** |

- 👀 **You should now see:** *My MySQL* in the list of connections. Double-click it: the place for typing opens. Go on to [The window of MySQL Workbench](mysql-workbench.md).

*Problem at this step?* [Access denied](mysql-when-things-go-wrong.md#p-my-1045)

*Problem at this step?* [Can't connect to MySQL server](mysql-when-things-go-wrong.md#p-my-2003)

## Do's and don'ts {#dos-and-donts}

| ✅ Do | ❌ Don't |
|---|---|
| Install the server first | install Workbench and expect it to work alone |
| Download only from **dev.mysql.com** | take it from another site |
| Test the connection before **OK** | guess the password again and again: look at your paper |
| Say **No** to saving the password on a shared computer | save it on a school computer |

---

*MySQL is a trademark of Oracle Corporation. This book is not connected with Oracle.*
