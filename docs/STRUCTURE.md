# Catch-22 m=5: structural explanation for 1 vs 3

Status labels: **[Proven]** human proof below · **[Computational]** solver
result from `WRITEUP.md` · **[Sampled]** invariant of sampled
extremal games, not a theorem · **[Unresolved]**.

## Short answer

The difference is not "3 positions vs 2" in the abstract. It is a
**terminal-edge budget** effect created by the class restrictions
(at most one terminal move per position, no move to the owner's best or
worst terminal, all four terminals realized):

- In 3/1/1, the majority player A cannot supply moves to A's best terminal
  0 or worst terminal 3. The two singleton players have exactly two
  terminal moves between them, so those moves are **forced** to be exactly
  0 and 3, one each. Each singleton is the sole gatekeeper to one extreme
  terminal, and A's own terminal moves can only cover terminals 1 and 2.
- In 2/2/1, non-majority players have three positions: after supplying
  terminals 0 and 3, a spare non-majority terminal move can cover one
  middle terminal, so the majority player covers only one middle. (The
  2-position player supplying *both* extremes is not necessary — see
  `independent-review.md` for a unique-NE game splitting the extremes.)

That budget forcing, plus path-irrelevance replication (below), explains
the clean extremal mechanism and proves several necessary conditions. It
does **not** yet give a complete solver-free proof that #NE >= 3 in
3/1/1; the exact lower bound remains [Computational + Independent] (see
`AUDIT.md`), and
§7 states precisely what is missing.

## 1. Canonical form [Proven]

Owners 0,0,0,1,2; call player 0 = A (majority), players 1,2 = B,C.
A's utilities are normalized 4,3,2,1 on terminals 0,1,2,3, 0 on infinity.
Slot 0 of every position is nonterminal, so a terminal move, if present,
is slot 1. Write a situation as (alpha,b,c), alpha in {0,1}^3 A's bits,
b,c the singleton bits; a *slice* is fixed (b,c).

## 2. Terminal-edge budget lemma [Proven]

**Lemma.** In S(0,0,0,1,2;4) with all terminals realized:
(i) exactly one terminal move enters terminal 0 and exactly one enters
terminal 3; (ii) they belong to different singleton players; (iii) A
positions' terminal moves enter only terminals 1,2, and both 1 and 2 are
entered by A moves; (iv) after swapping the names B,C, B's terminal move
is to 0 and C's is to 3 (both in slot 1).

*Proof.* A cannot move to 0 (A's best) or 3 (A's worst). Realization of
0 and 3 therefore requires terminal moves to 0 and 3 from B/C positions.
B and C have one position each, hence at most one terminal move each:
exactly two singleton terminal moves are available, and both are consumed
by 0 and 3, one per singleton. Terminals 1,2 still must be realized, and
the only remaining terminal moves are A's, which may enter only 1,2
(middle utilities for A). ∎

Corollaries [Proven]: terminal 0 is realized only in slices with b=1,
terminal 3 only in slices with c=1; 0 is realized in at most two of the
four slices. Also U_B(0), U_C(3) in {2,3} (middle-ranked for their owners).
The same counting shows 4/1 with all terminals realized is infeasible.
Caution [independent review]: budget forcing does not explain the
stronger computational fact that requiring only terminal 0 already
forces min 3 in 3/1/1 (relaxed witness has only two terminal moves
total); majority control + best-terminal realization is the deeper
driver, and a proof for the all-realized case must not be presented as
explaining that strengthening.

In 2/2/1 the counting breaks: non-A players have 3 positions, so after
the two extreme moves a spare non-A terminal move can cover one middle
terminal and A covers only the other middle. [Sampled] In 8/8 sampled
1-NE games B supplies terminal 0 and A only terminal 1; [Computational,
independent review] no unique-NE 2/2/1 game has A covering both middles.
But B supplying *both* extremes is not necessary: explicit unique-NE
game succ [[2,4],[4,6],[3,5],[1,7],[1,8]], util [[4,3,2,1],[2,1,3,4],
[4,1,2,3]] splits extremes B->0, C->3, with B's spare move covering
middle terminal 2. The sharp contrast is A covering both middles
(forced in 3/1/1) vs exactly one middle (2/2/1).

## 3. Replication lemma [Proven]

**Lemma.** If a situation's play visits only A positions and ends at
terminal t, then flipping b or c does not change the outcome. Hence if
A's bits alpha force terminal 1 along an A-only path, then (alpha,b,c)
is a NE in every slice in which terminal 0 is not realizable by any
A deviation, and in no slice where 0 is realizable.

*Proof.* B/C moves are never used on the play, so their flips leave the
outcome at 1; A can improve on utility 3 only by reaching terminal 0
(utility 4). ∎

**Conditional theorem [Proven].** If an A-only path from the initial
position reaches an A move to terminal 1, and terminal 0 is realizable
in at most one slice, then #NE >= 3.

This is exactly the clean extremal regime. [Sampled] 4 of 8 sampled
3-NE games have all three NE of this replicated form (same alpha, outcome
terminal 1, three slices), with terminal 0 realizable in exactly one
slice because reaching B's gate requires C's nonterminal move (or vice
versa): both singleton bits are pinned, not just the gatekeeper's.

## 4. Clean extremal construction, verified by hand [Proven upper bound]

Owners 0,0,0,1,2; succ = [[1,7],[2,7],[3,6],[4,8],[4,5]]
(terminals 5,6,7,8 = 0,1,2,3); util = [[4,3,2,1],[2,1,4,3],[3,4,2,1]].
Outcome by alpha (rows) and slice (b,c) = 00,01,10,11 (columns),
4 = infinity:

    alpha=000:  4 0 3 3
    alpha=001:  1 1 1 1
    alpha=010..111 (all other alpha): 2 2 2 2

Reading: alpha=001 walks 0-1-2-terminal1 (A-only, replicated). alpha=000
walks 0-1-2-B-C; terminal 0 occurs only in slice 01 (B passes to C, C
arms 0); B arming (b=1) ends at terminal 3; slice 00 cycles. Every other
alpha ends at terminal 2, from which A deviates to alpha=001/terminal 1.
NE check: (001,b,c) is NE except slice 01, where A deviates to 000 and
gets terminal 0 — three NE. (000,0,1) has outcome 0 but B flips to
(000,1,1), outcome 3, and U_B(3)=3 > U_B(0)=2. All remaining situations
admit an A deviation to terminal 1 or 0. Hence exactly 3 NE. This
simplifies the solver witnesses to a chain A->A->A->{1 or B->C->{0,3}}
with all other A choices collapsing to terminal 2.

## 5. Subgame candidates [Proven, using Boros-Gurvich-Makino]

Hypotheses used: BGM Theorem 1 requires a terminal DG game with |T|<=3
(every terminal beats infinity for every player — inherited here, since
utilities are unchanged) and, for a terminal NE, some terminal reachable
from the initial position (argued inline below for terminal 1, resp. 2).
No reachability-from-every-position is required by that theorem.

Fix b=0. No move then enters terminal 0 (A cannot, C enters 3, B's fixed
move is nonterminal), so deleting terminal 0 and giving B's position to
a dummy player with one move yields a terminal DG game with terminals
{1,2,3}. Terminal 1 is reachable there: a realizing play for 1 either
avoids B or visits B with b=0 (b=1 would have ended at 0). By
Boros-Gurvich-Makino Theorem 1 (|T|<=3, terminal NE when a terminal is
reachable), there is a terminal situation sigma^B with b=0, outcome in
{1,2,3}, from which A and C cannot improve keeping b=0. It is a full NE
unless B's flip improves; a flip changes the outcome only if the flipped
play visits B, in which case the outcome is 0. So blocking implies
U_B(0) > U_B(outcome(sigma^B)). Symmetrically, fixing c=0 gives
sigma^C, outcome in {0,1,2}, A and B best-responding, blocked only if
C's flip reaches terminal 3 with U_C(3) > U_C(outcome(sigma^C)).

This proves NE candidates exist in both disarmed slices and characterizes
exactly how they can fail. It does not by itself count to three:
sigma^B and sigma^C may coincide or both be blocked, and the flipped
situations (outcomes 0 and 3) can in turn be blocked by the other
singleton / by A. Closing that case analysis without the solver is the
open structural step.

## 6. What sampling shows [Sampled, not proof]

Eight diverse 3-NE games (random-objective CP-SAT, `samples_311.json`,
analyzed by `analyze.py`): every one has exactly one move to terminal 0,
from a singleton (forced by §2); terminal 0 realizable in 1 slice (5/8)
or 2 slices (3/8); NE outcomes are all terminal 1 (4/8), all terminal 0
(2/8), or mixed (2/8). So there are at least two extremal regimes —
replicated terminal-1 NE (§3-4) and terminal-0 NE where the gatekeepers
cannot profitably disarm — and no single NE-outcome invariant. Any human
proof must handle both regimes; a proof only for the replicated regime
is incomplete.

An abstract outcome-function relaxation (arbitrary f(alpha,b,c) with
0 only if b=1, 3 only if c=1, middle-rank constraints, all terminals
realized) admits #NE <= 2, so slice/outcome counting alone cannot prove
the bound: graph path-consistency (irrelevant bits, reachability) is
essential. [Computational check in final review; abstract outcome
function reproduced in `independent-review.md` §5e.]

## 6b. Slice lemmas and two proved cases [Proven, independent review]

Let V(b,c) = A's best achievable utility in slice (b,c). Dichotomies:
arming B gives terminal 0 or leaves outcome unchanged; arming C gives
terminal 3 or unchanged. Hence V(1,0)=4, V(0,0)=3, V(0,1) in {1,2,3},
V(1,1) in {1,2,3,4}, V(1,1)>=V(0,1). Cases V(1,1)=3 and V(1,1)=2 are
now human-proved to have #NE>=3 (replication; resp. NE in slices
(0,1),(1,1) plus a second NE in (1,1) by flipping the unvisited
terminal-1-edge A position). Remaining cases: V(1,1)=1 (subgame chains
terminate in NE but distinctness/third NE unforced) and V(1,1)=4 (hard
case; explicit abstract outcome function satisfying all slice/dichotomy
constraints with exactly 2 NE shows fixed-destination route consistency
is essential). Full proofs: `independent-review.md` §§2-5.

## 7. Unexplained remainder [Unresolved]

- No solver-free proof that #NE >= 3 for all of S(0,0,0,1,2;4), nor that
  #NE >= 1 for S(0,0,1,1,2;4) beyond the computational bound. Human proof
  now covers V(1,1)=2,3; gaps are V(1,1)=1 (distinctness/multiplicity)
  and V(1,1)=4 (route consistency), plus human proof that A covering
  both middles forces #NE>=2 in 2/2/1, and any explanation of the
  terminal-0-only strengthening.
- Whether the budget phenomenon generalizes (majority player, T=4,
  larger m; or T>4) is untested.
- Novelty: no prior work found on minimum NE counts over such structural
  classes or the gatekeeper-budget phenomenon; absence in indexed sources
  is not proof of novelty.

## 8. Prior art

- Gurvich 2021, Catch 22 formulation: https://arxiv.org/abs/2111.06278
- Butyrin-Gurvich-Lutsenko-Naumova-Peskin 2024, multistage Catch-22
  counterexample; unique-cyclic and C0 open: https://arxiv.org/abs/2406.14587
- Boros-Gurvich-Makino 2025, play-once NE and terminal |T|<=3 NE:
  https://arxiv.org/pdf/2503.17387

## Files

- `sample_optima.py` — diverse extremal sampling (random objective, NE cap)
- `samples_311.json`, `analysis_311.txt` — sampled 3-NE games + invariants
- `samples_221.json`, `analysis_221.txt` — sampled 1-NE games + invariants
- `clean_311.json` — hand-verified clean construction (§4)
- `independent-review.md` — independent challenge, slice lemmas, proved cases, gaps
- `samples_311_req0.json`, `analysis_311_req0.txt` — terminal-0-only samples
- `analyze.py` — plain-enumeration structural analyzer (no solver)
