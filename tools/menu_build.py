"""Write the menu-order files (.pages, read by mkdocs-awesome-pages-plugin) for the website, 26 Nov 2026.

They set the order of the left-hand menu and give every folder a proper name ("Chapter 1: Computer System
Organisation" instead of "001 ch01 computer system organisation"). They never change a web address, so every printed
QR code keeps working. A chapter's menu name is taken from the first heading of its index.md.

Run from the repository root:  python tools/menu_build.py"""
import re
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent / 'book'


def put(folder, text):
    (folder / '.pages').write_text(text, encoding='utf-8')


def h1(md):
    m = re.search(r'^# (.+)$', md.read_text(encoding='utf-8'), re.M)
    return m.group(1).strip()


# Class XII (26 Dec 2026): only the entries that exist, so the strict build passes while the site grows
TOP = ['index.md', 'get-started', 'how-to-use.md', 'qr', 'unit-1', 'unit-2', 'unit-3', 'practical', 'model-papers',
       'flashcards']
put(BOOK, 'nav:\n' + ''.join(f'    - {e}\n' for e in TOP if (BOOK / e).exists()))
UNITS = {'unit-1': 'Unit I: Computational Thinking and Programming – 2',
         'unit-2': 'Unit II: Computer Networks',
         'unit-3': 'Unit III: Database Management',
         'practical': 'Practical work'}
n = u = 0
for folder, title in UNITS.items():
    if not (BOOK / folder).is_dir():  # Class XII: a unit folder comes with its first chapter
        continue
    u += 1
    put(BOOK / folder, f'title: "{title}"\n')
    for ch in sorted(p for p in (BOOK / folder).iterdir() if p.is_dir()):
        put(ch, f'title: "{h1(ch / "index.md")}"\n')
        n += 1
        if (ch / 'questions').is_dir():
            put(ch / 'questions', 'title: "Questions with answers"\n')
for folder, title in (('model-papers', 'Model papers'), ('flashcards', 'Flashcards')):
    if (BOOK / folder).is_dir():
        put(BOOK / folder, f'title: "{title}"\n')
print(f'menu files written: book, {u} units, {n} chapters')
