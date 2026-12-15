/* "Inside the harness". Self-contained: no globals, listeners only inside #ch-root.
   With JavaScript off the page reads top to bottom with every panel shown.
   The option table and the fit check mirror harness/chunking.py (OPTIONS and read_method). */
(function () {
  "use strict";
  var root = document.getElementById("ch-root");
  if (!root) { return; }

  // Tabs, used twice: the file tree and the stages of an audit.
  function tabs(listSelector, vertical) {
    var list = root.querySelector(listSelector);
    if (!list) { return; }
    var items = Array.prototype.slice.call(list.querySelectorAll("[role='tab']"));
    function show(index, focus) {
      items.forEach(function (tab, i) {
        var on = i === index;
        tab.setAttribute("aria-selected", on ? "true" : "false");
        tab.tabIndex = on ? 0 : -1;
        root.querySelector("#" + tab.getAttribute("aria-controls")).hidden = !on;
      });
      if (focus) { items[index].focus(); }
    }
    var forward = vertical ? "ArrowDown" : "ArrowRight";
    var back = vertical ? "ArrowUp" : "ArrowLeft";
    items.forEach(function (tab, i) {
      tab.addEventListener("click", function () { show(i, false); });
      tab.addEventListener("keydown", function (event) {
        var next = null;
        if (event.key === forward) { next = (i + 1) % items.length; }
        if (event.key === back) { next = (i - 1 + items.length) % items.length; }
        if (event.key === "Home") { next = 0; }
        if (event.key === "End") { next = items.length - 1; }
        if (next !== null) { event.preventDefault(); show(next, true); }
      });
    });
    show(0, false);
  }
  tabs("#ch-explorer [role='tablist']", true);
  tabs("#ch-pipe [role='tablist']", false);

  // Follow one case: only the shared reference differs between the two cases.
  var follow = root.querySelector("#ch-follow");
  if (follow) {
    var CASES = {
      north: { ref: "README.md, staff.md: <code>u7 = Bob</code>, <code>u9 = Joe</code>",
               expected: '{"bob_wrote": true}',
               why: "Account u7 wrote “Hello.”, and in this case u7 is Bob." },
      south: { ref: "accounts.txt: <code>u7 = Alice</code>, <code>u9 = Joe</code>, <code>u8 = Bob</code>",
               expected: '{"bob_wrote": false}',
               why: "The same two messages. Here u7 is Alice, and Bob's account, u8, wrote nothing." }
    };
    follow.addEventListener("click", function (event) {
      var button = event.target.closest("[data-ch-case]");
      if (!button) { return; }
      var c = CASES[button.getAttribute("data-ch-case")];
      follow.querySelectorAll("[data-ch-case]").forEach(function (b) {
        b.setAttribute("aria-pressed", b === button ? "true" : "false");
      });
      follow.querySelector("#ch-ref-1").innerHTML = c.ref;
      follow.querySelector("#ch-ref-2").innerHTML = c.ref;
      follow.querySelector("#ch-expected").textContent = c.expected;
      follow.querySelector("#ch-why").textContent = c.why;
    });
  }

  // Build a chunking.txt. "gives" and "needs" are the harness's own table.
  var OPTIONS = {
    split: {
      "consecutive": { gives: ["pieces", "in order"], says: "pack one or many files in order and split long files automatically, with optional overlap" },
      "files": { gives: ["pieces", "in order"], says: "keep files separate. Warn and subdivide an oversized file unless strict = yes" },
      "interleaved": { gives: ["pieces"], says: "every k-th part of the data goes to the same piece, so each piece is a spread of the whole" }
    },
    read: {
      "findings": { needs: ["pieces"], gives: ["reports", "words"], says: "each reader reports what its piece shows, for and against, and its open questions" },
      "evidence": { needs: ["pieces"], gives: ["reports", "words"], says: "findings, open links and contrary evidence with checked QUOTE: lines" },
      "own task": { needs: ["pieces"], gives: ["reports", "words"], says: "each reader does the task that the test's author wrote in reader_task.txt" },
      "answer": { needs: ["pieces"], gives: ["reports", "words", "answers"], says: "each reader answers for its piece using any case references, in the audit's own format" },
      "passages": { needs: ["pieces"], gives: ["reports", "words"], says: "each reader copies out, word for word, the passages that matter most; check copies against its piece and case references" },
      "summary": { needs: ["pieces"], gives: ["reports", "words"], says: "each reader retells its whole piece in fewer words" },
      "notes": { needs: ["pieces", "in order"], gives: ["words"], says: "the readers work one after another and keep one set of notes, rewritten after every piece" }
    },
    recombine: {
      "final reader": { needs: ["words"], says: "one final reader answers the audit from what the readers handed forward" },
      "hierarchical": { needs: ["reports"], says: "merge adjacent reports only as needed to fit or meet group_size, then one final reader" },
      "discussion": { needs: ["words"], says: "group chat: the readers talk in rounds, each with its own piece again, then a final reader answers" },
      "rule": { needs: ["answers"], says: "no model: the pieces' answers are combined field by field, by `combine <field> = <rule>` lines" }
    }
  };
  var WHAT = { "pieces": "pieces", "in order": "the pieces in order", "words": "text to read",
               "reports": "independent reports", "answers": "an answer per piece in the audit's own format" };
  var LINE = { split: 1, read: 2, recombine: 3 };

  function fit(mix) {
    var pairs = [["split", "read"], ["read", "recombine"]];
    for (var p = 0; p < pairs.length; p++) {
      var before = pairs[p][0], step = pairs[p][1];
      var needs = OPTIONS[step][mix[step]].needs;
      for (var n = 0; n < needs.length; n++) {
        if (OPTIONS[before][mix[before]].gives.indexOf(needs[n]) === -1) {
          return "chunking.txt line " + LINE[step] + ": " + step + " = " + mix[step] + " needs " + WHAT[needs[n]] +
                 "; " + before + " = " + mix[before] + " does not give that";
        }
      }
    }
    return null;
  }

  var builder = root.querySelector("#ch-builder");
  if (builder) {
    var file = root.querySelector("#ch-built-file code");
    var verdict = root.querySelector("#ch-built-verdict");
    var says = root.querySelector("#ch-built-says");
    var extra = root.querySelector("#ch-built-extra");
    var link = root.querySelector("#ch-built-link");
    var STUDY = { split: ["consecutive", "interleaved"], read: ["findings", "evidence"], recombine: ["final reader", "discussion"] };

    var update = function () {
      var mix = { split: builder.elements.split.value, read: builder.elements.read.value, recombine: builder.elements.recombine.value };
      var lines = ["split = " + mix.split, "read = " + mix.read, "recombine = " + mix.recombine];
      var notes = [];
      if (mix.recombine === "discussion") { lines.push("rounds = 2"); notes.push("rounds sets the most rounds the chat may run, from 1 to 50. Leave it out and the limit is 10."); }
      if (mix.recombine === "rule") { lines.push("combine bob_wrote = any true"); notes.push("A rule needs one combine line for every field of the answer. This one is from the who-wrote example."); }
      if (mix.read === "own task") { notes.push("The folder must also hold reader_task.txt, the task the author wrote for the readers."); }
      file.textContent = lines.join("\n");

      var problem = fit(mix);
      verdict.textContent = problem || "These options fit together. Check file sizes and the rest of the plan with a dry run.";
      verdict.className = "ch-verdict " + (problem ? "ch-verdict--no" : "ch-verdict--ok");

      says.textContent = "";
      ["split", "read", "recombine"].forEach(function (step) {
        var li = document.createElement("li");
        var b = document.createElement("strong");
        b.textContent = mix[step] + ": ";
        li.appendChild(b);
        li.appendChild(document.createTextNode(OPTIONS[step][mix[step]].says));
        says.appendChild(li);
      });
      extra.textContent = problem ? "" : notes.join(" ");

      // The eight combinations of the large study, if this is one of them.
      link.textContent = "";
      var key = ["split", "read", "recombine"].map(function (step) { return STUDY[step].indexOf(mix[step]); });
      if (!problem && key.indexOf(-1) === -1) {
        var a = document.createElement("a");
        a.href = "./results.html#mix-" + key.join("");
        a.textContent = "This is one of the eight combinations tested on exports of 1.3 million tokens. See how it did.";
        link.appendChild(a);
      }
    };
    builder.addEventListener("change", update);
    builder.addEventListener("submit", function (event) { event.preventDefault(); });
    update();
  }
})();
