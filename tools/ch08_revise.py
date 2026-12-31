"""Chapter 8 online: the one-page summary and 30 flashcards (31 Dec 2026; online plan section 5). Nothing new to learn: only what the
printed chapter has; the meanings and tables are taken from its text.
Run:  py -3.12 -X utf8 tools/ch08_revise.py   (from the repository folder).   --list  also rewrites book/flashcards/index.md, which every chapter shares."""
import csv
import html
import re
import sys

from ch08_common import MD, ROOT, checks, fig, ok, table, write

SECS = re.findall(r'^## (8\.\d+) ([^\n]+)\n(.*?)(?=^## )', MD, re.S | re.M)
ok([s[0] for s in SECS] == [f'8.{i}' for i in range(1, 10)])
WANT = ['LAN', 'WAN', 'ISP', 'ARPANET', 'NSFNET', 'Protocol', 'Bandwidth', 'Data transfer rate', 'IP address', 'MAC address', 'Circuit switching', 'Packet switching', 'Interference', 'Line of sight',
        'Ethernet card', 'RJ45', 'Wi-Fi card', 'Modem', 'Repeater', 'Hub', 'Switch', 'Router', 'Gateway']
# question, answer, section, words that must stand in that section of the book
FACTS = [
    ('Name the five components of data communication', 'Sender, receiver, message, medium, protocol', '8.3', ['**Sender.**', '**Receiver.**', '**Message.**', '**Medium.**', '**Protocol.**']),
    ('How long does a file take? The two steps', '1. Change the bytes to bits: × 8. 2. Divide by the data transfer rate', '8.4', ['Change bytes to bits', 'Divide by the rate']),
    ('When is an IPv4 address valid?', 'When it has exactly four numbers, each from 0 to 255', '8.5', ['exactly **four** numbers', 'from **0 to 255**']),
    ('The three wired media, from the cheapest to the most expensive', 'Twisted pair, coaxial cable, optical fibre', '8.7', ['| Cost | lowest | more | highest |']),
    ('The three wireless media, from the lowest frequency to the highest', 'Radio waves, microwaves, infrared', '8.8', ['| Frequency | 3 kHz to 1 GHz | 1 GHz to 300 GHz | 300 GHz to 400 THz |']),
    ('Which waves need no line of sight?', 'Radio waves: they go out in all directions', '8.8', ['| Line of sight | **not needed** | needed | needed |']),
    ('A copper cable is longer than 100 metres. What does it need?', 'A repeater', '8.9', ['about **100 metres**']),
]


def words():
    found = {}
    for num, _, text in SECS:
        m = re.search(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S)
        for w, more, meaning in re.findall(r'^- \*\*(.+?)\*\*( \([^)]*\))?: (.+)$', m[1], re.M):
            found[w] = (w + more, meaning.replace('**', '').rstrip('.'), num)
    ok(len(found) == 41, len(found))
    return [found[w] for w in WANT]


def cards():
    book = {n: x for n, _, x in SECS}
    for _, _, n, proof in FACTS:
        ok(all(p in book[n] for p in proof), (n, proof))
    ws = words()
    e = html.escape
    card = lambda f, b, n: f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{e(f)}</div><div class="b">{e(b)}. ({n})</div></div>\n'
    write('flashcards.md', '# Chapter 8: Computer networks 1: flashcards\n\nClick a card to turn it over. Say your answer aloud first, then check. Download the same cards '
          'for Anki or Quizlet: [ch08.csv](../../flashcards/ch08.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;'
          'cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}</style>\n\n'
          f'## The words: {len(ws)} cards\n\n<div markdown="0">\n' + ''.join(card(*w) for w in ws)
          + f'</div>\n\n## Quick facts: {len(FACTS)} cards\n\n<div markdown="0">\n' + ''.join(card(*f[:3]) for f in FACTS)
          + '</div>\n\n## The words in a list\n\n' + table(['Word', 'Meaning', 'Section'], [[f'**{w}**', m, n] for w, m, n in ws], 'llc'))
    folder = ROOT / 'book' / 'flashcards'
    with open(folder / 'ch08.csv', 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows([w, f'{m} ({n})'] for w, m, n in ws + [x[:3] for x in FACTS])
    if '--list' in sys.argv:
        p = folder / 'index.md'
        t = p.read_text(encoding='utf-8').split('|---|---|\n')[0] + '|---|---|\n'
        p.write_text(t + ''.join(f'| [{c.stem}.csv]({c.name}) | Chapter {int(c.stem[2:])} |\n' for c in sorted(folder.glob('ch*.csv'))), encoding='utf-8', newline='\n')
    ok(len(ws) + len(FACTS) == 30)


def tab(title):
    m = re.search(rf'^Table: {re.escape(title)}\n\n(\|.*?)(?=\n\n|\Z)', MD, re.S | re.M)
    ok(m, title)
    return m[1].strip() + '\n\n'


def summary():
    lines = [[f'{n} {t}', re.search(r'^\*\*In one line:\*\* (.+)$', x, re.M)[1]] for n, t, x in SECS]
    b = MD.split('> **Learn these by heart: ten points for 1-mark answers**')[1].split('**Five expansions')[0]
    ten = re.findall(r'^> - (.+)$', b, re.M)
    ok(len(ten) == 10, ten)
    five = re.search(r'^\*\*Five expansions to know:\*\* (.+)$', MD, re.M)[1]
    figs = re.findall(r'!\[[^\]]*\]\(images/([^)]+)\)', MD)
    jo = 'c08-journey-v1.png'
    write('revise-one-page-summary.md', '# Chapter 8: Computer networks 1: one-page summary\n\n*Chapter 8 · Practise and revise. The whole chapter on one page, in the book\'s own words. '
          'Read it the evening before the paper.*\n\n## Learn these by heart: ten points\n\n' + ''.join(f'- {x}\n' for x in ten) + f'\n**Five expansions:** {five}\n\n'
          '## The journey in seven stops\n\n' + fig(jo, 'The journey of the photo from Alice to Bob in seven stops', f'Figure 8.{figs.index(jo) + 1} of the book.') + tab('What happens at the seven stops')
          + '## The nine devices\n\n' + tab('The nine devices, and the words that give them away in a question')
          + '## The two switching techniques\n\n' + tab('Circuit switching and packet switching')
          + '## The six media\n\n' + tab('The three wired media compared (typical values)') + tab('The three wireless media compared')
          + '## Do not mix them up\n\n' + tab('Eight pairs and the difference between them') + '## Every section in one line\n\n' + table(['Section', 'In one line'], lines))


if __name__ == '__main__':
    cards()
    summary()
    print('30 cards;', checks[0], 'checks passed')
