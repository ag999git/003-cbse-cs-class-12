"""Chapter 1: "From the Class XI book" (X1-3 and X1-7, approved by Anurag on 28 Dec 2026).
The Exam Bytes (47) and the common-mistake boxes (35) of the printed Class XI chapters 6 to 11 (v51), copied from the
Class XI sources (read only: C:\\One-Drive-2025\\OneDrive\\Python-CBSE\\01-all-chapters-of-cbse-11\\chNN-...-v51.md),
grouped by the section of Chapter 1 that revises their topic, each with its source line. Six pieces point to a program
or a table beside them in the Class XI book: they are lightly edited to stand alone (FIXES), and two get their program.
Every program in them is run again here, and its "# value" comments are compared with what Python prints.
Run again whenever the Class XI chapters change (the printer's corrections).
Run:  py -3.12 -X utf8 tools/ch01_from_xi.py   (from the repository folder)."""
import contextlib
import io
import re

from ch01_common import D, PROJECT, checks, ok, write

XI = PROJECT.parent / 'Python-CBSE' / '01-all-chapters-of-cbse-11'
CHAPTERS = {6: ('ch06-getting-started-with-python', 'Getting started with Python'),
            7: ('ch07-data-types-input-output', 'Data types, input and output'),
            8: ('ch08-operators-and-expressions', 'Operators and expressions'),
            9: ('ch09-conditional-statements', 'Conditional statements'),
            10: ('ch10-loops', 'Loops'),
            11: ('ch11-errors-and-debugging', 'Errors and debugging')}
BOOK = '*Computer Science with Python, Class XI* (Trividya)'

# The sections of Chapter 1, and where each Class XI section belongs ('0' = Python and its two modes, before 1.2)
SECTIONS = {'0': 'Python, the shell and scripts', '1.2': 'Tokens', '1.3': 'Data types, input and output',
            '1.4': 'Names and objects', '1.5': 'Type conversion', '1.6': 'Operators', '1.7': 'Precedence and evaluation',
            '1.8': 'Conditions', '1.9': 'Loops', '1.10': 'Kinds of error'}
PLACE = {'6.1': '0', '6.2': '0', '6.3': '0', '6.4': '1.2', '6.5': '1.2', '6.6': '1.2', '6.7': '1.4', '6.8': '1.2',
         '7.1': '1.3', '7.2': '1.3', '7.3': '1.3', '7.4': '1.3', '7.5': '1.3', '7.6': '1.4', '7.7': '1.3', '7.8': '1.3',
         '7.9': '1.5', '8.6': '1.4', '8.7': '1.7'}
BY_CHAPTER = {6: '1.2', 7: '1.3', 8: '1.6', 9: '1.8', 10: '1.9', 11: '1.10'}

# Pieces that point to what stands beside them in the Class XI book: (Class XI section, old words, new words)
LARGEST = ('\n>\n> ```python\n> a, b, c = 5, 5, 2\n> if a > b and a > c:\n>     print(a)  # (not run)\n'
           '> elif b > a and b > c:\n>     print(b)  # (not run)\n> else:\n>     print(c)  # 2\n> ```')
SPAM = '\n\n```python\nspam = 0\nwhile spam < 3:\n    print("Hello")\n    spam = spam + 1\n# Prints Hello 3 times\n```'
FIXES = [
    ('6.3', 'line 3 of `hello.py` above, `7 + 5`, will print 12.', 'a line `7 + 5` in a script will print 12.'),
    ('6.3', '`print(7 + 5)`, as in line 4.', '`print(7 + 5)`.'),
    ('9.5', 'In the wrong order above, `95 > 50` is true first,',
     'If `marks > 50` is tested before `marks > 90`, then for 95 the test `95 > 50` is true first,'),
    ('9.8', 'as in the program beside.', 'as in the program below.' + LARGEST),
    ('9.8', 'line 2 asks "is 5 > 5?": `False`; line 4 asks the same: `False`; so the `else` runs and line 7 prints 2',
     '`a > b` asks "is 5 > 5?": `False`; `b > a` asks the same: `False`; so the `else` runs and prints 2'),
    ('9.8', 'or the method of largest.py above, which keeps the largest so far',
     'or keep the largest so far (`big = a`, then `if b > big: big = b`, and the same for `c`), which'),
    ('9.8', 'and is right for every input.', 'is right for every input.'),
    ('7.6', 'cannot be changed (above);', 'cannot be changed;'),
    ('10.9', 'or a `while d * d <= n:` loop as above.', 'or a `while d * d <= n:` loop.'),
    ('10.9', '(as Table 10.12 below does)', '(as Table 10.12 of the Class XI book does)'),
]
APPEND = {('10.2', 'A `while` test is asked once more than its body runs.'): SPAM}


def sources():
    """Every Exam Byte and common-mistake box of the six chapters, with its Class XI section."""
    items = []
    for n, (name, _) in CHAPTERS.items():
        f = XI / name / f'{name}-v51.md'
        ok(f.exists(), f)
        lines = f.read_text(encoding='utf-8').split('\n')
        sec, title, i = '', '', 0
        while i < len(lines):
            ln = lines[i]
            m = re.match(r'^## (\d+\.\d+) (.+)$', ln)
            if m:
                sec, title = m.group(1), m.group(2)
            elif ln.startswith('## '):
                sec, title = '', ln[3:]
            if ln.strip() == '::: byte':
                j = i + 1
                while lines[j].strip() != ':::':
                    j += 1
                items.append(dict(kind='byte', ch=n, sec=sec, title=title, text='\n'.join(lines[i + 1:j])))
                i = j
            elif re.match(r'^> \*\*Common mistake', ln, re.I):
                j = i
                while j < len(lines) and lines[j].startswith('>'):
                    j += 1
                items.append(dict(kind='mistake', ch=n, sec=sec, title=title, text='\n'.join(lines[i:j])))
                i = j - 1
            i += 1
    return items


def tidy(t):
    """The Class XI layout marks are not used on the website: side-by-side columns, and the options of a program."""
    t = re.sub(r'^(> )?::: columns[^\n]*\n', '', t, flags=re.M)
    t = re.sub(r'^(> )?(:::|\|\|\|)\n?', '', t, flags=re.M)
    t = re.sub(r'```python \{[^}]*\}', '```python', t)
    t = re.sub(r'\n(>\n)+(?=>\n|$)', '\n>\n', t)
    return t.rstrip('\n>').rstrip()


def run_programs(t):
    """Run every program of a piece; each "# value" comment on a print line must be what Python prints there."""
    n = 0
    for code in re.findall(r'```python\n(.*?)```', re.sub(r'^> ?', '', t, flags=re.M), re.S):
        if 'input(' in code:
            continue
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            try:
                exec(compile(code, '<box>', 'exec'), {})
            except Exception as e:           # a box may show a program that stops: its comment names the error
                print(f'#error {type(e).__name__}')
        out = buf.getvalue().split('\n')
        said = []
        for ln in code.split('\n'):
            m = re.match(r'\s*print\(.*\)\s*#\s*(.+)$', ln)
            if m and m.group(1).strip() != '(not run)':
                said.append(m.group(1).strip())
        printed = [o for o in out if o and not o.startswith('#error')]
        if said:
            ok(printed[:len(said)] == said, (code, printed, said))
        m = re.search(r'#\s*Prints (.+) (\d+) times', code)
        if m:
            ok(printed == [m.group(1)] * int(m.group(2)), (code, printed))
        n += 1
    return n


def build():
    items = sources()
    ok(sum(x['kind'] == 'byte' for x in items) == 47, 'bytes')
    ok(sum(x['kind'] == 'mistake' for x in items) == 35, 'mistakes')
    used = set()
    for x in items:
        for k, (sec, old, new) in enumerate(FIXES):
            if x['sec'] == sec and old in x['text']:
                x['text'] = x['text'].replace(old, new)
                used.add(k)
        for (sec, start), extra in APPEND.items():
            if x['sec'] == sec and start in x['text']:
                x['text'] += extra
                used.add(('a', sec))
        x['text'] = tidy(x['text'])
        x['place'] = PLACE.get(x['sec'], BY_CHAPTER[x['ch']])
    ok(used == set(range(len(FIXES))) | {('a', '10.2')}, ('fixes not used', set(range(len(FIXES))) - used))
    for x in items:                          # nothing left that points to the Class XI page around it
        ok(not re.search(r'(program|table|figure|line \d|\.py)[^.]{0,25}\b(above|beside)\b|\(above\)|\bas above\b|'
                         r'(Table|Figure) \d+\.\d+ below|:::|\|\|\||\{lines', x['text']), x['text'])
    programs = sum(run_programs(x['text']) for x in items)
    facts = check_facts(items)
    return items, programs, facts


SAFE = {'int', 'float', 'str', 'bool', 'round', 'len', 'type', 'list', 'tuple', 'abs', 'divmod', 'max', 'min', 'sorted',
        'print'}


def check_facts(items):
    """Where a piece says "`expression` is `value`" (or gives, shows, prints), Python works out both sides. The wrong
    idea of a common mistake, and its title, are meant to be wrong, so they are left out."""
    import ast
    n = 0
    for x in items:
        for ln in x['text'].split('\n'):
            ln = re.sub(r'\*\*The wrong idea:\*\*.*?(?=\*\*Why it is wrong|$)', '', ln)
            if 'Common mistake' in ln:
                continue
            for m in re.finditer(r'`([^`]+)` (?:is|gives|gives back|shows|prints) (?:`([^`]+)`|(-?[\d.]+|True|False|None)\b)', ln):
                a, b = m.group(1), m.group(2) or m.group(3)
                try:
                    tree = ast.parse(a, mode='eval')
                except SyntaxError:
                    continue
                if isinstance(tree.body, ast.Constant) or any(
                        isinstance(k, ast.Name) and k.id not in SAFE for k in ast.walk(tree)):
                    continue
                buf = io.StringIO()
                try:
                    with contextlib.redirect_stdout(buf):
                        va = eval(a, {})
                except Exception:
                    continue
                shown = buf.getvalue().rstrip('\n')
                try:
                    vb = eval(b, {})
                    same = va == vb and type(va) is type(vb)
                except Exception:
                    same = False
                same = same or repr(va) == b or str(va) == b or (shown != '' and shown == b)
                ok(same, (where(x), a, repr(va), shown, b))
                n += 1
    return n


def where(x):
    name = CHAPTERS[x['ch']][1]
    s = f'section {x["sec"]}: {x["title"]}' if x['sec'] else x['title'].lower()
    return f'Class XI, Chapter {x["ch"]} ({name}), {s}'


NOINDEX = '---\nrobots: noindex\n---\n\n'
COPYRIGHT = ('\n**© Anurag Gupta. Not to be reproduced without permission.** '
             'From ' + BOOK + '.\n')   # Y1-1 (Anurag, 28 Dec 2026)
INTRO = ('These are the book\'s own words, from {book}, the first book of this series. A few are lightly edited where '
         'the printed box points to a program beside it. A section or chapter number inside a box is one of the Class XI '
         'book. They are grouped by the section of this chapter that revises their topic.')
FOOT = '\n---\n\n*Copied from the Class XI book. Every program on this page was run again in Python {v}, and each value written beside a `print()` is what it printed; where a box says what an expression gives, Python worked it out again.*\n'


def page(items, kind, title, label, what):
    import sys
    md = NOINDEX + f'# {title}\n\n*Chapter 1 · From the Class XI book. {what} ' + INTRO.format(book=BOOK) + '*\n\n'
    k = 0
    for sec, name in SECTIONS.items():
        group = [x for x in items if x['kind'] == kind and x['place'] == sec]
        if not group:
            continue
        head = name if sec == '0' else f'{sec} {name}'
        md += f'## {head} {{#s{sec.replace(".", "-")}}}\n\n'
        for x in group:
            k += 1
            if kind == 'byte':
                md += f'**{k}.** {x["text"]}\n\n*{where(x)}.*\n\n'
            else:
                md += f'{x["text"]}\n\n*{where(x)}.*\n\n'
    write(f'from-class-xi/{label}.md', md + COPYRIGHT + FOOT.format(v=sys.version.split()[0]), foot=False)
    return k


def figures():
    """X1-4 (Anurag, 28 Dec 2026: "all 38 approved"): the figures of ch01-classxi-figures-v1.md, copied from the Class XI
    chapter folders into assets/images/class-xi/, on one page grouped by the section of Chapter 1, each with its Class XI
    caption and source line."""
    import shutil
    from ch01_common import CH, ROOT
    rows = re.findall(r'^\| (F\d+) \| ([\d.]+) \| `([^`]+)` \| (\d+), ([\d.]+) \| (.*?) \| (.*?) \|$',
                      (CH / 'ch01-classxi-figures-v1.md').read_text(encoding='utf-8'), re.M)
    ok(len(rows) == 38 and [r[0] for r in rows] == [f'F{k}' for k in range(1, 39)], len(rows))
    out = ROOT / 'book' / 'assets' / 'images' / 'class-xi'
    out.mkdir(parents=True, exist_ok=True)
    md = (NOINDEX + '# From the Class XI book: the figures\n\n*Chapter 1 · From the Class XI book. Thirty-eight figures '
          'of the Class XI chapters 6 to 11, for topics this chapter revises in words, from ' + BOOK + ', the first '
          'book of this series. Each keeps its Class XI caption; a section or chapter number in it is one of the Class '
          'XI book. They are grouped by the section of this chapter that revises their topic.*\n\n')
    for sec, name in SECTIONS.items():
        group = [r for r in rows if r[1] == sec]
        if not group:
            continue
        md += f'## {sec} {name} {{#s{sec.replace(".", "-")}}}\n\n'
        for no, _, f, ch, xsec, cap, adds in group:
            src = XI / CHAPTERS[int(ch)][0] / 'images' / f
            ok(src.exists(), src)
            shutil.copy2(src, out / f)
            xi_title = re.search(rf'^## {re.escape(xsec)} (.+)$', (XI / CHAPTERS[int(ch)][0] /
                                 f'{CHAPTERS[int(ch)][0]}-v51.md').read_text(encoding='utf-8'), re.M).group(1)
            # the width the Class XI book prints it at (inches), as a largest width on the screen
            m = re.search(re.escape(f) + r'\)\{width=([\d.]+)in\}', (XI / CHAPTERS[int(ch)][0] /
                          f'{CHAPTERS[int(ch)][0]}-v51.md').read_text(encoding='utf-8'))
            px = round(float(m.group(1)) * 110) if m else 560
            code = lambda s: re.sub(r'`([^`]+)`', r'<code>\1</code>', s)   # inside HTML, `x` is not made into code
            md += (f'<figure markdown="span">\n  ![{cap.replace("`", "")}](../../../assets/images/class-xi/{f}){{ style="max-width:{px}px" }}\n'
                   f'  <figcaption>{code(cap)}<br><em>Class XI, Chapter {ch} ({CHAPTERS[int(ch)][1]}), section {xsec}: '
                   f'{code(xi_title)}.</em></figcaption>\n</figure>\n\n')
            ok('`' not in code(cap) + code(xi_title), (cap, xi_title))
    write('from-class-xi/figures.md', md + COPYRIGHT, foot=False)
    return len(rows)


def index():
    md = (NOINDEX + '# From the Class XI book\n\n*Chapter 1 · From the Class XI book. Pieces of ' + BOOK +
          ', the first book of this series, for the Python of Class XI that this chapter revises.*\n\n'
          '| Page | What it has |\n|---|---|\n'
          '| [Exam Bytes](exam-bytes.md) | the 47 Exam Bytes of Class XI Chapters 6 to 11: the short facts the papers test |\n'
          '| [Common mistakes](common-mistakes.md) | the 35 common-mistake boxes of the same chapters, each in three parts: the wrong idea, why it is wrong, the right form |\n'
          '| [Figures](figures.md) | 38 figures of the same chapters, for topics this chapter revises in words |\n\n'
          'The pages of the Class XI website on the same topics are listed at the end of each section page of this '
          'chapter, under "From Class XI".\n')
    # X1-1: the Class XI website pages copied here by tools/classxi_copy.py (none until the Class XI corrections are final)
    folders = sorted((D / 'from-class-xi').glob('ch[0-9][0-9]'))
    if folders:
        md += '\n## Pages of the Class XI website, copied here\n\n'
        for f in folders:
            n = int(f.name[2:])
            md += f'**Class XI, Chapter {n}: {CHAPTERS[n][1]}.** ' + ' · '.join(
                f'[{re.search(r"^# (.+)$", p.read_text(encoding="utf-8"), re.M).group(1)}]({f.name}/{p.name})'
                for p in sorted(f.glob('*.md'))) + '\n\n'
    write('from-class-xi/index.md', md + COPYRIGHT, foot=False)
    (D / 'from-class-xi' / '.pages').write_text('title: "From the Class XI book"\nnav:\n    - index.md\n'
                                                '    - exam-bytes.md\n    - common-mistakes.md\n    - figures.md\n'
                                                + ''.join(f'    - {f.name}\n' for f in folders), encoding='utf-8')


if __name__ == '__main__':
    items, programs, facts = build()
    nb = page(items, 'byte', 'From the Class XI book: the Exam Bytes', 'exam-bytes',
              'The Exam Bytes of the Class XI chapters 6 to 11, which this chapter revises.')
    nm = page(items, 'mistake', 'From the Class XI book: the common mistakes', 'common-mistakes',
              'The common-mistake boxes of the Class XI chapters 6 to 11, which this chapter revises.')
    ok(nb == 47 and nm == 35, (nb, nm))
    nf = figures()
    index()
    counts = {s: sum(x['place'] == s for x in items) for s in SECTIONS}
    print(f'{nb} Exam Bytes, {nm} common mistakes, {nf} figures, {programs} programs run, {facts} facts worked out; by section {counts}; {checks[0]} checks passed')
