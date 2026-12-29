"""Chapter 5 Files and text files: the online questions by type (29 Dec 2026; online plan
01-chapters/ch05-text-files/ch05-online-plan-v1.md, section 5, O5-1 to O5-10 approved: 70 questions on 8 pages).
Every answer is directly below its question (folded on the pages of programs). Every output, file, number and error
is made here by running Python 3.12 on Windows with the question's file written in a scratch folder, and asserted; in a
multiple-choice question the option marked right is checked against Python and every other option is checked to
differ. No program repeats a program of the book or of the section pages, no code piece of a question repeats one of a
printed question, and no statement repeats a sentence of the book (all checked). Where a question keeps the shape of a
CBSE paper part, with new data and a new test, it is marked "Based on: <paper>".
Run:  py -3.12 -X utf8 tools/ch05_questions.py   (from the repository folder)."""
import re

import ch05_common as K
from ch05_common import MD, STOCK, checks, file_box, fold, lined, ok, out_box, run, run_f, table, write

PRINTED = [m.group(1).strip() for m in re.finditer(r'```python \{[^}]*\}\n(.*?)\n```', MD, re.S)]
# the programs of the section pages (5.1-5.8) count as printed too: a question must be new there as well
for _p in K.D.glob('*.md'):
    PRINTED += [m.group(1).strip() for m in re.finditer(r'```python[^\n]*\n(.*?)\n```', _p.read_text(encoding='utf-8'),
                                                         re.S)]
PLAIN = re.sub(r'[`*]', '', MD)
_QLINES = [ln for ln in MD.split('\n') if re.match(r'\((\d)\) |\*\*Q\d+\.\*\*|\*\*\d+\.\*\* |\*\*(Differentiate|Explain)\.\*\*', ln)]
_QLINES += [m.group(1) for m in re.finditer(r'^::: byte label="Quick check"\n(.*?)\n:::', MD, re.S | re.M)]
PRINTED_Q_CODE = {c for ln in _QLINES for c in re.findall(r'`([^`]+)`', ln)
                  if re.search(r'[(\["+/%]', c) and not re.fullmatch(r'[\w.]+\(\)', c) and len(c) > 3
                  and c not in ('open("Stock.txt")', 'f = open("Stock.txt")')}   # modes and the plain open are words


def new_question(text):
    """No code piece of a question may be a code piece of a printed question (Check yourself, Quick practice, Q1-Q34)."""
    for c in re.findall(r'`([^`]+)`', text):
        ok(c not in PRINTED_Q_CODE, ('printed question code', c, text))
    return text


def new_program(src):
    """A question's program must not be a program of the book or of a section page (nor a long piece of one)."""
    s = src.strip()
    ok(all(s != p and not (len(s) > 60 and s in p) for p in PRINTED), s)
    return src


def new_text(t):
    """A statement must not be a sentence of the book."""
    ok(re.sub(r'[`*]', '', t).rstrip('.') not in PLAIN, t)
    return t


def opts(options):
    return ' '.join(f'({chr(97 + i)}) {o}' for i, o in enumerate(options))


def tag(diff, sec, based=''):
    return f'*({diff} · {sec}' + (f' · Based on: {based}' if based else '') + ')*'


def intro(kind, marks, n):
    return (f'# Chapter 5: Files and text files: {kind} ({n})\n\n*Chapter 5 · Questions (online). {marks} Try each one '
            'first. The difficulty (E easy, M medium, H hard), the section of the book and, where a question keeps the '
            'shape of a CBSE paper part with new data, that paper are given in brackets. None repeats a question '
            'printed in the book. The files are written as Python on Windows writes them, so a line end is two bytes '
            'on the disk.*\n\n')


def error_of(setup, stmt, files):
    """The name of the exception the statement throws after setup (io.UnsupportedOperation as Python names it), or
    'ok'."""
    r = run_f(setup + '\n' + stmt + '\n', files)
    return r.msg.split(':')[0] if r.msg else 'ok'


SIZES = 'S\nM\nL\nXL\n'


# ------------------------------------------------------------------ 01 multiple choice (12)
def mcq():
    qs = []   # (question, program, files shown, options, right, why, tag)

    def screen_q(text, src, files, options, right, why, t):
        new_program(src)
        out = run(src, files).out
        shown = [o.strip('`') for o in options]
        got = out.replace('\n', ' ')
        ok(shown[right] == got, (shown[right], got))
        ok(all(s != got for i, s in enumerate(shown) if i != right))
        qs.append((text, src, files, options, right, why, t))

    bag = {'Bag.txt': 'Tote\n'}
    st = ['F.write("Sling\\n")', 'F.read()', 'F.tell()', 'F.close()']
    r = [error_of('F = open("Bag.txt", "a")', s, bag) for s in st]
    ok(r == ['ok', 'io.UnsupportedOperation', 'ok', 'ok'], r)
    qs.append(('`F = open("Bag.txt", "a")` has run, and `Bag.txt` was there. Which statement stops the program with an '
               'error?', '', {}, [f'`{s}`' for s in st], 1,
               'Mode `a` only writes: `F.read()` gives `io.UnsupportedOperation: not readable`. `tell()` and `close()` '
               'work in every mode.', tag('E', '5.4', 'CBSE 2024')))
    lab = {'Label.txt': 'Fresh cotton kurtas for May\n'}
    screen_q('`Label.txt` holds one line: `Fresh cotton kurtas for May`. What is the output?',
             'f = open("Label.txt", "r")\ns1 = f.read(6)\ns2 = f.readline(7)\ns3 = f.read(5)\nprint(s1, s3, sep="|")\n'
             'f.close()\n', lab, ['`Fresh |kurta`', '`Fresh|cotton`', '`Fresh |cotton |kurta`', '`cotton |kurta`'], 0,
             '`read(6)` takes `Fresh ` (with its space); `readline(7)` takes the next seven characters, `cotton `, '
             'though they are not printed; `read(5)` goes on from there: `kurta`.', tag('M', '5.6',
                                                                                      'CBSE 2025 (supplementary)'))
    st = ['F.seek(0)', 'F.seek(0, 2)', 'F.seek(-2, 2)', 'F.seek(0, 1)']
    r = [error_of('F = open("Sizes.txt")', s, {'Sizes.txt': SIZES}) for s in st]
    ok(r == ['ok', 'ok', 'io.UnsupportedOperation', 'ok'], r)
    qs.append(('`F = open("Sizes.txt")` has run. Which statement is not allowed on this text file?', '', {},
               [f'`{s}`' for s in st], 2,
               'In a text file, counting back from the end is refused: `io.UnsupportedOperation`. From the end or from '
               'the pointer, only an offset of 0 is allowed.', tag('M', '5.7', 'CBSE 2024')))
    qs.append(('Which method gives the place of the file pointer, in bytes from the start of the file?', '', {},
               ['`seek()`', '`tell()`', '`read()`', '`flush()`'], 1,
               '`tell()` only tells; `seek()` moves the pointer; `read()` reads from it.',
               tag('E', '5.7', 'CBSE sample paper 2023–24')))
    modes = ['w', 'a', 'r+', 'a+']
    r = [error_of('', f'open("Gone.txt", "{m}").close()', {}) for m in modes]
    ok(r == ['ok', 'ok', 'FileNotFoundError', 'ok'], r)
    qs.append(('`Gone.txt` is not in the folder. Which mode can write to a file, yet stops with `FileNotFoundError` '
               'here?', '', {}, [f'`"{m}"`' for m in modes], 2,
               'Every mode with `r` needs the file. `w`, `a` and `a+` make a file that is not there.', tag('E', '5.4')))
    ok('\n' in "Data\new.txt" and "Data\\new.txt" == 'Data' + chr(92) + 'new.txt')
    r = [run_f(f'f = open({p})\nprint(f.read().strip())\n', {'Data/new.txt': 'Cap\n'}) for p in
         ['"Data\\new.txt"', '"Data\\\\new.txt"', '"Data/new.txt"']]
    ok(r[0].msg.startswith('OSError') and r[1].out == r[2].out == 'Cap', [x.msg for x in r])
    qs.append(('The file `new.txt` is in the folder `Data`, inside the working folder. Which string opens it?', '', {},
               ['`"Data\\new.txt"`', '`"Data\\\\new.txt"`', '`"Data/new.txt"`', 'both (b) and (c)'], 3,
               'In (a), `\\n` is a line end, not a backslash and an `n`, so Python looks for a name with a line end in '
               'it: `OSError`. A doubled backslash is one backslash, and Windows takes `/` too.', tag('M', '5.2')))
    src = 'with open("Stock.txt") as f:\n    first = f.readline()\nprint(f.read())\n'
    new_program(src)
    r = run_f(src, {'Stock.txt': STOCK})
    ok(r.msg.startswith('ValueError') and 'closed file' in r.msg, r.msg)
    qs.append(('What happens when this program is run on `Stock.txt`?', src, {},
               ['it prints the last two lines', 'it prints nothing', '`ValueError`: the file is closed',
                '`FileNotFoundError`'], 2,
               f'Line 3 is outside the `with` block, so the file was closed there: `{r.msg}`.', tag('M', '5.3')))
    src = 'f = open("Stock.txt", "a")\nprint(f.tell())\nf.close()\n'
    new_program(src)
    t = run(src, {'Stock.txt': STOCK}).out
    ok(t == '34' and len(STOCK) == 31)
    qs.append(('`Stock.txt` holds three lines of 31 characters in all, written on Windows. What does this program '
               'print?', src, {}, ['`0`', '`31`', '`34`', '`3`'], 2,
               'Mode `a` puts the pointer at the end, and `tell()` counts bytes: each of the three line ends is two '
               'bytes on Windows, so 31 + 3 = 34. On Linux or Colab it prints 31.', tag('M', '5.7')))
    screen_q('`Sizes.txt` holds four lines: `S`, `M`, `L` and `XL`, each with its line end. What is the output?',
             'with open("Sizes.txt") as f:\n    for line in f:\n        print(len(line), end=" ")\n',
             {'Sizes.txt': SIZES}, ['`1 1 1 2`', '`2 2 2 3`', '`2 2 2 2`', '`4`'], 1,
             'Each line keeps its `\\n`, which is one character when read: `"S\\n"` has length 2.', tag('E', '5.6'))
    screen_q('What is the output?',
             'f = open("Bags.txt", "w")\nf.writelines(("Tote\\n", "Sling\\n", "Clutch"))\nf.close()\n'
             'f = open("Bags.txt")\nlines = f.readlines()\nprint(len(lines), lines[-1])\nf.close()\n', {},
             ['`2 Clutch`', '`3 Clutch`', '`3 Clutch\\n`', '`1 ToteSlingClutch`'], 1,
             '`writelines()` takes a tuple as well as a list, and writes the strings as they are: three lines, the last '
             'with no line end, so `lines[-1]` is `"Clutch"`.', tag('M', '5.5'))
    screen_q('`Trio.txt` holds three lines, `Kurta`, `Jeans` and `Shirt`, with no line end after `Shirt`. What is the '
             'output?', 'f = open("Trio.txt")\nprint(f.read().count("\\n"))\nf.close()\n',
             {'Trio.txt': 'Kurta\nJeans\nShirt'}, ['`3`', '`2`', '`0`', '`1`'], 1,
             'Only the first two lines end with `\\n`. Counting the line ends counts the lines only when the last one '
             'has its line end too.', tag('M', '5.6'))
    qs.append(('A photo saved by a shopping app on a phone is stored as:', '', {},
               ['a text file', 'a binary file', 'a CSV file', 'a relative path'], 1,
               'A photo is bytes in a form only a program can show; it has no lines of characters.',
               tag('E', '5.1', 'CBSE 2024 (supplementary)')))
    ok(len(qs) == 12)
    md = intro('Multiple-choice questions', 'One mark each.', len(qs))
    for k, (text, src, files, options, right, why, t) in enumerate(qs, 1):
        new_question(text)
        md += f'**Q{k}.** {text} {t}\n\n' + (lined(src) + '\n' if src else '') + opts(options) + '\n\n'
        md += f'**Answer.** ({chr(97 + right)}) {options[right]}. *Why:* {why}\n\n'
    write('questions/01-mcq.md', md)
    return len(qs)


# ------------------------------------------------------------------ 02 fill in the blanks (6)
def fill():
    t = run('f = open("Stock.txt")\nf.readline()\nprint(f.tell())\n', {'Stock.txt': STOCK}).out
    ok(t == '12')
    r = run('with open("Sizes.txt") as f:\n    L = f.readlines()\nprint(type(L).__name__, len(L))\n',
            {'Sizes.txt': SIZES}).out
    ok(r == 'list 4')
    b = run('with open("Sizes.txt") as f:\n    for line in f:\n        print(line)\n', {'Sizes.txt': SIZES}).out
    ok(b == 'S\n\nM\n\nL\n\nXL')
    w = run_f('with open("W.txt", "w") as f:\n    f.write("x")\n    1 / 0\n', {})
    ok(w.msg.startswith('ZeroDivisionError') and w.files['W.txt'] == 'x')
    qs = [('`f.______()` gives the place of the file pointer, counted in bytes from the start of the file.', '`tell`',
           f'After one `readline()` of `Stock.txt`, it gives `{t}` on Windows.', 'E · 5.7'),
          ('To add lines at the end of a file and keep the lines already in it, the file is opened in mode ______.',
           '`"a"` (or `"a+"`, to read as well)', '`w` would empty the file first.', 'E · 5.4'),
          ('In `print(line, end="")`, the `end=""` stops `print()` from adding ______.',
           'a second line end', '`line` has its own `\\n`; without `end=""` there is a blank line after each line.',
           'E · 5.6'),
          ('`f.readlines()` gives a ______ of strings, one for each line left in the file.', 'list',
           f'For the four lines of `Sizes.txt` it gives a `{r.split()[0]}` of {r.split()[1]} strings.', 'E · 5.6'),
          ('A path that begins at the drive, such as `D:\\Shop\\Bills.txt`, is called a(n) ______ path.', 'absolute',
           'It names the same file from any working folder.', 'E · 5.2'),
          ('A file opened by a `with` statement is closed ______ at the end of the block, even when an error stops '
           'the block.', 'by itself (no `close()` is needed)',
           'A program that wrote `x` and then divided by 0 still left `x` in the file.', 'M · 5.3')]
    md = intro('Fill in the blanks', 'One mark each.', len(qs))
    for k, (q, a, why, t) in enumerate(qs, 1):
        new_question(new_text(q))
        md += f'**Q{k}.** {q} *({t})*\n\n**Answer.** {a}. *Why:* {why}\n\n'
    write('questions/02-fill-in.md', md)
    return len(qs)


# ------------------------------------------------------------------ 03 true or false (8)
def true_false():
    new_ = run_f('f = open("New.txt", "w")\nf.close()\n', {})
    ok(new_.files == {'New.txt': ''})
    twice = run('f = open("Stock.txt")\nprint(f.read(3), f.read(3))\n', {'Stock.txt': STOCK}).out
    ok(twice == 'Kur ta')
    left = run('f = open("Stock.txt")\nf.readline()\nprint(len(f.readlines()))\n', {'Stock.txt': STOCK}).out
    ok(left == '2')
    wr = error_of('f = open("Stock.txt")', 'f.write("Cap S 4\\n")', {'Stock.txt': STOCK})
    ok(wr == 'io.UnsupportedOperation')
    sk = run_f('f = open("Stock.txt", "r+")\nf.seek(0)\nf.close()\n', {'Stock.txt': STOCK})
    ok(sk.files['Stock.txt'] == STOCK)
    tl = run('f = open("Stock.txt")\nf.read()\nprint(f.tell())\n', {'Stock.txt': STOCK}).out
    ok(tl == '34')
    cl = run('with open("Stock.txt") as f:\n    pass\nprint(f.closed)\n', {'Stock.txt': STOCK}).out
    ok(cl == 'True')
    wd = run_f('f = open("Stock.txt")\nprint(f.readline().strip())\n', {'Stock.txt': STOCK}, cwd_sub='Other')
    ok(wd.msg.startswith('FileNotFoundError'))
    qs = [('`open("New.txt", "w")` makes the file when it is not there.', True,
           'It made an empty file of 0 bytes.', 'E · 5.4'),
          ('Two calls of `f.read(3)`, one after the other, give the same three characters.', False,
           f'The second goes on from the pointer: the two give `{twice.split()[0]}` and `{twice.split()[1]}`.',
           'E · 5.6'),
          ('`readlines()` straight after one `readline()` gives every line of the file.', False,
           f'It gives the lines that are left: {left} of the 3 lines of `Stock.txt`.', 'E · 5.6'),
          ('`f.write()` can be used on a file opened with `open("Stock.txt")`.', False,
           'The default mode is `r`, which only reads: `io.UnsupportedOperation: not writable`.', 'E · 5.5'),
          ('`f.seek(0)` empties the file.', False, '`seek()` only moves the pointer; the file was unchanged.',
           'E · 5.7'),
          ('On Windows, `tell()` at the end of `Stock.txt` gives more than the number of characters `read()` gives.',
           True, f'`tell()` gives {tl} bytes, `read()` 31 characters: each line end is two bytes on the disk.',
           'M · 5.7'),
          ('The `close()` call is not needed for a file opened by `with`.', True,
           f'After the block, `f.closed` is `{cl}`.', 'E · 5.3'),
          ('`open("Stock.txt")` looks for the file in the folder of the Python program, wherever it is run from.',
           False, 'It looks in the working folder. Run from another folder, the same program stopped with '
           '`FileNotFoundError`.', 'M · 5.2')]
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
    twenty = ''.join(f'Line {i}\n' for i in range(1, 21))
    e = run_f('f = open("Notes.txt", "w")\nf.close()\n', {'Notes.txt': twenty})
    ok(e.files['Notes.txt'] == '')
    n = run('f = open("Stock.txt")\nt = f.read()\nprint(len(t), f.tell())\n', {'Stock.txt': STOCK}).out
    ok(n == '31 34')
    wp = run('f = open("Stock.txt", "w+")\nprint(repr(f.read()))\nf.close()\n', {'Stock.txt': STOCK}).out
    ok(wp == "''")
    bl = run('f = open("Gap.txt")\nprint(repr(f.readline()), repr(f.readline()))\n', {'Gap.txt': 'Cap\n\nBelt\n'}).out
    ok(bl == "'Cap\\n' '\\n'")
    rel = run_f('f = open("Orders\\\\May.txt")\nprint(f.read().strip())\n', {'Orders/May.txt': 'Tee 2\n'})
    rel2 = run_f('f = open("Orders\\\\May.txt")\nprint(f.read().strip())\n', {'Orders/May.txt': 'Tee 2\n'},
                 cwd_sub='Orders')
    ok(rel.out == 'Tee 2' and rel2.msg.startswith('FileNotFoundError'))
    modes = run('for m in ["w", "a", "w+"]:\n    with open("M.txt", m) as f:\n        print(f.mode, end=" ")\n').out
    ok(modes == 'w a w+')
    qs = [('`open("Notes.txt", "w")` leaves a file of 20 lines empty.', 'Mode `w` writes from the start, and first '
           'removes what the file holds.', 'a', 'R is the reason: the program wrote nothing, and the file was left '
           'with 0 bytes.', 'E · 5.4'),
          ('On Windows, `len(f.read())` is 31 for `Stock.txt`, but `f.tell()` then gives 34.',
           'Each line end is two bytes on the disk, and one character, `\\n`, when Python reads it.', 'a',
           f'The program printed `{n}`: three line ends, one byte more each.', 'M · 5.7'),
          ('A file opened in `w+` can be read straight away, and it gives its old text.',
           '`w+` both reads and writes.', 'd', f'A is false: `w+` empties the file first, so `read()` gave `{wp}`. R is '
           'true.', 'M · 5.4'),
          ('`readline()` gives an empty string at the end of the file.', 'A blank line of the file is read as an empty '
           'string too.', 'c', f'R is false: a blank line is read as `"\\n"`. For `Cap`, a blank line and `Belt`, the '
           f'first two calls gave {bl.replace(" ", " and ")}. Only the end of the file gives `""`.', 'M · 5.6'),
          ('`open("Orders\\May.txt")` finds the file only when the working folder holds the folder `Orders`.',
           'A relative path is counted from the top folder of the drive.', 'c',
           'R is false: a relative path is counted from the working folder. Run from inside `Orders`, the same line '
           'stopped with `FileNotFoundError`.', 'M · 5.2'),
          ('Programs usually open files with `with`.', '`with` can open a file in any of the six modes.', 'b',
           'Both are true, but the reason for `with` is that it closes the file by itself, even after an error; the '
           'modes are the same with or without it.', 'E · 5.3')]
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
    st = {'Stock.txt': STOCK}
    ex1 = new_program('f = open("Stock.txt")\nprint(repr(f.read(5)))\nprint(repr(f.read()))\nf.close()\n')
    o1 = run(ex1, st).out
    ok(o1 == "'Kurta'\n' M 12\\nJeans L 5\\nShirt S 8\\n'")
    ex3 = new_program('f = open("Stock.txt", "a+")\nf.write("Cap S 20\\n")\nf.seek(0)\nprint(f.readline().strip())\n'
                      'f.close()\n')
    r3 = run(ex3, st)
    ok(r3.out == 'Kurta M 12' and r3.files['Stock.txt'] == STOCK + 'Cap S 20\n')
    ex4 = new_program('with open("Stock.txt") as f:\n    for line in f:\n        print(line.split()[0])\n')
    o4 = run(ex4, st).out
    ok(o4 == 'Kurta\nJeans\nShirt')
    ex5 = new_program('f = open("Stock.txt", "r+")\nf.write("Kurti")\nf.close()\n')
    r5 = run(ex5, st)
    ok(r5.files['Stock.txt'] == 'Kurti' + STOCK[5:])
    ex6 = new_program('for m in ["r", "w", "a"]:\n    f = open("Stock.txt", m)\n    print(m, f.tell())\n    f.close()\n')
    # each mode on a fresh copy of Stock.txt: w empties it, so the three are run apart
    o6 = '\n'.join(run(f'f = open("Stock.txt", "{m}")\nprint("{m}", f.tell())\nf.close()\n', st).out
                   for m in ['r', 'w', 'a'])
    ok(o6 == 'r 0\nw 0\na 34')
    ex8 = new_program('total = 1497\nwith open("Bill.txt", "w") as f:\n    n = f.write("Total " + str(total) + "\\n")\n'
                      'print(n)\n')
    r8 = run(ex8, {})
    ok(r8.out == '11' and r8.files['Bill.txt'] == 'Total 1497\n')
    qs = [('Differentiate between `read()` and `read(n)`, with an example on `Stock.txt`. [2]',
           '**`read()`** reads everything from the pointer to the end of the file and gives it as one string. '
           '**`read(n)`** reads at most `n` characters from the pointer. Both leave the pointer after what they read, '
           'so a `read()` after `read(5)` gives the rest.', lined(ex1) + '\n' + out_box(o1), 'E · 5.6'),
          ('Differentiate between an absolute path and a relative path, with one example of each. [2]',
           'An **absolute path** starts at the drive, such as `C:\\Store\\Stock.txt`: it names the same file from any '
           'folder. A **relative path** starts at the working folder, such as `Orders\\May.txt` (a folder down) or '
           '`..\\Stock.txt` (a folder up): it works only when the program is run from the right folder.', '', 'E · 5.2'),
          ('Differentiate between the modes `a` and `a+`. [2]',
           'Both keep the file, make it if it is not there, and write every string at the end. **`a`** only writes. '
           '**`a+`** can also read; to read from the start, move the pointer with `seek(0)`, since it starts at the '
           'end. Below, the new line went to the end, and the first line was read back.',
           lined(ex3) + '\n' + out_box(r3.out) + '\n' + file_box('Stock.txt', r3.files['Stock.txt'], 'after the run'),
           'M · 5.4'),
          ('What does `for line in f:` give on each turn? Why is it often better than `f.readlines()` for a large '
           'file? [2]',
           'On each turn it gives the next line as a string, with its `\\n`. It reads one line at a time, while '
           '`readlines()` holds every line of the file in memory at once, as a list; for a large file the loop needs '
           'far less memory. Use `readlines()` when the lines are needed together, such as the last line or a count.',
           lined(ex4) + '\n' + out_box(o4), 'E · 5.6'),
          ('Differentiate between the modes `r` and `r+`. [2]',
           'Both need the file (else `FileNotFoundError`), keep its data, and start at the start. **`r`** only reads. '
           '**`r+`** can also write: what it writes replaces the characters at the pointer, one for one. Below, '
           '`Kurti` was written over `Kurta`.',
           lined(ex5) + '\n' + file_box('Stock.txt', r5.files['Stock.txt'], 'after the run'), 'M · 5.4'),
          ('What is the file pointer? Where is it just after a file is opened in `r`, `w` and `a`? [2]',
           'The file pointer is the place in the file where the next read or write happens; `tell()` gives it, in bytes '
           'from the start. In `r` and `w` it is at the start (`w` has also emptied the file); in `a` it is at the end. '
           'Opening `Stock.txt` (34 bytes on Windows) in each mode in turn, on a fresh copy each time, printed:',
           out_box(o6), 'E · 5.7'),
          ('Give two differences between opening a file with `with` and opening it with `open()` and `close()`. [2]',
           '(1) `with` closes the file by itself at the end of its block; with `open()` alone the program must call '
           '`close()`, and may forget. (2) `with` closes the file even when an error stops the block, so the written '
           'data reaches the disk; a `close()` after the failing line is never reached. The file is used the same '
           'way in both.', '', 'E · 5.3'),
          ('What does `f.write()` give back? Write the lines that save the total 1497 as `Total 1497` on a line of '
           '`Bill.txt`, and print what `write()` gives. [2]',
           '`write()` gives the number of characters it wrote, the line end counted as one. A number is turned into a '
           'string with `str()` first.',
           lined(ex8) + '\n' + out_box(r8.out) + '\n' + file_box('Bill.txt', r8.files['Bill.txt'], 'after the run'),
           'E · 5.5')]
    md = intro('Short-answer questions', 'Two marks each.', len(qs))
    for k, (q, a, ex, t) in enumerate(qs, 1):
        new_question(q)
        md += f'**Q{k}.** {q} *({t})*\n\n**Answer.** {a}\n\n' + (ex + '\n' if ex else '')
    write('questions/05-short-answer.md', md)
    return len(qs)


# ------------------------------------------------------------------ 06 predict the output (12)
PREDICT = [  # (program, files before, the file to show after or '', why, the output it must give, tag)
    ('with open("Sizes.txt") as f:\n    lines = f.readlines()\nprint(len(lines))\n'
     'print(lines[-1].strip() + lines[0].strip())\n', {'Sizes.txt': SIZES}, '',
     '`readlines()` gives four strings; `strip()` takes the line ends off before they are joined.', '4\nXLS',
     ('E', '5.6')),
    ('lines = 0\nfull = 0\nwith open("Notes.txt") as f:\n    for line in f:\n        lines += 1\n'
     '        if line.strip():\n            full += 1\nprint(lines, full)\n', {'Notes.txt': 'Kurta\n\nJeans\n\nShirt\n'},
     '', 'A blank line is `"\\n"`: it is a line, but `strip()` makes it `""`, which is false.', '5 3', ('M', '5.6')),
    ('f = open("Stock.txt")\nprint(f.read(4))\nprint(f.readline(), end="")\nprint(f.readlines())\nf.close()\n',
     {'Stock.txt': STOCK}, '', '`read(4)` stops inside the first line; `readline()` gives the rest of that line; '
     '`readlines()` the two lines left, each with its `\\n`.', "Kurt\na M 12\n['Jeans L 5\\n', 'Shirt S 8\\n']",
     ('M', '5.6')),
    ('f = open("Log.txt", "a")\nf.write("Tue 5\\n")\nf.close()\nf = open("Log.txt")\nprint(f.read().split())\n'
     'f.close()\n', {'Log.txt': 'Mon 3\n'}, 'Log.txt', '`a` keeps `Mon 3` and writes after it; `split()` breaks the '
     'whole text at spaces and line ends.', "['Mon', '3', 'Tue', '5']", ('E', '5.5')),
    ('f = open("Cart.txt", "w+")\nf.write("Tee 2\\nCap 1\\n")\nprint(len(f.read()))\nf.seek(0)\n'
     'print(f.readline().split()[0])\nf.close()\n', {}, 'Cart.txt', 'After the write the pointer is at the end, so '
     '`read()` finds nothing; `seek(0)` goes back to the start.', '0\nTee', ('H', '5.7')),
    ('with open("Tag.txt") as f:\n    words = f.read().split()\nprint(len(words), words[-1], words[1][0])\n',
     {'Tag.txt': 'New kurtas in\nall sizes\n'}, '', '`split()` with no argument breaks at line ends too: five words.',
     '5 sizes k', ('E', '5.8')),
    ('f = open("Offer.txt")\ns = f.read()\nprint(s.count("e"), s.lower().count("f"))\nf.close()\n',
     {'Offer.txt': 'Free gifts on every order\n'}, '', '`count("e")` counts small `e`s only: two in `Free`, two in '
     '`every`, one in `order`. In small letters, `Free` and `gifts` have an `f` each.', '5 2', ('M', '5.6')),
    ('with open("Word.txt", "r+") as f:\n    f.write("Jo")\n    print(f.read())\n', {'Word.txt': 'Hello\nWorld\n'},
     'Word.txt', '`r+` starts at the start: `Jo` is written over `He`, and the read goes on from there.',
     'llo\nWorld', ('H', '5.4')),
    ('f = open("Stock.txt")\nline = f.readline()\nwhile line:\n    print(len(line.strip()), end=" ")\n'
     '    line = f.readline()\nf.close()\n', {'Stock.txt': STOCK}, '', 'The loop stops when `readline()` gives `""` '
     'at the end of the file; `strip()` takes off each `\\n` before counting.', '10 9 9', ('M', '5.6')),
    ('f = open("Stock.txt")\nprint(f.read(3))\nf.seek(0)\nprint(f.read(5))\nprint(f.tell())\nf.close()\n',
     {'Stock.txt': STOCK}, '', '`seek(0)` goes back to the start, so `read(5)` begins at `K` again; `tell()` then '
     'counts five bytes, with no line end before them.', 'Kur\nKurta\n5', ('E', '5.7', 'CBSE sample paper 2024–25')),
    ('def stock_total():\n    total = 0\n    with open("Stock.txt") as f:\n        for line in f:\n'
     '            total += int(line.split()[2])\n    return total\nprint(stock_total())\n', {'Stock.txt': STOCK},
     '', 'The third word of each line is the number in stock: 12 + 5 + 8.', '25', ('M', '5.8')),
    ('sizes = ["S", "M", "L"]\nwith open("Size.txt", "w") as f:\n    f.write("\\n".join(sizes))\n'
     'with open("Size.txt") as f:\n    print(f.readlines())\n', {}, 'Size.txt', '`join()` puts `\\n` only between the '
     'items, so the last line has no line end.', "['S\\n', 'M\\n', 'L']", ('H', '5.5')),
]


def predict():
    md = intro('Predict the output', 'One to three marks each. Write the output, and what is in the file where one is '
               'shown, before you open the answer.', len(PREDICT))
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
ERRORS = [  # (with errors, corrected, the corrections, difficulty)
    ('with open("Stock.txt") as f\n    for line in f:\n        print(line.strip)\n',
     'with open("Stock.txt") as f:\n    for line in f:\n        print(line.strip())\n',
     ['line 1: the colon at the end of the `with` line', 'line 3: `strip()` needs its brackets; without them, Python '
      'prints the method itself, not the line'], 'E'),
    ('f = open(Stock.txt, "r")\nprint(f.readline())\nf.Close()\n',
     'f = open("Stock.txt", "r")\nprint(f.readline())\nf.close()\n',
     ['line 1: the file name is a string, in quotes (without them, `Stock` is taken as a name)',
      'line 3: `close()` in small letters'], 'E'),
    ('with open("Stock.txt") as f:\n    for line in f:\n        count = 0\n        count = count + len(line.split)\n'
     'print(count)\n',
     'count = 0\nwith open("Stock.txt") as f:\n    for line in f:\n        count = count + len(line.split())\n'
     'print(count)\n',
     ['line 3: `count = 0` goes before the loop, or each turn starts the count again',
      'line 4: `split()` needs its brackets'], 'M'),
    ('def count_lines():\n    f = open("Stock.txt", "w")\n    n = len(f.readlines())\n    f.close()\ncount_lines()\n',
     'def count_lines():\n    f = open("Stock.txt", "r")\n    n = len(f.readlines())\n    f.close()\n    return n\n'
     'print(count_lines())\n',
     ['line 2: mode `"r"`: `"w"` cannot read, and it has already emptied the file',
      'the function must `return n`, and the call must print what it gives'], 'M'),
    ('f = open("Log.txt", "a")\nf.write("Sold", 3, "kurtas\\n")\nf.close\n',
     'f = open("Log.txt", "a")\nf.write("Sold " + str(3) + " kurtas\\n")\nf.close()\n',
     ['line 2: `write()` takes one string: join the parts, with `str()` for the number',
      'line 3: `close()` needs its brackets, or the file is not closed by that line'], 'M'),
    ('with open("Stock.txt") as f:\n    first = f.readline()\nf.seek(0)\nprint(f.read())\n',
     'with open("Stock.txt") as f:\n    first = f.readline()\n    f.seek(0)\n    print(f.read())\n',
     ['lines 3 and 4 go inside the `with` block (indented): after the block the file is closed'], 'M'),
]


def find_errors():
    md = intro('Find and correct the errors', 'Two marks each, ½ or 1 for each correction. Each program works on '
               '`Stock.txt`. Write the corrected code and underline each change.', len(ERRORS))
    md += file_box('Stock.txt', STOCK)
    for k, (bad, good, fixes, diff) in enumerate(ERRORS, 1):
        new_program(bad)
        new_program(good)
        b = run_f(bad, {'Stock.txt': STOCK})
        g = run_f(good, {'Stock.txt': STOCK})
        ok(g.msg == '', (good, g.msg))
        ok(b.msg != '' or b.out != g.out or b.files != g.files, bad)        # the faulty code goes wrong
        if b.msg:
            name = b.msg.split(':')[0]
            what = (f'Python stops with `{name}`' + (' before any line runs' if name == 'SyntaxError' else
                                                      f' on line {b.line}') + '.')
        else:
            what = 'It runs, but wrongly: ' + ('it prints\n\n' + out_box(b.out) if b.out != g.out else 'see the file.')
        if b.files.get('Stock.txt') != STOCK and b.files.get('Stock.txt') is not None:
            what += ' And `Stock.txt` is left ' + ('empty' if b.files['Stock.txt'] == '' else 'changed') + '.'
        md += (f'**Q{k}.** The code below has errors. Rewrite it correctly. *({diff} · 5.3–5.8)*\n\n' + lined(bad)
               + '\n')
        after = [n for n in g.files if n != 'Stock.txt' or g.files[n] != STOCK]
        md += fold(f'As written: {what}\n\nThe corrections: ' + '; '.join(fixes) + '.\n\n' + lined(good) + '\n'
                   + (out_box(g.out) if g.out else '')
                   + ''.join('\n' + file_box(n, g.files[n], 'after the run') for n in after))
    r0 = run_f(ERRORS[0][0], {'Stock.txt': STOCK})
    ok(r0.msg.startswith('SyntaxError'))
    r3 = run_f(ERRORS[3][0], {'Stock.txt': STOCK})
    ok(r3.msg.startswith('io.UnsupportedOperation') and r3.files['Stock.txt'] == '')
    ok(run(ERRORS[2][1], {'Stock.txt': STOCK}).out == '9')
    write('questions/07-find-the-errors.md', md)
    return len(ERRORS)


# ------------------------------------------------------------------ 08 write the function (12)
def _vowelish(w):
    return w.lower() == w.lower()[::-1]


WRITE = [  # (question, file name, its text, program, the expected output worked out here from the text, diff, based)
    ('Write a function `count_starts()` that counts and displays, separately, the lines of the text file '
     '`Comments.txt` that start with a capital letter and those that start with a small letter. Blank lines are not '
     'counted.', 'Comments.txt', 'Great fit\nsoft fabric\nFast delivery\n\nloved the colour\nWill buy again\n',
     'def count_starts():\n    capital = 0\n    small = 0\n    with open("Comments.txt") as f:\n        for line in f:\n'
     '            if line[0].isupper():\n                capital += 1\n            elif line[0].islower():\n'
     '                small += 1\n    print("Capital:", capital)\n    print("Small:", small)\n\ncount_starts()\n',
     lambda t: f'Capital: {sum(ln[:1].isupper() for ln in t.splitlines())}\n'
               f'Small: {sum(ln[:1].islower() for ln in t.splitlines())}', 'E', 'CBSE 2024'),
    ('Write a function `short_lines()` that displays the lines of the text file `Notes.txt` that have fewer than 4 '
     'words.', 'Notes.txt', 'Sale ends Sunday\nAll kurtas are thirty per cent off\nVisit us soon\nNew jeans in every '
     'size\n',
     'def short_lines():\n    with open("Notes.txt") as f:\n        for line in f:\n            if len(line.split()) < 4:\n'
     '                print(line, end="")\n\nshort_lines()\n',
     lambda t: '\n'.join(ln for ln in t.splitlines() if len(ln.split()) < 4), 'E', 'CBSE 2024 (supplementary)'),
    ('Write a function `lines_with_digit()` that displays the lines of the text file `Updates.txt` that have at least '
     'one digit in them.', 'Updates.txt', 'Stock checked on Monday\nOrder 45 shirts\nNew bags came in\nSale from 5 '
     'May\n',
     'def lines_with_digit():\n    with open("Updates.txt") as f:\n        for line in f:\n            for ch in line:\n'
     '                if ch.isdigit():\n                    print(line, end="")\n                    break\n\n'
     'lines_with_digit()\n',
     lambda t: '\n'.join(ln for ln in t.splitlines() if any(c.isdigit() for c in ln)), 'M', 'CBSE sample paper 2026–27'),
    ('Write a function `same_ends()` that displays the words of the text file `Tags.txt` that start and end with the '
     'same letter, small or capital. The words are shown on one line, separated by a space.', 'Tags.txt',
     'Trendy tshirts at Stores\nAnna loved the sandals\nKayak print kurta\n',
     'def same_ends():\n    with open("Tags.txt") as f:\n        for word in f.read().split():\n'
     '            w = word.lower()\n            if w[0] == w[-1]:\n                print(word, end=" ")\n\nsame_ends()\n',
     lambda t: ' '.join(w for w in t.split() if w[0].lower() == w[-1].lower()), 'M', 'CBSE 2025'),
    ('Write a function `count_in_on()` that counts and displays, separately, how many times the words `in` and `on` '
     '(in small letters) appear in the text file `Delivery.txt`.', 'Delivery.txt',
     'Your order is on the way\nIt comes in two days\nPay on delivery or online\nin stock in all sizes\n',
     'def count_in_on():\n    n_in = 0\n    n_on = 0\n    with open("Delivery.txt") as f:\n'
     '        for word in f.read().split():\n            if word == "in":\n                n_in += 1\n'
     '            elif word == "on":\n                n_on += 1\n    print("in:", n_in)\n    print("on:", n_on)\n\n'
     'count_in_on()\n',
     lambda t: f'in: {t.split().count("in")}\non: {t.split().count("on")}', 'E', 'CBSE sample paper 2025–26'),
    ('Write a function `most_words()` that displays the line of the text file `Range.txt` that has the most words. If '
     'two lines have the same number, show the first.', 'Range.txt',
     'Cotton kurtas\nSoft denim jeans for every day\nLinen shirts for summer\n',
     'def most_words():\n    best = ""\n    with open("Range.txt") as f:\n        for line in f:\n'
     '            if len(line.split()) > len(best.split()):\n                best = line\n    print(best, end="")\n\n'
     'most_words()\n',
     lambda t: max(t.splitlines(), key=lambda ln: len(ln.split())), 'H', 'CBSE 2025 (supplementary)'),
    ('Write a function `capital_words()` that displays the words of the text file `Poster.txt` that are written all '
     'in capital letters, such as `SALE`, one on each line.', 'Poster.txt',
     'BIG SALE this week\nKurtas in M and XL\nCall 98100 for HELP\n',
     'def capital_words():\n    with open("Poster.txt") as f:\n        for word in f.read().split():\n'
     '            if word.isupper():\n                print(word)\n\ncapital_words()\n',
     lambda t: '\n'.join(w for w in t.split() if w.isupper()), 'E', 'CBSE sample paper 2024–25'),
    ('Write a function `no_full_stop()` that counts and returns the number of lines of the text file `Reply.txt` that '
     'do not end with a full stop. Blank lines are not counted.', 'Reply.txt',
     'Thank you for shopping.\nYour bill is attached\n\nVisit again soon!\nWe value you.\n',
     'def no_full_stop():\n    count = 0\n    with open("Reply.txt") as f:\n        for line in f:\n'
     '            line = line.rstrip()\n            if line != "" and not line.endswith("."):\n'
     '                count += 1\n    return count\n\nprint(no_full_stop())\n',
     lambda t: str(sum(1 for ln in t.splitlines() if ln.strip() and not ln.rstrip().endswith('.'))), 'M',
     'CBSE 2025 (supplementary)'),
    ('Write a function `average_words()` that returns the average number of words in a line of the text file '
     '`Shelf.txt`, rounded to 2 decimal places.', 'Shelf.txt', 'Kurtas from 499\nJeans in all sizes\nCaps\n',
     'def average_words():\n    lines = 0\n    words = 0\n    with open("Shelf.txt") as f:\n        for line in f:\n'
     '            lines += 1\n            words += len(line.split())\n    return round(words / lines, 2)\n\n'
     'print(average_words())\n',
     lambda t: str(round(len(t.split()) / len(t.splitlines()), 2)), 'M', ''),
    ('Write and call a function `last_first()` that displays the lines of the text file `Stock.txt` from the last '
     'line to the first.', 'Stock.txt', STOCK,
     'def last_first():\n    with open("Stock.txt") as f:\n        lines = f.readlines()\n'
     '    for line in lines[::-1]:\n        print(line, end="")\n\nlast_first()\n',
     lambda t: '\n'.join(t.splitlines()[::-1]), 'M', ''),
    ('Write a function `copy_long()` that copies the lines of the text file `Notes.txt` that have more than 3 words '
     'into a new file `Long.txt`, and returns the number of lines copied.', 'Notes.txt',
     'Free delivery today\nAll shirts in cotton and linen\nNew\nBags and belts for the festive season\n',
     'def copy_long():\n    count = 0\n    with open("Notes.txt") as src:\n        with open("Long.txt", "w") as dst:\n'
     '            for line in src:\n                if len(line.split()) > 3:\n                    dst.write(line)\n'
     '                    count += 1\n    return count\n\nprint(copy_long())\n',
     lambda t: str(sum(len(ln.split()) > 3 for ln in t.splitlines())), 'H', ''),
    ('Write a function `same_both_ways()` that displays the words of more than one letter in the text file '
     '`Names.txt` that read the same from both ends, small or capital (such as `Noon`), one on each line.',
     'Names.txt', 'Anna and Bob bought kayaks\nNoon sale on Level 3\n',
     'def same_both_ways():\n    with open("Names.txt") as f:\n        for word in f.read().split():\n'
     '            w = word.lower()\n            if len(w) > 1 and w == w[::-1]:\n                print(word)\n\n'
     'same_both_ways()\n',
     lambda t: '\n'.join(w for w in t.split() if len(w) > 1 and _vowelish(w)), 'H', ''),
]
TESTS = ['`line[0].isupper()`, `line[0].islower()`', '`len(line.split()) < 4`', '`ch.isdigit()`, then `break`',
         '`w[0] == w[-1]`', '`word == "in"`, `word == "on"`', '`len(line.split()) > len(best.split())`',
         '`word.isupper()`', '`line != "" and not line.endswith(".")`', 'none: every line is counted',
         'none: `lines[::-1]`', '`len(line.split()) > 3`', '`len(w) > 1 and w == w[::-1]`']


def write_function():
    md = intro('Write the function', 'Three marks each, as in the papers. As the book says in 5.8, the marking '
               'schemes give about ½ mark to each step of the method and 1 mark to the test. Write your function, then open the answer: it '
               'is one correct answer, run on the file shown.', len(WRITE))
    ok(len(TESTS) == len(WRITE))
    for k, ((q, name, text, src, expect, diff, based), test) in enumerate(zip(WRITE, TESTS), 1):
        new_question(q)
        new_program(src)
        r = run(src, {name: text})
        want = expect(text)
        ok(r.out == want, (q, r.out, want))
        ok(r.out.strip() != '', q)
        md += f'**Q{k}.** {q} {tag(diff, "5.8", based)}\n\n' + file_box(name, text)
        extra = [n for n in r.files if n != name]
        body = (f'The test: {test}.\n\n' + lined(src) + '\n' + out_box(r.out)
                + ''.join('\n' + file_box(n, r.files[n], 'after the run') for n in extra))
        md += fold(body)
    # the copy question leaves its new file, and only the lines it counted
    r = run(WRITE[10][3], {WRITE[10][1]: WRITE[10][2]})
    ok(r.out == '2' and r.files['Long.txt'] == 'All shirts in cotton and linen\nBags and belts for the festive season\n')
    write('questions/08-write-the-function.md', md)
    return len(WRITE)


NAMES = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
         ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
         ('05-short-answer.md', 'Short-answer questions'), ('06-predict-the-output.md', 'Predict the output'),
         ('07-find-the-errors.md', 'Find and correct the errors'), ('08-write-the-function.md', 'Write the function')]


def index(counts):
    rows = [[f'[{t}]({f})', str(n)] for (f, t), n in zip(NAMES, counts)] + [['**All**', f'**{sum(counts)}**']]
    md = ('# Chapter 5: Files and text files: questions\n\n*Chapter 5 · Questions (online). '
          f'{sum(counts)} questions with answers, by type: "More are online, sorted by type", as the book says before '
          'its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], rows, 'lc') +
          '\nThe CBSE papers ask text files mostly as the 3-mark function that reads a file and counts or displays '
          'characters, words or lines: twenty of the thirty-three paper parts on text files from 2023–24 to 2026–27. '
          'So *Write the function* has the most questions, each in a paper\'s shape with a new file and a new test. '
          'The one-mark parts ask what a read call gives, which mode to use, and `seek()` and `tell()`. In the pages '
          'of programs, the answer is folded: write yours first, then open it. Every file a question uses is shown '
          'above it; the section pages have more practice, and the [data-files page](../data-files.md) has the '
          'chapter\'s own files.\n')
    write('questions/index.md', md)


if __name__ == '__main__':
    ok(len(PRINTED_Q_CODE) == 12, PRINTED_Q_CODE)   # 12 from v4 (29 Dec 2026): the Quick check on f.readline(20)
    ok('f.seek(0, 2)' in PRINTED_Q_CODE and 'f.write("Size M\\n")' in PRINTED_Q_CODE, PRINTED_Q_CODE)
    counts = [mcq(), fill(), true_false(), assertion_reason(), short(), predict(), find_errors(), write_function()]
    ok(counts == [12, 6, 8, 6, 8, 12, 6, 12] and sum(counts) == 70, counts)
    index(counts)
    pages = ''.join((K.D / 'questions' / f).read_text(encoding='utf-8') for f, _ in NAMES)
    based = re.findall(r'Based on: (.*?)\)\*', pages)
    print(sorted(based))
    ok(len(based) == 14, based)
    print(sum(counts), 'questions;', len(based), 'based on papers;', checks[0], 'checks passed')
