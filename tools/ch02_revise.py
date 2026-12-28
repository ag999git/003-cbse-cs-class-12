"""Chapter 2 Python revision 2: the revise and practice pages (28 Dec 2026; online plan
01-chapters/ch02-python-revision-2/ch02-online-plan-v1.md, section 6, O2-5 and O2-7). Made from tools/ch01_revise.py
(Chapter 1 is unchanged). Everything printed is taken from the newest printed chapter (ch02-python-revision-2-vN.md),
so the pages cannot disagree with it:
  glossary.md, flashcards.md, ../../flashcards/ch02.csv    the "New words" of every section
  revise-one-page-summary.md                                the ten facts, the six "In one line", the Spot-the-error table, the question map
  revise-exam-bytes.md                                      the eight Exam Bytes and the Spot-the-error table
  revise-self-test.md                                       "How much do you remember?": thirty lines (O2-5)
  practice-colab-notebook.md, notebooks/ch02-python-revision-2.ipynb   the programs of the chapter, every cell run here (O2-7)
Run:  py -3.12 -X utf8 tools/ch02_revise.py   (from the repository folder)."""
import html
import json
import re

from ch02_common import MD, ROOT, block, checks, ok, write
from ch02_pagekit import c, cheat_sheets, fold, out_box, screen_of, table


def sections():
    parts = re.split(r'^## (2\.\d+) [^\n]*\n', MD, flags=re.M)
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
    words = {}
    for num, text in sections():
        for bm in re.finditer(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S):
            for m in re.finditer(r'^- \*\*(.+?)\*\*(?: \(([^)]*)\))?: (.+)$', bm.group(1), re.M):
                key = m.group(1).strip('`').lower()
                if key in words:
                    t, e, _, n = words[key]
                    words[key] = (t, e or m.group(2), m.group(3), n + ', ' + num)
                else:
                    words[key] = (m.group(1), m.group(2), m.group(3), num)
    return list(words.values())


def glossary_and_cards():
    words = sorted(new_words(), key=lambda w: w[0].replace('`', '').lower())
    ok(len(words) >= 12, len(words))
    rows = [[f'**{t}**' + (f' ({e})' if e else ''), m, n] for t, e, m, n in words]
    md = ('# Chapter 2: Python revision 2: glossary\n\n*Chapter 2 · Practise and revise. Every word of the "New words" '
          f'lists of the chapter, {len(words)} in all, in alphabetical order, with the section that teaches it.*\n\n')
    write('glossary.md', md + table(['Word', 'Meaning', 'Section'], rows, 'llc'))
    cards = ''.join(f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{inline_html(t)}'
                    + (f' <small>({html.escape(e)})</small>' if e else '') + '</div>'
                    f'<div class="b">{inline_html(m)} ({n})</div></div>\n' for t, e, m, n in words)
    md = ('# Chapter 2: Python revision 2: flashcards\n\nClick a card to turn it over. Say the meaning aloud first, '
          'then check. Download the same cards for Anki or Quizlet: [ch02.csv](../../flashcards/ch02.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid '
          '#C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:'
          'none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>\n\n'
          '<div markdown="0">\n' + cards + '</div>\n')
    write('flashcards.md', md, foot=False)
    import csv as C
    path = ROOT / 'book' / 'flashcards' / 'ch02.csv'
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = C.writer(f)
        for t, e, m, n in words:
            w.writerow([t.replace('`', ''), re.sub(r'[*`]', '', m) + f' ({n})'])
    folder = path.parent
    rows = ''.join(f'| [{p.stem}.csv]({p.name}) | Chapter {int(p.stem[2:])} |\n' for p in sorted(folder.glob('ch*.csv')))
    (folder / 'index.md').write_text(
        '# Flashcards\n\nThe flashcards of every chapter, as files for Anki or Quizlet: one card a line, the word '
        'first, then its meaning and the section of the book. Each chapter\'s page of flashcards, which you click to '
        'turn over, is in the chapter\'s own pages.\n\n| File | Chapter |\n|---|---|\n' + rows, encoding='utf-8')
    return len(words)


def traps_table():
    m = re.search(r'Table: The errors of the correct-the-code questions, and the traps of this chapter\n\n(\|.*?)\n\n', MD, re.S)
    ok(m, 'errors')
    ok(m.group(1).count('\n') == 12, m.group(1).count('\n'))
    return m.group(1) + '\n\n'


def summary():
    secs = dict(sections())
    lines = []
    for num, text in sections():
        m = re.search(r'^\*\*In one line:\*\* (.+)$', text, re.M)
        if m:
            title = re.search(rf'^## {re.escape(num)} (.+)$', MD, re.M).group(1)
            lines.append([f'{num} {title}', m.group(1)])
    ok(len(lines) == 6, len(lines))
    ten = re.search(r'> \*\*Learn these by heart[^\n]*\n>\n> ::: columns[^\n]*\n(.*?)\n> :::', secs['end'], re.S)
    facts = [ln[2:] for ln in ten.group(1).split('\n') if ln.startswith('> - ')]
    ok(len(facts) == 10, facts)
    qmap = re.search(r'Table: Question map[^\n]*\n\n(\|.*?)\n\n', MD, re.S).group(1)
    md = ('# Chapter 2: Python revision 2: one-page summary\n\n*Chapter 2 · Practise and revise. The whole chapter on '
          'one page: the ten facts to learn by heart, the "In one line" sentence of every section, the errors and traps '
          'of the Spot-the-error table, and what the papers ask. All of it is the book\'s own text. At the end, the '
          'cheat sheets of the five Class XI chapters that this chapter revises.*\n\n'
          '## Ten facts for 1-mark answers\n\n' + '\n'.join(facts) + '\n\n'
          '## Every section in one line\n\n' + table(['Section', 'In one line'], lines) +
          '## Spot the error\n\n' + traps_table() +
          '## What the exam asks\n\n' + qmap + '\n\nThe stars: ★★★ asked in most papers, ★★ often, ★ sometimes.\n\n' + cheat_sheets())
    write('revise-one-page-summary.md', md, foot=False)


def bytes_page():
    out = []
    for num, text in sections():
        for m in re.finditer(r'^::: byte\n(.*?)\n:::', text, re.S | re.M):
            out.append((num, m.group(1).strip()))
    ok(len(out) == 8, len(out))
    md = ('# Chapter 2: Python revision 2: the Exam Bytes\n\n*Chapter 2 · Practise and revise. The Exam Bytes of the '
          'chapter in one place, and the Spot-the-error table: the errors the correct-the-code questions hide, and '
          'the traps of the 1-mark outputs. Read them the evening before the paper.*\n\n')
    for k, (num, text) in enumerate(out, 1):
        md += f'**{k}.** *({"the questions" if num == "end" else "section " + num})* ' + text + '\n\n'
    md += '## Spot the error\n\nCover the right-hand columns and correct each line yourself first.\n\n' + traps_table()
    write('revise-exam-bytes.md', md, foot=False)
    return len(out)


SELF = [  # thirty lines, as the eight at the start of the chapter: (code, the section to revise)
    ('print("Kurta"[1:4])', '2.1'), ('print("Kurta"[-2:])', '2.1'), ('print("Kurta"[::-1])', '2.1'),
    ('print("Kurta"[5:9])', '2.1'), ('print([1, 2, 3, 4, 5][::2])', '2.1'), ('print((7, 8, 9)[-1])', '2.1'),
    ('print("cap".upper())', '2.2'), ('print("a,b,,c".split(","))', '2.2'), ('print("Mango".find("g"))', '2.2'),
    ('print("S-M".partition("-"))', '2.2'), ('print("Tee Cap".title())', '2.2'),
    ('L = [1, 2]\nL.append([3])\nprint(L)', '2.3'), ('L = [1, 2]\nL.extend("ab")\nprint(L)', '2.3'),
    ('L = [5, 3, 9]\nprint(L.pop(0), L)', '2.3'), ('print(sorted([3, 1, 2]))', '2.3'),
    ('L = [1, 2, 3]\nM = L\nM.append(4)\nprint(L)', '2.3'),
    ('print(type((5,)))', '2.4'), ('t = (1, 2, 3)\nprint(t.index(3))', '2.4'), ('a, b = (4, 5)\nprint(b, a)', '2.4'),
    ('print(len(((1, 2), (3, 4))))', '2.4'),
    ('d = {"S": 1}\nd["M"] = 2\nprint(d)', '2.5'), ('d = {"S": 1}\nprint(d.get("L", 0))', '2.5'),
    ('d = {"a": 1, "b": 2}\nprint(list(d.keys()))', '2.5'), ('d = {"a": 1, "b": 2}\nprint(d.pop("a"), d)', '2.5'),
    ('print(len(dict.fromkeys("aab")))', '2.5'),
    ('import math\nprint(math.ceil(4.1))', '2.6'), ('import math\nprint(math.pow(2, 3))', '2.6'),
    ('from math import sqrt\nprint(sqrt(9))', '2.6'), ('import statistics\nprint(statistics.median([3, 1, 2, 8]))', '2.6'),
    ('import random\nprint(random.randrange(3, 4))', '2.6'),
]


def self_test():
    ok(len(SELF) == 30 and len({s for s, _ in SELF}) == 30)
    pre = re.search(r'Table: How much do you remember\? Eight lines[^\n]*\n\n(\|.*?)\n\n', MD, re.S).group(1)
    for src, _ in SELF:                      # none of the thirty is one of the eight printed
        ok(src.replace('\n', '; ') not in pre, src)
    md = ('# Chapter 2: Python revision 2: how much do you remember?\n\n*Chapter 2 · Practise and revise. Thirty '
          'lines in the form of the eight at the start of the chapter, four to six for each section. Write down what '
          'each prints, then open the answer. Each answer names the section to read again if you missed it.*\n\n'
          'Score yourself at the end: 26 or more right, go straight to the papers\' questions; 18 to 25, read the '
          'sections of the ones you missed; fewer, read the chapter again, slowly, with its figures.\n\n')
    for k, (src, sec) in enumerate(SELF, 1):
        body, msg = screen_of(src + '\n')
        ok(msg == '', src)
        empty = '' if body else 'An empty line: the slice is the empty string, `""`, and a slice never fails.\n'
        ok(body or src == 'print("Kurta"[5:9])', src)
        md += (f'**{k}.**\n\n```python\n{src}\n```\n\n' + fold(out_box(body) + '\n' + empty +
                                                               f'\nIf you missed it, read section {sec}.\n'))
    write('revise-self-test.md', md)
    return len(SELF)


NB = [('2.1', 'Positions'), ('2.1', 'Slices'), ('2.1', 'The same on a list and a tuple'),
      ('2.2', 'A string is immutable'), ('2.2', 'A method gives back a new string'), ('2.2', 'Four methods with a trap'),
      ('2.2', 'Build a new string'), ('2.3', 'Adding to a list'), ('2.3', 'Taking away from a list'),
      ('2.3', 'sort and sorted'), ('2.3', 'Copies and a nested list'), ('2.4', 'A tuple'), ('2.4', 'Two names on a tuple'),
      ('2.5', 'Reading a dictionary'), ('2.5', 'Count the sizes'), ('2.6', 'A lucky draw with a range that grows')]
MANY = '\n'.join([
    '# run the lucky draw 1000 times and count every output that came',
    'import random',
    'seen = {}',
    'for run in range(1000):',
    '    line = ""',
    '    coupons = ["FLAT10", "FLAT20", "FLAT30"]',
    '    for k in range(3):',
    '        pick = random.randint(0, k)',
    '        line = line + coupons[pick] + " "',
    '    seen[line] = seen.get(line, 0) + 1',
    'for line in sorted(seen):',
    '    print(line, seen[line])',
    'print(len(seen), "different outputs")'])


def code_cell(src, out, err=''):
    lines = src.split('\n')
    outs = []
    if out:
        outs.append({'name': 'stdout', 'output_type': 'stream', 'text': [ln + '\n' for ln in out.split('\n')]})
    if err:
        outs.append({'name': 'stderr', 'output_type': 'stream', 'text': [err + '\n']})
    return {'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': outs,
            'source': [ln + '\n' for ln in lines[:-1]] + [lines[-1]]}


def notebook():
    cells = [{'cell_type': 'markdown', 'metadata': {}, 'source': [
        '# Notebook 2: Python revision 2\n', '\n',
        'The programs of Chapter 2 of *Computer Science with Python, CBSE Class XII*: strings, lists, tuples, '
        'dictionaries and modules. Run each cell with the ▶ button (or Shift + Enter); then change a value and run it '
        'again. Each cell is a whole program, so the cells can be run in any order.\n']}]
    last = None
    for num, label in NB:
        src = block(label).rstrip('\n')
        if num != last:
            title = re.search(rf'^## {re.escape(num)} (.+)$', MD, re.M).group(1)
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'## {num} {title}\n']})
            last = num
        cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'**{label}**\n']})
        if 'random' in src:
            cells.append(code_cell(src, ''))       # its output changes from run to run: none is stored
            body, msg = screen_of(MANY + '\n')
            outs = {ln.rsplit(' ', 1)[0] for ln in body.split('\n')[:-1]}
            ok(msg == '' and len(outs) == 6 and all(o.startswith('FLAT10 ') for o in outs), body)
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [
                'Run the cell above a few times: the output changes. The cell below runs the same draw 1000 times '
                'and counts every output that came: there are only six, and every one starts with `FLAT10`, because '
                'at `k = 0` the only position is 0.\n']})
            cells.append(code_cell(MANY, ''))
            continue
        out, msg = screen_of(src)
        if label == 'A string is immutable':
            ok(msg.startswith('TypeError'), msg)   # the program shows the error on purpose
            out, err = '', msg
        else:
            ok(msg == '', (label, msg))
            err = ''
        cells.append(code_cell(src, out, err))
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python',
                                                      'name': 'python3'}, 'language_info': {'name': 'python'}},
          'nbformat': 4, 'nbformat_minor': 5}
    p = ROOT / 'notebooks' / 'ch02-python-revision-2.ipynb'
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('wrote', p.relative_to(ROOT))
    url = ('https://colab.research.google.com/github/ag999git/003-cbse-cs-class-12/blob/main/notebooks/'
           'ch02-python-revision-2.ipynb')
    md = ('# Chapter 2: Python revision 2: the Colab notebook\n\n*Chapter 2 · Try it. The programs of the chapter in '
          f'a notebook you can run in your browser: {len(NB)} programs, from section 2.1 to section 2.6, and the lucky '
          'draw run a thousand times.*\n\n'
          f'**[Open "Notebook 2: Python revision 2" in Colab]({url})**\n\n'
          'Colab runs Python on a computer of its own, so nothing needs to be installed. It asks you to sign in with a '
          'Google account; without one, download the notebook from the same page and open it in Jupyter, or copy each '
          'program into IDLE.\n\n**How to use it.** Run a cell, compare its output with the book, then change one '
          'value: another start, stop or step in a slice, another separator for `split()`, a list for `sort()` and '
          '`sorted()`, another key for `get()`. Predict the output before you run it. The program "A string is '
          'immutable" stops with a `TypeError` on purpose: that error is its lesson. The lucky draw gives another '
          'output each time; the cell after it runs the draw a thousand times and lists every output that came, '
          'which is the answer to a "possible outputs" question.\n\n'
          '| Section | Programs |\n|---|---|\n' +
          ''.join(f'| {num} | ' + ', '.join(lab for nn, lab in NB if nn == num) + ' |\n'
                  for num in dict.fromkeys(nn for nn, _ in NB)) + '\n')
    write('practice-colab-notebook.md', md, foot=False)
    return len(NB)


if __name__ == '__main__':
    g = glossary_and_cards()
    summary()
    b = bytes_page()
    s = self_test()
    n = notebook()
    print(g, 'words,', b, 'bytes,', s, 'self-test lines,', n, 'notebook programs;', checks[0], 'checks passed')
