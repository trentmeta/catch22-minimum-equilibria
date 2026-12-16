#!/usr/bin/env python3
"""Exact CP-SAT minimization of #NE in terminal (C0) DG games.

Model: m nonterminal positions, owners fixed, each position has 2 move slots
(successors may coincide => outdegree 1 or 2), T terminals, initial pos 0.
Preferences: utility_i is a permutation of 1..T on terminals, 0 on infinity
(C0: every terminal beats infinity for every player).
For every situation sigma (bit per position) we compute outcome[sigma]
exactly via step variables, and require a witness: some player i and a
unilateral deviation sigma' with utility_i(outcome[sigma']) > utility_i(outcome[sigma]).
Objective is min #NE over the class; OPTIMAL with bound = objective
certifies the exact minimum in this class (see README for class S and
the labelled-slot counting convention).
"""
import argparse, itertools, json, sys, time
from ortools.sat.python import cp_model

def build(m, owners, T, require_all_terminals=True, require_terminals=None, ne_cap=None, hint=None, symmetry=False, require_all_positions=False,
          fix_p0_pref=True, distinct_moves=False, structural=True, time_limit=300, workers=8, seed=1):
    n = max(owners) + 1
    V = m + T  # vertices 0..m-1 positions, m..m+T-1 terminals; outcome code T = infinity
    model = cp_model.CpModel()
    succ = [[model.NewIntVar(0, V - 1, f"succ_{v}_{k}") for k in range(2)] for v in range(m)]
    if distinct_moves:
        for v in range(m):
            model.Add(succ[v][0] < succ[v][1])  # RESTRICTED class: forbids coincident slots; NOT used for reported results (distinct_moves=False)
    # utilities
    util = []
    for i in range(n):
        u = [model.NewIntVar(1, T, f"util_{i}_{a}") for a in range(T)]
        model.AddAllDifferent(u)
        util.append(u + [model.NewConstant(0)])  # index T = infinity
    if fix_p0_pref:
        for a in range(T):
            model.Add(util[0][a] == T - a)  # rename terminals: p0 prefers a0>a1>...
    if structural:
        for v in range(m):
            i = owners[v]
            # at least one nonterminal move (NofT), at most one terminal move
            model.Add(succ[v][0] < m)  # ordered slots: first is nonterminal
            for k in range(2):
                for a in range(T):
                    # no best-terminal (#1) or worst-terminal (#T) move
                    b = model.NewBoolVar(f"termove_{v}_{k}_{a}")
                    model.Add(succ[v][k] == m + a).OnlyEnforceIf(b)
                    model.Add(succ[v][k] != m + a).OnlyEnforceIf(b.Not())
                    model.Add(util[i][a] >= 2).OnlyEnforceIf(b)
                    model.Add(util[i][a] <= T - 1).OnlyEnforceIf(b)
        # NoDE: level = distance-to-terminal witness in underlying graph
        level = [model.NewIntVar(1, m, f"level_{v}") for v in range(m)]
        for v in range(m):
            opts = []
            for k in range(2):
                # succ terminal
                bt = model.NewBoolVar(f"de_term_{v}_{k}")
                model.Add(succ[v][k] >= m).OnlyEnforceIf(bt)
                model.Add(succ[v][k] < m).OnlyEnforceIf(bt.Not())
                model.Add(level[v] == 1).OnlyEnforceIf(bt)
                opts.append(bt)
                for w in range(m):
                    bw = model.NewBoolVar(f"de_{v}_{k}_{w}")
                    model.Add(succ[v][k] == w).OnlyEnforceIf(bw)
                    model.Add(succ[v][k] != w).OnlyEnforceIf(bw.Not())
                    # bw only counts as witness if we select it; use separate sel
                    sel = model.NewBoolVar(f"desel_{v}_{k}_{w}")
                    model.AddImplication(sel, bw)
                    model.Add(level[w] < level[v]).OnlyEnforceIf(sel)
                    opts.append(sel)
            model.Add(sum(opts) >= 1)
    situations = list(itertools.product([0, 1], repeat=m))
    outcome = {}
    visited = {}  # (sigma_idx, v) bool-ish via equality reification only if needed
    for si, sigma in enumerate(situations):
        # chosen successor per vertex: positions use succ[v][sigma[v]], terminals self-loop
        chosen = [succ[v][sigma[v]] for v in range(m)] + [model.NewConstant(m + a) for a in range(T)]
        pos = [model.NewConstant(0)]
        for t in range(m + 1):
            nxt = model.NewIntVar(0, V - 1, f"pos_{si}_{t+1}")
            model.AddElement(pos[-1], chosen, nxt)
            pos.append(nxt)
        # outcome: terminal index if final pos is terminal else T (infinity).
        # After m+1 steps, if a terminal is ever reached we are parked there;
        # if not, we are in a cycle among m positions.
        out = model.NewIntVar(0, T, f"out_{si}")
        # out = pos[-1]-m if pos[-1]>=m else T
        is_term = model.NewBoolVar(f"isterm_{si}")
        model.Add(pos[-1] >= m).OnlyEnforceIf(is_term)
        model.Add(pos[-1] < m).OnlyEnforceIf(is_term.Not())
        model.Add(out == pos[-1] - m).OnlyEnforceIf(is_term)
        model.Add(out == T).OnlyEnforceIf(is_term.Not())
        outcome[si] = out
        if require_all_positions:
            for v in range(m):
                hits = []
                for t, p in enumerate(pos):
                    h = model.NewBoolVar(f"vis_{si}_{v}_{t}")
                    model.Add(p == v).OnlyEnforceIf(h)
                    model.Add(p != v).OnlyEnforceIf(h.Not())
                    hits.append(h)
                visited[(si, v)] = hits
    # utility of outcome per situation per player
    U = {}
    for si in range(len(situations)):
        for i in range(n):
            u = model.NewIntVar(0, T, f"U_{si}_{i}")
            model.AddElement(outcome[si], util[i], u)
            U[(si, i)] = u
    # NE-free: witness deviation per situation
    ne_vars = []
    pos_of_player = [[v for v in range(m) if owners[v] == i] for i in range(n)]
    for si, sigma in enumerate(situations):
        witnesses = []
        for i in range(n):
            for alt in itertools.product([0, 1], repeat=len(pos_of_player[i])):
                dev = list(sigma)
                for v, b in zip(pos_of_player[i], alt):
                    dev[v] = b
                if tuple(dev) == sigma:
                    continue
                di = situations.index(tuple(dev))
                w = model.NewBoolVar(f"wit_{si}_{i}_{di}")
                model.Add(U[(di, i)] >= U[(si, i)] + 1).OnlyEnforceIf(w)
                model.Add(U[(di, i)] <= U[(si, i)]).OnlyEnforceIf(w.Not())
                witnesses.append(w)
        isne = model.NewBoolVar(f"isne_{si}")
        model.Add(sum(witnesses) == 0).OnlyEnforceIf(isne)
        model.Add(sum(witnesses) >= 1).OnlyEnforceIf(isne.Not())
        ne_vars.append(isne)
    if require_terminals is None:
        require_terminals = list(range(T)) if require_all_terminals else []
    if require_terminals is not None:
        for a in require_terminals:
            hits = []
            for si in range(len(situations)):
                h = model.NewBoolVar(f"termhit_{a}_{si}")
                model.Add(outcome[si] == a).OnlyEnforceIf(h)
                model.Add(outcome[si] != a).OnlyEnforceIf(h.Not())
                hits.append(h)
            model.Add(sum(hits) >= 1)
    if require_all_positions:
        for v in range(m):
            model.Add(sum(h for si in range(len(situations)) for h in visited[(si, v)]) >= 1)
    if ne_cap is not None:
        model.Add(sum(ne_vars) <= ne_cap)
    if hint:
        for v in range(m):
            for k in range(2):
                model.AddHint(succ[v][k], hint['succ'][v][k])
        for i in range(n):
            for a in range(T):
                model.AddHint(util[i][a], hint['util'][i][a])
    if symmetry:
        # slot1 >= slot0 already via slot0<m? add succ[v][0]<=succ[v][1] when slot1 nonterminal handled generally:
        for v in range(m):
            model.Add(succ[v][0] <= succ[v][1])
    model.Minimize(sum(ne_vars))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = workers
    solver.parameters.random_seed = seed
    # solver.parameters.log_search_progress = True
    t0 = time.time()
    status = solver.Solve(model)
    dt = time.time() - t0
    res = {"objective_NE": (solver.ObjectiveValue() if status in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None), "bound": (solver.BestObjectiveBound() if status != cp_model.UNKNOWN else None), "m": m, "owners": owners, "T": T, "status": solver.StatusName(status),
           "seconds": round(dt, 2), "require_all_terminals": require_all_terminals,
           "require_all_positions": require_all_positions, "distinct_moves": distinct_moves,
           "require_terminals": require_terminals, "ne_cap": ne_cap,
           "symmetry": symmetry, "structural": structural,
           "seed": seed, "workers": workers, "time_limit": time_limit}
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        res["succ"] = [[int(solver.Value(succ[v][k])) for k in range(2)] for v in range(m)]
        res["util"] = [[int(solver.Value(util[i][a])) for a in range(T)] for i in range(n)]
        res["outcomes"] = [int(solver.Value(outcome[si])) for si in range(len(situations))]
    return res

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--owners", default="0,0,1,1,2,2")
    ap.add_argument("--terminals", type=int, default=4)
    ap.add_argument("--time", type=int, default=300)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--no-all-terminals", action="store_true")
    ap.add_argument("--all-positions", action="store_true")
    ap.add_argument("--distinct-moves", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--require-terminals", default=None)
    ap.add_argument("--no-structural", action="store_true")
    ap.add_argument("--ne-cap", type=int, default=None)
    ap.add_argument("--hint", default=None)
    ap.add_argument("--symmetry", action="store_true")
    a = ap.parse_args()
    owners = [int(x) for x in a.owners.split(",")]
    res = build(len(owners), owners, a.terminals,
                require_all_terminals=not a.no_all_terminals,
                require_terminals=([int(x) for x in a.require_terminals.split(",")] if a.require_terminals else (list(range(a.terminals)) if not a.no_all_terminals else [])),
                structural=not a.no_structural, ne_cap=a.ne_cap,
                hint=(json.load(open(a.hint)) if a.hint else None), symmetry=a.symmetry,
                require_all_positions=a.all_positions,
                distinct_moves=a.distinct_moves,
                time_limit=a.time, workers=a.workers, seed=a.seed)
    print(json.dumps(res, indent=1))
    if a.out:
        with open(a.out, "w") as f:
            json.dump(res, f, indent=1)
