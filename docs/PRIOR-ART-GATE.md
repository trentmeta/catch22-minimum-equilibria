# Prior-art gate — 2026-12-17

Verdict: **No exact match found for decision-list, sink-boundary bound, or 1/3/1 minima in literature/arXiv, GitHub/GitLab, Zenodo/OEIS/claim boards searched. Priority UNCERTAIN. No novelty/first/discovery claim allowed.**

Why uncertain: internal terminology (decision list, sink boundary, class S) may hide equivalent results under other names; Boros et al. 2012 full text unchecked (paywalled, condition iii = C0); web index missed trentmeta's own repo by exact name, so GitHub/GitLab null is weak; Zenodo search not API-exhaustive; 2026 arXiv crawl lag.

Closest prior art, must cite:
- Gurvich arXiv:2111.06278 (11 Nov 2021) Catch-22 source.
- Butyrin et al. arXiv:2406.14587 v2 23 Dec 2024 multistage counterexample, C0 open.
- Boros-Gurvich-Makino arXiv:2503.17387 Mar 2025 play-once NE, terminal |T|<=3 NE, C0 conjectured/open, improvement-cycle conditions open question. No decision list/binary/sink/minima in full text.
- Boros et al. arXiv:2202.11554 edge-symmetric terminal NE.
- Anderson-Gurvich-Hansen 2010 restricted improvement acyclicity, distinguish.
- Goemans-Mirrokni-Vetta FOCS 2005 sink equilibrium concept, boundary definition differs, define ours explicitly.
- OEIS: N/A, only maximal totally mixed sequences A000459 etc.
- Hexagon Dec 2026 maximum regular NE binary normal-form, opposite direction, distinguish.

Recommended wording: "found independently; not aware of these statements in published literature; priority uncertain."

Before publishing: obtain Boros 2012 full text, direct arXiv listing recheck, repeat search.

## Correction 2026-12-18

The verdict above is superseded for decision lists: an exact precedent
was found after this gate was written. Decision-list acyclicity is a
direct application of Kukushkin, "Acyclicity of improvements in finite
game forms", MPRA Paper No. 11802 (2008), printed p. 10, eq. (3.2),
Theorem 3.3; journal version Int. J. Game Theory 40(1) (2011) 147-177,
doi:10.1007/s00182-010-0231-0. No novelty claim for decision-list
acyclicity. Boros et al. 2012 full text has since been read: §§2.7-2.9
and §3 concern lazy uniformly best-response (uniform, all initial
positions) dynamics, separate from unrestricted fixed-initial-position
improvements. For the a/1/1 exact minimum 3 (a >= 2, any start owner,
distinct-edge) and the owner-split threshold added 2026-12-18, no
exact match was found in the sources checked for this correction
(literature/arXiv on terminal DG games including Gurvich 2111.06278
and Boros-Gurvich-Makino 2503.17387, Kukushkin simple game forms, and
GitHub/web multiplicity phrasings); internal terminology (class S,
owner counts) may hide equivalent results under other names, GitHub/
GitLab/Zenodo/OEIS coverage is not exhaustive, and the Kukushkin
journal-version internal numbering was not read (paywalled).
**Priority remains UNCERTAIN. No novelty/first/discovery claim is
allowed.** See `CORRECTION-AND-A11-2026-12-18.md`.
