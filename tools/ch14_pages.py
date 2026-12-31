"""Chapter 14 online, step 5e (31 Dec 2026; plan part-d-online-plan-v1.md, 3.8 and 3.9, OD-12):
cbse-guidelines.md, CBSE's guidelines for the practical examination in our words, with the link to CBSE's own PDF
(not a copy); every fact is matched by program against the text of the local copy of that PDF.
for-teachers.md, as the Class XI page, for the Class XII workbook: its counts and labels are read from the workbook
pages and workbook.js; no e-mail address and no teachers' kit.
Run: py -3.12 -X utf8 tools/ch14_pages.py (it calls py -3.10 for the PDF's text)."""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
PDF = PROJECT / '00-sources' / 'papers' / 'Guidelines_SOP_Practical_Examination_01122025.pdf'
URL = 'https://www.cbse.gov.in/cbsenew/documents/Guidelines_SOP_Practical_Examination_01122025.pdf'
P = ROOT / 'book' / 'practical' / '014-practical-file'
FAILS, CHECKS = [], [0]


def ok(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


def pdf_text():
    code = ('import sys, pymupdf\nd = pymupdf.open(sys.argv[1])\n'
            'sys.stdout.buffer.write("\\n".join(p.get_text() for p in d).encode("utf-8"))\n'
            'sys.stderr.write(str(len(d)))')
    r = subprocess.run(['py', '-3.10', '-c', code, str(PDF)], capture_output=True)
    ok(r.returncode == 0, r.stderr[-300:])
    return r.stdout.decode('utf-8'), int(r.stderr.decode().strip().split()[-1])


# ------------------------------------------------------------------ the guidelines page
# each point in our words, and the words of CBSE's text it rests on (matched with the spaces made single)
POINTS = [
    ('Who examines you', 'An **external examiner appointed by CBSE** conducts the examination, with your own teacher '
     'as the **internal examiner**. Both are in the laboratory, and both give the marks.',
     ['can only be conducted by an external examiner appointed by the Board']),
    ('Your batch', 'Students are examined in **batches of up to 30**. A whole batch is examined together on the same '
     'day, and its marks are uploaded to CBSE **on that day**. Once uploaded, they are not corrected.',
     ['batches of 30 students each', 'of 30 students shall be completed together on the same']),
    ('The lab-test problem', 'The problem you solve is chosen from the list of practicals that CBSE sends, by the two '
     'examiners together. So it is not known to you in advance: practise every kind (the [practice slips]'
     '(practice-slips/index.md) give twenty).',
     ['should be done through consensus of both the Examiners, External and Internal']),
    ('The viva', 'Both examiners ask the questions, and they are about **your project or the practical you have just '
     'done**, not general questions on the subject. Know every line of your own programs (Chapter 16 of the book, and '
     'the [viva bank](../016-viva-bank/index.md)).',
     ['should be asked by both the Examiners', 'Questions of more general nature should be avoided']),
    ('The project', 'A project that shows **real effort and your own ideas** is to get high marks; one of a routine, '
     'copied kind only average marks. This is why Chapter 15 asks you to choose a problem someone really has, and '
     'to build it your own way.',
     ['considerable amount of effort and originality', 'routine or stereotyped nature should only receive mediocre marks']),
    ('How the marks are set', 'The examiners follow the marking scheme CBSE gives with the list of practicals. They try '
     'to agree on each student\'s marks; if they still differ by one or two marks, you get the **average**. The marks '
     'of the file, the viva, the project and the practical are shown **separately**, with the total.',
     ['marking scheme which is given in the List of Practicals', 'the average marks should be awarded',
      'Viva, Project and Practical must be separately shown']),
    ('A fraction is rounded up', 'No mark is uploaded as a fraction: a fraction in the total is raised to the next '
     'whole number, so **25.5 becomes 26**.',
     ['No fractional marks should be uploaded', 'if a student gets 25.5 Marks, it should be entered as 26']),
    ('A photograph', 'The school uploads a **group photograph of each batch**, taken in the laboratory during the '
     'examination, with the examiners in it.',
     ['group photograph of each batch during the practical examination', 'taken in the laboratory']),
    ('The dates', 'For 2025–26 the practical examinations of regular schools ran from **1 January to 14 February '
     '2026**; schools in winter-bound areas held them in November and December 2025. Your school tells you your own '
     'date.',
     ['1st January, 2026 to 14th February, 2026', '06th November, 2025']),
]


def guidelines(text, pages):
    flat = re.sub(r'\s+', ' ', text)
    ok(pages == 27, ('pages', pages))
    for words in ['GUIDELINES AND STANDARD OPERATING PROCEDURES FOR CONDUCT OF PRACTICAL EXAMINATIONS',
                  'CLASSES X & XII-2025-26', 'CLASS-XII']:
        ok(words.lower() in flat.lower(), words)
    for head, body, rests in POINTS:
        for w in rests:
            ok(w.lower() in flat.lower(), (head, w))
    t = ['---\nrobots: noindex\n---',
         '# CBSE\'s guidelines for the practical examination',
         '*Chapter 14 · Section 14.1 · What CBSE\'s own guidelines say about the day of the practical examination, '
         'told in our words for a student. This page does not copy them: read CBSE\'s document for the exact words.*',
         '**The document.** Before each session\'s examinations CBSE issues its *Guidelines and Standard Operating '
         'Procedures for Conduct of Practical Examinations, Project and Internal Assessment*, for its schools and '
         f'examiners. The latest when this book was written is for Classes X and XII, 2025–26, a PDF of {pages} pages: '
         f'[CBSE\'s guidelines for the practical examination (PDF)]({URL}). Most of it is for the school (how to '
         'make batches, upload marks and send the answer books). The points below are those that matter to you, the '
         'student. A new edition may change a detail: what your school and CBSE tell you comes first.',
         '## The points for you']
    for head, body, _ in POINTS:
        t.append(f'**{head}.** {body}')
    t += ['## What this means for your preparation',
          '- **The file** is checked on the day by an external examiner who has not seen you work all year: every entry must '
          'run, and you must be able to explain it ([the practical workbook](workbook/index.md)).\n'
          '- **The lab test** is a problem you meet for the first time: practise slips in the time the test gives.\n'
          '- **The viva and the project** are about your own work: what you did, why, and what you would change.',
          '---',
          '*Source: CBSE, Guidelines and Standard Operating Procedures for Conduct of Practical Examinations, Project '
          'and Internal Assessment, Classes X and XII, 2025–26. Each point above was checked against that document.*',
          '**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 14, section 14.1.']
    (P / 'cbse-guidelines.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')


# ------------------------------------------------------------------ the page for teachers
def teachers():
    wb = sorted(x.stem for x in (P / 'workbook').glob('*.md') if x.stem != 'index')
    kinds = {k: sum(1 for x in wb if x[0] == k) for k in 'tmksc'}
    ok(len(wb) == 39 and kinds == {'t': 15, 'm': 9, 'k': 6, 's': 5, 'c': 4}, ('workbook', kinds))
    js = (ROOT / 'book' / 'assets' / 'javascripts' / 'workbook.js').read_text(encoding='utf-8')
    parts = re.findall(r"\{ n: \d, label: '(Part \d · [^']+)'", js)
    ok(len(parts) == 3, parts)
    fields = [re.sub(r' \(.*\)$', '', f) for f in re.findall(r"\{ k: '\w+', label: '([^']+)' \}", js.split('var STUDENT')[1][:400])]
    ok(fields == ['Name', 'Class and section', 'Roll number', 'School', 'Session'], fields)
    cols = re.findall(r'<th>([^<]+)</th>', js.split("<h2>Index</h2>")[1][:400])
    ok(cols == ['S. No.', 'Program', 'Page', 'Date', 'Remark', 'Teacher’s sign'], cols)
    ok('my-practical-file-xii.json' in (P / 'workbook' / 'index.md').read_text(encoding='utf-8'), 'export name')
    for k in ['localStorage', 'Print my file', 'wb-cert']:
        ok(k in js, k)
    slips = re.findall(r'<div class="slip" id="slip-(\d\d)"', ''.join(
        x.read_text(encoding='utf-8') for x in (P / 'practice-slips').glob('slips-*.md')))
    ok(slips == [f'{i:02}' for i in range(1, 21)], ('slips', len(slips)))
    case = (P / 'workbook' / 'k25-case-price-tags.md').read_text(encoding='utf-8')
    ok('??? note "Check your output' in case, 'the case pages fold the output')
    for f in ['../015-project-guide/index.md', '../016-viva-bank/index.md', '../../model-papers/index.md',
              'file-template.md', 'flowcharts.md', 'cbse-guidelines.md']:
        ok((P / f).resolve().exists() or f == 'cbse-guidelines.md', f)
    plist = ''.join(f'\n    - {p}' for p in parts)
    t = ['# For teachers',
         '*Chapter 14 · How the report file of this book is made online, so that you can judge a file a student '
         'brings, and how a school can use the practice pages of Part D.*',
         '**What the workbook is.** The [practical workbook](workbook/index.md) is a set of web pages, one for each '
         f'of {len(wb)} entries: the {kinds["t"]} Python programs of Table 14.2 of the book (the eight practicals the '
         f'CBSE syllabus 2026–27 suggests come first), {kinds["m"]} more programs from the chapters, {kinds["k"]} '
         'case programs (one set of data with several small tasks), the five SQL sets S1 to S5 and the four '
         'Python–MySQL programs C1 to C4 of Chapter 13: more than the 15, 5 and 4 the syllabus asks. Each page gives '
         'the aim, three inputs to test with (a normal, a boundary and a wrong one), where the book works the '
         'problem, and a hint. **No page gives the program or the queries**: the hints say how to begin, never the '
         'code. On the case pages the expected output is in a box the student opens after running the program.',
         '**What it keeps, and where.** What a student types is saved in that student\'s own browser only (its local '
         'storage), as it is typed. There is no sign-in, no form and no server: nothing is sent to any website, and '
         'neither the author nor anyone else can see it. A student who changes computer moves the work with '
         '**Export my work** and **Import** (a small file, my-practical-file-xii.json). Clearing the browser\'s site '
         'data deletes it.',
         '**What the printed file holds.** **Print my file** takes the student\'s ' + ', '.join(
             f.lower() for f in fields[:-1]) + ' and session, then makes:',
         '1. a cover;\n'
         '2. a certificate page (left out if the student unticks it, when the school gives its own), with lines for '
         'your signature and the examiner\'s;\n'
         '3. an index with the columns ' + ', '.join(cols) + ', in three parts:' + plist + '\n'
         '4. one entry for each program or set the student wrote, each on a new page, with the parts A to H of '
         'Table 14.3 of the book: A the number, title and date; B the aim in the student\'s words; C the input and '
         'output (for an SQL set, the table); D the steps (the tasks); E the program (the queries); F the output of '
         'real runs; G what the student learnt; H an empty box for your remark and sign.',
         'Only what the student typed is printed: no hint, no test input and no text of the book. The browser prints '
         'it or saves it as a PDF; the student writes each entry\'s first page into the index by hand.',
         '**How you can check it.**',
         '- **Ask for a run.** The output in part F was typed by the student: ask for a run in front of you on one of '
         'the test inputs of the entry\'s page, and on one of your own.\n'
         '- **Ask for a change.** Section 14.5 of the book tells students that the examiner may ask them to change a '
         'line of their program; the viva questions of Chapter 16 start from the file in the same way.\n'
         '- **Compare with the book.** Each workbook page names where the book works the problem; a program copied '
         'from there is easy to see.\n'
         '- **The handwritten file.** If your school wants it handwritten, students can use the [file template]'
         '(file-template.md) (Word and PDF) and use the workbook only to plan and test.',
         '## Using the practice pages in school',
         f'- **A mock lab test.** The [{len(slips)} practice slips](practice-slips/index.md) are set as the lab test '
         'is: one Python problem (8 marks) and four SQL queries on one or two tables (4 marks). *Print slip N* prints '
         'one slip without its answers, to hand out; the model answer under each slip sets out its marks. One file '
         'makes all their tables in MySQL.\n'
         '- **A mock theory paper.** The [model papers](../../model-papers/index.md) follow the pattern of the CBSE '
         'sample paper. Model paper 1 is printed in the book with its marking scheme; its page here has the slot '
         'table and the files and tables its answers run on.\n'
         '- **Flowcharts.** The [flowcharts](flowcharts.md) of the 15 programs of Table 14.2, for part D of an '
         'entry.\n'
         '- **The project.** The [project guide](../015-project-guide/index.md): a worked project, a model report, '
         'a report template and twelve ideas.\n'
         '- **The viva.** The [viva bank](../016-viva-bank/index.md), with its flashcards.\n'
         '- **CBSE\'s guidelines.** [What they say for a student](cbse-guidelines.md), with the link to CBSE\'s own '
         'document.']
    (P / 'for-teachers.md').write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n')


def main():
    text, pages = pdf_text()
    guidelines(text, pages)
    teachers()
    print(CHECKS[0], 'checks;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
