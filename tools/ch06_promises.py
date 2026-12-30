"""Chapter 6 Binary files and CSV files: does the website keep every promise of the printed chapter? (30 Dec 2026;
rule 6.43; online plan 01-chapters/ch06-binary-and-csv-files/ch06-online-plan-v1.md, section 8. Made from
tools/ch05_promises.py.)
  1. Each "Online for 6.x" paragraph: the number of items it says ("Three items") equals the items it names (the
     labels in italics), and each named item is a heading of that section's page, starting with the same words; a
     See it item also links to its page, which must exist.
  2. The chapter's end and its questions: every page promised exists, and the chapter page lists it.
  3. No page shows a working code of the project (O6-1, G4-2 ...), an "Asked in", a path of this computer; every
     "Based on" names a CBSE paper; every page that copies printed text says "do not list" and has the copyright line.
Run:  py -3.12 -X utf8 tools/ch06_promises.py   (from the repository folder)."""
import re

from ch06_common import D, MD, checks, ok

PAGE = {'6.1': 'more-6-1-binary-files-and-pickle.md', '6.2': 'more-6-2-dump-and-load.md',
        '6.3': 'more-6-3-create-add-show.md', '6.4': 'more-6-4-search.md', '6.5': 'more-6-5-update.md',
        '6.6': 'more-6-6-csv-and-writer.md', '6.7': 'more-6-7-csv-reader.md'}       # 6.8 has no "Online for" paragraph
SEE = {'See it: the binary file': 'see-it-the-binary-file.md'}
COUNT = {'Two': 2, 'Three': 3, 'Four': 4}


def main():
    total = 0
    paras = re.findall(r'^(?:\{qr:\d+\} )?\*\*Online for (6\.\d)\.\*\* (\w+) items?\. (.+)$', MD, re.M)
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
    ok(total == 20, total)
    end = re.search(r'^(?:\{qr:\d+\} )?\*\*Practise and revise online:\*\* (.+)$', MD, re.M).group(1)
    index = (D / 'index.md').read_text(encoding='utf-8')
    for words, f in (('more questions with answers, sorted by type', 'questions/index.md'),
                     ('a one-page summary', 'revise-one-page-summary.md'), ('flashcards', 'flashcards.md'),
                     ('See it: the binary file', 'see-it-the-binary-file.md')):
        ok(words in end and (D / f).exists() and f'({f})' in index, (words, f))
    ok('More are online, sorted by type' in MD and (D / 'questions' / '01-mcq.md').exists())
    for f in re.findall(r'\]\(([\w/.-]+\.md)\)', index):                    # every page the chapter page lists exists
        ok((D / f).exists(), f)
    bad = re.compile(r'\b[A-Z]\d{1,2}-\d+[a-z]?\b|Asked in|plan v\d|ch06-online-plan|AppData|OneDrive|:\\Users')
    pages = list(D.rglob('*.md'))
    ok(len(pages) == 28, len(pages))   # 18 chapter pages, the questions index and its nine pages
    for f in ('see-it-the-csv-reader.md', 'more-6-8-text-binary-or-csv.md', 'revise-exam-bytes.md', 'glossary.md',
              'practice-trace-it-yourself.md', 'practice-colab-notebook.md', 'data-files.md'):
        ok((D / f).exists() and f'({f})' in index, f)                     # the pages no print promises, listed too
    for p in pages:
        t = p.read_text(encoding='utf-8')
        m = bad.search(re.sub(r'```.*?```', '', t, flags=re.S))
        ok(m is None, (p.name, m and m.group(0)))
        for b in re.findall(r'Based on: (.*?)\)\*', t):
            ok(re.fullmatch(r'CBSE (sample papers? )?20\d\d(–\d\d)?( and 20\d\d–\d\d)?( \(supplementary\))?'
                             r'|CBSE question bank, Class XII|NCERT, Chapter \d+, Exercise \d+', b), (p.name, b))
        if "the book's own words" in t:
            ok(t.startswith('---\nrobots: noindex\n---') and '© Anurag Gupta' in t, p.name)
    return total, len(pages)


if __name__ == '__main__':
    n, p = main()
    print(n, 'promised items found on their pages,', p, 'pages looked at;', checks[0], 'checks passed')
