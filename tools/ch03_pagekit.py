"""Chapter 3 Functions, online pages: the helpers of the section-page generators ch03_pages_a.py, _b.py and _c.py
(27 Dec 2026). Every program shown on a page is run here by a fresh Python, and its screen is shown as the book shows
it: the output, then "Error on line N:" and the error's last line. Imported, never run."""
from ch03_common import (block, c, code, error_line_no, evals, fig, further_box, head, last_line, lined, ok, out_box,
                         run, run_echo, sometimes_box, traceback_of, write)

__all__ = ['block', 'c', 'code', 'evals', 'fig', 'further_box', 'head', 'lined', 'ok', 'out_box', 'run',
           'sometimes_box', 'write', 'shown', 'screen_of', 'table', 'see', 'explained', 'know_more', 'beyond']


def screen_of(src, typed=(), files=None):
    """(screen text, error last line or ''): the output, then the error as the book prints it."""
    src = src if src.endswith('\n') else src + '\n'
    out, err = run_echo(src, typed) if typed else traceback_of(src, files=files)
    msg = last_line(err)
    body = out.rstrip('\n')
    if msg:
        body += ('\n' if body else '') + f'Error on line {error_line_no(err)}:\n{msg}'
    return body, msg


def shown(src, typed=(), files=None, expect=None, error=None, title=None):
    """The program with line numbers, then its screen. expect: the screen it must give (asserted); error: the start
    of the error's last line it must give ('' for none)."""
    body, msg = screen_of(src, typed, files)
    if expect is not None:
        ok(body == expect.rstrip('\n'), (src, body))
    if error is not None:
        ok(msg.startswith(error) if error else msg == '', (src, msg))
    t = f'```python linenums="1" title="{title}"\n{src.rstrip()}\n```\n' if title else lined(src)
    return t + '\n' + out_box(body) + '\n', body


def table(head_row, rows, align=None):
    """A Markdown table; align: a string of l, c, r, one letter a column."""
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


FLOW_HOW = ('Each box has a number; the arrows show the order in which Python runs the boxes, and the path of the '
            'example call is drawn in orange. Every chart was drawn by a program from the code itself, and checked: '
            'walking it box by box gives exactly what Python gives.')


def flows_here(page):
    """Rule 6.33 (27 Dec, F-2): the flowcharts of a section's programs that have an `if` or a loop."""
    from ch03_common import IMG
    from ch03_flow import TEXT_FLOWS
    keys = [(k, v) for k, v in TEXT_FLOWS.items() if v[3] == page]
    ok(keys, page)
    md = (explained("Flowcharts of this section's programs") +
          f'The programs of this section that have an `if` or a loop, as flowcharts. {FLOW_HOW}\n\n')
    for k, (label, fname, title, _) in keys:
        ok((IMG / f'c03-flow-{k}.png').exists(), k)
        md += f'### {title.split(": ", 1)[1]}\n\n' + fig(f'c03-flow-{k}.png', f'Flowchart of {title}',
                                                         f'{title}: its flowchart.', width=420)
    return md


def flow_in_fold(key, title, deeper=False):
    """A flowchart inside a folded answer (indented four spaces); deeper: the page is in a subfolder (questions/)."""
    from ch03_common import IMG, REL_IMG
    ok((IMG / f'c03-flow-{key}.png').exists(), key)
    text = '**The flowchart.** The path of this call is in orange.\n\n' + fig(f'c03-flow-{key}.png',
                                                                            f'Flowchart of {title}', f'{title}: its flowchart.', width=420)
    if deeper:
        text = text.replace(REL_IMG, '../' + REL_IMG)
    return ''.join('    ' + ln + '\n' if ln else '\n' for ln in text.rstrip('\n').split('\n')) + '\n'


# 27 Dec (O3-4, P-1: picture B approved): the full-colour pictures, made by OpenAI gpt-image-2 from the chapter
# folder's prompts-colour-v1.md, resized here for the web.
COLOUR = {  # jpg name: (raw picture in the chapter folder, alt text, caption)
    'colour-meera-dev-labels.jpg': ('col-labels-b', "Meera hands Dev the values 499 and 2; Dev's labels price and qty "
                                    'go on them, in order',
                                    'The call `line_total(499, 2)`: Meera hands over the values, ₹499 first and 2 '
                                    'second, and Dev ties his labels on them in the same order: `price` on the first, '
                                    '`qty` on the second. The labels are the parameters; the values are the arguments.'),
}


def colour(name, width=680):
    """Copy (once) and show one full-colour picture."""
    from ch03_common import CH, IMG
    raw, alt, cap = COLOUR[name]
    out = IMG / name
    if not out.exists():
        from PIL import Image
        im = Image.open(CH / 'images' / 'colour-raw' / 'colour' / 'openai' / f'{raw}.png').convert('RGB')
        im.thumbnail((1800, 1200))
        im.save(out, quality=88)
    ok(out.exists(), name)
    return fig(name, alt, cap, width=width)


def book_fig(png, alt, caption, width=680):
    """A figure of the printed book (v11), copied from the chapter's images folder."""
    import shutil
    from ch03_common import CH, IMG
    src = CH / 'images' / png
    ok(src.exists(), png)
    shutil.copy2(src, IMG / png)
    return fig(png, alt, caption, width)
