#!/usr/bin/env python3
"""Validate joint SAT encoding vs brute force incl. quotient NE count."""
import itertools, json, random, sys
sys.path.insert(0, ".")
from sat_joint import build_joint
from validate_encoding import brute
from sat_verify import M, T, V
from pysat.solvers import Cadical153

def quotient_count(owners, succ, nes):
    coin = [v for v in range(M) if succ[v][0] == succ[v][1]]
    reps = set()
    sigmas = list(itertools.product([0,1], repeat=M))
    for si in nes:
        sigma = list(sigmas[si])
        for v in coin: sigma[v] = 0
        reps.add(tuple(sigma))
    return len(reps)

if __name__ == "__main__":
    rng = random.Random(777)
    fails = []; trials = 0
    for owners in ([0,0,1,1,2],[0,0,0,1,2]):
        for _ in range(40):
            trials += 1
            utils = [[4,3,2,1]] + [rng.sample([1,2,3,4],4) for _ in range(2)]
            succ = []
            for v in range(M):
                s0 = rng.randrange(M)
                allowed1 = [x for x in range(V) if x < M or 2 <= utils[owners[v]][x-M] <= T-1]
                s1 = rng.choice(allowed1)
                if s1 < s0: s0, s1 = s1, s0
                if rng.random() < 0.3: s1 = s0  # coincident slots
                succ.append([s0, s1])
            ok, outs, nes = brute(owners, utils, succ)
            q = quotient_count(owners, succ, nes)
            for quotient, K in ((False, len(nes)), (True, q)):
                f, S, W, O, NE, sigmas = build_joint(owners, K, quotient)
                assum = [S[v,k,succ[v][k]] for v in range(M) for k in range(2)]
                assum += [W[i,a,utils[i][a]] for i in range(3) for a in range(T)]
                with Cadical153(bootstrap_with=f.clauses) as s:
                    sat = s.solve(assumptions=assum)
                if sat != ok:
                    fails.append({"owners":owners,"utils":utils,"succ":succ,
                                  "quotient":quotient,"K":K,"sat":sat,"ok":ok})
                # K-1 must be UNSAT when class ok and K>=1
                if ok and K >= 1:
                    f2, S2, W2, O2, NE2, _ = build_joint(owners, K-1, quotient)
                    assum2 = [S2[v,k,succ[v][k]] for v in range(M) for k in range(2)]
                    assum2 += [W2[i,a,utils[i][a]] for i in range(3) for a in range(T)]
                    with Cadical153(bootstrap_with=f2.clauses) as s:
                        sat2 = s.solve(assumptions=assum2)
                    if sat2:
                        fails.append({"owners":owners,"utils":utils,"succ":succ,
                                      "quotient":quotient,"Kminus1_sat":True})
    print(json.dumps({"trials":trials,"fails":fails}, indent=1))
