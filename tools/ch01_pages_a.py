"""Chapter 1 Python revision 1, online pages for sections 1.2 to 1.5 (28 Dec 2026; online plan v1, O1-1 to O1-10
approved). Each page keeps the items its printed "Online for 1.x" paragraph promises, by their printed names.
Every program is run by a fresh Python and every number is asserted.
Run:  py -3.12 -X utf8 tools/ch01_pages_a.py   (from the repository folder)."""
import keyword

import ch01_figures as F
from ch01_common import checks
from ch01_pagekit import (block, book_fig, c, class_xi, from_xi, evals, explained, fig, fold, head, know_more, ok, out_box,
                          shown, table, write)


# ------------------------------------------------------------------ 1.2 Tokens
TOKEN_LINES = [  # the lines of section 1.2, as printed, then the delivery program of 1.8 line by line
    ('The lines of section 1.2', 'sec', ['total = price * 2  # two shirts', 'if bill >= 500:  # big order',
                                         'print("Total =", price * qty)', 'if price > 999:', 'cart.append("Cap")']),
]
NAMES40 = [
    ('user_2', 'letters, a digit and `_`'), ('_total', 'may start with `_`'), ('Price2', 'capital letters are allowed'),
    ('2user', 'starts with a digit'), ('user@2', '`@` is not allowed'), ('user 2', 'a space is not allowed'),
    ('net-price', '`-` is not allowed'), ('for', 'a keyword'), ('For', '`for` is the keyword, not `For`'),
    ('print', 'allowed, but it hides the built-in `print()`'), ('Class', '`class` is the keyword, not `Class`'),
    ('total_amount', 'letters and `_`'), ('TotalAmount', 'capitals inside a name are fine'), ('__init__', 'only `_` and letters'),
    ('_', 'a single underscore is a name'), ('x1y2z3', 'letters and digits, a letter first'), ('9lives', 'starts with a digit'),
    ('price$', '`$` is not allowed'), ('rate%', '`%` is an operator'), ('first.name', '`.` is a punctuator'),
    ('my-cart', '`-` is the minus operator'), ('cart#2', '`#` starts a comment'), ('True', 'a keyword'),
    ('true', '`True` is the keyword, not `true`'), ('None', 'a keyword'), ('none', 'not a keyword'),
    ('if_', 'not the keyword `if`'), ('elif', 'a keyword'), ('pass', 'a keyword'), ('Pass', 'not a keyword'),
    ('len', 'allowed, but it hides the built-in `len()`'), ('input', 'allowed, but it hides the built-in `input()`'),
    ('is', 'a keyword (an operator)'), ('in', 'a keyword (an operator)'), ('import', 'a keyword'),
    ('qty_in_stock', 'letters and `_`'), ('2', 'a number is a literal, not a name'), ('"name"', 'quotes make a string literal'),
    ('naïve', 'Python 3 allows letters of any language'), ('lambda', 'a keyword'),
]


def page_12():
    md = head('Online for 1.2: tokens', 'section 1.2', 'The book draws the tokens of two lines and sorts eleven names; '
              'this page breaks every line of the section into tokens and sorts forty names, each with its reason')
    md += explained('Tokens')
    md += ('Python reads each line as tokens before it runs anything. Each picture below was made by Python\'s own '
           '`tokenize` module, so it shows exactly the pieces Python sees. Read the letter under each tile: **K** keyword, '
           '**I** identifier, **L** literal, **O** operator, **P** punctuator. A dashed tile is a comment, which is thrown '
           'away and is not a token.\n\n')
    for title, key, lines in TOKEN_LINES:
        name, rows = F.tokens(key, lines)
        md += f'### {title}\n\n' + fig(name, title, f'{title}: each tile is one token, made by `tokenize`.')
        cnt = [len([t for t in r if t[1]]) for r in rows]
        ok(cnt[0] == 5 and cnt[1] == 5 and cnt[2] == 8, cnt)
        md += 'How many tokens: ' + '; '.join(f'line {k + 1}: {n}' for k, n in enumerate(cnt)) + '.\n\n'
    src = block('Delivery charge')
    lines = [ln for ln in src.rstrip('\n').split('\n')]
    name, rows = F.tokens('delivery', lines)
    md += '### A whole program: the delivery charge of section 1.8\n\n' + fig(
        name, 'The tokens of the delivery program', 'The delivery program of section 1.8, line by line. The spaces at '
        'the start of an indented line are not drawn: Python reads them as the start and end of a block.')
    n_tok = sum(len([t for t in r if t[1]]) for r in rows)
    kinds = {k: sum(1 for r in rows for t in r if t[1] == k) for k in 'KILOP'}
    ok(sum(kinds.values()) == n_tok)
    md += (f'The program has {n_tok} tokens: {kinds["K"]} keywords, {kinds["I"]} identifiers, {kinds["L"]} literals, '
           f'{kinds["O"]} operators and {kinds["P"]} punctuators. Notice `print`: an identifier, the name of a function, '
           'not a keyword.\n\n')
    md += explained('Valid names')
    md += ('Forty names, as the papers give them. Cover the last two columns, decide for each name, then check. Each '
           'answer was decided by Python: a name is valid if `str.isidentifier()` says it can be a name and '
           '`keyword.iskeyword()` says it is not a keyword.\n\n')
    rows = []
    for n, why in NAMES40:
        okn = n.isidentifier() and not keyword.iskeyword(n)
        rows.append([c(n), 'yes' if okn else 'no', why])
    ok(len(NAMES40) == 40 and len({n for n, _ in NAMES40}) == 40)
    valid = sum(r[1] == 'yes' for r in rows)
    md += table(['Name', 'Valid?', 'Why'], rows, 'lcl')
    md += (f'Of the forty, {valid} are valid and {40 - valid} are not. Two kinds of "yes" are traps: `print`, `len` and '
           '`input` are valid names, but using one hides the built-in function for the rest of the program; and '
           '`For`, `Class`, `true` and `none` are valid because Python is case-sensitive.\n\n')
    md += class_xi(6, 'Class XI: Chapter 6', 'Its sections 6.4 to 6.6 teach the character set, the five kinds of token and '
                   'the rules for names, with the token explorer and the identifier checker to try your own lines.')
    md += from_xi('1.2')
    write('more-1-2-tokens.md', md)


# ------------------------------------------------------------------ 1.3 Data types, input and output
TYPES = [('int', '499'), ('float', '9.5'), ('complex', '3+2j'), ('bool', 'True'), ('str', '"M"'),
         ('list', '["Shirt", "Cap"]'), ('tuple', '(38, 40)'), ('dict', '{"Cap": 5}'), ('NoneType', 'None')]
PRINTS = [
    'print("Shirt", 499)', 'print("Shirt", 499, sep="")', 'print("Shirt", 499, sep="-")', 'print("Shirt", 499, sep=" | ")',
    'print("Total", end=": ")\nprint(698)', 'print("A", "B", "C", sep="")', 'print("A", "B", "C", sep=", ")',
    'print("Cap", end="")\nprint("!")', 'print(1, 2, 3, sep="\\n")', 'print()', 'print("Ab" * 2, "C", sep="#", end="!")\nprint()',
    'print("x", end="\\n\\n")\nprint("y")', 'print("Price:", 499, "Qty:", 2)', 'print("Price:" + str(499))',
    'print(10, 20, sep="", end="0")\nprint()', 'print("M", "L", end="-", sep="+")\nprint("XL")',
    'print(*["S", "M", "L"])', 'print(*["S", "M", "L"], sep="/")', 'print("Hi", "Riya", sep="")', 'print("", "a")',
]


def page_13():
    md = head('Online for 1.3: data types, input and output', 'section 1.3', 'The book has the table of types and one '
              'program for `sep` and `end`; this page tries every type with `type()` and four operations, and works '
              'out twenty `print()` lines')
    md += explained('The types')
    md += ('Each type of the book\'s table, with what `type()` shows and what four common operations do with a value of '
           'that type. An entry `TypeError` means Python refuses: that type does not support the operation. Every cell '
           'was made by running Python.\n\n')
    rows = []
    for t, v in TYPES:
        res = evals('', [f'type({v})', f'{v} + {v}', f'{v} * 2', f'len({v})'])
        cells = [r[1] if r[0] == 'value' else r[1].split(':')[0] for r in res]
        ok(cells[0] == f"<class '{t}'>", (t, cells))
        rows.append([c(v), c(cells[0]), c(cells[1]), c(cells[2]), c(cells[3])])
    md += table(['Value', '`type()`', 'value `+` value', 'value `* 2`', '`len()`'], rows)
    md += ('**What to notice.** `+` and `* 2` mean different things for different types: they add numbers, but join '
           'and repeat strings, lists and tuples. `len()` works only on a collection or a string. `True + True` is 2: a '
           '`bool` is a kind of `int`. `None` supports none of the four: it is a value that means "no value".\n\n')
    md += explained('`sep` and `end`')
    md += ('Twenty `print()` lines. Work out each screen first, writing ␣ for a space and ↵ for a new line, as the book\'s '
           'figure does; then open the answer. A `print()` puts `sep` (a space, unless you say otherwise) **between** '
           'the items and `end` (a new line, unless you say otherwise) **after** the last.\n\n')
    for k, src in enumerate(PRINTS, 1):
        prog, body = shown(src + '\n', error='')
        vis = body if body.strip() else '(an empty line)'
        md += f'**{k}.**\n\n```python\n{src}\n```\n\n' + fold(out_box(vis) + '\n' + 'With the spaces and new lines shown: `'
                                                             + run_visible(src) + '`\n')
    md += class_xi(7, 'Class XI: Chapter 7', 'It teaches every type, `print()` with `sep` and `end`, `input()` and the '
                   'conversions, with the type detective to try your own values.')
    md += from_xi('1.3')
    write('more-1-3-types-input-output.md', md)


def run_visible(src):
    """The exact characters printed, with ␣ for a space and ↵ for a new line."""
    from ch01_common import run
    out = run(src + '\n')
    return out.replace(' ', '␣').replace('\n', '↵')


# ------------------------------------------------------------------ 1.4 Names and objects
N14 = [('two-names', 'Two names for one list'), ('new-price', 'A new price, a new object'),
       ('string-immutable', 'A string is immutable'), ('new-string', 'Make a new string instead'),
       ('is-and-eq', 'is and =='), ('copy', 'A copy')]
MUT = [  # type, a value, a line that tries to change it in place
    ('int', 'n = 499', 'n[0] = 5'), ('float', 'x = 9.5', 'x[0] = 1'), ('bool', 'b = True', 'b[0] = False'),
    ('str', 's = "Cap"', 's[0] = "c"'), ('tuple', 't = (38, 40)', 't[0] = 36'), ('list', 'cart = ["Shirt", "Cap"]',
                                                                               'cart[0] = "Jeans"'),
    ('dict', 'stock = {"Cap": 5}', 'stock["Cap"] = 7'), ('NoneType', 'v = None', 'v[0] = 1')]


def page_14():
    md = head('Online for 1.4: names and objects', 'section 1.4', 'The book draws two programs as labels and sheets; '
              'this page draws every program of the section one line at a time, tries every type for a change in '
              'place, and goes on to identity')
    md += explained('Names and objects')
    md += ('Each program of the section, one panel for each line that names or changes something. A **tag** is a name; '
           'a **sheet** of paper is a list (it can be written on); a **laminated card** is any other value (it cannot). '
           'An object with an orange edge was made or changed by that line. Every panel was drawn from the objects '
           'Python itself made, so two tags on one object really are two names for one object.\n\n')
    for key, label in N14:
        src = block(label)
        prog, _ = shown(src, title=label)
        name, st = F.names(key, src)
        md += f'### {label}\n\n' + prog + fig(name, f'{label}: names and objects', f'{label}, line by line.')
        if key == 'two-names':
            ok(st[1][1]['cart'][0] == st[1][1]['shared_cart'][0])
        if key == 'new-price':
            ok(st[-1][1]['price'][0] != st[-1][1]['old_price'][0])
        if key == 'string-immutable':
            ok(st[-1][2] and st[-1][2].startswith('TypeError'), st[-1])
        if key == 'copy':
            ok(st[1][1]['cart'][0] != st[1][1]['saved'][0])
    md += explained('Mutable or immutable?')
    md += ('Each type of the book\'s table, given a value and then a line that tries to change that value **in '
           'place**. A mutable type accepts the change; an immutable one stops with a `TypeError`, and its message names '
           'the type. Every message is Python\'s own.\n\n')
    rows = []
    for t, setup, change in MUT:
        from ch01_pagekit import screen_of
        _, msg = screen_of(setup + '\n' + change + '\n')
        mutable = msg == ''
        ok(mutable == (t in ('list', 'dict')), (t, msg))
        rows.append([f'`{t}`', c(setup), c(change), 'yes: changed in place' if mutable else c(msg)])
    md += table(['Type', 'The value', 'The change', 'Mutable?'], rows)
    md += ('Only the list and the dictionary of the syllabus are mutable. A line such as `n = n + 1` does not change '
           'the number: it makes a **new** number and moves the tag (the second program above).\n\n')
    idsrc = ('# identity: is it the same object?\ncart = ["Shirt", "Jeans"]\nshared_cart = cart\n'
             'other_cart = ["Shirt", "Jeans"]\nprint(id(cart) == id(shared_cart))\nprint(id(cart) == id(other_cart))\n'
             'print(cart is shared_cart, cart is other_cart)\n')
    p1, b1 = shown(idsrc, expect='True\nFalse\nTrue False')
    md += know_more('Identity and `id()`', (
        'Every object has an **identity**, a number that Python gives it when it is made and that does not change while '
        'the object exists. The built-in function `id()` gives that number. The number itself means nothing to you: it '
        'is different on every run and on every computer (it is in fact where the object is kept in memory), which is '
        'why this book never prints one. What matters is whether two numbers are **equal**: then the two names are '
        'tied to one object, and that is exactly what `is` asks.\n\n' + p1 +
        '`a is b` is the same question as `id(a) == id(b)`. When the object is gone (no name is tied to it), its number '
        'may be given to a new object.'))
    small = ('# small numbers and short strings may be shared\na = 5\nb = int("5")\nprint(a is b)\n'
             'c = 1000\nd = int("1000")\nprint(c is d, c == d)\n')
    p2, b2 = shown(small, expect='True\nFalse True')
    md += know_more('`is` with numbers and strings', (
        'Python keeps one object for each small whole number from −5 to 256, and gives it to every name that needs '
        'that value: so `a is b` is `True` for two names of 5, even when one 5 was made by `int("5")`. A larger number '
        'made while the program runs is a new object each time, and `is` gives `False` though the values are equal:\n\n'
        + p2 + 'Short strings made of letters are often shared in the same way. None of this is a rule of the language: '
        'it is a saving that this version of Python makes, and another version may not. So `is` is never the way to '
        'compare two values: use `==`. Keep `is` for `None` (`if v is None:`), because there is only one `None`.'))
    md += from_xi('1.4')
    write('more-1-4-names-and-objects.md', md)


# ------------------------------------------------------------------ 1.5 Type conversion
IMPLICIT = [  # (expression, how: I implicit, E explicit, N none, and why)
    ('2 + 0.5', 'I', 'the `int` 2 becomes the `float` 2.0'), ('10 / 2', 'N', '`/` always gives a `float`, even for two `int`s'),
    ('7 * 1.0', 'I', 'the `int` 7 becomes 7.0'), ('True + 2', 'I', 'the `bool` `True` counts as the `int` 1'),
    ('True + True', 'I', 'both `bool`s count as 1'), ('3 + 4', 'N', 'two `int`s give an `int`'),
    ('9 // 2', 'N', 'two `int`s give an `int`'), ('9.0 // 2', 'I', 'the 2 becomes 2.0: `//` with a `float` gives a `float`'),
    ('7 % 2.0', 'I', 'the 7 becomes 7.0'), ('2 ** 3', 'N', 'two `int`s, a positive power: an `int`'),
    ('2 ** -1', 'N', 'a negative power of an `int` gives a `float`'), ('2 ** 0.5', 'I', 'the 2 becomes 2.0'),
    ('4 ** 0.5', 'I', 'the 4 becomes 4.0: the square root, a `float` even when it is whole'),
    ('1 + 2j', 'I', 'the `int` 1 becomes the `complex` (1+0j)'), ('0.1 + 0.2', 'N', 'two `float`s (and not exactly 0.3)'),
    ('False * 10', 'I', 'the `bool` `False` counts as 0'), ('3 * "ab"', 'N', 'an `int` and a `str`: the string is repeated'),
    ('5 > 3', 'N', 'a comparison gives a `bool`'), ('5 > 3.0', 'I', 'the 5 is compared as 5.0; the answer is a `bool`'),
    ('"5" + "3"', 'N', 'two strings are joined, not added'), ('int("5") + 3', 'E', '`int()` turns the string into 5'),
    ('float(3)', 'E', '`float()` asks for a `float`'), ('int(7.9)', 'E', '`int()` drops the part after the point'),
    ('str(7) + "-"', 'E', '`str()` turns 7 into "7", so the strings can be joined'),
    ('bool(0.0)', 'E', '`bool()` of zero is `False`'), ('round(7.5)', 'N', '`round()` of a `float` gives an `int`'),
    ('abs(-4)', 'N', 'the size of an `int` is an `int`'), ('abs(-4.0)', 'N', 'the size of a `float` is a `float`'),
    ('6 / 3 == 2', 'I', '`6 / 3` is 2.0, and 2 is compared as 2.0: equal'),
    ('1 + True * 2.0', 'I', '`True` counts as 1, then 1 becomes 1.0'),
]
HOW = {'I': 'Implicit', 'E': 'Explicit', 'N': 'No conversion'}
FAILS = [('int("3.5")', 'a decimal string is not a whole number'), ('int("")', 'an empty string is no number'),
         ('int("12a")', 'letters in the string'), ('float("abc")', 'no number in the string'),
         ('int("one")', 'a word, not digits'), ('7 + "-"', 'no implicit conversion of a number to a string'),
         ('"Total " + 499', 'the same, the other way round'), ('int([1, 2])', 'a list has no single number'),
         ('int(None)', '`None` is no number'), ('"5" * "3"', 'a string can be repeated only by an `int`'),
         ('"Ab" * 2.0', 'repeat by a `float`?'), ('len(499)', 'a number has no length')]


def page_15():
    md = head('Online for 1.5: type conversion', 'section 1.5', 'The book has two programs and a table of conversions; '
              'this page gives thirty expressions to sort into implicit and explicit, and every conversion that fails, '
              'with Python\'s message')
    md += explained('Implicit or explicit?')
    md += ('Thirty expressions. For each, say the type of the answer, and whether a conversion happened by itself '
           '(**implicit**: Python turns an `int` or a `bool` into a `float` or a `complex` to match the other operand) or '
           'was asked for by a function (**explicit**: `int()`, `float()`, `str()`, `bool()`). Then open the answer. Each '
           'answer was made by Python.\n\n')
    ok(len(IMPLICIT) == 30 and {h for _, h, _ in IMPLICIT} == set('IEN'))
    res = evals('', [e for e, _, _ in IMPLICIT])
    for k, ((e, how, why), (kind, v)) in enumerate(zip(IMPLICIT, res), 1):
        ok(kind == 'value', e)
        t = type(eval(e)).__name__
        ok((how == 'E') == any(f in e for f in ('int(', 'float(', 'str(', 'bool(')), e)
        md += f'**{k}.** `{e}`\n\n' + fold(f'`{v}`, a `{t}`. **{HOW[how]}:** {why}.\n')
    md += explained('Conversions that fail')
    md += ('Every conversion of this kind stops with an error. Read the last line of each message: its first word '
           'names the error, and the rest says what Python could not do. A `ValueError` means the type was right but the '
           'value was not (a string that holds no whole number); a `TypeError` means the type itself was wrong.\n\n')
    rows = []
    for e, why in FAILS:
        (kind, msg), = evals('', [e])
        ok(kind == 'error', e)
        rows.append([c(e), c(msg), why])
    ok(sum(r[1].startswith('`ValueError') for r in rows) == 5, [r[1] for r in rows])
    md += table(['Expression', 'Python stops with', 'Why'], rows)
    md += class_xi('7.9', 'Class XI: Chapter 7, section 7.9', 'The whole of section 7.9, with more conversions and the '
                   'questions of that chapter.')
    md += from_xi('1.5')
    write('more-1-5-type-conversion.md', md)


if __name__ == '__main__':
    page_12()
    page_13()
    page_14()
    page_15()
    print(checks[0], 'checks passed')
