"""Chapter 9 online: the pages of sections 9.4 and 9.5, and Draw your own layout (31 Dec 2026; online plan O9-3, O9-5 to O9-7, O9-9).
Run:  py -3.12 -X utf8 tools/ch09_pages_b.py [9.4 9.5 draw]   (from the repository folder)."""
import html
import json
import re
import sys

from ch09_cases import CASES, check, metres
from ch09_common import BEYOND, CH, MD, PICKS, SCRIPT, fig, fold, head, make, ok, pick, table, write

sys.path.insert(0, str(CH / 'tools'))
from figures_v1 import HOSPITAL, PRESS, TRUST, S  # noqa: E402  (the campuses of the printed chapter)

NOJS = '<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>'
STORE = 'https://www.example.com/shirts/blue.html'


# ------------------------------------------------------------------ 9.4
def p4():
    ok(all(x in MD for x in ('www.example.com', 'DNS server finds no number')))
    t = head('Online for 9.4: take a URL apart', '9.4', 'Cut an address into its parts, and follow a click to the page.')
    t += f'''## Interactive: take a URL apart {{#url}}

Type an address, or choose one. The page shows its parts. What you type stays in your browser; nothing is sent or stored.

<div class="c11box" id="c09-url">
{NOJS}
</div>

**What to look for:** the domain name ends at the first single slash. Everything after it is the path.

''' + fig('c09-col-url.png', 'The parts of a URL', 'Figure 9.6 of the book, in colour. The colours are the same as in the boxes above.')
    t += f'### Change one part\n\nHere is the page of the store once more: `{STORE}`. In each question one thing has been changed. What opens now?\n\n'
    O = ['another website', 'another page of this website', 'the same page']
    for i, (u, a, why) in enumerate([('https://www.example.com/shirts/red.html', O[1], 'Only the path is different. The domain name is the same, so it is the same website.'),
                                     ('https://www.example.org/shirts/blue.html', O[0], '`.org` in the place of `.com`: this is another domain name. That the path looks the same does not matter.'),
                                     ('https://www.example.com/', O[1], 'The path is gone. The web server sends the home page of the same website.'),
                                     ('http://www.example.com/shirts/blue.html', O[2], 'Only the protocol is different: HTTP, without encryption. The domain name and the path are the same. *Today many websites then change over to HTTPS by themselves.*')], 1):
        t += pick(i, f'`{u}`', O, a, why)
    t += f'''**What to remember:** a new path → another page. A new domain name → another website.

## Visualise: from the click to the page {{#click}}

Alice wants to see the blue shirt. Go through the steps with **Next**. Then do it again with a spelling mistake in the name.

<div class="c11box" id="c09-click">
{NOJS}
</div>

**What to look for:** two different computers answer. The DNS server knows only the **number**. The web server has the **page**.

''' + fold('Yes. The DNS server only looks at the **name**, and the name is right. The web server gets the request, but it has no page with this path. It answers that the page was not found.', 'And if the mistake is in the path, not in the name? Does the web server get the request?')
    t += '## HTML and XML in colour {#html-xml}\n\n' + fig('c09-col-html-xml.png', 'The same product in HTML and in XML', 'Figure 9.8 of the book, in colour. HTML shows the shirt; XML carries its data to other programs.')
    t += '## Read: the Internet of Things {#iot}\n\n' + BEYOND.format('This is for reading only. It is not in the syllabus, and none of the ten recent papers asks about it.')
    t += '''In the evening Judy is on the way home. She opens a program on her phone and switches on the light and the fan. At the door, the lock knows her phone and opens.

The light, the fan and the lock are not computers. But each of them has a small network card inside, so it can send and receive data like a computer. This is the **Internet of Things** (IoT): everyday things that are joined to a network and can be watched or controlled from far away.

You know everything that is needed for it: a **Wi-Fi card** in the thing, the **router** of the house, the **Internet**, and a **server** that passes Judy's command on.

**One question to think about:** a door lock on the Internet is useful. But what if somebody else learns the password? Things on a network need the same care as computers.

</div>
'''
    write('more-9-4-take-a-url-apart.md', t + PICKS + SCRIPT)


# ------------------------------------------------------------------ 9.5
NUM = ['i', 'ii', 'iii', 'iv', 'v']


def p5():
    check(ok)
    t = head('Online for 9.5: six more case studies', '9.5', 'The other six of the ten recent papers, rewritten with new stories and new numbers.')
    t += '''The four case studies at the end of the chapter are based on four of the ten recent papers. Here are the other six. Do each one **on paper**, with the drawing, in ten minutes. Then open the answers one by one and give yourself the marks.

**The five steps of the book:** the block with the most computers gets the server · draw a star from it · a switch in every block, a repeater on each drawn line above 100 m · optical fibre to the far office · the last part is a protocol or a type of network.

**Want to try your drawing first?** On the page [Draw your own layout](more-9-5a-draw-your-own-layout.md) you can draw the cables on the campuses of the book and see at once what happens.

## Practice: six case studies {#practice}

'''
    papers = re.findall(r'Case study · .*Based on: (.*)', MD)
    for n, c in enumerate(CASES, 1):
        ok(c['paper'] not in papers and c['story'] not in MD, c['paper'])
        t += f'### {c["name"]} {{#case-{n}}}\n\n**{n}.** {c["story"]} *(5 marks; based on {c["paper"]})*\n\n'
        t += table(['From', 'To', 'Distance'], [[a, b, f'{w} m'] for (a, b), w in c['m'].items()])
        t += table([c['place'].capitalize(), 'Computers'], [[q, k] for q, k in list(c['pcs'].items()) + c['more']])
        for k, (q, a, marks) in zip(NUM, c['parts']):
            if a.startswith('DRAW '):
                a = '![' + f'The cable layout: a star from {c["star"]}' + f'](../../assets/images/ch09/c09-col-case-{n}.png){{ width="620" }}\n\n' + a[5:]
            t += f'({k}) {q}\n\n' + fold(f'{a}\n\n*Marks:* {marks}', f'Answer ({k})')
        if c.get('note'):
            t += '!!! note "' + re.match(r'\*\*(.*?)\.?\*\* ', c['note'])[1] + '"\n\n    ' + re.sub(r'^\*\*.*?\*\* ', '', c['note']) + '\n\n'
    t += '## What the six papers show {#together}\n\n'
    t += table(['Often accepted', 'Never enough'], [['any layout that joins all the blocks', 'the name of the topology without a drawing'], ['another block for the server, if the reason is good', 'a block without a reason'],
                                                   ['"no repeater", with the reason', '"yes" or "no" alone, when the question says *why*']])
    write('more-9-5-six-case-studies.md', t)


# ------------------------------------------------------------------ Draw your own layout
CAMPUS = [('The clothing brand (9.5)', S.BRAND), ('The hospital (Q38)', HOSPITAL), ('The animal care centre (Q39)', TRUST), ('The publishing house (Q40)', PRESS), ('The college (Q41)', S.COLLEGE)]


def p6():
    data = [dict(name=n, pcs=c['pcs'], m=[[a, b, w] for (a, b), w in c['m'].items()]) for n, c in CAMPUS]
    for n, c in CAMPUS:                                          # the same numbers as in print
        for (a, b), w in c['m'].items():
            ok(re.search(rf'^\| ({a} \| {b}|{b} \| {a}) \| {w}\s+m \|\s*$', MD, re.M), (n, a, b, w))
        for q, k in c['pcs'].items():
            ok(f'| {q} | {k} |' in MD, (n, q))
    for q, s in (('Q38', 'hospital'), ('Q39', 'animal care'), ('Q40', 'publishing house'), ('Q41', 'college')):
        ok(s in re.search(rf'^\*\*{q}\.\*\* (.*)$', MD, re.M)[1])
    b = {n: c for n, c in CAMPUS}
    ok(metres(b['The hospital (Q38)'], 'Laboratory', 'Pharmacy') == 110)
    t = head('Draw your own layout', '9.5', 'Draw the cables of a campus yourself. The page tells you what your layout can do.')
    t += f'''## Draw and break {{#draw}}

These are the five campuses of the book, not drawn to scale. Every grey line is a **possible** cable. Click on the lines that you want to draw; click again to take one away.

<div class="c11box" id="c09-layout" data-campus="{html.escape(json.dumps(data, ensure_ascii=False), quote=True)}">
{NOJS}
</div>

**What to look for:** the repeater depends on **your** lines, not on the table of distances.

## Try these five {{#try}}

**1.** **The clothing brand.** Draw a star from the Store. How many metres of cable do you need, and where is the repeater?

''' + fold('60 + 80 + 130 = 270 m. The repeater is on Store – Warehouse, because this line is 130 m long.')
    t += '**2.** **The clothing brand.** Now find a layout with less cable and without a repeater.\n\n' + fold('Store – Office – Studio – Warehouse: 60 + 50 + 90 = 200 m. No line is longer than 100 m.')
    t += '**3.** Choose *Break a line* and break Store – Office in this short layout. Who loses the server? Then do the same in the star.\n\n' + fold('In the short layout all three others lose the server: Office, Studio and Warehouse. In the star only the Office loses it. The short layout is cheaper, and the star is safer.')
    t += '**4.** **The hospital.** Are the repeaters of the star needed in the shortest layout too?\n\n' + fold('No. The star has two lines above 100 m: 120 m and 110 m. The shortest layout goes over the Wards, 50 + 70 + 80 = 200 m, and its longest line is 80 m.')
    t += '**5.** **The college.** Draw **four** lines. What do you gain, and what does it cost?\n\n' + fold('Three lines are enough for four blocks. A fourth line costs more cable. But if the four lines form a ring, any one of them can break, and every block still reaches the server.')
    ok(60 + 80 + 130 == 270 and 60 + 50 + 90 == 200 and 50 + 70 + 80 == 200)
    t += '!!! tip "In the exam"\n\n    Draw the **star** from the block with the server. It is quick, it is always accepted, and you cannot forget a block.\n'
    write('more-9-5a-draw-your-own-layout.md', t + SCRIPT)


if __name__ == '__main__':
    make({'9.4': p4, '9.5': p5, 'draw': p6})
