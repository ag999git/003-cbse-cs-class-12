"""Chapter 6 Binary files and CSV files: the revise pages (30 Dec 2026; online plan
01-chapters/ch06-binary-and-csv-files/ch06-online-plan-v1.md, section 7). Made from tools/ch05_revise.py (Chapter 5 is
unchanged). Everything is taken from the printed chapter (the newest ch06-binary-and-csv-files-vN.md), so the pages can
never disagree with the book:
  glossary.md, flashcards.md, ../../flashcards/ch06.csv   the "New words" of the chapter; the cards add the six binary
                                                          modes (from Table 6.2)
  revise-one-page-summary.md                              the ten points to learn by heart, the "In one line" sentences,
                                                          Tables 6.2 and 6.9, the steps of Figures 6.7 and 6.8, what the
                                                          exam asks
  revise-exam-bytes.md                                    the Exam Bytes and the Quick checks, in the order of the book
  practice-colab-notebook.md, notebooks/ch06-binary-and-csv-files.ipynb   the first cell makes every file of the
                                                          chapter (a .dat file by one pickle.dump() for each record of
                                                          its box), then every program of the chapter follows
The notebook is run here as Colab runs it, on Linux line ends; the cells are run one after another in one folder, as a
student runs them; a program that changes a file of the first cell is followed by a note to run the first cell again,
and the run does so. Every output stored is checked to be the book's own output (made on Windows): a pickled file has
the same bytes on any computer, and csv with newline="" writes the same file anywhere.
The pages that copy printed text carry the source line, the copyright line and "robots: noindex" (the copying rule of
28 Dec 2026: short pieces only).
Run:  py -3.12 -X utf8 tools/ch06_revise.py   (from the repository folder)."""
import ast
import csv as C
import html
import json
import pickle
import pprint
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import ch06_common as K
from ch06_common import MD, ROOT, checks, file_blocks, ok, table, write

NOINDEX = '---\nrobots: noindex\n---\n\n'
SOURCE = ('These are the book\'s own words, from *Computer Science with Python, CBSE Class XII* (Trividya), '
          'Chapter 6.')
COPY = '\n**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class ' \
       'XII* (Trividya), Chapter 6.\n'
TITLE = 'Chapter 6: Binary files and CSV files'


def sections():
    """[(section number or heading, text)] for 6.1 to 6.8, then each later part of the chapter by its heading."""
    parts = re.split(r'^## ([^\n]+)\n', MD, flags=re.M)
    out = []
    for i in range(1, len(parts) - 1, 2):
        h = parts[i]
        m = re.match(r'(6\.\d) ', h)
        out.append((m.group(1) if m else h, parts[i + 1]))
    nums = [n for n, _ in out if re.fullmatch(r'6\.\d', n)]
    ok(nums == [f'6.{i}' for i in range(1, 9)], nums)
    return out


def title_of(num):
    m = re.search(rf'^## {re.escape(num)} (.+)$', MD, re.M)
    return m.group(1) if m else ''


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
NEW_WORDS = 18


def words():
    out = []
    for num, text in sections():
        for bm in re.finditer(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S):
            for m in re.finditer(r'^- \*\*(.+?)(?::\*\*|\*\* \(([^)]*)\):) (.+)$', bm.group(1), re.M):
                out.append((m.group(1), m.group(2) or '', m.group(3), num))
    ok(len(out) == NEW_WORDS, (len(out), [w[0] for w in out]))
    ok(len(re.findall(r'^\*\*New words\*\*', MD, re.M)) == 7)        # 6.1 to 6.7; 6.8 has none
    rows = printed_table('The six binary modes').split('\n')[2:]
    modes = []
    for row in rows:
        mode, like, does, missing, start = [c.strip() for c in row.strip('|').split('|')]
        back = (f'like {like}; {does.replace("**", "")}; if the file is not there: {missing}; the pointer starts '
                f'{start}')
        modes.append((f'mode {mode}', '', back, '6.1'))
    ok([m[0] for m in modes] == ['mode `rb`', 'mode `wb`', 'mode `ab`', 'mode `rb+`', 'mode `wb+`', 'mode `ab+`'], modes)
    return out, modes


def glossary_and_cards():
    new, modes = words()
    every = sorted(new, key=lambda w: w[0].replace('`', '').lower())
    ok(len({w[0].lower() for w in every}) == len(every))
    rows = [[f'**{t}**' + (f' ({extra})' if extra else ''), meaning, num] for t, extra, meaning, num in every]
    md = (NOINDEX + f'# {TITLE}: glossary\n\n*Chapter 6 · Practise and revise. The {len(new)} words of the "New '
          'words" lists, in alphabetical order, with the section that teaches each. The six binary modes are in the '
          f'table of the [one-page summary](revise-one-page-summary.md) and on the [flashcards](flashcards.md). '
          f'{SOURCE}*\n\n' + table(['Word', 'Meaning', 'Section'], rows, 'llc') + COPY)
    write('glossary.md', md, foot=False)
    cards_of = every + modes
    cards = ''.join(f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{inline_html(t)}'
                    + (f' <small>({inline_html(extra)})</small>' if extra else '') + '</div>'
                    f'<div class="b">{inline_html(meaning)} ({num})</div></div>\n' for t, extra, meaning, num in cards_of)
    md = (NOINDEX + f'# {TITLE}: flashcards\n\n*Chapter 6 · Practise and revise. {SOURCE}*\n\n'
          f'{len(cards_of)} cards: the {len(new)} new words, then the six binary modes. Click a card to turn it over. '
          'Say the meaning aloud first, then check. For each mode, also say a task it is the right mode for. Download '
          'the same cards for Anki or Quizlet: [ch06.csv](../../flashcards/ch06.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid '
          '#C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:'
          'none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>\n\n'
          '<div markdown="0">\n' + cards + '</div>\n' + COPY)
    write('flashcards.md', md, foot=False)
    path = ROOT / 'book' / 'flashcards' / 'ch06.csv'
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = C.writer(f)
        for t, extra, meaning, num in cards_of:
            w.writerow([t.replace('`', ''), re.sub(r'[*`]', '', meaning) + f' ({num})'])
    folder = path.parent
    before = sorted(folder.glob('ch*.csv'))
    rows = ''.join(f'| [{f.stem}.csv]({f.name}) | Chapter {int(f.stem[2:])} |\n' for f in before)
    idx = folder / 'index.md'
    old = idx.read_text(encoding='utf-8')
    new_idx = old.split('| File | Chapter |')[0] + '| File | Chapter |\n|---|---|\n' + rows
    for f in re.findall(r'\[(ch\d\d\.csv)\]', old):
        ok(f in new_idx, f)                                          # the other chapters' files stay listed
    ok(len(before) == new_idx.count('.csv]('))
    idx.write_text(new_idx, encoding='utf-8')
    print('wrote flashcards/ch06.csv and flashcards/index.md')
    return len(new), len(cards_of)


# ------------------------------------------------------------------ the one-page summary
def steps_of(lead):
    m = re.search(re.escape(lead) + r'.*?\n\n::: columns[^\n]*\n((?:\d\. [^\n]*\n)+)', MD, re.S)
    ok(m is not None, lead)
    s = m.group(1).strip('\n').split('\n')
    ok(len(s) == 9 and s[-1] == '9. End.', s)
    return s


def summary():
    secs = dict(sections())
    lines = []
    for num, text in sections():
        m = re.search(r'^\*\*In one line:\*\* (.+)$', text, re.M)
        if m:
            lines.append([f'{num} {title_of(num)}', m.group(1)])
    ok([ln[0][:3] for ln in lines] == [f'6.{i}' for i in range(1, 9)], lines)
    end = secs['Summarise · Visualise · Remember']
    ten = re.search(r'> \*\*Learn these by heart[^\n]*\n>\n> ::: columns[^\n]*\n(.*?)\n> :::', end, re.S)
    pts = [ln[2:] for ln in ten.group(1).split('\n') if ln.startswith('> - ')]
    ok(len(pts) == 10, pts)
    binary = steps_of('**The binary-file function in steps.**')
    csvs = steps_of('**The CSV function in steps,**')
    modes = printed_table('The six binary modes')
    three = printed_table('Text, CSV and binary files')
    qmap = printed_table('Question map')
    md = (NOINDEX + f'# {TITLE}: one-page summary\n\n*Chapter 6 · Practise and revise. The whole chapter on one '
          'page: the ten points to learn by heart, the "In one line" sentences, the six binary modes, text against CSV '
          f'against binary, the steps of the binary-file and CSV functions, and what the papers ask. {SOURCE}*\n\n'
          '## Ten points to learn by heart\n\n' + '\n'.join(pts) + '\n\n'
          '## In one line\n\n' + table(['Section', 'In one line'], lines) +
          '\n## The six binary modes (Table 6.2)\n\n' + modes + '\n\n'
          '## Text, CSV or binary? (Table 6.9)\n\n' + three + '\n\n'
          '## The binary-file function in steps (Figure 6.7)\n\n' + '\n'.join(binary) + '\n\n'
          '## The CSV function in steps (Figure 6.8)\n\n' + '\n'.join(csvs) + '\n\n'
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
    ok((nb, nq) == (20, 8), (nb, nq))
    for _, _, t in out:
        ok(':::' not in t and '|||' not in t and '{qr:' not in t, t)          # no builder marks on the page
    md = (NOINDEX + f'# {TITLE}: the Exam Bytes\n\n*Chapter 6 · Practise and revise. The {nb} Exam Bytes and the '
          f'{nq} Quick checks of the chapter in one place, in the order of the book. Read them the evening before the '
          f'paper; for a Quick check, answer before you read the answer. {SOURCE}*\n\n')
    last = None
    for k, (num, quick, text) in enumerate(out, 1):
        if num != last:
            md += f'## {num} {title_of(num)}\n\n' if re.fullmatch(r'6\.\d', num) else f'## {num}\n\n'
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
    pos_sec = [(m.start(), m.group(1)) for m in re.finditer(r'^## (6\.\d|[^\n]+)', MD, re.M)]
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        o = m.group(1)
        if 'norun' in o.split():
            continue
        label = re.search(r'label=(.*)$', o).group(1)
        data = re.search(r'\bdata=([\w.,\-]+)', o)
        typed = re.search(r'input=(.*?)(?= \w+=|$)', o)
        sec = [s for p, s in pos_sec if p < m.start()][-1]
        out.append((label, m.group(2) + '\n', data.group(1).split(',') if data else [],
                    typed.group(1).split('|') if typed else [], sec if re.fullmatch(r'6\.\d', sec) else 'questions'))
    ok(len(out) == 48, len(out))
    return out


def files_of_chapter():
    """{name: text, or the list of records of a .dat file}, each file once (a file printed twice is the same)."""
    seen = {}
    for name, text, nl, _ in file_blocks():
        if name.lower().endswith('.dat'):
            body = [ast.literal_eval(ln) for ln in text.split('\n') if ln.strip()]
        else:
            body = text + ('\n' if nl else '')
        ok(seen.get(name, body) == body, name)
        seen[name] = body
    return seen


def make_files(folder, files, names=None):
    for n in (names if names is not None else files):
        b = files[n]
        if isinstance(b, list):
            with open(folder / n, 'wb') as fh:
                for r in b:
                    pickle.dump(r, fh)
        else:
            with open(folder / n, 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(b)


def notebook():
    files = files_of_chapter()
    ok(len(files) == 21, sorted(files))
    texts = {n: b for n, b in files.items() if isinstance(b, str)}
    recs = {n: b for n, b in files.items() if isinstance(b, list)}
    rec_lit = pprint.pformat(recs, width=110, sort_dicts=False)
    ok(ast.literal_eval(rec_lit) == recs)                                # tuples and dictionaries come back as they are
    make = ('# Run this cell first: it makes every file of Chapter 6 in this notebook\'s folder.\n'
            'import pickle\n\n'
            f'TEXT_FILES = {json.dumps(texts, indent=1, ensure_ascii=False)}\n'
            f'RECORDS = {rec_lit}\n'
            'for name, text in TEXT_FILES.items():\n    with open(name, "w", newline="") as f:\n        f.write(text)\n'
            'for name, records in RECORDS.items():      # one dump() for each record, as in the book\n'
            '    with open(name, "wb") as f:\n        for rec in records:\n            pickle.dump(rec, f)\n'
            'print("Made", len(TEXT_FILES) + len(RECORDS), "files:", ", ".join(list(TEXT_FILES) + list(RECORDS)))\n')
    ok(compile(make, 'make', 'exec') is not None)
    cells = [{'cell_type': 'markdown', 'metadata': {}, 'source': [
        '# Notebook 6: Binary files and CSV files\n', '\n',
        'The programs of Chapter 6 of *Computer Science with Python, CBSE Class XII*, in the order of the book. Run '
        'each cell with the ▶ button (or Shift + Enter). **Run the first cell first:** it makes the files the programs '
        'read, such as `Customers.dat` and `Sales.csv`, in the notebook\'s folder (see them with the folder icon on the '
        'left). A `.dat` file is made by one `pickle.dump()` for each record, as in the book. Some programs change a '
        'file; after each of those, a note asks you to run the first cell again, to start from the book\'s files.\n',
        '\n',
        '**The same as the book.** Colab runs on Linux; the book\'s outputs were made on Windows. A pickled file has '
        'the same bytes on both, so every `tell()` is the same, and `csv` with `newline=""` writes the same file. '
        'Only a CSV file opened *without* `newline=""` differs: the blank rows of Figure 6.6 happen on Windows only.\n']}]
    nb_dir = Path(tempfile.mkdtemp())
    out_make, err, _ = run_linux(make, nb_dir)
    ok(err == '' and out_make.startswith('Made 21 files'), (out_make, err))

    def code_cell(src, out, err, line):
        text = [ln + '\n' for ln in out.split('\n')] if out else []
        outs = ([{'name': 'stdout', 'output_type': 'stream', 'text': text}] if text else [])
        if err:
            outs.append({'name': 'stderr', 'output_type': 'stream', 'text': [f'Error on line {line}:\n', err + '\n']})
        lines = src.rstrip('\n').split('\n')
        return {'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': outs,
                'source': [ln + '\n' for ln in lines[:-1]] + [lines[-1]]}

    cells.append(code_cell(make, out_make, '', None))
    snapshot = {n: (nb_dir / n).read_bytes() for n in files}
    progs = programs()
    last, reruns, stops = None, 0, 0
    for label, src, data, typed, sec in progs:
        if sec != last:
            head = f'## {sec} {title_of(sec)}' if sec != 'questions' else '## The questions of the chapter'
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [head + '\n']})
            last = sec
        made = {p.name for p in nb_dir.iterdir()}
        out, err, line = run_linux(src, nb_dir, typed)
        stops += bool(err)
        with tempfile.TemporaryDirectory() as d:                     # the same program on fresh files only
            d = Path(d)
            make_files(d, files, data)
            fresh = run_linux(src, d, typed)
        ok((out, err, line) == fresh, (label, out, err, fresh))             # running the cells in order changes nothing
        book = K.run_f(src, {n: files[n] for n in data}, typed=typed)
        b_msg = book.msg if book.line else ''
        ok((book.out, b_msg) == (out, err), (label, book.out, out, b_msg, err))   # the book's own output
        told = f' (the book typed {", ".join(typed)})' if typed else ''
        cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'**{label}**{told}.\n']})
        cells.append(code_cell(src, out, err, line))
        changed = [n for n in files if (nb_dir / n).read_bytes() != snapshot[n]]
        for p in nb_dir.iterdir():                                   # a file the program made: away, as on a fresh run
            if p.name not in made and p.name not in files:
                p.unlink()
        if changed:
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [
                'This program changed ' + ', '.join(f'`{n}`' for n in changed) + '. **Run the first cell again** '
                'before the next program.\n']})
            o2, e2, _ = run_linux(make, nb_dir)
            ok(e2 == '' and all((nb_dir / n).read_bytes() == snapshot[n] for n in files))
            reruns += 1
    shutil.rmtree(nb_dir, ignore_errors=True)
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python',
                                                      'name': 'python3'}, 'language_info': {'name': 'python'}},
          'nbformat': 4, 'nbformat_minor': 5}
    text = json.dumps(nb, ensure_ascii=False, indent=1) + '\n'
    for bad in ('AppData', 'OneDrive', ':\\\\Users', 'Temp\\\\'):
        ok(bad not in text, bad)
    p = ROOT / 'notebooks' / 'ch06-binary-and-csv-files.ipynb'
    p.write_text(text, encoding='utf-8')
    print('wrote', p.relative_to(ROOT).as_posix())
    n = len(progs)
    url = ('https://colab.research.google.com/github/ag999git/003-cbse-cs-class-12/blob/main/notebooks/'
           'ch06-binary-and-csv-files.ipynb')
    by_sec = {}
    for label, _, _, _, sec in progs:
        by_sec.setdefault(sec, []).append(label)
    md = (f'# {TITLE}: the Colab notebook\n\n*Chapter 6 · Try it. The programs of the chapter in a notebook you can '
          f'run in your browser: {n} programs, from section 6.1 to the questions, with every file they read.*\n\n'
          f'**[Open "Notebook 6: Binary files and CSV files" in Colab]({url})**\n\n'
          'Colab runs Python on a computer of its own, so nothing needs to be installed. It asks you to sign in with a '
          'Google account; without one, download the notebook from the same page and open it in Jupyter, or copy each '
          'program into IDLE, with the files from the [data-files page](data-files.md).\n\n'
          f'**How to use it.** Run the first cell: it makes the {len(files)} files of the chapter, the `.dat` files '
          'with `pickle`. Then run a program and compare its output with the book; open a CSV file it wrote with the '
          'folder icon on the left (a `.dat` file shows only odd signs: read it back with the reading loop). Then '
          f'change it: another mode, another test. {reruns} programs change a file of the first cell; a note after '
          f'each says to run the first cell again. {stops} programs stop with Python\'s message on purpose, as the '
          'book shows.\n\n'
          '**Colab is Linux, and the outputs are the same.** A pickled file has the same bytes on any computer, so '
          'every `tell()` gives the book\'s number. Only a CSV file written without `newline=""` differs: the blank '
          'rows of Figure 6.6 come on Windows only.\n\n'
          + table(['Section', 'Programs'], [[s if s != 'questions' else 'Questions', ', '.join(v)]
                                           for s, v in by_sec.items()]))
    write('practice-colab-notebook.md', md, foot=False)
    return n, reruns, stops


if __name__ == '__main__':
    w, c = glossary_and_cards()
    s = summary()
    nb, nq = bytes_page()
    n, reruns, stops = notebook()
    print(w, 'words and', c, 'cards,', s, 'one-line sentences,', nb, 'bytes and', nq, 'Quick checks,', n,
          'notebook programs (', reruns, 'reruns of the first cell,', stops, 'stop on purpose );', checks[0],
          'checks passed')
