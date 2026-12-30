"""The chapter page of Chapter 13 (30 Dec 2026). Only pages that exist are listed, so it can be made after every step.
Run from the repository root:  py -3.12 -X utf8 tools/ch13_index.py ; then tools/menu_build.py"""
from ch13_common import D, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
LINES = [('Before you begin', [('../../get-started/connect-python-to-mysql.md', 'Connect Python to MySQL, step by step', '13.1'),
                               ('make-your-own-database.md', 'Make your own database, and use it from Python', '13.2')]),
         ('The sections', [('more-13-1-python-as-client.md', 'Online for 13.1: the store\'s file, the connector, six mixed-up programs', '13.1'),
                           ('more-13-2-connecting.md', 'Online for 13.2: ten error messages and their cures; eight times `connect()`', '13.2'),
                           ('more-13-3-fetching.md', 'Online for 13.3: which rows are left? Fifteen short questions', '13.3'),
                           ('more-13-4-commit.md', 'Online for 13.4: two windows on one table; ten programs with a line missing', '13.4'),
                           ('more-13-5-values-from-the-user.md', 'Online for 13.5: twelve queries with `%s` and with `format()`', '13.5'),
                           ('more-13-6-small-application.md', 'Online for 13.6: the whole admin program', '13.6')]),
         ('Press and see', [('more-13-3-fetching.md', 'Which rows are left? `fetchone()` and `fetchall()`', '13.3'),
                            ('more-13-4-commit.md', 'Two windows on one table: when does a change appear?', '13.4')]),
         ('Practise and revise', [('questions/index.md', '60 questions with answers, by type', 'the whole chapter'),
                                  ('report-file-programs.md', 'Four programs for the report file', 'the whole chapter'),
                                  ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter'),
                                  ('flashcards.md', 'Flashcards', 'the whole chapter')])]
t = '''# Chapter 13: Python with MySQL

*The online pages of Chapter 13 of Computer Science with Python, CBSE Class XII. The book has everything you need to learn the chapter; here you practise it.*

The programs of this chapter run on **your own computer**: a web page cannot reach your MySQL. So the programs are here to download, and each page shows what they print. In every file, write your own password in the place of `your_password`.

'''
for title, rows in LINES:
    rows = [r for r in rows if (D / r[0]).exists()]
    if rows:
        t += f'## {title}\n\n| Online page | Tag | In the book |\n| --- | --- | --- |\n'
        t += ''.join(f'| [{a}]({p}) | {TAG if not p.startswith("..") else "Setup"} | {s} |\n' for p, a, s in rows) + '\n'
t += '''## What to read when

- **Before the first program:** connect Python to MySQL, then the six mixed-up programs of 13.1.
- **A long red message:** the ten messages of 13.2.
- **You are not sure when `commit()` is needed:** the two windows of 13.4.
'''
write('index.md', t, foot=False)
