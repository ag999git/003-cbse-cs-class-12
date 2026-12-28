"""Chapter 1 Python revision 1, online pages: the helpers of the page generators (28 Dec 2026). The general helpers
of tools/ch03_pagekit.py, on Chapter 1's folders. Imported, never run."""
import shutil

import ch01_common as K
from ch01_common import (block, c, code, error_line_no, evals, fig, further_box, head, last_line, lined, ok, out_box,
                         run, run_echo, sometimes_box, traceback_of, write)

__all__ = ['block', 'c', 'code', 'evals', 'fig', 'further_box', 'head', 'lined', 'ok', 'out_box', 'run',
           'sometimes_box', 'write', 'shown', 'screen_of', 'table', 'see', 'explained', 'know_more', 'beyond',
           'book_fig', 'class_xi', 'staircase']

XI = 'https://ag999git.github.io/002-cbse-cs-class-11/unit-2/'


def screen_of(src, typed=(), files=None):
    """(screen text, error last line or ''): the output, then the error as the book prints it."""
    src = src if src.endswith('\n') else src + '\n'
    out, err = run_echo(src, typed) if typed else traceback_of(src, files=files)
    msg = last_line(err)
    body = out.rstrip('\n')
    if msg:
        body += ('\n' if body else '') + f'Error on line {error_line_no(err)}:\n{msg}'
    return body, msg


def shown(src, typed=(), expect=None, error=None, title=None):
    """The program with line numbers, then its screen; expect: the screen it must give; error: the start of the
    error's last line it must give ('' for none)."""
    body, msg = screen_of(src, typed)
    if expect is not None:
        ok(body == expect.rstrip('\n'), (src, body))
    if error is not None:
        ok(msg.startswith(error) if error else msg == '', (src, msg))
    t = f'```python linenums="1" title="{title}"\n{src.rstrip()}\n```\n' if title else lined(src)
    return t + '\n' + out_box(body) + '\n', body


def table(head_row, rows, align=None):
    n = len(head_row)
    al = align or 'l' * n
    sep = ['---' if a == 'l' else ':-:' if a == 'c' else '--:' for a in al]
    out = ['| ' + ' | '.join(head_row) + ' |', '| ' + ' | '.join(sep) + ' |']
    for r in rows:
        ok(len(r) == n, r)
        out.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    return '\n'.join(out) + '\n\n'


def see(page, title, what):
    return f'## See it: {title}\n\nThe interactive page [{title}]({page}) {what}\n\n'


def explained(title):
    return f'## Explained: {title}\n\n'


def know_more(title, md):
    return f'## Know more: {title}\n\n' + sometimes_box(md)


def beyond(title, md):
    return f'## Beyond the syllabus: {title}\n\n' + further_box(md)


def book_fig(png, alt, caption, width=680):
    """A figure of the printed chapter, copied from the chapter's images folder."""
    src = K.CH / 'images' / png
    ok(src.exists(), png)
    shutil.copy2(src, K.IMG / png)
    return fig(png, alt, caption, width)


# The Class XI pages that the "Class XI: Chapter N" items open (O1-3: links, checked live before publishing)
CLASS_XI = {
    6: ('006-ch06-getting-started-with-python/', 'Chapter 6: Getting started with Python'),
    7: ('007-ch07-data-types-input-output/', 'Chapter 7: Data types, input and output'),
    '7.9': ('007-ch07-data-types-input-output/more-7-9-conversion/', 'Chapter 7, section 7.9: Type conversion'),
    8: ('008-ch08-operators-and-expressions/', 'Chapter 8: Operators and expressions'),
    '8.7': ('008-ch08-operators-and-expressions/more-8-7-precedence/', 'Chapter 8, section 8.7: Precedence'),
    9: ('009-ch09-conditional-statements/', 'Chapter 9: Conditional statements'),
    10: ('010-ch10-loops/', 'Chapter 10: Loops'),
    11: ('011-ch11-errors-and-debugging/', 'Chapter 11: Errors and debugging'),
}
XI_LOCAL = K.PROJECT.parent / 'Python-CBSE' / '60-github-repo' / '002-cbse-cs-class-11' / 'book' / 'unit-2'


def class_xi(key, title, what):
    """The section of a page that opens the Class XI chapter (the printed item "Class XI: Chapter N")."""
    path, name = CLASS_XI[key]
    local = XI_LOCAL / (path.rstrip('/') + '.md') if '/more-' in path else XI_LOCAL / path / 'index.md'
    ok(local.exists(), local)
    link = xi_link(path.rstrip('/')) if '/more-' in path else f'{XI}{path}'   # X1-1: a copied section opens its copy
    return (f'## {title}\n\nThe Class XI book teaches all of this in full, and its online pages are kept: '
            f'**[Class XI, {name}]({link})**. {what}\n\n')


# K1-1 (Anurag, 28 Dec 2026): on each section page, the Class XI pages on the same topics (links, never copies: O1-9)
C6, C7, C8 = '006-ch06-getting-started-with-python/', '007-ch07-data-types-input-output/', '008-ch08-operators-and-expressions/'
C9, C10, C11 = '009-ch09-conditional-statements/', '010-ch10-loops/', '011-ch11-errors-and-debugging/'
FROM_XI = {
    '1.2': [(C6 + 'see-it-token-explorer', 'See it: Token explorer', 'type any line of Python and see it cut into tokens, each named by its kind'),
            (C6 + 'see-it-identifier-checker', 'See it: Identifier checker', 'type a name and see whether Python accepts it'),
            (C6 + 'more-6-5-keywords-and-identifiers', 'Online for 6.5: keywords and identifiers', 'all 35 keywords with examples, and the rules for a name with the reason for each'),
            (C6 + 'more-6-6-literals-operators-punctuators', 'Online for 6.6: literals, operators and punctuators', 'thirty literals to judge, each decided by Python')],
    '1.3': [(C7 + 'see-it-type-detective', 'See it: Type detective', 'type a value and see its type, its truth value and what each conversion makes of it'),
            (C7 + 'more-7-7-print', 'Online for 7.7: output with print()', '`sep` and `end`, and ten `print()` lines to predict'),
            (C7 + 'more-7-8-input', 'Online for 7.8: input with input()', 'what `input()` returns for twelve typed answers')],
    '1.4': [(C6 + 'see-it-names-and-objects', 'See it: Names and objects, step by step', 'choose a program and press Next line: each name and the object it points to, after every line'),
            (C7 + 'explained-two-names-one-list', 'Explained: two names, one list', 'why a change made through one name is seen through the other'),
            (C7 + 'more-7-6-mutable', 'Online for 7.6: mutable and immutable types', 'the section on mutable and immutable types, online'),
            (C8 + 'more-8-6-identity', 'Online for 8.6: identity and membership', '`is` and `==` together, and when `is` is right')],
    '1.5': [(C7 + 'see-it-type-detective', 'See it: Type detective', 'type a value and see what `int()`, `float()`, `str()` and `bool()` make of it')],
    '1.6': [(C8 + 'more-8-2-arithmetic', 'Online for 8.2: arithmetic operators', '`//` and `%` with floats and with a negative divisor'),
            (C8 + 'more-8-4-logical', 'Online for 8.4: logical operators', '`and` and `or` with any values, and short-circuit drills'),
            (C8 + 'more-8-6-identity', 'Online for 8.6: identity and membership', '`is`, `==` and `in` with each collection')],
    '1.7': [(C8 + 'see-it-expression-stepper', 'See it: the Expression stepper', 'the Class XI page of the operator lab')],
    '1.8': [(C9 + 'see-it-which-branch-runs', 'See it: which branch runs?', 'type the inputs and press Next step: the box that runs is framed on the flowchart'),
            (C9 + 'more-9-5-elif', 'Online for 9.5: if–elif–else', 'the first true condition, boundaries, and a ladder with shared boundaries fixed'),
            (C9 + 'more-9-7-conditions', 'Online for 9.7: conditions in practice', 'the truth-value table and its two traps')],
    '1.9': [(C10 + 'see-it-watch-the-loop', 'See it: watch the loop', 'press Next step: the trace table grows by one row each time the loop asks its test'),
            (C10 + 'more-10-4-range', 'Online for 10.4: range() in full', 'the three forms, the negative step, empty ranges, and drills'),
            (C10 + 'more-10-7-break-continue', 'Online for 10.7: break and continue', 'drills, and dead code after `break`'),
            (C10 + 'more-10-8-patterns', 'Online for 10.8: nested loops, patterns, sep and end', 'how to plan any pattern, and seven more patterns'),
            (C10 + 'practice-loop-faults', 'Practice: the commonest loop faults', 'six faults that make a loop run for ever, never, once too often or once too few')],
    '1.10': [(C11 + 'see-it-which-kind-of-error', 'See it: which kind of error?', '42 programs: decide the kind, then see what Python really did'),
             (C11 + 'more-11-6-reading-errors', 'Online for 11.6: reading an error message', 'a whole traceback, part by part'),
             (C11 + 'more-11-5-three-kinds', 'Online for 11.5: the three kinds together', 'one program with all three kinds, corrected one at a time'),
             (C11 + 'practice-break-it-on-purpose', 'Practice: break it on purpose', 'four working programs, each broken one way at a time')],
}
CHEAT_SHEETS = [(C6, 6, 'Getting started with Python'), (C7, 7, 'Data types, input and output'), (C8, 8, 'Operators and expressions'),
                (C9, 9, 'Conditional statements'), (C10, 10, 'Loops'), (C11, 11, 'Errors and debugging')]


def xi_link(path):
    """The address of a Class XI page, after checking the page is in the Class XI folder (read only)."""
    ok((XI_LOCAL / (path.rstrip('/') + '.md')).exists(), path)
    # X1-1: once the Class XI page is copied into this website (tools/classxi_copy.py), the link opens the copy
    n = int(path.split('-')[0])
    copy = f'from-class-xi/ch{n:02d}/{path.rstrip("/").split("/")[-1]}.md'
    if (K.D / copy).exists():
        return copy
    return f'{XI}{path}/'


def from_xi(sec):
    """K1-1: the section "From Class XI": the Class XI pages on the topics of this section."""
    rows = ''.join(f'- **[{t}]({xi_link(p)})**: {w}.\n' for p, t, w in FROM_XI[sec])
    # X1-3 (28 Dec 2026): the Class XI Exam Bytes and common mistakes of this section (made first by ch01_from_xi.py)
    anchor = '{#s' + sec.replace('.', '-') + '}'
    book = []
    for f, name in (('exam-bytes', 'Exam Bytes'), ('common-mistakes', 'common mistakes'), ('figures', 'figures')):
        page = K.D / 'from-class-xi' / f'{f}.md'
        ok(page.exists(), page)
        text = page.read_text(encoding='utf-8')
        if anchor in text:
            part = text.split(anchor, 1)[1].split('\n## ', 1)[0]
            k = part.count('<figure') if f == 'figures' else part.count('*Class XI, Chapter')
            book.append(f'[its {k if k > 1 else "one"} {name if k > 1 else name.rstrip("s")}](from-class-xi/{f}.md#s{sec.replace(".", "-")})')
    joined = ', '.join(book[:-1]) + ' and ' + book[-1] if len(book) > 1 else ''.join(book)
    lead = (f'**From the Class XI book:** {joined} on the topics of this section, in the book\'s own words.\n\n'
            if book else '')
    return f'## From Class XI\n\n{lead}The Class XI pages on the topics of this section, to go deeper:\n\n{rows}\n'


def cheat_sheets():
    """K1-1: the six Class XI cheat sheets, for the one-page summary."""
    rows = ''.join(f'- **[Chapter {n}: {name}]({xi_link(c + "revise-cheat-sheet")})**\n' for c, n, name in CHEAT_SHEETS)
    return ('## The Class XI cheat sheets\n\nEach chapter that this chapter revises on one A4 page, to print and keep; '
            'every example on them was run in Python.\n\n' + rows + '\n')


def staircase(expr, lines_marked, value):
    """The printed staircase: each line with the part about to be worked out underlined (an HTML block)."""
    import html as H
    rows = []
    for k, ln in enumerate(lines_marked):
        t = H.escape(ln).replace('⟦', '<u class="c1u">').replace('⟧', '</u>')
        rows.append(('&nbsp;&nbsp;' if k == 0 else '= ') + t)
    rows.append(('= ' if rows else '&nbsp;&nbsp;') + '<b>' + H.escape(value) + '</b>')
    return ('<pre class="c1stair"><code>' + '\n'.join(rows) + '</code></pre>\n\n')


def fold(md, title='Answer'):
    """A folded answer (pymdownx.details): closed until the student opens it."""
    body = ''.join('    ' + ln + '\n' if ln else '\n' for ln in md.rstrip('\n').split('\n'))
    return f'??? success "{title}"\n\n{body}\n'


def lab_steps(exprs):
    """For each expression, what the operator lab (book/assets/javascripts/ch01-operator-lab.js) shows: {'lines':
    the marked lines, 'value', 'type'} or {'error'}. Each value is checked against Python here; the lab itself is
    tested against Python by tools/ch01_lab_test.py."""
    import json
    import shutil
    import subprocess
    import tempfile
    from pathlib import Path
    js = K.ROOT / 'book' / 'assets' / 'javascripts' / 'ch01-operator-lab.js'
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'e.json').write_text(json.dumps(list(exprs)), encoding='utf-8')
        (Path(d) / 't.js').write_text(
            f"const S = require({json.dumps(str(js))});\nconst es = require('./e.json');\n"
            "console.log(JSON.stringify(es.map(e => { const r = S.stepAll(e); return r.error ? {error: r.error.pyName} : "
            "{lines: r.steps.map(s => s.before), value: r.value, type: r.type}; })));\n", encoding='utf-8')
        out = subprocess.run([shutil.which('node'), 't.js'], cwd=d, capture_output=True, text=True, encoding='utf-8')
    res = json.loads(out.stdout)
    for e, r in zip(exprs, res):
        try:
            v = eval(e)
            ok('value' in r and r['value'] == repr(v) and r['type'] == type(v).__name__, (e, r))
        except Exception as x:  # noqa: BLE001
            ok(r.get('error') == type(x).__name__, (e, r))
    return res
