# Reproducing the results

Requirements: Python 3.12+. Use a virtual environment (system `pip`
may be externally managed):

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

(OR-Tools for CP-SAT; PySAT for CaDiCaL/Glucose; Z3 optional.)
Commands below assume the venv is activated, so `python3` is the venv
interpreter. §1 needs no solver and runs on bare Python 3.

## 1. Verify the extremal witnesses (seconds, no solver)

```bash
python3 code/check_class.py witnesses/cpmin_m5.json \
  witnesses/cpmin_m5_311.json witnesses/cpmin_m6.json witnesses/clean_311.json
```

Expected: no `class_errors`, terminals `[0,1,2,3]` realized,
`NE_count` 1, 3, 1, 3 respectively (labelled-situation counting).

## 2. Independent SAT lower bounds, m=5 (different encoding + engine)

```bash
cd code
python3 sat_joint.py 0,0,1,1,2 0     # expect "sat": false  (min #NE >= 1)
python3 sat_joint.py 0,0,1,1,2 1     # expect "sat": true, NE_count_model 1
python3 sat_joint.py 0,0,0,1,2 2     # expect "sat": false  (min #NE >= 3)
python3 sat_joint.py 0,0,0,1,2 2 quotient   # expect "sat": false
python3 sat_joint.py 0,0,0,1,2 3     # expect "sat": true, NE_count_model 3
```

The regenerated CNF sha256 must match `certificates/joint_*.json`;
the DIMACS files in `certificates/` can be re-solved with any SAT solver.
Glucose3 second-engine check: `python3 sat_joint.py 0,0,1,1,2 0 glucose`
(expect `"sat": false`, same sha256). Export DIMACS yourself:
`python3 sat_joint.py 0,0,1,1,2 0 export > /tmp/joint_221_K0.cnf`
(sha256 must match the certificate; hash stability assumes the pinned
PySAT `CardEnc` encoding — solver result, not hash, is the invariant).

Solver-free exhaustive m=5 check (no dependencies, seconds; added in
final independent review — enumerates slot-symmetry representatives and
all 576 utility profiles):

```bash
cc -O2 -o /tmp/exhaustive_m5 code/exhaustive_m5.c
/tmp/exhaustive_m5 00112 0   # NO counterexample NE<=0 (2/2/1)
/tmp/exhaustive_m5 00012 2   # NO counterexample NE<=2 (3/1/1, labelled+quotient)
```

## 3. Original CP-SAT minimization

```bash
cd code
python3 cp_min.py --owners 0,0,1,1,2 --time 600    # OPTIMAL, objective 1
python3 cp_min.py --owners 0,0,0,1,2 --time 600    # OPTIMAL, objective 3
```

`distinct_moves` defaults to `False` (coincident slots allowed), matching
every certificate. Do not pass `--distinct-moves` for these results.

## 4. Preference enumeration (576 profiles)

```bash
cd code
python3 pref_enum.py 0,0,1,1,2 0   # expect 576 profiles, all INFEASIBLE
python3 pref_enum.py 0,0,0,1,2 2   # expect 576 profiles, all INFEASIBLE
```

(Hours-scale; per-profile cap 120 s, 2 workers.) `code/pref_enum.py`
fixes each of the 24×24 utility profiles for players
1,2 (player 0 normalized) and checks feasibility below the bound.
Logs: `certificates/pref_221_K0.log` (576/576 infeasible for #NE ≤ 0),
`certificates/pref_311_K2.log` (576/576 infeasible for #NE ≤ 2).
This is an independent decomposition but the same CP-SAT engine; the
genuinely independent check is §2.

## 5. Encoding validation

```bash
cd code
python3 validate_positive.py 30  # CLASS-VALID games (witness mutations):
                                 # expect 30 positive trials, 0 fails
python3 validate_encoding.py   # random games vs brute force, expect 0 failures
python3 validate_joint.py      # joint encoding vs brute force, expect 0 failures
```

Note: the two random validators sample games that are almost never
class-valid, so alone they mainly check UNSAT on invalid games;
`validate_positive.py` is the non-vacuous check (encoding SAT at
K = #NE and UNSAT at K-1, labelled and quotient, on brute-force-confirmed
class-valid games).

## 6. m=6, owners 2/2/2 [Computational + Independent]

Witness with 1 NE: `witnesses/cpmin_m6.json` (verify as in §1).
Independent SAT lower bound (Boolean CNF, CaDiCaL; reference run
233.8 s for K=0 — allow several minutes):

```bash
cd code
python3 sat_m6.py 0     # expect "sat": false  (min #NE >= 1)
python3 sat_m6.py 1     # expect "sat": true, NE_count_model 1
```

Regenerated CNF sha256 must match `certificates/m6_222_K*_cadical.json`.
Original CP-SAT `#NE ≤ 0` infeasibility (775.7 s):
`certificates/m6_222_ne0.json`, via `code/cp_variant.py` with
`--ne-cap 0 --symmetry` and a hint from the witness (exact command in
Solver configurations below). Encoding validators (§5) ran at m=5 only;
the encoding is parametric in m.

## Solver configurations

Statuses, bounds and wall times are in certificate JSONs; older CP-SAT
JSONs do not record seed/workers/ne_cap/symmetry (known gap; current
code records them). Exact m=6 CP-SAT command (from repository root):
`python3 code/cp_variant.py --owners 0,0,1,1,2,2 --ne-cap 0 --symmetry
--hint witnesses/cpmin_m6.json --seed 11 --workers 4 --time 1800`
(hint does not affect correctness). Relaxation/split rows in
WRITEUP §3: `code/cp_variant.py` with `--owners` as in the table and
`--no-all-terminals` / `--require-terminals 0` for the two 3/1/1
relaxations (labelled counting, same engine). Reference runs: CP-SAT optima 56 s / 33.8 s,
reproduced 25.5 s / 23.7 s with a second seed; SAT joint UNSAT 19.7 s
(CaDiCaL) / 17.6 s (Glucose3) for 2/2/1 K=0, 61.6 s for 3/1/1 K=2,
78.8 s quotient. Timings are machine-dependent; statuses and hashes are
the reproducible content.
