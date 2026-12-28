"""Chapter 1: the promises check (28 Dec 2026; online plan v1, section 8). Every item named in the nine printed
"Online for 1.x" paragraphs must be a heading of its section page, under its printed name; and every promise of the
chapter's end ("More are online, sorted by type"; "Practise and revise online: ...") must have its page.
Run:  py -3.12 -X utf8 tools/ch01_promises.py   (from the repository folder)."""
import re

from ch01_common import D, MD, checks, ok

PAGES = {'1.2': 'more-1-2-tokens.md', '1.3': 'more-1-3-types-input-output.md', '1.4': 'more-1-4-names-and-objects.md',
         '1.5': 'more-1-5-type-conversion.md', '1.6': 'more-1-6-operators.md', '1.7': 'more-1-7-precedence.md',
         '1.8': 'more-1-8-conditions.md', '1.9': 'more-1-9-loops.md', '1.10': 'more-1-10-kinds-of-error.md'}
n = 0
for sec, page in PAGES.items():
    m = re.search(rf'^(?:\{{qr:\d{{4}}\}} )?\*\*Online for {re.escape(sec)}\.\*\* (.+)$', MD, re.M)
    ok(m, sec)
    items = re.findall(r'\*((?:Explained|Know more|Class XI): .+?),\*', m.group(1))
    said = int({'Three': 3, 'Four': 4}[m.group(1).split()[0]])
    ok(len(items) == said, (sec, items))
    text = (D / page).read_text(encoding='utf-8')
    heads = [h.strip() for h in re.findall(r'^## (.+)$', text, re.M)]
    for it in items:
        ok(any(h == it or h.startswith(it + ',') for h in heads), (sec, it, heads))
        n += 1
end = re.search(r'^(?:\{qr:\d{4}\} )?\*\*Practise and revise online:\*\* (.+?)\.', MD, re.M).group(1)
ok(end == 'more questions with answers, a one-page summary, flashcards, the operator lab and the trace tables to fill in',
   end)
for f in ('questions/index.md', 'revise-one-page-summary.md', 'flashcards.md', 'see-it-operator-lab.md',
          'see-it-trace-it-yourself.md'):
    ok((D / f).exists(), f)
ok('More are online, sorted by type' in MD and (D / 'questions' / 'index.md').exists())
print(n, 'printed items found on their pages, and the 6 promises of the chapter end;', checks[0], 'checks passed')
