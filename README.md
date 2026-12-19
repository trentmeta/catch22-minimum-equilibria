# Minimum Nash-equilibrium counts in small terminal DG games (Catch-22 / C0)

## Milestone 2026-12-17

Found independently, priority uncertain, no novelty claim. See docs/MILESTONE-2026-12-17.md C0 open.
##  Update  2026-12-18  -  waves  22-30

C0  still  open,  no  counterexample,  found  independently,  priority  uncertain,  no  novelty  claim.  See  `docs/WAVES22-30.md`,  `docs/PRIOR-ART-GATE-WAVES22-30.md`,  `docs/CORRECTIONS-ADDENDUM.md`,  and  `docs/SINK-BOUNDARY-UPDATE.md`.

## Correction and update 2026-12-18 - C3/C4, Kukushkin, a/1/1

C0 still open, no counterexample, found independently, priority
uncertain, no novelty claim. See
`docs/CORRECTION-AND-A11-2026-12-18.md`. In brief: contribution lemmas
(C3)/(C4) in `docs/HUMAN-PROOF-311.md` §2 needed a `V(1,1)=4` qualifier
for their exact counts (unqualified exact counts **[Failed]**; 3/1/1
result unaffected **[Proven]**). Decision-list acyclicity
(`docs/DECISION-LIST.md`) is a direct application of Kukushkin's
simple-game-form theorem (MPRA 11802, 2008; Int. J. Game Theory 40(1),
2011); no novelty claimed for it. Owners (a,1,1), every a >= 2, any
start owner, have exact minimum #NE **3** in class S, distinct-edge
(quotient) counting **[Proven]** — extending 3/1/1 — with labelled-slot
#NE >= 3 **[Proven]** and labelled exact 3 attained for
majority-at-start (every a) and a=2 singleton-start; labelled attaining
examples for singleton start, a > 2 are **[Unresolved]**. The a/1/1
proof came from an external review supplied 2026-12-18 and was audited
here; see the correction doc for attribution. Owner-split threshold:
with >= 2 players owning >= 2 and the start owner owning >= 2 there is
a 1-NE example for every such split **[Proven construction]**; with a
singleton start owner and the others owning >= 2, (1,b,c), there is a
2-NE example for every such split **[Proven construction]**, (1,2,2)
exact min 2 **[Computational]**, general lower bound **[Unresolved]**.

## Audit status 2026-12-19

C0 still open, no counterexample, found independently, priority
uncertain, no novelty claim. Later internal work is under audit and
not published here; the prior-art gate is not clean. See
`docs/AUDIT-STATUS-2026-12-19.md`.

Exact small-class minima for the minimum number of pure stationary Nash
equilibria (NE) in a structural class of terminal deterministic graphical
(DG) games, with independently checked computational lower bounds and
explicit extremal constructions.

Catch-22 proper (C22: unique cyclic outcome, no two players rank it above
two or more terminals) and C0 (terminal: every terminal beats every cyclic
outcome for every player) are distinct conjectures; this work concerns the
terminal/C0 setting. **This does not solve either conjecture.** It does not claim
minima over all games with 5 (or 6) positions — only over the restricted
class `S` defined below.

## Status labels

- **[Proven]** — human mathematical proof in `docs/`.
- **[Computational]** — exact solver result (optimality bound / UNSAT).
- **[Independent]** — verified with a different solver *and* a substantially
  different encoding, not merely a rerun.
- **[Reproduced]** — independently re-derived or brute-force checked.
- **[Candidate] / [Unresolved]** — unconfirmed; do not cite as a result.

## Results

| class | min #NE | status |
|---|---|---|
| `S(0,0,1,1,2; 4)` (owners 2/2/1, m=5) | **1** | [Computational + Independent] |
| `S(0,0,0,1,2; 4)` (owners 3/1/1, m=5) | **3** | [Computational + Independent] |
| `S(0,0,1,1,2,2; 4)` (owners 2/2/2, m=6) | **1** | [Computational + Independent] |

Lower bounds were obtained three ways for m=5: (i) OR-Tools CP-SAT
minimization to optimality, reproduced with a second seed; (ii) preference
enumeration — all 576 utility profiles for players 1,2 (24×24, player 0
normalized) infeasible below the bound; (iii) an independent pure-Boolean
CNF encoding (one-hot successors/paths/outcomes/utilities, stratified
reachability) solved with CaDiCaL, with Glucose3 agreeing on the 2/2/1
bound on the identical CNF. DIMACS certificates are in `certificates/`
(sha256 in the matching JSON). No DRAT proof certificates are retained;
UNSAT therefore rests on solver agreement plus encoding validation against
brute force (see `docs/AUDIT.md`). A Z3 cross-check timed out (`unknown`)
and is **not** counted as evidence. The m=5 bounds are additionally confirmed by a
solver-free exhaustive enumeration (`code/exhaustive_m5.c`, seconds:
all slot-symmetry representatives × 576 utility profiles, no game with
#NE ≤ 0 for 2/2/1 or #NE ≤ 2 for 3/1/1, labelled or quotient), added in
final independent review. Encoding validation on class-valid games:
`code/validate_positive.py` (the random-game validators alone are
near-vacuous, as class-valid games are rare under random sampling).

## Counting convention (important)

#NE counts **labelled slot situations**: a situation is a choice of slot
(0 or 1) at every nonterminal position. Situations differing only at
positions unreached in play count as distinct (standard), and so do
situations differing only by flipping a position whose two slots
coincide. The latter is an encoding convention, not the standard DG
definition: in the standard definition a strategy chooses an outgoing
*edge* at each position, so coincident slots are a single move. The
standard count is therefore the **quotient** count (canonical
representative: coincident-slot bits forced to 0). The headline results
hold under both conventions: quotient minimum is also 3 for 3/1/1
[Computational — quotient variant of the same CNF encoding, CaDiCaL;
`certificates/joint_311_K2_quotient.*`; also confirmed by the solver-free
exhaustive check below]; for 2/2/1 quotient
#NE >= 1 follows from labelled #NE >= 1 (quotient classes are nonempty
sets of labelled situations, and NE status is constant on a class), and
the extremal witness has distinct slots, so quotient minimum is 1.
Secondary minima in `docs/WRITEUP.md` §3 (relaxations/splits) are
**labelled-count only**; their quotient minima are unchecked.

## Definitions

A finite DG game: positions partitioned among players, terminals `T`
(outdegree 0), initial position `v0`, strict preferences over
`T ∪ {∞}`, all infinite plays identified with `∞`. A *situation* `σ`
chooses one outgoing move at every nonterminal position; its outcome is
the terminal reached from `v0`, else `∞`. `σ` is a Nash equilibrium if
no player can strictly improve their own outcome by changing moves at
**all** of their positions simultaneously. *Terminal / C0*: every
terminal beats `∞` for every player. Open conjecture (C0): every
terminal DG game has an NE.

### Class `S(owners, T=4)`

- `m = len(owners)` nonterminal positions `0..m-1`, initial position `0`,
  position `v` owned by `owners[v]`; 4 terminals (indices 0..3, vertices
  `m..m+3`).
- Exactly 2 move slots per position; slot 0 is nonterminal, slot 1
  arbitrary. **Slots may coincide** (outdegree 1 or 2). In the code this
  is `distinct_moves=False`, which is the default in this repository.
  Setting `distinct_moves=True` imposes `succ[v][0] < succ[v][1]`, a
  strictly smaller class that was **not** used for any reported result
  (every CP-SAT certificate JSON records `"distinct_moves": false`).
- Utilities: each player a permutation of `{1,2,3,4}` on terminals, `0`
  on `∞`. Player 0's ranking is normalized to `4,3,2,1` on terminals
  `0,1,2,3` (renaming terminals; WLOG).
- No terminal move to the owner's best or worst terminal (terminal moves
  only to the owner's utility-2 or utility-3 terminal); hence at most one
  terminal move per position.
- A terminal is reachable (directed path) from every position.
- Every terminal is the outcome of at least one situation
  ("all terminals realized" — an imposed restriction; relaxing it changes
  the 3/1/1 minimum, see `docs/WRITEUP.md` §3).

These restrictions are *motivated by* — not implied by — the 2025
minimal-counterexample lemmas, which are proved there for |T|=3 (and
NoDummy there requires outdegree >= 2, opposite to coincident slots
here). Outdegree <= 2, at most one terminal move, and all-terminals-
realized are imposed by us. The minima are minima over `S` only.

## Why 1 vs 3 (summary)

[Proven] Terminal-edge budget: in 3/1/1 with all terminals realized, the
majority player cannot supply moves to their best (0) or worst (3)
terminal; the two singletons' two terminal moves are forced to be exactly
0 and 3, and the majority player must cover both middle terminals 1,2.
In 2/2/1 a spare non-majority terminal move can cover one middle, so the
majority player covers only one. Slice-value lemmas then prove #NE ≥ 3
by hand in two of four cases; the remaining cases and the full lower
bound are [Computational]. Full account: `docs/STRUCTURE.md`,
`docs/independent-review.md`. No solver-free proof of the full bounds is
claimed.

## Repository layout

- `docs/WRITEUP.md` — definitions, theorems, evidence, prior art, limits.
- `docs/AUDIT.md` — Phase-1 audit + independent SAT verification.
- `docs/STRUCTURE.md`, `docs/independent-review.md` — structural analysis.
- `docs/ERRATUM-disarming.md` — correction: disarming lemma L3 is false;
  dependent claims withdrawn as unproved; headline minima unaffected.
- `code/` — CP-SAT search (`cp_min.py`, `cp_variant.py`), independent
  Boolean SAT encoding (`sat_verify.py`, `sat_joint.py`), brute-force
  checkers (`check_class.py`, `verify_independent.py`), preference
  enumeration (`pref_enum.py`, `run_enumeration.py`), m=6 SAT entry point
  (`sat_m6.py`), Z3 attempt (`z3_check.py`), encoding validators
  (`validate_positive.py`, `validate_encoding.py`, `validate_joint.py`),
  solver-free exhaustive m=5 checker (`exhaustive_m5.c`), structural sampling/
  analysis (`sample_optima.py`, `analyze.py`).
- `witnesses/` — extremal games attaining the bounds.
- `certificates/` — solver outputs, DIMACS CNFs with sha256, enumeration
  logs, relaxation/split experiments.
- `REPRODUCE.md` — exact commands and expected outputs.

## Prior art

- Kukushkin 2008/2011, simple game forms have the finite improvement
  property; decision-list acyclicity is a direct application, not new:
  MPRA Paper No. 11802, printed p. 10, eq. (3.2), Theorem 3.3;
  Int. J. Game Theory 40(1), 2011, 147-177,
  doi:10.1007/s00182-010-0231-0. See
  `docs/CORRECTION-AND-A11-2026-12-18.md` §2. Boros et al. 2012
  cycle-with-exit examples are uniform (all initial positions), lazy,
  best-response dynamics, separate from unrestricted improvements at a
  fixed initial position.
- Gurvich 2021, Catch 22 formulation: https://arxiv.org/abs/2111.06278
- Butyrin–Gurvich–Lutsenko–Naumova–Peskin 2024, multistage Catch-22
  disproved; unique-cyclic and C0 open: https://arxiv.org/abs/2406.14587
- Boros–Gurvich–Makino 2025, play-once NE; terminal |T| ≤ 3 NE; |T| ≥ 4
  open: https://arxiv.org/pdf/2503.17387

Existence theorems already pin minimum NE counts at 1 for several
restricted classes (e.g. 2-person, play-once, terminal |T| ≤ 3, and
edge-symmetric terminal games: Boros–Gurvich 2003;
Boros–Franciosa–Gurvich–Vyalyi 2024, https://arxiv.org/abs/2202.11554),
and NE-free examples pin the minimum at 0 for non-terminal classes
(Boros–Gurvich–Milanič–Oudalov–Vičić 2018; Gurvich–Oudalov 2014,
https://arxiv.org/abs/1411.0349). No exact match was found in the sources checked (arXiv and web search,
2026-12-16 to 2026-12-19; see `docs/PRIOR-ART-GATE.md`,
`docs/PRIOR-ART-GATE-WAVES22-30.md`, and
`docs/AUDIT-STATUS-2026-12-19.md`) for an exact minimum NE count
greater than 1, exact minima over a restricted class of terminal
games with |T| = 4, or the majority-control/terminal-realization
effect in §"Why 1 vs 3". Class `S` is a bespoke restriction, so the
minima are minima over `S` only. The prior-art gate is not clean:
absence in indexed sources is not proof of novelty, priority is
uncertain, and no novelty or first claim is made.

m=6 (2/2/2) lower bound: CP-SAT `#NE <= 0` INFEASIBLE (775.7 s, capped +
slot symmetry + hint; hint does not affect correctness) and independently
reproduced with the Boolean CNF encoding, CaDiCaL UNSAT for K=0 in
233.8 s (`certificates/m6_222_K0_cadical.*`, 16,802 vars / 89,338 clauses);
K=1 SAT witness brute-verified NE=1. Encoding validators ran at m=5 only;
the encoding is parametric in m. Quotient minimum is also 1.

## Limitations

- Human proof status: the a/1/1 lower bound #NE >= 3 (every a >= 2,
  any start owner, distinct-edge; labelled >= 3) is **[Proven]** in
  `docs/CORRECTION-AND-A11-2026-12-18.md` §3, which includes 3/1/1;
  the min-1 lower bounds (2/2/1, 2/2/2) remain [Computational], also
  confirmed at m=5 by solver-free exhaustive enumeration. No complete
  human proof of the min-1 bounds is claimed. The m=5 bounds are also confirmed by
  solver-free exhaustive enumeration.
- No DRAT certificates; UNSAT rests on two SAT engines (2/2/1), one SAT
  engine plus CP-SAT and preference enumeration (3/1/1), and encoding
  validation against brute force.
- Minima are over class `S` only.
- Other m=6 owner splits are [Unresolved].

## License

Code is licensed under the MIT License (`LICENSE`).
Research documents and written materials are licensed under CC BY 4.0
(`LICENSE-docs`).

This project was developed with AI assistance (Muse, and an external
AI review supplied 2026-12-18 for the (a,1,1) proof and the C3/C4 and
Kukushkin corrections; see `docs/CORRECTION-AND-A11-2026-12-18.md`).
AI output is not external peer review. Results carry the status
labels above; [Unresolved] items are not claimed.
