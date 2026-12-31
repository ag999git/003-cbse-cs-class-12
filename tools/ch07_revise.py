"""Chapter 7 Stack: the revise pages (31 Dec 2026; online plan 01-chapters/ch07-stack/ch07-online-plan-v1.md,
section 7, approved). Made from tools/ch06_revise.py (Chapter 6 is unchanged). Everything printed is taken from the
newest printed chapter (ch07-stack-vN.md), so the pages can never disagree with the book:
  glossary.md, flashcards.md, ../../flashcards/ch07.csv   the ten "New words"; the cards add the six operations of
                                                          Table 7.4 and six short memory lines (our own words, each
                                                          checked against the chapter)
  revise-one-page-summary.md                              the ten points to learn by heart, the five "In one line"
                                                          sentences, Table 7.4, the steps of Figure 7.6, the messages
                                                          as the papers spell them, what the exam asks
  revise-exam-bytes.md                                    the Exam Bytes and the Quick checks, in the order of the book
  practice-colab-notebook.md, notebooks/ch07-stack.ipynb  every program of the chapter that runs, in its order, with
                                                          print's own comments; a program that asks for input says what
                                                          the book typed, and its stored output is the book's run
The chapter reads and writes no file, so the notebook needs no first cell of files, and Colab's Linux gives the same
output as Windows. The pages that copy printed text carry the source line, the copyright line and "robots: noindex"
(the copying rule of 28 Dec 2026: short pieces only).
Run:  py -3.12 -X utf8 tools/ch07_revise.py   (from the repository folder)."""
import csv as C
import html
import json
import re

import ch07_common as K
from ch07_common import MD, ROOT, ok, table, write

NOINDEX = '---\nrobots: noindex\n---\n\n'
SOURCE = ('These are the book\'s own words, from *Computer Science with Python, CBSE Class XII* (Trividya), '
          'Chapter 7.')
COPY = '\n**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class ' \
       'XII* (Trividya), Chapter 7.\n'
TITLE = 'Chapter 7: Stack'
SECS = [f'7.{i}' for i in range(1, 6)]


def sections():
    """[(section number or heading, text)] for 7.1 to 7.5, then each later part of the chapter by its heading."""
    parts = re.split(r'^## ([^\n]+)\n', MD, flags=re.M)
    out = []
    for i in range(1, len(parts) - 1, 2):
        h = parts[i]
        m = re.match(r'(7\.\d) ', h)
        out.append((m.group(1) if m else h, parts[i + 1]))
    ok([n for n, _ in out if re.fullmatch(r'7\.\d', n)] == SECS)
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
NEW_WORDS = 10
OPS_TABLE = 'The operations of a stack kept in a list named `stack`'
# (front, back, what the chapter must hold for the line to be true): short lines to remember, in our own words
MEMORY = [
    ('Memory line: before a pop or a peek?', 'Test, then pop: `len(stack) == 0` first, or the empty list stops the '
     'program with `IndexError`.', ['len(stack) == 0', 'IndexError: pop from empty list']),
    ('Memory line: where does "Stack Empty" go?', 'After the loop, once: at the level of `while`, not inside it.',
     ['print("Stack Empty")  # once, after the loop']),
    ('Memory line: one end or two?', 'One end, a stack: `append()` with `pop()`. Two ends, a queue: `append()` with '
     '`pop(0)`.', ['`append()` with `pop(0)` is a **queue**']),
    ('Memory line: `S = S.append(x)`?', 'It loses the stack: `append()` gives `None`, and `S` becomes `None`.',
     ['`None`; `x` is the new top']),
    ('Memory line: show it without deleting?', 'Read a copy from the top: `for item in stack[::-1]:`.',
     ['for item in stack[::-1]:']),
    ('Memory line: brackets?', '`(` pushes, `)` pops one; a `)` with nothing to pop, or a `(` left at the end, means '
     'they do not match.', ['return len(stack) == 0']),
]


def words():
    out = []
    for num, text in sections():
        for bm in re.finditer(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S):
            for m in re.finditer(r'^- \*\*(.+?)(?::\*\*|\*\* \(([^)]*)\):) (.+)$', bm.group(1), re.M):
                out.append((m.group(1), m.group(2) or '', m.group(3), num))
    ok(len(out) == NEW_WORDS, (len(out), [w[0] for w in out]))
    ok(len(re.findall(r'^\*\*New words\*\*', MD, re.M)) == 2)            # 7.1 and 7.2; 7.3 to 7.5 have none
    ops = []
    for row in printed_table(OPS_TABLE).split('\n')[2:]:
        op, py, gives = [x.strip() for x in row.strip('|').split('|')]
        ops.append((f'{op} (with a list)', '', f'{py}: {gives}', '7.3'))
    ok([o[0] for o in ops] == ['Push `x` (with a list)', 'Pop (with a list)', 'Peek (with a list)',
                               'Is it empty? (with a list)', 'Size (with a list)',
                               'Display from the top (with a list)'], ops)
    flat = re.sub(r'\s+', ' ', MD)
    mem = []
    for front, back, needs in MEMORY:
        for n in needs:
            ok(n in MD or n in flat, ('a memory line the chapter does not hold', front, n))
        mem.append((front, '', back, 'memory line'))
    return out, ops, mem


def glossary_and_cards():
    new, ops, mem = words()
    every = sorted(new, key=lambda w: w[0].replace('`', '').lower())
    ok(len({w[0].lower() for w in every}) == len(every))
    rows = [[f'**{t}**' + (f' ({extra})' if extra else ''), meaning, num] for t, extra, meaning, num in every]
    md = (NOINDEX + f'# {TITLE}: glossary\n\n*Chapter 7 · Practise and revise. The {len(new)} words of the "New '
          'words" lists, in alphabetical order, with the section that teaches each. The operations in Python are in '
          'the table of the [one-page summary](revise-one-page-summary.md) and on the [flashcards](flashcards.md). '
          f'{SOURCE}*\n\n' + table(['Word', 'Meaning', 'Section'], rows, 'llc') + COPY)
    write('glossary.md', md, foot=False)
    cards_of = every + ops + mem
    cards = ''.join(f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{inline_html(t)}'
                    + (f' <small>({inline_html(extra)})</small>' if extra else '') + '</div>'
                    f'<div class="b">{inline_html(meaning)}'
                    + (f' ({num})' if num != 'memory line' else '') + '</div></div>\n'
                    for t, extra, meaning, num in cards_of)
    md = (NOINDEX + f'# {TITLE}: flashcards\n\n*Chapter 7 · Practise and revise. The words and the table are the '
          f'book\'s own, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 7; the memory lines '
          'are new.*\n\n'
          f'{len(cards_of)} cards: the {len(new)} new words, the {len(ops)} operations of a stack kept in a list '
          f'(Table 7.4), and {len(mem)} memory lines, each one short sentence to carry into the paper. Click a card to '
          'turn it over. Say the answer aloud first, then check. Download the same cards for Anki or Quizlet: '
          '[ch07.csv](../../flashcards/ch07.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid '
          '#C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:'
          'none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>\n\n'
          '<div markdown="0">\n' + cards + '</div>\n' + COPY)
    write('flashcards.md', md, foot=False)
    path = ROOT / 'book' / 'flashcards' / 'ch07.csv'
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = C.writer(f)
        for t, extra, meaning, num in cards_of:
            back = re.sub(r'[*`]', '', meaning) + (f' ({num})' if num != 'memory line' else '')
            w.writerow([t.replace('`', ''), back])
    folder = path.parent
    every_csv = sorted(folder.glob('ch*.csv'))
    rows = ''.join(f'| [{f.stem}.csv]({f.name}) | Chapter {int(f.stem[2:])} |\n' for f in every_csv)
    idx = folder / 'index.md'
    old = idx.read_text(encoding='utf-8')
    new_idx = old.split('| File | Chapter |')[0] + '| File | Chapter |\n|---|---|\n' + rows
    for f in re.findall(r'\[(ch\d\d\.csv)\]', old):
        ok(f in new_idx, f)                                          # the other chapters' files stay listed
    ok(len(every_csv) == new_idx.count('.csv]('))
    idx.write_text(new_idx, encoding='utf-8')
    print('wrote flashcards/ch07.csv and flashcards/index.md')
    return len(new), len(cards_of)


# ------------------------------------------------------------------ the one-page summary
def steps_76():
    """The two lists of steps beside Figure 7.6, each with its bold heading."""
    m = re.search(r'\]\(images/c07-steps-v\d+\.png\)[^\n]*\n\n::: columns[^\n]*\n(.*?)\n:::', MD, re.S)
    ok(m is not None)
    halves = []
    for part in m.group(1).split('\n|||\n'):
        h = re.match(r'\*\*(.+?):\*\*', part.strip())
        steps = re.findall(r'^\d\. .*$', part, re.M)
        rest = [ln for ln in part.strip().split('\n')[1:] if ln and not re.match(r'\d\. ', ln)]
        halves.append((h.group(1), steps, rest))
    ok([h for h, _, _ in halves] == ['Push the items that pass a test', 'Pop until empty, then the message'], halves)
    ok([len(s) for _, s, _ in halves] == [5, 5], halves)
    return halves


def summary():
    secs = dict(sections())
    lines = []
    for num, text in sections():
        m = re.search(r'^\*\*In one line:\*\* (.+)$', text, re.M)
        if m:
            lines.append([f'{num} {title_of(num)}', m.group(1)])
    ok([ln[0][:3] for ln in lines] == SECS, lines)
    end = secs['Summarise · Visualise · Remember']
    ten = re.search(r'> \*\*Learn these by heart[^\n]*\n>\n> ::: columns[^\n]*\n(.*?)\n> :::', end, re.S)
    pts = [ln[2:] for ln in ten.group(1).split('\n') if ln.startswith('> - ')]
    ok(len(pts) == 10, pts)
    spell = re.search(r'^\*\*Write each message exactly as the question spells it:\*\*[^\n]*$', MD, re.M)
    ok(spell is not None)
    steps = ''
    for h, s, rest in steps_76():
        steps += f'**{h}:**\n\n' + '\n'.join(s) + '\n\n' + ''.join(r + '\n\n' for r in rest)
    md = (NOINDEX + f'# {TITLE}: one-page summary\n\n*Chapter 7 · Practise and revise. The whole chapter on one '
          'page: the ten points to learn by heart, the "In one line" sentences, the operations in Python, the steps '
          'of the 3-mark answer, the messages, and what the papers ask. ' + SOURCE + '*\n\n'
          '## Ten points to learn by heart\n\n' + '\n'.join(pts) + '\n\n'
          '## In one line\n\n' + table(['Section', 'In one line'], lines) +
          '\n## The operations of a stack kept in a list (Table 7.4)\n\n' + printed_table(OPS_TABLE) + '\n\n'
          '## The 3-mark stack answer in steps (Figure 7.6)\n\n' + steps +
          '## The messages\n\n' + spell.group(0) + '\n\n'
          '## What the exam asks\n\n' + printed_table('Question map') + '\n\n'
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
    ok((nb, nq) == (13, 7), (nb, nq))
    for _, _, t in out:
        ok(':::' not in t and '|||' not in t and '{qr:' not in t, t)          # no builder marks on the page
    md = (NOINDEX + f'# {TITLE}: the Exam Bytes\n\n*Chapter 7 · Practise and revise. The {nb} Exam Bytes and the '
          f'{nq} Quick checks of the chapter in one place, in the order of the book. Read them the evening before the '
          f'paper; for a Quick check, answer before you read the answer. {SOURCE}*\n\n')
    last = None
    for k, (num, quick, text) in enumerate(out, 1):
        if num != last:
            md += f'## {num} {title_of(num)}\n\n' if re.fullmatch(r'7\.\d', num) else f'## {num}\n\n'
            last = num
        md += f'**{k}.**{" *(Quick check)*" if quick else ""} ' + text + '\n\n'
    write('revise-exam-bytes.md', md + COPY, foot=False)
    return nb, nq


# ------------------------------------------------------------------ the notebook
def programs():
    """Every program of the chapter that runs, in its order: (label, src, typed, the section)."""
    out = []
    pos_sec = [(m.start(), m.group(1)) for m in re.finditer(r'^## (7\.\d|[^\n]+)', MD, re.M)]
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        o = m.group(1)
        if 'norun' in o.split():
            continue
        label = re.search(r'label=(.*)$', o).group(1)
        typed = re.search(r'\binput=(\S+)', o)
        sec = [s for p, s in pos_sec if p < m.start()][-1]
        out.append((label, m.group(2) + '\n', typed.group(1).split('|') if typed else [],
                    sec if re.fullmatch(r'7\.\d', sec) else 'questions'))
    ok(len(out) == 29, (len(out), [o[0] for o in out]))
    return out


def notebook():
    cells = [{'cell_type': 'markdown', 'metadata': {}, 'source': [
        '# Notebook 7: Stack\n', '\n',
        'The programs of Chapter 7 of *Computer Science with Python, CBSE Class XII*, in the order of the book, with '
        'the book\'s comments. Run each cell with the ▶ button (or Shift + Enter). Each program is complete in its '
        'cell, so you can run any of them first. A program that asks for input says what the book typed; type the '
        'same to get the book\'s output, then try values of your own.\n']}]

    def code_cell(src, out, err, line):
        text = [ln + '\n' for ln in out.split('\n')] if out else []
        outs = ([{'name': 'stdout', 'output_type': 'stream', 'text': text}] if text else [])
        if err:
            outs.append({'name': 'stderr', 'output_type': 'stream', 'text': [f'Error on line {line}:\n', err + '\n']})
        lines = src.rstrip('\n').split('\n')
        return {'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': outs,
                'source': [ln + '\n' for ln in lines[:-1]] + [lines[-1]]}

    progs = programs()
    last, stops, asks = None, 0, 0
    for label, src, typed, sec in progs:
        if sec != last:
            head = f'## {sec} {title_of(sec)}' if sec != 'questions' else '## The questions of the chapter'
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [head + '\n']})
            last = sec
        r = K.run_f(src, typed)
        ok(('input(' in src) == bool(typed), (label, 'input() and the typed values'))
        stops += bool(r.msg)
        asks += bool(typed)
        told = f' When it asks, type what the book typed: {", ".join(typed)}.' if typed else ''
        cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'**{label}**.{told}\n']})
        cells.append(code_cell(src, r.out, r.msg, r.line))
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python',
                                                      'name': 'python3'}, 'language_info': {'name': 'python'}},
          'nbformat': 4, 'nbformat_minor': 5}
    text = json.dumps(nb, ensure_ascii=False, indent=1) + '\n'
    for bad in ('AppData', 'OneDrive', ':\\\\Users', 'Temp\\\\'):
        ok(bad not in text, bad)
    ok('call stack' not in text.lower())
    p = ROOT / 'notebooks' / 'ch07-stack.ipynb'
    p.write_text(text, encoding='utf-8')
    print('wrote', p.relative_to(ROOT).as_posix())
    n = len(progs)
    url = 'https://colab.research.google.com/github/ag999git/003-cbse-cs-class-12/blob/main/notebooks/ch07-stack.ipynb'
    by_sec = {}
    for label, _, _, sec in progs:
        by_sec.setdefault(sec, []).append(label)
    md = (f'# {TITLE}: the Colab notebook\n\n*Chapter 7 · Try it. The programs of the chapter in a notebook you can '
          f'run in your browser: {n} programs, from section 7.1 to the questions, with the book\'s comments.*\n\n'
          f'**[Open "Notebook 7: Stack" in Colab]({url})**\n\n'
          'Colab runs Python on a computer of its own, so nothing needs to be installed. It asks you to sign in with a '
          'Google account; without one, download the notebook from the same page and open it in Jupyter, or copy each '
          'program into IDLE.\n\n'
          '**How to use it.** Each program is complete in its cell: run it and compare its output with the book. Then '
          'change it: push one more item, change the test, pop from an empty stack. '
          f'{asks} programs ask for input; the note above each says what the book typed. {stops} programs stop with '
          'Python\'s message on purpose, as the book shows.\n\n'
          + table(['Section', 'Programs'], [[s if s != 'questions' else 'Questions', ', '.join(v)]
                                           for s, v in by_sec.items()]))
    write('practice-colab-notebook.md', md, foot=False)
    return n, asks, stops


if __name__ == '__main__':
    w, c = glossary_and_cards()
    s = summary()
    nb, nq = bytes_page()
    n, asks, stops = notebook()
    print(w, 'words and', c, 'cards,', s, 'one-line sentences,', nb, 'bytes and', nq, 'Quick checks,', n,
          'notebook programs (', asks, 'ask for input,', stops, 'stop on purpose );', K.checks[0], 'checks passed')
