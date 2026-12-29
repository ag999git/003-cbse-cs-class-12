"""Chapter 12 online: the one-page summary and 25 flashcards (29 Dec 2026; online plan section 4). Nothing new to learn: only what the printed
chapter has. Every command on a card is run in MySQL here.     Run:  py -3.12 -X utf8 tools/ch12_revise.py   (from the repository folder).
--list  also rewrites book/flashcards/index.md, a file that every chapter shares."""
import csv
import html
import re
import sys

from ch12_common import MD, ROOT, Server, checks, fig, ok, table, write

SECS = re.findall(r'^## (12\.\d+) ([^\n]+)\n(.*?)(?=^## )', MD, re.S | re.M)
ok([s[0] for s in SECS] == [f'12.{i}' for i in range(1, 8)])
# the question, the answer, the section, how it is tested in MySQL (None: words)
CMDS = [
    ('Show the highest price in PRODUCT', 'SELECT MAX(Price) FROM PRODUCT;', '12.1', '{}'), ('How many rows has CUSTOMER?', 'SELECT COUNT(*) FROM CUSTOMER;', '12.1', '{}'),
    ('How many customers have given an e-mail address?', 'SELECT COUNT(Email) FROM CUSTOMER;', '12.1', '{}'), ('In how many different cities do the customers live?', 'SELECT COUNT(DISTINCT City) FROM CUSTOMER;', '12.1', '{}'),
    ('Show the number of products in each category', 'SELECT Category, COUNT(*) FROM PRODUCT GROUP BY Category;', '12.2', '{}'), ('Show how many pieces of each product code were ordered', 'SELECT PCode, SUM(Qty) FROM ORDERS GROUP BY PCode;', '12.2', '{}'),
    ('Keep only the groups with more than one row', 'HAVING COUNT(*) > 1', '12.3', 'SELECT City FROM CUSTOMER GROUP BY City {};'), ('The order of the six clauses', 'SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY', '12.3', None),
    ('Show the cartesian product of CUSTOMER and ORDERS', 'SELECT * FROM CUSTOMER, ORDERS;', '12.4', '{}'), ('The size of a cartesian product', 'Rows are multiplied, columns are added', '12.4', None),
    ('The join condition for CUSTOMER and ORDERS', 'WHERE CUSTOMER.CustID = ORDERS.CustID', '12.5', 'SELECT Name FROM CUSTOMER, ORDERS {};'), ('The same join, with the short names C and O', 'FROM CUSTOMER C, ORDERS O WHERE C.CustID = O.CustID', '12.5', 'SELECT Name {};'),
    ('The same join, written with JOIN', 'FROM CUSTOMER C JOIN ORDERS O ON C.CustID = O.CustID', '12.5', 'SELECT Name {};'), ('The natural join of CUSTOMER and ORDERS', 'FROM CUSTOMER NATURAL JOIN ORDERS', '12.6', 'SELECT Name {};'),
    ('How often does SELECT * show the common column?', 'Equi-join: twice. Natural join: once', '12.6', None),
]


def words():
    out = []
    for num, _, text in SECS:
        m = re.search(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S)
        for w, extra, meaning in re.findall(r'^- \*\*(.+?)\*\*([^:]*): (.+)$', m[1] if m else '', re.M):
            out.append((w + extra, re.sub(r'\*\*', '', meaning).rstrip('.'), num))
    ok(len(out) == 10, len(out))
    return out


def test():
    with Server() as srv:
        srv.fresh()
        for _, q, _, how in CMDS:
            if how:
                kind, out = srv.go_on(how.format(q))
                ok(kind == 'output', (q, out))


def cards():
    md = lambda s: html.escape(re.sub(r'`', '', s))
    card = lambda f, b, n, code: f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{md(f)}</div><div class="b">' + (f'<code>{md(b)}</code>' if code else md(b) + '.') + f' ({n})</div></div>\n'
    ws = words()
    write('flashcards.md', '# Chapter 12: SQL 2: flashcards\n\nClick a card to turn it over. Say your answer aloud first, then check. Download the same cards '
          'for Anki or Quizlet: [ch12.csv](../../flashcards/ch12.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;'
          'cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}'
          '.md-typeset .fc code{background:#fff;color:#262626;white-space:normal;overflow-wrap:anywhere}</style>\n\n'
          f'## The queries: {len(CMDS)} cards\n\n<div markdown="0">\n' + ''.join(card(q, a, n, how) for q, a, n, how in CMDS) + f'</div>\n\n## The new words: {len(ws)} cards\n\n<div markdown="0">\n'
          + ''.join(card(*w, False) for w in ws) + '</div>\n\n## The words in a list\n\n' + table(['Word', 'Meaning', 'Section'], [[f'**{w}**', m, n] for w, m, n in ws], 'llc'), foot=False)
    folder = ROOT / 'book' / 'flashcards'
    with open(folder / 'ch12.csv', 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows([w, f'{re.sub("`", "", m)} ({n})'] for w, m, n in [c[:3] for c in CMDS] + ws)
    if '--list' in sys.argv:
        p = folder / 'index.md'
        t = p.read_text(encoding='utf-8').split('|---|---|\n')[0] + '|---|---|\n'
        p.write_text(t + ''.join(f'| [{c.stem}.csv]({c.name}) | Chapter {int(c.stem[2:])} |\n' for c in sorted(folder.glob('ch*.csv'))), encoding='utf-8', newline='\n')
    ok(len(CMDS) + len(ws) == 25)
    return 25


def part(caption):
    m = re.search(r'Table: ' + re.escape(caption) + r'[^\n]*\n\n(\|.*?)\n\n', MD + '\n\n', re.S)
    ok(m, caption)
    return m[1] + '\n\n'


def summary():
    lines = [[f'{n} {t}', re.search(r'^\*\*In one line:\*\* (.+)$', x, re.M)[1]] for n, t, x in SECS]
    heart = [l[2:] for l in MD.split('**Learn these by heart**')[1].split('**Do not mix them up.**')[0].split('\n') if l.startswith('> - ')]
    three = [l[2:] for l in MD.split('**Three questions before you write**')[1].split('::: columns')[0].split('\n') if l.startswith('> - ')]
    ok(len(heart) == 7 and len(three) == 3, (len(heart), len(three)))
    write('revise-one-page-summary.md', '# Chapter 12: SQL 2: one-page summary\n\n*Chapter 12 · Practise and revise. The whole chapter on one page, in the book\'s own words. '
          'Read it the evening before the paper.*\n\n## Learn these by heart\n\n' + '\n'.join(heart) + '\n\n## Map 1: the order of the clauses\n\n'
          + fig('c12-order-v1.png', 'The order in which MySQL works out a query with WHERE, GROUP BY, HAVING and ORDER BY', 'You write `SELECT` first, but MySQL works it out almost last (Figure 12.2 of the book).')
          + '## Map 2: three ways to put two tables together\n\n' + part('Three ways to put two tables together') + '## Two tables: three questions before you write\n\n' + '\n'.join(three)
          + '\n\n## Do not mix them up\n\n' + part('Pairs that look alike') + '## Every section in one line\n\n' + table(['Section', 'In one line'], lines), foot=False)


if __name__ == '__main__':
    test()
    n = cards()
    summary()
    print(n, 'cards;', checks[0], 'checks passed')
