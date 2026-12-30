/* THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.  NO LICENCE IS GRANTED. See LICENCE.txt.
   ============ THE OFFLINE PROJECT IN PAGES, AS HER OTHER APPS ARE (30 December 2026; a preview for her approval) ============
   Her words (30 December 2026): "I also don't like how the Offline Project is just a long page that I have to tediously continously
   scroll through with no end ... please fix it and redesign it so that it matches my other apps and how I like for them to be
   displayed." The hall's seven parts (the question, the argument, the study, the instruments, the principles, the demonstrations and
   the sources) become pages in a side bar, as Ingenium's, Phaistos's and Carpe Diem's pages are, with the five apps listed beneath
   them; one page shows at a time, and each ends with the way to the page before and the page after. Every address the hall had still
   works (#argument opens the argument; #carpe-diem opens Carpe Diem's room); the Author Studio's changes are laid over each page as
   before. The side bar speaks the hall's language and takes its Day or Night look at once. */
(function () {
  "use strict";
  var D = document, WIN = window, H = WIN.__opHall;
  var hall = D.getElementById("hall"), main = D.getElementById("main"), barIn = D.querySelector(".bar .bar-in");
  if (!H || !hall || !main || !barIn || WIN.__opPages) return;
  var WORDS = { en: { parts: "The Offline Project", apps: "The apps", sources: "References", prev: "Before", next: "After", pages: "Pages" },
                fr: { parts: "L\u2019Offline Project", apps: "Les apps", sources: "R\u00e9f\u00e9rences", prev: "Avant", next: "Apr\u00e8s", pages: "Pages" } };
  function lang() { try { return H.lang() === "fr" ? "fr" : "en"; } catch (e) { return "en"; } }
  function night() { try { return !!H.night(); } catch (e) { return false; } }
  function w(k) { return WORDS[lang()][k] || WORDS.en[k]; }
  /* the parts, in the hall's order, each with its number as the hall writes it (I to V) and its name as the hall's bar says it */
  var PARTS = [["question", "navQuestion", ""], ["argument", "navArgument", "I"], ["study", "navStudy", "II"], ["instruments", "navInstruments", "III"],
               ["principles", "navPrinciples", "IV"], ["demonstrations", "navDemos", "V"], ["sources", null, ""]];
  var APPS = [["carpe-diem", "cd", "Carpe Diem"], ["the-forge", "forge", "The Forge"], ["ingenium", "ingenium", "Ingenium"], ["clavis", "clavis", "Clavis"], ["inkwell", "inkwell", "Inkwell"]];
  function isPart(id) { return PARTS.some(function (p) { return p[0] === id; }); }
  function partName(p) { if (!p[1]) { var h = hall.querySelector("#sources h2"); return h ? h.textContent.trim() : w("sources"); } try { var v = H.t(p[1]); return typeof v === "string" ? v : p[0]; } catch (e) { return p[0]; } }
  function appName(a) { var l = D.querySelector('#switch a[href="#' + a[0] + '"]') || hall.querySelector('#inst-' + a[1] + ' h3'); return l && l.textContent.trim() ? l.textContent.trim() : a[2]; }
  function shown(a) { /* an app this version leaves out leaves the side bar too; an app the site does not carry is not listed */
    if (!hall.querySelector('a[href="#' + a[0] + '"]') && !D.querySelector('#switch a[href="#' + a[0] + '"]')) return false;
    var c = hall.querySelector('#inst-' + a[1]); return !(c && c.classList.contains("op-hid-app") && !D.documentElement.classList.contains("op-authoring")); }
  function seal(a) { var S = (H.build && H.build.img && H.build.img.seals) || {}, n = night(); return S[a[1] + (n ? "N" : "")] || S[a[1]] || ""; }

  D.documentElement.classList.add("op-pages");
  var side = D.createElement("aside"); side.className = "opp-side"; main.insertBefore(side, main.firstChild);
  var key = D.createElement("button"); key.type = "button"; key.id = "oppKey"; key.className = "key sm"; key.setAttribute("aria-expanded", "false");
  key.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span class="word"></span>';
  barIn.insertBefore(key, barIn.firstChild);
  function drawer(o) { D.documentElement.classList.toggle("opp-drawer", o); key.setAttribute("aria-expanded", o ? "true" : "false"); }
  key.addEventListener("click", function () { drawer(!D.documentElement.classList.contains("opp-drawer")); });
  function edge() { var b = D.querySelector(".bar"); if (b) D.documentElement.style.setProperty("--opp-top", Math.round(b.getBoundingClientRect().height) + "px"); }

  function link(href, name, num, pic, sub) {
    var a = D.createElement("a"); a.className = "opp-link"; a.href = href;
    if (pic) { var im = D.createElement("img"); im.className = "sl"; im.alt = ""; im.src = pic; a.appendChild(im); }
    else { var n = D.createElement("span"); n.className = "n"; n.textContent = num || "\u00b7"; a.appendChild(n); }
    var t = D.createElement("span"); t.className = "t"; t.textContent = name; if (sub) { var s = D.createElement("small"); s.textContent = sub; t.appendChild(s); } a.appendChild(t); return a;
  }
  function group(title) { var g = D.createElement("nav"); g.className = "opp-group"; g.setAttribute("aria-label", title); var h = D.createElement("h4"); h.textContent = title; g.appendChild(h); side.appendChild(g); return g; }
  var painted = "";
  function paint() {
    var sig = lang() + "|" + night() + "|" + APPS.filter(shown).map(function (a) { return a[0]; }).join(",");
    if (sig === painted) { mark(); return; } painted = sig;
    side.innerHTML = ""; side.setAttribute("aria-label", w("pages")); key.querySelector(".word").textContent = w("pages"); key.title = w("pages");
    var g1 = group(w("parts"));
    PARTS.forEach(function (p) { var a = link("#" + p[0], partName(p), p[2]); a.setAttribute("data-p", p[0]); g1.appendChild(a); });
    var g2 = group(w("apps"));
    APPS.filter(shown).forEach(function (ap) { var a = link("#" + ap[0], appName(ap), "", seal(ap)); a.setAttribute("data-a", ap[0]); g2.appendChild(a); });
    mark();
  }

  var cur = "question", turnEl = null;
  function here() { var h = (location.hash || "").replace(/^#/, ""); return D.documentElement.classList.contains("in-room") ? { room: h } : { part: cur }; }
  function mark() { var at = here();
    [].forEach.call(side.querySelectorAll(".opp-link"), function (a) { var on = at.room ? a.getAttribute("data-a") === at.room : a.getAttribute("data-p") === at.part;
      if (on) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current"); }); }
  function turn(sec) {
    if (turnEl && turnEl.parentNode) turnEl.parentNode.removeChild(turnEl);
    var i = -1; PARTS.forEach(function (p, k) { if (p[0] === cur) i = k; }); if (i < 0 || !sec) return;
    turnEl = D.createElement("div"); turnEl.className = "opp-turn";
    function k2(p, dir) { var a = D.createElement("a"); a.className = "key" + (dir > 0 ? " nx" : ""); a.href = "#" + p[0];
      var lab = D.createElement("span"); lab.className = "k"; lab.textContent = dir < 0 ? "\u2190 " + w("prev") : w("next") + " \u2192";
      var nm = D.createElement("span"); nm.textContent = partName(p); if (dir < 0) { a.appendChild(lab); a.appendChild(nm); } else { a.appendChild(nm); a.appendChild(lab); lab.style.margin = "0 0 0 8px"; } return a; }
    if (i > 0) turnEl.appendChild(k2(PARTS[i - 1], -1));
    if (i < PARTS.length - 1) turnEl.appendChild(k2(PARTS[i + 1], 1));
    sec.parentNode.insertBefore(turnEl, sec.nextSibling);
  }
  function show(id, keep) {
    if (!isPart(id)) id = "question"; cur = id; var sec = null;
    [].forEach.call(hall.children, function (s) { if (s.tagName !== "SECTION") return; var on = s.id === id; s.classList.toggle("opp-on", on); if (on) sec = s; });
    turn(sec); paint(); mark();
    if (!keep) { try { WIN.scrollTo(0, 0); } catch (e) {} }
    try { WIN.dispatchEvent(new Event("resize")); } catch (e) {}
  }
  function route() {
    var h = (location.hash || "").replace(/^#/, "");
    if (!h || h === "top") { show("question"); return; }
    if (isPart(h)) { show(h); return; }
    paint(); mark();   /* an app's room: the hall opens it; the side bar marks it */
  }
  WIN.addEventListener("hashchange", function () { drawer(false); setTimeout(route, 0); });
  WIN.addEventListener("resize", edge);
  /* the Author Studio lays its changes over the hall as built, so each page is shown again after it */
  WIN.__opAfterRender = (function (prev) { return function () { try { if (prev) prev(); } catch (e) {} show(cur, true); }; })(WIN.__opAfterRender);
  setInterval(function () { if (side.isConnected) paint(); }, 800);   /* the language and the light, followed at once */
  WIN.__opPages = { show: show, current: function () { return cur; } };
  edge(); route();
})();
