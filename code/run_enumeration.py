#!/usr/bin/env python3
"""Full 576-profile SAT enumeration for one class. Parallel, per-profile
JSONL records (utils, result, seconds, CNF sha256). Deterministic CNF
generation => anyone can regenerate identical CNF from (owners,utils,K)
and re-solve with any SAT solver."""
import itertools, json, sys, time
from multiprocessing import Pool
sys.path.insert(0, ".")
from sat_verify import solve_profile

def job(args):
    owners, K, utils, quotient = args
    r, _ = solve_profile(owners, utils, K, "cadical", quotient=quotient)
    return {"utils": utils, **r}

if __name__ == "__main__":
    owners = [int(x) for x in sys.argv[1].split(",")]
    K = int(sys.argv[2]); out = sys.argv[3]
    quotient = len(sys.argv) > 4 and sys.argv[4] == "quotient"
    perms = list(itertools.permutations(range(1, 5)))
    assert len(perms) == 24 and len(set(perms)) == 24
    profiles = [[[4,3,2,1], list(a), list(b)]
                for a in perms for b in perms]
    assert len(profiles) == 576
    assert len({tuple(map(tuple,p)) for p in profiles}) == 576
    t0 = time.time(); done = 0; sat_count = 0
    with open(out, "w") as fh, Pool(4) as pool:
        for rec in pool.imap_unordered(job, [(owners, K, p, quotient) for p in profiles]):
            fh.write(json.dumps(rec) + "\n"); fh.flush()
            done += 1; sat_count += rec["sat"]
            if done % 48 == 0:
                print(done, "sat", sat_count, round(time.time()-t0,1), flush=True)
    summary = {"owners": owners, "K": K, "profiles": done, "sat": sat_count,
               "unsat": done - sat_count, "seconds": round(time.time()-t0,1),
               "quotient": quotient, "solver": "Cadical153 (PySAT), Boolean CNF encoding sat_verify.py"}
    print(json.dumps(summary))
    with open(out + ".summary.json", "w") as fh:
        json.dump(summary, fh, indent=1)
