"""Chapter 1 Python revision 1: the chapter's page (index.md): the table of every online page and the place in the book
it belongs to, and the eight-line pre-test of section 1.1 (28 Dec 2026; online plan v1, section 2). Every page in the
table must exist, and every page of the folder must be in the table.
Run:  py -3.12 -X utf8 tools/ch01_index.py   (from the repository folder)."""
import re

from ch01_common import D, MD, checks, ok, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
PAGES = [
    ('The sections', [
        ('more-1-2-tokens.md', 'Online for 1.2: tokens of every line, forty names sorted', '1.2'),
        ('more-1-3-types-input-output.md', 'Online for 1.3: every type tried, twenty `print()` lines', '1.3'),
        ('more-1-4-names-and-objects.md', 'Online for 1.4: names and objects step by step, mutable or immutable, '
                                          'identity', '1.4'),
        ('more-1-5-type-conversion.md', 'Online for 1.5: implicit or explicit, conversions that fail', '1.5'),
        ('more-1-6-operators.md', 'Online for 1.6: `//` and `%` on the number line, forty `and` and `or`', '1.6'),
        ('more-1-7-precedence.md', 'Online for 1.7: fifty expressions to evaluate', '1.7'),
        ('see-it-operator-lab.md', 'See it: the operator lab', '1.7'),
        ('more-1-8-conditions.md', 'Online for 1.8: the order of `elif`, truthy and falsy', '1.8'),
        ('more-1-9-loops.md', 'Online for 1.9: `break` and `continue` turn by turn, the loop `else`', '1.9'),
        ('see-it-trace-it-yourself.md', 'See it: trace it yourself (eighteen loops)', '1.9'),
        ('more-1-10-kinds-of-error.md', 'Online for 1.10: reading an error message, which kind?', '1.10')]),
    ('Questions', [('questions/index.md', '80 questions with answers, by type', 'the whole chapter')]),
    ('Practise and revise', [
        ('revise-self-test.md', 'How much do you remember? Thirty lines', '1.1'),
        ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter'),
        ('revise-exam-bytes.md', 'The Exam Bytes and the twelve traps', 'the whole chapter'),
        ('practice-colab-notebook.md', 'The Colab notebook: every program, to run and change', 'the whole chapter'),
        ('flashcards.md', 'Flashcards', 'the whole chapter'),
        ('glossary.md', 'Glossary', 'the whole chapter')]),
    # X1-3 (28 Dec 2026): the Exam Bytes and common mistakes of the Class XI book, grouped by section
    ('From the Class XI book', [
        ('from-class-xi/index.md', 'From the Class XI book: what is here', 'the whole chapter'),
        ('from-class-xi/exam-bytes.md', 'The 47 Exam Bytes of Class XI Chapters 6 to 11', '1.2 to 1.10'),
        ('from-class-xi/common-mistakes.md', 'The 35 common mistakes of Class XI Chapters 6 to 11', '1.2 to 1.10'),
        ('from-class-xi/figures.md', '38 figures of Class XI Chapters 6 to 11', '1.2 to 1.10')]),
]


def main():
    listed = set()
    md = ('# Chapter 1: Python revision 1\n\n*The online pages of Chapter 1 of Computer Science with Python, CBSE Class '
          'XII. Each QR code of the chapter opens one of the section pages; the rest are for practice and revision.*\n\n'
          'Chapter 1 revises the Python of Class XI that the board paper asks: tokens, types, names and objects, '
          'conversion, operators, precedence, conditions, loops and errors. The Class XI book teaches each of them in '
          'full; each section page here links to its Class XI chapter. Every page is for the examination unless a box '
          'on it says otherwise: a **Know more** box is sometimes asked. Every output and every error message was made '
          'by running Python.\n\n')
    pre = re.search(r'Table: How much do you remember\?[^\n]*\n\n(\|.*?)\n\n\*\*Answers\.\*\* (.*?)\n', MD, re.S)
    ok(pre, 'the pre-test of 1.1')
    md += ('## Before you start: how much do you remember?\n\nThe eight lines of section 1.1. Write down what each '
           'prints, then open the answers.\n\n' + pre.group(1) + '\n\n??? success "Answers"\n\n    ' + pre.group(2) +
           '\n\nFor thirty more, see the self-test under Practise and revise below.\n\n')
    for group, rows in PAGES:
        md += f'## {group}\n\n| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, title, where in rows:
            ok((D / f).exists(), f)
            listed.add(f)
            md += f'| [{title}]({f}) | {TAG} | {where} |\n'
        md += '\n'
    have = {p.relative_to(D).as_posix() for p in D.rglob('*.md')} - {'index.md'}
    have = {f for f in have if not f.startswith('questions/') or f == 'questions/index.md'}
    have = {f for f in have if not __import__('re').match(r'from-class-xi/ch\d\d/', f)}   # X1-1: listed on from-class-xi/index.md
    ok(have == listed, sorted(have ^ listed))
    write('index.md', md, foot=False)
    return len(listed)


if __name__ == '__main__':
    n = main()
    print(n, 'pages in the table;', checks[0], 'checks passed')
