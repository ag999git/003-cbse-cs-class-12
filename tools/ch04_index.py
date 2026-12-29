"""Chapter 4 Exception handling: the chapter's page (index.md), the table of every online page with its tag and the
place in the book it belongs to (28 Dec 2026, late night; online plan v1, section 2). Every page of the folder must be
in the table. While the companion is being built (the plan's order of work), a planned page that is not made yet is
left out of the table and named when this runs; at the end every planned page must be there.
Run:  py -3.12 -X utf8 tools/ch04_index.py   (from the repository folder)."""
from ch04_common import D, checks, ok, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
PAGES = [
    ('The sections', [
        ('more-4-1-when-a-program-stops.md', 'Online for 4.1: the three kinds of error in full, error and exception, '
                                             'catching a syntax error', '4.1'),
        ('more-4-2-built-in-exceptions.md', 'Online for 4.2: every exception of the table, name the exception, the '
                                            'family of exceptions', '4.2'),
        ('more-4-3-try-and-except.md', 'Online for 4.3: step through `try`, ask again, what is printed?', '4.3'),
        ('more-4-4-more-than-one-except.md', 'Online for 4.4: the order of the handlers, what a general handler '
                                             'hides, `as e`, `raise` and `assert`', '4.4'),
        ('more-4-5-else-and-finally.md', 'Online for 4.5: Figure 4.1 path by path, twelve more traced, `with`', '4.5'),
        ('see-it-which-blocks-run.md', 'See it: which blocks run', '4.5'),
        ('more-4-6-putting-it-together.md', 'Online for 4.6: the bill-split app run eight ways, make it safe, `try` '
                                            'with files', '4.6')]),
    ('Questions', [
        ('questions/index.md', '60 questions with answers, by type', 'the whole chapter')]),
    ('Practise and revise', [
        ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter'),
        ('revise-exam-bytes.md', 'The 10 Exam Bytes and 3 Quick checks in one place', 'the whole chapter'),
        ('practice-trace-it-yourself.md', 'Trace it yourself: six more programs', '4.5 and the questions'),
        ('practice-colab-notebook.md', 'The Colab notebook: every program, to run and change', 'the whole chapter'),
        ('flashcards.md', 'Flashcards', 'the whole chapter'),
        ('glossary.md', 'Glossary', 'the whole chapter')]),
]


def main():
    listed, waiting = set(), []
    md = ('# Chapter 4: Exception handling\n\n*The online pages of Chapter 4 of Computer Science with Python, CBSE '
          'Class XII. Each QR code of the chapter opens one of the section pages; the rest are for practice and '
          'revision.*\n\n'
          'Every page is for the examination unless a box on it says otherwise: a **Know more** box is sometimes asked, '
          'and a **Beyond the syllabus** box is for further study. Every output and every error message was made by '
          'running Python.\n\n')
    for group, rows in PAGES:
        have = [(f, t, w) for f, t, w in rows if (D / f).exists()]
        waiting += [f for f, _, _ in rows if not (D / f).exists()]
        if not have:
            continue
        md += f'## {group}\n\n| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, title, where in have:
            listed.add(f)
            md += f'| [{title}]({f}) | {TAG} | {where} |\n'
        md += '\n'
    have = {p.relative_to(D).as_posix() for p in D.rglob('*.md')} - {'index.md'}
    have = {f for f in have if not f.startswith('questions/') or f == 'questions/index.md'}
    ok(have == listed, sorted(have ^ listed))
    write('index.md', md, foot=False)
    return len(listed), waiting


if __name__ == '__main__':
    n, waiting = main()
    print(n, 'pages in the table;', checks[0], 'checks passed')
    if waiting:
        print('not made yet:', ', '.join(waiting))
