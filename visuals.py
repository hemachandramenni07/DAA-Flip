"""Canvas drawing and compact, scrollable teaching views."""
import tkinter as tk
from tkinter import ttk
from model import labels, cells

BG = "#0c1120"
PANEL = "#151f33"
WELL = "#10192b"
EDGE = "#2c3a54"
MINT = "#63e5c2"
GOLD = "#ffd789"
INK = "#edf3ff"
MUTED = "#a9bad4"
CORAL = "#ff9e99"
FONT = "Segoe UI"
MONO = "Consolas"


def theme(root):
    """Give ttk controls dark surfaces, visible focus and consistent spacing."""
    s = ttk.Style(root)
    s.theme_use("clam")
    root.configure(bg=BG)
    root.option_add("*TCombobox*Listbox.background", WELL)
    root.option_add("*TCombobox*Listbox.foreground", INK)
    root.option_add("*TCombobox*Listbox.selectBackground", EDGE)
    root.option_add("*TCombobox*Listbox.font", (FONT, 11))
    s.configure(".", font=(FONT, 10), background=PANEL, foreground=INK,
                bordercolor=EDGE, lightcolor=EDGE, darkcolor=EDGE, arrowcolor=MINT,
                fieldbackground=WELL, insertcolor=INK, focuscolor=MINT)
    s.configure("TButton", padding=(9, 7), background=EDGE, borderwidth=0)
    s.map("TButton", background=[("active", "#405472")],
          foreground=[("disabled", "#8999b4")])
    s.configure("Go.TButton", background=MINT, foreground=BG, font=(FONT, 10, "bold"))
    s.map("Go.TButton", background=[("disabled", EDGE), ("active", "#96f8db")],
          foreground=[("disabled", MUTED), ("!disabled", BG)])
    for key in ("TCombobox", "TEntry"):
        s.configure(key, padding=6, selectbackground=EDGE, selectforeground=INK)
        s.map(key, fieldbackground=[("readonly", WELL)], foreground=[("readonly", INK)])
    s.configure("TScrollbar", background=EDGE, troughcolor=WELL, gripcount=0)
    s.map("TScrollbar", background=[("active", "#526889")])
    s.configure("TNotebook", borderwidth=0, tabmargins=0, background=PANEL)
    s.configure("TNotebook.Tab", background=PANEL, foreground=MUTED, padding=(12, 7))
    s.map("TNotebook.Tab", background=[("selected", EDGE)], foreground=[("selected", MINT)])


def rounded(canvas, x, y, w, radius, fill, outline, thickness):
    """Draw a softened square with an optional preview outline."""
    a, b, r = x+w, y+w, radius
    canvas.create_polygon(x+r, y, a-r, y, a, y, a, y+r, a, b-r, a, b,
                          a-r, b, x+r, b, x, b, x, b-r, x, y+r, x, y,
                          smooth=True, splinesteps=18, fill=fill,
                          outline=outline, width=thickness)


class Tiles(tk.Canvas):
    def __init__(self, parent, play, preview):
        """Bind mouse and keyboard navigation to the same callbacks."""
        super().__init__(parent, bg=PANEL, highlightthickness=0, width=1, height=1,
                         takefocus=True)
        self.play, self.preview = play, preview
        self.board = None
        self.cursor = 0
        self.hover = None
        self.bind("<Configure>", self.draw)
        self.bind("<Motion>", self.motion)
        self.bind("<Leave>", lambda e: self.select(None))
        self.bind("<FocusIn>", lambda e: self.select(self.cursor))
        self.bind("<FocusOut>", lambda e: self.select(None))
        self.bind("<Button-1>", self.click)
        self.bind("<Key>", self.key)

    def index(self, event):
        """Convert a local pixel into a valid board position."""
        x, y = event.x-self.x0, event.y-self.y0
        side = self.board.grid.side
        if 0 <= x < self.step*side and 0 <= y < self.step*side:
            return (y//self.step)*side + x//self.step

    def motion(self, event):
        """Update only when the pointer changes cells."""
        self.select(self.index(event))

    def select(self, i):
        """Highlight the move's whole neighbourhood."""
        if i != self.hover:
            self.hover = i
            if i is not None:
                self.cursor = i
            self.draw()
            self.preview(i)

    def click(self, event):
        """Forward a legal click and give the board keyboard focus."""
        i = self.index(event)
        if i is not None:
            self.cursor = i
            self.focus_set()
            self.play(i)

    def key(self, event):
        """Clamp arrow keys to the board and press with Space or Enter."""
        side = self.board.grid.side
        y, x = divmod(self.cursor, side)
        if event.keysym in ("space", "Return"):
            self.play(self.cursor)
        steps = {"Left": (0,-1), "Right": (0,1), "Up": (-1,0), "Down": (1,0)}
        if event.keysym in steps:
            dy, dx = steps[event.keysym]
            if 0 <= y+dy < side and 0 <= x+dx < side:
                self.select((y+dy)*side + x+dx)

    def draw(self, event=None):
        """Fit numbered, labelled tiles into the current panel."""
        if not self.board:
            return
        self.delete("all")
        grid = self.board.grid
        width, height = self.winfo_width(), self.winfo_height()
        step = self.step = max(1, min(width, height)//grid.side)
        self.x0, self.y0 = (width-step*grid.side)//2, (height-step*grid.side)//2
        mask = 0 if self.hover is None else grid.masks[self.hover]
        for i in range(grid.n):
            row, col = divmod(i, grid.side)
            x, y = self.x0+col*step, self.y0+row*step
            on = bool(self.board.state & (1 << i))
            fill, fg = (GOLD, "#35260f") if on else ("#23314b", INK)
            edge = MINT if mask & (1 << i) else fill
            rounded(self, x+5, y+5, step-10, min(20, step//5), fill, edge, 3)
            if self.hover == i and step >= 60:
                self.create_oval(x+12, y+12, x+19, y+19, fill=fg, outline="")
            self.create_text(x+step/2, y+step*.415, text=i+1, fill=fg,
                             font=(FONT, -max(12, min(38, step//3)), "bold"))
            self.create_text(x+step/2, y+step*.72, text="LIGHT" if on else "DARK",
                             fill=fg if on else MUTED, font=(FONT, -max(8, min(13, step//6)), "bold"))


def graph(canvas, grid, state, focus):
    """Show actual cell edges and a reversible state transition."""
    canvas.delete("all")
    w, h = canvas.winfo_width(), canvas.winfo_height()
    step = max(12, min(w-16, h-70)//grid.side)
    points = [(w/2 + (i%grid.side-(grid.side-1)/2)*step,
               (i//grid.side+.5)*step+3) for i in range(grid.n)]
    for i, near in enumerate(grid.adj):
        for j in near:
            if i < j:
                canvas.create_line(*points[i], *points[j], fill=EDGE, width=3)
    r = min(20, step*.37)
    for i, (x, y) in enumerate(points):
        on = state & (1 << i)
        canvas.create_oval(x-r, y-r, x+r, y+r, fill=GOLD if on else PANEL, width=2,
                           outline=MINT if grid.masks[focus] & (1 << i) else EDGE)
        canvas.create_text(x, y, text=i+1, fill=BG if on else INK, font=(FONT, -min(16, max(9, int(r))), "bold"))
    neighbour = grid.show(grid.click(state, focus))
    canvas.create_text(w/2, h-47, text=f"Cell {focus+1}   /   neighbours {labels(grid.adj[focus])}",
                       fill=MINT, font=(FONT, 10))
    canvas.create_text(w/2, h-19, text=(f"{grid.show(state)}  <--- {focus+1} --->  {neighbour}"
                            if grid.side < 5 else f"{grid.show(state)}\n{neighbour}"),
                       fill=INK, font=(MONO, 10))
    if grid.side >= 5:
        canvas.create_text(12, h-19, text="\u2195", anchor="w", fill=MINT)


def tree_rows(result):
    """Keep a chronological prefix and the complete retained solution path."""
    nodes = {e.node: e for e in result.trace if e.node and e.kind != "return"}
    nodes.update({e.node: e for e in result.path})
    return nodes


def show_tree(box, result, current):
    """Indent real nodes by depth and label active, cut and optimal paths."""
    nodes = tree_rows(result)
    path = {e.node for e in result.path}
    active = set()
    while current in nodes:
        active.add(current)
        current = nodes[current].parent
    box.configure(state="normal")
    box.delete("1.0", "end")
    if not nodes:
        box.insert("end", "Choose Backtracking or Branch and Bound\nto inspect skip and press decisions.")
    else:
        box.insert("end", "> current path   * solution   ! rejected\n", "mint")
        if result.total > len(result.trace):
            box.insert("end", "Truncated prefix + retained path. ID gaps omit nodes.\n", "cut")
    mark = None
    for i, e in nodes.items():
        cut = e.kind in ("reject", "prune")
        tag = "cut" if cut else "mint" if i in active else "gold" if i in path else ""
        lead = (">" if i in active else " ") + ("*" if i in path else "!" if cut else " ")
        if i in active:
            mark = box.index("end-1c")
        pad = " " * e.depth
        line = f"{lead}{pad}+- #{i} p{e.parent} {e.decision} d{e.depth} cost {e.cost}"
        if e.bound is not None:
            line += f" lb {e.bound} best {e.best if e.best is not None else 'inf'}"
        box.insert("end", line+"\n", tag)
        box.insert("end", f"  {pad}   {box.grid_model.show(e.state)}  {e.kind}  {e.note}\n", tag)
    if mark:
        box.see(mark)
    box.configure(state="disabled")
