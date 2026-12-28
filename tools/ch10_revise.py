"""Chapter 10 online: the summary, and the flashcards with the glossary (28 Dec 2026; online plan, sections 2 and 6). All of it is
taken from the newest printed chapter, so the pages cannot disagree with it.
Run:  py -3.12 -X utf8 tools/ch10_revise.py   (from the repository folder).
--list  also rewrites book/flashcards/index.md, a file that every chapter shares: only when the branch is joined to main."""
import csv
import html
import re
import sys

from ch10_common import MD, ROOT, checks, ok, table, write

SECS = re.findall(r'^## (10\.\d) ([^\n]+)\n(.*?)(?=^## )', MD, re.S | re.M)
ok([s[0] for s in SECS] == ['10.1', '10.2', '10.3', '10.4'])
# words the chapter explains in its text, outside the "New words" lists: (word, meaning, section, words that must be in the chapter)
EXTRA = [
    ('SQL (Structured Query Language)', 'the language in which you ask a DBMS for what you want', '10.1', '**SQL** (Structured Query Language)'),
    ('Schema', 'the design of a database: its tables, their columns, the kind of value each holds, and the links', '10.1', 'The **schema** is its design'),
    ('State (or instance)', 'the data in a database at one moment', '10.1', 'The **state** (or **instance**) is the data in it at one moment'),
    ('Data dictionary', 'the description of the schema that the DBMS keeps for its own use', '10.1', 'called the **data dictionary**'),
    ('Relational DBMS (RDBMS)', 'the software that looks after a database of tables; MySQL is one', '10.2', '**relational DBMS** (RDBMS)'),
    ('Composite key', 'a primary key made of two or more attributes', '10.3', 'A primary key made of two or more attributes is called a **composite key**'),
]


def words():
    out = []
    for num, _, text in SECS:
        m = re.search(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S)
        for w, extra, meaning in re.findall(r'^- \*\*(.+?)\*\*(?: \(([^)]*)\))?: (.+)$', m.group(1) if m else '', re.M):
            out.append((w + (f' ({extra})' if extra else ''), meaning.rstrip('.'), num))
    ok(len(out) == 4 + 7 + 4, len(out))
    for w, meaning, num, proof in EXTRA:
        ok(proof in MD, w)
        out.append((w, meaning, num))
    return sorted(out, key=lambda x: x[0].lower())


def cards():
    ws = words()
    div = ''.join(f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{html.escape(w)}</div><div class="b">{html.escape(m)}. ({n})</div></div>\n' for w, m, n in ws)
    write('flashcards.md', '# Chapter 10: Database concepts: flashcards and glossary\n\nClick a card to turn it over. Say the meaning aloud first, then check. Download the '
          'same cards for Anki or Quizlet: [ch10.csv](../../flashcards/ch10.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;'
          'cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>\n\n'
          '<div markdown="0">\n' + div + f'</div>\n\n## Glossary\n\nThe same {len(ws)} words in alphabetical order, with the section that teaches each.\n\n'
          + table(['Word', 'Meaning', 'Section'], [[f'**{w}**', m, n] for w, m, n in ws], 'llc'))
    folder = ROOT / 'book' / 'flashcards'
    with open(folder / 'ch10.csv', 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows([w, f'{m} ({n})'] for w, m, n in ws)
    if '--list' in sys.argv:
        p = folder / 'index.md'
        t = p.read_text(encoding='utf-8').split('|---|---|\n')[0] + '|---|---|\n'
        p.write_text(t + ''.join(f'| [{c.stem}.csv]({c.name}) | Chapter {int(c.stem[2:])} |\n' for c in sorted(folder.glob('ch*.csv'))), encoding='utf-8')
    return len(ws)


def part(caption):
    m = re.search(r'Table: ' + caption + r'[^\n]*\n\n(\|.*?)\n\n', MD, re.S)
    ok(m, caption)
    return m.group(1) + '\n\n'


def summary():
    lines = [[f'{n} {t}', re.search(r'^\*\*In one line:\*\* (.+)$', x, re.M).group(1)] for n, t, x in SECS]
    ten = [l[2:] for l in MD.split('Learn these by heart')[1].split('\n') if l.startswith('> - ')]
    ok(len(ten) == 10, len(ten))
    byte = [b for b in re.findall(r'^::: byte\n(.*?)\n:::', MD, re.S | re.M)]
    ok(len(byte) == 4, len(byte))
    write('revise-one-page-summary.md', '# Chapter 10: Database concepts: one-page summary\n\n*Chapter 10 · Practise and revise. The whole chapter on one page, in the book\'s '
          'own words. Read it the evening before the paper.*\n\n## Ten points for 1-mark answers\n\n' + '\n'.join(ten) + '\n\n## Every section in one line\n\n'
          + table(['Section', 'In one line'], lines) + '## The four keys\n\n' + part('The four keys compared') + '## What each change does\n\n' + part('What each change does')
          + '## Wrong sentences and right ones\n\n' + part('Wrong sentences') + '## The four Exam Bytes\n\n' + ''.join(f'- {b.strip()}\n' for b in byte))


if __name__ == '__main__':
    n = cards()
    summary()
    print(n, 'cards;', checks[0], 'checks passed')
