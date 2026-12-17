Erratum (2026-12-16): Lemma L3 below is false — see
`docs/ERRATUM-disarming.md`. Headline minima are unaffected.

# Independent structural review: Catch-22 m=5, class S, 3/1/1 vs 2/2/1

Scope: challenge the candidate gatekeeper mechanism in `STRUCTURE.md` /
`WRITEUP.md`, try to prove `#NE >= 3` for
`S(0,0,0,1,2;4)` by hand, and test intermediate claims.
Labels: **[Proven]** human proof here · **[Computational]** solver/enumeration
check run for this review · **[Gap]** not proved.

## Verdict in one paragraph

The terminal-edge budget lemma is correct and is the right starting point,
but two common strengthenings are false: in 2/2/1 the 2-position player need
**not** supply both extreme edges (explicit unique-NE game below with the
extremes split), and the budget argument does **not** explain the stronger
computational fact that requiring only terminal 0 already forces min 3 in
3/1/1 (there the budget is not forced at all). With slice-value lemmas added,
the cases `V11 = 3` and `V11 = 2` (defined below) are now proved by hand to
have at least 3 NE. The remaining cases `V11 = 1` and `V11 = 4` are not
closed: subgame chains produce NE but distinctness/third-NE counting fails,
and an explicit abstract outcome function satisfying all slice, dichotomy,
and slice-value constraints has exactly 2 NE, so any completion must use
fixed-destination graph consistency across different A-bit patterns, not
slice counting alone.

## 1. Notation and the budget lemma [Proven]

3/1/1: A = player 0 (3 positions), terminals 0,1,2,3 with A utilities
4,3,2,1, infinity utility 0. Slot 0 is nonterminal, so each position has at
most one terminal move, and no terminal move goes to the owner's best or
worst terminal. Hence A has no move to terminal 0 or 3. All terminals
realized forces moves to 0 and to 3 from the two singleton positions; each
singleton has at most one terminal move, so **exactly one singleton move
enters 0, exactly one enters 3, they belong to different singletons**, and
A's terminal moves (only to 1,2) must cover both 1 and 2. Rename the
singletons so **B owns the unique move to 0, C owns the unique move to 3**
(this may swap the names of positions 3 and 4 relative to the owner list;
`STRUCTURE.md` §4's clean example uses the unswapped naming, §5 the swapped
one — a notational trap, not a mathematical error). Write a situation as
`(alpha,b,c)`, alpha = A's 3 bits, b/c = B/C bits (1 = terminal move armed,
0 = nonterminal passage move). A slice is fixed `(b,c)`.
`U_B(0), U_C(3) in {2,3}`.

2/2/1 reformulation [Proven counting; necessity Computational]: A still
cannot enter 0 or 3, but the non-A players have 3 positions, so after the
two extreme moves there is a **spare non-A terminal move that can cover one
middle terminal**, and A then needs to cover only the other middle. This,
not "B supplies both extremes", is the sharp budget contrast: a CP-SAT
check for this review found **no unique-NE 2/2/1 game in which A covers
both terminals 1 and 2** (INFEASIBLE, cap 1), while unique-NE games exist
with the extremes split between B and C (next section). So in every
unique-NE 2/2/1 game [Computational necessity, human counting thereafter]
the four terminal moves are exactly one to each terminal, A supplying
exactly one middle, non-A supplying 0, 3, and the other middle, and A's
remaining position has no terminal move. In 3/1/1 A is forced to supply
both middles. Whether "A covers both middles" alone forces `#NE >= 2` in
2/2/1 (which would human-prove the necessity) is a [Gap], but it is a
cleaner target than the original formulation.

## 2. Slice lemmas [Proven]

Let `V(b,c)` = A's best achievable utility in slice `(b,c)` over alpha.

**(L1) Dichotomies.** For fixed alpha,c: outcome(alpha,1,c) is either
terminal 0 (if the play visits B) or equal to outcome(alpha,0,c) (B
unvisited, plays identical). Symmetrically outcome(alpha,b,1) is either
terminal 3 or equal to outcome(alpha,b,0).

**(L2) Slice values.** `V(1,0) = 4`, `V(0,0) = 3`, `V(0,1) in {1,2,3}`,
`V(1,1) in {1,2,3,4}`, and `V(1,1) >= V(0,1)`.
Proof sketch: terminal 0 realized needs b=1 and a play reaching B; C is not
visited before B in that play if c=1 (it would end at 3), so the same alpha
reaches B with c=0, giving `V(1,0)=4`. Terminal 1 realized: in its play B
and C are unvisited if armed, so disarming both gives terminal 1 in slice
(0,0); terminal 0 is impossible there, so `V(0,0)=3`. Terminal 3 realized
similarly gives a play reaching C with b=0, so `V(0,1) >= 1`; terminal 0 is
impossible with b=0, so `V(0,1) <= 3`. Arming B (L1) never hurts A, so
`V(1,1) >= V(0,1) >= 1`. ∎

Consequences: NE in slice (1,0) must have outcome 0; NE in slice (0,0)
outcome 1; outcome-1 or outcome-2 NE cannot lie in slice (1,0); an
infinity NE could only lie in slice (1,1) and in fact cannot exist since
`V(1,1) >= 1` makes infinity never A-optimal. In particular NE cannot all
lie in slice (1,1) once the disarming lemma below is applied — both
subgame candidates being blocked is impossible, contrary to a casual reading
of `STRUCTURE.md` §5.

**(L3) Disarming (Boros–Gurvich–Makino Lemma 7, adapted).** Class S has a
nonterminal move at every position and no move to the owner's best
terminal. If sigma is a terminal NE with outcome a, changing every chosen
terminal move to a terminal other than a into that position's nonterminal
move yields another terminal NE with outcome a. Hence every terminal NE
yields a canonical NE: outcome 0 in slice (1,0), outcome 3 in slice (0,1),
outcome 1/2 in slice (0,0). (The lemma does **not** apply inside the
b=0 subgame: there terminal 1 is A's best remaining terminal and A has a
move to it, so the no-best-move hypothesis fails in the subgame.)

**(L4) `V(0,1) >= 2` gives an NE in slice (0,1) or (1,0).** Take alpha
A-optimal in slice (0,1), outcome 1 or 2; C is unvisited (armed C would end
at 3), so C's flip changes nothing. If B's flip does not improve B,
(alpha,0,1) is an NE. If it does, B is visited and `U_B(0) > U_B(outcome)`;
then (alpha,1,0) has outcome 0 (A-optimal), B's flip back is worse for B,
and C's flip to slice (1,1) still ends at 0 (C unvisited before B), so
(alpha,1,0) is an NE. ∎

## 3. Two cases of the lower bound now proved [Proven]

**Case `V(1,1) = 3`: at least 3 NE.** Alpha attaining utility 3 in slice
(1,1) has outcome 1 with B and C unvisited, i.e. an A-only path to terminal
1, and terminal 0 is realizable only in slice (1,0). The same alpha is an
NE in slices (0,0), (0,1), (1,1): B/C flips do not change the play, and A
cannot reach terminal 0 in those slices (`V(0,0)=V(0,1)=3` here since
`V(0,1) <= V(1,1)=3` and alpha gives 3 in (0,1); `V(1,1)=3`). This is the
replication regime of `STRUCTURE.md` §3, with its hypothesis derived rather
than assumed. ∎

**Case `V(1,1) = 2`: at least 3 NE.** Alpha attaining utility 2 in slice
(1,1) has outcome 2, B and C unvisited. The same alpha gives outcome 2 in
slice (0,1), and `V(0,1) <= V(1,1) = 2` (arming B cannot hurt A, and
`V(1,1)=2` excludes the terminal-0 alternative in L1 for the (0,1)-optimal
alpha), so alpha is A-optimal in both slices and (alpha,0,1), (alpha,1,1)
are NE (B/C flips leave the play unchanged). Let q be an A position with a
move to terminal 1 (exists by §1). q is unvisited in alpha's slice-(1,1)
play: if visited, alpha's bit at q is not the terminal-1 move (outcome is
2), and flipping that bit would give terminal 1 in slice (1,1),
contradicting `V(1,1)=2`. Flipping alpha's bit at q therefore gives a
second, distinct NE in slice (1,1) with the same play. Total at least 3. ∎
(Note: computationally this case is even more constrained — no game with
`V(1,1)=2` and `#NE <= 3` was found, INFEASIBLE at cap 3 [Computational] —
but the human argument above already gives the needed 3.)

## 4. Subgame candidates, refined; where counting breaks [Proven + Gap]

Fixing b=0 deletes terminal 0; fixing c=0 deletes terminal 3. Each is a
terminal DG game with 3 terminals and a terminal reachable from the initial
position (terminal 1 in the first, by the disarming argument in L2;
terminal 0 in the second), so Boros–Gurvich–Makino Theorem 1 gives a
terminal subgame NE in each. A b=0 candidate is a full NE unless B's flip
improves B, which forces B visited, outcome 0 after the flip, and
`U_B(0) > U_B(candidate outcome)`; symmetrically for c=0. This part of the
candidate mechanism is correct. Two refinements:

- If a b=0 candidate with c=1 is B-blocked, the flipped situation
  (alpha,1,1) with outcome 0 **is** a full NE: A is optimal, B's flip back
  is worse, and C's flip cannot improve (C visited before B would have
  ended the candidate play at 3 before B was reached, contradicting B
  visited; so C is unvisited before B and flipping c leaves outcome 0).
  The only genuinely blocked b=0 case is c=0 with C visited before B and
  `U_C(3) > U_C(0)`, where the flip chain continues to (alpha,1,1) outcome
  3, which is an NE only if `V(1,1)=1`.
- In case `V(1,1)=1` (hence `V(0,1)=1`), both subgame chains do terminate
  in a full NE: the b=0 chain ends in slice (0,0)/(0,1) (unblocked), (1,0)
  (B-blocked, C flip harmless), or (1,1) outcome 3 (both flips harmless by
  the inequalities that blocked the earlier steps and `V(1,1)=1` making
  alpha A-optimal there); symmetrically for c=0. [Proven] But the two
  chains may end at the same NE, and no third distinct NE is forced by
  this argument. [Gap: distinctness/multiplicity in case `V(1,1)=1`.]
  Sampled extremal games in this case have NE pattern slice (1,0) outcome
  0 plus two NE in slice (0,1) outcome 3, suggesting a multiplicity
  argument at the terminal-1-edge position q (unvisited before C in any
  slice-(0,1) outcome-3 play, since visiting q would allow terminal 1 in
  slice (0,1), contradicting `V(0,1)=1`; flipping q's bit preserves the
  play) — but C's flip outcome can depend on q's bit through C's passage
  destination, so multiplicity is not automatic. [Gap]

- Case `V(1,1)=4` (B reachable avoiding C) is the hard case and contains
  most sampled extremal games. [Gap] The next section shows slice-level
  information cannot close it.

## 5. Counterexamples to intermediate claims

**(a) "In 2/2/1, B supplies both extreme edges" — not necessary.**
Owners 0,0,1,1,2; succ `[[2,4],[4,6],[3,5],[1,7],[1,8]]` (terminals
5..8 = 0..3); util `[[4,3,2,1],[2,1,3,4],[4,1,2,3]]`. Terminal moves:
A1->1, B2->0, B3->2, C4->3 — extremes split between B and C, A covers
only middle terminal 1, non-A spare move covers middle terminal 2.
Exactly one NE, `01011`, outcome 2 [Computational enumeration; class
conditions check by hand]. The both-extremes witness in `WRITEUP.md` is
one mechanism, not the mechanism.

**(b) "A-only path to terminal 1" / "terminal 0 in one slice" / "NE
outcome 1" — none necessary in 3/1/1.** Sampled extremal game succ
`[[4,0],[2,7],[3,6],[0,8],[1,5]]`, util `[[4,3,2,1],[4,2,1,3],[2,1,4,3]]`
has 3 NE all with outcome 0, `V(1,1)=4` (terminal 0 in both b=1 slices),
and no A-only path to terminal 1 (position 0's moves go to position 4 and
to itself). Any proof only for the replication regime is incomplete, as
`STRUCTURE.md` §6 already notes.

**(c) "Every slice has an NE" — false.** Clean game below has no NE in
the slice where A can route through the disarmed gatekeeper to the armed
terminal-0 move.

**(d) Budget forcing does not explain the terminal-0-only result.** The
relaxed witness `relax_311_req0.json` (succ `[[2,0],[3,7],[0,4],[1,5],
[3,1]]`) has only two terminal moves in the whole game (to 0 and to 2),
realizes only terminals 0 and 2, and still has 3 NE; computationally the
minimum with only terminal 0 required is 3. So the all-terminals budget
is a sufficient context for the mechanism, not the underlying driver;
the driver is majority control plus realization of A's best terminal,
which needs a different argument (with C arbitrary, even the slice-value
lemma L2 fails: if C has two nonterminal moves, reaching B may depend on
c). A human proof for the all-realized case should not be presented as
explaining the stronger phenomenon.

**(e) Slice/dichotomy counting cannot prove the bound.** The abstract
outcome function f(alpha,b,c) below (rows alpha, columns (b,c) =
00,01,10,11; 4 = infinity), with utilities A `[4,3,2,1,0]`,
B `[2,4,1,3,0]`, C `[4,1,3,2,0]` (so `U_B(0)=2`, `U_C(3)=2`, middle-ranked
as required), satisfies: terminal 0 only if b=1, terminal 3 only if c=1,
all terminals and infinity realized, both dichotomies L1, and slice values
`V = 3,2,4,4` as in L2 — yet has exactly 2 NE, `(001,1,0)` outcome 0 and
`(011,0,1)` outcome 2 [verified by enumeration for this review]:

    alpha=000: 4 4 4 4
    alpha=001: 4 3 0 0
    alpha=010: 1 3 0 0
    alpha=011: 2 2 2 2
    alpha=100: 1 3 0 0
    alpha=101: 4 4 4 4
    alpha=110: 2 3 2 3
    alpha=111: 2 3 2 3

Hence a complete proof must use that B's and C's passage moves have fixed
destinations and A's slot moves are fixed across alpha — e.g. in this
abstract example alpha=010 reaches terminal 1 visiting B and C, alpha=011
reaches terminal 2 visiting neither, and alpha=001 reaches B before C;
no fixed-destination graph on 3 A positions plus B, C realizes the full
function f (that would contradict the computational minimum 3); the
obstruction must come from route patterns across different alpha, such as
the three above, interacting with the fixed terminal-edge positions.
Making that route-intersection argument general (shortest paths to the
terminal-1-edge position q, terminal-2-edge position r, B, and C, with
preference cases on `U_B(0)` vs `U_B(1)` and `U_C(3)` vs `U_C(1)`) is the
identified route to closing cases `V(1,1)=1` and `V(1,1)=4`. [Gap]

## 6. Simplified constructions

**3/1/1, exactly 3 NE** (clean chain, as in `STRUCTURE.md` §4):
succ `[[1,7],[2,7],[3,6],[4,8],[4,5]]`, util
`[[4,3,2,1],[2,1,4,3],[3,4,2,1]]`. Outcome table (alpha rows,
(b,c) = player-1/player-2 bits): alpha=000 gives infinity,0,3,3;
alpha=001 gives 1 in all slices; every other alpha gives 2. NE are
alpha=001 in the three slices where terminal 0 is not A-reachable.
Essential preferences only: `U_B(3) > U_B(0)` for the terminal-3
gatekeeper (to block the outcome-0 situation), both gatekeeper terminal
moves middle-ranked; the terminal-0 gatekeeper's other comparisons are
irrelevant [Computational: 72 of 144 class-valid preference pairs give
exactly these 3 NE for this graph]. The duplicated A move to terminal 2
is essential: making either early A position's second move nonterminal
creates additional replicated NE.

**2/2/1, exactly 1 NE, split extremes** (section 5a): succ
`[[2,4],[4,6],[3,5],[1,7],[1,8]]`, util `[[4,3,2,1],[2,1,3,4],
[4,1,2,3]]`, unique NE `01011` outcome 2, path 0->2->3->terminal 2.
Terminal moves are a permutation of the four terminals with A supplying
only terminal 1 — the exact budget freedom 3/1/1 lacks.

## 7. Precise status

Proven by hand in this review (plus budget lemma from `STRUCTURE.md`):
budget forcing in 3/1/1; dichotomies L1; slice values L2; disarming L3;
`V(0,1) >= 2` NE location L4; `#NE >= 3` in cases `V(1,1)=3` and
`V(1,1)=2`; subgame candidate existence and exact blocking conditions,
including that both candidates cannot be blocked and that in case
`V(1,1)=1` each subgame chain terminates in a full NE; counterexamples
5a–5e (5a/5b/5e by explicit enumeration).

Computational only: exact minima 1 and 3 themselves; necessity of
"A supplies exactly one middle" for unique-NE 2/2/1; `V(1,1)=2` forcing
`#NE >= 4`; sampled NE patterns in the open cases.

Gaps: `#NE >= 3` in cases `V(1,1)=1` (distinctness/multiplicity of the
two subgame-chain NE) and `V(1,1)=4` (needs fixed-destination route
consistency, per 5e); human proof that A covering both middles forces
`#NE >= 2` in 2/2/1; any human explanation of the terminal-0-only
strengthening. No solver-free proof of the full lower bound 3 is claimed.
