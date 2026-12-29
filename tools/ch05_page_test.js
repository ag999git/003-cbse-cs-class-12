// Run by tools/ch05_seeit.py:  node tools/ch05_page_test.js <folder of the pages> [<script>]
// The two See it pages of Chapter 5, run against a small fake page.
//   which mode?   every way of answering the questions: each must end at the mode Python's figure leads to, show
//                 that mode's path picture and no other, its steps, its program and the screen and file Python gave;
//                 Start again must clear it.
//   file pointer  part 1: from every place the pointer can reach, press every call: the log must show what Python
//                 gave and the strip must put the pointer where Python's tell() says; part 2: every program, every
//                 Next line to the end: the lit line, the pointer and the screen as Python gave them.
const fs = require('fs');
const path = require('path');
const dir = process.argv[2] || 'book/unit-1/005-ch05-text-files';
const js = process.argv[3] || 'book/assets/javascripts/ch05-seeit.js';
const S = require(path.resolve(js));
let bad = 0, runs = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const text = (h) => unesc(h.replace(/<br>/g, '').replace(/<[^>]+>/g, ''));
function fakeDoc() {
  const els = {};
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', style: {}, kids: [], disabled: false, onclick: null, onchange: null, appendChild(c) { this.kids.push(c.id); } }); } };
}
function dataOf(md, id) { return JSON.parse(new RegExp(`<script id="${id}" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]); }

// ---------------------------------------------------------------- which mode?
{
  const md = fs.readFileSync(path.join(dir, 'see-it-which-mode.md'), 'utf8');
  for (const id of ['asked', 'question', 'yes', 'no', 'again', 'answer', 'pics', 'pic-w', 'pic-wplus', 'pic-r', 'pic-rplus', 'pic-a', 'pic-aplus']) {
    if (!md.includes(`id="m05-${id}"`)) { console.log('which mode: page has no element', id); process.exit(1); }
  }
  if (!md.includes('Ch05.modePage(d)')) fail('which mode: page does not start the script');
  const data = dataOf(md, 'm05-data');
  const doc = fakeDoc(); const $ = (id) => doc.getElementById('m05-' + id);
  S.modePage(data, doc);
  const pics = ['w', 'wplus', 'r', 'rplus', 'a', 'aplus'];
  const shown = () => pics.filter((k) => $('pic-' + k).style.display === 'block');
  if (JSON.stringify($('pics').kids) !== JSON.stringify(pics.map((k) => 'm05-pic-' + k))) fail('pictures not moved');
  const reached = new Set();
  // every sequence of answers, depth first
  function walk(seq) {
    $('again').onclick();
    if ($('answer').innerHTML !== '' || shown().length) fail('not cleared');
    for (const yes of seq) (yes ? $('yes') : $('no')).onclick();
    const t = text($('answer').innerHTML);
    let at = 2;
    for (const yes of seq) at = data.questions[String(at)][yes ? 'yes' : 'no'];
    const m = data.leaves[String(at)];
    if (!m) {
      if (!text($('question').innerHTML).includes(data.questions[String(at)].text)) fail('question', at);
      if (t !== '' || shown().length) fail('answer before the end', seq);
      walk(seq.concat([true])); walk(seq.concat([false]));
      return;
    }
    runs++; reached.add(m);
    const r = data.modes[m];
    if (!t.startsWith('The mode: ' + m)) fail('mode', seq, m);
    if (JSON.stringify(shown()) !== JSON.stringify([r.pic])) fail('picture', m, shown());
    const answers = r.steps.filter((s) => s[2]).map((s) => s[2] === 'Yes');
    if (JSON.stringify(answers) !== JSON.stringify(seq)) fail('the path is not the answers given', m, seq);
    for (const s of r.steps) if (!t.includes(`${s[0]} ${s[1]}`)) fail('step', m, s);
    r.lines.forEach((ln, k) => { if (!t.includes(`${k + 1}${ln}`)) fail('program line', m, k + 1); });
    if (!t.includes(r.out)) fail('screen', m);
    if (!t.includes('after the run' + (r.after === '' ? '(empty)' : r.after))) fail('file after', m);
    if (!$('yes').disabled || !$('no').disabled) fail('buttons not stopped', m);
    if (text($('asked').innerHTML).split('Yes').length + text($('asked').innerHTML).split('No').length - 2 !== seq.length) fail('asked list', m);
  }
  walk([]);
  if (reached.size !== 6 || runs !== 6) fail('modes reached', [...reached], runs);
  console.log(`see-it-which-mode: ${runs} paths, ${reached.size} modes`);
}

// ---------------------------------------------------------------- the file pointer
{
  const md = fs.readFileSync(path.join(dir, 'see-it-the-file-pointer.md'), 'utf8');
  for (const id of ['calls', 'strip', 'where', 'log', 'prog', 'next', 'reset', 'program', 'strip2', 'where2', 'screen']) {
    if (!md.includes(`id="p05-${id}"`)) { console.log('file pointer: page has no element', id); process.exit(1); }
  }
  if (!md.includes('Ch05.pointerPage(d)')) fail('file pointer: page does not start the script');
  const data = dataOf(md, 'p05-data');
  const doc = fakeDoc(); const $ = (id) => doc.getElementById('p05-' + id);
  S.pointerPage(data, doc);
  const here = (h) => { const m = [...h.matchAll(/<span class="c05-cell( c05-end)?( c05-here)?">/g)]; return m.map((x, i) => x[2] ? i : -1).filter((i) => i >= 0); };
  const cells = (h) => (h.match(/class="c05-cell/g) || []).length;
  // part 1: reach every state by pressing calls from the start (shortest presses), then press every call there
  const route = { '0': [] }; const todo = ['0'];
  while (todo.length) {
    const c = todo.shift();
    data.calls.forEach((call, i) => { const n = String(data.states[c].calls[call][1]); if (!(n in route)) { route[n] = route[c].concat([i]); todo.push(n); } });
  }
  if (Object.keys(route).length !== Object.keys(data.states).length) fail('places not reachable', Object.keys(route).length);
  for (const [c, presses] of Object.entries(route)) {
    data.calls.forEach((call, i) => {
      $('open').onclick();
      if (!text($('log').innerHTML).includes('just been opened')) fail('not opened again');
      if (JSON.stringify(here($('strip').innerHTML)) !== '[0]') fail('pointer not at 0 after Start again');
      for (const k of presses) doc.getElementById('p05-call-' + k).onclick();
      if (JSON.stringify(here($('strip').innerHTML)) !== JSON.stringify([data.states[c].chars])) fail('place', c);
      doc.getElementById('p05-call-' + i).onclick(); runs++;
      const [val, nw] = data.states[c].calls[call];
      const log = text($('log').innerHTML).split('\n');
      if (log[log.length - 1] !== `f.${call} gives ${val}   (then tell() is ${nw})`) fail('log', c, call, log[log.length - 1]);
      if (JSON.stringify(here($('strip').innerHTML)) !== JSON.stringify([data.states[String(nw)].chars])) fail('pointer', c, call);
      if (!text($('where').innerHTML).includes(`tell() gives ${nw} `)) fail('tell', c, call);
      if (cells($('strip').innerHTML) !== data.text.length + 1) fail('strip cells');
    });
  }
  // part 2: every program to its end
  data.progs.forEach((p, i) => {
    $('prog').value = String(i); $('prog').onchange();
    if ($('strip2').innerHTML !== '' || /ch03-now/.test($('program').innerHTML)) fail('lit before Next', i);
    p.steps.forEach((s) => {
      $('next').onclick(); runs++;
      const lit = [...$('program').innerHTML.matchAll(/<tr class="ch03-now"><td class="ch03-num">(\d+)/g)].map((m) => +m[1]);
      if (JSON.stringify(lit) !== JSON.stringify([s.line])) fail('lit line', i, s.line, lit);
      if (JSON.stringify(here($('strip2').innerHTML)) !== JSON.stringify([data.states[String(s.tell)].chars])) fail('pointer', i, s.line);
      if (!text($('where2').innerHTML).includes(`After line ${s.line}: The pointer: tell() gives ${s.tell} `)) fail('where', i, s.line);
      if (!text($('screen').innerHTML).includes(s.screen === '' ? '(empty)' : s.screen)) fail('screen', i, s.line);
    });
    if (!$('next').disabled) fail('Next not stopped at the end', i);
    $('next').onclick();
    $('reset').onclick();
    if ($('strip2').innerHTML !== '') fail('not reset', i);
  });
  console.log(`see-it-the-file-pointer: ${Object.keys(route).length} places, ${runs} presses and steps in all`);
}
console.log(`${bad} problems`);
process.exit(bad ? 1 : 0);
