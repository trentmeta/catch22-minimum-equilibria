# Corrections addendum — waves 22–30

Date: 2026-12-18.

These corrections travel with the waves 22–30 update in WAVES22-30.md.
Where a corrected statement below supersedes an earlier statement, the
corrected form is the one to cite. **C0 remains open and no counterexample
was found.** These results were found independently; priority is uncertain
and no novelty, priority, first, or discovery claim is made.

Labels: **[Proven]**, **[Computational]**, **[Unresolved]**, **[Failed]**.

## Waves 22–30 corrections

- **proof22 — abstract survivor count and shapes322 total.**
  The abstract survivor count was corrected from 140 to 142, due to a
  rescue_possible aside-swap bug. The boundary-0 exclusion stood throughout.
  The shapes322 m = 8 total was corrected from 7,228 to 7,560.
  Subsequently, **[Proven modulo prior lemmas + finite SAT]** the proof23
  kill of pppqpqq b = 2 for all m via phiblock brought the abstract
  survivor count back from 142 to 140. The current count is 140, reached
  by that route — not by the earlier, incorrect 140.

- **proof23/proof24 — W3/X3 blocker classification.**
  The W3/X3 blocker classification was corrected twice. The statement
  "no beta guard blocks R" is **[Failed]** / false: a w-armed beta guard
  can be the sole blocker. B_R was corrected accordingly.

- **proof24 — location of u_w in the PF-b before-form.**
  The proof23 statement placing u_w in P in the PF-b before-form is
  impossible. Corrected form: u_w is in A. This is the form used by the
  **[Proven]** u_w in A attainer barrier.

- **proof27 — proof26 Lemma-2 blocker-between statement.**
  The proof26 Lemma-2 blocker-between statement is false as stated; an
  explicit countermodel exists. Corrected form: the pass-all form. The
  **[Computational, modulo prior lemmas/phiblock]** exclusion of contracted
  covering-7 shapes for m ≤ 9, 10/10 types, is stated with this correction
  in place.

- **proof28/proof29 — e_v type-B and an omitted subcase.**
  e_v type-B is impossible. The c_h = w subcase had been omitted and is
  now included.

- **proof30 — shield Lemma3(i) and the shield_q UNKNOWN.**
  The proof29 shield Lemma3(i) was corrected. The proof29 shield_q UNKNOWN
  result was an artefact of CPU contention, not an open case in that scope:
  **[Computational]** exact-layout shield_q checks are UNSAT at 29/29 and
  7/7, together with 11 drop-relaxations (proof30).

## Standing corrections from earlier waves

These earlier corrections remain in force and are not superseded by the
waves 22–30 update:

- The disarming lemma L3 is false; an erratum was issued and the headline
  restricted minima results were unaffected.
- Wave 7: the w = none bound was wrong, with a guard-removal gap.
- Wave 8: AF predecessor stability is false.
- Wave 9: the S-tail / both-guards statements are conditional as corrected.
- proof21: abstract survivors 142, not 140; shapes322 total 7,560, not
  7,228. (See also the proof22/proof23 sequence above, which is how the
  survivor count returned to 140.)
- proof22 W3 / proof23 X3–X4: the w-armed beta guard correction, settled
  in wave24 as recorded above.

## Status reminders tied to these corrections

- **[Unresolved]** Full C0 — open, no counterexample.
- **[Computational]** Sink m = 10 at 13,082 / 54,746 UNSAT is partial
  progress, not a theorem; 41,664 cases remain and boundary-1 with
  |S| = 7 is [Unresolved].
- **[Unresolved]** The full cleaning triple and pure T-beta sum = 0 / R1.
- **[Failed]** Bare covering-all + reversal incompatibility (proof28), and
  R1/R2/R3 closure from local data.
