#!/usr/bin/env python3
"""Independent brute-force checker (no shared code with search.py).
Reads a game JSON {owners, T, succ, util}; enumerates every situation and
every unilateral deviation; reports NE list. Utility of infinity = 0,
terminals must have utility >=1 (C0)."""
import itertools, json, sys

def outcome(succ, m, T, sigma):
    v = 0
    for _ in range(m + 2):
        if v >= m:
            return v - m
        v = succ[v][sigma[v]]
    return T  # infinity

def check(game):
    owners, T, succ, util = game["owners"], game["T"], game["succ"], game["util"]
    m, n = len(owners), max(owners) + 1
    assert all(1 <= util[i][a] <= T for i in range(n) for a in range(T)), "C0 violated"
    assert all(sorted(util[i]) == list(range(1, T + 1)) for i in range(n)), "not strict ranking"
    def U(i, out):
        return 0 if out == T else util[i][out]
    nes, outs = [], {}
    for sigma in itertools.product([0, 1], repeat=m):
        o = outcome(succ, m, T, sigma); outs[sigma] = o
        improved = False
        for i in range(n):
            mine = [v for v in range(m) if owners[v] == i]
            for alt in itertools.product([0, 1], repeat=len(mine)):
                dev = list(sigma)
                for v, b in zip(mine, alt): dev[v] = b
                if U(i, outcome(succ, m, T, tuple(dev))) > U(i, o):
                    improved = True; break
            if improved: break
        if not improved:
            nes.append((sigma, o))
    return {"situations": 2 ** m, "NE_count": len(nes),
            "NEs": [(list(s), o) for s, o in nes],
            "terminal_outcomes_seen": sorted(set(o for o in outs.values() if o < T)),
            "infinity_seen": any(o == T for o in outs.values())}

if __name__ == "__main__":
    game = json.load(open(sys.argv[1]))
    print(json.dumps(check(game), indent=1))
