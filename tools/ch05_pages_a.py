"""Chapter 5 Files and text files, the section pages 5.1 to 5.4 (29 Dec 2026; online plan v1, O5-1 to O5-10
approved). Each page keeps the items its printed "Online for 5.x" paragraph promises, by their printed names.
Every output and every file is made by running Python; every fact the text states about one is asserted.
Run:  py -3.12 -X utf8 tools/ch05_pages_a.py   (from the repository folder)."""
import ast

import ch05_common as K
from ch05_common import (STOCK, beyond, book_fig, c, checks, explained, file_box, fold, head, lined, more_on, ok,
                         out_box, run, run_f, see_it, table, write)


def hexrow(b):
    return ' '.join(f'{x:02X}' for x in b)


def shown(b):
    """What a text editor shows of each byte: the character, or a dot for a byte that is not a printable letter."""
    return ''.join(chr(x) if 32 <= x < 127 else '·' for x in b)


# ================================================================== 5.1 why files
MAKE3 = '''# write one record of the store three ways
import pickle

with open("Stock.txt", "w") as f:
    f.write("Kurta M 12\\n")
with open("Stock.csv", "w") as f:
    f.write("Kurta,M,12\\n")
with open("Stock.dat", "wb") as f:
    pickle.dump(["Kurta", "M", 12], f)
'''


def page_51():
    md = head('Online for 5.1: why files', 'section 5.1', 'The book has one record written three ways, as Figure 5.1; '
              'this page shows the three files byte by byte, and why a ₹ takes three bytes')
    md += book_fig('c05-three-ways-v1.png', 'One record written three ways', 'Figure 5.1, larger: one record written '
                   'three ways, by a real program.', 680)

    md += more_on('5.1', 'the three files, byte by byte')
    r = run(MAKE3)
    txt, csv, dat = r.raw['Stock.txt'], r.raw['Stock.csv'], r.raw['Stock.dat']
    ok(txt == b'Kurta M 12\r\n' and csv == b'Kurta,M,12\r\n', (txt, csv))
    ok(len(txt) == 12 and len(dat) > 20, len(dat))
    ok(b'K\x0c' in dat and b'Kurta' in dat, dat)          # pickle keeps 12 as one byte, 0C, after the code K
    md += ('A text editor and a **hex viewer** look at the same bytes. The editor turns each byte into a character; '
           'the hex viewer shows each byte as a number, in base 16 (`4B` is 75, the code of `K`). Here is the record '
           '"a kurta of size M, 12 in stock" in the three files of Figure 5.1, byte by byte. The files were written by '
           'the program in the box at the end of this part, on Windows.\n\n')
    md += f'### `Stock.txt`: a text file, {len(txt)} bytes\n\n'
    def shows(x):
        return 'a space' if x == 32 else '`\\r`, carriage return' if x == 13 else '`\\n`, line feed' if x == 10 \
            else c(chr(x))
    md += table(['Byte', 'Hex', 'Decimal', 'Shows as'], [[str(i + 1), f'`{x:02X}`', str(x), shows(x)]
                                                       for i, x in enumerate(txt)], 'ccrl')
    md += ('Every byte is one character. The number 12 is **two characters**, `1` (`31`) and `2` (`32`). The line '
           'ends with **two** bytes, `0D 0A`: a carriage return and a line feed. That is how Windows ends a line on the '
           'disk; Python reads the pair as one `\\n`, and writes `\\n` as the pair (section 5.7 counts them). On Linux '
           'and on Colab a line ends with `0A` alone, so the same file is 11 bytes there.\n\n')
    md += f'### `Stock.csv`: a CSV file, {len(csv)} bytes\n\n'
    diff = [i + 1 for i in range(len(txt)) if txt[i] != csv[i]]
    ok(diff == [6, 8], diff)
    md += (f'The same twelve bytes, but bytes {diff[0]} and {diff[1]} are `2C`, a comma, in place of `20`, a space: '
           f'`{hexrow(csv)}`. A CSV file is a text file whose values are split by commas, so a spreadsheet can put each '
           'value in a column of its own. Chapter 6 reads and writes CSV files with the `csv` module.\n\n')
    md += f'### `Stock.dat`: a binary file, {len(dat)} bytes\n\n'
    rows = []
    for i in range(0, len(dat), 8):
        part = dat[i:i + 8]
        rows.append([str(i + 1), f'`{hexrow(part)}`', c(shown(part))])
    md += table(['From byte', 'Hex', 'What a text editor shows'], rows)
    k = dat.index(b'K\x0c')
    md += (f'The words `Kurta` and `M` can still be found in it, but between them are bytes that are not letters at '
           f'all: the codes that `pickle` (Chapter 6) writes to say "a list starts here", "a string of 5 characters '
           f'follows". The 12 is **one byte**, `0C`, at byte {k + 2}, after the code `K` (`4B`), which says "a small '
           'whole number follows". A text editor turns each such byte into an odd character or a dot. Only a program '
           'that knows the codes, `pickle.load()`, can read the list back.\n\n')
    md += table(['', '`Stock.txt`', '`Stock.csv`', '`Stock.dat`'],
                [['Bytes on Windows', str(len(txt)), str(len(csv)), str(len(dat))],
                 ['The number 12 is', 'two characters, `31 32`', 'two characters, `31 32`', 'one byte, `0C`'],
                 ['A text editor shows', 'the record', 'the record, with commas', 'dots and odd characters'],
                 ['Read back with', '`read()`, `readline()` …', 'the `csv` module (Chapter 6)',
                  '`pickle.load()` (Chapter 6)']], 'lccc')
    md += fold(lined(MAKE3) + '\n' + 'It prints nothing; it leaves the three files in its folder.\n',
               'The program that wrote the three files')

    # ---- Beyond: why a ₹ takes three bytes
    price = ('# a price with the rupee sign\nwith open("Price.txt", "w", encoding="utf-8") as f:\n'
             '    f.write("Kurta ₹799\\n")\n\nwith open("Price.txt", encoding="utf-8") as f:\n    text = f.read()\n'
             'print(text, end="")\nprint(len(text), "characters")\nprint(len("₹".encode("utf-8")), "bytes for ₹")\n')
    rp = run(price)
    ok(rp.raw['Price.txt'] == 'Kurta ₹799\r\n'.encode('utf-8') and len(rp.raw['Price.txt']) == 14, rp.raw)
    ok(rp.out == 'Kurta ₹799\n11 characters\n3 bytes for ₹', rp.out)
    wrong = ('# the same file read with another encoding\nwith open("Price.txt", encoding="cp1252") as f:\n'
             '    print(f.read(), end="")\n')
    rw = run(wrong, {'Price.txt': 'Kurta ₹799\n'})
    ok(rw.out == 'Kurta â‚¹799', rw.out)
    md += beyond('why a ₹ takes three bytes', (
        'The files of this book hold only English letters, digits and signs: each is one byte, from a table of 128 '
        'codes called **ASCII**. A text file can hold any character of any language, `₹`, `é` or `क`, but there are '
        'far more of them than one byte can number. The usual way to store them, **UTF-8**, keeps the ASCII '
        'characters as one byte each and gives every other character two, three or four bytes. `₹` takes three: '
        '`E2 82 B9`.\n\n' + lined(price) + '\n' + out_box(rp.out) + '\n'
        f'`Kurta ₹799` and its line end are 11 characters but {len(rp.raw["Price.txt"])} bytes on the disk: 8 for '
        'the ASCII characters, 3 for `₹`, 2 for the line end on Windows. That is one more reason why `tell()` counts '
        'bytes, and why the book keeps to ASCII files.\n\n'
        '**The encoding must be the same when the file is read.** `encoding="utf-8"` says which table to use. Read '
        'the same file with another table, `cp1252` (an old Windows one), and each of the three bytes of `₹` becomes '
        'a character of its own:\n\n' + lined(wrong) + '\n' + out_box(rw.out) + '\n'
        'So a file with characters beyond ASCII is written and read with the same `encoding="utf-8"`. '
        '`encoding` is not in the syllabus; the examination files are plain English text.'))
    write('more-5-1-why-files.md', md)


# ================================================================== 5.2 paths
def page_52():
    md = head('Online for 5.2: paths', 'section 5.2', 'The book has the store\'s folders, as Figure 5.2, and the '
              'absolute and relative paths of one file; this page finds the working folder, opens files in other '
              'folders, and lists a folder with the `os` module')
    md += book_fig('c05-folder-tree-v1.png', 'The store\'s folders', 'Figure 5.2, larger: the absolute path starts at '
                   'the drive; the relative path starts at the working folder.', 680)

    md += more_on('5.2', 'finding the working folder')
    where = '# which folder is this program working in?\nimport os\nprint(os.path.basename(os.getcwd()))\n'
    rw = run(where, cwd_sub='Store')
    ok(rw.out == 'Store', rw.out)
    md += ('A relative path such as `"Stock.txt"` or `"Orders/May.txt"` is counted from the **working folder**: the '
           'folder Python is working in while the program runs. It is not always the program\'s own folder, so it '
           'is worth knowing where it is in each way of running a program.\n\n')
    md += table(['How the program is run', 'Its working folder'],
                [['IDLE: **Run → Run Module** (F5)', 'the folder the program is saved in: IDLE moves there first'],
                 ['A command window: `py app.py`', 'the folder the window is in when you type the command, which may '
                  'not be the program\'s folder'],
                 ['A notebook on Colab', 'the folder `/content`, where the files you upload go'],
                 ['Another editor', 'often the folder that is open in the editor: see where its "Run" starts']])
    md += ('**To see it,** ask Python. `os.getcwd()` ("get the current working directory") gives the working folder\'s '
           'whole path, such as `C:\\Store`; `os.path.basename()` keeps only its last part. This program was run in a '
           'folder named `Store`:\n\n' + lined(where) + '\n' + out_box(rw.out) + '\n')

    md += more_on('5.2', 'opening a file in another folder')
    tree = {'Store/Stock.txt': STOCK, 'Store/Orders/May.txt': 'Order 101 Kurta M\nOrder 102 Jeans L\n'}
    down = ('# from C:\\Store: a file one folder down\nwith open("Orders/May.txt") as f:\n    print(f.readline(), '
            'end="")\nwith open("Orders\\\\May.txt") as f:\n    print(f.readline(), end="")\n')
    rd = run(down, tree, cwd_sub='Store')
    ok(rd.out == 'Order 101 Kurta M\nOrder 101 Kurta M', rd.out)
    up = ('# from C:\\Store\\Orders: a file one folder up\nwith open("../Stock.txt") as f:\n'
          '    print(f.readline(), end="")\n')
    ru = run(up, tree, cwd_sub='Store/Orders')
    ok(ru.out == 'Kurta M 12', ru.out)
    lost = '# from C:\\Store\\Orders: the name alone\nwith open("Stock.txt") as f:\n    print(f.readline(), end="")\n'
    rl = run_f(lost, tree, cwd_sub='Store/Orders')
    ok(rl.msg == "FileNotFoundError: [Errno 2] No such file or directory: 'Stock.txt'" and rl.line == 2, rl.msg)
    md += ('The store\'s folders of Figure 5.2: `Stock.txt` in `C:\\Store`, and `May.txt` in `C:\\Store\\Orders`. The '
           'three programs below were run in those folders.\n\n'
           '**One folder down.** From `C:\\Store`, the path goes into `Orders`. On Windows Python takes `/` or `\\` '
           'between the folders; in a string a `\\` is written `\\\\` (or the string is a raw string, `r"..."`), '
           'because `\\` starts an escape sequence such as `\\n`.\n\n' + lined(down) + '\n' + out_box(rd.out) + '\n'
           '**One folder up.** From `C:\\Store\\Orders`, `..` means "the folder above": `../Stock.txt` is '
           '`C:\\Store\\Stock.txt`.\n\n' + lined(up) + '\n' + out_box(ru.out) + '\n'
           '**The name alone, from the wrong folder.** `Stock.txt` is not in `C:\\Store\\Orders`, so Python cannot find '
           'it, though it is on the disk one folder up:\n\n' + lined(lost) + '\n' + out_box(rl.screen()) + '\n'
           'When `open()` cannot find a file that is there, look first at the working folder, then at the path. An '
           'absolute path, `r"C:\\Store\\Stock.txt"`, finds the file from any working folder, but only on a computer '
           'whose folders are the same; that is why the book\'s programs keep their files beside them and use the '
           'name alone.\n\n')

    # ---- Beyond: the os module
    ls = ('# what is in this folder?\nimport os\nprint(sorted(os.listdir()))\nprint(os.path.exists("Stock.txt"))\n'
          'print(os.path.exists("June.txt"))\nprint(os.path.exists("Orders/May.txt"))\n')
    rl2 = run(ls, tree, cwd_sub='Store')
    ok(rl2.out == "['Orders', 'Stock.txt', 'program.py']\nTrue\nFalse\nTrue", rl2.out)
    safe = ('# open the file only if it is there\nimport os\nif os.path.exists("June.txt"):\n'
            '    with open("June.txt") as f:\n        print(f.read(), end="")\nelse:\n'
            '    print("No orders for June yet")\n')
    rs = run(safe, tree, cwd_sub='Store')
    ok(rs.out == 'No orders for June yet', rs.out)
    md += beyond('the `os` module', (
        'The `os` module ("operating system") lets a program look at folders and files. Two of its functions answer '
        'the questions of this section: `os.listdir()` gives the names in the working folder (files and folders '
        'alike), and `os.path.exists(path)` says whether a path leads to a file or folder. Run in `C:\\Store`, where '
        'the program itself is saved as `program.py`:\n\n' + lined(ls) + '\n' + out_box(rl2.out) + '\n'
        '`sorted()` puts the names in order: `os.listdir()` gives them in the order the disk keeps them. '
        '`os.path.exists()` gives a second way to avoid `FileNotFoundError`, by asking first; `try` (Chapter 4, and '
        'the 5.3 page) asks afterwards:\n\n' + lined(safe) + '\n' + out_box(rs.out) + '\n'
        'The module can also make folders (`os.mkdir()`), rename files (`os.rename()`) and delete them '
        '(`os.remove()`). None of this is in the syllabus.'))
    write('more-5-2-paths.md', md)


# ================================================================== 5.3 opening and closing
def page_53():
    md = head('Online for 5.3: opening and closing a file', 'section 5.3', 'The book has `open()`, `close()` and '
              '`with`; this page looks inside the file object, shows what a file left open does, catches '
              '`FileNotFoundError` with `try`, and shows what `with` does inside')

    md += more_on('5.3', 'the file object, and a file left open')
    attrs = ('# what a file object knows about itself\nstock_file = open("Stock.txt", "r")\nprint(stock_file.name)\n'
             'print(stock_file.mode)\nprint(stock_file.closed)\nstock_file.close()\nprint(stock_file.closed)\n')
    ra = run(attrs, {'Stock.txt': STOCK})
    ok(ra.out == 'Stock.txt\nr\nFalse\nTrue', ra.out)
    md += ('`open()` gives a **file object**, and the object keeps three facts about the file it is joined to. They '
           'are **attributes**: names after a dot, with no brackets, because they are values, not methods that do '
           'something.\n\n' + lined(attrs) + '\n' + out_box(ra.out) + '\n')
    md += table(['Attribute', 'What it gives', 'Here'],
                [['`name`', 'the name or path given to `open()`', '`Stock.txt`'],
                 ['`mode`', 'the mode given to `open()` (`r` when none was given)', '`r`'],
                 ['`closed`', '`True` once the file is closed', '`False`, then `True`']], 'llc')
    left = ('# write, but do not close yet\nnote = open("Note.txt", "w")\nnote.write("Hello")\n\n'
            'check = open("Note.txt")\nprint(repr(check.read()))\ncheck.close()\n\nnote.close()\n'
            'check = open("Note.txt")\nprint(repr(check.read()))\ncheck.close()\n')
    rl = run(left)
    ok(rl.out == "''\n'Hello'", rl.out)
    md += ('**What a file left open does.** `write()` does not go to the disk at once. Python keeps what is written in '
           'a part of memory, the **buffer**, and puts it on the disk in one go when the buffer is full or the file is '
           'closed: one large write is far quicker than many small ones. Until then, the file on the disk does not '
           'have it. Here a second file object reads `Note.txt` before and after `close()`:\n\n' + lined(left) + '\n'
           + out_box(rl.out) + '\n'
           'Before `close()` the file on the disk is still empty (`\'\'`): `Hello` was only in the buffer. After '
           '`close()` it is there. A program that ends normally closes its files itself, but one that stops with an '
           'error, or is stopped, may leave the last writes unwritten; and on Windows a file that one program has '
           'open may not be renamed or deleted by another. So every file is closed as soon as the program has done '
           'with it, or opened with `with`, which closes it by itself.\n\n')

    md += explained('`try` with files')
    md += ('Chapter 4 promised this part: the exceptions a file brings, caught with `try`. The full programs are here; '
           'Chapter 4\'s page has the short version ([Online for 4.6: `try` with files]'
           '(../004-ch04-exception-handling/more-4-6-putting-it-together.md#explained-try-with-files)).\n\n')
    catch = ('# the stock list may not be there\ntry:\n    with open("Stock.txt") as stock_file:\n'
             '        print(stock_file.read(), end="")\nexcept FileNotFoundError:\n'
             '    print("Stock.txt is not in the folder")\nprint("Done")\n')
    r1, r2 = run(catch), run(catch, {'Stock.txt': STOCK})
    ok(r1.out == 'Stock.txt is not in the folder\nDone', r1.out)
    ok(r2.out == STOCK + 'Done', r2.out)
    md += ('### A file that is not there\n\nRun twice: first with no `Stock.txt` in the folder, then with the stock '
           'list of the book.\n\n' + lined(catch) + '\n' + out_box(r1.out, 'Output: no Stock.txt') + '\n'
           + file_box('Stock.txt', STOCK) + out_box(r2.out, 'Output: with Stock.txt') + '\n'
           'Without the file, `open()` throws `FileNotFoundError` on line 3; the `with` block never starts, the '
           '`except` block runs, and the program goes on to line 7. With the file, the `except` block is left out. '
           'Either way `Done` is printed: the program did not stop.\n\n')
    bad = STOCK + 'Cap S ten\n'
    fin = ('# add up the stock; a count may not be a number\nstock_file = open("Stock.txt")\ntotal = 0\ntry:\n'
           '    for line in stock_file:\n        words = line.split()\n        total = total + int(words[2])\n'
           'except ValueError:\n    print("A count is not a number:", words[2])\nfinally:\n    stock_file.close()\n'
           'print("Total so far:", total)\nprint("Closed:", stock_file.closed)\n')
    rf = run(fin, {'Stock.txt': bad})
    ok(rf.out == 'A count is not a number: ten\nTotal so far: 25\nClosed: True', rf.out)
    rg = run(fin, {'Stock.txt': STOCK})
    ok(rg.out == 'Total so far: 25\nClosed: True', rg.out)
    md += ('### `finally` that closes the file\n\nThe stock list has gained a fourth line, typed by hand with a word '
           'in place of the count.\n\n' + file_box('Stock.txt', bad) + lined(fin) + '\n' + out_box(rf.out) + '\n'
           '`int("ten")` on line 7 throws `ValueError` in the fourth turn of the loop. The loop stops, the `except` '
           'block says which count was wrong, and then **`finally` closes the file**, as it would whether anything '
           f'failed or not: with the first three lines alone the program prints `Total so far: 25` and '
           '`Closed: True` too. The counts added before the error, 12 + 5 + 8, are kept.\n\n'
           '`with` would close the file by itself; `finally` does the same work for a file opened with `open()` alone, '
           'and the next part shows that the two are one idea. Chapter 6 adds the third exception of files, '
           '`EOFError`, which `pickle.load()` throws at the end of a binary file.\n\n')

    # ---- Beyond: what with does inside
    w1 = ('# with\nwith open("Stock.txt") as stock_file:\n    print(stock_file.readline(), end="")\n'
          'print(stock_file.closed)\n')
    w2 = ('# the same, written out\nstock_file = open("Stock.txt")\ntry:\n    print(stock_file.readline(), end="")\n'
          'finally:\n    stock_file.close()\nprint(stock_file.closed)\n')
    o1, o2 = run(w1, {'Stock.txt': STOCK}).out, run(w2, {'Stock.txt': STOCK}).out
    ok(o1 == o2 == 'Kurta M 12\nTrue', (o1, o2))
    md += beyond('what `with` does inside', (
        'A `with` statement is a short way of writing `try` and `finally`. These two programs do exactly the same '
        'thing:\n\n' + lined(w1, 'with') + '\n' + lined(w2, 'try and finally') + '\n' + out_box(o1) + '\n'
        'When the block starts, `with` calls a method of the file object, `__enter__()`, which gives the object its '
        'name, `stock_file`. When the block ends, in any way (its last line, a `return`, or an exception), `with` '
        'calls `__exit__()`, which closes the file. Any object with these two methods can be used in a `with` '
        'statement; Python\'s own locks, network connections and database connections have them, so they are '
        'released as a file is closed. The names with two underscores are not in the syllabus.'))
    write('more-5-3-opening-and-closing.md', md)


# ================================================================== 5.4 the six modes
MODES = ['r', 'r+', 'w', 'w+', 'a', 'a+']


def page_54():
    md = head('Online for 5.4: the six modes', 'section 5.4', 'The book has the six modes in a table and Figure 5.3; '
              'this page runs every mode on the same file, with the file after each run, and adds the `x` mode')
    md += book_fig('c05-which-mode-v2.png', 'Which mode?', 'Figure 5.3, larger: four questions lead to each of the six '
                   'modes.', 700)

    md += more_on('5.4', 'each mode run on the same file')
    note = K.chapter_file('Note.txt')[0] + '\n'
    ok(note == 'Hello\n', note)
    md += ('`Note.txt` holds one line, `Hello`. The same program is run in each mode, on a fresh copy of the file: it '
           'opens the file, writes `XY`, goes back to the start with `seek(0)` and reads the whole file. The book\'s '
           'table "One file, six modes" shows the file after the write; here is everything each run gives. The file and '
           'what `read()` gives are shown as Python shows a string, so that each `\\n` can be seen.\n\n'
           + file_box('Note.txt', note))
    rows = []
    for m in MODES:
        src = (f'# mode {m}: write, then read from the start\nwith open("Note.txt", "{m}") as f:\n'
               f'    f.write("XY")\n    f.seek(0)\n    print(repr(f.read()))\n')
        r = run_f(src, {'Note.txt': note}, show=['Note.txt'])
        after = r.files['Note.txt']
        if m == 'r':
            ok(r.msg == 'io.UnsupportedOperation: not writable' and after == note, (m, r.msg))
            rows.append([f'`{m}`', 'line 3: `io.UnsupportedOperation: not writable`', '—', c(repr(after)) +
                         ' (unchanged)'])
            continue
        if m in ('w', 'a'):
            ok(r.msg == 'io.UnsupportedOperation: not readable' and r.line == 5, (m, r.msg))
            rows.append([f'`{m}`', 'writes; then line 5: `io.UnsupportedOperation: not readable`', '—',
                         c(repr(after))])
            continue
        ok(r.msg == '', (m, r.msg))
        read = ast.literal_eval(r.out)        # the repr printed by the program, as Python gave it
        ok(read == after, (m, read, after))
        rows.append([f'`{m}`', 'writes, then reads', c(repr(read)), c(repr(after))])
    want = {'r': 'Hello\n', 'r+': 'XYllo\n', 'w': 'XY', 'w+': 'XY', 'a': 'Hello\nXY', 'a+': 'Hello\nXY'}
    for m in MODES:
        got = run_f(f'f = open("Note.txt", "{m}")\ntry:\n    f.write("XY")\nexcept Exception:\n    pass\nf.close()\n',
                    {'Note.txt': note}, show=['Note.txt']).files['Note.txt']
        ok(got == want[m], (m, got))
    md += table(['Mode', 'What happened', '`read()` after `seek(0)`', '`Note.txt` after the run'], rows, 'llll')
    md += ('**Reading the table.**\n\n'
           '- `r` cannot write at all, and `w` and `a` cannot read: each mode without `+` does one thing.\n'
           '- `r+` keeps the file and writes **over** its first two characters: `Hello` becomes `XYllo`, and the line '
           'end stays.\n'
           '- `w` and `w+` empty the file as they open it, so only `XY` is left, with no line end.\n'
           '- `a` and `a+` keep the file and write at its **end**, after its line end, so `XY` is a second line, with '
           'no line end of its own. In `a+`, `seek(0)` lets `read()` start at the beginning, but a write would still '
           'go to the end.\n\n')
    miss = []
    for m in MODES:
        r = run_f(f'f = open("Note.txt", "{m}")\nf.close()\n', show=['Note.txt'])
        made = r.files['Note.txt'] is not None
        miss.append((m, r.msg, made))
    for m, msg, made in miss:
        if m in ('r', 'r+'):
            ok(msg.startswith('FileNotFoundError') and not made, (m, msg))
        else:
            ok(msg == '' and made, (m, msg))
    md += ('**When `Note.txt` is not there,** each mode was run again in an empty folder:\n\n')
    md += table(['Mode', 'No `Note.txt` in the folder'],
                [[f'`{m}`', '`FileNotFoundError`' if msg else 'makes an empty `Note.txt`'] for m, msg, made in miss],
                'll')
    md += see_it('see-it-which-mode.md', 'which mode?', 'asks the questions of Figure 5.3, shows the mode they lead '
                 'to, with Figure 5.3 lit up along the way, and runs a short program in that mode on `Note.txt`')

    # ---- Beyond: the x mode
    x1 = ('# x: make a new file, never empty an old one\nwith open("Bill.txt", "x") as f:\n'
          '    f.write("Bill 1: Kurta 799\\n")\nprint("Bill.txt made")\n')
    rx1 = run(x1, show=['Bill.txt'])
    ok(rx1.out == 'Bill.txt made' and rx1.files['Bill.txt'] == 'Bill 1: Kurta 799\n', rx1.files)
    rx2 = run_f(x1, {'Bill.txt': 'Bill 1: Kurta 799\n'}, show=['Bill.txt'])
    ok(rx2.msg == "FileExistsError: [Errno 17] File exists: 'Bill.txt'" and rx2.line == 2, rx2.msg)
    ok(rx2.files['Bill.txt'] == 'Bill 1: Kurta 799\n', rx2.files)
    md += beyond('the `x` mode', (
        '`w` empties a file without a word of warning: one wrong mode, and a day\'s bills are gone. The mode `x` '
        '("exclusive") makes a **new** file for writing, and refuses if the file is already there.\n\n' + lined(x1)
        + '\n' + out_box(rx1.out, 'Output: the first run') + '\n' + file_box('Bill.txt', rx1.files['Bill.txt'],
                                                                             'after the run')
        + 'Run it a second time, with `Bill.txt` now in the folder:\n\n' + out_box(rx2.screen(), 'Output: the second '
                                                                                                   'run') + '\n'
        'The file is not touched; its bill is still there. With `try` and `except FileExistsError:` a program can '
        'then ask for another name. `x` is not one of the syllabus\'s six modes, and the papers do not ask it.'))
    write('more-5-4-the-six-modes.md', md)


if __name__ == '__main__':
    page_51()
    page_52()
    page_53()
    page_54()
    print(checks[0], 'checks passed')
