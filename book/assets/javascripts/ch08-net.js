/* Chapter 8, Computer networks 1 (31 Dec 2026, online plan O8-2 to O8-5): questions answered with a button; how long a file takes;
   two ways to send a message; how a switch learns; a hill between two dishes.
   seconds(), words(), startNet(), nextNet(), breakNet(), switchSend() and reach() have no page in them, so they are compared with Python (tools/ch08_test.py). */
(function (root) {
  "use strict";
  var SIZE = { KB: 1e3, MB: 1e6, GB: 1e9 }, RATE = { kbps: 1e3, Mbps: 1e6, Gbps: 1e9 }, BITS = { kbps: "kilobits", Mbps: "megabits", Gbps: "gigabits" };
  function seconds(size, su, rate, ru) { return size * SIZE[su] * 8 / (rate * RATE[ru]); }
  function num(x) {
    if (x >= 1000) { return Math.round(x).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
    return String(Number(x.toPrecision(3)));
  }
  function words(s) {
    if (s < 1) { return "less than 1 second"; }
    if (s < 60) { return num(s) + (Number(num(s)) === 1 ? " second" : " seconds"); }
    var t = s < 3600 ? Math.round(s) : Math.round(s / 60) * 60, h = Math.floor(t / 3600), m = Math.floor(t % 3600 / 60), r = t % 60, p = [];
    if (h) { p.push(num(h) + (h === 1 ? " hour" : " hours")); }
    if (m) { p.push(m + (m === 1 ? " minute" : " minutes")); }
    if (r) { p.push(r + (r === 1 ? " second" : " seconds")); }
    return p.join(" ");
  }
  function steps(size, su, rate, ru) {
    var bits = size * SIZE[su] * 8 / RATE[ru], s = seconds(size, su, rate, ru);
    var same = su[0].toLowerCase() === ru[0].toLowerCase();
    return ["Step 1. Change bytes to bits: " + num(size) + " " + su + " = " + num(size) + " \u00d7 8 = " + num(size * 8) + " " + { KB: "kilobits", MB: "megabits", GB: "gigabits" }[su] + (same ? "" : " = " + num(bits) + " " + BITS[ru]) + ".",
      "Step 2. Divide by the rate: " + num(bits) + " \u00f7 " + num(rate) + " = " + num(s) + " seconds" + (s >= 60 ? " = " + words(s) : "") + "."];
  }

  /* ---- two ways to send a message. The network: Alice - P, P - Q, P - R, Q - R, Q - S, R - S, S - Bob. The line that can break: Q - S.
     state: mode, broken, t (steps done), parts: {n, at}, path (circuit: the reserved path or null), order (as they reached Bob), phase, say */
  var LINKS = ["AP", "PQ", "PR", "QR", "QS", "RS", "SB"], UP = ["A", "P", "Q", "S", "B"], DOWN = ["A", "P", "R", "S", "B"], N = 4;
  var PLAN = { 1: { P: "Q", wait: true }, 2: { P: "R" }, 3: { P: "R" }, 4: { P: "Q" } };
  function startNet(mode, broken) {
    var parts = []; for (var i = 1; i <= N; i++) { parts.push({ n: i, at: "A", from: null }); }
    return { mode: mode, broken: !!broken, t: 0, parts: parts, path: null, order: [], phase: "start",
      say: mode === "circuit" ? "Alice has a photo in four parts. No path is reserved yet, so nothing can be sent." : "Alice\u2019s phone has cut the photo into four packets. Each has Bob\u2019s address, her own address and its number. Nothing is reserved." };
  }
  function copy(s) { return { mode: s.mode, broken: s.broken, t: s.t, parts: s.parts.map(function (p) { return { n: p.n, at: p.at, from: p.from, waited: p.waited }; }), path: s.path, order: s.order.slice(), phase: s.phase, say: s.say }; }
  function nextNet(old) {
    var s = copy(old); if (s.phase === "end") { return s; } s.t += 1;
    return s.mode === "circuit" ? nextCircuit(s) : nextPacket(s);
  }
  function nextCircuit(s) {
    if (!s.path) {
      s.path = s.broken ? DOWN : UP; s.phase = "sending";
      s.say = "A path is found and reserved: Alice, " + s.path.slice(1, 4).join(", ") + ", Bob. Until they finish, nobody else can use these lines.";
      return s;
    }
    if (s.order.length === N) { s.path = null; s.phase = "end"; s.say = "Alice and Bob have finished. The path is free again for other people."; return s; }
    var moved = false, first = true;
    s.parts.forEach(function (p) {
      if (p.at === "B") { return; }
      if (p.at === "A" && !first && s.parts.some(function (q) { return q.n < p.n && (q.at === "A" || (q.at === "P" && q.now)); })) { return; }
      first = false; p.from = p.at; p.at = s.path[s.path.indexOf(p.at) + 1]; p.now = true; moved = true;
      if (p.at === "B") { s.order.push(p.n); }
    });
    s.say = s.order.length === N ? "All four parts have arrived, in the same order as they were sent." : "The parts go along the reserved path, one behind the other." + (s.order.length ? " Arrived: " + s.order.join(", ") + "." : "");
    return s;
  }
  function nextPacket(s) {
    if (s.order.length === N) {
      s.phase = "end"; s.say = "Bob\u2019s phone reads the numbers and puts the packets in order: 1, 2, 3, 4. The photo is complete."; return s;
    }
    var turned = [];
    s.parts.forEach(function (p) {
      if (p.at === "B") { return; }
      if (p.at === "A" && p.n > s.t) { return; }                                        /* one packet leaves at each step */
      var to = { A: "P", R: "S", S: "B" }[p.at] || (p.at === "P" ? PLAN[p.n].P : "S");
      if (p.at === "Q" && p.n === 1 && (p.waited || 0) < 2 && !s.broken) { p.waited = (p.waited || 0) + 1; p.from = null; return; }
      if (p.at === "Q" && s.broken) { to = "R"; turned.push(p.n); }
      if (p.at === "P" && to === "Q" && s.broken) { to = "R"; turned.push(p.n); }
      p.from = p.at; p.at = to; if (to === "B") { s.order.push(p.n); }
    });
    var one = s.parts[0];
    s.say = turned.length ? "The line Q\u2013S is broken, so packet " + turned.join(" and packet ") + " takes the way over R." :
      s.t === 1 ? "Packet 1 leaves. The others follow, one at each step." :
      one.at === "Q" && one.waited && one.from === null ? "Packet 1 waits at Q: the line Q\u2013S is busy with other people\u2019s packets. Packet 2 goes over R." : "Each packet goes on by itself.";
    if (s.order.length) { s.say += " Arrived: " + s.order.join(", ") + "."; }
    if (s.order.length === N) { s.say = "All four packets have arrived, in the order " + s.order.join(", ") + "."; }
    return s;
  }
  function breakNet(old) {
    var s = copy(old); s.broken = !s.broken;
    if (!s.broken) { s.say = "The line Q\u2013S is repaired."; return s; }
    if (s.mode === "circuit" && s.path === UP) {
      var lost = s.parts.filter(function (p) { return p.at !== "B"; });
      s.path = null; if (!lost.length) { s.phase = "end"; s.say = "The line Q\u2013S is broken, but all four parts had already arrived."; return s; }
      lost.forEach(function (p) { p.at = "A"; p.from = null; }); s.phase = "cut";
      s.say = "The line Q\u2013S is broken, and the connection ends at once. A new path must be reserved, and " + (lost.length > 1 ? "parts " : "part ") + lost.map(function (p) { return p.n; }).join(", ") + " must be sent again.";
    } else { s.say = "The line Q\u2013S is broken." + (s.mode === "packet" && s.phase !== "end" && s.order.length < N ? " Nothing stops: watch which way the packets take." : ""); }
    return s;
  }

  /* ---- how a switch learns: table = { name: socket } */
  var WHO = ["Carol", "Dave", "Frank", "Grace"];
  function switchSend(table, from, to) {
    var t = {}, k; for (k in table) { t[k] = table[k]; }
    var isNew = !(from in t); t[from] = WHO.indexOf(from) + 1;
    var known = to in table, out = known ? [table[to]] : [1, 2, 3, 4].filter(function (n) { return n !== t[from]; });
    return { table: t, out: out, known: known, isNew: isNew };
  }

  /* ---- a hill between two dishes */
  function reach(wave, land) {
    if (wave === "radio") { return { ok: true, say: land === "flat" ? "Radio waves go out in all directions. Some of them reach the other side." : "Radio waves go out in all directions and need no line of sight. They reach the other side in spite of the hill." }; }
    if (land === "flat") { return { ok: true, say: "Nothing stands between the two dishes. There is a line of sight, and the signal arrives." }; }
    if (land === "hill") { return { ok: false, say: "Microwaves go straight. The hill stands in the line of sight, and the signal does not arrive." }; }
    return { ok: true, say: "A tower on the hill sees both dishes. It takes in the signal and sends it on: two lines of sight in the place of one." };
  }
  root.Ch08Net = { seconds: seconds, words: words, steps: steps, startNet: startNet, nextNet: nextNet, breakNet: breakNet, switchSend: switchSend, reach: reach, LINKS: LINKS };
  if (typeof module !== "undefined") { module.exports = root.Ch08Net; }
  if (typeof document === "undefined") { return; }

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined) { e.textContent = text; } return e; }
  function button(text, f, cls) { var b = el("button", cls || "", text); b.type = "button"; b.addEventListener("click", f); return b; }

  /* ---- questions answered with a button: the answer below opens after the choice */
  function picks() {
    var all = Array.prototype.slice.call(document.querySelectorAll(".c08pick")), done = 0, right = 0;
    if (!all.length) { return; }
    var score = el("p", "c08score"), text = el("span"); score.setAttribute("aria-live", "polite");
    function show() { text.textContent = done ? "Answered: " + done + " of " + all.length + ". Right the first time: " + right + ". " : "Choose an answer; the reason opens below it. "; }
    var resets = [];
    all.forEach(function (p) {
      var fold = p.nextElementSibling, say = el("span", "c08say"), first = true, bs;
      say.setAttribute("aria-live", "polite");
      bs = p.dataset.options.split("|").map(function (o) {
        var b = button(o, function () {
          var good = o === p.dataset.answer;
          if (first) { first = false; done += 1; if (good) { right += 1; } }
          bs.forEach(function (x) { x.className = ""; });
          b.className = good ? "right" : "wrong"; say.textContent = good ? "\u2713 Right" : "\u2717 Not this one";
          if (fold && fold.tagName === "DETAILS") { fold.open = true; }
          show();
        });
        p.appendChild(b); return b;
      });
      p.appendChild(say);
      resets.push(function () { first = true; bs.forEach(function (x) { x.className = ""; }); say.textContent = ""; if (fold && fold.tagName === "DETAILS") { fold.open = false; } });
    });
    score.appendChild(text); score.appendChild(button("Start again", function () { done = right = 0; resets.forEach(function (f) { f(); }); show(); }, "c08again"));
    var last = all[all.length - 1].nextElementSibling; last.parentNode.insertBefore(score, last.nextSibling); show();
  }

  /* ---- how long will it take? */
  function time(box) {
    function field(label, value, units, unit) {
      var l = el("label", "", label + " "), i = el("input"), s = el("select"); i.type = "number"; i.min = "1"; i.max = "100000"; i.value = value; i.setAttribute("aria-label", label);
      s.setAttribute("aria-label", label + ", unit"); units.forEach(function (u) { var o = el("option", "", u); o.value = u; s.appendChild(o); }); s.value = unit;
      l.appendChild(i); l.appendChild(s); i.addEventListener("input", draw); s.addEventListener("change", draw); return { l: l, i: i, s: s };
    }
    box.textContent = "";
    var a = field("Size of the file:", 5, ["KB", "MB", "GB"], "MB"), b = field("Speed of the line:", 20, ["kbps", "Mbps", "Gbps"], "Mbps");
    var bar = el("p"), out = el("div"), bars = el("div", "c08bars"); out.setAttribute("aria-live", "polite");
    [["The photo of the book", 5, "MB", 20, "Mbps"], ["A song", 4, "MB", 8, "Mbps"], ["A film", 2, "GB", 50, "Mbps"]].forEach(function (x) {
      bar.appendChild(button(x[0], function () { a.i.value = x[1]; a.s.value = x[2]; b.i.value = x[3]; b.s.value = x[4]; draw(); }, "light"));
    });
    [bar, a.l, b.l, out, bars].forEach(function (x) { box.appendChild(x); }); draw();
    function draw() {
      var n = Number(a.i.value), r = Number(b.i.value); out.textContent = ""; bars.textContent = "";
      if (!(n >= 1 && r >= 1 && n <= 100000 && r <= 100000)) { out.appendChild(el("p", "c11say", "Type two numbers from 1 to 100000.")); return; }
      steps(n, a.s.value, r, b.s.value).forEach(function (t) { out.appendChild(el("p", "c11say", t)); });
      [["Half the speed", 0.5], ["Your speed", 1], ["Twice the speed", 2]].forEach(function (x) {
        var s = seconds(n, a.s.value, r * x[1], b.s.value), row = el("div", "c08bar"), w = el("div", "c08track"), f = el("div", x[1] === 1 ? "now" : ""); f.style.width = 50 / x[1] + "%";
        row.appendChild(el("span", "", x[0])); w.appendChild(f); row.appendChild(w); row.appendChild(el("span", "", words(s))); bars.appendChild(row);
      });
    }
  }

  /* ---- drawing */
  function svg(tag, at, text) { var e = document.createElementNS("http://www.w3.org/2000/svg", tag); Object.keys(at).forEach(function (k) { e.setAttribute(k, at[k]); }); if (text !== undefined) { e.textContent = text; } return e; }
  function stage(w, h, label) { return svg("svg", { viewBox: "0 0 " + w + " " + h, "class": "c08svg", role: "img", "aria-label": label }); }
  function ln(g, a, b, cls) { g.appendChild(svg("line", { x1: a[0], y1: a[1], x2: b[0], y2: b[1], "class": cls })); }
  function words2(g, x, y, t, cls) { g.appendChild(svg("text", { x: x, y: y, "class": cls || "" }, t)); }

  var AT = { A: [50, 130], P: [170, 130], Q: [300, 50], R: [300, 210], S: [430, 130], B: [550, 130] };
  function net(box) {
    box.textContent = ""; var s, mode = "circuit";
    var bar = el("p"), pic = el("div"), say = el("p", "c08big"), bar2 = el("p"); say.setAttribute("aria-live", "polite");
    var m = [["Circuit switching", "circuit"], ["Packet switching", "packet"]].map(function (x) { var b = button(x[0], function () { mode = x[1]; s = startNet(mode, false); draw(); }); b.dataset.m = x[1]; bar.appendChild(b); return b; });
    var next = button("Next step", function () { s = nextNet(s); draw(); }), cut = button("", function () { s = breakNet(s); draw(); }, "light"), again = button("Start again", function () { s = startNet(mode, false); draw(); }, "light");
    [next, cut, again].forEach(function (b) { bar2.appendChild(b); }); [bar, pic, say, bar2].forEach(function (x) { box.appendChild(x); });
    s = startNet(mode, false); draw();
    function draw() {
      m.forEach(function (b) { var on = b.dataset.m === mode; b.className = on ? "" : "light"; b.setAttribute("aria-pressed", on); });
      cut.textContent = s.broken ? "Repair the line Q\u2013S" : "Break the line Q\u2013S"; next.disabled = s.phase === "end"; next.hidden = next.disabled; say.textContent = s.say;
      var g = stage(600, 270, "The network between Alice and Bob. " + s.say), used = {}; pic.textContent = "";
      if (s.path) { for (var i = 1; i < s.path.length; i++) { used[s.path[i - 1] + s.path[i]] = 1; } }
      LINKS.forEach(function (l) { var bad = l === "QS" && s.broken; ln(g, AT[l[0]], AT[l[1]], bad ? "bad" : used[l] ? "kept" : "link"); if (bad) { words2(g, 365, 99, "\u2717", "cross"); } });
      ["P", "Q", "R", "S"].forEach(function (n) { g.appendChild(svg("circle", { cx: AT[n][0], cy: AT[n][1], r: 19, "class": "node" })); words2(g, AT[n][0], AT[n][1] + 6, n, "in"); });
      [["A", "Alice"], ["B", "Bob"]].forEach(function (x) { g.appendChild(svg("rect", { x: AT[x[0]][0] - 16, y: AT[x[0]][1] - 28, width: 32, height: 56, rx: 5, "class": "phone" })); words2(g, AT[x[0]][0], AT[x[0]][1] - 38, x[1], "name"); });
      var here = {}; s.parts.forEach(function (p) { (here[p.at] = here[p.at] || []).push(p); });
      var inOrder = s.phase === "end" ? here.B && here.B.map(function (p) { return p.n; }).sort() : s.order;
      Object.keys(here).forEach(function (n) {
        here[n].forEach(function (p, i) {
          var k = n === "B" ? inOrder.indexOf(p.n) : i, end = n === "A" || n === "B", c = here[n].length;
          var x = end ? AT[n][0] - 33 + 22 * k : AT[n][0] - 11 * (c - 1) + 22 * k, y = end ? AT[n][1] + 46 : AT[n][1] + (n === "Q" ? -33 : 33);
          g.appendChild(svg("rect", { x: x - 10, y: y - 10, width: 20, height: 20, rx: 2, "class": "part" })); words2(g, x, y + 5, String(p.n), "num");
        });
      });
      pic.appendChild(g);
    }
  }

  var STORY = [["Carol", "Frank"], ["Frank", "Carol"], ["Carol", "Frank"], ["Dave", "Carol"]];
  function sw(box) {
    box.textContent = ""; var table, k, last;
    function sel(label) { var l = el("label", "", label + " "), s = el("select"); s.setAttribute("aria-label", label); WHO.forEach(function (w) { var o = el("option", "", w); o.value = w; s.appendChild(o); }); l.appendChild(s); s.addEventListener("change", function () { go.disabled = a.value === b.value; }); bar.appendChild(l); return s; }
    var bar = el("p"), a = sel("From:"), b = sel("To:"), go = button("Send", send), two = el("div", "c13two"), pic = el("div"), tab = el("div"), say = el("p", "c08big"); say.setAttribute("aria-live", "polite");
    bar.appendChild(go); bar.appendChild(button("Start again", start, "light")); two.appendChild(pic); two.appendChild(tab); [bar, two, say].forEach(function (x) { box.appendChild(x); }); pic.className = "wide"; start();
    function preset() { var x = STORY[k]; if (x) { a.value = x[0]; b.value = x[1]; } go.disabled = a.value === b.value; }
    function start() { table = {}; k = 0; last = null; preset(); draw(); say.textContent = "The switch has just been turned on. Its table is empty: it does not know who is at which socket. Press Send."; }
    function send() {
      var f = a.value, t = b.value, r = switchSend(table, f, t); table = r.table; last = { from: f, to: t, out: r.out, isNew: r.isNew };
      say.textContent = (r.isNew ? "The file comes in at socket " + table[f] + ". The switch writes down: " + f + " is at socket " + table[f] + ". " : f + " is already in the table. ") +
        (r.known ? "It finds " + t + " in its table and sends the file only to socket " + r.out[0] + "." : "It does not know " + t + " yet. So it sends the file to all the others, and only " + t + " keeps it.") +
        (k === 3 ? " Now choose the names yourself." : ""); k += 1; preset(); draw();
    }
    function draw() {
      var g = stage(440, 230, "A switch with four computers"), X = [55, 165, 275, 385]; pic.textContent = tab.textContent = "";
      WHO.forEach(function (w, i) {
        var top = [160 + 40 * i, 78], bot = [X[i], 150], inn = last && last.from === w, out = last && last.out.indexOf(i + 1) >= 0;
        ln(g, top, bot, inn ? "came" : out ? "went" : "link");
        g.appendChild(svg("rect", { x: X[i] - 32, y: 150, width: 64, height: 42, rx: 4, "class": out && last.to === w ? "pc got" : "pc" }));
        words2(g, X[i], 176, w, "name"); words2(g, X[i], 212, !last ? "" : inn ? "sends" : out ? (last.to === w ? "keeps it" : "ignores it") : "gets nothing", "small");
      });
      g.appendChild(svg("rect", { x: 130, y: 20, width: 180, height: 58, rx: 6, "class": "node" })); words2(g, 220, 42, "Switch", "in"); WHO.forEach(function (w, i) { words2(g, 160 + 40 * i, 68, String(i + 1), "in"); });
      pic.appendChild(g); tab.appendChild(el("strong", "", "The table of the switch"));
      var t = el("table", "c12rows"), h = el("tr"); ["MAC address of", "Socket"].forEach(function (c) { h.appendChild(el("th", "", c)); }); t.appendChild(h);
      WHO.forEach(function (w) { if (w in table) { var r = el("tr"), n = last && last.isNew && last.from === w; [w, table[w]].forEach(function (v) { r.appendChild(el("td", n ? "key" : "", String(v))); }); t.appendChild(r); } });
      if (!Object.keys(table).length) { var r = el("tr"), d = el("td", "", "(empty)"); d.colSpan = 2; r.appendChild(d); t.appendChild(r); } tab.appendChild(t);
    }
  }

  function hill(box) {
    box.textContent = ""; var wave = "micro", land = "flat", all = [], pic = el("div"), say = el("p", "c08big"); say.setAttribute("aria-live", "polite");
    function row(items, set, get) { var p = el("p"); items.forEach(function (x) { var b = button(x[0], function () { set(x[1]); draw(); }); all.push(function () { var on = get() === x[1]; b.className = on ? "" : "light"; b.setAttribute("aria-pressed", on); }); p.appendChild(b); }); box.appendChild(p); }
    row([["Microwaves", "micro"], ["Radio waves", "radio"]], function (v) { wave = v; }, function () { return wave; });
    row([["No hill", "flat"], ["A hill between them", "hill"], ["A tower on the hill", "tower"]], function (v) { land = v; }, function () { return land; });
    box.appendChild(pic); box.appendChild(say); draw();
    function draw() {
      all.forEach(function (f) { f(); }); var r = reach(wave, land), g = stage(600, 220, r.say), i; say.textContent = (r.ok ? "\u2713 " : "\u2717 ") + r.say; pic.textContent = "";
      if (wave === "radio") { for (i = 1; i <= 7; i++) { g.appendChild(svg("circle", { cx: 60, cy: 110, r: 70 * i, "class": "ring" })); } }
      if (land !== "flat") { g.appendChild(svg("path", { d: "M170 200 Q300 -60 430 200 Z", "class": "hill" })); words2(g, 300, 170, "hill", "in"); }
      ln(g, [0, 200], [600, 200], "ground"); [60, 540].forEach(function (x) { ln(g, [x, 200], [x, 110], "mast"); });
      if (land === "tower") { ln(g, [300, 70], [300, 32], "mast"); g.appendChild(svg("circle", { cx: 300, cy: 30, r: 8, "class": "dish" })); }
      if (wave === "micro") {
        if (land === "flat") { ln(g, [72, 110], [528, 110], "beam"); } else if (land === "hill") { ln(g, [72, 110], [205, 110], "beam"); words2(g, 214, 117, "\u2717", "cross"); } else { ln(g, [72, 106], [292, 32], "beam"); ln(g, [308, 32], [528, 106], "beam"); }
      }
      [60, 540].forEach(function (x) { g.appendChild(svg("circle", { cx: x, cy: 110, r: 11, "class": x === 540 && !r.ok ? "dish off" : "dish" })); }); words2(g, 60, 216, "sender", "small"); words2(g, 540, 216, "receiver", "small"); pic.appendChild(g);
    }
  }
  document.addEventListener("DOMContentLoaded", function () {
    picks(); [["c08-time", time], ["c08-net", net], ["c08-switch", sw], ["c08-hill", hill]].forEach(function (x) { var e = document.getElementById(x[0]); if (e) { x[1](e); } });
  });
})(typeof window === "undefined" ? globalThis : window);
