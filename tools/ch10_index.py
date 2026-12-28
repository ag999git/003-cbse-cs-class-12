"""Chapter 10 online: the chapter's page, and the check of the promises (28 Dec 2026; online plan, sections 1 and 2). Every page of the folder must be in
the table; every item named in print must be a heading of its page under its printed name; the numbers in print must be right.
Run last:  py -3.12 -X utf8 tools/ch10_index.py   (from the repository folder)."""
import re

from ch10_common import D, MD, checks, ok, table, write

SEC = {'10.1': 'more-10-1-why-databases.md', '10.2': 'more-10-2-relational-model.md', '10.3': 'more-10-3-keys.md', '10.4': 'more-10-4-when-the-table-changes.md'}
PAGES = [
    ('The sections', [(SEC['10.1'], 'Online for 10.1: ten small tables, one table or two?', '10.1'),
                      (SEC['10.2'], 'Online for 10.2: ten tables, degree, cardinality and domain', '10.2'),
                      (SEC['10.3'], 'Online for 10.3: the two questions worked out; "Find the keys", twelve questions', '10.3'),
                      (SEC['10.4'], 'Online for 10.4: fifteen changes, both counts each time', '10.4')]),
    ('Questions', [('questions/index.md', '36 questions with answers, by type', 'the whole chapter')]),
    ('Practise and revise', [('revise-one-page-summary.md', 'One-page summary', 'the whole chapter'),
                             ('flashcards.md', 'Flashcards and glossary', 'the whole chapter')]),
]
TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
md = ('# Chapter 10: Database concepts\n\n*The online pages of Chapter 10 of Computer Science with Python, CBSE Class XII. They are for practice and revision: '
      'the book has everything you need to learn the chapter.*\n\nChapter 10 shows why data is kept in linked tables, and teaches the words of the relational model and '
      'the keys. Every page here is for the examination; there is nothing beyond the syllabus.\n\n')
for group, rows in PAGES:
    md += f'## {group}\n\n' + table(['Online page', 'Tag', 'In the book'], [[f'[{t}]({f})', TAG, w] for f, t, w in rows])
md += ('## What to read when\n\n- **After a section of the book:** its page here. Try each item before you open the answer.\n- **After the chapter:** the questions, one type at '
       'a time.\n- **The evening before the paper:** the one-page summary, then the fifteen changes of 10.4.\n')
write('index.md', md)
have = {p.relative_to(D).as_posix() for p in D.rglob('*.md')} - {'index.md'}
have = {f for f in have if not f.startswith('questions/')} | {'questions/index.md'}
ok(have == {f for _, rows in PAGES for f, *_ in rows}, have)

NUM = {'One': 1, 'Two': 2, 'Three': 3}
WANT = {('10.1', 0): ('ten small tables', 10), ('10.2', 0): ('ten tables', 10), ('10.2', 1): ('flashcards of the seven new words', None),
        ('10.3', 0): ('"Find the keys", twelve small tables', 12), ('10.3', 1): ('more tables of this kind, worked out with the two questions', None),
        ('10.4', 0): ('fifteen changes', 15)}
n = 0
for sec, page in SEC.items():
    line = re.search(rf'^(?:\{{qr:\d{{4}}\}} )?\*\*Online for {re.escape(sec)}\.\*\* (.+)$', MD, re.M).group(1)
    items = re.findall(r'\*(Practice|Helps you understand):\* ([^*]+)', line)
    ok(len(items) == NUM[line.split()[0]], (sec, items))
    text = (D / page).read_text(encoding='utf-8')
    parts = re.split(r'^## ', text, flags=re.M)[1:]
    for i, (label, what) in enumerate(items):
        words, count = WANT[sec, i]
        ok(what.startswith(words), (sec, what))
        mine = [p for p in parts if p.startswith(label + ':')]
        body = mine[[x[0] for x in items[:i]].count(label)]
        if count:
            ok(len(re.findall(r'^\*\*\d+\.\*\*', body, re.M)) == count == body.count('??? success'), (sec, count))
        n += 1
ok('"Find the keys"' in (D / SEC['10.3']).read_text(encoding='utf-8'))
end = re.search(r'\*\*Practise and revise online:\*\* (.+?)\. Here', MD).group(1)
ok(end == 'more questions with answers, sorted by type; a one-page summary; flashcards; and *Find the keys*, twelve small tables', end)
for p in D.rglob('*.md'):
    t = p.read_text(encoding='utf-8')
    ok(not re.search(r'O10-|D10-|\bB2[456]s?-Q|\bS2[4567]-Q|pandas|normal form|x_[A-Z]', t), p.name)
print(n, 'printed items found, and the 4 promises of the chapter\'s end;', len(have), 'pages in the table;', checks[0], 'checks passed')
