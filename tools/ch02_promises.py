"""Chapter 2: the promises check (28 Dec 2026; online plan 01-chapters/ch02-python-revision-2/ch02-online-plan-v1.md).
Every item named in the six printed "Online for 2.x" paragraphs must be a heading of its section page, under its
printed name, and the paragraph's count ("Four items") must be right; every promise of the chapter's end ("More are
online, sorted by type"; "Practise and revise online: ...") must have its page.
Made from tools/ch01_promises.py (Chapter 1 is unchanged).
Run:  py -3.12 -X utf8 tools/ch02_promises.py   (from the repository folder)."""
import re

from ch02_common import D, MD, checks, ok

PAGES = {'2.1': 'more-2-1-positions-and-slices.md', '2.2': 'more-2-2-strings.md', '2.3': 'more-2-3-lists.md',
         '2.4': 'more-2-4-tuples.md', '2.5': 'more-2-5-dictionaries.md', '2.6': 'more-2-6-modules.md'}
n = 0
for sec, page in PAGES.items():
    m = re.search(rf'^(?:\{{qr:\d{{4}}\}} )?\*\*Online for {re.escape(sec)}\.\*\* (.+)$', MD, re.M)
    ok(m, sec)
    items = [i.rstrip(',:').strip() for i in
             re.findall(r'\*((?:See it|Practice|From the Class XI book|Class XI|Bridge to Class XII)[^*]*)\*', m.group(1))]
    said = {'Three': 3, 'Four': 4}[m.group(1).split()[0]]
    ok(len(items) == said, (sec, items))
    text = (D / page).read_text(encoding='utf-8')
    heads = [h.strip() for h in re.findall(r'^## (.+)$', text, re.M)]
    for it in items:
        ok(it in heads, (sec, it, heads))
        n += 1
end = re.search(r'^(?:\{qr:\d{4}\} )?\*\*Practise and revise online:\*\* (.+?)\.', MD, re.M).group(1)
ok(end == 'more questions with answers, a one-page summary, flashcards, the slice explorer and the possible-outputs '
          'explorer', end)
ok('## See it: Slice explorer' in (D / PAGES['2.1']).read_text(encoding='utf-8'))
ok('## See it: the Possible outputs explorer' in (D / PAGES['2.6']).read_text(encoding='utf-8'))
for f in ('questions/index.md', 'revise-one-page-summary.md', 'flashcards.md'):
    ok((D / f).exists(), f)
ok('More are online, sorted by type' in MD)
print(n, 'printed items found on their pages, and the 5 promises of the chapter end;', checks[0], 'checks passed')
