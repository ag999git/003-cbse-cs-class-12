"""Chapter 4 Exception handling, online pages: what every generator shares (28 Dec 2026, late night; online plan
01-chapters/ch04-exception-handling/ch04-online-plan-v1.md, O4-1 to O4-9 approved). Made from tools/ch02_common.py
(Chapter 2 is unchanged). Pages go to book/unit-1/004-ch04-exception-handling/.
Every output and every error message is made here by running Python (a fresh interpreter for each program).
Run nothing from here: it is imported by the ch04_*.py generators."""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-1' / '004-ch04-exception-handling'
D.mkdir(parents=True, exist_ok=True)
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch04'
IMG.mkdir(parents=True, exist_ok=True)
REL_IMG = '../../assets/images/ch04/'
CH = PROJECT / '01-chapters' / 'ch04-exception-handling'
PYV = sys.version.split()[0]
FOOT = f'\n---\n\n*Every output and every error message on this page was made by running Python {PYV}.*\n'
checks = [0]
SYNTAX_KINDS = ('SyntaxError', 'IndentationError', 'TabError')


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def chapter_md():
    """The newest printed chapter, ch04-exception-handling-vN.md."""
    v = max(CH.glob('ch04-exception-handling-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
    return v.read_text(encoding='utf-8')


MD = chapter_md()


def block(label):
    """The code of the printed chapter's fenced python block with label=<label> (the label ends the fence options)."""
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            return m.group(2) + '\n'
    raise KeyError(label)


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 4 · {label}. {intro}*\n\n'


def write(name, text, foot=True):
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip('\n') + '\n' + (FOOT if foot else ''), encoding='utf-8')
    print('wrote', name)


def _tidy(stderr):
    """Python names a file by its full path: show program.py, as on a student's screen."""
    return re.sub(r'File "[^"]*program\.py"', 'File "program.py"', stderr)


def traceback_of(src, typed=(), files=None):
    """(stdout, stderr) of src run as program.py by a fresh Python; files = {name: text} written beside it."""
    with tempfile.TemporaryDirectory() as d:
        for n, t in (files or {}).items():
            (Path(d) / n).write_text(t, encoding='utf-8')
        (Path(d) / 'program.py').write_text(src, encoding='utf-8')
        # -I leaves the program's own folder off the import path; a program with its own modules needs it
        flags = ['-E', '-s'] if files else ['-I']
        r = subprocess.run([sys.executable, *flags, '-X', 'utf8', 'program.py'], cwd=d,
                           input=''.join(t + '\n' for t in typed), capture_output=True, text=True, encoding='utf-8',
                           timeout=20)
    return r.stdout, _tidy(r.stderr)


def run_echo(src, typed=()):
    """The screen as a student sees it: each input() prompt followed by what was typed."""
    pre = ('import builtins as _b\n_in = _b.input\ndef _echo(prompt=""):\n    v = _in(prompt)\n    print(v)\n'
           '    return v\n_b.input = _echo\n')
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'program.py').write_text(src, encoding='utf-8')
        (Path(d) / 'run.py').write_text(pre + 'import runpy\nrunpy.run_path("program.py", run_name="__main__")\n',
                                        encoding='utf-8')
        r = subprocess.run([sys.executable, '-I', '-X', 'utf8', 'run.py'], cwd=d,
                           input=''.join(t + '\n' for t in typed), capture_output=True, text=True, encoding='utf-8',
                           timeout=20)
    return r.stdout, _tidy(r.stderr)


def last_line(stderr):
    ls = stderr.strip().splitlines()
    return ls[-1] if ls else ''


def error_line_no(stderr):
    ns = re.findall(r'File "program\.py", line (\d+)', stderr)
    return int(ns[-1]) if ns else None


def run(src, files=None):
    """stdout of a program run by a fresh Python (it must not fail)."""
    out, err = traceback_of(src if src.endswith('\n') else src + '\n', files=files)
    ok(err == '', (src, err))
    return out


def screen(src, typed=(), files=None):
    """What the screen shows: the output, then the error's last line if there is one."""
    src = src if src.endswith('\n') else src + '\n'
    if typed:
        out, err = run_echo(src, typed)
    else:
        out, err = traceback_of(src, files=files)
    msg = last_line(err)
    return (out + (msg + '\n' if msg else '')).rstrip('\n'), msg, error_line_no(err)


def error_of(src, files=None):
    """(last line of the error, its line number); the program must fail."""
    _, err = traceback_of(src if src.endswith('\n') else src + '\n', files=files)
    m = last_line(err)
    ok(m != '', f'{src!r} gave no error')
    return m, error_line_no(err)


def evals(setup, exprs):
    """For each expression, what Python gives after setup: ('value', repr) or ('error', 'Name: message')."""
    prog = (setup + '\nimport json as _j\n_r = []\nfor _e in ' + repr(list(exprs)) + ':\n    try:\n'
            '        _r.append(["value", repr(eval(_e))])\n    except Exception as _x:\n'
            '        _r.append(["error", type(_x).__name__ + ": " + str(_x)])\nprint(_j.dumps(_r))\n')
    return [tuple(x) for x in json.loads(run(prog))]


def code(src, lang='python'):
    return f'```{lang}\n{src.rstrip()}\n```\n'


def lined(src):
    """A program with line numbers in the margin (Material's linenums)."""
    return f'```python linenums="1"\n{src.rstrip()}\n```\n'


def out_box(text):
    return f'```text title="Output"\n{text.rstrip()}\n```\n'


def c(s):
    """Inline code safe in a table cell."""
    s = s.replace('|', '\\|')
    return f'`` {s} ``' if '`' in s else f'`{s}`'


def fig(name, alt, caption, width=680):
    return f'![{alt}]({REL_IMG}{name}){{ width="{width}" }}\n\n*{caption}*\n\n'


def further_box(md):
    return ('<div class="syl-box" markdown="1">\n<p class="syl-box__label">Not in syllabus: further study</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def sometimes_box(md):
    return ('<div class="syl-box syl-box--sometimes" markdown="1">\n<p class="syl-box__label">Sometimes asked</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def order(src):
    """The line numbers in the order they run, in the chapter's form (the same tracer as the chapter's check_v8.py):
    a def line of the main program is not counted when read; a call adds its header and its body's lines; the calling
    line is written again when Python comes back to it."""
    seen = []
    lines = src.split('\n')

    def tr(frame, event, arg):
        if frame.f_code.co_filename != '<prog>':
            return tr
        if event == 'call' and frame.f_code.co_name != '<module>':
            seen.append(frame.f_code.co_firstlineno)
        elif event == 'line':
            if not (frame.f_code.co_name == '<module>' and lines[frame.f_lineno - 1].startswith('def ')):
                seen.append(frame.f_lineno)
        elif event == 'return' and frame.f_code.co_name != '<module>':
            back = frame.f_back
            if back is not None and back.f_code.co_filename == '<prog>':
                seen.append(back.f_lineno)
        return tr
    code_ = compile(src, '<prog>', 'exec')
    sys.settrace(tr)
    try:
        exec(code_, {'print': lambda *a, **k: None})
    finally:
        sys.settrace(None)
    out = []
    for n in seen:
        if not out or out[-1] != n:
            out.append(n)
    return out
