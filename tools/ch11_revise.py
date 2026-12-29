"""Chapter 11 online: the one-page summary, and the flashcards (all the commands, and the new words) (29 Dec 2026; online plan section 2).
The summary is taken from the newest printed chapter. Every command on a card is run in MySQL here.
Run:  py -3.12 -X utf8 tools/ch11_revise.py   (from the repository folder).
--list  also rewrites book/flashcards/index.md, a file that every chapter shares: only when the branch is joined to main."""
import csv
import html
import re
import sys

from ch11_common import MD, ROOT, Server, checks, ok, table, write

SECS = re.findall(r'^## (11\.\d+) ([^\n]+)\n(.*?)(?=^## )', MD, re.S | re.M)
ok([s[0] for s in SECS] == [f'11.{i}' for i in range(1, 12)])
# the task, the command, the section; the commands run in this order on the store
CMDS = [
    ('Make a database School', 'CREATE DATABASE School;', '11.3'), ('See the names of all the databases', 'SHOW DATABASES;', '11.3'), ('Go into the database School', 'USE School;', '11.3'),
    ('Remove the database School', 'DROP DATABASE School;', '11.3'),
    ('Make a table STUDENT: RollNo a whole number and the key, SName up to 20 characters', 'CREATE TABLE STUDENT (RollNo INT PRIMARY KEY, SName VARCHAR(20));', '11.4'),
    ('See the names of all the tables', 'SHOW TABLES;', '11.4'), ('See the columns of STUDENT', 'DESCRIBE STUDENT;', '11.4'), ('Add a column DOB for a date to STUDENT', 'ALTER TABLE STUDENT ADD DOB DATE;', '11.4'),
    ('Make the column SName hold up to 40 characters', 'ALTER TABLE STUDENT MODIFY SName VARCHAR(40);', '11.4'), ('Take the column DOB out of STUDENT', 'ALTER TABLE STUDENT DROP DOB;', '11.4'),
    ('Take the primary key away from STUDENT', 'ALTER TABLE STUDENT DROP PRIMARY KEY;', '11.4'), ('Make RollNo the primary key of STUDENT', 'ALTER TABLE STUDENT ADD PRIMARY KEY (RollNo);', '11.4'),
    ('Add the student 12, Grace', "INSERT INTO STUDENT VALUES (12, 'Grace');", '11.5'), ('Add only the roll number 13', 'INSERT INTO STUDENT (RollNo) VALUES (13);', '11.5'),
    ('Show everything in PRODUCT', 'SELECT * FROM PRODUCT;', '11.6'), ('Show the half price of every product, with the heading Half', 'SELECT Price / 2 AS Half FROM PRODUCT;', '11.6'),
    ('Show each category only once', 'SELECT DISTINCT Category FROM PRODUCT;', '11.6'), ('Show the names of the products above ₹1000', 'SELECT PName FROM PRODUCT WHERE Price > 1000;', '11.7'),
    ('The condition: size L or XL, as a list', "WHERE Size IN ('L', 'XL')", '11.8'), ('The condition: price from 500 to 900, both included', 'WHERE Price BETWEEN 500 AND 900', '11.8'),
    ('The condition: the name begins with S', "WHERE PName LIKE 'S%'", '11.8'), ('The condition: the name has exactly four letters', "WHERE PName LIKE '____'", '11.8'),
    ('The condition: the price is missing', 'WHERE Price IS NULL', '11.9'), ('The condition: the price is there', 'WHERE Price IS NOT NULL', '11.9'),
    ('Show the products, the dearest first', 'SELECT * FROM PRODUCT ORDER BY Price DESC;', '11.10'), ('Change the name of student 12 to Heidi', "UPDATE STUDENT SET SName = 'Heidi' WHERE RollNo = 12;", '11.11'),
    ('Remove student 13', 'DELETE FROM STUDENT WHERE RollNo = 13;', '11.11'), ('Remove all the rows of STUDENT, keep the table', 'DELETE FROM STUDENT;', '11.11'),
    ('Remove the table STUDENT', 'DROP TABLE STUDENT;', '11.4'),
]


def words():
    out = []
    for num, _, text in SECS:
        m = re.search(r'\*\*New words\*\*\n\n::: columns[^\n]*\n(.*?)\n:::', text, re.S)
        for w, extra, meaning in re.findall(r'^- \*\*(.+?)\*\*(?: \(([^)]*)\))?: (.+)$', m[1] if m else '', re.M):
            out.append((w + (f' ({extra})' if extra else ''), re.sub(r'\*\*', '', meaning).rstrip('.'), num))
    ok(len(out) == 14, len(out))
    return out


def test():
    go = [q for _, q, _ in CMDS]
    i = go.index('DROP DATABASE School;')
    with Server() as srv:
        srv.fresh()
        # USE and the end of the database go together: the runner needs to know where it is
        first = [q for q in go[:i] if not q.startswith('USE')]
        for block in (first[0], first[1], 'USE School;\nSHOW TABLES;', go[i]):
            kind, out = srv.go_on(block)
            ok(kind == 'output', (block, out))
        for q in go[i + 1:]:
            kind, out = srv.go_on('SELECT * FROM PRODUCT ' + q + ';' if q.startswith('WHERE') else q)
            ok(kind == 'output', (q, out))


def cards():
    md = lambda s: html.escape(re.sub(r'`', '', s))
    card = lambda f, b, n, code: f'<div class="fc" onclick="this.classList.toggle(\'on\')"><div class="f">{md(f)}</div><div class="b">' + (f'<code>{md(b)}</code>' if code else md(b) + '.') + f' ({n})</div></div>\n'
    ws = words()
    write('flashcards.md', '# Chapter 11: SQL 1: flashcards\n\nClick a card to turn it over. Say the command aloud first, with every word and the semicolon, then check. Download the same cards '
          'for Anki or Quizlet: [ch11.csv](../../flashcards/ch11.csv).\n\n'
          '<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;'
          'cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold}'
          '.md-typeset .fc code{background:#fff;color:#262626;white-space:normal;overflow-wrap:anywhere}</style>\n\n'
          f'## The commands: {len(CMDS)} cards\n\n<div markdown="0">\n' + ''.join(card(*c, True) for c in CMDS) + f'</div>\n\n## The new words: {len(ws)} cards\n\n<div markdown="0">\n'
          + ''.join(card(*w, False) for w in ws) + '</div>\n\n## The words in a list\n\n' + table(['Word', 'Meaning', 'Section'], [[f'**{w}**', m, n] for w, m, n in ws], 'llc'), foot=False)
    folder = ROOT / 'book' / 'flashcards'
    with open(folder / 'ch11.csv', 'w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows([w, f'{re.sub("`", "", m)} ({n})'] for w, m, n in CMDS + ws)
    if '--list' in sys.argv:
        p = folder / 'index.md'
        t = p.read_text(encoding='utf-8').split('|---|---|\n')[0] + '|---|---|\n'
        p.write_text(t + ''.join(f'| [{c.stem}.csv]({c.name}) | Chapter {int(c.stem[2:])} |\n' for c in sorted(folder.glob('ch*.csv'))), encoding='utf-8')
    return len(CMDS) + len(ws)


def part(caption, md=MD):
    m = re.search(r'Table: ' + re.escape(caption) + r'[^\n]*\n\n(\|.*?)\n\n', md + '\n\n', re.S)
    ok(m, caption)
    return m[1] + '\n\n'


def box_of(start):
    """the list of a printed box, as plain lines"""
    b = MD.split(start)[1].split('\n\n')
    lines = [l[2:] for x in b for l in x.split('\n') if l.startswith('> - ')]
    return lines


def summary():
    lines = [[f'{n} {t}', re.search(r'^\*\*In one line:\*\* (.+)$', x, re.M)[1]] for n, t, x in SECS]
    heart = [l[2:] for l in MD.split('Learn these by heart: the commands')[1].split('**Do not mix them up.**')[0].split('\n') if l.startswith('> - ')]
    ok(len(heart) == 18, len(heart))
    q4 = [l[2:] for l in MD.split('**Write any query in four questions**')[1].split('Write an output in four steps')[0].split('\n') if l.startswith('> - ')]
    o4 = [l[2:] for l in MD.split('**Write an output in four steps**')[1].split('**Spot the error.**')[0].split('\n') if l.startswith('> - ')]
    ok(len(q4) == len(o4) == 4, (q4, o4))
    write('revise-one-page-summary.md', '# Chapter 11: SQL 1: one-page summary\n\n*Chapter 11 · Practise and revise. The whole chapter on one page, in the book\'s own words. '
          'Read it the evening before the paper.*\n\n## The commands\n\nHere `d` is a database and `t` a table.\n\n' + '\n'.join(heart) + '\n\n## Write any query in four questions\n\n' + '\n'.join(q4)
          + '\n\n## Write an output in four steps\n\n' + '\n'.join(o4) + '\n\n## Do not mix them up\n\n' + part('Pairs that look alike') + '## Wrong commands and right ones\n\n' + part('Wrong commands and right ones')
          + '## Every section in one line\n\n' + table(['Section', 'In one line'], lines), foot=False)


if __name__ == '__main__':
    test()
    n = cards()
    summary()
    print(n, 'cards;', checks[0], 'checks passed')
