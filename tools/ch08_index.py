"""The chapter page of Chapter 8 (31 Dec 2026). Only pages that exist are listed, so it can be made after every step.
Run from the repository root:  py -3.12 -X utf8 tools/ch08_index.py ; then tools/menu_build.py"""
from ch08_common import D, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
LINES = [('The sections', [('more-8-1-server-client-lan-wan.md', 'Online for 8.1: server or client, LAN or WAN? Ten situations', '8.1', TAG),
                           ('more-8-2-story-of-the-internet.md', 'Online for 8.2: the story of the Internet', '8.2', TAG),
                           ('more-8-3-five-components.md', 'Online for 8.3: the five components in eight situations', '8.3', TAG),
                           ('more-8-4-capacity-and-time.md', 'Online for 8.4: how long will it take? Twelve sums', '8.4', TAG),
                           ('more-8-5-valid-or-not.md', 'Online for 8.5: valid or not? Twenty addresses', '8.5', TAG),
                           ('more-8-6-two-ways-to-send.md', 'Online for 8.6: two ways to send a message', '8.6', TAG),
                           ('more-8-7-cables-in-colour.md', 'Online for 8.7: the cables in colour', '8.7', TAG),
                           ('more-8-8-which-medium.md', 'Online for 8.8: which medium? Ten situations', '8.8', TAG),
                           ('more-8-9-which-device.md', 'Online for 8.9: which device? Fifteen situations', '8.9', TAG)]),
         ('Practise and revise', [('questions/index.md', '60 questions with answers, by type', 'the whole chapter', TAG),
                                  ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter', TAG),
                                  ('flashcards.md', 'Flashcards', 'the whole chapter', TAG)])]
t = '''# Chapter 8: Computer networks 1

*The online pages of Chapter 8 of Computer Science with Python, CBSE Class XII. The book has everything you need to learn the chapter; here you practise it.*

Alice sends a photo from her phone to Bob, who lives in another country. Each section of the chapter follows the photo a little further, and each page here belongs to one section.

'''
for title, rows in LINES:
    rows = [r for r in rows if (D / r[0]).exists()]
    if rows:
        t += f'## {title}\n\n| Online page | Tag | In the book |\n| --- | --- | --- |\n'
        t += ''.join(f'| [{a}]({p}) | {g} | {s} |\n' for p, a, s, g in rows) + '\n'
write('index.md', t)
