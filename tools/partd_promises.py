"""Part D: does the website keep every promise of the printed Chapters 14 to 16 and of the Part D plan? (31 Dec 2026;
rule 6.43; 01-chapters/part-d-online-plan-v1.md, section 1, and the end of its section 4.)
  1. Each "Online for" paragraph of the current Chapters 14, 15 and 16: the number of items it says ("Three items")
     equals the items it names (in italics), and every named item is found online, with what the paragraph says it has.
  2. The plan's other promises: Program 15 (Table 14.2), a flowchart for every program of Table 14.2 (K14-9), the
     Chapter 11-13 pages linked from rows S2-S5 and C1-C4, Model papers 2 and 3 (PD10), For teachers (PD11), the
     guidelines page linking to CBSE's own PDF (OD-12).
  3. Every page of Part D: no "Asked in", no path of this computer, no code line wider than 72 characters; every page
     marked "do not list" has the copyright line; every link to a file of the site points to a file that exists.
Run:  py -3.12 -X utf8 tools/partd_promises.py   (from the repository folder)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
BOOK = ROOT / 'book'
P14, P15, P16 = (BOOK / 'practical' / d for d in ('014-practical-file', '015-project-guide', '016-viva-bank'))
MPD = BOOK / 'model-papers'
CH = PROJECT / '01-chapters'
FAILS, CHECKS = [], [0]
COUNT = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4}


def ok(cond, what):
    CHECKS[0] += 1
    if not cond:
        FAILS.append(what)
        print('PROBLEM:', what)


def read(p):
    ok(p.exists(), ('a page', str(p.relative_to(ROOT))))
    return p.read_text(encoding='utf-8') if p.exists() else ''


def current(folder, stem):
    """The newest version vN of a chapter (not a sample or a working file -vN-1)."""
    vs = [(int(m[1]), f) for f in (CH / folder).glob(f'{stem}-v*.md') if (m := re.fullmatch(stem + r'-v(\d+)\.md',
                                                                                             f.name))]
    return max(vs)[1].read_text(encoding='utf-8')


def online_paras(md):
    return re.findall(r'^(?:\{qr:\d+\} )?\*\*Online for ([^.]+(?:\.\d)?)\.\*\* (\w+) items?\. (.+)$', md, re.M)


def named(text):
    return [re.sub(r'[:,]+$', '', m).strip() for m in re.findall(r'\*([A-Z][^*]*?)\*', text)]


# ------------------------------------------------------------------ 1. the Online for paragraphs
def workbook():
    js = read(BOOK / 'assets' / 'javascripts' / 'workbook.js')
    entries = re.findall(r"id: '(\w+)'.*?page: '([\w-]+)',\s*title: '(.*?)',\s*book: '(.*?)',\s*(tries: \{.*?\})?",
                         js, re.S)
    ok(len(entries) == 39, ('39 workbook entries', len(entries)))
    groups = {}
    for wid, page, title, book, tries in entries:
        groups[wid[0]] = groups.get(wid[0], 0) + 1
        t = read(P14 / 'workbook' / f'{page}.md')
        ok(title and book, ('the aim and where the book works it', wid))
        if wid[0] in 'tmk':                        # the Python programs: test inputs, and a hint, never the program
            ok('normal:' in tries and 'boundary:' in tries, ('the inputs to test it with', wid))
            ok('**Before you start.**' in t, ('the hint', wid))
            before = '\n'.join(re.findall(r'```python\n(.*?)```', t.split('??? ')[0], re.S))
            ok(not re.search(r'^\s*(def|for|while|if|print)\b', before, re.M), ('no program before the folds', wid))
    ok(groups == {'t': 15, 'm': 9, 'k': 6, 's': 5, 'c': 4}, ('the workbook groups', groups))
    ok('Print my file' in js or 'Print my file' in read(P14 / 'workbook' / 'index.md'), 'it prints your file')
    return groups


def check_14(md):
    paras = online_paras(md)
    ok([p[0] for p in paras] == ['14.2', '14.4', '14.5'], [p[0] for p in paras])
    for sec, word, text in paras:
        names = named(text)
        ok(len(names) == COUNT[word], (sec, word, names))
        if sec == '14.2':
            ok(names == ['The practical workbook', 'Program 15', 'Case programs'], names)
            g = workbook()
            ok(g.get('t', 0) + g.get('m', 0) + g.get('k', 0) >= 15 + 15, 'every program of Table 14.2 and fifteen more')
            p15 = read(P14 / 'program-15-in-full.md')
            ok('order' in p15.lower() and '```python' in p15, 'Program 15 in full')
            p14 = read(P14 / 'program-14-two-more-tasks.md')
            ok('add' in p14.lower() and 'price' in p14.lower(), 'Program 14: add a product, change a price')
            ok(len(list((P14 / 'workbook').glob('k*-case-*.md'))) == 6, 'six case programs')
        if sec == '14.4':
            ok(names == ['The file template'], names)
            t = read(P14 / 'file-template.md')
            for ext in ('docx', 'pdf'):
                ok((BOOK / 'assets' / 'practical' / f'practical-file-template.{ext}').exists(), ('the template', ext))
                ok(f'practical-file-template.{ext}' in t, ('the template linked', ext))
            for part in ('cover', 'certificate', 'index'):
                ok(part in t.lower(), ('the template has', part))
        if sec == '14.5':
            ok(names == ['Practice slips'], names)
            slips = ''.join(read(f) for f in sorted((P14 / 'practice-slips').glob('slips-*.md')))
            nums = sorted(int(n) for n in re.findall(r'Print slip (\d+)', slips))
            ok(nums == list(range(1, 21)), ('twenty slips', nums))
            ok(slips.count('??? success "Model answer') >= 20, 'a model answer after a button')
            for w in ('Logic', 'Documentation', 'Code quality'):
                ok(w in slips, ('the marks in', w))


def check_15(md):
    paras = online_paras(md)
    ok([p[0] for p in paras] == ['15.2'], [p[0] for p in paras])
    for sec, word, text in paras:
        names = named(text)
        ok(names == ['The worked project', 'The report template', 'The twelve ideas'], names)
        ok(len(names) == COUNT[word], (sec, word))
        csv_v, sql_v = read(P15 / 'worked-project.md'), read(P15 / 'worked-project-mysql.md')
        ok('csv' in csv_v.lower() and 'mysql' in sql_v.lower(), 'the CSV and MySQL versions')
        ok('```text' in csv_v and '```text' in sql_v, 'every run of the test table shown')
        rep = read(P15 / 'model-report.md')
        heads = re.findall(r'^## (.+)$', rep, re.M)
        ok(len(heads) >= 5, ('the model report under the headings of 15.4', heads))
        ok(read(P15 / 'report-template.md') != '', 'the report template')
        ideas = re.findall(r'^## (.+)$', read(P15 / 'twelve-ideas.md'), re.M)
        ok(len(ideas) == 12, ('twelve ideas', len(ideas)))
        # Chapter 15 v4 (P15-1, P15-5): "Its flowchart is online"; the ideas with flowcharts and two steps solved
        if 'flowchart' in text.lower():
            pics = re.findall(r'!\[[^\]]*\]\(\.\./\.\./assets/images/ch15/([^)]+)\)', csv_v)
            ok(len(pics) == 4 and '## The flowcharts' in csv_v, ('the flowcharts of invoice.py', pics))
            for p in pics:
                ok((BOOK / 'assets' / 'images' / 'ch15' / p).exists(), ('a flowchart missing', p))
        if re.search(r'two steps solved|first two steps solved|steps 1 and 2', text, re.I):
            starts = sorted((P15 / 'ideas').glob('[01][0-9]-*.md'))
            ok(len(starts) == 12, ('a start for every idea', len(starts)))
            links = re.findall(r'\]\((ideas/\d\d-[a-z0-9-]+\.md)\)', read(P15 / 'twelve-ideas.md'))
            ok(sorted(links) == sorted(f'ideas/{s.name}' for s in starts), ('each idea links to its start', links))
            for s in starts:
                page = read(s)
                for h in ('## The start program', '## A run', '## The flowchart of', '## The test table'):
                    ok(h in page, (s.name, h))
                pic = re.search(r'!\[[^\]]*\]\(\.\./\.\./\.\./assets/images/ch15/([^)]+)\)', page)
                ok(pic and (BOOK / 'assets' / 'images' / 'ch15' / pic[1]).exists(), (s.name, 'its flowchart'))
                for d in re.findall(r'\]\(\.\./\.\./\.\./(assets/project/ideas/[^)]+)\)', page):
                    ok((BOOK / d).exists(), (s.name, 'a download missing', d))


def check_16(md):
    paras = online_paras(md)
    ok([p[0] for p in paras] == ['Chapter 16'], [p[0] for p in paras])
    for sec, word, text in paras:
        names = named(text)
        ok(names == ['The viva bank'], names)
        bank = read(P16 / 'viva-bank.md')
        new = int(re.search(r'(\d+) viva questions with spoken answers', bank)[1])
        cards = [ln for ln in read(BOOK / 'flashcards' / 'ch16.csv').split('\n')[1:] if ln.strip()]
        ok(new + 67 >= 190, ('about 200 questions', new + 67))
        ok(len(cards) >= new, ('also as flashcards', len(cards)))
        ok(read(P16 / 'flashcards.md') != '', 'the flashcards page')
        chapters = re.findall(r'^## Chapter (\d+)', bank, re.M)
        ok(len(chapters) >= 13, ('by chapter', chapters))


# ------------------------------------------------------------------ 2. the plan's other promises
def check_plan(md14):
    ok('| 15 | A case program on a string: an order ID | Online for 14.2 |' in md14, 'Table 14.2, row 15')
    flows = read(P14 / 'flowcharts.md')
    pics = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', flows)
    ok(len(pics) >= 15, ('a flowchart for every program of Table 14.2', len(pics)))
    for p in pics:
        ok((P14 / p).resolve().exists(), ('the flowchart picture', p))
    for f in sorted((P14 / 'workbook').glob('[sc][1-5]-*.md')):
        if f.name.startswith('s1-'):
            continue
        ok(re.search(r'\]\(\.\./\.\./\.\./unit-3/0[234]0-ch1[123][\w-]*/report-file-(sets|programs)\.md\)', read(f)),
           ('the Chapter 11-13 pages linked from', f.name))
    for n in (2, 3):
        t = read(MPD / f'paper-{n}.md')
        ok(t.count('??? success "Show the answer"') == 37, ('Model paper', n, 'its answers'))
        ok((BOOK / 'assets' / 'model-papers' / f'model-paper-{n}.pdf').exists(), ('Model paper', n, 'PDF'))
        ok(f'paper-{n}.md' in read(MPD / 'index.md'), ('Model paper', n, 'in the index'))
    teach = read(P14 / 'for-teachers.md')
    ok('@' not in teach, 'For teachers: no email address')
    g = read(P14 / 'cbse-guidelines.md')
    ok(re.search(r'https://www\.cbse\.gov\.in/\S+\.pdf', g), 'the guidelines page links to CBSE\'s own PDF')
    ok(not (BOOK / 'assets' / 'practical' / 'Guidelines_SOP_Practical_Examination_01122025.pdf').exists(),
       'CBSE\'s PDF is not copied')


# ------------------------------------------------------------------ 3. every page of Part D
def check_pages():
    pages = sorted((BOOK / 'practical').rglob('*.md')) + sorted(MPD.glob('*.md'))
    for p in pages:
        t = p.read_text(encoding='utf-8')
        name = str(p.relative_to(BOOK))
        ok('Asked in' not in t, ('Asked in', name))
        ok(not re.search(r'[A-Z]:[\\/](One-Drive|Users)|OneDrive', t), ('a path of this computer', name))
        if t.startswith('---\nrobots: noindex\n---'):
            ok('**© Anurag Gupta. Not to be reproduced without permission.**' in t, ('the copyright line', name))
        inside, pad = False, 0
        for ln in t.split('\n'):
            if ln.strip().startswith('```'):
                inside, pad = not inside, len(ln) - len(ln.lstrip(' '))
                continue
            if inside:
                ok(len(ln) - pad <= 72, ('a code line over 72 characters', name, ln))
        for link in re.findall(r'\]\(((?:\.\./|[\w-])[^)#\s]*)\)', t):
            if link.startswith('http'):
                continue
            ok((p.parent / link).resolve().exists(), ('a link to a missing file', name, link))
    return len(pages)


def main():
    md14 = current('ch14-practical-file', 'ch14-practical-file')
    check_14(md14)
    check_15(current('ch15-project-guide', 'ch15-project-guide'))
    check_16(current('ch16-viva-questions', 'ch16-viva-questions'))
    check_plan(md14)
    n = check_pages()
    print(n, 'pages of Part D;', CHECKS[0], 'checks;', len(FAILS), 'problems')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
