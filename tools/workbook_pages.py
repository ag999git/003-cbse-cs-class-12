"""The practical workbook pages of the Class XII book (Part D, Chapter 14; plan part-d-online-plan-v1.md, 3.1, step 5a;
31 Dec 2026), made from the Class XI generator: the start page and one page for each of the 39 entries (the 15
programs of Table 14.2, 9 more, 6 case programs, the SQL sets S1-S5 and the Python-MySQL programs C1-C4).
The entries and their fields come from book/assets/javascripts/workbook.js (read here with node), so the pages and the
script cannot disagree. The case programs' data, tasks and check values come from the project folder
(01-chapters/ch14-practical-file/tools/online/case_programs_v1.json, worked out there by model programs that are never
published). Run: py -3.12 -X utf8 tools/workbook_pages.py"""
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'book' / 'practical' / '014-practical-file' / 'workbook'
JS = ROOT / 'book' / 'assets' / 'javascripts' / 'workbook.js'
CASES = ROOT.parents[1] / '01-chapters' / 'ch14-practical-file' / 'tools' / 'online' / 'case_programs_v1.json'

progs = json.loads(subprocess.run(['node', '-e', "console.log(JSON.stringify(require(process.argv[1]).PROGRAMS))",
                                   str(JS)], capture_output=True, text=True, check=True).stdout)
cases = {c['id']: c for c in json.loads(CASES.read_text(encoding='utf-8'))}

# Hints: how to begin, never the program. Each names the idea, not the code.
HINTS = {
    't01': 'Read the file one line at a time with a `for` loop over the file object; `split()` turns a line into its words, and `"#".join()` or `print(…, end="#")` puts the marks between them. Decide what the last word of a line should end with.',
    't02': 'Four counters, all 0, and one loop over every character of `read()`. For each character ask first: is it a letter at all (`isalpha()`)? Only a letter can be a vowel or a consonant. The capital and small tests are separate questions.',
    't03': 'Two files are open at once: one in `"r"`, one in `"w"`. Each line that has no `a` is written to the second file as it is, with its own line end. Decide whether a capital `A` counts, and say so in a comment.',
    't04': 'First a function that writes the records with `pickle.dump()`, one record at a time, in `"wb"` or `"ab"`. The search loads them back one by one until `EOFError`; a flag that starts `False` remembers whether the roll number was met.',
    't05': 'A record cannot be changed where it lies in the file. Load every record into a list, change the marks of the one that matches, then write the whole list back with `"wb"`. Keep a flag, so that a roll number that is not there gives a message and the file stays as it was.',
    't06': '`random.randint(1, 6)` gives one throw, and both 1 and 6 can come. A `while` loop throws again as long as the user answers `y`. A list of seven counters, places 0 to 6, lets each face be its own place.',
    't07': 'An empty list is the stack, and its end is the top: `append()` pushes and `pop()` pops. One function for each operation, and a menu loop that calls them. What must `pop` do when the stack is empty?',
    't08': 'Write the rows with `csv.writer()` and `writerow()`, opening the file with `newline=""`. To search, `csv.reader()` gives each row as a list of strings: compare its first item with the user id, and print the second.',
    't09': 'Two functions, as the paper asks them: `push` goes through the dictionary and pushes each key whose value passes the test; `pop` pops and prints until the list is empty, then prints that it is empty. Which list method takes the top item?',
    't10': '`csv.reader()` gives the header first: take it out with `next()` before the loop. Each value is a string, so the amount must become a number before it is added. One counter and one total, both 0 before the loop.',
    't11': 'Load the records one by one in a `try` block until `EOFError`, test each, and print the ones that pass. A counter tells you at the end whether none passed. What does `pickle.load()` do on an empty file?',
    't12': 'One function, one job: it takes the list as its parameter and **returns** its answer; the call prints it. Start the total or the count at 0, and the new list empty, before the loop.',
    't13': 'Put only the risky lines in `try`: the two `input()` lines and the division. One `except` for each error you expect (`ValueError`, `ZeroDivisionError`), `else` for the share, `finally` for the closing line.',
    't14': 'Section 14.2 of the book has this program in full, as the model entry. Write it again yourself, then add two more functions: one that adds a product, and one that changes the price of a product, each with a message when the code is not right. When yours run, compare them with [Program 14 with two more tasks](../program-14-two-more-tasks.md).',
    't15': 'Every task is one or two lines on the same string: `len()`, `split()`, an index, `int()`, a loop with `isalpha()` and `isdigit()`, `startswith()`. Write the number of each task in a comment above its lines. When your entry is finished, compare it with [Program 15 in full](../program-15-in-full.md).',
    'm16': 'Read the words of the whole file, then compare each with the user\'s word. Decide first whether `Kurta.` and `kurta` should count: `strip(".,")` and `lower()` make the two sides alike.',
    'm17': 'Keep the longest line so far and its number, as you go through the lines with a counter. `len()` counts the line end too: `rstrip("\\n")` before you measure. Which line wins when two are equally long?',
    'm18': 'Mode `"ab"` adds to the end of a binary file, and makes the file if it is not there. To report, open it again in `"rb"` and load until `EOFError`, counting and adding as you go.',
    'm19': 'One file open for reading and one for writing, both with `csv`. Write the header to the new file once, then only the rows whose price, turned into a number, is above the limit.',
    'm20': 'The header is the first `writerow()`. To show the rows, skip the header with `next()`, then print each row\'s fields in columns: an f-string with widths such as `{name:<12}` keeps them in line.',
    'm21': 'Push every character of the string, then pop until the stack is empty, joining the characters as they come off. The last one pushed comes off first: that is the whole idea of the program.',
    'm22': 'A loop over the list pushes the numbers that pass `% 2 == 0`; a second loop pops and prints until the list is empty. Is 0 even? What should the program print when nothing was pushed?',
    'm23': 'The default value goes in the header, after the parameters that have none. Call the function three ways: with one argument, with two, and with the rate named, `gst=12`. The function returns; the caller prints.',
    'm24': 'Open the file inside `try`; `except FileNotFoundError` gives your own message instead of Python\'s. The line count goes in `else`, which runs only when the file opened.',
    'k25': 'The two tuples go together: the item at a position belongs with the price at the same position, so one loop over `range(len(names))` serves both. Task 6 is meant to fail: write what Python says, and why.',
    'k26': 'The value of each code is a list: position 0 the name, 1 the department, 2 the pay. Write that down before you start. A dictionary of counters, filled with `get(…, 0) + 1`, counts the departments.',
    'k27': 'Count the sizes in a dictionary first: tasks 3 and 7 then need one line each. Task 5 has its own order of sizes, so go through that order, not through the list. Task 6 makes a new list, so `sizes` is not changed.',
    'k28': 'Day 1 is at position 0: every day\'s number is its position plus 1. Two slices give the two weeks. A rise is the footfall of a day less that of the day before, so the loop starts at the second day.',
    'k29': 'Split the coupon first and give the three parts names; most tasks then use one part. The discount is the part after `FEST`: a slice, then `int()`. Task 8 tests the shape of a coupon, not this one coupon.',
    'k30': '`split("@")` gives the user name and the domain; most tasks use one of them. The hidden ID keeps the first letter and puts one `*` for each letter after it. Task 7 counts the `@` signs before it splits.',
    's1': 'Section 14.3 of the book works this set in full, query by query, with every output. Make your own student table with your own rows, and write a query for each command the syllabus names, in its order; run `SELECT *` after every change, so the output shows what changed.',
    's2': 'Choose one of [the five sets of Chapter 11 online](../../../unit-3/020-ch11-sql-1/report-file-sets.md), or make one like it for a table of your own. Put the `CREATE TABLE` and the `INSERT` statements in part C, then each query with its output: copy MySQL\'s output from the screen, never from the page.',
    's3': 'Choose another of [the five sets](../../../unit-3/020-ch11-sql-1/report-file-sets.md), on a different kind of table from your set S2, so the two sets do not repeat each other. Include one query that finds no row, and one with `NULL`.',
    's4': 'Choose one of [the five two-table sets of Chapter 12 online](../../../unit-3/030-ch12-sql-2/report-file-sets.md). Show both tables in part C. A join needs its condition: write `WHERE A.key = B.key` first, then the rest of the condition after `AND`.',
    's5': 'Choose another of [the two-table sets](../../../unit-3/030-ch12-sql-2/report-file-sets.md). Include `GROUP BY` with an aggregate, `HAVING`, and a natural join, and say in part D what each query must find.',
    'c1': '[Chapter 13 online](../../../unit-3/040-ch13-python-with-mysql/report-file-programs.md), Program 1, works this program: read it, close it, and write your own on a table of your own. `fetchall()` gives a list of tuples; `fetchone()` gives one tuple, or `None` when nothing matches.',
    'c2': 'Put `%s` in the query for each value and give the values as a tuple to `execute()`, or build the query with `format()`: [Chapter 13 online](../../../unit-3/040-ch13-python-with-mysql/report-file-programs.md) shows both. Nothing is saved until `commit()`. Show the table before and after in parts C and F.',
    'c3': '`UPDATE … WHERE key = %s`, then `commit()`, as in [Chapter 13 online](../../../unit-3/040-ch13-python-with-mysql/report-file-programs.md). `cursor.rowcount` tells how many rows changed: 0 means the key was not there, and the program should say so.',
    'c4': 'Show the row first and ask the user to confirm with `y` (the delete program of [Chapter 13 online](../../../unit-3/040-ch13-python-with-mysql/report-file-programs.md)). Then `DELETE … WHERE key = %s` and `commit()`; `rowcount` says whether a row went. Write `your_password` in `connect()` before you print the program.',
}

HEAD = ('*The practical workbook · Chapter 14 · {label}. Type your own work in the boxes below: it is saved in this '
        'browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the '
        '[start page](index.md).*')


def label(p):
    return {'sql': f"SQL set {p['num']}", 'conn': f"Python–MySQL program {p['num']}"}.get(p['group'],
                                                                                         f"Program {p['num']}")


def page(p):
    c = cases.get(p['id'])
    case_part = ''
    if c:
        data = '\n'.join(c['data'])
        tasks = '\n'.join(f'{i}. {t}' for i, t in enumerate(c['tasks'], 1))
        checks = '\n'.join(f'    {i}. {k}' for i, k in enumerate(c['checks'], 1))
        case_part = f"""## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
{data}
```

{tasks}

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

{checks}

"""
    sql = p['group'] == 'sql'
    tail = ('*Your file shows only what you type here, never a model answer: the examiner wants your own '
            + ('queries, run in MySQL' if sql else 'program') + ', and the viva will ask you about '
            + ('them' if sql else 'it') + '.*')
    return f"""# {label(p)}: {p['short']}

{HEAD.format(label=label(p))}

<div class="wb-aim" data-wb="{p['id']}" markdown="0"></div>

{case_part}**Before you start.** {HINTS[p['id']]}

## Your entry, parts A to H

<div class="wb-entry" data-wb="{p['id']}" markdown="0"></div>

{tail}
"""


INDEX = """# The practical workbook

*Chapter 14 · The online form of your report file (7 marks of the practical examination): every entry of Table 14.2 of the book, 15 programs, 5 SQL sets and 4 Python–MySQL programs, and 15 more programs to choose from, 6 of them case programs, the shape many schools now set.*

**How it works.** Each entry has its own page: the aim, the inputs to test it with (a normal one, a boundary one and a wrong or unusual one), where the book works it, a hint that never gives the program, and boxes for the parts of an entry (Table 14.3 of the book): **B** the aim in your own words, **C** the input and output, **D** the steps, **E** the program, **F** the output of real runs, **G** what you learnt. An SQL set has the same parts, with the table in C, the queries in E and MySQL's output in F; a Python–MySQL program shows the table before the run in C and after it in F. Part **A**, the entry's number, title and date, and part **H**, the teacher's remark, are put in by the file. What you type is **saved in this browser only**, as you type: there is no sign-in, and nothing is sent to any website. **Print my file** below makes your file: a cover, a certificate page, an index with the columns of Table 14.4 in three parts (Python, SQL, Python–MySQL) and one entry for each one you wrote; in the print window choose *Save as PDF* to keep it as a PDF, or a printer to print it.

**Three things to know.**

- **Another computer or browser does not see your work.** Press **Export my work** to save a small file (my-practical-file-xii.json), and **Import** it on the other computer.
- **Clearing the browser's history and site data deletes your work.** Export a copy now and then.
- **Ask your teacher first** whether your school wants the file handwritten or printed. If handwritten, use these pages to plan and test each entry, then copy it neatly into your file; the [file template](../file-template.md) gives the blank pages.

**Copy no program from anywhere, this book included.** The hints say how to begin; the program must be yours, because the examiner may ask you to change a line of it in front of them (section 14.5 of the book).

<div class="wb-start" markdown="0"></div>
"""

PAGES = """title: "The practical workbook"
nav:
  - index.md
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'index.md').write_text(INDEX, encoding='utf-8')
    names = []
    assert len(progs) == 39, len(progs)
    assert set(cases) == {p['id'] for p in progs if p['group'] == 'case'} | {'t15'}, 'a case without its data'
    for p in progs:
        assert p['id'] in HINTS, p['id']
        assert '```' not in HINTS[p['id']], 'a hint must not hold a program'
        (OUT / (p['page'] + '.md')).write_text(page(p), encoding='utf-8')
        names.append(p['page'] + '.md')
    assert set(HINTS) == {p['id'] for p in progs}, 'a hint for an entry that is not there'
    for f in OUT.glob('*.md'):                                          # pages of entries no longer listed
        if f.name != 'index.md' and f.name not in names:
            f.unlink()
            print('removed', f.name)
    (OUT / '.pages').write_text(PAGES + ''.join(f'  - {n}\n' for n in names), encoding='utf-8')
    for f in OUT.glob('*.md'):
        t = f.read_text(encoding='utf-8')
        assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', t), f
        assert not re.search(r'\b(?:OD|PD|K14|L14|MP1|G)-\d+\b', t), f   # no internal codes
        assert 'eval(' not in t, f
        for block in re.findall(r'```python\n(.*?)```', t, re.S):
            assert all(len(x) <= 72 for x in block.splitlines()), (f, block)
    print(len(names), 'entry pages and the start page in', OUT)


main()
