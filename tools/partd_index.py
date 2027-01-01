"""The index pages of Part D online (Chapters 14, 15, 16 and the model papers; plan part-d-online-plan-v1.md, 2 and 4,
step 5a; 31 Dec 2026). Each page lists every item the plan builds for its chapter, in the order of the book; an item
is a link once its page exists, so the strict build passes while steps 5b to 5f are still to come, and a run at the
end of step 5 checks that every item is a link. Run: py -3.12 -X utf8 tools/partd_index.py [--final]"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOK = ROOT / 'book'
TAG = '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'

CHAPTERS = {
    'practical/014-practical-file': {
        'title': 'Chapter 14: The practical examination and the report file',
        'intro': ('*The online pages of Chapter 14 of Computer Science with Python, CBSE Class XII: the report file, '
                  'kept and printed in your browser, its template, and practice for the lab test. Each QR code of the '
                  'chapter opens one of these pages.*'),
        'groups': [
            ('The report file (14.2)', [
                ('workbook/index.md', 'The practical workbook: every entry of Table 14.2 and 15 more programs, with '
                 'their aims, test inputs and hints; type your entries, and print your file', '14.2'),
                ('program-15-in-full.md', 'Program 15 in full: the case program on an order ID, as a model entry',
                 '14.2'),
                ('program-14-two-more-tasks.md', 'Program 14 with two more tasks: add a product, change a price',
                 '14.2'),
                ('flowcharts.md', 'The flowcharts of the 15 programs of Table 14.2', '14.2'),
            ]),
            ('Keeping the file (14.4)', [
                ('practical-book.md', 'Your practical file: the whole report file ready to print and fill in by '
                 'hand, in A4, long paper and Letter, with a size guide and filled-in examples', '14.4'),
                ('file-template.md', 'The file template: cover, certificate, index and blank entries, as Word and '
                 'PDF', '14.4'),
            ]),
            ('The lab test (14.5)', [
                ('practice-slips/index.md', 'Twenty practice slips: one Python problem and four SQL queries each, '
                 'with model answers and their marks', '14.5'),
            ]),
            ('The examination itself (14.1)', [
                ('cbse-guidelines.md', 'What CBSE\'s guidelines for the practical examination say, with the link '
                 'to CBSE\'s own document', '14.1'),
                ('for-teachers.md', 'For teachers: what the workbook is and what it keeps', 'the chapter'),
            ]),
        ],
    },
    'practical/015-project-guide': {
        'title': 'Chapter 15: The project',
        'intro': ('*The online pages of Chapter 15 of Computer Science with Python, CBSE Class XII: the worked project '
                  'in full, a model report, a report template and twelve ideas to start from.*'),
        'groups': [
            ('The worked project (15.2)', [
                ('worked-project.md', 'The worked project in full: the store\'s orders and GST invoice on a CSV file, '
                 'with every run of its test table', '15.2'),
                ('worked-project-mysql.md', 'The same project with MySQL', '15.2'),
                ('model-report.md', 'The model report, under the eight headings of section 15.4', '15.2 and 15.4'),
                ('report-template.md', 'The report template, as Word and PDF', '15.4'),
            ]),
            ('Choosing a project (15.3)', [
                ('twelve-ideas.md', 'Twelve ideas, each with its data, its menu and the first two steps of its '
                 'plan', '15.3'),
            ]),
        ],
    },
    'practical/016-viva-bank': {
        'title': 'Chapter 16: Viva questions',
        'intro': ('*The online pages of Chapter 16 of Computer Science with Python, CBSE Class XII: the viva bank, by '
                  'chapter, and its flashcards.*'),
        'groups': [
            ('The viva bank', [
                ('viva-bank.md', 'The viva bank: questions with short spoken answers, by chapter', 'the chapter'),
                ('flashcards.md', 'Flashcards: turn each question over to see its answer', 'the chapter'),
            ]),
        ],
    },
    'model-papers': {
        'title': 'Model papers',
        'intro': ('*Model papers in the pattern of the CBSE sample question paper 2026–27: 70 marks, 37 questions in '
                  'Sections A to E, with marking schemes. Model paper 1 is printed in the book.*'),
        'groups': [
            ('The papers', [
                ('paper-1.md', 'Model paper 1: what it covers, and its data files to run the answers', 'the book'),
                ('paper-2.md', 'Model paper 2, with its marking scheme, and as a PDF', 'online only'),
                ('paper-3.md', 'Model paper 3, with its marking scheme, and as a PDF', 'online only'),
            ]),
        ],
    },
}


def main():
    final = '--final' in sys.argv
    missing = []
    for folder, ch in CHAPTERS.items():
        d = BOOK / folder
        d.mkdir(parents=True, exist_ok=True)
        out = [f"# {ch['title']}", '', ch['intro'], '']
        for head, items in ch['groups']:
            out += [f'## {head}', '', '| Online page | Tag | In the book |', '|---|---|---|']
            for path, text, where in items:
                if (d / path).exists():
                    out.append(f'| [{text}]({path}) | {TAG} | {where} |')
                else:
                    out.append(f'| {text} *(to come)* | {TAG} | {where} |')
                    missing.append(f'{folder}/{path}')
            out.append('')
        (d / 'index.md').write_text('\n'.join(out), encoding='utf-8')
    print(len(CHAPTERS), 'index pages;', len(missing), 'items still to come')
    for m in missing:
        print('  to come:', m)
    if final:
        assert not missing, 'step 5 is not finished'


main()
