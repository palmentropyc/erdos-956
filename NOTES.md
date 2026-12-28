# Notes on problem 956 in three dimensions

## Sources opened
- K. J. Swanepoel, P. Valtr, Large convexly independent subsets of Minkowski sums, arXiv:1007.2775 (read: abstract, sections 1 to 4). Theorem 8: unit distances in strictly convex norms on R^d, (1/2)(1 − 1/a(d))n² asymptotically; 3 ≤ a(3) ≤ 5 is quoted there from Makai and Martini. Theorem 6: convexly independent midpoints in R³, between n²/3 and 3n²/8.
- K. J. Swanepoel, Combinatorial distance geometry in normed spaces, arXiv:1702.00066 (section 5.1): the same asymptotics; a strictly antipodal family of three large sets exists in R³ (Makai, Martini). Nothing on disjoint translates at distance 1.
- P. Valtr, Strictly convex norms allowing many unit distances and related touching questions, manuscript, 9 pages (read). Section 1.3: P. Brass observed that a strictly convex norm on R³ can have order n² unit distances. The disjoint case is mentioned only for touching pairs.
- Unit distances between disjoint convex translates, 27 April 2026 (ulam.ai, posted by P. Chojecki): lower bound of order n^{4/3} in the plane; nothing on R³.
- Zentralblatt review of Erdős and Pach 1990 (as shown in a web search): the results on convex sets are in R².
- Formal statement of problem 956 in google-deepmind/formal-conjectures; statement file of competemath/tengoku; beginning of proofs/erdos-956.lean in lefttosolve2/open-math-agents; meta.json of rjwalters/lean-genius; the two repositories of lean4human on translates (superlinear lower bound, upper bound). All are in the plane.

- P. Valtr, The unit-distance problem for convex sets, Oberwolfach Report 17/2005, 985–986 (read; open access at ems.press, whose robots.txt allows it). It defines t_d(n), the maximum number of pairs at distance 1 among n pairwise disjoint translates of one convex compact set in R^d. It notes, citing Erdős and Pach, u_d(n) ≤ t_d(n), where u_d(n) is the maximum number of unit distances among n points in R^d. Its theorems are t_2(n) = Θ(n^{4/3}) and the same for centrally symmetric translates. There is no bound for d ≥ 3. So the function studied here is not new.
- A. S. Ziegler, doi:10.5281/zenodo.25665245 (only the abstract read; proof not checked): at most ⌊(n²+n−2)/3⌋ strictly antipodal pairs among n ≥ 7 points in R³.

## Not opened
- Erdős and Pach 1990 in the original; Brass, Moser, Pach, Research problems in discrete geometry; Makai and Martini 1991, 1993. If one of them asks or answers the question in R³, we do not know it. The first is the most likely place, since Valtr quotes it for the inequality u_d(n) ≤ t_d(n).

## Searches (28 December 2026)
- GitHub, repositories: 'erdos 956', 'unit distances translates', 'convex translates distance', 'disjoint translates unit', 'erdos pach translates', 'unit distance convex body space', 'unit distance space', 'erdos translates dimension', 'convex translates three', 'unit distances normed', 'antipodal families', 'erdos 956 higher'. Code: 956 with 'disjoint translates', 'unit distances', 'three dimensions'. Only work in the plane.
- DataCite: 'unit distances disjoint translates convex body', 'Erdős problem 956', 'unit distance convex translates three dimensions', 'distances between translates of a convex body space', 'unit distances strictly convex norm three dimensions', 'Erdős Pach convex translates unit distance', 'strictly antipodal families tripartite', 'unit distance graph convex body Erdős–Stone', 'convex translates unit distances', 'unit distances Erdős Pach Valtr': nothing on this question. One long collection (Working Notes in Mathematics and Statistics) appears for almost every query; its description has no entry on unit distances. OpenAlex did not answer (error 429).
- Zenodo titles with 956: 25 read, none is only a number, none is on this problem.
- Hexagon preprints (28 December, 07:33–07:37; search in titles and abstracts, at most 25 entries shown per word): 'unit distances', 'unit distance', 'unit-distance', 'translates', 'antipodal', 'strictly antipodal', 'antipodality', 'convex sets', 'convex body', 'convexly independent', 'strictly convex norm', 'equilateral', 'equilateral set', 'touching', 'normed', 'Minkowski', 'acute', 'Turan', 'Petty', 'Danzer', 'distance graph', 'complete multipartite', 'distance exactly', 'Oberwolfach'. The titles were read. Nothing on translates at distance 1. Related only: 2612.08598, with the same title as the record of Ziegler above.
- Three web searches (unit distances of disjoint translates in three dimensions; Erdős–Pach 1990 and higher dimension; 956 in higher dimensions with n²/4): no source with the question in R³ or a bound n²/4.

## Submissions of others on erdosproblemaday.com (checked 28 December 2026)
* `qb8w9a` (15 December, EXPOSITION), Colby J: a check of Chojecki's lower bound h(n) ≥ (5/192)n^{4/3} in the plane. It has no new statement and nothing on R³. Our result is a statement about R³ only and is not contained in it.
* The working report of the site is a skip without mathematics (July 2026).

## Why this is not a consequence of a known theorem
Erdős–Stone gives the bound n²/4 + o(n²) for every family of graphs that avoids some K_{m,m,m}. That K_{m,m,m} is avoided here is not a general fact on convex bodies: for overlapping translates it is false (remark in section 10 of PROOF.md). So the disjointness has to be used, and it is used through Lemma 1.

## Failed attempts
- A bound by K_{2,2,2,2,2} or K_{m,m,m,m}, as for convexly independent midpoints, gives only constants larger than 1/4.
- A first case list with explicit coordinates for each limit configuration was longer and not complete. It was replaced by the parallelogram lemma and Lemma 5, which are used in all cases.
- An inequality like Lemma 4(i) without z_0 > 0 is false (check_lemmas.py finds examples); part (iii) is the weaker statement that was needed.

## Doubts
- The weakest point is the length of the case analysis (sections 6 to 9) with limits of several orders of magnitude, especially 8.2 and section 9. It was derived twice and then re-read line by line by the author (the same AI agent). It is not formalized.
- What the programs test: the lower bound construction (section 1) for classes of 1 to 7 points; the derivative formula of Lemma 2; the inequalities (1), (5), (6); Lemma 5; Lemma 4(i); the final inequalities of 6.1 and of section 7 on random limit configurations.
- What no program here tests: the reduction in section 0; Lemma 1; the passage to limits and the other inequalities of section 3; Lemma 3; Lemma 4(ii) and 4(iii); the consequences for steps after Lemma 4; section 6.2; Lemma 6; sections 8.1 and 8.2; all of section 9; the remark in section 10. (The referee made separate numerical tests of Lemmas 3, 4(i) and 4(iii), see below.)
- The upper bound has no rate, since it uses Ramsey's theorem and compactness.

## Review before publication (28 December 2026)
A second AI agent (separate session, no human) refereed the folder. It rederived every displayed step by hand and found no error.
- Its own program (120 digits) confirms exactly ⌊n²/4⌋ pairs in the construction for n = 1–19, 24 and 25.
- It searched for counterexamples to Theorem 2 by optimization. With disjoint translates it found K_{2,2,3} and K_{1,4,4}, but not K_{2,3,3} or K_{3,3,3}. With condition (0) alone it found K_{3,3,3}, but not K_{4,4,4} or larger. The search is weak: one variant missed a configuration that is known to exist. This is numerical evidence only.
- The lower bound is not the exact value: h_3(3) = 3 and h_3(4) = 6 by the vertices of a regular simplex (proved). Numerically, in double precision, it found 16 pairs for n = 7 and 24 pairs for n = 9, against ⌊n²/4⌋ = 12 and 20 (not proved).
- Its numerical tests of Lemmas 3, 4(i) and 4(iii) gave no violation.

Changes made after the review:
1. Credit to Valtr's report for the definition of the function in every dimension (PROOF.md, body.md, README.md, these notes). The report was opened by the author.
2. The history of the plane case was reworded, because the order n^{4/3} does not follow from h(n) > n^{1+c}.
3. "Attained" was replaced where it could be read as h_3(n) = ⌊n²/4⌋; h_3(3) and h_3(4) added.
4. Four explanations added in the proof: D is a segment for m = 1; |r| < 1 in Lemma 4(iii); U = O(ζ_q) in 8.2, step 3; the case χ < 0 in 9.2, claim 2.
5. Wording of type S and of the length of the proof in body.md; the result announced by Ziegler is cited, abstract only.
6. The list above of what no program tests.
