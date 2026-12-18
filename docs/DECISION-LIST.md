# Catch-22 C0 proof4 track: decision-list acyclicity

Labels: **[Proven]** human proof · **[Computational]** enumeration/SAT,
exact only within stated scope · **[Candidate]** · **[Failed]** ·
**[Unresolved]**. Context: proof3/sink §2.3, §3.2, §4
(binary one-terminal-move claim reduced to decision-list acyclicity,
unresolved there; exhaustive 766,409,520 lists, m≤5 T=4 n≤3 etc., 0 cyclic).

> **Prior-art attribution, added 2026-12-18.** Decision-list acyclicity
> (Theorem 1 below) is a direct application of Kukushkin's theorem
> that every simple game form has the finite improvement property
> (N. S. Kukushkin, "Acyclicity of improvements in finite game forms",
> MPRA Paper No. 11802, 2008, printed p. 10, eq. (3.2) and Theorem 3.3;
> journal version, International Journal of Game Theory 40(1), 2011,
> 147-177, doi:10.1007/s00182-010-0231-0): order each player's full
> bit-vector strategies by their earliest selected exit, all-pass last,
> pointer = terminal of the first selected exit or the fallback; the
> earliest strategy yields the decision-list outcome, so the form is
> simple. No novelty is claimed for decision-list acyclicity; the
> induction proof below is retained as an independent proof. The
> binary one-terminal-move corollary (§3) additionally uses the
> fixed-initial-position continue-orbit reduction. Boros et al. (2012)
> uniform/lazy/best-response cycle examples are a different, uniform
> (all initial positions) dynamics and are kept separate from
> unrestricted improvements at a fixed initial position. See
> `CORRECTION-AND-A11-2026-12-18.md` §2.

## Headline

1. **Decision-list improvement graph is acyclic for all k, n, T, owner
   sequences, exits, final outcome, and preferences. [Proven, Theorem 1]**
   Proof by induction on list length k: delete the states in which item 0
   is selected from a hypothetical cycle; they are isolated, and each
   detour y→z→x through such a state shortcuts to a single improvement
   edge y→x in the sublist (items 1..k−1), giving a closed walk in the
   sublist graph, contradicting the induction hypothesis. No restriction
   to n=2, small T, or owner patterns is needed; shadow-bit resets by the
   deviator are allowed throughout. Consequently every decision list has
   the finite improvement property and a pure Nash equilibrium (a sink of
   the improvement graph), and a potential exists (topological rank /
   longest improvement path), though the natural closed-form potentials
   below fail.
2. **Binary one-terminal-move claim: [Proven]** (Theorem 1 + proof3 §2.3
   orbit reduction, re-derived in §3 below). Every binary DG in which
   every position has a terminal move has an acyclic improvement graph,
   hence a pure NE reached by any maximal improvement path. Arity ≥3
   remains **[Failed/refuted]** by proof3 §2.3's construction, so binary
   is sharp. This settles only the one-terminal subclass; it does not
   settle the general sink-SCC / C0 claim. **[Unresolved]** in general.
3. **Natural explicit potentials [Failed]** (§4): lexicographic suffix
   vector, sum of suffix utilities, outcome utility sum, outcome-only and
   outcome-index potentials all fail on explicit improving moves
   (verified brute force). Explicit potentials do exist for subclasses
   **[Proven, §4]**: single-bit deviations (any owners) and
   contiguous-block owner patterns (full deviations), via lexicographic
   suffix/block vectors. Both are superseded by Theorem 1 for acyclicity.
4. **Computation [Computational, corroborative]** (§5): SAT search for an
   improvement cycle of length exactly L with owners/exits/final/
   preferences/states/deviators all variable (CaDiCaL CNF encoding,
   cross-checked against brute force and an independent Z3 encoding):
   UNSAT for all main cases n=3, T=4, k=3..10, L=3..12 and n=2, T=4,
   k=3..12, L=3..12 — i.e. no cycle of length ≤12 in any decision list of
   length ≤10 (n=3, T=4) resp. ≤12 (n=2, T=4) — plus extra scopes
   (T=2,3,5,6; n=4; L=13,14 at k=6,7). Exhaustive
   `chain_exhaustive.c` (copied unchanged from proof3/sink) on 8 new
   m=6, T=4 owner patterns: 0 cyclic. These are exact within scope and
   consistent with Theorem 1; the theorem does not depend on them.

## 1. Definitions

Decision list: items c_0..c_{k−1}, item i owned by player p_i, exit
terminal t_i; final outcome f (a terminal, or ∞ for a cycling continue
orbit, with utility 0 for every player; the proof only uses that f has
some utility value u_p(f) per player). A situation is a selected set
S ⊆ {0..k−1} (bitstring); outcome is t_{min S} if S≠∅, else f. Player p
controls selection of own items and may change all of them at once.
S→S′ is an improvement edge (deviator p) iff S, S′ agree on items not
owned by p, S≠S′, and u_p(outcome S′) > u_p(outcome S). Preferences are
arbitrary utility functions (strictness/ties irrelevant; only strict
improvement and transitivity of > on reals are used). First-divergence
description (proof3 §2.3): with i = min S (or k if S=∅), an improvement
either selects an earlier own item j<i with t_j better for the deviator
than the current outcome (index drops), or is by p_i deselecting i to
reveal a later/final outcome better for p_i than t_i (index rises);
shadow bits after the first divergence may be reset arbitrarily.

## 2. Theorem 1 [Proven]

**Theorem 1.** For every k≥0, every owner sequence, exits, final
outcome, and utilities, the decision-list improvement graph is acyclic.

*Proof.* Induction on k. k=0: one situation, no edges. Let k≥1, item 0
owned by player q=p_0 with exit t_0, and consider the sublist on items
1..k−1 (same exits, owners, final outcome), acyclic by induction.
Suppose the full graph has a directed cycle C.

Call a situation *selected* if 0∈S, *unselected* otherwise. A selected
situation has outcome t_0 regardless of all other bits, so there is no
improvement edge from a selected situation to a selected situation
(outcome, hence every player's utility, is unchanged). In particular C
is not entirely selected. Delete the selected situations from C; they
are isolated in C (no two consecutive), leaving the unselected
situations w_0,…,w_{r−1} in cyclic order, r≥1. Consecutive w_i, w_{i+1}
(indices mod r) are joined in C either directly, or via exactly one
selected situation z: w_i→z→w_{i+1}. We claim each consecutive pair is
an improvement edge of the sublist (projecting situations by dropping
bit 0; an unselected situation's outcome equals its sublist outcome).

- Direct edge w_i→w_{i+1}: the deviator changes only own items, bit 0
  stays unselected, and the outcome strictly improves for the deviator;
  the same holds in the sublist.
- Detour w_i→z→w_{i+1}: bit 0 changes in both steps, so both deviators
  are q. The first step gives u_q(t_0) > u_q(outcome w_i); the second
  gives u_q(outcome w_{i+1}) > u_q(t_0). Hence
  u_q(outcome w_{i+1}) > u_q(outcome w_i). Moreover w_i and w_{i+1}
  agree on every item not owned by q (each step changes only q's items),
  and both have bit 0 unselected. So w_i→w_{i+1} is a q-improvement edge
  in the sublist. (This is where arbitrary shadow resets are absorbed:
  q may reset own shadow bits in either step; the composite is still a
  single legal q-deviation in the sublist, and it strictly improves q
  because t_0's utility is sandwiched between the two outcomes.)

Thus w_0→w_1→…→w_{r−1}→w_0 is a closed directed walk in the sublist
improvement graph. An acyclic finite graph has no closed directed walk
(a topological order would strictly increase around the walk; r=1 would
be a self-loop improvement, impossible since the outcome is unchanged).
This contradicts the induction hypothesis. ∎

Remarks. (i) The proof uses only that selecting item 0 fixes the outcome
at t_0 independently of the suffix — the caterpillar/one-terminal-child
structure. It does not extend to a general binary tree node whose two
children are both non-terminal, nor to arity ≥3 (proof3 §2.3 refutes
that case). (ii) A potential exists abstractly: Φ(S) = length of the
longest improvement path starting at S (finite by Theorem 1) strictly
decreases along every improvement edge; equivalently any topological
rank. No closed form is claimed. (iii) Every maximal improvement path
ends at a situation with no improving deviation, i.e. a pure NE; path
length ≤ 2^k −1 trivially.

## 3. Corollary: binary one-terminal games [Proven]

**Corollary.** Let a binary terminal DG have a terminal move at every
position. Then its improvement graph is acyclic; in particular it has a
pure NE and the finite improvement property.

*Proof.* (Proof3 §2.3 reduction, restated.) Follow continue moves from
the root: orbit c_0, c_1, … of distinct positions, each c_i with exit
terminal t_i (its terminal move) and continue successor c_{i+1}; the
orbit ends with a continue move to a terminal f, or repeats, in which
case f=∞ (no exit selected ⇒ play loops forever). Off-orbit positions
are never visited and do not affect the outcome. Map each situation to
the selected set S={i : c_i plays its exit move}; the DG outcome equals
the decision-list outcome of S (owners p_i = owner(c_i)). An improvement
edge in the DG maps to an improvement edge of the decision list: the
deviator changes only own positions, so only own orbit items can change
selection; the outcome terminal is the same in both games and strictly
improves for the deviator; and S must change, else the outcome would be
unchanged. Hence a directed cycle in the DG would project to a closed
directed walk in the decision list, impossible by Theorem 1. ∎

Scope note: this is exactly the subclass proof3 left **[Unresolved]**;
combined with proof3's arity-≥3 counterexample, "every position has a
terminal move" forces acyclicity iff arity is binary (for arity ≥3 the
claim is false in general, not merely unproved). Nothing here bears
directly on general binary DGs without a terminal move at some position,
where sink SCCs / C0 remain **[Unresolved]**.

## 4. Explicit potentials: failures and subclass successes

Suffix outcomes: O_i(S) = outcome of the sublist starting at i
(t_{min{j≥i: j∈S}} or f). Note O_0 is the outcome.

**[Failed] Lexicographic suffix potential**
Φ(S) = (u_{p_{k−1}}(O_{k−1}), …, u_{p_0}(O_0)) (last item first), and
likewise the sum Σ_i u_{p_i}(O_i). Counterexample (verify.py):
owners (0,1,0), exits (a,b,c), f=∞, ranks u_0: c>a>b, u_1: a>b>c.
S=(0,1,1) has outcome b; player 0 selects item 0 (a>b for player 0) and
simultaneously deselects shadow item 2 (exit c, player 0's best):
S′=(1,1,0), outcome a, a legal improvement. But Φ drops:
(3,2,1)→(0,2,2), and the suffix sum drops 6→4. The shadow reset at the
last item is exactly what breaks the lexicographic argument: components
above the largest changed bit are preserved, but that component itself
(u_{p}(O_{j}) at the largest changed bit j) can drop when the deviator
sacrifices a shadow guard/bait while improving the actual outcome.
Any potential that is a monotone function of the suffix-outcome vector
with last-item priority fails on this move. **[Failed]**

**[Failed] Outcome-only, outcome-index, and outcome-utility-sum
potentials.** Outcomes can cycle along improving moves: owners (2,0,1),
exits (a,a,b), f=c, with u_0: b>a, u_1: c>b, u_2: a>c. Improving path
(0,1,1)→(0,0,1)→(0,0,0)→(1,0,0) has outcomes a→b→c→a and outcome
indices 1→2→3→0 (verify.py). So no function of the outcome terminal
alone, and no function of the outcome index alone, is a potential
(preemption drops the index, deselection raises it; both occur).
Outcome utility sum need not increase: owners (1,0), exits (a,b), f=∞,
u_0: a>b, u_1: b>a; (1,1)→(0,1) by player 1 moves outcome a→b with
utility sum unchanged. **[Failed]**

**[Proven] Single-bit deviations.** If deviations are restricted to
changing exactly one item (the first-divergence item), Φ above is a
strict lexicographic potential for arbitrary owners: a single changed
bit j affects O_i only for i≤j, so components above j are unchanged;
O_j before the move equals the old outcome (j≤ current index) and after
equals the new outcome, so component j, which is the deviator's utility
(p_j is the deviator), strictly increases. Hence the single-bit
improvement graph is acyclic. In particular this covers the case where
each player owns at most one item (full deviations are single-bit).
Corollary for hypothetical cycles in the full graph: at least one move
must change ≥2 bits (a shadow reset), and at least one move must
decrease Φ.

**[Proven] Contiguous-block owners.** If each player owns items in a
single contiguous block (owner sequence partitioned into blocks, one per
player), the block analogue
Φ_blocks(S) = (u_{owner(B)}(O_{first(B)})) over blocks B, last block
first, is a strict potential for full deviations: an improving deviator's
block B is at or before the first selected block (later blocks cannot
affect the outcome); O_{first(B)} before equals the old outcome (B
passing before the first selected block, or B itself first selected) and
after equals the new outcome (B selects an exit, or passes to reveal the
new outcome); suffix outcomes from later blocks are unchanged since the
deviator owns only B's items. Hence acyclic. A hypothetical cycle would
require some player to own items in ≥2 separated blocks
(interleaving p…q…p), as in the Φ counterexample (0,1,0).

These subclass potentials are now of diagnostic value only: Theorem 1
needs neither restriction. They explain why proof3's search found no
cycle even in interleaved patterns, and where a direct potential proof
gets stuck (shadow resets), which the induction/shortcut argument
circumvents by composing two q-moves around a selected item 0.

## 5. Computation [Computational]

Purpose: independent corroboration beyond proof3's exhaustive scope
(m≤5, T=4, n≤3 all lists; selected m=6), and a check that no encoding/
definition slip separates the theorem from the searched object. The
theorem does not depend on any of this.

### 5.1 SAT cycle search (smarter than exhaustive over lists)

`cycle_sat.py` encodes existence of a directed improvement cycle of
length exactly L in a decision list of length exactly k with n players
(each owning ≥1 item) and T terminals, with owners, exits, final
outcome, strict preferences, the L states, and deviators all variable.
CNF variables: one-hot owner/exit/final/deviator/outcome-index/
outcome-terminal; preference comparisons pref[p][a][b] (transitivity
clauses; player 0's order fixed descending and owner_0=0 by
player/terminal renaming; first-occurrence order for players ≥2);
state bits S[l][i]. Clauses: outcome index = first selected item (or k),
outcome terminal accordingly and ≠∞ (a cycle state cannot have outcome
∞: entering it is never an improvement); each step changes only the
deviator's bits and strictly improves the deviator's outcome; outcome
index changes each step, with rise (deselect) and drop (preempt) both
occurring somewhere; deviator owns the current item on a rise and the
new item on a drop (redundant, for propagation); states pairwise
distinct (simple cycle). WLOG state 0 has outcome index 0: rotate a
cycle to a minimum-index state; items before the minimum index are
never selected in the cycle and truncate away, so UNSAT at all k′≤k,
L′≤L implies no cycle of length ≤L in any list of length ≤k (a cycle
contains a simple cycle). Lengths L=1,2 are impossible elementarily
(self-improvement; resp. two steps by same deviator strictly increase
that utility around the cycle, and by distinct deviators p,q force the
two states to agree on p-items, q-items, and all other items). Lists
with a player owning no item are covered by the smaller-n sweep;
k≤2, T=4, n≤3 is inside proof3's exhaustive m≤5 scope.
Solver CaDiCaL (PySAT), subprocess timeout 240s per case recorded as UNKNOWN, never as UNSAT.

Cross-checks (verify.py --sat): exhaustive brute force over all lists
k≤3, n=3, T=3 (owner_0=0, player 0 rank descending wlog; all other
owners/exits/finals/permutations; 39,456 lists) all acyclic, with SAT
UNSAT on sample cases as required; clause-level equivalence on 139 sampled
near-miss tuples (improving path + random closing deviator: intended
assignment satisfies all clauses iff the tuple is a genuine cycle);
independent Z3 encoding (`cycle_sat_z3.py`) UNSAT at k=6, n=3, T=4,
L=3,4,5 agreeing with CNF. Any SAT model would be re-verified by
brute force (`verify.py: check_model`); none occurred.

Results (results/sat_sweep.jsonl, run_sat_sweep.py, 4 workers):
**302/302 cases UNSAT, 0 SAT, 0 UNKNOWN** (total solver time 761s,
slowest single case k=9, n=3, T=4, L=12 at 104s). Main scope: n=3,
T=4, k=3..10, L=3..12 (80 cases) and n=2, T=4, k=3..12, L=3..12
(100 cases), all UNSAT — no improvement cycle of length ≤12 in any
decision list of length ≤10 with n≤3, T=4 (resp. length ≤12, n≤2),
modulo the L=1,2 / k≤2 / unused-player notes above. Extra scope, all
UNSAT: n=3, T=5, k=6..8, L=3..10; n=3, T=6, k=6,7, L=3..9; n=4, T=4,
k=7..9, L=3..10; n=4, T=3, k=8,9, L=3..10; n=3, T=3, k=9,10,
L=3..12; n=3, T=2, k=8,10, L=3..12; n=3, T=4, k=6,7, L=13,14.

### 5.2 Exhaustive m=6 patterns (chain_exhaustive.c)

`chain_exhaustive.c` copied unchanged from proof3/sink (Kahn cycle
detection over all 64 states; all exit assignments, finals, and
preference permutations for players >0, player 0 descending wlog).
8 owner patterns at m=6, T=4 not in proof3's selected set
(010101, 012102, 021012, 001212, 010021, 012201, 001021, 010210):
83,066,880 games, 0 cyclic. Full acyclicity for those patterns, exact
in scope. (Proof3 had 4 patterns at m=6, T=4; all-patterns m=6, T=4,
n≤3 exhaustive would be ≈1.8·10^9 lists and is superseded by Theorem 1
plus the SAT sweep, which covers all owner patterns simultaneously.)

### 5.3 Brute-force verification of proof ingredients

verify.py (independent of SAT): random lists k≤9, n≤4, T≤6 — all
acyclic by Kahn, and edge-by-edge: no selected-item-0→selected-item-0
edge; unselected→selected and selected→unselected edges are by owner_0
with the claimed outcome comparisons vs t_0; every detour
y→z→x shortcuts to a sublist improvement edge y→x. Restricted
potentials (single-bit Φ, block Φ) verified on all relevant edges of
random lists; §4 counterexamples verified. Counts (results/verify.log,
results/sat_crosscheck.log): 400 random lists, 623,795 improvement
edges, all acyclic with induction lemmas/shortcut verified edge-by-edge;
300 random lists for restricted potentials; 39,456 exhaustive lists
k≤3, n=3, T=3; clause-equivalence on 139 near-miss tuples; Z3 encoding
UNSAT at k=6, n=3, T=4, L=3,4,5 (results/z3_crosscheck.log).

## 6. Conclusions

- Decision-list acyclicity: **[Proven]** in full generality (Theorem 1).
  The proof3 §2.3/§4 open point is closed; no cyclic decision list
  exists at any length, so longer exhaustive/SAT search cannot find one
  (computation above is corroboration within stated scope).
- Binary one-terminal-move games: **[Proven]** acyclic / FIP / pure NE.
  Arity ≥3 analogue: **[Failed/refuted]** (proof3). Sharp boundary.
- Natural closed-form potentials: **[Failed]** as listed; explicit
  potentials for single-bit deviations and block owners **[Proven]**;
  abstract potential (topological rank) exists by Theorem 1.
- General sink-SCC / C0: **[Unresolved]**, untouched except that the
  one-terminal subclass is now known to contain no nontrivial SCC at
  all (binary), so any sink-SCC counterexample must use a position with
  no terminal move (binary case).

Reproduce: `.venv/bin/python verify.py --sat`;
`.venv/bin/python run_sat_sweep.py`; `cc -O3 -o chain_exhaustive
chain_exhaustive.c && .venv/bin/python run_exhaustive.py`.
(venv: python-sat, z3-solver.)
