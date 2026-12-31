"""Chapter 7 Stack: the chapter's page (index.md), the table of every online page with its tag and the place in the
book it belongs to (31 Dec 2026; online plan v1, section 2, O7-1). Every page of the folder must be in the table.
While the companion is being built (the plan's order of work), a planned page that is not made yet is left out of the
table and named when this runs; at the end every planned page must be there. The mind map is added in step 4.
Run:  py -3.12 -X utf8 tools/ch07_index.py   (from the repository folder)."""
from ch07_common import D, IMG, checks, ok, site_fig, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
PAGES = [
    ('The sections', [
        ('more-7-1-data-structures-and-the-stack.md', 'Online for 7.1: the Back button, Undo and "recently viewed" '
         'as stacks; the queue; Undo and Redo', '7.1'),
        ('more-7-2-the-operations.md', 'Online for 7.2: the height of the stack, underflow and overflow, ten "the '
         'stack after these operations"', '7.2'),
        ('more-7-3-a-stack-with-a-list.md', 'Online for 7.3: a stack of records, `pop(0)` timed against `pop()`, a '
         'list used with discipline, ten "what does it print?"', '7.3'),
        ('see-it-the-stack.md', 'See it: the stack', '7.2 and 7.3'),
        ('more-7-4-the-stack-as-functions.md', 'Online for 7.4: the practical built one function at a time, a '
         'stack of records, a global stack, two names for one list', '7.4'),
        ('more-7-5-the-papers-programs.md', 'Online for 7.5: a nested list, the last five items, a dictionary\'s '
         'values, the parentheses as a graph; postfix and `deque`', '7.5'),
        ('see-it-matching-parentheses.md', 'See it: matching parentheses', '7.5'),
        ('practise-the-3-mark-stack-question.md', 'Practise: the 3-mark stack question: the four patterns, twelve '
         'tasks, three test tables', '7.4 and 7.5')]),
    ('Questions', [
        ('questions/index.md', '60 questions with answers, by type', 'the whole chapter')]),
    ('Practise and revise', [
        ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter'),
        ('revise-exam-bytes.md', 'The Exam Bytes and Quick checks in one place', 'the whole chapter'),
        ('practice-trace-it-yourself.md', 'Trace it yourself: pop all, reverse, brackets and the largest odd '
         'number', '7.4 and 7.5'),
        ('practice-colab-notebook.md', 'The Colab notebook: every program, to run and change', 'the whole chapter'),
        ('flashcards.md', 'Flashcards', 'the whole chapter'),
        ('glossary.md', 'Glossary', 'the whole chapter')]),
]


def main():
    listed, waiting = set(), []
    md = ('# Chapter 7: Stack\n\n*The online pages of Chapter 7 of Computer Science with Python, CBSE Class XII. '
          'Each QR code of the chapter opens one of the section pages; the rest are for practice and revision.*\n\n'
          'Every page is for the examination unless a box on it says otherwise: a **Beyond the syllabus** box is for '
          'further study. Every output was made by running Python, and every program carries comments, as in the '
          'book.\n\n')
    if (IMG / 'c07-mind-map.png').exists():
        md += ('## The chapter at a glance\n\n'
               + site_fig('c07-mind-map.png', 'Mind map of Chapter 7', 'The five sections of the chapter, each with '
                          'its key points. Open a section\'s page from the tables below.', 760))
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
