"""X1-1 (approved by Anurag, 28 Dec 2026): copy the chosen pages of the Class XI website into the Class XII website,
under Chapter 1's "From the Class XI book" (book/unit-1/001-ch01-python-revision-1/from-class-xi/chNN/).

X1-2: run it into this website only after the Class XI printer's corrections are final, and again after any later
change to those pages. Until then it is run only into a copy of this repository, to test it.

What is copied (the Class XI repository is only read: C:\\One-Drive-2025\\OneDrive\\Python-CBSE\\60-github-repo\\002-cbse-cs-class-11):
  - the See it pages of Class XI chapters 6 to 11 (their scripts too, into assets/javascripts/class-xi/);
  - the six cheat sheets (and their PDFs);
  - the Class XI pages that Chapter 1 links to (ch01_pagekit.FROM_XI and CLASS_XI), and the practice pages named in X1-1.
Each copy: the "do not list" mark (X1-6); a line naming where it comes from, with a link to the page on the Class XI
website; its pictures copied; its links to other copied pages kept inside this website, and its other links sent to
the Class XI website. Then run tools/ch01_from_xi.py, the page scripts and tools/menu_build.py again.

Run:  py -3.12 -X utf8 tools/classxi_copy.py --site <folder of a copy of this repository>
      py -3.12 -X utf8 tools/classxi_copy.py --site . --x1-2-corrections-final      (this website: on Anurag's word)"""
import argparse
import posixpath
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ch01_pagekit as P  # noqa: E402

XI_REPO = HERE.parent.parent.parent.parent / 'Python-CBSE' / '60-github-repo' / '002-cbse-cs-class-11'
XI_BOOK = XI_REPO / 'book'
XI_SITE = 'https://ag999git.github.io/002-cbse-cs-class-11/'
CH_DIRS = {6: 'unit-2/006-ch06-getting-started-with-python', 7: 'unit-2/007-ch07-data-types-input-output',
           8: 'unit-2/008-ch08-operators-and-expressions', 9: 'unit-2/009-ch09-conditional-statements',
           10: 'unit-2/010-ch10-loops', 11: 'unit-2/011-ch11-errors-and-debugging'}
CH_NAMES = {6: 'Getting started with Python', 7: 'Data types, input and output', 8: 'Operators and expressions',
            9: 'Conditional statements', 10: 'Loops', 11: 'Errors and debugging'}
PRACTICE = ['010-ch10-loops/practice-loop-faults', '011-ch11-errors-and-debugging/practice-break-it-on-purpose'] + [
    d.split('/')[1] + '/practice-flowcharts-of-the-programs' for d in CH_DIRS.values()]
OUT_REL = 'unit-1/001-ch01-python-revision-1/from-class-xi'
NOINDEX = 'robots: noindex'


def chosen():
    """The Class XI pages to copy, as paths inside the Class XI book folder (without .md)."""
    pages = set()
    for n, d in CH_DIRS.items():
        for f in sorted((XI_BOOK / d).glob('see-it-*.md')):
            pages.add(f'{d}/{f.stem}')
        pages.add(f'{d}/revise-cheat-sheet')
    for rows in P.FROM_XI.values():
        for path, _, _ in rows:
            pages.add('unit-2/' + path.strip('/'))
    for path, _ in P.CLASS_XI.values():
        if '/more-' in path:
            pages.add('unit-2/' + path.strip('/'))
    for p in PRACTICE:
        pages.add('unit-2/' + p)
    for p in pages:
        assert (XI_BOOK / (p + '.md')).exists(), p
    return sorted(pages)


def chapter_of(p):
    return int(re.search(r'/0?(\d+)-ch', '/' + p.split('/')[1]).group(1))


def dest_of(p):
    """Where a copied page goes, inside book/: from-class-xi/chNN/<name>.md."""
    return f'{OUT_REL}/ch{chapter_of(p):02d}/{p.split("/")[-1]}.md'


def live_url(p):
    """The address on the Class XI website of a page p (a path inside book/, ending in .md)."""
    p = p[:-3]
    if p.endswith('/index') or p == 'index':
        p = p[:-5].rstrip('/')
    return XI_SITE + (p + '/' if p else '')


def rewrite(text, src, dst, copied, assets):
    """Rewrite every relative link and picture of a copied page for its new place."""
    src_dir, dst_dir = posixpath.dirname(src), posixpath.dirname(dst)

    def fix(target):
        if re.match(r'^(https?:|mailto:|#|data:|javascript:)', target) or target == '':
            return target
        path, frag = (target.split('#', 1) + [''])[:2]
        frag = '#' + frag if frag else ''
        full = posixpath.normpath(posixpath.join(src_dir, path))
        if path.endswith('/') or not posixpath.splitext(path)[1]:     # a folder-style address
            cand = [full + '.md', full + '/index.md']
            full = next((c for c in cand if (XI_BOOK / c).exists()), full + '.md')
        if full.endswith('.md'):
            if full[:-3] in copied:
                return posixpath.relpath(dest_of(full[:-3]), dst_dir) + frag
            return live_url(full) + frag
        if not (XI_BOOK / full).exists():
            raise SystemExit(f'{src}: the file {full} is missing in the Class XI repository')
        new = 'assets/class-xi/' + full.split('assets/', 1)[1] if full.startswith('assets/') else 'assets/class-xi/' + full
        assets.add((full, new))
        return posixpath.relpath(new, dst_dir) + frag

    text = re.sub(r'(\]\()([^)\s]+)(\))', lambda m: m.group(1) + fix(m.group(2)) + m.group(3), text)
    text = re.sub(r'((?:src|href)=")([^"]+)(")', lambda m: m.group(1) + fix(m.group(2)) + m.group(3), text)
    return text


def mark(text, src):
    """The "do not list" mark in the page's header, and the line that names where the page comes from."""
    if text.startswith('---\n'):
        head, body = text[4:].split('\n---\n', 1)
        head = '---\n' + head.rstrip('\n') + f'\n{NOINDEX}\n---\n'
    else:
        head, body = f'---\n{NOINDEX}\n---\n\n', text
    m = re.search(r'^# .+$', body, re.M)
    assert m, src
    line = (f'\n\n*From the Class XI book\'s website, Chapter {chapter_of(src[:-3])} ({CH_NAMES[chapter_of(src[:-3])]}): '
            f'[the same page there]({live_url(src)}). Copied for Chapter 1 of the Class XII book, which revises it.*')
    # Y1-1 (Anurag, 28 Dec 2026): the copyright line at the end of every copied page
    end = ('\n\n**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, '
           'Class XI* (Trividya).\n')
    return head + body[:m.end()] + line + body[m.end():].rstrip('\n') + end


def scripts(site, pages_text):
    """The Class XI scripts the copied pages use, into assets/javascripts/class-xi/, named in mkdocs.yml."""
    xi_yml = (XI_REPO / 'mkdocs.yml').read_text(encoding='utf-8')
    names = re.findall(r'^  - assets/javascripts/(ch(?:0[6-9]|1[01])-[\w-]+\.js)$', xi_yml, re.M)
    if 'pr-item' in pages_text:
        names.append('predict.js')
    out = site / 'book' / 'assets' / 'javascripts' / 'class-xi'
    out.mkdir(parents=True, exist_ok=True)
    for n in names:
        shutil.copy2(XI_BOOK / 'assets' / 'javascripts' / n, out / n)
    yml = (site / 'mkdocs.yml').read_text(encoding='utf-8')
    yml = re.sub(r'^  - assets/javascripts/class-xi/[^\n]+\n', '', yml, flags=re.M)
    block = ''.join(f'  - assets/javascripts/class-xi/{n}\n' for n in names)
    yml = re.sub(r'(extra_javascript:\n(?:  - [^\n]+\n)+)', lambda m: m.group(1) + block, yml, count=1)
    (site / 'mkdocs.yml').write_text(yml, encoding='utf-8')
    return names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--site', required=True, help='the repository folder to copy into')
    ap.add_argument('--x1-2-corrections-final', action='store_true',
                    help='needed to write into this website itself (X1-2: only after the Class XI corrections)')
    a = ap.parse_args()
    site = Path(a.site).resolve()
    if (site / '.git').exists() and not a.x1_2_corrections_final:     # the website itself (a test copy has no .git)
        raise SystemExit('X1-2: this is the Class XII website itself. Copy into it only after the Class XI printer\'s '
                         'corrections are final, on Anurag\'s word, with --x1-2-corrections-final.')
    assert (site / 'mkdocs.yml').exists(), site
    pages = chosen()
    copied = set(pages)
    out = site / 'book' / OUT_REL
    for d in out.glob('ch[0-9][0-9]'):
        shutil.rmtree(d)                                  # a rerun starts clean
    shutil.rmtree(site / 'book' / 'assets' / 'class-xi', ignore_errors=True)
    assets, all_text = set(), ''
    for p in pages:
        src = p + '.md'
        text = (XI_BOOK / src).read_text(encoding='utf-8')
        text = mark(rewrite(text, src, dest_of(p), copied, assets), src)
        dst = site / 'book' / dest_of(p)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text, encoding='utf-8')
        all_text += text
    for full, new in sorted(assets):
        (site / 'book' / new).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(XI_BOOK / full, site / 'book' / new)
    for n in sorted({chapter_of(p) for p in pages}):
        (out / f'ch{n:02d}' / '.pages').write_text(f'title: "Class XI, Chapter {n}: {CH_NAMES[n]}"\n', encoding='utf-8')
    names = scripts(site, all_text)
    print(f'{len(pages)} Class XI pages copied, {len(assets)} files (pictures and PDFs), {len(names)} scripts: '
          + ', '.join(names))


if __name__ == '__main__':
    main()
