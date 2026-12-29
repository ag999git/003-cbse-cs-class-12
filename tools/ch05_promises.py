"""Chapter 5 Files and text files: does the website keep every promise of the printed chapter? (29 Dec 2026; rule
6.43; online plan 01-chapters/ch05-text-files/ch05-online-plan-v1.md, section 8. Made from tools/ch04_promises.py.)
  1. Each "Online for 5.x" paragraph: the number of items it says ("Three items") equals the items it names (the
     labels in italics), and each named item is a heading of that section's page, starting with the same words; a
     See it item also links to its page, which must exist.
  2. The chapter's end and its questions: every page promised exists, and the chapter page lists it.
  3. No page shows a working code of the project (O5-1, G4-2 ...), an "Asked in", a path of this computer; every
     "Based on" names a CBSE paper; every page that copies printed text says "do not list" and has the copyright line.
Run:  py -3.12 -X utf8 tools/ch05_promises.py   (from the repository folder)."""
import re

from ch05_common import D, MD, checks, ok

PAGE = {'5.1': 'more-5-1-why-files.md', '5.2': 'more-5-2-paths.md', '5.3': 'more-5-3-opening-and-closing.md',
        '5.4': 'more-5-4-the-six-modes.md', '5.5': 'more-5-5-writing.md', '5.6': 'more-5-6-reading.md',
        '5.7': 'more-5-7-seek-and-tell.md', '5.8': 'more-5-8-the-text-file-function.md'}
SEE = {'See it: which mode': 'see-it-which-mode.md', 'See it: the file pointer': 'see-it-the-file-pointer.md'}
COUNT = {'Two': 2, 'Three': 3, 'Four': 4}


def main():
    total = 0
    paras = re.findall(r'^(?:\{qr:\d+\} )?\*\*Online for (5\.\d)\.\*\* (\w+) items?\. (.+)$', MD, re.M)
    ok([p[0] for p in paras] == list(PAGE), paras)
    for sec, word, text in paras:
        page = (D / PAGE[sec]).read_text(encoding='utf-8')
        heads = re.findall(r'^## (.+)$', page, re.M)
        names = [re.sub(r'[:,?]+$', '', m).strip() for m in re.findall(
            r'\*((?:More on|Explained|See it|Practice|Trace it yourself|Beyond the syllabus)[^*]*?)\*', text)]
        ok(len(names) == COUNT[word], (sec, word, names))
        for n in names:
            ok(any(h.startswith(n) for h in heads), (sec, n, heads))
            for s, f in SEE.items():
                if n.startswith(s):
                    ok(f'({f})' in page and (D / f).exists(), (sec, n, f))
            total += 1
    ok(total == 22, total)
    end = re.search(r'^(?:\{qr:\d+\} )?\*\*Practise and revise online:\*\* (.+)$', MD, re.M).group(1)
    index = (D / 'index.md').read_text(encoding='utf-8')
    for words, f in (('more questions with answers, sorted by type', 'questions/index.md'),
                     ('a one-page summary', 'revise-one-page-summary.md'), ('flashcards', 'flashcards.md'),
                     ('See it: the file pointer', 'see-it-the-file-pointer.md')):
        ok(words in end and (D / f).exists() and f'({f})' in index, (words, f))
    ok('More are online, sorted by type' in MD and (D / 'questions' / '01-mcq.md').exists())
    for f in re.findall(r'\]\(([\w/.-]+\.md)\)', index):                    # every page the chapter page lists exists
        ok((D / f).exists(), f)
    bad = re.compile(r'\b[A-Z]\d{1,2}-\d+[a-z]?\b|Asked in|plan v\d|ch05-online-plan|AppData|OneDrive|:\\Users')
    pages = list(D.rglob('*.md'))
    ok(len(pages) >= 26, len(pages))
    for p in pages:
        t = p.read_text(encoding='utf-8')
        m = bad.search(re.sub(r'```.*?```', '', t, flags=re.S))
        ok(m is None, (p.name, m and m.group(0)))
        for b in re.findall(r'Based on: (.*?)\)\*', t):
            ok(re.fullmatch(r'CBSE (sample paper )?20\d\d(–\d\d)?( \(supplementary\))?', b), (p.name, b))
        if "the book's own words" in t:
            ok(t.startswith('---\nrobots: noindex\n---') and '© Anurag Gupta' in t, p.name)
    return total, len(pages)


if __name__ == '__main__':
    n, p = main()
    print(n, 'promised items found on their pages,', p, 'pages looked at;', checks[0], 'checks passed')
