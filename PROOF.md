# Unit distances between disjoint translates of a convex set in space

**Who answered the problem.** Problem 956 is about the plane. Let h(n) be the largest number of pairs at distance exactly 1 among n pairwise disjoint translates of one convex set in the plane. Erdős and Pach (1990) proved h(n) = O(n^{4/3}) and asked whether h(n) > n^{1+c} for some c > 0. Valtr announced h(n) = Θ(n^{4/3}) and outlined a construction (Oberwolfach Report 17/2005, 985–986). P. Chojecki wrote out a complete construction in April 2026, and there are Lean proofs by others (references in README.md). This note does not re-prove that and does not improve it.

**What is added.** The same question in R³. The function is not new: Valtr's report defines it in every dimension d, as t_d(n), for compact convex sets, and notes after Erdős and Pach that it is at least the number of unit distances among n points in R^d. It gives no bound for d = 3. Here we show that for d = 3 the count is quadratic, with the constant 1/4.

## 0. Statement

Let C be a non-empty convex subset of R³ (it need not be closed, bounded or strictly convex, and it may have empty interior), and let x_1, …, x_n ∈ R³ be such that the sets C + x_i are pairwise disjoint. The distance of two sets is the infimum of the distances of their points. Let h_3(n) be the largest number of pairs {i, j} with dist(C + x_i, C + x_j) = 1, over all C and all x_1, …, x_n.

**Theorem.** ⌊n²/4⌋ ≤ h_3(n) ≤ n²/4 + o(n²).

The lower bound holds for every n ≥ 1. The number ⌊n²/4⌋ is reached with C a convex polygon (a segment if n ≤ 2), and also with C a strictly convex compact set with non-empty interior. The upper bound stays true if C has interior points and the translates are only required to have disjoint interiors.

The upper bound is the theorem of Erdős and Stone together with

**Theorem 2.** There is an absolute constant m with the following property. There are no convex set C ⊂ R³ and no sets X_1, X_2, X_3 of m points each such that the translates C + x (x ∈ X_1 ∪ X_2 ∪ X_3) are pairwise disjoint and dist(C + x, C + y) = 1 whenever x and y are in different sets X_i.

Indeed, by Theorem 2 the graph of the pairs at distance 1 does not contain the complete tripartite graph K_{m,m,m}, and by Erdős–Stone such a graph has at most n²/4 + o(n²) edges.

**Reformulation.** Let D be the closure of C − C. It is closed, convex and D = −D. Then dist(C + x, C + y) = dist(x − y, D). The point 0 is in the relative interior of D, so ½D is contained in the relative interior of D, which is contained in C − C. Hence

(0) if C + x and C + y are disjoint, then x − y ∉ ½D.

If C has interior points, (0) also holds when only the interiors of C + x and C + y are disjoint, because then x − y is not in the interior of D. Below only (0) is used, not the full disjointness.

## 1. The lower bound

Let m = ⌈n/2⌉ and let ε > 0 be small, depending on m. Constants in O(·) depend on m only. Put s_k = εk and t_l = ε(m+1)l for 1 ≤ k, l ≤ m, and

  x_k = (√2 s_k, 1 − s_k², s_k),  y_l = (√2 t_l, t_l² − 1, −t_l).

For a pair (k, l) write s = s_k, t = t_l, d = s − t, σ = s + t. Then q = x_k − y_l = (√2 d, 2 − s² − t², σ). Put

  ψ = √(1−σ²), ξ = √2 d/(1+ψ), n = (ξ, √(1−ξ²), 0), N = ψ n + (0, 0, σ), P = q − N.

N is a unit vector. As √2 d − ψξ = ξ, we have P = (ξ, η, 0) with η = 2 − s² − t² − ψ√(1−ξ²). Since s² + t² = (σ² + d²)/2, ψ = 1 − σ²/2 + O(ε⁴) and d² = 2ξ² + O(ε⁴), we get

  η = 2 − (σ²+d²)/2 − 1 + σ²/2 + ξ²/2 + O(ε⁴) = 1 − ξ²/2 + O(ε⁴).

Let P', ξ' belong to another pair (k', l'). Then

  n·(P − P') = ξ(ξ−ξ') + √(1−ξ²)(η−η') = ξ(ξ−ξ') − (ξ²−ξ'²)/2 + O(ε⁴) = ½(ξ−ξ')² + O(ε⁴).

The numbers d = ε(k − (m+1)l) are different multiples of ε for different pairs, so |ξ − ξ'| ≥ ε/√2 − O(ε³), and n·(P − P') > 0 for small ε. Also n·(P + P') = 2 + O(ε²) > 0, and n·P > 0. So

(1.1) N·(P − p) = ψ n·(P − p) > 0 for all p ∈ {±P'} ∪ {−P}, for every pair (k, l).

Let D be the convex hull of all points ±P (over all pairs), a polygon in the plane z = 0 (a segment if m = 1), and C = ½D, so that C − C = D. By (1.1), D is in the half-space N·(p − P) ≤ 0, so the distance of q to D is |q − P| = 1. Hence dist(C + x_k, C + y_l) = 1 for all k, l. The points x_k have different third coordinates, so x_k − x_{k'} ∉ D for k ≠ k', and C + x_k, C + x_{k'} are disjoint; the same holds for the y_l. With ⌈n/2⌉ of the x_k and ⌊n/2⌋ of the y_l we get ⌊n²/4⌋ pairs at distance 1. ∎

*Strictly convex sets with interior points.* Let e = (0,0,1), and let η_0 > 0 be smaller than all |third coordinate of x_k − x_{k'}| and of y_l − y_{l'}, and so small that N·(P ∓ η_0 e) > 0 for all pairs. For large r let D_r be the intersection of the closed balls of radius r with centres ±(P − rN) (all pairs) and ±(η_0 e − r e). D_r is compact, strictly convex and symmetric. For a point p with N·(P − p) > 0 we have |p − P + rN|² = |p−P|² − 2rN·(P−p) + r² < r² for large r; so for large r, D_r contains all points ±P, and each is on the sphere of its own ball only. In the same way it contains a neighbourhood of 0. D_r is in the slab |z| ≤ η_0 and in the half-spaces N·(p − P) ≤ 0. So C = ½D_r has all the properties above, is strictly convex and has interior points.

## 2. A direction in which D is thin

The rest of the note proves Theorem 2. A *configuration of size m* consists of D and X_1, X_2, X_3 as above: D is closed, convex, symmetric; |X_i| = m; dist(x − y, D) = 1 for x ∈ X_i, y ∈ X_j, i ≠ j; and x − x' ∉ ½D for different x, x' in the same X_i. For every pair x, y from different sets choose the point of D nearest to x − y, in such a way that the points for (x, y) and (y, x) are opposite. We replace D by the convex hull of all these points; this changes neither the distances 1 nor (0). So D is compact.

**Lemma 1.** For all L ≥ 1 and t there is m such that every configuration of size m contains subsets Y_i ⊂ X_i with |Y_i| = t, and there are a unit vector e and a number a > 0, such that |e·p| ≤ a for all p ∈ D and |e·(x − x')| ≥ La for different x, x' in the same Y_i.

*Proof.* By John's theorem in the span of D there are an orthonormal basis e_1, e_2, e_3 and a_i ≥ 0 with Π ⊃ D ⊃ Π/3, where Π = {p : |e_i·p| ≤ a_i for i = 1, 2, 3}. So a difference Δ = x − x' of points of the same X_i is not in Π/6. There are finitely many differences and Π/6 is closed, so we can replace the a_i by slightly larger positive numbers (called a_i again) with the same property. Put f_i(p) = e_i·p/a_i. Then |f_i| ≤ 1 on D, and max_i |f_i(Δ)| > 1/6 for every difference Δ.

For s = 1, …, 7 let F_s = f_1 + s f_2 + s² f_3; so |F_s| ≤ 57 on D. If |F_s(Δ)| < 57L for three different s, then |f_i(Δ)| ≤ KL for all i, with an absolute constant K, by inverting a Vandermonde matrix. A subset of X_i in which this happens for all pairs has at most (6KL+1)³ points: otherwise two of them would be in the same cube of side 1/6 in the coordinates (f_1, f_2, f_3), which contradicts max |f_i(Δ)| > 1/6. Colour a pair x, x' of X_i with the set J of all s with |F_s(x − x')| < 57L if |J| ≤ 2, and with "large" otherwise. By Ramsey's theorem, if m is large, each X_i contains a subset Y_i of t points (t > (6KL+1)³ without loss of generality) with all pairs of the same colour, and this colour is a set J_i with |J_i| ≤ 2. As |J_1 ∪ J_2 ∪ J_3| ≤ 6, some s is in none of them. Take e = ∇F_s/|∇F_s| and a = 57/|∇F_s|. ∎

## 3. Notation, limits, first inequalities

Suppose that Theorem 2 is false. Then there are configurations of all sizes. By Lemma 1 there is a sequence of configurations with sizes tending to infinity, together with e = e_ν, a = a_ν > 0 and L = L_ν → ∞ as in Lemma 1. We rotate so that e is the same vector for all ν. The index ν is not written. The symbols o(1) and → refer to ν → ∞ and are always uniform over all points of the X_i that are considered.

**Passing to subsets.** We use the following consequence of Ramsey's theorem (for products): if a function is defined on the choices of r_1 points of X_1, r_2 points of X_2 and r_3 points of X_3, with values in a compact metric space, then after passing to a subsequence and to subsets, with sizes still tending to infinity, the function converges uniformly to a constant; if it takes finitely many values, it is constant. We do this for all functions which occur below; there are finitely many. (Some of them, for example the angle functions in sections 8 and 9, are defined in coordinates that depend on earlier limits, so this is a finite sequence of such passages, not a single one.) We also delete the two lowest and the two highest points of each class at the end, but keep the inequalities that were obtained with their help. In particular the sign of each quantity below may be assumed constant.

**Heights.** The *height* of a vector p is p_e = e·p; *horizontal* means orthogonal to e. Points of the same class X_i have different heights, and x < x' means that x, x' are in the same class and x' is higher. A *step* of X_i is Δ = x' − x with x < x' in X_i. We write Δ = u + ζe with u horizontal; so ζ ≥ La > 0, and we say that it is a step from x to x'.

**Contacts.** For x ∈ X_i, y ∈ X_j, i ≠ j, let q_ij(x, y) = x − y = P + N, where P = P_ij(x, y) ∈ D is the nearest point and |N| = 1. Then N = N_ij(x, y) satisfies

(1) N·(p − P) ≤ 0 for all p ∈ D.

Note P_ji(y, x) = −P_ij(x, y), and the same for N. Write N = ψn + ze with n a horizontal unit vector, ψ = √(1−z²), and t = z/ψ. All these carry the same indices and arguments as N. Since |P_e| ≤ a,

(2) |z_ij(x, y) − (height of x − y)| ≤ a.

If x is not the highest point of X_i, then z_ij(x, y) ≤ z_ij(x', y) − ζ + 2a ≤ 1 − (L−2)a for a higher x'; similarly z_ij(x, y) ≥ −1 + (L−2)a. So ψ > 0, n is well defined, and

(3) a = o(ψ²), a = o(ζ), a|t| ≤ a/ψ = o(ψ), a = o(|z|).

The last relation holds because the sign of z_ij may be assumed constant (it is not 0 throughout, as the heights in a class differ by more than 2a), and then z_ij > 0 for a lower point of X_i gives z_ij ≥ (L−2)a for a higher one; similarly for z_ij < 0.

Write i ≻ j if z_ij > 0. For one triple (x_1, x_2, x_3) the vectors x_1 − x_2, x_2 − x_3, x_3 − x_1 have sum 0, so |z_12 + z_23 + z_31| ≤ 3a. By a = o(|z|) the three numbers do not have the same sign. Hence ≻ has no cycle, and we may number the classes such that 1 ≻ 2 ≻ 3 and 1 ≻ 3. So

(4) z_12, z_23, z_13 > 0 and z_13 = z_12 + z_23 + O(a) for every triple.

**Symmetries.** (S1) The reflection in the horizontal plane. It reverses the order in each class and the relation ≻, and the horizontal part of the step between two given points changes its sign (because x and x' are exchanged). (S2) Replacing every X_i by −X_i. It replaces N_ij by −N_ij, reverses the order in each class and the relation ≻, and steps remain the same vectors.

**First-order inequalities.** Let Δ = u + ζe be the step from x to x' in X_i, and y ∈ X_j. As dist(x' − y, D) = 1 and all points q' with dist(q', D) ≤ 1 satisfy N_ij(x, y)·(q' − x + y) ≤ 0,

(5) N_ij(x, y)·Δ ≤ 0 ≤ N_ij(x', y)·Δ, that is, n_ij(x, y)·u ≤ −t_ij(x, y)ζ and n_ij(x', y)·u ≥ −t_ij(x', y)ζ.

With N_ji = −N_ij this gives for a step from y to y' in the second class X_j (Δ = u + ζe) and x ∈ X_i:

(5') n_ij(x, y)·u ≥ −t_ij(x, y)ζ and n_ij(x, y')·u ≤ −t_ij(x, y')ζ.

Let N = N_ij(x, y), N' = N_ij(x', y), P' = P_ij(x', y). Then x − y − P' = N' − Δ, and N·(x − y − P') = 1 + N·(P − P') ≥ 1. The same with exchanged roles gives

(6) N·(N' − Δ) ≥ 1 and N'·(N + Δ) ≥ 1, in other words N·Δ ≤ −½|N − N'|² and N'·Δ ≥ ½|N − N'|².

For a step Δ from y to y' in the second class X_j, with N = N_ij(x, y) and N' = N_ij(x, y'), we get in the same way

(6') N·(N' + Δ) ≥ 1 and N'·(N − Δ) ≥ 1, in other words N·Δ ≥ ½|N − N'|² and N'·Δ ≤ −½|N − N'|².

**Limits.** The unit vectors Δ/|Δ| converge, for the steps of X_i, to a vector v̂_i. If v̂_i is not horizontal, then u/ζ converges to a horizontal vector w_i, and we say that X_i has type S. If v̂_i is horizontal, then |u|/ζ → ∞ and u/|u| → û_i := v̂_i, and X_i has type F. Limits of N_ij, n_ij, ψ_ij, z_ij, t_ij are denoted by a bar. Since z_ij(x, y) converges uniformly, (2) shows ζ → 0, a → 0, and for type S also Δ → 0. From (5),

(7) N̄_ij·v̂_i = 0 = N̄_ij·v̂_j.

If X_i has type S, (7) shows that N̄_ij is not vertical, so ψ̄_ij > 0, t̄_ij is finite, and n̄_ij·w_i = −t̄_ij. The inequalities (5) and (5') hold for every ordered pair i ≠ j. If i ≻ j, they give

(8) n̄_ij·û_i ≤ 0 if X_i has type F, and n̄_ij·û_j ≤ 0 if X_j has type F.

## 4. Lemmas on parallelograms

In this section q_0, q_1 = q_0 + D_1, q_2 = q_0 + D_2, q_3 = q_0 + D_1 + D_2 are four points at distance 1 from D, P_ν ∈ D is the nearest point to q_ν and N_ν = q_ν − P_ν. In the applications the q_ν are differences x − y with x, y from different classes. For μ ∈ [0, 1] put

  Q = P_3 − P_0, V = D_1 − μQ, W = D_2 − (1−μ)Q, so that V + W = N_3 − N_0.

**Lemma 2.** Let f be a unit vector with f·N_ν > 0 for ν = 0, 1, 2, 3. Let ρ be the orthogonal projection onto the plane f^⊥, and r_0 = ρ(N_0), v = ρ(V), w = ρ(W). It is impossible that the parallelogram {r_0 + σv + τw : 0 ≤ σ, τ ≤ 1} is contained in the open unit disc of f^⊥ and that

(9) B(r) := v·w + (r·v)(r·w)/(1 − |r|²) > 0

for all r in this parallelogram.

*Proof.* Put β(r) = √(1−|r|²). We have N_0 + V = q_1 − p with p = P_0 + μQ ∈ D. By (1), N_1·(q_1 − p) = 1 + N_1·(P_1 − p) ≥ 1. Write N_0 + V = r + sf with r = r_0 + v, |r| < 1. As |N_0 + V| ≥ 1, we have |s| ≥ β(r). If s ≤ −β(r), then N_1·(q_1 − p) = r·ρ(N_1) + s(f·N_1) < 1, because |r| < 1, |ρ(N_1)| < 1 and s(f·N_1) < 0. This is a contradiction. So f·(N_0 + V) ≥ β(r_0 + v). In the same way f·(N_0 + W) ≥ β(r_0 + w). Adding, and using V + W = N_3 − N_0,

  β(r_0 + v) + β(r_0 + w) ≤ f·N_0 + f·N_3 = β(r_0) + β(r_0 + v + w).

But β(r_0+v+w) − β(r_0+v) − β(r_0+w) + β(r_0) is the integral over 0 ≤ σ, τ ≤ 1 of ∂_σ∂_τ β(r_0 + σv + τw) = −B/β, which is negative. ∎

In the following lemmas f is horizontal, g is a horizontal unit vector orthogonal to f, and we use the coordinates (r_g, r_e) in f^⊥. We always assume that f·N_ν > 0 for all ν and that D_1·e > 4a, D_2·e > 4a. As |Q_e| ≤ 2a, V_e and W_e are positive and at least half of D_1·e and D_2·e. Let z_ν = N_ν·e; so z_0 < z_3.

**Lemma 3.** Put R = (N_3 − N_0)·g and H = (N_3 − N_0)·e > 0. The inequalities (D_1·g)/(D_1·e) ≥ R/H and (D_2·g)/(D_2·e) ≥ R/H cannot both hold.

*Proof.* The function F(μ) = V_g H − V_e R is affine. If both inequalities hold, F(0) = (D_1·g)H − (D_1·e)R ≥ 0, and F(1) = (R − D_2·g)H − (H − D_2·e)R = (D_2·e)R − (D_2·g)H ≤ 0. So F(μ) = 0 for some μ. For this μ, v = τ(R, H) and w = (1−τ)(R, H) with τ = V_e/H ∈ (0, 1). The parallelogram is the segment from r_0 to ρ(N_3), which is in the open disc, and with δ = (R, H) we have B(r) = τ(1−τ)(|δ|² + (r·δ)²/(1−|r|²)) > 0. This contradicts Lemma 2. ∎

**Lemma 4.** Let f be the direction of the horizontal part of N_0, so that N_0·g = 0, and let A_1 = D_1·g, A_2 = D_2·g, R = N_3·g.

(i) If z_0 > 0, then A_1A_2 < 0.

(ii) If z_0 > 0 and A_1 > 0 > A_2, then for a suitable μ ∈ [0, 1]: 0 < V_g ≤ A_1, 0 < −W_g ≤ −A_2, V_g ≤ R + |A_2|. If moreover the numbers V_g, W_g are at most ε in absolute value, where ε > 0 depends only on a positive lower bound for 1 − z_3², then (D_1·e)(D_2·e) ≤ K|A_2|(R + |A_2|), where K depends on this bound only.

(iii) If −½ ≤ z_0 < 0, |z_0| ≤ 2D_1·e, |R| ≤ ¼ and A_2 ≤ 0, then A_1 > R.

*Proof.* We have r_0 = (0, z_0) and V_g + W_g = R. The number V_g is an affine function of μ with the values A_1 at μ = 0 and R − A_2 at μ = 1.

(i) Suppose that A_1, A_2 ≥ 0 (if both are ≤ 0, replace g by −g). The numbers V_g take all values between A_1 ≥ 0 and R − A_2 ≤ R. If R ≥ 0, some value is in [0, R]; if R < 0, some value is in [R, 0]. In both cases V_g and W_g = R − V_g have the sign of R or are 0. For r in the parallelogram, r_g is between 0 and R, z_0 ≤ r_e ≤ z_3, so |r| ≤ |ρ(N_3)| < 1. Further r·v = r_gV_g + r_eV_e > 0, r·w > 0 and v·w > 0. This contradicts Lemma 2.

(ii) If Q_g ≥ 0 let μ = 1. Then W_g = A_2 < 0, V_g = A_1 − Q_g ≤ A_1 and V_g = R + |A_2|. If V_g ≤ 0, then V_g and W_g are both ≤ 0 and the argument of (i) gives a contradiction. If Q_g < 0 let μ = 0. Then V_g = A_1 > 0 and W_g = A_2 − Q_g > A_2; as before W_g ≥ 0 is impossible, so W_g < 0 and V_g = R − W_g ≤ R + |A_2|. This proves the first statement. If V_g, W_g are small, the parallelogram is in a disc |r|² ≤ 1 − c with c > 0, and by Lemma 2 there is an r in it with B(r) ≤ 0, that is

(10) V_eW_e + (r·v)(r·w)/(1−|r|²) ≤ V_g|W_g|.

We have −|W_g| ≤ r_g ≤ V_g. If (r·v)(r·w) ≥ 0 we are done. If r_g ≥ 0 and r·w < 0, then (r·v)(r·w) ≥ −(r_gV_g + r_eV_e)r_g|W_g| ≥ −V_g|W_g|(r_g² + r_eV_e). If r_g < 0 and r·v < 0, then (r·v)(r·w) ≥ −|r_g|V_g(|r_g||W_g| + r_eW_e) ≥ −V_g|W_g|(r_g² + r_eW_e). In all cases V_eW_e ≤ K'V_g|W_g| ≤ K'(R + |A_2|)|A_2|.

(iii) Suppose A_1 ≤ R. As R ≤ R − A_2, there is a μ with V_g = R, W_g = 0. Then B(r) = W_e(V_e + r_e(r_gR + r_eV_e)/(1−|r|²)), where r_g = σR for some σ ∈ [0, 1], z_0 ≤ r_e ≤ z_3. We have |r| < 1: if r_e ≥ 0, then |r|² ≤ R² + z_3² = |ρ(N_3)|² < 1, and if r_e < 0, then |r|² ≤ R² + z_0² ≤ 1/16 + 1/4. If r_e ≥ 0, then B(r) > 0. If r_e < 0, then |r_e| ≤ |z_0| ≤ ½, 1 − |r|² ≥ ½, and B(r)/W_e ≥ V_e − 2|z_0|R² ≥ V_e − ¼D_1·e > 0. This contradicts Lemma 2. ∎

**Consequences for steps.** Let i ≻ j, x < x' in X_i, y < y' in X_j, with steps Δ = u + ζe, Δ* = u* + ζ*e. Lemma 4 applies to q_0 = x − y', D_1 = Δ, D_2 = Δ*, because q_1 = x' − y', q_2 = x − y, q_3 = x' − y, and the horizontal parts of the N_ν have almost the same direction. So

(11) (u·g)(u*·g) < 0 for g ⊥ n_ij(x, y') (x the lower, y' the upper point of its step).

Let ḡ be a horizontal unit vector orthogonal to n̄_ij.

(12) If X_i and X_j have type S, then w_i·w_j ≤ −1.

(13) If X_i has type S and X_j type F (or conversely), then w_i·û_j ≤ 0 (w_j·û_i ≤ 0).

(14) If X_i and X_j have type F and ψ̄_ij > 0, then û_j = −û_i.

(15) If X_i and X_j have type F and ψ̄_ij = 0, then û_i·û_j ≤ 0.

*Proof.* (12) Now ψ̄_ij > 0. Choose g ⊥ n_ij(x, y') with u·g > 0 > u*·g. In (10), V_g and |W_g| are at most u·g = O(ζ) and |u*·g| = O(ζ*). So r → (0, z̄_ij), r·v = z̄_ijζ + o(ζ), r·w = z̄_ijζ* + o(ζ*), and (10) gives ζζ*(1 + t̄_ij² + o(1)) ≤ |u·g||u*·g|. Hence (w_i·ḡ)(w_j·ḡ) ≤ −(1 + t̄_ij²). By (7), w_i·n̄_ij = w_j·n̄_ij = −t̄_ij. So w_i·w_j ≤ −1.

(13), (14) By (7), û_j·n̄_ij = 0 if ψ̄_ij > 0 and X_j has type F; so û_j = ±ḡ. By (11) in the limit, (w_i·ḡ)(û_j·ḡ) ≤ 0, respectively (û_i·ḡ)(û_j·ḡ) ≤ 0.

(15) Suppose û_i·û_j = c > 0. From |N_0 + V| ≥ 1, |N_0 + W| ≥ 1 and |N_0 + V + W| = |N_3| = 1 we get 2V·W ≤ 0. As V_eW_e > 0, with the horizontal part Q_h of Q,

(16) (u − μQ_h)·(u* − (1−μ)Q_h) < 0 for all μ ∈ [0, 1].

With μ = 0 and μ = 1: u·Q_h > u·u* > 0, u*·Q_h > u·u* > 0; so |Q_h| ≥ (c/2)M, where M = max(|u|, |u*|). We claim that n̄_ij·Q_h/|Q_h| → 0. By (1), N_0·Q ≤ 0 ≤ N_3·Q, so n_0·Q_h ≤ 2a/ψ_0 and n_3·Q_h ≥ −2a/ψ_3. Here ψ_3 < ψ_0, and it is enough to show a/ψ_3 = o(M). By (5) and (5') at the pair (x, y'), |u| ≥ t_0ζ and |u*| ≥ t_0ζ*, so M ≥ max(ζ, ζ*)/(2ψ_0). If ψ_3 ≥ ψ_0/2, then a/(ψ_3M) ≤ 4a/max(ζ, ζ*) → 0. If ψ_3 < ψ_0/2, then ¾ψ_0² ≤ ψ_0² − ψ_3² = z_3² − z_0² ≤ 2(ζ + ζ* + 2a) ≤ 5 max(ζ, ζ*), so M ≥ ψ_0/14, while a/ψ_3 = o(ψ_3) = o(ψ_0) by (3). This proves the claim. So Q_h/|Q_h| → ±ḡ. Let p, p* > 0 be the components of u, u* in the direction of Q_h. For μ = min(1, p/|Q_h|) we have (p − μ|Q_h|)(p* − (1−μ)|Q_h|) ≥ 0. So by (16) the product of the components of u and u* orthogonal to Q_h is negative, that is, u·u* < pp*. In the limit c ≤ (û_i·ḡ)(û_j·ḡ), and this is ≤ 0 by (11). Contradiction. ∎

## 5. An inequality for three contacts

**Lemma 5.** Let N_a, N_b, N_c be three vectors of the form ±N_ij(x, y) (for any classes and points), P_a, P_b, P_c the corresponding points ±P_ij(x, y), and q_a, q_b, q_c the points ±(x − y). Suppose that n_b = λn_a + κn_c with λ, κ ≥ 0, and let s be the horizontal part of q_a + q_b + q_c. Then

  n_b·(N_a + N_b + N_c − s) ≤ a(|t_b| + 2λ|t_a| + 2κ|t_c|).

*Proof.* The left side is −n_b·(P_a + P_b + P_c). By (1), n_a·(p − P_a) ≤ −t_a(p − P_a)_e ≤ 2a|t_a| for p ∈ D, and the same for b and c. With p = −P_c and p = −P_a: n_a·(P_a + P_c) ≥ −2a|t_a| and n_c·(P_a + P_c) ≥ −2a|t_c|. With p = −P_b: n_b·P_b ≥ −a|t_b|. So n_b·(P_a + P_b + P_c) ≥ −a(|t_b| + 2λ|t_a| + 2κ|t_c|). ∎

For a triple (x_1, x_2, x_3) we apply the lemma to N_12, N_23, N_31, in some order. Then s = 0. Put T = N_12 + N_23 + N_31, and T̄ for its limit. By (3), a|t| → 0 for all pairs. By (4), T̄ is horizontal. If n̄_12, n̄_23, n̄_31 are in an open half-plane, then one of the three vectors n_12, n_23, n_31 is between the two others; we may assume that it is always the same one, n_b; and the coefficients λ, κ are bounded. So

(17) if n̄_12, n̄_23, n̄_31 are in an open half-plane, then n̄_b·T̄ ≤ 0 for the one that is between the others before the limit.

## 6. At most one class of type F

**6.1. All classes have type S.** Then all ψ̄_ij > 0. By (12), w_i·w_j ≤ −1 for i ≠ j. So the angles between the three vectors are larger than π/2 and hence smaller than π, and 0 is in the interior of the triangle w_1w_2w_3. By (7) the side w_iw_j is on the line ℓ_ij = 0, where ℓ_ij(w) = n̄_ij·w + t̄_ij. This line does not contain 0, and t̄_ij ≥ 0 for i < j by (4), so t̄_ij > 0 and ℓ_ij > 0 in the interior of the triangle. So n̄_12, n̄_23, n̄_13 are the inner normals of the sides. A linear combination of them with positive coefficients (the lengths of the sides) is 0. So n̄_31 = −n̄_13 is a combination of n̄_12 and n̄_23 with positive coefficients, the three vectors n̄_12, n̄_23, n̄_31 are in an open half-plane, and n̄_31 is between the others. By (17), n̄_31·T̄ ≤ 0.

Let w* = −t̄_13n̄_13 be the foot of the perpendicular from 0 to the line w_1w_3. As w_1·w_3 < 0, it is strictly between w_1 and w_3, so ℓ_12(w*) > 0 and ℓ_23(w*) > 0. Since T̄ is horizontal,

  t̄_13 n̄_31·T̄ = (w* + e)·(N̄_12 + N̄_23 − N̄_13) = ψ̄_12ℓ_12(w*) + ψ̄_23ℓ_23(w*) − ψ̄_13ℓ_13(w*) > 0,

because ℓ_13(w*) = 0. Contradiction.

**6.2. Exactly one class X_k of type F.** Again all ψ̄_ij > 0. Use horizontal coordinates with û_k = (0, 1). By (13) the vectors w_i of the two other classes are w_i = (ξ_i, −β_i) with β_i ≥ 0, and by (12) ξ_iξ_j ≤ −1 for these two classes i, j. By (7), n̄_ik = ±(1, 0) and |ξ_i| = |t̄_ik|. The line through w_i and w_j is ℓ_ij = 0. It meets the axis (0, ·) at (0, −β*), where β* ≥ 0, and β* = 0 only if β_i = β_j = 0. Let n̄_ij = (c_1, c_2), where i < j; c_2 ≠ 0. As t̄_ij = c_2β* ≥ 0, either β* > 0 and c_2 > 0, or β_i = β_j = 0 and t̄_ij = 0.

*Case k = 1.* Reflecting, we may assume ξ_2 < 0 < ξ_3. As n̄_1i·w_i = −t̄_1i ≤ 0 and ξ_i ≠ 0, we have n̄_12 = (1, 0), n̄_13 = (−1, 0), t̄_12 = −ξ_2 > 0, t̄_13 = ξ_3 > 0. The vectors n̄_12 = n̄_31 = (1, 0) and n̄_23, c_2 ≠ 0, are in an open half-plane, and n_12 or n_31 is between the two others. By (17), (1, 0)·T̄ ≤ 0. On the other hand, with w* = (ξ_3, 0),

  ξ_3(1, 0)·T̄ = (w* + e)·(N̄_12 + N̄_23 − N̄_13) = ψ̄_12(ξ_3 − ξ_2) + ψ̄_23 n̄_23·(w* − w_3) − 0 = ψ̄_12(ξ_3 − ξ_2) + ψ̄_23c_2β_3 > 0,

because c_2β_3 ≥ 0. Contradiction. *Case k = 3* follows by the symmetry (S1).

*Case k = 2.* Let ξ_1 < 0 < ξ_3. Then n̄_12 = (1, 0), n̄_23 = (−1, 0), t̄_12 = −ξ_1 > 0, t̄_23 = ξ_3 > 0. So z̄_13 = z̄_12 + z̄_23 > 0, t̄_13 > 0, and c_2 > 0 for n̄_13 = (c_1, c_2). We write (Q_1, Q_2) for the horizontal part of Q = P_12 + P_23.

First, let Δ = u + ζe be a step of X_2 from x_2 to x_2'. Consider q_0 = x_2 − x_1, D_1 = x_1 − x_3, D_2 = Δ. Then q_1 = x_2 − x_3, q_2 = x_2' − x_1, q_3 = x_2' − x_3, and the limits of N_0, N_2 and of N_1, N_3 are −N̄_12 and N̄_23. So with f = (−1, 0), g = (0, 1) we have f·N_ν > 0. In Lemma 3, H → z̄_12 + z̄_23 = z̄_13 > 0, R → 0 and (D_2·g)/(D_2·e) = u·g/ζ → ∞. So (D_1·g)/(D_1·e) < R/H, that is, (x_1 − x_3)·g ≤ o(1). Since Q = (x_1 − x_3) − N_12 − N_23 and N̄_12·g = N̄_23·g = 0, we get Q_2 ≤ o(1).

Second, Q = P_23 − P_21. By (1), N_21·Q ≤ 0 ≤ N_23·Q, so n_21·Q ≤ o(1) and n_23·Q ≥ −o(1) for the horizontal part of Q. Both n_21 and n_23 tend to (−1, 0). So |Q_1| ≤ o(1)(1 + |Q_2|).

Third, Q = P_13 + N_13 − N_12 − N_23 and n_13·P_13 ≥ −a|t_13| = −o(1). So n_13·Q ≥ −n̄_13·T̄ − o(1). With w* = −t̄_13n̄_13, which is strictly between w_1 and w_3 because w_1·w_3 < 0, and with its first coordinate ξ* ∈ (ξ_1, ξ_3),

  −t̄_13n̄_13·T̄ = (w* + e)·(N̄_12 + N̄_23 − N̄_13) = ψ̄_12(ξ* − ξ_1) + ψ̄_23(ξ_3 − ξ*) > 0.

So n_13·Q ≥ c for a constant c > 0. But n_13·Q = c_2Q_2 + c_1Q_1 + o(|Q_1| + |Q_2|) ≤ o(1), because c_2 > 0, Q_2 ≤ o(1) and |Q_1| ≤ o(1)(1 + |Q_2|). Contradiction.

## 7. Two classes of type F whose directions are not opposite, one class of type S

Let X_i, X_j have type F, û_i ≠ −û_j, and let X_s have type S. By (14) and (15), ψ̄_ij = 0 and û_i·û_j ≤ 0. The two pairs that contain s have ψ̄ > 0. By (4), z̄_13 = z̄_12 + z̄_23. If {i, j} = {1, 2}, then z̄_12 = 1, so z̄_13 = 1 and ψ̄_13 = 0, which is impossible because s = 3. In the same way {i, j} ≠ {2, 3}. So s = 2, z̄_12 + z̄_23 = 1, and both numbers are smaller than 1; so t̄_12, t̄_23 > 0.

Let c = û_1·û_3; so −1 < c ≤ 0. Write w_2 = −λû_1 − κû_3. By (13), w_2·û_1 ≤ 0 and w_2·û_3 ≤ 0, that is, λ + κc ≥ 0 and κ + λc ≥ 0. Then λ(1 − c²) = (λ + κc) − c(κ + λc) ≥ 0, so λ ≥ 0, and in the same way κ ≥ 0. By (7), n̄_12 is orthogonal to û_1 and κn̄_12·û_3 = −n̄_12·w_2 = t̄_12 > 0, so n̄_12·û_3 > 0. In the same way n̄_23 is orthogonal to û_3 and n̄_23·û_1 > 0. So n̄_12 and n̄_23 are the unit vectors in the directions of û_3 − cû_1 and û_1 − cû_3, and n̄_12·n̄_23 = −c ∈ [0, 1). By (8), n̄_31·û_1 ≥ 0 and n̄_31·û_3 ≥ 0, so n̄_31 is a combination of n̄_12 and n̄_23 with coefficients ≥ 0. So the three vectors n̄_12, n̄_23, n̄_31 are in an open half-plane, no two of them have a negative scalar product, and each of them has a positive scalar product with n̄_12 or with n̄_23. As ψ̄_13 = 0, T̄ = ψ̄_12n̄_12 + ψ̄_23n̄_23 with positive coefficients. So n̄_b·T̄ > 0 for b = 12, 23, 31, which contradicts (17).

## 8. Two classes of type F with opposite directions, one class of type S

Let X_s have type S and let the directions of the two other classes be opposite. Choose horizontal coordinates (x, y) with unit vectors x̂, ŷ such that these directions are x̂ and −x̂. By (13), w_s·x̂ = 0, so w_s = ωŷ. By (7) for the pairs that contain s, and by (8) for the third pair, all n̄_ij are orthogonal to x̂. So n̄_ij = ±ŷ. Write i → j if n̄_ij = ŷ; for every pair either i → j or j → i.

*The relation → is not cyclic.* If it were, n̄_12 = n̄_23 = n̄_31, and by (17) ψ̄_12 + ψ̄_23 + ψ̄_31 ≤ 0. But the pairs that contain s have ψ̄ > 0.

So we may name the classes p, q, r such that p → q, q → r, p → r. In this section z_pq etc. may have any sign, and z_pr = z_pq + z_qr + O(a). By (7), t̄ = −ω for the two pairs in {pq, qr, pr} that contain s. We write

  n_ij = (−sin θ_ij, cos θ_ij), g_ij = (cos θ_ij, sin θ_ij) for ij ∈ {pq, qr, pr}; all θ_ij → 0.

Put κ = ψ̄_pq + ψ̄_qr − ψ̄_pr. Then κ > 0: if s = q, then t̄_pq = t̄_qr, z̄_pr = 2z̄_pq and ψ̄_pr ≤ ψ̄_pq = ψ̄_qr; if s = p, then t̄_pq = t̄_pr, z̄_qr = 0, ψ̄_qr = 1 and κ = 1; and in the same way κ = 1 if s = r.

**Lemma 6.** For a triple (x_p, x_q, x_r) let δ = θ_qr(x_q, x_r) − θ_pq(x_p, x_q). Then δ ≠ 0, and for horizontal unit vectors g with g → x̂, the number (x_p − x_q)·g has the sign of δ and (x_q − x_r)·g has the sign of −δ.

*Proof.* The relation (x_p − x_q) + (x_q − x_r) = x_p − x_r gives for the horizontal parts P_pr = P_pq + P_qr + κŷ + o(1). By (1), n_pq·P_pr ≤ n_pq·P_pq + o(1) and n_qr·P_pr ≤ n_qr·P_qr + o(1), so

  n_pq·P_qr ≤ −κ + o(1), n_qr·P_pq ≤ −κ + o(1); also n_pq·P_pq ≥ −o(1), n_qr·P_qr ≥ −o(1).

Let P_qr = ξg_pq + ηn_pq. As n_qr = cos δ n_pq − sin δ g_pq, we get η ≤ −κ + o(1) and −ξ sin δ + η cos δ ≥ −o(1). So −ξ sin δ ≥ κ − o(1), and |η| ≤ 2|ξ sin δ| + o(1). As δ → 0, |ξ| → ∞, η = o(|ξ|), and ξ has the sign of −δ. So P_qr·g has this sign and tends to ±∞, and (x_q − x_r)·g differs from it by at most 1. In the same way, with P_pq = ξ'g_qr + η'n_qr and n_pq = cos δ n_qr + sin δ g_qr, we get ξ' sin δ ≥ κ − o(1), and (x_p − x_q)·g has the sign of δ. ∎

The symmetry (S2) replaces N_ij by −N_ij = N_ji. So it reverses →, and the classes p, q, r become r, q, p. So we need not treat s = r. The symmetry (S1) keeps the n_ij and changes the signs of all z_ij and of the directions ±x̂; the reflection in ŷ keeps all z_ij and n̄_ij and changes the directions ±x̂. In all cases we treat a step from x to x' in a class and denote it by u + ζe with the index of the class.

**8.1. s = p.** Reflecting, let û_q = x̂, û_r = −x̂. By (11), applied to the classes p and q: if z_pq > 0, then

(18) u_p·g_pq(x_p, x_q') < 0; if z_pq < 0, then u_p·g_pq(x_p', x_q) < 0.

Indeed u_q·g > 0 for g → x̂; if z_pq < 0, then q ≻ p, and the pair in (11) consists of the lower point of X_q and the upper point of X_p. In the same way, as u_r·g < 0,

(19) if z_pr > 0, then u_p·g_pr(x_p, x_r') > 0; if z_pr < 0, then u_p·g_pr(x_p', x_r) > 0.

By (5), u_p·n_pj(x_p, y) < 0 if z_pj > 0, and u_p·n_pj(x_p', y) > 0 if z_pj < 0 (j = q, r).

If z_pq > 0 > z_pr, then u_p is in the open quadrant between −g_pq and −n_pq (at the pair in (18)) and also in the open quadrant between g_pr and n_pr (at the pair in (19)). As all angles θ tend to 0, these quadrants are disjoint. Contradiction. If z_pq < 0 < z_pr or z_pq, z_pr < 0, we apply (S1) and the reflection in ŷ. This gives the case just treated or the case z_pq, z_pr > 0. So let z_pq, z_pr > 0.

*z_qr > 0.* Take q_0 = x_p − x_q, D_1 = Δ_p, D_2 = x_q − x_r, so that q_1 = x_p' − x_q, q_2 = x_p − x_r, q_3 = x_p' − x_r. All N_ν are close to vectors with horizontal direction ŷ (note that n_pr is defined and tends to ŷ). By Lemma 4(i) and (18) for x_q (which is the upper point of a step), (x_q − x_r)·g_pq > 0. By Lemma 6, δ < 0 for the triple. Now take q_0 = x_q − x_r, D_1 = x_p − x_q, D_2 = the step from x_r⁻ to x_r in X_r, where x_r⁻ < x_r; so q_1 = x_p − x_r, q_2 = x_q − x_r⁻, q_3 = x_p − x_r⁻. As D_2·g_qr < 0, Lemma 4(i) gives (x_p − x_q)·g_qr > 0, so δ > 0 for the same triple. Contradiction.

*z_qr < 0.* Take q_0 = x_p − x_r, D_1 = Δ_p, D_2 = x_r − x_q, which has the height −z_qr + O(a) > 0; so q_1 = x_p' − x_r, q_2 = x_p − x_q, q_3 = x_p' − x_q. By Lemma 4(i) and (19), (x_r − x_q)·g_pr < 0, so (x_q − x_r)·g_pr > 0, and δ < 0 by Lemma 6. On the other hand consider again q_0 = x_q − x_r, D_1 = x_p − x_q, D_2 = the step from x_r⁻ to x_r. Now z_0 = z_qr(x_q, x_r) < 0. As t̄_pq = t̄_pr, we have z̄_qr = 0, so z_0 → 0; as z_pr > 0, |z_0| ≤ z_pq + O(a) ≤ 2D_1·e; and R → 0. By Lemma 4(iii), (x_p − x_q)·g_qr > R = o(1). By Lemma 6 this number tends to ±∞, so it is positive and δ > 0. Contradiction.

**8.2. s = q.** Reflecting, let û_p = x̂, û_r = −x̂. As before, (11) gives

(20) if z_pq > 0, then u_q·g_pq(x_p, x_q') < 0; if z_pq < 0, then u_q·g_pq(x_p', x_q) < 0;

(21) if z_qr > 0, then u_q·g_qr(x_q, x_r') > 0; if z_qr < 0, then u_q·g_qr(x_q', x_r) > 0.

By (5') and (5): u_q·n_pq(x_p, x_q') < 0 if z_pq > 0; u_q·n_qr(x_q', x_r) > 0 if z_qr < 0; u_q·n_qr(x_q, x_r) < 0 if z_qr > 0.

If z_pq > 0 > z_qr, then u_q is in the open quadrant between −g_pq and −n_pq (at (x_p, x_q')) and in the open quadrant between g_qr and n_qr (at (x_q', x_r)), a contradiction as before. The case z_pq < 0 < z_qr is changed into this one by (S1) and the reflection in ŷ, and the case z_pq, z_qr < 0 into the case z_pq, z_qr > 0. So let z_pq, z_qr > 0; then z_pr > 0.

*Step 1.* For every triple, θ_pq(x_p, x_q) < θ_qr(x_q, x_r). For this take q_0 = x_p − x_q, D_1 = Δ_p, D_2 = x_q − x_r. As Δ_p·g_pq > 0, Lemma 4(i) gives (x_q − x_r)·g_pq < 0, so δ > 0 by Lemma 6.

*Step 2.* For a step from x_q to x_q' and all x_p and x_r', where x_r' is not the lowest point: by (20) and (21) and the inequalities after them, u_q is in the open quadrant between −g_pq and −n_pq at (x_p, x_q') and in the open quadrant between g_qr and −n_qr at (x_q, x_r'). So u_q = U(σ, −1) with U > 0, σ → 0, and

(22) θ_qr(x_q, x_r') < arctan σ < θ_pq(x_p, x_q').

*Step 3.* Let x_p < x_p^+ be a step of X_p with height ζ_p. We show ζ_p = o(ζ_q). For this rotate the coordinates such that θ_pq(x_p, x_q') = 0, and put θ = θ_pq(x_p, x_q). By Step 1 and (22), θ < θ_qr(x_q, x_r') < arctan σ < 0. Let N, N' be the vectors N_pq at (x_p, x_q) and (x_p, x_q'), with ψ, z, t and ψ', z', t'. By (6'),

  −Uψ' + z'ζ_q ≤ −½|N − N'|², −Uψ(cos θ + σ sin θ) + zζ_q ≥ ½|N − N'|².

As σ sin θ > 0, it follows that U ≥ t'ζ_q + |N−N'|²/(2ψ') and U cos θ ≤ tζ_q − |N−N'|²/(2ψ). Since |N − N'| ≥ ψ|sin θ| and ψ̄_pq > 0,

  c θ² ≤ ζ_q(t − t' cos θ) = ζ_q(t − t') + ζ_qt'(1 − cos θ) ≤ C(ζ_q² + ζ_qθ²).

So |θ| ≤ C'ζ_q, hence |σ| ≤ C''ζ_q. Now apply Lemma 4(ii) to q_0 = x_p − x_q', D_1 = Δ_p, D_2 = Δ_q with g = x̂ = g_pq(x_p, x_q'). We have A_2 = Uσ. Here U = O(ζ_q), because U cos θ ≤ tζ_q, θ → 0 and t is bounded (ψ̄_pq > 0). So |A_2| ≤ Cζ_q|σ|, and R → 0. By the first part of Lemma 4(ii), 0 < V_g ≤ R + |A_2| and 0 < |W_g| ≤ |A_2|, so V_g and W_g tend to 0, as the second part requires. (The bound V_g ≤ A_1 would not give this, because a step of type F need not be short.) So ζ_pζ_q ≤ K|A_2|(R + |A_2|) = o(ζ_q|σ|). So ζ_p = o(|σ|) = o(ζ_q).

The symmetry (S2) followed by the reflection in ŷ exchanges p and r and keeps all other assumptions. So also ζ_r = o(ζ_q) for all steps of X_r.

*Step 4.* Let x_p < x_p' < x_p'' in X_p, x_r⁻ < x_r < x_r' in X_r, x_q < x_q' < x_q'' in X_q. The height of x_p above x_q is, up to a, at least the height of the step from x_q to x_q'' (because p ≻ q), and the height of x_q' above x_r' is, up to a, at least the height of the step from x_q to x_q'. So by Step 3

  z_pr(x_p, x_r') − z_pq(x_p', x_q') ≥ (height of x_q' above x_r') − (height of the step from x_p to x_p') − 2a > 0,
  z_pr(x_p, x_r') − z_qr(x_q, x_r) ≥ (height of x_p above x_q) − (height of the step from x_r to x_r') − 2a > 0,

and the same inequalities hold for t = z/√(1−z²). For the step from x_p to x_p' write u_p = |u_p|(cos ν, sin ν), ν → 0. By (5),

  |u_p| sin(ν − θ_pr(x_p, x_r')) ≤ −t_pr(x_p, x_r')ζ_p < −t_pq(x_p', x_q')ζ_p ≤ |u_p| sin(ν − θ_pq(x_p', x_q')),

so θ_pr(x_p, x_r') > θ_pq(x_p', x_q'). For the step from x_r to x_r' write u_r = −|u_r|(cos ν, sin ν), ν → 0. By (5'),

  |u_r| sin(ν − θ_qr(x_q, x_r)) ≤ t_qr(x_q, x_r)ζ_r < t_pr(x_p, x_r')ζ_r ≤ |u_r| sin(ν − θ_pr(x_p, x_r')),

so θ_qr(x_q, x_r) > θ_pr(x_p, x_r'). Together θ_qr(x_q, x_r) > θ_pq(x_p', x_q'). But (22) with x_p' in place of x_p and x_r in place of x_r' (x_r is not the lowest point) says θ_qr(x_q, x_r) < θ_pq(x_p', x_q'). Contradiction.

## 9. Three classes of type F

By (14) and (15), for every pair either û_j = −û_i, or ψ̄_ij = 0 and û_i·û_j ≤ 0. Not all ψ̄_ij are 0, because z̄_12 = z̄_23 = 1 contradicts z̄_13 = z̄_12 + z̄_23. So there is a pair with û_j = −û_i. Let k be the third class. It cannot be opposite to X_j, because then û_k = û_i, ψ̄_ik = 0 and û_i·û_k = 1 > 0; in the same way it is not opposite to X_i. So ψ̄_ik = ψ̄_jk = 0, û_k·û_i ≤ 0, û_k·û_j ≤ 0, and hence û_k is orthogonal to û_i. As |z̄_ik| = |z̄_jk| = 1, k ≠ 2, and by (S1) we may assume k = 1. So

  z̄_12 = z̄_13 = 1, ψ̄_12 = ψ̄_13 = 0, z̄_23 = 0, ψ̄_23 = 1.

By (7), n̄_23 is orthogonal to û_2 = −û_3, hence parallel to û_1. In this section we give up the assumption 2 ≻ 3, which is no longer needed; so we may exchange the names 2 and 3, and we choose them such that n̄_23 = −û_1 =: f. Then z_23 has a constant sign that may be positive or negative. Put g = û_2 = −û_3. Reflecting if necessary, g is obtained from f by a rotation by +π/2. We describe horizontal unit vectors by their angle with f, counted in this sense. Let

  n_23 have the angle θ → 0, n_12 the angle −π/2 + α, n_13 the angle ω,
  u_1 the angle π + ν_1, u_2 the angle π/2 + ν_2, u_3 the angle −π/2 + ν_3, with ν_i → 0,

where u_i is the horizontal part of a step of X_i. By (8), n̄_12·f ≥ 0, n̄_12·g ≤ 0, n̄_13·f ≥ 0, n̄_13·g ≥ 0. So ᾱ, ω̄ ∈ [0, π/2]. By (3), a|t| = o(ψ) for the pairs (1, 2), (1, 3), and a|t_23| = o(a).

**9.1. Three inequalities.** Let x_2 < x_2' be a step of X_2 with height ζ_2, and x_1 not the highest point of X_1. Write α = α(x_1, x_2), α' = α(x_1, x_2'), ψ_12 = ψ_12(x_1, x_2), ψ'_12 = ψ_12(x_1, x_2'), ψ_13 = ψ_13(x_1, x_3).

(23) ν_2 < α'.

(24) θ(x_2, x_3) ≤ ν_2 + o(ψ_13²), and θ(x_2, x_3) < ν_2 if z_23 > 0.

(25) If α ≤ ν_2, then |u_2| ≤ ψ'_12 − (1 − o(1))ψ_12.

*Proof.* (23) Apply (11) to the classes 1 and 2 with the pair (x_1, x_2') and the vector g' with the angle α', which is orthogonal to n_12(x_1, x_2'). We have u_1·g' = −|u_1| cos(ν_1 − α') and u_2·g' = |u_2| sin(α' − ν_2). So cos(ν_1 − α') and sin(α' − ν_2) have the same sign. If both were negative, then α' < ν_2, so α' → 0 because ᾱ ≥ 0, and cos(ν_1 − α') → 1, a contradiction.

(24) By (5), |u_2| sin(θ − ν_2) = n_23(x_2, x_3)·u_2 ≤ −t_23ζ_2. This proves the second statement. If z_23 < 0, then |z_23| ≤ z_12 − z_13 + O(a) ≤ 1 − z_13 + O(a) ≤ 2ψ_13² by (3), and ζ_2/|u_2| → 0.

(25) By (6'), N_12(x_1, x_2)·(N_12(x_1, x_2') + Δ_2) ≥ 1. The e-component of the second factor differs from z_12(x_1, x_2) by at most 2a. So ψ_12 n_12·(ψ'_12n'_12 + u_2) ≥ ψ_12² − 2a, that is, ψ'_12 cos(α' − α) − |u_2| cos(ν_2 − α) ≥ ψ_12 − 2a/ψ_12 = (1 − o(1))ψ_12. By (23), α ≤ ν_2 < α', and α' − α → 0 because both tend to ᾱ. So 0 < cos(α' − α) ≤ cos(ν_2 − α) ≤ 1, and (25) follows after division by cos(ν_2 − α). ∎

**9.2. The case ω̄ > 0.** Let x_2* be x_2 or x_2', and let u* = 0 if x_2* = x_2 and u* = u_2 if x_2* = x_2'. We apply Lemma 5 to N_12(x_1, x_2*), N_23(x_2, x_3), N_31(x_3, x_1). The sum of the three differences is x_2 − x_2*, with the horizontal part s = −u*. Put φ = α(x_1, x_2*) − θ(x_2, x_3), χ = π/2 − ω + θ(x_2, x_3); so φ̄ ∈ [0, π/2] and χ̄ ∈ [0, π/2). Relative to n_23(x_2, x_3), the angles of the three vectors n_23, n_12, n_31 are 0, −π/2 + φ, −π/2 − χ. The limits are in an open half-plane, so the coefficients in Lemma 5 are bounded, and the right side in Lemma 5 is o(ψ_12 + ψ_13): indeed z_12(x_1, x_2') ≤ z_12(x_1, x_2) − ζ_2 + 2a < z_12(x_1, x_2), so ψ_12(x_1, x_2*) ≥ ψ_12 and a|t_12(x_1, x_2*)| ≤ a/ψ_12 = o(ψ_12); and a|t_13| = o(ψ_13), a|t_23| ≤ a = o(ψ_13²).

*Claim 1.* α(x_1, x_2) − θ(x_2, x_3) ≤ −c(ψ_12 + ψ_13) with a constant c > 0. In particular ᾱ = 0.

Here u* = 0. If n_12 is between the others, Lemma 5 gives

  ψ_12 + ψ_23 sin φ + ψ_13 cos(φ + χ) ≤ o(ψ_12 + ψ_13).

So φ̄ = 0, because otherwise the left side has a positive limit. Then cos(φ + χ) → cos χ̄ > 0, and the claim follows. If n_31 is between the others, then φ ≤ −χ, so φ̄ = χ̄ = 0, and

  ψ_13 + ψ_12 cos(φ + χ) − ψ_23 sin χ ≤ o(ψ_12 + ψ_13),

so χ ≥ (1 − o(1))(ψ_12 + ψ_13), and φ ≤ −χ. If n_23 is between the others, then φ ≥ π/2, and the inequality says ψ_23 + o(1) ≤ o(1), which is impossible.

*Claim 2.* α(x_1, x_2') − θ(x_2, x_3) ≤ −cψ_13 with a constant c > 0.

Here u* = u_2 and φ̄ = 0 by Claim 1. By Claim 1 and (24), α(x_1, x_2) < ν_2, so (25) holds. If n_12 is between the others, then n_12·u_2 = −|u_2| cos(ν_2 − α') ≥ −|u_2| gives

  ψ'_12 + ψ_23 sin φ + ψ_13 cos(φ + χ) − |u_2| ≤ o(ψ_12 + ψ_13),

and with (25), ψ_23 sin φ ≤ −(1 − o(1))ψ_12 − ψ_13 cos(φ + χ) + o(ψ_12 + ψ_13), which proves the claim. If n_31 is between the others, then χ̄ = 0, φ ≤ −χ, and with n_31·u_2 ≥ −|u_2|

  ψ_13 + ψ'_12 cos(φ + χ) − ψ_23 sin χ − |u_2| ≤ o(ψ_12 + ψ_13).

Let y = −(φ + χ) ≥ 0; y → 0. By (25) and cos y ≥ 1 − y²/2, ψ_23 sin χ ≥ (1 − o(1))ψ_13 − ψ'_12y²/2. As ψ_23 → 1 and χ → 0, this gives χ ≥ (1 − o(1))ψ_13 − ψ'_12y² (also if χ < 0: then χ = (1 + o(1)) sin χ, and this factor is absorbed because y²/2 was replaced by y²), so −φ = χ + y ≥ (1 − o(1))ψ_13 + y − ψ'_12y² ≥ (1 − o(1))ψ_13. The vector n_23 is not between the others, because φ → 0.

Claim 2, (23) and (24) give a contradiction: −cψ_13 ≥ α' − θ(x_2, x_3) > ν_2 − θ(x_2, x_3) ≥ −o(ψ_13²).

**9.3. The case ω̄ = 0: preparations.** Now n̄_13 = n̄_23 = f.

(26) (x_1 − x_2)·n_23(x_2, x_3) ≤ −1 + o(1) for every triple.

(27) α(x_1, x_2) < π/2 + θ(x_2, x_3), if x_2 is not the lowest point of X_2.

(28) Let x_3 < x_3' in X_3 and let g* be the vector with the angle π/2 + θ(x_2, x_3'). If z_23 > 0, then (x_1 − x_2)·g* > 0. If z_23 < 0, then (x_1 − x_2)·g* ≥ −o(1).

(29) ᾱ = 0; and if z_23 > 0, then α(x_1, x_2) < θ(x_2, x_3') for x_2 not the lowest point of X_2 and x_3' not the lowest point of X_3.

*Proof.* (26) x_1 − x_2 = (x_1 − x_3) − (x_2 − x_3) = P_13 − P_23 + N_13 − N_23, and n_23·(P_13 − P_23) ≤ 2a|t_23| by (1). So the scalar product is at most o(1) + ψ_13 − ψ_23.

(27) This is clear if ᾱ < π/2. Let ᾱ = π/2, α(x_1, x_2) = π/2 + γ, γ → 0. Consider a step of X_2 that ends at x_2, with height ζ_2. By (5') at its upper point, −t_12ζ_2 ≥ n_12(x_1, x_2)·u_2 = −|u_2| cos(ν_2 − α) = −|u_2| sin(ν_2 − γ), that is, |u_2| sin(ν_2 − γ) ≥ t_12ζ_2. By (5) at the upper point, |u_2| sin(θ(x_2, x_3) − ν_2) ≥ −t_23ζ_2. All these angles tend to 0. So, with r = ζ_2/|u_2|, ν_2 − γ ≥ t_12r and θ(x_2, x_3) − ν_2 ≥ −2|t_23|r. As t_12 → ∞ and t_23 → 0, the sum is positive: θ(x_2, x_3) − γ > 0.

(28) Take q_0 = x_2 − x_3', D_1 = x_1 − x_2, D_2 = the step from x_3 to x_3'. Then q_1 = x_1 − x_3', q_2 = x_2 − x_3, q_3 = x_1 − x_3, and the horizontal parts of all N_ν have directions close to f. As u_3·g* < 0, Lemma 4(i) gives the first statement. If z_23 < 0, then z_0 = z_23(x_2, x_3') → 0, D_1·e → 1 and R = N_13(x_1, x_3)·g* → 0, so Lemma 4(iii) gives (x_1 − x_2)·g* > R.

(29) Let f* have the angle θ(x_2, x_3'), and let X = (x_1 − x_2)·f*, Y = (x_1 − x_2)·g*, φ = α(x_1, x_2) − θ(x_2, x_3'). By (26), X ≤ −1 + o(1). We have n_12·(x_1 − x_2) = n_12·P_12 + ψ_12 ≥ ψ_12 − a|t_12| > 0, that is, X sin φ − Y cos φ > 0. Let x_2 be not the lowest point of X_2. By (27), φ < π/2, and φ̄ ∈ [0, π/2]; so cos φ > 0. If φ̄ > 0, then X sin φ ≤ −c with a constant c > 0, while −Y cos φ ≤ o(1); contradiction. So φ̄ = 0 and ᾱ = 0. If z_23 > 0, then Y > 0, so X sin φ > 0 and φ < 0. ∎

**9.4. The case ω̄ = 0, z_23 < 0.** Let x_1 < x_1' be a step of X_1 with height ζ_1 and horizontal part u_1. Write ψ_12, ψ_13 for the values at x_1 and ψ'_12, ψ'_13 for the values at x_1'. By (6), N_12(x_1, x_2)·(N_12(x_1', x_2) − Δ_1) ≥ 1 and N_13(x_1', x_3)·(N_13(x_1, x_3) + Δ_1) ≥ 1. As in the proof of (25) this gives

  −n_12(x_1, x_2)·u_1 ≥ ψ_12 − ψ'_12 − 2a/ψ_12, −n_13(x_1', x_3)·u_1 ≤ ψ_13 − ψ'_13 + 2a/ψ'_13.

The left sides are |u_1| sin(α − ν_1) and |u_1| cos(ν_1 − ω(x_1', x_3)) = (1 − o(1))|u_1|. Let d_12 = ψ_12 − ψ'_12, d_13 = ψ_13 − ψ'_13. For j = 2, 3, ψ_1j² − ψ'_1j² = z'_1j² − z_1j² = (2 + o(1))ζ_1, because a = o(ζ_1) and z̄_1j = 1. As z_23 < 0 and a = o(|z_23|), we have z_13 < z_12 and ψ_13 > ψ_12, and the same at x_1'. So

  d_12 = (2 + o(1))ζ_1/(ψ_12 + ψ'_12) ≥ (1 − o(1))d_13.

The error terms are small: 2a/ψ_12 ≤ (2a/ζ_1)(1 + o(1))d_12 = o(d_12). If ψ'_13 ≥ ψ_13/2, then d_13 ≥ (1 − o(1))ζ_1/ψ_13 and 2a/ψ'_13 ≤ 4a/ψ_13 = o(d_13). If ψ'_13 < ψ_13/2, then d_13 ≥ ψ_13/2 and 2a/ψ'_13 = o(ψ'_13) = o(d_13). So

  sin(α(x_1, x_2) − ν_1) ≥ (1 − o(1))d_12/((1 + o(1))d_13) ≥ 1 − o(1),

and ᾱ = π/2. This contradicts (29).

**9.5. The case ω̄ = 0, z_23 > 0.** Let x_2 < x_2' be a step of X_2, where x_2 is not the lowest point of X_2, and let x_3' be a point of X_3, not the lowest or the highest. By (29), (24) and (23),

  α(x_1, x_2) < θ(x_2, x_3') < ν_2 < α' = α(x_1, x_2').

So (25) holds. Let g* have the angle π/2 + θ(x_2, x_3'), and let Φ = α' − θ(x_2, x_3') > 0; Φ → 0. Let m be the vector with the angle α', so that −n_12(x_1, x_2') has the angle π/2 + α' and g* = −cos Φ n_12(x_1, x_2') + sin Φ m. Put q' = x_1 − x_2'. We have x_1 − x_2 = q' + Δ_2, so

  (x_1 − x_2)·g* ≤ −cos Φ n_12(x_1, x_2')·q' + sin Φ m·q' + |u_2|.

Here n_12(x_1, x_2')·q' ≥ ψ'_12 − a|t_12(x_1, x_2')| ≥ ψ'_12 − o(ψ_12). To estimate m·q', let f'', g'' have the angles θ'' = θ(x_2', x_3'') and π/2 + θ'', where x_3'' is not the lowest point of X_3. By (26) and (28), q'·f'' ≤ −1 + o(1) and q'·g'' > 0; by (29), α' < θ''. So m = cos(α' − θ'')f'' + sin(α' − θ'')g'' gives m·q' ≤ −1 + o(1). With (25),

  (x_1 − x_2)·g* ≤ −ψ'_12 cos Φ − (1 − o(1)) sin Φ + ψ'_12 − (1 − o(1))ψ_12 ≤ ψ'_12Φ²/2 − (1 − o(1))Φ − (1 − o(1))ψ_12 < 0.

This contradicts (28). So Theorem 2 is proved. ∎

## 10. What is not ours, and what is not claimed

The problem is due to Erdős and Pach, and the answer in the plane to them, to Valtr, and to later authors (references in README.md). The theorem of Erdős and Stone, John's theorem and Ramsey's theorem are quoted.

The bound n²/4 + o(n²) does not follow from Turán-type theorems alone. They give it only for graphs without some complete tripartite graph K_{m,m,m}, and the geometric statement that K_{m,m,m} cannot occur (Theorem 2) is the content of sections 2 to 9. For the related problem of unit distances in normed spaces the constant is different. K. J. Swanepoel and P. Valtr (*Large convexly independent subsets of Minkowski sums*, arXiv:1007.2775, Theorem 8) show that the largest number of unit distances among n points in a strictly convex normed space of dimension d is ½(1 − 1/a(d) + o(1))n², where a(d) is defined with strictly antipodal families, and 3 ≤ a(3) ≤ 5; the lower bound is due to E. Makai and H. Martini (see also section 5.1 of Swanepoel's survey *Combinatorial distance geometry in normed spaces*, arXiv:1702.00066). So for strictly convex norms in R³ the graph K_{m,m,m} occurs for every m. A. S. Ziegler (December 2026, doi:10.5281/zenodo.25665245; we read only the abstract and did not check the proof) states that n ≥ 7 points in R³ have at most ⌊(n²+n−2)/3⌋ strictly antipodal pairs. If this is right, a(3) = 3, and the constant for strictly convex norms in R³ is exactly 1/3, against 1/4 here. That a strictly convex norm in R³ can have a quadratic number of unit distances was observed before by P. Brass (reported in section 1.3 of P. Valtr's manuscript *Strictly convex norms allowing many unit distances and related touching questions*). So the order n² of our lower bound is not surprising; the constant 1/4 as an upper bound is the new part.

*Remark (the translates must be disjoint).* If the sets C + x_i may overlap, Theorem 2 is false. Indeed, by a(3) ≥ 3 there are for every m three sets X_1, X_2, X_3 of m points in R³ such that for x ∈ X_i, y ∈ X_j, i ≠ j, some linear form φ satisfies φ(y) < φ(w) < φ(x) for all other points w of X_1 ∪ X_2 ∪ X_3. So every p = x − y of this kind is the only maximum of a linear form on the finite set S of all these differences; let ν_p be the unit vector in the direction of this form. Let D be the convex hull of the points p − rν_p, p ∈ S, where ν_{−p} = −ν_p and r > 0 is small. Then D = −D, and D is in the half-space ν_p·(w − p) ≤ −r, so dist(p, D) = r for all p ∈ S. After scaling by 1/r and with C = ½D all distances are 1. In our problem the condition (0) forces D to be thin in some direction (Lemma 1), and this is what excludes K_{m,m,m}.

Not claimed: an explicit m in Theorem 2, or an explicit error term. The lower bound ⌊n²/4⌋ is not the exact value in general: h_3(3) = 3 and h_3(4) = 6 (C a point, the translates are the vertices of a regular simplex with side 1). Dimensions d ≥ 4 are not treated.
