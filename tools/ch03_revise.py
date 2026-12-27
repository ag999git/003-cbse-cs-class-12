"""Chapter 3 Functions: the revise and practice pages (27 Dec 2026; online plan v1, section 7). Everything is taken
from the printed chapter (the newest ch03-functions-vN.md), so the pages can never disagree with the book:
  glossary.md, flashcards.md, ../../flashcards/ch03.csv   the "New words" of every section
  revise-one-page-summary.md                               the ten definitions and the ten "In one line" sentences
  revise-exam-bytes.md                                     the 14 Exam Bytes, by section
  practice-flowcharts-of-the-programs.md                   the flowcharts of the printed programs (tools/ch03_flow.py) with their problems
  practice-colab-notebook.md, notebooks/ch03-functions.ipynb  the programs of the chapter, every cell run here
Run:  py -3.12 tools/ch03_revise.py   (from the repository folder)."""
import html
import json
import re
import subprocess
import sys

from ch03_common import D, IMG, MD, ROOT, block, checks, ok, write
from ch03_pagekit import fig, screen_of, table


def sections():
    """[(section number, text of the section)] for 3.1 to 3.11, and the rest of the chapter as 'end'."""
    parts = re.split(r'^## (3\.\d+) [^\n]*\n', MD, flags=re.M)
    out = [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]
    last = out[-1]
    j = last[1].find('\n## ')
    out[-1] = (last[0], last[1][:j])
    out.append(('end', last[1][j:]))
    return out


def inline_html(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', s)


def new_words():
    words = []
    for num, text in sections():
        for blockm in re.finditer(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S):
            for m in re.finditer(r'^- \*\*(.+?)\*\*(?: \(([^)]*)\))?: (.+)$', blockm.group(1), re.M):
                words.append((m.group(1), m.group(2), m.group(3), num))
    merged = {}
    for t, extra, meaning, num in words:   # a word taught twice (Parameter: 3.3 and 3.5) keeps the later meaning
        key = t.strip('`').lower()
        if key in merged:
            old = merged[key]
            merged[key] = (t, extra or old[1], meaning, old[3] + ', ' + num)
        else:
            merged[key] = (t, extra, meaning, num)
    return list(merged.values())


def glossary_and_cards():
    words = sorted(new_words(), key=lambda w: w[0].replace('`', '').lower())
    ok(len(words) >= 25, len(words))
    ok(len({w[0].lower() for w in words}) == len(words), [w[0] for w in words])
    rows = [[f'**{t}**' + (f' ({extra})' if extra else ''), meaning, num] for t, extra, meaning, num in words]
    ok(any(w[0] == 'Parameter' and w[3] == '3.3, 3.5' for w in words))
    md = ('# Chapter 3: Functions: glossary\n\n*Chapter 3 · Practise and revise. Every word of the "New words" lists of '
          f'the chapter, {len(words)} in all, in alphabetical order, with the section that teaches it.*\n\n')
    md += table(['Word', 'Meaning', 'Section'], rows, 'llc')
    write('glossary.md', md)
    cards = ''.join(f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{inline_html(t)}'
                    + (f' <small>({html.escape(extra)})</small>' if extra else '') + '</div>'
                    f'<div class="b">{inline_html(meaning)} ({num})</div></div>\n' for t, extra, meaning, num in words)
    md = ('# Chapter 3: Functions: flashcards\n\nClick a card to turn it over. Say the meaning aloud first, then check. '
          'Download the same cards for Anki or Quizlet: [ch03.csv](../../flashcards/ch03.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid '
          '#C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:'
          'none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>\n\n'
          '<div markdown="0">\n' + cards + '</div>\n')
    write('flashcards.md', md, foot=False)
    csv = ROOT / 'book' / 'flashcards' / 'ch03.csv'
    csv.parent.mkdir(exist_ok=True)
    import csv as C
    with open(csv, 'w', newline='', encoding='utf-8') as f:
        w = C.writer(f)
        for t, extra, meaning, num in words:
            w.writerow([t.replace('`', ''), re.sub(r'[*`]', '', meaning) + f' ({num})'])
    folder = csv.parent
    rows = ''.join(f'| [{f.stem}.csv]({f.name}) | Chapter {int(f.stem[2:])} |\n' for f in sorted(folder.glob('ch*.csv')))
    (folder / 'index.md').write_text(
        '# Flashcards\n\nThe flashcards of every chapter, as files for Anki or Quizlet: one card a line, the word '
        'first, then its meaning and the section of the book. Each chapter\'s page of flashcards, which you click to '
        'turn over, is in the chapter\'s own pages.\n\n| File | Chapter |\n|---|---|\n' + rows, encoding='utf-8')
    return len(words)


def summary():
    secs = dict(sections())
    lines = []
    for num, text in sections():
        m = re.search(r'^\*\*In one line:\*\* (.+)$', text, re.M)
        if m:
            title = re.search(rf'^## {re.escape(num)} (.+)$', MD, re.M).group(1)
            lines.append([f'{num} {title}', m.group(1)])
    ok(len(lines) == 10, len(lines))
    ten = re.search(r'> \*\*Learn these by heart[^\n]*\n>\n> ::: columns[^\n]*\n(.*?)\n> :::', secs['end'], re.S)
    defs = [ln[2:] for ln in ten.group(1).split('\n') if ln.startswith('> - ')]
    ok(len(defs) == 10, defs)
    qmap = re.search(r'Table: Question map[^\n]*\n\n(\|.*?)\n\n', MD, re.S).group(1)
    md = ('# Chapter 3: Functions: one-page summary\n\n*Chapter 3 · Practise and revise. The whole chapter on one '
          'page: the ten definitions to learn by heart, the "In one line" sentence of every section, and what the '
          'papers ask. All of it is the book\'s own text.*\n\n## Ten definitions\n\n' + '\n'.join(defs) + '\n\n'
          '## Every section in one line\n\n' + table(['Section', 'In one line'], lines) +
          '## What the exam asks\n\n' + qmap + '\n\n'
          'The stars: ★★★ asked in most papers, ★★ often, ★ sometimes.\n')
    write('revise-one-page-summary.md', md, foot=False)


def bytes_page():
    out = []
    for num, text in sections():
        for m in re.finditer(r'^::: byte\n(.*?)\n:::', text, re.S | re.M):
            out.append((num, m.group(1).strip()))
    ok(len(out) == 14, len(out))
    md = ('# Chapter 3: Functions: the Exam Bytes\n\n*Chapter 3 · Practise and revise. The 14 Exam Bytes of the chapter '
          'in one place, in the order of the book. Read them the evening before the paper.*\n\n')
    for k, (num, text) in enumerate(out, 1):
        where = 'the questions' if num == 'end' else f'section {num}'
        md += f'**{k}.** *({where})* ' + text + '\n\n'
    write('revise-exam-bytes.md', md, foot=False)
    return len(out)


FLOWS = [('p1', 'Program 1: add up the positives'), ('p2', 'Program 2: capital first letters'),
         ('p3', 'Program 3: the average length of words'), ('p4', 'Program 4: search a dictionary of prices'),
         ('q23', 'Q23'), ('q24', 'Q24'), ('q25', 'Q25'), ('q26', 'Q26'), ('q27', 'Q27'), ('q28', 'Q28'),
         ('q29', 'Q29'), ('q34', 'Q34'), ('q35', 'Q35'), ('q37', 'Q37'), ('q38', 'Q38')]


def flowcharts():
    from ch03_flow import TEXT_FLOWS
    text = [(k, v[2]) for k, v in TEXT_FLOWS.items() if k != 'q34']
    md = ('# Chapter 3: Functions: flowcharts of the programs\n\n*Chapter 3 · Practise. The flowchart of every program '
          f'of the book that has an `if` or a loop: the four programs of section 3.11, the questions Q23 to Q29, Q34, '
          f'Q35, Q37 and Q38, and the {len(text)} programs of the chapter text, {len(FLOWS) + len(text)} in all. Each was drawn by '
          'a program from the code itself and checked: walking the chart gives the same output as running the code. '
          'The path of the example in the book is drawn in orange.*\n\nRead a function\'s chart from its **Start** box, which '
          'shows its header, to its **Return** box or its **End**. Try drawing one yourself before you look.\n\n')
    for key, title in FLOWS:
        ok((IMG / f'c03-flow-{key}.png').exists(), key)
        if key.startswith('q'):
            m = re.search(rf'^\*\*{title}\.\*\* (.+?) \[\d\]$', MD, re.M)
            problem = m.group(1)
            first = re.split(r'(?<=[.:])\s', problem)[0]
            md += f'## {title}\n\n{first}\n\n'
        else:
            m = re.search(rf'^### {re.escape(title)}\n\n\*\*The problem\.\*\* (.+)$', MD, re.M)
            md += f'## {title}\n\n{m.group(1)}\n\n'
        md += fig(f'c03-flow-{key}.png', f'Flowchart of {title}', f'{title.split(":")[0]}: its flowchart.', width=420)
    md += ('## The programs of the chapter text\n\nThe programs of the sections that have an `if` or a loop. Each is '
           'also on its section\'s page, beside the explanation.\n\n')
    for key, title in text:
        ok((IMG / f'c03-flow-{key}.png').exists(), key)
        md += f'### {title}\n\n' + fig(f'c03-flow-{key}.png', f'Flowchart of {title}', f'{title}: its flowchart.',
                                        width=420)
    n_w = len(list(IMG.glob('c03-flow-w??.png')))
    n_o = len(list(IMG.glob('c03-flow-o??.png')))
    ok((n_w, n_o) == (19, 7), (n_w, n_o))
    md += ('## More flowcharts, beside their solutions\n\nThe programs written for the online pages have their '
           f'flowcharts inside their folded answers: {n_w} of the [twenty papers\' functions](more-3-11-programs.md) '
           f'and {n_o} of the [Write the function](questions/10-write-the-function.md) answers (every one with an `if` or '
           'a loop).\n\n')
    write('practice-flowcharts-of-the-programs.md', md, foot=False)
    return len(FLOWS) + len(text)


NB_PROGS = [('3.1', 'With functions'), ('3.2', 'Three types'), ('3.3', 'greet()'), ('3.3', 'A docstring'),
            ('3.4', 'flow.py'), ('3.4', 'Two levels: discount() is called inside to_pay()'),
            ('3.6', 'A default rate'), ('3.6', 'Two defaults'), ('3.6', 'Keyword arguments'),
            ('3.7', 'A call inside a call'), ('3.7', 'return ends the function'), ('3.7', 'print instead of return'),
            ('3.7', 'bill() returns three values'), ('3.8', 'Reading a global'), ('3.8', 'Same name, two variables'),
            ('3.8', 'global'), ('3.9', 'A number'), ('3.9', 'A list'), ('3.9', 'Assignment or change'),
            ('3.9', 'A dictionary'), ('3.11', 'Program 1'), ('3.11', 'Program 2'), ('3.11', 'Program 3'),
            ('3.11', 'Program 4')]


def notebook():
    cells = [{'cell_type': 'markdown', 'metadata': {}, 'source': [
        '# Notebook 3: Functions\n', '\n',
        'The programs of Chapter 3 of *Computer Science with Python, CBSE Class XII*. Run each cell with the ▶ button '
        '(or Shift + Enter); then change the arguments of the calls and run it again. Each cell is a whole program, '
        'so the cells can be run in any order.\n']}]
    last = None
    for num, label in NB_PROGS:
        src = block(label).rstrip('\n')
        if num != last:
            title = re.search(rf'^## {re.escape(num)} (.+)$', MD, re.M).group(1)
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'## {num} {title}\n']})
            last = num
        cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'**{label}**\n']})
        typed = ('Cap',) if label == 'Program 4' else ()
        if label in ('Program 4',):
            out, msg = screen_of(src, typed=typed)
        else:
            out, msg = screen_of(src)
        ok(msg == '', (label, msg))
        lines = src.split('\n')
        cells.append({'cell_type': 'code', 'execution_count': None, 'metadata': {},
                      'outputs': [{'name': 'stdout', 'output_type': 'stream',
                                   'text': [ln + '\n' for ln in out.split('\n')]}] if out else [],
                      'source': [ln + '\n' for ln in lines[:-1]] + [lines[-1]]})
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python',
                                                      'name': 'python3'},
                                       'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5}
    p = ROOT / 'notebooks' / 'ch03-functions.ipynb'
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('wrote', p.relative_to(ROOT))
    n = sum(1 for c_ in cells if c_['cell_type'] == 'code')
    url = 'https://colab.research.google.com/github/ag999git/003-cbse-cs-class-12/blob/main/notebooks/ch03-functions.ipynb'
    md = ('# Chapter 3: Functions: the Colab notebook\n\n*Chapter 3 · Try it. The programs of the chapter in a notebook '
          f'you can run in your browser: {n} programs, from section 3.1 to section 3.11.*\n\n'
          f'**[Open "Notebook 3: Functions" in Colab]({url})**\n\n'
          'Colab runs Python on a computer of its own, so nothing needs to be installed. It asks you to sign in with a '
          'Google account; without one, download the notebook from the same page and open it in Jupyter, or copy each '
          'program into IDLE.\n\n**How to use it.** Run a cell, compare its output with the book, then change a call: '
          'give `discount()` a rate, `delivery()` a keyword argument, `first_costly()` an empty list. Predict the output '
          'before you run it. Program 4 asks for an item: type one when the box appears.\n\n'
          '| Section | Programs |\n|---|---|\n' +
          ''.join(f'| {num} | ' + ', '.join(f'`{lab}`' if '(' in lab or '.py' in lab else lab
                                            for nn, lab in NB_PROGS if nn == num) + ' |\n'
                  for num in dict.fromkeys(nn for nn, _ in NB_PROGS)) + '\n')
    write('practice-colab-notebook.md', md, foot=False)
    return n


if __name__ == '__main__':
    g = glossary_and_cards()
    summary()
    b = bytes_page()
    f = flowcharts()
    n = notebook()
    print(g, 'words,', b, 'bytes,', f, 'flowcharts,', n, 'notebook programs;', checks[0], 'checks passed')
