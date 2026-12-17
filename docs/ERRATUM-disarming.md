# Erratum — false disarming lemma L3 (2026-12-16)

Lemma L3 in `docs/independent-review.md` §2 is false as stated.
Counterexample in class S(0,0,0,1,2;4): owners 0,0,0,1,2;
succ [[4,7],[3,6],[4,7],[1,5],[1,8]];
util [[4,3,2,1],[2,4,1,3],[1,4,3,2]] (terminals 5..8 = 0..3).
Situation 10001 is an NE with outcome terminal 2. Disarming the chosen
terminal move at position 4 (to terminal 3 ≠ 2) gives 10000, same
outcome 2, but 10000 is not an NE: player 0 deviates to 01000 and
reaches terminal 1. The armed move to player 0's worst terminal was a
deterrent.

Withdrawn as unproved (not shown false): the canonical-slice derivation
in L3, the claim that NE cannot all lie in slice (1,1), and the claim
that both subgame candidates cannot be blocked. The attribution to
Boros–Gurvich–Makino Lemma 7 was an invalid adaptation.

Unaffected: terminal-edge budget lemma, L1 dichotomies, L2 slice values,
L4, the human-proved V(1,1)=2 and V(1,1)=3 cases, §4
subgame-candidate/blocking analysis, and all computational headline
minima (1, 3, 1), which never used L3 and were re-verified solver-free
(m=5) / by SAT rerun (m=6) in the disarming audit.

The original text in `docs/independent-review.md` is preserved for
history; this erratum supersedes the L3 claims above.
