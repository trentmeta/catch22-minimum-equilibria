#!/usr/bin/env python3
"""Independent SAT verification of Catch-22 m=5 minima.

Genuinely different from cp_min.py/pref_enum.py (OR-Tools CP-SAT, integer
variables, AddElement): this is a pure Boolean CNF encoding solved with
CaDiCaL / Glucose (PySAT).

Class S(owners, T=4): m=5 positions, owners fixed, 2 slots/position,
slot0 nonterminal, slot1 arbitrary, terminal moves only to owner's
utility-2/3 terminal, terminal reachable from every position, every
terminal realized as some situation's outcome, p0 util normalized
[4,3,2,1], other players' utils fixed per profile (576 = 24*24 profiles),
C0 strict utilities, infinity utility 0. NE = no unilateral deviation
(player changes all own positions) strictly improves own utility.

Encoding:
- S[v][k][x] one-hot successor; slot symmetry succ[v][0] <= succ[v][1]
  (WLOG: if slot1 terminal it exceeds slot0 automatically; if both
  nonterminal, swapping slots relabels situations, preserving NE count).
- Reachability stratified: reach[v][1] <-> has terminal move;
  reach[v][d] <-> reach[v][d-1] OR exists slot k, w<m: succ=w and
  reach[w][d-1]. Require reach[v][m]. Stratified by d, hence exact.
- Path one-hot P[sigma][t][x], t=0..m+1, transitions forced by S.
- Outcome O[sigma][o], o=0..3 terminals, o=4 infinity.
- NE[sigma] exact: NE -> no improving deviation (clauses over outcome
  pairs); not-NE -> some improvement witness c (c -> outcome pair).
- All terminals realized; cardinality sum(NE) <= K (sequential counter).
"""
import itertools, json, sys, time, hashlib
from pysat.solvers import Cadical153, Glucose3
from pysat.card import CardEnc, EncType

M, T = 5, 4
V = M + T

class CNF:
    def __init__(self):
        self.clauses = []
        self.nv = 0
        self.names = {}
    def var(self, name):
        self.nv += 1
        self.names[name] = self.nv
        return self.nv
    def add(self, *lits):
        self.clauses.append(list(lits))
    def exactly_one(self, vs):
        self.add(*vs)
        for a, b in itertools.combinations(vs, 2):
            self.add(-a, -b)
    def dimacs(self):
        lines = [f"p cnf {self.nv} {len(self.clauses)}"]
        lines += [" ".join(map(str, c)) + " 0" for c in self.clauses]
        return "\n".join(lines) + "\n"

def build(owners, utils, K, quotient=False):
    global M, V
    M = len(owners); V = M + T
    n = max(owners) + 1
    f = CNF()
    # successors
    S = {}
    for v in range(M):
        for k in range(2):
            allowed = []
            for x in range(V):
                if k == 0 and x >= M:
                    continue
                if x >= M and not (2 <= utils[owners[v]][x - M] <= T - 1):
                    continue
                allowed.append(x)
            vs = []
            for x in allowed:
                S[v, k, x] = f.var(f"S{v}_{k}_{x}")
                vs.append(S[v, k, x])
            f.exactly_one(vs)
    # slot symmetry succ0 <= succ1
    for v in range(M):
        for x in range(M):
            for y in range(V):
                if y < x and (v, 1, y) in S:
                    f.add(-S[v, 0, x], -S[v, 1, y])
    # reachability
    tmove = {}
    for v in range(M):
        tmove[v] = f.var(f"tmove{v}")
        terms = [S[v, k, x] for k in range(2) for x in range(M, V) if (v, k, x) in S]
        for t in terms:
            f.add(-t, tmove[v])
        f.add(-tmove[v], *terms) if terms else f.add(-tmove[v])
    reach = {}
    for v in range(M):
        for d in range(1, M + 1):
            reach[v, d] = f.var(f"reach{v}_{d}")
    for v in range(M):
        f.add(-reach[v, 1], tmove[v]); f.add(-tmove[v], reach[v, 1])
        for d in range(2, M + 1):
            auxs = []
            for k in range(2):
                for w in range(M):
                    if (v, k, w) not in S:
                        continue
                    a = f.var(f"raux{v}_{d}_{k}_{w}")
                    f.add(-a, S[v, k, w]); f.add(-a, reach[w, d - 1])
                    f.add(-S[v, k, w], -reach[w, d - 1], a)
                    auxs.append(a)
            f.add(-reach[v, d - 1], reach[v, d])
            for a in auxs:
                f.add(-a, reach[v, d])
            f.add(-reach[v, d], reach[v, d - 1], *auxs)
        f.add(reach[v, M])
    # situations, paths, outcomes
    sigmas = list(itertools.product([0, 1], repeat=M))
    O = {}
    for si, sigma in enumerate(sigmas):
        P = []
        for t in range(M + 2):
            vs = [f.var(f"P{si}_{t}_{x}") for x in range(V)]
            f.exactly_one(vs)
            P.append(vs)
        f.add(P[0][0])
        for t in range(M + 1):
            for v in range(M):
                k = sigma[v]
                for x in range(V):
                    if (v, k, x) in S:
                        f.add(-P[t][v], -S[v, k, x], P[t + 1][x])
                    else:
                        f.add(-P[t][v], P[t + 1][x]) if False else None
                # if chosen successor disallowed it cannot occur (S one-hot over allowed)
            for a in range(T):
                f.add(-P[t][M + a], P[t + 1][M + a])
        for o in range(T):
            O[si, o] = f.var(f"O{si}_{o}")
            f.add(-O[si, o], P[M + 1][M + o]); f.add(-P[M + 1][M + o], O[si, o])
        O[si, T] = f.var(f"O{si}_{T}")
        for v in range(M):
            f.add(-P[M + 1][v], O[si, T])
        f.add(-O[si, T], *[P[M + 1][v] for v in range(M)])
        f.exactly_one([O[si, o] for o in range(T + 1)])
    def util(i, o):
        return 0 if o == T else utils[i][o]
    idx = {sg: i for i, sg in enumerate(sigmas)}
    NE = []
    for si, sigma in enumerate(sigmas):
        ne = f.var(f"NE{si}")
        NE.append(ne)
        witnesses = []
        for i in range(n):
            mine = [v for v in range(M) if owners[v] == i]
            for alt in itertools.product([0, 1], repeat=len(mine)):
                dev = list(sigma)
                for v, b in zip(mine, alt):
                    dev[v] = b
                if tuple(dev) == sigma:
                    continue
                di = idx[tuple(dev)]
                for o in range(T + 1):
                    for op in range(T + 1):
                        if util(i, op) > util(i, o):
                            # NE -> not (outcome sigma=o and outcome dev=op)
                            f.add(-ne, -O[si, o], -O[di, op])
                            c = f.var(f"c{si}_{i}_{di}_{o}_{op}")
                            f.add(-c, O[si, o]); f.add(-c, O[di, op])
                            witnesses.append(c)
        # not NE -> some improvement witness
        f.add(ne, *witnesses)
    for a in range(T):
        f.add(*[O[si, a] for si in range(len(sigmas))])
    counted = NE
    if quotient:
        # Count NE modulo coincident slots: canonical rep has bit 0 at every
        # position whose two slots coincide. canon[si] <-> NE[si] and
        # for all v with sigma[v]=1: succ[v][0] != succ[v][1].
        coin = []
        for v in range(M):
            c = f.var(f"coin{v}")
            eqs = []
            for x in range(M):
                if (v, 0, x) in S and (v, 1, x) in S:
                    e = f.var(f"coineq{v}_{x}")
                    f.add(-e, S[v, 0, x]); f.add(-e, S[v, 1, x])
                    f.add(-S[v, 0, x], -S[v, 1, x], e)
                    eqs.append(e)
            for e in eqs:
                f.add(-e, c)
            f.add(-c, *eqs)
            coin.append(c)
        counted = []
        for si, sigma in enumerate(sigmas):
            canon = f.var(f"canon{si}")
            f.add(-canon, NE[si])
            blockers = [coin[v] for v in range(M) if sigma[v] == 1]
            for b in blockers:
                f.add(-canon, -b)
            f.add(-NE[si], canon, *blockers)
            counted.append(canon)
    if K < len(counted):
        enc = CardEnc.atmost(lits=counted, bound=K, top_id=f.nv, encoding=EncType.seqcounter)
        f.clauses.extend(enc.clauses)
        f.nv = max(f.nv, enc.nv)
    return f, S, O, NE, sigmas

def solve_profile(owners, utils, K, solver_name="cadical", quotient=False):
    f, S, O, NE, sigmas = build(owners, utils, K, quotient=quotient)
    Solver = Cadical153 if solver_name == "cadical" else Glucose3
    t0 = time.time()
    with Solver(bootstrap_with=f.clauses) as s:
        sat = s.solve()
        model = s.get_model() if sat else None
    dt = time.time() - t0
    res = {"sat": bool(sat), "seconds": round(dt, 3), "vars": f.nv,
           "clauses": len(f.clauses),
           "cnf_sha256": hashlib.sha256(f.dimacs().encode()).hexdigest()}
    if sat:
        pos = {x for x in model if x > 0}
        succ = []
        for v in range(M):
            row = []
            for k in range(2):
                row.append(next(x for x in range(V) if S.get((v, k, x)) in pos))
            succ.append(row)
        res["succ"] = succ
        res["NE_count_model"] = sum(1 for v in NE if v in pos)
        res["outcomes"] = [next(o for o in range(T + 1) if O[si, o] in pos)
                           for si in range(len(sigmas))]
    return res, f

if __name__ == "__main__":
    owners = [int(x) for x in sys.argv[1].split(",")]
    K = int(sys.argv[2])
    # single test profile: witness utils for the class if given, else identity-ish
    utils = [[4, 3, 2, 1], [2, 1, 4, 3], [2, 1, 3, 4]]
    r, _ = solve_profile(owners, utils, K)
    print(json.dumps(r, indent=1))
