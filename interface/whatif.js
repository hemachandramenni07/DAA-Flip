"use strict";
// This sandbox owns its timelines. A forecast never sends a move to the match.
(() => {
  const modal = $("modal"),
    body = $("content");
  let book,
    key,
    source,
    timer,
    version = 0,
    resume = false;
  const names = ["Your choice", "Greedy", "Optimal · DP"];
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const count = (n) => n + " move" + (n === 1 ? "" : "s");
  const guide = (text) => `<div class="wi-guide"><img src="spark.svg" alt=""> <div>${text}</div></div>`;
  const button = (id, text, cls = "") => `<button class="${cls}" id="wi-${id}">${text}</button>`;
  const bind = (id, fn) => ($("wi-" + id).onclick = fn);
  function resetView() {
    ++version;
    clearInterval(timer);
    modal.scrollTop = 0;
  }
  function open() {
    if (!s || busy || modal.open) return;
    resume = playing;
    // Keep each decision even after rewinding, including sibling branches.
    const current = JSON.stringify([s.name, s.size, s.initial, s.human.moves]);
    if (key !== current) {
      key = current;
      book = new Map();
      source = "live";
    }
    modal.classList.add("butterfly");
    dialog("What If?", "");
    $("dialogTitle").innerHTML = $("whatif").innerHTML + "<span>The Butterfly Effect</span>";
    predict();
  }
  $("whatif").onclick = open;
  modal.addEventListener("close", () => {
    if (!modal.classList.contains("butterfly")) return;
    resetView();
    modal.classList.remove("butterfly", "revealed");
    body.replaceChildren();
    if (resume) {
      playing = true;
      studio();
      schedule();
    }
  });
  function session() {
    if (!book.has(source)) {
      const trap = source === "trap";
      const size = trap ? 3 : s.size;
      const state = trap
        ? s.practice
        : source === "live"
          ? s.human.state
          : replayBoard(s.human.moves.slice(0, Number(source)));
      const nodes = [{ state, depth: 0, extra: 0, hits: 0, path: [], parent: -1 }];
      book.set(source, { size, nodes, index: 0 });
    }
    return book.get(source);
  }
  function stats(node) {
    const score = node.depth ? Math.round((100 * node.hits) / node.depth) + "%" : "—";
    return `<div class="wi-stats"><div>Butterfly score<strong>${score}</strong></div><div>Mistake meter<strong>+${count(node.extra)}</strong></div></div>`;
  }
  function predict() {
    resetView();
    modal.classList.remove("revealed");
    const run = session(),
      { nodes, index, size } = run,
      node = nodes[index];
    const { state, depth } = node,
      solved = state === 2 ** (size * size) - 1;
    const options = [
      ["live", s.name + " · current board"],
      ["trap", "Practice · Greedy trap"],
      ...s.human.moves.map((m, i) => [String(i), "Live game · before move " + (i + 1)]),
    ];
    const choices = options
      .map(
        ([value, label]) =>
          `<option value="${value}" ${source === value ? "selected" : ""}>${label}</option>`,
      )
      .join("");
    const history = nodes
      .map(
        (n, i) =>
          `<option value="${i}" ${i === index ? "selected" : ""}>${i ? "#" + i + " · " + count(n.depth) + " · " + n.path.join(" → ") : "Start of this board"}</option>`,
      )
      .join("");
    const tiles = Array.from({ length: size * size }, (_, i) => {
      const on = !!bit(state, i);
      return `<button class="tile ${on ? "lit" : ""}" aria-label="Predict tile ${i + 1}, ${on ? "lit" : "dark"}" ${solved ? "disabled" : ""}>${face(on)}<small>${i + 1}</small></button>`;
    }).join("");
    body.innerHTML = `<div class="wi-predict">
      <div><div class="wi-line"><label for="wi-source">Puzzle</label><select id="wi-source">${choices}</select></div>
      <div class="wi-grid" style="--n:${size}" role="group" aria-label="Prediction board">${tiles}</div></div>
      <div class="wi-notes">
      <div><div class="wi-tag">${solved ? "Reef complete" : "Prediction challenge · Move " + (depth + 1)}</div>
      <h3 tabindex="-1" id="wi-prompt">${solved ? "Every tile is glowing!" : "Which tile starts a shortest route?"}</h3></div>
      ${guide(solved ? (depth ? `You solved it in <b>${count(depth)}</b>. You predicted ${node.hits} of ${depth} shortest steps. Travel back to try another path.` : "This reef is already lit. Pick another starting point above.") : "Pick a tile to see three futures. Your live game stays exactly where you left it.")}
      ${stats(node)}
      <small>Score tracks your shortest picks. The meter totals extra moves on this path.</small>
      <div><label for="wi-history">${icon("undo")} Time travel</label>
      <div class="wi-line"><select id="wi-history">${history}</select>${button("back", "Back")}</div></div>
      <div id="wi-notice" role="status"></div>
      </div></div>`;
    $("wi-source").onchange = (e) => {
      source = e.target.value;
      predict();
    };
    $("wi-history").onchange = (e) => {
      run.index = Number(e.target.value);
      predict();
    };
    $("wi-back").disabled = index === 0;
    bind("back", () => {
      run.index = node.parent;
      predict();
    });
    $("wi-prompt").focus({ preventScroll: true });
    const buttons = [...body.querySelectorAll(".wi-grid button")];
    function markPick(i) {
      buttons.forEach((b, j) => {
        const near =
          i >= 0 &&
          Math.abs(Math.floor(i / size) - Math.floor(j / size)) + Math.abs((i % size) - (j % size)) <= 1;
        b.classList.toggle("mark", near);
        b.classList.toggle("target", i === j);
      });
    }
    buttons.forEach((b, i) => {
      b.onpointerenter = b.onfocus = () => markPick(i);
      b.onpointerleave = b.onblur = () => markPick(-1);
      b.onkeydown = (e) => {
        const step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -size, ArrowDown: size }[e.key];
        if (step) {
          e.preventDefault();
          buttons[i + step]?.focus();
        }
      };
      b.onclick = async () => {
        const token = ++version;
        buttons.forEach((t) => (t.disabled = true));
        const notice = $("wi-notice");
        notice.textContent = "Checking the shortest paths…";
        try {
          const result = await api({ op: "forecast", state, size, cell: i });
          if (token !== version || !modal.open) return;
          if (result.status === "ready") {
            reveal(run, node, result);
            return;
          }
          notice.textContent =
            result.status === "unreachable"
              ? "No solution exists from this board. Try the Greedy trap practice puzzle."
              : result.error || "Choose another starting board.";
        } catch (err) {
          notice.textContent = "Could not compare moves. Try again.";
        }
        buttons.forEach((t) => (t.disabled = false));
      };
    });
  }

  function explanation([mine, greedy, best]) {
    const change =
      mine.gain > 0
        ? `lit ${mine.gain} more`
        : mine.gain < 0
          ? `darkened ${-mine.gain}`
          : "kept the same number of lit";
    const verdict = mine.extra
      ? `You ${change} tile${Math.abs(mine.gain) === 1 ? "" : "s"}, but tile ${mine.moves[0] + 1} adds <b>${count(mine.extra)}</b>. Tile ${best.moves[0] + 1} keeps the shortest route open.`
      : `<b>Shortest pick!</b> ${mine.moves[0] !== best.moves[0] ? "Your tile and the DP pick are equally good." : "Your prediction matches the DP pick."}`;
    return verdict + (greedy.outcome === "stalled" ? " Greedy stops when no press adds light." : "");
  }
  function reveal(run, node, { branches, distance }) {
    resetView();
    modal.classList.add("revealed");
    const { size, nodes, index } = run,
      mine = branches[0];
    const max = Math.max(...branches.map((b) => b.moves.length));
    let turn = 1,
      rolling = false;
    const row = (label, fn) =>
      `<tr><th scope="row">${label}</th>${branches.map((b, i) => `<td class="${b.outcome}">${fn(b, i)}</td>`).join("")}</tr>`;
    const wires = branches
      .map(
        (b, i) => `<path class="${b.outcome}" d="M300 0 C300 19 ${100 + i * 200} 6 ${100 + i * 200} 31" />`,
      )
      .join("");
    const result = (b) =>
      b.outcome === "stalled"
        ? "Stalled · " + b.moves.length
        : (b.outcome === "optimal" ? "Shortest" : "Longer") + " · " + b.moves.length;
    body.innerHTML = `<div class="wi-fork">
      <div class="wi-origin">${mini(node.state, 0, -1, false, size)}<div><b>Move ${node.depth + 1}</b><br>Minimum · ${count(distance)}</div></div>
      <svg viewBox="0 0 600 32" preserveAspectRatio="none" aria-hidden="true">${wires}</svg></div>
      <table class="wi-table" aria-label="Three possible futures">
      <colgroup><col class="wi-label"><col><col><col></colgroup>
      <thead><tr><th scope="col">First press</th>
      ${branches.map((b, i) => `<th scope="col" class="${b.outcome}">${names[i]}<strong>${b.moves.length ? "Tile " + (b.moves[0] + 1) : "No press"}</strong></th>`).join("")}</tr></thead>
      <tbody>
      ${row("Playback", (_, i) => `<div id="future-${i}"></div>`)}
      ${row("Lights gained", (b) => (b.gain === null ? "—" : signed(b.gain)))}
      ${row("Minimum left", (b) => b.left)}
      ${row("Extra moves", (b) => (b.extra === null ? "—" : "+" + b.extra))}
      ${row("Full route", (b) => `<b>${result(b)}</b>`)}
      </tbody></table>
      <div class="wi-controls">${button("play", "Play")}${button("first", "First press")}
      <input type="range" id="wi-turn" aria-label="Replay move" min="0" max="${max}" value="1">
      <span id="wi-step"></span></div>
      ${guide(explanation(branches))}
      <div class="wi-actions">${button("again", icon("undo") + "Try another")}
      ${button("choose", "Continue with tile " + (mine.moves[0] + 1) + icon("arrow"), "red")}</div>
      <details><summary>How to read the table</summary>
      <p>The first three numbers describe only the first press. Extra moves = 1 + minimum left − starting minimum. Dynamic Programming (DP) computes both minimums. Any shortest first press earns a hit.</p>
      <p>The last row counts presses in the full animation. You and Optimal finish with DP. Greedy always picks the first largest positive gain. Red means Greedy stalled, orange means a longer route and green means a shortest route.</p>
      <p>Continue applies only your first tile to the copy. Your score is the percentage of shortest picks on this path. Time travel restores that path’s score and mistake meter.</p></details>`;
    function renderFrame() {
      branches.forEach(({ moves, boards }, i) => {
        const t = Math.min(turn, moves.length);
        const last = t ? moves[t - 1] : -1;
        const caption = !turn
          ? "Start"
          : t === moves.length
            ? boards[t] === 2 ** (size * size) - 1
              ? "Solved"
              : "Stalled"
            : "Tile " + (last + 1);
        $("future-" + i).innerHTML =
          mini(boards[t], t ? flip(boards[t], boards[t - 1]) : 0, last, true, size) +
          `<span>${caption}</span>`;
      });
      $("wi-turn").value = turn;
      $("wi-step").textContent = turn + " / " + max;
      $("wi-play").innerHTML = rolling
        ? icon("pause") + "Pause"
        : turn === max
          ? icon("reset") + "Replay"
          : icon("play") + "Play";
    }
    function play(start) {
      clearInterval(timer);
      rolling = start;
      if (start) {
        if (turn === max) turn = 0;
        timer = setInterval(() => {
          turn++;
          if (turn === max) play(false);
          else renderFrame();
        }, 1050 / speed);
      }
      renderFrame();
    }
    bind("play", () => play(!rolling));
    bind("first", () => {
      turn = 1;
      play(false);
    });
    $("wi-turn").oninput = (e) => {
      turn = Number(e.target.value);
      play(false);
    };
    bind("again", predict);
    bind("choose", () => {
      const tile = mine.moves[0] + 1;
      let next = nodes.findIndex((n) => n.parent === index && n.path.at(-1) === tile);
      if (next < 0) {
        next = nodes.length;
        nodes.push({
          parent: index,
          state: mine.boards[1],
          depth: node.depth + 1,
          hits: node.hits + Number(!mine.extra),
          extra: node.extra + mine.extra,
          path: [...node.path, tile],
        });
      }
      run.index = next;
      predict();
    });
    beep(mine.extra ? 300 : 650);
    play(!reduced.matches && max > 1);
    $("wi-play").focus({ preventScroll: true });
  }
})();
