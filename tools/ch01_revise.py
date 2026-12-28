"""Chapter 1 Python revision 1: the revise and practice pages (28 Dec 2026; online plan v1, section 7). Everything
printed is taken from the newest printed chapter (ch01-python-revision-1-vN.md), so the pages cannot disagree with it:
  glossary.md, flashcards.md, ../../flashcards/ch01.csv    the "New words" of every section
  revise-one-page-summary.md                                the ten facts, the nine "In one line", the twelve traps, the question map
  revise-exam-bytes.md                                      the Exam Bytes and the traps table
  revise-self-test.md                                       "How much do you remember?": thirty lines (O1-6)
  practice-colab-notebook.md, notebooks/ch01-python-revision-1.ipynb   the programs of the chapter, every cell run here
Run:  py -3.12 -X utf8 tools/ch01_revise.py   (from the repository folder)."""
import html
import json
import re

from ch01_common import MD, ROOT, block, checks, ok, write
from ch01_pagekit import c, cheat_sheets, fold, out_box, screen_of, table


def sections():
    parts = re.split(r'^## (1\.\d+) [^\n]*\n', MD, flags=re.M)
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
    ok(len(words) >= 25, len(words))
    # K1-2e (Anurag, 28 Dec 2026): the other names the Class XI book gives; no paper uses them, so online only
    also = {'implicit conversion': 'coercion', 'explicit conversion': 'type casting', 'logical error': 'semantic error',
            'block': 'suite'}
    keys = {t.strip('`').lower() for t, _, _, _ in words}
    ok(set(also) <= keys, set(also) - keys)
    rows = [[f'**{t}**' + (f' ({e})' if e else ''),
             m + (f' The Class XI book also calls it a *{also[t.strip("`").lower()]}*.'
                  if also.get(t.strip('`').lower()) in ('semantic error', 'suite') else
                  f' The Class XI book also calls it *{also[t.strip("`").lower()]}*.'
                  if t.strip('`').lower() in also else ''), n] for t, e, m, n in words]
    md = ('# Chapter 1: Python revision 1: glossary\n\n*Chapter 1 · Practise and revise. Every word of the "New words" '
          f'lists of the chapter, {len(words)} in all, in alphabetical order, with the section that teaches it.*\n\n')
    write('glossary.md', md + table(['Word', 'Meaning', 'Section'], rows, 'llc'))
    cards = ''.join(f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{inline_html(t)}'
                    + (f' <small>({html.escape(e)})</small>' if e else '') + '</div>'
                    f'<div class="b">{inline_html(m)} ({n})</div></div>\n' for t, e, m, n in words)
    md = ('# Chapter 1: Python revision 1: flashcards\n\nClick a card to turn it over. Say the meaning aloud first, '
          'then check. Download the same cards for Anki or Quizlet: [ch01.csv](../../flashcards/ch01.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid '
          '#C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:'
          'none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>\n\n'
          '<div markdown="0">\n' + cards + '</div>\n')
    write('flashcards.md', md, foot=False)
    import csv as C
    path = ROOT / 'book' / 'flashcards' / 'ch01.csv'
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
    m = re.search(r'Table: The twelve traps of the 1-mark outputs\n\n(\|.*?)\n\n', MD, re.S)
    ok(m, 'traps')
    ok(m.group(1).count('\n') == 13, m.group(1).count('\n'))
    return m.group(1) + '\n\n'


def summary():
    secs = dict(sections())
    lines = []
    for num, text in sections():
        m = re.search(r'^\*\*In one line:\*\* (.+)$', text, re.M)
        if m:
            title = re.search(rf'^## {re.escape(num)} (.+)$', MD, re.M).group(1)
            lines.append([f'{num} {title}', m.group(1)])
    ok(len(lines) == 9, len(lines))
    ten = re.search(r'> \*\*Learn these by heart[^\n]*\n>\n> ::: columns[^\n]*\n(.*?)\n> :::', secs['end'], re.S)
    facts = [ln[2:] for ln in ten.group(1).split('\n') if ln.startswith('> - ')]
    ok(len(facts) == 10, facts)
    qmap = re.search(r'Table: Question map[^\n]*\n\n(\|.*?)\n\n', MD, re.S).group(1)
    md = ('# Chapter 1: Python revision 1: one-page summary\n\n*Chapter 1 · Practise and revise. The whole chapter on '
          'one page: the ten facts to learn by heart, the "In one line" sentence of every section, the twelve traps of '
          'the 1-mark outputs, and what the papers ask. All of it is the book\'s own text. At the end, the cheat '
          'sheets of the six Class XI chapters that this chapter revises.*\n\n'
          '## Ten facts for 1-mark answers\n\n' + '\n'.join(facts) + '\n\n'
          '## Every section in one line\n\n' + table(['Section', 'In one line'], lines) +
          '## The twelve traps\n\n' + traps_table() +
          '## What the exam asks\n\n' + qmap + '\n\nThe stars: ★★★ asked in most papers, ★★ often, ★ sometimes.\n\n' + cheat_sheets())
    write('revise-one-page-summary.md', md, foot=False)


def bytes_page():
    out = []
    for num, text in sections():
        for m in re.finditer(r'^::: byte\n(.*?)\n:::', text, re.S | re.M):
            out.append((num, m.group(1).strip()))
    ok(len(out) == 2, len(out))
    md = ('# Chapter 1: Python revision 1: the Exam Bytes\n\n*Chapter 1 · Practise and revise. The Exam Bytes of the '
          'chapter in one place, and the traps table that every 1-mark output question hides one of. Read them the '
          'evening before the paper.*\n\n')
    for k, (num, text) in enumerate(out, 1):
        md += f'**{k}.** *(section {num})* ' + text + '\n\n'
    md += '## The twelve traps of the 1-mark outputs\n\nCover the last two columns and work out each example.\n\n' + traps_table()
    write('revise-exam-bytes.md', md, foot=False)
    return len(out)


SELF = [  # thirty lines, as the pre-test of 1.1: (code, the section to revise)
    ('print("Ab" * 3)', '1.5'), ('print(9 / 3)', '1.6'), ('print(-9 // 2)', '1.6'), ('print(-9 % 2)', '1.6'),
    ('print(3 ** 2 ** 2)', '1.7'), ('print(-4 ** 2)', '1.7'), ('print(0 or "x")', '1.6'), ('print(4 and 0)', '1.6'),
    ('print(bool("0"))', '1.5'), ('print(bool([]))', '1.5'), ('print(int(-3.9))', '1.5'), ('print(int("7") + 1)', '1.5'),
    ('print(type(5 > 2))', '1.5'), ('print(list(range(5, 0, -2)))', '1.9'), ('print(list(range(3, 3)))', '1.9'),
    ('print(len(range(0, 20, 5)))', '1.9'), ('print(1, 2, sep="")', '1.3'), ('print("A", end="")\nprint("B")', '1.3'),
    ('print(7 // 2 * 2 + 7 % 2)', '1.7'), ('print(2 + 3 * 4 > 13)', '1.7'), ('print(not 0 and 3)', '1.7'),
    ('print(5 == 5.0)', '1.6'), ('print("10" < "9")', '1.6'), ('a = [1]\nb = a\nb += [2]\nprint(a)', '1.4'),
    ('x = 5\ny = x\ny += 1\nprint(x)', '1.4'), ('s = "Cap"\nt = s.upper()\nprint(s)', '1.4'),
    ('print(10 / 4 == 10 // 4)', '1.6'), ('print(type(2 ** -1))', '1.5'), ('print(3 * "-" + "3")', '1.5'),
    ('n = 0\nfor k in range(4):\n    n += k\nprint(n)', '1.9'),
]


def self_test():
    ok(len(SELF) == 30 and len({s for s, _ in SELF}) == 30)
    md = ('# Chapter 1: Python revision 1: how much do you remember?\n\n*Chapter 1 · Practise and revise. Thirty '
          'lines in the form of the eight of section 1.1. Write down what each prints, then open the answer. Each '
          'answer names the section to read again if you missed it.*\n\n'
          'Score yourself at the end: 26 or more right, go straight to the papers\' questions; 18 to 25, read the '
          'sections of the ones you missed; fewer, read the chapter again, slowly, with its figures.\n\n')
    for k, (src, sec) in enumerate(SELF, 1):
        body, msg = screen_of(src + '\n')
        ok(msg == '', src)
        md += (f'**{k}.**\n\n```python\n{src}\n```\n\n' + fold(out_box(body) + f'\nIf you missed it, read section '
                                                               f'{sec}.\n'))
    write('revise-self-test.md', md)
    return len(SELF)


NB = [('1.3', 'sep and end'), ('1.3', 'input() gives a string'), ('1.4', 'Two names for one list'),
      ('1.4', 'A new price, a new object'), ('1.4', 'is and =='), ('1.4', 'A copy'), ('1.5', 'Implicit conversion'),
      ('1.5', 'Explicit conversion'), ('1.6', 'Floor division and remainder'), ('1.6', 'and and or give back an operand'),
      ('1.6', 'Augmented assignment'), ('1.8', 'Delivery charge'), ('1.8', 'Nested if'), ('1.9', 'for over a list'),
      ('1.9', 'while until 50 points'), ('1.9', 'break'), ('1.9', 'continue'), ('1.9', 'Nested loops'),
      ('1.9', 'Sum of digits')]


def notebook():
    cells = [{'cell_type': 'markdown', 'metadata': {}, 'source': [
        '# Notebook 1: Python revision 1\n', '\n',
        'The programs of Chapter 1 of *Computer Science with Python, CBSE Class XII*. Run each cell with the ▶ button '
        '(or Shift + Enter); then change a value and run it again. Each cell is a whole program, so the cells can be '
        'run in any order.\n']}]
    last = None
    for num, label in NB:
        src = block(label).rstrip('\n')
        if num != last:
            title = re.search(rf'^## {re.escape(num)} (.+)$', MD, re.M).group(1)
            cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'## {num} {title}\n']})
            last = num
        cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': [f'**{label}**\n']})
        out, msg = screen_of(src, typed=('3',)) if 'input(' in src else screen_of(src)
        ok(msg == '', (label, msg))
        lines = src.split('\n')
        cells.append({'cell_type': 'code', 'execution_count': None, 'metadata': {},
                      'outputs': [{'name': 'stdout', 'output_type': 'stream',
                                   'text': [ln + '\n' for ln in out.split('\n')]}] if out else [],
                      'source': [ln + '\n' for ln in lines[:-1]] + [lines[-1]]})
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python',
                                                      'name': 'python3'}, 'language_info': {'name': 'python'}},
          'nbformat': 4, 'nbformat_minor': 5}
    p = ROOT / 'notebooks' / 'ch01-python-revision-1.ipynb'
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print('wrote', p.relative_to(ROOT))
    url = ('https://colab.research.google.com/github/ag999git/003-cbse-cs-class-12/blob/main/notebooks/'
           'ch01-python-revision-1.ipynb')
    md = ('# Chapter 1: Python revision 1: the Colab notebook\n\n*Chapter 1 · Try it. The programs of the chapter in '
          f'a notebook you can run in your browser: {len(NB)} programs, from section 1.3 to section 1.9.*\n\n'
          f'**[Open "Notebook 1: Python revision 1" in Colab]({url})**\n\n'
          'Colab runs Python on a computer of its own, so nothing needs to be installed. It asks you to sign in with a '
          'Google account; without one, download the notebook from the same page and open it in Jupyter, or copy each '
          'program into IDLE.\n\n**How to use it.** Run a cell, compare its output with the book, then change one '
          'value: another `sep`, a negative number for `//`, a bill of ₹999 or ₹1000 for the delivery program, another '
          'number for the digits. Predict the output before you run it. The `input()` program asks for a number: type '
          'one when the box appears.\n\n'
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
