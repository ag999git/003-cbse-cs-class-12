"""Chapter 9 online: the one-page summary and 32 flashcards (31 Dec 2026; online plan section 5). Nothing new to learn: only what the
printed chapter has; the meanings and tables are taken from its text.
Run:  py -3.12 -X utf8 tools/ch09_revise.py   (from the repository folder).   --list  also rewrites book/flashcards/index.md, which every chapter shares."""
import csv
import html
import re
import sys

from ch09_common import MD, ROOT, checks, fig, ok, table, write

SECS = re.findall(r'^## (9\.\d+) ([^\n]+)\n(.*?)(?=^## )', MD, re.S | re.M)
ok([s[0] for s in SECS] == [f'9.{i}' for i in range(1, 6)])
WANT = ['PAN', 'LAN', 'MAN', 'WAN', 'Topology', 'Bus', 'Backbone', 'Star', 'Tree', 'WWW', 'Website', 'Web browser', 'Web server', 'Web hosting', 'URL', 'Domain name', 'HTML', 'XML']
# question, answer, section, words that must stand in that section of the book
FACTS = [
    ('Which part of a bus, a star and a tree is the weak point?', 'Bus: the main cable. Star: the switch. Tree: the main cable (backbone)', '9.2', ['| main cable broken: nothing |', 'switch failed: nothing |', 'backbone broken: each group by itself |']),
    ('What does a DNS server do?', 'It turns the domain name into the IP address', '9.4', ['turns the name into the number']),
    ('Which two parts come in every case study?', 'The block for the server and the cable layout', '9.5', ['| The block for the server | 10 |', '| The cable layout | 10 |']),
    ('Which block gets the server?', 'The one with the most computers. Always write this reason', '9.5', ['look for the most computers', 'Always write the reason']),
    ('Where is a repeater needed?', 'On each line of your drawing that is a copper cable longer than 100 m', '9.5', ['on each drawn line longer than 100 m', 'In an ordinary copper cable']),
]


def protocols():
    """the nine protocols, from the table of 9.3"""
    rows = re.findall(r'^\| \*\*(.+?)\*\* \| (.+?) \| (.+?) \|$', tab('The nine protocols: full form and job'), re.M)
    ok(len(rows) == 9, rows)
    own = {'HTTPS': 'brings web pages, but encrypted', 'TCP/IP': 'TCP puts the packets in order, IP finds the address'}   # a card stands alone
    ok(dict((r[0], r[2]) for r in rows)['HTTPS'] == 'the same, but encrypted')
    return [(f'{n}: what is its job?', job[0].upper() + job[1:], '9.3') if full.startswith('*') else (f'{n}: full form and job?', f'{full}: {own.get(n, job)}', '9.3') for n, full, job in rows]


def words():
    found = {}
    for num, _, text in SECS:
        m = re.search(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S)
        for w, more, meaning in re.findall(r'^- \*\*(.+?)\*\*( \([^)]*\))?: (.+)$', m[1], re.M):
            found[w] = (w + more, meaning.replace('**', '').replace('`', '').rstrip('.'), num)
    ok(len(found) == 25, len(found))
    return [found[w] for w in WANT]


def cards():
    book = {n: x.replace('\u00a0', ' ') for n, _, x in SECS}
    for _, _, n, proof in FACTS:
        ok(all(p in book[n] for p in proof), (n, proof))
    ws, ps = words(), protocols()
    e = html.escape
    card = lambda f, b, n: f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{e(f)}</div><div class="b">{e(b)}. ({n})</div></div>\n'
    write('flashcards.md', '# Chapter 9: Computer networks 2: flashcards\n\nClick a card to turn it over. Say your answer aloud first, then check. Download the same cards '
          'for Anki or Quizlet: [ch09.csv](../../flashcards/ch09.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;'
          'cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}</style>\n\n'
          f'## The words: {len(ws)} cards\n\n<div markdown="0">\n' + ''.join(card(*w) for w in ws)
          + f'</div>\n\n## The protocols: {len(ps)} cards\n\n<div markdown="0">\n' + ''.join(card(*p) for p in ps)
          + f'</div>\n\n## Quick facts: {len(FACTS)} cards\n\n<div markdown="0">\n' + ''.join(card(*f[:3]) for f in FACTS)
          + '</div>\n\n## The words in a list\n\n' + table(['Word', 'Meaning', 'Section'], [[f'**{w}**', m, n] for w, m, n in ws], 'llc'))
    folder = ROOT / 'book' / 'flashcards'
    with open(folder / 'ch09.csv', 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows([w, f'{m} ({n})'] for w, m, n in ws + ps + [x[:3] for x in FACTS])
    if '--list' in sys.argv:
        p = folder / 'index.md'
        t = p.read_text(encoding='utf-8').split('|---|---|\n')[0] + '|---|---|\n'
        p.write_text(t + ''.join(f'| [{c.stem}.csv]({c.name}) | Chapter {int(c.stem[2:])} |\n' for c in sorted(folder.glob('ch*.csv'))), encoding='utf-8', newline='\n')
    ok(len(ws) + len(ps) + len(FACTS) == 32)


def tab(title):
    m = re.search(rf'^Table: {re.escape(title)}\n\n(\|.*?)(?=\n\n|\Z)', MD, re.S | re.M)
    ok(m, title)
    return m[1].strip() + '\n\n'


def summary():
    lines = [[f'{n} {t}', re.search(r'^\*\*In one line:\*\* (.+)$', x, re.M)[1]] for n, t, x in SECS]
    b = MD.split('> **Learn these by heart: ten points for 1-mark and 2-mark answers**')[1].split('**The case study on one card.**')[0]
    ten = re.findall(r'^> - (.+)$', b, re.M)
    ok(len(ten) == 10, ten)
    figs = re.findall(r'!\[[^\]]*\]\(images/([^)]+)\)', MD)
    whole = 'c09-whole-v2.png'
    write('revise-one-page-summary.md', '# Chapter 9: Computer networks 2: one-page summary\n\n*Chapter 9 · Practise and revise. The whole chapter on one page, in the book\'s own words. '
          'Read it the evening before the paper.*\n\n## Learn these by heart: ten points\n\n' + ''.join(f'- {x}\n' for x in ten)
          + '\n## The nine protocols\n\n' + tab('The nine protocols: full form and job') + tab('Words in the question and the protocol they mean')
          + '## The case study on one card\n\n' + tab('Five steps, five marks')
          + '## The four types and the three topologies\n\n' + tab('The four types compared') + tab('Advantages and disadvantages of the three topologies')
          + '## HTML and XML\n\n' + tab('HTML and XML') + '## Do not mix them up\n\n' + tab('Eight pairs and the difference between them')
          + '## The chapter in one picture\n\n' + fig(whole, 'The network of the brand in six places', f'Figure 9.{figs.index(whole) + 1} of the book.') + tab('What to say at the six places')
          + '## Every section in one line\n\n' + table(['Section', 'In one line'], lines))


if __name__ == '__main__':
    cards()
    summary()
    print('32 cards;', checks[0], 'checks passed')
