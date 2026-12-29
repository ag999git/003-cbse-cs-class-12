/* Chapter 4 Exception handling: the See it page "which blocks run" (28 Dec 2026; online plan ch04-online-plan-v1.md,
   section 6, O4-3 approved). Nothing is run in the browser as Python: every result was made by Python when the page
   was built (tools/ch04_seeit.py); this script only shows it. Tested by tools/ch04_page_test.js, which presses every
   choice. Used by: see-it-which-blocks-run. */
(function (root) {
  'use strict';

  var CASES = ['else', 'caught', 'not-caught'];

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>');
  }
  function linesOf(p, r) {
    /* the program as it ran: split() has the chosen call on its call line */
    return p.lines.map(function (t, i) {
      return (p.callLine && i + 1 === p.callLine && r) ? r.call : t;
    });
  }
  function programTable(p, r, lines) {
    var h = '<table class="ch03-prog">', i, n, cls;
    for (i = 0; i < lines.length; i++) {
      n = i + 1;
      cls = '';
      if (r) {
        if (n === r.throw) { cls = 'c04-throw'; } else if (r.lit.indexOf(n) >= 0) { cls = 'ch03-now'; }
      }
      h += '<tr class="' + cls + '"><td class="ch03-num">' + n + '</td><td><code>' + esc(lines[i]) +
        '</code></td></tr>';
    }
    return h + '</table>';
  }
  function blocksTable(p, r) {
    var h = '<table class="c04-blocks"><tr><th>In <code>try</code></th>', i;
    for (i = 1; i < p.blocks.length; i++) { h += '<th><code>' + esc(p.blocks[i]) + '</code></th>'; }
    h += '<th>Then</th></tr><tr>';
    for (i = 0; i < r.cells.length; i++) { h += '<td>' + inline(r.cells[i]) + '</td>'; }
    return h + '</tr></table>';
  }
  function answer(p, r) {
    var lines = linesOf(p, r);
    var h = '<p class="ch03-note">' + inline(p.note) + '</p>' + programTable(p, r, lines);
    if (!r) {
      return h + '<p class="ch03-step">Say which blocks will run, then press <b>Run ▶</b>.</p>';
    }
    h += '<p class="ch03-cap">The path: ' + esc(r.caseWords) + '</p>';
    h += '<p class="ch03-step">' + r.steps.map(function (s) {
      return '<span class="c04-stepno">' + s[0] + '</span> ' + inline(s[1]);
    }).join(' → ') + '</p>';
    h += '<p class="ch03-cap">The blocks that ran</p>' + blocksTable(p, r);
    h += '<p class="ch03-step">' + inline(r.path) + '.</p>';
    h += '<p class="ch03-cap">' + (r.stops ? "The screen: the program stops with Python's message" : 'The screen') +
      '</p><pre class="ch03-screen"><code>' + esc(r.screen) + '</code></pre>';
    return h;
  }

  function blocksPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('b04-' + id); }
    function options(list) {
      return list.map(function (c, i) { return '<option value="' + i + '">' + esc(c[1]) + '</option>'; }).join('');
    }
    $('prog').innerHTML = data.map(function (p, i) {
      return '<option value="' + i + '">' + esc(p.title) + '</option>';
    }).join('');
    function prog() { return data[parseInt($('prog').value || '0', 10)]; }
    function chosen() {
      var p = prog();
      var b = p.bills[parseInt($('bill').value || '0', 10)][0];
      var f = p.friends[parseInt($('friends').value || '0', 10)][0];
      var r = p.results[b + '|' + f];
      if (p.callLine) { r.call = 'split(' + b + ', ' + f + ')'; }
      return r;
    }
    function pictures(c) {
      CASES.forEach(function (k) { $('pic-' + k).style.display = (k === c) ? 'block' : 'none'; });
    }
    function clear() { $('answer').innerHTML = answer(prog(), null); pictures(''); }
    function fill() {
      var p = prog();
      $('billname').innerHTML = esc(p.billName);
      $('friendsname').innerHTML = esc(p.friendsName);
      $('bill').innerHTML = options(p.bills);
      $('friends').innerHTML = options(p.friends);
      $('bill').value = '0';
      $('friends').value = '0';
      clear();
    }
    /* the three path pictures are made by the page's Markdown (so their addresses are right); move them into the box */
    var slot = $('pics');
    CASES.forEach(function (k) { slot.appendChild($('pic-' + k)); });
    $('prog').onchange = fill;
    $('bill').onchange = clear;
    $('friends').onchange = clear;
    $('run').onclick = function () {
      var r = chosen();
      $('answer').innerHTML = answer(prog(), r);
      pictures(r.case);
    };
    fill();
  }

  var api = { blocksPage: blocksPage, answer: answer };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; } else { root.Ch04 = api; }
}(typeof window !== 'undefined' ? window : this));
