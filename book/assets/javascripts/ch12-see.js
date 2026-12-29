/* Chapter 12 "See it: every pair" (29 Dec 2026, online plan O12-2): the 30 pairs of CUSTOMER and ORDERS as a grid; the join condition
   makes the wrong pairs fade; the result as a cartesian product, an equi-join or a natural join. work() has no page in it, so it can be tested. */
(function (root) {
  "use strict";
  var CC = ["CustID", "Name", "Phone", "Email", "City"], OC = ["OrderNo", "CustID", "PCode", "Qty", "ODate"];
  var MORE = [5007, "C103", "P205", 1, "2026-11-22"];
  function work(data, state) {
    var orders = state.more ? data.ORDERS.concat([MORE]) : data.ORDERS, pairs = [];
    data.CUSTOMER.forEach(function (c) { orders.forEach(function (o) { pairs.push({ c: c, o: o, fits: o[1] !== null && o[1] === c[0] }); }); });
    var kept = state.on ? pairs.filter(function (p) { return p.fits; }) : pairs, natural = state.on && state.natural;
    return { orders: orders, pairs: pairs, kept: kept, head: natural ? CC.concat(OC.filter(function (c) { return c !== "CustID"; })) : CC.concat(OC),
             rows: kept.map(function (p) { return p.c.concat(natural ? p.o.filter(function (v, i) { return i !== 1; }) : p.o); }), natural: natural };
  }
  root.Ch12See = { work: work };
  if (typeof module !== "undefined") { module.exports = root.Ch12See; }
  if (typeof document === "undefined") { return; }

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined) { e.textContent = text; } return e; }
  function nul(v) { return v === null ? "NULL" : String(v); }
  document.addEventListener("DOMContentLoaded", function () {
    var box = document.getElementById("c12-pairs"); if (!box) { return; }
    var data = JSON.parse(document.getElementById("c12-store").textContent), state = { on: false, natural: false, more: false };
    box.textContent = "";
    function button(text, f) { var b = el("button", "light", text); b.type = "button"; b.addEventListener("click", f); return b; }
    var cond = button("", function () { state.on = !state.on; if (!state.on) { state.natural = false; } draw(); });
    var kind = button("", function () { state.natural = !state.natural; draw(); });
    var more = button("", function () { state.more = !state.more; draw(); });
    var bar = el("p"); [cond, kind, more].forEach(function (b) { bar.appendChild(b); });
    var say = el("p", "c11say"), wrap = el("div", "c12scroll"), one = el("p", "c11say", "Press a square to read its pair."), q = el("pre", "c11out"), res = el("div", "c12scroll");
    say.setAttribute("aria-live", "polite"); one.setAttribute("aria-live", "polite"); wrap.tabIndex = res.tabIndex = 0;
    [bar, say, wrap, one, q, res].forEach(function (x) { box.appendChild(x); });
    function draw() {
      var w = work(data, state), n = w.kept.length, t = el("table", "c12grid"), r = el("tr");
      cond.textContent = "Join condition: " + (state.on ? "on" : "off"); cond.className = state.on ? "" : "light"; cond.setAttribute("aria-pressed", state.on);
      kind.textContent = "Natural join: " + (state.natural ? "on" : "off"); kind.className = state.natural ? "" : "light"; kind.setAttribute("aria-pressed", state.natural); kind.hidden = !state.on;
      more.textContent = state.more ? "Take Carol's new order away" : "Carol orders once more";
      say.textContent = state.on ? n + " of the " + w.pairs.length + " pairs stay: those in which both CustID are equal."
        : data.CUSTOMER.length + " customers \u00d7 " + w.orders.length + " orders = " + w.pairs.length + " pairs: the cartesian product.";
      var corner = el("th", "", "CustID"); r.appendChild(corner);
      w.orders.forEach(function (o) { var h = el("th"); h.scope = "col"; h.appendChild(el("span", "", String(o[0]))); h.appendChild(el("small", "", nul(o[1]))); r.appendChild(h); });
      t.appendChild(r);
      data.CUSTOMER.forEach(function (c, i) {
        var row = el("tr"), h = el("th"); h.scope = "row"; h.appendChild(el("span", "", c[1])); h.appendChild(el("small", "", c[0])); row.appendChild(h);
        w.orders.forEach(function (o, k) {
          var p = w.pairs[i * w.orders.length + k], d = el("td"), b = el("button", "c12pair" + (state.on ? (p.fits ? " fits" : " out") : ""), state.on ? (p.fits ? "\u2713" : "\u00b7") : "\u25a0");
          b.type = "button"; b.setAttribute("aria-label", c[1] + " " + c[0] + " with order " + o[0] + ", CustID " + nul(o[1]) + (state.on ? (p.fits ? ": stays" : ": goes") : ""));
          b.addEventListener("click", function () {
            one.textContent = c[1] + " (" + c[0] + ") with order " + o[0] + " (" + nul(o[1]) + "): " +
              (p.fits ? c[0] + " = " + o[1] + " is true. The pair belongs together." : o[1] === null ? "NULL is equal to nothing. The pair does not stay." : c[0] + " = " + o[1] + " is false. The two have nothing to do with each other.");
          });
          d.appendChild(b); row.appendChild(d);
        });
        t.appendChild(row);
      });
      wrap.textContent = ""; wrap.appendChild(t);
      q.textContent = !state.on ? "SELECT * FROM CUSTOMER, ORDERS;" : state.natural ? "SELECT * FROM CUSTOMER NATURAL JOIN ORDERS;" : "SELECT * FROM CUSTOMER, ORDERS\nWHERE CUSTOMER.CustID = ORDERS.CustID;";
      res.textContent = "";
      res.appendChild(el("p", "c11say", (state.on ? (state.natural ? "The natural join: " : "The equi-join: ") : "The cartesian product: ") + n + " rows, " + w.head.length + " columns" +
        (state.natural ? ". CustID stands once." : ". CustID stands twice.")));
      var rt = el("table", "c12rows"), hr = el("tr");
      w.head.forEach(function (x) { hr.appendChild(el("th", x === "CustID" ? "key" : "", x)); }); rt.appendChild(hr);
      (state.on ? w.rows : w.rows.slice(0, 8)).forEach(function (v) { var x = el("tr"); v.forEach(function (y, i) { x.appendChild(el("td", w.head[i] === "CustID" ? "key" : "", nul(y))); }); rt.appendChild(x); });
      res.appendChild(rt);
      if (!state.on) { res.appendChild(el("p", "c11say", "\u2026 and " + (n - 8) + " more rows.")); }
    }
    draw();
  });
})(typeof window !== "undefined" ? window : globalThis);
