"""Chapter 3 Functions, online pages for sections 3.9 to 3.11 (27 Dec 2026; online plan v1, O3-1 to O3-9 approved).
Run:  py -3.12 tools/ch03_pages_c.py   (from the repository folder). Every program is run, every number asserted."""
import ch03_figures as F
from ch03_common import checks
from ch03_flow import has_control
from ch03_pagekit import (book_fig, flows_here, flow_in_fold, block, c, code, explained, fig, head, know_more, lined, ok, out_box, run, screen_of, see,
                          shown, table, write)


def sheet(lines, tags, new=()):
    return {'kind': 'sheet', 'lines': list(lines), 'tags': tags, 'new': tuple(new)}


def card(value, tags, faded=False):
    return {'kind': 'card', 'value': value, 'tags': tags, 'faded': faded}


BIN = lambda v: {'bin': True, 'value': v}   # noqa: E731
M, D = False, True     # a tag of Meera's (the caller, blue) or of Dev's (the function, orange)


# ------------------------------------------------------------------ 3.9
def page_39():
    md = head('Online for 3.9: passing lists and dictionaries', 'section 3.9',
              'The book draws the sheet and the card for a list and a number; this page draws them for every program of '
              'the section, sorts ten lines into "change" and "assign", and shows copies and the words "call by value" '
              'and "call by reference".')
    md += explained('The sheet and the card')
    md += ('A list or a dictionary is a **sheet**: it can be written on. A number, a string or a tuple is a laminated '
           '**card**: it cannot. Blue labels are Meera\'s (the caller\'s names), orange labels Dev\'s (the '
           'function\'s parameters).\n\n')

    out = run(block('A number'))
    ok(out == 'Inside: 1350\nNot kept: 1500\nInside: 1350\nKept: 1350\n', out)
    F.strip_fig('c03-strip-number-1.png', [
        {'head': '1. Meera hands it over', 'things': [card('1500', [('price', M), ('amount', D)])],
         'cap': ('sale(price):', 'one card, two labels')},
        {'head': '2. Dev works', 'things': [card('1500', [('price', M)]), card('1350', [('amount', D)])],
         'cap': ('amount = ... makes a', 'new card')},
        {'head': '3. The job ends', 'things': [card('1500', [('price', M)]), card('1350', [])],
         'cap': ('return hands 1350 back;', 'amount is peeled off')},
        {'head': '4. What Meera has', 'things': [card('1500', [('price', M)]), BIN('1350')],
         'cap': ('nobody keeps 1350:', 'price is still 1500')}], 'A number: line 7, sale(price)')
    F.strip_fig('c03-strip-number-2.png', [
        {'head': '1. Meera hands it over', 'things': [card('1500', [('price', M), ('amount', D)])],
         'cap': ('price = sale(price):', 'one card, two labels')},
        {'head': '2. Dev works', 'things': [card('1500', [('price', M)]), card('1350', [('amount', D)])],
         'cap': ('a new card for amount', '')},
        {'head': '3. The job ends', 'things': [card('1500', [('price', M)]), card('1350', [])],
         'cap': ('return hands 1350 back', '')},
        {'head': '4. What Meera has', 'things': [card('1500', []), card('1350', [('price', M)])],
         'cap': ('= moves price to 1350;', 'the old card is lost')}], 'A number: line 9, price = sale(price)')
    md += '### A number\n\n' + lined(block('A number')) + '\n' + out_box(out) + '\n'
    md += fig('c03-strip-number-1.png', 'A number passed, the result not kept', 'Line 7: the new card comes back, '
              'but no label is put on it, so it is lost.')
    md += fig('c03-strip-number-2.png', 'A number passed, the result kept', 'Line 9: `=` puts Meera\'s label on the '
              'new card. The old card, 1500, now has no label.')

    out = run(block('A list'))
    ok(out == "['T-shirt', 'Jeans', 'Cap']\n", out)
    F.strip_fig('c03-strip-list.png', [
        {'head': '1. Meera hands it over', 'things': [sheet(['T-shirt'], [('riya', M), ('cart', D)])],
         'cap': ('add_item(riya, "Jeans"):', 'one sheet, two labels')},
        {'head': '2. Dev works', 'things': [sheet(['T-shirt', 'Jeans'], [('riya', M), ('cart', D)], ['Jeans'])],
         'cap': ('cart.append(item)', 'writes on the sheet')},
        {'head': '3. The job ends', 'things': [sheet(['T-shirt', 'Jeans'], [('riya', M)])],
         'cap': ('cart is peeled off;', 'the writing stays')},
        {'head': '4. The second call', 'things': [sheet(['T-shirt', 'Jeans', 'Cap'], [('riya', M)], ['Cap'])],
         'cap': ('add_item(riya, "Cap")', 'writes on it again')}], 'A list: two calls, one sheet')
    md += '### A list\n\n' + lined(block('A list')) + '\n' + out_box(out) + '\n'
    md += fig('c03-strip-list.png', 'A list passed to a function', 'Both calls write on Meera\'s own sheet: no '
              '`return` is needed for her to see the change.')

    out = run(block('Passing a copy'))
    ok(out == "['T-shirt']\n", out)
    F.strip_fig('c03-strip-copy.png', [
        {'head': '1. The copy is made', 'things': [sheet(['T-shirt'], [('riya', M)]), sheet(['T-shirt'], [('cart', D)])],
         'cap': ('riya.copy(): a new sheet;', 'Dev gets only that')},
        {'head': '2. Dev works', 'things': [sheet(['T-shirt'], [('riya', M)]),
                                            sheet(['T-shirt', 'Cap'], [('cart', D)], ['Cap'])],
         'cap': ('he writes on the copy', '')},
        {'head': '3. The job ends', 'things': [sheet(['T-shirt'], [('riya', M)]), sheet(['T-shirt', 'Cap'], [])],
         'cap': ('cart is peeled off', '')},
        {'head': '4. What Meera has', 'things': [sheet(['T-shirt'], [('riya', M)]), BIN('copy')],
         'cap': ('her sheet is unchanged;', 'the copy is lost')}], 'Passing a copy')
    md += '### Passing a copy\n\n' + lined(block('Passing a copy')) + '\n' + out_box(out) + '\n'
    md += fig('c03-strip-copy.png', 'A copy passed to a function', 'Meera hands over a copy; her own sheet never '
              'reaches Dev.')

    out = run(block('Assignment or change'))
    ok(out == "Inside: ['Shirt', 'Jeans', 'Belt']\nOutside: ['Shirt', 'Jeans']\n", out)
    F.strip_fig('c03-strip-assign.png', [
        {'head': '1. Meera hands it over', 'things': [sheet(['Cap', 'Jeans'], [('items', M), ('L', D)])],
         'cap': ('change(items):', 'one sheet, two labels')},
        {'head': '2. L[0] = "Shirt"', 'things': [sheet(['Shirt', 'Jeans'], [('items', M), ('L', D)], ['Shirt'])],
         'cap': ('a change: written on', 'the shared sheet')},
        {'head': '3. L = L + ["Belt"]', 'things': [sheet(['Shirt', 'Jeans'], [('items', M)]),
                                                  sheet(['Shirt', 'Jeans', 'Belt'], [('L', D)], ['Belt'])],
         'cap': ('an assignment: a new', 'sheet, and L moves to it')},
        {'head': '4. What Meera has', 'things': [sheet(['Shirt', 'Jeans'], [('items', M)]), BIN('Belt')],
         'cap': ('Shirt, yes; Belt, no', '')}], 'Assignment or change')
    md += '### Assignment or change\n\n' + lined(block('Assignment or change')) + '\n' + out_box(out) + '\n'
    md += fig('c03-strip-assign.png', 'A change and an assignment in one function', 'Line 3 writes on the shared '
              'sheet; line 4 starts a new sheet that only Dev\'s label is on.')

    out = run(block('A dictionary'))
    ok(out == "{'Cap': 15, 'Belt': 4}\n", out)
    F.strip_fig('c03-strip-dict.png', [
        {'head': '1. Meera hands it over', 'things': [sheet(['Cap: 5'], [('shop', M), ('stock', D)])],
         'cap': ('restock(shop, "Cap", 10)', '')},
        {'head': '2. Dev works', 'things': [sheet(['Cap: 15'], [('shop', M), ('stock', D)], ['Cap: 15'])],
         'cap': ('stock[item] = ...', 'changes the entry')},
        {'head': '3. The second call', 'things': [sheet(['Cap: 15', 'Belt: 4'], [('shop', M), ('stock', D)],
                                                        ['Belt: 4'])],
         'cap': ('restock(shop, "Belt", 4)', 'adds an entry')},
        {'head': '4. What Meera has', 'things': [sheet(['Cap: 15', 'Belt: 4'], [('shop', M)])],
         'cap': ('print(shop) shows both', '')}], 'A dictionary')
    md += '### A dictionary\n\n' + lined(block('A dictionary')) + '\n' + out_box(out) + '\n'
    md += fig('c03-strip-dict.png', 'A dictionary passed to a function', 'A dictionary is a sheet too: both calls '
              'write on Meera\'s own.')

    md += explained('Change or assign?')
    md += book_fig('c03-change-assign-v11.png', 'change(items) step by step',
                   'In the book, section 3.9: `L[0] = "Shirt"` writes on the shared sheet; `L = L + ["Belt"]` makes a new sheet, and only `L` moves to it.')
    lines = ['L.append(4)', 'L[0] = 9', 'L = L + [4]', 'L += [4]', 'L.extend([4])', 'L.sort()', 'L = sorted(L)',
             'del L[0]', 'L = []', 'L.clear()']
    rows, kinds = [], []
    for ln in lines:
        src = f'def f(L):\n    {ln}\nM = [3, 1, 2]\nf(M)\nprint(M)\n'
        after = run(src).strip()
        changed = after != '[3, 1, 2]'
        kinds.append(changed)
        rows.append([c(ln), 'changes the list' if changed else 'assigns a new list to `L`', c(after)])
    ok(kinds == [True, True, False, True, True, True, False, True, False, True], kinds)
    md += ('Each line below was the whole body of `def f(L):`, called as `f(M)` with `M = [3, 1, 2]`; the last column '
           'is what `print(M)` showed after the call.\n\n')
    md += table(['The line in the body', 'What it does', '`M` after the call'], rows)
    md += ('Two pairs of lines catch almost everyone. `L += [4]` **changes** the list, although it looks like an assignment: '
           'for a list, `+=` means "extend this list in place". But `L = L + [4]` makes a new list. And `L = sorted(L)` '
           'makes a new sorted list, while `L.sort()` sorts the shared one. Ask of every line: is there a method or a '
           'position (`L.`, `L[...] =`, `del L[...]`), or `+=` on a list? Then the caller sees it. Is it `L = …`? Then '
           'only the function sees it.\n\n')
    cp, _ = shown('# three ways to copy a list, and a dictionary\nriya = ["T-shirt"]\ncopy1 = riya[:]\n'
                  'copy2 = riya.copy()\ncopy3 = list(riya)\ncopy1.append("Cap")\ncopy2.append("Belt")\n'
                  'print(riya, copy1, copy2, copy3)\nstock = {"Cap": 5}\nkept = stock.copy()\nkept["Cap"] = 0\n'
                  'print(stock, kept)\n',
                  expect="['T-shirt'] ['T-shirt', 'Cap'] ['T-shirt', 'Belt'] ['T-shirt']\n{'Cap': 5} {'Cap': 0}")
    deep, _ = shown('# a cart of [item, quantity] lists, copied\ndef double_first(cart):\n    cart[0][1] = cart[0][1] * 2\n'
                    'riya = [["Cap", 1], ["Belt", 2]]\ndouble_first(riya.copy())\nprint(riya)\n',
                    expect="[['Cap', 2], ['Belt', 2]]")
    md += know_more('Passing a copy',
                    '`f(M[:])`, `f(M.copy())` and `f(list(M))` all hand the function a **new** list with the same '
                    'items. A dictionary has `copy()` too.\n\n' + cp +
                    'A copy is **one level deep**. If the items are lists themselves, the copy is a new outer sheet '
                    'with the **same** inner sheets on it, and a change to an inner list is seen by both:\n\n' + deep +
                    'The copy protected the outer list, but not the inner `["Cap", 1]`. This is not in the syllabus; '
                    'it is here so that the result does not surprise you in your project.')
    same, _ = shown('# does the function get the object itself, or a copy?\ndef check_cart(cart):\n'
                    '    print("the same list:", cart is riya)\ndef check_price(amount):\n'
                    '    print("the same number:", amount is price)\nriya = ["T-shirt"]\nprice = 1500\n'
                    'check_cart(riya)\ncheck_cart(riya.copy())\ncheck_price(price)\n',
                    expect='the same list: True\nthe same list: False\nthe same number: True')
    md += know_more('Call by value and call by reference',
                    'Other languages have two ways of passing an argument. **Call by value**: the function gets a copy '
                    'of the value, and nothing it does can reach the caller\'s variable; C passes numbers this way. '
                    '**Call by reference**: the parameter is a second name for the caller\'s variable itself, so even '
                    'an assignment to it changes the caller\'s variable; C++ does this for a parameter written with '
                    '`&`.\n\nPython does neither exactly. It hands the function **the object itself**, always, for a '
                    'number as for a list. `is` asks whether two names refer to the same object:\n\n' + same +
                    'So the number was not copied either. The difference you see comes from the object: a list can be '
                    'changed in place, so the caller sees the change; a number cannot, so the function can only make '
                    'a new number and move its own name to it. An assignment to a parameter never reaches the caller, '
                    'which is unlike call by reference. Some books call Python\'s way **call by object reference**. If '
                    'an answer must use the old words: a list or dictionary *behaves like* call by reference, and a '
                    'number, string or tuple *behaves like* call by value.')
    md += flows_here('more-3-9-lists-and-dictionaries.md')
    write('more-3-9-lists-and-dictionaries.md', md)


# ------------------------------------------------------------------ 3.10
def page_310():
    store = block('store.py')
    checkout = block('checkout.py')
    md = head('Online for 3.10: modules of your own', 'section 3.10',
              'The book has `store.py` and `checkout.py`; this page runs them, shows `__name__` at work, and compares '
              'the ways of importing.')
    md += explained("The store's module")
    md += book_fig('c03-two-files-v11.png', 'store.py and checkout.py in one folder',
                   'In the book, section 3.10: each call `store.name()` in `checkout.py` runs that function of `store.py`; the program prints `Pay 769`.')
    md += ('Save the two files in **one folder**. The first only defines; running it prints nothing.\n\n')
    md += f'```python linenums="1" title="store.py"\n{store.rstrip()}\n```\n\n'
    body, msg = screen_of(store)
    ok(body == '' and msg == '')
    md += 'Running `store.py` itself: the screen stays empty, because a module of definitions only remembers them.\n\n'
    cb, out = shown(checkout, files={'store.py': store}, expect='Pay 769', title='checkout.py')
    md += cb
    md += ('Running `checkout.py`: line 2 runs `store.py` once, and its two functions become `store.discount` and '
           '`store.delivery`. 800 − 80 = 720, which is ₹999 or less, so ₹49 is added: 769.\n\n')
    ok(800 - 800 * 10 // 100 + 49 == 769)
    md += explained('`__name__`')
    store_t = ('"""The store\'s checkout functions, with their tests."""\ndef discount(amount, rate=10):\n'
               '    return amount * rate // 100\nprint("store.py: __name__ is", __name__)\n'
               'if __name__ == "__main__":\n    # the tests: run only when store.py is run itself\n'
               '    print(discount(1500) == 150)\n    print(discount(1500, 20) == 300)\n')
    alone, _ = shown(store_t, expect='store.py: __name__ is __main__\nTrue\nTrue', title='store.py, run itself')
    user = 'import store\nprint("checkout:", store.discount(800))\n'
    imp, _ = shown(user, files={'store.py': store_t}, expect='store.py: __name__ is store\ncheckout: 80',
                   title='checkout.py, which imports it')
    md += ('Every file that Python runs has a name `__name__`. When the file is **run itself**, `__name__` is '
           '`"__main__"`; when it is **imported**, `__name__` is the module\'s own name, here `"store"`.\n\n')
    md += alone + imp
    md += ('Run itself, `store.py` runs its tests. Imported, it does not: the test of line 5 is false, so the tests stay '
           'out of the way of the program that uses the module. (A real module would not print its `__name__`; line 4 '
           'is here only to show it.)\n\n')
    md += explained('`import` or `from … import`?')
    forms = [('import store', 'store.discount(800)', 'the module\'s name and a dot, always'),
             ('import store as s', 's.discount(800)', 'a shorter name for the module'),
             ('from store import discount', 'discount(800)', 'only the names listed come in, without the dot'),
             ('from store import *', 'discount(800), delivery(800)', 'every name comes in; it may hide a name of your own')]
    rows = []
    for imp_line, call, note in forms:
        prog = f'{imp_line}\nprint({call})\n'
        out = run(prog, files={'store.py': store}).strip()
        rows.append([c(imp_line), c(call), c(out), note])
    ok([r[2] for r in rows] == ['`80`', '`80`', '`80`', '`80 49`'], rows)
    md += 'Class XI, Chapter 16, gave four forms of `import`. With the store\'s module:\n\n'
    md += table(['The import', 'The call', 'Gives', 'Note'], rows)
    nm, _ = shown('import store\nprint(discount(800))\n', files={'store.py': store}, error='NameError')
    md += ('After `import store`, the name `discount` alone is not known; only `store.discount` is:\n\n' + nm)
    md += ('For your report file, `import store` is the clearest: every call says which file its function comes '
           'from.\n')
    md += flows_here('more-3-10-modules.md')
    write('more-3-10-modules.md', md)


# ------------------------------------------------------------------ 3.11: twenty papers' functions
TWENTY = [
    ('Long names in capitals', 'CBSE sample paper 2023–24',
     'A dictionary holds the store\'s product codes as keys and the product names as values. Write a function '
     '`show_long(products)` that displays, in capital letters, the names that are longer than 5 characters.',
     'def show_long(products):\n    """Display in capitals the names longer than 5 characters."""\n'
     '    for code in products:\n        name = products[code]\n        if len(name) > 5:\n'
     '            print(name.upper())\nproducts = {101: "Cap", 102: "Jacket", 103: "Socks", 104: "Sweatshirt"}\n'
     'show_long(products)\n', 'JACKET\nSWEATSHIRT'),
    ('The lengths of the words', 'CBSE sample paper 2023–24',
     'Write a function `lengths(text)` that returns a tuple of the lengths of the words of a string.',
     'def lengths(text):\n    """A tuple of the lengths of the words of text."""\n    result = []\n'
     '    for word in text.split():\n        result.append(len(word))\n    return tuple(result)  # a list made into a tuple\n'
     'print(lengths("Cotton shirt with long sleeves"))\n', '(6, 5, 4, 4, 7)'),
    ('Remove a code, or say it is missing', 'CBSE sample paper 2025–26',
     'Write a function `remove_code(codes, code)` that removes `code` from the list `codes` if it is there, and '
     'otherwise displays "Code not found".',
     'def remove_code(codes, code):\n    """Remove code from the list, or report that it is missing."""\n'
     '    if code in codes:\n        codes.remove(code)  # changes the caller\'s list\n    else:\n'
     '        print("Code not found")\ncodes = [101, 102, 103]\nremove_code(codes, 102)\nremove_code(codes, 109)\n'
     'print(codes)\n', 'Code not found\n[101, 103]'),
    ('Add a customer to a dictionary', 'CBSE sample paper 2025–26',
     'Write a function `add_customer(phones, name, number)` that adds the name and the phone number to the dictionary '
     '`phones` and then displays the dictionary.',
     'def add_customer(phones, name, number):\n    """Add name: number to the dictionary and display it."""\n'
     '    phones[name] = number  # changes the caller\'s dictionary\n    print(phones)\n'
     'phones = {"Riya": "98100 11111"}\nadd_customer(phones, "Aman", "98100 22222")\n',
     "{'Riya': '98100 11111', 'Aman': '98100 22222'}"),
    ('A new list in capitals', 'CBSE sample paper 2026–27',
     'Write a function `upper_codes(codes)` that takes a list of strings and returns a new list with every string '
     'in capital letters. The list given must not change.',
     'def upper_codes(codes):\n    """A new list of the codes in capitals."""\n    result = []\n'
     '    for code in codes:\n        result.append(code.upper())\n    return result\ncodes = ["ts-01", "jn-07"]\n'
     'print(upper_codes(codes))\nprint(codes)\n', "['TS-01', 'JN-07']\n['ts-01', 'jn-07']"),
    ('Add up the sales', 'CBSE sample paper 2026–27',
     'A list holds each day\'s change in stock: positive for shirts received, negative for shirts sold. Write a '
     'function `total_sold(changes)` that displays how many shirts were sold in all.',
     'def total_sold(changes):\n    """Display the total of the sales (the negative changes)."""\n    sold = 0\n'
     '    for change in changes:\n        if change < 0:\n            sold = sold - change  # -(-5) adds 5\n'
     '    print("Sold:", sold)\ntotal_sold([10, -5, 20, -3, 7])\n', 'Sold: 8'),
    ('The average price', 'CBSE sample paper 2026–27',
     'Write a function `avg_price(prices)` that adds up the prices in a list and displays the average price.',
     'def avg_price(prices):\n    """Display the average of the prices."""\n    total = 0\n    for price in prices:\n'
     '        total = total + price\n    print("Average:", total / len(prices))\navg_price([499, 1299, 299, 799])\n',
     'Average: 724.0'),
    ('Pairs with both numbers odd', 'CBSE sample paper 2026–27',
     'Write a function `count_odd_pairs(pairs)` that returns how many pairs `(a, b)` of a tuple of pairs have both '
     'numbers odd.',
     'def count_odd_pairs(pairs):\n    """The number of pairs in which both numbers are odd."""\n    count = 0\n'
     '    for a, b in pairs:  # unpack each pair\n        if a % 2 == 1 and b % 2 == 1:\n            count = count + 1\n'
     '    return count\nprint(count_odd_pairs(((3, 5), (4, 7), (9, 1), (2, 2))))\n', '2'),
    ('Hide every nth character', 'CBSE 2024',
     'Write a function `mask(code, n)` that returns the string with every nth character replaced by `*`.',
     'def mask(code, n):\n    """code with every nth character replaced by *."""\n    result = ""\n'
     '    for i in range(len(code)):\n        if (i + 1) % n == 0:  # positions n, 2n, ... counted from 1\n'
     '            result = result + "*"\n        else:\n            result = result + code[i]\n    return result\n'
     'print(mask("SALE2026", 2))\nprint(mask("SALE2026", 3))\n', 'S*L*2*2*\nSA*E2*26'),
    ('A level for every customer', 'CBSE 2024',
     'A dictionary holds each customer\'s name as the key and a list of the amounts spent in the last three months as '
     'the value. Write a function `show_levels(spent)` that displays each name with a level: Gold for a total of '
     '10000 or more, Silver for 5000 or more, Basic otherwise.',
     'def show_levels(spent):\n    """Display each customer with a level by the total spent."""\n'
     '    for name, amounts in spent.items():\n        total = sum(amounts)\n        if total >= 10000:\n'
     '            level = "Gold"\n        elif total >= 5000:\n            level = "Silver"\n        else:\n'
     '            level = "Basic"\n        print(name, total, level)\n'
     'show_levels({"Riya": [4000, 3500, 2800], "Aman": [900, 0, 1200], "Zoya": [6000, 2500, 1500]})\n',
     'Riya 10300 Gold\nAman 2100 Basic\nZoya 10000 Gold'),
    ('Every position of a size', 'CBSE 2024 (supplementary)',
     'Write a function `show_positions(sizes, size)` that displays every position at which `size` is found in the '
     'list `sizes`, or "Not found" if it is not there.',
     'def show_positions(sizes, size):\n    """Display each position of size in the list."""\n    found = False\n'
     '    for i in range(len(sizes)):\n        if sizes[i] == size:\n            print(size, "at", i)\n'
     '            found = True\n    if not found:\n        print("Not found")\n'
     'show_positions(["M", "L", "S", "L"], "L")\nshow_positions(["M", "L"], "XL")\n', 'L at 1\nL at 3\nNot found'),
    ('Copy the round prices', 'CBSE 2024 (supplementary)',
     'Write a function `copy_round(prices)` that copies the prices that are multiples of 100 into a new list '
     '`round_prices`, and displays it.',
     'def copy_round(prices):\n    """Copy the multiples of 100 into a new list and display it."""\n'
     '    round_prices = []\n    for price in prices:\n        if price % 100 == 0:\n'
     '            round_prices.append(price)\n    print(round_prices)\ncopy_round([499, 1200, 300, 799, 2000])\n',
     '[1200, 300, 2000]'),
    ('Count the vowels', 'CBSE sample paper 2023–24',
     'Write a function `count_vowels(text)` that counts and displays the number of vowels in a string.',
     'def count_vowels(text):\n    """Display the number of vowels in text."""\n    count = 0\n    for ch in text:\n'
     '        if ch in "aeiouAEIOU":\n            count = count + 1\n    print("Vowels:", count)\n'
     'count_vowels("Our End of Season Sale")\n', 'Vowels: 9'),
    ('The words with @', 'CBSE sample paper 2024–25',
     'Write a function `show_emails(text)` that displays the words of a string that contain `@`.',
     'def show_emails(text):\n    """Display the words that contain @."""\n    for word in text.split():\n'
     '        if "@" in word:\n            print(word)\nshow_emails("Write to help@shop.in or sales@shop.in today")\n',
     'help@shop.in\nsales@shop.in'),
    ('Words longer than five', 'CBSE sample paper 2024–25',
     'Write a function `long_words(text)` that displays the words of a string longer than 5 characters.',
     'def long_words(text):\n    """Display the words longer than 5 characters."""\n    for word in text.split():\n'
     '        if len(word) > 5:\n            print(word)\nlong_words("Festive offers on cotton kurtas and denim")\n',
     'Festive\noffers\ncotton\nkurtas'),
    ('How often a word appears', 'CBSE sample paper 2025–26',
     'Write a function `count_word(text, word)` that displays the number of times `word` appears in a string as a '
     'whole word, in capitals or small letters.',
     'def count_word(text, word):\n    """Display how often word appears in text, ignoring case."""\n    count = 0\n'
     '    for w in text.split():\n        if w.lower() == word.lower():  # whole words only\n'
     '            count = count + 1\n    print(word, "appears", count, "times")\n'
     'count_word("Sale on caps and a SALE on belts but no wholesale", "sale")\n', 'sale appears 2 times'),
    ('Capitals and small letters', 'CBSE 2024',
     'Write a function `count_cases(text)` that counts and displays, separately, the capital letters and the small '
     'letters of a string.',
     'def count_cases(text):\n    """Display the numbers of capital and small letters."""\n    upper = 0\n'
     '    lower = 0\n    for ch in text:\n        if ch.isupper():\n            upper = upper + 1\n'
     '        elif ch.islower():\n            lower = lower + 1\n    print("Capitals:", upper, "Small:", lower)\n'
     'count_cases("New Arrivals at THE Store")\n', 'Capitals: 6 Small: 15'),
    ('Count the long words', 'CBSE 2024 (supplementary)',
     'Write a function `count_long(text)` that counts and returns the number of words of a string that have 5 or more '
     'characters.',
     'def count_long(text):\n    """The number of words with 5 or more characters."""\n    count = 0\n'
     '    for word in text.split():\n        if len(word) >= 5:\n            count = count + 1\n    return count\n'
     'print(count_long("Linen shirts are cool in summer"))\n', '3'),
    ('Words that start and end with a vowel', 'CBSE 2025',
     'Write a function `vowel_words(text)` that displays the words of a string that start and end with a vowel, '
     'separated by a space.',
     'def vowel_words(text):\n    """Display the words that start and end with a vowel."""\n    found = []\n'
     '    for word in text.split():\n        w = word.lower()\n        if w[0] in "aeiou" and w[-1] in "aeiou":\n'
     '            found.append(word)\n    print(" ".join(found))  # one space between the words\n'
     'vowel_words("Every item above one rupee is on sale")\n', 'above one'),
    ('Count the digits', 'CBSE 2026',
     'Write a function `count_digits(text)` that counts and returns the number of digits in a string.',
     'def count_digits(text):\n    """The number of digits in text."""\n    count = 0\n    for ch in text:\n'
     '        if ch.isdigit():\n            count = count + 1\n    return count\n'
     'print(count_digits("Order 2026 has 3 items for 1497 rupees"))\n', '9'),
]


def page_311():
    md = head('Online for 3.11: programs with functions', 'section 3.11',
              'The book has four programs; this page adds their flowcharts and three more test runs each, one problem '
              'answered both ways, and twenty functions in the shapes of the papers since 2023, with solutions.')
    md += explained('The four programs')
    tests = {
        1: ('total_received([10, -5, 20, -3, 7])', ['total_received([5, -2, 0, 8])', 'total_received([-4, -1])',
                                                    'total_received([])']),
        2: ('names = ["shirt", "denim jeans", "cap"]', ['names = ["belt"]', 'names = ["t-shirt", "JEANS"]',
                                                        'names = []']),
        3: ('items = ["shirt", "jeans", "cap", "belt"]', ['items = ["cap"]', 'items = ["socks", "tie"]', 'items = []']),
    }
    notes = {1: 'The second list has no positive number, and the third has no number at all: both give 0, because '
                '`total` starts at 0 and nothing is added.',
             2: '`capitalize()` also makes the **other** letters small: `"JEANS"` becomes `"Jeans"`. An empty list '
                'gives an empty list.',
             3: 'The empty list is the case the book warns about: `count` stays 0, and `total / count` fails. Chapter 4 '
                'shows how to catch it.'}
    for n in range(1, 5):
        src = block(f'Program {n}')
        md += f'### Program {n}\n\n' + lined(src) + '\n'
        md += fig(f'c03-flow-p{n}.png', f'Flowchart of Program {n}', f'The flowchart of Program {n}: the function '
                  'starts at its header and ends with its Return or its last box.', width=420)
        rows = []
        if n < 4:
            old, news = tests[n]
            ok(old in src)
            for new in news:
                scr, msg = screen_of(src.replace(old, new))
                rows.append([c(new), '`' + scr.replace('\n', '` · `') + '`' if scr else 'nothing'])
            md += table(['Changed line', 'The screen'], rows) + notes[n] + '\n\n'
        else:
            for typed in ('Shirt', 'cap', 'Belt'):
                scr, msg = screen_of(src, typed=(typed,))
                ok(msg == '')
                rows.append([c(typed), '`' + scr.replace('\n', '` · `') + '`'])
            md += table(['Typed', 'The screen'], rows)
            md += ('`"cap"` with a small c is not the key `"Cap"`: keys are matched exactly. To accept either, the '
                   'program could look up `name.capitalize()`.\n\n')
    p1 = [r for r in rows]
    ok(any('Not sold here' in r[1] for r in p1))

    md += explained('Return or display?')
    ret = ('# returns: the caller decides what to do with the count\ndef count_costly(prices, limit):\n'
           '    """The number of prices above limit."""\n    count = 0\n    for price in prices:\n'
           '        if price > limit:\n            count = count + 1\n    return count\n'
           'n = count_costly([499, 1299, 1999, 799], 999)\nprint("Costly items:", n)\n')
    dis = ('# displays: the function shows the count itself\ndef show_costly(prices, limit):\n'
           '    """Display the number of prices above limit."""\n    count = 0\n    for price in prices:\n'
           '        if price > limit:\n            count = count + 1\n    print("Costly items:", count)\n'
           'show_costly([499, 1299, 1999, 799], 999)\n')
    r1, _ = shown(ret, expect='Costly items: 2')
    r2, _ = shown(dis, expect='Costly items: 2')
    md += ('**The problem.** Count the prices above a limit. The papers ask it in two ways, and the two answers differ '
           'in one line.\n\n"Write a function that **returns** the number of prices above the limit":\n\n' + r1 +
           '"Write a function that **displays** the number of prices above the limit":\n\n' + r2 +
           'The screens are the same, but the functions are not. The first gives the count back, so it can be used in '
           'any way: `if count_costly(prices, 999) > 0:`. The second can only show it. If the question says '
           '"returns" and the function prints, or the other way round, that part of the marks is lost: the marking '
           'schemes give ½ mark for the `return` or the `print()`.\n\n')

    md += explained("Twenty papers' functions")
    md += ('Almost every "write a function" question of the papers since 2023 has one of a few shapes: go through a list, a '
           'string, a tuple or a dictionary; count, add up, pick out or build; then return or display. Here are twenty, '
           'each based on a question of the CBSE sample papers and board papers, rewritten in the store and solved. The '
           'questions of the book (Q23 to Q29, Q37, Programs 1 to 3) are different instances of some of the same '
           'shapes. Questions 13 to 20 are asked in the papers with a **text file**; here the text is a string, and '
           'Chapter 5 adds the lines that read it from the file.\n\n')
    for k, (title, based, problem, src, expect) in enumerate(TWENTY, 1):
        body, msg = screen_of(src)
        ok(body == expect and msg == '', (title, body))
        md += f'### {k}. {title}\n\n*Based on: {based}*\n\n{problem}\n\n'
        md += '??? success "Solution"\n\n' + ''.join('    ' + ln + '\n' if ln else '\n'
                                                     for ln in (lined(src) + '\n' + out_box(body)).split('\n')) + '\n'
        fname = src.split('(')[0].split()[-1]
        if has_control(src, fname):                                    # rule 6.33: only an if or a loop
            md += flow_in_fold(f'w{k:02d}', f'{k}. {title}')
    ok(len(TWENTY) == 20)
    md += see('see-it-function-lab.md', 'The function lab',
              'has every program of this chapter: change the arguments of a call, and see the output Python gives.')
    write('more-3-11-programs.md', md)


if __name__ == '__main__':
    page_39()
    page_310()
    page_311()
    print('smallest figure text', min(F.SMALLEST), 'pt;', checks[0], 'checks passed')
