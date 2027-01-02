"""Rebuild the A4 team handbook from the local solver and measured data."""
import json
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from core_algorithms.model import DEMOS, parse
from core_algorithms.search import bounded
from core_algorithms.records import solve

ROOT = Path(__file__).resolve().parent
rows = json.loads((ROOT.parent/"benchmarks"/"measurements.json").read_text(encoding="utf8"))
g, start = parse(DEMOS["Greedy trap"])
result = solve(bounded, g, start)
nodes = {e.node: e for e in result.trace if e.kind != "return"}
assert nodes[31].state == g.goal and nodes[32].kind == "prune"
assert any(e.kind == "return" and e.node == 29 for e in result.trace)

W, H = A4
pdf = Canvas(str(ROOT/"Flip_Review_1_Team_Guide.pdf"), pagesize=A4)
pdf.setTitle("Flip Lab | Review 1 team guide")
pdf.setAuthor("Flip Lab | DAA case study")
ink, body, teal = "#10223B", "#283D55", "#006D62"
pale, soft, mint, gold = "#E7F5F2", "#F0F4F8", "#65E4C0", "#70EFDD"
white, red = "#FFFFFF", "#A43730"
regular, bold, mono = "Helvetica", "Helvetica-Bold", "Courier-Bold"
number = 0
y = 0


def rect(x, top, w, h, color, radius=0):
    """Draw a filled block using a top coordinate."""
    pdf.setFillColor(HexColor(color))
    pdf.roundRect(x, top-h, w, h, radius, stroke=0, fill=1)


def text(x, top, value, size=11, color=body, font=regular):
    """Typeset a single line and fail on horizontal overflow."""
    value = str(value)
    assert x + pdf.stringWidth(value, font, size) <= W-30, value
    pdf.setFillColor(HexColor(color))
    pdf.setFont(font, size)
    pdf.drawString(x, top-size, value)


def stroke(x, a, z, b, color=teal):
    """Join diagram vertices with a visible vector line."""
    pdf.setStrokeColor(HexColor(color))
    pdf.setLineWidth(1.4)
    pdf.line(x, a, z, b)


def page(section, title, intro):
    """Start a new numbered topic with a concise teaching claim."""
    global number, y
    if number:
        finish()
    number += 1
    rect(0,H,W,7,teal)
    text(43,807,"GLOW REEF    /    DAA    +    REVIEW 1",9,teal,bold)
    text(400,807,section.upper(),9,teal,bold)
    text(42,778,title,25,ink,bold)
    y = 733
    para(intro, 12, 17)


def finish():
    """Protect the footer and close the current page."""
    print(f"Page {number:02d}  bottom {y:.1f}")
    assert y >= 44, (number,y)
    stroke(43,45,552,45,"#CBD9E2")
    text(43,35,"AMRITA VISHWA VIDYAPEETHAM    /    COIMBATORE",8,body,bold)
    text(471,35,f"FLIP LAB    {number:02d}",9,teal,bold)
    pdf.showPage()


def para(value, size=11.5, leading=16.5):
    """Wrap a paragraph to the body column."""
    global y
    for line in simpleSplit(value, regular, size, 505):
        text(44,y,line,size)
        y -= leading
    y -= 10


def sub(value):
    """Mark a new topic within the page."""
    global y
    y -= 6
    text(43,y,value,14,teal,bold)
    y -= 24


def code(*lines):
    """Show executable ideas on a dark background with fixed pitch."""
    global y
    rect(43,y,509,18+15*len(lines),ink,7)
    for line in lines:
        text(56,y-8,line,10.9,mint,mono)
        y -= 15
    y -= 31


def note(value):
    """Highlight one question, warning or demonstration action."""
    global y
    lines = simpleSplit(value,bold,10.8,477)
    rect(43,y,509,19+15*len(lines),pale,6)
    for line in lines:
        text(56,y-8,line,10.8,teal,bold)
        y -= 15
    y -= 31


def table(widths, data, size=10.8):
    """Lay out wrapped, alternating rows without losing cell boundaries."""
    global y
    assert sum(widths) == 509
    for index, row in enumerate(data):
        font = bold if not index else regular
        assert len(row) == len(widths)
        parts = [simpleSplit(str(t),font,size,w-17) for t,w in zip(row,widths)]
        height = 14+(size+3)*max(map(len,parts))
        rect(43,y,509,height,ink if not index else (soft if index%2 else pale))
        x = 43
        for lines,w in zip(parts,widths):
            for j,line in enumerate(lines):
                assert pdf.stringWidth(line,font,size) < w-10, line
                text(x+8,y-5-j*(size+3),line,size,white if not index else body,font)
            x += w
        y -= height
    y -= 12


def board(x, top, state, caption):
    """Render an actual three-row board with explicit binary labels."""
    for i in range(9):
        on = state & (1 << i)
        a, b = x+33*(i%3),top-33*(i//3)
        rect(a,b,30,30,gold if on else "#414D89",5)
        text(a+11,b-6,int(bool(on)),13,ink if on else white,bold)
    text(x,top-104,caption,10,white,bold)


def sequence():
    """Draw the verified two-click sequence from the model."""
    global y
    rect(43,y,509,150,ink,9)
    middle = g.click(start,1)
    board(68,y-16,start,"Start   /   5 lit")
    board(248,y-16,middle,"After 2   /   5 lit")
    board(428,y-16,g.click(middle,3),"After 4   /   9 lit")
    for x,i in [(178,2),(358,4)]:
        text(x,y-42,"press "+str(i),11,mint,bold)
        stroke(x,y-67,x+51,y-67,mint)
        stroke(x+51,y-67,x+44,y-62,mint)
        stroke(x+51,y-67,x+44,y-72,mint)
    y -= 165


page("Team briefing","Flip Lab   /   Glow Reef",
     "A two-player puzzle for studying algorithm design. Start with a tempting move that fails, then explain how a complete search finds a route to the goal.")
sequence()
sub("Four speakers, one demonstration")
table([117,139,253],[
    ["Speaker","Roll number","Proposed lead"],
    ["Sri Varshini S","CB.SC.U4CSE25057","Model, masks and the two graphs"],
    ["M.Yasaswini","CB.SC.U4CSE25031","Greedy score, ties and local failure"],
    ["M.Hemachandra","CB.SC.U4CSE25032","Backtracking, bounds and proof"],
    ["P.Oviyaa","CB.SC.U4CSE25043","Controller, playback and test evidence"]])
para("B.Tech CSE  /  Amrita Vishwa Vidyapeetham, Coimbatore. These roles are a rehearsal plan. Each person should be able to trace every algorithm and explain the evidence.")
sub("Start the lab")
code("py -m unittest -v   # run the 25 automated checks","py main.py          # from the extracted DAA-Flip folder")
para("Use Python 3.11 or newer. The game runs offline with the standard library. On Windows you can also double-click Start Flip Lab.bat. Select Solo play, then Type > Greedy trap and R1 Greedy.")
note("Pressing 2 leaves the lit count unchanged. A score of zero can still be the first step of a shortest solution.")

page("Assessment","Two ways to assess the same demo",
     "Use the screenshot checklist for the milestone and the PDF rubric for the broader evaluation. Each has its own ten-mark total.")
sub("Review 1 checklist from the screenshots")
table([139,48,322],[
    ["Criterion","Marks","Show the evaluator"],
    ["Choice and model","2","Crosses rules, input, legal move, goal and objective on page 3."],
    ["Working game","2","Play independent boards and reach a tie on Centre click."],
    ["Graph representation","2","Open Graph, then Replay. Explain which edges cost one."],
    ["Greedy logic","2","Trace the three-way tie and the stalled board on page 5."],
    ["Individual contribution","2","Present personal changes, their tests and review history."]])
sub("DAA Lab Review Rubric")
table([139,48,322],[
    ["Criterion","Marks","Evidence"],
    ["Mapping","2","Define s, g, A, x and the click masks. Derive s XOR g."],
    ["Complexity and correctness","2","Explain termination, completeness, admissibility and space."],
    ["Demo","2","Show the trap and the 4 x 4 first-versus-minimum comparison."],
    ["Viva","2","Each speaker answers independently. Practise page 12."],
    ["GitHub, individual","2","Link to the repository and show dated, verifiable work."]])
note("The project brief adds Backtracking, Branch and Bound and a live decision tree to Review 1. Demonstrate them now. Later reviews have separate criteria on page 13.")
para("MILESTONES.md connects every criterion to specific files and tests. The local files are a generated starting point. Only the team's subsequent work can establish personal contribution.")

page("Model","From a tile to a binary equation",
     "Input is a square board with side 3, 4, 5 or 6 and a selected strategy. Output is a status, click list, measurements and trace. Each legal click costs one.")
sub("What a click means")
para("Light is 1 and dark is 0. Toggle the chosen cell and its existing up, down, left and right neighbours. Diagonals never change. The goal is all ones. Feasibility asks for any route. Optimization asks for a route with minimum total cost.")
table([93,416],[
    ["Symbol","Meaning in the program"],
    ["N","Rows times columns. In the example N = 9. Screen cell 1 is bit 0."],
    ["s and g","Start and all-light goal. Integers are printed in row order, low bit first."],
    ["m_i","Mask for cell i. A set bit marks a tile that changes."],
    ["A","N by N matrix over GF(2). Column i is m_i written as a vector."],
    ["x","Binary vector of press parities, one entry per cell. Its weight counts presses after cancelling pairs."]])
sub("Work it out in screen order")
code("s           100/011/011       g           111/111/111",
     "s XOR g     011/100/100       x           010/100/000",
     "m_2         111/010/000       m_4         100/110/100",
     "m_2 XOR m_4 011/100/100       A x = s XOR g   (mod 2)")
para("Addition modulo two is XOR. Pressing a cell twice contributes zero. Different masks commute, so move order does not affect the final state. Every shortest solution uses each cell at most once. Minimize the number of ones in x.")
note("No single mask is 011/100/100. The two displayed columns make exactly this difference. This proves that two clicks are necessary and sufficient.")

page("Graphs","Cells, boards and decisions",
     "A vertex can represent a cell, a complete configuration or a search decision. Always identify which graph you are discussing.")
sub("Cell graph   /   orthogonal adjacency")
for i, near in enumerate(g.adj):
    for j in near:
        if i < j:
            stroke(78+53*(i%3),y-20-53*(i//3),78+53*(j%3),y-20-53*(j//3))
for i in range(9):
    x, a = 78+53*(i%3),y-20-53*(i//3)
    rect(x-15,a+15,30,30,gold if g.masks[4] & (1<<i) else ink,8)
    text(x-4,a+8,i+1,12,ink if g.masks[4] & (1<<i) else white,bold)
for j,line in enumerate(["Grid.adj stores neighbour lists.","A mask also contains the clicked vertex.","","Corner 1    /    1, 2, 4","Edge 2       /    1, 2, 3, 5","Centre 5    /    2, 4, 5, 6, 8"]):
    text(251,y-15-20*j,line,11,teal if j>2 else ink,bold if j>2 else regular)
y -= 163
sub("State graph   /   one reversible edge")
code("100/011/011    <------ press 2 ------>    011/001/011")
para("Grid.click generates s XOR m_i on demand. Applying the mask again returns s. The N bits admit at most 2^N configurations. Reachable differences are XOR combinations of masks. In 4 x 4 only 4,096 of 65,536 boards reach the goal.")
sub("Decision tree   /   recorded from the trap")
for x in (163,432):
    stroke(297,y-39,x,y-74)
for i,x,offset in [(29,188,0),(30,46,74),(31,315,74)]:
    e = nodes[i]
    rect(x,y-offset,218,47,pale if i==31 else soft,6)
    text(x+10,y-offset-5,f"#{i}    {e.decision}    /    cost {e.cost}",10,red if i==30 else teal,bold)
    text(x+10,y-offset-23,g.show(e.state)+"   "+e.kind,10,ink,mono)
y -= 137
para("At #29 the next decision is cell 4. Skip advances the index with no move. Press changes the board and increments cost. Only the press is a game edge. The parent ID and depth distinguish decisions that share the same board.")

page("Greedy","Why a good first score can fail",
     "greedy.py uses immediate improvement as a fast local rule. The score is the change in population count, so it includes lights lost as well as lights gained.")
sub("Read the candidates left to right")
table([131]+[42]*9,[
    ["Board"]+list(range(1,10)),
    ["100/011/011","+1","0","+1","0","-1","-2","+1","-2","-3"],
    ["010/111/011","-1","0","-1","0","-5","-2","-1","-2","-3"]])
para("Cells 1, 3 and 7 all gain one. scores.index returns the first maximum. Press 1 to turn off cell 1 and turn on 2 and 4. Five lights become six. The best next gain is zero, so the solver returns stuck with prefix [1] in screen notation.")
sub("Trace greedy() with gains()")
code("while board != goal:",
     "    scores = [lit(click(board, i)) - lit(board) for each i]",
     "    if max(scores) <= 0: return stuck, moves",
     "    choose the lowest index with maximum gain",
     "    apply that click and append its index",
     "return solved, moves")
sub("What the method proves")
para("The loop invariant is that replaying moves produces the current board. Every accepted press gains at least one light. The number of lights cannot exceed N. This gives finite termination and valid returned solutions, with no guarantee of finding one.")
para("One scan, maximum and first-index search cost O(N). There are at most N accepted steps plus one failed scan. This gives O(N squared) time, O(N) working storage for gains and moves, and at most N candidate values per saved event.")
note("Reset. Move 2 changes five lights to five lights and exposes the exact mask for 4. The stall was a property of the greedy rule. It did not prove the puzzle impossible.")

page("Backtracking","Search until a solution appears",
     "search.py uses one recursive engine with a first-solution policy. Try skip before press, keeping only the current stack of decisions and selected click indices.")
sub("What visit() does")
code("visit(i, board):",
     "    if board == goal: save a copy of moves and return success",
     "    if any dark bit lies outside suffix[i]: return failure",
     "    if visit(i + 1, board): return success",
     "    append i to moves",
     "    found = visit(i + 1, board XOR mask[i])",
     "    pop i from moves",
     "    return found")
para("suffix[i] is the bitwise OR of masks i through N-1, computed backwards in linear time. The empty suffix is zero. Integer boards are immutable. After a failed child the caller still has its original board, and pop restores the path.")
sub("An actual backtrack on Greedy trap")
table([62,85,114,248],[
    ["Node","Choice","Board","Consequence"],
    ["#29","skip 3","011/001/011","Cell 4 is next. Cost is 1."],
    ["#30","skip 4","011/001/011","Cell 1 is dark and no remaining mask can reach it."],
    ["#29","return","011/001/011","Undo skip 4. Try the sibling."],
    ["#31","press 4","111/111/111","Copy the two moves, 2 and 4. Stop in first mode."]])
sub("Why the search is complete")
para("Every solution reduces to a subset. At each depth the two children partition those subsets. A dark cell outside the suffix union cannot change again, so rejection loses no feasible path. Early success is valid because all later decisions may be skipped.")
note("Depth never exceeds N. A full binary tree visits at most 2^(N+1) - 1 nodes. The stack, suffix array and witness use O(N) space before trace storage. First success depends on decision order.")

page("Branch and Bound","Prove that no shorter route exists",
     "bounded() minimizes clicks. Its incumbent is the cheapest verified solution found so far. Until the first solution appears there is no finite cost threshold.")
sub("A lower bound that cannot overestimate")
para("One click changes at most five tiles. Even if every affected tile is dark, repairing d dark tiles needs at least ceil(d/5) further clicks. Overlap and newly dark tiles can only make the task harder.")
code("best = infinity",
     "on goal: keep a cheaper path and update best",
     "lower = (dark_count + 4) // 5",
     "if used + lower >= best: prune",
     "if a dark tile is outside the suffix union: reject",
     "otherwise explore skip and press, undoing each choice")
sub("Read the final three nodes")
table([55,86,110,52,55,151],[
    ["ID","Choice","Board","Used","LB","Outcome"]]+[
    [f"#{i}",nodes[i].decision,g.show(nodes[i].state),nodes[i].cost,nodes[i].bound,
     "New best becomes 2" if i==31 else nodes[i].note] for i in (31,32,33)])
para("At #32 the board has seven dark cells. Two clicks are already used. The lower bound is ceil(7/5) = 2. Even an optimistic total of four cannot improve two. Node #33 illustrates equality. Another tied optimum is unnecessary.")
sub("Why the answer is minimal")
para("Every discarded branch is infeasible or cannot beat a verified answer. The remaining branches are explored. If a cheaper solution existed, its path could not have been cut. Without any incumbent, exhaustion proves the goal unreachable.")
note("The upper bound stays exponential. Each strict improvement copies at most N moves and path nodes. There are at most N+1 improved integer costs. Space stays linear before the bounded trace.")

page("Measurements","Compare like with like",
     "Numbers below come from measurements.json. Run py -m benchmarks.measure to obtain five fresh trials per case. Report medians in milliseconds and separate first feasibility from minimum search.")
names = ["Greedy trap","Many solutions"]
for name in names:
    sub(name+"   /   "+DEMOS[name])
    data = [["Policy","Clicks","Nodes","Expanded","Cuts*","Median ms"]]
    for r in rows:
        if r["board"] != name or r["solver"] not in ("greedy","backtrack","bounded","exhaustive"):
            continue
        stats = r["stats"]
        caption = dict(greedy="Greedy",backtrack="First feasible",bounded="Bounded minimum",exhaustive="Full minimum")[r["solver"]]
        data.append([caption,str(r["clicks"])+(" (stall)" if r["status"]=="stuck" else ""),
                     stats.get("nodes","-"),stats.get("expanded","-"),stats.get("prunes","-"),
                     f'{r["median_ms"]:.4f}'])
    table([126,78,70,84,56,95],data)
para("* The Cuts column counts only numerical bound tests that pruned a branch. A dash means not applicable. Nodes count entries to visit. Expanded counts those that produced children. The full baseline checks every complete subset, even below a solved prefix.")
para("For the trap, 33 visits include 16 expanded nodes, 14 suffix rejections, two numerical cuts and one goal. The 1,023-node baseline uses neither shortcut. The difference measures both shortcuts plus early goal handling.")
para("On Many solutions the first route is 5, 6, 9, 11, 13, 14, 15, 16. The minimum route is 1, 13. A first answer can take fewer visits while costing the player more clicks.")
note("Times include trace capture and replay, excluding UI playback. Tiny timings vary across runs. Do not claim that pruning always delivers the same speedup.")

page("Code map","Trace one real click",
     "Use Solo play. Click 2 on the trap and trace the event until the next search result is displayed. The CPU receives the current integer board and geometry only.")
sub("Input and model")
table([164,345],[
    ["File and callable","Input, output and side effect"],
    ["interface/game.js / drawBoard, mark, send","Pointer or key to a zero-based cell. Preview only highlights the mask. Click or Space forwards the choice."],
    ["controller.py / Game.act","Index 1 internally means screen cell 2. Check the turn and pass a legal click to the board."],
    ["model.py / Board.play, Grid.click","Board and index to board XOR mask. Store the new integer, append the index and clear redo."],
    ["interface/game.js / render","Update the tiles, score and preview from the reply. Here the new state is 011/001/011."],
    ["model.py / Board.history","Direction to a transferred index. XOR reverses the press. Solo play requests a fresh plan."]])
sub("Solver and display")
table([164,345],[
    ["File and callable","Input, output and side effect"],
    ["controller.py / Game.replan","Call the registered solver with a state, grid and cancellation flag. Store the returned plan."],
    ["records.py / solve, Result.log","Method, grid and state to timed result. Replay a claimed answer. Retain up to 600 events plus a separate path."],
    ["controller.py / Game.view","Return the plan and counts to the browser. For this position Greedy now recommends 4."],
    ["interface/game.js / graph, tree","Draw the cell graph and branches of legal moves. A preview leaves the score unchanged."],
    ["interface/game.js / traceDialog, send","Replay visits solver events. Step sends a scored click to the game."]])
note("Solo play recomputes after a click. Watch CPU follows one opening plan. The tree previews legal clicks. Replay shows actual solver decisions.")

page("Implementation","Which structure does the work?",
     "Point to the named functions while explaining their inputs and outputs. Keep one distinction clear throughout the viva. Search paths and game histories serve different purposes.")
table([166,343],[
    ["Source","Why this representation works"],
    ["model.py / Grid.__init__, generate, parse, show","Side to adjacency lists and masks. A seed produces a legal scramble. Parse and show convert slash rows to and from integer boards."],
    ["greedy.py / gains, greedy","Grid and state to a list of gains, then the first improving maximum. The result holds the played prefix even on a stall."],
    ["search.py / backtrack, bounded, exhaustive","Wrappers select first, bound or full policy. All receive grid, start and a result to fill. Full is for tiny validation cases."],
    ["search.py / search, visit","Use index, board, parent and decision. The moves stack supplies cost. A Boolean return signals first-solution stop. A copied path survives undo."],
    ["records.py / Event, Result.check","Record node, parent, board, decision, depth, cost, lower bound and previous best. Poll the flag and unwind if cancelled."],
    ["match.py / Match.human_turn, cpu_turn, outcome","Independent Board objects and plan length to legal turn flags and a verdict. Equal completed costs tie."],
    ["controller.py / Game.reset, Game.start","Reset copies the original state to both players. Seed or editor replaces the initial state and clears the score."],
    ["interface/game.js / schedule, stop","Timer mode to one event or one move per callback. Pause keeps the cursor. Speed changes playback only."]])
sub("Space costs students often miss")
para("The grid has O(N) neighbours and masks in total at fixed word size. Repeated human moves take O(H) history for H clicks. The trace holds up to K = 600 events plus the retained O(N) path. Candidate lists and rendered boards take extra display space.")
note("The unit-cost analysis treats up to 36 bits as a small mask. For arbitrary N, XOR, popcount and mask storage scale with the number of machine words.")

page("Rehearsal","A six-minute live review",
     "Allow 90 seconds per speaker. Rehearse every section as a team so someone else can continue if a question interrupts the demonstration.")
sub("0:00 - 1:30   /   Sri Varshini S")
para("Launch py main.py. Select Type > Greedy trap. State input, goal and cost. Hover over 1, 2 and 5 to compare mask sizes. In Graph, explain the reversible edge and bit zero. Ask which cells would change if you pressed 2.")
sub("1:30 - 3:00   /   M.Yasaswini")
para("Open Replay. Read gains for 1, 3 and 7. Close Replay and choose Step. Open Stats to show 010/111/011 and the stall. Reset, click 2 and then 4. Explain why the first move with zero gain unlocks all remaining dark cells.")
sub("3:00 - 4:30   /   M.Hemachandra")
para("Reset. Select R1 Backtracking and open Replay > Decision log. Find #29 through #31. Switch to Branch and Bound and find #32 and #33. Read the inequality aloud. Use Class demo > Many solutions to compare both methods.")
sub("4:30 - 6:00   /   P.Oviyaa")
para("Choose Centre click, Greedy and VS CPU. Turn Auto off, press 5 and use CPU step to demonstrate a tie. Pick Greedy trap and Watch CPU. Pause to show the next move and inspect the tree, then resume.")
note("Fallback if time is short. Use Centre click, 101/000/101. Hover 5, explain the five toggles and let the CPU demonstrate the tie.")
sub("Before connecting a projector")
para("Extract the complete archive, keep interface/ intact, maximize the window, set speed to 1x and test the keyboard. Keep page 8 available in case running the exhaustive benchmark would interrupt the demo. Use Reset between methods when the board has changed.")

page("Viva","Questions for every speaker",
     "Answer from the board or code first. Then use the named test or trace to support the claim.")
table([197,312],[
    ["Question","Concise answer"],
    ["Why is the top-left cell bit zero?","A convention makes index i map directly to 1 << i. Printed slash rows reverse ordinary binary display order."],
    ["Can pressing a lit tile help?","Yes. The net effect includes neighbours. In the trap 1 starts lit and gains one overall."],
    ["Why does Greedy stop?","Its lit count rises strictly and cannot exceed N. Zero gain is rejected."],
    ["Is stuck equivalent to impossible?","No. The trap stalls but has a two-click solution. Only a complete method can certify this failure."],
    ["Why search subsets?","XOR commutes and duplicate pairs cancel. Every minimum has a fixed-order representative."],
    ["Why can two nodes share a board?","Skip advances the index. Remaining legal decisions differ even when the state is unchanged."],
    ["Why does undo work?","The same mask applied twice cancels. Search instead restores a saved integer and pops its choice."],
    ["Does first success minimize clicks?","No. Skip-first depth-first search can reach an eight-click leaf before a two-click alternative."],
    ["Why round the bound upward?","A fractional click is impossible. Seven dark tiles require at least two presses."],
    ["Why prune on equality?","One optimum suffices. To enumerate all optima, retain equal-cost candidates and revisit stopping rules."],
    ["Does a small trace mean a small tree?","No. A cap limits stored events. Counters measure the whole computation."],
    ["What catches a shared mask bug?","The test oracle toggles by Manhattan distance and BFS measures shortest paths independently."]])
note("Individual evidence should connect a dated change, its rationale, a reproducible test and a personal explanation. A ZIP filename or a planned task cannot prove authorship.")

page("Later milestones","What is ready for Reviews 2 and 3",
     "Both later methods are implemented and selectable now. Leave the menu on R1 for the first presentation. Use real commit links to document each contribution.")
sub("Review 2   /   split the click choices")
para("halves.partials recursively emits full-board XOR effects, costs and press bits. combine.divide matches left L with right R = target XOR L. Both halves may affect the same tiles. sorting.merge_sort orders right rows by effect and cost. sorting.cheapest finds the first matching row with binary search.")
para("The cheapest right match minimizes cost for a fixed left choice. Testing every viable left choice yields an optimum. With B = 2^ceil(N/2), merging costs O(B log B). At most B binary lookups have the same total bound. Peak table storage is O(B).")
sub("Review 3   /   reuse equal effects")
code("D_0(0) = 0       all other initial effects cost infinity",
     "D_i(d) = min(D_(i-1)(d), 1 + D_(i-1)(d XOR m_i))")
para("dynamic.dynamic keeps the cheapest witness for each effect after i decisions. Skip keeps the old effect. Press adds one click and XORs the new mask. Equal effects have identical future choices. Keep only the cheaper prefix. Decode the winning press bits in O(N).")
para("Two dictionaries store adjacent layers. With R_i effects, expected update cost is twice the sum of previous layer sizes, bounded by O(N 2^N). Space is O(N + peak R_i). On 5 and 6, both methods discard mismatches no remaining mask can fix.")
table([139,370],[
    ["Review","Five criteria worth two marks each"],
    ["2","Improvement, divide and conquer, sorting in game logic, algorithm analysis, individual contribution."],
    ["3","Improvement, dynamic programming, reused Backtracking, algorithm analysis, individual contribution."]])
note("Compare on seed 42 at 6 x 6. Bound visits 3,489 nodes, the join sorts 64 surviving rows, and DP peaks at 64 effects. All return 18 clicks. These counts measure different operations.")

page("Verification","What the tests establish",
     "Run py -m unittest -v from the extracted project. Run the visual checks separately in the game window. The independent oracle uses direct cell toggles instead of production masks.")
table([148,361],[
    ["Test module","Evidence"],
    ["test_model.py","Corners, edges, centre, cancellation by double press, commutativity, seeded generation, history and independent boards."],
    ["test_greedy.py","Tie, trap, strict progress and replay of all 512 small boards."],
    ["test_exact.py","BFS on all 3 x 3 boards and selected 4 x 4 starts. Replay, optimality where promised, trace parents, cuts and cancellation."],
    ["test_sorting.py","Repeated effects, stable ties, lower-bound matching and misses."],
    ["test_large.py","First-row enumeration with forced moves below each dark tile checks 13 starts per larger size. Also checks half effects."],
    ["test_dynamic.py","Layer sizes, peak memory entries and large-board filtering."],
    ["test_game.py","Solo history, CPU turns and stalls, Watch CPU on all sizes, What If, ties, high bits and unreachable boards."]])
sub("A negative control")
para("Load Unreachable, 0111/1111/1111/1111. Exact methods exhaust their choices. The 4 x 4 BFS never visits this board from the goal. Normal generation cannot create it because every scramble is reversible.")
sub("Credit and next steps")
para("The Crosses mechanic follows Simon Tatham's Flip. TechLearnr4S / SLITHERLINK informed the modular teaching approach. The source folders group files by role. Consult README.md for setup and VERIFICATION.md for the execution record.")
note("Next, each student should review their files, implement a real improvement and retain test results and dated diffs. See docs/CONTRIBUTING.md for the file map. Check the shared branch before staging edits.")
page("What If?", "One prediction, three futures",
     "Ask the class to predict a shortest first move. Open What If? and choose Practice / Greedy trap. Pick tile 3, then select First press to freeze the comparison.")
sub("Compare the same starting position")
table([116,75,74,76,168],[
    ["Branch","Tile","Gain","Min left","Full playback"],
    ["Your choice","3","+1","3","4 presses with a DP finish"],
    ["Greedy","1","+1","3","Stalls after one press"],
    ["Optimal / DP","2","0","1","2 presses, tiles 2 and 4"]])
para("The colours describe the entire route. Green reaches the minimum, orange takes longer and red means Greedy has stalled. The gain and minimum left describe only the first click. Replay or drag the slider to compare the three boards at any step.")
sub("Why the mistake meter reads +2")
code("extra = 1 + minimum after the pick - minimum before it",
     "tile 3 gives 1 + 3 - 2 = 2 extra moves",
     "tile 2 gives 1 + 1 - 2 = 0 extra moves")
para("Dynamic programming prices both boards. The sum of extra costs along a path equals moves already made plus the new minimum minus the starting minimum. At the goal this is exactly the number of unnecessary moves.")
sub("Travel back and try another decision")
para("Continue accepts just your first press. Back restores the previous board and score. Play 2 then 4 for a shortest finish. Time travel retains both branches. The Butterfly score measures the percentage of shortest picks on the selected path. Equal minima earn equal credit.")
para("The Puzzle menu also offers earlier live positions. Close the overlay to resume the game. The server evaluates a separate board in whatif.py and the interface stores branches in interface/whatif.js.")
note("For the viva, ask why a red branch can still show a finite minimum. Greedy refuses every non-positive move. Another strategy can take such a move and solve the same board.")
finish()
pdf.save()
