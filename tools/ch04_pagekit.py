"""Chapter 4 Exception handling, online pages: the helpers of the page generators (28 Dec 2026, late night; online plan
v1, O4-1 to O4-9 approved). The general helpers of ch01_pagekit.py and ch02_pagekit.py, on Chapter 4's folders, and two
of this chapter's own:
  rounds(): which blocks of a program's try statement ran, each time it ran (by sys.settrace on the program's lines,
            the blocks read from the program by ast; the output checked against a fresh Python's);
  whole():  Python's whole message, as a student's screen shows it (a fresh Python; the program named program.py).
Imported, never run."""
import ast
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import ch04_common as K
from ch04_common import (block, c, code, evals, fig, further_box, head, lined, ok, out_box, run,  # noqa: F401
                         sometimes_box)


def write(name, text, foot=True):
    """ch04_common.write, after checking that no path of this computer is on the page (a message may name one)."""
    for bad in (':\\Users', 'AppData', 'Anurag Gupta\\', str(K.PROJECT), 'OneDrive'):
        ok(bad not in text, ('a local path on the page', name, bad))
    K.write(name, text, foot)
from ch01_pagekit import fold, screen_of, table  # noqa: F401  (the same helpers, unchanged)

sys.path.insert(0, str(K.PROJECT / '50-tools'))
from watermark_v1 import TEXT, verify  # noqa: E402

XI = 'https://ag999git.github.io/002-cbse-cs-class-11/unit-2/'
XI_LOCAL = K.PROJECT.parent / 'Python-CBSE' / '60-github-repo' / '002-cbse-cs-class-11' / 'book' / 'unit-2'
C11 = '011-ch11-errors-and-debugging/'
ROOT_CLEAN = K.ROOT / 'clean-images' / 'ch04'
CH1 = K.PROJECT / '01-chapters' / 'ch01-python-revision-1'


# ------------------------------------------------------------------ page parts
def explained(title):
    return f'## Explained: {title}\n\n'


def practice(title):
    return f'## Practice: {title}\n\n'


def know_more(title, md):
    return f'## Know more: {title}\n\n' + sometimes_box(md)


def beyond(title, md):
    return f'## Beyond the syllabus: {title}\n\n' + further_box(md)


def screen_box(text, title='What the screen shows'):
    return f'```text title="{title}"\n{text.rstrip()}\n```\n'


def xi_title(path):
    p = XI_LOCAL / (path.rstrip('/') + '.md')
    ok(p.exists(), p)
    for ln in p.read_text(encoding='utf-8').splitlines():
        if ln.startswith('# '):
            return ln[2:].strip()
    raise ValueError(p)


def xi_link(path):
    """A Class XI page (checked in the Class XI folder, read only), opened on the Class XI site (O4-6: links)."""
    xi_title(path)
    return f'{XI}{path.rstrip("/")}/'


def from_xi(pages, lead='The Class XI pages on the topics of this section, to go deeper:'):
    rows = ''.join(f'- **[{xi_title(C11 + p)}]({xi_link(C11 + p)})**: {w}.\n' for p, w in pages)
    return f'## From Class XI\n\n{lead}\n\n{rows}\n'


def book_fig(png, alt, caption, width=680):
    """A figure of the printed chapter (already marked), copied from the chapter's images folder."""
    src = K.CH / 'images' / png
    ok(src.exists(), png)
    ok(verify(src)[0], ('not marked', png))
    shutil.copy2(src, K.IMG / png)
    return fig(png, alt, caption, width)


def site_fig(png, alt, caption, width=680):
    """A figure drawn for this site by ch04_figures.py (it must be there, and marked)."""
    from PIL import Image
    ok((K.IMG / png).exists(), png)
    # the clean copy was moved to clean-images/ch04 by ch04_figures.py, so the mark is checked by its stamp here
    ok(Image.open(K.IMG / png).info.get('Copyright') == TEXT, ('not marked', png))
    ok((ROOT_CLEAN / png).exists(), ('no clean copy kept', png))
    return fig(png, alt, caption, width)


def ch1_block(label):
    """A labelled program of the printed Chapter 1 (its newest version)."""
    import re
    v = max(CH1.glob('ch01-python-revision-1-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
    md = v.read_text(encoding='utf-8')
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', md, re.S):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            return m.group(2) + '\n'
    raise KeyError(label)


# ------------------------------------------------------------------ Python's whole message
_RUNNER = r'''
import builtins, json, sys, traceback, threading, _thread
cfg = json.load(open("cfg.json", encoding="utf-8"))
if cfg["echo"]:
    _in = builtins.input
    def _echo(prompt=""):
        v = _in(prompt)
        print(v)
        return v
    builtins.input = _echo
src = open("program.py", encoding="utf-8").read()
if cfg["interrupt"]:
    threading.Timer(cfg["interrupt"], _thread.interrupt_main).start()
try:
    code = compile(src, "program.py", "exec")
    exec(code, {"__name__": "__main__", "__builtins__": builtins})
except BaseException as e:
    sys.stdout.flush()
    tb = e.__traceback__
    while tb is not None and tb.tb_frame.f_code.co_filename != "program.py":
        tb = tb.tb_next
    te = traceback.TracebackException(type(e), e, tb)
    # only the program's own lines, as Python shows them (the echo of input() is this runner's, not the program's)
    te.stack = traceback.StackSummary.from_list([f for f in te.stack if f.filename == "program.py"])
    sys.stderr.write("".join(te.format()))
    sys.stderr.flush()
    import os
    os._exit(1)
'''


def whole(src, typed=(), files=None, interrupt=None, echo=True):
    """The screen with Python's whole message, as a fresh Python prints it for program.py: the output (each input()
    prompt with what was typed), then the traceback. interrupt: seconds after which Ctrl+C is pressed."""
    src = src if src.endswith('\n') else src + '\n'
    with tempfile.TemporaryDirectory() as d:
        for n, t in (files or {}).items():
            (Path(d) / n).write_text(t, encoding='utf-8')
        (Path(d) / 'program.py').write_text(src, encoding='utf-8')
        (Path(d) / 'cfg.json').write_text(json.dumps({'echo': echo and bool(typed), 'interrupt': interrupt}),
                                          encoding='utf-8')
        (Path(d) / 'runner.py').write_text(_RUNNER, encoding='utf-8')
        r = subprocess.run([sys.executable, '-I', '-X', 'utf8', 'runner.py'], cwd=d,
                           input=''.join(t + '\n' for t in typed), capture_output=True, text=True, encoding='utf-8',
                           timeout=30)
    return (r.stdout + r.stderr).rstrip('\n'), r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ''


# ------------------------------------------------------------------ which blocks ran
def try_of(src):
    """The one try statement of a program: [(block name, set of its body lines)], and the line of `try:`."""
    tries = [n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Try)]
    ok(len(tries) == 1, ('one try statement', src))
    t = tries[0]

    def span(stmts):
        return set(range(stmts[0].lineno, stmts[-1].end_lineno + 1))
    bl = [('try', span(t.body))]
    for h in t.handlers:
        bl.append(('except ' + ast.unparse(h.type) if h.type else 'except', span(h.body)))
    if t.orelse:
        bl.append(('else', span(t.orelse)))
    if t.finalbody:
        bl.append(('finally', span(t.finalbody)))
    return bl, t.lineno, set(range(t.lineno, t.end_lineno + 1))


def trace(src, typed=(), files=None):
    """Run src here, line by line: (events, output, the uncaught exception's name or ''). events: ('line', n,
    printed so far before the line) and ('exc', n, name). The output must be what a fresh Python prints."""
    src = src if src.endswith('\n') else src + '\n'
    feed, out, events = list(typed), io.StringIO(), []

    def fake_input(prompt=''):
        out.write(str(prompt))
        if not feed:
            raise EOFError('EOF when reading a line')
        v = feed.pop(0)
        out.write(v + '\n')
        return v

    def fake_print(*a, **k):
        print(*a, **k, file=out)

    def tr(frame, event, arg):
        if frame.f_code.co_filename != '<prog>':
            return tr
        if event == 'line':
            events.append(('line', frame.f_lineno, out.getvalue()))
        elif event == 'exception':
            events.append(('exc', frame.f_lineno, arg[0].__name__))
        return tr
    failed = ''
    here = os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        for n, t in (files or {}).items():
            (Path(d) / n).write_text(t, encoding='utf-8')
        os.chdir(d)
        code_ = compile(src, '<prog>', 'exec')
        sys.settrace(tr)
        try:
            exec(code_, {'__name__': '__main__', 'input': fake_input, 'print': fake_print})
        except BaseException as x:  # noqa: BLE001  (the program's own uncaught exception)
            failed = type(x).__name__
        finally:
            sys.settrace(None)
            os.chdir(here)
    real, msg = whole(src, typed, files)
    shown_out = out.getvalue().rstrip('\n')
    ok(real.startswith(shown_out), (src, real, shown_out))
    ok((msg.split(':')[0] == failed) if failed else msg == '', (src, msg, failed))
    return events, out.getvalue(), failed


def rounds(src, typed=(), files=None):
    """Each time the try statement ran: {'blocks': names in the order they ran, 'line': the line of try that threw,
    'exc': its name, 'stops': True when the exception left the statement and stopped the program}."""
    bl, head_line, whole_span = try_of(src)
    events, output, failed = trace(src, typed, files)
    rs, cur = [], None
    for e in events:
        if e[0] == 'line' and e[1] == head_line:
            cur = {'blocks': [], 'line': None, 'exc': None, 'stops': False, 'events': []}
            rs.append(cur)
            continue
        if cur is not None:
            cur['events'].append(e)
    for r in rs:
        for e in r['events']:
            if e[0] == 'line':
                for name, sp in bl:
                    if e[1] in sp and name not in r['blocks']:
                        r['blocks'].append(name)
            elif e[0] == 'exc' and r['line'] is None and e[1] in bl[0][1]:
                r['line'], r['exc'] = e[1], e[2]
        if 'try' not in r['blocks']:
            r['blocks'].insert(0, 'try')
    if failed and rs:
        # the program stopped in this statement if its exception passed through the statement's lines and no line
        # outside the statement ran after that (the exception may leave through a calling line: no line event there)
        ev = rs[-1]['events']
        ix = [i for i, e in enumerate(ev) if e[0] == 'exc' and e[1] in whole_span and e[2] == failed]
        if ix and all(e[1] in whole_span for e in ev[ix[-1] + 1:] if e[0] == 'line'):
            rs[-1]['stops'] = True
            rs[-1]['stop_exc'] = failed
            at = ev[ix[0]][1]                       # where it was first thrown, inside the statement
            rs[-1]['stop_block'] = next((n for n, sp in bl if at in sp), 'try')
    return rs, output, failed


def path_text(r):
    """One round in words: `try` (line 5 throws ZeroDivisionError) → `except ZeroDivisionError` → `finally`."""
    parts = []
    for b in r['blocks']:
        if b == 'try' and r['line']:
            parts.append(f'`try` (line {r["line"]} throws `{r["exc"]}`)')
        else:
            parts.append(f'`{b}`')
    tail = (f'; then the program stops with `{r["stop_exc"]}`' + stop_from(r) if r['stops']
            else '; then the program goes on')
    return ' → '.join(parts) + tail


def stop_from(r):
    """', thrown in `else`' when the exception that stopped the program came from a block other than try."""
    b = r.get('stop_block', 'try')
    return '' if b == 'try' or (r['line'] and r['exc'] == r['stop_exc']) else f', thrown in `{b}`'


def blocks_table(src, rs, first_col=None):
    """The "which blocks run" table: one row each time the try statement ran (made by program, never typed)."""
    bl, _, _ = try_of(src)
    names = [n for n, _ in bl]
    lead = bool(first_col) or len(rs) > 1         # one run of the statement needs no first column
    head_row = (([first_col[0]] if first_col else ['Run']) if lead else []) + ['In `try`'] + \
        [f'`{n}`' for n in names[1:]] + ['Then']
    rows = []
    for i, r in enumerate(rs):
        cells = ([first_col[1][i] if first_col else str(i + 1)] if lead else [])
        cells.append(f'line {r["line"]} throws `{r["exc"]}`' if r['line'] else 'nothing fails')
        cells += ['runs' if n in r['blocks'] else '—' for n in names[1:]]
        cells.append(f'stops with `{r["stop_exc"]}`' + stop_from(r) if r['stops'] else 'goes on')
        rows.append(cells)
    return table(head_row, rows, ('l' if lead else '') + 'l' + 'c' * (len(names) - 1) + 'l')
