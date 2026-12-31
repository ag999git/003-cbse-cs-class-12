// Run by tools/ch07_seeit.py:  node tools/ch07_page_test.js <folder of the pages> <script> <cases.json>
// The two See it pages of Chapter 7, run against a small fake page; Python's results are the answer to every press.
//   the stack     300 runs of presses (push a chosen or a typed amount, pop with pop() or pop(0), peek, is it empty?,
//                 size): after each press the Python list, the line, what it gives or the IndexError, the stack
//                 drawn, the height graph and the log, all as Python gave them on a real list; the room of ten;
//                 a typed value that is not a whole number; Start again.
//   parentheses   the five expressions of the page and 200 made ones: every step of the script's brackets_match()
//                 against Python's, whose screen is the printed program's own output; on the page, every press of
//                 Next character for each expression and for a typed one: the lit character, the stack, the screen,
//                 the one picture of Figure 7.5 shown, the result; Next stops at the end.
const fs = require('fs');
const path = require('path');
const dir = process.argv[2];
const S = require(path.resolve(process.argv[3]));
const cases = JSON.parse(fs.readFileSync(process.argv[4], 'utf8'));
let bad = 0, runs = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const text = (h) => unesc(h.replace(/<[^>]+>/g, ''));
const attr = (h, name) => { const m = new RegExp(`${name}="([^"]*)"`).exec(h); return m ? unesc(m[1]) : null; };
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
function fakeDoc() {
  const els = {};
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', style: {}, disabled: false, onclick: null, onchange: null }); } };
}
function dataOf(md, id) { return JSON.parse(new RegExp(`<script id="${id}" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]); }

// ---------------------------------------------------------------- the stack
{
  const md = fs.readFileSync(path.join(dir, 'see-it-the-stack.md'), 'utf8');
  const ids = ['amount', 'own', 'push', 'pop', 'peek', 'empty', 'size', 'reset', 'mode', 'stack', 'list', 'said', 'graph', 'log'];
  for (const id of ids) if (!md.includes(`id="s07-${id}"`)) { console.log('stack page: no element', id); process.exit(1); }
  if (!md.includes('Ch07.stackPage(d)')) fail('stack page does not start the script');
  const data = dataOf(md, 's07-data');
  const doc = fakeDoc(); const $ = (id) => doc.getElementById('s07-' + id);
  S.stackPage(data, doc);
  for (const c of cases.stack) {
    $('reset').onclick(); $('own').value = '';
    let heights = [0];
    c.ops.forEach(([name, value, front], k) => {
      const want = c.python[k];
      // the plain logic first
      if (name === 'push') {
        if (data.amounts.includes(value) && k % 2 === 0) { $('amount').value = String(value); $('own').value = ''; }
        else { $('own').value = ' ' + value + ' '; }
      }
      $('mode').value = front ? 'bottom' : 'top';
      $(name).onclick(); runs++;
      heights.push(want.size);
      if (text($('list').innerHTML).indexOf('stack = ' + want.list) < 0) fail('list', k, want.list, text($('list').innerHTML));
      const said = text($('said').innerHTML);
      if (!said.includes(want.line)) fail('line', k, want.line, said);
      if (want.err) { if (!said.includes(want.err) || !said.includes('Underflow')) fail('error', k, want.err, said); }
      else if (!said.includes('It gives ' + want.gives)) fail('gives', k, want.gives, said);
      if (front && name === 'pop' && !want.err && !said.includes('queue')) fail('the queue note');
      if (attr($('stack').innerHTML, 'data-items') !== want.list) fail('drawn', k, want.list);
      if (attr($('graph').innerHTML, 'data-heights') !== heights.join(',')) fail('graph', k);
      const rows = ($('log').innerHTML.match(/<tr>/g) || []).length - 1;
      if (rows !== k + 1) fail('log rows', k, rows);
      if (!text($('log').innerHTML).includes(want.err || want.gives)) fail('log gives', k);
    });
  }
  // the room of ten, a value that is not a number, Start again
  $('reset').onclick(); $('own').value = '';
  for (let i = 0; i < data.room; i++) $('push').onclick();
  $('push').onclick();
  if (!text($('said').innerHTML).includes('room for 10') || attr($('stack').innerHTML, 'data-items').split(',').length !== 10) fail('room');
  $('reset').onclick(); $('own').value = '12.5'; $('push').onclick();
  if (!text($('said').innerHTML).includes('whole number') || attr($('stack').innerHTML, 'data-items') !== '[]') fail('typed 12.5');
  $('own').value = 'abc'; $('push').onclick();
  if (attr($('stack').innerHTML, 'data-items') !== '[]') fail('typed abc');
  $('own').value = '007'; $('push').onclick();
  if (attr($('stack').innerHTML, 'data-items') !== '[7]') fail('typed 007 is 7, as int("007")');
  if (S.typed('1299') !== 1299 || S.typed('-5') !== null || S.typed('1234567') !== null) fail('typed()');
  console.log(`see-it-the-stack: ${runs} presses`);
}

// ---------------------------------------------------------------- matching parentheses
{
  let presses = 0;
  for (const c of cases.brackets) if (!same(S.bmSteps(c.expr), c.steps)) fail('bmSteps', c.expr);
  const md = fs.readFileSync(path.join(dir, 'see-it-matching-parentheses.md'), 'utf8');
  for (const id of ['expr', 'own', 'use', 'next', 'reset', 'chars', 'say', 'stack', 'screen']) {
    if (!md.includes(`id="s75-${id}"`)) { console.log('parentheses page: no element', id); process.exit(1); }
  }
  const CASES = ['start', 'open', 'other', 'close', 'empty', 'end'];
  for (const k of CASES) if (!md.includes(`id="s75-pic-${k}"`) || !md.includes(`c07-brackets-path-${k}.png`)) fail('picture', k);
  const data = dataOf(md, 's75-data');
  const doc = fakeDoc(); const $ = (id) => doc.getElementById('s75-' + id);
  S.bracketsPage(data, doc);
  function walk(expr, steps, label) {
    steps.forEach((s, k) => {
      if (k) { $('next').onclick(); presses++; }
      if (attr($('chars').innerHTML, 'data-at') !== String(s.at)) fail('lit', label, k);
      if (!text($('stack').innerHTML).includes('stack = ' + S.py(s.stack))) fail('stack', label, k);
      const sc = text($('screen').innerHTML);
      if (!sc.includes(s.screen === '' ? '(nothing yet)' : s.screen)) fail('screen', label, k);
      const shown = CASES.filter((c) => doc.getElementById('s75-pic-' + c).style.display === 'block');
      if (!same(shown, [s.case])) fail('picture shown', label, k, shown);
      const say = text($('say').innerHTML);
      if ('result' in s && !say.includes('returns ' + (s.result ? 'True' : 'False'))) fail('result', label);
    });
    $('next').onclick();
    if (!$('next').disabled) fail('Next not stopped', label);
  }
  data.presets.forEach((p, i) => {
    if (!same(p, cases.brackets[i])) fail('preset is not Python\'s', p.expr);
    $('expr').value = String(i); $('expr').onchange();
    walk(p.expr, p.steps, p.expr);
    $('reset').onclick();
    if (attr($('chars').innerHTML, 'data-at') !== '-1') fail('Start again', p.expr);
  });
  for (const c of cases.brackets.slice(data.presets.length, data.presets.length + 40)) {
    $('own').value = c.expr; $('use').onclick();
    walk(c.expr, c.steps, 'typed ' + c.expr);
  }
  $('own').value = '<b>(x)</b>'; $('use').onclick();
  if ($('chars').innerHTML.includes('<b>')) fail('a typed tag is not escaped');
  console.log(`see-it-matching-parentheses: ${cases.brackets.length} expressions against Python, ${presses} presses`);
}
if (bad) { console.log(bad, 'problems'); process.exit(1); }
