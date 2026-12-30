"""Chapter 6 Binary files and CSV files, online pages: what every generator shares (30 Dec 2026; online plan
01-chapters/ch06-binary-and-csv-files/ch06-online-plan-v1.md, O6-1 to O6-12 approved). Made from tools/ch05_common.py
(Chapter 5 is unchanged), with pickled data files: a file given as a list of objects is written by pickle.dump(), one
object each, and a .dat file left by a program is shown as the objects pickle.load() gives. Pages go to
book/unit-1/006-ch06-binary-and-csv-files/.
Every program is run here by a fresh Python 3.12 in a scratch folder, with its data files written there as a reader's
Python on Windows writes them (text mode: each line end is two bytes on the disk); the files the program leaves are
read back and shown. Nothing is typed by hand. Imported by the ch05_*.py generators, never run."""
import io
import pickle
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-1' / '006-ch06-binary-and-csv-files'
D.mkdir(parents=True, exist_ok=True)
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch06'
IMG.mkdir(parents=True, exist_ok=True)
REL_IMG = '../../assets/images/ch06/'
DATA = ROOT / 'book' / 'assets' / 'data' / 'ch06'
CH = PROJECT / '01-chapters' / 'ch06-binary-and-csv-files'
CLEAN = ROOT / 'clean-images' / 'ch06'
PYV = sys.version.split()[0]
FOOT = (f'\n---\n\n*Every output and every file on this page was made by running Python {PYV} on Windows, '
        'in a folder of its own.*\n')
XI = 'https://ag999git.github.io/002-cbse-cs-class-11/unit-2/'
XI_LOCAL = PROJECT.parent / 'Python-CBSE' / '60-github-repo' / '002-cbse-cs-class-11' / 'book' / 'unit-2'
checks = [0]


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


# ------------------------------------------------------------------ the printed chapter
def chapter_md():
    """The newest printed chapter, ch06-binary-and-csv-files-vN.md."""
    v = max(CH.glob('ch06-binary-and-csv-files-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
    return v.read_text(encoding='utf-8')


MD = chapter_md()


def block(label):
    """The code of the printed chapter's python block with label=<label> (the label ends the fence options)."""
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            return m.group(2) + '\n'
    raise KeyError(label)


def file_blocks():
    """Every data file of the printed chapter, in its order: [(name, text, ends with a line end, the label of the
    first program that reads it or '')]. The 'after' boxes (what a program left) are not data files."""
    out = []
    for m in re.finditer(r'```file \{([^}]*)\}\n(.*?)```', MD, re.S):
        opts = m.group(1).split()
        name = re.search(r'name=(\S+)', m.group(1)).group(1)
        if 'after' in opts:
            continue
        text = m.group(2).rstrip('\n')
        rest = MD[m.end():]
        user = ''
        for pm in re.finditer(r'```python \{([^}]*)\}', rest):
            dm = re.search(r'\bdata=([\w.,\-]+)', pm.group(1))
            if dm and name in dm.group(1).split(','):
                lm = re.search(r'label=(.*)$', pm.group(1))
                user = lm.group(1) if lm else ''
                break
        out.append((name, text, 'nonl' not in opts, user))
    return out


def chapter_file(name):
    """(text, ends with a line end) of the first data file of that name in the printed chapter."""
    for n, t, nl, _ in file_blocks():
        if n == name:
            return t, nl
    raise KeyError(name)


CUSTOMERS = [[101, 'Asha', 250], [102, 'Ravi', 80], [103, 'Meera', 120]]
ok(chapter_file('Customers.dat')[0] == '\n'.join(map(repr, CUSTOMERS)), 'Customers.dat as printed')
SALES_CSV = chapter_file('Sales.csv')[0] + '\n'
ok(SALES_CSV == 'order_id,item,qty,amount\n501,Kurta,2,1598\n502,Jeans,1,1299\n503,Shirt,3,2397\n', SALES_CSV)


# ------------------------------------------------------------------ running a program with its files
def loads(b):
    """The objects of a pickled file, as the reading loop gives them; ('broken', objects, error) if a load() fails."""
    f, out = io.BytesIO(b), []
    try:
        while True:
            out.append(pickle.load(f))
    except EOFError:
        return out
    except Exception as e:  # noqa: BLE001  (a file broken by an update in place)
        return ('broken', out, f'{type(e).__module__}.{type(e).__name__}: {e}'.replace('_pickle.', 'pickle.'))


class Run:
    """A program's run: out (the screen), msg (the error's last line or ''), line (its line number or None),
    files {name: text as read back, line ends as \\n; None if not there}, raw {name: bytes on the disk}."""

    def __init__(self, out, msg, line, files, raw):
        self.out, self.msg, self.line, self.files, self.raw = out, msg, line, files, raw

    def screen(self):
        """The output, then the error as the book prints it."""
        body = self.out
        if self.msg:
            body += ('\n' if body else '') + f'Error on line {self.line}:\n{self.msg}'
        return body


def run_f(src, files=None, typed=(), lf=False, show=None, cwd_sub=None, utf8=True):
    """Run src as program.py by a fresh Python in a scratch folder. files: {name: text} written in text mode, as a
    reader's Python on Windows writes them (lf=True: each line end one byte, as on Linux and Colab); a name may have
    folders ('Data/Stock.txt'). show: the names to read back after the run (default: every file of the folder but
    the program). cwd_sub: run from this sub-folder of the scratch folder (the program is saved there too).
    utf8=False: text files opened without an encoding use the Windows default, cp1252, as on a student's laptop."""
    src = src if src.endswith('\n') else src + '\n'
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        for n, t in (files or {}).items():
            p = d / n
            p.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(t, list):                      # a pickled file: one dump() for each object
                with open(p, 'wb') as fh:
                    for obj in t:
                        pickle.dump(obj, fh)
                continue
            with open(p, 'w', encoding='utf-8', newline='\n' if lf else None) as fh:
                fh.write(t)
        here = d / cwd_sub if cwd_sub else d
        here.mkdir(parents=True, exist_ok=True)
        (here / 'program.py').write_text(src, encoding='utf-8')
        if typed:
            # input() echoed, as a student's screen shows it; the runner lives in a folder of its own, so that the
            # program's folder holds only what a student's would
            rdir = Path(tempfile.mkdtemp())
            (rdir / 'echo_run.py').write_text(
                'import builtins as _b, runpy, sys\n_in = _b.input\ndef _echo(prompt=""):\n    v = _in(prompt)\n'
                '    print(v)\n    return v\n_b.input = _echo\nsys.argv = ["program.py"]\n'
                'runpy.run_path("program.py", run_name="__main__")\n', encoding='utf-8')
            target = str(rdir / 'echo_run.py')
        else:
            rdir, target = None, 'program.py'
        r = subprocess.run([sys.executable, '-E', '-s', '-X', 'utf8' if utf8 else 'utf8=0', target], cwd=here,
                           input=''.join(t + '\n' for t in typed), capture_output=True, text=True, encoding='utf-8',
                           timeout=20)
        if rdir:
            shutil.rmtree(rdir, ignore_errors=True)
        names = show if show is not None else sorted(
            p.relative_to(d).as_posix() for p in d.rglob('*') if p.is_file()
            and p.name != 'program.py' and '__pycache__' not in p.parts)
        got, raw = {}, {}
        for n in names:
            p = d / n
            if p.exists():
                raw[n] = p.read_bytes()
                if n.lower().endswith('.dat'):
                    got[n] = loads(raw[n])
                else:
                    got[n] = raw[n].decode('utf-8', errors='replace').replace('\r\n', '\n')
            else:
                got[n] = raw[n] = None
    err = r.stderr.strip().splitlines()
    msg = err[-1].strip() if err else ''
    lines = re.findall(r'File "[^"]*program\.py", line (\d+)', r.stderr)
    out = '\n'.join(ln.rstrip() for ln in r.stdout.rstrip('\n').split('\n')) if r.stdout.strip() else ''
    return Run(out, msg, int(lines[-1]) if lines else None, got, raw)


def run(src, files=None, **kw):
    """A run that must not fail."""
    r = run_f(src, files, **kw)
    ok(r.msg == '', (src, r.msg))
    return r


# ------------------------------------------------------------------ page parts
def head(title, label, intro):
    return f'# {title}\n\n*Chapter 6 · {label}. {intro}*\n\n'


def write(name, text, foot=True):
    """Write a page after checking that no path of this computer is on it (a message may name one)."""
    for bad in (':\\Users', 'AppData', 'Users\\Anurag', str(PROJECT), 'OneDrive', 'Temp\\'):   # the name alone is the copyright line
        ok(bad not in text, ('a local path on the page', name, bad))
    for code_ in re.findall(r'\b[A-Z]\d-\d+\b|\bO6-\d+|\bV6-\d+|\bB6-\d+|\bG4-\d+|\bT5-\d+', text):
        ok(False, ('an internal code on the page', name, code_))
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip('\n') + '\n' + (FOOT if foot else ''), encoding='utf-8')
    print('wrote', name)


def c(s):
    """Inline code safe in a table cell."""
    s = s.replace('|', '\\|')
    return f'`` {s} ``' if '`' in s else f'`{s}`'


def lined(src, title=None):
    t = f' title="{title}"' if title else ''
    return f'```python linenums="1"{t}\n{src.rstrip()}\n```\n'


def out_box(text, title='Output'):
    return f'```text title="{title}"\n{text.rstrip() if text.strip() else "(nothing is printed)"}\n```\n'


def file_box(name, text, when='the file'):
    """A file box, as in print: the file's name and 'the file' or 'after the run'; an empty file says so."""
    if text is None:
        return f'*`{name}` is not there.*\n\n'
    if isinstance(text, tuple) and text[0] == 'broken':       # a load() failed part way: the records, then the error
        body = '\n'.join(repr(o) for o in text[1]) + ('\n' if text[1] else '') + f'then load() stops: {text[2]}'
        return f'```text title="{name} · {when}: the reading loop gives"\n{body}\n```\n\n'
    if isinstance(text, list):
        if not text:
            return f'*`{name}`, {when}: the file is empty (0 bytes).*\n\n'
        body = '\n'.join(repr(o) for o in text)
        return f'```text title="{name} · {when}: the records in it"\n{body}\n```\n\n'
    if text == '':
        return f'*`{name}`, {when}: the file is empty (0 bytes).*\n\n'
    note = '' if text.endswith('\n') else '\n\n*The last line has no line end.*'
    return f'```text title="{name} · {when}"\n{text.rstrip(chr(10))}\n```\n{note}\n'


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
    """A folded answer (pymdownx.details): closed until the student opens it."""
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


def see_it(page, title, what):
    """The See it item: a link once the page is made (step 2 of the plan), a note until then."""
    if (D / page).exists():
        return f'## See it: {title}\n\nThe interactive page [{title}]({page}) {what}\n\n'
    return f'## See it: {title}\n\nThe interactive page *{title}* {what} (it is being made).\n\n'


def fig(name, alt, caption, width=680):
    return f'![{alt}]({REL_IMG}{name}){{ width="{width}" }}\n\n*{caption}*\n\n'


def book_fig(png, alt, caption, width=680):
    """A figure of the printed chapter (already marked by the chapter's figure script), copied to the site."""
    sys.path.insert(0, str(PROJECT / '50-tools'))
    from watermark_v1 import verify
    src = CH / 'images' / png
    ok(src.exists(), png)
    ok(verify(src)[0], ('not marked', png))
    shutil.copy2(src, IMG / png)
    return fig(png, alt, caption, width)


def site_fig(png, alt, caption, width=680):
    """A figure drawn for this site by ch05_figures.py (it must be there, marked, with its clean copy kept)."""
    from PIL import Image
    sys.path.insert(0, str(PROJECT / '50-tools'))
    from watermark_v1 import TEXT
    ok((IMG / png).exists(), png)
    ok(Image.open(IMG / png).info.get('Copyright') == TEXT, ('not marked', png))
    ok((CLEAN / png).exists(), ('no clean copy kept', png))
    return fig(png, alt, caption, width)


def xi_link(path, what):
    """A Class XI page (checked in the Class XI folder, read only), opened on the Class XI site: a link, not a copy."""
    p = XI_LOCAL / (path.rstrip('/') + '.md')
    ok(p.exists(), p)
    title = next(ln[2:].strip() for ln in p.read_text(encoding='utf-8').splitlines() if ln.startswith('# '))
    return f'- **[{title}]({XI}{path.rstrip("/")}/)** (Class XI): {what}.\n'
