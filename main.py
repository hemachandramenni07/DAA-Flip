"""Flip Lab. Tk owns all widgets. Worker threads only produce results."""
import queue
import threading
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from model import Grid, DEMOS, parse, cells, labels
from match import Match
from records import solve
from strategies import MENU
from visuals import (BG, PANEL, EDGE, MINT, WELL, GOLD, CORAL, INK, MUTED,
                     MONO, FONT, theme, Tiles, graph, show_tree)


def label(parent, text="", color=INK, size=11, bold=False, **kwargs):
    """Create a label that inherits the surrounding surface."""
    return tk.Label(parent, text=text, bg=parent["bg"], fg=color, anchor="w",
                    justify="left", font=(FONT, size, "bold" if bold else "normal"), **kwargs)


def button(parent, caption, command, primary=False):
    """Create a compact action with an optional mint accent."""
    b = ttk.Button(parent, text=caption, command=command, width=0,
                   style="Go.TButton" if primary else "TButton")
    b.pack(side="left", padx=3)
    return b


def choice(parent, items, width, callback=None):
    """Build a read-only selector and react to explicit selections."""
    box = ttk.Combobox(parent, values=list(items), state="readonly", width=width, font=(FONT, 10))
    box.current(0)
    box.pack(side="left", padx=4)
    if callback:
        box.bind("<<ComboboxSelected>>", lambda e: callback())
    return box


def text_area(parent, wrap="word"):
    """Create a selectable report with scrollbars for long traces."""
    box = tk.Text(parent, width=1, height=1, padx=11, pady=10, bg=WELL, fg=INK,
                  relief="flat", font=(MONO, 11), wrap=wrap, spacing3=4,
                  selectbackground=EDGE, state="disabled")
    bar = ttk.Scrollbar(parent, command=box.yview)
    box.configure(yscrollcommand=bar.set)
    bar.pack(side="right", fill="y")
    if wrap == "none":
        horizontal = ttk.Scrollbar(parent, orient="horizontal", command=box.xview)
        box.configure(xscrollcommand=horizontal.set)
        horizontal.pack(side="bottom", fill="x")
    box.pack(fill="both", expand=True)
    for tag, color in (("mint", MINT), ("cut", CORAL), ("gold", GOLD)):
        box.tag_configure(tag, foreground=color)
    return box


class Lab:
    def __init__(self, root):
        """Open on the classroom counterexample in Explore mode."""
        self.root = root
        theme(root)
        root.title("Flip Lab   /   Design and Analysis of Algorithms")
        root.geometry(f"{min(1240, root.winfo_screenwidth()-45)}x{min(785, root.winfo_screenheight()-130)}+20+12")
        root.minsize(1000, 645)
        self.job = self.timer = self.result = None
        self.auto = None
        self.mail = queue.SimpleQueue()
        self.build_header()
        body = tk.Frame(root, bg=BG)
        body.pack(fill="both", expand=True, padx=18, pady=(0, 16))
        body.columnconfigure(0, weight=11, uniform="side")
        body.columnconfigure(1, weight=10, uniform="side")
        body.rowconfigure(0, weight=1)
        left, right = [tk.Frame(body, bg=PANEL, padx=15, pady=12) for _ in range(2)]
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
        right.grid(row=0, column=1, sticky="nsew", padx=(7, 0))
        self.build_boards(left)
        self.build_report(right)
        self.load_demo()
        self.poll_id = root.after(20, self.poll)
        root.protocol("WM_DELETE_WINDOW", self.close)

    def build_header(self):
        """Set up mode, milestone, seed, fixtures and manual input."""
        bar = tk.Frame(self.root, bg=BG)
        bar.pack(fill="x", padx=20, pady=(10, 9))
        logo = tk.Canvas(bar, width=38, height=34, bg=BG, highlightthickness=0)
        logo.pack(side="left", padx=(0, 7))
        for i in range(9):
            x, y = 2 + 11*(i%3), 2 + 11*(i//3)
            color = GOLD if i == 4 else MINT if i%2 else EDGE
            logo.create_rectangle(x, y, x+8, y+8, fill=color, outline="")
        label(bar, "FLIP", MINT, 20, True).pack(side="left")
        label(bar, " LAB", INK, 20, True).pack(side="left")
        label(bar, "   /   CROSS PUZZLE", MUTED, 10, True).pack(side="left")
        options = tk.Frame(bar, bg=BG)
        options.pack(side="right")
        label(options, "MODE ", MUTED, 9, True).pack(side="left")
        self.mode = choice(options, ["Explore", "Human vs CPU"], 15, self.reset)
        label(options, "   SOLVER ", MUTED, 9, True).pack(side="left")
        self.method = choice(options, MENU, 25, self.change_method)
        bar = tk.Frame(self.root, bg=BG)
        bar.pack(fill="x", padx=16, pady=(0, 13))
        self.demo = choice(bar, [*DEMOS, "Generated", "Custom"], 16, self.load_demo)
        button(bar, "Edit board", self.edit)
        button(bar, "Reset", self.reset)
        label(bar, "     SIZE", MUTED, 9, True).pack(side="left")
        self.size = choice(bar, ["3 x 3", "4 x 4", "5 x 5", "6 x 6"], 6, self.generate)
        label(bar, "  SEED ", MUTED, 9, True).pack(side="left")
        self.seed = ttk.Entry(bar, width=9)
        self.seed.insert(0, "42")
        self.seed.pack(side="left", padx=3)
        self.seed.bind("<Return>", lambda e: self.generate())
        button(bar, "Load seed", self.generate)
        button(bar, "New puzzle", lambda: self.generate(True), True)
        button(bar, "How to play", self.help)

    def build_boards(self, parent):
        """Place game actions and rules directly beneath the boards."""
        self.turn = label(parent, color=MINT, size=12, bold=True)
        self.turn.pack(fill="x")
        self.holder = tk.Frame(parent, bg=PANEL)
        self.holder.pack(fill="both", expand=True, pady=(6, 0))
        self.frames, self.tiles, self.titles = [], [], []
        for index in range(2):
            frame = tk.Frame(self.holder, bg=PANEL)
            title = label(frame, color=INK, size=10, bold=True)
            title.configure(anchor="center")
            title.pack(fill="x")
            tile = Tiles(frame, self.play if index == 0 else self.inspect_cpu, self.preview)
            tile.pack(fill="both", expand=True)
            self.frames.append(frame)
            self.tiles.append(tile)
            self.titles.append(title)
        self.frames[0].pack(side="left", fill="both", expand=True)
        self.focus = label(parent, color=GOLD, size=10, bold=True)
        self.focus.pack(anchor="center", pady=4)
        label(parent, "Light every cell. A click flips its cell plus its neighbours\nabove, below, left and right. Diagonals stay unchanged.",
              MUTED, 10).pack(anchor="center", pady=(0, 8))
        bar = tk.Frame(parent, bg=PANEL)
        bar.pack()
        self.undo = button(bar, "Undo", lambda: self.history(False))
        self.redo = button(bar, "Redo", lambda: self.history(True))
        self.hint = button(bar, "Hint", self.suggest)
        self.step = button(bar, "Move", self.next_move, True)
        self.play_btn = button(bar, "Play", lambda: self.toggle("moves"))

    def build_report(self, parent):
        """Keep the actual transition separate from search-only previews."""
        self.head = label(parent, color=GOLD, size=13, bold=True)
        self.head.pack(fill="x")
        self.detail = label(parent, color=INK, size=10, height=2, wraplength=410)
        self.detail.pack(fill="x", pady=(2, 5))
        self.xor = tk.Label(parent, font=(MONO, 11), bg=WELL, fg=MINT,
                            justify="left", anchor="w", padx=12, pady=7)
        self.xor.pack(fill="x", pady=(0, 8))
        self.tabs = ttk.Notebook(parent)
        self.tabs.pack(fill="both", expand=True)
        panels = [tk.Frame(self.tabs, bg=WELL) for _ in range(3)]
        for frame, name in zip(panels, ["Analysis", "Search tree", "Graphs"]):
            self.tabs.add(frame, text=name)
        self.info = text_area(panels[0])
        self.tree = text_area(panels[1], "none")
        self.network = tk.Canvas(panels[2], bg=WELL, highlightthickness=0, width=1, height=1)
        self.network.pack(fill="both", expand=True)
        self.network.bind("<Configure>", lambda e: self.draw_graph())
        self.event = label(parent, color=MUTED, size=10, height=3, wraplength=407)
        self.event.pack(fill="x", pady=4)
        self.event.bind("<Configure>", lambda e: self.event.configure(wraplength=e.width-6))
        bar = tk.Frame(parent, bg=PANEL)
        bar.pack(fill="x")
        self.one = button(bar, "Event +1", self.advance)
        self.trace_btn = button(bar, "Play trace", lambda: self.toggle("events"))
        self.speed = choice(bar, ["0.5x", "1x", "2x", "5x"], 5)
        self.speed.current(1)
        self.stop = button(bar, "Cancel", self.cancel)

    @property
    def duel(self):
        """Read the current game mode."""
        return self.mode.current() == 1

    def help(self):
        """Explain keyboard control, scoring and preview behaviour."""
        messagebox.showinfo("Flip Lab", "Use arrows plus Space or Enter, or click a tile.\n\n"
            "Explore allows free edits. Hints and trace events cost zero. Undo removes one click, redo restores it. "
            "A fresh plan follows each change. Play repeats moves. Play trace previews events only. Pause, then press the same button to resume.\n\n"
            "Human vs CPU starts with your move. Press CPU step after each turn or enable Play. Finish both boards. Fewer clicks wins and equal counts tie. "
            "If Greedy stalls you can finish alone. Undo, redo and hints are disabled. Solver analysis is visible for teaching.\n\n"
            "Reset, a new board or a mode change clears both scores. Switching solvers restarts a match. "
            "New puzzle increments the seed. Editor rows start at top left. Light = 1, dark = 0.")

    def load_demo(self):
        """Select a fixture, start generation or open the editor."""
        name = self.demo.get()
        if name == "Custom":
            self.edit()
        elif name == "Generated":
            self.generate()
        else:
            self.load(name, *parse(DEMOS[name]))

    def edit(self):
        """Accept any valid board, even an unreachable one."""
        self.pause()
        self.demo.set(self.name)
        text = simpledialog.askstring("Board editor", "Top row first. Light = 1, dark = 0. Separate rows with /",
                                      initialvalue=self.g.show(self.match.human.state))
        if text is not None:
            try:
                self.load("Custom", *parse(text))
            except ValueError as error:
                messagebox.showerror("Invalid board", str(error))

    def generate(self, new=False):
        """Reproduce a seed or advance it for a fresh puzzle."""
        try:
            seed = int(self.seed.get()) + int(new)
        except ValueError:
            self.demo.set(self.name)
            self.size.current(self.g.side-3)
            messagebox.showerror("Seed", "Enter an integer seed.")
            return
        self.seed.delete(0, "end")
        self.seed.insert(0, str(seed))
        grid = Grid(3+self.size.current())
        self.load("Generated", grid, grid.generate(seed))

    def load(self, name, grid, state):
        """Keep only geometry and the initial state for Reset."""
        self.name, self.g, self.start = name, grid, state
        self.demo.set(name)
        self.size.current(grid.side-3)
        self.reset()

    def reset(self):
        """Restore identical independent boards and reset scoring."""
        self.pause()
        self.match = Match(self.g, self.start)
        self.frames[1].pack_forget()
        if self.duel:
            self.frames[1].pack(side="left", fill="both", expand=True, padx=(10, 0))
        for tile, board in zip(self.tiles, (self.match.human, self.match.cpu)):
            tile.board, tile.cursor, tile.hover = board, 0, None
        self.tree.grid_model = self.g
        self.step.configure(text="CPU step" if self.duel else "Move +1")
        self.transition(self.match.human, self.start, None, "Ready. Both counters start at zero.")
        self.compute()

    def change_method(self):
        """Replan Explore in place or start a fair new match."""
        self.pause()
        if self.duel:
            self.reset()
        else:
            self.compute()

    def compute(self):
        """Discard stale workers by identity and solve an immutable snapshot."""
        if self.job:
            self.job.set()
        self.job = threading.Event()
        self.result, self.pos = None, 0
        self.refresh()
        state = self.match.cpu.state if self.duel else self.match.human.state
        worker = threading.Thread(target=self.run, daemon=True,
            args=(self.mail, self.job, MENU[self.method.get()], self.g, state))
        worker.start()

    @staticmethod
    def run(mail, flag, method, grid, state):
        """Send results or exceptions to the UI through a queue."""
        try:
            result = solve(method, grid, state, flag)
        except Exception as error:
            result = error
        mail.put((flag, result))

    def poll(self):
        """Consume a bounded batch of worker messages on the Tk thread."""
        for _ in range(8):
            try:
                flag, result = self.mail.get_nowait()
            except queue.Empty:
                break
            if flag is self.job:
                self.job = None
                if isinstance(result, Exception):
                    self.pause()
                    messagebox.showerror("Solver error", str(result))
                    self.reset()
                    break
                self.result = result
                if self.duel:
                    self.match.plan = result
                self.refresh()
        self.poll_id = self.root.after(20, self.poll)

    def cancel(self):
        """Stop computation and playback. Reset starts a fresh run."""
        self.pause()
        if self.job:
            self.job.set()
            self.job = None
            self.head.configure(text="Cancelled")
            self.turn.configure(text="Cancelled. Reset or change solver.")
            self.event.configure(text="No pending moves.")
            self.controls()

    def close(self):
        """Close without leaving pending Tk timers."""
        self.pause()
        if self.job:
            self.job.set()
        self.root.after_cancel(self.poll_id)
        self.root.destroy()

    def inspect_cpu(self, i):
        """Let the CPU board accept previews only."""
        self.preview(i)
        self.detail.configure(text="CPU board is read-only. Use CPU step on its turn.")

    def draw_graph(self):
        """Use the player's live board and the last focused cell."""
        graph(self.network, self.g, self.match.human.state, self.selected)

    def preview(self, i):
        """Name every square that would change."""
        self.selected = self.last if i is None else i
        near = labels(cells(self.g.masks[self.selected]))
        self.focus.configure(text=f"Cell {self.selected+1}    /    affects   {near}")
        self.draw_graph()

    def transition(self, board, before, i, note):
        """Render the real XOR and counts, even for history operations."""
        after = board.state
        self.last = i if i is not None else (self.g.side//2)*(self.g.side+1)
        self.preview(None)
        self.detail.configure(text=note)
        self.xor.configure(font=(MONO, -11 if self.g.side >= 5 else -15), text=(
            f"Before   {self.g.show(before)}   L{before.bit_count()} D{self.g.n-before.bit_count()}\n"
            f"XOR      {self.g.show(before ^ after)}   {('cell '+str(i+1)) if i is not None else 'reset'}\n"
            f"After    {self.g.show(after)}   L{after.bit_count()} D{self.g.n-after.bit_count()}"))
        for n, b in enumerate((self.match.human, self.match.cpu)):
            lit = b.state.bit_count()
            self.titles[n].configure(text=f"{['You','CPU'][n]}    {len(b.moves)} moves   /   {lit} light   {self.g.n-lit} dark")
            self.tiles[n].draw()

    def apply(self, board, i, actor):
        """Apply a real move, updating the plan only in Explore."""
        before = board.state
        board.play(i)
        near = labels(cells(self.g.masks[i]))
        self.transition(board, before, i, f"{actor} pressed {i+1}. Flipped cells {near}.")
        if self.duel:
            self.refresh()
        else:
            if self.auto == "events":
                self.pause()
            self.compute()

    def play(self, i):
        """Allow edits at any time in Explore and enforce turns in a match."""
        if self.duel and not self.match.human_turn():
            return
        if not self.duel:
            self.pause()
        self.apply(self.match.human, i, "You")

    def history(self, redo):
        """Undo or redo an Explore move and invalidate prior work."""
        self.pause()
        board = self.match.human
        before = board.state
        i = board.history(redo)
        if i is not None:
            self.transition(board, before, i, f"{'Redid' if redo else 'Undid'} cell {i+1}. Search restarted.")
            self.compute()

    def suggest(self):
        """Preview the next planned click without taking it."""
        i = self.result.moves[0]
        self.tiles[0].select(i)
        self.detail.configure(text=f"Hint. Try cell {i+1}. Your score has not changed.")

    def movable(self):
        """Check whether a scored solver click is available."""
        return bool(self.result and (self.match.cpu_turn() if self.duel else self.result.moves))

    def next_move(self):
        """Consume a CPU plan in order or use one fresh Explore move."""
        if self.movable():
            if self.duel:
                cpu = self.match.cpu
                self.apply(cpu, self.result.moves[len(cpu.moves)], "CPU")
            else:
                self.apply(self.match.human, self.result.moves[0], "Solver")

    def advance(self):
        """Move only the playback cursor."""
        if self.result and self.pos < len(self.result.trace):
            self.pos += 1
            self.refresh()

    def pause(self):
        """Stop a timer without losing the trace position."""
        if self.timer:
            self.root.after_cancel(self.timer)
        self.timer = self.auto = None
        self.play_btn.configure(text="Play")
        self.trace_btn.configure(text="Play trace")
        if hasattr(self, "match"):
            self.controls()

    def toggle(self, mode):
        """Switch between automatic search playback and automatic clicks."""
        was = self.auto
        self.pause()
        if was != mode:
            self.auto = mode
            self.controls()
            if mode == "events" and self.pos == len(self.result.trace):
                self.pos = 0
            (self.play_btn if mode == "moves" else self.trace_btn).configure(text="Pause")
            self.tick()

    def tick(self):
        """Perform at most one automatic action per timer callback."""
        self.timer = None
        if self.auto == "events":
            if self.pos >= len(self.result.trace):
                self.pause()
                return
            self.advance()
        elif self.movable():
            self.next_move()
        elif not self.job and not (self.duel and self.match.human_turn()
                                   and len(self.match.cpu.moves) < len(self.result.moves)):
            self.pause()
            return
        self.timer = self.root.after([1600, 800, 400, 160][self.speed.current()], self.tick)

    def controls(self):
        """Enable only actions that make sense in the current mode."""
        board, r = self.match.human, self.result
        enabled = [(self.undo, not self.duel and board.moves),
                   (self.redo, not self.duel and board.future),
                   (self.hint, not self.duel and r and r.moves),
                   (self.step, self.movable()), (self.stop, self.job or self.auto),
                   (self.one, r and self.pos < len(r.trace)),
                   (self.trace_btn, r and r.trace),
                   (self.play_btn, self.auto or self.movable() or
                    (self.duel and r and len(self.match.cpu.moves) < len(r.moves)))]
        for control, active in enabled:
            control.configure(state="normal" if active else "disabled")

    def refresh(self):
        """Refresh the live explanation without mutating either board."""
        self.controls()
        r = self.result
        self.info.configure(state="normal")
        self.info.delete("1.0", "end")
        if not r:
            self.head.configure(text="Computing...")
            self.turn.configure(text="Preparing the CPU" if self.duel else "Explore freely")
            self.event.configure(text="Search previews cost zero moves.")
            self.tree.configure(state="normal")
            self.tree.delete("1.0", "end")
            self.tree.configure(state="disabled")
            self.info.configure(state="disabled")
            return
        self.head.configure(text=f"{'CPU plan' if self.duel else 'Solver'}   /   {r.status}   /   {r.ms:.3f} ms")
        message = "All light. Puzzle solved!" if self.match.human.state == self.g.goal else "Explore freely"
        self.turn.configure(text=self.match.outcome() if self.duel else message)
        prefix = "Improving prefix" if r.status == "stuck" else "Plan"
        self.info.insert("end", f"{prefix} ({len(r.moves)})   {labels(r.moves)}\n", "gold")
        if r.trace and not r.trace[0].node:
            self.info.insert("end", r.trace[0].note+"\n\n")
        if self.pos:
            e = r.trace[self.pos-1]
            self.info.insert("end", f"Preview   {self.g.show(e.state)}\n{e.note}\n\n", "mint")
        for key, value in r.stats.items():
            self.info.insert("end", f"{key:<19}  {value if value is not None else 'none yet'}\n")
        self.info.insert("end", "Other metrics        not applicable\n", "mint")
        self.info.configure(state="disabled")
        e = r.trace[self.pos-1] if self.pos else None
        show_tree(self.tree, r, e.node if e else 0)
        limit = " (truncated)" if r.total > len(r.trace) else ""
        note = f"Preview {self.pos}/{len(r.trace)}{limit}   /   "
        if e:
            short = e.note.split("  ")[0] if e.kind in ("gain", "stall") else e.note
            note += f"{e.kind}   {self.g.show(e.state)}\n{short}"
        else:
            note += f"{r.total} events recorded.\nStep through the search without changing the board."
        self.event.configure(text=note, font=(FONT, 9 if self.g.side >= 5 else 10))


if __name__ == "__main__":
    window = tk.Tk()
    Lab(window)
    window.mainloop()
