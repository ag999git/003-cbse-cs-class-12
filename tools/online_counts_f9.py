"""F9 of the front matter (1 Jan 2027, by Anurag's daughter): what is online for every chapter, counted from the
website's own files (adapted from the Class XI site's online_counts_fm9.py).

Per chapter (book/unit-*/NNN-chNN-*):
  questions   the "All" row of questions/index.md, checked equal to the sum of the rows above it;
  cards       rows of book/flashcards/chNN.csv (no header row);
  interactive the see-it-* pages and every other page that runs a script (a page you click and change);
  notebook    notebooks/chNN-*.ipynb; glossary, exam bytes, data files, "From Class XI", report-file pages: present or not.
The whole site: Get started pages, Part D (practical/), model papers, the viva flashcards (ch16.csv).
Writes tools/online_counts_f9.json.  Run from the repository root:  py -3.12 tools/online_counts_f9.py
"""
import csv
import json
import re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
B = R / 'book'


def cards(n):
    with open(B / 'flashcards' / f'ch{n:02d}.csv', encoding='utf-8', newline='') as fh:
        return sum(1 for row in csv.reader(fh) if row)


def runs_script(f):
    t = f.read_text(encoding='utf-8')
    return '<script' in t or '.js"' in t


rows = []
for d in sorted(B.glob('unit-*/0[0-9][0-9]-ch*')):
    n = int(re.search(r'-ch(\d\d)-', d.name)[1])
    ix = (d / 'questions' / 'index.md').read_text(encoding='utf-8')
    table = re.findall(r'^\| \[[^\]]+\]\([^)]+\) \| (\d+) \|', ix, re.M)
    m = re.search(r'^\| \*\*All\*\* \| \*\*(\d+)\*\* \|', ix, re.M)
    assert m and table, (n, 'no table with an All row')
    assert sum(map(int, table)) == int(m[1]), (n, table, m[1])
    pages = sorted(p for p in d.glob('*.md'))
    inter = sorted({p.name for p in pages if p.name.startswith('see-it-') or runs_script(p)} - {'flashcards.md'})
    rows.append(dict(ch=n, questions=int(m[1]), cards=cards(n), interactive=len(inter), interactive_pages=inter,
                     notebook=bool(list((R / 'notebooks').glob(f'ch{n:02d}-*.ipynb'))),
                     glossary=(d / 'glossary.md').exists(), exam_bytes=(d / 'revise-exam-bytes.md').exists(),
                     data_files=(d / 'data-files.md').exists(), from_class_xi=(d / 'from-class-xi').exists(),
                     report_file=bool(list(d.glob('report-file-*.md'))),
                     more_pages=len(list(d.glob('more-*.md')))))
assert [r['ch'] for r in rows] == list(range(1, 14)), [r['ch'] for r in rows]

site = dict(
    get_started=sorted(p.stem for p in (B / 'get-started').glob('*.md') if p.stem != 'index'),
    model_papers=sorted(p.stem for p in (B / 'model-papers').glob('paper-*.md')),
    viva_cards=cards(16),
    practical=sorted(p.name for p in (B / 'practical').iterdir() if p.is_dir()),
)
for r in rows:
    print({k: v for k, v in r.items() if k != 'interactive_pages'})
print(site)
print('total questions', sum(r['questions'] for r in rows), 'cards', sum(r['cards'] for r in rows),
      'interactive', sum(r['interactive'] for r in rows))
(R / 'tools' / 'online_counts_f9.json').write_text(json.dumps(dict(chapters=rows, site=site), indent=1), encoding='utf-8')
