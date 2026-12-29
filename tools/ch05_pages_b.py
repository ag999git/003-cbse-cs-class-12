"""Chapter 5 Files and text files, the section pages 5.5 to 5.8 (29 Dec 2026; online plan v1, O5-1 to O5-10
approved). Each page keeps the items its printed "Online for 5.x" paragraph promises, by their printed names.
Every output and every file is made by running Python; every fact the text states about one is asserted.
Run:  py -3.12 -X utf8 tools/ch05_pages_b.py   (from the repository folder)."""
import ast
import re

import ch05_common as K
import ch05_figures as F
from ch05_common import (STOCK, beyond, block, c, checks, explained, file_box, fold, head, lined, more_on, ok,
                         out_box, practice, run, run_f, see_it, site_fig, table, write)


def lit(s):
    return ast.literal_eval(s)


# ================================================================== 5.5 writing
WHAT_IN = [  # (program, files before, the file to show)
    ('f = open("A.txt", "w")\nf.write("Red")\nf.write("Blue")\nf.close()\n', {}, 'A.txt'),
    ('f = open("A.txt", "w")\nf.write("Red\\n")\nf.write("Blue\\n")\nf.close()\n', {}, 'A.txt'),
    ('f = open("A.txt", "w")\nf.write("One\\n")\nf.close()\nf = open("A.txt", "w")\nf.write("Two\\n")\nf.close()\n',
     {}, 'A.txt'),
    ('f = open("A.txt", "w")\nf.write("One\\n")\nf.close()\nf = open("A.txt", "a")\nf.write("Two\\n")\nf.close()\n',
     {}, 'A.txt'),
    ('with open("A.txt", "w") as f:\n    n = f.write("Kurta\\n")\nprint(n)\n', {}, 'A.txt'),
    ('with open("A.txt", "w") as f:\n    f.writelines(["S", "M", "L"])\n', {}, 'A.txt'),
    ('with open("A.txt", "w") as f:\n    for size in ["S", "M", "L"]:\n        f.write(size + "\\n")\n', {}, 'A.txt'),
    ('# A.txt holds one line: Hello\nwith open("A.txt", "r+") as f:\n    f.write("J")\n', {'A.txt': 'Hello\n'},
     'A.txt'),
    ('# there is no A.txt yet\nwith open("A.txt", "a") as f:\n    f.write("New\\n")\n', {}, 'A.txt'),
    ('total = 12 + 5\nwith open("A.txt", "w") as f:\n    f.write("Total " + str(total))\n', {}, 'A.txt'),
]
WHAT_IN_WHY = [
    'neither `write()` adds a line end, so the two strings are side by side on one line, and the line has no line '
    'end',
    'each string ends with `\\n`, so each is a line of its own',
    'the second `open()` in `w` empties the file first, so only the second write is left',
    '`a` keeps the file and adds at its end',
    '`write()` gives the number of characters it wrote: 5 letters and the line end make 6',
    '`writelines()` puts nothing between the strings',
    'the loop adds `\\n` to each size, so each is a line',
    '`r+` keeps the file and writes over its first character',
    '`a` makes the file when it is not there, as `w` does',
    '`str(17)` makes the number a string; there is no `\\n`, so the line has no line end',
]


def page_55():
    md = head('Online for 5.5: writing to a text file', 'section 5.5', 'The book has `write()` and `writelines()`, '
              'the line end they do not add, and `a` to append; this page writes what the user types and a list of '
              'numbers, has ten programs to work out, and runs the sample paper\'s error log')

    md += more_on('5.5', 'what the user types, and a list of numbers')
    typed_prog = ('# write the new products the user types, until a blank line\nwith open("New.txt", "w") as new:\n'
                  '    item = input("Product (Enter to stop): ")\n    while item != "":\n'
                  '        new.write(item + "\\n")\n        item = input("Product (Enter to stop): ")\n'
                  'print("Saved")\n')
    rt = run(typed_prog, typed=('Kurta M 12', 'Cap S 20', ''))
    ok(rt.files['New.txt'] == 'Kurta M 12\nCap S 20\n', rt.files)
    ok(rt.out.endswith('Saved') and rt.out.count('Product (Enter to stop):') == 3, rt.out)
    md += ('A program often writes what someone types. `input()` gives a string with no line end, so the program adds '
           'one to each; an empty string, the Enter key alone, ends the loop.\n\n' + lined(typed_prog) + '\n'
           + out_box(rt.out, 'What the screen shows') + '\n' + file_box('New.txt', rt.files['New.txt'],
                                                                         'after the run'))
    nums = ('# write the day\'s sales, one number a line\nsales = [12, 5, 8]\nwith open("Sales.txt", "w") as f:\n'
            '    for n in sales:\n        f.write(str(n) + "\\n")\n\n# read them back and add them up\n'
            'total = 0\nwith open("Sales.txt") as f:\n    for line in f:\n        total = total + int(line)\n'
            'print("Total sold:", total)\n')
    rn = run(nums)
    ok(rn.files['Sales.txt'] == '12\n5\n8\n' and rn.out == 'Total sold: 25', (rn.files, rn.out))
    bad = 'with open("Sales.txt", "w") as f:\n    f.write(12)\n'
    rb = run_f(bad)
    ok(rb.msg == 'TypeError: write() argument must be str, not int', rb.msg)
    md += ('**Numbers go in as strings, and come out as strings.** `write(12)` is a `TypeError`, so each number is '
           'turned into a string with `str()`, and given its line end. Reading them back, `int()` turns each line into '
           'a number again; it does not mind the `\\n` at the end of the line.\n\n' + lined(nums) + '\n'
           + file_box('Sales.txt', rn.files['Sales.txt'], 'after the run') + out_box(rn.out) + '\n')

    md += practice('what is in the file?')
    md += ('Ten short programs. Work out what is in `A.txt` after each, line by line, then open the answer. Each was '
           'run in a folder of its own.\n\n')
    for i, ((src, before, name), why) in enumerate(zip(WHAT_IN, WHAT_IN_WHY), 1):
        r = run(src, before, show=[name])
        after = r.files[name]
        ans = file_box(name, after, 'after the run')
        if r.out:
            ans = out_box(r.out, 'The screen') + '\n' + ans
        md += f'**{i}.**\n\n' + lined(src) + '\n' + fold(ans + f'*Why:* {why}.\n')
    got = [run(s, b, show=[n]).files[n] for s, b, n in WHAT_IN]
    ok(got == ['RedBlue', 'Red\nBlue\n', 'Two\n', 'One\nTwo\n', 'Kurta\n', 'SML', 'S\nM\nL\n', 'Jello\n', 'New\n',
               'Total 17'], got)

    md += explained('the error log')
    q7 = block('Q7')
    r4 = run(q7, show=['errorlog.txt'])
    ok(r4.out == 'Done' and r4.files['errorlog.txt'] == 'Friends were 4', (r4.out, r4.files))
    r6 = run(q7.replace('share(4)', 'share(6)'), show=['errorlog.txt'])
    ok(r6.out == 'Done' and r6.files['errorlog.txt'] is None, r6.files)
    md += ('The sample paper of 2026–27 asked what a program leaves in `errorlog.txt` (Q7 in the book). The '
           'program writes to a file only when something goes wrong: that is what a **log** is for, a record of what '
           'happened while no one was watching.\n\n' + lined(q7) + '\n' + out_box(r4.out) + '\n'
           + file_box('errorlog.txt', r4.files['errorlog.txt'], 'after the run') +
           '`share(4)` divides by `4 - 4`, which is 0, so the `except` block runs and writes the line. Run with '
           '`share(6)` instead, nothing goes wrong: `1200 / 2` is returned, the `except` block never runs, and '
           '`errorlog.txt` is **never made**. A file opened in `w` is made only when `open()` runs.\n\n')
    log = ('# keep every error, one line each\ndef share(friends):\n    try:\n        return 1200 / (friends - 4)\n'
           '    except ZeroDivisionError:\n        with open("errorlog.txt", "a") as log:\n'
           '            log.write("Friends were " + str(friends) + "\\n")\n\nfor n in [4, 6, 4]:\n    share(n)\n'
           'print("Done")\n')
    rl = run(log, show=['errorlog.txt'])
    ok(rl.files['errorlog.txt'] == 'Friends were 4\nFriends were 4\n', rl.files)
    rw = run(log.replace('"a") as log', '"w") as log'), show=['errorlog.txt'])
    ok(rw.files['errorlog.txt'] == 'Friends were 4\n', rw.files)
    md += ('**A log that keeps every error.** In `w`, each error would empty the file and leave only the last one. A '
           'real log is opened in `a`, and each entry ends with `\\n`:\n\n' + lined(log) + '\n' + out_box(rl.out) + '\n'
           + file_box('errorlog.txt', rl.files['errorlog.txt'], 'after the run') +
           'Two errors, two lines. With `"w"` on line 6 the file would hold one line only: the second error\'s write '
           'emptied the file first.\n\n')
    write('more-5-5-writing.md', md)


# ================================================================== 5.6 reading
THREE = [('Blank.txt', 'Kurta\n\nShirt\n', 'three lines, the second blank'),
         ('NoEnd.txt', 'Kurta\nShirt', 'two lines, no line end on the last'),
         ('Empty.txt', '', 'nothing at all')]
CALLS = ['read()', 'readlines()', 'readline() once', 'readline() twice', 'readline() three times',
         'turns of `for line in f`']
CALLS_SRC = '''import sys
name = sys.argv[1] if len(sys.argv) > 1 else "{name}"
with open(name) as f:
    print(repr(f.read()))
with open(name) as f:
    print(repr(f.readlines()))
with open(name) as f:
    print(repr(f.readline()))
    print(repr(f.readline()))
    print(repr(f.readline()))
with open(name) as f:
    n = 0
    for line in f:
        n = n + 1
    print(n)
'''
READS = [  # (question, the program's last lines on Stock.txt)
    ('What does `f.read(3)` give, just after `f = open("Stock.txt")`?', 'print(repr(f.read(3)))'),
    ('What does the second `readline()` give?', 'f.readline()\nprint(repr(f.readline()))'),
    ('`read(5)`, and then `readline()`: what does the `readline()` give?', 'f.read(5)\nprint(repr(f.readline()))'),
    ('How many items are in `f.readlines()`?', 'print(len(f.readlines()))'),
    ('What is the last item of `f.readlines()`?', 'print(repr(f.readlines()[-1]))'),
    ('`read()` twice: what does the second give?', 'f.read()\nprint(repr(f.read()))'),
    ('What does `len(f.read())` give?', 'print(len(f.read()))'),
    ('`readlines()`, and then `readline()`: what does the `readline()` give?',
     'f.readlines()\nprint(repr(f.readline()))'),
]
READS_WHY = [
    '`read(n)` gives n characters from the pointer, here the start',
    'the first call took the whole first line, with its `\\n`; the second starts at `Jeans`',
    'the pointer is after `Kurta`, so `readline()` gives the rest of that line, from the space',
    'one string for each line',
    'each line keeps its `\\n`, the last one too in this file',
    'the first `read()` took everything; the pointer is at the end, and the end gives `\'\'`',
    'lines of 11, 10 and 10 characters, each line end read as one `\\n` (on the disk the file is 34 bytes)',
    '`readlines()` left the pointer at the end, so `readline()` finds nothing: `\'\'`',
]
READS_ANS = ["'Kur'", "'Jeans L 5\\n'", "' M 12\\n'", '3', "'Shirt S 8\\n'", "''", '31', "''"]


def page_56():
    md = head('Online for 5.6: reading', 'section 5.6', 'The book has `read()`, `read(n)`, `readline()`, '
              '`readlines()`, the loop on `Stock.txt` and Figure 5.4; this page runs the four calls on three more files, sets a '
              '`while` loop beside the `for` loop, and has eight questions on what a call reads')
    # 29 Dec 2026 (Chapter 5 v4, B1): the book's new Figure 5.4
    md += K.book_fig('c05-read-n-v1.png', 'read(15) against readline(15)', 'Figure 5.4, larger: `read(15)` runs on '
                     'into the next line; `readline(15)` stops at the end of the first line, after 11 characters.', 680)

    md += more_on('5.6', 'the four calls on three more files')
    md += ('The files that cause mistakes are the unusual ones: a blank line, a last line with no line end, and an '
           'empty file. Each call was run on each, on a freshly opened file, by one program (in the box below the '
           'table). The results are shown as Python shows them with `repr()`, so that every `\\n` can be seen.\n\n')
    for name, text, what in THREE:
        md += file_box(name, text) if text else f'*`{name}`: {what} (0 bytes).*\n\n'
    cols = {}
    for name, text, _ in THREE:
        r = run(CALLS_SRC.format(name=name), {name: text})
        vals = r.out.split('\n')
        ok(len(vals) == 6, vals)
        cols[name] = vals
    ok(cols['Blank.txt'][:5] == ["'Kurta\\n\\nShirt\\n'", "['Kurta\\n', '\\n', 'Shirt\\n']", "'Kurta\\n'", "'\\n'",
                                 "'Shirt\\n'"] and cols['Blank.txt'][5] == '3', cols['Blank.txt'])
    ok(cols['NoEnd.txt'] == ["'Kurta\\nShirt'", "['Kurta\\n', 'Shirt']", "'Kurta\\n'", "'Shirt'", "''", '2'],
       cols['NoEnd.txt'])
    ok(cols['Empty.txt'] == ["''", '[]', "''", "''", "''", '0'], cols['Empty.txt'])
    rows = []
    for i, call in enumerate(CALLS):
        label = call if call.startswith('turns') else f'`{call.split()[0]}`' + call[len(call.split()[0]):]
        if call.startswith('readline() ') and call != 'readline() once':
            label = f'the {"second" if "twice" in call else "third"} `readline()`'
        rows.append([label] + [c(cols[n][i]) if i < 5 else cols[n][i] for n, _, _ in THREE])
    md += table(['Call', '`Blank.txt`', '`NoEnd.txt`', '`Empty.txt`'], rows, 'llll')
    md += ('**Reading the table.**\n\n'
           '- A **blank line** is not the end of the file: `readline()` gives `\'\\n\'`, a string of one character, '
           'and only the end gives `\'\'`. A loop that stops at the first `\'\\n\'` stops too early.\n'
           '- A **last line with no line end** comes back without `\\n`: `\'Shirt\'`. A program that cuts off the '
           'last character of each line with `line[:-1]` would cut the `t`; `rstrip()` is safe on every line.\n'
           '- An **empty file** gives `\'\'` to `read()` and `readline()`, `[]` to `readlines()`, and the loop never '
           'turns. No call throws an error.\n\n')
    md += fold(lined(CALLS_SRC.format(name='Blank.txt').replace(
        'import sys\nname = sys.argv[1] if len(sys.argv) > 1 else "Blank.txt"\n', 'name = "Blank.txt"\n')),
        'The program that made the table (with each file\'s name in turn)')
    ok(run(CALLS_SRC.format(name='Blank.txt').replace('import sys\nname = sys.argv[1] if len(sys.argv) > 1 else '
                                                      '"Blank.txt"\n', 'name = "Blank.txt"\n'),
           {'Blank.txt': THREE[0][1]}).out.split('\n') == cols['Blank.txt'])

    loop_for = '# for: one turn a line\nwith open("Stock.txt") as f:\n    for line in f:\n        print(line.rstrip())\n'
    loop_while = ('# while: readline() until the end\nwith open("Stock.txt") as f:\n    line = f.readline()\n'
                  '    while line != "":\n        print(line.rstrip())\n        line = f.readline()\n')
    o1, o2 = run(loop_for, {'Stock.txt': STOCK}).out, run(loop_while, {'Stock.txt': STOCK}).out
    ok(o1 == o2 == 'Kurta M 12\nJeans L 5\nShirt S 8', (o1, o2))
    ob = run(loop_while, {'Stock.txt': THREE[0][1]}).out
    ok(ob == 'Kurta\n\nShirt', ob)
    md += ('**A `while` loop with `readline()`.** Older programs read a file this way, and some books still do, so it '
           'is worth being able to read. The two programs give the same output:\n\n'
           + lined(loop_for, 'for') + '\n' + lined(loop_while, 'while') + '\n' + out_box(o1) + '\n'
           'The `while` loop reads the first line before it starts (line 3), tests it (line 4), and reads the next '
           'line at the end of each turn (line 6); the test fails only at the end of the file, where `readline()` '
           'gives `\'\'`. On `Blank.txt` it prints all three lines, the blank one too, because `\'\\n\'` is not '
           '`\'\'`. Forget line 6 and the loop never ends: `line` is never read again. That is why the `for` loop is '
           'the one to write; the `while` loop is the one to be able to read.\n\n')
    md += see_it('see-it-the-file-pointer.md', 'the file pointer', 'lets you choose `read()`, `read(n)`, '
                 '`readline()` or `readlines()` one after another on `Stock.txt`, and shows what each gives, with '
                 'its `\\n`s, and where the next read starts')

    md += practice('what does it read?')
    md += 'Each program starts with `f = open("Stock.txt")`. Work out what it prints, then open the answer.\n\n'
    md += file_box('Stock.txt', STOCK)
    for i, ((q, tail), why, want) in enumerate(zip(READS, READS_WHY, READS_ANS), 1):
        src = 'f = open("Stock.txt")\n' + tail + '\nf.close()\n'
        r = run(src, {'Stock.txt': STOCK})
        ok(r.out == want, (i, r.out, want))
        md += f'**{i}.** {q}\n\n' + lined(src) + '\n' + fold(out_box(r.out) + f'\n*Why:* {why}.\n')
    write('more-5-6-reading.md', md)


# ================================================================== 5.7 seek and tell
def page_57():
    md = head('Online for 5.7: `seek()` and `tell()`', 'section 5.7', 'The book has the pointer program and Figure '
              '5.5 on Windows; this page sets the numbers that Colab and Linux give beside them, and shows `seek()` in '
              'a binary file')
    md += K.book_fig('c05-file-pointer-v1.png', 'The file pointer in Stock.txt', 'Figure 5.5, larger: where the '
                     'pointer is after each call, on Windows.', 680)

    md += more_on('5.7', 'the Windows numbers and the Linux numbers')
    prog = block('Moving the pointer')
    rwin = run(prog, {'Stock.txt': STOCK})
    rlin = run(prog, {'Stock.txt': STOCK}, lf=True)
    ok(len(rwin.raw['Stock.txt']) == 34 and len(rlin.raw['Stock.txt']) == 31, (rwin.raw, rlin.raw))
    w, l_ = rwin.out.split('\n'), rlin.out.split('\n')
    ok(w == ['0', 'Kurta', '5', '12', 'Kurta', '34'] and l_ == ['0', 'Kurta', '5', '11', 'Kurta', '31'], (w, l_))
    md += ('The program of section 5.7, run twice on `Stock.txt`: once as written by Python on Windows, where each line '
           'end is two bytes on the disk, and once as written on Linux, where it is one byte. Google Colab runs on '
           'Linux, so a notebook gives the second column.\n\n' + lined(prog) + '\n')
    lines_of = [3, 4, 5, 7, 9, 10]
    src_lines = prog.split('\n')
    rows = []
    for n, a, b in zip(lines_of, w, l_):
        ok(src_lines[n - 1].strip().startswith('print('), (n, src_lines[n - 1]))
        rows.append([str(n), c(src_lines[n - 1].strip()), f'`{a}`', f'`{b}`', 'the same' if a == b else
                     'one byte less for each line end passed'])
    md += table(['Line', 'Prints', 'Windows', 'Linux, Colab', ''], rows, 'clccl')
    md += ('Only the numbers that count **past a line end** differ. After `readline()` the pointer is past one line '
           'end: 12 on Windows, 11 on Linux. At the end of the file it is past three: 34 and 31. The characters read '
           'are the same, `Kurta` each time, because Python reads either line end as one `\\n`. Both numbers are right '
           'for their computer. In a written answer about `tell()` after a line end, say which you count: a line end '
           'is two bytes on Windows and one on Linux.\n\n')
    md += see_it('see-it-the-file-pointer.md', 'the file pointer', 'also steps through this program a line at a '
                 'time: the pointer moves along a strip of `Stock.txt`, with what `tell()` gives after each step')

    # ---- Beyond: seek in a binary file
    binp = ('# the same file, opened as bytes\nwith open("Stock.txt", "rb") as f:\n    f.seek(-3, 2)\n'
            '    print(f.read())\n    f.seek(6)\n    f.seek(2, 1)\n    print(f.tell(), f.read(2))\n')
    rb = run(binp, {'Stock.txt': STOCK})
    ok(rb.out == "b'8\\r\\n'\n8 b'12'", rb.out)
    txtp = '# the same moves in a text file\nwith open("Stock.txt") as f:\n    f.seek(-3, 2)\n'
    rt = run_f(txtp, {'Stock.txt': STOCK})
    ok(rt.msg == "io.UnsupportedOperation: can't do nonzero end-relative seeks" and rt.line == 3, rt.msg)
    md += beyond('`seek()` in a binary file', (
        'In a text file `seek()` takes only a place counted from the start, or 0 from the pointer or the end '
        '(section 5.7): a character may be more than one byte, so Python will not count back over bytes it would '
        'have to turn into characters. A file opened in **binary** mode, `"rb"`, gives bytes, not characters, and '
        'there `seek()` can count from anywhere:\n\n' + lined(binp) + '\n' + out_box(rb.out) + '\n'
        '`seek(-3, 2)` goes three bytes back from the end; `read()` gives the bytes `8`, `\\r` and `\\n`, the last '
        'number and the two-byte line end of Windows, as a **bytes** value, written `b\'...\'`. `seek(6)` and then '
        '`seek(2, 1)` go to byte 6 and two bytes on, to 8, where `12` starts. The same first move in a text file:\n\n'
        + lined(txtp) + '\n' + out_box(rt.screen()) + '\n'
        'Chapter 6 opens binary files to keep lists and dictionaries with `pickle`; moving by bytes in them is not '
        'in the syllabus.'))
    write('more-5-7-seek-and-tell.md', md)


# ================================================================== 5.8 the text-file function
STOCK4 = STOCK + 'Cap S 20\n'
COPY = ('# copy a file, line by line\ndef copy_file(source, target):\n    with open(source) as old:\n'
        '        with open(target, "w") as new:\n            for line in old:\n                new.write(line)\n\n'
        'copy_file("Stock.txt", "Stock-copy.txt")\nprint("Copied")\n')
DELETE = ('# delete a line by its number (1 is the first line)\ndef delete_line(name, number):\n'
          '    with open(name) as f:\n        lines = f.readlines()\n    if number < 1 or number > len(lines):\n'
          '        print("The file has only", len(lines), "lines")\n    else:\n        gone = lines.pop(number - 1)\n'
          '        with open(name, "w") as f:\n            f.writelines(lines)\n'
          '        print("Deleted:", gone.rstrip())\n\ndelete_line("Stock.txt", 2)\ndelete_line("Stock.txt", 9)\n')
INSERT = ('# put in a new line, so that it becomes line number `number`\ndef insert_line(name, number, text):\n'
          '    with open(name) as f:\n        lines = f.readlines()\n    lines.insert(number - 1, text + "\\n")\n'
          '    with open(name, "w") as f:\n        f.writelines(lines)\n\ninsert_line("Stock.txt", 2, "Top XL 7")\n'
          'print("Put in")\n')

SHOP = ('Delivery was quick and the kurta fits well.\nThe jeans are too long for me.\n'
        'Excellent quality at a fair price!\nSize M was out of stock again.\nWill order again in 2025.\n')
TESTS = [  # (the question, the test line of step 5, the function)
    ('counts the lines that start with `The`', '`line.startswith("The")`',
     'def count_the():\n    count = 0\n    with open("Shop.txt") as f:\n        for line in f:\n'
     '            if line.startswith("The"):\n                count = count + 1\n    return count\n\n'
     'print(count_the())\n'),
    ('counts the words that start with a vowel', '`word[0] in "aeiouAEIOU"`',
     'def vowel_words():\n    count = 0\n    with open("Shop.txt") as f:\n        for word in f.read().split():\n'
     '            if word[0] in "aeiouAEIOU":\n                count = count + 1\n    return count\n\n'
     'print(vowel_words())\n'),
    ('counts the digits', '`ch.isdigit()`',
     'def count_digits():\n    count = 0\n    with open("Shop.txt") as f:\n        for ch in f.read():\n'
     '            if ch.isdigit():\n                count = count + 1\n    return count\n\nprint(count_digits())\n'),
    ('displays the lines with more than 6 words', '`len(line.split()) > 6`',
     'def long_lines():\n    with open("Shop.txt") as f:\n        for line in f:\n'
     '            if len(line.split()) > 6:\n                print(line.rstrip())\n\nlong_lines()\n'),
    ('counts the word `the`, in capital or small letters', '`word.lower() == "the"`',
     'def count_word_the():\n    count = 0\n    with open("Shop.txt") as f:\n        for word in f.read().split():\n'
     '            if word.lower() == "the":\n                count = count + 1\n    return count\n\n'
     'print(count_word_the())\n'),
    ('displays the words longer than 6 characters', '`len(word) > 6`',
     'def long_words():\n    with open("Shop.txt") as f:\n        for word in f.read().split():\n'
     '            if len(word) > 6:\n                print(word)\n\nlong_words()\n'),
    ('counts the capital letters', '`ch.isupper()`',
     'def count_capitals():\n    count = 0\n    with open("Shop.txt") as f:\n        for ch in f.read():\n'
     '            if ch.isupper():\n                count = count + 1\n    return count\n\n'
     'print(count_capitals())\n'),
    ('displays the lines that end with `!`', '`line.rstrip().endswith("!")`',
     'def show_exclaim():\n    with open("Shop.txt") as f:\n        for line in f:\n'
     '            if line.rstrip().endswith("!"):\n                print(line.rstrip())\n\nshow_exclaim()\n'),
    ('counts the spaces', '`ch == " "`',
     'def count_spaces():\n    count = 0\n    with open("Shop.txt") as f:\n        for ch in f.read():\n'
     '            if ch == " ":\n                count = count + 1\n    return count\n\nprint(count_spaces())\n'),
    ('displays the longest line', '`len(line) > len(longest)`',
     'def longest_line():\n    longest = ""\n    with open("Shop.txt") as f:\n        for line in f:\n'
     '            if len(line) > len(longest):\n                longest = line\n    print(longest.rstrip())\n\n'
     'longest_line()\n'),
    ('counts the lines that have the word `stock` in them', '`"stock" in line`',
     'def stock_lines():\n    count = 0\n    with open("Shop.txt") as f:\n        for line in f:\n'
     '            if "stock" in line:\n                count = count + 1\n    return count\n\n'
     'print(stock_lines())\n'),
    ('displays every line with its number in front', 'none: every line is shown, with `number = number + 1`',
     'def numbered():\n    number = 0\n    with open("Shop.txt") as f:\n        for line in f:\n'
     '            number = number + 1\n            print(number, line.rstrip())\n\nnumbered()\n'),
    ('counts the words that end with `s`', '`word.endswith("s")`',
     'def s_words():\n    count = 0\n    with open("Shop.txt") as f:\n        for word in f.read().split():\n'
     '            if word.endswith("s"):\n                count = count + 1\n    return count\n\nprint(s_words())\n'),
    ('displays the words of exactly four characters', '`len(word) == 4`',
     'def four_words():\n    with open("Shop.txt") as f:\n        for word in f.read().split():\n'
     '            if len(word) == 4:\n                print(word)\n\nfour_words()\n'),
    ('counts the vowels', '`ch in "aeiouAEIOU"`',
     'def count_vowels():\n    count = 0\n    with open("Shop.txt") as f:\n        for ch in f.read():\n'
     '            if ch in "aeiouAEIOU":\n                count = count + 1\n    return count\n\n'
     'print(count_vowels())\n'),
    ('displays the lines that start with a capital `S` or `W`', '`line[0] in "SW"`',
     'def s_or_w():\n    with open("Shop.txt") as f:\n        for line in f:\n            if line[0] in "SW":\n'
     '                print(line.rstrip())\n\ns_or_w()\n'),
    ('counts the lines of the file', 'none: every line is counted',
     'def count_lines():\n    count = 0\n    with open("Shop.txt") as f:\n        for line in f:\n'
     '            count = count + 1\n    return count\n\nprint(count_lines())\n'),
    ('displays the first word of each line', 'none: `line.split()[0]` of every line',
     'def first_words():\n    with open("Shop.txt") as f:\n        for line in f:\n'
     '            print(line.split()[0])\n\nfirst_words()\n'),
    ('displays the words with `e` in them twice or more', '`word.count("e") >= 2`',
     'def two_e():\n    with open("Shop.txt") as f:\n        for word in f.read().split():\n'
     '            if word.count("e") >= 2:\n                print(word)\n\ntwo_e()\n'),
    ('counts the characters that are not spaces or line ends', '`ch not in " \\n"`',
     'def count_marks():\n    count = 0\n    with open("Shop.txt") as f:\n        for ch in f.read():\n'
     '            if ch not in " \\n":\n                count = count + 1\n    return count\n\n'
     'print(count_marks())\n'),
]
TRACES = [  # (file name, text, function, columns, a function of the turn's variables for each column)
    ('Tag.txt', 'New kurtas in\nsizes S to XL\n',
     'def long_words():\n    count = 0\n    with open("Tag.txt") as f:\n        for word in f.read().split():\n'
     '            if len(word) > 4:\n                count = count + 1\n    return count\n\nprint(long_words())\n',
     'word'),
    ('Tag.txt', 'New kurtas in\nsizes S to XL\n',
     'def lines_with_capital_s():\n    count = 0\n    with open("Tag.txt") as f:\n        for line in f:\n'
     '            if "S" in line:\n                count = count + 1\n    return count\n\n'
     'print(lines_with_capital_s())\n', 'line'),
]


def turns(src, files, var):
    """The turns of the loop of a text-file function, by Python's own tracer: at each test line, the loop variable
    and count before the test; then whether the test passed (from the count after it)."""
    import os
    import sys
    import tempfile
    from pathlib import Path
    code_ = compile(src, '<prog>', 'exec')
    test_no = next(i for i, ln in enumerate(src.split('\n'), 1) if ln.strip().startswith('if '))
    seen = []

    def tr(frame, event, arg):
        if frame.f_code.co_filename != '<prog>':
            return tr
        if event == 'line' and frame.f_lineno == test_no:
            seen.append((frame.f_locals[var], frame.f_locals['count']))
        return tr
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        for n, t in files.items():
            with open(Path(d) / n, 'w') as fh:
                fh.write(t)
        os.chdir(d)
        sys.settrace(tr)
        try:
            exec(code_, {'__name__': '__main__', 'print': lambda *a, **k: None})
        finally:
            sys.settrace(None)
            os.chdir(here)
    final = run(src, files).out
    rows = []
    for k, (v, cnt) in enumerate(seen):
        nxt = seen[k + 1][1] if k + 1 < len(seen) else int(final)
        rows.append((v, cnt, nxt > cnt, nxt))
    ok(rows[-1][3] == int(final), (rows, final))
    return rows, final


def page_58():
    md = head('Online for 5.8: the text-file function', 'section 5.8', 'The book has the method in steps, Figures '
              '5.6 and 5.7 and the three practicals; this page copies a file, deletes a line and puts one in, has twenty new '
              'tests in the papers\' shape, and traces two functions turn by turn')
    # 29 Dec 2026 (Chapter 5 v4, A1 and B2): Figure 5.6 redrawn (step 7: if the question asks for a number), and
    # the book's new Figure 5.7
    md += K.book_fig('c05-function-steps-v2.png', 'The text-file function', 'Figure 5.6, larger: the shape is the '
                     'same in every question.', 460)
    md += K.book_fig('c05-split-chain-v1.png', 'One line through split(), [2], int() and < 10', 'Figure 5.7, '
                     'larger: the first line of `Stock.txt` through each step of the test, with the type of each '
                     'value.', 680)

    md += more_on('5.8', 'copying a file, deleting a line, putting in a line')
    F.draw_all()
    md += ('Three programs that change a whole file, from the author\'s own book of 2019 (section 15.4.3 and 15.6), '
           'written here in this book\'s way. Each one reads, changes and writes; each flowchart has the numbers of '
           'its program\'s steps.\n\n')
    rc = run(COPY, {'Stock.txt': STOCK})
    ok(rc.files['Stock-copy.txt'] == STOCK and rc.files['Stock.txt'] == STOCK and rc.out == 'Copied', rc.files)
    md += ('### Copying a file\n\n' + site_fig('c05-copy-flow.png', 'Copy a file', 'Copy a file: steps 2 to 4 are '
                                               'lines 3 to 6.', 380)
           + file_box('Stock.txt', STOCK) + lined(COPY) + '\n' + out_box(rc.out) + '\n'
           + file_box('Stock-copy.txt', rc.files['Stock-copy.txt'], 'after the run') +
           'Two files are open at once, one to read (step 2, line 3) and one to write (line 4). The loop (step 3) '
           'reads a line at a time, and each line keeps its `\\n`, so `write()` (step 4) needs none. A file of any '
           'size is copied this way using the memory of one line.\n\n')
    rd = run(DELETE, {'Stock.txt': STOCK4}, show=['Stock.txt'])
    ok(rd.out == 'Deleted: Jeans L 5\nThe file has only 3 lines', rd.out)
    ok(rd.files['Stock.txt'] == 'Kurta M 12\nShirt S 8\nCap S 20\n', rd.files)
    md += ('### Deleting a line by its number\n\n' + site_fig('c05-delete-line-flow.png', 'Delete a line by its number',
                                                              'Delete a line: step 2 is lines 3–4, step 3 line 5, '
                                                              'step 4 line 8, step 5 lines 9–11, step 6 line 6.', 460)
           + file_box('Stock.txt', STOCK4) + lined(DELETE) + '\n' + out_box(rd.out) + '\n'
           + file_box('Stock.txt', rd.files['Stock.txt'], 'after the run') +
           'A text file cannot lose a line in the middle while it is open: the bytes after it would all have to move. '
           'So the program reads every line into a list (step 2), takes the line out of the **list** with `pop()` '
           '(step 4), and writes the whole list back in `w` (step 5), which empties the file first. Line 2 of the '
           'user is position 1 of the list, so `pop(number - 1)`. The test of step 3 stops a number the file does not '
           'have: the second call asks for line 9 of a file that now has three, and nothing is changed.\n\n')
    ri = run(INSERT, {'Stock.txt': STOCK}, show=['Stock.txt'])
    ok(ri.files['Stock.txt'] == 'Kurta M 12\nTop XL 7\nJeans L 5\nShirt S 8\n', ri.files)
    md += ('### Putting in a new line\n\n' + site_fig('c05-insert-line-flow.png', 'Put in a new line', 'Put in a line: '
                                                      'step 2 is lines 3–4, step 3 line 5, step 4 lines 6–7.', 380)
           + file_box('Stock.txt', STOCK) + lined(INSERT) + '\n' + out_box(ri.out) + '\n'
           + file_box('Stock.txt', ri.files['Stock.txt'], 'after the run') +
           'The same idea: read the list, change the list, write the list. `insert(1, …)` puts `Top XL 7` before '
           'position 1, so it becomes line 2, and the `\\n` added to it keeps it a line of its own. The 2019 book '
           'shows a second way, for a file too large to hold in a list: read the old file a line at a time into a '
           'new one, writing the new line on the way, then put the new file in place of the old.\n\n')

    md += practice('the text-file function')
    md += ('Twenty new questions in the shape of the papers\' 3-mark question: "Write a function that …". Every one '
           'reads `Shop.txt`. For each, decide first what to read (characters, words or lines) and the test of step '
           '5, then write the function; the answer shows the test, a function that gives the marks, and what it '
           'prints for this file.\n\n' + file_box('Shop.txt', SHOP))
    outs = []
    for i, (q, test, src) in enumerate(TESTS, 1):
        r = run(src, {'Shop.txt': SHOP})
        outs.append(r.out)
        read_as = ('characters' if 'f.read():' in src else 'words' if '.split():' in src else 'lines')
        ok(read_as == 'lines' or 'with open("Shop.txt")' in src, src)
        md += (f'**{i}.** Write a function that reads `Shop.txt` and {q}.\n\n'
               + fold(f'Read it as **{read_as}**; the test: {test}.\n\n' + lined(src) + '\n' + out_box(r.out)
                      + '\n', 'Answer'))
    # each output checked against the same question answered another way, by Python on the file's text
    L, W = SHOP.splitlines(), SHOP.split()
    want = [str(sum(x.startswith('The') for x in L)), str(sum(w[0] in 'aeiouAEIOU' for w in W)),
            str(sum(ch.isdigit() for ch in SHOP)), '\n'.join(x for x in L if len(x.split()) > 6),
            str(sum(w.lower() == 'the' for w in W)), '\n'.join(w for w in W if len(w) > 6),
            str(sum(ch.isupper() for ch in SHOP)), '\n'.join(x for x in L if x.endswith('!')),
            str(SHOP.count(' ')), max(L, key=len), str(sum('stock' in x for x in L)),
            '\n'.join(f'{k} {x}' for k, x in enumerate(L, 1)), str(sum(w.endswith('s') for w in W)),
            '\n'.join(w for w in W if len(w) == 4), str(sum(ch in 'aeiouAEIOU' for ch in SHOP)),
            '\n'.join(x for x in L if x[0] in 'SW'), str(len(L)), '\n'.join(x.split()[0] for x in L),
            '\n'.join(w for w in W if w.count('e') >= 2), str(sum(ch not in ' \n' for ch in SHOP))]
    for k, (o, wv) in enumerate(zip(outs, want), 1):
        ok(o == wv, (k, o, wv))
    ok(len(TESTS) == 20 and len({t for _, t, _ in TESTS}) == 20)

    md += '## Trace it yourself\n\n'
    md += ('Two functions run on a small file, a turn at a time. Copy the table, fill in each row by hand, then open '
           'the answer. This is how the book\'s table of `count_low_stock()` was made: by running the function and '
           'writing down the loop variable and `count` at each turn.\n\n')
    for k, (name, text, src, var) in enumerate(TRACES, 1):
        rows, final = turns(src, {name: text}, var)
        test = next(ln.strip()[3:-1] for ln in src.split('\n') if ln.strip().startswith('if '))
        md += f'### {k}. `{src.split("(")[0][4:]}()`\n\n' + file_box(name, text) + lined(src) + '\n'
        blank = table(['Turn', f'`{var}`', f'`{test}`', '`count` after'], [[str(i), '', '', ''] for i in
                                                                            range(1, len(rows) + 1)], 'clcc')
        md += blank
        filled = table(['Turn', f'`{var}`', f'`{test}`', '`count` after'],
                       [[str(i), c(repr(v)) if var == 'line' else f'`{v}`', str(p), str(n)]
                        for i, (v, _, p, n) in enumerate(rows, 1)], 'clcc')
        ok(any(r[2] for r in rows) and not all(r[2] for r in rows), rows)     # a trace where the test both passes and fails
        md += fold(filled + f'The function returns `{final}`, and `print()` shows it.\n')
    write('more-5-8-the-text-file-function.md', md)


if __name__ == '__main__':
    page_55()
    page_56()
    page_57()
    page_58()
    print(checks[0], 'checks passed')
