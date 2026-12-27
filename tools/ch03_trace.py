"""Chapter 3 online (book v11, 27 Dec 2026; plan ch03-plan-v11-1.md, V11-1 and D-3): "Trace it yourself".
  section_34()  the section "Explained: Trace it yourself" of the 3.4 page: the book's method and its ten trace tables,
                read from the printed chapter (the tables were made there by running the code);
  practice()    questions/11-trace-it-yourself.md: ten new output programs (none printed in the book), each with a
                partly filled trace table to finish and the full table folded below it.
Every table is made by the chapter's own tracer, 01-chapters/ch03-functions/tools/trace_table_v1.py, which runs the
code with Python's line tracing. Run from the repository root:  py -3.12 tools/ch03_trace.py"""
import re
import sys

from ch03_common import CH, MD, block, lined, ok, out_box, run, write

sys.path.insert(0, str(CH / 'tools'))
from trace_table_v1 import table as trace_table  # noqa: E402


def _md_table(md):
    """The tracer's table without its 'Table:' caption line (that form is the Word builder's)."""
    lines = md.split('\n')
    ok(lines[0].startswith('Table: ') and lines[1] == '')
    return lines[0][len('Table: '):], '\n'.join(lines[2:])


def _fold(text):
    return ''.join('    ' + ln + '\n' if ln else '\n' for ln in text.rstrip('\n').split('\n')) + '\n'


def section_34():
    box = re.search(r'^> \*\*Trace it yourself: a method for every output question\*\*\n((?:>.*\n)+)', MD, re.M)
    ok(box, 'the method box of the book')
    method = '\n'.join(l[2:] if l.startswith('> ') else '' for l in box.group(1).rstrip('\n').split('\n'))
    method = method.replace('as the tables below', 'as the book\'s tables below')
    md = ('## Explained: Trace it yourself\n\n'
          'The book traces ten of its output questions in tables, below their answers. Here are the method and the '
          'ten tables together, each with its program. Every table was made by running the program with Python\'s '
          'line tracing, so it can never disagree with the code.\n\n' + method.strip() + '\n\n')
    found = re.findall(r'^Table: (Q\d+) traced([^\n]*)\n\n((?:\|.*\n)+)', MD, re.M)
    ok(len(found) == 10, len(found))
    for q, cap, tab in sorted(found, key=lambda t: int(t[0][1:])):
        md += f'### {q} of the book\n\n' + lined(block(q)) + '\n' + f'*{q} traced{cap}*\n\n' + tab + '\n'
        # the line below the table, when the book has one (Q9)
        after = MD.split(tab, 1)[1].lstrip('\n').split('\n\n', 1)[0]
        if after.startswith('The second call'):
            md += after + '\n\n'
    md += ('Ten more programs to trace yourself, each with its table to finish: '
           '[Trace it yourself](questions/11-trace-it-yourself.md).\n\n')
    return md


# ten new programs, none printed in the book: (title, code, columns, tag, keep = rows given filled)
G = 'global'
PRACTICE = [
    ('A default and a given value',
     'def price_after(mrp, off=10):\n    cut = mrp * off // 100\n    return mrp - cut\na = price_after(500)\n'
     'b = price_after(500, 20)\nprint(a, b)\n',
     [('`a`', [(G, 'a')]), ('`b`', [(G, 'b')]), ('`mrp` in `price_after()`', [('price_after', 'mrp')]),
      ('`off` in `price_after()`', [('price_after', 'off')]), ('`cut` in `price_after()`', [('price_after', 'cut')])],
     'E · 3.6', 3),
    ('`global` and a default',
     'visits = 0\ndef visit(n=1):\n    global visits\n    visits = visits + n\n    print(visits, end=" ")\nvisit()\n'
     'visit(3)\nprint(visits)\n',
     [('`visits`', [(G, 'visits')]), ('`n` in `visit()`', [('visit', 'n')])], 'M · 3.8', 3),
    ('The same name inside and outside',
     'size = "M"\ndef pick():\n    size = "L"\n    print(size, end="-")\npick()\nprint(size)\n',
     [('`size`', [(G, 'size')]), ('`size` in `pick()`', [('pick', 'size')])], 'E · 3.8', 2),
    ('A list changed in place',
     'def add_item(cart, item):\n    cart.append(item)\n    return len(cart)\nbag = ["Shirt"]\nn = add_item(bag, "Cap")\n'
     'print(bag, n)\n',
     [('`bag`, and `cart` in `add_item()`', [(G, 'bag'), ('add_item', 'cart')]),
      ('`item` in `add_item()`', [('add_item', 'item')]), ('`n`', [(G, 'n')])], 'M · 3.9', 2),
    ('A new list for the parameter',
     'def clear(L):\n    L = []\n    L.append("Belt")\n    return L\nold = ["Cap"]\nnew = clear(old)\nprint(old, new)\n',
     [('`old`', [(G, 'old')]), ('`L` in `clear()`, then `new`', [('clear', 'L'), (G, 'new')])], 'M · 3.9', 2),
    ('A dictionary changed in place',
     'def restock(stock, item, qty):\n    stock[item] = stock.get(item, 0) + qty\nshop = {"Cap": 2}\n'
     'restock(shop, "Cap", 3)\nrestock(shop, "Belt", 1)\nprint(shop)\n',
     [('`shop`, and `stock` in `restock()`', [(G, 'shop'), ('restock', 'stock')]),
      ('`item` in `restock()`', [('restock', 'item')]), ('`qty` in `restock()`', [('restock', 'qty')])], 'M · 3.9', 2),
    ('`return` inside a loop',
     'def first_big(sizes, limit):\n    for s in sizes:\n        if s > limit:\n            return s\n    return -1\n'
     'print(first_big([28, 32, 36], 30), first_big([28], 30))\n',
     [('`s` in `first_big()`', [('first_big', 's')]), ('`limit` in `first_big()`', [('first_big', 'limit')])],
     'M · 3.7', 3),
    ('A call inside a call',
     'def gst(amount):\n    return amount * 5 // 100\ndef bill(amount):\n    return amount + gst(amount)\n'
     'total = bill(400)\nprint(total)\n',
     [('`amount` in `bill()`', [('bill', 'amount')]), ('`amount` in `gst()`', [('gst', 'amount')]),
      ('`total`', [(G, 'total')])], 'M · 3.4', 2),
    ('A string built in a loop',
     'def mask(code):\n    out = ""\n    for ch in code:\n        if ch.isdigit():\n            out = out + "*"\n'
     '        else:\n            out = out + ch\n    return out\nprint(mask("TS42"))\n',
     [('`ch` in `mask()`', [('mask', 'ch')]), ('`out` in `mask()`', [('mask', 'out')])], 'M · 3.7', 3),
    ('Two values returned',
     'def split_bill(amount, people):\n    share = amount // people\n    left = amount % people\n'
     '    return share, left\ns, r = split_bill(1000, 3)\nprint(s, r)\n',
     [('`share` in `split_bill()`', [('split_bill', 'share')]), ('`left` in `split_bill()`', [('split_bill', 'left')]),
      ('`s`', [(G, 's')]), ('`r`', [(G, 'r')])], 'E · 3.7', 2),
]


def _partial(tab, keep):
    """The first `keep` rows filled; in the others only the line number is given."""
    lines = tab.rstrip('\n').split('\n')
    out = lines[:2]
    for k, row in enumerate(lines[2:]):
        if k < keep:
            out.append(row)
        else:
            cells = row.strip('|').split('|')
            out.append('| ' + cells[0].strip() + ' |' + ' |' * (len(cells) - 1))
    return '\n'.join(out) + '\n'


def practice():
    printed = set(re.findall(r'```python \{[^}]*\}\n(.*?)```', MD, re.S))
    md = ('# Chapter 3: Functions: trace it yourself\n\n*Chapter 3 · Questions (online). Ten output programs to trace, '
          'none printed in the book. The book\'s method and its own ten tables are on the page '
          '[Online for 3.4](../more-3-4-flow-of-execution.md#explained-trace-it-yourself).*\n\n'
          'For each program, the line numbers of the table are given, in the order Python runs them, and the first rows '
          'are filled in. Fill in the rest: the value of each name after the line runs, what is printed, and what '
          'happens at a call or a return. Then open the full table and check yours. A cell is empty when the name does '
          'not exist at that moment: before it is first given a value, or after its function has returned.\n\n')
    for k, (title, src, cols, tag, keep) in enumerate(PRACTICE, 1):
        ok(src not in printed, title)
        tmd, rows, output = trace_table(src, cols, f'T{k} traced')
        ok(output == run(src), title)
        _, tab = _md_table(tmd)
        ok(keep < len(rows), (title, len(rows)))
        md += (f'**T{k}. {title}.** Trace the program in a table, and write its output. *({tag})*\n\n' + lined(src)
               + '\n' + _partial(tab, keep) + '\n')
        md += '??? success "The full table, and the output"\n\n' + _fold(tab.rstrip('\n') + '\n\n' + out_box(output))
    write('questions/11-trace-it-yourself.md', md)
    return len(PRACTICE)


if __name__ == '__main__':
    print(section_34()[:200])
    print(practice(), 'programs to trace')
