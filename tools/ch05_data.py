"""Chapter 5 Files and text files: the data-files page (29 Dec 2026; online plan v1, O5-5 approved). Every data file of
the printed chapter and of its questions, read from the chapter's own file boxes (never typed here), saved to
book/assets/data/ch05/ to download one by one or all together in one zip, with the program of the book that reads it.
The files are saved with one-byte line ends (as on Linux): a reader's Python reads them the same on any computer.
Run:  py -3.12 -X utf8 tools/ch05_data.py   (from the repository folder)."""
import re
import zipfile

import ch05_common as K
from ch05_common import DATA, checks, ok, run, table, write

ZIP = 'ch05-data-files.zip'


def where(label):
    """Where in the book a program is: its section, or its question."""
    m = re.search(r'```python \{[^}]*label=' + re.escape(label) + r'\}', K.MD)
    ok(m, label)
    before = K.MD[:m.start()]
    q = re.search(r'Q(\d+)', label)
    if q:
        return f'Q{q.group(1)}'
    if label.startswith('EC'):
        return 'Exam Corner'
    secs = re.findall(r'^## (5\.\d)', before, re.M)
    return f'section {secs[-1]}' if secs else ''


def main():
    files = {}
    rows = []
    for name, text, nl, user in K.file_blocks():
        body = text + ('\n' if nl else '')
        if name in files:
            ok(files[name] == body, ('one name, two different files', name))
            continue
        files[name] = body
        lines = body.count('\n') + (0 if nl else 1)
        rows.append((name, lines, user))
    ok(len(files) >= 25, len(files))
    DATA.mkdir(parents=True, exist_ok=True)
    for old in DATA.glob('*'):
        old.unlink()
    for name, body in files.items():
        with open(DATA / name, 'w', encoding='ascii', newline='\n') as fh:
            fh.write(body)
        ok((DATA / name).read_bytes() == body.encode('ascii'), name)
    with zipfile.ZipFile(DATA / ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
        for name in files:
            z.write(DATA / name, name)
    with zipfile.ZipFile(DATA / ZIP) as z:
        ok(sorted(z.namelist()) == sorted(files), z.namelist())
    # every file is read by its program exactly as the chapter printed it
    prog = K.block('Open read close')
    ok(run(prog, {'Stock.txt': files['Stock.txt']}).out == files['Stock.txt'].rstrip('\n'))

    md = ('# The data files of Chapter 5\n\n*Chapter 5 · the whole chapter. Every file of the chapter and of its '
          'questions, to download, with the program of the book that reads it.*\n\n'
          'Every program of this chapter reads a file that the book shows in a box: `Stock.txt`, `Motto.txt`, '
          '`Notice.txt` and the rest. To run a program, the file must be in the **same folder** as the program '
          '(section 5.2). You can type each file yourself in a text editor, as you will in the practical examination; '
          'or download it here.\n\n'
          f'**All the files at once:** [{ZIP}](../../assets/data/ch05/{ZIP}) ({len(files)} files). Unzip it into the '
          'folder where you save the programs.\n\n'
          '**One file:** open its link, then save the page as a file with the same name (in most browsers, '
          'right-click the link and choose "Save link as").\n\n')
    def used(u):
        w = where(u)
        return w if w.startswith('Q') or w == 'Exam Corner' else f'{w}, the program *{u}*'
    md += table(['File', 'Lines', 'First used in the book'],
                [[f'[`{n}`](../../assets/data/ch05/{n})', str(k), used(u) if u else '—'] for n, k, u in rows], 'lcl')
    md += ('**Two things to know.**\n\n'
           '- The files here end each line with one byte, as on Linux and Colab. Python reads them the same way on '
           'Windows: only `tell()` and the file\'s size in bytes differ from the book\'s Windows numbers (the 5.7 '
           'page). A file you type and save on Windows has two-byte line ends, as in the book.\n'
           '- A file whose last line has no line end is kept that way, as the book shows it. To make a fresh copy of a '
           'file a program has changed (5.5 writes over `Stock.txt`), download it again.\n')
    write('data-files.md', md)
    return len(files)


if __name__ == '__main__':
    n = main()
    print(n, 'files;', checks[0], 'checks passed')
