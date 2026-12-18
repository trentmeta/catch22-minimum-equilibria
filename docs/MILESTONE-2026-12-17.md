# Catch-22 milestone update — published 2026-12-17

Date prepared: 2026-12-17. C0 (terminal Catch-22) is still open. No counterexample found. No novelty/priority claim is made; see PRIOR-ART-GATE.md.

## Results

| Result | Label | Scope |
|---|---|---|
| Min #NE = 1, owners 2/2/1, m=5, T=4 | [Computational] | Restricted class S only; labelled + quotient counting; no DRAT |
| Min #NE = 3, owners 3/1/1, m=5, T=4 | [Proven] human lower bound + attaining example; also [Computational] | Class S only; proof in HUMAN-PROOF-311.md, no L3, no solver load-bearing |
| Min #NE = 1, owners 2/2/2, m=6, T=4 | [Computational] | Class S only |
| Decision-list improvement graph acyclic, all k,n,T,owners,exits,preferences | [Proven] | Decision lists; see DECISION-LIST.md |
| Binary one-terminal-move DG games have pure NE; any binary C0 counterexample needs a position with no terminal move | [Proven] | Binary only; arity >=3 sharp by explicit example |
| Sink SCC boundary >=2 for |S|=3,4,5; |S|=6 boundary>=2 modulo prior lemma chain + finite enumeration; minimal sink |S|>=7 | [Proven] / [Proven modulo chain] as stated | See SINK-BOUNDARY.md with dependencies named |
| Covering |S|=7 boundary-0 excluded, all 10 types | [Proven modulo prior lemmas + finite enumeration] | Boundary-1 |S|=7 [Unresolved] |
| No NE-free binary game m<=6, T=4 or T=5 | [Computational] | Minimal normal form only |
| Binary m=7,T=4 | [Unresolved] | Timeout, not evidence |
| Full C0 | [Unresolved] | Open T>=4 |

Corrections travel with this update: disarming L3 false (erratum published); wave7/8/9/10 lemma corrections; proof21 survivor count 142 not 140; shapes322 total 7,560 not 7,228. See CORRECTIONS.md.

## Correction note 2026-12-18

Decision-list acyclicity in the table above is a direct application of
Kukushkin's simple-game-form theorem (MPRA 11802, 2008; Int. J. Game
Theory 40(1), 2011) and is not claimed as new. Contribution lemmas
(C3)/(C4) in HUMAN-PROOF-311.md §2 needed a `V(1,1)=4` qualifier for
their exact counts; the 3/1/1 result is unaffected. Owners a/1/1
(a >= 2, any start owner) have exact minimum #NE 3, distinct-edge
counting [Proven], extending 3/1/1; see
`CORRECTION-AND-A11-2026-12-18.md`.
