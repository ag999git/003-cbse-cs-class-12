"""Chapter 12 online: the page "Try a query with groups and joins" and the chapter's own page (29 Dec 2026; O12-3, O12-4).
Run after the section pages:  py -3.12 -X utf8 tools/ch12_try_page.py   (from the repository folder)."""
import html
import json
import re
from pathlib import Path

from ch12_common import D, MD, ROOT, Server, box, checks, fold, ok, table, write

STORE = json.loads((ROOT / 'tools' / 'ch11_store.json').read_text(encoding='utf-8'))
START = 'SELECT Category, COUNT(*), AVG(Price)\nFROM PRODUCT\nGROUP BY Category;'
EX = [('All five functions', 'SELECT COUNT(*), SUM(Price), AVG(Price),\n       MAX(Price), MIN(Price)\nFROM PRODUCT;'),
      ('Three ways to count', 'SELECT COUNT(*), COUNT(Email),\n       COUNT(DISTINCT City)\nFROM CUSTOMER;'), ('Groups', START),
      ('Groups with a condition', 'SELECT City, COUNT(*) FROM CUSTOMER\nGROUP BY City\nHAVING COUNT(*) > 1;'),
      ('WHERE and HAVING', 'SELECT Category, AVG(Price) FROM PRODUCT\nWHERE Price > 500\nGROUP BY Category\nHAVING COUNT(*) > 1\nORDER BY AVG(Price) DESC;'),
      ('Every pair', 'SELECT Name, OrderNo\nFROM CUSTOMER, ORDERS;'), ('Equi-join', 'SELECT OrderNo, Name\nFROM CUSTOMER, ORDERS\nWHERE CUSTOMER.CustID = ORDERS.CustID;'),
      ('JOIN … ON', 'SELECT OrderNo, Name\nFROM CUSTOMER C JOIN ORDERS O\nON C.CustID = O.CustID;'), ('Natural join', 'SELECT * FROM CUSTOMER NATURAL JOIN ORDERS;'),
      ('A join with groups', 'SELECT Category, SUM(Qty)\nFROM PRODUCT NATURAL JOIN ORDERS\nGROUP BY Category;')]
BAD = [('A name beside a function', 'SELECT PName, MAX(Price) FROM PRODUCT;', '1140'), ('A function in WHERE', 'SELECT Category FROM PRODUCT\nWHERE COUNT(*) > 1\nGROUP BY Category;', '1111'),
       ('HAVING too early', 'SELECT Category, COUNT(*) FROM PRODUCT\nHAVING COUNT(*) > 1\nGROUP BY Category;', '1064'), ('Which CustID?', 'SELECT CustID, Name\nFROM CUSTOMER, ORDERS\nWHERE CUSTOMER.CustID = ORDERS.CustID;', '1052')]
TASKS = [('The number of products in each size.', 'SELECT Size, COUNT(*) FROM PRODUCT\nGROUP BY Size;', 3),
         ('The categories whose dearest product costs more than ₹1000, with that price.', 'SELECT Category, MAX(Price) FROM PRODUCT\nGROUP BY Category\nHAVING MAX(Price) > 1000;', 2),
         ('Each order number with the name of its product, sorted by the order number.', 'SELECT OrderNo, PName\nFROM PRODUCT, ORDERS\nWHERE PRODUCT.PCode = ORDERS.PCode\nORDER BY OrderNo;', 6),
         ('The names of the customers who ordered something on 5 November 2026.', "SELECT Name\nFROM CUSTOMER NATURAL JOIN ORDERS\nWHERE ODate = '2026-11-05';", 2),
         ('For each customer number, the money spent: price times quantity, added up. Heading: `Spent`. The largest first.', 'SELECT CustID, SUM(Price * Qty) AS Spent\nFROM PRODUCT NATURAL JOIN ORDERS\nGROUP BY CustID\nORDER BY Spent DESC;', 4)]


def buttons(items):
    return '<p>' + ' '.join(f'<button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="{html.escape(x[1]).replace(chr(10), "&#10;")}">{x[0]}</button>' for x in items) + '</p>\n\n'


def try_page(srv):
    t = f'''# Try a query with groups and joins

*Chapter 12 · sections 12.1 to 12.7. Type a query and see its result, here in your browser. Nothing to install; it works on a phone too.*

## Try it

<div class="c11box" id="c11-try" data-base="../../../assets/javascripts/" data-level="12" data-start="{html.escape(START).replace(chr(10), "&#10;")}">
<noscript>This page needs JavaScript.</noscript>
</div>

**Examples.** Press one: it is put into the box and run. Then change something in it, and run it again.

''' + buttons(EX) + '''**Mistakes.** These four are refused, as MySQL refuses them. Read the message, and put the query right.

''' + buttons(BAD) + '## The three tables\n\n'
    for n in ('CUSTOMER', 'PRODUCT', 'ORDERS'):
        t += f'**{n}**\n\n' + box(srv.run(f'SELECT * FROM {n};', rows=False)[1])
    for _, q in EX:
        ok(srv.run(q)[0] == 'output', q)
    for _, q, n in BAD:
        kind, out = srv.run(q)
        ok(kind == 'error' and n in out[0], (q, out))
    t += '## Five tasks\n\nWrite each query in the box above, and only then open the answer.\n\n'
    for i, (q, c, n) in enumerate(TASKS, 1):
        t += f'**{i}.** {q}\n\n' + fold(srv.answer(c, n))
    t += '''More tasks: the practice of [12.1](more-12-1-aggregate-functions.md), [12.3](more-12-3-having.md) and [12.7](more-12-7-two-tables.md).

## What this page can do, and what it cannot

- It knows **`SELECT` on one or two tables**, as in Chapters 11 and 12: the five functions, `GROUP BY`, `HAVING`, the comma, `JOIN … ON` and `NATURAL JOIN`.
- It does **not** change the tables: for `INSERT`, `UPDATE` and the other commands you need [MySQL itself](../../get-started/where-will-i-type-sql.md).
- Inside this page works a small free database program, SQLite (by way of sql.js), not MySQL. We compared the two on more than 200 queries, and made this page answer, and refuse, as MySQL does. If you ever see a difference, believe MySQL.
'''
    t += f'\n<script type="application/json" id="c11-store">{json.dumps(STORE)}</script>\n'
    t += ''.join(f'<script src="../../../assets/javascripts/{f}"></script>\n' for f in ('sqljs/sql-wasm.js', 'ch11-select.js', 'ch11-try.js'))
    write('try-groups-and-joins.md', t, foot=False)


SEC = [('12.1', 'more-12-1-aggregate-functions.md', "fifteen questions of the store's owner"), ('12.2', 'more-12-2-group-by.md', 'fifteen questions with groups'),
       ('12.3', 'more-12-3-having.md', '`WHERE` or `HAVING`, fifteen times'), ('12.4', 'more-12-4-cartesian-product.md', 'see every pair; ten questions on degree and cardinality'),
       ('12.5', 'more-12-5-equi-join.md', 'fifteen joins, three with an error'), ('12.6', 'more-12-6-natural-join.md', 'twelve pairs of tables'),
       ('12.7', 'more-12-7-two-tables.md', 'five pairs of tables with four tasks each')]
MORE = [('questions/index.md', '60 questions with answers, by type'), ('report-file-sets.md', 'Five sets on two tables for the report file'), ('revise-one-page-summary.md', 'One-page summary'), ('flashcards.md', 'Flashcards')]
TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
WANT = {'12.1': [('Practice', "fifteen questions of the store's owner", 15)], '12.2': [('Practice', 'fifteen questions of a store, a school and a library', 15)],
        '12.3': [('Try it', 'type a query with `GROUP BY` and `HAVING`', None), ('Practice', 'fifteen conditions', 15)],
        '12.4': [('See it', 'all the pairs of two small tables', None), ('Practice', 'ten questions on degree and cardinality', 10)],
        '12.5': [('Practice', 'fifteen joins on the tables of a store, a library and a school', 15)], '12.6': [('Practice', 'twelve pairs of tables', 12)],
        '12.7': [('Try it', 'type a query on two tables', None), ('Practice', 'five pairs of tables with four tasks each', 5)]}


def index_page():
    more = [m for m in MORE if (D / m[0]).exists()]          # the pages of step 2 come into the table when they are made
    t = ('# Chapter 12: SQL 2, aggregates, grouping and joins\n\n*The online pages of Chapter 12 of Computer Science with Python, CBSE Class XII. The book has everything you need to learn the '
         'chapter; here you practise it.*\n\nEvery page here is for the examination; there is nothing beyond the syllabus. **No MySQL on your computer?** *Try a query with groups and joins* works in the browser. '
         'To install MySQL, begin with [Where will I type SQL?](../../get-started/where-will-i-type-sql.md#two-programs)\n\n## The sections\n\n')
    t += table(['Online page', 'Tag', 'In the book'], [[f'[Online for {s}: {w}]({f})', TAG, s] for s, f, w in SEC])
    t += '## Type and see\n\n' + table(['Online page', 'Tag', 'In the book'], [['[Try a query with groups and joins](try-groups-and-joins.md)', TAG, '12.1 to 12.7'], ['[See every pair of two tables](more-12-4-cartesian-product.md)', TAG, '12.4 and 12.5']])
    if more:
        t += '## Practise and revise\n\n' + table(['Online page', 'Tag', 'In the book'], [[f'[{w}]({f})', TAG, 'the whole chapter'] for f, w in more])
    t += ('## What to read when\n\n- **After a section of the book:** its page here. Write your answer first, then open ours.\n- **You cannot see why a join needs a condition:** the grid in 12.4.\n'
          '- **Before a test:** the five pairs of tables in 12.7, with a clock.\n')
    write('index.md', t, foot=False)
    total = 0
    for s, f, _ in SEC:
        line = re.search(rf'\*\*Online for {re.escape(s)}\.\*\* (.+)', MD)[1]
        printed = re.findall(r'\*(Practice|See it|Try it|Do it yourself):\* ([^*]+)', line)
        ok(len(printed) == len(WANT[s]) == {'One': 1, 'Two': 2}[line.split()[0]], (s, printed))
        text = (D / f).read_text(encoding='utf-8')
        parts = re.split(r'^## ', text, flags=re.M)[1:]
        for (label, words), (l2, w2, n) in zip(printed, WANT[s]):
            ok(label == l2 and words.startswith(w2), (s, words, w2))
            mine = [p for p in parts if p.startswith(label + ':')]
            ok(len(mine) == 1, (s, label))
            if n:
                got = len(re.findall(r'^\*\*\d+\.\*\*', mine[0], re.M))
                ok(got == n and mine[0].count('??? success "Answer"') == n, (s, label, got, n))
                total += n
    ok(total == 87, total)
    have = {p.relative_to(D).as_posix() for p in D.rglob('*.md')} - {'index.md'}
    have = {f for f in have if not f.startswith('questions/')} | ({'questions/index.md'} & have)
    ok(have == {f for _, f, _ in SEC} | {f for f, _ in more} | {'try-groups-and-joins.md'}, have)
    if len(more) == 4:                                        # the promise at the end of the chapter
        end = MD.split('**Practise and revise online:**')[1].split('\n')[0]
        for w in ('more questions with answers, sorted by type', 'five sets of queries on two tables for your report file', 'a one-page summary', 'flashcards'):
            ok(w in end, w)
        qs = [(p.name, p.read_text(encoding='utf-8')) for p in sorted((D / 'questions').glob('0*.md'))]
        ok(len(qs) == 8 and sum(len(re.findall(r'^\*\*Q\d+\.\*\*', x, re.M)) for _, x in qs) == 60 == sum(x.count('??? success "Answer"') for _, x in qs), [n for n, _ in qs])
        sets = (D / 'report-file-sets.md').read_text(encoding='utf-8')
        ok(len(re.findall(r'^## Set ', sets, re.M)) == 5 and sets.count('??? success "Answer"') == 40)
        ok((D / 'flashcards.md').read_text(encoding='utf-8').count('class="fc"') == 25)
    for p in D.rglob('*.md'):
        x = p.read_text(encoding='utf-8')
        ok(not re.search(r'O12-|Q12-\d|\bB2[456]s?-Q|\bS2[4567]-Q|LIMIT|LEFT JOIN|UNION|GROUP_CONCAT', x) and Path.home().name.lower() not in x.lower(), p.name)
    print('the 10 promises of the sections are kept;', total, 'practice items;', len(more), 'of 4 pages of step 2 made')


if __name__ == '__main__':
    with Server() as srv:
        try_page(srv)
    index_page()
    print(checks[0], 'checks passed')
