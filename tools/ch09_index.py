"""The chapter page of Chapter 9 (31 Dec 2026). Only pages that exist are listed, so it can be made after every step.
Run from the repository root:  py -3.12 -X utf8 tools/ch09_index.py ; then tools/menu_build.py"""
from ch09_common import D, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
LINES = [('The sections', [('more-9-1-pan-lan-man-wan.md', 'Online for 9.1: PAN, LAN, MAN or WAN? Ten situations', '9.1', TAG),
                           ('more-9-2-break-a-cable.md', 'Online for 9.2: break a cable', '9.2', TAG),
                           ('more-9-3-which-protocol.md', 'Online for 9.3: three messages, and twenty jobs for nine protocols', '9.3', TAG),
                           ('more-9-4-take-a-url-apart.md', 'Online for 9.4: take a URL apart, and from the click to the page', '9.4', TAG),
                           ('more-9-5-six-case-studies.md', 'Online for 9.5: six more case studies', '9.5', TAG),
                           ('more-9-5a-draw-your-own-layout.md', 'Draw your own layout', '9.5', TAG)]),
         ('Practise and revise', [('questions/index.md', '60 questions with answers, by type', 'the whole chapter', TAG),
                                  ('more-9-5-six-case-studies.md', 'Six more case studies', '9.5', TAG),
                                  ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter', TAG),
                                  ('flashcards.md', 'Flashcards', 'the whole chapter', TAG)])]
t = '''# Chapter 9: Computer networks 2

*The online pages of Chapter 9 of Computer Science with Python, CBSE Class XII. The book has everything you need to learn the chapter; here you practise it.*

How large is a network, which shape does it have, and which rules do its messages follow? Each page here belongs to one section of the chapter.

'''
for title, rows in LINES:
    rows = [r for r in rows if (D / r[0]).exists()]
    if rows:
        t += f'## {title}\n\n| Online page | Tag | In the book |\n| --- | --- | --- |\n'
        t += ''.join(f'| [{a}]({p}) | {g} | {s} |\n' for p, a, s, g in rows) + '\n'
write('index.md', t)
