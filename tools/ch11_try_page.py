"""Chapter 11 online: the page "Try a SELECT query" and the chapter's own page (29 Dec 2026).
Run after the section pages:  py -3.12 -X utf8 tools/ch11_try_page.py   (from the repository folder)."""
import html
import json
import re
from pathlib import Path

from ch11_common import D, MD, ROOT, Server, box, checks, count, fold, ok, sql, table, write

STORE = json.loads((ROOT / 'tools' / 'ch11_store.json').read_text(encoding='utf-8'))
EX = [('Chosen columns', 'SELECT Price, PName FROM PRODUCT;'), ('A calculation with a heading', 'SELECT PName, Price - 50 AS Offer\nFROM PRODUCT;'),
      ('No repeats', 'SELECT DISTINCT Category\nFROM PRODUCT;'), ('Two conditions', "SELECT PName, Price FROM PRODUCT\nWHERE Category = 'T-shirt'\n  AND Price < 800;"),
      ('A list', "SELECT Name, City FROM CUSTOMER\nWHERE City IN ('Kochi', 'Pune');"), ('A range', 'SELECT PName, Price FROM PRODUCT\nWHERE Price BETWEEN 699 AND 1499;'),
      ('A pattern', "SELECT PName FROM PRODUCT\nWHERE PName LIKE 'P%';"), ('Missing values', 'SELECT CustID, Name FROM CUSTOMER\nWHERE Email IS NULL;'),
      ('Sorted', 'SELECT PName, Price FROM PRODUCT\nORDER BY Price DESC;'), ('A mistake', 'SELECT * FORM PRODUCT;')]
TASKS = [('The name and size of every product.', 'SELECT PName, Size FROM PRODUCT;', 6), ('The orders of customer C101.', "SELECT * FROM ORDERS\nWHERE CustID = 'C101';", 2),
         ('The names of the customers who gave an e-mail address, from A to Z.', 'SELECT Name FROM CUSTOMER\nWHERE Email IS NOT NULL\nORDER BY Name;', 3),
         ('The jeans and the jackets, the dearest first: name and price.', "SELECT PName, Price FROM PRODUCT\nWHERE Category IN ('Jeans', 'Jacket')\nORDER BY Price DESC;", 3),
         ('The price of every T-shirt with 5% added. Heading: `NewPrice`.', "SELECT PName, Price + Price * 5 / 100 AS NewPrice\nFROM PRODUCT\nWHERE Category = 'T-shirt';", 3)]


def try_page(srv):
    t = '''# Try a SELECT query

*Chapter 11 · sections 11.6 to 11.10. Type a query and see its result, here in your browser. Nothing to install; it works on a phone too.*

## Try it

<div class="c11box" id="c11-try" data-base="../../../assets/javascripts/">
<noscript>This page needs JavaScript.</noscript>
</div>

**Examples.** Press one: it is put into the box and run. Then change something in it, and run it again.

'''
    t += '<p>' + ' '.join(f'<button type="button" class="md-button c11use" style="font-size:.65rem;padding:.2rem .6rem;margin:.15rem 0" data-q="{html.escape(q).replace(chr(10), "&#10;")}">{n}</button>' for n, q in EX) + '</p>\n\n## The three tables\n\n'
    for n in ('CUSTOMER', 'PRODUCT', 'ORDERS'):
        kind, out = srv.run(f'SELECT * FROM {n};', rows=False)
        t += f'**{n}**\n\n' + box(out)
    t += '## Five tasks\n\nWrite each query in the box above, and only then open the answer.\n\n'
    for i, (q, c, n) in enumerate(TASKS, 1):
        t += f'**{i}.** {q}\n\n' + fold(srv.answer(c, n))
    t += '''More tasks: the practice of [11.6](more-11-6-select.md), [11.7](more-11-7-where.md), [11.8](more-11-8-in-between-like.md) and [11.10](more-11-10-order-by.md).

## What this page can do, and what it cannot

- It knows **`SELECT` on one table**, as in Chapter 11: calculations, `AS`, `DISTINCT`, `WHERE` with all its operators, `ORDER BY`.
- It does **not** change the tables: for `INSERT`, `UPDATE`, `DELETE` and the commands of 11.3 and 11.4 you need [MySQL itself](../../get-started/where-will-i-type-sql.md).
- Inside this page works a small free database program, SQLite (by way of sql.js), not MySQL. We compared the two on more than 200 queries, and made this page answer as MySQL does. If you ever see a difference, believe MySQL.
'''
    t += f'\n<script type="application/json" id="c11-store">{json.dumps(STORE)}</script>\n'
    t += ''.join(f'<script src="../../../assets/javascripts/{f}"></script>\n' for f in ('sqljs/sql-wasm.js', 'ch11-select.js', 'ch11-try.js'))
    write('try-a-select-query.md', t, foot=False)


SEC = [('11.1', 'more-11-1-sql-and-mysql.md', 'install MySQL; DDL or DML, twenty tasks'), ('11.2', 'more-11-2-data-types-and-constraints.md', 'CHAR and VARCHAR; fifteen columns'),
       ('11.3', 'more-11-3-database-commands.md', 'ten tasks with databases'), ('11.4', 'more-11-4-table-commands.md', 'four tables to make and change; fifteen mistakes in ALTER TABLE'),
       ('11.5', 'more-11-5-insert.md', 'twelve rows, accepted or refused?'), ('11.6', 'more-11-6-select.md', 'fifteen questions of a store manager'),
       ('11.7', 'more-11-7-where.md', 'twenty conditions'), ('11.8', 'more-11-8-in-between-like.md', 'the pattern tester; fifteen conditions'),
       ('11.9', 'more-11-9-null.md', 'ten queries on a table with NULLs'), ('11.10', 'more-11-10-order-by.md', 'twelve sorting tasks'),
       ('11.11', 'more-11-11-update-and-delete.md', 'twelve changes; eight dangerous commands')]
MORE = [('questions/index.md', '70 questions with answers, by type'), ('report-file-sets.md', 'Five sets for the report file'), ('revise-one-page-summary.md', 'One-page summary'), ('flashcards.md', 'Flashcards of all the commands')]
TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
# what is printed after "Online for 11.x": label, the words of the book, the number of items (None: nothing to count)
WANT = {'11.1': [('Do it yourself', 'how to install MySQL', None), ('Practice', 'sort twenty tasks into DDL and DML', 20)],
        '11.2': [('Practice', 'fifteen columns from a school, a clinic and a railway', 15), ('See it', 'type a word', None)],
        '11.3': [('Practice', 'ten short tasks with databases', 10)],
        '11.4': [('Practice', 'four tables described in words', 4), ('Practice', 'fifteen `ALTER TABLE` commands', 15)],
        '11.5': [('Practice', 'twelve rows to add', 12)], '11.6': [('Try it', 'type a `SELECT` query', None), ('Practice', 'fifteen questions from a store manager', 15)],
        '11.7': [('Practice', 'twenty conditions', 20)], '11.8': [('See it', 'type a pattern', None), ('Practice', 'fifteen conditions to write, five of each kind', 15)],
        '11.9': [('Practice', 'ten queries on a table with several NULLs', 10)], '11.10': [('Practice', 'twelve sorting tasks, six with one column and six with two', 12)],
        '11.11': [('Practice', 'twelve changes to the store\'s data', 12), ('Practice', 'eight commands without a `WHERE`', 8)]}


def index_page():
    t = ('# Chapter 11: SQL 1, commands and simple queries\n\n*The online pages of Chapter 11 of Computer Science with Python, CBSE Class XII. The book has everything you need to learn the '
         'chapter; here you practise it.*\n\nSQL is learned with the fingers. **First of all:** [Where will I type SQL?](../../get-started/where-will-i-type-sql.md#two-programs) Every page here is for the examination; '
         'there is nothing beyond the syllabus.\n\n## The sections\n\n')
    t += table(['Online page', 'Tag', 'In the book'], [[f'[Online for {s}: {w}]({f})', TAG, s] for s, f, w in SEC])
    t += '## Type and see\n\n' + table(['Online page', 'Tag', 'In the book'], [['[Try a SELECT query](try-a-select-query.md)', TAG, '11.6 to 11.10']])
    t += '## Questions, practice and revision\n\n' + table(['Online page', 'Tag', 'In the book'], [[f'[{w}]({f})', TAG, 'the whole chapter'] for f, w in MORE])
    t += ('## What to read when\n\n- **After a section of the book:** its page here. Write your answer first, then open ours.\n- **No computer with MySQL today:** *Try a SELECT query*.\n'
          '- **Before the practical examination:** the five sets for the report file.\n'
          '- **The evening before the paper:** the one-page summary, then the flashcards of the commands.\n')
    write('index.md', t, foot=False)
    total = 0
    for s, f, _ in SEC:
        line = re.search(rf'\*\*Online for {re.escape(s)}\.\*\* (.+)', MD)[1]
        printed = re.findall(r'\*(Practice|See it|Try it|Do it yourself):\* ([^*]+)', line)
        ok(len(printed) == len(WANT[s]) == {'One': 1, 'Two': 2}[line.split()[0]], (s, printed))
        text = (D / f).read_text(encoding='utf-8')
        parts = re.split(r'^## ', text, flags=re.M)[1:]
        used = []
        for (label, words), (l2, w2, n) in zip(printed, WANT[s]):
            ok(label == l2 and words.startswith(w2), (s, words, w2))
            mine = [p for p in parts if p.startswith(label + ':') and p not in used]
            ok(mine, (s, label))
            used.append(mine[0])
            if n:
                got = len(re.findall(r'^\*\*\d+\.\*\*', mine[0], re.M))
                ok(got == n and mine[0].count('??? success "Answer"') == n, (s, label, got, n))
                total += n
        ok(not re.search(r'O11-|Q11-\d|\bB2[456]', text) and Path.home().name.lower() not in text.lower(), f)
    ok(total == 168, total)
    have = {p.relative_to(D).as_posix() for p in D.rglob('*.md')} - {'index.md'}
    have = {f for f in have if not f.startswith('questions/')} | {'questions/index.md'}
    ok(have == {f for _, f, _ in SEC} | {f for f, _ in MORE} | {'try-a-select-query.md'}, have)
    end = re.search(r'\*\*Practise and revise online:\*\* (.+?)\. Here', MD)[1]
    ok(end == 'more questions with answers, sorted by type; five sets of queries for your report file, each on a table of its own; a one-page summary; and flashcards of all the commands', end)
    ok(len(re.findall(r'^\*\*Q\d+\.\*\*', ''.join(p.read_text(encoding='utf-8') for p in (D / 'questions').glob('0*.md')), re.M)) == 70)
    for p in D.rglob('*.md'):
        ok(not re.search(r'O11-|Q11-\d|A11-|\bB2[456]s?-Q|\bS2[4567]-Q|LIMIT|GROUP_CONCAT', p.read_text(encoding='utf-8')), p.name)
    print('the 17 promises of the sections and the 4 of the chapter\'s end are kept;', total, 'practice items')


if __name__ == '__main__':
    with Server() as srv:
        try_page(srv)
    index_page()
    print(checks[0], 'checks passed')
