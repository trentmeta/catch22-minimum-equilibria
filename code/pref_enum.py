#!/usr/bin/env python3
"""Independent optimality cross-check by preference enumeration.
For each utility profile of players 1..n-1 (p0 normalized), solve CP-SAT
feasibility #NE <= K with utilities FIXED (different decomposition from
cp_min.py joint synthesis). All UNSAT => no game in S(owners,4) with #NE<=K.
Class S as in WRITEUP.md."""
import itertools, json, sys, time
from ortools.sat.python import cp_model

def feasible(owners, utils, K, T=4, time_limit=120):
    m = len(owners); n = max(owners) + 1; V = m + T
    model = cp_model.CpModel()
    succ = [[model.NewIntVar(0, V - 1, f"s{v}_{k}") for k in range(2)] for v in range(m)]
    for v in range(m):
        model.Add(succ[v][0] < m)
        model.Add(succ[v][0] <= succ[v][1])  # slot symmetry WLOG
        for k in range(2):
            for a in range(T):
                if not (2 <= utils[owners[v]][a] <= T - 1):
                    model.Add(succ[v][k] != m + a)
    level = [model.NewIntVar(1, m, f"lv{v}") for v in range(m)]
    for v in range(m):
        opts = []
        for k in range(2):
            bt = model.NewBoolVar(f"bt{v}_{k}")
            model.Add(succ[v][k] >= m).OnlyEnforceIf(bt)
            model.Add(succ[v][k] < m).OnlyEnforceIf(bt.Not())
            opts.append(bt)
            for w in range(m):
                sel = model.NewBoolVar(f"sel{v}_{k}_{w}")
                model.Add(succ[v][k] == w).OnlyEnforceIf(sel)
                model.Add(level[w] < level[v]).OnlyEnforceIf(sel)
                opts.append(sel)
        model.Add(sum(opts) >= 1)  # level-1 => bt forced (no lower level)
    situations = list(itertools.product([0, 1], repeat=m))
    outcome = []
    for si, sigma in enumerate(situations):
        chosen = [succ[v][sigma[v]] for v in range(m)] + [model.NewConstant(m + a) for a in range(T)]
        pos = model.NewConstant(0)
        for t in range(m + 1):
            nxt = model.NewIntVar(0, V - 1, f"p{si}_{t}")
            model.AddElement(pos, chosen, nxt)
            pos = nxt
        out = model.NewIntVar(0, T, f"o{si}")
        ist = model.NewBoolVar(f"it{si}")
        model.Add(pos >= m).OnlyEnforceIf(ist)
        model.Add(pos < m).OnlyEnforceIf(ist.Not())
        model.Add(out == pos - m).OnlyEnforceIf(ist)
        model.Add(out == T).OnlyEnforceIf(ist.Not())
        outcome.append(out)
    # utility lookup tables (constants)
    U = []
    for si in range(len(situations)):
        row = []
        for i in range(n):
            u = model.NewIntVar(0, T, f"U{si}_{i}")
            model.AddElement(outcome[si], list(utils[i]) + [0], u)
            row.append(u)
        U.append(row)
    idx = {sg: i for i, sg in enumerate(situations)}
    ne = []
    for si, sigma in enumerate(situations):
        wits = []
        for i in range(n):
            mine = [v for v in range(m) if owners[v] == i]
            for alt in itertools.product([0, 1], repeat=len(mine)):
                dev = list(sigma)
                for v, b in zip(mine, alt):
                    dev[v] = b
                if tuple(dev) == sigma:
                    continue
                di = idx[tuple(dev)]
                w = model.NewBoolVar(f"w{si}_{i}_{di}")
                model.Add(U[di][i] >= U[si][i] + 1).OnlyEnforceIf(w)
                model.Add(U[di][i] <= U[si][i]).OnlyEnforceIf(w.Not())
                wits.append(w)
        isne = model.NewBoolVar(f"ne{si}")
        model.Add(sum(wits) == 0).OnlyEnforceIf(isne)
        model.Add(sum(wits) >= 1).OnlyEnforceIf(isne.Not())
        ne.append(isne)
    model.Add(sum(ne) <= K)
    for a in range(T):
        hits = []
        for si in range(len(situations)):
            h = model.NewBoolVar(f"h{a}_{si}")
            model.Add(outcome[si] == a).OnlyEnforceIf(h)
            model.Add(outcome[si] != a).OnlyEnforceIf(h.Not())
            hits.append(h)
        model.Add(sum(hits) >= 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = 2
    st = solver.Solve(model)
    return solver.StatusName(st)

if __name__ == "__main__":
    owners = [int(x) for x in sys.argv[1].split(",")]
    K = int(sys.argv[2]); T = 4; n = max(owners) + 1
    perms = list(itertools.permutations(range(1, T + 1)))
    counts = {}; t0 = time.time(); done = 0
    for combo in itertools.product(perms, repeat=n - 1):
        utils = [[T - a for a in range(T)]] + [list(c) for c in combo]
        st = feasible(owners, utils, K)
        counts[st] = counts.get(st, 0) + 1; done += 1
        if st not in ("INFEASIBLE",):
            print("NON-UNSAT", utils, st, flush=True)
        if done % 48 == 0:
            print(done, counts, round(time.time() - t0, 1), flush=True)
    print(json.dumps({"owners": owners, "K": K, "profiles": done,
                      "counts": counts, "seconds": round(time.time() - t0, 1)}))
