"""Chapter 8 Computer networks 1, online pages: what every generator shares (31 Dec 2026; online plan
01-chapters/ch08-networks-1/ch08-online-plan-v1.md, O8-1 to O8-10 approved).
Pages go to book/unit-2/010-ch08-networks-1/. Imported, never run."""
import re
import sys

from ch10_common import PROJECT, ROOT, checks, fold, ok, table  # noqa: F401  (also puts 50-tools on the path)

from PIL import Image  # noqa: E402
from watermark_v1 import TEXT, verify  # noqa: E402

CH = PROJECT / '01-chapters' / 'ch08-networks-1'
D = ROOT / 'book' / 'unit-2' / '010-ch08-networks-1'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch08'
CLEAN = ROOT / 'clean-images' / 'ch08'
for p in (D, IMG, CLEAN):
    p.mkdir(parents=True, exist_ok=True)
MD = max(CH.glob('ch08-networks-1-v*.md'), key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1))).read_text(encoding='utf-8')
BEYOND = '<div class="syl-box syl-box--further" markdown="1">\n<p class="syl-box__label">Not needed for the exam</p>\n\n{}\n\n'
SCRIPT = '\n<script src="../../../assets/javascripts/ch08-net.js"></script>\n'


def head(title, sec, intro):
    return f'# {title}\n\n*Chapter 8 · section {sec}. {intro}*\n\n'


def write(name, text):
    (D / name).write_text(text.rstrip('\n') + '\n', encoding='utf-8', newline='\n')
    print('wrote', name)


def fig(name, alt, caption, width=680):
    """A picture of the website, or a figure of the printed chapter (600 dpi, marked), copied from the chapter's folder."""
    if (CH / 'images' / name).exists():
        ok(verify(CH / 'images' / name)[0], name)
        (IMG / name).write_bytes((CH / 'images' / name).read_bytes())
    ok(Image.open(IMG / name).info.get('Copyright') == TEXT, name)   # the website's own were verified when drawn
    return f'![{alt}](../../assets/images/ch08/{name}){{ width="{width}" }}\n\n*{caption}*\n\n'


def item(i, question, answer):
    return f'**{i}.** {question}\n\n' + fold(answer)


def pick(i, question, options, right, why):
    """A question to answer with a button; without JavaScript the answer opens as usual."""
    ok(right in options, (right, options))
    return (f'**{i}.** {question}\n\n<p class="c08pick" data-options="{"|".join(options)}" data-answer="{right}"></p>\n\n'
            + fold(f'**{right}.** {why}'))


def make(pages):
    want = sys.argv[1:]
    for sec, f in pages.items():
        if not want or sec in want:
            f()
    print(checks[0], 'checks passed')
