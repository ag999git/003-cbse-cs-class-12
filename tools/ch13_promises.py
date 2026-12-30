"""Does every "Online for 13.x" promise of the printed chapter stand on its page, with its printed number? (30 Dec 2026)
Run from the repository root:  py -3.12 -X utf8 tools/ch13_promises.py"""
import re

from ch13_common import D, MD, PY

W = dict(six=6, eight=8, ten=10, twelve=12, fifteen=15, four=4)
PAGES = {'13.1': 'more-13-1-python-as-client.md', '13.2': 'more-13-2-connecting.md', '13.3': 'more-13-3-fetching.md', '13.4': 'more-13-4-commit.md',
         '13.5': 'more-13-5-values-from-the-user.md', '13.6': 'more-13-6-small-application.md'}
n, bad, later = 0, [], []
for sec, page in PAGES.items():
    promise = re.search(rf'^\*\*Online for {sec}\.\*\* (.*)$', MD, re.M)[1]
    t = (D / page).read_text(encoding='utf-8')
    for name, what in re.findall(r'\*([A-Z][^*]+):\* (.*?)(?=\. \*|\. Scan|\.$)', promise):
        n += 1
        head = re.search(rf'^## {re.escape(name)}\b.*$', t, re.M)
        if not head:
            (later if name.startswith('Programs for') else bad).append((sec, name))
            continue
        part = t[head.start():]
        part = part[:re.search(r'\n## |\Z', part[3:]).start() + 3]
        for w in re.findall(r'\b(' + '|'.join(W) + r')\b', what):
            if name in ('Practice', 'Explained'):
                got = [int(x) for x in re.findall(r'^\*\*(\d+)\.', part, re.M)]
                if got != list(range(1, W[w] + 1)):
                    bad.append((sec, name, w, got))
    print(sec, 'promised:', re.findall(r'\*([A-Z][^*]+):\*', promise))
s = (PY / 'store_admin.py').read_text(encoding='utf-8')
if 'def add_product' not in s or 'def search_name' not in s:
    bad.append('the two more tasks')
print(n, 'promises;', 'not kept:', bad, '; made in the next step:', later)
raise SystemExit(bool(bad))
