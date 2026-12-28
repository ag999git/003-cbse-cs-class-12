"""Chapter 2 Python revision 2, online pages: the helpers of the page generators (28 Dec 2026). Made from
tools/ch01_pagekit.py, on Chapter 2's folders and the Class XI Chapters 12 to 16. Imported, never run.
O2-3: the Class XI See it and Bridge pages are links, checked in the Class XI folder (read only) when a page is made
and live before the push; once X1-1 copies a Class XI page into this site, its link opens the copy."""
import shutil
import sys

import ch02_common as K
from ch02_common import (block, c, code, evals, fig, further_box, head, lined, ok, out_box, run, sometimes_box,  # noqa
                         write)
from ch01_pagekit import fold, screen_of, table  # noqa: F401  (the same helpers, unchanged)

sys.path.insert(0, str(K.PROJECT / '50-tools'))
from watermark_v1 import mark, verify  # noqa: E402

XI = 'https://ag999git.github.io/002-cbse-cs-class-11/unit-2/'
XI_LOCAL = K.PROJECT.parent / 'Python-CBSE' / '60-github-repo' / '002-cbse-cs-class-11' / 'book' / 'unit-2'
C12, C13, C14 = '012-ch12-strings/', '013-ch13-lists/', '014-ch14-tuples/'
C15, C16 = '015-ch15-dictionaries/', '016-ch16-python-modules/'
CHAPTERS = {12: (C12, 'Strings'), 13: (C13, 'Lists'), 14: (C14, 'Tuples'), 15: (C15, 'Dictionaries'),
            16: (C16, 'Python modules')}


def shown(src, expect=None, error=None):
    """The program with line numbers, then its screen (output, then the error as the book prints it)."""
    body, msg = screen_of(src)
    if expect is not None:
        ok(body == expect.rstrip('\n'), (src, body))
    if error is not None:
        ok(msg.startswith(error) if error else msg == '', (src, msg))
    return lined(src) + '\n' + out_box(body) + '\n', body


def xi_title(path):
    """The H1 title of a Class XI page, read from the Class XI folder (the page must exist)."""
    p = XI_LOCAL / (path.rstrip('/') + '.md')
    ok(p.exists(), p)
    for ln in p.read_text(encoding='utf-8').splitlines():
        if ln.startswith('# '):
            return ln[2:].strip()
    raise ValueError(p)


def xi_link(path):
    """The address of a Class XI page; X1-1: once the page is copied into this website, the copy."""
    xi_title(path)
    n = int(path.split('-')[0])
    copy = f'from-class-xi/ch{n:02d}/{path.rstrip("/").split("/")[-1]}.md'
    if (K.D / copy).exists():
        return copy
    return f'{XI}{path.rstrip("/")}/'


def see(path, label, what):
    """A printed "See it" item: the Class XI interactive page, linked (O2-3)."""
    return (f'## {label}\n\nThe interactive page **[{xi_title(path)}]({xi_link(path)})** of the Class XI site {what} '
            'It opens in the Class XI book\'s website.\n\n')


def explained(title):
    return f'## Explained: {title}\n\n'


def practice(title):
    return f'## Practice: {title}\n\n'


def class_xi(chapter, sections, what):
    """The printed item "Class XI: Chapter N, sections ...": the chapter page and its section pages."""
    path, name = CHAPTERS[chapter]
    ok((XI_LOCAL / path / 'index.md').exists(), path)
    links = ', '.join(f'[{xi_title(p)}]({xi_link(p)})' for p in sections)
    return (f'## Class XI: Chapter {chapter}\n\nThe Class XI book teaches all of this in full, and its online pages are '
            f'kept: **[Class XI, Chapter {chapter}: {name}]({XI}{path})**. The sections named in the book: {links}. '
            f'{what}\n\n')


def from_xi(sec, pages):
    """The section "From Class XI": the Exam Bytes, mistakes and figures of the Class XI book on this section's
    topics (made by ch02_from_xi.py; left out until those pages exist), then more Class XI pages to go deeper."""
    rows = ''.join(f'- **[{xi_title(p)}]({xi_link(p)})**: {w}.\n' for p, w in pages)
    anchor = '{#s' + sec.replace('.', '-') + '}'
    book = []
    for f, name in (('exam-bytes', 'Exam Bytes'), ('common-mistakes', 'common mistakes'), ('figures', 'figures')):
        page = K.D / 'from-class-xi' / f'{f}.md'
        if not page.exists():
            continue
        text = page.read_text(encoding='utf-8')
        if anchor in text:
            part = text.split(anchor, 1)[1].split('\n## ', 1)[0]
            k = part.count('<figure') if f == 'figures' else part.count('*Class XI, Chapter')
            if k:
                book.append(f'[its {k if k > 1 else "one"} {name if k > 1 else name.rstrip("s")}]'
                            f'(from-class-xi/{f}.md#s{sec.replace(".", "-")})')
    joined = ', '.join(book[:-1]) + ' and ' + book[-1] if len(book) > 1 else ''.join(book)
    lead = (f'**From the Class XI book:** {joined} on the topics of this section, in the book\'s own words.\n\n'
            if book else '')
    return f'## From Class XI\n\n{lead}The Class XI pages on the topics of this section, to go deeper:\n\n{rows}\n'


def book_fig(png, alt, caption, width=680):
    """A figure of the printed chapter (already marked), copied from the chapter's images folder."""
    src = K.CH / 'images' / png
    ok(src.exists(), png)
    ok(verify(src)[0], ('not marked', png))
    shutil.copy2(src, K.IMG / png)
    return fig(png, alt, caption, width)


def cheat_sheets():
    rows = ''.join(f'- **[Chapter {n}: {name}]({xi_link(p + "revise-cheat-sheet")})**\n'
                   for n, (p, name) in CHAPTERS.items())
    return ('## The Class XI cheat sheets\n\nEach chapter that this chapter revises on one A4 page, to print and keep; '
            'every example on them was run in Python.\n\n' + rows + '\n')
