"""Chapter 9 online: the six case studies of section 9.5 (31 Dec 2026; online plan O9-7). The parts and the marks follow the six papers that
the printed chapter does not use; story, names, numbers and words are our own. check() works out every answer from the numbers; run it alone or
let tools/ch09_pages_b.py run it.   py -3.12 -X utf8 tools/ch09_cases.py"""
import re
import sys
from itertools import combinations
from math import dist, sqrt

FIBRE = 'Optical fibre cable'
CASES = [
    dict(name='The travel magazine', paper='CBSE 2024', star='Newsroom', fibre=False, place='building',
         story='A travel magazine has its main office in Hyderabad. It opens a new division in Jaipur, 1400 km away, in three buildings: Newsroom, Photos and Archive.',
         pcs={'Newsroom': 110, 'Photos': 70, 'Archive': 60}, more=[('Main office, Hyderabad', 240)],
         m={('Newsroom', 'Photos'): 320, ('Photos', 'Archive'): 400, ('Archive', 'Newsroom'): 280},
         parts=[('Suggest and draw a cable layout that joins the three buildings in Jaipur efficiently.', 'DRAW A star from the Newsroom, 320 + 280 = 600 m of cable. This is also the shortest layout.', '1 for any correct drawing. Only the words "star topology", without a drawing, got **½**.'),
                ('Which building in Jaipur should have the server? Justify your answer.', '**Newsroom**, because it has the maximum number of computers in Jaipur (110).', '½ for the building, ½ for the reason. Another building with a good reason was also accepted. **A trap:** the main office has 240 computers, but it is not in Jaipur.'),
                ('Which fast and effective **wired** medium should join the main office and the division in Jaipur?', f'**{FIBRE}.**', '1. It is the only wired medium for so many kilometres.'),
                ('Which device joins the computers inside each building?', '**Switch.**', '1. This scheme also accepted *hub* and *router*. Write *switch*: every paper that asks this accepts it.'),
                ('Much data is lost between the buildings in Jaipur. Which device should be installed to make the signal strong again?', '**Repeater**, on both lines of the drawing (320 m and 280 m).', '1. The words *signal*, *weak* or *data loss between buildings* point to the repeater.')]),
    dict(name='The courier company', paper='CBSE 2024 (supplementary)', star='Bookings', fibre=True, place='block',
         story='A courier company from Nagpur opens a new office in Bhopal, 350 km away. The office has three blocks: Bookings, Sorting and Vehicles.',
         pcs={'Bookings': 75, 'Sorting': 45, 'Vehicles': 25}, more=[],
         m={('Bookings', 'Sorting'): 340, ('Sorting', 'Vehicles'): 210, ('Vehicles', 'Bookings'): 160},
         parts=[('Suggest the best block in Bhopal for the server. Justify your answer.', '**Bookings**, because it has the maximum number of computers (75).', '½ for the block, ½ for the reason. Another block with a good reason was also accepted.'),
                ('Suggest the best **wired** medium to join the blocks in Bhopal.', f'**{FIBRE}.** The blocks are 160 m to 340 m apart, and a copper cable is good for about 100 m.', '1.'),
                ('Draw an ideal cable layout, block to block.', 'DRAW A star from Bookings, 340 + 160 = 500 m. The shortest layout goes Bookings – Vehicles – Sorting and needs only 160 + 210 = 370 m. Both are correct.', '1 for any valid drawing.'),
                ('The managers in Nagpur and Bhopal want to talk to each other in an online meeting. Which protocol is used?', '**VoIP**, Voice over Internet Protocol.', '1.'),
                ('Which type of network joins the offices in Nagpur and Bhopal?', '**WAN**, because the two cities are 350 km apart.', '1.')]),
    dict(name='The bicycle company', paper='CBSE 2025 (supplementary)', star='Sales', fibre=False, place='block', repeater=True,
         story='A bicycle company with its head office in Chennai opens a branch in Madurai, 460 km away. The branch has four blocks: Office, Sales, Repairs and Parts.',
         pcs={'Office': 21, 'Sales': 35, 'Repairs': 24, 'Parts': 12}, more=[],
         m={('Office', 'Sales'): 60, ('Office', 'Repairs'): 70, ('Office', 'Parts'): 55, ('Sales', 'Repairs'): 80, ('Sales', 'Parts'): 100, ('Repairs', 'Parts'): 50},
         parts=[('Suggest the best block in Madurai for the server. Justify your choice.', '**Sales**, because it has the maximum number of computers (35).', '1 for a block with its reason. *Also accepted:* the Office, because it is closest to all the other blocks.'),
                ('Which type of network (PAN, LAN, MAN or WAN) do the computers **inside one block** form?', '**LAN**, because they are in one building.', '1.'),
                ('Draw the most effective cable layout for the four blocks.', 'DRAW A star from Sales, 60 + 80 + 100 = 240 m. The shortest layout goes Sales – Office – Parts – Repairs and needs 60 + 55 + 50 = 165 m. Both are correct.', '1 for any valid drawing.'),
                ('Which device gives all the computers of the branch a connection to the Internet?', '**Router.**', '1. This scheme preferred *router*; *switch* and *hub* could still be accepted. Write *router*: it joins the network to other networks.'),
                (f'(a) Which **wired** medium is best between the server in Madurai and the head office? **OR** (b) Does the branch need a repeater? Why, or why not?', f'(a) **{FIBRE}. OR** (b) **No**, because no line of the drawing is longer than 100 m. The longest, Sales – Parts, is exactly 100 m.', '1. In (b) the scheme also accepted *yes*, because some lines are close to the limit, and *no*, because optical fibre is used. The **reason** earned the mark.')]),
    dict(name='The ocean institute', paper='CBSE 2026 (supplementary)', star='Offices', fibre=False, place='section',
         story='An institute for ocean research has its head office in Kochi. It builds a campus in Visakhapatnam, more than 1000 km away, with three sections: Laboratory, Records and Offices.',
         pcs={'Laboratory': 90, 'Records': 55, 'Offices': 140}, more=[],
         m={('Laboratory', 'Records'): 270, ('Records', 'Offices'): 310, ('Offices', 'Laboratory'): 240},
         parts=[('Suggest a device for each section, to which the cables of all its computers are connected.', '**Switch.**', '1. *Hub* was also accepted.'),
                ('Suggest the best section for the server. Justify your answer.', '**Offices**, because it has the maximum number of computers (140).', '½ for the section, ½ for the reason. *Also accepted:* the Laboratory, because a layout from there needs the least cable (240 + 270 = 510 m).'),
                ('Draw a cable layout that joins the three sections reliably.', 'DRAW A star from the Offices, 310 + 240 = 550 m. The shortest layout, from the Laboratory, needs 510 m. Both are correct.', '1 for any valid drawing.'),
                ('Which type of network joins the head office in Kochi and the new campus: PAN, LAN, MAN or WAN?', '**WAN**, because the two cities are far apart.', '1.'),
                ('(a) Which secure **wired** medium with a high bandwidth should join Kochi and the campus? **OR** (b) The researchers of both places hold video meetings. Which protocol is used?', f'(a) **{FIBRE}. OR** (b) **VoIP**, Voice over Internet Protocol.', '1.')]),
    dict(name='The film festival', paper='CBSE sample paper 2024–25', star='Office', fibre=True, place='building',
         story='A film festival has its head office in Goa. It plans a campus in Bhubaneswar, more than 1000 km away, with four buildings: Office, Kitchen, Press and Decoration.',
         pcs={'Office': 32, 'Kitchen': 16, 'Press': 24, 'Decoration': 21}, more=[('Head office, Goa', 20)],
         m={('Office', 'Kitchen'): 45, ('Office', 'Press'): 90, ('Office', 'Decoration'): 55, ('Kitchen', 'Press'): 60, ('Kitchen', 'Decoration'): 45, ('Press', 'Decoration'): 40},
         parts=[('Suggest the best building in Bhubaneswar for the server. Justify your choice.', '**Office**, because it has the maximum number of computers (32).', '1.'),
                ('Which device joins all the computers within each building?', '**Switch.**', '1.'),
                ('Draw a cable layout that joins the buildings efficiently. Which cable gives the **most efficient** data transfer?', f'DRAW A star from the Office, 45 + 90 + 55 = 190 m. The shortest layout, Office – Kitchen – Decoration – Press, needs 45 + 45 + 40 = 130 m. Both are correct. Cable: **{FIBRE.lower()}**.', '½ for the drawing, ½ for the cable. **Look at the note below.**'),
                ('Does your layout need a repeater? Why, or why not?', '**No.** The longest line is 90 m, so no line is longer than 100 m. If optical fibre is used, the distance does not matter at all on a campus.', '1, for the answer with its reason.'),
                ('(a) The people in the Office and in Goa want to see and hear each other live. Choose: video conferencing, e-mail, telephony or instant messaging. **OR** (b) Which type of network do the computers of the campus form: PAN, LAN, MAN or WAN?', '(a) **Video conferencing. OR** (b) **LAN**, because all the buildings are on one campus.', '1. In (a) the question gives a list, so choose from the list. If it asks for the **protocol**, write VoIP.')],
         note='**Two cables in one official answer.** The marking scheme of this sample paper names *coaxial cable* in part (iii). In part (iv) it says that the campus uses *optical fibre*. The two do not fit together. For the most efficient or the fastest cable, write **optical fibre**: this is the answer in the board papers.'),
    dict(name='The toy maker', paper='CBSE sample paper 2025–26', star='Machines', fibre=False, place='building', repeater=True,
         story='A toy maker has its head office in Chandigarh and plans a new campus in Surat, more than 900 km away. The campus has four buildings: Planning, Accounts, Machines and Packing.',
         pcs={'Planning': 65, 'Accounts': 42, 'Machines': 95, 'Packing': 38}, more=[],
         m={('Planning', 'Accounts'): 50, ('Planning', 'Machines'): 115, ('Planning', 'Packing'): 90, ('Accounts', 'Machines'): 70, ('Accounts', 'Packing'): 70, ('Machines', 'Packing'): 60},
         parts=[('Suggest the best building for the server and explain your choice.', '**Machines**, because it has the maximum number of computers (95).', '1.'),
                ('Where do you place (a) a repeater (b) a switch?', '(a) Between **Machines and Planning**, because this line of the star is 115 m long, more than 100 m. (b) A switch in **every** building.', '1 for both parts.'),
                ('Suggest and draw a cable layout for the four buildings.', 'DRAW A star from Machines, 115 + 70 + 60 = 245 m. The shortest layout, Planning – Accounts – Machines – Packing, needs 50 + 70 + 60 = 180 m, and no line of it needs a repeater. The official answer to this paper draws the **star**, and so its repeater fits.', '1.'),
                ('Which cable is best for a high-speed **wired** link with the head office?', f'**{FIBRE}.**', '1.'),
                ('(a) What is the use of VoIP? **OR** (b) Which type of network joins the campus in Surat and the head office: PAN, LAN, MAN or WAN?', '(a) People make phone calls and hold online meetings over the Internet, in the place of a telephone line. **OR** (b) **WAN**, because the two cities are far apart.', '1.')])]


def metres(c, a, b):
    return c['m'].get((a, b)) or c['m'][(b, a)]


def shortest(c):
    """tried out: every set of lines that joins all the blocks"""
    names = list(c['pcs'])
    best = None
    for lines in combinations(c['m'], len(names) - 1):
        got = {names[0]}
        for _ in names:
            got |= {x for e in lines if got & set(e) for x in e}
        if len(got) == len(names):
            t = sum(c['m'][e] for e in lines)
            best = t if best is None else min(best, t)
    return best


def check(ok):
    for c in CASES:
        p, m = list(c['pcs']), lambda a, b: metres(c, a, b)
        ok(len(c['m']) == len(p) * (len(p) - 1) // 2 and len(c['parts']) == 5, c['name'])
        a, b, q = p[:3]                                         # a real campus: the distances fit on a plan
        x = (m(a, q) ** 2 - m(b, q) ** 2 + m(a, b) ** 2) / (2 * m(a, b))
        y2 = m(a, q) ** 2 - x * x
        ok(y2 > 0, (c['name'], 'no triangle'))
        if len(p) == 4:
            d = p[3]
            x4 = (m(a, d) ** 2 - m(b, d) ** 2 + m(a, b) ** 2) / (2 * m(a, b))
            y4 = sqrt(m(a, d) ** 2 - x4 * x4)
            ok(min(abs(dist((x, sqrt(y2)), (x4, s * y4)) - m(q, d)) for s in (1, -1)) < 1, c['name'])
        top = max(c['pcs'], key=c['pcs'].get)
        ok(top == c['star'] and sorted(c['pcs'].values())[-1] > sorted(c['pcs'].values())[-2])
        words = ' '.join(x for part in c['parts'] for x in part)
        ok(f'({c["pcs"][top]})' in words, c['name'])
        lines = [m(top, q) for q in p if q != top]

        sums = [(eval(s.replace(' m', '')) if set(s) <= set('0123456789 +') else None, int(t)) for s, t in re.findall(r'((?:\d+ \+ )+\d+) = (\d+) m', words)]
        ok(sums and all(s == t for s, t in sums), (c['name'], sums))
        ok(sum(lines) in [t for _, t in sums] and shortest(c) in [t for _, t in sums], (c['name'], sum(lines), shortest(c), sums))
        ok(bool(re.search(r'sum|shortest', words)))


if __name__ == '__main__':
    n = [0]

    def ok(x, msg=''):
        assert x, msg
        n[0] += 1
    check(ok)
    for c in CASES:
        print(c['name'], '| star', sum(metres(c, c['star'], q) for q in c['pcs'] if q != c['star']), '| shortest', shortest(c))
    print(n[0], 'checks passed')
    sys.exit()
