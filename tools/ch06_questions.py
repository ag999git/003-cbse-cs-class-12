"""Chapter 6 Binary files and CSV files: the online questions by type (30 Dec 2026; online plan
01-chapters/ch06-binary-and-csv-files/ch06-online-plan-v1.md, section 5, O6-3 approved: 80 questions on 9 pages, and
on the questions index "Change one thing" (9) and the 90-second recall (15)).
Every answer is directly below its question (folded on the pages of programs). Every output, file, record and error is
made here by running Python 3.12 on Windows with the question's file written in a scratch folder, and asserted; in a
multiple-choice question the option marked right is checked against Python and every other option is checked to differ.
No program repeats a program of the book or of the section pages, no code piece of a question repeats one of a printed
question, and no statement repeats a sentence of the book (all checked). Where a question keeps the shape of a printed
question that is itself based on a CBSE paper (its "Based on" line in the book), with new data and a new test, it carries
the same "Based on" line.
Run:  py -3.12 -X utf8 tools/ch06_questions.py   (from the repository folder)."""
import csv
import io
import re

import ch06_common as K
from ch06_common import CUSTOMERS, MD, SALES_CSV, checks, file_box, fold, lined, ok, out_box, run, run_f, table, write

CUST = {'Customers.dat': CUSTOMERS}
SALES = {'Sales.csv': SALES_CSV}
PRINTED = [m.group(1).strip() for m in re.finditer(r'```python \{[^}]*\}\n(.*?)\n```', MD, re.S)]
for _p in K.D.glob('*.md'):          # the programs of the section pages count as printed too
    PRINTED += [m.group(1).strip() for m in re.finditer(r'```python[^\n]*\n(.*?)\n```', _p.read_text(encoding='utf-8'),
                                                         re.S)]
PLAIN = re.sub(r'[`*]', '', MD)
_QLINES = [ln for ln in MD.split('\n') if re.match(r'\((\d)\) |\*\*Q\d+\.\*\*|\*\*\d+\.\*\* |\*\*(Differentiate|Explain|'
                                                   r'Predict)\.\*\*|Assertion|Reason', ln)]
_QLINES += [m.group(1) for m in re.finditer(r'^::: byte label="Quick check"\n(.*?)\n:::', MD, re.S | re.M)]
PRINTED_Q_CODE = {c for ln in _QLINES for c in re.findall(r'`([^`]+)`', ln)
                  if re.search(r'[(\["+/%]', c) and not re.fullmatch(r'[\w.]+\(\)', c) and len(c) > 3
                  and not re.fullmatch(r'"\w+"', c)}   # a plain mode or word in quotes is a word, not code
BASED = {}                           # the printed question -> its "Based on" line (checked in the book)
for _m in re.finditer(r'^\*\*(Q\d+)\.\*\*.*?\nTags: [^\n]*Based on: ([^\n]+)', MD, re.S | re.M):
    BASED.setdefault(_m.group(1), _m.group(2).strip())


def based(q):
    """The "Based on" line of the printed question q, as the book prints it."""
    ok(q in BASED, q)
    return BASED[q]


def new_question(text):
    for c in re.findall(r'`([^`]+)`', text):
        ok(c not in PRINTED_Q_CODE, ('printed question code', c, text))
    return text


def new_program(src):
    s = src.strip()
    ok(all(s != p and not (len(s) > 60 and s in p) for p in PRINTED), s)
    return src


def new_text(t):
    ok(re.sub(r'[`*]', '', t).rstrip('.') not in PLAIN, t)
    return t


def opts(options):
    return ' '.join(f'({chr(97 + i)}) {o}' for i, o in enumerate(options))


def tag(diff, sec, based_on=''):
    return f'*({diff} · {sec}' + (f' · Based on: {based_on}' if based_on else '') + ')*'


def intro(kind, marks, n):
    return (f'# Chapter 6: Binary files and CSV files: {kind} ({n})\n\n*Chapter 6 · Questions (online). {marks} Try '
            'each one first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question '
            'keeps the shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a '
            'question printed in the book. Every binary file was written by one `pickle.dump()` for each record shown; '
            'every program was run on Windows.*\n\n')


def error_of(setup, stmt, files):
    r = run_f(setup + '\n' + stmt + '\n', files)
    return r.msg.split(':')[0] if r.msg else 'ok'


DAY = 'order_id,item,qty,amount\n601,Kurta,1,799\n602,Jeans,2,2598\n603,Kurta,2,1598\n604,Scarf,1,349\n605,Jeans,1,1299\n'


# ------------------------------------------------------------------ 01 multiple choice (12)
def mcq():
    qs = []

    def screen_q(text, src, files, options, right, why, t):
        new_program(src)
        out = run(src, files).out.replace('\n', ' ')
        shown = [o.strip('`') for o in options]
        ok(shown[right] == out, (shown[right], out))
        ok(all(s != out for i, s in enumerate(shown) if i != right))
        qs.append((text, src, files, options, right, why, t))

    modes = ['rb', 'wb+', 'ab+', 'a']
    res = {}
    for m in modes:
        r = run_f(f'import pickle\nwith open("Customers.dat", "{m}") as f:\n    pickle.dump([104, "Nisha", 60], f)\n'
                  '    f.seek(0)\n    print(len(f.read()))\n', CUST, show=['Customers.dat'])
        res[m] = r
    ok(res['rb'].msg.startswith('io.UnsupportedOperation') and res['a'].msg.startswith('TypeError'), res)
    ok(len(res['wb+'].files['Customers.dat']) == 1 and len(res['ab+'].files['Customers.dat']) == 4, 'wb+ ab+')
    qs.append(('`Customers.dat` holds three records. Which mode keeps them, adds a record at the end, and can also read '
               'the file?', '', {}, [f'`"{m}"`' for m in modes], 2,
               '`rb` cannot write (`io.UnsupportedOperation`); `wb+` empties the file first, so only the new record was '
               'left; `a` is a text mode, and `pickle.dump()` stopped with a `TypeError`. `ab+` left four records.',
               tag('M', '6.1')))
    screen_q('What is the output?', 'import pickle\nwith open("T.dat", "wb") as f:\n    pickle.dump((7, "Cap"), f)\n'
             'with open("T.dat", "rb") as f:\n    x = pickle.load(f)\nprint(type(x).__name__)\n', {},
             ['`list`', '`tuple`', '`str`', '`bytes`'], 1, '`pickle` gives back an object of the same type.',
             tag('E', '6.2'))
    screen_q('What is the output?', 'import pickle\nn = 0\nwith open("Customers.dat", "rb") as f:\n    try:\n'
             '        while True:\n            pickle.load(f)\n            n = n + 1\n    except EOFError:\n'
             '        print(n, "loaded")\n', CUST, ['`2 loaded`', '`3 loaded`', '`4 loaded`', '`0 loaded`'], 1,
             'Three `load()` calls work; the fourth raises `EOFError`, and the `except` prints the count.',
             tag('E', '6.2'))
    qs.append(('Which error does `pickle.load()` raise when no record is left in the file?', '', {},
               ['`StopIteration`', '`EOFError`', '`ValueError`', '`FileNotFoundError`'], 1,
               'The reading loop catches it to stop. `StopIteration` is what `next()` raises at the end of a CSV '
               'reader.', tag('E', '6.2')))
    src = 'import pickle\nrec = [104, "Nisha", 60]\nwith open("New.dat", "wb") as f:\n    pickle.dump(f, rec)\n'
    new_program(src)
    r = run_f(src, {})
    ok(r.msg.startswith('TypeError'), r.msg)
    qs.append(('What happens when this program runs?', src, {},
               ['it writes the record', '`TypeError`: the arguments are the wrong way round',
                'it writes the file\'s name', '`EOFError`'], 1,
               f'`dump()` takes the object first and the file second. Here the list was taken as the file, and a list '
               f'cannot be written to: `{r.msg}`.', tag('M', '6.2')))
    qs.append(('Which call writes a whole list of rows to a CSV file at once?', '', {},
               ['`writer.writerow()`', '`writer.writerows()`', '`pickle.dump()`', '`csv.reader()`'], 1,
               '`writerow()` writes one row; `writerows()` one row for each inner list.', tag('E', '6.6')))
    screen_q('`Sales.csv` is the file of section 6.6. What is the output?',
             'import csv\nwith open("Sales.csv", newline="") as f:\n    reader = csv.reader(f)\n    next(reader)\n'
             '    first = next(reader)\nprint(first[2] * 2)\n', SALES, ['`4`', '`22`', '`2`', '`2 2`'], 1,
             'The quantity is the string `\'2\'`; a string times 2 is the string twice.', tag('M', '6.7'))
    screen_q('What is the output?', 'import csv\nwith open("T.csv", "w", newline="") as f:\n'
             '    print(csv.writer(f).writerows([[7, "Tee"], [9, "Cap"]]))\n', {}, ['`2`', '`14`', '`[7, 9]`', '`None`'],
             3, 'Unlike `writerow()`, `writerows()` gives back nothing: `None`. The two rows are still written.',
             tag('M', '6.6'))
    rb = run_f('import csv\nwith open("Sales.csv", "rb") as f:\n    for row in csv.reader(f):\n        print(row)\n', SALES)
    ok(rb.msg.startswith('_csv.Error') and 'bytes' in rb.msg, rb.msg)
    qs.append(('Which `open()` is right for `csv.reader()`?', '', {},
               ['`open("Sales.csv", "rb")`', '`open("Sales.csv", newline="")`', '`open("Sales.csv", "wb")`',
                '`open("Sales.csv", "w")`'], 1,
               f'A CSV file is a text file. Opened in `rb`, the reader stops at once: `{rb.msg}`; `wb` and `w` empty the '
               'file.', tag('M', '6.7')))
    screen_q('`Day.csv` has a header and five orders. What is the output?',
             'import csv\nwith open("Day.csv", newline="") as f:\n    reader = csv.reader(f)\n    next(reader)\n'
             '    n = 0\n    for row in reader:\n        if row[1] == "Kurta":\n            n = n + int(row[2])\n'
             'print(n)\n', {'Day.csv': DAY}, ['`2`', '`3`', '`12`', '`5`'], 1,
             'Two Kurta orders, of 1 and 2 pieces: `int()` makes the sum 3.', tag('M', '6.7'))
    src = 'import pickle\nopen("Customers.dat", "wb").close()\nwith open("Customers.dat", "rb") as f:\n' \
          '    print(pickle.load(f))\n'
    new_program(src)
    r = run_f(src, CUST)
    ok(r.msg.startswith('EOFError'), r.msg)
    qs.append(('`Customers.dat` holds three records. What happens when this program runs?', src, {},
               ['it prints the first record', 'it prints `[]`', '`EOFError`', 'it prints the three records'], 2,
               'Opening in `wb` emptied the file, so the first `load()` finds nothing.', tag('M', '6.3')))
    qs.append(('Which of these is true of a CSV file?', '', {},
               ['it is opened in `rb`', 'a text editor shows it as lines of text', 'it is written with `pickle`',
                'its numbers come back as `int`'], 1, 'A CSV file is a text file; every field comes back as a string.',
               tag('E', '6.6')))
    ok(len(qs) == 12)
    md = intro('Multiple-choice questions', 'One mark each.', len(qs))
    for k, (text, src, files, options, right, why, t) in enumerate(qs, 1):
        new_question(text)
        md += f'**Q{k}.** {text} {t}\n\n' + ''.join(file_box(n, v) for n, v in files.items())
        md += (lined(src) + '\n' if src else '') + opts(options) + '\n\n'
        md += f'**Answer.** ({chr(97 + right)}) {options[right]}. *Why:* {why}\n\n'
    write('questions/01-mcq.md', md)
    return len(qs)


# ------------------------------------------------------------------ 02 fill in the blanks (6)
def fill():
    e = run_f('import pickle\nwith open("Customers.dat", "rb") as f:\n    for i in range(4):\n        pickle.load(f)\n',
              CUST)
    ok(e.msg.startswith('EOFError'))
    s = run('import csv\nwith open("Sales.csv", newline="") as f:\n    r = csv.reader(f)\n    next(r)\n'
            '    print(type(next(r)[3]).__name__)\n', SALES).out
    ok(s == 'str')
    p = run_f('import pickle\nwith open("Customers.dat", "rb+") as f:\n    print(pickle.load(f))\n', CUST,
              show=['Customers.dat'])
    ok(p.msg == '' and p.files['Customers.dat'] == CUSTOMERS)
    qs = [('`pickle.______(record, f)` writes one record to a binary file.', '`dump`',
           'Its pair `load(f)` reads one back.', 'E · 6.2'),
          ('A fourth `pickle.load()` on a file of three records raises ______.', '`EOFError`',
           'The reading loop catches it to stop.', 'E · 6.2'),
          ('Every field that `csv.reader()` gives is of the type ______.', '`str`',
           f'Even the amount: `type(row[3])` is `{s}`.', 'E · 6.7'),
          ('The module that writes and reads CSV files is ______.', '`csv`', 'It has `writer()` and `reader()`.',
           'E · 6.6'),
          ('To read and write a binary file without emptying it, it is opened in mode ______.', '`"rb+"`',
           'It needs the file and keeps every record; `wb+` would empty it first.', 'M · 6.5'),
          ('`______(reader)` before the loop throws away the header row.', '`next`',
           'It takes one row from the reader.', 'E · 6.7')]
    md = intro('Fill in the blanks', 'One mark each.', len(qs))
    for k, (q, a, why, t) in enumerate(qs, 1):
        new_question(new_text(q))
        md += f'**Q{k}.** {q} *({t})*\n\n**Answer.** {a}. *Why:* {why}\n\n'
    write('questions/02-fill-in.md', md)
    return len(qs)


# ------------------------------------------------------------------ 03 true or false (8)
def true_false():
    nf = run_f('f = open("None.dat", "rb")\n', {})
    ok(nf.msg.startswith('FileNotFoundError'))
    st = run('import pickle\nwith open("T.dat", "wb") as f:\n    pickle.dump([5, 6], f)\nwith open("T.dat", "rb") as f:\n'
             '    print(type(pickle.load(f)).__name__)\n').out
    ok(st == 'list')
    wr = run_f('import csv\nwith open("T.csv", "w", newline="") as f:\n    csv.writer(f).writerow(["Cap", 2])\n', {})
    ok(wr.raw['T.csv'] == b'Cap,2\r\n')
    ab = run('with open("Customers.dat", "ab") as f:\n    print(f.tell())\n', CUST).out
    ok(ab == '82')
    sizes = [len(__import__('pickle').dumps(r)) for r in CUSTOMERS]
    ok(sizes == [27, 27, 28])
    sto = run_f('import csv\nwith open("Sales.csv", newline="") as f:\n    r = csv.reader(f)\n    for i in range(5):\n'
                '        next(r)\n', SALES)
    ok(sto.msg == 'StopIteration')
    wc = run_f('f = open("Sales.csv", "w")\nf.close()\n', SALES)
    ok(wc.files['Sales.csv'] == '')
    rbt = run_f('import csv\nwith open("Sales.csv", "rb") as f:\n    print(next(csv.reader(f)))\n', SALES)
    ok(rbt.msg.startswith('_csv.Error'))
    qs = [('`open("None.dat", "rb")` makes the file when it is not there.', False,
           'Every mode with `r` needs the file: `FileNotFoundError`.', 'E · 6.1'),
          ('After `pickle.dump([5, 6], f)`, `pickle.load()` gives the string `"[5, 6]"`.', False,
           f'It gives a `{st}`, equal to the one dumped.', 'E · 6.2'),
          ('`writerow()` puts the line end after the row by itself.', True,
           'The file held `Cap,2` and the two bytes `\\r\\n`.', 'E · 6.6'),
          ('A binary file opened in `ab` has its pointer at the end of the file.', True,
           f'`tell()` gave {ab}, the size of `Customers.dat`.', 'E · 6.3'),
          ('The number of records in a binary file is its size in bytes divided by the size of one record.', False,
           f'Records differ in size: {sizes[0]}, {sizes[1]} and {sizes[2]} bytes here. Only reading them all counts '
           'them.', 'M · 6.2'),
          ('`next(reader)` after the last row of a CSV file raises `EOFError`.', False,
           'It raises `StopIteration`; `EOFError` belongs to `pickle.load()`.', 'M · 6.7'),
          ('Opening `Sales.csv` in `"w"` keeps its rows, so that new rows can follow them.', False,
           'The file was empty after it: that is `"a"`, not `"w"`.', 'E · 6.6'),
          ('`csv.reader()` can read a CSV file opened in `"rb"`.', False,
           'The reader needs strings, and stopped with `_csv.Error`.', 'M · 6.7')]
    md = intro('True or false', 'One mark each.', len(qs))
    for k, (q, a, why, t) in enumerate(qs, 1):
        new_question(new_text(q))
        md += (f'**Q{k}.** State whether the following statement is True or False: {q} *({t})*\n\n'
               f'**Answer.** {"True" if a else "False"}. *Why:* {why}\n\n')
    write('questions/03-true-false.md', md)
    return len(qs)


# ------------------------------------------------------------------ 04 assertion and reason (6)
AR_KEY = ('(a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not '
          'the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.')


def assertion_reason():
    wbk = run_f('with open("Customers.dat", "wb") as f:\n    pass\n', CUST)
    ok(wbk.files['Customers.dat'] == [])
    nx = run('import csv\nwith open("Sales.csv", newline="") as f:\n    r = csv.reader(f)\n    print(next(r)[0])\n',
             SALES).out
    ok(nx == 'order_id')
    qs = [('The reading loop of a binary file has `except EOFError:`.', '`pickle.load()` raises `EOFError` when no '
           'object is left to read.', 'a', 'R is why A is needed: the loop has no other way to stop.', 'E · 6.2'),
          ('The amounts read from a CSV file are turned into numbers with `int()` before they are added.',
           '`csv.reader()` gives every field as a string.', 'a', 'Without `int()`, `+` would join the strings.',
           'E · 6.7'),
          ('Changing a record in place with `rb+` is always safe.', '`rb+` opens the file without emptying it.', 'd',
           'A is false: a record that grows or shrinks breaks the next one. R is true.', 'M · 6.5'),
          ('A binary file opened in `wb` keeps the records already in it.', '`wb` writes bytes, not text.', 'd',
           'A is false: the file was empty after `wb`. R is true, but about something else.', 'E · 6.3'),
          ('`next(reader)` before the loop keeps the header out of a count.', '`next(reader)` gives the last row of the '
           'file.', 'c', f'R is false: it gives the next row, here the first, `{nx},…`.', 'E · 6.7'),
          ('`pickle` can keep a dictionary in a binary file.', '`pickle` comes with Python and needs no installing.',
           'b', 'Both are true, but A is true because `pickle` keeps any Python object, not because it comes with '
           'Python.', 'E · 6.1')]
    md = intro('Assertion and reason', 'One mark each. For each pair, choose: ' + AR_KEY, len(qs))
    for k, (a, r, key, why, t) in enumerate(qs, 1):
        new_question(new_text(a))
        new_question(r)
        md += (f'**Q{k}.** **Assertion (A):** {a} **Reason (R):** {r} *({t})*\n\n**Answer.** ({key}). *Why:* '
               f'{why}\n\n')
    write('questions/04-assertion-reason.md', md)
    return len(qs)


# ------------------------------------------------------------------ 05 short answer (8)
def short():
    ex1 = new_program('import pickle\nwith open("Customers.dat", "rb+") as f:\n    rec = pickle.load(f)\n'
                      '    print(rec, f.tell())\n')
    o1 = run(ex1, CUST).out
    ok(o1 == "[101, 'Asha', 250] 27")
    ex2 = new_program('with open("Customers.dat", "rb") as f:\n    print(f.read(12))\n')
    o2 = run(ex2, CUST).out
    ok(o2.startswith("b'\\x80\\x04\\x95"), o2)
    ex3 = new_program('import pickle\nwith open("Customers.dat", "rb") as f:\n    while True:\n'
                      '        print(pickle.load(f)[1])\n')
    r3 = run_f(ex3, CUST)
    ok(r3.out == 'Asha\nRavi\nMeera' and r3.msg.startswith('EOFError'), r3.msg)
    ex4 = new_program('import csv\nwith open("Two.csv", "w") as f:\n    csv.writer(f).writerows([["Cap", 1], '
                      '["Belt", 2]])\nwith open("Two.csv", newline="") as f:\n    print(list(csv.reader(f)))\n')
    o4 = run(ex4, {}).out
    ok(o4 == "[['Cap', '1'], [], ['Belt', '2'], []]", o4)
    ex6 = new_program('import pickle\nwith open("T.dat", "wb") as f:\n    print(pickle.dump([1, 2], f))\n'
                      'with open("T.dat", "rb") as f:\n    print(pickle.load(f))\n')
    o6 = run(ex6, {}).out
    ok(o6 == 'None\n[1, 2]')
    ex8 = new_program('import csv\nwith open("Day.csv", newline="") as f:\n    reader = csv.reader(f)\n'
                      '    next(reader)\n    big = [row[0] for row in reader if int(row[3]) > 1000]\nprint(big)\n')
    o8 = run(ex8, {'Day.csv': DAY}).out
    ok(o8 == "['602', '603', '605']")
    qs = [('Differentiate between the modes `rb` and `rb+`. [2]',
           'Both need the file, keep its records and start at byte 0. **`rb`** only reads. **`rb+`** can also write, '
           'over the bytes at the pointer: that is how a record is changed in place (section 6.5), and why it is '
           'risky.', lined(ex1) + '\n' + out_box(o1), 'E · 6.1'),
          ('Why can a binary file not be read in Notepad? What does Python show when it reads one as bytes? [2]',
           'Its bytes are the codes of `pickle`, not characters: a text editor turns each byte into a letter or an odd '
           'sign, so the record cannot be read. Opened in `rb`, `read(12)` gives a `bytes` object, written `b\'…\'`, '
           'with each byte that is not a letter shown as `\\x` and two hex digits.', lined(ex2) + '\n' + out_box(o2),
           'E · 6.1'),
          ('Why does the reading loop of a binary file need `try` and `except`? What happens without them? [2]',
           'A program does not know how many records the file holds, so it loads until `load()` raises `EOFError` at '
           'the end. Without `try` and `except EOFError`, that error stops the program after the last record, as '
           'below.', lined(ex3) + '\n' + out_box(r3.screen(), 'Output and error'), 'E · 6.2'),
          ('Why is every CSV file opened with an empty newline argument? What happens without it on Windows? [2]',
           'The writer ends every row with `\\r\\n` itself. Without `newline=""`, Python turns the `\\n` into `\\r\\n` '
           'once more, so the disk holds `\\r\\r\\n`, and the reader then gives an empty list after every row.',
           lined(ex4) + '\n' + out_box(o4), 'M · 6.6'),
          ('Why is a binary file updated by reading all the records, changing the list, and writing it all back? [2]',
           'The records lie end to end with no gaps, each as long as its bytes, so a changed record may not fit its old '
           'place. Rewriting the whole file from the list works whatever the change: `wb` empties the file, and the '
           'list puts every record back, the changed one with the rest.', '', 'M · 6.5'),
          ('What do `pickle.dump()` and `pickle.load()` give back? [2]',
           '`dump()` gives `None`: it only writes. `load()` gives the next object of the file, equal to the one '
           'dumped, of the same type.', lined(ex6) + '\n' + out_box(o6), 'E · 6.2'),
          ('A program to add records is run twice. What is in the file after the two runs if it opens the file in '
           '`wb`, and if it opens it in `ab`? [2]',
           'With `wb`, only the records of the second run: each run empties the file first. With `ab`, the records of '
           'both runs, the second after the first. So `wb` is for a function that creates the file, `ab` for one that '
           'adds to it (the [page for 6.3](../more-6-3-create-add-show.md) runs a program three times each way).', '', 'E · 6.3'),
          ('Write the lines that read `Day.csv`, which has a header, and make a list of the ids of the orders above '
           '1000. [2]',
           '`next(reader)` skips the header; `int()` makes the amount a number for the test; the id is kept as the '
           'string it is.', lined(ex8) + '\n' + out_box(o8), 'M · 6.7')]
    md = intro('Short-answer questions', 'Two marks each.', len(qs))
    for k, (q, a, ex, t) in enumerate(qs, 1):
        new_question(q)
        md += f'**Q{k}.** {q} *({t})*\n\n**Answer.** {a}\n\n' + (ex + '\n' if ex else '')
    write('questions/05-short-answer.md', md)
    return len(qs)


# ------------------------------------------------------------------ 06 predict the output (12)
PREDICT = [  # (program, files before, the file to show after or '', why, the output it must give, tag)
    ('import pickle\nwith open("Customers.dat", "ab") as f:\n    pickle.dump([104, "Nisha", 60], f)\n'
     '    pickle.dump([105, "Kabir", 0], f)\nn = 0\nwith open("Customers.dat", "rb") as f:\n    try:\n'
     '        while True:\n            pickle.load(f)\n            n = n + 1\n    except EOFError:\n        pass\nprint(n)\n',
     CUST, '', '`ab` keeps the three records and adds two.', '5', ('E', '6.3')),
    ('import pickle\nwith open("Customers.dat", "rb") as f:\n    rec = pickle.load(f)\nrec[2] = 0\n'
     'with open("Customers.dat", "rb") as f:\n    print(pickle.load(f))\n', CUST, '',
     'The change was made to the list in memory and never dumped, so the file still holds 250.',
     "[101, 'Asha', 250]", ('M', '6.5')),
    ('import pickle\nwith open("All.dat", "wb") as f:\n    pickle.dump([[1, "Tee"], [2, "Cap"]], f)\n'
     'with open("All.dat", "rb") as f:\n    rec = pickle.load(f)\nprint(len(rec), rec[1][1])\n', {}, '',
     'One `dump()` of a list of two lists: one `load()` gives the whole list back.', '2 Cap', ('M', '6.3')),
    ('import pickle\nwith open("Customers.dat", "rb") as f:\n    try:\n        while True:\n'
     '            rec = pickle.load(f)\n            if rec[1][0] in "AEIOU":\n                print(rec[1])\n'
     '    except EOFError:\n        pass\n', CUST, '', '`rec[1][0]` is the first letter of the name.', 'Asha',
     ('M', '6.4')),
    ('import pickle\nwith open("Customers.dat", "rb") as f:\n    pickle.load(f)\n    pickle.load(f)\n    print(f.tell())\n',
     CUST, '', 'After two records of 27 bytes each the pointer is at byte 54.', '54', ('M', '6.2')),
    ('import csv\nrows = [["Cap", 399], ["Belt", 450]]\nwith open("Kit.csv", "w", newline="") as f:\n'
     '    csv.writer(f).writerows(rows)\nwith open("Kit.csv", newline="") as f:\n    back = list(csv.reader(f))\n'
     'print(back[1][1] == rows[1][1], back[1][1])\n', {}, 'Kit.csv',
     'The number 450 comes back as the string `\'450\'`, which is not equal to the number.', 'False 450',
     ('M', '6.6')),
    ('import csv\npieces = 0\nwith open("Sales.csv", newline="") as f:\n    reader = csv.reader(f)\n    next(reader)\n'
     '    for row in reader:\n        pieces = pieces + int(row[2])\nprint(pieces)\n', SALES, '',
     '2 + 1 + 3 pieces, after the header is skipped.', '6', ('E', '6.7')),
    ('import csv\nbest = ""\nwith open("Day.csv", newline="") as f:\n    reader = csv.reader(f)\n    next(reader)\n'
     '    for row in reader:\n        if row[3] > best:\n            best = row[3]\nprint(best)\n', {'Day.csv': DAY}, '',
     'The amounts are compared as strings, character by character: `"7"` comes after `"2"`, `"1"` and `"3"`, so `"799"` wins. '
     'With `int()` the answer would be 2598.', '799', ('H', '6.7')),
    ('import csv\nwith open("Sales.csv", newline="") as f:\n    reader = csv.reader(f)\n    rows = list(reader)\n'
     '    again = list(reader)\nprint(len(rows), len(again))\n', SALES, '',
     'A reader gives each row once: after `list(reader)` it is at the end.', '4 0', ('M', '6.7')),
    ('import csv\nwith open("Bill.csv", "w", newline="") as f:\n    w = csv.writer(f)\n    w.writerow(["Cap", 2 * 199])\n'
     '    w.writerow(["Total", 398 + 450])\nwith open("Bill.csv") as f:\n    print(f.read(), end="")\n', {}, '',
     'The writer writes the value of each expression, as its digits.', 'Cap,398\nTotal,848', ('E', '6.6')),
    ('import pickle\nwith open("One.dat", "wb") as f:\n    pickle.dump({"name": "Asha", "points": 250}, f)\n'
     'with open("One.dat", "rb") as f:\n    rec = pickle.load(f)\nrec["points"] = rec["points"] + 50\n'
     'with open("Two.dat", "wb") as f:\n    pickle.dump(rec, f)\nwith open("Two.dat", "rb") as f:\n    print(pickle.load(f))\n',
     {}, 'One.dat', 'The changed dictionary went to `Two.dat`; `One.dat` still holds 250.',
     "{'name': 'Asha', 'points': 300}", ('M', '6.5')),
    ('import pickle\ncount = 0\nwith open("Customers.dat", "rb") as f:\n    try:\n        while True:\n'
     '            rec = pickle.load(f)\n            count = count + rec[2]\n    except EOFError:\n'
     '        print("the end after", count)\n', CUST, '', 'The points are added: 250 + 80 + 120.', 'the end after 450',
     ('E', '6.2')),
]


def predict():
    md = intro('Predict the output', 'One to three marks each. Write the output, and what is in the file where one is '
               'asked, before you open the answer.', len(PREDICT))
    for k, (src, files, after, why, want, t) in enumerate(PREDICT, 1):
        new_program(src)
        r = run(src, files)
        ok(r.out == want, (src, r.out))
        md += f'**Q{k}.** What is the output?' + (f' What does `{after}` hold after the run?' if after else '')
        md += f' {tag(*t)}\n\n'
        md += ''.join(file_box(n, txt) for n, txt in files.items()) + lined(src) + '\n'
        ans = out_box(r.out) + (('\n' + file_box(after, r.files[after], 'after the run')) if after else '')
        md += fold(ans + f'\n*Why:* {why}')
    ok(len(PREDICT) == 12)
    write('questions/06-predict-the-output.md', md)
    return len(PREDICT)


# ------------------------------------------------------------------ 07 find and correct the errors (6)
ERRORS = [  # (with errors, corrected, the corrections, difficulty, the files)
    ('import pickle\ndef show():\n    f = open("Customers.dat", "r")\n    try:\n        while True:\n'
     '            rec = pickle.load(f)\n            print(rec[1])\n    except EOFError\n        f.close()\nshow()\n',
     'import pickle\ndef show():\n    f = open("Customers.dat", "rb")\n    try:\n        while True:\n'
     '            rec = pickle.load(f)\n            print(rec[1])\n    except EOFError:\n        f.close()\nshow()\n',
     ['line 3: mode `"rb"`: `pickle` reads bytes, not text', 'line 8: the colon after `except EOFError`'], 'E', CUST),
    ('import pickle\ndef add(rec):\n    with open("Customers.dat", "wb") as f:\n        pickle.dump(f, rec)\n'
     'add([104, "Nisha", 60])\n',
     'import pickle\ndef add(rec):\n    with open("Customers.dat", "ab") as f:\n        pickle.dump(rec, f)\n'
     'add([104, "Nisha", 60])\n',
     ['line 3: mode `"ab"`, to keep the records already there (`wb` empties the file)',
      'line 4: `dump(rec, f)`: the record first, the file second'], 'E', CUST),
    ('import csv\nwith open("Sales.csv", "a", newline="") as f:\n    w = csv.writer("Sales.csv")\n'
     '    w.writerow(504, "Cap", 1, 399)\n',
     'import csv\nwith open("Sales.csv", "a", newline="") as f:\n    w = csv.writer(f)\n'
     '    w.writerow([504, "Cap", 1, 399])\n',
     ['line 3: `csv.writer(f)` takes the file object, not its name', 'line 4: `writerow()` takes one list'], 'E', SALES),
    ('import csv\ndef total():\n    t = 0\n    with open("Sales.csv", newline="") as f:\n        reader = csv.reader(f)\n'
     '        for row in reader:\n            t = t + row[3]\n    return t\nprint(total())\n',
     'import csv\ndef total():\n    t = 0\n    with open("Sales.csv", newline="") as f:\n        reader = csv.reader(f)\n'
     '        next(reader)\n        for row in reader:\n            t = t + int(row[3])\n    return t\nprint(total())\n',
     ['after line 5: `next(reader)`, to skip the header row', 'line 7: `int(row[3])`: the amount is a string'], 'M',
     SALES),
    ('import pickle\ndef show_above(limit):\n    with open("Customers.dat", "rb") as f:\n        try:\n'
     '            while True:\n                found = False\n                rec = pickle.load(f)\n'
     '                if rec[2] > limit:\n                    print(rec[1])\n                    found = True\n'
     '        except EOFError:\n            pass\n    if not found:\n        print("None above", limit)\n'
     'show_above(200)\n',
     'import pickle\ndef show_above(limit):\n    found = False\n    with open("Customers.dat", "rb") as f:\n        try:\n'
     '            while True:\n                rec = pickle.load(f)\n                if rec[2] > limit:\n'
     '                    print(rec[1])\n                    found = True\n        except EOFError:\n'
     '            pass\n    if not found:\n        print("None above", limit)\nshow_above(200)\n',
     ['line 6: `found = False` goes before the loop (line 3): inside, it goes back to `False` at every record, so '
      'only the last record decides'], 'M', CUST),
    ('import pickle\ncustomers = []\nwith open("Customers.dat", "rb") as f:\n    try:\n        while True:\n'
     '            customers.append(pickle.load(f))\n    except EOFError:\n        pass\nfor rec in customers:\n'
     '    if rec[0] == 103:\n        rec[2] =+ 50\nwith open("Customers.dat", "ab") as f:\n    for rec in customers:\n'
     '        pickle.dump(rec, f)\n',
     'import pickle\ncustomers = []\nwith open("Customers.dat", "rb") as f:\n    try:\n        while True:\n'
     '            customers.append(pickle.load(f))\n    except EOFError:\n        pass\nfor rec in customers:\n'
     '    if rec[0] == 103:\n        rec[2] = rec[2] + 50\nwith open("Customers.dat", "wb") as f:\n'
     '    for rec in customers:\n        pickle.dump(rec, f)\n',
     ['line 11: `rec[2] = rec[2] + 50` (`=+ 50` sets the points to 50)',
      'line 12: mode `"wb"` for the write-back (`ab` adds every record a second time)'], 'M', CUST),
]


def find_errors():
    md = intro('Find and correct the errors', 'Two marks each, ½ or 1 for each correction, as in the papers. Write the '
               'corrected code and underline each change.', len(ERRORS))
    for k, (bad, good, fixes, diff, files) in enumerate(ERRORS, 1):
        new_program(bad)
        new_program(good)
        b = run_f(bad, files)
        g = run_f(good, files)
        ok(g.msg == '', (good, g.msg))
        ok(b.msg != '' or b.out != g.out or b.files != g.files, bad)
        if b.msg:
            name = b.msg.split(':')[0]
            what = (f'Python stops with `{name}`' + (' before any line runs' if name == 'SyntaxError' else
                                                      f' on line {b.line}') + '.')
        else:
            what = 'It runs, but wrongly.' + ('\n\n' + out_box(b.out) if b.out != g.out else '')
        changed = [n for n in b.files if b.files[n] != g.files.get(n)]
        for n in changed:
            what += '\n\n' + file_box(n, b.files[n], 'after the faulty run')
        md += (f'**Q{k}.** The code below has errors. Rewrite it correctly. *({diff} · 6.2–6.7)*\n\n'
               + ''.join(file_box(n, v) for n, v in files.items()) + lined(bad) + '\n')
        after = [n for n in g.files if g.files[n] != files.get(n) and not (isinstance(files.get(n), str)
                                                                           and g.files[n] == files[n])]
        md += fold(f'As written: {what}\n\nThe corrections: ' + '; '.join(fixes) + '.\n\n' + lined(good) + '\n'
                   + (out_box(g.out) if g.out else '')
                   + ''.join('\n' + file_box(n, g.files[n], 'after the run') for n in after))
    ok(run_f(ERRORS[0][0], CUST).msg.startswith('SyntaxError'))
    ok(run_f(ERRORS[4][0], CUST).out == 'Asha\nNone above 200', 'the flag in the loop')
    ok(len(run_f(ERRORS[5][0], CUST).files['Customers.dat']) == 6, 'ab doubles the file')
    write('questions/07-find-the-errors.md', md)
    return len(ERRORS)


# ------------------------------------------------------------------ 08 write the binary-file functions (12)
PHONES = [[1, 'Nova 5', 'Zen', 18999], [2, 'Edge X', 'Volt', 32999], [3, 'Lite 2', 'Zen', 9999],
          [4, 'Pro Max', 'Volt', 54999]]
MEMBERS = [['M1', 'Ira', 'Gold', 2400], ['M2', 'Om', 'Basic', 900], ['M3', 'Zoya', 'Gold', 2400],
           ['M4', 'Kabir', 'Silver', 1500]]
ORDERS = [{9001: ['Kurta', 1598]}, {9002: ['Cap', 399]}, {9003: ['Jacket', 3499]}]
COURSES = [(11, 'Python Basics', 20, 4000), (12, 'Web Design', 35, 6500), (13, 'Data Charts', 12, 2500)]
STOCKD = {'K1': ['Kurta', 12], 'S2': ['Scarf', 3], 'B3': ['Belt', 4], 'J4': ['Jeans', 9]}
BWRITE = [  # (question, files, program, typed, the file to show after or None, the output, diff, based on, the test)
    ('`PHONES.DAT` holds `[phone_id, model, brand, price]`. Write `add_phone()`, which accepts a phone from the user '
     'and adds it to the file, keeping the phones already there.', {'PHONES.DAT': PHONES}, '''import pickle

def add_phone():
    pid = int(input("Phone id: "))
    model = input("Model: ")
    brand = input("Brand: ")
    price = int(input("Price: "))
    with open("PHONES.DAT", "ab") as f:
        pickle.dump([pid, model, brand, price], f)

add_phone()
''', ('5', 'Air 3', 'Zen', '14999'), 'PHONES.DAT', None, 'E', based('Q25'), 'none: one record is added with `ab`'),
    ('Write `show_brand(brand)`, which displays the model and the price of every phone of that brand in `PHONES.DAT`.',
     {'PHONES.DAT': PHONES}, '''import pickle

def show_brand(brand):
    with open("PHONES.DAT", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] == brand:
                    print(rec[1], rec[3])
        except EOFError:
            pass

show_brand("Volt")
''', (), None, 'Edge X 32999\nPro Max 54999', 'E', based('Q23'), '`rec[2] == brand`'),
    ('Write `count_costly()`, which returns the number of phones in `PHONES.DAT` priced above 20000.',
     {'PHONES.DAT': PHONES}, '''import pickle

def count_costly():
    count = 0
    with open("PHONES.DAT", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[3] > 20000:
                    count = count + 1
        except EOFError:
            pass
    return count

print(count_costly())
''', (), None, '2', 'E', '', '`rec[3] > 20000`, and `return` after the loop'),
    ('Write `copy_brand(brand)`, which copies the phones of that brand from `PHONES.DAT` to a new file `BRAND.DAT` and '
     'returns the number copied.', {'PHONES.DAT': PHONES}, '''import pickle

def copy_brand(brand):
    count = 0
    with open("PHONES.DAT", "rb") as f1, open("BRAND.DAT", "wb") as f2:
        try:
            while True:
                rec = pickle.load(f1)
                if rec[2] == brand:
                    pickle.dump(rec, f2)
                    count = count + 1
        except EOFError:
            pass
    return count

print(copy_brand("Zen"), "copied")
''', (), 'BRAND.DAT', '2 copied', 'M', based('Q30'), '`rec[2] == brand`; `dump()` to the second file'),
    ('`MEMBERS.DAT` holds `[member_id, name, plan, fee]`. Write `raise_fee(plan)`, which raises by 10% the fee of every '
     'member on that plan, in whole rupees.', {'MEMBERS.DAT': MEMBERS}, '''import pickle

def raise_fee(plan):
    members = []
    with open("MEMBERS.DAT", "rb") as f:
        try:
            while True:
                members.append(pickle.load(f))
        except EOFError:
            pass
    for rec in members:
        if rec[2] == plan:
            rec[3] = rec[3] + rec[3] // 10
    with open("MEMBERS.DAT", "wb") as f:
        for rec in members:
            pickle.dump(rec, f)

raise_fee("Silver")
''', (), 'MEMBERS.DAT', None, 'M', '', 'read all; `rec[2] == plan`, then `rec[3] = rec[3] + rec[3] // 10` (10%, in whole rupees); write all back'),
    ('`ORDERS.DAT` holds one dictionary per record, `{order_no: [item, amount]}`. Write `show_big(n)`, which displays '
     'every record whose amount is more than `n`.', {'ORDERS.DAT': ORDERS}, '''import pickle

def show_big(n):
    with open("ORDERS.DAT", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                for order_no in rec:
                    if rec[order_no][1] > n:
                        print(order_no, rec[order_no])
        except EOFError:
            pass

show_big(1000)
''', (), None, "9001 ['Kurta', 1598]\n9003 ['Jacket', 3499]", 'H', based('Q31'),
     'a loop over the dictionary\'s key; `rec[order_no][1] > n`'),
    ('`COURSES.DAT` holds tuples `(course_id, title, hours, fee)`. Write `long_courses(h)`, which displays the title '
     'and the fee for an hour of every course longer than `h` hours.', {'COURSES.DAT': COURSES}, '''import pickle

def long_courses(h):
    with open("COURSES.DAT", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[2] > h:
                    print(rec[1], rec[3] / rec[2])
        except EOFError:
            pass

long_courses(15)
''', (), None, 'Python Basics 200.0\nWeb Design 185.71428571428572', 'M', based('Q28'),
     '`rec[2] > h`; a tuple is read by its indexes like a list'),
    ('`STOCK.DAT` holds **one dictionary**, written by one `dump()`: `{code: [item, qty]}`. Write `copy_low()`, which '
     'copies every item with fewer than 5 pieces to a new file `LOW.DAT`, as one dictionary, and displays it.',
     {'STOCK.DAT': [STOCKD]}, '''import pickle

def copy_low():
    with open("STOCK.DAT", "rb") as f:
        stock = pickle.load(f)
    low = {}
    for code in stock:
        if stock[code][1] < 5:
            low[code] = stock[code]
    with open("LOW.DAT", "wb") as f:
        pickle.dump(low, f)
    print(low)

copy_low()
''', (), 'LOW.DAT', "{'S2': ['Scarf', 3], 'B3': ['Belt', 4]}", 'H', based('Q22'),
     'one `load()` gives the whole dictionary; `stock[code][1] < 5`; one `dump()` of the new dictionary'),
    ('Write a program that asks how many members to enter, writes their records `[member_id, name, plan, fee]` to a new '
     'file `CLUB.DAT`, and then reads the file and displays each record as "id name plan fee".', {}, '''import pickle

n = int(input("How many members? "))
with open("CLUB.DAT", "wb") as f:
    for i in range(n):
        mid = input("Id: ")
        name = input("Name: ")
        plan = input("Plan: ")
        fee = int(input("Fee: "))
        pickle.dump([mid, name, plan, fee], f)

with open("CLUB.DAT", "rb") as f:
    try:
        while True:
            rec = pickle.load(f)
            print(rec[0], rec[1], rec[2], rec[3])
    except EOFError:
        pass
''', ('2', 'C1', 'Neha', 'Gold', '2400', 'C2', 'Arjun', 'Basic', '900'), None, None, 'E', based('Q34'),
     'none: `wb` to make the file, then the reading loop'),
    ('Write `average_fee()`, which returns the average fee of the members in `MEMBERS.DAT`.',
     {'MEMBERS.DAT': MEMBERS}, '''import pickle

def average_fee():
    total = 0
    count = 0
    with open("MEMBERS.DAT", "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                total = total + rec[3]
                count = count + 1
        except EOFError:
            pass
    return total / count

print(average_fee())
''', (), None, '1800.0', 'M', '', 'none: the total and the count, one division after the loop'),
    ('Write `remove_member(mid)`, which takes the member with that id out of `MEMBERS.DAT`, and displays "Not found" if '
     'there is none.', {'MEMBERS.DAT': MEMBERS}, '''import pickle

def remove_member(mid):
    members = []
    with open("MEMBERS.DAT", "rb") as f:
        try:
            while True:
                members.append(pickle.load(f))
        except EOFError:
            pass
    keep = [rec for rec in members if rec[0] != mid]
    if len(keep) == len(members):
        print("Not found")
    else:
        with open("MEMBERS.DAT", "wb") as f:
            for rec in keep:
                pickle.dump(rec, f)

remove_member("M2")
''', (), 'MEMBERS.DAT', None, 'H', '', '`rec[0] != mid` keeps every other record; write the kept ones back'),
    ('Write `set_price(pid, price)`, which changes the price of phone `pid` in `PHONES.DAT`, and displays "No such '
     'phone" if the id is not in the file.', {'PHONES.DAT': PHONES}, '''import pickle

def set_price(pid, price):
    phones = []
    with open("PHONES.DAT", "rb") as f:
        try:
            while True:
                phones.append(pickle.load(f))
        except EOFError:
            pass
    found = False
    for rec in phones:
        if rec[0] == pid:
            rec[3] = price
            found = True
    if found:
        with open("PHONES.DAT", "wb") as f:
            for rec in phones:
                pickle.dump(rec, f)
    else:
        print("No such phone")

set_price(3, 8999)
set_price(9, 100)
''', (), 'PHONES.DAT', 'No such phone', 'M', '', '`rec[0] == pid`, a flag, and the write-back only when found'),
]


def write_functions(items, page, kind, sec, marks):
    md = intro(kind, marks + ' Write your answer, then open it: it is one correct answer, run on the file shown, and '
               'the marking schemes accept other correct ones.', len(items))
    for k, (q, files, src, typed, showf, want, diff, based_on, test) in enumerate(items, 1):
        new_question(q)
        new_program(src)
        r = run(src, files, typed=typed)
        if want is not None:
            ok(r.out.split('\n')[-len(want.split('\n')):] == want.split('\n'), (q, r.out))
        md += f'**Q{k}.** {q} {tag(diff, sec, based_on)}\n\n' + ''.join(file_box(n, v) for n, v in files.items())
        body = (f'The test: {test}.\n\n' + lined(src) + '\n' + out_box(r.out)
                + (('\n' + file_box(showf, r.files[showf], 'after the run')) if showf else ''))
        md += fold(body)
    write(page, md)
    return len(items)


def write_binary():
    n = write_functions(BWRITE, 'questions/08-write-the-binary-functions.md', 'Write the binary-file functions',
                        '6.3–6.5', 'Three to five marks each, the shape of the 5-mark question of the papers.')
    r = run(BWRITE[4][2], {'MEMBERS.DAT': MEMBERS}, show=['MEMBERS.DAT'])
    ok(r.files['MEMBERS.DAT'][3][3] == 1650 and r.files['MEMBERS.DAT'][0] == MEMBERS[0], r.files)
    r = run(BWRITE[10][2], {'MEMBERS.DAT': MEMBERS}, show=['MEMBERS.DAT'])
    ok([x[0] for x in r.files['MEMBERS.DAT']] == ['M1', 'M3', 'M4'], r.files)
    r = run(BWRITE[11][2], {'PHONES.DAT': PHONES}, show=['PHONES.DAT'])
    ok(r.files['PHONES.DAT'][2][3] == 8999, r.files)
    return n


# ------------------------------------------------------------------ 09 write the CSV functions (10)
TICKETS = ('ticket_id,movie,seats,amount\nT1,Rocket Run,2,500\nT2,Sea Song,4,960\nT3,Rocket Run,1,250\n'
           'T4,Hill Top,3,780\n')
ATTEMPTS = 'A1,Anu,Easy,Pass\nA2,Dev,Hard,Fail\nA3,Sara,Hard,Pass\nA4,Ali,Easy,Fail\nA5,Ira,Hard,Pass\n'
CWRITE = [
    ('`TICKETS.CSV` has the header `ticket_id,movie,seats,amount`. Write `add_ticket()`, which accepts a ticket from '
     'the user and adds it to the file.', {'TICKETS.CSV': TICKETS}, '''import csv

def add_ticket():
    row = [input("Ticket id: "), input("Movie: "), int(input("Seats: ")), int(input("Amount: "))]
    with open("TICKETS.CSV", "a", newline="") as f:
        csv.writer(f).writerow(row)

add_ticket()
''', ('T5', 'Sea Song', '2', '480'), 'TICKETS.CSV', None, 'E', based('Q13'), 'none: mode `a`, one `writerow()`'),
    ('Write `count_movie(movie)`, which returns the number of tickets sold for `movie`.', {'TICKETS.CSV': TICKETS},
     '''import csv

def count_movie(movie):
    count = 0
    with open("TICKETS.CSV", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[1] == movie:
                count = count + 1
    return count

print(count_movie("Rocket Run"))
''', (), None, '2', 'E', '', '`row[1] == movie`, after `next(reader)`'),
    ('Write `total_amount()`, which returns the total amount of all the tickets.', {'TICKETS.CSV': TICKETS}, '''import csv

def total_amount():
    total = 0
    with open("TICKETS.CSV", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            total = total + int(row[3])
    return total

print(total_amount())
''', (), None, '2490', 'E', based('Q21'), 'none: `int(row[3])` added for every row'),
    ('Write `show_big()`, which displays the tickets whose amount is more than 500.', {'TICKETS.CSV': TICKETS},
     '''import csv

def show_big():
    with open("TICKETS.CSV", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if int(row[3]) > 500:
                print(row)

show_big()
''', (), None, "['T2', 'Sea Song', '4', '960']\n['T4', 'Hill Top', '3', '780']", 'E', '',
     '`int(row[3]) > 500` (500 itself is not more than 500)'),
    ('Write a program that reads `TICKETS.CSV` and appends every ticket for "Rocket Run" to `ROCKET.CSV`. The header '
     'row must not be copied.', {'TICKETS.CSV': TICKETS}, '''import csv

with open("TICKETS.CSV", newline="") as src, open("ROCKET.CSV", "a", newline="") as dst:
    reader = csv.reader(src)
    writer = csv.writer(dst)
    next(reader)
    for row in reader:
        if row[1] == "Rocket Run":
            writer.writerow(row)
''', (), 'ROCKET.CSV', None, 'M', based('Q17'), '`row[1] == "Rocket Run"`; `next(reader)` keeps the header out'),
    ('A quiz app keeps its attempts in `QUIZ.CSV`, with the column headings `attempt_id,name,level,status` on top. '
     'Write `add_attempt()`, which accepts an attempt from the user and adds the row, writing the headings only when '
     'the file is new. Call it twice.',
     {}, '''import csv

def add_attempt():
    row = [input("Id: "), input("Name: "), input("Game: "), input("Result: ")]
    with open("QUIZ.CSV", "a", newline="") as f:
        writer = csv.writer(f)
        if f.tell() == 0:
            writer.writerow(["attempt_id", "name", "level", "status"])
        writer.writerow(row)

add_attempt()
add_attempt()
''', ('A1', 'Anu', 'Easy', 'Pass', 'A2', 'Dev', 'Hard', 'Fail'), 'QUIZ.CSV', None, 'M', based('Q19'),
     '`f.tell() == 0` only for a new, empty file'),
    ('`ATTEMPTS.CSV` has **no header**; each row is `attempt_id, name, level, status`, the status `"Pass"` or '
     '`"Fail"`. Write `pass_count(level)`, which returns the number of attempts passed at that level.',
     {'ATTEMPTS.CSV': ATTEMPTS}, '''import csv

def pass_count(level):
    count = 0
    with open("ATTEMPTS.CSV", newline="") as f:
        for row in csv.reader(f):
            if row[2] == level and row[3] == "Pass":
                count = count + 1
    return count

print(pass_count("Hard"))
''', (), None, '2', 'M', based('Q19'), '`row[2] == level and row[3] == "Pass"`; no header, so no `next()`'),
    ('Write `average_seats()`, which displays the average number of seats in a ticket of `TICKETS.CSV`.',
     {'TICKETS.CSV': TICKETS}, '''import csv

def average_seats():
    seats = 0
    count = 0
    with open("TICKETS.CSV", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            seats = seats + int(row[2])
            count = count + 1
    print("Average seats:", seats / count)

average_seats()
''', (), None, 'Average seats: 2.5', 'M', '', 'none: the total of seats and the count'),
    ('Write `best_ticket()`, which displays the id and the movie of the ticket with the largest amount.',
     {'TICKETS.CSV': TICKETS}, '''import csv

def best_ticket():
    best = None
    with open("TICKETS.CSV", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if best is None or int(row[3]) > int(best[3]):
                best = row
    print(best[0], best[1])

best_ticket()
''', (), None, 'T2 Sea Song', 'H', '', '`int(row[3]) > int(best[3])`: compare numbers, not strings'),
    ('Write `find_ticket(tid)`, which displays the movie and the seats of ticket `tid`, or "Not found".',
     {'TICKETS.CSV': TICKETS}, '''import csv

def find_ticket(tid):
    found = False
    with open("TICKETS.CSV", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[0] == tid:
                print(row[1], row[2])
                found = True
    if not found:
        print("Not found")

find_ticket("T3")
find_ticket("T9")
''', (), None, 'Rocket Run 1\nNot found', 'E', '', '`row[0] == tid`, and a flag tested after the loop'),
]


def write_csv():
    n = write_functions(CWRITE, 'questions/09-write-the-csv-functions.md', 'Write the CSV functions', '6.6–6.7',
                        'Two to four marks each, the shape of the 4-mark question of the papers.')
    r = run(CWRITE[5][2], {}, typed=CWRITE[5][3], show=['QUIZ.CSV'])
    ok(r.files['QUIZ.CSV'] == 'attempt_id,name,level,status\nA1,Anu,Easy,Pass\nA2,Dev,Hard,Fail\n', r.files)
    r = run(CWRITE[4][2], {'TICKETS.CSV': TICKETS}, show=['ROCKET.CSV'])
    ok(r.files['ROCKET.CSV'] == 'T1,Rocket Run,2,500\nT3,Rocket Run,1,250\n', r.files)
    return n


# ------------------------------------------------------------------ Change one thing (9) and the recall (15)
CHANGES = [  # (the program of the book, the line as printed, the changed line, the files, typed, what to show)
    ('Add customers', 'with open("Customers.dat", "ab") as cust_file:', 'with open("Customers.dat", "wb") as cust_file:',
     CUST, ('104', 'Nisha', '60', 'n'), 'Customers.dat',
     'Only the new customer is left: `wb` emptied the file before the `dump()`.'),
    ('The reading loop', 'with open("Customers.dat", "rb") as cust_file:', 'with open("Customers.dat", "r") as cust_file:',
     CUST, (), None, 'A text file gives strings, and `pickle.load()` needs bytes.'),
    ('Count and total', '        next(reader)\n', '', SALES, (), None,
     'The header row is read as an order, and `int("amount")` stops the program.'),
    ('Search with a test', '    found = False\n    with open("Customers.dat", "rb") as cust_file:\n',
     '    with open("Customers.dat", "rb") as cust_file:\n', CUST, (), None,
     'The first call works: Asha and Meera pass and set `found`. In `show_above(500)` no customer passes, so `found` '
     'is never given a value, and `if not found` stops the program.'),
    ('Writing the day\'s orders', 'with open("Sales.csv", "w", newline="") as sales_file:',
     'with open("Sales.csv", "w") as sales_file:', {}, (), None,
     'The program still runs, but on Windows every row now ends with `\\r\\r\\n` on the disk: Python turned the '
     'writer\'s `\\n` into `\\r\\n` once more. Read back with `csv.reader()`, the file gives an empty list after '
     'every row: '),
    ('Add 50 points', '    with open("Customers.dat", "wb") as cust_file:  # step 3: write all',
     '    with open("Customers.dat", "ab") as cust_file:  # step 3: write all', CUST, ('102',), 'Customers.dat',
     'The file now holds six records: the old three, then all three again with Ravi at 130.'),
    ('Copy and count', 'open("Gold.dat", "wb") as gold_file', 'open("Gold.dat", "ab") as gold_file',
     {'Customers.dat': CUSTOMERS, 'Gold.dat': [CUSTOMERS[0]]}, (), 'Gold.dat',
     'The copy adds Asha again: `ab` keeps the first copy, so every run adds one more.'),
    ('Count and total', 'int(row[3])', 'row[3]', SALES, (), None,
     'A number and a string cannot be added: `0 + \'1598\'` stops the program.'),
    ('load() four times', '    print(cust_file.tell(), pickle.load(cust_file))\n```', '```', CUST, (), None, ''),
]
RECALL = [('Which module writes Python objects to a binary file?', '`pickle`'),
          ('Which mode makes a new, empty binary file to write?', '`wb`'),
          ('Which mode adds records at the end of a binary file?', '`ab`'),
          ('Which mode only reads a binary file?', '`rb`'),
          ('What comes first in `pickle.dump()`: the object or the file?', 'the object'),
          ('What does `pickle.load()` raise at the end of the file?', '`EOFError`'),
          ('What do `try` and `except EOFError` make of the reads?', 'the reading loop'),
          ('The three steps of an update?', 'read all, change in the list, write all back with `wb`'),
          ('Why not change a record in place?', 'a record that grows or shrinks breaks the next one'),
          ('What must every CSV `open()` have?', '`newline=""`'),
          ('Which call writes one row? Which writes many?', '`writerow()`; `writerows()`'),
          ('What type is every field from `csv.reader()`?', 'a string'),
          ('What skips the header row?', '`next(reader)`, once, before the loop'),
          ('When must the header not be skipped?', 'when the file has none'),
          ('Text, CSV or binary for a table that a spreadsheet opens?', 'CSV')]


def changes_md():
    md = ('## Change one thing\n\nEach row changes one line of a program of the book. Say what will happen, then open '
          'the answer: the changed program was run on the book\'s file.\n\n')
    for k, (label, old, new, files, typed, showf, why) in enumerate(CHANGES, 1):
        src = K.block(label)
        if label == 'load() four times':
            lines = src.rstrip('\n').split('\n')
            changed = '\n'.join(lines[:-1]) + '\n'
            what = f'Take out line {len(lines)}, the fourth `load()`.'
        else:
            ok(src.count(old) == 1, (label, old))
            changed = src.replace(old, new)
            what = (f'Take out `{old.strip().splitlines()[0]}`.' if new.strip() == '' or new.strip() in old and
                    len(new) < len(old) and label != 'Writing the day\'s orders' and 'int(' not in old else
                    f'In `{old.strip().splitlines()[0]}`, write `{new.strip().splitlines()[0]}`.')
        r = run_f(changed, files, typed=typed, utf8=label != 'The reading loop')
        if label == 'load() four times':
            ok(r.msg == '' and r.out.count('\n') == 2, r.out)
            why = 'Three `load()` calls for three records: the program ends without an error.'
        if label == 'Copy and count':
            what += ' The program has been run once already, so `Gold.dat` holds Asha; run it again.'
        md += f'**{k}.** *{label}* (the book\'s program). {what}\n\n'
        if label == "Writing the day's orders":
            ok(r.raw['Sales.csv'].count(b'\r\r\n') == 4, r.raw)
            back = list(csv.reader(io.StringIO(r.raw['Sales.csv'].decode('utf-8'), newline='')))
            ok(back[1] == [] and len(back) == 8, back)
            why += '`' + str(back[:4])[:-1] + ', …]`.'
        ans = (out_box(r.screen(), 'Output and error' if r.msg else 'Output') if (r.out or r.msg) else '')
        if showf:
            ans += file_box(showf, r.files[showf], 'after the run')
        md += fold(ans + f'*What happened:* {why}\n')
        if k == 2:
            ok(r.msg.startswith('TypeError'), r.msg)
        if k in (3,):
            ok(r.msg.startswith('ValueError'), r.msg)
        if k == 4:
            ok(r.msg.startswith('UnboundLocalError'), r.msg)
        if k == 6:
            ok(len(r.files['Customers.dat']) == 6, r.files)
        if k == 8:
            ok(r.msg.startswith('TypeError'), r.msg)
    return md


def recall_md():
    md = ('## The 90-second recall\n\nSay the fifteen answers aloud in a minute and a half, then open the fold to '
          'check.\n\n')
    for k, (q, _) in enumerate(RECALL, 1):
        md += f'{k}. {q}\n'
    md += '\n' + fold(''.join(f'{k}. {a}\n' for k, (_, a) in enumerate(RECALL, 1)), 'The answers')
    for q, a in RECALL:
        for c in re.findall(r'`([^`]+)`', a):
            ok(c.split('(')[0] in MD, c)
    return md


NAMES = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
         ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
         ('05-short-answer.md', 'Short-answer questions'), ('06-predict-the-output.md', 'Predict the output'),
         ('07-find-the-errors.md', 'Find and correct the errors'),
         ('08-write-the-binary-functions.md', 'Write the binary-file functions'),
         ('09-write-the-csv-functions.md', 'Write the CSV functions')]


def index(counts):
    rows = [[f'[{t}]({f})', str(n)] for (f, t), n in zip(NAMES, counts)] + [['**All**', f'**{sum(counts)}**']]
    md = ('# Chapter 6: Binary files and CSV files: questions\n\n*Chapter 6 · Questions (online). '
          f'{sum(counts)} questions with answers, by type: "More are online, sorted by type", as the book says before '
          'its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], rows, 'lc') +
          '\nThe ten CBSE papers of 2023–24 to 2026–27 ask 24 binary-file parts and 19 CSV parts (Table 6.10 of the '
          'book), so the two *Write the functions* pages have the most questions, each in a paper\'s shape with a new '
          'file and a new test. In the pages of programs the answer is folded: write yours first, then open it. Every '
          'file a question uses is shown above it, and is on the [data-files page](../data-files.md) where the book '
          'uses it.\n\n')
    md += changes_md() + recall_md()
    write('questions/index.md', md)


if __name__ == '__main__':
    counts = [mcq(), fill(), true_false(), assertion_reason(), short(), predict(), find_errors(), write_binary(),
              write_csv()]
    ok(counts == [12, 6, 8, 6, 8, 12, 6, 12, 10] and sum(counts) == 80, counts)
    index(counts)
    print(sum(counts), 'questions,', len(CHANGES), 'changes,', len(RECALL), 'recall;', checks[0], 'checks passed')
