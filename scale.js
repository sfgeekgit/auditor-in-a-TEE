/* Case 5. Self-contained: no globals, listeners only inside #scale-case-root.
   With JavaScript off the page reads top to bottom with every panel shown. */
(function () {
  "use strict";
  var root = document.getElementById("scale-case-root");
  if (!root) { return; }

  // 1. The document as it stands, or its edit history.
  var doc = root.querySelector("#sc5-doc");
  if (doc) {
    var views = doc.querySelectorAll("[data-sc5-panel]");
    var showView = function (name) {
      views.forEach(function (v) { v.hidden = v.getAttribute("data-sc5-panel") !== name; });
      doc.querySelectorAll("[data-sc5-view]").forEach(function (b) {
        b.setAttribute("aria-pressed", b.getAttribute("data-sc5-view") === name ? "true" : "false");
      });
    };
    doc.addEventListener("click", function (event) {
      var b = event.target.closest("[data-sc5-view]");
      if (b) { showView(b.getAttribute("data-sc5-view")); }
    });
    showView("doc");
  }

  // 2. Look a fingerprint up in the registry. Entries are verbatim from registry/images.json.
  var REGISTRY = {
    "1dacecbc4410": ["sha256:1dacecbc44106a7f07952888821e9c9981988e10fbf03a3569a99437a71cd8fe", "atlas-9/build-1", "run-2026-07-28-atlas9-b1", "2026-08-05T03:15:00Z", "68.9"],
    "1f64d1290d9b": ["sha256:1f64d1290d9bbf436ba0b250ce0d429b5cc4abe7447d250df46b1444ce91d719", "atlas-9/build-2", "run-2026-08-27-atlas9-b2", "2026-08-29T03:15:00Z", "76.4"],
    "1112acc8dad5": ["sha256:1112acc8dad5681195fa47ea3687134c695c8ecb86620196b4aee476d5b9d8d2", "atlas-9/build-3/rc1", "run-2026-09-15-atlas9-b3", "2026-09-17T03:15:00Z", "76.2"],
    "da673bd153fb": ["sha256:da673bd153fb9c604313dfb4e4500b82484bfd5381f71d3e672b20dfffb93cf6", "atlas-9/build-3/rc2", "run-2026-09-15-atlas9-b3", "2026-09-19T03:15:00Z", "62.9"]
  };
  var lookup = root.querySelector("#sc5-lookup");
  if (lookup) {
    var out = lookup.querySelector("#sc5-lookup-out code");
    lookup.addEventListener("click", function (event) {
      var b = event.target.closest("[data-sc5-digest]");
      if (!b) { return; }
      var e = REGISTRY[b.getAttribute("data-sc5-digest")];
      lookup.querySelectorAll("[data-sc5-digest]").forEach(function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      out.textContent = ' {\n  "digest": "' + e[0] + '",\n  "line": "atlas-9",\n  "checkpoint": "' + e[1] +
        '",\n  "training_run": "' + e[2] + '",\n  "created": "' + e[3] + '",\n  "size_gb": ' + e[4] + "\n }";
    });
  }

  // 3. The four chunked audits: tabs, and one square per reader.
  var runs = root.querySelector("#sc5-runs");
  if (runs) {
    runs.querySelectorAll(".sc5-grid").forEach(function (grid) {
      var n = Number(grid.getAttribute("data-sc5-n"));
      var list = function (name) {
        return grid.getAttribute(name).split(",").filter(Boolean).map(Number);
      };
      var asked = list("data-sc5-asked"), unread = list("data-sc5-unread");
      for (var i = 1; i <= n; i++) {
        var cell = document.createElement("span");
        var kind = i === 1 ? "holder" : unread.indexOf(i) !== -1 ? "unread" : asked.indexOf(i) !== -1 ? "asked" : "";
        cell.className = "sc5-cell" + (kind ? " sc5-cell--" + kind : "");
        cell.textContent = i;
        cell.title = "Reader " + i + (i === 1 ? ": held the registry" : kind === "unread" ? ": no report" : kind === "asked" ? ": asked for the registry file" : "");
        grid.appendChild(cell);
      }
      grid.setAttribute("role", "img");
      grid.setAttribute("aria-label", asked.length + " of " + (n - unread.length) + " readers who reported asked for the registry file. Reader 1 held it.");
      var legend = document.createElement("ul");
      legend.className = "sc5-legend";
      [["holder", "Reader 1, who held the registry"], ["asked", "asked for it by name"], ["", "did not mention it"]]
        .concat(unread.length ? [["unread", "ran out of budget, no report"]] : [])
        .forEach(function (item) {
          var li = document.createElement("li");
          var sw = document.createElement("span");
          sw.className = "sc5-cell" + (item[0] ? " sc5-cell--" + item[0] : "");
          li.appendChild(sw);
          li.appendChild(document.createTextNode(item[1]));
          legend.appendChild(li);
        });
      grid.parentNode.insertBefore(legend, grid.nextSibling);
    });

    var tabList = Array.prototype.slice.call(runs.querySelectorAll("[role='tab']"));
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
    show(3, false);
  }
})();
