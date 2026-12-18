# Correction and update 2026-12-18: C3/C4 qualifier, Kukushkin prior art, a/1/1 minimum 3

Labels: **[Proven]** hand proof · **[Computational]** finite enumeration/check ·
**[Unresolved]** · **[Failed]** false as stated.

C0 (terminal Catch-22) is still open. No counterexample is claimed.
Found independently, priority uncertain, no novelty or first claim is
made for any result below.

## Attribution

The a/1/1 extension in §3 was proposed and proved in an external review
supplied to this project on 2026-12-18, adapting this repository's
3/1/1 argument. It was not originated by this project. This project
audited that proof (correct; exposition gaps only, filled in §3),
observed that the lower bound does not use who owns the initial
position, and proved the owner-split threshold in §4. The C3/C4
correction in §1 and the Kukushkin citation in §2 were also identified
by that external review and verified here against the primary sources.

## 1. Correction: contribution lemmas (C3)/(C4) in HUMAN-PROOF-311.md §2

As originally stated, without qualification, the exact counts in (C3)
and (C4) are **[Failed]**. An `N1` pattern (row `1,1,1,1`) also
contributes slice 11 when `V(1,1)=3`, for a contribution of 3, not 2;
an `N2` pattern (row `2,2,2,2`) also contributes slice 11 when
`V(1,1)=2` (in case `V(0,1)=2`), for a contribution of 2, not 1.
Explicit class-S examples (owners 00012, orders A 0123, B 3201,
C 2310 best-first, vertices 5-8 = terminals 0-3, A bits 100, V in
slice order 00,01,10,11): moves (1,6) (2,7) (4,2) (0,5) (3,8) give
V=(3,3,4,3) and N1 contribution 3; moves (4,7) (2,6) (3,2) (0,5) (1,8)
give V=(3,2,4,2) and N2 contribution 2. Both were brute-verified.

Corrected statements **[Proven]**: with the qualifier `V(1,1)=4`, the
exact counts in (C3) and (C4) hold as written; without that qualifier,
(C3) contribution is `>= 2` and (C4) `N2` contribution is `>= 1`
(the `B1`/`B2` counts are exact unqualified, since those rows force
`V(1,1)=4`). §2 of HUMAN-PROOF-311.md has been amended accordingly.

**The 3/1/1 result is unaffected [Proven].** HUMAN-PROOF-311.md uses
(C3)/(C4) only in §5, inside case `V(1,1)=4`, where the exact counts
hold; the `V(1,1)=3` and `V(1,1)=2` cases in §6 already rely on the
extra slice-11 contribution that falsifies the unqualified statements.
The lower bound `#NE >= 3` for `S(0,0,0,1,2;4)` stands.

## 2. Prior art: decision-list acyclicity is Kukushkin's theorem applied

Decision-list improvement acyclicity (DECISION-LIST.md, Theorem 1)
follows from a known result and is **not claimed as new**:
decision-list acyclicity is a direct application of Kukushkin's
theorem that every simple game form has the finite improvement
property (N. S. Kukushkin, "Acyclicity of improvements in finite game
forms", MPRA Paper No. 11802, 2008, printed p. 10, eq. (3.2) and
Theorem 3.3; journal version, International Journal of Game Theory
40(1), 2011, 147-177, doi:10.1007/s00182-010-0231-0), by ordering each
player's full bit-vector strategies by their earliest selected exit,
all-pass strategies last, and assigning each strategy the terminal of
its first selected exit (or the fallback outcome). The earliest
strategy in any profile then yields exactly the decision-list outcome,
so the decision-list game form is simple in Kukushkin's sense. This
allows unrestricted multi-bit changes by one player. Kukushkin does
not use the term "decision list"; the reduction is the application
step. The induction proof in DECISION-LIST.md is retained as an
independent proof. (Kukushkin also notes Boros et al. (2008) called
such forms "totally reducible".)

Precision on nearby literature: Boros-Elbassioni-Gurvich-Makino
(Discrete Mathematics 312, 2012, 772-788, §§2.7-2.9, §3) study lazy
uniformly best-response improvement cycles; their directed-cycle-with-
an-exit-at-each-vertex examples have no uniform NE. Those are uniform
(all initial positions), best-response, lazy dynamics and do not bear
on unrestricted single-player improvements from a fixed initial
position, where the same graphs are decision lists and hence acyclic
by the paragraph above. Boros-Gurvich-Makino (arXiv:2503.17387v1,
2025), Theorem 1: terminal DG games with `|T| <= 3` have a NE
(terminal NE if a terminal is reachable from the initial position);
§6 conjectures the bound `|T| <= 3` can be dropped. The general case
is open there. The binary one-terminal-move corollary in
DECISION-LIST.md §3 additionally needs the fixed-initial-position
continue-orbit reduction, which is this project's step, not
Kukushkin's.

## 3. Owners a/1/1: exact minimum 3 for every a >= 2, any start owner [Proven]

Class S as in README.md: 3 players, 4 terminals, binary slots with
slot 0 nonterminal, no terminal move to the owner's best or worst
terminal, a terminal reachable from every position, all four terminals
realized from the initial position, strict orders, infinite play `∞`
last for everyone. Positions are not required to be reachable from the
initial position. Counting in this section is distinct-edge
(quotient): coincident slots are one move. Labelled-slot counts are
stated separately at the end.

**Theorem [Proven].** In class S with owner counts (a,1,1), a >= 2,
whoever owns the initial position, the minimum number of pure
stationary Nash equilibria is exactly 3 (distinct-edge counting).
This extends the 3/1/1 case (a=3) to every a >= 2, including 2/1/1.

*Lower bound `#NE >= 3`.* Number terminals by the majority player A's
order, 0 best to 3 worst. A has no exit to 0 or 3. Each singleton
(B, C) has one position and slot 0 is nonterminal, so each has at most
one terminal move; realization of 0 and 3 forces exactly one exit to 0
and one to 3, owned by different singletons. Relabel so B exits to 0
and C to 3; their other moves are nonterminal continuations.
Realization of 1 and 2 then forces A exits to both. Fix an A position
q with an exit to 1; flipping q always changes an actual edge, so
q-flips give distinct A strategies even if q is unvisited.

For a fixed A strategy, list outcomes over (B,C) bits (1 = exit armed)
in order 00, 01, 10, 11. Following the 00 play to an A exit
`e in {1,2}` or a repeat (`e = ∞`), arming an exit stops play at the
first visit to that gatekeeper if it precedes the A exit/repeat.
Every row is one of

    N:  e e e e      B:  e e 0 0      C:  e 3 e 3
    BC: e 3 0 0      CB: e 3 0 3        (e in {1, 2, ∞})

A cell is an NE iff its outcome is A's best in its column (A
deviations reach exactly the rows of that column) and neither B nor C
improves by flipping their single bit in that row. A's column bests
are `(1, y, 0, z)`: realization of 1, disarming B/C, gives best 1 in
column 00; realization of 0 with C disarmed gives best 0 in column
10; realization of 3 with B disarmed makes y finite, and
`y in {1,2,3}` (0 is impossible in column 01); arming B on a row
attaining finite y makes z finite. If `z != 0`, no row visits B
before both C and any A exit (else column 11 would give 0), so
columns 01 and 11 agree on every row and `y = z`. No step uses who
owns the initial position.

Cases `z = 1, 2, 3` (so `y = z`). z=1: a row attaining 1 in column 11
is constant (1,1,1,1); columns 00, 01, 11 are NE. z=2: a row attaining
2 in column 11 is constant (2,2,2,2) and cannot visit q (flipping q
would give 1 in column 11); the q-flip is a second distinct constant
row; each contributes columns 01, 11, total >= 4. z=3: take a row
attaining 3 in column 11 (C before B and any A exit), keep A's moves
on the path to C, continuations elsewhere: row P = (∞, 3, u, 3),
u in {∞, 0}. Column 01 is an NE; a second NE is column 11 if u = ∞,
else C's preferred of columns 10 and 11. So P contributes >= 2.
Flipping q (q is not on the path to C, else column 11 would give 1)
gives a distinct A strategy Q contributing >= 1: either Q repeats P's
row, or Q = (1, 3, v, 3), v in {1, 0}, and column 01 (if C prefers 3
to 1), else column 00, else — when B improves in column 00, forcing
v = 0 and B preferring 0 to 1 — C's preferred of columns 10 and 11,
is an NE. Total >= 3.

Case `z = 0`. Symmetrically, from a row attaining 0 in column 11 (B
before C and any A exit), continuations off-path: P = (∞, d, 0, 0),
d in {∞, 3}. Column 10 is always an NE; column 11 is an NE unless
d = 3 and B prefers 3 to 0.
- y=1: a row attaining 1 in column 01 is (1, 1, x, x), x in {0,1}.
  For each C bit choose B's preferred cell in that pair, breaking the
  x=1 tie toward the B=0 cell (columns 10/11 are not A-optimal when
  x=1): two NE distinct by C bit, distinct from P's column-10 NE
  (row 00-entry 1 vs ∞). Total >= 3.
- y in {2,3}: let Q be the q-flip of P. q cannot be visited before C
  in P's 00 play (else Q would give 1 in column 01), so Q repeats P's
  row or Q = (1, 3, 0, 0) with d = 3.
- y=3: P contributes >= 2 (column 10, plus column 11, or if that
  fails then d = 3, B prefers 3 to 0, and column 01 is an NE). Q is
  distinct and contributes >= 1 (repeating P, or columns 10/11 when B
  prefers 0 to 1 resp. 0 to 3, else C's preferred of columns 00 and
  01). Total >= 3.
- y=2: a row E attaining 2 in column 01 is (2, 2, x, x), x in {0,2}.
  If x=2, E is constant, cannot visit q, and its q-flip is a second
  constant row; each contributes column 01, and P's column 10 (P
  distinct, 00-entry ∞ vs 2) is the third. If x=0 and B prefers 0 to
  2, E contributes columns 10 and 11, plus P's column 10. If x=0 and
  B prefers 2 to 0, E contributes column 01; if P also contributes
  column 11 we are done; else d = 3 and B prefers 3 to 0, and since 0
  is not B's worst terminal B prefers 0 to 1, so Q contributes column
  10 (B flip gives ∞ or 1, both worse for B than 0; C flip gives 0),
  with P, Q, E pairwise distinct. Total >= 3.

The case split is exhaustive. (Terminal-reachability from every
position and realization of 2 are not needed for the lower bound;
a >= 2 is needed for the class to be nonempty, since one A position
cannot supply exits to both 1 and 2.)

*Attaining 3.* Majority player at the initial position: for a=2, cycle
X->Y->B->C->X, start X, A owns X and Y, exits X->2, Y->1, B->0, C->3,
orders A 0123, B 3201, C 2310. Outcome by bits (x,y,b,c): 2 if x=1,
else 1 if y=1, else 0 if b=1, else 3 if c=1, else ∞; the exact NE
profiles are 0010, 0100, 0101. For a > 2, prepend a-2 A positions in a
chain into X, each advancing or self-looping, start at the first: in
any NE every prepended position advances (otherwise the first looping
one is reached, play is ∞, and A deviates everywhere at once to force
1), so NE are exactly the three lifts. Singleton at the initial
position: the (1,2,1) game with owners (0,1,1,2), moves
(1,6) (2,4) (3,5) (0,7) (successor >= 4 = terminal minus 4), orders
player 0: 0123, player 1: 3102, player 2: 0132, is in class S with
exactly 3 NE **[Computational witness, verified by explicit
joint-deviation enumeration]**; padding it with unreachable
coincident-slot positions owned by the majority player (Lemma P in §4)
gives exactly 3 NE distinct-edge for every (1,a,1), a >= 2, and
renaming covers either singleton at the start.

*Labelled slots.* Labelled-slot #NE >= distinct-edge #NE always
(NE status depends only on the edge profile; each edge-NE has a
nonempty fibre of labelled NE, fibres disjoint), so labelled
`#NE >= 3` for (a,1,1), any start owner **[Proven]**. Labelled exact
minimum 3 is attained for majority-at-start, every a >= 2 (the
construction has no coincident slots), and at a=2 with singleton start
(the witness above has no coincident slots). Labelled attaining
examples for singleton start with a > 2 are **[Unresolved]** here: the
padding in Lemma P multiplies the labelled count by 2 per added
position. Exactness for a fixed interleaved owner sequence beyond the
constructions above is likewise not claimed separately; the theorem
is about owner counts and start owner.

## 4. Owner-split threshold: two singletons are the whole phenomenon

Each player owns >= 1 position, class S as above, distinct-edge
counting unless stated.

| Case | Result |
|---|---|
| Two singletons (a,1,1), a >= 2, any start owner | exact min #NE = 3 **[Proven, §3]** |
| >= 2 players own >= 2, start owner owns >= 2 | 1-NE example for every such split **[Proven construction]**; no lower bound >= 2 **[Failed]**; exact min (0 vs 1) **[Unresolved]** |
| Start owner singleton, others >= 2: (1,b,c), b,c >= 2 | 2-NE example for every such split **[Proven construction]**; (1,2,2) exact min = 2 **[Computational]**; general lower bound >= 2 and any 1-NE example for larger b,c **[Unresolved]**; no >= 3 bound **[Failed]** |
| (1,1,1) | class empty **[Proven: at most 3 exits, 4 terminals to realize]** |

**Lemma P (padding) [Proven].** From a class-S game, add any number of
positions (any owners), each with both slots pointing to the initial
position, nothing pointing to them. The result is in class S with the
same start owner and the same distinct-edge #NE; labelled #NE
multiplies by 2 per added position. (Play from the start never visits
the new positions; a new position has one distinct edge whose choice
never affects play from the start.) Caveat: class S as defined permits
positions unreachable from the start. If all positions must be
reachable, only the subfamilies obtained by prepending a chain owned
by a terminal-forcing player are settled here — exactly-1-NE reachable
labelled examples for (a,2,1) with the count-a player at start and
(2,2,c) with the singleton at start, every a,c >= 2 **[Proven lemma +
Computational base]** — and the rest of the reachable variant is
**[Unresolved]**.

Base witnesses. (2,2,1), start owner count 2, orders A 0123, B 3201,
C 0231, owners 00112, moves (2,4) (4,6) (3,5) (1,7) (1,8)
(successor >= 5 = terminal minus 5): exactly 1 NE, distinct-edge and
labelled, all positions reachable **[Computational witness]**.
Padding gives the 1-NE examples in row 2. This is the smallest split
beyond a/1/1, so the naive generalization "#NE >= 3 for other splits"
is **[Failed]**, and the start-owner condition is necessary at the
smallest size: fixed-layout enumeration gives (1,2,2) singleton-start
exact min 2 and (2,1,1) singleton-start exact min 3, distinct-edge and
labelled **[Computational, two independent enumerators agreeing:
layout 0112 min 3; layout 01122 min 2; layout 00112 min 1]**.
Padding the (1,2,2) witness gives the 2-NE examples in row 3.
Exact minima for the infinite families in rows 2-3 are not claimed:
they turn on NE existence throughout the family, i.e. on C0, which
remains open. Smallest open instance in row 3 by size: (1,3,2)/(1,2,3).

## 5. What is not claimed

- C0 / NE existence for arbitrary m/owners at |T|=4, n=3; hence exact
  minima for the infinite families in §4 rows 2-3. **[Unresolved]**
- A general lower bound >= 2 when the start owner is a singleton and
  the others own >= 2, or a 1-NE example there for larger counts.
  **[Unresolved]**
- Labelled-slot attaining examples beyond the base sizes named in §3
  and §4. **[Unresolved]**
- The reachable-positions variant of class S beyond the subfamilies in
  §4. **[Unresolved]**
- Anything about |T| != 4, n != 3, or players owning 0 positions.
- Novelty, priority, or first discovery for the a/1/1 minimum, the
  owner-split threshold, or decision-list acyclicity. Decision-list
  acyclicity has the Kukushkin prior art in §2. For the a/1/1 and
  threshold results, no exact match was found in the sources checked
  (see PRIOR-ART-GATE.md and its 2026-12-18 correction note); absence
  in indexed sources is not proof of novelty, and priority is
  uncertain.
