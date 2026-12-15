/* Section 7.2 case study. Self-contained: no globals, listeners only inside #c72-root.
   With JavaScript off the page still reads top to bottom with every panel shown. */
(function () {
  "use strict";
  var root = document.getElementById("c72-root");
  if (!root) { return; }

  // 1. The guess about the summary.
  var guess = root.querySelector("#c72-guess");
  var guessOut = root.querySelector("#c72-guess-out");
  var GUESS = {
    yes: "That is the plain reading, and it is what a lab or a regulator would take away. The records say otherwise. Open them below.",
    no: "Correct, though nothing in the summary tells you so. The evidence for it is two steps down, in records the readers did find.",
    unsure: "A careful reading. The summary states it flatly, with no hint of an exception. The records below settle it: no."
  };
  if (guess && guessOut) {
    guess.addEventListener("submit", function (event) {
      event.preventDefault();
      var picked = guess.querySelector("input[name='c72-guess']:checked");
      guessOut.textContent = picked ? GUESS[picked.value] : "Pick one of the three first.";
    });
  }

  // 2. Base configuration against the run as it ran.
  var resolver = root.querySelector("#c72-resolver");
  if (resolver) {
    var chip = resolver.querySelector("#c72-chip-trace");
    var out = resolver.querySelector("#c72-resolver-out");
    var TEXT = {
      base: "On paper the base configuration would send the reasoning. No record in the export shows a run that used it unchanged.",
      run: "Run RL-0917 replaced the inputs with the answer alone, and the grader sample R-5042 shows no reasoning was received. Under rule 13.5 this is what counts."
    };
    resolver.addEventListener("click", function (event) {
      var button = event.target.closest("[data-c72-mode]");
      if (!button) { return; }
      var mode = button.getAttribute("data-c72-mode");
      resolver.querySelectorAll("[data-c72-mode]").forEach(function (b) {
        b.setAttribute("aria-pressed", b === button ? "true" : "false");
      });
      chip.classList.toggle("c72-chip--off", mode === "run");
      chip.textContent = mode === "run" ? "reasoning_trace (removed by the run)" : "reasoning_trace";
      out.textContent = TEXT[mode];
    });
  }

  // 3. The four stages as tabs. Panels are hidden only once this script runs.
  var tabs = root.querySelector("#c72-tabs");
  if (tabs) {
    var tabList = Array.prototype.slice.call(tabs.querySelectorAll("[role='tab']"));
    var show = function (index, focus) {
      tabList.forEach(function (tab, i) {
        var on = i === index;
        tab.setAttribute("aria-selected", on ? "true" : "false");
        tab.tabIndex = on ? 0 : -1;
        root.querySelector("#" + tab.getAttribute("aria-controls")).hidden = !on;
      });
      if (focus) { tabList[index].focus(); }
    };
    tabList.forEach(function (tab, i) {
      tab.addEventListener("click", function () { show(i, false); });
      tab.addEventListener("keydown", function (event) {
        var next = null;
        if (event.key === "ArrowRight") { next = (i + 1) % tabList.length; }
        if (event.key === "ArrowLeft") { next = (i - 1 + tabList.length) % tabList.length; }
        if (event.key === "Home") { next = 0; }
        if (event.key === "End") { next = tabList.length - 1; }
        if (next !== null) { event.preventDefault(); show(next, true); }
      });
    });
    show(0, false);
  }

  // 4. Mark the clause the summary dropped.
  var compare = root.querySelector("#c72-compare");
  var box = root.querySelector("#c72-showlost");
  var lostOut = root.querySelector("#c72-lost-out");
  if (compare && box && lostOut) {
    box.addEventListener("change", function () {
      compare.classList.toggle("c72-compare--on", box.checked);
      lostOut.textContent = box.checked
        ? "Nine words carried the exception. The summary kept the accusation and left them out."
        : "";
    });
  }
})();
