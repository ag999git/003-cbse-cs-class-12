"""Chapter 2 Python revision 2: the chapter's page (index.md): the table of every online page and the place in the book
it belongs to, the eight-line pre-test of the chapter, and the Beyond links (28 Dec 2026; online plan
01-chapters/ch02-python-revision-2/ch02-online-plan-v1.md, section 2; O2-10: links only, to the Class XI Beyond pages
of Chapters 12 to 15). Every page in the table must exist, and every page of the folder must be in the table.
Made from tools/ch01_index.py (Chapter 1 is unchanged).
Run:  py -3.12 -X utf8 tools/ch02_index.py   (from the repository folder)."""
import re

from ch02_common import D, MD, checks, ok, write
from ch02_pagekit import C12, C13, C14, C15, xi_link, xi_title

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
FURTHER = '<span class="syl-tag syl-tag--further">Further study</span>'
PAGES = [
    ('The sections', [
        ('more-2-1-positions-and-slices.md', 'Online for 2.1: positions and slices, twenty negative steps', '2.1'),
        ('more-2-2-strings.md', 'Online for 2.2: where `split()` and `partition()` cut, thirty methods with a trap',
         '2.2'),
        ('more-2-3-lists.md', 'Online for 2.3: a list after each method, thirty list outputs', '2.3'),
        ('more-2-4-tuples.md', 'Online for 2.4: `+=` on a list and on a tuple, twenty tuple questions', '2.4'),
        ('more-2-5-dictionaries.md', 'Online for 2.5: a dictionary filled in a loop, thirty statements and outputs',
         '2.5'),
        ('more-2-6-modules.md', 'Online for 2.6: the turns of the book\'s questions, fifteen possible outputs', '2.6')]),
    ('Questions', [('questions/index.md', '93 questions with answers, by type', 'the whole chapter')]),
    ('Practise and revise', [
        ('revise-self-test.md', 'How much do you remember? Thirty lines', 'the start of the chapter'),
        ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter'),
        ('revise-exam-bytes.md', 'The eight Exam Bytes and the Spot-the-error table', 'the whole chapter'),
        ('practice-trace-it-yourself.md', 'Trace it yourself: eleven loops over strings, lists and dictionaries',
         'Q27, Q28, Q33'),
        ('practice-colab-notebook.md', 'The Colab notebook: every program, to run and change', 'the whole chapter'),
        ('flashcards.md', 'Flashcards', 'the whole chapter'),
        ('glossary.md', 'Glossary', 'the whole chapter')]),
    ('From the Class XI book', [
        ('from-class-xi/index.md', 'From the Class XI book: what is here', 'the whole chapter'),
        ('from-class-xi/exam-bytes.md', 'The 52 Exam Bytes of Class XI Chapters 12 to 16', '2.1 to 2.6'),
        ('from-class-xi/common-mistakes.md', 'The 27 common mistakes of Class XI Chapters 12 to 16', '2.1 to 2.6'),
        ('from-class-xi/figures.md', '32 figures of Class XI Chapters 12 to 16', '2.1 to 2.6')]),
]
BEYOND = [(C12 + 'beyond-more-about-strings', '2.2'), (C13 + 'beyond-more-about-lists', '2.3'),
          (C14 + 'beyond-more-about-tuples', '2.4'), (C15 + 'beyond-more-about-dictionaries', '2.5')]


def main():
    listed = set()
    md = ('# Chapter 2: Python revision 2\n\n*The online pages of Chapter 2 of Computer Science with Python, CBSE Class '
          'XII. Each QR code of the chapter opens one of the section pages; the rest are for practice and revision.*\n\n'
          'Chapter 2 revises the collections of Class XI that the board paper asks: positions and slices, strings, '
          'lists, tuples and dictionaries, and the modules `math`, `random` and `statistics`. The Class XI book teaches '
          'each of them in full; each section page here links to its Class XI chapter. Every page is for the '
          'examination unless it is tagged otherwise. Every output and every error message was made by running '
          'Python.\n\n')
    pre = re.search(r'Table: How much do you remember\?[^\n]*\n\n(\|.*?)\n\n\*\*Answers\.\*\* (.*?)\n', MD, re.S)
    ok(pre, 'the pre-test of the chapter')
    md += ('## Before you start: how much do you remember?\n\nThe eight lines at the start of the chapter. Write down '
           'what each prints, then open the answers.\n\n' + pre.group(1) + '\n\n??? success "Answers"\n\n    '
           + pre.group(2) + '\n\nFor thirty more, see the self-test under Practise and revise below.\n\n')
    for group, rows in PAGES:
        md += f'## {group}\n\n| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, title, where in rows:
            ok((D / f).exists(), f)
            listed.add(f)
            md += f'| [{title}]({f}) | {TAG} | {where} |\n'
        md += '\n'
    md += ('## Beyond the syllabus\n\nFor further study only: none of it is in the syllabus or the papers. The Class XI '
           'site has a page of more about each collection (comprehensions, sets, more ways to sort and search); this '
           'chapter adds nothing new to them.\n\n| Class XI page | Tag | For |\n|---|---|---|\n')
    for path, sec in BEYOND:
        md += f'| [{xi_title(path)}]({xi_link(path)}) | {FURTHER} | {sec} |\n'
    md += '\n'
    have = {p.relative_to(D).as_posix() for p in D.rglob('*.md')} - {'index.md'}
    have = {f for f in have if not f.startswith('questions/') or f == 'questions/index.md'}
    have = {f for f in have if not re.match(r'from-class-xi/ch\d\d/', f)}   # X1-1: listed on from-class-xi/index.md
    ok(have == listed, sorted(have ^ listed))
    write('index.md', md, foot=False)
    return len(listed)


if __name__ == '__main__':
    n = main()
    print(n, 'pages in the table,', len(BEYOND), 'Beyond links;', checks[0], 'checks passed')
