# Catch-22 class S, 3/1/1: cases V(1,1)=1 and V(1,1)=4

Labels: **[Proven]** human proof here · **[Computational]** exhaustive
enumeration, not needed for the proof · **[Candidate]** · **[Failed]** ·
**[Gap]**.

## Verdict

**[Proven] `#NE >= 3` in both remaining cases `V(1,1)=1` and `V(1,1)=4`.**
Together with the previously proved cases `V(1,1)=2,3` (audited in §6, no
dependence on the false disarming lemma L3), this gives a human proof of
`#NE >= 3` for all of `S(0,0,0,1,2;4)`, using only the terminal-edge budget
forcing and fixed-destination route consistency. No BGM subgame theorem, no
disarming, no solver.

The proof counts, for two or three explicitly constructed A-bit patterns
`alpha`, in how many slices `(b,c)` the situation `(alpha,b,c)` is an NE
(the *contribution* of `alpha`). The constructions are: a passage pattern
`alpha_A` following a shortest gatekeeper path (to B if `V(1,1)=4`, to C if
`V(1,1)=1`), its q-flip `alpha_Q` (arm a terminal-1 edge), and, when
`V(0,1) >= 2`, a `V(0,1)`-optimal pattern `alpha_E`. Preference cases are
exactly the comparisons `U_B(0)` vs `U_B(1),U_B(2),U_B(3)` and `U_C(3)` vs
`U_C(1)`. The only subcase where these three patterns contribute just
`1+0+1` is `V(1,1)=4, V(0,1)=2` with `U_B(1),U_B(3) > U_B(0)` and
`U_C(3) > U_C(1)`; there preference forcing gives `U_B(2) < U_B(0)`, the
optimal pattern is forced to be an A-only route to terminal 2 that cannot
visit q, and flipping q in it gives a second such pattern — the third NE.

## 1. Setup and route patterns [Proven]

Budget forcing (STRUCTURE.md §2, lemmas-budget §2): A owns positions 0,1,2
(initial 0), B and C one position each; after renaming B/C, B's unique
terminal move is to terminal 0, C's to terminal 3, A's terminal moves go
only to terminals 1,2 and cover both. Slot 0 is a nonterminal passage move
at every position. A utilities `4,3,2,1,0` on terminals `0,1,2,3,infty`;
`U_B(0), U_C(3) in {2,3}`. Write a situation `(alpha,b,c)`, `alpha` = A's
3 bits, `b,c` = B/C bits (1 = terminal move armed). `V(b,c)` = A's best
utility in slice `(b,c)`. Fix one A position `q` with a move to terminal 1
(exists by budget); q's slot 1 is that move, slot 0 is passage.

**Pattern of alpha.** Follow the play with `b=c=0` (both gatekeepers pass).
Record the order in which B, C are first visited before the play exits at
an A terminal move or repeats a position, and the exit
`e in {1,2,infty}` (A exits only to 1,2). Gate order is one of
`N` (neither), `B`, `C`, `BC`, `CB`. The play in slice `(b,c)` coincides
with the `b=c=0` play until the first visit to an *armed* gatekeeper,
where it ends at that gatekeeper's terminal; if no armed gatekeeper is
visited, the outcome is `e`. Hence outcomes by slice `(00,01,10,11)`:

    N:  e e e e      B:  e e 0 0      C:  e 3 e 3
    BC: e 3 0 0      CB: e 3 0 3

Consequences, reading off maxima of A utility (`e=infty` has utility 0):

- `V(0,0)=3`: terminal 1 realized gives an `e=1` pattern; slice-00
  outcomes are in `{1,2,infty}`.
- `V(1,1)=4` iff some pattern is `B` or `BC` (any `e`);
  `V(1,1)=1` iff no pattern is `B`/`BC`, no pattern is `N1`/`N2`, and
  some pattern is `C`/`CB` (outcome 3 in slice 11). In this case every
  pattern is `N`-`infty`, `C`, or `CB`, so `V(0,1)=1`.
- `V(0,1)=3` iff some pattern is `N1`/`B1`; `=2` iff none is `N1`/`B1`
  but some is `N2`/`B2`; `=1` iff no `N`/`B` pattern has `e in {1,2}`.

An NE in slice `(b,c)` must be A-optimal there, so its outcome utility is
`V(b,c)`; B/C must not improve by flipping their bit. Define the
**contribution** of `alpha` as the number of slices where `(alpha,b,c)`
is an NE. Contributions of distinct alphas sum to part of `#NE`.

Preference notation: `beta_t := [U_B(0) >= U_B(t)]` for `t=1,2,3`,
`gamma_1 := [U_C(3) >= U_C(1)]`, `delta := [U_C(0) >= U_C(3)]`. All
utilities are distinct, so negations are strict reversals.

## 2. Contribution lemmas [Proven]

> **Correction 2026-12-18.** (C3) and (C4) below originally stated exact
> contribution counts without qualification; unqualified, those exact
> counts are **[Failed]** (an `N1` pattern can contribute 3 and an `N2`
> pattern 2, via slice 11, when `V(1,1) != 4`). The statements below
> now carry the qualifier `V(1,1)=4` for the exact counts and the
> unqualified lower bounds. §5 uses (C3)/(C4) only inside case
> `V(1,1)=4`, so the 3/1/1 lower-bound proof is unaffected. See
> `CORRECTION-AND-A11-2026-12-18.md` §1 for counterexamples.

Each is a direct check from the outcome table: A-optimality in the slice,
plus B's flip outcome and C's flip outcome read from the table.

**(C1)** Type `B`-`infty`: contribution 2 (NE in slices 10, 11: outcome 0,
B flip gives `infty`, C flip gives 0).
Type `BC`-`infty` (in case `V(1,1)=4`): NE in slice 10 always; NE in
slice 11 iff `beta_3` (B flip gives 3); if `V(0,1)=1` and not `beta_3`,
NE in slice 01 (outcome 3, B flip gives 0 which B disprefers, C flip
gives `infty`). So contribution `>=1`, and `=2` if `V(0,1)=1` or `beta_3`,
else `=1`.

**(C2)** In case `V(1,1)=1` (so `V(0,1)=1`): types `C`-`infty` and
`CB`-`infty` have contribution 2 (`C`-`infty`: slices 01, 11;
`CB`-`infty`: slice 01, plus slice 10 if `delta`, slice 11 if not
`delta`). Types `C1` and `CB1` have contribution `>=1`:
`C1` is NE in slices 01, 11 if `gamma_1`, else in slice 00.
`CB1`: if `gamma_1`, NE in slice 01; else if not `beta_1`, NE in
slice 00; else if `delta`, NE in slice 10; else NE in slice 11.

**(C3)** Types `N1`, `B1` (these force `V(0,1)=3`): contribution `>= 2`, and exactly 2 in case `V(1,1)=4`. `N1`: slices 00, 01 (outcome 1, flips change nothing), and also slice 11 when `V(1,1)=3`. `B1`: slices 10, 11 if `beta_1`, else slices 00, 01 (the `B1` count is exact unqualified, since `B1` forces `V(1,1)=4`).

**(C4)** In case `V(0,1)=2`: type `N2` contribution `>= 1` (slice 01), exactly 1 in case `V(1,1)=4`, and 2 (slices 01, 11) when `V(1,1)=2`; type `B2` contribution 2 if `beta_2` (slices 10, 11), else 1 (slice 01), exact unqualified since `B2` forces `V(1,1)=4`.
type `B2` contribution 2 if `beta_2` (slices 10, 11), else 1 (slice 01).

**(C5)** Type `BC1`: if `V(0,1)=1`, contribution `>=1` — slice 10 if
`beta_1`; else slice 00 if not `gamma_1`; else slice 11 if `beta_3`;
else slice 01. If `V(0,1)=2`, contribution is 0 iff
`not beta_1`, `not beta_3`, and `gamma_1` (candidate slices are 00, 10,
11, requiring respectively `not beta_1 and not gamma_1`, `beta_1`,
`beta_3`).

**(C6) Preference forcing.** If `not beta_1` and `not beta_3`, i.e.
`U_B(1), U_B(3) > U_B(0)`, then `U_B(0)=2` (only one utility exceeds 3),
the utilities 3,4 sit on terminals 1,3, so `U_B(2)=1` and `beta_2` holds.

All of (C1)–(C6) are also verified by enumeration over the 144 admissible
utility pairs in `verify.py` §1 [Computational check of the case splits].

## 3. The passage pattern and the q-flip [Proven]

**Construction.** Suppose `V(1,1)=4`. Some alpha* has pattern `B`/`BC`;
its `b=c=0` play visits B before C and before any A exit, along a path
through distinct A positions ending at B. Define `alpha_A`: on path
A positions use alpha*'s bit (the passage move to the next path node),
on other A positions use slot 0 (passage). Then no A terminal move is
chosen anywhere, the play follows the path to B before C, so `alpha_A`
has type `B`-`infty` or `BC`-`infty`. Also `alpha_A`'s bit at q is 0:
if q is on the path its chosen successor is nonterminal but q's slot 1
is terminal 1; if q is off the path the bit is slot 0 by construction.
Define `alpha_Q` = `alpha_A` with q's bit set to 1 (arm terminal 1).
If q is on the path, `alpha_Q` exits at q before either gatekeeper:
type `N1`. If q is off the path, the play still reaches B first, so
`alpha_Q` has type `B1`/`BC1`/`B`-`infty`/`BC`-`infty` (exit 1 iff q is
visited after B before the play cycles; gate order `BC` iff C is visited
before that exit/cycle).

Suppose `V(1,1)=1`. Some alpha* has pattern `C`/`CB`; symmetrically
define `alpha_A` from its path to C: type `C`-`infty`/`CB`-`infty`,
q-bit 0, and `alpha_Q` by arming q. Here q cannot be on the path
(that would make `alpha_Q` type `N1`, giving `V(1,1)>=3`), so
`alpha_Q` still reaches C before B: type
`C1`/`CB1`/`C`-`infty`/`CB`-`infty`.

This is the fixed-destination input: `alpha_A` and `alpha_Q` share the
gatekeeper path, so their patterns are linked, and an `N2` pattern
cannot visit q (Lemma in §4) — exactly what abstract pattern counting
discards (see §7).

## 4. Case V(1,1)=1 [Proven]

`alpha_A` has contribution 2 by (C2); `alpha_Q` is a different alpha
(q-bit differs) of type `C1`/`CB1`/`C`-`infty`/`CB`-`infty`, contribution
`>=1` by (C2). Total `#NE >= 2+1 = 3`. ∎

## 5. Case V(1,1)=4 [Proven]

`alpha_A` has type `B`-`infty`/`BC`-`infty`, contribution `>=1` by (C1).

**Subcase `V(0,1)=3`.** Some `alpha_E` has type `N1`/`B1`, contribution 2
by (C3). `alpha_E != alpha_A` (exit 1 vs `infty`). Total `>=3`. ∎

**Subcase `V(0,1)=1`.** `alpha_A` contribution is 2 by (C1).
`alpha_Q` cannot have type `N1`/`B1` (that would give `V(0,1)=3`), so
its type is `BC1`/`B`-`infty`/`BC`-`infty`, contribution `>=1` by
(C5)/(C1), and `alpha_Q != alpha_A`. Total `>=3`. ∎

**Subcase `V(0,1)=2`.** Some `alpha_E` has type `N2`/`B2`, contribution
`>=1` by (C4), `alpha_E != alpha_A`. If either contribution is `>=2`,
total `>=3`. Assume both are exactly 1. Then by (C1) `alpha_A` has type
`BC`-`infty` and `not beta_3`. Also q is off the B-path (on-path would
make `alpha_Q` type `N1`, contradicting `V(0,1)=2`), and `alpha_Q` has
type `BC1` or `BC`-`infty`: type `B1` would give `V(0,1)=3`, and type
`B`-`infty` is impossible because `alpha_Q`'s play agrees with
`alpha_A`'s until q is visited, while `alpha_A`'s play visits C — so if
q is visited before C, `alpha_Q` exits 1 after B but before C only if
C is unvisited before q, giving `B1`, excluded; hence C precedes q or q
is unvisited, giving `BC1`/`BC`-`infty`. If `alpha_Q` contribution is
`>=1`, then `alpha_A, alpha_Q, alpha_E` are pairwise distinct
(`alpha_Q` type `BC1`/`BC`-`infty` vs `alpha_E` type `N2`/`B2`;
q-bit vs `alpha_A`; exit vs `alpha_A`) and total `>=1+1+1=3`.
Remaining case: `alpha_Q` contribution 0, so by (C5) `alpha_Q` has type
`BC1`, `not beta_1`, `gamma_1` (and `not beta_3` already). By (C6)
`beta_2` holds, so `alpha_E` is not `B2` (that would contribute 2 by
(C4)); `alpha_E` has type `N2`, contribution 1 (slice 01).

Now `alpha_E`'s play does not visit q: it exits at a terminal-2 edge
with neither gatekeeper visited; if q were visited before that exit,
q's bit there is passage (else the play would exit 1 first), and
flipping q's bit in `alpha_E` would give type `N1`, contradicting
`V(0,1)=2`. Hence flipping q's bit in `alpha_E` gives a distinct alpha
`alpha_E'` with the same play, type `N2`, contribution 1. The three
alphas `alpha_A` (exit `infty`), `alpha_E`, `alpha_E'` are distinct,
contributions `1+1+1`. Total `#NE >= 3`. ∎

Remark: the hard subcase is non-empty. Example [Computational, verified
in `verify.py` §4]: succ `[[0,2],[0,6],[3,7],[4,5],[1,8]]` (q = position
1), `U_B=[2,3,1,4]`, `U_C=[1,2,4,3]`, exactly 3 NE. Here
`alpha_A=(1,0,0)` type `BC`-`infty` contributes slice 10 only,
`alpha_Q=(1,1,0)` type `BC1` contributes 0
(`U_B(1),U_B(3)>U_B(0)`, `U_C(3)>U_C(1)`), and `alpha_E=(1,0,1)`,
`alpha_E'=(1,1,1)` type `N2` contribute slice 01 each. So the q-flip
multiplicity step cannot be omitted, and "alpha_Q always contributes"
is **[Failed]** in general.

## 6. Audit: disarming lemma L3 and dependencies

**[Failed] L3** (independent-review §2): disarming chosen terminal moves
to terminals other than the NE outcome need not preserve NE status, even
inside S. Counterexample (lemmas-budget §3.5, re-verified in
`verify.py` §2): succ `[[4,7],[3,6],[4,7],[1,5],[1,8]]`,
util `[[4,3,2,1],[2,4,1,3],[1,4,3,2]]`; situation `10001` is an NE with
outcome 2, its disarming `10000` has outcome 2 but is not an NE (A
deviates via the disarmed C passage to terminal 1). The armed move to
A's worst terminal was a deterrent.

Dependency audit:

- The proof above uses **no** disarming, no canonical-slice forms, no
  BGM/subgame candidates. Inputs: budget forcing (unique B→0, C→3,
  A covers 1,2, slot-0 passage, `U_B(0) in {2,3}`) and the pattern
  outcome table.
- Prior cases `V(1,1)=3` and `=2` (independent-review §3) also do not
  use L3: `V(1,1)=3` gives an `N1` pattern, NE in slices 00, 01, 11
  (contribution 3 in the language here); `V(1,1)=2` gives an `N2`
  pattern whose play cannot visit q (else flipping q gives `N1`), so
  the q-flip is a second `N2` pattern and the two contribute slices
  01, 11 each, `#NE>=4` [Proven]. Slice values `V(1,0)=4`, `V(0,0)=3`
  have direct proofs (§1) not using L3.
- Claims that **do** depend on L3 and must be withdrawn/reproved:
  canonical NE forms (outcome-0 NE in slice (1,0), outcome-1/2 NE in
  slice (0,0), etc.) and "NE cannot all lie in slice (1,1)" as derived
  there (independent-review §2 consequences, §7 status list). The
  subgame-chain discussion (independent-review §4) is not needed for
  the lower bound now; its distinctness gap is bypassed, not closed
  on its own terms.

Hence **[Proven]** `#NE>=3` for all `S(0,0,0,1,2;4)` games, by the
`V(1,1) in {1,2,3,4}` case split. (Exact minimum 3 remains
[Computational] + explicit examples; this report proves the lower bound
in the two formerly open cases.)

## 7. Why pattern counting alone could not do this [Failed route]

The abstract outcome function of independent-review §5(e) satisfies all
slice/dichotomy/value constraints with exactly 2 NE (re-verified in
`verify.py` §3): patterns include one `BC`-`infty` (contribution 1,
since `not beta_3`, `V(0,1)=2`), one `N2` (contribution 1), and `BC1`
patterns contributing 0 (`not beta_1`, `not beta_3`, `gamma_1`). It is
exactly the hard subcase of §5 with the third NE missing. What rules it
out is route consistency: in a real game the `N2` pattern cannot visit
q, so its q-flip is a second `N2` pattern; in the abstract function the
`N2` alpha `011` has single-bit neighbours `111, 001, 010` of types
`C2, BC`-`infty`, `BC1` — no second `N2`. Fixed destinations force the
multiplicity that slice counting cannot see.

## 8. Computational classification [Computational]

`classify.cpp` enumerates all `5^5 * 7^3 = 1,071,875` graphs in the
normal form (passage destinations; A slot-1 in passage/terminal-1/
terminal-2), keeps the 12,360 satisfying S graph conditions (all
terminals realized, terminal reachable from every position), and crosses
with all 144 admissible B/C utility pairs: 1,779,840 games. Results
(`classify.out`): pattern outcome formula and slice-value constraints
hold with 0 failures; minimum `#NE` is 3 for `V(1,1)=1`, 4 for
`V(1,1)=2`, 3 for `V(1,1)=3`, and 3 for `V(1,1)=4` at each
`V(0,1) in {1,2,3}` — consistent with, but not used in, the proof.
Extremal (`#NE=3`, `V(1,1) in {1,4}`) games have only 8 NE-signature
types, each matching the proof's accounting, e.g.
`V(1,1)=4,V(0,1)=2`: two `N2` NE in slice 01 plus one `BC`-`infty` NE
in slice 10 (the hard subcase); `V(1,1)=1`: `CB`-`infty` contributing
slices 01+11 or 01+10 plus a `C1`/`CB1` NE.

`proof_check.cpp` independently re-runs the proof constructions
(`alpha_A`, `alpha_Q`, `alpha_E`, hard-case `alpha_E'`) on every S game
with `V(1,1) in {1,4}` (25,920 + 1,088,640 games; 7,800 in the hard
subcase) and asserts every claimed type, contribution, distinctness,
and `>=3` distinct counted NE. All assertions pass. This verifies the
proof steps mechanically; the human proof in §§1–5 stands without it.

## 9. Remaining gaps / candidates

- **[Gap]** Generalisation beyond 3/1/1 (e.g. Candidate 7.1 of
  lemmas-budget: `a>=2` A-positions, two singleton gatekeepers, only
  best terminal realized) is not proved here. The contribution method
  uses `V(0,0)=3`, existence of q, and `U_B(0) in {2,3}`; which of
  these survive relaxation is **[Candidate]** territory.
- **[Gap]** No human proof is claimed that the budget mechanism
  explains the stronger terminal-0-only computational minimum
  (independent-review §5(d)); with C arbitrary the pattern table itself
  fails.
- Nothing here is published; no claim about C0/Catch-22 in general.

## Files

- `REPORT.md` — this report.
- `verify.py` — contribution lemmas over all utility pairs; L3
  counterexample; abstract 2-NE function; extremal examples.
  Run: `python3 verify.py`
- `classify.cpp` / `classify.out` — exhaustive classification.
  Run: `g++ -O2 -o classify classify.cpp && ./classify`
- `proof_check.cpp` — exhaustive assertion check of the proof
  constructions. Run: `g++ -O2 -o proof_check proof_check.cpp && ./proof_check`
