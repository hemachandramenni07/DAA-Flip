"use strict";
const $ = (id) => document.getElementById(id);
const paths = {
  wave: "M2 13q6-14 13-10 6 3 3 9c-2-5-7-3-6 1 2 6 8 4 10 1M2 18q4-3 8 0t12 0",
  watch: "M2 4h20v14H2zm6 17h8M10 8v6l5-3Z",
  lesson: "M3 4h18v13H3zM12 17v4m-4 0h8M7 13l4-4 3 2 3-4",
  bolt: "M14 1 3 14h8l-2 9 12-14h-8z",
  game: "M8 6h8q4-2 6 10c1 4-2 6-5 2l-2-2H9l-2 2c-3 4-6 2-5-2Q4 4 8 6ZM6 11h4m-2-2v4m7-2h.2m2-2h.2",
  bot: "M12 3v4m-1-4h2M5 8q-2 0-2 3v6q0 3 3 3h12q3 0 3-3v-6q0-3-3-3ZM8 13v2m8-2v2M1 13v3m22-3v3",
  full: "M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6",
  help: "M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M9 9a3 3 0 1 1 4 3l-1 2m0 3h.01",
  volume: "M3 9h4l5-5v16l-5-5H3Zm13 0q3 3 0 6m3-9q6 6 0 12",
  mute: "M3 9h4l5-5v16l-5-5H3Zm13 1 5 5m-5 0 5-5",
  sun: "M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 1v2m0 18v2M1 12h2m18 0h2M4 4l2 2m12 12 2 2M4 20l2-2M18 6l2-2",
  hand: "M10 13V4a2 2 0 0 1 4 0v6q2-2 4 0l3 2v5l-3 5H9l-6-8q0-4 4-2l3 3M5 4l-2-1m2 5H2",
  undo: "M3 10h11a6 6 0 0 1 0 11M8 5l-5 5 5 5",
  redo: "M21 10H10a6 6 0 0 0 0 11m6-16 5 5-5 5",
  reset: "M4 10a8 8 0 1 1 1 7M4 4v6h6",
  bulb: "M8 16c0-3-4-4-3-9a7 7 0 1 1 14 2c0 3-3 4-3 7zm1 3h6m-5 3h4",
  brain:
    "M12 6a4 4 0 0 0-8 1q-4 2-1 7-1 5 4 5 4 4 5-1 1 5 5 1 5 0 4-5 3-5-1-7a4 4 0 0 0-8-1v12M4 7q4 0 4 3m8 4q4 0 4 3M8 14q-3 1-2 4m10-8q0-3 4-3",
  tree: "M9 2h6v6H9zM2 16h7v6H2zm13 0h7v6h-7zM12 8v4m-7 4v-4h14v4",
  info: "M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 11v6m0-10h.01",
  down: "M6 9l6 6 6-6",
  left: "M15 5l-7 7 7 7",
  right: "M9 5l7 7-7 7",
  arrow: "M2 12h19m-7-7 7 7-7 7",
  step: "M5 5v14l11-7zm14 0v14",
  pause: "M8 5v14m8-14v14",
  play: "M6 4v16l14-8z",
  film: "M2 4h20v16H2zm8 4v8l6-4z",
  grid: "M3 3h6v6H3zm12 0h6v6h-6zM3 15h6v6H3zm12 0h6v6h-6zM6 9v6m12-6v6M9 6h6M9 18h6",
  chart: "M4 4v16h17M9 15v-5m5 5V4m5 11V8",
  focus: "M12 2v5m0 10v5M2 12h5m10 0h5M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0",
  tune: "M3 7h4m4 0h10M3 17h10m4 0h4M7 5h4v4H7zm6 10h4v4h-4z",
  shuffle: "M3 6h3c5 0 6 12 11 12h4m-3-3 3 3-3 3M3 18q3 0 5-3m6-6q2-3 4-3h3m-3-3 3 3-3 3",
  x: "M6 6l12 12M6 18 18 6",
};
const icon = (k) =>
  `<svg viewBox="0 0 24 24" width="20" height="20" fill="${k === "play" ? "currentColor" : "none"}" stroke="currentColor" stroke-width="2.35" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${paths[k]}"/></svg>`;
document.querySelectorAll("[data-i]").forEach((i) => (i.innerHTML = icon(i.dataset.i)));
const desc = [
  [
    "Greedy",
    "Test every tile and pick the one that lights the most extra tiles. On a tie, take the lowest tile number. If no move helps immediately, stop.",
    "May get stuck even when a solution exists.",
    "O(N²)",
    "O(N)",
  ],
  [
    "Backtracking",
    "At each tile, skip it first. If that fails, go back and try pressing it. Abandon a branch when a dark tile cannot be reached by the remaining presses.",
    "Finds the first solution, which may be longer than necessary.",
    "O(2ᴺ + N²)",
    "O(N)",
  ],
  [
    "Branch and Bound",
    "Keep the shortest solution seen. A click can light at most five tiles. If moves used plus the minimum extra clicks cannot beat the record, cut the branch.",
    "Finds the fewest clicks or proves the board impossible.",
    "O(2ᴺ + N²)",
    "O(N)",
  ],
  [
    "Divide and Conquer",
    "Split the click choices in half. Merge-sort the right half by effect and cost. For each left effect, binary-search for the cheapest matching right effect.",
    "The cheapest compatible pair gives a minimum solution.",
    "O(N × 2^⌈N/2⌉)",
    "O(2^⌈N/2⌉ + N)",
  ],
  [
    "Dynamic Programming",
    "Process one tile per layer. Compare skipping and pressing it. If two paths flip the same set of tiles, keep the cheaper path. Only two layers need to stay in memory.",
    "The last layer gives the least cost for the required effect, if reachable.",
    "O(N × 2ᴺ) expected upper bound",
    "O(2ᴺ + N)",
  ],
];
let s,
  busy = false,
  playing = false,
  autoCPU = true,
  speed = 1,
  moveTimer,
  traceTimer,
  toastTimer,
  ac,
  sound = true,
  hint = -1,
  tick = 0,
  traceAt = 0,
  pathOnly = false;
let at = 0,
  trail = [],
  page = 0,
  actor = "human",
  graphCell = 0;
const indices = () => s.masks.map((_, i) => i);
const bit = (state, i) => Math.floor(state / 2 ** i) % 2;
const flip = (state, mask) => Number(BigInt(state) ^ BigInt(mask));
const lit = (state) => state.toString(2).split("1").length - 1;
const goal = () => 2 ** (s.size ** 2) - 1;
const delta = (state, i) => lit(flip(state, s.masks[i])) - lit(state);
const signed = (n) => (n > 0 ? "+" + n : String(n));
const opts = (items) => items.map((v) => `<option>${v}</option>`).join("");
const ids = (arr) => arr.map((x) => x + 1).join(", ");
const current = () => (s.duel ? s.cpu : s.human);
const route = () => s.plan.moves.slice(s.duel ? s.cpu.moves.length : s.watch ? s.human.moves.length : 0);
function toast(text) {
  $("toast").textContent = text;
  $("toast").classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => $("toast").classList.remove("show"), 3100);
}
function beep(freq = 510) {
  if (!sound || !ac) return;
  const o = ac.createOscillator(),
    v = ac.createGain(),
    now = ac.currentTime;
  o.connect(v).connect(ac.destination);
  o.frequency.setValueAtTime(freq, now);
  o.frequency.exponentialRampToValueAtTime(freq * 1.5, now + 0.1);
  v.gain.setValueAtTime(0.065, now);
  v.gain.exponentialRampToValueAtTime(0.0001, now + 0.14);
  o.start();
  o.stop(now + 0.15);
}
document.addEventListener("pointerdown", () => {
  if (sound && window.AudioContext) {
    ac ??= new AudioContext();
    ac.resume();
  }
});
const api = (msg) =>
  fetch("game", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(msg),
  }).then((r) => r.json());
setInterval(() => api({ op: "ping" }).catch(() => {}), 20000);
function stop() {
  clearTimeout(moveTimer);
  playing = false;
}
async function send(op, data = {}, automatic = false) {
  if (busy || ($("modal").open && automatic)) return;
  if (!automatic) stop();
  busy = true;
  const before = s;
  const pending = setTimeout(() => document.body.classList.add("busy"), 150);
  try {
    const fresh = await api({ op, ...data });
    if (fresh.error) {
      toast(fresh.error);
      return;
    }
    s = fresh;
    hint = -1;
    tick++;
    traceAt = 0;
    pathOnly = false;
    if (s.watch && ["mode", "reset", "start", "method", "state"].includes(op)) playing = true;
    if (!s.duel && !route().length) stop();
    const animated = ["move", "undo", "redo", "step"].includes(op);
    const mask = animated && before ? flip(before.human.state, s.human.state) : 0;
    actor = s.duel ? (op === "move" ? "human" : "cpu") : "human";
    resetTree();
    render(mask);
    if (animated) beep(op === "undo" ? 245 : 430 + lit(s.human.state) * 13);
    if (
      animated &&
      (!s.duel
        ? s.human.state === goal()
        : !s.cpuTurn && !s.humanTurn && s.plan.status !== "exhausted without solution")
    ) {
      stop();
      celebrate();
    } else schedule();
  } catch (e) {
    stop();
    console.error(e);
    toast("Could not update the game. Reopen Flip Lab if the window disconnected.");
  } finally {
    busy = false;
    clearTimeout(pending);
    document.body.classList.remove("busy");
  }
}
$("cancel").onclick = () => api({ op: "cancel" });
function schedule() {
  clearTimeout(moveTimer);
  if ((s.duel && s.cpuTurn && autoCPU) || (!s.duel && playing && route().length))
    moveTimer = setTimeout(() => send("step", {}, true), (s.watch ? 1600 : 950) / speed);
}
function start(name, size = s.size, seed = s.seed, rows = "") {
  return send("start", { name, size, seed, rows });
}
function random(size) {
  start("Generated", size, Math.floor(Math.random() * 1000000));
}
function mini(state, mask = 0, focus = -1, after = false, size = s.size) {
  return `<div class="mini" style="--n:${size}">${Array.from({ length: size * size }, (_, i) => i)
    .map(
      (i) =>
        `<span class="${bit(state, i) ? "on " : ""}${bit(mask, i) ? (after ? "changed" : "affected") : ""} ${i === focus ? "chosen" : ""}"></span>`,
    )
    .join("")}</div>`;
}
function stencil(index) {
  const n = s.size,
    r = Math.floor(index / n),
    c = index % n;
  let a = "";
  for (let j = -1; j <= 1; j++)
    for (let k = -1; k <= 1; k++) {
      const t = (r + j) * n + c + k;
      a += `<b style="background:${c + k >= 0 && c + k < n && t >= 0 && t < n * n && bit(s.masks[index], t) ? "currentColor" : "transparent"}"></b>`;
    }
  return '<div class="stencil">' + a + "</div>";
}
function face(on) {
  const shining =
    '<g fill="#103965"><ellipse cx="19" cy="23" rx="6.5" ry="8.4"/><ellipse cx="51" cy="23" rx="6.5" ry="8.4"/></g><g fill="#f0ffff"><circle cx="17" cy="20" r="2.3"/><circle cx="49" cy="20" r="2.3"/></g><path d="M29 30q6 10 12 0" stroke="currentColor" stroke-linecap="round" stroke-width="3.6" fill="none"/><g fill="#ff99b3"><ellipse cx="11" cy="33" rx="6" ry="3.2"/><ellipse cx="59" cy="33" rx="6" ry="3.2"/></g>';
  const asleep =
    '<g stroke="#a4ace9" stroke-width="4" stroke-linecap="round" fill="none"><path d="M9 23q8 9 16 0m20 0q8 9 16 0"/></g><ellipse cx="35" cy="32" rx="3" ry="3.5" fill="#9398d3"/>';
  return '<svg class="face" viewBox="0 0 70 54" aria-hidden="true">' + (on ? shining : asleep) + "</svg>";
}
function mark(i) {
  [...$("board").children].forEach((b, k) => {
    b.classList.toggle("mark", i >= 0 && Boolean(bit(s.masks[i], k)));
    b.classList.toggle("target", i === k);
  });
}
function drawBoard(mask) {
  const board = $("board"),
    h = s.human,
    total = s.size ** 2,
    lights = lit(h.state);
  $("lit").textContent = lights + "/" + total;
  $("moves").textContent = h.moves.length;
  document.querySelector(".meter div").style.width = (100 * lights) / total + "%";
  $("goal").textContent = s.duel
    ? s.outcome.split(".")[0]
    : lights === total
      ? "Every tile is glowing!"
      : s.watch
        ? "CPU · " + (playing ? "Playing" : "Paused")
        : "Light up the whole reef.";
  board.style.setProperty("--n", s.size);
  if (board.children.length !== total) {
    board.innerHTML = indices()
      .map((i) => '<button class="tile"></button>')
      .join("");
  }
  [...board.children].forEach((b, i) => {
    const on = !!bit(h.state, i);
    b.className = "tile" + (on ? " lit" : "");
    b.disabled = !s.humanTurn;
    b.setAttribute(
      "aria-label",
      `Tile ${i + 1}, ${on ? "lit" : "dark"}, flips ${ids(indices().filter((j) => bit(s.masks[i], j)))}`,
    );
    b.innerHTML = face(on) + "<small>" + (i + 1) + "</small>" + stencil(i);
    if (bit(mask, i)) {
      void b.offsetWidth;
      b.classList.add("flip");
    }
    b.onpointerenter = () => {
      if (!s.watch) mark(i);
    };
    b.onpointerleave = () => {
      if (!s.watch) mark(hint);
    };
    b.onfocus = () => {
      if (b.matches(":focus-visible")) mark(i);
    };
    b.onblur = () => mark(hint);
    b.onclick = () => send("move", { cell: i });
    b.onkeydown = (e) => {
      const move = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -s.size, ArrowDown: s.size }[e.key];
      if (move) {
        e.preventDefault();
        board.children[i + move]?.focus();
      }
    };
  });
  $("undo").disabled = s.duel || !h.moves.length;
  $("redo").disabled = s.duel || !h.redo;
  $("hint").disabled = s.watch || s.duel || !route().length;
}
function render(mask) {
  for (const [id, active] of Object.entries({
    solo: !s.duel && !s.watch,
    versus: s.duel,
    watch: s.watch,
  })) {
    $(id).classList.toggle("active", active);
    $(id).setAttribute("aria-pressed", active);
  }

  $("method").selectedIndex = s.method;
  $("methodBadge").textContent = "R" + [1, 1, 1, 2, 3][s.method];
  $("type").innerHTML = opts([
    ...s.demos,
    ...[3, 4, 5, 6].map((n) => "Random " + n + " × " + n),
    "Generated",
    "Custom",
  ]);
  $("type").value = s.name;
  $("size").value = s.size;
  drawBoard(mask);
  studio();
  tree();
}
function sample(st, title, mask = 0, i = -1, after = false) {
  return `<div class="sample">${mini(st, mask, i, after)}<span>${title}</span></div>`;
}
function studio() {
  const r = s.plan,
    st = current().state,
    i = route()[0],
    n = route().length,
    solved = st === goal(),
    a = r.stats;
  const help = [
    "Pick the biggest instant gain. Ties go to the lowest tile number.",
    "Skip a tile first. If that fails, go back and try pressing it.",
    "Cut branches that cannot beat the best route found so far.",
    "Find two sets of clicks whose combined flips light the board.",
    "Keep the cheapest way to make each flip pattern.",
  ][s.method];
  let title, art, badge, story;
  if (i !== undefined) {
    const after = flip(st, s.masks[i]),
      gain = delta(st, i);
    title = `${s.duel || s.watch ? "CPU move" : "Next move"} · Tile ${i + 1}`;
    art =
      sample(st, s.duel ? "CPU now" : "Before", s.masks[i], i) +
      icon("arrow") +
      sample(after, "After", s.masks[i], -1, true);
    badge =
      s.method === 0
        ? `${signed(gain)} light${gain === 1 ? "" : "s"}`
        : `${n} move${n === 1 ? "" : "s"} left`;
    const reason = [
      `Tile ${i + 1} takes you from ${lit(st)} to ${lit(after)} lights.${r.status === "stuck" ? " Greedy will stall before the finish." : ""}`,
      `This route is the first solution found after ${a.backtracks} backtracks.`,
      `The solver cut ${a.prunes} branch${a.prunes === 1 ? "" : "es"} using its cost bound.`,
      `It sorted ${a["sorted rows"]} rows and found ${a.matches} matching pair${a.matches === 1 ? "" : "s"}.`,
      `The largest layer kept ${a.peak} distinct patterns.`,
    ][s.method];
    story = `<strong>${help}</strong> ${reason}`;
  } else {
    title = solved
      ? s.duel || s.watch
        ? "CPU finished"
        : "All lit!"
      : r.status === "stuck"
        ? "Greedy is stuck"
        : "No route";
    art = sample(st, lit(st) + " of " + s.size ** 2 + " lit");
    badge = solved ? "Complete" : r.status === "stuck" ? "Local stop" : "Unreachable";
    story = solved
      ? "Every tile is lit. No more clicks are needed."
      : r.status === "stuck"
        ? "No click lights more tiles immediately. <strong>Try Branch and Bound</strong> to see if a temporary setback helps."
        : "The remaining flips cannot produce the goal. Pick a generated board for a guaranteed solution.";
  }
  if (s.duel) {
    title = `CPU · ${s.cpu.moves.length} ${s.cpu.moves.length === 1 ? "move" : "moves"}`;
    art = sample(st, lit(st) + " lit", s.masks[i] || 0, i);
    badge = i !== undefined ? "Next · " + (i + 1) : badge;
    story = "<strong>" + s.outcome + "</strong> " + help;
  }
  if (r.status === "cancelled") {
    title = "Search cancelled";
    badge = "Paused";
    story = "Use Reset to try again, or select another solver.";
  }
  $("studioBody").innerHTML =
    `<div class="picture"><h3>${title}</h3><div class="compare">${art}</div><em>${badge}</em></div><div class="story">${story}</div>`;
  $("step").innerHTML = icon("step") + (s.duel ? "CPU step" : "Step");
  $("step").disabled = s.duel ? !s.cpuTurn : i === undefined;
  if (s.watch) {
    $("goal").textContent = solved
      ? "CPU solved the reef!"
      : !n
        ? "CPU · " + r.status
        : playing
          ? "CPU playing · " + n + " left"
          : "CPU paused · " + n + " left";
    mark(i ?? -1);
  }
  const active = s.duel ? autoCPU : playing;
  $("play").disabled = !s.duel && i === undefined;
  $("play").innerHTML =
    icon(active ? "pause" : "play") +
    (s.duel ? (active ? "Auto on" : "Auto off") : active ? "Pause" : s.watch ? "Resume" : "Auto play");
}
// A tree of legal board transitions. Its branches are independent of the solver trace.
function resetTree() {
  at = s[actor].moves.length;
  trail = [];
  page = 0;
}
function replayBoard(moves, st = s.initial) {
  return moves.reduce((v, i) => flip(v, s.masks[i]), st);
}
function tree() {
  const player = s[actor],
    past = player.moves.slice(0, at);
  const root = replayBoard([...past, ...trail]),
    done = root === goal(),
    isLive = at === player.moves.length && !trail.length;
  const actual = at < player.moves.length && !trail.length ? player.moves[at] : undefined;
  const plan =
    actor === "cpu" || s.watch ? s.plan.moves.slice(at) : s.duel || at < player.moves.length ? [] : route();
  const follows = trail.every((v, i) => v === plan[i]);
  const pick = actual ?? (follows ? plan[trail.length] : undefined);
  const ranked = indices().sort(
    (a, b) => Number(b === pick) - Number(a === pick) || delta(root, b) - delta(root, a) || a - b,
  );
  const pages = Math.ceil(ranked.length / 3);
  $("prev").disabled = at <= 0;
  $("next").disabled = at === player.moves.length;
  $("turn").textContent =
    `${s.duel ? (actor === "cpu" ? "CPU · " : "You · ") : ""}Move ${at}${trail.length ? " + " + trail.length + " preview" : ""}`;
  $("turn").title = "Review moves";
  $("back").disabled = isLive && at === 0;
  $("live").disabled = isLive;
  let nodes = ranked.slice(page * 3, page * 3 + 3);
  const label = actual !== undefined ? "Played" : "Solver pick";
  let branches = nodes
    .map(
      (i) =>
        `<div class="branch"><button class="node ${i === pick ? "pick" : ""}" data-cell="${i}" aria-label="Preview tile ${i + 1}, gain ${signed(delta(root, i))}"><span>Tile ${i + 1}</span>${mini(flip(root, s.masks[i]))}<b>${i === pick ? "★ " : ""}${signed(delta(root, i))} lit</b></button></div>`,
    )
    .join("");
  $("branches").innerHTML =
    `<svg class="edge"></svg><div class="rootNode">${mini(root)}</div>` +
    (done
      ? "<h3>Goal reached!</h3>"
      : `<div class="choices">${branches}</div>
 <div class="page"><button id="pgL" aria-label="Previous choices">${icon("left")}</button><span>${page * 3 + 1}–${page * 3 + nodes.length} of ${ranked.length} choices</span><button id="pgR" aria-label="More choices">${icon("right")}</button></div>`) +
    `<div class="caption">${trail.length ? "<b>Preview · " + ids(trail.slice(-5)) + "</b><br>" : pick !== undefined && !done ? "<b>★ " + label + " · Tile " + (pick + 1) + "</b><br>" : ""}${done ? "All tiles are lit." : trail.length ? "Choose another branch or go back." : "Tap a branch to explore a move."}</div>` +
    (s.duel ? `<button id="swap" class="swap">View ${actor === "cpu" ? "your" : "CPU"} tree</button>` : "");
  if (!done) {
    $("pgL").onclick = () => {
      page = (page + pages - 1) % pages;
      tree();
    };
    $("pgR").onclick = () => {
      page = (page + 1) % pages;
      tree();
    };
    document.querySelectorAll(".node").forEach(
      (b) =>
        (b.onclick = () => {
          stop();
          studio();
          trail.push(+b.dataset.cell);
          page = 0;
          beep(340);
          tree();
        }),
    );
  }
  $("turn").onclick = historyDialog;
  if (s.duel)
    $("swap").onclick = () => {
      actor = actor === "cpu" ? "human" : "cpu";
      resetTree();
      tree();
    };

  drawEdges();
}
function drawEdges() {
  const root = document.querySelector(".rootNode"),
    box = $("branches").getBoundingClientRect();
  if (!root || !box.width) return;
  const base = root.getBoundingClientRect(),
    x = base.left + base.width / 2 - box.left,
    y = base.bottom - box.top;
  const paths = [...document.querySelectorAll(".node")].map((b) => {
    const rect = b.getBoundingClientRect(),
      tx = rect.left + rect.width / 2 - box.left,
      ty = rect.top - box.top - 4;
    const active = b.classList.contains("pick"),
      color = active ? "#6bf1c7" : "#9c8cb8";
    const mid = (y + ty) / 2;
    return `<path d="M${x} ${y} C${x} ${mid},${tx} ${mid},${tx} ${ty}" stroke="${color}" fill="none" stroke-width="${active ? 3.5 : 2.5}" class="${active ? "currentLine" : ""}"/><circle cx="${tx}" cy="${ty}" r="3.5" fill="${color}"/>`;
  });
  document.querySelector(".edge").innerHTML = paths.join("");
}
new ResizeObserver(drawEdges).observe($("branches"));
document.fonts.ready.then(drawEdges);
function jump(n) {
  stop();
  studio();
  at = n;
  trail = [];
  page = 0;
  tree();
}
$("prev").onclick = () => jump(at - 1);
$("next").onclick = () => jump(at + 1);
$("back").onclick = () => {
  if (trail.length) {
    trail.pop();
    page = 0;
    tree();
  } else jump(at - 1);
};
$("live").onclick = () => {
  resetTree();
  tree();
};
function dialog(title, html) {
  stop();
  studio();
  clearInterval(traceTimer);
  $("dialogTitle").textContent = title;
  $("content").innerHTML = html;
  $("modal").showModal();
  $("modal").scrollTop = 0;
}
const closeDialog = () => $("modal").close();
$("close").onclick = closeDialog;
$("modal").onclose = () => {
  clearInterval(traceTimer);
  schedule();
};
$("modal").onclick = (e) => {
  if (e.target === $("modal")) {
    const r = e.target.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)
      closeDialog();
  }
};
function historyDialog() {
  dialog(
    "Move history",
    '<p>Choose any position to study its branches. Your live board stays the same.</p><div class="history">' +
      [undefined, ...s[actor].moves]
        .map(
          (v, i) =>
            `<button data-at="${i}">${mini(replayBoard(s[actor].moves.slice(0, i)))}${i ? "#" + i + " · Tile " + (v + 1) : "Start"}</button>`,
        )
        .join("") +
      "</div>",
  );
  document.querySelectorAll("[data-at]").forEach(
    (b) =>
      (b.onclick = () => {
        jump(+b.dataset.at);
        closeDialog();
      }),
  );
}
function explain() {
  const [name, how, guarantee, time, space] = desc[s.method];
  const b = current(),
    last = b.moves.at(-1),
    mask = s.masks[last] || 0;
  const binary = (state) =>
    indices()
      .map((i) => bit(state, i))
      .join("")
      .match(new RegExp(".{" + s.size + "}", "g"))
      .join("/");
  const stats = Object.entries(s.plan.stats)
    .map(([k, v]) => `<div>${k}<b>${v ?? "—"}</b></div>`)
    .join("");
  dialog(
    name,
    `<p>${how}</p><p><strong>${guarantee}</strong></p>
 <div class="metrics"><div>Time bound<b>${time}</b></div><div>Extra space<b>${space}</b></div></div>
 <small>N is the number of tiles. These bounds exclude playback storage and assume fixed-size masks.</small>
 <h3>${s.duel || s.watch ? "CPU opening plan" : "Current plan"} · ${s.plan.status}</h3><p>${s.plan.moves.length ? "Tile order · " + ids(s.plan.moves) : "No moves returned."}</p>
 <div class="metrics"><div>Solver time<b>${s.plan.ms} ms</b></div><div>Events<b>${s.plan.total}</b></div>${stats}</div>
 <details><summary>Last move · binary states and XOR</summary><div class="bits">Before  ${binary(flip(b.state, mask))}
Mask    ${binary(mask)}
After   ${binary(b.state)}</div></details>
 <button class="purple" id="seeTrace">${icon("film")} Walk through the search</button>`,
  );
  $("seeTrace").onclick = traceDialog;
}
function graph() {
  const st = s.human.state,
    n = s.size,
    m = s.masks[graphCell],
    after = flip(st, m);
  const near = indices().filter((j) => bit(m, j) && j !== graphCell);
  const lines = indices()
    .map((i) =>
      [i + 1, i + n]
        .filter((j) => j < n * n && (j === i + n || j % n))
        .map(
          (j) =>
            `<line x1="${(i % n) + 0.5}" y1="${Math.floor(i / n) + 0.5}" x2="${(j % n) + 0.5}" y2="${Math.floor(j / n) + 0.5}" stroke="${i === graphCell || j === graphCell ? "#ffe88b" : "#748cb9"}" stroke-width=".065"/>`,
        )
        .join(""),
    )
    .join("");
  dialog(
    "Cell graph",
    `<p>Pick a node. Every line joins two neighbours. The selected tile and its neighbours flip together.</p>
 <div class="graph" style="--n:${n}"><svg viewBox="0 0 ${n} ${n}">${lines}</svg>${indices()
   .map(
     (i) =>
       `<button class="${bit(st, i) ? "on " : ""}${bit(m, i) ? "linked" : ""}" data-g="${i}">${i + 1}</button>`,
   )
   .join("")}</div>
 <p>Tile <b>${graphCell + 1}</b> connects to <b>${ids(near)}</b>. Click it twice to restore the original board.</p>
 <div class="compare">${sample(st, "Before")}<b>⊕</b>${sample(m, "Flip mask")}<b>=</b>${sample(after, "After", m, -1, true)}</div>
 <small>XOR (⊕) changes a square exactly where the mask glows.</small>`,
  );
  document.querySelectorAll("[data-g]").forEach(
    (b) =>
      (b.onclick = () => {
        graphCell = +b.dataset.g;
        graph();
      }),
  );
}
function traceDialog() {
  const r = s.plan;
  if (!r.trace.length) {
    dialog("Solver replay", "<p>The board starts at the goal. There are no decisions to replay.</p>");
    return;
  }
  const events = pathOnly ? r.path : r.trace;
  traceAt = Math.min(traceAt, events.length - 1);
  dialog(
    "Solver replay",
    `<div class="row"><strong>${desc[s.method][0]}</strong>${r.path.length ? '<button id="path">' + (pathOnly ? "Full trace" : "Solution path") + "</button>" : ""}</div>
 <div id="event"></div><input id="seek" type="range" aria-label="Trace position" min="0" max="${events.length - 1}" value="${traceAt}">
 <div class="playback"><button id="earlier" aria-label="Previous event">${icon("left")}</button><button id="run" class="purple">Play trace</button><button id="later" aria-label="Next event">${icon("right")}</button><select id="speed" aria-label="Playback speed">${opts(["0.5×", "1×", "2×", "5×"])}</select></div>
 <small>${pathOnly ? "Only the retained solution path." : r.total > r.trace.length ? "First " + r.trace.length + " of " + r.total + " events." : "All " + r.total + " events."} Replaying decisions never changes your move count.</small>`,
  );
  if ($("path"))
    $("path").onclick = () => {
      pathOnly = !pathOnly;
      traceAt = 0;
      traceDialog();
    };
  const base = s.duel || s.watch ? s.initial : s.human.state;
  const traceBox = document.createElement("details");
  traceBox.innerHTML = '<summary>Decision log</summary><div class="log"></div>';
  const log = traceBox.lastElementChild;
  $("content").append(traceBox);
  traceBox.ontoggle = () => {
    if (traceBox.open && !log.children.length) {
      events.forEach((ev, j) => {
        const row = document.createElement("button");
        row.textContent =
          (ev.node
            ? "#" +
              ev.node +
              " · parent " +
              ev.parent +
              " · depth " +
              ev.depth +
              " · clicks " +
              ev.cost +
              " · "
            : "") +
          ev.kind +
          " · " +
          ev.note;
        row.onclick = () => {
          pause();
          traceAt = j;
          frame();
          traceBox.open = false;
          $("modal").scrollTop = 0;
        };
        log.append(row);
      });
    }
  };
  function frame() {
    const e = events[traceAt],
      i = e.depth,
      prev = events[traceAt - 1];
    let chart = "",
      note = e.note,
      more = "";
    if (s.method === 1 || s.method === 2) {
      const cur = e.state,
        mask = s.masks[i];
      chart = `<div class="fork">${sample(cur, "Node " + e.node)}${mask && e.kind === "branch" ? `<div class="forkLinks"></div><div class="compare">${sample(cur, "Skip " + (i + 1))}${sample(flip(cur, mask), "Press " + (i + 1))}</div>` : ""}</div>`;
      more = `${e.decision} · depth ${i} · ${e.cost} clicks${e.bound != null ? " · bound " + e.bound : ""}${e.best != null ? " · best " + e.best : ""}`;
      if (e.kind === "branch") {
        const next = events[traceAt + 1];
        const action = next && next.parent === e.node ? next.decision : "";
        note = action
          ? "Next decision on this " + (pathOnly ? "solution path" : "trace") + " · " + action + "."
          : "Try skipping first, then pressing if needed.";
        if (action)
          chart = chart.replace(
            ">" + action[0].toUpperCase() + action.slice(1) + "<",
            ' class="pickText">' + action[0].toUpperCase() + action.slice(1) + "<",
          );
      }
    } else if (s.method === 0) {
      const from = prev ? prev.state : base,
        idx = r.moves[traceAt],
        top = Math.max(...indices().map((j) => delta(from, j)));
      chart = `<div class="compare"><div class="heat" style="--n:${s.size}">${indices()
        .map(
          (j) =>
            `<b class="${idx === j ? "win" : delta(from, j) > 0 ? "positive" : ""}">${signed(delta(from, j))}</b>`,
        )
        .join("")}</div>${icon("arrow")}${sample(e.state, "Result")}</div>`;
      note =
        idx === undefined
          ? "Every move gains zero lights or loses lights. Greedy stops here."
          : `The grid shows each click’s gain. Tile ${idx + 1} is the first with the largest gain (${signed(top)}).`;
    } else if (s.method === 3) {
      if (e.kind === "match") {
        const pair = e.note.split(". Cost")[0].split(". First match ");
        const effect = (t) =>
          replayBoard(
            (t.match(/\d+/g) || []).map((j) => Number(j) - 1),
            0,
          );
        chart = `<div class="compare">${sample(effect(pair[0]), "Left")}<b>⊕</b>${sample(effect(pair[1]), "Right")}<b>=</b>${sample(flip(base, goal()), "Target")}</div>`;
        more = "Together these effects flip exactly the dark tiles.";
      } else if (e.kind === "miss") {
        chart = `<div class="compare">${sample(flip(base, e.state), "Left effect")}${icon("arrow")}${sample(flip(e.state, goal()), "Needed right")}</div>`;
        note =
          "This left choice needs a right effect that is absent from the sorted table. Try the next left choice.";
      } else
        chart =
          '<div class="compare">' +
          sample(base, "Start") +
          icon("arrow") +
          sample(flip(base, goal()), "Target effect") +
          "</div>";
    } else {
      const layers = r.trace.map((v) => Number(v.note.split(" ")[2])),
        peak = Math.max(...layers, 1);
      chart = `<div class="bars">${layers.map((count, j) => `<span style="height:${Math.max(3, (100 * count) / peak)}%" class="${j === traceAt ? "now" : j > traceAt ? "future" : ""}" title="Layer ${j + 1} · ${count}"></span>`).join("")}</div>`;
      more =
        "Bar height shows the number of distinct effects kept at each layer. Infinite means the target has not been reached yet.";
    }
    $("event").innerHTML =
      `<div class="row"><em class="tag ${["reject", "prune", "stall"].includes(e.kind) ? "cut" : ""}">${e.kind}</em><b>${traceAt + 1} / ${events.length}</b></div>${chart}<p>${note}</p><small>${more}</small>`;
    $("seek").value = traceAt;
    $("earlier").disabled = traceAt === 0;
    $("later").disabled = traceAt >= events.length - 1;
  }
  let running = false;
  function pause() {
    clearInterval(traceTimer);
    running = false;
    $("run").textContent = "Play trace";
  }
  function run() {
    if (traceAt === events.length - 1) traceAt = 0;
    frame();
    running = true;
    $("run").textContent = "Pause";
    traceTimer = setInterval(() => {
      if (traceAt < events.length - 1) traceAt++;
      frame();
      if (traceAt === events.length - 1) pause();
    }, 1100 / speed);
  }
  $("run").onclick = () => (running ? pause() : run());
  $("speed").value = speed + "×";
  $("speed").onchange = (e) => {
    speed = parseFloat(e.target.value);
    $("pace").value = speed + "×";
    if (running) {
      pause();
      run();
    }
  };
  $("earlier").onclick = () => {
    pause();
    traceAt--;
    frame();
  };
  $("later").onclick = () => {
    pause();
    traceAt++;
    frame();
  };
  $("seek").oninput = (e) => {
    pause();
    traceAt = +e.target.value;
    frame();
  };
  frame();
}
function editor() {
  const rows = indices()
    .map((i) => bit(s.human.state, i))
    .join("")
    .match(new RegExp(".{" + s.size + "}", "g"))
    .join("/");
  dialog(
    "Puzzle workshop",
    `<h3>Replay a seed</h3><p>A size and a seed recreate the same generated puzzle. New puzzle adds one to the seed. Type offers fresh random seeds.</p>
 <div class="row"><select id="customSize" aria-label="Size">${$("size").innerHTML}</select><input id="seed" type="number" min="0" max="999999999" aria-label="Seed" value="${s.seed}"><button class="purple" id="load">Load seed</button></div>
 <h3>Edit the board</h3><p>Use 1 for lit and 0 for dark. Separate rows with a slash. Custom puzzles can be impossible.</p>
 <input aria-label="Board rows" id="rows" maxlength="42" value="${rows}"><button class="purple" id="apply">Play this board</button><p id="error" role="alert"></p>`,
  );
  $("customSize").value = s.size;
  $("load").onclick = () => {
    if (!/^\d{1,9}$/.test($("seed").value))
      return ($("error").textContent = "Enter a seed of up to nine digits.");
    const seed = +$("seed").value,
      size = +$("customSize").value;
    closeDialog();
    start("Generated", size, seed);
  };
  $("apply").onclick = () => {
    const a = $("rows").value.trim().split("/");
    if (a.length < 3 || a.length > 6 || !a.every((v) => v.length === a.length && /^[01]+$/.test(v)))
      return ($("error").textContent = "Enter a square from 3 × 3 to 6 × 6.");
    closeDialog();
    start("Custom", a.length, s.seed, a.join("/"));
  };
}
function celebrate() {
  const duel = s.duel,
    win = !duel || s.outcome.startsWith("You win");
  if (win && !matchMedia("(prefers-reduced-motion: reduce)").matches)
    for (let i = 0; i < 60; i++) {
      const c = document.createElement("div");
      c.className = "confetti";
      c.style.left = Math.random() * 100 + "vw";
      c.style.background = ["#83eeff", "#6bf1c7", "#9b72ee", "#fff6dc"][i % 4];
      document.body.append(c);
      c.animate(
        [
          { transform: "translateY(-8vh)" },
          { transform: "translateY(106vh) rotate(" + Math.random() * 1500 + "deg)" },
        ],
        { duration: 1100 + Math.random() * 1200, delay: Math.random() * 450 },
      ).onfinish = () => c.remove();
    }
  const mark = tick;
  setTimeout(() => {
    if (mark === tick && !$("modal").open) {
      dialog(
        duel ? s.outcome : s.watch ? "CPU solved it!" : "Reef restored!",
        `<div class="victory"><img src="spark.svg" alt=""><h3>${s.human.moves.length} ${s.human.moves.length === 1 ? "move" : "moves"}${duel ? " · CPU " + s.cpu.moves.length : " · " + s.size ** 2 + " lights"}</h3></div>
  <div class="actions"><button id="review">Review moves</button><button id="again" class="red">New puzzle</button></div>`,
      );
      $("review").onclick = () => {
        actor = "human";
        resetTree();
        tree();
        historyDialog();
      };
      $("again").onclick = () => {
        closeDialog();
        random(s.size);
      };
    }
  }, 850);
}
$("solo").onclick = () => {
  if (s.watch || s.duel) send("mode", { duel: false });
};
$("watch").onclick = () => {
  if (!s.watch) send("mode", { watch: true });
};
$("pace").onchange = () => {
  speed = parseFloat($("pace").value);
  schedule();
};
$("versus").onclick = () => {
  if (!s.duel) send("mode", { duel: true });
};
$("method").onchange = (e) => send("method", { id: e.target.selectedIndex });
$("size").onchange = (e) => start("Generated", +e.target.value, s.seed);
$("type").onchange = (e) => {
  const name = e.target.value;
  if (name === "Custom") {
    $("type").value = s.name;
    editor();
  } else if (name.startsWith("Random")) random(+name.split(" ")[1]);
  else start(name);
};
$("custom").onclick = editor;
$("fresh").onclick = () => start("Generated", s.size, (s.seed + 1) % 1000000000);
for (const op of ["undo", "redo", "reset", "step"]) $(op).onclick = () => send(op);
$("hint").onclick = () => {
  stop();
  studio();
  hint = route()[0];
  mark(hint);
  beep(670);
  toast("Try tile " + (hint + 1) + ". The outlined tiles flip together.");
};
$("play").onclick = () => {
  if (s.duel) autoCPU = !autoCPU;
  else playing = !playing;
  schedule();
  studio();
};
$("about").onclick = $("details").onclick = explain;
$("trace").onclick = traceDialog;
$("graph").onclick = () => {
  graphCell = route()[0] ?? Math.floor(s.size ** 2 / 2);
  graph();
};
$("treeHelp").onclick = () => {
  dialog(
    "Reading the tree",
    `<p>The top board is the current position. Each branch shows what one legal click would do. The signed number is the change in lights.</p><p>The mint branch marks the solver’s next move, or the move you already played when reviewing history. Other choices are sorted by immediate gain. Page through them to see every tile.</p><p>Pick a branch to preview its children. Use Back to undo a preview and Live board to return. The arrows above the tree revisit earlier moves.</p><p>The solver’s own decisions are in <b>Replay</b>. Those can include skipping a tile or pruning a whole branch.</p><button class="purple" id="history">Review move history</button>`,
  );
  $("history").onclick = historyDialog;
};
$("help").onclick = () =>
  dialog(
    "How to play",
    `<p>Light every tile. Glowing aqua faces are lit. Indigo faces are asleep. A click flips that tile and its neighbours above, below, left and right.</p><div class="compare">${sample(s.human.state, "Now", s.masks[0], 0)}${icon("arrow")}${sample(flip(s.human.state, s.masks[0]), "Tap tile 1", s.masks[0], -1, true)}</div><h3>Solo play</h3><p>Hover or use arrow keys to preview. Press Space or Enter to flip. Step plays one solver move. Auto play follows the solver. Undo, redo and hints are free to explore.</p><h3>VS CPU</h3><p>Play the same puzzle on separate boards. You go first. Toggle automatic replies or use CPU step. Finish in fewer moves to win. A stalled CPU loses if you finish. Changing solver during a race resets both boards.</p><h3>Watch CPU</h3><p>The computer starts from the original board and plays the whole plan. Entering from Greedy selects Dynamic Programming to guarantee a solution on generated boards. Choose another solver to restart. Greedy can stall. Pause, step or rewind to explain any move.</p><h3>What If?</h3><p>Predict a shortest first press on a copy of your board. Compare your route with Greedy and Dynamic Programming. Continue commits one press to the copy. Time travel revisits earlier choices. Close to return to the live game.</p><h3>Try a classroom puzzle</h3><p>Choose Greedy trap and Greedy. Press Step. The solver stalls. Reset, then press 2 and 4. Compare this with Branch and Bound in Replay.</p><p>Use Type for random sizes and Seed & editor to recreate boards. Fewer lit tiles on one move can set up a much better next move.</p>`,
  );
$("sound").innerHTML = icon("volume");
$("sound").onclick = () => {
  sound = !sound;
  $("sound").innerHTML = icon(sound ? "volume" : "mute");
  $("sound").setAttribute("aria-pressed", sound);
  beep();
};
$("full").onclick = async () => {
  try {
    if (document.fullscreenElement) await document.exitFullscreen();
    else await document.documentElement.requestFullscreen();
  } catch {
    toast("Use F11 to switch full screen.");
  }
};
document.addEventListener("keydown", (e) => {
  if (!$("modal").open && e.ctrlKey && ["z", "y"].includes(e.key.toLowerCase())) {
    e.preventDefault();
    $(e.key.toLowerCase() === "z" ? "undo" : "redo").click();
  }
});
send("state");

// Compare two routes on a separate fixture. Opening this view never edits the match.
async function lesson(name = "Greedy trap") {
  stop();
  const data = await api({ op: "compare", name });
  const trap = name === "Greedy trap",
    n = data.size;
  const strip = (method, title) => {
    const r = data.runs[method],
      boards = r.boards;
    const stops = boards.length <= 3 ? boards.map((_, i) => i) : [0, 1, boards.length - 1];
    return `<section class="cpuLine"><div class="row"><strong>${title}</strong><b>${r.status === "stuck" ? "Stuck after " : ""}${r.moves.length} ${r.moves.length === 1 ? "click" : "clicks"}</b></div>
  <div class="stages">${stops.map((j, idx) => `${idx ? icon("arrow") : ""}<div class="sample">${mini(boards[j], 0, -1, false, n)}<span>${!j ? "Start" : j > 2 ? "Move " + j : "Tile " + (r.moves[j - 1] + 1)}</span></div>`).join("")}</div></section>`;
  };
  dialog(
    "Class demo",
    `<div class="actions"><button id="trap" class="${trap ? "purple" : ""}">Greedy trap</button><button id="many" class="${!trap ? "purple" : ""}">Many solutions</button></div>
 <p>${trap ? "Does lighting the most tiles now guarantee a solution?" : "Is the first solution always the shortest?"}</p>
 ${strip(trap ? 0 : 1, trap ? "Greedy" : "Backtracking")}${strip(2, "Branch and Bound")}
 <p>${trap ? "Greedy lights one more tile, then stalls. Tile 2 keeps the count at five but lines up all four dark tiles for tile 4." : "Backtracking stops after finding a route of eight clicks. Branch and Bound keeps looking and proves that two are enough."}</p>
 <h3>Choose a solver to try</h3>
 ${data.runs.map((r, j) => `<div class="compareRun"><b>${desc[j][0]}</b><strong>${r.status === "stuck" ? "Stuck" : r.moves.length + " clicks"}</strong><button data-algo="${j}">Load</button></div>`).join("")}
 <small>Load replaces the puzzle and opens Solo play. Use Step to demonstrate each move or Replay to explain the search.</small>`,
  );
  $("trap").onclick = () => lesson("Greedy trap");
  $("many").onclick = () => lesson("Many solutions");
  document.querySelectorAll("[data-algo]").forEach(
    (b) =>
      (b.onclick = () => {
        closeDialog();
        send("lesson", { name, id: +b.dataset.algo });
      }),
  );
}
$("lesson").onclick = () => lesson();
for (let j = 0; j < 64; j++) {
  const dot = document.createElement("i"),
    d = j % 3 === 2 ? 2 + (j % 3) : 5 + ((j * 19) % 14);
  dot.style.cssText = `width:${d}px;height:${d}px;left:${(j * 31.42) % 100}%;top:${(j * 43.71) % 104}%;opacity:${0.22 + (j % 6) / 10};animation-duration:${6 + (j % 12)}s;animation-delay:-${j % 9}s`;
  $("sea").append(dot);
}
