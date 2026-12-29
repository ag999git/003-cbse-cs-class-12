"""Chapter 5 Files and text files: the revise pages (29 Dec 2026; online plan
01-chapters/ch05-text-files/ch05-online-plan-v1.md, section 7). Made from tools/ch04_revise.py (Chapter 4 is unchanged).
Everything is taken from the printed chapter (the newest ch05-text-files-vN.md), so the pages can never disagree with
the book:
  glossary.md, flashcards.md, ../../flashcards/ch05.csv   the "New words" of the chapter; the cards add the six modes
                                                          (from the table of 5.4)
  revise-one-page-summary.md                              the ten points to learn by heart, the "In one line" sentences,
                                                          the method of the text-file function, the tables of 5.4, 5.6
                                                          and 5.8, what the exam asks
  revise-exam-bytes.md                                    the Exam Bytes and the Quick checks, by section
  practice-colab-notebook.md, notebooks/ch05-text-files.ipynb   the first cell makes every file of the chapter, then
                                                          every program of the chapter follows
The notebook is run here as Colab runs it: on Linux, where a line end is one byte. Each program is run on Windows
text-mode files no more: a small runner makes every text file of the run use a one-byte line end, as Linux does. The
cells are run one after another in one folder, as a student runs them; a program that changes a file of the first cell
is followed by a note to run the first cell again, and the run does so. Every output stored is checked to be the
book's own output, except where only the numbers of tell() and seek() differ, and there the notebook says so.
The pages that copy printed text carry the source line, the copyright line and "robots: noindex" (the copying rule of
28 Dec 2026: short pieces only).
Run:  py -3.12 -X utf8 tools/ch05_revise.py   (from the repository folder)."""
import csv as C
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import ch05_common as K
from ch05_common import MD, ROOT, checks, file_blocks, ok, table, write

NOINDEX = '---\nrobots: noindex\n---\n\n'
SOURCE = ('These are the book\'s own words, from *Computer Science with Python, CBSE Class XII* (Trividya), '
          'Chapter 5.')
COPY = '\n**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class ' \
       'XII* (Trividya), Chapter 5.\n'
TITLE = 'Chapter 5: Files and text files'


def sections():
    """[(section number, text)] for 5.1 to 5.8, then the rest of the chapter as 'end'."""
    parts = re.split(r'^## (5\.\d+) [^\n]*\n', MD, flags=re.M)
    out = [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]
    last = out[-1]
    j = last[1].find('\n## ')
    out[-1] = (last[0], last[1][:j])
    out.append(('end', last[1][j:]))
    ok([n for n, _ in out] == [f'5.{i}' for i in range(1, 9)] + ['end'])
    return out


def title_of(num):
    return re.search(rf'^## {re.escape(num)} (.+)$', MD, re.M).group(1)


def inline_html(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', s)


def printed_table(caption):
    """A table of the printed chapter, by its caption: the markdown table under 'Table: <caption>'."""
    m = re.search(r'^Table: ' + re.escape(caption) + r'[^\n]*\n\n(\|.*?)\n\n', MD, re.S | re.M)
    ok(m is not None, caption)
    return m.group(1)


# ------------------------------------------------------------------ glossary and flashcards
def words():
    out = []
    for num, text in sections():
        for bm in re.finditer(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S):
            for m in re.finditer(r'^- \*\*(.+?)(?::\*\*|\*\* \(([^)]*)\):) (.+)$', bm.group(1), re.M):
                out.append((m.group(1), m.group(2) or '', m.group(3), num))
    ok(len(out) == 22, [w[0] for w in out])
    rows = printed_table('The six modes of a text file').split('\n')[2:]
    modes = []
    for row in rows:
        mode, must, contents, start, rd, wr = [c.strip() for c in row.strip('|').split('|')]
        back = (f'the file must exist? {must}; its contents: {contents.replace("**", "")}; the pointer starts at '
                f'{start}; reads: {rd}; writes: {wr}')
        modes.append((f'mode {mode}', '', back, '5.4'))
    ok([m[0] for m in modes] == ['mode `r`', 'mode `r+`', 'mode `w`', 'mode `w+`', 'mode `a`', 'mode `a+`'], modes)
    return out, modes


def glossary_and_cards():
    new, modes = words()
    every = sorted(new, key=lambda w: w[0].replace('`', '').lower())
    ok(len({w[0].lower() for w in every}) == len(every))
    rows = [[f'**{t}**' + (f' ({extra})' if extra else ''), meaning, num] for t, extra, meaning, num in every]
    md = (NOINDEX + f'# {TITLE}: glossary\n\n*Chapter 5 · Practise and revise. The {len(new)} words of the "New '
          'words" lists, in alphabetical order, with the section that teaches each. The six modes are in the table '
          f'of the [one-page summary](revise-one-page-summary.md) and on the [flashcards](flashcards.md). {SOURCE}*'
          '\n\n' + table(['Word', 'Meaning', 'Section'], rows, 'llc') + COPY)
    write('glossary.md', md, foot=False)
    cards_of = every + modes
    cards = ''.join(f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{inline_html(t)}'
                    + (f' <small>({inline_html(extra)})</small>' if extra else '') + '</div>'
                    f'<div class="b">{inline_html(meaning)} ({num})</div></div>\n' for t, extra, meaning, num in cards_of)
    md = (NOINDEX + f'# {TITLE}: flashcards\n\n*Chapter 5 · Practise and revise. {SOURCE}*\n\n'
          f'{len(cards_of)} cards: the {len(new)} new words, then the six modes. Click a card to turn it over. Say the '
          'meaning aloud first, then check. For each mode, also say a task it is the right mode for. Download the '
          'same cards for Anki or Quizlet: [ch05.csv](../../flashcards/ch05.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid '
          '#C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:'
          'none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>\n\n'
          '<div markdown="0">\n' + cards + '</div>\n' + COPY)
    write('flashcards.md', md, foot=False)
    path = ROOT / 'book' / 'flashcards' / 'ch05.csv'
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = C.writer(f)
        for t, extra, meaning, num in cards_of:
            w.writerow([t.replace('`', ''), re.sub(r'[*`]', '', meaning) + f' ({num})'])
    folder = path.parent
    rows = ''.join(f'| [{f.stem}.csv]({f.name}) | Chapter {int(f.stem[2:])} |\n' for f in sorted(folder.glob('ch*.csv')))
    idx = folder / 'index.md'
    old = idx.read_text(encoding='utf-8')
    new_idx = old.split('| File | Chapter |')[0] + '| File | Chapter |\n|---|---|\n' + rows
    for other in ('ch04.csv', 'ch05.csv', 'ch10.csv'):
        ok(other in new_idx, other)                                  # the other chapters' files stay listed
    ok(sum(1 for _ in folder.glob('ch*.csv')) == new_idx.count('.csv]('))
    idx.write_text(new_idx, encoding='utf-8')
    print('wrote flashcards/ch05.csv and flashcards/index.md')
    return len(new), len(cards_of)


# ------------------------------------------------------------------ the one-page summary
def summary():
    secs = dict(sections())
    lines = []
    for num, text in sections():
        m = re.search(r'^\*\*In one line:\*\* (.+)$', text, re.M)
        if m:
            lines.append([f'{num} {title_of(num)}', m.group(1)])
    ok([ln[0][:3] for ln in lines] == [f'5.{i}' for i in range(1, 9)], lines)
    ten = re.search(r'> \*\*Learn these by heart[^\n]*\n>\n> ::: columns[^\n]*\n(.*?)\n> :::', secs['end'], re.S)
    pts = [ln[2:] for ln in ten.group(1).split('\n') if ln.startswith('> - ')]
    ok(len(pts) == 10, pts)
    method = re.search(r'> \*\*The text-file function: a method for every 3-mark question\*\*\n>\n((?:> - .*\n)+)', MD)
    steps = [ln[2:] for ln in method.group(1).strip('\n').split('\n')]
    ok(len(steps) == 4, steps)
    modes = printed_table('The six modes of a text file')
    reads = printed_table('The ways to read a text file')
    three = printed_table('The three ways to read for the text-file function')
    qmap = printed_table('Question map')
    md = (NOINDEX + f'# {TITLE}: one-page summary\n\n*Chapter 5 · Practise and revise. The whole chapter on one '
          'page: the ten points to learn by heart, the "In one line" sentences, the tables of 5.4, 5.6 and 5.8, the '
          f'method of the text-file function, and what the papers ask. {SOURCE}*\n\n'
          '## Ten points to learn by heart\n\n' + '\n'.join(pts) + '\n\n'
          '## In one line\n\n' + table(['Section', 'In one line'], lines) +
          '\n## The six modes (section 5.4)\n\n' + modes + '\n\n'
          '## The ways to read (section 5.6, on `Stock.txt`)\n\n' + reads + '\n\n'
          '## The text-file function (section 5.8)\n\n' + three + '\n\n' + '\n'.join(steps) + '\n\n'
          '## What the exam asks\n\n' + qmap + '\n\n'
          'The stars: ★★★ asked in most papers, ★★ often, ★ sometimes.\n' + COPY)
    write('revise-one-page-summary.md', md, foot=False)
    return len(lines)


# ------------------------------------------------------------------ the Exam Bytes
def bytes_page():
    out = []
    for num, text in sections():
        for m in re.finditer(r'^::: byte( label="Quick check")?\n(.*?)\n:::', text, re.S | re.M):
            out.append((num, bool(m.group(1)), m.group(2).strip()))
    nb, nq = sum(not q for _, q, _ in out), sum(q for _, q, _ in out)
    ok((nb, nq) == (29, 9), (nb, nq))   # v4 (29 Dec 2026): one new byte (isdigit) and one new Quick check (readline(20))
    for _, _, t in out:
        ok(':::' not in t and '|||' not in t and '{qr:' not in t, t)          # no builder marks on the page
    md = (NOINDEX + f'# {TITLE}: the Exam Bytes\n\n*Chapter 5 · Practise and revise. The {nb} Exam Bytes and the '
          f'{nq} Quick checks of the chapter in one place, in the order of the book. Read them the evening before the '
          f'paper; for a Quick check, answer before you read the answer. {SOURCE}*\n\n')
    last = None
    for k, (num, quick, text) in enumerate(out, 1):
        if num != last:
            md += ('## The questions\n\n' if num == 'end' else f'## {num} {title_of(num)}\n\n')
            last = num
        md += f'**{k}.**{" *(Quick check)*" if quick else ""} ' + text + '\n\n'
    write('revise-exam-bytes.md', md + COPY, foot=False)
    return nb, nq


# ------------------------------------------------------------------ the notebook
LINUX = ('import builtins as _b, io as _io, runpy, sys\n_open = _io.open\n'
         'def _linux(file, mode="r", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None):\n'
         '    if "b" not in mode and newline is None:\n        newline = "\\n"\n'
         '    return _open(file, mode, buffering, encoding, errors, newline, closefd, opener)\n'
         '_b.open = _linux\n_in = _b.input\ndef _echo(prompt=""):\n    v = _in(prompt)\n    print(v)\n    return v\n'
         '_b.input = _echo\nsys.argv = ["program.py"]\nrunpy.run_path("program.py", run_name="__main__")\n')


def run_linux(src, folder, typed=()):
    """Run src in folder as Colab would (one-byte line ends): (output, the error's last line or '', its line)."""
    rdir = Path(tempfile.mkdtemp())
    try:
        (rdir / 'linux_run.py').write_text(LINUX, encoding='utf-8')
        (folder / 'program.py').write_text(src if src.endswith('\n') else src + '\n', encoding='utf-8')
        r = subprocess.run([sys.executable, '-E', '-s', '-X', 'utf8', '-W', 'ignore', str(rdir / 'linux_run.py')],
                           cwd=folder, input=''.join(t + '\n' for t in typed), capture_output=True, text=True,
                           encoding='utf-8', timeout=20)
    finally:
        shutil.rmtree(rdir, ignore_errors=True)
        (folder / 'program.py').unlink(missing_ok=True)
    out = '\n'.join(ln.rstrip() for ln in r.stdout.rstrip('\n').split('\n')) if r.stdout.strip() else ''
    if r.returncode == 0:
        return out, '', None
    lines = re.findall(r'File "[^"]*program\.py", line (\d+)', r.stderr)
    return out, r.stderr.strip().splitlines()[-1], int(lines[-1]) if lines else None


def programs():
    """Every program of the chapter that runs, in its order: (label, src, data files, typed, the section)."""
    out = []
    pos_sec = [(m.start(), m.group(1)) for m in re.finditer(r'^## (5\.\d|Exam Corner|Quick practice|Questions)', MD,
                                                             re.M)]
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        o = m.group(1)
        if 'norun' in o.split():
            continue
        label = re.search(r'label=(.*)$', o).group(1)
        data = re.search(r'\bdata=([\w.,\-]+)', o)
        typed = re.search(r'input=(.*?)(?= \w+=|$)', o)
        sec = [s for p, s in pos_sec if p < m.start()][-1]
        out.append((label, m.group(2) + '\n', data.group(1).split(',') if data else [],
                    typed.group(1).split('|') if typed else [], sec if sec.startswith('5.') else 'questions'))
    ok(len(out) == 47, len(out))
    return out


def files_of_chapter():
    seen = {}
    for name, text, nl, _ in file_blocks():
        t = text + ('\n' if nl else '')
        ok(seen.get(name, t) == t, name)                     # a file printed twice is the same both times
        seen[name] = t
    return seen


def notebook():
    files = files_of_chapter()
    ok(len(files) == 25, sorted(files))
    progs = programs()
    make = ('# Run this cell first: it makes every file of Chapter 5 in this notebook\'s folder.\n'
            f'FILES = {json.dumps(files, indent=1, ensure_ascii=False)}\n'
            'for name, text in FILES.items():\n    with open(name, "w") as f:\n        f.write(text)\n'
            'print("Made", len(FILES), "files:", ", ".join(FILES))\n')
    ok(compile(make, 'make', 'exec') is not None)
    cells = [{'cell_type': 'markdown', 'metadata': {}, 'source': [
        '# Notebook 5: Files and text files\n', '\n',
        'The programs of Chapter 5 of *Computer Science with Python, CBSE Class XII*, in the order of the book. Run '
        'each cell with the ▶ button (or Shift + Enter). **Run the first cell first:** it makes the files the programs '
        'read, such as `Stock.txt`, in the notebook\'s folder (see them with the folder icon on the left). Some '
        'programs change a file; after each of those, a note asks you to run the first cell again, to start from the '
        'book\'s files.\n', '\n',
        '**One difference from the book.** Colab runs on Linux, where a line end is one byte on the disk; on Windows, '
        'where the book\'s outputs were made, it is two. So `tell()` and `seek()` can give smaller numbers here. Each '
        'place where this happens has a note with both numbers.\n']}]
    nb_dir = Path(tempfile.mkdtemp())
    out_make, err, _ = run_linux(make, nb_dir)
    ok(err == '' and out_make.startswith('Made 25 files'), (out_make, err))

    def code_cell(src, out, err, line):
        text = [ln + '\n' for ln in out.split('\n')] if out else []
        outs = ([{'name': 'stdout', 'output_type': 'stream', 'text': text}] if text else [])
        if err:
            outs.append({'name': 'stderr', 'output_type': 'stream', 'text': [f'Error on line {line}:\n', err + '\n']})
        lines = src.rstrip('\n').split('\n')
        return {'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': outs,
                'source': [ln + '\n' for ln in lines[:-1]] + [lines[-1]]}

    cells.append(code_cell(make, out_make, '', None))
    last, differ, reruns, stops = None, [], 0, 0
    for label, src, data, typed, sec in progs:
        if sec != last:
            head = f'## {sec} {title_of(sec)}' if sec.startswith('5.') else '## The questions of the chapter'
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [head + '\n']})
            last = sec
        before = {n: (nb_dir / n).read_bytes() for n in files}
        out, err, line = run_linux(src, nb_dir, typed)
        stops += bool(err)
        # the same program on fresh files, as the book ran it: on Linux, and on Windows (the book's own output)
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            for n in data:
                with open(d / n, 'w', encoding='utf-8', newline='\n') as fh:
                    fh.write(files[n])
            fresh = run_linux(src, d, typed)
        ok((out, err, line) == fresh, (label, out, err, fresh))             # running the cells in order changes nothing
        book = K.run_f(src, {n: files[n] for n in data}, typed=typed)
        b_msg = book.msg if book.line else ''          # a SyntaxWarning (the path in 5.2) is not an error
        note = ''
        if (book.out, b_msg) != (out, err):
            ok(re.sub(r'\d+', '#', book.out) == re.sub(r'\d+', '#', out) and b_msg == err, (label, book.out, out))
            pairs = [(a, b) for a, b in zip(out.split('\n'), book.out.split('\n')) if a != b]
            differ.append(label)
            note = (' On Colab this prints ' + '; '.join(f'`{a}`' for a, _ in pairs) + '; the book, made on Windows, '
                    'shows ' + '; '.join(f'`{b}`' for _, b in pairs) + ': each line end before the pointer is one '
                    'byte here and two there.')
        told = f' (the book typed {", ".join(typed)})' if typed else ''
        cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'**{label}**{told}.{note}\n']})
        cells.append(code_cell(src, out, err, line))
        after = {n: (nb_dir / n).read_bytes() for n in files}
        changed = [n for n in files if after[n] != before[n]]
        if changed:
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [
                'This program changed ' + ', '.join(f'`{n}`' for n in changed) + '. **Run the first cell again** '
                'before the next program.\n']})
            o2, e2, _ = run_linux(make, nb_dir)
            ok(e2 == '' and all((nb_dir / n).read_bytes() == before[n] for n in files))
            reruns += 1
    shutil.rmtree(nb_dir, ignore_errors=True)
    ok(differ and all(re.search(r'tell|seek', dict((p[0], p[1]) for p in progs)[lb]) for lb in differ), differ)
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python',
                                                      'name': 'python3'}, 'language_info': {'name': 'python'}},
          'nbformat': 4, 'nbformat_minor': 5}
    text = json.dumps(nb, ensure_ascii=False, indent=1) + '\n'
    for bad in ('AppData', 'OneDrive', ':\\\\Users', 'Temp\\\\'):
        ok(bad not in text, bad)
    p = ROOT / 'notebooks' / 'ch05-text-files.ipynb'
    p.write_text(text, encoding='utf-8')
    print('wrote', p.relative_to(ROOT).as_posix())
    n = len(progs)
    url = ('https://colab.research.google.com/github/ag999git/003-cbse-cs-class-12/blob/main/notebooks/'
           'ch05-text-files.ipynb')
    by_sec = {}
    for label, _, _, _, sec in progs:
        by_sec.setdefault(sec, []).append(label)
    md = (f'# {TITLE}: the Colab notebook\n\n*Chapter 5 · Try it. The programs of the chapter in a notebook you can '
          f'run in your browser: {n} programs, from section 5.2 to the questions, with every file they read.*\n\n'
          f'**[Open "Notebook 5: Files and text files" in Colab]({url})**\n\n'
          'Colab runs Python on a computer of its own, so nothing needs to be installed. It asks you to sign in with a '
          'Google account; without one, download the notebook from the same page and open it in Jupyter, or copy each '
          'program into IDLE, with the files from the [data-files page](data-files.md).\n\n'
          '**How to use it.** Run the first cell: it makes the 25 files of the chapter. Then run a program and compare '
          'its output with the book; open the file it wrote with the folder icon on the left. Then change it: another '
          f'mode, another read call, another test. {reruns} programs change a file of the first cell; a note after '
          f'each says to run the first cell again. {stops} programs stop with Python\'s message on purpose, as the '
          'book shows.\n\n'
          f'**Colab is Linux.** A line end is one byte there and two on Windows, so {len(differ)} programs print '
          'other numbers for `tell()` or `seek()` than the book; the notebook gives both, beside each one.\n\n'
          + table(['Section', 'Programs'], [[s if s.startswith('5.') else 'Questions', ', '.join(v)]
                                           for s, v in by_sec.items()]))
    write('practice-colab-notebook.md', md, foot=False)
    return n, reruns, differ


if __name__ == '__main__':
    w, c = glossary_and_cards()
    s = summary()
    nb, nq = bytes_page()
    n, reruns, differ = notebook()
    print(w, 'words and', c, 'cards,', s, 'one-line sentences,', nb, 'bytes and', nq, 'Quick checks,', n,
          'notebook programs (', reruns, 'reruns of the first cell;', len(differ), 'with other tell() numbers:',
          differ, ');', checks[0], 'checks passed')
