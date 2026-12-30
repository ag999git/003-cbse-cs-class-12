"""Chapter 6 Binary files and CSV files: the chapter's page (index.md), the mind map and the table of every online page
with its tag and the place in the book it belongs to (30 Dec 2026; online plan v1, section 2, O6-9). Every page of the
folder must be in the table. While the companion is being built (the plan's order of work), a planned page that is not
made yet is left out of the table and named when this runs; at the end every planned page must be there.
Run:  py -3.12 -X utf8 tools/ch06_index.py   (from the repository folder)."""
from ch06_common import D, checks, ok, site_fig, write

TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'
PAGES = [
    ('Part A: binary files', [
        ('more-6-1-binary-files-and-pickle.md', 'Online for 6.1: three routes for one list, the bytes of a pickle, '
                                                'unsafe pickles and JSON', '6.1'),
        ('more-6-2-dump-and-load.md', 'Online for 6.2: the file growing, each `load()`, tuples and dictionaries, the '
                                      'end of a file, eight "what does it print?"', '6.2'),
        ('more-6-3-create-add-show.md', 'Online for 6.3: the records as a grid, `wb` and `ab` run three times, one '
                                        'dictionary for the file, five functions', '6.3'),
        ('more-6-4-search.md', 'Online for 6.4: search by name, `found` traced, the copy as a filter, six tasks',
         '6.4'),
        ('more-6-5-update.md', 'Online for 6.5: memory and disk, the `rb+` update in full, six updates', '6.5'),
        ('see-it-the-binary-file.md', 'See it: the binary file', '6.2, 6.3 and 6.5')]),
    ('Part B: CSV files', [
        ('more-6-6-csv-and-writer.md', 'Online for 6.6: a spreadsheet, commas in a value, two round trips, what '
                                       '`writerow()` takes, five tasks', '6.6'),
        ('more-6-7-csv-reader.md', 'Online for 6.7: the largest order, the total for each item, the running total, '
                                   'six tasks', '6.7'),
        ('see-it-the-csv-reader.md', 'See it: the CSV reader', '6.7'),
        ('more-6-8-text-binary-or-csv.md', 'Text, binary or CSV? Three cards and ten tasks', '6.8'),
        ('data-files.md', 'The data files: every file of the chapter, to download', 'the whole chapter')]),
    ('Questions', [
        ('questions/index.md', '80 questions with answers, by type', 'the whole chapter')]),
    ('Practise and revise', [
        ('revise-one-page-summary.md', 'One-page summary', 'the whole chapter'),
        ('revise-exam-bytes.md', 'The Exam Bytes and Quick checks in one place', 'the whole chapter'),
        ('practice-trace-it-yourself.md', 'Trace it yourself: update, search, copy and the CSV total',
         '6.4, 6.5 and 6.7'),
        ('practice-colab-notebook.md', 'The Colab notebook: every program, to run and change', 'the whole chapter'),
        ('flashcards.md', 'Flashcards', 'the whole chapter'),
        ('glossary.md', 'Glossary', 'the whole chapter')]),
]


def main():
    listed, waiting = set(), []
    md = ('# Chapter 6: Binary files and CSV files\n\n*The online pages of Chapter 6 of Computer Science with Python, '
          'CBSE Class XII. Each QR code of the chapter opens one of the section pages; the rest are for practice and '
          'revision.*\n\n'
          'Every page is for the examination unless a box on it says otherwise: a **Beyond the syllabus** box is for '
          'further study. Every output and every file was made by running Python. The files the programs read are '
          'on the [data-files page](data-files.md).\n\n')
    import ch06_figures
    ch06_figures.mind_map()
    md += ('## The chapter at a glance\n\n'
           + site_fig('c06-mind-map.png', 'Mind map of Chapter 6', 'The eight sections of the chapter, each with its '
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
