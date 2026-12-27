"""Chapter 3 Functions: the chapter's page (index.md), the table of every online page with its tag and the place in
the book it belongs to (27 Dec 2026; online plan v1, section 2). Every page in the table must exist, and every page of
the folder must be in the table. Run:  py -3.12 tools/ch03_index.py   (from the repository folder)."""
from ch03_pagekit import colour
from ch03_common import D, checks, ok, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
PAGES = [
    ('The sections', [
        ('more-3-1-why-and-types.md', 'Online for 3.1 and 3.2: five bills both ways, the built-in functions, modular '
                                      'programming', '3.1, 3.2'),
        ('more-3-3-creating-and-calling.md', 'Online for 3.3: broken headers, docstrings, define before you call, '
                                             'names', '3.3'),
        ('more-3-4-flow-of-execution.md', 'Online for 3.4: five flow-of-execution questions solved, the flowchart of '
                                          'a call', '3.4'),
        ('see-it-step-through.md', 'See it: step through a program', '3.4'),
        ('more-3-5-parameters-and-arguments.md', 'Online for 3.5: three more calls, every `TypeError`, formal and '
                                                 'actual', '3.5'),
        ('more-3-6-default-parameters.md', 'Online for 3.6: every call run, keyword arguments, the list default', '3.6'),
        ('more-3-7-returning-values.md', 'Online for 3.7: three round trips, `None`, unpacking, an early `return`',
         '3.7'),
        ('more-3-8-scope.md', 'Online for 3.8: the scopes of every program, `UnboundLocalError`, LEGB, closures', '3.8'),
        ('more-3-9-lists-and-dictionaries.md', 'Online for 3.9: the sheet and the card for every program, change or '
                                               'assign', '3.9'),
        ('more-3-10-modules.md', 'Online for 3.10: the store\'s module run, `__name__`, the four imports', '3.10'),
        ('more-3-11-programs.md', 'Online for 3.11: the four programs tested, return or display, twenty papers\' '
                                  'functions', '3.11'),
        ('see-it-function-lab.md', 'See it: the function lab', '3.11')]),
    ('Questions', [
        ('questions/index.md', '87 questions with answers, by type', 'the whole chapter')]),
    ('Practise and revise', [
        ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter'),
        ('revise-exam-bytes.md', 'The 14 Exam Bytes in one place', 'the whole chapter'),
        ('practice-flowcharts-of-the-programs.md', 'Flowcharts of the programs', '3.11 and the questions'),
        ('practice-colab-notebook.md', 'The Colab notebook: every program, to run and change', 'the whole chapter'),
        ('flashcards.md', 'Flashcards', 'the whole chapter'),
        ('glossary.md', 'Glossary', 'the whole chapter')]),
]


def main():
    listed = set()
    md = ('# Chapter 3: Functions\n\n*The online pages of Chapter 3 of Computer Science with Python, CBSE Class XII. '
          'Each QR code of the chapter opens one of the section pages; the rest are for practice and revision.*\n\n'
          'Every page is for the examination unless a box on it says otherwise: a **Know more** box is sometimes asked, '
          'and a **Beyond the syllabus** box is for further study. Every output and every error message was made by '
          'running Python.\n\n')
    for group, rows in PAGES:
        md += f'## {group}\n\n| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, title, where in rows:
            ok((D / f).exists(), f)
            listed.add(f)
            md += f'| [{title}]({f}) | {TAG} | {where} |\n'
        md += '\n'
    md += ('## The analogy of the chapter\n\nMeera manages the store, and her assistant Dev does small jobs for her '
           '(sections 3.5, 3.7 and 3.9). [Online for 3.5](more-3-5-parameters-and-arguments.md) draws it for more '
           'calls.\n\n') + colour('colour-meera-dev-labels.jpg')
    have = {p.relative_to(D).as_posix() for p in D.rglob('*.md')} - {'index.md'}
    have = {f for f in have if not f.startswith('questions/') or f == 'questions/index.md'}
    ok(have == listed, sorted(have ^ listed))
    write('index.md', md, foot=False)
    return len(listed)


if __name__ == '__main__':
    n = main()
    print(n, 'pages in the table;', checks[0], 'checks passed')
