/* =========================================================================
   Slide engine — navigation, progress, accent rotation, C++ highlighter.
   Self-contained (no external dependencies).
   ========================================================================= */
(function () {
  "use strict";

  /* Pastel accent palette: [accent, soft-background] rotated per slide. */
  var PALETTE = [
    ["#6c63c7", "#eeecfb"], // lavender / indigo
    ["#1f9c7d", "#e5f6f0"], // teal / mint
    ["#e07a53", "#fdefe8"], // peach / terracotta
    ["#3f8ae0", "#e8f2fd"], // sky blue
    ["#c85fa0", "#fbecf5"], // rose / magenta
    ["#c9902f", "#faf2e0"]  // amber
  ];

  /* ---------------- C++ syntax highlighter ---------------- */
  var KEYWORDS = ["if", "else", "for", "while", "do", "switch", "case", "default",
    "break", "continue", "return", "const", "constexpr", "static", "struct", "class",
    "public", "private", "protected", "template", "typename", "namespace", "using",
    "new", "delete", "sizeof", "true", "false", "nullptr", "auto", "this", "virtual",
    "override", "enum", "operator", "friend", "inline", "throw", "try", "catch"];
  var TYPES = ["int", "float", "double", "char", "bool", "void", "long", "short",
    "unsigned", "signed", "size_t", "string", "vector", "array", "pair", "map",
    "set", "stack", "queue", "list", "deque"];
  var BUILTINS = ["std", "cout", "cin", "cerr", "endl", "push_back", "pop_back",
    "front", "back", "size", "empty", "begin", "end", "sort", "swap", "max", "min",
    "printf", "scanf", "main", "insert", "erase", "at", "find", "resize"];

  function escapeHtml(s) {
    return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  var MASTER = new RegExp(
    "(\\/\\/[^\\n]*|\\/\\*[\\s\\S]*?\\*\\/)" +          // 1 comment
    "|(\"(?:\\\\.|[^\"\\\\])*\"|'(?:\\\\.|[^'\\\\])*')" + // 2 string / char
    "|(#\\w+)" +                                          // 3 preprocessor
    "|\\b(" + KEYWORDS.join("|") + ")\\b" +               // 4 keyword
    "|\\b(" + TYPES.join("|") + ")\\b" +                  // 5 type
    "|\\b(" + BUILTINS.join("|") + ")\\b" +               // 6 builtin
    "|\\b(0x[0-9a-fA-F]+|\\d+\\.?\\d*[fFuUlL]*)\\b",      // 7 number
    "g");

  function highlightCpp(code) {
    var out = "", last = 0, m;
    MASTER.lastIndex = 0;
    while ((m = MASTER.exec(code)) !== null) {
      out += escapeHtml(code.slice(last, m.index));
      var cls = m[1] ? "c-comment" : m[2] ? "c-string" : m[3] ? "c-preproc"
        : m[4] ? "c-keyword" : m[5] ? "c-type" : m[6] ? "c-builtin" : "c-number";
      out += '<span class="' + cls + '">' + escapeHtml(m[0]) + "</span>";
      last = m.index + m[0].length;
      if (m.index === MASTER.lastIndex) MASTER.lastIndex++; // guard empty match
    }
    out += escapeHtml(code.slice(last));
    return out;
  }

  function dedent(src) {
    var s = src.replace(/^\n+/, "").replace(/\s+$/, "");
    var lines = s.split("\n");
    var min = Infinity;
    lines.forEach(function (l) {
      if (!l.trim()) return;
      var lead = l.match(/^[ \t]*/)[0].length;
      if (lead < min) min = lead;
    });
    if (min === Infinity) min = 0;
    return lines.map(function (l) { return l.slice(min); }).join("\n");
  }

  function renderCode() {
    var blocks = document.querySelectorAll(".code");
    blocks.forEach(function (block) {
      var raw = block.querySelector('script[type="text/plain"]');
      if (!raw) return;
      var cap = block.getAttribute("data-cap");
      var code = dedent(raw.textContent);
      var html = "";
      if (cap) html += '<span class="cap">' + escapeHtml(cap) + "</span>";
      html += "<pre><code>" + highlightCpp(code) + "</code></pre>";
      block.innerHTML = html;
    });
  }

  /* ---------------- Slide navigation ---------------- */
  function initDeck() {
    var deck = document.querySelector(".deck");
    if (!deck) return;
    var slides = Array.prototype.slice.call(deck.querySelectorAll(".slide"));
    if (!slides.length) return;

    var fill = document.querySelector(".progress > i");
    var counter = document.querySelector(".counter");
    var prevBtn = document.querySelector('[data-nav="prev"]');
    var nextBtn = document.querySelector('[data-nav="next"]');

    var idx = 0;
    var fromHash = parseInt((location.hash || "").replace("#", ""), 10);
    if (!isNaN(fromHash) && fromHash >= 1 && fromHash <= slides.length) idx = fromHash - 1;

    function apply() {
      slides.forEach(function (s, i) { s.classList.toggle("active", i === idx); });
      var pal = PALETTE[idx % PALETTE.length];
      deck.style.setProperty("--accent", pal[0]);
      deck.style.setProperty("--accent-soft", pal[1]);
      if (fill) fill.style.width = ((idx + 1) / slides.length * 100) + "%";
      if (counter) counter.textContent = (idx + 1) + " / " + slides.length;
      if (prevBtn) prevBtn.disabled = idx === 0;
      if (nextBtn) nextBtn.disabled = idx === slides.length - 1;
      if (("#" + (idx + 1)) !== location.hash) history.replaceState(null, "", "#" + (idx + 1));
      window.scrollTo(0, 0);
    }

    function go(n) { idx = Math.max(0, Math.min(slides.length - 1, n)); apply(); }
    function next() { go(idx + 1); }
    function prev() { go(idx - 1); }

    if (nextBtn) nextBtn.addEventListener("click", next);
    if (prevBtn) prevBtn.addEventListener("click", prev);

    document.addEventListener("keydown", function (e) {
      if (e.target && /^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
      switch (e.key) {
        // RTL: forward reads right-to-left, so Left = next, Right = prev.
        case "ArrowLeft": case "ArrowDown": case "PageDown": case " ":
          e.preventDefault(); next(); break;
        case "ArrowRight": case "ArrowUp": case "PageUp":
          e.preventDefault(); prev(); break;
        case "Home": e.preventDefault(); go(0); break;
        case "End": e.preventDefault(); go(slides.length - 1); break;
        case "f": case "F":
          if (document.fullscreenElement) document.exitFullscreen();
          else document.documentElement.requestFullscreen();
          break;
      }
    });

    var fsBtn = document.querySelector('[data-nav="fs"]');
    if (fsBtn) fsBtn.addEventListener("click", function () {
      if (document.fullscreenElement) document.exitFullscreen();
      else document.documentElement.requestFullscreen();
    });

    // Touch swipe
    var x0 = null;
    deck.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    deck.addEventListener("touchend", function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 55) { if (dx < 0) prev(); else next(); } // RTL: swipe left => prev
      x0 = null;
    }, { passive: true });

    window.addEventListener("hashchange", function () {
      var h = parseInt((location.hash || "").replace("#", ""), 10);
      if (!isNaN(h) && h >= 1 && h <= slides.length && h - 1 !== idx) go(h - 1);
    });

    apply();
  }

  document.addEventListener("DOMContentLoaded", function () {
    renderCode();
    initDeck();
  });
})();
