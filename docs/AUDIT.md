# Catch-22 m=5 audit + independent verification

Labels: **[Proven]** human proof · **[Computational]** exact solver ·
**[Independent]** different solver+encoding · **[Reproduced]**
independently re-derived/checked · **[Unresolved]**.

## Claims audited
- min #NE over S(0,0,1,1,2;4) = 1
- min #NE over S(0,0,0,1,2;4) = 3
Class S exactly as WRITEUP.md §1 (restricted structural class, NOT all
5-position games; all-terminals-realized imposed).

## Phase 1 audit findings
1. Definitions consistent across cp_min.py, pref_enum.py, z3_check.py,
   check_class.py, and new sat_verify.py. [By inspection]
2. p0 normalization WLOG: renaming terminals; all class restrictions are
   terminal-symmetric except via utilities. Valid. [Proven]
3. Slot symmetry succ0<=succ1 (pref_enum, sat_verify; absent in cp_min):
   if slot1 terminal, succ0<m<=succ1 automatic; if both nonterminal,
   swapping slots relabels situations (bit flip), preserving class and
   NE count. Valid. [Proven]
4. Reachability: cp_min/pref_enum level-witness and z3 level encoding
   sound+complete (decreasing chain ends at level-1 node forced to have
   terminal move; distance assignment complete). sat_verify stratified
   reach[v][d] defined only from reach[*][d-1], exact by induction.
   [Proven]
5. Outcome: m+1 steps, terminals self-loop; nonterminal after m+1 steps
   implies cycle, outcome infinity. Sufficient. [Proven]
6. NE reification exact both directions in cp_min/pref_enum; sat_verify
   NE->no-improvement clauses + not-NE->witness clauses force NE var =
   true NE indicator. [Proven; also validated empirically below]
7. 576 enumeration: 24 perms player1 x 24 player2, code asserts in new
   runner (unique profiles). Original pref_enum logs are aggregate-only
   (counts per 48) — no per-profile records preserved. Superseded by the
   joint encoding below (all profiles via utility variables).
8. Z3 unknown at 900s is not evidence; WRITEUP correctly does not count it.
9. Witnesses verified by check_class.py rerun in this audit: cpmin_m5
   NE=1, cpmin_m5_311 NE=3, repro witnesses NE=1/3, no class errors,
   all terminals + infinity realized. Outcome distributions match
   WRITEUP. [Reproduced]
10. Definition-dependence: unreached-position choices counting distinct
    is standard; coincident-slot flips counting distinct is a labelled-
    slot encoding convention (standard edge-strategy count = quotient).
    Headline minima hold under both; see README.

## Phase 2 independent verification (new)
- Encoding: pure Boolean CNF, one-hot successors/paths/outcomes,
  stratified reachability, exact NE vars, sequential-counter cardinality.
  Solver: CaDiCaL (PySAT). Different engine AND formulation from CP-SAT
  integer/AddElement model. Code: sat_verify.py.
- Encoding validation: 300 random games (both owner splits), successors
  fixed by assumptions; SAT iff brute-force class conditions hold, and
  model outcomes + NE set match brute force exactly. 0 failures.
  (validate_encoding.py) [Independent]
- Sanity: profile of 2/2/1 witness, K=0 UNSAT (3.7s), K=1 SAT with
  NE_count_model=1. 3/1/1 witness profile K=2 UNSAT CaDiCaL 22.6s and
  Glucose3 119.7s (second engine agreement on that profile).
- Per-profile enumeration started but superseded by joint encoding below
  (26/576 profiles UNSAT before stop, partial log not retained in repo; joint
  encoding covers all profiles via utility variables, faster).
- **Joint encoding** (sat_joint.py, utilities as one-hot variables,
  threshold G vars): CaDiCaL UNSAT for 2/2/1 K=0 (19.7s), 3/1/1 K=2
  (61.6s). Glucose3 independently UNSAT 2/2/1 K=0 (17.6s, identical CNF
  sha256). Sanity SAT: 2/2/1 K=1 (NE=1), 3/1/1 K=3 (NE=3, witness
  brute-verified). [Independent]
- Joint encoding validation: 80 random games incl. coincident slots,
  fixed succ+utils, labelled and quotient counts: SAT iff class holds,
  K-1 UNSAT. 0 failures. (validate_joint.py) [Independent]
- **Coincident-slot quotient issue** (found by independent reviewer):
  labelled-slot counting could duplicate NE when slots coincide; 3/1/1
  lower bound 3 was definition-sensitive. Quotient encoding (canonical
  rep, coincident bits 0) CaDiCaL UNSAT for 3/1/1 quotient K=2 (78.8s):
  min quotient NE also 3. Theorem robust under both interpretations.
  [Independent]
- distinct_moves hazard fixed in release code: default False in both CP
  files with warning comment; witnesses/certificates all distinct_moves
  false. No DRAT certificates; solver-trust remains.
- Quotient 2/2/1: quotient #NE>=1 follows from labelled >=1 (NE status
  constant on coincident-slot classes); distinct-slot witness gives =1.

## Certificates
Joint DIMACS exported: joint_221_K0.cnf, joint_311_K2.cnf,
joint_311_K2_quotient.cnf; sha256 in matching JSONs, verified against
files. Deterministic regeneration from sat_joint.py. Anyone can re-solve
with any SAT solver. No DRAT proofs retained; UNSAT rests on CaDiCaL +
Glucose agreement (2/2/1) + encoding validation vs brute force.

## Correction (final independent review)
The random-game encoding validators sample games that are almost never
class-valid (0/300 and 0/80 positive trials under their RNG), so alone
they do not validate the positive branch. Superseded by
`code/validate_positive.py`: 30 brute-force-confirmed class-valid games
(witness mutations), encoding SAT at K=#NE and UNSAT at K-1, labelled
and quotient, 0 fails. The m=5 bounds are also confirmed solver-free by
`code/exhaustive_m5.c` exhaustive enumeration. Certificate metadata for
`relax_311_req0.json` and `m6_222_ne0.json` was misleading read alone;
both now carry explicit `_annotation` fields.

## Verdict
min #NE = 1 (2/2/1) and = 3 (3/1/1), labelled and quotient counting:
**[Computational + Independent]** (CP-SAT original + Boolean SAT joint,
two SAT engines on 2/2/1). Not [Proven] solver-free.
