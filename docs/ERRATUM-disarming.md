# Erratum — false disarming lemma L3 (2026-12-16)

Preserve original history: do not rewrite/delete the original
`docs/independent-review.md` text silently. Add a dated correction note at
the top of that file and inline strikethrough/erratum markers at the
affected lines, or add `docs/ERRATUM-disarming.md` and link it from
README.md, docs/STRUCTURE.md §6b, and docs/independent-review.md.
Suggested erratum text:

> **Erratum (2026-12-16): Lemma L3 in §2 below is false as stated.**
> Counterexample in class S(0,0,0,1,2;4): owners 0,0,0,1,2;
> succ [[4,7],[3,6],[4,7],[1,5],[1,8]];
> util [[4,3,2,1],[2,4,1,3],[1,4,3,2]] (terminals 5..8 = 0..3).
> Situation 10001 is an NE with outcome terminal 2. Disarming the chosen
> terminal move at position 4 (to terminal 3 ≠ 2) gives 10000, same
> outcome 2, but 10000 is not an NE: player 0 deviates to 01000 and
> reaches terminal 1. The armed move to player 0's worst terminal was a
> deterrent. Hence the canonical-slice derivation in L3, the claim that
> NE cannot all lie in slice (1,1), and the claim that both subgame
> candidates cannot be blocked are **withdrawn as unproved** (not shown
> false). The attribution to Boros–Gurvich–Makino Lemma 7 was an invalid
> adaptation.
>
> Unaffected: terminal-edge budget lemma, L1 dichotomies, L2 slice
> values, L4, the human-proved V(1,1)=2 and V(1,1)=3 cases, §4
> subgame-candidate/blocking analysis, and all computational headline
> minima (1, 3, 1), which never used L3 and were re-verified
> solver-free (m=5) / by SAT rerun (m=6) in the disarming audit.

Inline edits proposed (only after owner approval):
1. independent-review.md:59 heading → "## 2. Slice lemmas [L1, L2, L4 Proven; L3 withdrawn — see erratum]"
2. :82-85 delete/qualify last sentence as unproved.
3. :87-95 mark L3 [Withdrawn — false], keep text for history with erratum pointer.
4. :259-265 remove "disarming L3" and "both candidates cannot be blocked" from proved list.
5. :271-275 add canonical-slice / not-all-(1,1) / both-blocked to gaps.
6. STRUCTURE.md:183 pointer → "independent-review.md L1/L2/L4 and §3 (L3 withdrawn, see erratum)".
No changes needed: README.md, WRITEUP.md, AUDIT.md, REPRODUCE.md, code/,
certificates/, witnesses/ (except optional erratum link in README layout).
