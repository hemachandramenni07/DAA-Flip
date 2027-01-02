"""Flip Lab Arcade. A private loopback window for the original Python solvers."""
import json
import os
import secrets
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from dataclasses import asdict
from core_algorithms.model import Grid, DEMOS, parse
from gameplay.match import Match
from core_algorithms.records import solve
from core_algorithms.strategies import MENU
from core_algorithms.whatif import forecast

WEB = Path(__file__).resolve().parents[1] / "interface"
METHODS = list(MENU.values())
SCENES = {"First spark": "0011/0001/1110/0101", **DEMOS}


class Game:
    """Keep the match authoritative. Trace previews never score a move."""
    def __init__(self):
        self.method = 0
        self.duel = False
        self.watch = False
        self.stop = threading.Event()
        self.seed = 37
        self.start("First spark")

    def start(self, name, size=4, seed=37, rows=""):
        if name in SCENES:
            g, state = parse(SCENES[name])
        elif name == "Custom":
            g, state = parse(rows.strip())
        elif name == "Generated":
            g = Grid(int(size))
            seed = int(seed)
            if not 0 <= seed <= 999999999:
                raise ValueError("Use a seed between 0 and 999999999.")
            state = g.generate(seed)
        else:
            raise ValueError("Unknown puzzle")
        self.g, self.initial, self.name, self.seed = g, state, name, seed
        self.reset()

    def reset(self):
        self.match = Match(self.g, self.initial)
        self.replan()
        self.match.plan = self.plan

    def replan(self):
        self.plan = solve(METHODS[self.method], self.g, self.match.human.state, self.stop)

    def act(self, msg):
        op = msg.get("op")
        m = self.match
        if op == "forecast":
            return forecast(msg["size"], msg["state"], msg["cell"])
        if op == "compare":
            name = msg["name"]
            if name not in ("Greedy trap", "Many solutions"):
                raise ValueError("Unknown classroom example")
            g, start = parse(SCENES[name])
            runs = []
            for method in METHODS:
                result = solve(method, g, start)
                boards = [start]
                for move in result.moves:
                    boards.append(g.click(boards[-1], move))
                runs.append(dict(status=result.status, moves=result.moves, boards=boards))
            return dict(name=name, size=g.side, runs=runs)
        if op == "lesson" and msg["name"] in ("Greedy trap", "Many solutions"):
            if msg["id"] not in range(len(METHODS)):
                raise ValueError("Unknown solver")
            self.duel, self.watch, self.method = False, False, msg["id"]
            self.start(msg["name"])
        elif op == "start":
            self.start(msg["name"], msg.get("size"), msg.get("seed", 37), msg.get("rows", ""))
        elif op == "mode":
            self.watch = bool(msg.get("watch"))
            self.duel = not self.watch and bool(msg.get("duel"))
            if self.watch and self.method == 0:
                self.method = METHODS.index(MENU["R3   Dynamic Programming"])
            self.reset()
        elif op == "method":
            idx = int(msg["id"])
            if idx not in range(len(METHODS)):
                raise ValueError("Unknown solver")
            self.method = idx
            if self.duel or self.watch:
                self.reset()
            else:
                self.replan()
        elif op == "reset":
            self.reset()
        elif op in ("undo", "redo") and not self.duel:
            m.human.history(op == "redo")
            if not self.watch:
                self.replan()
        elif op in ("move", "step"):
            if self.watch:
                # Play the original plan in order, even after a pause or rewind.
                index = len(m.human.moves)
                if op == "step" and index < len(self.plan.moves):
                    m.human.play(self.plan.moves[index])
            elif op == "step" and self.duel:
                if m.cpu_turn():
                    m.cpu.play(self.plan.moves[len(m.cpu.moves)])
            elif m.human.state != self.g.goal and (not self.duel or m.human_turn()):
                i = self.plan.moves[0] if op == "step" else int(msg["cell"])
                if i not in range(self.g.n):
                    raise ValueError("Outside board")
                m.human.play(i)
                if not self.duel:
                    self.replan()
        elif op != "state":
            raise ValueError("That action is unavailable.")
        return self.view()

    def view(self):
        g, m, r = self.g, self.match, self.plan
        def player(b):
            return dict(state=b.state, moves=b.moves, redo=bool(b.future))
        return dict(name=self.name, size=g.side, masks=g.masks, initial=self.initial,
                    seed=self.seed, method=self.method, duel=self.duel, watch=self.watch, human=player(m.human),
                    practice=parse(SCENES["Greedy trap"])[1],
                    cpu=player(m.cpu), cpuTurn=self.duel and m.cpu_turn(),
                    humanTurn=(m.human_turn() and r.status != "cancelled") if self.duel else not self.watch and m.human.state != g.goal,
                    outcome=("Cancelled. Reset to retry." if r.status == "cancelled" else m.outcome()) if self.duel else "", demos=list(SCENES),
                    plan=dict(status=r.status, moves=r.moves, stats=r.stats, ms=round(r.ms, 3),
                              total=r.total, trace=[asdict(e) for e in r.trace],
                              path=[asdict(e) for e in r.path]))


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, data, mime="application/json", status=200):
        if isinstance(data, dict):
            data = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        try:
            self.wfile.write(data)
        except OSError:
            pass

    def allowed(self):
        return self.headers.get("Host") == self.server.host and self.path.startswith(self.server.prefix)

    def do_GET(self):
        if not self.allowed():
            return self.send_error(404)
        name = self.path[len(self.server.prefix):] or "index.html"
        types = {"html":"text/html; charset=utf-8", "js":"text/javascript; charset=utf-8",
                 "css":"text/css", "svg":"image/svg+xml", "woff2":"font/woff2"}
        if name not in self.server.assets:
            return self.send_error(404)
        self.server.seen = time.monotonic()
        self.reply(self.server.assets[name].read_bytes(), types[name.rsplit(".", 1)[1]])

    def do_POST(self):
        if (not self.allowed() or self.path != self.server.prefix + "game"
                or self.headers.get("Origin") != "http://" + self.server.host
                or self.headers.get("Content-Type") != "application/json"):
            return self.send_error(403)
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 2048:
                raise ValueError("Invalid request size")
            msg = json.loads(self.rfile.read(length))
            self.server.seen = time.monotonic()
            if msg.get("op") == "ping":
                return self.reply({})
            if msg.get("op") == "cancel":
                self.server.game.stop.set()
                return self.reply({})
            with self.server.lock:
                self.server.game.stop.clear()
                self.reply(self.server.game.act(msg))
        except (ValueError, KeyError, TypeError, IndexError, AttributeError) as err:
            self.reply({"error":str(err)}, status=400)


def make_server():
    # Some Windows configurations allocate low ports reserved for other protocols.
    for attempt in range(32):
        try:
            srv = ThreadingHTTPServer(("127.0.0.1", 49152 + secrets.randbelow(16384)), Handler)
            break
        except OSError:
            if attempt == 31:
                raise
    srv.host = "127.0.0.1:" + str(srv.server_port)
    srv.prefix = "/" + secrets.token_urlsafe(18) + "/"
    srv.assets = {p.name:p for p in WEB.iterdir()
                  if p.suffix in (".html", ".css", ".js", ".svg", ".woff2")}
    srv.game = Game()
    srv.lock = threading.Lock()
    srv.seen = time.monotonic()
    srv.timeout = 1
    return srv


def launch():
    with make_server() as srv:
        url = "http://" + srv.host + srv.prefix
        if "--serve" in sys.argv:
            print(url, flush=True)
            srv.serve_forever()
            return
        edge = Path(os.getenv("ProgramFiles(x86)", "")) / "Microsoft/Edge/Application/msedge.exe"
        if os.name == "nt" and edge.is_file():
            subprocess.Popen([str(edge), "--app=" + url, "--start-maximized"])
        else:
            webbrowser.open(url)
        while time.monotonic() - srv.seen < 150:
            srv.handle_request()


if __name__ == "__main__":
    launch()
