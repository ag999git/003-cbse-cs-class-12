"""Chapter 6 Binary files and CSV files: the data-files page (30 Dec 2026; online plan v1, O6-11 approved). Every data
file of the printed chapter and of its questions, read from the chapter's own file boxes (never typed here), and every
file of the online practice sets (from the page generators), saved to book/assets/data/ch06/ to download one by one or
all together in one zip, with the program that reads it. A pickled file (.dat) is written by one pickle.dump() for each
record of its box; a CSV file is saved with one-byte line ends (as on Linux): csv.reader() reads it the same anywhere.
Run:  py -3.12 -X utf8 tools/ch06_data.py   (from the repository folder)."""
import ast
import pickle
import re
import zipfile

import ch06_common as K
from ch06_common import DATA, checks, ok, run, table, write
import ch06_pages_a as PA
import ch06_pages_b as PB

ZIP = 'ch06-data-files.zip'

ONLINE = [  # (name, contents: a list of records or the text, the online page and its practice set)
    ('Goods.dat', PA.ITEMS, 'more-6-3-create-add-show.md', 'Online for 6.3, Practice'),
    ('Books.dat', PA.BOOKS, 'more-6-4-search.md', 'Online for 6.4, Practice'),
    ('Tours.dat', PA.TRIPS, 'more-6-4-search.md', 'Online for 6.4 and 6.5, Practice'),
    ('Marks.dat', PA.MARKS_DAT, 'more-6-5-update.md', 'Online for 6.5, Practice'),
    ('Staff.csv', PB.STAFF_CSV, 'more-6-6-csv-and-writer.md', 'Online for 6.6, Practice'),
    ('Day.csv', PB.DAY, 'more-6-7-csv-reader.md', 'Online for 6.7'),
    ('Marks.csv', PB.MARKS, 'more-6-7-csv-reader.md', 'Online for 6.7, Practice'),
    ('Rentals.csv', PB.RENT, 'more-6-7-csv-reader.md', 'Online for 6.7, Practice'),
]


def where(label, name):
    """Where in the book a program is: its section, or its question (the block with that label that reads name)."""
    m = None
    for b in re.finditer(r'```python \{([^}]*)label=' + re.escape(label) + r'\}', K.MD):
        dm = re.search(r'\bdata=([\w.,\-]+)', b.group(1))
        if dm and name in dm.group(1).split(','):
            m = b
            break
    ok(m, (label, name))
    q = re.search(r'Q(\d+)', label)
    if q:
        return f'Q{q.group(1)}'
    secs = re.findall(r'^## (6\.\d)', K.MD[:m.start()], re.M)
    return f'section {secs[-1]}, the program *{label}*' if secs else ''


def save(name, body):
    """A .dat from its records (one dump() each); a text file with one-byte line ends. Checked by reading it back."""
    p = DATA / name
    if isinstance(body, list):
        with open(p, 'wb') as fh:
            for rec in body:
                pickle.dump(rec, fh)
        ok(K.loads(p.read_bytes()) == body, name)
        return len(body)
    with open(p, 'w', encoding='ascii', newline='\n') as fh:
        fh.write(body)
    ok(p.read_bytes() == body.encode('ascii'), name)
    return body.count('\n')


def main():
    book, rows = {}, []
    for name, text, nl, user in K.file_blocks():
        if name.lower().endswith('.dat'):
            body = [ast.literal_eval(ln) for ln in text.split('\n') if ln.strip()]
        else:
            body = text + ('\n' if nl else '')
        if name in book:
            ok(book[name] == body, ('one name, two different files', name))
            continue
        book[name] = body
        rows.append((name, user))
    ok(len(book) == 21, len(book))
    names = [n.lower() for n in book] + [n.lower() for n, *_ in ONLINE]
    ok(len(names) == len(set(names)), 'two files whose names differ only in capitals')
    DATA.mkdir(parents=True, exist_ok=True)
    for old in DATA.glob('*'):
        old.unlink()
    sizes = {n: save(n, b) for n, b in book.items()}
    sizes.update({n: save(n, b) for n, b, _, _ in ONLINE})
    every = list(book) + [n for n, *_ in ONLINE]
    with zipfile.ZipFile(DATA / ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
        for name in every:
            z.write(DATA / name, name)
    with zipfile.ZipFile(DATA / ZIP) as z:
        ok(sorted(z.namelist()) == sorted(every), z.namelist())
    # two programs of the book run on the downloaded files give the book's output
    ok(run(K.block('Search with a test'), {'Customers.dat': book['Customers.dat']}).out ==
       'Asha 250\nMeera 120\nNo customer above 500')
    ok(run(K.block('Count and total'), {'Sales.csv': book['Sales.csv']}).out == '3 orders, total 5294')

    rel = '../../assets/data/ch06/'
    md = ('# The data files of Chapter 6\n\n*Chapter 6 · the whole chapter. Every file of the chapter, of its '
          'questions and of the online practice sets, to download, with the program that reads it.*\n\n'
          'Every program of this chapter reads a file: `Customers.dat`, `Sales.csv` and the rest. To run a program, '
          'the file must be in the **same folder** as the program (Chapter 5, section 5.2).\n\n'
          '- **A CSV file** you can type yourself in a text editor, as in the practical examination.\n'
          '- **A binary file** cannot be typed: it is made by `pickle.dump()`. Download it here, or make it with the '
          'program of the book that creates it (section 6.3).\n\n'
          f'**All the files at once:** [{ZIP}]({rel}{ZIP}) ({len(every)} files). Unzip it into the folder where you '
          'save the programs.\n\n'
          '**One file:** right-click its link and choose "Save link as", keeping the name.\n\n'
          '## The files of the book\n\n')
    def kind(n):
        return 'records' if n.lower().endswith('.dat') else 'lines'
    md += table(['File', 'Holds', 'First used in the book'],
                [[f'[`{n}`]({rel}{n})', f'{sizes[n]} {kind(n)}' if sizes[n] != 1 else f'1 {kind(n)[:-1]}', where(u, n) if u else '—'] for n, u in rows], 'lcl')
    md += '## The files of the online practice\n\n'
    md += table(['File', 'Holds', 'Used on'],
                [[f'[`{n}`]({rel}{n})', f'{sizes[n]} {kind(n)}' if sizes[n] != 1 else f'1 {kind(n)[:-1]}', f'[{what}]({page})'] for n, _, page, what in ONLINE],
                'lcl')
    md += ('**Two things to know.**\n\n'
           '- A program that adds or updates changes its file: download the file again for a fresh copy. The '
           '`.dat` files are the same on every computer; the line ends of the CSV files are one byte, which '
           '`csv.reader()` reads the same on Windows.\n'
           '- Open a `.dat` file only with `pickle.load()`, and only a file you trust (the 6.1 page says why). These '
           'files hold only lists, dictionaries, strings and numbers.\n')
    write('data-files.md', md)
    return len(every)


if __name__ == '__main__':
    n = main()
    print(n, 'files;', checks[0], 'checks passed')
