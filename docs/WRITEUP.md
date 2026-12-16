# Minimum Nash-equilibrium counts in small terminal DG games (Catch-22 / C0)

Status labels used throughout: **[Proven]** human mathematical proof ·
**[Computational]** exact solver result with optimality bound ·
**[Independent]** verified with a different solver and a substantially
different encoding · **[Reproduced]** independently re-derived/checked ·
**[Candidate]** / **[Unresolved]** unconfirmed; do not cite as a result.

This note does **not** solve the Catch-22 / C0 conjecture. It formalizes two
exact small-class minima found by CP-SAT synthesis, isolates the constraint
responsible for their difference, and records the m=6 status honestly.

## 1. Definitions

A finite deterministic graphical (DG) game: positions partitioned among
players, terminals `T` (outdegree 0), initial position `v0`, strict
preferences over `T ∪ {∞}`, all infinite plays identified with `∞`.
Pure stationary strategies: a *situation* `σ` chooses one outgoing move at
every nonterminal position. Outcome = terminal reached from `v0`, else `∞`.
`σ` is a Nash equilibrium (NE) if no player can strictly improve their own
outcome by changing moves at **all** of their positions simultaneously.
*Terminal / C0*: every terminal beats `∞` for every player.
Open conjecture (C0): every terminal DG game has an NE.

### The exact class S(owners, T=4) studied here

The reported minima are minima over this structural class — **not** over all
DG games with 5 positions. A game in `S(owners,4)` has:

- `m = len(owners)` nonterminal positions `0..m-1`, initial position `0`,
  position `v` owned by `owners[v]`; 4 terminals `m..m+3` (indices 0..3).
- Exactly 2 move slots per position; slot 0 is nonterminal, slot 1 arbitrary
  (slots may coincide: outdegree 1 or 2).
- Utilities: each player a permutation of `{1,2,3,4}` on terminals, `0` on
  `∞` (C0 + strict). Player 0's ranking normalized to `4,3,2,1` on terminals
  `0,1,2,3` (renaming terminals — WLOG, no loss).
- No terminal move to the owner's best or worst terminal (terminal moves go
  only to owner's utility-2 or utility-3 terminal).
- A terminal is reachable (directed path) from every position.
- Every terminal is the outcome of at least one situation
  ("all terminals realized"; relaxed in §3).

Provenance of the restrictions: *motivated by*, not implied by, the 2025
minimal-counterexample lemmas, which are proved there for |T|=3 (NoDummy
there requires outdegree >= 2, opposite to coincident slots here).
Outdegree <= 2, at most one terminal move, and all-terminals-realized are
imposed by us. The minima below do not equal minima over all 5-position
games, and we do not claim that. "All terminals realized" is an imposed
restriction, and §3 shows it drives the 1-vs-3 difference.

Counting convention: #NE counts labelled slot situations (coincident-slot
flips and unreached-position choices count as distinct). The standard
edge-strategy (quotient) minima are the same for both headline classes;
see README. Secondary minima in §3 are labelled-count only.

## 2. Theorems (computational, reproduced)

**Theorem A [Computational + Independent].** `min #NE` over `S(0,0,1,1,2; 4)`
is **1**.

**Theorem B [Computational + Independent].** `min #NE` over `S(0,0,0,1,2; 4)`
is **3**.

Evidence:
- Original CP-SAT (OR-Tools) minimization: OPTIMAL, objective = bound = 1
  (56 s) and 3 (33.8 s in witness JSON). Witnesses `../witnesses/cpmin_m5.json`,
  `../witnesses/cpmin_m5_311.json`.
- Reproduction with different seed/workers: OPTIMAL 1 (25.5 s,
  `repro_221.json`, different witness) and OPTIMAL 3 (23.7 s,
  `repro_311.json`, different witness).
- Witness validity + NE counts confirmed by two independent brute-force
  checkers sharing no code with the search (`../code/verify_independent.py`,
  `../code/check_class.py`): all class conditions hold, all 4 terminals and `∞`
  realized, NE counts exactly 1 and 3.
- Independent Boolean CNF encoding (one-hot successors/paths/outcomes/
  utilities, stratified reachability; `../code/sat_joint.py`) solved with
  CaDiCaL: UNSAT for 2/2/1 at K=0 and 3/1/1 at K=2 (labelled and quotient
  counting), Glucose3 agreeing on 2/2/1 on the identical CNF; DIMACS
  certificates with sha256 in `../certificates/`; encoding validated
  against brute force on class-valid games (`validate_positive.py`,
  30 positive trials, 0 fails; random-game validators alone are
  near-vacuous — see `AUDIT.md` correction). Solver-free exhaustive
  enumeration (`../code/exhaustive_m5.c`) independently confirms both
  m=5 bounds in seconds.
- Independent-solver optimality check (Z3 5.5, separate formulation,
  `z3_check.py`): feasibility of `#NE ≤ 0` (2/2/1) and `#NE ≤ 2` (3/1/1)
  both returned **unknown** at 900 s timeout (`z3_221_K0.json`,
  `z3_311_K2.json`) — Z3 does not verify optimality here, and we do not
  count it as evidence. A preference-enumeration cross-check
  (`pref_enum.py`: all 576 utility profiles for players 1,2, utilities
  fixed, `#NE ≤ 2` feasibility per profile for 3/1/1 and `#NE ≤ 0` for
  2/2/1, slot-order symmetry) completed
  for 3/1/1: **all 576 profiles INFEASIBLE** in 1377.6 s
  (`pref_311_K2.log`) — an independent-decomposition confirmation that no
  game in S(0,0,0,1,2;4) has #NE ≤ 2. The analogous 2/2/1 check also
  completed: **all 576 profiles INFEASIBLE for #NE ≤ 0** in 487.4 s
  (`pref_221_K0.log`), confirming min #NE over S(0,0,1,1,2;4) ≥ 1 by the
  same independent decomposition.

Explicit extremal games (succ = [slot0, slot1] per position, terminals
5..8 = indices 0..3; util per player on terminals 0..3):

2/2/1, owners `0,0,1,1,2`: succ `[[4,2],[3,6],[3,5],[1,8],[1,7]]`,
util `[[4,3,2,1],[2,1,4,3],[2,1,3,4]]`. Unique NE `σ=01011`, outcome
terminal 2. Outcome distribution over 32 situations: terminals
0,1,2,3 → 8,6,8,6; `∞` → 4.

3/1/1, owners `0,0,0,1,2`: succ `[[1,7],[2,4],[4,6],[2,5],[3,8]]`,
util `[[4,3,2,1],[3,2,4,1],[2,1,4,3]]`. NEs `00100, 00101, 00111`, all
outcome terminal 1. Outcome distribution: 3,5,16,6; `∞` → 2.

## 3. Why 1 vs 3: the driving constraint [Computational]

(Relaxation/split rows below are same-engine CP-SAT optima, labelled
counting only — not independently verified. The structural mechanism is
analysed in `STRUCTURE.md` / `independent-review.md`.)

Relaxation experiments (same solver, one change at a time):

| class | restriction | min #NE | status |
|---|---|---|---|
| 3/1/1 | all terminals realized | 3 | OPTIMAL |
| 3/1/1 | none realized required | 1 | OPTIMAL (68 s) |
| 3/1/1 | only terminal 0 realized | 3 | OPTIMAL (68 s) |
| 2/2/1 | all terminals realized | 1 | OPTIMAL |
| 1,0,0,0,2 (majority player ≠ initial owner) | all | 3 | OPTIMAL |
| 3/2 (`0,0,0,1,1`) | all | 2 | OPTIMAL |
| 4/1 (`0,0,0,0,1`) | all | — | class INFEASIBLE |

So, in the placements tested, the difference is **not** the owner split
per se and not who owns the initial position. It is: *a player
controlling a majority (3 of 5) of positions whose best terminal
(terminal 0) is realized as some situation's outcome forces at least
3 NE in this class* (tested for majority placements `0,0,0,1,2` and
`1,0,0,0,2`; interleaved placements such as `0,1,0,2,0` are untested),
while with maximum control 2 of 5, one NE suffices even with all
terminals realized. The
no-realization 3/1/1 witness (`relax_311_noallterm.json`) realizes only
terminals 1,2,3 — player 0's best terminal never occurs — and has a unique
NE. Requiring terminal 0 alone (terminals 1..3 unrestricted) already
restores the minimum 3 (`relax_311_req0.json`, realizes only terminals
0 and 2).

Intuition [Candidate explanation, not a proof]: terminal 0 cannot be
entered by a move of player 0 (no-best-terminal-move), so realizing it
requires a singleton player to move into player 0's favourite terminal and
that position to be reached. Player 0, controlling 3 positions, has a
large deviation set (8 alternatives per situation) and strictly prefers
terminal 0 to everything; situations realizing terminal 0 are
player-0-optimal, and the singleton players' inability to profitably
deviate from *some* of them appears to propagate to at least three
situations. We do not have a solver-free combinatorial proof of the lower
bound 3; see §5.

## 4. Prior art and novelty

- Gurvich 2021, Catch 22 formulation: https://arxiv.org/abs/2111.06278
- Butyrin–Gurvich–Lutsenko–Naumova–Peskin 2024: multistage Catch-22
  disproved (rank ≤ (1,2,1)); unique-cyclic and C0 remain open:
  https://arxiv.org/abs/2406.14587
- Boros–Gurvich–Makino 2025: play-once games always have NE; terminal games
  with |T| ≤ 3 have NE; |T| ≥ 4 open: https://arxiv.org/pdf/2503.17387
  (Theorem 1 there also gives a *terminal* NE when some terminal is
  reachable from the initial position and |T| ≤ 3.)
- Known NE-free DG games (3 players, 7 positions, 3 terminals + unique
  cycle; 4 players) are non-terminal (some cyclic outcome beats a terminal),
  so they do not touch C0.

Existence theorems already give exact minimum 1 for several restricted
classes (2-person and play-once/terminal |T| ≤ 2: Boros–Gurvich 2003;
edge-symmetric terminal: Boros–Franciosa–Gurvich–Vyalyi 2024,
https://arxiv.org/abs/2202.11554), and the NE-free examples above give
exact minimum 0 non-terminally (Boros–Gurvich–Milanič–Oudalov–Vičić
2018; Gurvich–Oudalov 2014, https://arxiv.org/abs/1411.0349). No prior
work found (arXiv/web search, Dec 2026) computing an exact minimum NE
count greater than 1, exact minima over a restricted terminal class with
|T| = 4, or the majority-control/best-terminal-realization phenomenon
above. Class S is bespoke; absence in indexed sources is not proof of
novelty; we claim only "no prior art found".
The m=5 results are small-class exact minima, consistent with — not evidence
for or against — the C0 conjecture in general.

## 5. Limitations / what is not proved

- No solver-free proof of lower bounds 1 (2/2/1) or 3 (3/1/1). Optimality
  rests on exact CP-SAT bounds (second seed), preference enumeration
  (576/576 profiles infeasible each; independent decomposition, same
  engine), and an independent Boolean CNF encoding solved with CaDiCaL
  (Glucose3 agreeing on 2/2/1); see AUDIT.md. The Z3 cross-check timed
  out `unknown` and is not counted as evidence. No DRAT certificates
  (for m=5 the exhaustive enumeration removes solver trust entirely;
  m=6 still rests on CP-SAT + CaDiCaL agreement).
- Minima are over class S only (2 slots, structural restrictions, all
  terminals realized). Games outside S with 5 positions could have fewer
  NE; §3 shows dropping realization alone drops 3/1/1 to 1.
- `∞` realized in all extremal witnesses found, but not required by S.

## 6. m=6, owners 2/2/2: minimum is 1 [Computational + Independent]

A game with exactly 1 NE exists in S(0,0,1,1,2,2;4)
(`../witnesses/cpmin_m6.json`, independently verified: unique NE `011111`,
outcome terminal 2, all terminals + `∞` realized). The earlier CP-SAT
minimization reached objective 1 with bound 0 in 280 s (unresolved then).
A strengthened feasibility run — `#NE ≤ 0`, slot-order symmetry
`succ[v][0] ≤ succ[v][1]`, hint from the 1-NE game, seed 11, 4 workers —
returned **INFEASIBLE in 775.7 s** (`m6_222_ne0.json`). The symmetry is WLOG:
slot 0 is nonterminal; if slot 1 is terminal then `succ[v][0] < m ≤
succ[v][1]` automatically, and if both slots are nonterminal, swapping them
relabels situations (bit flip at `v`) preserving class membership and NE
count. Hence **min #NE over S(0,0,1,1,2,2;4) = 1** [Computational + Independent]:
independently reproduced with the Boolean CNF encoding (CaDiCaL UNSAT
K=0, 233.8 s, certificates/m6_222_K0_cadical.*). Quotient minimum is
also 1 (labelled K=0 infeasibility + distinct-slot witness). Other m=6 splits (3/2/1, 3/1/1/1,
4/1/1) remain [Unresolved].

## 7. Reproducibility

- Search: `../code/cp_min.py` (OR-Tools CP-SAT 9.15), variant with
  relaxation/symmetry/hint flags: `../code/cp_variant.py`.
- Independent encoding/checkers: `../code/sat_joint.py`, `../code/sat_m6.py`,
  `../code/verify_independent.py`, `../code/check_class.py`
  (class membership + NE enumeration), `../code/z3_check.py` (Z3 5.5,
  separate formulation: feasibility of #NE ≤ K; timed out, not evidence).
- Instances/certificates in `../certificates/`: `repro_221.json`,
  `repro_311.json`, `relax_311_noallterm.json`, `relax_311_req0.json`,
  `split_10002.json`, `split_00011.json`, `split_00001.json` (infeasible),
  DIMACS CNFs with sha256; extremal games in `../witnesses/`.
  Exact commands: `../REPRODUCE.md`.
- Solver configs: statuses/bounds/times in certificate JSONs; seeds and
  workers for the original runs are as stated in §2–3 text (older JSONs
  do not record seed/workers/ne_cap/symmetry — a known metadata gap;
  current code records them).

