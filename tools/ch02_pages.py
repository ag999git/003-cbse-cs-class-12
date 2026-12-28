"""Chapter 2 Python revision 2, the six section pages (28 Dec 2026; online plan v1, O2-1 to O2-10 approved).
Each page keeps the items its printed "Online for 2.x" paragraph promises, by their printed names, and has its
practice set (O2-2: 20, 30, 30, 20, 30 and 15 items). Every output is made by Python and every number asserted:
the slices by slice.indices(); the methods, lists, tuples and dictionaries by a fresh Python; the possible outputs by
recording every random call and running each program 20 000 times with different seeds.
Run:  py -3.12 -X utf8 tools/ch02_pages.py   (from the repository folder)."""
import contextlib
import io
import random
import sys

import ch02_common as K
import ch02_figures as F
from ch02_common import checks, run
from ch02_pagekit import (block, book_fig, c, class_xi, code, explained, fig, fold, from_xi, head, ok, out_box,
                          practice, screen_of, see, shown, table, write)
from ch02_pagekit import C12, C13, C14, C15, C16

sys.path.insert(0, str(K.CH / 'tools'))
from trace_table_v1 import trace as trace_rows  # noqa: E402  (the chapter's tracer)


def show(v):
    """A value as the book writes it: strings in double quotes."""
    return '"' + v + '"' if isinstance(v, str) and '"' not in v else repr(v)


def printed(v):
    """What print() shows for a value."""
    if v == '':
        return 'an empty line (the empty string, `""`)'
    return f'`{v}`'


def screen(src):
    """What the screen shows (the output, then the error's last line), for a short program."""
    body, msg = screen_of(src if src.endswith('\n') else src + '\n')
    return body, msg


def numbered(items):
    return ''.join(items)


# ================================================================== 2.1 positions and slices
SLICES = [  # (sequence, start, stop, step), the papers' shapes: a negative step, a negative start
    ("Festive Offer", -2, None, -2), ("Festive Offer", -1, 3, -3), ("Kurta Set 2026", -5, None, -1),
    ("Kurta Set 2026", -1, 5, -2), ("SALE-SUMMER", -3, None, -3), ("SALE-SUMMER", None, None, -2),
    ("Free Delivery", -4, 1, -4), ("Order#4471", -1, -6, -1), ("Denim Jacket", -6, None, -1),
    ("Gift Card 500", -1, 2, -3), ("Cotton Saree", 8, 2, -2), ("Track Pants", -2, -9, -2),
    ("Size Chart", None, None, -3), ("Size Chart", -3, 0, -1), ("Kurta", 1, 4, -1),
    ("Summer Camp", -7, -2, 1), ("Summer Camp", -7, -2, 2), (["Tee", "Cap", "Bag", "Belt", "Tie"], -1, None, -2),
    ((36, 38, 40, 42, 44, 46), -2, 0, -2), (["S", "M", "L", "XL"], -1, -5, -1),
]
SLICE_FIGS = {0, 1, 3, 4, 6, 9, 10, 12, 14, 17}


def slice_text(seq, start, stop, step):
    n = len(seq)
    kind = 'characters' if isinstance(seq, str) else 'items'
    taken = list(range(*slice(start, stop, step).indices(n)))
    lead = f'`{show(seq)}` has {n} {kind}' + (' (each space counts)' if isinstance(seq, str) and ' ' in seq else '')
    steps = [lead]
    if start is None:
        steps.append(f'with no start and a {"negative" if step < 0 else "positive"} step, it starts at position '
                     f'{n - 1 if step < 0 else 0}')
    elif start < 0:
        steps.append(f'the start {start} is position {n} − {-start} = {n + start}')
    if stop is not None and stop < 0:
        steps.append(f'the stop {stop} is position {n + stop}')
    if not taken:
        steps.append(f'the step {step} walks {"left" if step < 0 else "right"}, but the stop is on the other side '
                     'of the start, so nothing is taken, and there is no error')
    else:
        steps.append('it takes positions ' + ', '.join(map(str, taken)))
        nxt = taken[-1] + step
        if stop is None:
            steps.append('with no stop, it goes on to the ' + ('first position' if step < 0 else 'end'))
        else:
            real = slice(start, stop, step).indices(n)[1]
            steps.append(f'the next would be {nxt}, which is past the stop {real}, so the slice ends')
    s = '; '.join(steps)
    return s[0].upper() + s[1:] + '.'


def page_21():
    md = head('Online for 2.1: positions and slices', 'section 2.1', 'The book has one figure and the three steps for '
              'a negative step; this page has twenty slices of the papers\' kind, each worked out in the three steps, '
              'ten of them drawn')
    md += book_fig('c02-positions-slices-v1.png', 'Positions and slices', 'Figure 2.1 of the book, larger: one '
                   'numbering for every sequence.')
    md += see(C12 + 'see-it-slice-explorer', 'See it: Slice explorer', 'lets you choose a string, a start, a stop and '
              'a step, and shows which items Python takes, in order.')
    md += practice('Negative steps')
    md += ('Twenty slices of the shape the papers ask most: a negative step, often from a negative start. For each, '
           'use the three steps of the book: **(1)** turn a negative start into `len + start`; **(2)** take the item '
           'there, then move by the step, taking each item on the way; **(3)** stop **before** the stop. Write your '
           'answer, then open it.\n\n')
    for k, (seq, a, b, st) in enumerate(SLICES):
        got = seq[a:b:st]
        sa, sb = '' if a is None else a, '' if b is None else b
        expr = f'{show(seq)}[{sa}:{sb}:{st}]' if st != 1 else f'{show(seq)}[{sa}:{sb}]'
        ok(eval(expr) == got, expr)
        ans = printed(got) + '. ' + slice_text(seq, a, b, st) + '\n'
        if k in SLICE_FIGS:
            name, taken = F.slice_fig(f'{k + 1:02d}', seq, a, b, st)
            ans += '\n' + fig(name, f'The slice {expr}', f'The items taken by `{expr}`, in the order taken.')
        md += f'**{k + 1}.** What is `print({expr})`?\n\n' + fold(ans)
    ok(len(SLICES) == 20)
    md += ('## From the Class XI book\n\nThe Class XI book\'s own Exam Bytes and mistake boxes on positions and slices, '
           'in its words: [Exam Bytes](from-class-xi/exam-bytes.md#s2-1) and '
           '[common mistakes](from-class-xi/common-mistakes.md#s2-1).\n\n')
    md += class_xi(12, [C12 + 'more-12-2-indexing', C12 + 'more-12-6-slicing'],
                   'Lists and tuples have the same positions and slices: Chapter 13, section 13.2, and Chapter 14, '
                   'section 14.3.')
    md += from_xi('2.1', [(C13 + 'more-13-2-positions-and-slices', 'the same rules on a list'),
                          (C14 + 'more-14-3-positions-and-operations', 'and on a tuple')])
    write('more-2-1-positions-and-slices.md', md)


# ================================================================== 2.2 strings
METHODS = [  # (expression, the trap)
    ('"Sale Today".lower().count("a")', '`lower()` makes a new string first, and `count()` works on it'),
    ('"kurta set".capitalize()', 'only the first character becomes a capital'),
    ('"KURTA sET".capitalize()', 'every other letter becomes **small**, even the capitals'),
    ('"kurta set".title()', 'the first letter of **every** word'),
    ('"free-delivery".title()', 'a letter after any character that is not a letter starts a new word'),
    ('"denim".find("n")', 'the first position: counting starts at 0'),
    ('"denim jeans".find("n", 3)', 'the search starts at position 3, so the `n` at 2 is passed by'),
    ('"denim".find("N")', 'the search is case-sensitive: no capital `N`, so −1'),
    ('"denim".index("x")', '`index()` stops the program when the part is not there; `find()` would give −1'),
    ('"banana".count("ana")', 'counted without overlaps: after one `ana`, the search goes on after it'),
    ('"S,M,L".split(",")', 'the commas are left out'),
    ('"S,,M".split(",")', 'two commas side by side leave an empty string between them'),
    ('",S,M,".split(",")', 'a cut at an end leaves an empty string at that end'),
    ('"  Track   Pants ".split()', 'with no argument: any run of spaces is one cut, and there is never an empty '
                                    'string'),
    ('"Mississippi".split("ss")', 'the separator can be longer than one character'),
    ('"a  b".split(" ")', 'with `" "` given, **every** single space is a cut, so two spaces leave `\'\'`'),
    ('"Gift Card 500".partition(" ")', 'at the **first** space only; always three items'),
    ('"Gift Card".partition("x")', 'not found: the whole string, then two empty strings'),
    ('"Order#4471".partition("#")[2]', 'item 2 of the tuple is the part after the separator'),
    ('"xxSalexx".strip("x")', 'from both ends, as many as there are'),
    ('"abcSALEcba".strip("abc")', 'any of the characters given, in any order, not the word `abc`'),
    ('"Sale!!".rstrip("!")', '`rstrip()`: the right end only'),
    ('"  Cap ".lstrip()', '`lstrip()`: the left end only; the space at the right stays'),
    ('"PAPAYA".replace("A", "")', 'replacing with the empty string takes the part away'),
    ('"aaaa".replace("aa", "b")', 'from the left, without overlaps'),
    ('"-".join("SML")', 'a string is a sequence of characters, so `join()` puts `-` between them'),
    ('" ".join(["Red", "Cap"])', 'the string the method is called on goes **between** the items'),
    ('"Size 9".isalnum()', 'the space is neither a letter nor a digit'),
    ('"12.5".isdigit()', 'the point is not a digit'),
    ('"Sale2026".startswith("sale")', 'case-sensitive: `S` is not `s`'),
]


def build_rows(src):
    """(character, what is added, the string after) for each turn of a loop that builds `new` from `ch`."""
    rows, _ = trace_rows(src, [('ch', [('global', 'ch')]), ('new', [('global', 'new')])])
    out, prev = [], None
    for line, st, changed, pr, note in rows:
        ch, new = st
        if new and ch and prev and new != prev:      # a turn of the loop that added to `new`
            a, b = eval(prev), eval(new)
            out.append((eval(ch), b[len(a):], b))
        prev = new
    return out


BUILDS = [
    ('Build a new string', None),
    ('Every second letter in capitals', 'word = "denim"\nnew = ""\nfor ch in word:\n    if len(new) % 2 == 0:\n'
                                        '        new = new + ch.upper()\n    else:\n        new = new + ch\nprint(new)\n'),
    ('Vowels out', 'word = "Kurta Set"\nnew = ""\nfor ch in word:\n    if ch.lower() in "aeiou":\n        new = new + "*"\n'
                   '    elif ch != " ":\n        new = new + ch\nprint(new)\n'),
]


def page_22():
    md = head('Online for 2.2: strings', 'section 2.2', 'The book has the table of methods and four with a trap; this '
              'page draws where `split()` and `partition()` cut, follows a string built letter by letter, and has thirty '
              'one-mark outputs, each with its trap')
    md += see(C12 + 'see-it-method-lab', 'See it: Method lab', 'lets you try any method on any string and see what it '
              'gives back.')
    md += explained('where `split()` and `partition()` cut')
    for k, (s, sep, how) in enumerate([('S,,M,L', ',', 'split'), ('summer camp', 'm', 'split'),
                                       ('Red-Cap-M', '-', 'partition'), ('Cotton Saree', 'by', 'partition')]):
        name, got = F.split_fig(f'{k + 1}', s, sep, how)
        ok(got == (s.split(sep) if how == 'split' else s.partition(sep)))
        md += fig(name, f'{s}.{how}({sep})', f'`{show(s)}.{how}({show(sep)})` gives `{show(got)}`.')
    md += explained('a string built letter by letter')
    md += ('A string cannot change, so a program that "changes" one builds a **new** string, one piece a turn. The '
           'tables below were made by tracing each program while it ran: each row is one turn that added something.\n\n')
    for k, (title, src) in enumerate(BUILDS):
        src = src or block('Build a new string')
        rows = build_rows(src)
        out = run(src).strip()
        ok(rows and rows[-1][2] == out, (title, rows[-1:], out))
        prog, _ = shown(src, error='')
        name = F.build_fig(f'{k + 1}', rows, title)
        md += f'### {title}\n\n' + prog + fig(name, title, f'{title}: the string after each turn that added to it.')
    md += practice('Methods with a trap')
    md += ('Thirty one-mark outputs of the papers\' kind. Each hides one rule that a wrong option breaks. Write what '
           '`print()` shows, then open the answer: it gives the output and the rule.\n\n')
    for k, (e, trap) in enumerate(METHODS, 1):
        body, msg = screen(f'print({e})')
        ans = (f'It stops with an error: `{msg}`. ' if msg else f'`{body}`. ') + trap[0].upper() + trap[1:] + '.\n'
        md += f'**{k}.** What is `print({e})`?\n\n' + fold(ans)
    ok(len(METHODS) == 30)
    md += ('## From the Class XI book\n\nThe Class XI book\'s own Exam Bytes and mistake boxes on strings, in its words: '
           '[Exam Bytes](from-class-xi/exam-bytes.md#s2-2) and [common mistakes](from-class-xi/common-mistakes.md#s2-2).'
           '\n\n')
    md += class_xi(12, [C12 + 'more-12-8-methods', C12 + 'more-12-9-programs'],
                   'Every method, including those the papers do not ask, and seven complete programs with strings.')
    md += from_xi('2.2', [(C12 + 'more-12-7-traversing', 'loops over a string, by item and by position'),
                          (C12 + 'sometimes-asked-more-methods', 'the methods that are asked only sometimes')])
    write('more-2-2-strings.md', md)


# ================================================================== 2.3 lists
LISTS = [  # (program, the rule)
    ('L = [1, 2]\nL.append([3, 4])\nprint(len(L))', '`append()` adds one item, here a list'),
    ('L = [1, 2]\nL.extend("34")\nprint(L)', '`extend()` adds each item of what it is given: a string gives its '
                                              'characters'),
    ('L = [1, 2]\nL.append("34")\nprint(L)', '`append()` adds the string as one item'),
    ('L = [10, 20, 30]\nL.insert(1, 15)\nprint(L)', 'the new item goes **at** position 1; the rest move right'),
    ('L = [10, 20, 30]\nL.insert(10, 40)\nprint(L)', 'a position past the end puts the item at the end, without an '
                                                     'error'),
    ('L = [10, 20, 30]\nL.insert(-1, 25)\nprint(L)', 'position −1 is the last item, and the new one goes before it'),
    ('L = [5, 3, 5, 1]\nL.remove(5)\nprint(L)', '`remove()` takes away the **first** item equal to 5 only'),
    ('L = [5, 3, 1]\nprint(L.remove(3))', '`remove()` gives back `None`'),
    ('L = [5, 3, 1]\nprint(L.pop(), L)', '`pop()` gives back the item it takes, the last one'),
    ('L = [5, 3, 1]\nprint(L.pop(0), L)', '`pop(0)` takes the first item'),
    ('L = [5, 3, 1]\nx = L.pop(1)\nprint(x + L[1])', 'after the pop, the list is `[5, 1]`, so `L[1]` is 1'),
    ('L = [4, 1, 3]\nprint(L.sort())', '`sort()` gives back `None`'),
    ('L = [4, 1, 3]\nL.sort(reverse=True)\nprint(L)', '`reverse=True` puts the largest first'),
    ('L = ["Tee", "cap", "Bag"]\nL.sort()\nprint(L)', 'strings sort by their characters\' codes: every capital comes '
                                                      'before every small letter'),
    ('L = [4, 1, 3]\nM = sorted(L)\nprint(L, M)', '`sorted()` makes a new list and leaves `L` as it was'),
    ('L = [1, 2, 3]\nL.reverse()\nprint(L)', '`reverse()` turns the list itself round'),
    ('L = [1, 2, 3]\nprint(L[::-1], L)', 'a slice is a new list; `L` does not change'),
    ('L = [3, 1, 3, 3]\nprint(L.count(3), L.index(3))', '`index()` gives the **first** position'),
    ('L = [1, 2]\nM = L\nM.append(3)\nprint(L)', '`M = L` gives the list a second name; there is one list'),
    ('L = [1, 2]\nM = L.copy()\nM.append(3)\nprint(L, M)', '`copy()` makes a second list'),
    ('L = [1, 2]\nM = L[:]\nprint(M is L, M == L)', 'a full slice is a copy: equal values, two lists'),
    ('L = [[1, 2], [3, 4]]\nprint(L[1][0] + L[0][1])', '`L[1][0]` is 3 and `L[0][1]` is 2'),
    ('L = [[1, 2], [3, 4]]\nprint(len(L), len(L[0] + L[1]))', 'two inner lists; joined, four numbers'),
    ('L = [1, 2, 3, 4, 5]\ndel L[1:3]\nprint(L)', '`del` with a slice takes away positions 1 and 2'),
    ('L = [1, 2, 3]\nL[1:2] = [7, 8]\nprint(L)', 'a slice can be replaced by more items than it had'),
    ('L = [1, 2, 3]\nL.clear()\nprint(L, len(L))', '`clear()` empties the list; it still exists'),
    ('L = [2, 4]\nL += [6]\nL *= 2\nprint(L)', '`+=` and `*=` change the list in place'),
    ('L = [3, 8, 1]\nprint(max(L) - min(L), sum(L))', 'the functions take the whole list'),
    ('L = list("cap")\nL[0] = "C"\nprint("".join(L))', 'a list of characters can be changed, then joined back'),
    ('L = [1, 2]\nfor x in L:\n    x = x * 10\nprint(L)', '`x` names each item in turn; tying `x` to a new value does '
                                                         'not change the list'),
]


def page_23():
    md = head('Online for 2.3: lists', 'section 2.3', 'The book has three ways to add, four to take away and `sort()` '
              'beside `sorted()`; this page draws a list after every method, and has thirty outputs of the papers\' '
              'kind')
    md += see(C13 + 'see-it-list-lab', 'See it: List lab', 'lets you change a list step by step and see it after every '
              'method.')
    md += see(C13 + 'see-it-two-names-or-a-copy', 'See it: two names or a copy?', 'shows every name tied to a list '
              'while the list changes.')
    md += explained('a list after each method')
    start = ['Tee', 'Cap', 'Bag']
    for k, calls in enumerate([['cart.append("Tie")', 'cart.extend(["Pen", "Cap"])', 'cart.insert(1, "Belt")'],
                               ['cart.pop()', 'cart.remove("Cap")', 'cart.pop(0)', 'cart.sort()']]):
        cart = list(start) if k == 0 else ['Tee', 'Cap', 'Bag', 'Pen', 'Cap']
        first = list(cart)
        ops = []
        for call in calls:
            back = eval(call, {'cart': cart})
            ops.append((call, back, list(cart)))
        ok(ops[-1][2] == (['Tee', 'Belt', 'Cap', 'Bag', 'Tie', 'Pen', 'Cap'] if k == 0 else ['Bag', 'Pen']),
           ops[-1])
        F_name = F.list_fig(f'{k + 1}', first, ops)
        md += fig(F_name, 'A list after each method', 'Each line works on the list as the line above left it. The '
                  'middle column is what the method gives back: only `pop()` gives an item; the others give `None`.')
    md += book_fig('c02-sort-sorted-v1.png', 'sort and sorted', 'Figure 2.2 of the book, larger.')
    md += practice('List methods')
    md += ('Thirty short programs. Write what each prints, then open the answer: the output, made by Python, and the '
           'rule it tests.\n\n')
    for k, (src, rule) in enumerate(LISTS, 1):
        body, msg = screen(src)
        ok(msg == '', (src, msg))
        md += f'**{k}.**\n\n' + code(src) + '\n' + fold(out_box(body) + '\n' + rule[0].upper() + rule[1:] + '.\n')
    ok(len(LISTS) == 30)
    md += class_xi(13, [C13 + 'more-13-4-names-and-copies', C13 + 'more-13-7-functions-and-methods'],
                   'Two names and the three ways to copy, and every function and method of a list.')
    md += from_xi('2.3', [(C13 + 'more-13-8-nested-lists', 'lists of lists, row by row')])
    write('more-2-3-lists.md', md)


# ================================================================== 2.4 tuples
TUPLES = [  # (program, the rule)
    ('t = (5)\nprint(type(t))', 'brackets alone only group: `(5)` is the number 5'),
    ('t = 5,\nprint(type(t), len(t))', 'the comma makes the tuple'),
    ('t = (1, 2) + (3,)\nprint(t)', 'a tuple joins a tuple'),
    ('t = (1, 2) * 2\nprint(t)', '`*` repeats the items'),
    ('t = tuple("SML")\nprint(t, t.index("M"))', '`tuple()` of a string gives its characters'),
    ('t = (3, 1, 2)\nprint(sorted(t))', '`sorted()` always gives back a **list**'),
    ('t = (3, 1, 2)\nprint(tuple(sorted(t)))', '`tuple()` turns the sorted list back into a tuple'),
    ('t = (1, [2, 3])\nt[1].append(4)\nprint(t)', 'the tuple cannot change, but a list inside it can'),
    ('a, b, c = "SML"\nprint(b)', 'any sequence can be unpacked, a string too'),
    ('a, b = 1, 2\na, b = b, a + b\nprint(a, b)', 'the right side is worked out first, from the old values'),
    ('t = (10, 20, 30, 40)\nprint(t[1:3], t[-1])', 'a slice of a tuple is a tuple'),
    ('t = (1, 2, 2, 3, 2)\nprint(t.count(2), t.index(2))', 'a tuple has these two methods only'),
    ('t = (4, 5)\nu = t\nt += (6,)\nprint(u, t)', '`+=` makes a new tuple and moves only `t` to it'),
    ('order = ("Cap", 299)\nitem, price = order\nprint(price * 2)', 'unpacking: one name for each item'),
]
TRUE_FALSE = [  # (statement, the program that decides it, the line that is true or false, why)
    ('`t = (1, 2)` then `t[0] = 5` is a `TypeError`.', 't = (1, 2)\nt[0] = 5', True,
     'an item of a tuple cannot be assigned'),
    ('`(1)` is a tuple of one item.', 'print(type((1)))', False, '`(1)` is the `int` 1; `(1,)` is a tuple'),
    ('A tuple can hold a list.', 't = (1, [2])\nprint(t)', True, 'the items of a tuple can be of any type'),
    ('`tuple([1, 2])` gives `(1, 2)`.', 'print(tuple([1, 2]))', True, '`tuple()` makes a tuple of the list\'s items'),
    ('`(1, 2) + [3]` gives `(1, 2, 3)`.', 'print((1, 2) + [3])', False, '`+` joins a tuple only with a tuple: a '
                                                                       '`TypeError`'),
    ('`a, b = 1, 2, 3` is a `ValueError`.', 'a, b = 1, 2, 3', True, 'three values cannot be unpacked into two names'),
]


def page_24():
    md = head('Online for 2.4: tuples', 'section 2.4', 'The book has the comma, `+=` on a tuple and the swap; this page '
              'draws `+=` on a list beside `+=` on a tuple, and has twenty outputs and true-or-false lines')
    md += see(C14 + 'see-it-pack-and-unpack', 'See it: pack and unpack', 'shows values packed into one tuple and '
              'unpacked into names, one step at a time.')
    md += see(C14 + 'see-it-changed-or-new', 'See it: changed or new?', 'shows, for each operation, whether the object '
              'is changed or a new one is made.')
    md += explained('`+=` on a list and on a tuple')
    md += fig(F.tuple_fig('1'), 'plus-equals on a list and on a tuple', 'On a list, `+=` changes the one list, and '
              'both names see it. On a tuple, it makes a new tuple, and only `t` moves to it.')
    md += book_fig('c02-pack-unpack-v1.png', 'Packing and unpacking', 'Figure 2.3 of the book, larger.')
    md += practice('Tuples')
    md += 'Fourteen outputs, then six true-or-false lines. Decide, then open the answer.\n\n'
    for k, (src, rule) in enumerate(TUPLES, 1):
        body, msg = screen(src)
        ok(msg == '', (src, msg))
        md += f'**{k}.**\n\n' + code(src) + '\n' + fold(out_box(body) + '\n' + rule[0].upper() + rule[1:] + '.\n')
    for k, (line, src, truth, why) in enumerate(TRUE_FALSE, len(TUPLES) + 1):
        body, msg = screen(src)
        if 'TypeError' in line or 'ValueError' in line:
            ok(truth == (msg.split(':')[0] in line), (line, msg))
        elif 'gives' in line:
            ok(truth == (msg == '' and body == line.split('gives `')[1].split('`')[0]), (line, body, msg))
        elif '`(1)`' in line:
            ok(truth == ("tuple" in body), body)
        else:
            ok(truth == (msg == '' and body == '(1, [2])'), body)
        md += (f'**{k}.** True or false: "{line}"\n\n'
               + fold(f'**{"True" if truth else "False"}.** {why[0].upper() + why[1:]}.\n'))
    ok(len(TUPLES) + len(TRUE_FALSE) == 20)
    md += from_xi('2.4', [(C14 + 'more-14-6-tuple-assignment', 'packing, unpacking and the swap in full'),
                          (C14 + 'more-14-10-list-or-tuple', 'when to choose a list, and when a tuple')])
    write('more-2-4-tuples.md', md)


# ================================================================== 2.5 dictionaries
D0 = 'd = {"Shirt": 499, "Cap": 299, "Belt": 349}\nd2 = {"Cap": 249, "Tie": 199}\n'
STATEMENTS = [  # (task, statement, a test that must be True after it, or the output it must print)
    ('Display the value of the key `"Cap"`.', 'print(d["Cap"])', ('out', '299')),
    ('Add the pair `"Tie": 199`.', 'd["Tie"] = 199', ('test', 'd["Tie"] == 199 and len(d) == 4')),
    ('Change the value of `"Cap"` to 249.', 'd["Cap"] = 249', ('test', 'd["Cap"] == 249 and len(d) == 3')),
    ('Remove the pair whose key is `"Belt"`.', 'd.pop("Belt")', ('test', '"Belt" not in d and len(d) == 2')),
    ('Display the number of pairs.', 'print(len(d))', ('out', '3')),
    ('Write an expression that is `True` if the key `"Bag"` is in `d`.', 'print("Bag" in d)', ('out', 'False')),
    ('Write an expression that is `True` if any key has the value 299.', 'print(299 in d.values())', ('out', 'True')),
    ('Display the value of `"Bag"`, or 0 if there is no such key, without an error.', 'print(d.get("Bag", 0))',
     ('out', '0')),
    ('Add the pair `"Bag": 599` only if the key `"Bag"` is not there, in one statement.', 'd.setdefault("Bag", 599)',
     ('test', 'd["Bag"] == 599')),
    ('Copy the pairs of `d2` into `d`, so that the values of common keys are updated.', 'd.update(d2)',
     ('test', 'd["Cap"] == 249 and d["Tie"] == 199 and d["Shirt"] == 499')),
    ('Delete every pair of `d`.', 'd.clear()', ('test', 'd == {}')),
    ('Display the keys in alphabetical order, as a list.', 'print(sorted(d))', ('out', "['Belt', 'Cap', 'Shirt']")),
    ('Make a new dictionary `stock` with the keys `"S"`, `"M"` and `"L"`, each with the value 0.',
     'stock = dict.fromkeys(["S", "M", "L"], 0)', ('test', 'stock == {"S": 0, "M": 0, "L": 0}')),
    ('Make `backup`, a copy of `d` that does not change when `d` changes.', 'backup = d.copy()',
     ('test', 'backup == d and backup is not d')),
    ('Display the largest price.', 'print(max(d.values()))', ('out', '499')),
]
DICT_OUT = [  # (program, the rule)
    ('d = {"a": 1}\nd["a"] = 2\nd["b"] = 3\nprint(d)', 'an existing key gets a new value; a new key adds a pair'),
    ('d = {1: "x"}\nprint(d.get(2), d.get(2, "-"))', '`get()` of a missing key: `None`, or the second argument'),
    ('d = {"S": 2, "M": 5}\nprint(max(d), max(d.values()))', '`max()` of a dictionary works on the keys'),
    ('d = {"S": 2, "M": 5}\nprint(list(d.items()))', 'the pairs, as tuples, in the order they were added'),
    ('d = {}\nfor ch in "MISS":\n    d[ch] = d.get(ch, 0) + 1\nprint(d)', 'counting with `get()`: the first time, '
                                                                        '`get()` gives 0'),
    ('d = {"S": 2, "M": 5}\nfor k in d:\n    print(k, end=" ")', 'a loop over a dictionary gives its keys'),
    ('d = {"S": 2}\nprint(d["s"])', 'keys must match exactly: `"s"` is not `"S"`'),
    ('d = {"S": 2}\nprint(d.setdefault("S", 9), d.setdefault("L", 9), d)', '`setdefault()` changes nothing for an '
                                                                           'existing key'),
    ('d = {"S": 2, "M": 5}\nprint(d.pop("S"), d)', '`pop()` gives back the value it takes away'),
    ('d = {"S": 2, "M": 5}\nd.update({"M": 1, "L": 4})\nprint(d)', '`update()` changes `M` and adds `L`'),
    ('d = dict.fromkeys("AB", 0)\nd["A"] += 1\nprint(d)', 'the keys of `fromkeys()` can come from a string'),
    ('d = {"S": 2}\nprint("S" in d, 2 in d)', '`in` looks at the keys only'),
    ('d = {1: "a", 2: "b"}\nfor k, v in d.items():\n    print(v * k, end="")', 'a string times a number repeats it'),
    ('emp = {"Ira": [52, 60], "Om": [48, 50]}\nfor n in emp:\n    print(n, sum(emp[n]))', 'each value is a list, so '
                                                                                         '`sum()` works on it'),
    ('d = {"S": 2, "M": 5, "L": 3}\nprint(sorted(d.values()))', '`sorted()` of the values gives a list of them'),
]


def page_25():
    md = head('Online for 2.5: dictionaries', 'section 2.5', 'The book has the methods and one counting program; this '
              'page fills a dictionary turn by turn, and has thirty statements and outputs of the papers\' kind')
    md += see(C15 + 'see-it-mapping-explorer', 'See it: the mapping explorer', 'shows each key mapped to its value, '
              'and what each method does to the dictionary.')
    md += see(C15 + 'see-it-count-as-you-go', 'See it: count as you go', 'fills a dictionary of counts one item at a '
              'time.')
    md += book_fig('c02-dict-gives-back-v1.png', 'What each method gives back', 'Figure 2.4 of the book, larger.')
    md += explained('a dictionary filled in a loop')
    for k, items in enumerate([block('Count the sizes').split('sold = ')[1].split('\n')[0], '"MISSISSIPPI"']):
        seq = eval(items)
        name, count = F.count_fig(f'{k + 1}', seq)
        want = {}
        for s in seq:
            want[s] = want.get(s, 0) + 1
        ok(count == want)
        md += fig(name, 'A dictionary of counts', f'Counting `{items}`: the dictionary after each turn.')
    md += practice('Dictionaries')
    md += ('Fifteen "write a statement" tasks, each on the dictionaries below, then fifteen outputs. Each statement in '
           'an answer was run on these dictionaries, and its result checked.\n\n' + code(D0) + '\n')
    for k, (task, stmt, (kind, want)) in enumerate(STATEMENTS, 1):
        g = {}
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            exec(D0 + stmt, g)
        if kind == 'out':
            ok(out.getvalue().strip() == want, (stmt, out.getvalue()))
        else:
            ok(eval(want, g) is True, (stmt, want))
        extra = f' It prints `{want}`.' if kind == 'out' else ''
        md += f'**{k}.** {task}\n\n' + fold(f'`{stmt}`.{extra} (Run on a fresh copy of the dictionaries above.)\n')
    for k, (src, rule) in enumerate(DICT_OUT, len(STATEMENTS) + 1):
        body, msg = screen(src)
        ans = out_box(body) + '\n' if body else ''
        md += f'**{k}.** What is printed?\n\n' + code(src) + '\n' + fold(ans + rule[0].upper() + rule[1:] + '.\n')
    ok(len(STATEMENTS) + len(DICT_OUT) == 30)
    md += ('## Bridge to Class XII\n\nThe Class XI book ends its dictionaries with the Class XII question that joins a '
           'dictionary to a stack: **[Bridge to Class XII: a stack from a dictionary]'
           f'(https://ag999git.github.io/002-cbse-cs-class-11/unit-2/{C15}bridge-to-class-xii/)**. '
           'Chapter 7 of this book asks it with functions.\n\n')
    md += from_xi('2.5', [(C15 + 'more-15-4-changing', 'adding, changing and taking away pairs'),
                          (C15 + 'more-15-6-functions', 'every function on a dictionary')])
    write('more-2-5-dictionaries.md', md)


# ================================================================== 2.6 modules: possible outputs
def record(src, seed):
    """Run a random program with one seed; give (its output, the random calls in order: (name, args))."""
    calls = []
    real = random.Random(seed)

    class R:
        def randint(self, a, b):
            calls.append(('randint', (a, b)))
            return real.randint(a, b)

        def randrange(self, *a):
            calls.append(('randrange', a))
            return real.randrange(*a)

        def random(self):
            calls.append(('random', ()))
            return real.random()
    body = src.replace('import random\n', '')
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(body, '<q>', 'exec'), {'random': R()})
    return out.getvalue().rstrip('\n'), calls


def values(name, args):
    return set(range(args[0], args[1] + 1)) if name == 'randint' else set(range(*args))


def analyse(src, runs=20000):
    """Every output the program can give, and for each call (by its order) the values it can give."""
    outs, per = set(), {}
    for s in range(runs):
        o, calls = record(src, s)
        outs.add(o)
        for k, (n, a) in enumerate(calls):
            per.setdefault(k, (n, set(), set()))
            per[k][1].add(a)
            per[k][2].update(values(n, a))
    return outs, per


def items_of(out, sep):
    if sep == '':
        return list(out)
    if sep is None:
        return [out]
    return [x for x in out.split(sep) if x != ''] if sep else [out]


def verdict(option, outs, sep):
    if option in outs:
        return True, 'it can appear'
    toks = items_of(option, sep)
    for k in range(1, len(toks) + 1):
        if not any(items_of(o, sep)[:k] == toks[:k] for o in outs):
            if sep is None:
                return False, 'no run prints it'
            return False, f'it fails at its {["first", "second", "third", "fourth", "fifth"][k - 1]} item'
    return False, 'every run that starts like it prints more: it ends too soon'


POSSIBLE = [  # (program, options, sep between the items, asked: least/greatest of a name or None, note)
    ('import random\nsizes = ["S", "M", "L", "XL"]\nfor i in range(3):\n    k = random.randint(1, i + 1)\n'
     '    print(sizes[k], end="-")\n', ['M-M-L-', 'S-M-L-', 'M-L-XL-', 'M-M-M-'], '-', None,
     'At `i = 0` the range is only 1, so the first size is always `M`; `S` (position 0) is never printed.'),
    ('import random\np = [100, 200, 300, 400, 500]\na = random.randrange(1, 3)\nb = random.randint(3, 4)\n'
     'for i in range(a, b + 1):\n    print(p[i], end="#")\n', ['200#300#400#', '100#200#300#', '300#400#500#',
                                                              '200#300#400#500#'], '#', None,
     '`a` is 1 or 2 (the stop 3 is left out); `b` is 3 or 4; so 100 is never printed, and 400 always is.'),
    ('import random\nx = random.randint(2, 5)\ny = random.randrange(10, 20, 5)\nprint(x * y)\n',
     ['20', '30', '75', '100'], None, ('x * y', 20, 75),
     '`x` is 2 to 5 and `y` is 10 or 15 (20 is the stop), so the product is at least 2 × 10 and at most 5 × 15.'),
    ('import random\nword = "DELHI"\nfor i in range(len(word) - 1, 1, -1):\n    j = random.randrange(i)\n'
     '    print(word[j], end="")\n', ['LED', 'HID', 'EEL', 'ELD'], '', None,
     '`i` is 4, 3 and 2, so `j` is 0–3, then 0–2, then 0–1: the last letter is always `D` or `E`.'),
    ('import random\ncodes = {1: "A", 2: "B", 3: "C", 4: "D"}\nfor i in range(1, 4):\n'
     '    print(codes[random.randint(i, i + 1)], end="")\n', ['ABC', 'CCD', 'BBD', 'ABB'], '', None,
     'Each turn has two keys: 1 or 2, then 2 or 3, then 3 or 4.'),
    ('import random\nL = [11, 22, 33, 44, 55]\nstart = random.randint(0, 2)\nfor v in L[start:start + 2]:\n'
     '    print(v, end=",")\n', ['11,22,', '33,44,', '44,55,', '22,44,'], ',', None,
     'The slice always takes two neighbours, starting at position 0, 1 or 2.'),
    ('import random\ns = "SUMMER"\nfor i in range(3):\n    print(s[random.randrange(i, i + 3)], end="*")\n',
     ['S*U*M*', 'U*M*E*', 'M*S*R*', 'S*M*M*'], '*', None,
     'The positions are 0–2, then 1–3, then 2–4: `R` (position 5) is never printed.'),
    ('import random\nprice = [499, 299, 1299]\nfor k in range(2):\n    i = random.randint(0, k)\n    price[i] += 1\n'
     'print(price)\n', ['[501, 299, 1299]', '[500, 300, 1299]', '[499, 301, 1299]', '[500, 299, 1300]'], None, None,
     'The first turn always adds 1 to `price[0]`; the second adds 1 to `price[0]` or `price[1]`.'),
    ('import random\nn = random.randint(1, 3)\nfor i in range(n):\n    print("Sale", end="!")\n',
     ['Sale!', 'Sale!Sale!Sale!Sale!', 'Sale!Sale!', 'Sale!Sale!Sale!'], '!', ('n', 1, 3),
     '`n` is 1, 2 or 3, so the word is printed once, twice or three times.'),
    ('import random\na = random.randrange(5)\nb = random.randrange(a, 6)\nprint(a, b, sep="-")\n',
     ['0-5', '3-2', '4-4', '5-5'], '-', None,
     'The range of `b` depends on `a`: `b` is never less than `a`, and `a` is never 5.'),
    ('import random\ncolours = ["Red", "Blue", "Black"]\nfor c in colours:\n    if random.randint(0, 1):\n'
     '        print(c, end=";")\n', ['Red;Black;', 'Black;Red;', 'Blue;', 'Red;Blue;Black;'], ';', None,
     'Each colour is printed or not, but always in the order of the list.'),
    ('import random\nfor i in range(1, 4):\n    print(random.randrange(i, 10, i), end=",")\n',
     ['5,4,9,', '1,3,6,', '9,8,3,', '2,2,3,'], ',', None,
     'The second number is 2, 4, 6 or 8, and the third 3, 6 or 9.'),
    ('import random\nVALUES = [10, 20, 30, 40, 50]\nlow = random.randint(0, 2)\nhigh = random.randint(2, 4)\n'
     'for i in range(low, high + 1):\n    print(VALUES[i], end="#")\n', ['30#40#50#', '10#20#', '20#30#', '40#50#'],
     '#', ('high', 2, 4), '`high` is at least 2, so 30 (position 2) is always printed.'),
    ('import random\nname = "KOLKATA"\na = random.randint(1, 3)\nprint(name[a:a + 3])\n',
     ['OLK', 'KOL', 'KAT', 'LKA'], None, ('a', 1, 3), 'The slice starts at position 1, 2 or 3, never at 0.'),
    ('import random\ntotal = 0\nfor i in range(3):\n    total += random.randint(1, 2)\nprint(total)\n',
     ['2', '3', '5', '6'], None, ('total', 3, 6), 'Three numbers, each 1 or 2: at least 3, at most 6.'),
]


def call_lines(per):
    rows = []
    for k in sorted(per):
        n, argsets, vals = per[k]
        if len(argsets) == 1:
            a = next(iter(argsets))
            call = f'{n}({", ".join(map(str, a))})'
        else:
            call = f'{n}(…) (its range changes from run to run)'
        rows.append((f'call {k + 1}', call, vals))
    return rows


def possible_answer(src, options, sep, asked, note, key):
    outs, per = analyse(src)
    rows = call_lines(per)
    letters = 'ABCD'
    vs = [verdict(o, outs, sep) for o in options]
    md = 'Step by step (the four steps of the book):\n\n'
    md += ''.join(f'- **{lab}**, `{call}`: {", ".join(map(str, sorted(v)))}\n' for lab, call, v in rows) + '\n'
    md += note + '\n\n'
    md += ''.join(f'- **({letters[i]})** `{o}`: ' + ('**can** appear.' if v[0] else f'cannot: {v[1]}.') + '\n'
                  for i, (o, v) in enumerate(zip(options, vs)))
    if asked:
        nm, lo, hi = asked
        if nm == 'x * y':
            got = sorted(int(o) for o in outs)
        elif nm == 'total':
            got = sorted(int(o) for o in outs)
        elif nm == 'n':
            got = sorted(o.count('Sale') for o in outs)
        else:
            k = {'high': 1, 'a': 0}[nm]
            got = sorted(per[k][2])
        ok(got[0] == lo and got[-1] == hi, (nm, got))
        md += f'\nThe least value of `{nm}` is **{lo}**, the greatest **{hi}**.\n'
    figname = None
    if all(len(per[k][1]) == 1 for k in per) and len(per) <= 5:
        hi_v = max(max(v) for _, _, v in rows)
        figname = F.turns_fig(key, [(lab, call, v) for lab, call, v in rows], max(hi_v, 5))
        md += '\n' + fig(figname, 'The values of each call', 'The values each random call can give, call by call.')
    return md, vs


def page_26():
    md = head('Online for 2.6: modules', 'section 2.6', 'The book has the functions and the four steps for "possible '
              'outputs"; this page draws the range of every turn of the book\'s questions Q22 to Q26, and has fifteen '
              'questions of the papers\' kind, each worked out in the four steps')
    md += see(C16 + 'see-it-possible-outputs-explorer', 'See it: the Possible outputs explorer', 'runs a program '
              'with `random` many times and lists every output that came.')
    md += see(C16 + 'see-it-random-lab', 'See it: Random lab', 'throws a dice six hundred times and counts each '
              'face.')
    md += see(C16 + 'see-it-mean-median-mode', 'See it: mean, median, mode', 'works the three out for any list of '
              'numbers, step by step.')
    md += book_fig('c02-random-ranges-v1.png', 'The values of randint and randrange', 'Figure 2.5 of the book, larger.')
    md += explained('the turns of the book\'s questions')
    md += ('Each picture shows, for one question of the book, the values that each random call can give. Step 3 of the '
           'method is then easy: an option with one item outside its range is ruled out.\n\n')
    for q in ('Q22', 'Q23', 'Q24', 'Q25', 'Q26'):
        src = block(q)
        outs, per = analyse(src, 5000)
        rows = call_lines(per)
        name = F.turns_fig(q.lower(), rows, max(5, max(max(v) for _, _, v in rows)))
        md += f'### {q}\n\n' + code(src) + '\n' + fig(name, f'The ranges of {q}', f'{q}: the values of each call.')
    md += practice('Possible outputs')
    md += ('Fifteen questions of the papers\' kind. For each, say which options **can** appear (more than one may), '
           'and answer the other part if there is one. Every answer below was checked by running the program 20 000 '
           'times.\n\n')
    for k, (src, options, sep, asked, note) in enumerate(POSSIBLE, 1):
        ask = ''
        if asked:
            ask = f' Also write the least and the greatest value of `{asked[0]}`.'
        q = (f'**{k}.** Which output(s) can the program give?{ask}\n\n' + code(src) + '\n'
             + '  '.join(f'({"ABCD"[i]}) `{o}`' for i, o in enumerate(options)) + '\n\n')
        ans, vs = possible_answer(src, options, sep, asked, note, f'p{k:02d}')
        ok(any(v[0] for v in vs) and not all(v[0] for v in vs), (k, vs))
        md += q + fold(ans)
    ok(len(POSSIBLE) == 15)
    md += ('## Bridge to Class XII\n\nThe Class XI book ends its modules with **[Bridge to Class XII: a module of your '
           'own with functions](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/' + C16
           + 'bridge-to-class-xii/)**: Chapter 3 of this book, section 3.10, writes it.\n\n')
    md += from_xi('2.6', [(C16 + 'more-16-5-random', 'every function of `random`, with programs'),
                          (C16 + 'more-16-6-possible-outputs', 'more possible-outputs questions, step by step'),
                          (C16 + 'more-16-7-statistics', '`mean()`, `median()` and `mode()` in full')])
    write('more-2-6-modules.md', md)


if __name__ == '__main__':
    page_21()
    page_22()
    page_23()
    page_24()
    page_25()
    page_26()
    print(checks[0], 'checks;', len(F.MARKED), 'pictures drawn and marked')
