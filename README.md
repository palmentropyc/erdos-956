# Erdős problem 956 in three dimensions: unit distances between disjoint translates of a convex set

Problem 956 asks for the largest number h(n) of pairs at distance exactly 1 among n disjoint translates of one convex set in the plane. It is answered: h(n) has order n^{4/3}. This folder does not answer it again. It treats the same question in R³. The function is not new: Valtr's Oberwolfach report defines it in every dimension d, as t_d(n), and gives no bound for d = 3. The result here is

⌊n²/4⌋ ≤ h_3(n) ≤ n²/4 + o(n²).

The class of sets is: translates of one arbitrary non-empty convex set C in R³ (not necessarily closed, bounded, strictly convex or with interior points), pairwise disjoint; if C has interior points, disjoint interiors are enough. The upper bound is the Erdős–Stone theorem together with the statement that the unit distance graph contains no K_{m,m,m} for some absolute m. This statement does not follow from a Turán type theorem, and it is false if the translates may overlap.

- `PROOF.md`: statement, complete proof, comparison with known results, limits.
- `body.md`: short version.
- `check_lower_bound.py`: the construction with ⌊n²/4⌋ pairs, 80 digits, with two controls that must be rejected.
- `check_lemmas.py`: numerical tests of single steps of the upper bound, with controls. They do not prove anything.
- `run_all.sh`: runs both (about half a minute; Python 3 with numpy, scipy, sympy, mpmath). Logs in `logs/`.
- `NOTES.md`: sources, searches, failed attempts, doubts.

Run: `PYTHON=python3 sh run_all.sh`

## References for the plane

- P. Erdős, J. Pach, Variations on the theme of repeated distances, Combinatorica 10 (1990), 261–269: upper bound O(n^{4/3}) (quoted from secondary sources; only a review was read).
- P. Valtr, The unit-distance problem for convex sets, Oberwolfach Report 17/2005, 985–986 (read): definition of t_d(n) for n pairwise disjoint translates of a compact convex set in R^d, the remark after Erdős and Pach that t_d(n) is at least the number of unit distances among n points in R^d, and the theorem t_2(n) = Θ(n^{4/3}) with an outlined construction. The manuscript "Strictly convex norms allowing many unit distances and related touching questions" was read.
- Unit distances between disjoint convex translates, 27 April 2026, note on ulam.ai posted by P. Chojecki: complete lower bound of order n^{4/3}.
- Lean proofs of the bounds in the plane exist in public repositories (for example open-math-agents and lean4human, 2026).

## Use of AI

Claude Opus 5.6, running in Claude Code, wrote the proof, the programs and the text at the request of Daniel Seijo. No human mathematician has checked it.
