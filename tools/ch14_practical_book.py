r"""The practical book on the website, Class XII (PB-7; 1 Jan 2027, Anurag's daughter, on Anurag's approval: "approved
by anurag, make the website pages"). Plan: 01-chapters/ch14-practical-file/practical-book-plan-v1.md in the book folder.

Copied from the Class XI site's tools/ch21_practical_book.py (never changed there) and changed for Class XII, as the
approved picture download-page-xii-sample-v1.png:

Writes, in book/practical/014-practical-file/:
- practical-book.md, the page QR code 1405 opens ("Your practical file: download and print"): ask your teacher (and
  the two typed ways: the file template, the workbook); 1 choose your paper (A4 / long paper / Letter, each card a
  link to its downloads); 2 download, for each size: the complete file, the front pages, each part alone, one entry
  at a time, the three extra sheets (Letter: the complete file and the extra sheets); 3 how to fill it in: the three
  parts, and the three filled-in examples; 4 print, fill in, keep;
- practical-book-size-guide.md: the size guide, as Class XI's.
Copies the PDFs from 01-chapters/ch14-practical-file/practical-book/files-v1/ (made by
ch14-practical-file/tools/practical-book/practical_book_xii_v1.py) into book/assets/practical/practical-book/<size>/,
and adds the page's styles to book/assets/stylesheets/extra.css (between two marker comments, replaced on every run).
Every page count and file size printed on the page is read from the PDFs and asserted.

Run: py -3.10 -X utf8 tools/ch14_practical_book.py
"""
import html
import json
import pathlib
import re
import shutil
import subprocess

import pymupdf

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOK = ROOT / 'book'
PROJ = ROOT.parents[1]
SRC = PROJ / '01-chapters' / 'ch14-practical-file' / 'practical-book' / 'files-v1'
CH = BOOK / 'practical' / '014-practical-file'
ASSETS = BOOK / 'assets' / 'practical' / 'practical-book'
CSS = BOOK / 'assets' / 'stylesheets' / 'extra.css'
JS = BOOK / 'assets' / 'javascripts' / 'workbook.js'
REL = '../../assets/practical/practical-book'          # from the two pages to the PDFs
IN = 25.4

progs = json.loads(subprocess.run(['node', '-e', "console.log(JSON.stringify(require(process.argv[1]).PROGRAMS))",
                                   str(JS)], capture_output=True, text=True, check=True).stdout)
PY = [p for p in progs if p['group'] == 'table']
SQL = [p for p in progs if p['group'] == 'sql']
CONN = [p for p in progs if p['group'] == 'conn']
assert (len(PY), len(SQL), len(CONN)) == (15, 5, 4)
ONLINE = {'S2': (1, 'the school canteen', 1), 'S3': (2, 'the electricity bills', 1), 'S4': (6, 'the trains', 2),
          'S5': (7, 'the concerts', 2)}
for p in SQL:                                           # as in the practical book (P-3)
    if p['num'] in ONLINE:
        k, name, t = ONLINE[p['num']]
        p['short'] = f'{"One table" if t == 1 else "Two tables"}: {name} (online Set {k})'
FRONT, PAGES = 6, {'py': 3, 'sql': 4, 'conn': 3}
ENTRIES = [('py', p) for p in PY] + [('sql', p) for p in SQL] + [('conn', p) for p in CONN]
PAGE_OF, n = {}, FRONT + 1
for kind, p in ENTRIES:
    PAGE_OF[str(p['num'])] = n
    n += PAGES[kind]
TOTAL = n - 1
assert TOTAL == 83
SIZES = [('a4', 'A4'), ('long', 'Long paper'), ('letter', 'Letter')]
PARTS = [('py', 'part-1-python', 'Part 1 · Python programs', 15), ('sql', 'part-2-sql', 'Part 2 · SQL sets', 5),
         ('conn', 'part-3-python-mysql', 'Part 3 · Python–MySQL programs', 4)]
EXTRAS = [('extra-program', 'A blank program'), ('extra-sql-set', 'A blank SQL set'),
          ('extra-python-mysql', 'A blank Python–MySQL program')]
FILLED = [('filled-program-14', 'A filled-in program', 'Program 14, the store’s product dictionary, as Chapter 14 '
           'shows it', 'py', '14'),
          ('filled-sql-set-1', 'A filled-in SQL set', 'S1, the student table, with MySQL’s real output', 'sql', 'S1'),
          ('filled-python-mysql-1', 'A filled-in Python–MySQL program', 'C1, display and search, with the table '
           'before and after', 'conn', 'C1')]


def file_name(kind, p, size):
    num = str(p['num']).lstrip('SC')
    tail = {'py': f'program-{int(num):02d}', 'sql': f'sql-set-{num}', 'conn': f'python-mysql-{num}'}[kind]
    return f'practical-file-{size}-{tail}.pdf'


def info(folder, name):
    f = SRC / folder / name
    assert f.exists(), f
    d = pymupdf.open(f); n = d.page_count; d.close()
    kb = f.stat().st_size / 1024
    return n, (f'{kb / 1024:.1f} MB' if kb >= 1024 else f'{kb:.0f} KB')


def link(folder, name):
    return f'{REL}/{folder}/{name}'


# ---------------------------------------------------------------- the download page
def downloads(size, label):
    out = [f'### {label} {{#{size}}}', '']
    if size == 'long':
        out += ['*One file for both long sheets, Legal (21.6 × 35.6 cm) and FS (about 21.6 × 33 to 34.3 cm): '
                'everything on it ends 33 cm from the top, so it prints whole on either.*', '']
    if size == 'letter':
        out += ['*For students in the USA or Canada. Letter has the complete file and the extra sheets only.*', '']
    rows = [('The complete file', f'practical-file-{size}-complete.pdf', TOTAL,
             'the cover, the certificate, how to use, the three parts explained, the index and all 24 entries: print '
             'it once, at the start of the year')]
    if size != 'letter':
        rows.append(('Front pages only', f'practical-file-{size}-front-pages.pdf', FRONT,
                     'the cover, the certificate, how to use, the three parts and the index, if you print one entry '
                     'at a time'))
        for kind, tail, title, count in PARTS:
            first = PAGE_OF[str({'py': PY, 'sql': SQL, 'conn': CONN}[kind][0]['num'])]
            pages = count * PAGES[kind]
            rows.append((title, f'practical-file-{size}-{tail}.pdf', pages,
                         f'its {count} entries, pages {first} to {first + pages - 1} of the file, if your school '
                         f'collects the file part by part'))
    for tail, title in EXTRAS:
        k = {'extra-program': 'py', 'extra-sql-set': 'sql', 'extra-python-mysql': 'conn'}[tail]
        rows.append((f'Extra sheets: {title[0].lower() + title[1:]}', f'practical-file-{size}-{tail}.pdf', PAGES[k] + 1,
                     'with an extra index page, for another entry your teacher sets, or a spoilt page; print as many '
                     'as you need'))
    out += ['| Download | What it holds | Pages |', '|---|---|---|']
    for title, name, want, what in rows:
        n, sz = info(size, name)
        assert n == want, (name, n, want)
        out.append(f'| [**{title}**]({link(size, name)}) | {what} | {n} ({sz}) |')
    out.append('')
    if size != 'letter':
        out += ['**One entry at a time.** Each file has the entry\'s pages with the same page numbers as in the '
                'complete file, so it goes into its place in your file.', '',
                '| No. | Entry | Pages in the file | Download |', '|---|---|---|---|']
        for kind, p in ENTRIES:
            name = file_name(kind, p, size)
            n, sz = info(size, name)
            assert n == PAGES[kind], name
            first = PAGE_OF[str(p['num'])]
            out.append(f'| {p["num"]} | {p["short"]} | {first} to {first + n - 1} | [PDF]({link(size, name)}) |')
        out.append('')
    return out


def download_page():
    t = ['# Your practical file: download and print', '',
         '*Chapter 14 · The report file of the Class XII syllabus, ready to print and fill in by hand: 15 Python '
         'programs, 5 SQL sets and 4 Python–MySQL programs, the list of Table 14.2. You write each entry by hand, your '
         'teacher signs it, and at the end of the year it is your report file (7 of the 30 marks of the practical '
         'exam).*', '',
         '!!! note "Ask your teacher first"',
         '    Ask whether your school wants this file, its own file or a notebook, and whether the file must be '
         'handwritten or printed. To **type** your file instead, use the [file template](file-template.md) (Word) '
         'or the [practical workbook](workbook/index.md), whose **Print my file** makes a printed file from what you '
         'type.', '',
         '## 1. Choose your paper', '',
         '<div class="pb-cards" markdown="0">',
         '<a class="pb-card pb-main" href="#a4"><b>A4</b><span class="pb-tag">most students</span><br>'
         '<span class="pb-dim">21 × 29.7 cm</span><br>The usual paper in India. Choose this if you are not sure.</a>',
         '<a class="pb-card" href="#long"><b>Long paper</b><br><span class="pb-dim">Legal or FS, about 21.6 × 33 to '
         '35.6 cm</span><br>If your school\'s practical file uses long sheets.</a>',
         '<a class="pb-card" href="#letter"><b>Letter</b><br><span class="pb-dim">21.6 × 27.9 cm</span><br>'
         'For students in the USA or Canada: the complete file and the extra sheets.</a>',
         '</div>', '',
         '**Not sure which paper you have?** [See the size guide →](practical-book-size-guide.md)', '',
         '## 2. Download', '',
         f'Every size has the same {TOTAL} pages, so each entry starts on the same page and the index is the same.', '']
    for size, label in SIZES:
        t += downloads(size, label)
    parts = [
        ('Part 1 · Python programs', '15 entries, 3 pages each', 'A Python program, as you have written since Class '
         'XI. Write it in IDLE and run it; copy the program into E and the real runs into F.',
         'Example: Program 4 searches a binary file for a roll number.'),
        ('Part 2 · SQL sets', '5 entries, 4 pages each', 'One or two MySQL tables and a set of queries on them. Make '
         'the table in MySQL (C and D), then run each query; copy the query into E and the table MySQL shows into F.',
         'Example: S1, the student table: ALTER, UPDATE, ORDER BY, DELETE, GROUP BY.'),
        ('Part 3 · Python–MySQL programs', '4 entries, 3 pages each', 'A Python program that connects to MySQL and '
         'works on a table. Copy the table before the run into C and after the run into F; write '
         '<code>your_password</code> in <code>connect()</code>, never your real password.',
         'Example: C1 shows every row of a table and searches one by its key.'),
    ]
    t += ['## 3. How to fill it in', '',
          'The syllabus asks for three kinds of practical work, so the file has three parts. Every entry has the parts '
          'A to H of Table 14.3 of the book, and part A of each entry says where the book works it ("Worked in the '
          'book").', '',
          '<div class="pb-parts" markdown="0">',
          *[f'<div class="pb-part"><b>{a}</b><br><span class="pb-dim">{b}</span><br>{c}<br>'
            f'<span class="pb-ex">{d}</span></div>' for a, b, c, d in parts],
          '</div>', '',
          '**See a filled-in entry.** One entry of each kind, filled in as a student keeps it, on the same pages as in '
          'the file (A4). The student\'s writing is in blue.', '',
          '| Download | What it shows | Pages |', '|---|---|---|']
    for name, title, what, kind, num in FILLED:
        f = f'practical-file-{name}.pdf'
        n, sz = info('filled', f)
        assert n == PAGES[kind], f
        first = PAGE_OF[num]
        t.append(f'| [**{title}**]({link("filled", f)}) | {what}; pages {first} to {first + n - 1} | {n} ({sz}) |')
    t += ['',
          '## 4. Print, fill in, keep', '',
          '1. **Print on one side of the paper only, black and white, at actual size (100%)**, not "fit to page". Any '
          'photocopy shop can print it from the PDF: show them this page or send them the file.',
          '2. **Write each entry by hand**: the problem is printed for you in part A; you write the rest.',
          '3. **Get each entry signed** by your teacher, in part H and in the index.',
          '4. **Keep the pages in a two-hole file** during the year: the wide margin on the left is for the holes. '
          'Before the exam, have it spiral bound if your school allows, and take it to the exam.', '',
          '## Also for the practical file', '',
          '- [The practical workbook](workbook/index.md): every entry of Table 14.2 with its aim, test inputs and a '
          'hint; **Print my file** makes a printed file from what you type.',
          '- [The file template](file-template.md): blank entries as a Word file, to fill in on the computer.',
          '- Section 14.2 of the book shows one entry in full (Program 14); Table 14.3 says what each part holds and '
          'why your teacher looks for it.', '']
    return '\n'.join(t)


# ---------------------------------------------------------------- the size guide (as Class XI)
SHEETS = [
    ('A4', 210, (297, 297), 'The usual paper in India: photocopy shops, home printers, school notices.', 'A4'),
    ('FS (foolscap)', 8.5 * IN, (13 * IN, 13.5 * IN), 'Long sheets sold in India for practical files; the exact '
     'length differs a little from shop to shop.', 'Long paper'),
    ('Legal', 8.5 * IN, (14 * IN, 14 * IN), 'Long sheets; some shops call them "legal" or "long".', 'Long paper'),
    ('Letter', 8.5 * IN, (11 * IN, 11 * IN), 'The usual paper in the USA and Canada; rare in India.', 'Letter'),
]


def cm(mm):
    return f'{mm / 10:.1f}'.rstrip('0').rstrip('.')


def inch(mm):
    return f'{mm / IN:.2f}'.rstrip('0').rstrip('.')


def size_text(w, h):
    hc = cm(h[0]) if h[0] == h[1] else f'{cm(h[0])} to {cm(h[1])}'
    hi = inch(h[0]) if h[0] == h[1] else f'{inch(h[0])} to {inch(h[1])}'
    return f'{cm(w)} × {hc} cm', f'{inch(w)} × {hi} in'


assert size_text(210, (297, 297)) == ('21 × 29.7 cm', '8.27 × 11.69 in')
assert size_text(8.5 * IN, (14 * IN, 14 * IN)) == ('21.6 × 35.6 cm', '8.5 × 14 in')
assert size_text(8.5 * IN, (13 * IN, 13.5 * IN)) == ('21.6 × 33 to 34.3 cm', '8.5 × 13 to 13.5 in')


def svg_sheets():
    k = 0.72
    colours = {'A4': '#C55A11', 'FS (foolscap)': '#2E75B6', 'Legal': '#548235', 'Letter': '#7F7F7F'}
    order = ['A4', 'Letter', 'FS (foolscap)', 'Legal']
    by = {s[0]: s for s in SHEETS}
    gap, top = 44, 34
    W = 20 + sum(by[n][1] * k for n in order) + gap * 3 + 20
    H = top + 14 * IN * k + 62
    parts, x = [], 20
    for name in order:
        _, w, h, _, _ = by[name]
        c = colours[name]; ww = w * k
        parts.append(f'<text x="{x + ww / 2:.1f}" y="{top - 10}" font-size="16" font-weight="bold" fill="{c}" '
                     f'text-anchor="middle">{html.escape(name)}</text>')
        parts.append(f'<rect x="{x:.1f}" y="{top}" width="{ww:.1f}" height="{h[0] * k:.1f}" fill="#FAFAFA" '
                     f'stroke="{c}" stroke-width="2.5"/>')
        if h[1] != h[0]:
            parts.append(f'<rect x="{x:.1f}" y="{top + h[0] * k:.1f}" width="{ww:.1f}" '
                         f'height="{(h[1] - h[0]) * k:.1f}" fill="none" stroke="{c}" stroke-width="2" '
                         f'stroke-dasharray="5 4"/>')
        a, b = size_text(w, h)
        a = a.replace(' cm', '').replace(' to ', '–'); b = b.replace(' in', '').replace(' to ', '–')
        yb = top + h[1] * k
        parts.append(f'<text x="{x + ww / 2:.1f}" y="{yb + 20:.1f}" font-size="14" fill="#333" '
                     f'text-anchor="middle">{a} cm</text>')
        parts.append(f'<text x="{x + ww / 2:.1f}" y="{yb + 38:.1f}" font-size="13" fill="#666" '
                     f'text-anchor="middle">{b} in</text>')
        x += ww + gap
    return (f'<svg width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}" role="img" '
            f'aria-label="The four paper sizes drawn side by side at the same scale" '
            f'xmlns="http://www.w3.org/2000/svg" font-family="Calibri,Segoe UI,Arial">' + ''.join(parts) + '</svg>')


def size_guide():
    rows = []
    for name, w, h, where, file in SHEETS:
        a, b = size_text(w, h)
        rows.append(f'| **{name}** | {a}<br>{b} | {where} | **{file}** |')
    t = ['# Which paper? A size guide', '',
         '*Chapter 14 · For the [practical file](practical-book.md). Like the size chart of a shirt: find your paper '
         'here, then choose that file.*', '',
         '!!! tip "Quick answer"',
         '    If you are not sure, choose **A4**. It is the usual paper in India, and every photocopy shop has it. '
         'Choose another size only if your school\'s file or your printer uses it.', '',
         '## The sizes', '',
         '| Paper | Width × height | Where you find it | Choose the file |', '|---|---|---|---|', *rows, '',
         '## The sheets drawn to scale', '',
         'The four sheets side by side, all drawn at the same scale. A4 is a little narrower than the others; the '
         'long sheets are much longer. FS ends at the solid line or at the dashed one, because its length differs '
         'from shop to shop.', '',
         '<div class="pb-svg" markdown="0">' + svg_sheets() + '</div>', '',
         '## Not sure? Measure your paper with a ruler', '',
         '1. **Measure the short side.** About **21 cm**: it is A4. About **21.6 cm** (a little wider): go to step 2.',
         '2. **Measure the long side.** About **28 cm**: Letter. **33 to 35.6 cm**: long paper (FS or Legal).', '',
         '## Why one file for both FS and Legal?', '',
         'The **Long paper** file is made for the longest sheet, Legal, but everything on it, the page number too, '
         'ends 33 cm from the top. So it prints whole on FS sheets as well, whichever length your shop has, and on '
         'Legal sheets it leaves a little space at the bottom.', '',
         '## Printing tips', '',
         '- In the print window, set the paper to the size you chose, and **the scale to "Actual size" or 100%**, '
         'not "Fit to page"; otherwise the lines shrink.',
         '- Print on one side of each sheet, so the holes for the file never cut through writing on the back.', '',
         '[← Back to the downloads](practical-book.md)', '']
    return '\n'.join(t)


STYLE = '''/* practical book: start (made by tools/ch14_practical_book.py) */
.pb-cards { display: flex; gap: .8rem; flex-wrap: wrap; margin: .6rem 0 1rem; }
.md-typeset a.pb-card { flex: 1 1 11rem; box-sizing: border-box; border: 2px solid #ddd; border-radius: .5rem;
  padding: .6rem .8rem; color: inherit; line-height: 1.5; }
.md-typeset a.pb-card:hover { border-color: #C55A11; }
.md-typeset a.pb-card.pb-main { border-color: #C55A11; background: #FDF3EC; }
.pb-card b { font-size: 1.05em; }
.pb-tag { display: inline-block; background: #C55A11; color: #fff; border-radius: .6rem; padding: 0 .5rem;
  font-size: .75em; margin-left: .4rem; vertical-align: .1em; }
.pb-dim { opacity: .75; font-size: .9em; }
.pb-parts { display: flex; gap: .8rem; flex-wrap: wrap; margin: .6rem 0 1rem; }
.pb-part { flex: 1 1 12rem; border: 1px solid #e3e3e3; border-top: 4px solid #C55A11; border-radius: .5rem;
  padding: .6rem .8rem; line-height: 1.5; }
.pb-ex { font-style: italic; opacity: .8; font-size: .92em; }
.pb-svg { background: #fff; border-radius: .4rem; padding: .4rem; overflow-x: auto; }
[data-md-color-scheme="slate"] .md-typeset a.pb-card { border-color: #555; }
[data-md-color-scheme="slate"] .md-typeset a.pb-card.pb-main { border-color: #e07b39; background: #3a2418; }
[data-md-color-scheme="slate"] .pb-part { border-color: #555; border-top-color: #e07b39; }
/* practical book: end */
'''


def main():
    # PDFs
    n_copied = 0
    for folder in ('a4', 'long', 'letter', 'filled'):      # files replaced in place: OneDrive may hold a folder
        (ASSETS / folder).mkdir(parents=True, exist_ok=True)
        keep = {f.name for f in (SRC / folder).glob('*.pdf')}
        for old in (ASSETS / folder).glob('*'):
            if old.name not in keep:
                old.unlink()
        for f in sorted((SRC / folder).glob('*.pdf')):
            shutil.copyfile(f, ASSETS / folder / f.name); n_copied += 1
    assert n_copied == 32 + 32 + 4 + 3, n_copied
    # pages
    page = download_page()
    guide = size_guide()
    written = (('practical-book.md', page), ('practical-book-size-guide.md', guide))
    for name, text in written:
        assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), name
        assert '@' not in text, name
        (CH / name).write_text(text, encoding='utf-8')
    n_links = 0
    for name, text in written:                 # every link resolves: checked after both pages are written
        for ln in re.findall(r'\]\(([^)#]+)\)', text):
            assert (CH / ln).resolve().exists(), (name, ln)
            n_links += 1
    for size, _ in SIZES:
        assert f'{{#{size}}}' in page and f'href="#{size}"' in page
    # styles
    css = CSS.read_text(encoding='utf-8')
    css = re.sub(r'/\* practical book: start.*?/\* practical book: end \*/\n', '', css, flags=re.S)
    CSS.write_text(css.rstrip('\n') + '\n' + STYLE, encoding='utf-8')
    print(f'2 pages; {n_copied} PDFs copied; {n_links} links, each resolves; styles in extra.css')


if __name__ == '__main__':
    main()
