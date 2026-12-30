"""Chapter 13 online: the one-page summary and 25 flashcards (30 Dec 2026; online plan section 5). Nothing new to learn: only what the printed
chapter has. The lines of code on the cards are put together to programs and run here.
Run:  py -3.12 -X utf8 tools/ch13_revise.py   (from the repository folder).   --list  also rewrites book/flashcards/index.md, which every chapter shares."""
import csv
import html
import re
import sys

from ch13_common import MD, ROOT, Server, checks, fig, ok, run, table, write

SECS = re.findall(r'^## (13\.\d+) ([^\n]+)\n(.*?)(?=^## )', MD, re.S | re.M)
ok([s[0] for s in SECS] == [f'13.{i}' for i in range(1, 7)])
# the question, the answer, the section, is it code?
CMDS = [
    ('Step 1: import the connector', 'import mysql.connector', '13.1', 1),
    ('What do you type to install the connector?', 'pip install mysql-connector-python', '13.1', 1),
    ('Step 2: connect to the database Store', 'con = mysql.connector.connect(host="localhost", user="root", password="your_password", database="Store")', '13.2', 1),
    ('Step 3: make the cursor', 'cur = con.cursor()', '13.2', 1),
    ('Step 8: end the connection', 'con.close()', '13.2', 1),
    ('Send the query to MySQL', 'cur.execute(query)', '13.3', 1),
    ('Bring all the rows', 'rows = cur.fetchall()', '13.3', 1),
    ('Bring one row', 'row = cur.fetchone()', '13.3', 1),
    ('No row is left: what do fetchone() and fetchall() give?', 'fetchone() gives None; fetchall() gives an empty list, []', '13.3', 0),
    ('Make the changes permanent', 'con.commit()', '13.4', 1),
    ('How many rows did my UPDATE change?', 'cur.rowcount', '13.4', 1),
    ('Send a query with one %s; the value is in city', 'cur.execute(query, (city,))', '13.5', 1),
    ('Send a query with one {}; the value is in city', 'cur.execute(query.format(city))', '13.5', 1),
    ('Quotes round the mark of a text: with %s? With {}?', 'With %s never; with {} always', '13.5', 0),
    ('Catch what MySQL refuses', 'except mysql.connector.Error:', '13.6', 1),
]


def words():
    out = []
    for num, _, text in SECS:
        m = re.search(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S)
        for w, meaning in re.findall(r'^- \*\*(.+?)\*\*: (.+)$', m[1] if m else '', re.M):
            out.append((w.replace('`', ''), meaning.replace('**', '').rstrip('.'), num))
    ok(len(out) == 10, out)
    return out


def test():
    c = [a for _, a, _, is_code in CMDS if is_code]
    imp, _, con, cur, close, exe, rows, row, commit, count, pct, brace, exc = c
    start = f'{imp}\n{con}\n{cur}\n'
    with Server() as srv:
        srv.fresh()
        sel = 'query = "SELECT * FROM CUSTOMER WHERE City = {}"\ncity = "Pune"\n'
        ok(run(f'{start}query = "SELECT * FROM PRODUCT"\n{exe}\n{row}\nprint(row[0])\n{rows}\nprint(len(rows))\nprint(cur.fetchone(), cur.fetchall())\n{close}') == ['P201', '5', 'None []'])
        a = run(start + sel.replace('{}', '%s') + pct + '\nprint(cur.fetchall())')
        b = run(start + sel.replace('{}', "'{}'") + brace + '\nprint(cur.fetchall())')
        ok(a == b and len(a[0]) > 5, (a, b))
        ok(run(f'{start}try:\n    cur.execute("SELECT * FROM NOTHING")\n{exc}\n    print("caught")') == ['caught'])
        ok(run(f'{start}cur.execute("UPDATE PRODUCT SET Price = Price + 1")\n{commit}\nprint({count})', changes=True) == ['6'])


def cards():
    md = lambda s: html.escape(re.sub(r'`', '', s))
    card = lambda f, b, n, code: f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{md(f)}</div><div class="b">' + (f'<code>{md(b)}</code>' if code else md(b) + '.') + f' ({n})</div></div>\n'
    ws = words()
    write('flashcards.md', '# Chapter 13: Python with MySQL: flashcards\n\nClick a card to turn it over. Say your answer aloud first, then check. Download the same cards '
          'for Anki or Quizlet: [ch13.csv](../../flashcards/ch13.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;'
          'cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}'
          '.md-typeset .fc code{background:#fff;color:#262626;white-space:normal;overflow-wrap:anywhere}</style>\n\n'
          f'## The lines of a program: {len(CMDS)} cards\n\n<div markdown="0">\n' + ''.join(card(*c) for c in CMDS) + f'</div>\n\n## The new words: {len(ws)} cards\n\n<div markdown="0">\n'
          + ''.join(card(*w, False) for w in ws) + '</div>\n\n## The words in a list\n\n' + table(['Word', 'Meaning', 'Section'], [[f'**{w}**', m, n] for w, m, n in ws], 'llc'), foot=False)
    folder = ROOT / 'book' / 'flashcards'
    with open(folder / 'ch13.csv', 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows([w, f'{re.sub("`", "", m)} ({n})'] for w, m, n in [c[:3] for c in CMDS] + ws)
    if '--list' in sys.argv:
        p = folder / 'index.md'
        t = p.read_text(encoding='utf-8').split('|---|---|\n')[0] + '|---|---|\n'
        p.write_text(t + ''.join(f'| [{c.stem}.csv]({c.name}) | Chapter {int(c.stem[2:])} |\n' for c in sorted(folder.glob('ch*.csv'))), encoding='utf-8', newline='\n')
    ok(len(CMDS) + len(ws) == 25)
    return 25


def figno(name):
    nums = [f for f in re.findall(r'!\[[^\]]*\]\((images/[^)]+)\)', MD)]
    ok(f'images/{name}' in nums, (name, nums))
    return f'13.{nums.index("images/" + name) + 1}'


def summary():
    lines = [[f'{n} {t}', re.search(r'^\*\*In one line:\*\* (.+)$', x, re.M)[1]] for n, t, x in SECS]
    b = MD.split('**Learn these by heart: the eight steps**')[1].split('**Do not mix them up.**')[0].split('\n')
    steps = [re.fullmatch(r'> - \*\*(\d) (.+?):\*\* (.+)', l).groups() for l in b if l.startswith('> - ')]
    ok([s[0] for s in steps] == list('12345678'), steps)
    motto = [l[2:] for l in b if l.startswith('> **`con` connects')]
    pairs = re.search(r'Table: Pairs that look alike\n\n(\|.*?)\n\n', MD + '\n\n', re.S)[1]
    write('revise-one-page-summary.md', '# Chapter 13: Python with MySQL: one-page summary\n\n*Chapter 13 · Practise and revise. The whole chapter on one page, in the book\'s own words. '
          'Read it the evening before the paper.*\n\n## Learn these by heart: the eight steps\n\n' + motto[0] + '\n\n' + table(['Step', 'What', 'The line'], [[n, w, c] for n, w, c in steps], 'cll')
          + '## Commit or fetch?\n\n' + fig('c13-choice-v1.png', 'Commit after a change, fetch after a SELECT', f'Step 6 is the only one that differs (Figure {figno("c13-choice-v1.png")} of the book).')
          + '## Who does what\n\n' + fig('c13-who-v2.png', 'Who does what: from the connector to the data', f'Figure {figno("c13-who-v2.png")} of the book.')
          + '## Do not mix them up\n\n' + pairs + '\n\n## Every section in one line\n\n' + table(['Section', 'In one line'], lines), foot=False)


if __name__ == '__main__':
    test()
    n = cards()
    summary()
    print(n, 'cards;', checks[0], 'checks passed')
