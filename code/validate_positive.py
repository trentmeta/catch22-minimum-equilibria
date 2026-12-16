#!/usr/bin/env python3
"""Non-vacuous validation of the joint SAT encoding on CLASS-VALID games.

The random validators (validate_encoding.py / validate_joint.py) sample
games that are almost never class-valid, so their positive branch rarely
runs. This validator instead starts from the extremal witnesses and
mutates successors/utilities, keeping only games brute force confirms are
class-valid, then checks: encoding SAT at K = #NE (labelled and quotient)
and UNSAT at K-1. Reports the number of positive trials actually run.
Usage (from code/): python3 validate_positive.py [target_positive_trials]
"""
import itertools, json, random, sys
sys.path.insert(0, ".")
from sat_joint import build_joint
from validate_encoding import brute
from validate_joint import quotient_count
from pysat.solvers import Cadical153

SEEDS = [("../witnesses/cpmin_m5.json", [0,0,1,1,2]),
         ("../witnesses/cpmin_m5_311.json", [0,0,0,1,2]),
         ("../witnesses/clean_311.json", [0,0,0,1,2])]

def load(path):
    d = json.load(open(path))
    return [list(r) for r in d["succ"]], [list(r) for r in d["util"]]

def check(owners, utils, succ):
    # joint encoding imposes slot symmetry succ[v][0] <= succ[v][1] (WLOG
    # for existence); canonicalize the fixed game the same way. Swapping
    # both-nonterminal slots relabels situations, preserving NE counts.
    succ = [sorted(pair) for pair in succ]
    ok, outs, nes = brute(owners, utils, succ)
    if not ok:
        return None
    q = quotient_count(owners, succ, nes)
    M = len(owners); T = 4; fails = []
    for quotient, K in ((False, len(nes)), (True, q)):
        for KK, expect in ((K, True), (K-1, False)):
            if KK < 0:
                continue
            f, S, W, O, NE, sigmas = build_joint(owners, KK, quotient)
            assum = [S[v,k,succ[v][k]] for v in range(M) for k in range(2)]
            assum += [W[i,a,utils[i][a]] for i in range(3) for a in range(T)]
            with Cadical153(bootstrap_with=f.clauses) as s:
                sat = s.solve(assumptions=assum)
            if sat != expect:
                fails.append({"owners":owners,"utils":utils,"succ":succ,
                              "quotient":quotient,"K":KK,"sat":sat,"expect":expect})
    return fails

if __name__ == "__main__":
    target = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    rng = random.Random(20261216)
    positive = 0; attempts = 0; fails = []
    # seed witnesses themselves first (guaranteed positive)
    games = []
    for path, owners in SEEDS:
        succ, utils = load(path); games.append((owners, utils, succ))
    while positive < target and attempts < 20000:
        attempts += 1
        if games:
            owners, utils, succ = games.pop(0)
            utils = [list(r) for r in utils]; succ = [list(r) for r in succ]
        else:
            path, owners = rng.choice(SEEDS)
            succ, utils = load(path)
            for _ in range(rng.randint(1,3)):  # mutate
                if rng.random() < 0.5:
                    v = rng.randrange(5); k = rng.randrange(2)
                    succ[v][k] = rng.randrange(9)
                    if succ[v][0] >= 5: succ[v][0] = rng.randrange(5)
                else:
                    i = rng.randint(1,2); utils[i] = rng.sample([1,2,3,4],4)
        r = check(owners, utils, succ)
        if r is None:
            continue
        positive += 1; fails += r
    print(json.dumps({"positive_class_valid_trials": positive,
                      "attempts": attempts, "fails": fails}, indent=1))
    sys.exit(1 if fails or positive < target else 0)
