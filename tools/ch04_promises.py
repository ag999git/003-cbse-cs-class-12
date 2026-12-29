"""Chapter 4 Exception handling: does the website keep every promise of the printed chapter? (28 Dec 2026; rule
6.43; online plan ch04-online-plan-v1.md, section 8.)
  1. Each "Online for 4.x" paragraph: the number of items it says ("Three items") equals the items it names, and each
     named item is a heading of that section's page, by the same name and label.
  2. The chapter's end and its questions: every page promised exists, and the chapter page lists it.
  3. No page shows a working code of the project (O4-1, G4-2 ...), an "Asked in", a path of this computer; every
     "Based on" names a CBSE paper.
Run:  py -3.12 -X utf8 tools/ch04_promises.py   (from the repository folder)."""
import re

from ch04_common import D, MD, checks, ok

PAGE = {'4.1': 'more-4-1-when-a-program-stops.md', '4.2': 'more-4-2-built-in-exceptions.md',
        '4.3': 'more-4-3-try-and-except.md', '4.4': 'more-4-4-more-than-one-except.md',
        '4.5': 'more-4-5-else-and-finally.md', '4.6': 'more-4-6-putting-it-together.md'}
COUNT = {'Two': 2, 'Three': 3, 'Four': 4}


def main():
    total = 0
    paras = re.findall(r'^(?:\{qr:\d+\} )?\*\*Online for (4\.\d)\.\*\* (\w+) items?\. (.+)$', MD, re.M)
    ok([p[0] for p in paras] == list(PAGE), paras)
    for sec, word, text in paras:
        page = (D / PAGE[sec]).read_text(encoding='utf-8')
        heads = set(re.findall(r'^## (.+)$', page, re.M))
        if sec == '4.5':      # written another way: "*See it: which blocks run:* ... *More on 4.5:* ... *Beyond ...:* `with`"
            for piece in ('*See it: which blocks run:*', '*More on 4.5:*', '*Beyond the syllabus:* `with`'):
                ok(piece in text, piece)
            names = ['See it: which blocks run', 'More on 4.5', 'Beyond the syllabus: `with`']
            ok('(see-it-which-blocks-run.md)' in page and (D / 'see-it-which-blocks-run.md').exists())
        else:
            names = [m.rstrip(',') for m in re.findall(
                r'\*((?:Explained|Know more|Practice|Beyond the syllabus): [^*]+?)\*', text)]
        ok(len(names) == COUNT[word], (sec, word, names))
        for n in names:
            ok(n in heads, (sec, n, sorted(heads)))
            total += 1
    ok(total == 18, total)
    end = re.search(r'^\*\*Practise and revise online:\*\* (.+)$', MD, re.M).group(1)
    index = (D / 'index.md').read_text(encoding='utf-8')
    for words, f in (('more questions with answers, sorted by type', 'questions/index.md'),
                     ('a one-page summary', 'revise-one-page-summary.md'), ('flashcards', 'flashcards.md'),
                     ('See it: which blocks run', 'see-it-which-blocks-run.md')):
        ok(words in end and (D / f).exists() and f'({f})' in index, (words, f))
    ok('More are online, sorted by type' in MD and (D / 'questions' / '01-mcq.md').exists())
    bad = re.compile(r'\b[A-Z]\d{1,2}-\d+[a-z]?\b|Asked in|plan v\d|ch04-online-plan|AppData|OneDrive|:\\Users')
    pages = list(D.rglob('*.md'))
    ok(len(pages) >= 23, len(pages))
    for p in pages:
        t = p.read_text(encoding='utf-8')
        m = bad.search(re.sub(r'```.*?```', '', t, flags=re.S))
        ok(m is None, (p.name, m and m.group(0)))
        for b in re.findall(r'Based on: (.*?)\)\*', t):
            ok(re.fullmatch(r'CBSE (sample paper )?20\d\d(–\d\d)?( \(supplementary\))?', b), (p.name, b))
    return total, len(pages)


if __name__ == '__main__':
    n, p = main()
    print(n, 'promised items found on their pages,', p, 'pages looked at;', checks[0], 'checks passed')
