/* Chapter 6 Binary files and CSV files: the two See it pages, "the binary file" and "the CSV reader" (30 Dec 2026;
   online plan ch06-online-plan-v1.md, section 6, O6-4 approved). Nothing is run in the browser as Python: every result
   was made by Python when the page was built (tools/ch06_seeit.py); this script only shows it. Tested by
   tools/ch06_page_test.js, which presses every choice. Used by: see-it-the-binary-file, see-it-the-csv-reader. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>');
  }
  /* a JSON value as Python prints it: [101, 'Asha', 250] */
  function py(v) {
    if (Array.isArray(v)) { return '[' + v.map(py).join(', ') + ']'; }
    if (typeof v === 'string') { return "'" + v.replace(/\\/g, '\\\\').replace(/'/g, "\\'") + "'"; }
    return String(v);
  }
  function programTable(lines, from, to) {
    var h = '<table class="ch03-prog">', i, lit;
    for (i = 0; i < lines.length; i++) {
      lit = from && i + 1 >= from && i + 1 <= (to || from);
      h += '<tr class="' + (lit ? 'ch03-now' : '') + '"><td class="ch03-num">' + (i + 1) +
        '</td><td><code>' + esc(lines[i]) + '</code></td></tr>';
    }
    return h + '</table>';
  }
  function litLines(lines, list) {
    var h = '<table class="ch03-prog">', i;
    for (i = 0; i < lines.length; i++) {
      h += '<tr class="' + (list.indexOf(i + 1) >= 0 ? 'ch03-now' : '') + '"><td class="ch03-num">' + (i + 1) +
        '</td><td><code>' + esc(lines[i]) + '</code></td></tr>';
    }
    return h + '</table>';
  }
  function box(title, text) {
    return '<p class="ch03-cap">' + inline(title) + '</p><pre class="ch03-screen"><code>' +
      esc(text === '' ? '(nothing yet)' : text) + '</code></pre>';
  }
  function varsTable(vars, order) {
    var names = order.filter(function (n) { return n in vars; });
    if (!names.length) { return ''; }
    return '<table class="ch03-prog c06-vars"><tr>' + names.map(function (n) {
      return '<td><code>' + esc(n) + '</code></td><td><code>' + esc(vars[n]) + '</code></td>';
    }).join('</tr><tr>') + '</tr></table>';
  }

  /* the file as a strip drawn to scale: one block per record, the pointer at tell (null: no pointer) */
  var EM = 0.6;
  function strip(reprs, sizes, size, tell) {
    var h = '<div class="c06-file" data-recs="' + reprs.length + '" data-size="' + size + '" data-tell="' +
      (tell === null ? '' : tell) + '">', at = 0, i;
    for (i = 0; i < reprs.length; i++) {
      h += '<span class="c06-rec c06-rec' + (i % 3) + '" style="width:' + (sizes[i] * EM).toFixed(2) + 'em">' +
        '<span class="c06-start">' + at + '</span>' + esc(reprs[i]) + '</span>';
      at += sizes[i];
    }
    h += '<span class="c06-endno">' + at + '</span>';
    if (tell !== null) {
      h += '<span class="c06-ptr" style="left:' + (tell * EM).toFixed(2) + 'em"></span>';
    }
    return h + '</div>';
  }
  /* the records that a file of `size` bytes holds, of those given, in order */
  function fitted(reprs, sizes, size) {
    var n = 0, at = 0;
    while (n < sizes.length && at + sizes[n] <= size) { at += sizes[n]; n++; }
    return n;
  }

  function recs(n) { return n + (n === 1 ? ' record' : ' records'); }

  /* ---------------------------------------------------------------- the binary file */
  function binaryPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById(id); }

    /* part 1: dump and load, a line at a time */
    var step = -1;
    $('b06-prog').innerHTML = data.p1.map(function (p, i) {
      return '<option value="' + i + '">' + esc(p.title) + '</option>';
    }).join('');
    function prog() { return data.p1[parseInt($('b06-prog').value || '0', 10)]; }
    function show1() {
      var p = prog(), s = step >= 0 ? p.steps[step] : null, n, h;
      $('b06-program').innerHTML = '<p class="ch03-note">' + inline(p.note) + '</p>' +
        programTable(p.lines, s ? s.line : 0, s ? s.upto : 0) + (s && s.note ? '<p class="ch03-step">' +
        inline(s.note) + '</p>' : '');
      if (!s) {
        $('b06-file').innerHTML = '<p class="ch03-step">Press <b>Next line ▶</b> to run the first line.</p>';
        $('b06-vars').innerHTML = ''; $('b06-screen').innerHTML = '';
      } else {
        if (s.size === null) {
          h = '<p class="ch03-step"><code>Customers.dat</code> is not there yet.</p>';
        } else {
          n = fitted(data.recs, data.sizes, s.size);
          h = '<p class="ch03-cap"><code>Customers.dat</code>: ' + s.size + ' bytes; ' + (s.tell === null ?
            'the file is not open, so there is no pointer' : '<code>tell()</code> gives <b>' + s.tell + '</b>') +
            '</p>' + strip(data.recs.slice(0, n), data.sizes.slice(0, n), s.size, s.tell);
        }
        $('b06-file').innerHTML = h;
        $('b06-vars').innerHTML = varsTable(s.vars, ['record']);
        $('b06-screen').innerHTML = box('The screen so far', s.screen) + (s.err ?
          '<p class="c06-err">The program stops: <code>' + esc(s.err) + '</code></p>' : '');
      }
      $('b06-next').disabled = !!(s && step === p.steps.length - 1);
    }
    $('b06-next').onclick = function () { if (step < prog().steps.length - 1) { step++; show1(); } };
    $('b06-reset').onclick = function () { step = -1; show1(); };
    $('b06-prog').onchange = function () { step = -1; show1(); };
    show1();

    /* part 2: add records with ab, or wb by mistake */
    var p2 = data.p2, key = p2.start, log = [], last = null, names = Object.keys(p2.labels);
    $('a06-buttons').innerHTML = names.map(function (a) {
      return '<button type="button" id="a06-act-' + a + '">' + esc(p2.labels[a]) + '</button>';
    }).join(' ') + ' <button type="button" id="a06-again">Start again</button>';
    function show2() {
      var st = p2.states[key];
      $('a06-program').innerHTML = last ? '<p class="ch03-cap">The program just run</p>' +
        programTable(p2.progs[last], 0) : '<p class="ch03-step">The file holds the three customers. Press a ' +
        'button.</p>';
      $('a06-file').innerHTML = '<p class="ch03-cap"><code>Customers.dat</code>: ' + recs(st.recs.length) +
        ', ' + st.size + ' bytes</p>' + (st.recs.length ? strip(st.reprs, st.sizes, st.size, null) : '');
      $('a06-log').innerHTML = log.length ? '<pre class="ch03-screen"><code>' + log.map(esc).join('\n') +
        '</code></pre>' : '';
      names.forEach(function (a) { $('a06-act-' + a).disabled = st.next[a] === null; });
    }
    function press(a) {
      var nk = p2.states[key].next[a];
      if (nk === null) { return; }
      key = nk; last = a;
      log.push(p2.labels[a] + ': the file has ' + recs(p2.states[key].recs.length) + ', ' +
        p2.states[key].size + ' bytes');
      show2();
    }
    names.forEach(function (a) { $('a06-act-' + a).onclick = function () { press(a); }; });
    $('a06-again').onclick = function () { key = p2.start; log = []; last = null; show2(); };
    show2();

    /* part 3: change a record, the right way or in place */
    var at = 0, changes = [];
    Object.keys(data.p3).forEach(function (k) {
      var c = k.replace(/-(right|place)$/, '');
      if (changes.indexOf(c) < 0) { changes.push(c); }
    });
    $('c06-change').innerHTML = changes.map(function (c) {
      return '<option value="' + c + '">' + esc(data.p3[c + '-right'].label) + '</option>';
    }).join('');
    function run3() { return data.p3[($('c06-change').value || changes[0]) + '-' + ($('c06-method').value || 'right')]; }
    function bytes(s, bounds) {
      var h = '<div class="c06-bytes" data-n="' + s.bytes.length + '" data-changed="' + s.changed.length + '">', i, r;
      for (i = 0; i < s.bytes.length; i++) {
        r = 0;
        while (r + 1 < bounds.length - 1 && i >= bounds[r + 1]) { r++; }
        h += '<span class="c06-b c06-rec' + (r % 3) + (s.changed.indexOf(i) >= 0 ? ' c06-changed' : '') + '">' +
          ('0' + s.bytes[i].toString(16).toUpperCase()).slice(-2) + '</span>';
      }
      return h + '</div>';
    }
    function show3() {
      var r = run3(), s = r.steps[at], end = at === r.steps.length - 1;
      $('c06-program').innerHTML = litLines(r.lines, s.lines);
      $('c06-text').innerHTML = '<span class="c04-stepno">' + at + '</span> ' + inline(s.text);
      $('c06-memory').innerHTML = s.memory === null ? '' : box('In memory', s.memory.map(py).join('\n'));
      $('c06-bytes').innerHTML = '<p class="ch03-cap"><code>Customers.dat</code> on the disk: ' + s.bytes.length +
        ' bytes' + (s.changed.length ? ', ' + s.changed.length + ' of them changed (orange)' : '') + '</p>' +
        bytes(s, s.bounds);
      $('c06-loop').innerHTML = end ? box('Then the reading loop reads the file', r.loop.recs.map(py).join('\n') +
        (r.loop.err ? '\nthen load() stops: ' + r.loop.err : '\nthen EOFError: the loop ends; the file is right')) : '';
      $('c06-next').disabled = end;
    }
    $('c06-next').onclick = function () { if (at < run3().steps.length - 1) { at++; show3(); } };
    $('c06-reset').onclick = function () { at = 0; show3(); };
    $('c06-change').onchange = function () { at = 0; show3(); };
    $('c06-method').onchange = function () { at = 0; show3(); };
    show3();
  }

  /* ---------------------------------------------------------------- the CSV reader */
  function csvPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('r06-' + id); }
    var step = -1;
    function combo() { return data.combos[($('file').value || 'head') + '-' + ($('next').value || 'next')]; }
    function show() {
      var c = combo(), s = step >= 0 ? c.steps[step] : null, read = s && s.line_num !== null ? s.line_num : 0;
      $('program').innerHTML = programTable(c.lines, s ? s.line : 0, s ? s.upto : 0) +
        (s && s.note ? '<p class="ch03-step">' + inline(s.note) + '</p>' : '');
      $('file-view').innerHTML = '<p class="ch03-cap"><code>Sales.csv</code>' + (s && s.line_num !== null ?
        ': the reader has read ' + read + ' of its ' + c.file.length + ' lines' : '') + '</p>' +
        '<div class="c06-csv" data-read="' + read + '">' + c.file.map(function (ln, i) {
          return '<div class="c06-line' + (i < read ? ' c06-read' : '') + (i === read - 1 ? ' c06-cur' : '') +
            '"><span class="ch03-num">' + (i + 1) + '</span> <code>' + esc(ln) + '</code></div>';
        }).join('') + '</div>';
      $('vars').innerHTML = s ? varsTable(s.vars, ['row', 'count', 'total']) : '';
      $('screen').innerHTML = s ? box('The screen so far', s.screen) + (s.err ?
        '<p class="c06-err">The program stops: <code>' + esc(s.err) + '</code></p>' : '') :
        '<p class="ch03-step">Press <b>Next line ▶</b> to run the first line.</p>';
      $('step').disabled = !!(s && step === c.steps.length - 1);
    }
    $('step').onclick = function () { if (step < combo().steps.length - 1) { step++; show(); } };
    $('reset').onclick = function () { step = -1; show(); };
    $('file').onchange = function () { step = -1; show(); };
    $('next').onchange = function () { step = -1; show(); };
    show();
  }

  var api = { binaryPage: binaryPage, csvPage: csvPage, py: py, fitted: fitted, recs: recs };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; } else { root.Ch06 = api; }
}(typeof window !== 'undefined' ? window : this));
