# Online for 11.3: database commands

*Chapter 11 · section 11.3. Ten short tasks. Write each command on paper, open the answer, and compare letter by letter.*

## Practice: ten tasks with databases

The tasks follow each other: what you made in one is there in the next.

**1.** Make a database with the name `School`.

??? success "Answer"

    ```sql
    CREATE DATABASE School;
    ```

    ```text
    Query OK, 1 row affected
    ```

    `CREATE`, then what is made, then its name.

**2.** Make a second one for the library, with the name `Library`.

??? success "Answer"

    ```sql
    CREATE DATABASE Library;
    ```

    ```text
    Query OK, 1 row affected
    ```

    One MySQL can hold many databases.

**3.** Show the names of all databases.

??? success "Answer"

    ```sql
    SHOW DATABASES;
    ```

    ```text
    +--------------------+
    | Database           |
    +--------------------+
    | information_schema |
    | library            |
    | mysql              |
    | performance_schema |
    | school             |
    | sys                |
    +--------------------+
    ```

    `DATABASES` with an S: you ask for all of them. The names you did not make belong to MySQL.

**4.** You want to work with the tables of `School`. Go into it.

??? success "Answer"

    ```sql
    USE School;
    ```

    Only `USE` and the name. `USE DATABASE School;` is wrong.

**5.** Which tables does it have?

??? success "Answer"

    ```sql
    SHOW TABLES;
    ```

    ```text
    Empty set
    ```

    None yet, so MySQL answers `Empty set`. That is not an error.

**6.** Change over to `Library`.

??? success "Answer"

    ```sql
    USE Library;
    ```

    You need not leave `School` first. One database is in use at a time.

**7.** Make a database for the project **My Shop**.

??? success "Answer"

    ```sql
    CREATE DATABASE My_Shop;
    ```

    ```text
    Query OK, 1 row affected
    ```

    A name has no space. `MyShop` is right too.

**8.** The library project is over. Remove its database.

??? success "Answer"

    ```sql
    DROP DATABASE Library;
    ```

    ```text
    Query OK, 0 rows affected
    ```

    `DROP`, not `DELETE`. Everything in it goes, and MySQL does not ask first.

**9.** Look whether it has gone.

??? success "Answer"

    ```sql
    SHOW DATABASES;
    ```

    ```text
    +--------------------+
    | Database           |
    +--------------------+
    | information_schema |
    | my_shop            |
    | mysql              |
    | performance_schema |
    | school             |
    | sys                |
    +--------------------+
    ```

    `library` is no longer in the list.

**10.** Your friend has filled `School` with test tables. You want it empty again, under the same name, and ready to work in.

??? success "Answer"

    ```sql
    DROP DATABASE School;
    CREATE DATABASE School;
    USE School;
    ```

    Three commands. `CREATE` alone would fail: `database exists`. And after `DROP` no database is in use, so `USE` is needed again.

## The small things that cost marks

| Wrong | Right | Why |
|---|---|---|
| `SHOW DATABASE;` | `SHOW DATABASES;` | you list all of them |
| `USE DATABASE Store;` | `USE Store;` | only the name follows `USE` |
| `DELETE DATABASE Store;` | `DROP DATABASE Store;` | `DELETE` removes only rows |
| `CREATE Store;` | `CREATE DATABASE Store;` | MySQL must know what to make |
| `DROP DATABASE;` | `DROP DATABASE Store;` | it must know which one |

---

*Every command on this page was run in MySQL 8.4, and every result is what MySQL printed.*
