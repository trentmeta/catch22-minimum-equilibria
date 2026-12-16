#!/usr/bin/env python3
"""Independent optimality check with Z3 (different solver + formulation from
cp_min.py). Feasibility: does a game in class S(owners,T=4) with #NE <= K exist?
Class S: m positions, owners fixed, 2 slots/position, slot0 nonterminal,
terminal moves only to owner's utility 2..T-1 terminals, terminal reachable
from every position (level witness), every terminal is some situation's
outcome, p0 preference fixed by renaming, C0 utilities permutation 1..T, inf=0.
Outcome from initial position 0. NE: no unilateral deviation (player may
change all own positions) strictly improves own utility.
"""
import itertools, json, sys, time
import z3

def check(owners, K, T=4, timeout_ms=900000):
    m = len(owners); n = max(owners) + 1; V = m + T
    s = z3.Solver(); s.set("timeout", timeout_ms)
    succ = [[z3.Int(f"s_{v}_{k}") for k in range(2)] for v in range(m)]
    for v in range(m):
        for k in range(2):
            s.add(succ[v][k] >= 0, succ[v][k] < V)
        s.add(succ[v][0] < m)
    util = [[z3.Int(f"u_{i}_{a}") for a in range(T)] for i in range(n)]
    for i in range(n):
        s.add(z3.Distinct(util[i]))
        for a in range(T):
            s.add(util[i][a] >= 1, util[i][a] <= T)
    for a in range(T):
        s.add(util[0][a] == T - a)
    # terminal-move restriction
    for v in range(m):
        i = owners[v]
        for k in range(2):
            for a in range(T):
                s.add(z3.Implies(succ[v][k] == m + a,
                                 z3.And(util[i][a] >= 2, util[i][a] <= T - 1)))
    # reachability levels
    level = [z3.Int(f"lv_{v}") for v in range(m)]
    for v in range(m):
        s.add(level[v] >= 1, level[v] <= m)
        opts = []
        for k in range(2):
            opts.append(succ[v][k] >= m)
            for w in range(m):
                opts.append(z3.And(succ[v][k] == w, level[w] < level[v]))
        s.add(z3.Or(opts))
        # level 1 must have terminal move (descending chain ends at terminal)
        s.add(z3.Implies(level[v] == 1,
                         z3.Or(succ[v][0] >= m, succ[v][1] >= m)))
    situations = list(itertools.product([0, 1], repeat=m))
    outcome = []
    for sigma in situations:
        chosen = [succ[v][sigma[v]] for v in range(m)] + [m + a for a in range(T)]
        pos = 0
        for _ in range(m + 1):
            nxt = chosen[V - 1]
            for v in range(V - 2, -1, -1):
                nxt = z3.If(pos == v, chosen[v], nxt)
            pos = nxt
        outcome.append(z3.If(pos >= m, pos - m, T))
    def U(i, out):
        e = 0
        for a in range(T - 1, -1, -1):
            e = z3.If(out == a, util[i][a], e)
        return e
    idx = {sg: i for i, sg in enumerate(situations)}
    ne = []
    for si, sigma in enumerate(situations):
        imps = []
        for i in range(n):
            mine = [v for v in range(m) if owners[v] == i]
            for alt in itertools.product([0, 1], repeat=len(mine)):
                dev = list(sigma)
                for v, b in zip(mine, alt):
                    dev[v] = b
                if tuple(dev) == sigma:
                    continue
                di = idx[tuple(dev)]
                imps.append(U(i, outcome[di]) > U(i, outcome[si]))
        ne.append(z3.Not(z3.Or(imps)))
    s.add(z3.PbLe([(e, 1) for e in ne], K))
    for a in range(T):
        s.add(z3.Or([outcome[si] == a for si in range(len(situations))]))
    t0 = time.time()
    r = s.check()
    res = {"owners": owners, "K": K, "result": str(r),
           "seconds": round(time.time() - t0, 1)}
    if r == z3.sat:
        mdl = s.model()
        res["succ"] = [[mdl.eval(succ[v][k]).as_long() for k in range(2)] for v in range(m)]
        res["util"] = [[mdl.eval(util[i][a]).as_long() for a in range(T)] for i in range(n)]
        res["T"] = T
    print(json.dumps(res), flush=True)
    return res

if __name__ == "__main__":
    owners = [int(x) for x in sys.argv[1].split(",")]
    K = int(sys.argv[2])
    out = sys.argv[3] if len(sys.argv) > 3 else None
    res = check(owners, K)
    if out:
        json.dump(res, open(out, "w"), indent=1)
