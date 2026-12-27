// Run by tools/ch03_seeit.py:  node tools/ch03_page_test.js
// The two "See it" pages of Chapter 3, run against a small fake page:
//  Step through: choose every program, press Next through every step, then Back to the start and Start again; each
//    step must light the line Python ran, say what Python did, show every scope with every name and value, and show
//    the screen so far; Next at the last step and Back at the first must stay put.
//  Function lab: choose every function and every call; the page must show the definition, the lines run, and the
//    screen Python gave (and say when it stopped with an error).
const fs = require('fs');
const path = require('path');
const S = require(path.resolve('book/assets/javascripts/ch03-functions.js'));
let bad = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
function fakeDoc(prefix, ids, md) {
  const els = {};
  for (const id of ids) {
    if (!md.includes(`id="${prefix}-${id}"`)) { console.log('page has no element', prefix, id); process.exit(1); }
  }
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', onclick: null, onchange: null }); } };
}
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const text = (h) => unesc(h.replace(/<[^>]+>/g, ''));
const D = 'book/unit-1/003-ch03-functions/';
const dataOf = (md, id) => JSON.parse(new RegExp(`<script id="${id}" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]);

// ---------------------------------------------------------------- Step through
let steps = 0;
{
  const md = fs.readFileSync(D + 'see-it-step-through.md', 'utf8');
  if (!md.includes('Ch03.stepPage(d)')) fail('step page does not start the script');
  const data = dataOf(md, 's03-data');
  const doc = fakeDoc('s03', ['prog', 'start', 'prev', 'next', 'answer'], md);
  S.stepPage(data, doc);
  const $ = (id) => doc.els['s03-' + id];
  if ((($('prog').innerHTML.match(/<option/g)) || []).length !== data.length) fail('program options');
  function check(p, k) {
    const h = $('answer').innerHTML, st = p.steps[k], t = text(h);
    steps++;
    const now = /<tr class="ch03-now"><td class="ch03-num">(\d+)<\/td>/.exec(h);
    if (!now || +now[1] !== st.line || (h.match(/ch03-now/g) || []).length !== 1) fail('lit line', p.title, k);
    if (!t.includes(`Step ${k + 1} of ${p.steps.length}.`)) fail('step count', p.title, k);
    if (!t.includes(st.text.replace(/`/g, ''))) fail('step text', p.title, k, st.text);
    for (const [name, vars] of st.scopes) {
      if (!t.includes(name)) fail('scope', p.title, k, name);
      for (const [n, v] of vars) if (!t.includes(n + v)) fail('name', p.title, k, n, v);
    }
    if ((h.match(/class="ch03-scope[ "]/g) || []).length !== st.scopes.length) fail('scope count', p.title, k);
    if (!t.includes(st.screen === '' ? '(nothing yet)' : st.screen)) fail('screen', p.title, k);
    if (/`/.test(h)) fail('backtick left', p.title, k);
  }
  data.forEach((p, i) => {
    $('prog').value = String(i); $('prog').onchange();
    check(p, 0);
    $('prev').onclick(); check(p, 0);
    for (let k = 1; k < p.steps.length; k++) { $('next').onclick(); check(p, k); }
    $('next').onclick(); check(p, p.steps.length - 1);
    for (let k = p.steps.length - 2; k >= 0; k--) { $('prev').onclick(); check(p, k); }
    $('next').onclick(); $('next').onclick(); $('start').onclick(); check(p, 0);
  });
}

// ---------------------------------------------------------------- Function lab
let calls = 0;
{
  const md = fs.readFileSync(D + 'see-it-function-lab.md', 'utf8');
  if (!md.includes('Ch03.labPage(d)')) fail('lab page does not start the script');
  const data = dataOf(md, 'l03-data');
  const doc = fakeDoc('l03', ['func', 'call', 'answer'], md);
  S.labPage(data, doc);
  const $ = (id) => doc.els['l03-' + id];
  if ((($('func').innerHTML.match(/<option/g)) || []).length !== data.length) fail('function options');
  data.forEach((f, i) => {
    $('func').value = String(i); $('func').onchange();
    if ((($('call').innerHTML.match(/<option/g)) || []).length !== f.results.length) fail('call options', f.title);
    f.results.forEach((r, j) => {
      $('call').value = String(j); $('call').onchange();
      calls++;
      const t = text($('answer').innerHTML);
      if (!t.includes(f.def)) fail('definition', f.title, j);
      if (!t.includes(r.prog)) fail('lines run', f.title, j);
      if (!t.includes(r.screen === '' ? '(nothing yet)' : r.screen)) fail('screen', f.title, j);
      if (t.includes('stops with an error') !== r.error) fail('error flag', f.title, j);
    });
  });
}
console.log(`step through: ${steps} steps shown; function lab: ${calls} calls shown; ${bad} faults`);
process.exit(bad ? 1 : 0);
