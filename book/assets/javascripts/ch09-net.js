/* Chapter 9, Computer networks 2 (31 Dec 2026, online plan O9-2 to O9-6): break a cable; three messages at the same time; match the jobs;
   take a URL apart; from the click to the page; draw your own layout.
   groups(), tell(), STEPS, urlParts(), urlDiff(), CLICK and judge() have no page in them, so they are compared with Python (tools/ch09_test.py). */
(function (root) {
  "use strict";
  /* ---- break a cable. A part is a cable or a switch; ends: what a cable joins. "main" is the main cable: it is one part, and it works or it does not. */
  function cable(who, to) { return { id: who, kind: "cable", ends: [who, to], name: "the cable of " + who + "\u2019s computer" }; }
  var FIVE = ["Carol", "Dave", "Frank", "Grace", "Heidi"], G1 = ["Carol", "Dave", "Frank"], G2 = ["Grace", "Heidi", "Ivan"];
  var NET = {
    bus: { pcs: FIVE, parts: [{ id: "main", kind: "node", name: "the main cable" }].concat(FIVE.map(function (w) { return cable(w, "main"); })) },
    star: { pcs: FIVE, parts: [{ id: "switch", kind: "node", name: "the switch" }].concat(FIVE.map(function (w) { return cable(w, "switch"); })) },
    tree: { pcs: G1.concat(G2), parts: [{ id: "main", kind: "node", name: "the main cable" }, { id: "switch 1", kind: "node", name: "switch 1" }, { id: "switch 2", kind: "node", name: "switch 2" },
      { id: "up 1", kind: "cable", ends: ["switch 1", "main"], name: "the cable from switch 1 to the main cable" }, { id: "up 2", kind: "cable", ends: ["switch 2", "main"], name: "the cable from switch 2 to the main cable" }]
      .concat(G1.map(function (w) { return cable(w, "switch 1"); }), G2.map(function (w) { return cable(w, "switch 2"); })) }
  };
  function groups(shape, broken) {                                  /* the computers that can reach each other, group by group */
    var n = NET[shape], seen = {}, out = [];
    function ok(id) { return broken.indexOf(id) < 0; }
    n.pcs.forEach(function (first) {
      if (seen[first]) { return; }
      var todo = [first], been = {}, g = []; been[first] = true;
      while (todo.length) {
        var at = todo.pop(); if (n.pcs.indexOf(at) >= 0) { g.push(at); seen[at] = true; }
        n.parts.forEach(function (p) {
          if (p.kind !== "cable" || !ok(p.id) || p.ends.indexOf(at) < 0) { return; }
          var other = p.ends[0] === at ? p.ends[1] : p.ends[0];
          if (!been[other] && (n.pcs.indexOf(other) >= 0 || ok(other))) { been[other] = true; todo.push(other); }
        });
      }
      out.push(n.pcs.filter(function (w) { return g.indexOf(w) >= 0; }));
    });
    return out;
  }
  function list(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }
  function tell(shape, broken) {
    var g = groups(shape, broken), big = g.filter(function (x) { return x.length > 1; }), alone = [];
    g.forEach(function (x) { if (x.length === 1) { alone.push(x[0]); } });
    if (!broken.length) { return "Nothing is broken. Every computer can reach every other."; }
    if (!big.length) { return "No computer can reach another. The whole network stops."; }
    var s = big.map(function (x) { return list(x) + " still reach each other."; }).join(" ");
    if (big.length > 1) { s += " But the two groups are cut off from each other."; }
    if (alone.length) { s += " " + list(alone) + (alone.length === 1 ? " is" : " are") + " cut off."; }
    return s;
  }
  function why(shape, id) {
    if (id === "main") { return shape === "bus" ? "All the computers share the main cable." : "Inside each group the switch still works. Only the way from group to group is gone."; }
    if (id === "switch") { return "In a star everything goes through the switch."; }
    if (id.indexOf("switch") === 0) { return "Only the group of this switch depends on it."; }
    if (id.indexOf("up") === 0) { return "This cable leads out of the group. Inside the group nothing changes."; }
    return "Only this computer uses this cable.";
  }

  /* ---- three messages at the same time: [place now, place before, protocol, what is sent, sentence]; places: C Carol, 1 and 2 the mail servers, R the right-hand side */
  var STEPS = [
    { call: ["C", "", "", "voice", "Carol wants to speak to Frank in the factory."], mail: ["C", "", "", "mail", "She has written an e-mail to Bob."], web: ["C", "", "", "request", "She clicks on a page of the store\u2019s website."] },
    { call: ["R", "C", "VoIP", "voice", "Her voice goes to Frank in packets, and his voice comes back to her."], mail: ["1", "C", "SMTP", "mail", "The e-mail goes to Carol\u2019s mail server."], web: ["R", "C", "HTTPS", "request", "Her browser asks the web server for the page."] },
    { call: ["C", "R", "VoIP", "voice", "The two are still talking. The voices go both ways."], mail: ["2", "1", "SMTP", "mail", "Carol\u2019s mail server sends it on to Bob\u2019s mail server."], web: ["C", "R", "HTTPS", "page", "The web server sends the page. Carol can read it."] },
    { call: ["C", "", "", "", "The call is over."], mail: ["2", "", "", "mail", "The e-mail waits. Bob\u2019s computer is switched off."], web: ["C", "", "", "page", "Finished: the page is on Carol\u2019s screen."] },
    { call: ["C", "", "", "", "The call is over."], mail: ["2", "R", "POP3", "Bob asks", "Bob switches on his computer. It asks his mail server for new e-mails."], web: ["C", "", "", "page", "Finished."] },
    { call: ["C", "", "", "", "The call is over."], mail: ["R", "2", "POP3", "mail", "The e-mail comes to Bob\u2019s computer. All three jobs are done."], web: ["C", "", "", "page", "Finished."] }
  ];
  /* ---- take a URL apart. Nothing is sent anywhere: the address is only cut into its parts here. */
  var STORE = "https://www.example.com/shirts/blue.html";
  function urlParts(text) {
    var t = text.trim(), m = /^([a-z][a-z0-9+.-]*):\/\/(.*)$/i.exec(t), r = { protocol: "", domain: "", path: "", notes: [], error: "" };
    if (!t) { r.error = "Type an address."; return r; }
    if (/\s/.test(t)) { r.error = "A URL has no spaces in it."; return r; }
    if (t.indexOf("\\") >= 0) { r.error = "A URL uses the slash /, not the backslash \\."; return r; }
    if (!m && /^(https?|ftp):/i.test(t)) { r.error = "After the protocol come a colon and two slashes: ://"; return r; }
    if (!m && t.indexOf("@") > 0) { r.error = "This is an e-mail address, not a URL. It names a person\u2019s mailbox, not a web page."; return r; }
    if (m && ["http", "https", "ftp"].indexOf(m[1].toLowerCase()) < 0) { r.error = "\u201c" + m[1] + "\u201d is not a protocol of this chapter. Try http, https or ftp."; return r; }
    var rest = m ? m[2] : t, i = rest.indexOf("/"), domain = i < 0 ? rest : rest.slice(0, i);
    if (!/^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}$/i.test(domain)) { r.error = domain ? "\u201c" + domain + "\u201d is not a complete domain name. It needs a dot, as in example.com." : "The domain name is missing."; return r; }
    r.protocol = m ? m[1].toLowerCase() : ""; r.domain = domain; r.path = i < 0 ? "" : rest.slice(i);
    if (!m) { r.notes.push("You left out the protocol. A browser adds it by itself."); }
    if (r.path === "" || r.path === "/") { r.notes.push("There is no path, so the web server sends the home page."); }
    [[".gov.in", "the Indian government"], [".in", "India"], [".com", "business"], [".org", "an organisation"]].some(function (x) {
      if (domain.toLowerCase().slice(-x[0].length) === x[0]) { r.notes.push(x[0] + " is a hint: " + x[1] + "."); return true; } return false;
    });
    return r;
  }
  function urlDiff(r) {                                             /* compared with the page of the store in Figure 9.6 */
    var a = urlParts(STORE); if (r.error) { return ""; }
    if (r.domain.toLowerCase() !== a.domain) { return "Another domain name: another website."; }
    if ((r.path || "/") !== a.path) { return "The same domain name, another path: another page of the store\u2019s website."; }
    return r.protocol && r.protocol !== a.protocol ? "The same page, asked for with another protocol." : "This is the store\u2019s page itself.";
  }

  /* ---- from the click to the page: [from, to, what is sent, sentence]; B browser, D DNS server, W web server */
  var CLICK = {
    right: [["", "", "", "Alice wants to see the blue shirt. She types www.example.com/shirts/blue.html in her browser. Press Next."],
      ["B", "D", "which number?", "The browser asks a DNS server: which IP address belongs to www.example.com? Only the name goes there, not the path."],
      ["D", "B", "the number", "The DNS server finds the name in its list and answers with the IP address."],
      ["B", "W", "HTTPS request", "Now the browser knows the number. It asks the web server with this number: please send /shirts/blue.html."],
      ["W", "B", "the page", "The web server sends the page, written in HTML. The browser shows it to Alice."]],
    wrong: [["", "", "", "Alice types www.exampel.com/shirts/blue.html. Two letters have changed places. Suppose that no website has this name. Press Next."],
      ["B", "D", "which number?", "The browser asks a DNS server: which IP address belongs to www.exampel.com?"],
      ["D", "B", "not found", "The DNS server has no number for this name. The browser shows an error message, and the journey ends here. The web server of the store was never asked."]]
  };

  /* ---- draw your own layout. c = { pcs: {block: computers}, m: [[a, b, metres], ...] }; drawn and broken: numbers of lines in c.m */
  function judge(c, drawn, broken) {
    var names = Object.keys(c.pcs), server = names.reduce(function (a, b) { return c.pcs[b] > c.pcs[a] ? b : a; });
    function sets(lines) { var g = {}; names.forEach(function (n) { g[n] = n; }); var circles = 0;
      lines.forEach(function (i) { var a = g[c.m[i][0]], b = g[c.m[i][1]]; if (a === b) { circles += 1; } else { names.forEach(function (n) { if (g[n] === b) { g[n] = a; } }); } }); return { g: g, extra: circles }; }
    function sum(l) { return l.reduce(function (t, i) { return t + c.m[i][2]; }, 0); }
    var now = sets(drawn), left = sets(drawn.filter(function (i) { return broken.indexOf(i) < 0; })), best = [];
    c.m.map(function (x, i) { return i; }).sort(function (a, b) { return c.m[a][2] - c.m[b][2]; }).forEach(function (i) { if (!sets(best.concat(i)).extra) { best.push(i); } });
    var missing = names.filter(function (n) { return now.g[n] !== now.g[server]; });
    var hub = names.filter(function (n) { return drawn.length === names.length - 1 && drawn.every(function (i) { return c.m[i][0] === n || c.m[i][1] === n; }); })[0] || "";
    return { server: server, missing: missing, extra: now.extra, metres: sum(drawn), best: best, shortest: sum(best), star: hub,
      repeaters: drawn.filter(function (i) { return c.m[i][2] > 100; }), lost: names.filter(function (n) { return missing.indexOf(n) < 0 && left.g[n] !== left.g[server]; }) };
  }
  root.Ch09Net = { NET: NET, groups: groups, tell: tell, why: why, STEPS: STEPS, urlParts: urlParts, urlDiff: urlDiff, CLICK: CLICK, judge: judge };
  if (typeof module !== "undefined") { module.exports = root.Ch09Net; }
  if (typeof document === "undefined") { return; }

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined) { e.textContent = text; } return e; }
  function button(text, f, cls) { var b = el("button", cls || "", text); b.type = "button"; b.addEventListener("click", f); return b; }
  function svg(tag, at, text) { var e = document.createElementNS("http://www.w3.org/2000/svg", tag); Object.keys(at).forEach(function (k) { e.setAttribute(k, at[k]); }); if (text !== undefined) { e.textContent = text; } return e; }
  function ln(g, a, b, cls) { g.appendChild(svg("line", { x1: a[0], y1: a[1], x2: b[0], y2: b[1], "class": cls })); }
  function word(g, x, y, t, cls) { g.appendChild(svg("text", { x: x, y: y, "class": cls || "" }, t)); }

  function breaker(box) {
    box.textContent = ""; var shape = "bus", broken = [], last = "";
    var bar = el("p"), pic = el("div"), say = el("p", "c08big"), end = el("p"); say.setAttribute("aria-live", "polite");
    var shapes = [["Bus", "bus"], ["Star", "star"], ["Tree", "tree"]].map(function (x) { var b = button(x[0], function () { shape = x[1]; broken = []; last = ""; draw(); }); b.dataset.s = x[1]; bar.appendChild(b); return b; });
    end.appendChild(button("Start again", function () { broken = []; last = ""; draw(); }, "light")); [bar, pic, say, end].forEach(function (x) { box.appendChild(x); }); draw();
    function place() {
      var at = {}, mid = {}, n = NET[shape];
      if (shape === "bus") { n.pcs.forEach(function (w, i) { at[w] = [48 + 96 * i, i % 2 ? 210 : 50]; mid[w] = [48 + 96 * i, 130]; }); }
      if (shape === "star") { [[240, 32], [416, 108], [350, 222], [130, 222], [64, 108]].forEach(function (p, i) { at[n.pcs[i]] = p; mid[n.pcs[i]] = [240, 130]; }); }
      if (shape === "tree") { n.pcs.forEach(function (w, i) { at[w] = [41 + 79.6 * i, 222]; mid[w] = [i < 3 ? 120.6 : 359.4, 118]; }); }
      return { at: at, mid: mid };
    }
    function part(g, id, shapes, cross) {                            /* one thing to click on: works with the mouse, a finger and the keyboard */
      var p = NET[shape].parts.filter(function (x) { return x.id === id; })[0], bad = broken.indexOf(id) >= 0;
      var h = svg("g", { "class": "c09part" + (bad ? " bad" : ""), tabindex: 0, role: "button", "data-id": id, "aria-label": (bad ? "Repair " : "Break ") + p.name, "aria-pressed": bad });
      function hit() { var i = broken.indexOf(id); if (i < 0) { broken.push(id); } else { broken.splice(i, 1); } last = id; draw(); var e = pic.querySelector('[data-id="' + id + '"]'); if (e) { e.focus({ preventScroll: true }); } }
      h.addEventListener("click", hit); h.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); hit(); } });
      shapes.forEach(function (s) { h.appendChild(s); }); if (bad) { h.appendChild(svg("text", { x: cross[0], y: cross[1] + 11, "class": "cross" }, "\u2717")); } g.appendChild(h);
    }
    function wire(g, id, a, b, cls) {
      var o = { x1: a[0], y1: a[1], x2: b[0], y2: b[1] };
      function L(c) { return svg("line", { x1: o.x1, y1: o.y1, x2: o.x2, y2: o.y2, "class": c }); }
      part(g, id, [L("hit"), L(cls)], [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]);
    }
    function sw(g, id, x, y) { part(g, id, [svg("rect", { x: x - 42, y: y - 20, width: 84, height: 40, rx: 6, "class": "node" }), svg("text", { x: x, y: y + 5, "class": "in" }, id.charAt(0).toUpperCase() + id.slice(1))], [x, y]); }
    function draw() {
      shapes.forEach(function (b) { var on = b.dataset.s === shape; b.className = on ? "" : "light"; b.setAttribute("aria-pressed", on); });
      var n = NET[shape], gs = groups(shape, broken), pos = place(), text = tell(shape, broken);
      var g = svg("svg", { viewBox: "0 0 480 262", "class": "c08svg c09net", role: "group", "aria-label": "The network as a " + shape }); pic.textContent = "";
      n.pcs.forEach(function (w) {
        var a = pos.at[w], m = pos.mid[w], e = [m[0], m[1]], b = [a[0], a[1]];
        if (shape === "bus") { b[1] += a[1] < 130 ? 28 : -20; e[1] += a[1] < 130 ? -4 : 4; }
        if (shape === "tree") { b[1] -= 20; e = [m[0] + (a[0] - m[0]) * 0.35, m[1] + 20]; }
        if (shape === "star") { b = [240 + (a[0] - 240) * 0.8, 130 + (a[1] - 130) * 0.78]; e = [240 + (a[0] - 240) * 0.24, 130 + (a[1] - 130) * 0.22]; if (a[0] === 240) { b = [240, 60]; e = [240, 110]; } }
        wire(g, w, e, b, "wire");
      });
      if (shape === "tree") { wire(g, "up 1", [120.6, 44], [120.6, 98], "wire"); wire(g, "up 2", [359.4, 44], [359.4, 98], "wire"); sw(g, "switch 1", 120.6, 118); sw(g, "switch 2", 359.4, 118); }
      if (shape === "star") { sw(g, "switch", 240, 130); }
      if (shape !== "star") { var y = shape === "bus" ? 130 : 40; wire(g, "main", [10, y], [470, y], "main"); word(g, shape === "bus" ? 96 : 240, y - 14, "main cable", "small"); }
      n.pcs.forEach(function (w) {
        var a = pos.at[w], mine = gs.filter(function (x) { return x.indexOf(w) >= 0; })[0].length, off = mine === 1;
        g.appendChild(svg("rect", { x: a[0] - 34, y: a[1] - 20, width: 68, height: 30, rx: 4, "class": off ? "pc off" : "pc" })); word(g, a[0], a[1] + 1, w, "name");
        word(g, a[0], a[1] + 25, off ? "cut off" : mine === n.pcs.length ? "reaches all" : "reaches " + (mine - 1), "small");
      });
      pic.appendChild(g); say.textContent = "";
      if (last) { say.appendChild(el("strong", "", broken.indexOf(last) >= 0 ? "You broke " + name(last) + ". " : "You repaired " + name(last) + ". ")); }
      say.appendChild(document.createTextNode(text + (broken.length === 1 && broken[0] === last ? " " + why(shape, last) : "") + (last ? "" : " Click on a cable or a switch to break it.")));
    }
    function name(id) { return NET[shape].parts.filter(function (x) { return x.id === id; })[0].name; }
  }

  function three(box) {
    box.textContent = ""; var k = 0, X = { C: 38, 1: 168, 2: 304, R: 440 }, Y = { call: 48, mail: 148, web: 248 }, TITLE = { call: "Call", mail: "E-mail", web: "Web page" };
    var pic = el("div"), say = el("ul", "c09three"), bar = el("p"); say.setAttribute("aria-live", "polite");
    var next = button("Next", function () { k += 1; draw(); }), back = button("Back", function () { k -= 1; draw(); }, "light"), again = button("Start again", function () { k = 0; draw(); }, "light");
    [next, back, again].forEach(function (b) { bar.appendChild(b); }); [pic, say, bar].forEach(function (x) { box.appendChild(x); }); draw();
    function thing(g, x, y, a, b, cls) { g.appendChild(svg("rect", { x: x - 36, y: y - 23, width: 72, height: 46, rx: 5, "class": cls })); word(g, x, y - 3, a, "name"); word(g, x, y + 14, b, "small"); }
    function draw() {
      var s = STEPS[k], g = svg("svg", { viewBox: "0 0 480 296", "class": "c08svg c09net", role: "img", "aria-label": "Step " + k + " of " + (STEPS.length - 1) + ". The sentences below say the same." });
      pic.textContent = say.textContent = "";
      ["call", "mail", "web"].forEach(function (m) {
        var y = Y[m], stops = m === "mail" ? ["C", "1", "2", "R"] : ["C", "R"], v = s[m];
        stops.slice(1).forEach(function (p, i) { ln(g, [X[stops[i]] + 36, y], [X[p] - 36, y], "link"); });
        thing(g, X.C, y, "Carol", "office", "pc"); if (m === "mail") { thing(g, X[1], y, "Carol\u2019s", "mail server", "node"); thing(g, X[2], y, "Bob\u2019s", "mail server", "node"); }
        thing(g, X.R, y, { call: "Frank", mail: "Bob", web: "Store" }[m], { call: "factory", mail: k < 4 ? "is off" : "is on", web: "web server" }[m], m === "web" ? "node" : m === "mail" && k < 4 ? "pc off" : "pc");
        if (v[2]) {
          var a = X[v[1]], b = X[v[0]], d = b > a ? 1 : -1, both = m === "call", c = (a + b) / 2;
          ln(g, [a + 38 * d, y], [b - 38 * d, y], "go " + m);
          (both ? [[b, d], [a, -d]] : [[b, d]]).forEach(function (t) { var x = t[0] - 37 * t[1]; g.appendChild(svg("path", { d: "M" + x + " " + y + " l" + (-12 * t[1]) + " -7 v14 z", "class": "head " + m })); });
          word(g, c, y - 12, v[2], "proto " + m); word(g, c, y + 22, both ? "both voices" : v[3], "small");
        } else if (v[3] && v[0] === "2") { word(g, X[2], y + 40, "the mail waits here", "small"); }
        var li = el("li"); li.appendChild(el("strong", "", TITLE[m] + ": ")); li.appendChild(document.createTextNode(v[4] + " ")); if (v[2]) { li.appendChild(el("strong", "c09" + m, v[2])); } say.appendChild(li);
      });
      pic.appendChild(g); next.hidden = k === STEPS.length - 1; back.hidden = k === 0;
    }
  }

  function jobs(box) {
    var all = Array.prototype.slice.call(box.querySelectorAll(".c09job")), names = box.dataset.options.split("|"), k = 0, right = 0, missed = [];
    if (!all.length) { return; }
    var bar = el("p"), say = el("p", "c08say"), score = el("p", "c08score"), text = el("span"); say.setAttribute("aria-live", "polite");
    var bs = names.map(function (o) { var b = button(o, function () { choose(o, b); }); bar.appendChild(b); return b; }), next = button("Next job", function () { k += 1; show(); }), again = button("Start again", start, "light");
    bar.className = "c08pick"; score.appendChild(text); score.appendChild(next); score.appendChild(again); start();
    function start() { k = right = 0; missed = []; show(); }
    function count() { text.textContent = k === all.length ? "Right: " + right + " of " + k + ". " : "Job " + (k + 1) + " of " + all.length + ". Right so far: " + right + ". "; }
    function show() {
      var done = k === all.length; all.forEach(function (j, i) { j.hidden = i !== k; var d = j.querySelector("details"); d.open = false; d.hidden = true; });
      bs.forEach(function (b) { b.className = ""; b.disabled = false; }); bar.hidden = done; say.textContent = ""; next.hidden = true; count();
      if (done) {
        box.appendChild(say); box.appendChild(score);
        say.textContent = missed.length ? "Finished. Look once more at: " + names.filter(function (n) { return missed.indexOf(n) >= 0; }).join(", ") + "." : "Finished. All twenty are right!";
        return;
      }
      var j = all[k], d = j.querySelector("details"); j.insertBefore(bar, d); j.insertBefore(say, d); j.appendChild(score);
    }
    function choose(o, b) {
      var a = all[k].dataset.answer, good = o === a, d = all[k].querySelector("details");
      bs.forEach(function (x, i) { x.disabled = true; if (names[i] === a) { x.className = "right"; } }); if (good) { right += 1; } else { b.className = "wrong"; missed.push(a); }
      say.textContent = (good ? "\u2713 Right. " : "\u2717 No, it is " + a + ". ") + "What gave it away: " + all[k].dataset.clue + "."; d.hidden = false; d.open = true; next.textContent = k === all.length - 1 ? "Finish" : "Next job"; next.hidden = false; count();
    }
  }
  function url(box) {
    box.textContent = ""; var l = el("label", "c09type", "The address: "), i = el("input"), bar = el("p"), out = el("div", "c09url"), say = el("div"); say.setAttribute("aria-live", "polite");
    i.type = "text"; i.value = STORE; i.spellcheck = false; i.autocapitalize = "off"; i.autocomplete = "off"; i.maxLength = 200; i.addEventListener("input", draw); l.appendChild(i);
    [["The store\u2019s page", STORE], ["Its page of shoes", "https://www.example.com/shoes/list.html"], ["Its home page", "https://www.example.com"], ["Another website", "http://www.example.org/news/today.html"], ["No protocol", "example.in/map.html"]].forEach(function (x) { bar.appendChild(button(x[0], function () { i.value = x[1]; draw(); }, "light")); });
    [l, bar, out, say].forEach(function (x) { box.appendChild(x); }); draw();
    function draw() {
      var r = urlParts(i.value); out.textContent = say.textContent = "";
      if (r.error) { say.appendChild(el("p", "", "\u2717 " + r.error)); return; }
      [["protocol", r.protocol || "(missing)", "the protocol", "which rules"], ["domain", r.domain, "the domain name", "which computer"], ["path", r.path || "(none)", "the path", "which page on it"]].forEach(function (x) {
        var d = el("div", "c09u " + x[0]); d.appendChild(el("code", "", x[1])); d.appendChild(el("strong", "", x[2])); d.appendChild(el("span", "", x[3])); out.appendChild(d);
      });
      r.notes.forEach(function (n) { say.appendChild(el("p", "", n)); });
      var p = el("p"); p.appendChild(el("strong", "", "Compared with the store\u2019s page: ")); p.appendChild(document.createTextNode(urlDiff(r))); say.appendChild(p);
    }
  }

  function clicker(box) {
    box.textContent = ""; var way = "right", k = 0, AT = { B: [62, 170], D: [240, 36], W: [418, 170] };
    var bar = el("p"), pic = el("div"), say = el("p", "c08big c09say"), bar2 = el("p"); say.setAttribute("aria-live", "polite");
    var ways = [["The right name", "right"], ["A spelling mistake", "wrong"]].map(function (x) { var b = button(x[0], function () { way = x[1]; k = 0; draw(); }); b.dataset.w = x[1]; bar.appendChild(b); return b; });
    var next = button("Next", function () { k += 1; draw(); }), again = button("Start again", function () { k = 0; draw(); }, "light"); bar2.appendChild(next); bar2.appendChild(again);
    [bar, pic, say, bar2].forEach(function (x) { box.appendChild(x); }); draw();
    function draw() {
      ways.forEach(function (b) { var on = b.dataset.w === way; b.className = on ? "" : "light"; b.setAttribute("aria-pressed", on); });
      var s = CLICK[way][k], end = k === CLICK[way].length - 1, g = svg("svg", { viewBox: "0 0 480 236", "class": "c08svg c09net", role: "img", "aria-label": "Step " + (k + 1) + ". " + s[3] }); pic.textContent = "";
      ln(g, [95, 146], [205, 58], "link"); ln(g, [122, 170], [358, 170], "link");
      [["B", "Alice\u2019s", "browser", "pc"], ["D", "DNS server", "names and numbers", "node"], ["W", "Web server", "of the store", "node"]].forEach(function (x) { var a = AT[x[0]], w = x[0] === "D" ? 140 : 116; g.appendChild(svg("rect", { x: a[0] - w / 2, y: a[1] - 24, width: w, height: 48, rx: 5, "class": x[3] })); word(g, a[0], a[1] - 3, x[1], "name"); word(g, a[0], a[1] + 15, x[2], "small"); });
      if (s[0]) {
        var dns = s[0] === "D" || s[1] === "D", back = s[1] === "B", c = dns ? "call" : "web", a = dns ? [95, 146] : [122, 170], b = dns ? [203, 60] : [358, 170]; if (back) { var h = a; a = b; b = h; }
        var bad = way === "wrong" && end, q = Math.sqrt((b[0] - a[0]) * (b[0] - a[0]) + (b[1] - a[1]) * (b[1] - a[1])), ux = (b[0] - a[0]) / q, uy = (b[1] - a[1]) / q;
        ln(g, a, [b[0] - 9 * ux, b[1] - 9 * uy], "go " + c); g.appendChild(svg("path", { d: "M" + b[0] + " " + b[1] + " l" + (-13 * ux - 7 * uy) + " " + (-13 * uy + 7 * ux) + " l" + 14 * uy + " " + (-14 * ux) + " z", "class": "head " + c }));
        word(g, dns ? 78 : 240, dns ? 86 : 160, (bad ? "\u2717 " : "") + s[2], "proto " + c);
      }
      word(g, 240, 226, "Step " + (k + 1) + (end ? way === "wrong" ? ": the journey stops here" : ": the page is there" : ""), "name");
      pic.appendChild(g); say.textContent = s[3]; next.hidden = end;
    }
  }

  function layout(box) {
    var all = JSON.parse(box.dataset.campus), at = 0, drawn, broken, mode; box.textContent = "";
    var bar = el("p"), bar2 = el("p"), pic = el("div"), out = el("ul", "c09judge"), bar3 = el("p"); out.setAttribute("aria-live", "polite");
    var tabs = all.map(function (c, i) { var b = button(c.name, function () { at = i; start(); }); bar.appendChild(b); return b; });
    var modes = [["Draw lines", "draw"], ["Break a line", "break"]].map(function (x) { var b = button(x[0], function () { mode = x[1]; draw(); }); b.dataset.m = x[1]; bar2.appendChild(b); return b; });
    bar3.appendChild(button("Start again", start, "light"));
    bar3.appendChild(button("Show the star", function () { var c = all[at], v = judge(c, [], []).server; drawn = c.m.map(function (x, i) { return i; }).filter(function (i) { return c.m[i].indexOf(v) >= 0; }); broken = []; draw(); }, "light"));
    bar3.appendChild(button("Show the shortest cable", function () { drawn = judge(all[at], [], []).best.slice(); broken = []; draw(); }, "light"));
    [bar, bar2, pic, out, bar3].forEach(function (x) { box.appendChild(x); }); start();
    function start() { drawn = []; broken = []; mode = "draw"; draw(); }
    function line(i) { return all[at].m[i][0] + " \u2013 " + all[at].m[i][1]; }
    function hit(i) {
      var k = drawn.indexOf(i), b = broken.indexOf(i);
      if (mode === "draw") { if (k < 0) { drawn.push(i); } else { drawn.splice(k, 1); if (b >= 0) { broken.splice(b, 1); } } } else if (k >= 0) { if (b < 0) { broken.push(i); } else { broken.splice(b, 1); } }
      draw(); var e = pic.querySelector('[data-i="' + i + '"]'); if (e) { e.focus({ preventScroll: true }); }
    }
    function draw() {
      var c = all[at], names = Object.keys(c.pcs), P = {}, r = judge(c, drawn, broken); names.forEach(function (n, i) { P[n] = [i % 2 ? 415 : 65, i < 2 ? 40 : 262]; });
      tabs.forEach(function (b, i) { b.className = i === at ? "" : "light"; b.setAttribute("aria-pressed", i === at); }); modes.forEach(function (b) { var on = b.dataset.m === mode; b.className = on ? "" : "light"; b.setAttribute("aria-pressed", on); });
      var g = svg("svg", { viewBox: "0 0 480 302", "class": "c08svg c09net c09plan", role: "group", "aria-label": "The plan of " + c.name }), tags = []; pic.textContent = "";
      c.m.forEach(function (x, i) {
        var a = P[x[0]], b = P[x[1]], on = drawn.indexOf(i) >= 0, bad = broken.indexOf(i) >= 0, cross = a[0] !== b[0] && a[1] !== b[1], t = cross ? 0.32 : 0.5, top = a[1] <= b[1] ? a : b, low = top === a ? b : a;
        var h = svg("g", { "class": "c09part" + (bad ? " bad" : ""), tabindex: 0, role: "button", "data-i": i, "aria-pressed": on, "aria-label": x[0] + " to " + x[1] + ", " + x[2] + " metres" + (bad ? ", broken" : on ? ", drawn" : ", not drawn") });
        ["hit", on ? "wire" : "maybe"].forEach(function (k) { ln(h, a, b, k); });
        h.addEventListener("click", function () { hit(i); }); h.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); hit(i); } }); g.appendChild(h);
        var mx = top[0] + (low[0] - top[0]) * t, my = top[1] + (low[1] - top[1]) * t; tags.push([mx, my, x[2] + " m" + (on && x[2] > 100 ? " + repeater" : ""), on]); if (bad) { tags.push([top[0] + (low[0] - top[0]) * (cross ? 0.72 : 0.78), top[1] + (low[1] - top[1]) * (cross ? 0.72 : 0.78) + 11, "\u2717", "x"]); }
      });
      tags.forEach(function (t) { word(g, t[0], t[1] + (t[3] === "x" ? 0 : 5), t[2], t[3] === "x" ? "cross" : t[3] ? "metres on" : "metres"); });
      names.forEach(function (n) { var p = P[n], off = r.lost.indexOf(n) >= 0; g.appendChild(svg("rect", { x: p[0] - 56, y: p[1] - 24, width: 112, height: 48, rx: 5, "class": off ? "pc off" : n === r.server ? "node" : "pc" })); word(g, p[0], p[1] - 3, n, "name"); word(g, p[0], p[1] + 15, off ? "no server" : n === r.server ? c.pcs[n] + " \u00b7 server" : c.pcs[n] + " computers", "small"); });
      pic.appendChild(g); out.textContent = "";
      function row(head, text) { var li = el("li"); li.appendChild(el("strong", "", head + ": ")); li.appendChild(document.createTextNode(text)); out.appendChild(li); }
      if (!drawn.length) { row("Your turn", "click on the grey lines that you want to draw. The server is in " + r.server + ", because this block has the most computers."); return; }
      var whole = !r.missing.length;
      row("Joined", (whole ? "\u2713 all the blocks are joined." : "\u2717 not yet: no way from the server to " + list(r.missing) + ".") + (r.star && whole ? " This is a star from " + r.star + "." : "") + (r.extra ? " " + (r.extra === 1 ? "One line is" : r.extra + " lines are") + " more than needed. That costs cable, but gives a second way." : ""));
      row("Cable", r.metres + " m." + (whole ? r.metres === r.shortest ? " \u2713 It cannot be shorter." : " The shortest possible layout needs " + r.shortest + " m." : ""));
      row("Repeater", r.repeaters.length ? "needed on " + list(r.repeaters.map(function (i) { return line(i) + " (" + c.m[i][2] + " m)"; })) + ", because " + (r.repeaters.length === 1 ? "it is" : "they are") + " longer than 100 m." : "not needed: none of your lines is longer than 100 m.");
      if (broken.length) { row("Broken", list(broken.map(line)) + ". " + (r.lost.length ? list(r.lost) + (r.lost.length === 1 ? " has" : " have") + " lost the server." : "All the joined blocks still reach the server.")); } else if (mode === "break") { row("Now", "click on one of your lines to break it."); }
    }
  }
  document.addEventListener("DOMContentLoaded", function () {
    [["c09-break", breaker], ["c09-three", three], ["c09-jobs", jobs], ["c09-url", url], ["c09-click", clicker], ["c09-layout", layout]].forEach(function (x) { var e = document.getElementById(x[0]); if (e) { x[1](e); } });
  });
})(typeof window === "undefined" ? globalThis : window);
