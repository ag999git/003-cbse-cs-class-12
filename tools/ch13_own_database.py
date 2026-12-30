"""The page Make your own database (O13-3), 30 Dec 2026. Every statement and program is run while the page is made.
Run from the repository root:  py -3.12 -X utf8 tools/ch13_own_database.py"""
import ch13_common as C
from ch13_common import R, box, code, download, head, make, ok, program, run, sql, table, write

CONNECT = '''import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="MyList")
cur = con.cursor()'''
SHOW_FILMS = f'''# show my films
{CONNECT}
query = "SELECT * FROM FILM"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row[0], row[1], row[2], "minutes")
con.close()'''
SONGS = f'''# make the table SONG, add two songs, and show them
{CONNECT}

# 1. make the table
query = "CREATE TABLE SONG (SongID INT PRIMARY KEY, " \\
    "Title VARCHAR(30), Minutes INT)"
cur.execute(query)

# 2. add two rows, and keep them
query = "INSERT INTO SONG VALUES (1, 'Morning Rain', 4)"
cur.execute(query)
query = "INSERT INTO SONG VALUES (2, 'Paper Boats', 3)"
cur.execute(query)
con.commit()

# 3. show the table
query = "SELECT * FROM SONG"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row)
con.close()'''
SHOW_SONGS = f'''# show my songs
{CONNECT}
query = "SELECT * FROM SONG"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row)
con.close()'''


def page(srv):
    srv.fresh('DROP DATABASE IF EXISTS MyList;')
    db = ['store']

    def step(q):
        kind, out, now = R.run(q, db[0], True)
        ok(kind == 'output', (q, out))
        db[0] = now
        return sql(q) + (box(out) if out else '')

    t = head('Make your own database', '13.2', 'The book works with a clothing store. Your own programs can work with anything: '
             'films, books, the players of your team. Here you make a small database of your own, and use it from Python.')
    t += '''**Before you start:** Python and MySQL can talk to each other ([the test program](../../get-started/connect-python-to-mysql.md#step-test) prints `Connected: True`).

Our example is a list of films, in a new database called `MyList`. There are two ways to make a table in it:

| | Way 1 | Way 2 |
|---|---|---|
| Who makes the table? | you, at the `mysql>` prompt, as in Chapter 11 | a Python program |
| What you need to know | sections 13.1 to 13.3 | also `commit()`, section 13.4 |
| Best for | your first table | seeing that Python can send **every** SQL statement |

Begin with way 1. Both use the same database.

## Way 1: make the table at the prompt, use it from Python {#way-1}

**Step 1. Make the database, once.** Open **MySQL 8.4 Command Line Client**, log in, and type:

'''
    t += step('CREATE DATABASE MyList;') + 'Now say that you want to work in it. MySQL answers `Database changed`.\n\n' + sql('USE MyList;')
    kind, out, now = R.run('USE MyList;', db[0], True)
    ok(now and now.lower() == 'mylist', (kind, out, now))
    db[0] = now
    t += '**Step 2. Make the table.** Before you type, decide on the columns and their types, and choose the primary key: the column in which no two rows may be the same.\n\n'
    t += step('CREATE TABLE FILM (\n  FilmID INT PRIMARY KEY,\n  Title VARCHAR(30),\n  Minutes INT);')
    t += '**Step 3. Put in some rows.**\n\n'
    t += step("INSERT INTO FILM VALUES (1, 'The Lost Kite', 95);")
    t += step("INSERT INTO FILM VALUES (2, 'Night Train', 110);")
    t += step('SELECT * FROM FILM;')
    t += '''**Step 4. Now Python.** Download ''' + download('show_films.py', SHOW_FILMS) + ''', write your password into it, and run it in IDLE. It has the same steps as the program for the store. What changes is the name after `database=`, the query, and what is printed.

'''
    t += program(SHOW_FILMS)
    ok(run(SHOW_FILMS) == ['1 The Lost Kite 95 minutes', '2 Night Train 110 minutes'], 'films')
    t += '''- 👀 **The data is not in your Python file.** It is in MySQL. Close IDLE, switch the computer off, run the program tomorrow: the films are still there.
- ✅ **Try this:** add a third film at the prompt. Then run the Python program again, without changing it.

## Way 2: one Python program does it all {#way-2}

`cur.execute()` can send **every** SQL statement, not only `SELECT`. So a program can also make the table. This one makes a table of songs in the same database, adds two songs, keeps them with `commit()`, and shows them.

Read this part after section 13.4. Download ''' + download('make_songs.py', SONGS) + ''', write your password into it, and run it **once**.

'''
    t += program(SONGS, changes=True)
    again = run(SONGS, kind='error')
    ok('1050' in again[-1] and 'already exists' in again[-1], again)
    msg = again[-1].split(': ', 1)[1]
    t += '''**The three parts of the program:**

| Part | What it does | Must it be kept with `commit()`? |
|---|---|---|
| 1 | `CREATE TABLE` makes an empty table | no: MySQL keeps a new table at once |
| 2 | `INSERT` adds two rows | **yes**: one `commit()` after both |
| 3 | `SELECT` brings the rows back | no: nothing is changed |

'''
    t += f'''**Run it a second time, on purpose.** The last line of the message ends with:

```text
{msg}
```

That is correct: the table is there already. A table is made **once**; after that, your programs only use it. To see your songs again, run ''' + download('show_songs.py', SHOW_SONGS) + ''', which has only the third part:

'''
    t += program(SHOW_SONGS)
    ok(run(SHOW_SONGS) == ["(1, 'Morning Rain', 4)", "(2, 'Paper Boats', 3)"], 'songs')
    # what the table of "kept" says: a table made without commit() stays, a row added without commit() does not
    T = f'{CONNECT}\ncur.execute("CREATE TABLE T (N INT)")\ncon.close()'
    run(T, changes=True)
    run(f'{CONNECT}\ncur.execute("INSERT INTO T VALUES (1)")\ncon.close()', changes=False)
    # why the database must exist first
    bad = run(SHOW_FILMS.replace('MyList', 'MyLists'), kind='error')
    ok('1049' in bad[-1] and "Unknown database 'mylists'" in bad[-1], bad)
    t += '''## Now your own {#your-own}

Choose something that you like, and change four things:

| | In our example | Some ideas |
|---|---|---|
| the table | `FILM` | `BOOK`, `PLAYER`, `RECIPE`, `PLANT` |
| the primary key | `FilmID` | `BookNo`, `ShirtNo`, `RecipeID`, `PlantID` |
| a text column | `Title VARCHAR(30)` | `Author VARCHAR(25)`, `PName VARCHAR(20)` |
| a number or a date | `Minutes INT` | `Price INT`, `Goals INT`, `Planted DATE` |

Five questions before you type:

1. What is one row? (One film.)
2. Which column is different in every row? That is the primary key.
3. Which type fits each column? Text in `VARCHAR`, whole numbers in `INT`, dates in `DATE`.
4. How long is the longest text? Make `VARCHAR` a little longer.
5. Which question should the table answer? Then you know which columns you need.

Then make the table, by way 1 or way 2.

- ✅ **Do:** begin with two or three columns and two or three rows. When the program works, add more.
- 👀 **For your project:** a table made in this way is a good beginning. The practical examination also has a project that uses what you have learnt.

## If things go wrong {#if-things-go-wrong}

| The last line has | It means | Do this |
|---|---|---|
| `1049 … Unknown database 'mylists'` | there is no database of this name | compare with `SHOW DATABASES;`. The database must be there **before** Python connects |
| `1050 … Table 'song' already exists` | the table was made before | run the program that only shows the rows |
| `1062 … Duplicate entry '1' for key 'film.PRIMARY'` | a row with this primary key is there already | give the new row another number |

'''
    k, out, _ = R.run("INSERT INTO FILM VALUES (1, 'Again', 90);", db[0], True)
    ok(k == 'error' and "Duplicate entry '1' for key 'film.PRIMARY'" in ' '.join(out), out)
    t += 'Other messages: [Connect Python to MySQL: if things go wrong](../../get-started/connect-python-to-mysql.md#if-things-go-wrong)\n'
    write('make-your-own-database.md', t)


make({'own': page})
