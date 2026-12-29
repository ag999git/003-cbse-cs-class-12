"""Chapter 5 Files and text files: the chapter's page (index.md), the table of every online page with its tag and the
place in the book it belongs to (29 Dec 2026; online plan v1, section 2). Every page of the folder must be in the
table. While the companion is being built (the plan's order of work), a planned page that is not made yet is left out
of the table and named when this runs; at the end every planned page must be there.
Run:  py -3.12 -X utf8 tools/ch05_index.py   (from the repository folder)."""
from ch05_common import D, checks, ok, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
PAGES = [
    ('The sections', [
        ('more-5-1-why-files.md', 'Online for 5.1: the three files byte by byte, why a ₹ takes three bytes', '5.1'),
        ('more-5-2-paths.md', 'Online for 5.2: the working folder, files in other folders, the `os` module', '5.2'),
        ('more-5-3-opening-and-closing.md', 'Online for 5.3: the file object, a file left open, `try` with files, '
                                            'what `with` does inside', '5.3'),
        ('more-5-4-the-six-modes.md', 'Online for 5.4: every mode run on one file, the `x` mode', '5.4'),
        ('see-it-which-mode.md', 'See it: which mode?', '5.4'),
        ('more-5-5-writing.md', 'Online for 5.5: what the user types, numbers, what is in the file?, the error log',
         '5.5'),
        ('more-5-6-reading.md', 'Online for 5.6: the four calls on three more files, the `while` loop, what does it '
                                'read?', '5.6'),
        ('more-5-7-seek-and-tell.md', 'Online for 5.7: the Windows and the Linux numbers, `seek()` in a binary file',
         '5.7'),
        ('see-it-the-file-pointer.md', 'See it: the file pointer', '5.6 and 5.7'),
        ('more-5-8-the-text-file-function.md', 'Online for 5.8: copy, delete a line, put in a line; twenty tests; '
                                               'trace it yourself', '5.8'),
        ('data-files.md', 'The data files: every file of the chapter, to download', 'the whole chapter')]),
    ('Questions', [
        ('questions/index.md', '70 questions with answers, by type', 'the whole chapter')]),
    ('Practise and revise', [
        ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter'),
        ('revise-exam-bytes.md', 'The Exam Bytes and Quick checks in one place', 'the whole chapter'),
        ('practice-trace-it-yourself.md', 'Trace it yourself: six more text-file functions', '5.8 and the questions'),
        ('practice-colab-notebook.md', 'The Colab notebook: every program, to run and change', 'the whole chapter'),
        ('flashcards.md', 'Flashcards', 'the whole chapter'),
        ('glossary.md', 'Glossary', 'the whole chapter')]),
]


def main():
    listed, waiting = set(), []
    md = ('# Chapter 5: Files and text files\n\n*The online pages of Chapter 5 of Computer Science with Python, CBSE '
          'Class XII. Each QR code of the chapter opens one of the section pages; the rest are for practice and '
          'revision.*\n\n'
          'Every page is for the examination unless a box on it says otherwise: a **Beyond the syllabus** box is for '
          'further study. Every output and every file was made by running Python. The files the programs read are '
          'on the [data-files page](data-files.md).\n\n')
    # 29 Dec 2026 (Chapter 5 v4 review, point D, approved): the chapter's mind map, drawn by ch05_figures.mind_map()
    from ch05_common import site_fig
    import ch05_figures
    ch05_figures.mind_map()
    md += ('## The chapter at a glance\n\n'
           + site_fig('c05-mind-map.png', 'Mind map of Chapter 5', 'The eight sections of the chapter, each with its '
                      'key points. Open a section\'s page from the tables below.', 760))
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
