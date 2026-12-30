"""The chapter page of Chapter 13 (30 Dec 2026). Only pages that exist are listed, so it can be made after every step.
Run from the repository root:  py -3.12 -X utf8 tools/ch13_index.py ; then tools/menu_build.py"""
from ch13_common import D, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
LINES = [('Before you begin', [('../../get-started/connect-python-to-mysql.md', 'Connect Python to MySQL, step by step', '13.1'),
                               ('make-your-own-database.md', 'Make your own database, and use it from Python', '13.2')])]
t = '''# Chapter 13: Python with MySQL

*The online pages of Chapter 13 of Computer Science with Python, CBSE Class XII. The book has everything you need to learn the chapter; here you practise it.*

The programs of this chapter run on **your own computer**: a web page cannot reach your MySQL. So the programs are here to download, and each page shows what they print. In every file, write your own password in the place of `your_password`.

'''
for title, rows in LINES:
    rows = [r for r in rows if (D / r[0]).exists()]
    if rows:
        t += f'## {title}\n\n| Online page | Tag | In the book |\n| --- | --- | --- |\n'
        t += ''.join(f'| [{a}]({p}) | {TAG if not p.startswith("..") else "Setup"} | {s} |\n' for p, a, s in rows) + '\n'
write('index.md', t, foot=False)
