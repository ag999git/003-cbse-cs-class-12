"""Chapter 3 Functions: does the website keep every promise of the printed chapter? (27 Dec 2026; rule 6.43.)
  1. Each "Online for 3.x" paragraph: the number of items it says ("Four items") equals the items it names, and each
     named item is a heading of that section's page, by the same name and label (Explained, Know more, Beyond).
  2. The chapter's end and its questions: every page promised exists.
  3. No page shows a working code of the project (O3-1, M3-2a, R3-6 ...), an "Asked in", or a company name list.
Run:  py -3.12 tools/ch03_promises.py   (from the repository folder)."""
import re

from ch03_common import D, MD, checks, ok

PAGE = {'3.1 and 3.2': 'more-3-1-why-and-types.md', '3.3': 'more-3-3-creating-and-calling.md',
        '3.4': 'more-3-4-flow-of-execution.md', '3.5': 'more-3-5-parameters-and-arguments.md',
        '3.6': 'more-3-6-default-parameters.md', '3.7': 'more-3-7-returning-values.md', '3.8': 'more-3-8-scope.md',
        '3.9': 'more-3-9-lists-and-dictionaries.md', '3.10': 'more-3-10-modules.md', '3.11': 'more-3-11-programs.md'}
COUNT = {'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6}
HEAD = {'Explained': 'Explained', 'Know more': 'Know more', 'Beyond': 'Beyond the syllabus'}


def norm(s):
    return s.replace('’', "'").replace('‘', "'").strip()


def main():
    total = 0
    paras = re.findall(r'^(?:\{qr:\d+\} )?\*\*Online for (3\.[\d]+(?: and 3\.\d+)?)\.\*\* (\w+) items?\. (.+)$', MD, re.M)
    ok(len(paras) == 10, len(paras))
    for sec, word, text in paras:
        page = (D / PAGE[sec]).read_text(encoding='utf-8')
        heads = {norm(h) for h in re.findall(r'^## (.+)$', page, re.M)}
        items = re.findall(r'\*(Explained|Know more|Beyond): (.+?)\*', text)
        names = [(lab, norm(re.sub(r'[,.]$', '', n.strip()))) for lab, n in items]
        if '*The function lab,*' in text:
            names.append(('See it', 'The function lab'))
        ok(len(names) == COUNT[word], (sec, word, names))
        for lab, n in names:
            want = f'{HEAD.get(lab, lab)}: {n}'
            ok(want in heads, (sec, want, sorted(heads)))
            total += 1
    ok(total == 42, total)   # book v11: 3.4 has a fourth item, Trace it yourself
    end = re.search(r'^\*\*Practise and revise online:\*\* (.+)$', MD, re.M).group(1)
    for words, f in (('more questions with answers', 'questions/index.md'),
                     ('a one-page summary', 'revise-one-page-summary.md'), ('flashcards', 'flashcards.md'),
                     ('the flowcharts of every program', 'practice-flowcharts-of-the-programs.md'),
                     ('the function lab', 'see-it-function-lab.md')):
        ok(words in end and (D / f).exists(), (words, f))
    ok('More are online, sorted by type' in MD and (D / 'questions' / '01-mcq.md').exists())
    ok('The flowchart of every program is online' in MD)
    bad = re.compile(r'\b(?:[A-Z]\d{1,2}-\d+[a-z]?|O3-\d)\b|Asked in|plan v\d|ch03-online-plan')
    for p in D.rglob('*.md'):
        t = p.read_text(encoding='utf-8')
        m = bad.search(re.sub(r'```.*?```', '', t, flags=re.S))
        ok(m is None, (p.name, m and m.group(0)))
        for b in re.findall(r'Based on: ([^*)\n]+)', t):
            ok(re.match(r'CBSE (sample paper )?20\d\d', b), (p.name, b))
    return total


if __name__ == '__main__':
    n = main()
    print(n, 'promised items found on their pages;', checks[0], 'checks passed')
