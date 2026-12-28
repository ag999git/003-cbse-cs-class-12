"""Chapter 2: "From the Class XI book" (O2-4, approved by Anurag on 28 Dec 2026 with O2-1 to O2-10).
The Exam Bytes (52) and the common-mistake boxes (27) of the printed Class XI chapters 12 to 16 (v51), copied from the
Class XI sources (read only: C:\\One-Drive-2025\\OneDrive\\Python-CBSE\\01-all-chapters-of-cbse-11\\chNN-...-v51.md),
grouped by the section of Chapter 2 that revises their topic, each with its source line. Pieces that point to a program
or a table beside them in the Class XI book are lightly edited to stand alone (FIXES).
Every program in them is run again here, and its "# value" comments are compared with what Python prints.
The figures page is made only when Anurag has chosen from 01-chapters/ch02-python-revision-2/ch02-classxi-figures-v1.md
(CHOSEN below); each copied figure is then marked (W-1 to W-5).
Made from tools/ch01_from_xi.py (Chapter 1 is unchanged). Run again whenever the Class XI chapters change.
Run:  py -3.12 -X utf8 tools/ch02_from_xi.py   (from the repository folder)."""
import contextlib
import io
import re

from ch02_common import D, PROJECT, checks, ok, write

XI = PROJECT.parent / 'Python-CBSE' / '01-all-chapters-of-cbse-11'
CHAPTERS = {12: ('ch12-strings', 'Strings'),
            13: ('ch13-lists', 'Lists'),
            14: ('ch14-tuples', 'Tuples'),
            15: ('ch15-dictionaries', 'Dictionaries'),
            16: ('ch16-python-modules', 'Python modules')}
BOOK = '*Computer Science with Python, Class XI* (Trividya)'

# The sections of Chapter 2, and where each Class XI section belongs
SECTIONS = {'2.1': 'Sequences: positions and slices', '2.2': 'Strings', '2.3': 'Lists', '2.4': 'Tuples',
            '2.5': 'Dictionaries', '2.6': 'Modules'}
PLACE = {'12.2': '2.1', '12.6': '2.1', '13.2': '2.1', '13.9': '2.2', '14.8': '2.2'}
BY_CHAPTER = {12: '2.2', 13: '2.3', 14: '2.4', 15: '2.5', 16: '2.6'}
NB, NM = 52, 27

# Pieces that point to what stands beside them in the Class XI book: (Class XI section, old words, new words)
FIXES = [
    ('12.7', ', as line 2 of "Count the digits" does.', '.'),
    ('15.6', 'a loop, as above, for its item.', 'a loop over `prices.items()` for its item.'),
    ('', 'Learn which module holds each name (Figure 16.1).',
     'Learn which module holds each name (Figure 16.1 of the Class XI book).'),
    ('13.2', ': for `cart`, `cart[2]` and `cart[-3]`.', ': for a list `cart` of three items, `cart[2]` is the last and `cart[-3]` the first.'),
    ('13.10', ', as Q27 does.', '.'),
    ('', 'For the two students of Q25, `len(marks)`',
     'For `marks = ((70, 80, 75), (60, 65, 90))`, two students with three marks each, `len(marks)`'),
    ('15.9', 'After Program 1, `len(counts)`',
     'After Program 1 of Class XI section 15.9, which counts the characters of `review = "good fit good price"` in a '
     'dictionary `counts`, `len(counts)`'),
    ('15.9', 'In Program 1, `counts[" "]`', 'In the same program, `counts[" "]`'),
]
# Pieces whose topic is another section of Chapter 2 than their Class XI section's (the start of the piece)
PLACE_TEXT = {'**Backward, one or two at a time.**': '2.1', '**A slice never gives an error.**': '2.1',
              '**`split()` or `split(" ")`?**': '2.2'}
APPEND = {}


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
    ok(sum(x['kind'] == 'byte' for x in items) == NB, 'bytes')
    ok(sum(x['kind'] == 'mistake' for x in items) == NM, 'mistakes')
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
        for start, sec in PLACE_TEXT.items():
            if x['text'].startswith(start):
                x['place'] = sec
                used.add(('p', start))
    ok(used == set(range(len(FIXES))) | {('a', s) for s, _ in APPEND} | {('p', t) for t in PLACE_TEXT}, ('fixes not used', set(range(len(FIXES))) - used))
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
                same = same or (ln[m.end():m.end() + 1] == '…' and str(va).startswith(b))   # 10.428… 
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
    md = NOINDEX + f'# {title}\n\n*Chapter 2 · From the Class XI book. {what} ' + INTRO.format(book=BOOK) + '*\n\n'
    k = 0
    for sec, name in SECTIONS.items():
        group = [x for x in items if x['kind'] == kind and x['place'] == sec]
        if not group:
            continue
        head = f'{sec} {name}'
        md += f'## {head} {{#s{sec.replace(".", "-")}}}\n\n'
        for x in group:
            k += 1
            if kind == 'byte':
                md += f'**{k}.** {x["text"]}\n\n*{where(x)}.*\n\n'
            else:
                md += f'{x["text"]}\n\n*{where(x)}.*\n\n'
    write(f'from-class-xi/{label}.md', md + COPYRIGHT + FOOT.format(v=sys.version.split()[0]), foot=False)
    return k


CHOSEN = [f'F{k}' for k in range(1, 33)]   # O2-4: Anurag, 28 Dec 2026: "all 32 approved"


def figures():
    """O2-4: the figures Anurag chooses from ch02-classxi-figures-v1.md, copied from the Class XI chapter folders into
    assets/images/class-xi/ and marked (W-1 to W-5), on one page grouped by the section of Chapter 2, each with its
    Class XI caption and source line."""
    import shutil
    import sys
    from ch02_common import CH, ROOT
    sys.path.insert(0, str(PROJECT / '50-tools'))
    from watermark_v1 import mark, verify
    rows = re.findall(r'^\| (F\d+) \| ([\d.]+) \| `([^`]+)` \| (\d+), ([\d.]+) \| (.*?) \| (.*?) \|$',
                      (CH / 'ch02-classxi-figures-v1.md').read_text(encoding='utf-8'), re.M)
    rows = [r for r in rows if r[0] in CHOSEN]
    ok(len(rows) == len(CHOSEN), (len(rows), CHOSEN))
    out = ROOT / 'book' / 'assets' / 'images' / 'class-xi'
    out.mkdir(parents=True, exist_ok=True)
    md = (NOINDEX + f'# From the Class XI book: the figures\n\n*Chapter 2 · From the Class XI book. {len(rows)} figures '
          'of the Class XI chapters 12 to 16, for topics this chapter revises in words, from ' + BOOK + ', the first '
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
            mark(out / f, dpi=300)                     # the copy just made is the clean Class XI picture
            ok(verify(out / f)[0], ('not marked', f))
            # 28 Dec 2026: the clean copy goes out of the published folder, to clean-images/class-xi/ (git ignores it)
            keep = out.parents[3] / 'clean-images' / 'class-xi'
            keep.mkdir(parents=True, exist_ok=True)
            (out / 'clean' / f).replace(keep / f)
            text = (XI / CHAPTERS[int(ch)][0] / f'{CHAPTERS[int(ch)][0]}-v51.md').read_text(encoding='utf-8')
            xi_title = re.search(rf'^## {re.escape(xsec)} (.+)$', text, re.M).group(1)
            m = re.search(re.escape(f) + r'\)\{width=([\d.]+)in\}', text)
            px = round(float(m.group(1)) * 110) if m else 560
            code = lambda s: re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
            code2 = lambda s: re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', code(s))
            md += (f'<figure markdown="span">\n  ![{cap.replace("`", "").replace("**", "")}](../../../assets/images/class-xi/{f}){{ style="max-width:{px}px" }}\n'
                   f'  <figcaption>{code2(cap)}<br><em>Class XI, Chapter {ch} ({CHAPTERS[int(ch)][1]}), section {xsec}: '
                   f'{code(xi_title)}.</em></figcaption>\n</figure>\n\n')
            ok('`' not in code2(cap) + code(xi_title), (cap, xi_title))
    write('from-class-xi/figures.md', md + COPYRIGHT, foot=False)
    return len(rows)


def index(nb, nm, nf):
    md = (NOINDEX + '# From the Class XI book\n\n*Chapter 2 · From the Class XI book. Pieces of ' + BOOK +
          ', the first book of this series, for the strings, lists, tuples, dictionaries and modules that this chapter '
          'revises.*\n\n| Page | What it has |\n|---|---|\n'
          f'| [Exam Bytes](exam-bytes.md) | the {nb} Exam Bytes of Class XI Chapters 12 to 16: the short facts the papers test |\n'
          f'| [Common mistakes](common-mistakes.md) | the {nm} common-mistake boxes of the same chapters, each in three parts: the wrong idea, why it is wrong, the right form |\n'
          + (f'| [Figures](figures.md) | {nf} figures of the same chapters, for topics this chapter revises in words |\n' if nf else '')
          + '\nThe pages of the Class XI website on the same topics are listed at the end of each section page of this '
          'chapter, under "From Class XI".\n')
    write('from-class-xi/index.md', md + COPYRIGHT, foot=False)
    (D / 'from-class-xi' / '.pages').write_text('title: "From the Class XI book"\nnav:\n    - index.md\n'
                                                '    - exam-bytes.md\n    - common-mistakes.md\n'
                                                + ('    - figures.md\n' if nf else ''), encoding='utf-8')


if __name__ == '__main__':
    items, programs, facts = build()
    nb = page(items, 'byte', 'From the Class XI book: the Exam Bytes', 'exam-bytes',
              'The Exam Bytes of the Class XI chapters 12 to 16, which this chapter revises.')
    nm = page(items, 'mistake', 'From the Class XI book: the common mistakes', 'common-mistakes',
              'The common-mistake boxes of the Class XI chapters 12 to 16, which this chapter revises.')
    ok(nb == NB and nm == NM, (nb, nm))
    nf = figures() if CHOSEN else 0
    index(nb, nm, nf)
    counts = {s: sum(x['place'] == s for x in items) for s in SECTIONS}
    print(f'{nb} Exam Bytes, {nm} common mistakes, {nf} figures, {programs} programs run, {facts} facts worked out; by section {counts}; {checks[0]} checks passed')
