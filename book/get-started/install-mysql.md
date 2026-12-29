---
syllabus_note: "Setting up MySQL for your practical work. The set-up is not asked in the theory paper; SQL itself is."
---
# Install MySQL on Windows, step by step

*Get started. About 30 minutes, an internet connection and about 1 GB of free space. Every screen is shown here, in order, with what to press and why.*

!!! abstract "The whole flow"

    ![The whole flow](../assets/images/get-started/gs-flow-mysql-install.png){ width="380" }

    The numbers in the circles are the flowchart's box numbers (Start is box 1). Each step below says its box:

    1. **Box 2** → [Step 1: Download the installer](#step-download)
    2. **Box 3** → [Step 2: Run the installer](#step-install)
    3. **Box 4** → [Step 3: Run the Configurator](#step-configure)
    4. **Box 5** → [Step 4: Check that it works](#step-check)

    **Something went wrong?** [MySQL: when things go wrong](mysql-when-things-go-wrong.md)

**Before you start.** Windows 10 or 11 (64-bit) · permission to install programs on this computer · a pen and paper for one password. On a Mac or Linux? See [Mac and Linux](#mac-linux). Not sure whether you need this? See [Where will I type SQL?](where-will-i-type-sql.md)

**Why two parts?** The *installer* copies the program to your computer. The *Configurator* then sets it up: it makes the place for the databases, asks for a password and starts the server. MySQL works only after **both** are finished.

## Step 1 (box 2): Download the installer {#step-download}

Open **[dev.mysql.com/downloads/mysql/8.4.html](https://dev.mysql.com/downloads/mysql/8.4.html)**.

![the download page](../assets/images/get-started/gs-my-01-download.png){ width="560" }

*The real page on 29 December 2026; the numbers and the look may have changed since.*

| Part | What it is |
|:-:|---|
| **A** | the version: choose one that begins with **8.4** and has **LTS** beside it. LTS means *long-term support*: this version is repaired for years and does not change its ways |
| **B** | the operating system: **Microsoft Windows** |
| **C** | **MSI Installer**, about 130 MB: press this **Download** |
| **D** | ZIP Archive: the same program without an installer; not for you |

The next page asks you to log in. You need not.

![the page that offers an account](../assets/images/get-started/gs-my-02-no-account.png){ width="560" }

*The real page on 29 December 2026; the numbers and the look may have changed since.*

| Part | What it is |
|:-:|---|
| **A** | Login and Sign Up: an Oracle account is **not** needed |
| **B** | **No thanks, just start my download**: press this small line |

- ✅ **Do:** look at the address bar. It must begin with **dev.mysql.com**.
- ❌ **Don't** take the file from another site or from an advertisement above the search results.
- ⚠️ **Watch out:** a newer version than 8.4 may be offered first. This guide and the book's outputs were made with 8.4.
- 👀 **You should now see:** a file like `mysql-8.4.13.1-winx64.msi` in your Downloads folder. The last numbers may be higher.

*Problem at this step?* [The download breaks off or is blocked](mysql-when-things-go-wrong.md#p-my-download)

## Step 2 (box 3): Run the installer {#step-install}

Double-click the file you downloaded.

### Screen 1: Welcome

![the welcome screen](../assets/images/get-started/gs-my-03-welcome.png){ width="560" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Next**: press it |

### Screen 2: The licence

![the licence screen](../assets/images/get-started/gs-my-04-licence.png){ width="560" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | tick **I accept the terms in the License Agreement** |
| **B** | **Next** works only after the tick |

### Screen 3: Setup type

![the setup type screen](../assets/images/get-started/gs-my-05-setup-type.png){ width="560" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Typical**: the server and the `mysql>` prompt. Press this |
| **B** | Custom: you choose the parts and the folder; for experts |
| **C** | Complete: also parts for programmers; it only takes more space |

- ⚠️ **Watch out:** **Next** is grey on this screen. The choice itself, **Typical**, is the button.

### Screen 4: Ready to install

![the ready screen](../assets/images/get-started/gs-my-06-ready.png){ width="560" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Install**. The small shield means that Windows will ask for permission |

Now the whole screen goes darker and Windows asks:

![the permission window of Windows](../assets/images/get-started/gs-my-19-permission.png){ width="420" }

*A simplified drawing; your screen may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the publisher must be **Oracle America, Inc.** |
| **B** | then press **Yes** |

- ❌ **Don't** press Yes if the publisher is *Unknown* or another name. Press No, delete the file and go back to [Step 1](#step-download).
- ⚠️ **Watch out:** if nothing seems to happen, look at the taskbar at the bottom of the screen: the question may be waiting there.

*Problem at this step?* [Windows asks for an administrator's password](mysql-when-things-go-wrong.md#p-my-admin)

### Screen 5: Installing

![the progress screen](../assets/images/get-started/gs-my-07-installing.png){ width="560" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | what is being done now; wait until the bar is full |

- ❌ **Don't** press Cancel or switch the computer off while the bar moves.

### Screen 6: Completed

![the last screen of the installer](../assets/images/get-started/gs-my-08-completed.png){ width="560" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | leave **Run MySQL Configurator** ticked |
| **B** | **Finish**: the Configurator opens (Windows asks for permission again: **Yes**) |

- 👀 **You should now see:** the first screen of the Configurator, in the next step.
- ⚠️ **Watch out:** MySQL is copied now, but it does not work yet. Closed the Configurator by mistake? Open it from the Start menu: type **MySQL Configurator**.

*Problem at this step?* [It asks for "Visual C++"](mysql-when-things-go-wrong.md#p-my-vcredist)

## Step 3 (box 4): Run the Configurator {#step-configure}

### Screen 1: Welcome

![the welcome screen of the Configurator](../assets/images/get-started/gs-my-09-conf-welcome.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the list of screens; the blue line shows where you are |
| **B** | **Next** |

### Screen 2: Data Directory

![the data directory screen](../assets/images/get-started/gs-my-10-conf-data.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the folder in which MySQL will keep your databases. Change nothing; press **Next** |

### Screen 3: Type and Networking

![the networking screen](../assets/images/get-started/gs-my-11-conf-network.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Development Computer**: MySQL takes only a little memory, because the computer is also used for other work. Keep it |
| **B** | the **port**, 3306: the number at which the server listens for programs. Keep it |
| **C** | **Open Windows Firewall ports for network access**: **untick it.** With the tick, other computers of the network could reach your MySQL. You work on your own computer only |
| **D** | Named Pipe and Shared Memory: leave both empty |
| **E** | Show Advanced and Logging Options: leave it empty |

- ✅ **Do:** remove the tick at **C**. It is there when the screen opens.
- ⚠️ **Watch out:** a red sign beside the port and a grey **Next** mean that another program already uses 3306.

*Problem at this step?* [The port 3306 is already in use](mysql-when-things-go-wrong.md#p-my-port)

### Screen 4: Accounts and Roles (the password) {#password}

This is the most important screen. MySQL makes one user, called **root**, who may do everything. You choose root's password here.

![the password screen](../assets/images/get-started/gs-my-12-conf-password.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the password for **root**. The red sign goes away when the password is accepted. MySQL also says how strong it is, for example *Medium* |
| **B** | the same password once more |
| **C** | Add User: not needed |

- ✅ **Do:** write the password on paper **before** you press Next, exactly as you typed it, with capitals and small letters. You need it every time you open MySQL.
- ❌ **Don't** use a password that you use anywhere else, such as for your e-mail.
- ⚠️ **Watch out:** look at the Caps Lock key first. You see only dots, so you would not notice capitals.

### Screen 5: Windows Service

A *service* is a program that Windows runs in the background, without a window. The MySQL server is one.

![the Windows service screen](../assets/images/get-started/gs-my-13-conf-service.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Configure MySQL Server as a Windows Service**: keep the tick |
| **B** | the name of the service, **MySQL84**. You will look for this name if MySQL does not answer one day |
| **C** | **Start the MySQL Server at System Startup**: with the tick, MySQL is ready whenever the computer is on. Keep it |
| **D** | **Standard System Account**: keep it |

### Screen 6: Server File Permissions

![the file permissions screen](../assets/images/get-started/gs-my-14-conf-permissions.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Yes, grant full access …**: only MySQL and the computer's administrators may open the database files. Keep it |
| **B** | the other two are for experts |

### Screen 7: Sample Databases

![the sample databases screen](../assets/images/get-started/gs-my-15-conf-samples.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | two practice databases of MySQL. Leave both empty: this book uses its own store |

### Screen 8: Apply Configuration

![the apply screen before](../assets/images/get-started/gs-my-16-conf-apply.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | the list of what will be done |
| **B** | **Execute**: press it. Only now does the work begin |

Wait. The circles turn green one after the other; *Initializing database* takes the longest.

![the apply screen after](../assets/images/get-started/gs-my-17-conf-applied.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | every line has a green tick |
| **B** | **The configuration … was successful** |
| **C** | **Next** |

- ❌ **Don't** close this window while a line is still working.

*Problem at this step?* [A line has a red cross](mysql-when-things-go-wrong.md#p-my-red-cross)

### Screen 9: Configuration Complete

![the last screen of the Configurator](../assets/images/get-started/gs-my-18-conf-complete.png){ width="640" }

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.*

| Part | What it is |
|:-:|---|
| **A** | **Finish**. MySQL is running now |

## Step 4 (box 5): Check that it works {#step-check}

1. Open the Start menu and type **MySQL 8.4 Command Line Client**. Open it.
2. A black window asks `Enter password:`. Type your password and press Enter.

[![the first prompt](../assets/images/get-started/gs-my-30-first-prompt.png){ width="690" }](../assets/images/get-started/gs-my-30-first-prompt.png)

*A real screen of MySQL 8.4.13 on Windows 10; yours may look a little different.* *Click the picture to see it larger.*

| Part | What it is |
|:-:|---|
| **A** | your password, shown as stars |
| **B** | every statement ends with a semicolon `;` |
| **C** | the **prompt** `mysql>`: MySQL is waiting for you |

- 👀 **You should now see:** `mysql>`. You are ready: go on to [MySQL: the first ten minutes](mysql-first-ten-minutes.md).

*Problem at this step?* [The window closes after the password](mysql-when-things-go-wrong.md#p-my-window-closes)

*Problem at this step?* [Access denied](mysql-when-things-go-wrong.md#p-my-1045)

## All the do's and don'ts in one list {#dos-and-donts}

| ✅ Do | ❌ Don't |
|---|---|
| Download only from **dev.mysql.com** | take the file from another site or an advertisement |
| Choose a version **8.4 LTS**, the **MSI Installer** | choose the ZIP file |
| Check the publisher: **Oracle America, Inc.** | press Yes for an unknown publisher |
| Choose **Typical** | change folders without a reason |
| Untick the firewall line | open MySQL to the whole network |
| Write the password down at once | use a password that you use elsewhere |
| Press **Execute** and wait for every green tick | close a screen while it is working |
| Go on to **Configuration Complete** | stop after the installer: the Configurator is the second half |
| When something fails, read the message and [look it up](mysql-when-things-go-wrong.md) | install a second time on top of the first |
| To remove MySQL, use Windows' **Installed apps** | delete MySQL's folders by hand |

## Mac and Linux (short) {#mac-linux}

These two were not tried for this page; they follow MySQL's own manual.

- **macOS:** on the same download page choose **macOS** and the **DMG** file for your Mac (ARM for Apple's own chips, x86 for Intel). Open it and follow it; it asks for root's password. The server is started and stopped in **System Settings → MySQL**. In the Terminal, type `/usr/local/mysql/bin/mysql -u root -p`. More: [MySQL's page for macOS](https://dev.mysql.com/doc/refman/8.4/en/macos-installation.html).
- **Linux:** the way depends on the kind of Linux: [MySQL's page for Linux](https://dev.mysql.com/doc/refman/8.4/en/linux-installation.html).

## Already have MySQL? {#already}

Type **MySQL** in the Start menu. If you find a **MySQL … Command Line Client**, open it and give the password. If `mysql>` comes, you are ready, even if the version is 8.0. Don't install a second MySQL beside it.

## To read more {#more}

MySQL's own manual, in English and for all kinds of users: [Installing MySQL on Windows](https://dev.mysql.com/doc/refman/8.4/en/windows-installation.html) · [the Configurator](https://dev.mysql.com/doc/refman/8.4/en/mysql-configurator.html).

---

*MySQL is a trademark of Oracle Corporation. This book is not connected with Oracle.*
