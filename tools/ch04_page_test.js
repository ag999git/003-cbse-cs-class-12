// Run by tools/ch04_seeit.py:  node tools/ch04_page_test.js <folder of the page> [<script>]
// The See it page "which blocks run" of Chapter 4, run against a small fake page: choose every program, every bill
// and every number of friends, and press Run each time. Before Run the page must light no line and show no picture;
// after Run it must light exactly the lines Python ran (the line that threw in red), show the chosen call, the one
// path picture of that case and no other, the steps by number, the blocks table and the screen Python gave.
const fs = require('fs');
const path = require('path');
const dir = process.argv[2] || 'book/unit-1/004-ch04-exception-handling';
const js = process.argv[3] || 'book/assets/javascripts/ch04-blocks.js';
const S = require(path.resolve(js));
let bad = 0, runs = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
const md = fs.readFileSync(path.join(dir, 'see-it-which-blocks-run.md'), 'utf8');
const ids = ['pics', 'prog', 'bill', 'friends', 'run', 'answer', 'billname', 'friendsname',
  'pic-else', 'pic-caught', 'pic-not-caught'];
for (const id of ids) {
  if (!md.includes(`id="b04-${id}"`)) { console.log('page has no element', id); process.exit(1); }
}
if (!md.includes('Ch04.blocksPage(d)')) fail('page does not start the script');
const els = {};
const doc = { getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', style: {}, kids: [], onclick: null, onchange: null, appendChild(c) { this.kids.push(c.id); } }); } };
const $ = (id) => doc.getElementById('b04-' + id);
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const text = (h) => unesc(h.replace(/<[^>]+>/g, ''));
const data = JSON.parse(/<script id="b04-data" type="application\/json">([\s\S]*?)<\/script>/.exec(md)[1]);
const count = (h, re) => (h.match(re) || []).length;
const shown = () => ['else', 'caught', 'not-caught'].filter((k) => $('pic-' + k).style.display === 'block');

S.blocksPage(data, doc);
if (JSON.stringify($('pics').kids) !== JSON.stringify(['b04-pic-else', 'b04-pic-caught', 'b04-pic-not-caught'])) fail('pictures not moved into the box');
if (count($('prog').innerHTML, /<option/g) !== data.length) fail('program options');
data.forEach((p, i) => {
  $('prog').value = String(i); $('prog').onchange();
  if (text($('billname').innerHTML) !== p.billName || text($('friendsname').innerHTML) !== p.friendsName) fail('names', p.title);
  if (count($('bill').innerHTML, /<option/g) !== p.bills.length) fail('bill options', p.title);
  if (count($('friends').innerHTML, /<option/g) !== p.friends.length) fail('friends options', p.title);
  p.bills.forEach((b, bi) => {
    p.friends.forEach((f, fi) => {
      $('bill').value = String(bi); $('bill').onchange();
      $('friends').value = String(fi); $('friends').onchange();
      let h = $('answer').innerHTML;
      if (/ch03-now|c04-throw/.test(h) || shown().length) fail('lit before Run', p.title, b[0], f[0]);
      if (!text(h).includes('press Run')) fail('no Run prompt', p.title);
      $('run').onclick();
      runs++;
      const r = p.results[b[0] + '|' + f[0]];
      if (!r) { fail('no result', p.title, b[0], f[0]); return; }
      h = $('answer').innerHTML;
      const t = text(h);
      const rows = [...h.matchAll(/<tr class="([^"]*)"><td class="ch03-num">(\d+)<\/td><td><code>(.*?)<\/code>/g)];
      if (rows.length !== p.lines.length) fail('program lines', p.title);
      const lit = rows.filter((m) => m[1] === 'ch03-now').map((m) => +m[2]);
      const red = rows.filter((m) => m[1] === 'c04-throw').map((m) => +m[2]);
      const want = r.lit.filter((n) => n !== r.throw);
      if (JSON.stringify(lit) !== JSON.stringify(want)) fail('lit lines', p.title, b[0], f[0], lit, want);
      if (JSON.stringify(red) !== JSON.stringify(r.throw ? [r.throw] : [])) fail('red line', p.title, b[0], f[0], red);
      if (p.callLine) {
        const call = unesc(rows[p.callLine - 1][3]);
        if (call !== `split(${b[0]}, ${f[0]})`) fail('call line', call);
        if (!r.lit.includes(p.callLine)) fail('call line not lit', call);
      }
      if (JSON.stringify(shown()) !== JSON.stringify([r.case])) fail('picture', p.title, b[0], f[0], shown());
      for (const [n, name] of r.steps) if (!t.includes(`${n} ${name.replace(/`/g, '')}`)) fail('step', n, name);
      if (!t.includes('The path: ' + r.caseWords)) fail('path words', r.caseWords);
      const cells = [...h.matchAll(/<table class="c04-blocks">[\s\S]*?<\/tr><tr>([\s\S]*?)<\/tr>/g)];
      const got = cells.length ? [...cells[0][1].matchAll(/<td>(.*?)<\/td>/g)].map((m) => text(m[1])) : [];
      if (JSON.stringify(got) !== JSON.stringify(r.cells.map((c) => c.replace(/`/g, '')))) fail('blocks', got, r.cells);
      if (got.length !== p.blocks.length + 1) fail('blocks columns', p.title);
      if (!t.includes(r.path.replace(/`/g, ''))) fail('path text', r.path);
      if (!t.includes(r.screen)) fail('screen', p.title, b[0], f[0]);
      if (r.stops !== t.includes("the program stops with Python's message")) fail('stop caption', p.title, b[0], f[0]);
      if (/`/.test(h)) fail('backtick left', p.title, b[0], f[0]);
    });
  });
  // Run, then another choice: the answer is cleared again
  $('run').onclick(); $('friends').value = '0'; $('friends').onchange();
  if (/ch03-now/.test($('answer').innerHTML) || shown().length) fail('not cleared', p.title);
});
const total = data.reduce((s, p) => s + p.bills.length * p.friends.length, 0);
if (runs !== total) fail('runs', runs, total);
console.log(`see-it-which-blocks-run: ${runs} choices run, ${bad} problems`);
process.exit(bad ? 1 : 0);
