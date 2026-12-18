# Catch-22 — waves 22–30 update

Date: 2026-12-18.

**Status: C0 (terminal Catch-22) is still open. No counterexample was found.**

These results were found independently. Priority is uncertain. No novelty,
priority, first, or discovery claim is made for any result in this update.
Internal terminology may hide equivalent results stated under other names.
A prior-art gate specific to the waves 22–30 results was run 2026-12-18
(see PRIOR-ART-GATE-WAVES22-30.md): no exact match was found in the
sources checked, and priority remains uncertain.

Labels used throughout: **[Proven]**, **[Computational]**,
**[Unresolved]**, and **[Failed]**. A result labelled
[Proven modulo prior lemmas …] or [Computational, modulo …] depends on the
named earlier lemmas and, where stated, on finite enumeration; it is not
presented as a standalone human proof. Partial enumeration counts are
progress within a stated scope, not theorems.

## Summary

Since the 2026-12-17 milestone, nine further waves (22–30) landed.

The cleanest progress is on the sink side: contracted covering-7 shapes are
excluded for m ≤ 9 across all 10 types, and the m = 10 enumeration has
reached 13,082 / 54,746 UNSAT with no SAT and no unresolved UNKNOWN in the
completed scopes. The m = 10 count is partial progress only — it is not a
theorem and does not exclude the remaining cases.

Cleaning sharpened the near-miss considerably (best key 1, previously 3/7),
but the full cleaning triple remains [Unresolved]: there is no FULL example
and no exclusion proof. Router work proved the A-stable result and a
corrected shield classification; pure T-beta sum = 0 / R1 remains
[Unresolved].

## Sink results

- **[Computational, modulo prior lemmas/phiblock]** Contracted covering-7
  shapes are excluded for m ≤ 9, all 10/10 types (proof26). The m = 9 scope
  completed at 34,002 / 34,002 UNSAT, audit PASS.
- **[Computational]** Sink m = 10 cumulative enumeration stands at
  13,082 / 54,746 UNSAT, with 41,664 remaining (proof27–30). No SAT and no
  unresolved UNKNOWN occurred in the completed scopes. Survivors remain at
  140. Boundary-1 with |S| = 7 remains [Unresolved]. Six of the ten types
  are excluded for m ≤ 10. **This m = 10 count is partial and is not a
  theorem.**
- **[Proven modulo prior lemmas + finite SAT]** The pppqpqq b = 2 case is
  killed for all m via phiblock; abstract survivors go from 142 to 140
  (proof23). The 142 figure was itself a correction made in proof22; see
  CORRECTIONS-ADDENDUM.md.

See SINK-BOUNDARY-UPDATE.md for the sink counts in one place.

## Router results

- **[Proven]** Router A-stable result, in the stronger same-branch form;
  the R1 PF-a escape is eliminated, leaving w PF-b only (proof23).
- **[Proven]** Predecessor-arming, the u_w in A attainer barrier, the E1/E2
  dichotomy, attainer-interval counting, p-geography / earliest-witness,
  and the corrected shield_q classification (proof24–30).
- **[Failed]** R1/R2/R3 closure from local data.
- **[Unresolved]** Pure T-beta sum = 0, and R1 in full.
- **[Computational]** Router items = 10 PF-b shards stand at a cumulative
  225 / 330 UNSAT as of proof29, with the strong2 caveat.
- **[Computational]** Exact-layout shield_q checks are UNSAT at 29/29 and
  7/7, together with 11 drop-relaxations (proof30).

## Cleaning results

- **[Unresolved]** The full cleaning triple — crit-all + stage-all + gate +
  max + sigma-extremal — and the shield crit joint condition: no example
  and no exclusion proof (proof22–30).
- **[Computational]** Near-misses: s703 reaches crit 4/5, missing only
  crit_gate (proof25); key1insdist at m = 17 reaches crit 5/6, missing
  crit_6 only; key1stage at m = 13 reaches crit-all with stage_y = 4 only
  (proof30, 7,789,564 games, FULL 0). None of these is a FULL example.
- **[Failed]** Bare covering-all + reversal incompatibility is false
  (proof28). The live version with stage-all + max + ext + gate remains
  [Unresolved].
- **[Computational]** Additional parallel agents in proof24: a SAT/CEGIS
  shard produced no FULL example, and a gadget search over 1,107,456 games
  produced no FULL example.
- **[Proven]** Cleaning structural lemmas in the W/X/Y/Z/T series narrowing
  branches (a)/(b)/(c), moved-S necessary conditions, and the T6/T7 stage
  obstructions (proof22–30).
- **[Failed] / [Unresolved]** Composition of those structural lemmas into
  an exclusion of the full triple.

## What remains open

- **[Unresolved]** Full C0. It is open; no counterexample was found.
- **[Unresolved]** Boundary-1 with |S| = 7 on the sink side, and the
  remaining 41,664 m = 10 sink cases. The m = 10 enumeration is partial,
  not a theorem.
- **[Unresolved]** The full cleaning triple and the shield crit joint
  condition.
- **[Unresolved]** Pure T-beta sum = 0 / R1 on the router side.

## Corrections

All corrections from waves 22–30 travel with this update; see
CORRECTIONS-ADDENDUM.md. In particular, the abstract survivor count was
corrected 140 → 142 in proof22 before the proof23 kill returned it to 140,
and several lemma statements from proof23–proof29 were corrected in later
waves. Earlier corrections, including the false disarming lemma L3, also
remain in force.
