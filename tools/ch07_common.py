"""Chapter 7 Stack, online pages: what every generator shares (31 Dec 2026; online plan
01-chapters/ch07-stack/ch07-online-plan-v1.md, O7-1 to O7-12 approved). Made from tools/ch06_common.py (Chapter 6 is
unchanged), without data files: the chapter has none. Pages go to book/unit-1/007-ch07-stack/.
Every program is run here by a fresh Python 3.12 in a scratch folder; nothing is typed by hand.
Every program shown carries # comments (plan, section 8; Anurag, 31 Dec), except the code of a "what does it print?"
or "find the error" question, where a comment would give the answer away. No line is wider than 72 characters
(Anurag, 31 Dec 2026; the plan said 79).
Imported by the ch07_*.py generators, never run."""
import ast
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-1' / '007-ch07-stack'
D.mkdir(parents=True, exist_ok=True)
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch07'
IMG.mkdir(parents=True, exist_ok=True)
REL_IMG = '../../assets/images/ch07/'
CH = PROJECT / '01-chapters' / 'ch07-stack'
CLEAN = ROOT / 'clean-images' / 'ch07'
PYV = sys.version.split()[0]
FOOT = f'\n---\n\n*Every output on this page was made by running Python {PYV}.*\n'
WIDTH = 72                       # Anurag, 31 Dec: 72, so a code box needs no sideways scroll
checks = [0]


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


# ------------------------------------------------------------------ the printed chapter
def chapter_md():
    """The newest printed chapter, ch07-stack-vN.md."""
    v = max(CH.glob('ch07-stack-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
    return v.read_text(encoding='utf-8')


MD = chapter_md()


def block(label):
    """The code of the printed chapter's python block with label=<label>."""
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            return m.group(2) + '\n'
    raise KeyError(label)


def typed_of(label):
    """The values the printed chapter types into a program (its input=a|b|c option)."""
    for m in re.finditer(r'```python \{([^}]*)\}', MD):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            t = re.search(r'\binput=(\S+)', m.group(1))
            return t.group(1).split('|') if t else []
    raise KeyError(label)


# ------------------------------------------------------------------ running a program
class Run:
    def __init__(self, out, msg, line):
        self.out, self.msg, self.line = out, msg, line

    def screen(self):
        body = self.out
        if self.msg:
            body += ('\n' if body else '') + f'Error on line {self.line}:\n{self.msg}'
        return body


def run_f(src, typed=()):
    """Run src as program.py by a fresh Python in a scratch folder; input() is echoed, as a student's screen shows it."""
    src = src if src.endswith('\n') else src + '\n'
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / 'program.py').write_text(src, encoding='utf-8')
        target = 'program.py'
        if typed:
            (d / 'echo_run.py').write_text(
                'import builtins as _b, runpy, sys\n_in = _b.input\ndef _echo(prompt=""):\n    v = _in(prompt)\n'
                '    print(v)\n    return v\n_b.input = _echo\nsys.argv = ["program.py"]\n'
                'runpy.run_path("program.py", run_name="__main__")\n', encoding='utf-8')
            target = 'echo_run.py'
        r = subprocess.run([sys.executable, '-E', '-s', '-X', 'utf8', target], cwd=d,
                           input=''.join(t + '\n' for t in typed), capture_output=True, text=True, encoding='utf-8',
                           timeout=60)
    err = r.stderr.strip().splitlines()
    msg = err[-1].strip() if err else ''
    lines = re.findall(r'File "[^"]*program\.py", line (\d+)', r.stderr)
    out = '\n'.join(ln.rstrip() for ln in r.stdout.rstrip('\n').split('\n')) if r.stdout.strip() else ''
    return Run(out, msg, int(lines[-1]) if lines else None)


def run(src, typed=()):
    r = run_f(src, typed)
    ok(r.msg == '', (src, r.msg))
    return r


# ------------------------------------------------------------------ page parts
def head(title, label, intro):
    return f'# {title}\n\n*Chapter 7 · {label}. {intro}*\n\n'


def write(name, text, foot=True):
    for bad in (':\\Users', 'AppData', 'Users\\Anurag', str(PROJECT), 'OneDrive', 'Temp\\'):
        ok(bad not in text, ('a local path on the page', name, bad))
    for code_ in re.findall(r'\bO7-\d+|\bV7-\d+|\bS7-\d+|\bW7\.\d+|\b[A-Z]\d-\d+\b', text):
        ok(False, ('an internal code on the page', name, code_))
    ok('call stack' not in text.lower(), ('no call stack (Chapter 3)', name))
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip('\n') + '\n' + (FOOT if foot else ''), encoding='utf-8')
    print('wrote', name)


def c(s):
    s = s.replace('|', '\\|')
    return f'`` {s} ``' if '`' in s else f'`{s}`'


def lined(src, title=None, bare=False):
    """A program with line numbers. Every program has comments unless bare=True (the code of a question that asks
    what it prints or where its error is); no line is wider than WIDTH."""
    src = narrow(src) if not bare else src
    for ln in src.rstrip().split('\n'):
        ok(len(ln) <= WIDTH, ('a line wider than 72', ln))
    has = '#' in re.sub(r'"[^"]*"|\'[^\']*\'', '', src)
    ok(has != bare, ('comments' if not bare else 'no comments', src[:60]))
    t = f' title="{title}"' if title else ''
    return f'```python linenums="1"{t}\n{src.rstrip()}\n```\n'


def out_box(text, title='Output'):
    return f'```text title="{title}"\n{text.rstrip() if text.strip() else "(nothing is printed)"}\n```\n'


def table(head_row, rows, align=None):
    n = len(head_row)
    al = align or 'l' * n
    sep = ['---' if a == 'l' else ':-:' if a == 'c' else '--:' for a in al]
    out = ['| ' + ' | '.join(head_row) + ' |', '| ' + ' | '.join(sep) + ' |']
    for r in rows:
        ok(len(r) == n, r)
        out.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    return '\n'.join(out) + '\n\n'


def fold(md, title='Answer'):
    body = ''.join('    ' + ln + '\n' if ln else '\n' for ln in md.rstrip('\n').split('\n'))
    return f'??? success "{title}"\n\n{body}\n'


def further_box(md):
    return ('<div class="syl-box" markdown="1">\n<p class="syl-box__label">Not in syllabus: further study</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def more_on(sec, title):
    return f'## More on {sec}: {title}\n\n'


def explained(title):
    return f'## Explained: {title}\n\n'


def practice(title):
    return f'## Practice: {title}\n\n'


def beyond(title, md):
    return f'## Beyond the syllabus: {title}\n\n' + further_box(md)


def link_or_note(kind, page, title, what):
    """An item whose page comes in a later step of the plan: a link once the page is made, a note until then."""
    if (D / page).exists():
        return f'## {kind}: {title}\n\nThe page [{title}]({page}) {what}\n\n'
    return f'## {kind}: {title}\n\nThe page *{title}* {what} (it is being made).\n\n'


def at(src, n, text):
    """Assert that line n of src holds text: every "line N" the page names is checked."""
    ok(text in src.split('\n')[n - 1], ('line', n, 'is not', text, src.split('\n')[n - 1]))


def narrow(src):
    """A printed program, its end comments moved left so that no line is wider than WIDTH: the same code and the
    same comments, only the column changes (the printed page is wider than a phone)."""
    rows = []
    for ln in src.rstrip('\n').split('\n'):
        m = re.match(r'^(.*?\S)\s{2,}(# .*)$', ln)
        rows.append((m.group(1), m.group(2)) if m and not ln.lstrip().startswith('#') else (ln, None))
    codes = [a for a, b in rows if b]
    if not codes:
        return src
    col = min(max(len(a) for a in codes) + 2, WIDTH - max(len(b) for a, b in rows if b))
    out = [a if b is None else (a + ' ' * max(2, col - len(a)) + b) for a, b in rows]
    for ln in out:
        ok(len(ln) <= WIDTH, ('still wider than 72', ln))
    back = [re.sub(r'\s+', ' ', x) for x in out]
    ok(back == [re.sub(r'\s+', ' ', x) for x in src.rstrip('\n').split('\n')], 'narrow() changed more than spaces')
    return '\n'.join(out) + '\n'


def see_it(page, title, what):
    """The See it item: a link once the page is made (step 2 of the plan), a note until then."""
    if (D / page).exists():
        return f'## See it: {title}\n\nThe interactive page [See it: {title}]({page}) {what}\n\n'
    return f'## See it: {title}\n\nThe interactive page *See it: {title}* {what} (it is being made).\n\n'


def trace_link(what):
    """The Trace it yourself item: a link once the page is made (step 4 of the plan), a note until then."""
    page = 'practice-trace-it-yourself.md'
    if (D / page).exists():
        return f'## Trace it yourself\n\nThe page [Trace it yourself]({page}) {what}\n\n'
    return f'## Trace it yourself\n\nThe page *Trace it yourself* {what} (it is being made).\n\n'


def sim(start, ops):
    """Work a list of stack operations on a copy of start; give the stack after them and what each pop, peek,
    size or empty test gave, in order ('underflow' for a pop or peek of an empty stack)."""
    s, gave = list(start), []
    for op in ops:
        name, *arg = op.split(' ', 1)
        if name == 'push':
            s.append(ast.literal_eval(arg[0]))
        elif name in ('pop', 'peek'):
            if not s:
                gave.append('underflow')
            else:
                gave.append(s.pop() if name == 'pop' else s[-1])
        elif name == 'size':
            gave.append(len(s))
        elif name == 'empty?':
            gave.append(len(s) == 0)
        else:
            raise ValueError(op)
    return s, gave


def shown(src, typed=(), title=None, err=False, bare=False):
    """A program and its output (or its error), from one real run."""
    r = run_f(src, typed)
    ok(bool(r.msg) == err, (src, r.msg))
    return lined(src, title, bare) + '\n' + out_box(r.screen(), 'Output' if not err else 'Output and error') + '\n', r


def fig(name, alt, caption, width=680):
    return f'![{alt}]({REL_IMG}{name}){{ width="{width}" }}\n\n*{caption}*\n\n'


def book_fig(png, alt, caption, width=680):
    """A figure of the printed chapter (marked by the chapter's figure script), copied to the site."""
    sys.path.insert(0, str(PROJECT / '50-tools'))
    from watermark_v1 import verify
    src = CH / 'images' / png
    ok(src.exists(), png)
    ok(verify(src)[0], ('not marked', png))
    shutil.copy2(src, IMG / png)
    return fig(png, alt, caption, width)


def site_fig(png, alt, caption, width=680):
    """A figure drawn for this site by ch07_figures.py (there, marked, its clean copy kept)."""
    from PIL import Image
    sys.path.insert(0, str(PROJECT / '50-tools'))
    from watermark_v1 import TEXT
    ok((IMG / png).exists(), png)
    ok(Image.open(IMG / png).info.get('Copyright') == TEXT, ('not marked', png))
    ok((CLEAN / png).exists(), ('no clean copy kept', png))
    return fig(png, alt, caption, width)
