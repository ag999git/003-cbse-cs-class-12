"""Chapter 4 Exception handling: the revise pages (28 Dec 2026; online plan ch04-online-plan-v1.md, section 7).
Everything is taken from the printed chapter (the newest ch04-exception-handling-vN.md), so the pages can never
disagree with the book:
  glossary.md, flashcards.md, ../../flashcards/ch04.csv   the "New words" of the chapter and the 14 built-in exceptions
  revise-one-page-summary.md                              the ten points to learn by heart, the "In one line" sentences,
                                                          the method box, the which-blocks table, what the exam asks
  revise-exam-bytes.md                                    the Exam Bytes and the Quick checks, by section
  practice-colab-notebook.md, notebooks/ch04-exception-handling.ipynb   the programs of the chapter, every one run here
The pages that copy printed text carry the source line, the copyright line and "robots: noindex" (the copying rule of
28 Dec 2026: short pieces only).
Run:  py -3.12 -X utf8 tools/ch04_revise.py   (from the repository folder)."""
import csv as C
import html
import json
import re

import ch04_common as K
from ch04_common import MD, ROOT, block, checks, ok
from ch04_pagekit import table, whole, write

NOINDEX = '---\nrobots: noindex\n---\n\n'
SOURCE = ('These are the book\'s own words, from *Computer Science with Python, CBSE Class XII* (Trividya), '
          'Chapter 4.')
COPY = '\n**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class ' \
       'XII* (Trividya), Chapter 4.\n'


def sections():
    """[(section number, text)] for 4.1 to 4.6, then the rest of the chapter as 'end'."""
    parts = re.split(r'^## (4\.\d+) [^\n]*\n', MD, flags=re.M)
    out = [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]
    last = out[-1]
    j = last[1].find('\n## ')
    out[-1] = (last[0], last[1][:j])
    out.append(('end', last[1][j:]))
    ok([n for n, _ in out] == ['4.1', '4.2', '4.3', '4.4', '4.5', '4.6', 'end'])
    return out


def title_of(num):
    return re.search(rf'^## {re.escape(num)} (.+)$', MD, re.M).group(1)


def inline_html(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', s)


# ------------------------------------------------------------------ glossary and flashcards
def words():
    out = []
    for num, text in sections():
        for bm in re.finditer(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S):
            for m in re.finditer(r'^- \*\*(.+?)\*\*(?: \(([^)]*)\))?: (.+)$', bm.group(1), re.M):
                out.append((m.group(1), m.group(2) or '', m.group(3), num))
    ok(len(out) == 8, [w[0] for w in out])
    tab = re.search(r'Table: Fourteen built-in exceptions[^\n]*\n\n(\|.*?)\n\n', MD, re.S).group(1).split('\n')[2:]
    exc = []
    for row in tab:
        cells = [c.strip() for c in row.strip('|').split('|')]
        exc.append((cells[0], 'a built-in exception', 'raised when ' + cells[1], '4.2'))
    ok(len(exc) == 14 and exc[0][0] == '`SyntaxError`' and exc[-1][0] == '`KeyboardInterrupt`')
    return out, exc


def glossary_and_cards():
    new, exc = words()
    every = sorted(new + exc, key=lambda w: w[0].replace('`', '').lower())
    ok(len({w[0].lower() for w in every}) == len(every))
    rows = [[f'**{t}**' + (f' ({extra})' if extra else ''), meaning, num] for t, extra, meaning, num in every]
    md = (NOINDEX + '# Chapter 4: Exception handling: glossary\n\n*Chapter 4 · Practise and revise. The '
          f'{len(new)} words of the "New words" lists and the {len(exc)} built-in exceptions of the table in 4.2, '
          f'{len(every)} in all, in alphabetical order, with the section that teaches each. {SOURCE}*\n\n'
          + table(['Word', 'Meaning', 'Section'], rows, 'llc') + COPY)
    write('glossary.md', md, foot=False)
    cards = ''.join(f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{inline_html(t)}'
                    + (f' <small>({inline_html(extra)})</small>' if extra else '') + '</div>'
                    f'<div class="b">{inline_html(meaning)} ({num})</div></div>\n' for t, extra, meaning, num in every)
    md = (NOINDEX + '# Chapter 4: Exception handling: flashcards\n\n*Chapter 4 · Practise and revise. '
          f'{SOURCE}*\n\nClick a card to turn it over. Say the meaning aloud first, then check. For each exception, '
          'also say a line that raises it. Download the same cards for Anki or Quizlet: '
          '[ch04.csv](../../flashcards/ch04.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid '
          '#C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:'
          'none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>\n\n'
          '<div markdown="0">\n' + cards + '</div>\n' + COPY)
    write('flashcards.md', md, foot=False)
    path = ROOT / 'book' / 'flashcards' / 'ch04.csv'
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = C.writer(f)
        for t, extra, meaning, num in every:
            w.writerow([t.replace('`', ''), re.sub(r'[*`]', '', meaning) + f' ({num})'])
    folder = path.parent
    rows = ''.join(f'| [{f.stem}.csv]({f.name}) | Chapter {int(f.stem[2:])} |\n' for f in sorted(folder.glob('ch*.csv')))
    idx = folder / 'index.md'
    old = idx.read_text(encoding='utf-8')
    new_idx = old.split('| File | Chapter |')[0] + '| File | Chapter |\n|---|---|\n' + rows
    ok('ch10.csv' in new_idx and 'ch04.csv' in new_idx)          # the other chapters' files stay listed
    idx.write_text(new_idx, encoding='utf-8')
    return len(every)


# ------------------------------------------------------------------ the one-page summary
def summary():
    secs = dict(sections())
    lines = []
    for num, text in sections():
        m = re.search(r'^\*\*In one line:\*\* (.+)$', text, re.M)
        if m:
            lines.append([f'{num} {title_of(num)}', m.group(1)])
    ok([ln[0][:3] for ln in lines] == ['4.1', '4.3', '4.4', '4.5'], lines)     # 4.2 and 4.6 have none in print
    ten = re.search(r'> \*\*Learn these by heart[^\n]*\n>\n> ::: columns[^\n]*\n(.*?)\n> :::', secs['end'], re.S)
    pts = [ln[2:] for ln in ten.group(1).split('\n') if ln.startswith('> - ')]
    ok(len(pts) == 10, pts)
    method = re.search(r'> \*\*Which blocks run\? A method for every output question\*\*\n>\n((?:> - .*\n)+)', MD)
    steps = [ln[2:] for ln in method.group(1).strip('\n').split('\n')]
    ok(len(steps) == 4, steps)
    three = re.search(r'Table: The three calls: which blocks run\n\n(\|.*?)\n\n', MD, re.S).group(1)
    qmap = re.search(r'Table: Question map[^\n]*\n\n(\|.*?)\n\n', MD, re.S).group(1)
    md = (NOINDEX + '# Chapter 4: Exception handling: one-page summary\n\n*Chapter 4 · Practise and revise. The '
          'whole chapter on one page: the ten points to learn by heart, the "In one line" sentences, the method for '
          f'every output question, the three cases of a `try` statement, and what the papers ask. {SOURCE}*\n\n'
          '## Ten points to learn by heart\n\n' + '\n'.join(pts) + '\n\n'
          '## In one line\n\n' + table(['Section', 'In one line'], lines) +
          '\n## Which blocks run? The method\n\n' + '\n'.join(steps) + '\n\n'
          '## The three cases, in the three calls of `split()` (section 4.5)\n\n' + three + '\n\n'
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
    ok((nb, nq) == (10, 3), (nb, nq))
    md = (NOINDEX + '# Chapter 4: Exception handling: the Exam Bytes\n\n*Chapter 4 · Practise and revise. The '
          f'{nb} Exam Bytes and the {nq} Quick checks of the chapter in one place, in the order of the book. Read '
          f'them the evening before the paper; for a Quick check, answer before you read the answer. {SOURCE}*\n\n')
    for k, (num, quick, text) in enumerate(out, 1):
        where = 'the questions' if num == 'end' else f'section {num}'
        md += f'**{k}.** *({where}{", Quick check" if quick else ""})* ' + text + '\n\n'
    write('revise-exam-bytes.md', md + COPY, foot=False)
    return nb, nq


# ------------------------------------------------------------------ the notebook
NB_PROGS = [('4.1', 'The app stops'), ('4.3', 'The app catches 0'), ('4.3', 'Ask again'),
            ('4.4', 'One handler for each'), ('4.4', 'Two in one'), ('4.4', 'A general handler first'),
            ('4.5', 'Split a bill three times'), ('4.5', 'finally after return'), ('4.6', 'The bill-split app'),
            ('4.6', 'A missing file')]


def typed_of(label):
    m = re.search(r'```python \{([^}]*)label=' + re.escape(label) + r'\}', MD)
    t = re.search(r'input=(\S+)', m.group(1))
    return t.group(1).split('|') if t else []


def notebook():
    cells = [{'cell_type': 'markdown', 'metadata': {}, 'source': [
        '# Notebook 4: Exception handling\n', '\n',
        'The programs of Chapter 4 of *Computer Science with Python, CBSE Class XII*. Run each cell with the ▶ button '
        '(or Shift + Enter). A program that asks for input shows a box: type what the book typed first, then try '
        'something else, such as a word or 0, and see which block runs. Each cell is a whole program, so the cells can '
        'be run in any order.\n']}]
    last = None
    for num, label in NB_PROGS:
        src = block(label).rstrip('\n')
        if num != last:
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'## {num} {title_of(num)}\n']})
            last = num
        typed = typed_of(label)
        note = f' (the book typed {" and ".join(typed)})' if typed else ''
        cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'**{label}**{note}\n']})
        screen, _ = whole(src, typed)
        ok(screen.strip() != '', label)
        lines = src.split('\n')
        cells.append({'cell_type': 'code', 'execution_count': None, 'metadata': {},
                      'outputs': [{'name': 'stdout', 'output_type': 'stream',
                                   'text': [ln + '\n' for ln in screen.split('\n')]}],
                      'source': [ln + '\n' for ln in lines[:-1]] + [lines[-1]]})
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python',
                                                      'name': 'python3'}, 'language_info': {'name': 'python'}},
          'nbformat': 4, 'nbformat_minor': 5}
    text = json.dumps(nb, ensure_ascii=False, indent=1) + '\n'
    for bad in ('AppData', 'OneDrive', ':\\\\Users'):
        ok(bad not in text, bad)
    p = ROOT / 'notebooks' / 'ch04-exception-handling.ipynb'
    p.write_text(text, encoding='utf-8')
    print('wrote', p.relative_to(ROOT).as_posix())
    n = sum(1 for c_ in cells if c_['cell_type'] == 'code')
    url = ('https://colab.research.google.com/github/ag999git/003-cbse-cs-class-12/blob/main/notebooks/'
           'ch04-exception-handling.ipynb')
    md = ('# Chapter 4: Exception handling: the Colab notebook\n\n*Chapter 4 · Try it. The programs of the chapter in '
          f'a notebook you can run in your browser: {n} programs, from section 4.1 to section 4.6.*\n\n'
          f'**[Open "Notebook 4: Exception handling" in Colab]({url})**\n\n'
          'Colab runs Python on a computer of its own, so nothing needs to be installed. It asks you to sign in with a '
          'Google account; without one, download the notebook from the same page and open it in Jupyter, or copy each '
          'program into IDLE.\n\n**How to use it.** Run a cell and compare its output with the book. Then break it '
          'on purpose: type a word where it wants a number, type 0 for the friends, give `split()` a string. Before '
          'each run, say which blocks will run, as the method of the chapter does. The first program stops with '
          'Python\'s message, as the book shows: that is the point of section 4.1.\n\n'
          '| Section | Programs |\n|---|---|\n' +
          ''.join(f'| {num} | ' + ', '.join(lab for nn, lab in NB_PROGS if nn == num) + ' |\n'
                  for num in dict.fromkeys(nn for nn, _ in NB_PROGS)) + '\n')
    write('practice-colab-notebook.md', md, foot=False)
    return n


if __name__ == '__main__':
    g = glossary_and_cards()
    s = summary()
    nb, nq = bytes_page()
    n = notebook()
    print(g, 'words,', s, 'one-line sentences,', nb, 'bytes and', nq, 'Quick checks,', n, 'notebook programs;',
          checks[0], 'checks passed')
