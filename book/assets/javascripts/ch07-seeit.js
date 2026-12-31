/* Chapter 7 Stack: the two See it pages, "the stack" and "matching parentheses" (31 Dec 2026; online plan
   ch07-online-plan-v1.md, section 6, O7-4 approved). Nothing is run in the browser as Python. This script works each
   press the way Python does, and tools/ch07_page_test.js checks it against Python: 300 runs of stack presses on real
   Python lists, and 205 expressions through the printed brackets_match() (tools/ch07_seeit.py makes the cases).
   Used by: see-it-the-stack, see-it-matching-parentheses. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  /* a value as Python's repr() writes it: numbers, and one-character strings such as '(' */
  function py(v) {
    if (Array.isArray(v)) { return '[' + v.map(py).join(', ') + ']'; }
    if (typeof v === 'string') { return "'" + v.replace(/\\/g, '\\\\').replace(/'/g, "\\'") + "'"; }
    if (v === null) { return 'None'; }
    if (v === true) { return 'True'; }
    if (v === false) { return 'False'; }
    return String(v);
  }

  /* ---------------------------------------------------------------- one operation on a list kept as a stack */
  function op(stack, name, value, front) {
    var s = stack.slice(), r = { line: '', gives: '', err: '' };
    if (name === 'push') { r.line = 'stack.append(' + value + ')'; s.push(value); r.gives = 'None'; }
    else if (name === 'pop') {
      r.line = front ? 'stack.pop(0)' : 'stack.pop()';
      if (!s.length) { r.err = 'IndexError: pop from empty list'; }
      else { r.gives = py(front ? s.shift() : s.pop()); }
    } else if (name === 'peek') {
      r.line = 'stack[-1]';
      if (!s.length) { r.err = 'IndexError: list index out of range'; } else { r.gives = py(s[s.length - 1]); }
    } else if (name === 'empty') { r.line = 'len(stack) == 0'; r.gives = py(s.length === 0); }
    else if (name === 'size') { r.line = 'len(stack)'; r.gives = String(s.length); }
    r.stack = s;
    r.list = py(s);
    return r;
  }
  /* a number typed in the box: a whole number of up to six digits, or null */
  function typed(text) {
    var t = String(text).trim();
    return /^[0-9]{1,6}$/.test(t) ? parseInt(t, 10) : null;
  }

  function drawStack(s, room, cls) {
    var h = '<div class="c07-stack" data-items="' + esc(py(s)) + '">', i;
    for (i = room - 1; i >= 0; i--) {
      if (i < s.length) {
        h += '<div class="c07-cell' + (i === s.length - 1 ? ' c07-top' : '') + (cls && i === s.length - 1 ? ' ' + cls : '') +
          '"><span class="c07-idx">' + i + '</span><code>' + esc(typeof s[i] === 'string' ? s[i] : String(s[i])) +
          '</code>' + (i === s.length - 1 ? '<span class="c07-tag">[-1] top</span>' : '') + '</div>';
      }
    }
    if (!s.length) { h += '<div class="c07-none">(empty)</div>'; }
    return h + '<div class="c07-base"></div></div>';
  }
  /* the heights after each press, as a step line; 0 is the start; the scale grows with the stack, from 4 */
  function graph(heights) {
    var room = Math.max(4, Math.max.apply(null, heights)), w = 520, hh = 120, n = Math.max(heights.length - 1, 10), dx = (w - 40) / n, dy = (hh - 25) / room, i,
      pts = [], x, y;
    for (i = 0; i < heights.length; i++) {
      x = 30 + i * dx; y = hh - 15 - heights[i] * dy;
      if (i) { pts.push(x.toFixed(1) + ',' + (hh - 15 - heights[i - 1] * dy).toFixed(1)); }
      pts.push(x.toFixed(1) + ',' + y.toFixed(1));
    }
    var g = '<svg class="c07-graph" viewBox="0 0 ' + w + ' ' + hh + '" data-heights="' + heights.join(',') + '">' +
      '<line x1="30" y1="' + (hh - 15) + '" x2="' + (w - 5) + '" y2="' + (hh - 15) + '" class="c07-axis"/>' +
      '<line x1="30" y1="5" x2="30" y2="' + (hh - 15) + '" class="c07-axis"/>' +
      '<text x="24" y="' + (hh - 12) + '" class="c07-gl">0</text>' +
      '<text x="24" y="' + (hh - 15 - room * dy + 4).toFixed(1) + '" class="c07-gl">' + room + '</text>';
    if (pts.length > 1) { g += '<polyline points="' + pts.join(' ') + '" class="c07-line"/>'; }
    for (i = 0; i < heights.length; i++) {
      g += '<circle cx="' + (30 + i * dx).toFixed(1) + '" cy="' + (hh - 15 - heights[i] * dy).toFixed(1) +
        '" r="3" class="c07-dot"/>';
    }
    return g + '</svg>';
  }

  /* ---------------------------------------------------------------- See it: the stack */
  function stackPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('s07-' + id); }
    var stack, log, heights;
    $('amount').innerHTML = data.amounts.map(function (a) { return '<option value="' + a + '">' + a + '</option>'; })
      .join('');
    function show(last, note) {
      var cls = last && last.err ? 'c07-under' : '';
      $('stack').innerHTML = drawStack(stack, data.room, cls);
      $('list').innerHTML = '<p class="ch03-cap">The Python list</p><pre class="ch03-screen"><code>stack = ' +
        esc(py(stack)) + '</code></pre>';
      var said = '';
      if (note) { said = '<p class="c07-note">' + esc(note) + '</p>'; }
      else if (last) {
        said = '<p class="ch03-cap">The line</p><pre class="ch03-screen"><code>' + esc(last.line) + '</code></pre>' +
          (last.err ? '<p class="c07-err"><b>Underflow:</b> the stack is empty, so there is nothing to give. ' +
            'Python stops with <code>' + esc(last.err) + '</code>; a program tests <code>len(stack) == 0</code> first.</p>'
            : '<p>It gives <code class="c07-gives">' + esc(last.gives) + '</code>' +
            (last.line.indexOf('pop(0)') >= 0 ? ': the bottom item, the first one in. The others moved down one ' +
              'place: this is a queue, not a stack.' : last.line.indexOf('append') >= 0 ? ': a push gives nothing back.'
              : '') + '</p>');
      } else { said = '<p class="ch03-step">Press a button. The stack is empty.</p>'; }
      $('said').innerHTML = said;
      $('graph').innerHTML = graph(heights);
      $('log').innerHTML = log.length ? '<table class="ch03-prog c07-log"><tr><td>Press</td><td>The line</td><td>' +
        'It gives</td><td>stack after it</td></tr>' + log.map(function (r, k) {
          return '<tr><td class="ch03-num">' + (k + 1) + '</td><td><code>' + esc(r.line) + '</code></td><td><code>' +
            esc(r.err ? r.err : r.gives) + '</code></td><td><code>' + esc(r.list) + '</code></td></tr>';
        }).join('') + '</table>' : '';
    }
    function press(name) {
      var value = null, note = '';
      if (name === 'push') {
        if (stack.length >= data.room) { show(null, 'The picture has room for ' + data.room + ' items; a Python list ' +
          'would go on growing. Pop one first.'); return; }
        var own = $('own').value;
        if (String(own).trim() !== '') {
          value = typed(own);
          if (value === null) { show(null, 'Type a whole number, such as 1299, or leave the box empty to push the ' +
            'amount chosen in the list.'); return; }
          $('own').value = '';                 /* the next push uses the list again */
        } else { value = parseInt($('amount').value, 10); }
      }
      var r = op(stack, name, value, $('mode').value === 'bottom');
      stack = r.stack;
      log.push(r);
      heights.push(stack.length);
      show(r, note);
    }
    ['push', 'pop', 'peek', 'empty', 'size'].forEach(function (n) { $(n).onclick = function () { press(n); }; });
    $('reset').onclick = function () { stack = []; log = []; heights = [0]; show(null); };
    $('mode').onchange = function () { show(log.length ? log[log.length - 1] : null); };
    $('reset').onclick();
  }

  /* ---------------------------------------------------------------- brackets_match(), a character at a time */
  function bmSteps(expr) {
    var stack = [], screen = [], steps = [{ case: 'start', at: -1, stack: [], screen: '' }], i, ch, c;
    for (i = 0; i < expr.length; i++) {
      ch = expr[i];
      if (ch === '(') { stack.push(ch); screen.push(ch + ' push ' + py(stack)); c = 'open'; }
      else if (ch === ')') {
        if (!stack.length) {
          screen.push(ch + ' nothing to pop'); screen.push('False');
          steps.push({ case: 'empty', at: i, stack: [], screen: screen.join('\n'), result: false });
          return steps;
        }
        stack.pop(); screen.push(ch + ' pop  ' + py(stack)); c = 'close';
      } else { c = 'other'; }
      steps.push({ case: c, at: i, stack: stack.slice(), screen: screen.join('\n') });
    }
    screen.push(py(stack.length === 0));
    steps.push({ case: 'end', at: expr.length, stack: stack.slice(), screen: screen.join('\n'),
      result: stack.length === 0 });
    return steps;
  }
  var SAY = {
    start: 'Steps 1 and 2: the function starts with an empty stack.',
    open: 'is a <code>(</code>: step 5 pushes it.',
    other: 'is neither bracket: step 6 sends it back to step 3, and the stack does not change.',
    close: 'is a <code>)</code> and the stack has a <code>(</code>: step 9 pops it.',
    empty: 'is a <code>)</code> but the stack is empty: step 8 returns <code>False</code> at once, without reading ' +
      'the rest.',
    end: 'No character is left: step 10 returns <code>len(stack) == 0</code>.'
  };
  var CASES = ['start', 'open', 'other', 'close', 'empty', 'end'];

  function bracketsPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('s75-' + id); }
    var expr, steps, k;
    $('expr').innerHTML = data.presets.map(function (p, i) {
      return '<option value="' + i + '">' + esc(p.expr) + '</option>';
    }).join('');
    function load(e, given) { expr = e; steps = given || bmSteps(e); k = 0; show(); }
    function show() {
      var s = steps[k], i, h = '<div class="c07-chars" data-at="' + s.at + '">';
      for (i = 0; i < expr.length; i++) {
        h += '<span class="c07-ch' + (i === s.at ? ' c07-now' : i < s.at ? ' c07-read' : '') + '">' +
          esc(expr[i]) + '</span>';
      }
      $('chars').innerHTML = h + (expr.length ? '' : '<span class="c07-none">(no characters)</span>') + '</div>';
      var say = s.case === 'start' || s.case === 'end' ? SAY[s.case] : 'Character ' + (s.at + 1) + ', <code>' +
        esc(expr[s.at]) + '</code>, ' + SAY[s.case];
      if ('result' in s) {
        say += ' The function returns <b><code>' + py(s.result) + '</code></b>' + (s.result ? ': the parentheses match.'
          : s.case === 'empty' ? ': a <code>)</code> came before its <code>(</code>.' :
            ': ' + s.stack.length + ' <code>(</code> left on the stack.');
      }
      $('say').innerHTML = say;
      $('stack').innerHTML = '<p class="ch03-cap"><code>stack = ' + esc(py(s.stack)) + '</code></p>' +
        drawStack(s.stack, Math.max(4, s.stack.length));
      $('screen').innerHTML = '<p class="ch03-cap">The printed program shows</p><pre class="ch03-screen"><code>' +
        esc(s.screen === '' ? '(nothing yet)' : s.screen) + '</code></pre>';
      CASES.forEach(function (c) {
        var el = doc.getElementById('s75-pic-' + c);
        if (el) { el.style.display = c === s.case ? 'block' : 'none'; }
      });
      $('next').disabled = k === steps.length - 1;
    }
    $('next').onclick = function () { if (k < steps.length - 1) { k++; show(); } };
    $('reset').onclick = function () { k = 0; show(); };
    $('expr').onchange = function () { var p = data.presets[+$('expr').value]; load(p.expr, p.steps); };
    $('use').onclick = function () { load(String($('own').value).slice(0, 30)); };
    $('expr').value = '0';
    $('expr').onchange();
  }

  var api = { stackPage: stackPage, bracketsPage: bracketsPage, op: op, typed: typed, bmSteps: bmSteps, py: py };
  if (typeof module !== 'undefined' && module.exports) { module.exports = api; } else { root.Ch07 = api; }
}(typeof window !== 'undefined' ? window : this));
