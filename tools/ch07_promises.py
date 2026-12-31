"""Chapter 7 Stack: does the website keep every promise of the printed chapter? (31 Dec 2026; rule 6.43; online plan
01-chapters/ch07-stack/ch07-online-plan-v1.md, sections 8 and 9. Made from tools/ch06_promises.py.)
  1. Each "Online for 7.x" paragraph: the number of items it says ("Three items") equals the items it names (the
     labels in italics), and each named item is a heading of that section's page, starting with the same words; a
     See it, Practise or Trace item also links to its page, which must exist.
  2. The chapter's end and its questions: every page promised exists, and the chapter page lists it.
  3. No page shows a working code of the project, an "Asked in", a path of this computer, or a call stack; every
     "Based on" names a CBSE paper; every page that copies printed text says "do not list" and has the copyright line.
  4. Comments (the plan's section 8): every program shown has # comments, except the code of a question (on the
     question pages and in the practice sets "what does it print?" and "the stack after these operations": the code
     before its answer), which has none; every answer's code has them; no code line is wider than 72 characters.
Run:  py -3.12 -X utf8 tools/ch07_promises.py   (from the repository folder)."""
import re

from ch07_common import D, MD, WIDTH, checks, ok

PAGE = {'7.1': 'more-7-1-data-structures-and-the-stack.md', '7.2': 'more-7-2-the-operations.md',
        '7.3': 'more-7-3-a-stack-with-a-list.md', '7.4': 'more-7-4-the-stack-as-functions.md',
        '7.5': 'more-7-5-the-papers-programs.md'}
LINKED = {'See it: the stack': 'see-it-the-stack.md', 'Practise: the 3-mark stack question':
          'practise-the-3-mark-stack-question.md', 'Trace it yourself': 'practice-trace-it-yourself.md'}
COUNT = {'Two': 2, 'Three': 3, 'Four': 4}
BARE_SECTIONS = ('Practice: what does it print?', 'Practice: the stack after these operations')


def question_code(part):
    """The code of each question of a part, written before its answer ("**Answer" or a fold named Answer)."""
    out = set()
    for q in re.split(r'^\*\*Q?\d+\.\*\*', part, flags=re.M)[1:]:
        cut = min([i for i in (q.find('**Answer'), q.find('"Answer"')) if i >= 0] or [len(q)])
        out |= {code for _, _, code in code_blocks(q[:cut])}
    return out


def sections_of(t):
    """[(the ## heading above, the text)] of a page; the text before the first heading has the heading ''."""
    parts = re.split(r'^## ([^\n]+)\n', t, flags=re.M)
    return [('', parts[0])] + [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]


def code_blocks(t):
    """[(indent, info, code)] of every fenced block of a page."""
    return [(len(m.group(1)), m.group(2), m.group(3))
            for m in re.finditer(r'^( *)```([^\n]*)\n(.*?)\n\1```', t, re.S | re.M)]


def main():
    total = 0
    paras = re.findall(r'^(?:\{qr:\d+\} )?\*\*Online for (7\.\d)\.\*\* (\w+) items?\. (.+)$', MD, re.M)
    ok([p[0] for p in paras] == list(PAGE), paras)
    for sec, word, text in paras:
        page = (D / PAGE[sec]).read_text(encoding='utf-8')
        heads = re.findall(r'^## (.+)$', page, re.M)
        names = [re.sub(r'[:,?]+$', '', m).strip() for m in re.findall(
            r'\*((?:More on|Explained|See it|Practice|Practise|Trace it yourself|Beyond)[^*]*?)\*', text)]
        ok(len(names) == COUNT[word], (sec, word, names))
        for n in names:
            ok(any(h.startswith(n) for h in heads), (sec, n, heads))
            for s, f in LINKED.items():
                if n.startswith(s):
                    ok(f'({f})' in page and (D / f).exists(), (sec, n, f))
            total += 1
    ok(total == 13, total)
    end = re.search(r'^(?:\{qr:\d+\} )?\*\*Practise and revise online:\*\* (.+)$', MD, re.M).group(1)
    index = (D / 'index.md').read_text(encoding='utf-8')
    for words, f in (('questions by type', 'questions/index.md'), ('a one-page summary', 'revise-one-page-summary.md'),
                     ('flashcards', 'flashcards.md'), ('See it: the stack', 'see-it-the-stack.md')):
        ok(words in end and (D / f).exists() and f'({f})' in index, (words, f))
    ok('More are online, sorted by type' in MD and (D / 'questions' / '01-mcq.md').exists())
    for f in re.findall(r'\]\(([\w/.-]+\.md)\)', index):                    # every page the chapter page lists exists
        ok((D / f).exists(), f)
    for f in ('see-it-matching-parentheses.md', 'revise-exam-bytes.md', 'glossary.md', 'practice-trace-it-yourself.md',
              'practice-colab-notebook.md', 'practise-the-3-mark-stack-question.md'):
        ok((D / f).exists() and f'({f})' in index, f)                     # the pages no end paragraph names, listed
    ok('c07-mind-map.png' in index)
    bad = re.compile(r'\b[A-Z]\d{1,2}-\d+[a-z]?\b|Asked in|plan v\d|ch07-online-plan|AppData|OneDrive|:\\Users')
    pages = sorted(D.rglob('*.md'))
    ok(len(pages) == 24, len(pages))   # 15 chapter pages, the questions index and its eight pages
    one = r'CBSE (sample paper )?20\d\d(–\d\d)?( \(supplementary\))?|NCERT, Chapter \d+, exercise \d+'
    programs = bare = 0
    for p in pages:
        t = p.read_text(encoding='utf-8')
        rel = p.relative_to(D).as_posix()
        m = bad.search(re.sub(r'```.*?```', '', t, flags=re.S))
        ok(m is None, (rel, m and m.group(0)))
        ok('call stack' not in t.lower(), rel)
        for b in re.findall(r'Based on: (.*?)\)\*', t):
            ok(re.fullmatch(rf'({one})( and ({one}))*', b), (rel, b))
        if "the book's own words" in t:
            ok(t.startswith('---\nrobots: noindex\n---') and '© Anurag Gupta' in t, rel)
        for sec_head, part in sections_of(t):
            asked = question_code(part) if rel.startswith('questions/') or sec_head.startswith(BARE_SECTIONS) else set()
            for ind, info, code in code_blocks(part):
                for ln in code.split('\n'):
                    ok(len(ln[ind:]) <= WIDTH, (rel, ln))
                if not info.startswith('python'):
                    continue
                if code in asked:                                                # a question's own code
                    ok('#' not in code, (rel, 'a comment in the code of a question', code[:60]))
                    bare += 1
                else:
                    ok('#' in code, (rel, 'a program without comments', code[:60]))
                    programs += 1
    return total, len(pages), programs, bare


if __name__ == '__main__':
    n, p, progs, bare = main()
    print(n, 'promised items found on their pages,', p, 'pages looked at,', progs, 'programs with comments,', bare,
          'question codes without;', checks[0], 'checks passed')
