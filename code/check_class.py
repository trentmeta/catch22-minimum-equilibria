#!/usr/bin/env python3
"""Verify a game JSON belongs to class S(owners,T) and count NE from scratch.
Independent of cp_min.py / z3_check.py (plain enumeration)."""
import itertools, json, sys
from collections import deque

def check(g):
    owners, T, succ, util = g["owners"], g["T"], g["succ"], g["util"]
    m, n = len(owners), max(owners) + 1
    errs = []
    if util[0] != [T - a for a in range(T)]:
        errs.append("p0 preference not normalized")
    for i in range(n):
        if sorted(util[i]) != list(range(1, T + 1)):
            errs.append(f"util[{i}] not permutation 1..T (C0/strict)")
    for v in range(m):
        if not (0 <= succ[v][0] < m):
            errs.append(f"slot0 of {v} terminal/out of range")
        if not (0 <= succ[v][1] < m + T):
            errs.append(f"slot1 of {v} out of range")
        for k in range(2):
            if succ[v][k] >= m:
                a = succ[v][k] - m
                if not (2 <= util[owners[v]][a] <= T - 1):
                    errs.append(f"terminal move {v}->{a} to owner best/worst")
    # terminal reachable from every position (BFS on reversed graph)
    rev = [[] for _ in range(m + T)]
    for v in range(m):
        for k in range(2):
            rev[succ[v][k]].append(v)
    seen = set(range(m, m + T)); dq = deque(seen)
    while dq:
        x = dq.popleft()
        for v in rev[x]:
            if v not in seen:
                seen.add(v); dq.append(v)
    if any(v not in seen for v in range(m)):
        errs.append("some position cannot reach a terminal")
    def outcome(sigma):
        v = 0
        for _ in range(m + 2):
            if v >= m:
                return v - m
            v = succ[v][sigma[v]]
        return T
    def U(i, o):
        return 0 if o == T else util[i][o]
    nes, outs = [], set()
    for sigma in itertools.product([0, 1], repeat=m):
        o = outcome(sigma); outs.add(o)
        improved = False
        for i in range(n):
            mine = [v for v in range(m) if owners[v] == i]
            for alt in itertools.product([0, 1], repeat=len(mine)):
                dev = list(sigma)
                for v, b in zip(mine, alt):
                    dev[v] = b
                if U(i, outcome(tuple(dev))) > U(i, o):
                    improved = True
        if not improved:
            nes.append((list(sigma), o))
    return {"owners": owners, "class_errors": errs,
            "note": "class_errors covers structural conditions only; all-terminals-realized is reported separately below, not enforced",
            "terminals_realized": sorted(o for o in outs if o < T),
            "infinity_realized": T in outs,
            "NE_count": len(nes), "NEs": nes}

if __name__ == "__main__":
    for f in sys.argv[1:]:
        print(f, json.dumps(check(json.load(open(f)))))
