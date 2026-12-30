/* Chapter 13 "See it" (30 Dec 2026, online plan O13-4 and O13-5): which rows are left (13.3), and two windows on one table (13.4).
   fetch() and windows() have no page in them, so they are compared with real programs in MySQL (tools/ch13_see_test.py). */
(function (root) {
  "use strict";
  function py(v) { return v === null ? "None" : typeof v === "string" ? "'" + v + "'" : String(v); }
  function tup(r) { return "(" + r.map(py).join(", ") + (r.length === 1 ? ",)" : ")"); }
  /* what one call gives when "left" rows wait: { value: what print() shows, kind, left: the rows that still wait } */
  function fetch(left, call) {
    if (call === "fetchone") {
      return left.length ? { value: tup(left[0]), kind: "one tuple", left: left.slice(1) } : { value: "None", kind: "None: no row is left", left: [] };
    }
    return { value: "[" + left.map(tup).join(", ") + "]", kind: left.length ? "a list of " + left.length + (left.length === 1 ? " tuple" : " tuples") : "an empty list: no row is left", left: [] };
  }
  var CHANGES = {
    add: { name: "Add P207", q: "INSERT INTO PRODUCT VALUES ('P207', 'Cotton Kurta', 'Kurta', 'M', 999)", f: function (r) { return r.concat([["P207", "Cotton Kurta", 999]]); } },
    price: { name: "Change a price", q: "UPDATE PRODUCT SET Price = 1599 WHERE PCode = 'P204'", f: function (r) { return r.map(function (x) { return x[0] === "P204" ? [x[0], x[1], 1599] : x; }); } },
    remove: { name: "Delete P205", q: "DELETE FROM PRODUCT WHERE PCode = 'P205'", f: function (r) { return r.filter(function (x) { return x[0] !== "P205"; }); } }
  };
  function lines(change, commit) {
    var l = [["con = mysql.connector.connect(\u2026)", "connect"], ["cur = con.cursor()", "cursor"], ['query = "' + CHANGES[change].q + '"', "query"], ["cur.execute(query)", "execute"]];
    if (commit) { l.push(["con.commit()", "commit"]); }
    l.push(["con.close()", "close"]); return l;
  }
  /* the table as the program sees it (null: not connected) and as the second window sees it, after "done" lines */
  function windows(rows, change, commit, done) {
    var l = lines(change, commit).slice(0, done).map(function (x) { return x[1]; }), has = function (w) { return l.indexOf(w) >= 0; }, now = CHANGES[change].f(rows);
    return { mine: !has("connect") || has("close") ? null : has("execute") ? now : rows, other: has("commit") ? now : rows, last: l[l.length - 1] || "", lost: has("close") && !commit };
  }
  root.Ch13See = { fetch: fetch, windows: windows, lines: lines, CHANGES: CHANGES };
  if (typeof module !== "undefined") { module.exports = root.Ch13See; }
  if (typeof document === "undefined") { return; }

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined) { e.textContent = text; } return e; }
  function button(text, f, cls) { var b = el("button", cls || "", text); b.type = "button"; b.addEventListener("click", f); return b; }
  var COLS = ["PCode", "PName", "Price"];
  function table(rows, old) {
    var t = el("table", "c12rows"), h = el("tr"), was = (old || rows).map(String); COLS.forEach(function (c) { h.appendChild(el("th", "", c)); }); t.appendChild(h);
    rows.forEach(function (r) { var x = el("tr"), n = was.indexOf(String(r)) < 0; r.forEach(function (v) { x.appendChild(el("td", n ? "key" : "", String(v))); }); t.appendChild(x); });
    return t;
  }
  function seeFetch(box, rows) {
    var left, log, n; box.textContent = "";
    var bar = el("p"), say = el("p", "c11say"), two = el("div", "c13two"), a = el("div", "c12scroll"), b = el("div"), out = el("pre", "c11out");
    say.setAttribute("aria-live", "polite"); out.tabIndex = 0; a.tabIndex = 0;
    function call(name) {
      var r = fetch(left, name), took = left.length - r.left.length; n += 1; left = r.left;
      log.push("print(cur." + name + "())\n" + r.value);
      say.textContent = "Call " + n + ", " + name + "(): it gives " + r.kind + "." + (took ? " " + took + (took === 1 ? " row" : " rows") + " went into the program; " + left.length + " still wait." : ""); draw();
    }
    function start() { left = rows.slice(); log = []; n = 0; say.textContent = "The query is executed. " + rows.length + " rows wait, and nothing is printed yet."; draw(); }
    function draw() {
      a.textContent = ""; a.appendChild(el("strong", "", "Still waiting: " + left.length)); if (left.length) { a.appendChild(table(left)); } else { a.appendChild(el("p", "c11say", "(no row)")); }
      out.textContent = log.length ? log.join("\n") : " "; out.scrollTop = out.scrollHeight;
    }
    bar.appendChild(button("fetchone()", function () { call("fetchone"); })); bar.appendChild(button("fetchall()", function () { call("fetchall"); })); bar.appendChild(button("Start the program again", start, "light"));
    b.appendChild(el("strong", "", "What Python prints")); b.appendChild(out); two.appendChild(a); two.appendChild(b); [bar, say, two].forEach(function (x) { box.appendChild(x); }); start();
  }
  var SAY = { "": "The program has not started. Press Next line.", connect: "The program is connected. It sees the same table as the second window.", cursor: "The cursor is ready. Nothing has changed.",
    query: "The query is only a string in Python. MySQL has not seen it.", execute: "MySQL has made the change on trial. Only this program sees it. Look at the second window: nothing is new there.",
    commit: "Now the change is permanent. The second window sees it too.", close: "The program has ended. The change stays: it was committed." };
  function seeWindows(box, rows) {
    var ch = "add", commit = true, done = 0; box.textContent = "";
    var bar1 = el("p"), bar2 = el("p"), prog = el("pre", "c11out"), say = el("p", "c11say"), two = el("div", "c13two"), a = el("div", "c12scroll"), b = el("div", "c12scroll"); say.setAttribute("aria-live", "polite"); a.tabIndex = b.tabIndex = prog.tabIndex = 0;
    var picks = Object.keys(CHANGES).map(function (k) { var x = button(CHANGES[k].name, function () { ch = k; done = 0; draw(); }); x.dataset.k = k; bar1.appendChild(x); return x; });
    var com = button("", function () { commit = !commit; done = 0; draw(); }), next = button("Next line", function () { done += 1; draw(); }), again = button("Start again", function () { done = 0; draw(); }, "light");
    bar1.appendChild(com); bar2.appendChild(next); bar2.appendChild(again); two.appendChild(a); two.appendChild(b); [bar1, prog, bar2, say, two].forEach(function (x) { box.appendChild(x); });
    function draw() {
      var l = lines(ch, commit), w = windows(rows, ch, commit, done);
      picks.forEach(function (x) { x.className = x.dataset.k === ch ? "" : "light"; x.setAttribute("aria-pressed", x.dataset.k === ch); });
      com.textContent = "commit(): " + (commit ? "in the program" : "forgotten"); com.className = commit ? "" : "light"; com.setAttribute("aria-pressed", commit);
      prog.textContent = l.map(function (x, i) { return (i < done ? "\u2713 " : i === done ? "\u25b6 " : "  ") + x[0]; }).join("\n");
      next.disabled = done === l.length; next.hidden = next.disabled;
      say.textContent = w.lost ? "The program has ended without commit(). The change is thrown away, and no message tells you." : SAY[w.last];
      a.textContent = ""; a.appendChild(el("strong", "", "This program sees")); a.appendChild(w.mine ? table(w.mine, rows) : el("p", "c11say", done ? "(the program has ended)" : "(not connected yet)"));
      b.textContent = ""; b.appendChild(el("strong", "", "The second window sees")); b.appendChild(table(w.other, rows));
      if (w.mine && w.mine.length < rows.length) { a.appendChild(el("p", "c11say", "P205 is gone.")); } if (w.other.length < rows.length) { b.appendChild(el("p", "c11say", "P205 is gone.")); }
    }
    draw();
  }
  document.addEventListener("DOMContentLoaded", function () {
    var d = document.getElementById("c13-products"); if (!d) { return; } var rows = JSON.parse(d.textContent), f = document.getElementById("c13-fetch"), w = document.getElementById("c13-windows");
    if (f) { seeFetch(f, rows); } if (w) { seeWindows(w, rows); }
  });
})(typeof window !== "undefined" ? window : globalThis);
