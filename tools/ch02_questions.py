"""Chapter 2 Python revision 2: the online questions by type (28 Dec 2026; online plan
01-chapters/ch02-python-revision-2/ch02-online-plan-v1.md, section 5, O2-2: 93 questions on ten pages, weighted to
slices and methods, possible outputs and loops). Every answer is directly below its question. Every value, output and
error is made by Python here and asserted; in a multiple-choice question the option marked right is checked against
Python and every other option is checked to differ. No program repeats one printed in the book or on a section page.
The 25 paper parts of the chapter's paper table (87) that the printed chapter does not use are all here, rewritten
with new values, each with its "Based on" line (PAPER below); the generator counts them.
Run:  py -3.12 -X utf8 tools/ch02_questions.py   (from the repository folder)."""
import re

import ch02_common as K
from ch02_common import MD, checks, ok
from ch02_pagekit import evals, fold, lined, out_box, screen_of, table, write
from ch02_pages import analyse, possible_answer

PAPERS = {'B24': 'CBSE 2024', 'B24s': 'CBSE 2024 (supplementary)', 'B25': 'CBSE 2025',
          'B25s': 'CBSE 2025 (supplementary)', 'B26': 'CBSE 2026', 'B26s': 'CBSE 2026 (supplementary)',
          'S24': 'CBSE sample paper 2023–24', 'S25': 'CBSE sample paper 2024–25', 'S26': 'CBSE sample paper 2025–26',
          'S27': 'CBSE sample paper 2026–27'}
# The 25 parts of the chapter's paper table that the printed chapter v1 does not use (worked out on 28 Dec 2026
# from make_template_v1.py's GROUPS less the 62 parts its questions are based on)
UNUSED = {'B25s-Q2', 'B25s-Q4', 'B26s-Q10', 'S25-Q6', 'S26-Q14', 'S27-Q1', 'S27-Q11', 'S27-Q18', 'S27-Q5',
          'B24s-Q10', 'B25-Q25', 'S25-Q25', 'S27-Q6', 'B25-Q24', 'B24s-Q26', 'S26-Q24-2', 'S26-Q31-2', 'S27-Q25-2',
          'B25-Q8', 'B26s-Q3', 'S24-Q10', 'S24-Q4', 'B24s-Q22', 'S25-Q31-1', 'S24-Q26'}
USED = []

# Everything printed in the book or on the section pages: no new program may be one of these
CORPUS = re.sub(r'\s+', ' ', MD + ''.join(p.read_text(encoding='utf-8') for p in K.D.glob('more-2-*.md')))


def new(src):
    s = re.sub(r'\s+', ' ', src.strip())
    ok(len(s) < 14 or s not in CORPUS, ('printed already', src))
    return src


def tag(d, sec, part=None):
    if part:
        ok(part in UNUSED and part not in USED, part)
        USED.append(part)
        return f'{d} · {sec} · Based on: {PAPERS[part.split("-")[0]]}'
    return f'{d} · {sec}'


def opts(options):
    return ' '.join(f'({chr(97 + i)}) {o}' for i, o in enumerate(options))


def intro(kind, marks, n):
    return (f'# Chapter 2: Python revision 2: {kind} ({n})\n\n*Chapter 2 · Questions (online). {marks} Try each one '
            'first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets; a '
            'question rewritten from a paper names it. None repeats a question printed in the book.*\n\n')


def page(name, title, marks, qs, folded=False):
    md = intro(title, marks, len(qs))
    for k, (q, a, t) in enumerate(qs, 1):
        md += f'**Q{k}.** {q} *({t})*\n\n' + (fold(a) if folded else f'**Answer.** {a}\n\n')
    write(f'questions/{name}', md.replace(K.REL_IMG, '../' + K.REL_IMG))
    return len(qs)


def screen(src):
    body, msg = screen_of(src if src.endswith('\n') else src + '\n')
    return body, msg


# ------------------------------------------------------------------ 01 multiple choice
def mcq():
    qs = []

    def out_q(src, text, options, right, why, t):
        """A question on what a short program prints (or 'An error …' when it stops)."""
        new(src)
        body, msg = screen(src)
        shown = [o.strip('`') for o in options]
        if msg:
            ok(shown[right].startswith('An error'), (src, msg))
            why = why + f' Python says `{msg}`.'
        else:
            ok(shown[right] == body, (src, body, shown))
        ok(all(s != shown[right] for i, s in enumerate(shown) if i != right) and
           all(s != body for i, s in enumerate(shown) if i != right), (src, shown))
        qs.append((text + ' ' + opts(options), f'({chr(97 + right)}). *Why:* {why}', t))

    out_q('t = (10, 20)\nl = [30]\nprint(t + l)\n', '`t = (10, 20)`, `l = [30]`, then `print(t + l)`. What happens?',
          ['`[10, 20, 30]`', '`(10, 20, 30)`', 'An error: a tuple cannot be joined with a list', '`((10, 20), [30])`'],
          2, '`+` joins two sequences only when they are of the same type; turn one into the other first, as in '
          '`t + tuple(l)`.', tag('E', '2.4', 'S27-Q5'))
    out_q('a = (5, 6)\nb = a\na += (7,)\nprint(a == b)\n',
          '`a = (5, 6)`, `b = a`, `a += (7,)`, then `print(a == b)`. The output is:',
          ['`True`', '`False`', '`(5, 6, 7)`', 'An error'], 1,
          'a tuple cannot change, so `a += (7,)` makes a **new** tuple `(5, 6, 7)` and moves the name `a` to it; `b` '
          'still names `(5, 6)`.', tag('M', '2.4', 'S25-Q6'))
    out_q('L = ["Tee"]\nM = ["Cap", "Bag"]\nL.extend(M)\nprint(L)\n',
          '`L = ["Tee"]`, `M = ["Cap", "Bag"]`, `L.extend(M)`, then `print(L)`. The output is:',
          ["`['Tee', ['Cap', 'Bag']]`", "`['Tee', 'Cap', 'Bag']`", "`['Cap', 'Bag', 'Tee']`", '`None`'], 1,
          '`extend()` adds the items of `M` one by one at the end; `append(M)` would have added the list as one item.',
          tag('E', '2.3', 'B26s-Q10'))
    out_q('print("Diamond Ring Combo".split("m"))\n', 'What is the output of `print("Diamond Ring Combo".split("m"))`?',
          ["`['Dia', 'm', 'ond Ring Co', 'm', 'bo']`", "`('Dia', 'ond Ring Co', 'bo')`",
           "`['Dia', 'ond Ring Co', 'bo']`", "`['Dia', 'ond Ring Combo']`"], 2,
          'every `m` is a cut, and the cuts are not kept; `split()` always gives a list.', tag('E', '2.2', 'B25s-Q4'))
    out_q('print("Pressed shirts".split("s"))\n', 'What is the output of `print("Pressed shirts".split("s"))`?',
          ["`['Pre', 'ed ', 'hirt']`", "`['Pre', '', 'ed ', 'hirt', '']`", "`['Pre', '', 'ed ', 'hirt']`",
           "`['Pre', 's', 's', 'ed ', 's', 'hirt', 's']`"], 1,
          'two `s` side by side leave an empty string between them, and the `s` at the very end leaves one after it.',
          tag('H', '2.2', 'S26-Q14'))
    out_q('stock = {"Tee": 5, "Cap": 0}\nprint("Bag" in stock, "Cap" in stock)\n',
          '`stock = {"Tee": 5, "Cap": 0}`, then `print("Bag" in stock, "Cap" in stock)`. The output is:',
          ['`False True`', '`True True`', '`False False`', '`0 1`'], 0,
          '`in` asks about the **keys**: `"Bag"` is not a key; `"Cap"` is, even though its value is 0.',
          tag('E', '2.5', 'B26s-Q3'))
    out_q('D = {"T01": 499, "T02": 799}\nfor k in D:\n    print(k, end="#")\n',
          '`D = {"T01": 499, "T02": 799}`, then `for k in D: print(k, end="#")`. The output is:',
          ['`T01#T02#`', '`499#799#`', '`T01,499#T02,799#`', '`T01#499#T02#799#`'], 0,
          'a loop over a dictionary takes its keys, in the order they were put in.', tag('E', '2.5', 'B25-Q8'))
    (kind, v), = evals('', ['type(len([4, 5, 6]) / 3)'])
    ok(v == "<class 'float'>")
    qs.append(('What is the type of the value of `len([4, 5, 6]) / 3`? ' + opts(['`float`', '`int`', '`list`', '`None`']),
               '(a). *Why:* `len()` gives the `int` 3, but `/` always gives a `float`: 1.0.', tag('E', '2.3', 'S27-Q11')))
    out_q('print(list("Cap") + ["!"])\n', 'What is the output of `print(list("Cap") + ["!"])`?',
          ["`['Cap', '!']`", "`['C', 'a', 'p', '!']`", '`Cap!`', 'An error'], 1,
          '`list()` of a string makes one item of each character.', tag('E', '2.3'))
    out_q('kit = ("Box", ["Pen"])\nkit[1].append("Ink")\nprint(kit)\n',
          '`kit = ("Box", ["Pen"])`, `kit[1].append("Ink")`, then `print(kit)`:',
          ['An error: a tuple cannot change', "`('Box', ['Pen', 'Ink'])`", "`('Box', ['Pen'])`",
           "`['Box', ['Pen', 'Ink']]`"], 1,
          'the tuple keeps the same two items; the list inside it is mutable, and `append()` changes that list.',
          tag('H', '2.4'))
    out_q('d = {"a": 1}\nd.update({"a": 5, "b": 2})\nprint(d)\n',
          '`d = {"a": 1}`, `d.update({"a": 5, "b": 2})`, then `print(d)`:',
          ["`{'a': 1, 'b': 2}`", "`{'a': 5, 'b': 2}`", "`{'a': 1, 'a': 5, 'b': 2}`", '`None`'], 1,
          'for a key already there, `update()` changes the value; a new key is added.', tag('M', '2.5'))
    out_q('import math\nprint(math.ceil(-2.5), math.floor(-2.5))\n',
          'After `import math`, what does `print(math.ceil(-2.5), math.floor(-2.5))` show?',
          ['`-2 -3`', '`-3 -2`', '`-3 -3`', '`-2 -2`'], 0,
          '`ceil()` goes up the number line (to −2), `floor()` goes down (to −3).', tag('M', '2.6'))
    ok(len(qs) == 12)
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each.', qs)


# ------------------------------------------------------------------ 02 fill in, 03 true or false
def fill():
    vals = evals('import random', ['len({"S": 1, "M": 2, "S": 3})', '"banana".count("an")', 'sorted("cab")',
                                   'list(range(2, 10, 3))', '("S",) * 3'])
    ok([v for _, v in vals] == ['2', '2', "['a', 'b', 'c']", '[2, 5, 8]', "('S', 'S', 'S')"], vals)
    qs = [('`len({"S": 1, "M": 2, "S": 3})` gives ______.',
           '`2`: a key can appear only once, so the second `"S"` replaces the first value.', 'M · 2.5'),
          ('`"banana".count("an")` gives ______.', '`2`: `count()` counts parts that do not overlap.', 'E · 2.2'),
          ('`sorted("cab")` gives ______.', "`['a', 'b', 'c']`: `sorted()` always gives back a **list**.", 'M · 2.3'),
          ('The dictionary method that gives back the value of a key, or a default value when the key is missing, '
           'without changing the dictionary, is ______.', '`get()`.', 'E · 2.5'),
          ('`random.randrange(2, 10, 3)` can give ______, ______ or ______.',
           '`2`, `5` or `8`: from 2 in steps of 3, the stop 10 left out.', 'M · 2.6'),
          ('`("S",) * 3` gives ______.', "`('S', 'S', 'S')`: `*` repeats a tuple.", 'E · 2.4')]
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', qs)


def true_false():
    res = evals('import math, statistics\nd = {"a": 1}',
                ['"abc" < "abd"', '[1, 2] == [2, 1]', 'd.keys()[0]', 'statistics.mean([2, 4, 9])',
                 '"Sale".find("s")', 'max("apple", "Bat")', 'type((5,))', 'math.sqrt(16)'])
    ok(res == [('value', 'True'), ('value', 'False'), ('error', "TypeError: 'dict_keys' object is not subscriptable"),
               ('value', '5'), ('value', '-1'), ('value', "'apple'"), ('value', "<class 'tuple'>"), ('value', '4.0')],
       res)
    qs = [('`"abc" < "abd"` is `True`.', 'True: the first two characters are equal, and `"c"` comes before `"d"`.',
           'E · 2.2'),
          ('`[1, 2] == [2, 1]` is `True`.', 'False: two lists are equal only when their items are equal **in order**.',
           'E · 2.3'),
          ('After `d = {"a": 1}`, `d.keys()[0]` gives `"a"`.',
           "False: a dictionary has no positions; Python says `TypeError: 'dict_keys' object is not subscriptable`. "
           '`list(d.keys())[0]` would give `"a"`.', 'H · 2.5'),
          ('`statistics.mean([2, 4, 9])` is 5.', 'True: (2 + 4 + 9) / 3 = 5.', 'E · 2.6'),
          ('`"Sale".find("s")` is 0.', 'False: it is −1. The string has a capital `S`, and `find()` matches capitals '
           'exactly.', 'M · 2.2'),
          ('`max("apple", "Bat")` is `"apple"`.', 'True: strings are compared by their characters\' codes, and every '
           'small letter comes after every capital: `"a"` (97) is greater than `"B"` (66).', 'H · 2.2'),
          ('`(5,)` is a tuple, but `(5)` is not.', 'True: the comma makes the tuple; `(5)` is the number 5 in brackets.',
           'E · 2.4'),
          ('`math.sqrt(16)` is the `int` 4.', 'False: `math.sqrt()` always gives a `float`: `4.0`.', 'E · 2.6')]
    return page('03-true-false.md', 'True or false', 'One mark each.', qs)


# ------------------------------------------------------------------ 04 assertion and reason
AR_KEY = ('(a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not '
          'the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.')


def assertion_reason():
    res = evals('import random\nL = [3, 1]\nD = {}',
                ['"Cap".__setitem__', 'L.sort()', '{(1, 2): "x"}', 'len("A B")', '(1, 2) * 2', 'type("S-M-L".split("-"))',
                 'type("S-M-L".partition("-"))', 'D.get("x")'])
    ok(res[1] == ('value', 'None') and res[3] == ('value', '3') and res[4] == ('value', '(1, 2, 1, 2)') and
       res[5] == ('value', "<class 'list'>") and res[6] == ('value', "<class 'tuple'>") and res[7] == ('value', 'None'))
    ok(res[0][0] == 'error')                                    # a string has no way to change an item
    for src, err in (('s = "Cap"\ns[0] = "T"\n', 'TypeError'), ('d = {[1, 2]: "x"}\n', 'TypeError'),
                     ('D = {}\nprint(D["x"])\n', 'KeyError')):
        ok(screen(src)[1].startswith(err), src)
    ok(max(v for s in range(2000) for v in [__import__('random').Random(s).randrange(1, 5)]) == 4)
    qs = [('**Assertion (A):** After `s = "Cap"`, the line `s[0] = "T"` stops with an error. **Reason (R):** A string '
           'is immutable.', '(a). *Why:* an item of a string cannot be given a new value; make a new string, '
           '`s = "T" + s[1:]`.', 'E · 2.2'),
          ('**Assertion (A):** `L.sort()` gives back the sorted list. **Reason (R):** `sort()` changes the list in '
           'place.', '(d). *Why:* A is false: `sort()` gives back `None`, **because** it changes the list itself. '
           '`sorted(L)` gives back a new list.', 'M · 2.3'),
          ('**Assertion (A):** `{[1, 2]: "x"}` stops with an error. **Reason (R):** A key of a dictionary must be of an '
           'immutable type.', '(a). *Why:* a list can change, so it cannot be a key; the tuple `(1, 2)` can.',
           'M · 2.5'),
          ('**Assertion (A):** `random.randint(1, 5)` can give 5. **Reason (R):** `random.randrange(1, 5)` can give 5.',
           '(c). *Why:* `randint()` includes both ends; `randrange()` leaves out the stop, so it gives 1 to 4.',
           'E · 2.6'),
          ('**Assertion (A):** `len("A B")` is 3. **Reason (R):** A space is a character too.', '(a).', 'E · 2.2'),
          ('**Assertion (A):** `(1, 2) * 2` is `(1, 2, 1, 2)`. **Reason (R):** `*` repeats a sequence.', '(a).',
           'E · 2.4'),
          ('**Assertion (A):** `"S-M-L".split("-")` gives a tuple. **Reason (R):** `partition()` gives a tuple.',
           '(d). *Why:* `split()` gives a **list**, `[\'S\', \'M\', \'L\']`; R is true, but it is about another '
           'method.', 'M · 2.2'),
          ('**Assertion (A):** For a missing key `"x"`, `D.get("x")` gives `None`. **Reason (R):** For a missing key, '
           '`D["x"]` stops with a `KeyError`.', '(b). *Why:* both are true, but R does not explain A: A is about '
           '`get()`, which never stops the program.', 'M · 2.5')]
    md = intro('Assertion and reason', f'One mark each. For each pair, choose: {AR_KEY}', len(qs))
    for k, (q, a, t) in enumerate(qs, 1):
        md += f'**Q{k}.** {q} *({t})*\n\n**Answer.** {a}\n\n'
    write('questions/04-assertion-reason.md', md)
    return len(qs)


# ------------------------------------------------------------------ 05 differentiate
def differentiate():
    res = evals('L = [1, 2, 3]\nM = [5, 2, 9, 2]\nN = [5, 2, 9, 2]\ns = "S-M-L"\nd = {"Cap": 299}',
                ['sorted([3, 1, 2])', 'M.pop(2)', 'N.remove(2) or N', 's.split("-")', 's.partition("-")',
                 'd.get("Hat")', 'd.get("Hat", 0)'])
    ok(res == [('value', '[1, 2, 3]'), ('value', '9'), ('value', '[5, 9, 2]'), ('value', "['S', 'M', 'L']"),
               ('value', "('S', '-', 'M-L')"), ('value', 'None'), ('value', '0')], res)
    ok(screen('t = (1, 2)\nt[0] = 5\n')[1].startswith('TypeError'))
    ok(screen('L = [1, 2]\ndel L\nprint(L)\n')[1].startswith('NameError'))
    ok(screen('L = [1, 2]\nL.clear()\nprint(L)\n')[0] == '[]')
    ok(screen('d = {"Cap": 299}\nprint(d["Hat"])\n')[1] == "KeyError: 'Hat'")
    qs = [('Differentiate between a list and a tuple, with an example of each. [2]',
           'A list is mutable: its items can be changed, added or taken away in place (`L = [1, 2]`, then '
           '`L[0] = 5`). A tuple is immutable: `t = (1, 2)`, then `t[0] = 5` stops with a `TypeError`. A list is '
           'written in square brackets, a tuple in round brackets (or with commas alone).', 'E · 2.3, 2.4'),
          ('Differentiate between `sort()` and `sorted()`. [2]',
           '`L.sort()` is a method of a list: it sorts that list in place and gives back `None`. `sorted(x)` is a '
           'function: it takes any sequence (a list, a tuple, a string) and gives back a **new** sorted list, leaving '
           '`x` as it was: `sorted([3, 1, 2])` is `[1, 2, 3]`.', 'E · 2.3'),
          ('Differentiate between `pop()` and `remove()` for a list, with an example. [2]',
           'For `M = [5, 2, 9, 2]`: `M.pop(2)` takes away the item at **position** 2 and gives it back (9); '
           '`M.remove(2)` takes away the first item **equal to** 2 and gives back `None`, leaving `[5, 9, 2]`. '
           '`pop()` with no position takes the last item.', 'M · 2.3'),
          ('Differentiate between `del L` and `L.clear()`. [2]',
           '`L.clear()` empties the list: `L` is still there, as `[]`. `del L` takes away the **name** `L`: a later '
           '`print(L)` stops with a `NameError`. (`del L[i]` takes away one item.)', 'M · 2.3'),
          ('Differentiate between `split()` and `partition()`, with an example. [2]',
           'For `s = "S-M-L"`: `s.split("-")` cuts at **every** `-` and gives a list, `[\'S\', \'M\', \'L\']`; '
           '`s.partition("-")` cuts at the **first** `-` only and gives a tuple of three strings, the separator '
           'kept: `(\'S\', \'-\', \'M-L\')`.', 'M · 2.2'),
          ('Differentiate between `d["Hat"]` and `d.get("Hat")` for a dictionary `d` without the key `"Hat"`. [2]',
           '`d["Hat"]` stops the program with `KeyError: \'Hat\'`. `d.get("Hat")` gives `None`, and '
           '`d.get("Hat", 0)` gives the default 0; neither changes `d`.', 'E · 2.5')]
    return page('05-differentiate.md', 'Differentiate', 'Two marks each.', qs)


# ------------------------------------------------------------------ 06 write the statements
STATEMENTS = [  # (task, setup, statement, what it must print, section, part)
    ('`D = {"Riya": 40, "Om": 55}` and `D1 = {"Ira": 30, "Om": 20}`. (i) Display the value of the key `"Om"` in `D`. '
     '(ii) Display the number of pairs in `D1`. [2]', 'D = {"Riya": 40, "Om": 55}\nD1 = {"Ira": 30, "Om": 20}\n',
     'print(D["Om"])\nprint(len(D1))\n', '55\n2', '2.5', 'B25-Q24'),
    ('Put `"Belt"` at position 1 of the list `cart`. [1]', 'cart = ["Tee", "Cap"]\n', 'cart.insert(1, "Belt")\nprint(cart)\n',
     "['Tee', 'Belt', 'Cap']", '2.3', None),
    ('Display how many times `"S"` is in the tuple `sizes`. [1]', 'sizes = ("S", "M", "S", "L")\n',
     'print(sizes.count("S"))\n', '2', '2.4', None),
    ('Display the position of the first `"Cap"` in the list `L`. [1]', 'L = ["Tee", "Cap", "Bag", "Cap"]\n',
     'print(L.index("Cap"))\n', '1', '2.3', None),
    ('Take away the last item of the list `orders` and display it. [1]', 'orders = [101, 102, 103]\n',
     'print(orders.pop())\n', '103', '2.3', None),
    ('Display the string `name` in capitals, without the spaces at its two ends. [1]', 'name = "  riya sen "\n',
     'print(name.strip().upper())\n', 'RIYA SEN', '2.2', None),
    ('Join the words of the list `words` into one string with `-` between them, and display it. [1]',
     'words = ["red", "cotton", "kurta"]\n', 'print("-".join(words))\n', 'red-cotton-kurta', '2.2', None),
    ('Display the keys of the dictionary `d` in sorted order. [1]', 'd = {"Tee": 3, "Bag": 1, "Cap": 2}\n',
     'print(sorted(d))\n', "['Bag', 'Cap', 'Tee']", '2.5', None),
    ('Add 50 to the value of the key `"Cap"` in the dictionary `stock`. [1]', 'stock = {"Cap": 10}\n',
     'stock["Cap"] += 50\nprint(stock)\n', "{'Cap': 60}", '2.5', None),
    ('Display the greatest value of the dictionary `prices`. [1]', 'prices = {"Tee": 499, "Bag": 999, "Cap": 299}\n',
     'print(max(prices.values()))\n', '999', '2.5', None),
]


def statements():
    qs = []
    for task, setup, st, want, sec, part in STATEMENTS:
        body, msg = screen(setup + st)
        ok(msg == '' and body == want, (st, body))
        shown = '; '.join(f'`{x}`' for x in st.strip().split('\n') if not (x.startswith('print(') and x in (
            'print(cart)', 'print(stock)')))
        qs.append((f'Write a Python statement, using built-in functions or methods only. {task}',
                   f'{shown}. With {", ".join(f"`{x}`" for x in setup.strip().split(chr(10)))}, the result is '
                   + ('`' + want.replace(chr(10), '` and `') + '`.'), tag('E', sec, part)))
    return page('06-write-the-statements.md', 'Write the statements', 'One or two marks each, as marked.', qs)


# ------------------------------------------------------------------ 07 predict the output: one or two lines
ONE = [  # (program, difficulty, section, part)
    ('s = "a cap and a bag"\nprint(s.find("a", 2))\n', 'M', '2.2', 'B25s-Q2'),
    ('L1 = [5, 15, 20]\nL1.insert(2, 10)\nprint(L1)\n', 'E', '2.3', 'S27-Q1'),
    ('print("Metro Card"[-3::-3])\n', 'M', '2.1', 'S27-Q18'),
    ('w = "trendy summer look".split()\nprint("-".join([w[0].upper(), w[1], w[2].capitalize()]))\n', 'M', '2.2',
     'S24-Q4'),
    ('text = "Shop the best of the season"\nprint(text.partition("the"))\nprint(text.count("e"))\n', 'M', '2.2',
     'S26-Q24-2'),
    ('text = "Cotton Kurta"\nprint(text.replace("t", "T"))\nprint(text.find("x"))\n', 'E', '2.2', 'S27-Q25-2'),
    ('print(["S", "M", "L"][::-1][0])\n', 'E', '2.1', None),
    ('print(tuple("abc")[1:])\n', 'E', '2.4', None),
    ('print(len("Tee,Cap,,Bag".split(",")))\n', 'M', '2.2', None),
    ('print("  Cap ".strip() + "|")\n', 'E', '2.2', None),
    ('print("cotton".title(), "COTTON".isupper())\n', 'E', '2.2', None),
    ('print(sorted([3, 1, 2], reverse=True))\n', 'E', '2.3', None),
    ('print({"a": 1, "b": 2}.pop("b"))\n', 'M', '2.5', None),
    ('print(list(range(5))[1::2])\n', 'E', '2.1', None),
    ('print("Ram" in ["Ramesh", "Om"], "Ram" in "Ramesh")\n', 'M', '2.3', None),
]


def one_line():
    md = intro('Predict the output: one or two lines', 'One or two marks each, the papers\' first questions.', len(ONE))
    for k, (src, d, sec, part) in enumerate(ONE, 1):
        new(src)
        body, msg = screen(src)
        ok(msg == '' and body, src)
        md += f'**Q{k}.** What is the output? *({tag(d, sec, part)})*\n\n' + lined(src) + '\n' + fold(out_box(body))
    write('questions/07-predict-the-output-one-line.md', md)
    return len(ONE)


# ------------------------------------------------------------------ 08 possible outputs
POSSIBLE = [  # (program, options, sep, asked (name, call, least, greatest) or None, note, part)
    ('import random\na = random.randrange(5) + 1\nb = 5 * random.randrange(4)\nprint("Size", a, end="#")\n'
     'print("Box", b)\n', ['Size 1#Box 0', 'Size 5#Box 15', 'Size 6#Box 20', 'Size 5#Box 0'], '#', None,
     '`a` is 0 to 4, plus 1: 1 to 5. `b` is 5 times 0 to 3: 0, 5, 10 or 15. The question asks which output can '
     '**never** come: (C), with `Size 6` and `Box 20`.', 'B24s-Q10'),
    ('import random\nbags = ["Tote", "Sling", "Clutch", "Duffel"]\nfor i in range(2):\n'
     '    print(bags[random.randint(1, i + 2)], end="#")\n',
     ['Sling#Duffel#', 'Sling#Tote#', 'Duffel#Clutch#', 'Tote#Sling#'], '#', None,
     'At `i = 0` the position is 1 or 2; at `i = 1` it is 1, 2 or 3. `Tote` (position 0) is never printed.',
     'B25-Q25'),
    ('import random\na = "Kurtas"\nb = random.randint(1, 6)\nfor i in range(0, b, 2):\n    print(a[i], end="#")\n',
     ['K#', 'K#u#', 'K#r#', 'K#r#t#'], '#', ('b', 0, 1, 6),
     'The loop takes the positions 0, 2, 4 that are less than `b`: the letters `K`, `r`, `a`, never `u` or `t`.',
     'S25-Q25'),
    ('import random\nbrands = {0: "Zing", 1: "Aura", 2: "Vibe", 3: "Nova", 4: "Peak"}\nstart = random.randint(1, 2)\n'
     'end = random.randrange(3, 4)\nfor k in range(start, end + 1):\n    print(brands[k], end="@@")\n',
     ['Vibe@@Nova@@Peak@@', 'Aura@@Vibe@@Nova@@', 'Zing@@Aura@@Nova@@', 'Aura@@Nova@@'], '@@', None,
     '`start` is 1 or 2; `randrange(3, 4)` can give only 3, so the loop always ends at key 3 (`Nova`).', 'S27-Q6'),
    ('import random\nshades = ["NAVY", "GREY", "BLACK"]\nstart = random.randint(1, 2)\nfor i in range(start, 3):\n'
     '    print(shades[i], end="*")\n', ['NAVY*GREY*BLACK*', 'GREY*BLACK*', 'GREY*GREY*BLACK*', 'BLACK*'], '*', None,
     '`start` is 1 or 2, and the loop runs from `start` to 2 once each: `NAVY` is never printed, and no shade twice.',
     'S24-Q10'),
    ('import random\nL = [5, 10, 15, 20, 25]\na = random.randint(1, 3)\nprint(L[a:], L[-a])\n',
     ['[10, 15, 20, 25] 25', '[15, 20, 25] 20', '[5, 10, 15, 20, 25] 5', '[20, 25] 20'], None, ('a', 0, 1, 3),
     'For `a` = 1, 2, 3 the slice starts at position 1, 2, 3, and `L[-a]` is 25, 20, 15.', None),
    ('import random\nword = "MARKET"\nfor i in range(3):\n    j = random.randint(i, 2 * i)\n'
     '    print(word[j], end="")\n', ['MAR', 'MRE', 'AAK', 'MAT'], '', None,
     '`j` is 0, then 1 or 2, then 2, 3 or 4: the first letter is always `M`, and `T` (position 5) never comes.', None),
    ('import random\nstock = {"S": 4, "M": 7, "L": 2}\nkeys = list(stock)\ni = random.randrange(len(keys))\n'
     'stock[keys[i]] -= 1\nprint(stock)\n',
     ["{'S': 3, 'M': 7, 'L': 2}", "{'S': 4, 'M': 6, 'L': 2}", "{'S': 4, 'M': 7, 'L': 1}",
      "{'S': 3, 'M': 6, 'L': 2}"], None, None,
     '`i` is 0, 1 or 2: one key, only one, loses 1.', None),
]


def possible():
    md = intro('Possible outputs', 'One or two marks each. Say which options **can** appear (more than one may), or '
               'which can **not** where the question asks it, and answer the other part if there is one. Every answer '
               'below was checked by running the program 20 000 times, and is worked out in the four steps of the '
               'book.', len(POSSIBLE))
    for k, (src, options, sep, asked, note, part) in enumerate(POSSIBLE, 1):
        new(src)
        never = part == 'B24s-Q10'
        ask = ' Also write the least and the greatest value of `' + asked[0] + '`.' if asked else ''
        q = ('Which output will **never** be obtained?' if never else 'Which output(s) can the program give?') + ask
        ans, vs = possible_answer(src, options, sep, None, note, f'q08-{k}')
        ok(any(v[0] for v in vs) and not all(v[0] for v in vs), (k, vs))
        if never:
            ok([v[0] for v in vs] == [True, True, False, True], vs)
        if asked:
            nm, call, lo, hi = asked
            _, per = analyse(src)
            got = sorted(per[call][2])
            ok(got[0] == lo and got[-1] == hi, (nm, got))
            ans += f'\nThe least value of `{nm}` is **{lo}**, the greatest **{hi}**.\n'
        md += (f'**Q{k}.** {q} *({tag("M", "2.6", part)})*\n\n' + lined(src) + '\n'
               + '  '.join(f'({"ABCD"[i]}) `{o}`' for i, o in enumerate(options)) + '\n\n' + fold(ans))
    write('questions/08-possible-outputs.md', md.replace(K.REL_IMG, '../' + K.REL_IMG))
    return len(POSSIBLE)


# ------------------------------------------------------------------ 09 predict the output: a loop
LOOPS = [  # (program, marks, difficulty, part)
    ('s = "Delhi Metro"\nn = len(s)\nm = ""\nfor i in range(0, n):\n    if s[i] >= "a" and s[i] <= "m":\n'
     '        m = m + s[i].upper()\n    elif s[i] >= "n" and s[i] <= "z":\n        m = m + s[i - 1]\n'
     '    elif s[i].isupper():\n        m = m + s[i].lower()\n    else:\n        m = m + "@"\nprint(m)\n', 3, 'H',
     'B24s-Q26'),
    ('cities = ["Agra", "Pune", "Delhi", "Surat", "Kochi", "Indore"]\nout = []\nfor c in cities:\n'
     '    if c[-1] in "aeiou":\n        out.append(c[0].lower())\nprint(out)\n', 2, 'E', 'S26-Q31-2'),
    ('d = {"Tee": 12, "Cap": 5, "Bag": 8}\nstr1 = ""\nfor key in d:\n    str1 = str1 + str(d[key]) + "@" + "\\n"\n'
     'str2 = str1[:-1]\nprint(str2)\n', 3, 'M', 'S25-Q31-1'),
    ('d = {"IN": "DEL", "JP": "TYO", "UK": "LON"}\ns1 = ""\nfor k in d:\n    s1 = s1 + k + ":" + d[k] + "@"\n'
     's2 = s1[:-1]\nprint(s2)\n', 2, 'E', 'B24s-Q22'),
    ('text = "SHOP-48"\nout = ""\ni = 0\nwhile i < len(text):\n    if text[i] >= "0" and text[i] <= "9":\n'
     '        out = out + str(int(text[i]) + 1)\n    elif text[i] >= "A" and text[i] <= "Z":\n'
     '        out = out + text[i + 1]\n    else:\n        out = out + "*"\n    i = i + 1\nprint(out)\n', 3, 'M',
     'S24-Q26'),
    ('marks = [[45, 38], [29, 50], [41, 47]]\nfor row in marks:\n    print(sum(row), max(row), sep=":")\n', 2, 'E',
     None),
    ('s = "banana"\nd = {}\nfor ch in s:\n    d[ch] = d.get(ch, 0) + 1\nprint(d)\n', 2, 'M', None),
    ('L = [3, 6, 9, 12]\nfor i in range(1, len(L)):\n    L[i] = L[i] + L[i - 1]\nprint(L)\n', 2, 'M', None),
    ('orders = (("Tee", 2), ("Cap", 3))\ntotal = 0\nfor item, q in orders:\n    total += q\n    print(item, q * 10)\n'
     'print(total)\n', 2, 'E', None),
    ('w = "kurta"\nout = ""\nfor i in range(len(w)):\n    if i % 2 == 0:\n        out = out + w[i].upper()\n'
     '    else:\n        out = out + w[i]\nprint(out)\n', 2, 'E', None),
    ('prices = {"Tee": 499, "Cap": 299, "Bag": 999}\nfor k, v in prices.items():\n    if v > 400:\n'
     '        prices[k] = v - 100\nprint(prices)\n', 2, 'M', None),
    ('line = "red blue red green blue red"\nwords = line.split()\nfor w in ["red", "blue", "green"]:\n'
     '    print(w, words.count(w))\n', 2, 'E', None),
]


def loops():
    md = intro('Predict the output: a loop over a string, a list or a dictionary', 'Two or three marks each, as '
               'marked. Trace the loop in a table, as the book does, then write the output.', len(LOOPS))
    for k, (src, marks, d, part) in enumerate(LOOPS, 1):
        new(src)
        body, msg = screen(src)
        ok(msg == '' and body, (src, msg))
        md += f'**Q{k}.** Predict the output. [{marks}] *({tag(d, "2.2–2.5", part)})*\n\n' + lined(src) + '\n' + \
            fold(out_box(body))
    write('questions/09-predict-the-output-loops.md', md)
    return len(LOOPS)


# ------------------------------------------------------------------ 10 find and correct the errors
FIX = [  # (wrong, right, the corrections, what the right one must print, section)
    ('cart = ["Tee", "Cap"]\ncart.add("Bag")\nprint(cart)\n', 'cart = ["Tee", "Cap"]\ncart.append("Bag")\nprint(cart)\n',
     '`append()`: a list has no method `add()` (`AttributeError`).', "['Tee', 'Cap', 'Bag']", '2.3'),
    ('sizes = ("S", "M", "L")\nsizes[0] = "XS"\nprint(sizes)\n',
     'sizes = ["S", "M", "L"]\nsizes[0] = "XS"\nprint(sizes)\n',
     'a list, in square brackets: an item of a tuple cannot be given a new value (`TypeError`).',
     "['XS', 'M', 'L']", '2.4'),
    ('d = {"Tee": 499, "Cap": 299}\nfor k, v in d:\n    print(k, v)\n',
     'd = {"Tee": 499, "Cap": 299}\nfor k, v in d.items():\n    print(k, v)\n',
     '`d.items()`: a loop over `d` itself gives only the keys, and the key `"Tee"` cannot be unpacked into two '
     'names (`ValueError`).', 'Tee 499\nCap 299', '2.5'),
    ('s = "summer"\ns[0] = "S"\nprint(s)\n', 's = "summer"\ns = "S" + s[1:]\nprint(s)\n',
     'a new string made and given the name `s`: a string cannot change (`TypeError`). (`s.capitalize()` works too.)',
     'Summer', '2.2'),
    ('import math\nprint(sqrt(25))\n', 'import math\nprint(math.sqrt(25))\n',
     '`math.sqrt`: after `import math` only the name `math` is known (`NameError`).', '5.0', '2.6'),
    ('L = [4, 7, 1]\nL = L.sort()\nprint(L)\n', 'L = [4, 7, 1]\nL.sort()\nprint(L)\n',
     '`L.sort()` on its own: `sort()` gives back `None`, and `L = L.sort()` loses the list (a logical error: the '
     'program prints `None`).', '[1, 4, 7]', '2.3'),
    ('stock = {"S": 2}\nstock["M"] += 1\nprint(stock)\n', 'stock = {"S": 2}\nstock["M"] = stock.get("M", 0) + 1\n'
     'print(stock)\n', '`get("M", 0)`: `stock["M"]` cannot be read before the key is there (`KeyError`).',
     "{'S': 2, 'M': 1}", '2.5'),
    ('words = ["Tee" "Cap", "Bag"]\nfor w in words\n    print(w.upper)\n',
     'words = ["Tee", "Cap", "Bag"]\nfor w in words:\n    print(w.upper())\n',
     '(1) the comma between `"Tee"` and `"Cap"` (without it the two strings are joined into one, `"TeeCap"`); (2) the '
     'colon after the `for` header; (3) the brackets of `upper()`, which call the method.', 'TEE\nCAP\nBAG', '2.2'),
]


def find_errors():
    md = intro('Find and correct the errors', 'Two marks each. Rewrite the code correctly and underline each '
               'correction, as the papers ask.', len(FIX))
    for k, (wrong, right, how, want, sec) in enumerate(FIX, 1):
        new(wrong)
        bw, mw = screen(wrong)
        br, mr = screen(right)
        ok(mr == '' and br == want, (right, br))
        ok(mw != '' or bw != want, wrong)
        md += (f'**Q{k}.** The program below has errors. Rewrite it correctly. *(M · {sec})*\n\n' + lined(wrong) + '\n'
               + fold('```python linenums="1"\n' + right.rstrip() + '\n```\n\n' + out_box(br) + '\n' +
                      f'**The corrections:** {how}\n') + '\n')
    write('questions/10-find-the-errors.md', md)
    return len(FIX)


NAMES = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
         ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
         ('05-differentiate.md', 'Differentiate'), ('06-write-the-statements.md', 'Write the statements'),
         ('07-predict-the-output-one-line.md', 'Predict the output: one or two lines'),
         ('08-possible-outputs.md', 'Possible outputs'), ('09-predict-the-output-loops.md', 'Predict the output: a loop'),
         ('10-find-the-errors.md', 'Find and correct the errors')]


def index(counts):
    ok(counts == [12, 6, 8, 8, 6, 10, 15, 8, 12, 8], counts)
    total = sum(counts)
    ok(total == 93, total)
    ok(sorted(USED) == sorted(UNUSED), ('paper parts not used', UNUSED - set(USED)))
    rows = [[f'[{t}]({f})', n] for (f, t), n in zip(NAMES, counts)]
    md = ('# Chapter 2: Python revision 2: questions\n\n*Chapter 2 · Questions (online). ' + f'{total} questions with '
          'answers, by type: "More are online, sorted by type", as the book says before its own questions. None '
          'repeats a question printed in the book.*\n\n' + table(['Page', 'Questions'], rows + [['**All**',
                                                                                              f'**{total}**']], 'lc')
          + f'{len(USED)} of them are rewritten from the papers of 2023–24 to 2026–27, with new values; each names its '
          'paper. In the pages of programs, the answer is folded: write yours first, then open it. More practice is on '
          'the section pages of this chapter, after "Practice".\n')
    write('questions/index.md', md)
    (K.D / 'questions' / '.pages').write_text('title: "Questions"\nnav:\n    - index.md\n'
                                              + ''.join(f'    - {f}\n' for f, _ in NAMES), encoding='utf-8')
    return total


if __name__ == '__main__':
    counts = [mcq(), fill(), true_false(), assertion_reason(), differentiate(), statements(), one_line(), possible(),
              loops(), find_errors()]
    n = index(counts)
    print(n, 'questions;', len(USED), 'paper parts rewritten;', checks[0], 'checks passed')
