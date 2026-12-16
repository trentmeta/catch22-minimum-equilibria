#!/usr/bin/env python3
"""Validate SAT encoding vs brute force: fix random games via assumptions,
SAT iff class conditions hold; if SAT, NE set + outcomes must match brute."""
import itertools, json, random, sys
sys.path.insert(0, ".")
from sat_verify import build, M, T, V
from pysat.solvers import Cadical153
from collections import deque

def brute(owners, utils, succ):
    # class conditions
    ok = True
    for v in range(M):
        if succ[v][0] >= M: ok = False
        for k in range(2):
            if succ[v][k] >= M and not (2 <= utils[owners[v]][succ[v][k]-M] <= T-1):
                ok = False
    rev = [[] for _ in range(V)]
    for v in range(M):
        for k in range(2): rev[succ[v][k]].append(v)
    seen = set(range(M, V)); dq = deque(seen)
    while dq:
        x = dq.popleft()
        for v in rev[x]:
            if v not in seen: seen.add(v); dq.append(v)
    if any(v not in seen for v in range(M)): ok = False
    def outcome(sigma):
        v = 0
        for _ in range(M + 2):
            if v >= M: return v - M
            v = succ[v][sigma[v]]
        return T
    sigmas = list(itertools.product([0,1], repeat=M))
    outs = [outcome(s) for s in sigmas]
    if set(range(T)) - set(outs): ok = False
    def U(i,o): return 0 if o == T else utils[i][o]
    nes = []
    for si, sigma in enumerate(sigmas):
        imp = False
        for i in range(max(owners)+1):
            mine = [v for v in range(M) if owners[v]==i]
            for alt in itertools.product([0,1], repeat=len(mine)):
                dev = list(sigma)
                for v,b in zip(mine,alt): dev[v]=b
                if U(i, outcome(tuple(dev))) > U(i, outs[si]): imp = True
        if not imp: nes.append(si)
    return ok, outs, nes

def trial(rng, owners):
    utils = [[4,3,2,1]] + [rng.sample([1,2,3,4],4) for _ in range(2)]
    succ = []
    for v in range(M):
        s0 = rng.randrange(M)
        allowed1 = [x for x in range(V) if x < M or 2 <= utils[owners[v]][x-M] <= T-1]
        s1 = rng.choice(allowed1)
        if s1 < s0: s0, s1 = s1, s0  # slot symmetry; s0 still <M? if s1<M ok
        succ.append([s0, s1])
    ok, outs, nes = brute(owners, utils, succ)
    f, S, O, NE, sigmas = build(owners, utils, K=32)
    assum = [S[v,k,succ[v][k]] for v in range(M) for k in range(2)]
    with Cadical153(bootstrap_with=f.clauses) as s:
        sat = s.solve(assumptions=assum)
        model = s.get_model() if sat else None
    if sat != ok:
        return {"fail":"sat!=class_ok","sat":sat,"ok":ok,"owners":owners,"utils":utils,"succ":succ}
    if sat:
        pos = {x for x in model if x>0}
        mouts = [next(o for o in range(T+1) if O[si,o] in pos) for si in range(32)]
        mnes = [si for si in range(32) if NE[si] in pos]
        if mouts != outs or mnes != nes:
            return {"fail":"mismatch","owners":owners,"utils":utils,"succ":succ,
                    "brute_outs":outs,"model_outs":mouts,"brute_ne":nes,"model_ne":mnes}
    return None

if __name__ == "__main__":
    rng = random.Random(20261216)
    fails = []
    for owners in ([0,0,1,1,2],[0,0,0,1,2]):
        for t in range(150):
            r = trial(rng, owners)
            if r: fails.append(r)
    print(json.dumps({"trials":300,"fails":fails}, indent=1))
