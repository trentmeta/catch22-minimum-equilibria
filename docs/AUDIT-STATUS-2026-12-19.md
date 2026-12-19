# Audit status 2026-12-19

Found independently, priority uncertain, no novelty claim.

C0 (every finite terminal deterministic graphical game has a pure
stationary Nash equilibrium) and its terminal variants remain
**[Unresolved]**: not solved, and no counterexample is claimed.
Multistage Catch-22 was disproved by Butyrin, Gurvich, Lutsenko,
Naumova and Peskin (arXiv:2406.14587, 2024); the unique-cyclic form
and C0 remain open (Gurvich, arXiv:2111.06278, 2021). Play-once games
and terminal games with at most three terminals have Nash equilibria
(Boros, Gurvich and Makino, arXiv:2503.17387, 2025); four terminals is
the first open terminal case.

Work after the 2026-12-18 correction
(`docs/CORRECTION-AND-A11-2026-12-18.md`) is under internal audit and
is not published here. In particular, the following remain
**[Unresolved]** and are not claimed: a general lower bound of 2 for
singleton-start owner splits (1,b,c) with b,c >= 2 in class S;
exclusion of the zero-NE cell in the internal reduction; exact minima
for infinite owner-split families; labelled-slot attaining examples
for (a,1,1) with singleton start and a > 2. Bounded computational
searches, where reported in this repository, are **[Computational]**
results over their stated finite scope only and are not general
proofs.

Prior-art status: the prior-art gate is **not clean**. Searches to
date are indexed-source and snippet-level for several formulations;
GitHub/GitLab code search, Zenodo, and full-text checks of all closest
papers are incomplete. The only supported statement is: no exact
match was found in the sources checked. Absence in indexed sources is
not proof of novelty, and no first, novel, or discovery claim is made
for the restricted minima, the (a,1,1) minimum, or the owner-split
threshold. Decision-list acyclicity is a direct application of
Kukushkin's simple-game-form theorem (MPRA Paper No. 11802, 2008;
International Journal of Game Theory 40(1), 2011, 147-177,
doi:10.1007/s00182-010-0231-0) and is not new. The (a,1,1) proof came
from an external review supplied 2026-12-18 and was audited here; see
the correction document for attribution.

Labels: **[Proven]** human proof in `docs/`; **[Computational]** exact
finite solver/enumeration result over its stated scope;
**[Unresolved]** open; **[Failed]** false as stated. Qualifiers
(class S, counting convention, start owner, terminal count) are part
of each claim and must be quoted with it.

License: code MIT (`LICENSE`); research documents CC BY 4.0
(`LICENSE-docs`), with the attribution above.
