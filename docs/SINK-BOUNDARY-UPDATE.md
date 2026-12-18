# Sink boundary update — waves 22–30

Date: 2026-12-18.

This update records the sink-side counts as of wave 30. It supplements the
earlier sink-boundary summary; the definitions there are unchanged. In
particular, "boundary" is defined explicitly in that summary and differs
from the sink equilibrium notion of Goemans et al. (2005), which concerns
sets with no outgoing arcs.

**C0 remains open. No counterexample was found.** These results were found
independently; priority is uncertain and no novelty, priority, first, or
discovery claim is made.

Labels: **[Proven]**, **[Computational]**, **[Unresolved]**, **[Failed]**.

## Earlier sink results carried forward

- **[Proven]** |S| = 3, 4 (rectangle), and 5 have boundary ≥ 2 for all
  m, n, T.
- **[Proven modulo prior lemma chain + finite enumeration]** |S| = 6 has
  boundary ≥ 2, so a minimal sink has |S| ≥ 7, with the dependencies named
  in the earlier milestone summary.
- **[Proven modulo prior lemmas + finite enumeration]** Covering |S| = 7
  with boundary 0 is excluded across all 10 types. The boundary-0 exclusion
  stood throughout the proof22 survivor-count correction (see
  CORRECTIONS-ADDENDUM.md).
- **[Unresolved]** Boundary-1 with |S| = 7, including large support and
  tightness.

## Waves 22–30 sink results

- **[Computational, modulo prior lemmas/phiblock]** Contracted covering-7
  shapes are excluded for m ≤ 9, all 10/10 types (proof26). The m = 9
  scope completed at 34,002 / 34,002 UNSAT, audit PASS. This statement
  incorporates the proof27 correction to the proof26 Lemma-2
  blocker-between statement, whose corrected form is the pass-all form
  (see CORRECTIONS-ADDENDUM.md).

- **[Proven modulo prior lemmas + finite SAT]** The pppqpqq b = 2 case is
  killed for all m via phiblock (proof23), taking abstract survivors from
  142 to 140. The 142 figure was the proof22 correction of an earlier,
  incorrect 140 (rescue_possible aside-swap bug); the current survivor
  count is 140.

- **[Computational]** Sink m = 10 cumulative enumeration (proof27–30):
  - 13,082 / 54,746 UNSAT;
  - 41,664 cases remaining;
  - no SAT and no unresolved UNKNOWN in the completed scopes;
  - survivors remain at 140;
  - 6/10 types are excluded for m ≤ 10;
  - boundary-1 with |S| = 7 remains **[Unresolved]**.

  **The m = 10 count is partial progress within the stated scope. It is
  not a theorem**, it does not exclude the remaining 41,664 cases, and it
  does not settle boundary-1 with |S| = 7.

## Counts at a glance

| Scope | Count | Label |
|---|---|---|
| Contracted covering-7, m ≤ 9, 10/10 types | excluded; m = 9 completed 34,002 / 34,002 UNSAT, audit PASS | [Computational, modulo prior lemmas/phiblock] |
| Sink m = 10 cumulative | 13,082 / 54,746 UNSAT, 41,664 remaining, survivors 140 | [Computational] — partial, not a theorem |
| Types excluded for m ≤ 10 | 6/10 | [Computational] |
| Boundary-1, \|S\| = 7 | open | [Unresolved] |
| Full C0 | open, no counterexample | [Unresolved] |
