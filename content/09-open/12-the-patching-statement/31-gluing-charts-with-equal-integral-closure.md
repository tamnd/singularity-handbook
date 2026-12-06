---
title: Gluing charts with equal integral closure
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CJS20, Ful93, Hir67, HS, Kol07, BM97, EV98, Wlo05, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Gluing charts with equal integral closure

The toric theorems of this chapter (Theorems 12.25.18, 12.27.13, 12.28.10 and 12.30.28) prove K1 for a polynomial $F$ on $\mathbb{A}^4$ in fixed coordinates. On a regular 4-fold $U$ the bad set of K1 (Conjecture 12.1.9) is covered by étale charts, and each chart gives its own sequence of blowups. If the bad set is finite, Corollary 12.16.35 reduces K1 to one chart at each point. If the bad set contains a curve, the sequences of two charts must agree where the charts overlap, so that they glue to one sequence of blowups of $U$. Step 5 of the proof of Theorem 12.7.13 needs K1 in full (Proposition 12.29.1), so this gluing is on the route to Target T8.

In this section we ask when two charts give the same sequence. The main object is the integral closure $\bar J_c$ of the monomial ideal of a chart $c$. It is an ideal of the completed local ring, and it depends on the coordinates of $c$, not only on the Newton polyhedron. We run the toric procedure on $\bar J_c$ instead of $J_c$ (Stage $\bar{\mathrm{M}}$, Definition 12.31.14). For two charts with the same Newton polyhedron, the two Stage $\bar{\mathrm{M}}$ sequences agree exactly when the two ideals $\bar J$ agree (Theorem 12.31.24). The gluing theorem (Theorem 12.31.41) then asks only that the ideals $\bar J$ of the charts agree on the overlaps, and this condition can be decided by Gröbner bases (Corollary 12.31.42).

Two examples show that this hypothesis cannot be replaced by validity or by preparedness. In Example 12.31.25 two valid charts at the same point give toric sequences whose outputs are not isomorphic. In Example 12.31.32 two valid charts that are prepared in the strongest sense we define still have different ideals $\bar J$, and a symmetry of the pair exchanges them. So we do not get an atlas with equal $\bar J$ for free. Conjecture 12.31.44 proposes a canonical choice, and Problem 12.31.46 states what remains open for K1.

We cite these results and do not prove them: [Kol07, Theorem 68], through Theorem 12.25.6 and Theorem 12.25.7; [CJS20, Theorem 0.3], through Theorem 12.16.14 and Lemma 12.16.68, part 5, inside Theorem 12.27.13; the uniqueness of Rees valuations [HS, Chapter 10]; and three standard properties (F1) to (F3) of the constructive resolution algorithms of [BM97], [EV98], [Wlo05] and [Kol07] (Definition 12.31.11). We have not matched (F1) to (F3) with statement numbers in these sources. So each result that uses them says "given (F1) to (F3)". We also use standard facts from [Mat] and [Stacks]. All the proofs are by hand, and no item depends on a computer. The appendix describes the computer checks of the author and of a referee.

### Conventions

The field $k$ is algebraically closed of characteristic $p > 0$. We keep the conventions of Sections 12.25 and 12.27: the toric notation, the Newton polyhedron $\Gamma(J)$ of a monomial ideal $J$, the function $\mu(v) = \min_{m \in \Gamma(J)} \langle v, m \rangle$, "linear on a cone", star subdivisions, the conditions (T0), (T1'), (T1), (T2) and (T3) of Definition 12.27.2, the set $B_{\rm exc}$, and the strong form $\mathrm{Princ}_4$ of K1 with the two-sided bookkeeping of Lemma 12.16.68.

Let $x = (x_1, \dots, x_n)$ be coordinates. For a weight $v \in \mathbb{R}^n_{\ge 0}$ and a power series $f \in k[[x]]$, $\nu_v(f)$ is the minimum of $\langle v, m \rangle$ over the monomials $x^m$ of $f$, and $\operatorname{in}_v f$ is the part of $f$ of weight $\nu_v(f)$. When we must name the coordinates, we write $\nu^x_v$. In every characteristic $\nu_v$ is a valuation and $\operatorname{in}_v(fg) = \operatorname{in}_v f \cdot \operatorname{in}_v g$, because the initial forms lie in the domain $k[[x_l : v_l = 0]][x_l : v_l > 0]$. If $v$ is primitive and not 0, then $\nu_v$ is a discrete valuation with value group $\mathbb{Z}$.

A *Newton polyhedron* $\Gamma \subseteq \mathbb{R}^n_{\ge 0}$ is the convex hull of finitely many lattice points plus the orthant. We write $\mu = \mu_\Gamma$ and $N(\Gamma)$ for the set of primitive inner normals $v$ of facets of $\Gamma$ with $\mu(v) > 0$. We say that $\Gamma$ satisfies $(\mu_0)$ if $\mu(e_i) = 0$ for each $i$. Then $N(\Gamma)$ is the set of normals of the facets that are not coordinate facets. A monomial ideal $J$ satisfies $(\mu_0)$ exactly when $J$ lies in no ideal $(x_i)$. Condition (T0) of Definition 12.27.2 gives $(\mu_0)$, because no coordinate divides $F$. We write $I_x(\Gamma) \subseteq k[[x]]$ for the set of power series all of whose monomials lie in $\Gamma$. Since $\Gamma$ is the intersection of the orthant with the half spaces of its facets,
$$I_x(\Gamma) = \{ f : \nu_v(f) \ge \mu(v) \text{ for all } v \in N(\Gamma) \}. \tag{12.31.1}$$
For a monomial ideal $J$ the integral closure is $\bar J = I_x(\Gamma(J))$ (Lemma 12.31.17).

A *shift* is an automorphism $x_j \mapsto x_j + g$ with $g$ free of $x_j$. A *diagonal unit change* is $x_i \mapsto u_i x_i$ with units $u_i$. A *permutation* permutes the coordinates.

### Labelled sequences and gluing

**Definition 12.31.1 (labelled sequences).** Fix a totally ordered set $\Lambda$. A *$\Lambda$-labelled blowup sequence* on a scheme $X$ assigns to each $\lambda \in \Lambda$ a closed regular subscheme $C_\lambda \subseteq X_\lambda$, possibly empty and possibly disconnected, such that only finitely many $C_\lambda$ are nonempty. Here $X_\lambda$ is obtained from $X$ by blowing up, in the order of $\Lambda$, the centers $C_{\lambda'}$ with $\lambda' < \lambda$. A blowup along the empty set is the identity. Two labelled sequences on $X$ and $X'$ *agree over* an open set $V$ of both if they have the same centers over $V$, label by label.

**Lemma 12.31.2 (gluing).** Let $U$ be a scheme.

1. Let $\{U_i\}$ be an open cover of $U$, and let $S_i$ be a $\Lambda$-labelled sequence on $U_i$. Suppose that $S_i$ and $S_j$ agree over $U_i \cap U_j$ for all $i$ and $j$. Then there is a unique $\Lambda$-labelled sequence $S$ on $U$ that restricts to $S_i$ on each $U_i$. If each $C_\lambda \cap U_i$ satisfies the conditions of Lemma 12.16.68 component by component, then $S$, with each center blown up one component at a time, is a sequence of Lemma 12.16.68.
2. Let $U' \subseteq U$ be open, and let $S'$ be a labelled sequence on $U'$ with centers proper over $U'$. Let $N' \subseteq U'$ be the image of the union of its centers. If the closure of $N'$ in $U$ lies in $U'$, then $S'$ extends uniquely to a labelled sequence on $U$ that is an isomorphism over $U \setminus N'$.

Lean: none.

Status: proved here.

*Proof.* Part 1. We glue by induction on $\lambda$. Suppose that $X_\lambda$ has been glued from the spaces $X_{i, \lambda}$, which are open in $X_\lambda$, with the restrictions to the overlaps identified. The centers $C_{i, \lambda}$ agree on the overlaps by hypothesis, so they glue to a closed subscheme $C_\lambda$ of $X_\lambda$. Regularity is local, so $C_\lambda$ is regular. Blowing up commutes with restriction to open sets, so $\operatorname{Bl}_{C_\lambda} X_\lambda$ restricted to $X_{i, \lambda}$ is $\operatorname{Bl}_{C_{i, \lambda}} X_{i, \lambda}$, and the next space glues. Uniqueness holds at each step. The components of a regular closed subscheme are disjoint, and the blowup along a disjoint union is the composite of the blowups along the components, in any order. Each component is irreducible, closed and regular. The codimension and the condition to lie in $\operatorname{Supp} D \cap \operatorname{Supp} G$ are local. A component can be nonempty on several $U_i$ and empty on others. Lemma 12.16.68 asks its conditions only where the component is nonempty. So the composite is a sequence of Lemma 12.16.68.

Part 2. Each center is closed in a space proper over $U'$, so its image is closed, and $N'$ is closed in $U'$. Since the closure $\bar N'$ of $N'$ in $U$ lies in $U'$, we have $\bar N' = \bar N' \cap U' = N'$, so $N'$ is closed in $U$. The open sets $U'$ and $U \setminus N'$ cover $U$. On $U'$ take $S'$, and on $U \setminus N'$ take the sequence with all centers empty. Over $U' \setminus N'$ all centers of $S'$ are empty, so the two sequences agree. Part 1 gives the extension. It is unique, because a sequence that is an isomorphism over $U \setminus N'$ has empty centers there. $\square$

**Remark 12.31.3 (why labels).** Kollár's functor $\mathrm{BO}_m$ commutes with smooth morphisms (Theorem 12.25.6, part 2), but only after the steps whose pullback is empty are deleted [Kol07, 34.1]. So the restrictions of the sequences of two charts to an overlap agree only up to empty steps, and the step numbers can shift. Lemma 12.31.2 needs an index set. The algorithms of Bierstone and Milman [BM97] and of Encinas and Villamayor [EV98] blow up the maximal strata of an invariant inv with values in a well-ordered set. If we label each step by the value of inv, these algorithms commute with smooth morphisms label by label. This is property (F2) of Definition 12.31.11. For $\mathrm{BO}_m$ with the labels (order, step number) we do not know whether the labels are compatible with restriction to open sets. So from Definition 12.31.11 on we use an algorithm with labels.

### Charts and the ideal $\bar J_c$

**Definition 12.31.4 (charts, tame changes).** Let $U$ be a regular 4-fold over $k$, let $D = \operatorname{div}(F)$ and $G$ be as in K1, and let $E = \operatorname{Supp} G$. Let $Q$ be a closed point of $U$ and $\hat R = \hat{\mathcal O}_{U, Q}$.

1. A *chart* $c$ at $Q$ is a regular system of parameters $x = (x_1, \dots, x_4)$ of $\hat R$ with a set $I_E$ of indices such that $E = V(\prod_{i \in I_E} x_i)$ near $Q$ and $G = \operatorname{div}(x^\gamma)$ with $\gamma$ supported on $I_E$, together with a power series $F_c \in k[[x]]$ that is $F$ up to a unit. Put $J_c = (x^\gamma) + (\text{the monomials of } F_c)$, $\Gamma_c = \Gamma(J_c)$, $\mu_c = \mu_{\Gamma_c}$ and $\bar J_c = I_x(\Gamma_c)$.
2. If $c'$ is a second chart with coordinates $x'$, there is a unique automorphism $\psi$ of $\hat R$ with $x'_l = \psi(x_l)$. We write $c' = c \circ \psi$. Then $I_{x'}(\Gamma) = \psi(I_x(\Gamma))$ for each $\Gamma$, and $\nu^{x'}_v = \nu^x_v \circ \psi^{-1}$. The change is *E-adapted* if $\psi(x_i) \in x_i \hat R^\times$ for $i \in I_E$.
3. The change $\psi$ is *tame* (for $\bar J_c$) if $\psi(\bar J_c) = \bar J_c$. It is *two-sided tame* if it is tame and $\Gamma_{c'} = \Gamma_c$.

The polyhedron $\Gamma_c$ does not depend on the unit in $F_c$: if $u$ is a unit, each monomial of $u F_c$ lies in $\Gamma(F_c)$, and $F_c = u^{-1} (u F_c)$ gives the other inclusion. The ideal $\bar J_c$ depends on the coordinates $x$, not only on $\Gamma_c$. This difference is the subject of the section.

For an automorphism $\psi$ of a noetherian ring and an ideal $I$, the inclusion $\psi(I) \subseteq I$ already gives $\psi(I) = I$. Indeed $I \subseteq \psi^{-1}(I) \subseteq \psi^{-2}(I) \subseteq \cdots$ is an ascending chain, so $\psi^{-n}(I) = \psi^{-n-1}(I)$ for some $n$, and applying $\psi^{n+1}$ gives $\psi(I) = I$.

**Lemma 12.31.5 (tame changes shrink the polyhedron).** Let $c' = c \circ \psi$ be charts at $Q$ with the same $\gamma$, and let $\psi$ be tame for $\bar J_c$. Then $\Gamma_{c'} \subseteq \Gamma_c$ and $\bar J_{c'} \subseteq \bar J_c$.

Lean: none.

Status: proved here.

*Proof.* Write $F_c = F_c(x)$ and $F_{c'} = P$, so that $P(x') = F$ up to a unit. Since $P(x') = \psi(P(x))$, we get $P(x) = \psi^{-1}(F_c(x))$ up to a unit. Now $F_c \in \bar J_c$, and $\psi^{-1}$ also preserves $\bar J_c$. So $P(x) \in \bar J_c = I_x(\Gamma_c)$, and every monomial of $P$ lies in $\Gamma_c$. The monomial $x^\gamma$ is the same in both charts. So all generators of $J_{c'}$ have exponents in $\Gamma_c$, and $\Gamma_{c'} \subseteq \Gamma_c$. Then $\bar J_{c'} = I_{x'}(\Gamma_{c'}) \subseteq I_{x'}(\Gamma_c) = \psi(\bar J_c) = \bar J_c$. $\square$

**Lemma 12.31.6 (facets).** Let $\Gamma$ satisfy $(\mu_0)$, and let $v \in N(\Gamma)$ with $v_j > 0$. Then the facet of $v$ contains a vertex $m$ with $m_j > 0$.

Lean: none.

Status: proved here.

*Proof.* The facet is the convex hull of its vertices plus its recession cone $\{r \ge 0 : \langle v, r \rangle = 0\}$. Each $r$ in the recession cone has $r_j = 0$, because $v_j > 0$. If every vertex of the facet had $m_j = 0$, the facet would lie in the hyperplane $\{m_j = 0\}$ and in $\{\langle v, m \rangle = \mu(v)\}$. The facet has dimension $n - 1$, so the two hyperplanes are equal, and $v$ is a multiple of $e_j$. This contradicts $v \in N(\Gamma)$, because $\mu(e_j) = 0$. $\square$

**Lemma 12.31.7 (tame shifts).** Let $\Gamma$ satisfy $(\mu_0)$, let $\bar J = I_x(\Gamma)$, and let $\psi$ be the shift $x_j \mapsto x_j + g$. Then $\psi(\bar J) = \bar J$ if and only if $\nu_v(g) \ge v_j$ for every $v \in N(\Gamma)$. The condition does not involve the characteristic. The same holds in $k[x]$ for polynomial $g$, with $\bar J$ the monomial ideal of the lattice points of $\Gamma$.

Lean: none.

Status: proved here.

*Proof.* (If.) Let $v \in N(\Gamma)$. For a monomial, $\psi(x^m) = x^{m - m_j e_j} (x_j + g)^{m_j}$, so
$$\nu_v(\psi(x^m)) \ge \langle v, m \rangle - m_j v_j + m_j \min(v_j, \nu_v(g)) = \langle v, m \rangle.$$
Since $\nu_v$ is a minimum over monomials, $\nu_v(\psi(f)) \ge \nu_v(f)$ for every $f$. By (12.31.1), $\psi(\bar J) \subseteq \bar J$. The inverse shift $x_j \mapsto x_j - g$ satisfies the same condition, so $\psi(\bar J) = \bar J$.

(Only if.) Let $v \in N(\Gamma)$ with $\nu_v(g) < v_j$. Then $v_j > 0$, and Lemma 12.31.6 gives a vertex $m$ of the facet of $v$ with $m_j > 0$. The monomial $x^m$ lies in $\bar J$, and $\langle v, m \rangle = \mu(v)$. Since $\nu_v(g) < v_j$, we have $\nu_v(x_j + g) = \nu_v(g)$, and $\nu_v((x_j + g)^{m_j}) = m_j \nu_v(g)$ because $\nu_v$ is a valuation. So $\nu_v(\psi(x^m)) = \mu(v) - m_j (v_j - \nu_v(g)) < \mu(v)$, and $\psi(x^m) \notin \bar J$. $\square$

**Example 12.31.8 (case R).** Let $J_b = (x^a y^b, z^p, w^4, y^6, x w^5)$ in the coordinates $(x, y, w, z)$, as in Section 12.25, with $a, b \ge 1$ and $p \ge 7$. Let $v \in N(\Gamma(J_b))$.

- If $v_z > 0$, the facet of $v$ contains a vertex with positive $z$-entry (Lemma 12.31.6), and $z^p$ is the only one. So $p v_z = \mu(v) \le \min(6 v_y, 4 v_w, a v_x + b v_y)$.
- If $v_w > 0$, the facet contains $w^4$ or $x w^5$. If it contains $x w^5$ and not $w^4$, then $v_x + 5 v_w \le 4 v_w$, so $v_w = 0$, which is false. So it contains $w^4$, and $4 v_w = \mu(v) \le 6 v_y$.

By Lemma 12.31.7, $\bar J_b$ is preserved by the five shifts $z \mapsto z + c y$, $z \mapsto z + c w$, $z \mapsto z + c x y$, $w \mapsto w + c y^2$ and $w \mapsto w + c x y^2$, with $c \in k$, and by their composites. Indeed, for a $z$-shift we need $\nu_v(g) \ge v_z$, and this holds because $v_z \le 6 v_y / p \le v_y$ and $v_z \le 4 v_w / p \le v_w$. For a $w$-shift we need $\nu_v(g) \ge v_w$, and this holds because $v_w \le 3 v_y / 2 \le 2 v_y$. If $v_z = 0$ or $v_w = 0$, there is nothing to check. The shift $z \mapsto z + c x$ with $c \ne 0$ is not tame. Indeed $\psi(z^p) = z^p + c^p x^p$, and $x^p \notin \bar J_b$, because every generator has positive weight at $v = (0, 1, 1, 1)$ and $x^p$ has weight 0. We do not claim that the five shifts are all the tame changes. For instance $w \mapsto w + c x y^3$ is also tame, by the same bound.

Lean: none.

Status: proved here.

**Lemma 12.31.9 (lifting).** Let $\Sigma_0$ be the orthant in $\mathbb{R}^n$, let $\Sigma_0, \dots, \Sigma_r$ be a sequence of star subdivisions, and let $\pi \colon X_{\Sigma_r} \to \mathbb{A}^n_k$. Call a ray of $\Sigma_r$ *exceptional* if it is not one of the $e_i$, and let $v_\rho$ be its primitive vector. A shift $\psi \colon x_j \mapsto x_j + g$ lifts to an automorphism of $X_{\Sigma_i}$ over $\psi$ for each $i$ and maps each center $V(\tau_i)$ to itself if and only if $\nu_{v_\rho}(g) \ge (v_\rho)_j$ for each exceptional ray $\rho$. A diagonal unit change always lifts in this way.

Lean: none.

Status: proved here.

*Proof.* (Only if.) Suppose that $\psi$ lifts to $\tilde\psi$ on $X_{\Sigma_r}$. Then $\tilde\psi$ maps the exceptional locus of $\pi$ to itself, so it permutes the exceptional prime divisors. Let $\rho$ be exceptional and $w = \nu_{v_\rho} \circ \psi$. This is the valuation of another exceptional prime divisor, so it is a monomial valuation $\nu_{w'}$ for some weight $w'$. For $i \ne j$, $w'_i = \nu_{v_\rho}(x_i) = (v_\rho)_i$. Since $g$ is free of $x_j$, $w(g) = \nu_{w'}(g) = \nu_{v_\rho}(g)$. Suppose that $\nu_{v_\rho}(g) < (v_\rho)_j$. Then $w'_j = w(x_j) = \nu_{v_\rho}(x_j + g) = \nu_{v_\rho}(g)$. Also $w(x_j - g) = \nu_{v_\rho}(x_j) = (v_\rho)_j$. But $w$ is monomial, so $w(x_j - g) = \min(w'_j, w(g)) = \nu_{v_\rho}(g) < (v_\rho)_j$. This is a contradiction.

(If.) By the computation in the proof of Lemma 12.31.7, $\nu_{v_\rho}(\psi(f)) \ge \nu_{v_\rho}(f)$ for each $f$ and each exceptional $\rho$, and the same holds for $\psi^{-1}$. So $\psi$ preserves every exceptional valuation. The map $\pi_i \colon X_{\Sigma_i} \to \mathbb{A}^n$ is a composite of blowups. So there is a divisor $A_i = \sum a_\rho D_\rho$ with integers $a_\rho > 0$ on the exceptional rays of $\Sigma_i$ such that $-A_i$ is $\pi_i$-ample: take $-\sum_l \varepsilon_l E_l$, where $E_l$ is the total transform of the $l$-th exceptional divisor and $\varepsilon_1 \gg \varepsilon_2 \gg \cdots > 0$, and clear denominators. Since $X_{\Sigma_i}$ is normal and $A_i$ is exceptional, $X_{\Sigma_i}$ is the relative Proj over $\mathbb{A}^n$ of the graded ring with degree $d$ part $I_d = \{f : \nu_{v_\rho}(f) \ge d a_\rho \text{ for each exceptional } \rho \text{ of } \Sigma_i\}$. The automorphism $\psi$ preserves each $I_d$, so it lifts to $X_{\Sigma_i}$. The lifts are compatible with the maps $X_{\Sigma_{i+1}} \to X_{\Sigma_i}$, because the lift of a birational map is unique. The lift maps the divisor of $\nu_{v_\rho}$ to the divisor of $\nu_{v_\rho} \circ \psi^{-1} = \nu_{v_\rho}$, so it fixes each exceptional divisor. So it fixes each center $V(\tau_i)$, which is the image of the next exceptional divisor. For a diagonal unit change, $\nu_v(u_i x_i) = v_i$ and $\operatorname{in}_v(u_i x_i) = u_i(0) x_i$, so every monomial valuation is preserved, and the same Proj argument applies. $\square$

**Remark 12.31.10 (formal checks).** Let $X \to U$ be proper, and let $C, C' \subseteq X$ be closed subschemes. If $C$ and $C'$ agree after the base change to $\operatorname{Spec} \hat{\mathcal O}_{U, Q}$ for every closed point $Q$, then $C = C'$. Indeed the maps $\operatorname{Spec} \hat{\mathcal O}_{U, Q} \to \operatorname{Spec} \mathcal O_{U, Q}$ are faithfully flat, every point of $U$ is a generization of a closed point because $U$ is of finite type, and so the base changes are jointly faithfully flat over $U$. Blowing up commutes with flat base change. So Lemma 12.31.9 can be used with formal coordinate changes, and the units in it can be power series.

### An algorithm with labels, and Stage $\bar{\mathrm{M}}$

**Definition 12.31.11 (the properties (F1) to (F3) and the algorithm A).** We use a resolution algorithm for marked ideals in characteristic 0 with these three properties.

- (F1) *Centers and stopping.* Let $X$ be a smooth variety over a field of characteristic 0, $E$ a divisor with simple normal crossings, and $(I, m)$ a marked ideal with $I \ne 0$ and $m \ge 1$. The algorithm gives a finite sequence of blowups with smooth closed centers. Each center lies in the locus where the controlled transform $I_l = I_{E_l}^{-m} I_{l-1} \mathcal{O}$ has order at least $m$ and has simple normal crossings with the boundary. At the end the maximal order is less than $m$.
- (F2) *Functoriality.* Each step carries a label, the value of an invariant inv in a well-ordered set. For every smooth morphism $\varphi \colon X' \to X$ (open immersions, étale maps, automorphisms, projections $X \times \mathbb{A}^1 \to X$), the sequence for $(\varphi^* I, m, \varphi^{-1} E)$ is the pullback of the sequence for $(I, m, E)$, label by label, with the empty steps dropped.
- (F3) *Field extension.* The sequence commutes with extensions of fields of characteristic 0.

These properties are standard for the algorithms of [BM97], [EV98], [Wlo05] and [Kol07], but we have not matched them with statement numbers there.

Let $J$ be an ideal on $X$ that lies in no prime ideal of height 1. The *algorithm A* on $J$ is the following loop. Put $J_w = J$ and $E = \emptyset$. While $J_w \ne \mathcal{O}_X$, let $m$ be the maximal order of $J_w$, run the algorithm of (F1) on $(J_w, m, E)$, replace $J_w$ by its final controlled transform, and replace $E$ by the union of all exceptional divisors so far. Each step gets the label $(m, \mathrm{inv})$, ordered first by decreasing $m$ and then by the order of inv.

For a general nonzero ideal $J$ on a regular toric variety $X_\Sigma$ that is invariant under the torus, Lemma 12.25.5, part 2, gives $J = \mathcal{O}(-A_0) \cdot I_0$, where $A_0 = \sum_\rho \mu_J(v_\rho) D_\rho$ is the divisorial part and $V(I_0)$ has codimension at least 2. Multiplication by an invertible ideal commutes with integral closure on a normal scheme, so $\bar J = \mathcal{O}(-A_0) \cdot \bar I_0$. *A on $\bar J$* means A on $\bar I_0$, which lies in no prime ideal of height 1, with the factor $\mathcal{O}(-A_0)$ and its total transforms kept.

**Lemma 12.31.12 (the rounds of A).** Assume (F1) and (F2), and let $J$ lie in no prime ideal of height 1.

1. In the round for $m$, every center lies in $\{\operatorname{ord} J_w = m\}$. The new exceptional divisor has order exactly $m$ in the total transform of $J_w$, so the controlled transform equals the weak transform.
2. The cosupport of $J_w$ never contains a divisor. So every center has codimension at least 2.
3. Each round lowers the maximal order, so A stops with $J_w = \mathcal{O}$. Then $J \mathcal{O}_X = \mathcal{O}(-\sum_i a_i E_i)$ is invertible.
4. The labels are compatible with smooth morphisms: smooth pullback preserves the order of $J_w$ at a point, so (F2) applies round by round, and a round that is empty on an open set contributes only empty steps there.

Lean: none.

Status: proved here, given (F1) and (F2).

*Proof.* Part 1. A center $C$ lies in $\{\operatorname{ord} \ge m\} = \{\operatorname{ord} = m\}$, because $m$ is the maximal order. So $\operatorname{ord}_C J_w = m$, and the total transform is $I_{E_{\rm new}}^m$ times the weak transform.

Part 2. At the start $J$ has no divisorial component. The new divisor has order $m$ in the total transform, so the transform has order 0 at its generic point. By induction all centers have codimension at least 2, so later blowups do not touch the generic points of the old divisors and of the strict transforms. So $\{\operatorname{ord} \ge m\}$ never contains a divisor, and a center inside it has codimension at least 2.

Part 3. By (F1) the maximal order falls below $m$, and it is a nonnegative integer. When $J_w = \mathcal{O}$, the ideal $J \mathcal{O}_X$ is the product of the ideals $I_{E_i}^{a_i}$.

Part 4. Smooth morphisms preserve orders and pull back controlled transforms. $\square$

**Theorem 12.31.13 (transfer to fans for A).** Let $X_\Sigma$ be a regular quasi-projective toric variety and $J$ a nonzero ideal invariant under the torus. Run A on $\bar J$ over $\bar{\mathbb{Q}}$ as in Definition 12.31.11. By (F3) it is defined over $\mathbb{Q}$. Then:

1. each component of every center is an orbit closure $V(\tau)$ with $\dim \tau \ge 2$ and $\mu_J$ not linear on $\tau$, and its blowup is the star subdivision at $\tau$;
2. A stops exactly when $\mu_J$ is linear on every cone;
3. the fan sequence depends only on $(\Sigma, \mu_J)$.

Over $k$ we use the same fan sequence.

Lean: none.

Status: proved here, given (F1) to (F3) and Lemma 12.25.5.

*Proof.* Torus translations preserve $J$, hence $A_0$, which is the largest divisor $A$ with $J \subseteq \mathcal{O}(-A)$, hence $I_0$ and $\bar I_0$. They are automorphisms, so by (F2) every center is invariant under the torus. A closed regular subscheme invariant under the torus has disjoint components, each of them an orbit closure $V(\tau)$, and the blowup along $V(\tau)$ is the star subdivision at $\tau$.

Let $\varphi_{A_0}$ be the support function of $A_0$. It is linear on each cone and agrees with $\mu_J$ on the rays, so $\mu_{I_0} = \mu_J - \varphi_{A_0}$, and $\mu_{I_0}$ is linear on a cone if and only if $\mu_J$ is. After $l$ steps, $J \mathcal{O}_{X_l} = \mathcal{O}(-A_l) \cdot I_l$, where $A_l$ is the total transform of $A_0$ plus the exceptional part and $I_l = J_w$. By Lemma 12.31.12, part 2, $I_l$ has no divisorial component, so $V(I_l)$ is the locus where $J \mathcal{O}_{X_l}$ is not invertible. By Lemma 12.25.5, part 1, this is the union of the $V(\tau)$ with $\mu_J$ not linear on $\tau$. The centers lie in $V(I_l)$ and have codimension at least 2. This proves part 1. By Lemma 12.31.12, part 3, A stops when $I_l = \mathcal{O}$, that is, when $\mu_J$ is linear on every cone. This proves part 2. On the chart $U_\sigma$ of a cone $\sigma$, the ideal $\bar I_0$ is generated by the characters $\chi^m$ with $\langle \cdot, m \rangle \ge \mu_{I_0}$ on $\sigma$, so the input of A is determined by $(\Sigma, \mu_J)$, and so is the run. This proves part 3. $\square$

**Definition 12.31.14 (Stage $\bar{\mathrm{M}}$ and Stage $\bar\beta$).** Let $c$ be a chart on $\mathbb{A}^4$ (or an étale chart, by pullback) whose ideal $J$ satisfies $(\mu_0)$. *Stage $\bar{\mathrm{M}}$* of $c$ is the toric fan sequence from the orthant given by $\bar J$: either Theorem 12.25.7 applied to the monomial ideal $\bar J$ (Kollár's version), or Theorem 12.31.13 (the version with A). Under $(\mu_0)$ the divisorial part $A_0$ is 0. *Stage $\bar\beta$* is the stage of the proof of Theorem 12.27.13 in the second toric structures of Lemma 12.27.8, run in the same way on the integral closure of the ideal $J'$ there, with its divisorial part split off as in Definition 12.31.11. From now on Stage $\bar{\mathrm{M}}$ and Stage $\bar\beta$ mean the versions with A, unless we say otherwise.

**Proposition 12.31.15 (Stage $\bar{\mathrm{M}}$ does the work of Stage M).** Let $J$ satisfy $(\mu_0)$.

1. $\Gamma(\bar J) = \Gamma(J)$, so $\mu$ is the same function, and $V(\bar J) = V(J)$. A toric sequence principalizes $J$ if and only if it principalizes $\bar J$.
2. Stage $\bar{\mathrm{M}}$ has the properties of Stage M used in Proposition 12.25.9, Lemmas 12.25.8 and 12.25.10 and Theorem 12.25.18.
3. The proof of Theorem 12.27.13 holds with Stage $\bar{\mathrm{M}}$ and Stage $\bar\beta$ of the version with A in place of Stage M and Stage β, given (F1) to (F3).

Lean: none.

Status: parts 1 and 2 are proved here; part 3 is proved here, given (F1) to (F3).

*Proof.* Part 1. The lattice points of $\Gamma(J)$ are exponents of elements of $\bar J$, and $\bar J \subseteq I_x(\Gamma(J))$, so the two polyhedra agree. The minimum of a linear function on $\Gamma$ is attained at a vertex, and the vertices are exponents of generators of $J$. A toric sequence principalizes an ideal generated by characters exactly where $\mu$ is linear on the cones (Lemma 12.25.5, part 1), and this depends only on $\mu$.

Part 2. These proofs use $J$ only through $\mu$, through the condition "$\mu$ is not linear on $\tau_i$", and through $V(J)$. All three are the same for $\bar J$.

Part 3. The proof of Theorem 12.27.13 uses Theorem 12.25.7 only through the existence of star subdivisions at cones on which $\mu$ (or the function $\mu'$ of the second structure) is not linear, ending with the function linear on every cone (Proposition 12.27.7 and Lemma 12.27.11). Theorem 12.31.13 gives exactly this for A, also when the divisorial part is not 0, as in the second structures. $\square$

**Remark 12.31.16 (why $\bar J$).** In characteristic $p$ a change of coordinates can preserve $J$ for a reason that does not exist in characteristic 0, and then the functoriality of an algorithm in characteristic 0 says nothing. In case R the change $z \mapsto z + c x y$ preserves $J_b$ in characteristic $p$, because $(z + c x y)^p = z^p + c^p x^p y^p$ and $y^6$ divides $y^p$. Over $\bar{\mathbb{Q}}$ the change $z \mapsto z + x y$ preserves $\bar J_b$ (Example 12.31.8) but not $J_b$, unless $a = b = 1$, when $x y \in J_b$. The change $w \mapsto w + c y^2$ with $c \ne 0$ preserves $\bar J_b$ but not $J_b$, because $(w + c y^2)^4$ contains $4 c w^3 y^2$ and $w^3 y^2 \notin J_b$. Lemma 12.31.7 makes tameness for $\bar J$ the same condition in every characteristic. This is what lets us transport invariance from $\bar{\mathbb{Q}}$ to $k$ in Theorems 12.31.23 and 12.31.24.

### Rees valuations and the group $\mathcal{G}_\Gamma$

In this part $\hat R = k[[x_1, \dots, x_n]]$, $I_E \subseteq \{1, \dots, n\}$ is a set of indices, possibly empty, and E-adapted means $\psi(x_i) \in x_i \hat R^\times$ for $i \in I_E$.

**Lemma 12.31.17 (Rees valuations of $I_x(\Gamma)$).** Let $\Gamma$ be a Newton polyhedron and $\bar J = I_x(\Gamma)$. Then $\bar J$ is integrally closed, the integral closure of a monomial ideal $J$ is $I_x(\Gamma(J))$, and the Rees valuations of $\bar J$ are exactly the $\nu_v$ with $v \in N(\Gamma)$, with $\nu_v(\bar J) = \mu(v)$.

Lean: none.

Status: proved here, given the uniqueness of Rees valuations [HS, Chapter 10].

*Proof.* The integral closure of a monomial ideal of $k[[x]]$ is invariant under the torus action $x_i \mapsto t_i x_i$ with $t \in (k^\times)^n$, and $k$ is infinite, so it is monomial. A monomial $x^m$ is integral over a monomial ideal $J$ if and only if some power $x^{dm}$ lies in $J^d$, that is, if and only if $m$ lies in the convex hull of the exponents of $J$ plus the orthant. So the integral closure of $J$ is $I_x(\Gamma(J))$, and in the same way the integral closure of $\bar J^d$ is $I_x(d\Gamma)$. Since $d\Gamma$ is the intersection of the orthant with the half spaces $\{\langle v, \cdot \rangle \ge d \mu(v)\}$, $v \in N(\Gamma)$,
$$\overline{\bar J^d} = \{f : \nu_v(f) \ge d \mu(v) = d \nu_v(\bar J) \text{ for all } v \in N(\Gamma)\}.$$
So the discrete valuations $\nu_v$, $v \in N(\Gamma)$, have the defining property of a set of Rees valuations. The set is minimal. Fix $v_0 \in N(\Gamma)$. The facet of $v_0$ is not redundant, so the polyhedron cut out by the orthant and the other facet inequalities contains a rational point $q \notin \Gamma$. Choose $d$ with $dq$ integral. Then $x^{dq}$ satisfies every inequality at level $d$ except the one for $v_0$, so without $\nu_{v_0}$ we get a larger ideal. By the uniqueness of Rees valuations [HS, Chapter 10], these are the Rees valuations of $\bar J$. $\square$

**Proposition 12.31.18 (tame automorphisms).** Let $\Gamma$ be a Newton polyhedron, $\bar J = I_x(\Gamma)$, and $\psi$ an E-adapted automorphism of $\hat R$ with $\psi(\bar J) = \bar J$.

1. There is a permutation $\sigma$ of $N(\Gamma)$ with $\nu_v \circ \psi = \nu_{\sigma(v)}$ for all $v \in N(\Gamma)$. So $\nu_v(\psi(x_l)) = \sigma(v)_l$.
2. There is a permutation $\pi$ of $\{1, \dots, n\}$ fixing $I_E$ with $\sigma(v)_l = v_{\pi(l)}$ for all $v$ and $l$.
3. The permutation $\pi$ preserves $\Gamma$, and $\psi = \psi_0 \circ P_\pi$, where $P_\pi(x_l) = x_{\pi(l)}$ and $\psi_0$ lies in the group $\mathcal{G}_\Gamma$ of Definition 12.31.19.

Lean: none.

Status: proved here, given [HS, Chapter 10].

*Proof.* Part 1. The automorphism $\psi$ preserves $\bar J$ and commutes with integral closure, so $f \in \overline{\bar J^d}$ if and only if $\psi(f) \in \overline{\bar J^d}$. So the family $\{\nu_v \circ \psi\}$ has the defining property of a set of Rees valuations of $\bar J$, with $\nu_v \circ \psi(\bar J) = \nu_v(\bar J)$, and it is minimal, because it is in bijection with a minimal family. By uniqueness, $\{\nu_v \circ \psi\} = \{\nu_v\}$. Both sides are normalized with value group $\mathbb{Z}$, so equal valuation rings give equal functions. Evaluate at $x_l$.

Part 2. The linear part $L$ of $\psi$, defined by $\psi(x_l) \equiv \sum_{l'} L_{l l'} x_{l'}$ modulo $\mathfrak{m}^2$, is invertible. So some term of its determinant is not 0: there is a permutation $\pi$ with $L_{l, \pi(l)} \ne 0$ for all $l$. For $l \in I_E$, $\psi(x_l)$ is a unit times $x_l$, so $\pi(l) = l$. Since $\psi(x_l)$ contains the monomial $x_{\pi(l)}$ with a nonzero coefficient, $\sigma(v)_l = \nu_v(\psi(x_l)) \le v_{\pi(l)}$. Summing over $l$ gives $|\sigma(v)| \le |v|$, where $|v| = \sum_l v_l$. Summing over an orbit of $\sigma$, both sides give the same number, so every inequality is an equality: $\sigma(v)_l = v_{\pi(l)}$.

Part 3. Let $\pi$ act on exponents by $(\pi \cdot m)_{\pi(l)} = m_l$, so that $\langle \sigma(v), m \rangle = \langle v, \pi \cdot m \rangle$. Also $\mu(\sigma(v)) = \nu_{\sigma(v)}(\bar J) = \nu_v(\psi(\bar J)) = \mu(v)$. Since $\sigma$ is a bijection of $N(\Gamma)$, (12.31.1) gives: $m \in \Gamma$ if and only if $\langle \sigma(v), m \rangle \ge \mu(\sigma(v))$ for all $v$, if and only if $\pi \cdot m \in \Gamma$. So $P_\pi$ preserves $\bar J$. Put $\psi_0 = \psi \circ P_\pi^{-1}$. Then $\psi_0(x_j) = \psi(x_{\pi^{-1}(j)})$, so $\nu_v(\psi_0(x_j)) = \sigma(v)_{\pi^{-1}(j)} = v_j$. Since $\pi$ fixes $I_E$, $\psi_0$ is E-adapted. $\square$

**Definition 12.31.19 (the group $\mathcal{G}_\Gamma$).** $\mathcal{G}_\Gamma$ is the set of E-adapted automorphisms $\psi$ of $\hat R$ with $\nu_v(\psi(x_j)) \ge v_j$ for all $j$ and all $v \in N(\Gamma)$. Equivalently, every monomial $x^m$ of every $\psi(x_j)$ satisfies $\langle v, m \rangle \ge v_j$ for all $v \in N(\Gamma)$.

**Lemma 12.31.20 (the group $\mathcal{G}_\Gamma$).**

1. Every $\psi \in \mathcal{G}_\Gamma$ satisfies $\nu_v \circ \psi = \nu_v$ for all $v \in N(\Gamma)$. In particular $\psi(I_x(\Gamma)) = I_x(\Gamma)$.
2. $\mathcal{G}_\Gamma$ is a group.
3. A tame automorphism whose linear part has nonzero diagonal entries lies in $\mathcal{G}_\Gamma$. In particular, every tame shift and every diagonal unit change lies in $\mathcal{G}_\Gamma$.

Lean: none.

Status: proved here, given [HS, Chapter 10].

*Proof.* Part 1. $\nu_v(\psi(x^m)) \ge \sum_j m_j \nu_v(\psi(x_j)) \ge \langle v, m \rangle$, and $\nu_v$ is a minimum over monomials, so $\nu_v(\psi(f)) \ge \nu_v(f)$ for all $f$. Hence $\psi(\bar J) \subseteq \bar J$, so $\psi(\bar J) = \bar J$. Proposition 12.31.18, part 1, gives $\sigma$ with $\sigma(v)_l = \nu_v(\psi(x_l)) \ge v_l$. Summing over $l$ and over the orbits of $\sigma$ as before gives $\sigma(v) = v$.

Part 2. By part 1, $\psi^{-1}$ also preserves each $\nu_v$, so $\nu_v(\psi^{-1}(x_j)) = \nu_v(x_j) = v_j$. The inverse of an E-adapted automorphism is E-adapted. Closure under composition follows from part 1.

Part 3. In the proof of Proposition 12.31.18, part 2, we can take $\pi = \mathrm{id}$. Then $\nu_v(\psi(x_l)) = \sigma(v)_l = v_l$. For a diagonal unit change, $\nu_v(u_l x_l) = v_l$ directly. $\square$

**Lemma 12.31.21 (two-sided tame means equal $\bar J$).** Let $c$ and $c' = c \circ \psi$ be E-adapted charts at $Q$ whose polyhedra satisfy $(\mu_0)$.

1. If $\psi$ is two-sided tame, then $\bar J_{c'} = \bar J_c$.
2. If $\bar J_{c'} = \bar J_c$, then $\Gamma_{c'} = \pi^{-1} \cdot \Gamma_c$ for a permutation $\pi$ fixing $I_E$. After the coordinates of $c'$ are renumbered by $\pi$, the change is two-sided tame.

The same holds with $I_E = \emptyset$, for any two regular systems of parameters and any two Newton polyhedra with $(\mu_0)$.

Lean: none.

Status: proved here, given [HS, Chapter 10].

*Proof.* Part 1. $\bar J_{c'} = I_{x'}(\Gamma_c) = \psi(I_x(\Gamma_c)) = \psi(\bar J_c) = \bar J_c$.

Part 2. Write $\Gamma = \Gamma_c$ and $\Gamma' = \Gamma_{c'}$. The Rees valuations of $\bar J_{c'} = \psi(I_x(\Gamma'))$ are the $\nu_{v'} \circ \psi^{-1}$, $v' \in N(\Gamma')$ (Lemma 12.31.17). Since $\bar J_{c'} = \bar J_c$, there is a bijection $s \colon N(\Gamma') \to N(\Gamma)$ with $\nu_{v'} = \nu_{s(v')} \circ \psi$. Choose $\pi$ as in the proof of Proposition 12.31.18, part 2. Then $v'_l = \nu_{s(v')}(\psi(x_l)) \le s(v')_{\pi(l)}$, so $\sum_{v'} |v'| \le \sum_v |v|$. The same argument for $\psi^{-1}$ gives the reverse inequality. So $v'_l = s(v')_{\pi(l)}$ for all $v'$ and $l$. Also $\mu_{\Gamma'}(v') = \nu_{v'}(I_x(\Gamma')) = \nu_{s(v')}(\bar J_c) = \mu_\Gamma(s(v'))$. By (12.31.1), $m \in \Gamma'$ if and only if $\pi \cdot m \in \Gamma$. After renumbering, $\Gamma' = \Gamma$ and $\psi(\bar J_c) = \psi(I_x(\Gamma)) = \bar J_{c'} = \bar J_c$, so the change is two-sided tame. In the whole argument $I_E$ is used only to make $\pi$ fix $I_E$. $\square$

So two-sided tameness is a condition on two ideals of $\hat R$, and it does not depend on a decomposition of the change into steps. A chain of changes, each tame for the $\bar J$ of the chart it starts from, with the same polyhedron at both ends, has the same polyhedron at every step by Lemma 12.31.5. So every step is two-sided tame, and $\bar J$ is the same at both ends.

**Lemma 12.31.22 (facet normals are rays).** Let $\Gamma$ satisfy $(\mu_0)$, let $v \in N(\Gamma)$, and let $\Sigma$ be a fan with support $\mathbb{R}^n_{\ge 0}$ such that $\mu$ is linear on every cone of $\Sigma$. Then $\mathbb{R}_{\ge 0} v$ is a ray of $\Sigma$.

Lean: none.

Status: proved here.

*Proof.* Let $\sigma$ be the cone of $\Sigma$ that contains $v$ in its relative interior, and let $d$ lie in the linear span of $\sigma$. For small $\varepsilon > 0$ the points $v \pm \varepsilon d$ lie in $\sigma$. For $i$ with $v_i = 0$ this forces $d_i = 0$. For small $\varepsilon$, $\mu(v + \varepsilon d) = \mu(v) + \varepsilon \min_m \langle d, m \rangle$, with $m$ running over the vertices of the facet of $v$, because the other vertices have $\langle v, m \rangle > \mu(v)$. Since $\mu$ is linear on $\sigma$, $\mu(v + \varepsilon d) + \mu(v - \varepsilon d) = 2 \mu(v)$, so $\min_m \langle d, m \rangle = \max_m \langle d, m \rangle$. So $d$ is orthogonal to the differences of the vertices of the facet and to the $e_i$ with $v_i = 0$. These vectors span the direction space of the facet, which is $v^\perp$. So $d \in \mathbb{R} v$, and $\sigma$ is the ray $\mathbb{R}_{\ge 0} v$. $\square$

**Theorem 12.31.23 (invariance under $\mathcal{G}_\Gamma$).** Assume (F1) to (F3). Let $c$ and $c' = c \circ \psi$ be charts at $Q$ with $\Gamma_{c'} = \Gamma_c = \Gamma$, where $\Gamma$ satisfies $(\mu_0)$, and let $\psi \in \mathcal{G}_\Gamma$. Then Stage $\bar{\mathrm{M}}$ of $c$ and of $c'$ agree over $\operatorname{Spec} \hat R$, label by label.

Lean: none.

Status: proved here, given (F1) to (F3).

*Proof.* By Theorem 12.31.13, Stage $\bar{\mathrm{M}}$ is the fan sequence $\Sigma_0, \dots, \Sigma_r$ determined by $\mu$, realized in the coordinates $x$ for $c$ and in $x' = \psi(x)$ for $c'$. So the two agree if and only if $\psi$ lifts to every step and maps every center to itself.

Fix $j$ and a monomial $x^m$ of $\psi(x_j)$ with $m_j = 0$. Since $\psi \in \mathcal{G}_\Gamma$, $\langle v, m \rangle \ge v_j$ for all $v \in N(\Gamma)$. By Lemma 12.31.7, which does not depend on the characteristic, the shift $\psi_m \colon x_j \mapsto x_j + x^m$ of $\mathbb{A}^n_{\bar{\mathbb{Q}}}$ preserves $\bar J$ over $\bar{\mathbb{Q}}$. By (F2) for this automorphism, A on $\bar J$ over $\bar{\mathbb{Q}}$ is invariant under $\psi_m$, so $\psi_m$ lifts to every step and maps every center to itself. By the "only if" part of Lemma 12.31.9 over $\bar{\mathbb{Q}}$, $\langle v_\rho, m \rangle \ge (v_\rho)_j$ for every exceptional ray $\rho$ of $\Sigma_r$. If $m_j \ge 1$, the same inequality holds because $v_\rho \ge 0$. So $\nu_{v_\rho}(\psi(x_j)) \ge (v_\rho)_j$ for all $j$ and all exceptional $\rho$. These are statements about the fan, so they hold over $k$. As in the proof of Lemma 12.31.20, part 1, $\nu_{v_\rho}(\psi(f)) \ge \nu_{v_\rho}(f)$ for every $f$. The same holds for $\psi^{-1} \in \mathcal{G}_\Gamma$, so $\psi$ preserves every exceptional valuation. The "if" part of Lemma 12.31.9 uses only this property, so $\psi$ lifts to every $X_{\Sigma_i}$, fixes every exceptional divisor, and so fixes every center. By Remark 12.31.10, formal $\psi$ are allowed. $\square$

No decomposition of $\psi$ into shifts is used. The conditions transported from $\bar{\mathbb{Q}}$ are combinatorial, one monomial at a time, and the conclusion over $k$ is drawn for $\psi$ as a whole.

**Theorem 12.31.24 (equal $\bar J$ and equal Stage $\bar{\mathrm{M}}$).** Assume (F1) to (F3). Let $c$ and $c'$ be E-adapted charts at $Q$ whose polyhedra satisfy $(\mu_0)$, or regular systems of parameters with $I_E = \emptyset$.

1. If $\bar J_c = \bar J_{c'}$, then Stage $\bar{\mathrm{M}}$ of $c$ and of $c'$ agree over $\operatorname{Spec} \hat R$, label by label.
2. If $\Gamma_c = \Gamma_{c'}$ and the two Stage $\bar{\mathrm{M}}$ sequences agree, then $\bar J_c = \bar J_{c'}$.

So, for charts with the same polyhedron, the Stage $\bar{\mathrm{M}}$ sequences agree exactly when the ideals $\bar J$ agree.

Lean: none.

Status: proved here, given (F1) to (F3) and [HS, Chapter 10].

*Proof.* Part 1. By Lemma 12.31.21, part 2, after a renumbering of $c'$ we have $\Gamma_{c'} = \Gamma_c = \Gamma$ and $\psi$ tame. By Proposition 12.31.18, $\psi = \psi_0 \circ P_\pi$ with $\pi$ preserving $\Gamma$ and $\psi_0 \in \mathcal{G}_\Gamma$. Let $c'' = c \circ \psi_0$. Then $c'$ is $c''$ with its coordinates renumbered by $\pi$, and $\Gamma_{c''} = \Gamma$. Theorem 12.31.23 gives the agreement of $c$ and $c''$. The fan sequence is determined by $\mu$, and $\mu$ is invariant under $\pi$. By (F2) for the automorphism $P_\pi$ over $\bar{\mathbb{Q}}$, the fan sequence is invariant under $\pi$. So $c''$ and $c'$ agree.

Part 2. The common fan sequence $\Sigma_r$ is determined by $\mu$. The $l$-th exceptional divisor $D_l$ is the same divisor for both charts, and it belongs to the same ray $v_l$. At the end $\mu$ is linear on every cone (Theorem 12.31.13), and the final space $X$ is regular, hence normal. Let $h \colon X \to \operatorname{Spec} \hat R$ be the composite of the blowups. So $\bar J_c \mathcal{O}_X = \mathcal{O}(-\sum_l \mu(v_l) D_l)$, where the coordinate rays contribute 0 by $(\mu_0)$, and the same holds for $c'$. This matters, because the strict transforms of $\{x_i = 0\}$ and $\{x'_i = 0\}$ are different divisors. By Lemma 12.31.22 every $v \in N(\Gamma)$ is a ray of $\Sigma_r$. So, by (12.31.1),
$$\bar J_c = \{f : \operatorname{ord}_{D_v}(f) \ge \mu(v) \text{ for } v \in N(\Gamma)\} = h_* \mathcal{O}\Big(-\sum_l \mu(v_l) D_l\Big),$$
where the conditions at the other rays follow from those at $N(\Gamma)$. The same holds for $c'$, with the same divisors and the same numbers. So $\bar J_c = \bar J_{c'}$. $\square$

### Validity does not determine the procedure

The simplest hope for gluing is the following statement, which we call C1. *Let $c$ and $c'$ be two charts at a closed point $Q$ with the same $E$, both valid with the same data (conditions (T0) to (T3) of Definition 12.27.2). Then, formally at $Q$, $c' = c \circ \psi$, where $\psi$ is a composite of permutations preserving the polyhedron, diagonal unit changes, and shifts that are tame for the ideal $\bar J$ of the chart they start from.* By Lemma 12.31.5 every step of such a composite shrinks the polyhedron or keeps it. The next example shows that C1 is false.

**Example 12.31.25 (two valid charts with different procedures).** Let $p \ge 7$, $a \ge 1$ and $b \ge 5$. On $U = \mathbb{A}^4$ with coordinates $(x, y, w, z)$ let $E = \{x = 0\} \cup \{y = 0\}$, $G = \operatorname{div}(x^a y^b)$, and
$$F = z^p + x w + y^5.$$
Chart B has the coordinates $(x, y, w, z)$ and $F_B = F$. Chart A has the coordinates $(x, y, w', z)$ with $w' = w + y^2$, and in them
$$F_A = z^p + x w' - x y^2 + y^5.$$
Since $\partial_w F = x$, $\partial_x F = w$ and $\partial_y F = 5 y^4$, and then $F = z^p$, the singular locus of $V(F)$ is the origin, which lies in $\operatorname{Supp} G$. Both charts have the same E-coordinates $x$ and $y$. The ideals are $J_B = (x^a y^b, z^p, x w, y^5) = (z^p, x w, y^5)$, because $b \ge 5$, and $J_A = (z^p, x w', x y^2, y^5)$.

**Proposition 12.31.26 (both charts are valid).** Charts A and B satisfy (T0) to (T3) of Definition 12.27.2 with $r = 0$, and (T1) holds, so there are no exceptional cones.

Lean: none.

Status: proved here.

*Proof.* (T0): no coordinate divides $F_A$ or $F_B$, and $\gamma = (a, b, 0, 0) \ne 0$. (T2) and (T3) are empty for $r = 0$. (T1): a face $f = \sum_i a_i x^{m_i}$ has a singular zero $\zeta$ on the torus only if $f(\zeta) = 0$ and $x_l \partial_l f(\zeta) = \sum_i a_i (m_i)_l \zeta^{m_i} = 0$ for each $l$, where $(m_i)_l$ is read in $k$. For $F_B$ the exponents are $(0, 0, 0, p)$, $(1, 0, 1, 0)$ and $(0, 5, 0, 0)$. In $k$ the first is 0. Only $x w$ has a nonzero $w$-entry, so a face that contains $x w$ has no singular zero on the torus. Without $x w$, only $y^5$ has a nonzero $y$-entry, because 5 is a unit for $p \ge 7$, so $y^5$ is not on such a face either. A single monomial has no zero on the torus. For $F_A$ the exponents are $(0, 0, 0, p)$, $(1, 0, 1, 0)$, $(1, 2, 0, 0)$ and $(0, 5, 0, 0)$. The $w'$-entry rules out $x w'$, then the $x$-entry rules out $x y^2$, and then the $y$-entry rules out $y^5$. $\square$

**Lemma 12.31.27 (the facet that separates the charts).** Let $v = (0, p, 5p, 5)$.

1. $v \in N(\Gamma(J_B))$ and $\mu_B(v) = 5p$.
2. The change from B to A, that is, the shift $w \mapsto w + y^2$, is not tame for $\bar J_B$.
3. The change from A to B, that is, the shift $w' \mapsto w' - y^2$, is tame for $\bar J_A$.
4. $\Gamma(J_B) \subsetneq \Gamma(J_A)$ in the common names of the coordinates.

Lean: none.

Status: proved here.

*Proof.* Part 1. The weight $v$ takes the value $5p$ at $z^p$, $x w$ and $y^5$, and the value $bp \ge 5p$ at $x^a y^b$. So $\mu_B(v) = 5p$, and the face of $v$ contains $(0, 0, 0, p)$, $(1, 0, 1, 0)$, $(0, 5, 0, 0)$ and the direction $e_x$. The vectors $(1, 0, 1, -p)$, $(0, 5, 0, -p)$ and $(1, 0, 0, 0)$ are linearly independent, so the face has dimension 3 and is a facet. It is not a coordinate facet, and $v$ is primitive because $p \ne 5$.

Part 2. $v_w = 5p > 2p = \nu_v(y^2)$, so Lemma 12.31.7 applies. Directly: $x (w + y^2)$ contains $x y^2$, of weight $2p < 5p$.

Part 3. By Lemma 12.31.6 every facet of $\Gamma(J_A)$ with $v_{w'} > 0$ contains a vertex with a positive $w'$-entry, and $x w'$ is the only one. So $\mu_A(v) = v_x + v_{w'}$. Since $x y^2 \in J_A$, $\mu_A(v) \le v_x + 2 v_y$, so $v_{w'} \le 2 v_y = \nu_v(y^2)$. Lemma 12.31.7 applies.

Part 4. By part 3 and Lemma 12.31.5, $\Gamma(J_B) \subseteq \Gamma(J_A)$. The point $(1, 2, 0, 0)$ lies in $\Gamma(J_A)$ but not in $\Gamma(J_B)$, because its $v$-weight is $2p < 5p$. $\square$

**Proposition 12.31.28 (C1 fails).** There is no $\psi$ with $A = B \circ \psi$ that is a composite of permutations preserving the polyhedron, diagonal unit changes and tame shifts, under either reading of "tame": every factor tame for the fixed ideal $\bar J_B$, or every factor tame for the ideal $\bar J$ of the chart it starts from.

Lean: none.

Status: proved here.

*Proof.* First reading. The composite $\psi$ preserves $\bar J_B$, so the monomial ideal of $\Gamma(J_B)$ in the coordinates of B equals the monomial ideal of $\Gamma(J_B)$ in the coordinates of A. The function $x w = x w' - x y^2$ lies in the first ideal, so it lies in the second. A monomial ideal of $k[[x, y, w', z]]$ contains a power series only if it contains each of its monomials. So $(1, 2, 0, 0) \in \Gamma(J_B)$, which Lemma 12.31.27 excludes. Second reading. Permutations preserving the polyhedron and diagonal unit changes are tame (Lemma 12.31.20, part 1). So every factor is tame for the chart it starts from, and Lemma 12.31.5, applied step by step, gives $\Gamma(J_A) \subseteq \Gamma(J_B)$. This contradicts Lemma 12.31.27, part 4. $\square$

**Proposition 12.31.29 (the outputs are not isomorphic).** Let $S_A$ and $S_B$ be sequences of star subdivisions from the orthant, realized in the coordinates of A and of B, such that $\mu_A$ (respectively $\mu_B$) is linear on every cone of the final fan. For example, take Stage $\bar{\mathrm{M}}$ of Theorem 12.25.7 or, given (F1) to (F3), of Theorem 12.31.13. Then the outputs of $S_A$ and $S_B$ are not isomorphic over any neighborhood of the origin in $U$.

Lean: none.

Status: proved here.

*Proof.* By Lemma 12.31.22, $v = (0, p, 5p, 5)$ is a ray of the final fan of $S_B$. It is not a coordinate ray, so it gives an exceptional prime divisor $D_v$ of the output of $S_B$, with $\operatorname{ord}_{D_v}(f) = \nu_v(f)$ in the coordinates of B. Its center on $U$ is the $x$-axis $\{y = w = z = 0\}$, which passes through the origin. An isomorphism over $U$ maps exceptional divisors to exceptional divisors. The exceptional divisors of the output of $S_A$ are toric, so their valuations are monomial in the coordinates of A. So $\operatorname{ord}_{D_v} = \nu^A_{v'}$ for a weight $v'$. Comparing the values on $x$, $y$ and $z$ gives $v'_x = 0$, $v'_y = p$, $v'_z = 5$, and $v'_{w'} = \operatorname{ord}_{D_v}(w + y^2) = \min(5p, 2p) = 2p$. Then $\operatorname{ord}_{D_v}(w) = \nu^A_{v'}(w' - y^2) = 2p$, because $w' - y^2$ has two distinct monomials of $v'$-weight $2p$. But $\operatorname{ord}_{D_v}(w) = \nu_v(w) = 5p$. This is a contradiction. $\square$

**Remark 12.31.30 (what Example 12.31.25 breaks).** The example breaks C1 and the hypothesis of Lemma 12.31.2 for an arbitrary atlas of valid charts: with chart B on one copy of $\mathbb{A}^4$ and chart A on another, the sequences do not agree on the overlap. It does not break gluing in principle. The bad set is one point, and chart B alone gives K1 (Theorem 12.27.13). Chart B is the natural choice here, and we check directly that no single shift of a non-E coordinate shrinks $\Gamma(J_B)$. The non-E coordinates are $w$ and $z$. A shift $z \mapsto z + g$ with $g$ free of $z$ adds $g^p$, all of whose exponents lie in $p \mathbb{Z}^4$, so it cannot cancel $x w$ or $y^5$, and it does not touch $z^p$. A shift $w \mapsto w + g$ with $g$ free of $w$ adds $x g$, which cannot cancel $z^p$, $y^5$ or $x w$. So every vertex of $\Gamma(J_B)$ survives. Chart A can be shrunk, by Lemma 12.31.27, part 3. The general rule that a vertex can be removed only by a shift of a coordinate in which it has positive degree is false; Remark 12.31.39 gives a counterexample.

### Preparedness does not determine the ideal

**Definition 12.31.31 (prepared charts).** Let $c$ be a chart at $Q$.

1. $c$ is *prepared* if no single shift of a non-E coordinate that is tame for $\bar J_c$ makes $\Gamma_c$ strictly smaller.
2. $c$ is *N-prepared* if $\Gamma_{c \circ \psi} = \Gamma_c$ for every E-adapted $\psi$ that is tame for $\bar J_c$ and gives a chart $c \circ \psi$ with the same $\gamma$.

By Lemma 12.31.5, $\Gamma_{c \circ \psi} \subseteq \Gamma_c$ for such $\psi$, so N-prepared means that no tame change shrinks the polyhedron. N-prepared implies prepared. In Example 12.31.25 chart B is prepared and chart A is not (Remark 12.31.30). The corrected form of C1 is the following statement C1'. *Let $c$ and $c'$ be two prepared charts at $Q$ with the same $E$, both valid with the same data. Then, formally at $Q$, $c' = c \circ \psi$, where $\psi$ is a composite of permutations preserving the polyhedron, diagonal unit changes and shifts, each two-sided tame.* By Lemma 12.31.21, part 1, C1' implies $\bar J_c = \bar J_{c'}$. The next example shows that C1' is false, even for N-prepared charts.

**Example 12.31.32 (the node).** Let $p \ge 5$ and $a \ge 3$. On $\mathbb{A}^4$ with coordinates $(x, y, w, z)$ let $E = \{x = 0\}$, $\gamma = (a, 0, 0, 0)$ and
$$F = z^p + y^2 - x^2 + w^3. \tag{12.31.2}$$
Consider three charts with the same E-coordinate $x$:

- $c_0 = (x, y, w, z)$, with $F_0 = z^p + y^2 - x^2 + w^3$;
- $c_+ = (x, y_+, w, z)$ with $y_+ = y - x$, and $F_+ = z^p + y_+^2 + 2 x y_+ + w^3$;
- $c_- = (x, y_-, w, z)$ with $y_- = y + x$, and $F_- = z^p + y_-^2 - 2 x y_- + w^3$.

Since $\partial_x F = -2x$, $\partial_y F = 2y$ and $\partial_w F = 3 w^2$, and then $F = z^p$, the singular locus of $V(F)$ is the origin, and it lies on $E$.

**Lemma 12.31.33 (the three charts are valid).** The charts $c_0$, $c_+$ and $c_-$ satisfy (T0) to (T3) with $r = 0$, and (T1) holds.

Lean: none.

Status: proved here.

*Proof.* (T0): no coordinate divides $F_0$, $F_+$ or $F_-$, because each contains $z^p$, $w^3$ and a pure power of $y$, and $\gamma \ne 0$. (T1): let $f$ be a face of $F_\pm$, that is, the sum of a nonempty subset of the terms $z^p$, $y_\pm^2$, $\pm 2 x y_\pm$, $w^3$. If $w^3$ is a term of $f$, then $\partial_w f = 3 w^2 \ne 0$ on the torus, because $p \ge 5$. If $x y_\pm$ is a term of $f$, then $\partial_x f = \pm 2 y_\pm \ne 0$. If $y_\pm^2$ is a term and $x y_\pm$ is not, then $\partial_{y_\pm} f = 2 y_\pm \ne 0$. Otherwise $f = z^p$, which has no zero on the torus. For $F_0$ the same argument works with $-x^2$ in place of $x y_\pm$, since $\partial_x(-x^2) = -2x$. (T2) and (T3) are empty for $r = 0$. $\square$

**Lemma 12.31.34 (the polyhedra).**

1. $\Gamma_0 = \Gamma(x^2, y^2, w^3, z^p)$, because $x^a$ is redundant. It has one facet that is not a coordinate facet, with normal $v_1 = (3p, 3p, 2p, 6)$ up to a positive factor, and $\mu(v_1) = 6p$.
2. $\Gamma_+ = \Gamma_- = \Gamma(x^a, x y, y^2, w^3, z^p)$ in the respective coordinates. It has exactly two facets that are not coordinate facets. The first has normal $v_1 = (3p, 3p, 2p, 6)$ and $\mu = 6p$, and contains $x y$, $y^2$, $w^3$ and $z^p$. The second has normal $v_2 = (3p, 3p(a - 1), pa, 3a)$ and $\mu = 3pa$, and contains $x^a$, $x y$, $w^3$ and $z^p$. The point $y^2$ has $v_2$-weight $6p(a - 1) > 3pa$, and $x^a$ has $v_1$-weight $3pa > 6p$.
3. The change from $c_0$ to $c_+$ is tame for $\bar J_0$ and strictly shrinks the polyhedron.
4. The change from $c_+$ to $c_-$ is not tame for $\bar J_+$.

Here the normals are given up to a positive factor; the primitive normals are these vectors divided by their greatest common divisor.

Lean: none.

Status: proved here.

*Proof.* Part 1. The weight $v_1$ takes the value $6p$ at $x^2$, $y^2$, $w^3$ and $z^p$, and these four points are affinely independent and span a hyperplane, which is a facet because $v_1$ has all entries positive. A polyhedron generated by one point on each axis has only this facet besides the coordinate facets. The point $x^a$ lies in $\Gamma_0$ because $a \ge 2$.

Part 2. The values are as stated: $v_1$ gives $6p$ at $x y$, $y^2$, $w^3$, $z^p$ and $3pa$ at $x^a$; $v_2$ gives $3pa$ at $x^a$, $x y$, $w^3$, $z^p$ and $6p(a - 1)$ at $y^2$. Since $a \ge 3$, $6p(a - 1) > 3pa$ and $3pa > 6p$. Each of the two sets of four points is affinely independent, so $v_1$ and $v_2$ define facets. Every other facet that is not a coordinate facet would have a normal $v \ge 0$ on which the minimum over the five generators is attained at a set of four affinely independent points, possibly with directions of the orthant. A check of the subsets of four of the five generators, together with the directions $e_l$ for the zero entries of $v$, shows that only $v_1$ and $v_2$ occur. (The referee confirmed the list by computer for $(p, a) = (5, 3)$, $(7, 4)$ and $(11, 5)$; see the appendix.)

Part 3. The change is the shift $y \mapsto y + x$ in the coordinates of $c_0$. Since $\nu_{v_1}(x) = 3p \ge (v_1)_y = 3p$, Lemma 12.31.7 shows that it is tame. The point $(2, 0, 0, 0)$ lies in $\Gamma_0$ but not in $\Gamma_+$, because $\nu_{v_2}(x^2) = 6p < 3pa$.

Part 4. The change is $y_+ \mapsto y_+ + 2x$, and $\nu_{v_2}(x) = 3p < 3p(a - 1) = (v_2)_y$. Lemma 12.31.7 applies. $\square$

**Lemma 12.31.35 (the charts $c_\pm$ are N-prepared).** The charts $c_+$ and $c_-$ are N-prepared, hence prepared. The chart $c_0$ is not prepared.

Lean: none.

Status: proved here, given [HS, Chapter 10].

*Proof.* The chart $c_0$ is not prepared by Lemma 12.31.34, part 3, since $y$ is not an E-coordinate. Take $c_+$; the case of $c_-$ is the same. Let $\psi$ be E-adapted and tame for $\bar J_+$, and write $\mathcal{G} = \mathcal{G}_{\Gamma_+}$. By Proposition 12.31.18, $\psi = \psi_0 \circ P_\pi$ with $\pi$ fixing $x$ and preserving $\Gamma_+$. Then $\pi$ maps vertices to vertices. The vertices on the $y$-, $w$- and $z$-axes are $y^2$, $w^3$ and $z^p$, with different exponents, so $\pi$ is the identity, and $\psi \in \mathcal{G}$. So $\varphi = \psi^{-1} \in \mathcal{G}$ (Lemma 12.31.20, part 2). In the coordinates of $c_+$, $F_{c_+ \circ \psi}$ is $\varphi(F_+) = F_+(\varphi(x), \varphi(y_+), \varphi(w), \varphi(z))$ up to a unit.

The $v_1$-weights of $x$, $y_+$, $w$, $z$ are $3p$, $3p$, $2p$, $6$. A monomial of $v_1$-weight $3p$ is $x$ or $y_+$, because $2p n_w + 6 n_z = 3p$ has no solution for odd $p$. The only monomial of weight $2p$ is $w$, because $6 n_z = 2p$ has no solution for $p \ne 3$. The only monomial of weight 6 is $z$, because $2p > 6$. Now:

- $\varphi(x)$ is a unit times $x$, since $\varphi$ is E-adapted. So $\operatorname{in}_{v_1} \varphi(x) = \alpha_0 x$ with $\alpha_0 = $ the value of the unit at $Q$.
- Every monomial of $\varphi(y_+)$ has $v_2$-weight at least $(v_2)_y = 3p(a - 1) > 3p = \nu_{v_2}(x)$, so $x$ does not occur in $\varphi(y_+)$, and every monomial has $v_1$-weight at least $3p$. So $\operatorname{in}_{v_1} \varphi(y_+) = \beta_0 y_+$, and $\varphi(y_+)$ has no linear term in $x$, $w$ or $z$.
- Every monomial of $\varphi(w)$ has $v_1$-weight at least $2p$, so $\varphi(w)$ has no linear term in $z$, and $\operatorname{in}_{v_1} \varphi(w) = \delta_0 w$.
- $\operatorname{in}_{v_1} \varphi(z) = \varepsilon_0 z$.

So in the order $(x, y_+, w, z)$ the linear part of $\varphi$ is triangular with diagonal entries $\alpha_0$, $\beta_0$, $\delta_0$, $\varepsilon_0$. It is invertible, so these entries are not 0. Since $\operatorname{in}_{v_1}$ is multiplicative and $\operatorname{in}_{v_1} F_+ = z^p + y_+^2 + 2 x y_+ + w^3$,
$$\operatorname{in}_{v_1} \varphi(F_+) = \varepsilon_0^p z^p + \beta_0^2 y_+^2 + 2 \alpha_0 \beta_0 x y_+ + \delta_0^3 w^3,$$
which is not 0. So $z^p$, $y_+^2$, $x y_+$ and $w^3$ are monomials of $F_{c_+ \circ \psi}$. With $x^a$ from $\gamma$ this gives $\Gamma_{c_+ \circ \psi} \supseteq \Gamma_+$, and Lemma 12.31.5 gives the other inclusion. $\square$

**Theorem 12.31.36 (C1' is false).** The charts $c_+$ and $c_-$ of Example 12.31.32 are valid with the same data ($r = 0$), have the same $E$, and are N-prepared. But $\bar J_{c_+} \ne \bar J_{c_-}$. So:

1. there is no change from $c_+$ to $c_-$ that is a composite of two-sided tame steps, and C1' fails;
2. let $S_\pm$ be sequences of star subdivisions from the orthant, realized in the coordinates of $c_\pm$, with $\mu_\pm$ linear on every cone of the final fan; then the outputs of $S_+$ and $S_-$ are not isomorphic over any neighborhood of the origin;
3. given (F1) to (F3), Stage $\bar{\mathrm{M}}$ of $c_+$ and of $c_-$ do not agree near the origin.

Lean: none.

Status: parts 1 and 2 are proved here; part 3 is proved here, given (F1) to (F3).

*Proof.* We have $y_- = y_+ + 2x$, so $y_-^2 = y_+^2 + 4 x y_+ + 4 x^2$. Here $y_-^2 \in \bar J_{c_-}$. In the coordinates of $c_+$, the monomials $y_+^2$ and $x y_+$ lie in $\Gamma_+$, but $x^2$ does not, because $\nu_{v_2}(x^2) = 6p < 3pa$, and $4 \ne 0$ in $k$. Since $\bar J_{c_+}$ is a monomial ideal in the coordinates of $c_+$, $y_-^2 \notin \bar J_{c_+}$.

Part 1 follows from Lemma 12.31.21, part 1. Part 3 follows from Theorem 12.31.24, part 2, since $\Gamma_+ = \Gamma_-$.

Part 2. By Lemma 12.31.22 the ray of $v_2$ is a ray of the final fan of $S_+$. It gives an exceptional prime divisor whose valuation is $\nu^+_{v_2}$, monomial in the coordinates of $c_+$, with center the origin, since all entries of $v_2$ are positive. If the outputs were isomorphic over a neighborhood of the origin, this divisor would be exceptional for $S_-$, so $\nu^+_{v_2} = \nu^-_{w}$ for a weight $w$, monomial in the coordinates of $c_-$. Evaluating on $x$, $y_-$, $w$, $z$ gives $w = (3p, 3p, pa, 3a)$, because $\nu^+_{v_2}(y_-) = \nu^+_{v_2}(y_+ + 2x) = \min(3p(a - 1), 3p) = 3p$. Then $\nu^-_w(y_+) = \nu^-_w(y_- - 2x) = 3p$, because $y_- - 2x$ has two monomials of $w$-weight $3p$. But $\nu^+_{v_2}(y_+) = 3p(a - 1) > 3p$. This is a contradiction. $\square$

So Example 12.31.25 shows that validity alone does not force agreement, and Example 12.31.32 shows that validity together with preparedness does not either. The ambiguity sits in a base coordinate $y$ that is not an E-coordinate, and preparation has two equally good outcomes.

**Example 12.31.37 (an atlas that cannot be glued).** Drop $w^3$: let $F = z^p + y^2 - x^2$ on $\mathbb{A}^4$, with $E = \{x = 0\}$, $\gamma = (a, 0, 0, 0)$, $a \ge 3$ and $p \ge 5$. Then the singular locus of $V(F)$ is the $w$-axis $\{x = y = z = 0\}$, a curve inside $E$. The charts $c_0$ and $c_\pm$, given by the same formulas, are valid with $r = 0$ and (T1), by the proof of Lemma 12.31.33 without the case of $w^3$. Their polyhedra are products of the 3-dimensional polyhedra in $(x, y, z)$ with the $w$-direction. The normals are $(p, p, 0, 2)$ with $\mu = 2p$ for $c_0$, and $(p, p, 0, 2)$ with $\mu = 2p$ and $(p, p(a - 1), 0, a)$ with $\mu = pa$ for $c_\pm$. At every point $Q = (0, 0, w_0, 0)$ the localized ideals of Lemma 12.31.40 are the same monomial ideals in $(x, y_\pm, z)$, and the computation in the proof of Theorem 12.31.36 shows $\bar J_{c_+} \hat{\mathcal O}_Q \ne \bar J_{c_-} \hat{\mathcal O}_Q$, because $x^2$ has weight $2p < pa$ at $(p, p(a - 1), 0, a)$.

Take $U_1 = \{w \ne 1\}$ with $c_+$ and $U_2 = \{w \ne 0\}$ with $c_-$. Both charts are valid, and $U_1 \cup U_2$ contains the bad curve. Given (F1) to (F3), Theorem 12.31.24, part 2, applied to the localized charts, shows that Stage $\bar{\mathrm{M}}$ of $c_+$ and of $c_-$ disagree at every point of the bad curve in $U_1 \cap U_2$. So Lemma 12.31.2 cannot be applied to this atlas. This is not an obstruction to K1: the chart $c_0$ is valid on all of $\mathbb{A}^4$, and Theorem 12.27.13 gives K1 from it without any gluing.

Lean: none.

Status: proved here, given (F1) to (F3) for the disagreement of the sequences; the rest is proved here.

**Proposition 12.31.38 (the symmetry).** In Example 12.31.32 let $\sigma \colon (x, y, w, z) \mapsto (x, -y, w, z)$. Then $\sigma$ preserves $F$ and $E$, and $\sigma(\bar J_{c_+}) = \bar J_{c_-}$. No E-adapted chart $c'$ at the origin with $\Gamma_{c'} = \Gamma_+$ has a $\sigma$-invariant ideal $\bar J_{c'}$.

Lean: none.

Status: proved here, given [HS, Chapter 10].

*Proof.* We have $\sigma(y_+) = -y - x = -y_-$, so $\sigma$ maps the coordinates of $c_+$ to those of $c_-$ up to a sign, and $\sigma(\bar J_{c_+}) = \bar J_{c_-}$.

Suppose that $\sigma(\bar J_{c'}) = \bar J_{c'}$ for a chart $c'$ with coordinates $(x', y', w', z')$ and $\Gamma_{c'} = \Gamma_+$. Since $\sigma$ preserves $E$, $\sigma(x')$ is a unit times $x'$, so $\sigma$ is E-adapted. As in the proof of Lemma 12.31.35, no nontrivial permutation fixing $x'$ preserves $\Gamma_+$, so Proposition 12.31.18 gives $\sigma \in \mathcal{G}_{\Gamma_+}$ in the coordinates of $c'$. So $\nu'_{v_2}(\sigma(y')) \ge 3p(a - 1) > \nu'_{v_2}(x') = 3p$, and $\sigma(y')$ has no linear term in $x'$. Also $\nu'_{v_1}(\sigma(y')) \ge 3p > 2p, 6$, so $\sigma(y')$ has no linear term in $w'$ or $z'$. Hence $dy'$ is an eigenvector of $\sigma$ on $\mathfrak{m} / \mathfrak{m}^2$. In the basis $dx, dy, dw, dz$, $\sigma$ acts by $\operatorname{diag}(1, -1, 1, 1)$, so $dy'$ is a multiple of $dy$ or lies in the span of $dx, dw, dz$.

The part of degree 2 of $F_{c'}$ uses only lattice points of $\Gamma_+$ of total degree 2. These are $(0, 2, 0, 0)$ and $(1, 1, 0, 0)$: every other point of degree 2 has $v_1$-weight less than $6p$ or, for $x'^2$, $v_2$-weight $6p < 3pa$. The vertices $y'^2$ and $x' y'$ of $\Gamma_{c'}$ have nonzero coefficients in $F_{c'}$. So the quadratic part of $F$, as a quadratic form on the tangent space, is a nonzero multiple of $Y'(\kappa_2 Y' + \kappa_3 X')$ with $\kappa_2 \kappa_3 \ne 0$, where $X' = dx'$ and $Y' = dy'$. In the coordinates of $c_0$ it is $Y^2 - X^2 = (Y - X)(Y + X)$. By unique factorization of quadratic forms, $Y'$ is proportional to $Y - X$ or to $Y + X$. This contradicts the eigenvector property. $\square$

So there is no choice between the classes of $c_+$ and $c_-$ that is equivariant for $\sigma$. The chart $c_0$, which is not prepared, is $\sigma$-invariant.

**Remark 12.31.39 (the join of the two prepared charts).**

1. The ideals $\bar J_{c_+}$ and $\bar J_{c_-}$ lie in $\bar J_{c_0}$, by Lemma 12.31.34, part 3, and Lemma 12.31.5. Their sum contains $y_-^2 - y_+^2 = (y + x)^2 - (y - x)^2 = 4 x y$, then $x^2$, because $x y_+ = x y - x^2$, and then $y^2$, $w^3$ and $z^p$. So the integral closure of $\bar J_{c_+} + \bar J_{c_-}$ is $\bar J_{c_0}$.
2. The vertex $x^2$ of $\Gamma_0$ has $y$-degree 0, and the $y$-shift $y \mapsto y + x$ removes it. So the rule that a vertex can be removed only by a shift of a coordinate in which it has positive degree is false.
3. Hironaka's characteristic polyhedron [Hir67] does not see the ambiguity. The initial form $Y^2 - X^2$ has order 2 and directrix coordinates $(x, y)$, so $u = (w, z)$. In all three charts the projected polyhedron $\Delta(F; u; (x, y))$ is the convex hull of $(3/2, 0)$, from $w^3$, and $(0, p/2)$, from $z^p$, plus the quadrant, because the change $y \mapsto y \pm x$ does not involve $u$. Both vertices are not integral, since $p$ is odd, so they are not solvable, and all three charts are well prepared with the same polyhedron.

Lean: none.

Status: proved here.

### Localized charts

The gluing theorem compares charts at points where some of their coordinates are units. The next lemma reduces this case to the case of a chart centered at the point.

**Lemma 12.31.40 (localized charts).** Let $J \subseteq k[x_1, \dots, x_4]$ be a monomial ideal that satisfies $(\mu_0)$, and let $\bar J$ be the ideal generated by the monomials $x^m$ with $m \in \Gamma(J)$. Let $q$ be a closed point of $\mathbb{A}^4$, let $L = \{l : x_l(q) = 0\}$, let $t$ be the number of indices not in $L$, and put $t_l = x_l - x_l(q)$ for $l \notin L$.

1. Let $J_q \subseteq k[x_L]$ be the image of $J$ under $x_l \mapsto 1$ for $l \notin L$. Then $\Gamma(J_q)$ is the image of $\Gamma(J)$ under the projection $\mathbb{R}^4 \to \mathbb{R}^L$, and $\Gamma(J_q)$ satisfies $(\mu_0)$.
2. $(x_L, t)$ is a regular system of parameters of $\hat{\mathcal O}_{\mathbb{A}^4, q}$, and $\bar J \hat{\mathcal O}_{\mathbb{A}^4, q} = I_{(x_L, t)}(\Gamma(J_q) \times \mathbb{R}^t_{\ge 0})$. The polyhedron $\Gamma(J_q) \times \mathbb{R}^t_{\ge 0}$ satisfies $(\mu_0)$.
3. Let $V_L = \{x_l \ne 0 \text{ for } l \notin L\} \cong \mathbb{A}^L \times \mathbb{G}_m^t$. Given (F2), the restriction of Stage $\bar{\mathrm{M}}$ of $J$ to $V_L$ is the pullback of Stage $\bar{\mathrm{M}}$ of $J_q$ on $\mathbb{A}^L$ along the projection $V_L \to \mathbb{A}^L$, label by label. So near $q$, and formally at $q$, Stage $\bar{\mathrm{M}}$ of $J$ is Stage $\bar{\mathrm{M}}$ of the chart $(x_L, t)$ with the polyhedron $\Gamma(J_q) \times \mathbb{R}^t_{\ge 0}$.

Lean: none.

Status: parts 1 and 2 are proved here; part 3 is proved here, given (F2) and [HS, Section 1.4].

*Proof.* Part 1. The map $x_l \mapsto 1$ sends $x^m$ to $x_L^{m_L}$. The projection of the convex hull of finitely many points plus the orthant is the convex hull of the projected points plus the orthant of $\mathbb{R}^L$. For $l \in L$, $\mu_{\Gamma(J_q)}(e_l)$ is the minimum of $m_l$ over $\Gamma(J)$, which is $\mu_{\Gamma(J)}(e_l) = 0$.

Part 2. The elements $x_l$ with $l \in L$ and $t_l$ with $l \notin L$ generate the maximal ideal of $q$, and there are four of them. For $l \notin L$, $x_l = x_l(q) + t_l$ is a unit of $\hat{\mathcal O}_{\mathbb{A}^4, q}$. So $\bar J \hat{\mathcal O}_{\mathbb{A}^4, q}$ is generated by the monomials $x_L^{m_L}$ with $m \in \Gamma(J) \cap \mathbb{Z}^4$. Every lattice point $n$ of $\Gamma(J_q)$ is such an $m_L$: choose a real point $(n, s) \in \Gamma(J)$ and round the entries of $s$ up, which stays in $\Gamma(J)$ because of the orthant. So $\bar J \hat{\mathcal O}_{\mathbb{A}^4, q}$ is the ideal of $k[[x_L, t]]$ generated by the monomials with exponents in $\Gamma(J_q) \times \mathbb{R}^t_{\ge 0}$. The lattice points of a Newton polyhedron form a finitely generated ideal of the monoid $\mathbb{Z}^4_{\ge 0}$, so a power series all of whose monomials lie in the polyhedron lies in the ideal generated by the minimal lattice points. This gives the formula. Condition $(\mu_0)$ holds in the $x_L$-directions by part 1, and in the $t$-directions because no generator involves $t$.

Part 3. The open set $V_L$ is invariant under the torus, and the restriction of a toric blowup sequence to $V_L$ is the toric sequence of the cones in the face $\mathbb{R}^L_{\ge 0}$ of the orthant [Ful93, Section 3.1]. By [HS, Section 1.4], $\bar J$ is the integral closure of $J$ in $k[x]$. Its restriction to $V_L$ is generated by the monomials $x_L^{m_L}$ with $m \in \Gamma(J) \cap \mathbb{Z}^4$, so, by the argument of part 2, it is the pullback of the ideal of $k[x_L]$ generated by the monomials with exponents in $\Gamma(J_q)$, which is $\bar J_q$. By (F2) for the open immersion $V_L \subseteq \mathbb{A}^4$ and for the projection $V_L \to \mathbb{A}^L$, which are smooth, A on $\bar J$ restricted to $V_L$ is the pullback of A on $\bar J_q$, label by label. The same argument applies to the chart $(x_L, t)$ on $\mathbb{A}^4$, with the projection $(x_L, t) \mapsto x_L$. Both pullbacks to $\operatorname{Spec} \hat{\mathcal O}_{\mathbb{A}^4, q}$ come from the same map to $\mathbb{A}^L$, given by $x_L$. $\square$

If one uses an algorithm for which "label by label" is known for open immersions but not for projections, part 3 still holds for the centers, and Lemma 12.31.2 needs only the centers once the labels are fixed on one chart. Theorem 12.31.24 compares sequences on spaces of the same dimension, so it is not affected.

### The gluing theorem

We now state the conditional gluing theorem. We work in the following setting.

- $U$ is a regular quasi-projective 4-fold over $k$, with $D$ and $G$ as in K1, $E = \operatorname{Supp} G$, and bad set $Z$, the set of points of $\operatorname{Supp} D \cap \operatorname{Supp} G$ at which $D$ is singular.
- The algorithm A of Definition 12.31.11 is used, and (F1) to (F3) are assumed.
- For $i$ in a finite set, $c_i \colon U_i \to \mathbb{A}^4$ is an étale morphism on an open set $U_i \subseteq U$ with a polynomial $F_i$ and an exponent $\gamma_i$, such that $D|_{U_i} = c_i^* \operatorname{div}(F_i)$ and $G|_{U_i} = c_i^* \operatorname{div}(x^{\gamma_i})$, and $c_i^{-1}$ of the coordinate hyperplanes in the support of $\gamma_i$ is $E \cap U_i$. We call $c_i$ an *étale chart*. All the $(F_i, \gamma_i)$ satisfy (T0), (T1'), (T2) and (T3) of Definition 12.27.2 with the same data. We say that the charts are *RT-valid*.
- $J_i = (x^{\gamma_i}) + (\text{the monomials of } F_i) \subseteq k[x]$, $\bar J_i$ is its integral closure, which is the monomial ideal of $\Gamma(J_i)$ [HS, Section 1.4], and $\mathcal J_i = c_i^* \bar J_i \subseteq \mathcal O_{U_i}$. By abuse of notation we also write $\bar J_i$ for $\mathcal J_i$, and $V(J_i)$ for $c_i^{-1}(V(J_i))$.
- $\Pi_i$ is Stage $\bar{\mathrm{M}}$ followed by Stage $\bar\beta$ of $(F_i, \gamma_i)$ on $\mathbb{A}^4$, run with A as in Proposition 12.31.15, part 3, and pulled back to $U_i$ along $c_i$.
- $N_i \subseteq U_i$ is the image of the locus where $\Pi_i$ is not an isomorphism, $X_{M, i}$ is the output of Stage $\bar{\mathrm{M}}$ of $c_i$, and $K'_i \subseteq X_{M, i}$ is the image of the locus where Stage $\bar\beta$ is not an isomorphism.
- $U' = \bigcup_i U_i$ and $U_{ij} = U_i \cap U_j$.

Blowing up commutes with flat base change, so $\Pi_i$ is a sequence of blowups of $U_i$ whose centers are the preimages of the centers on $\mathbb{A}^4$. These preimages are regular, because $c_i$ is étale, but they can have several components.

**Theorem 12.31.41 (gluing under equal $\bar J$).** In this setting, assume the following.

- (a) *Cover.* $Z \subseteq U'$, and the closure in $U$ of $\bigcup_i N_i$ lies in $U'$.
- (b'') *Stage $\bar{\mathrm{M}}$ on the overlaps.* $\bar J_i = \bar J_j$ as ideal sheaves on $U_{ij}$ for all $i$ and $j$.
- (c'') *Stage $\bar\beta$ on the overlaps.* Let $X_M \to U'$ be the glued output of Stage $\bar{\mathrm{M}}$, which exists by (b'') (step 2 of the proof). At every closed point $Q'$ of $X_M$ over $U_{ij}$ that lies in $K'_i \cup K'_j$, the point $Q'$ lies in the open sets of the β-structures (Lemma 12.27.8) of both charts, and the integral closures of the residual ideals agree in $\hat{\mathcal O}_{X_M, Q'}$. Here the residual ideal $I_{0, i}$ is defined by $J'_i = \mathcal O(-A_{0, i}) \cdot I_{0, i}$, where $J'_i$ is the ideal of the β-structure of $c_i$ and $A_{0, i}$ is its divisorial part (Definition 12.31.11).
- (d) *Residual set.* Either every $(F_i, \gamma_i)$ satisfies (T1), or we accept the residual set $R$ of conclusion 2.

Then:

1. The $\Pi_i$ glue to one labelled sequence of blowups of $U$ with regular centers. Blown up one component at a time, it is a sequence of Lemma 12.16.68 for $(U, D, G)$. It is an isomorphism outside a set $N \subseteq U'$ that is closed in $U$, with $N \cap U_i = N_i$.
2. Let $B_N$ be the set of points of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ at which $D_N$ is singular, and let $R = \rho_N(B_N)$. Then $R \subseteq \bigcup_i c_i^{-1}(B_{{\rm exc}, i})$, where $B_{{\rm exc}, i}$ is the set $B_{\rm exc}$ of Theorem 12.27.13 for $(F_i, \gamma_i)$.
3. If every $(F_i, \gamma_i)$ satisfies (T1), then $R = \emptyset$, and the conclusion of Theorem 12.16.14 holds for $(U, \mathcal O(-D) + \mathcal O(-G))$.

Lean: none.

Status: proved here, given (a) to (d), (F1) to (F3) and [HS, Chapter 10], and given Theorem 12.27.13 in the form of Proposition 12.31.15, part 3.

Hypothesis (b'') is local. Two coherent ideals $I$ and $I'$ on $U_{ij}$ are equal if and only if the coherent sheaves $(I + I') / I$ and $(I + I') / I'$ are 0. The support of a coherent sheaf is closed, and a nonempty closed subset of a scheme of finite type over $k$ contains a closed point. Completion is faithfully flat [Mat, Section 8]. So (b'') holds if and only if $\bar J_i \hat{\mathcal O}_{U, Q} = \bar J_j \hat{\mathcal O}_{U, Q}$ at every closed point $Q$ of $U_{ij}$. Off $V(J_i) \cup V(J_j)$ both ideals are the unit ideal, so only the points of $V(J_i) \cup V(J_j)$ matter. Since $V(\bar J_i) = V(J_i)$, (b'') forces $V(J_i) \cap U_{ij} = V(J_j) \cap U_{ij}$. The same remarks apply to (c'').

*Proof.* Step 0. By Proposition 12.31.15, part 3, the proof of Theorem 12.27.13 holds for each $(F_i, \gamma_i)$ with Stage $\bar{\mathrm{M}}$ and Stage $\bar\beta$ run with A. So the sequence on $\mathbb{A}^4$ is a sequence of Lemma 12.16.68, and its final $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that does not lie over $B_{{\rm exc}, i}$. The pair of Lemma 12.16.68, the conditions on the centers, and regularity are compatible with étale base change. So the same holds for $\Pi_i$ on $U_i$, with each center blown up one component at a time. The components of a regular closed subscheme are disjoint, so the order does not matter.

Step 1 (Stage $\bar{\mathrm{M}}$ at a closed point of an overlap). Let $Q \in U_{ij}$ be closed. Since $k$ is algebraically closed, $c_i$ induces an isomorphism $\hat{\mathcal O}_{\mathbb{A}^4, c_i(Q)} \cong \hat{\mathcal O}_{U, Q}$. By Lemma 12.31.40, parts 2 and 3, formally at $Q$ Stage $\bar{\mathrm{M}}$ of $c_i$ is Stage $\bar{\mathrm{M}}$ of a regular system of parameters $(x_{L_i}, t)$ of $\hat{\mathcal O}_{U, Q}$ for a polyhedron with $(\mu_0)$, and $\bar J_i \hat{\mathcal O}_{U, Q}$ is the ideal $I_{(x_{L_i}, t)}$ of this polyhedron. The same holds for $c_j$, possibly with a different number of coordinates of type $t$. By (b'') the two ideals of $\hat{\mathcal O}_{U, Q}$ are equal. Theorem 12.31.24, part 1, in the form with $I_E = \emptyset$, shows that the two Stage $\bar{\mathrm{M}}$ sequences agree over $\operatorname{Spec} \hat{\mathcal O}_{U, Q}$, label by label. The change of coordinates is formal, which Remark 12.31.10 allows.

Step 2 (from formal to local, and gluing). We show by induction on the labels that the restrictions of Stage $\bar{\mathrm{M}}$ of $c_i$ and of $c_j$ to $U_{ij}$ agree. Suppose that the two sequences agree for the labels before $\lambda$. Then the two spaces $X_\lambda$ over $U_{ij}$ are the same, and $X_\lambda \to U_{ij}$ is proper. The two centers with label $\lambda$ are closed subschemes of $X_\lambda$ that agree after the base change to $\operatorname{Spec} \hat{\mathcal O}_{U, Q}$ for every closed point $Q$, by step 1. By Remark 12.31.10 they are equal. So the sequences agree on $U_{ij}$, label by label, and Lemma 12.31.2, part 1, glues them to a labelled sequence $X_M \to U'$.

Step 3 (Stage $\bar\beta$). Let $Q'$ be a closed point of $X_M$ over $U_{ij}$. If $Q' \notin K'_i \cup K'_j$, both Stage $\bar\beta$ sequences are isomorphisms near $Q'$. Otherwise, by (c''), $Q'$ lies in the open sets of the β-structures of both charts. For $c_i$ choose a maximal cone $\sigma$ of the regular fan of its β-structure such that $Q'$ lies in the chart $U_\sigma \cong \mathbb{A}^4$. In the toric coordinates of $U_\sigma$, $J'_i = \chi^m \cdot I_{0, i}$, where $\chi^m$ generates the divisorial part, and $I_{0, i}$ is a monomial ideal that satisfies $(\mu_0)$. By Theorem 12.31.13 and (F2) for the open immersion of $U_\sigma$, Stage $\bar\beta$ of $c_i$ near $Q'$ is A on $\bar I_{0, i}$ in $U_\sigma$. By Lemma 12.31.40, applied in $U_\sigma$, it is formally at $Q'$ the Stage $\bar{\mathrm{M}}$ of a localized chart. The same holds for $c_j$, in the toric coordinates of its own β-structure. These coordinates are not E-adapted for any fixed divisor, because the boundary divisors of the two β-structures need not correspond. Theorem 12.31.24, part 1, in the form with $I_E = \emptyset$, needs no E-adaptedness. By (c'') the two residual ideals agree in $\hat{\mathcal O}_{X_M, Q'}$, so the two sequences agree formally at $Q'$. The divisorial parts $A_{0, i}$ and $A_{0, j}$ need not agree, but the sequence depends only on the residual ideal (Definition 12.31.11). As in step 2, the sequences agree on the preimage of $U_{ij}$, and Lemma 12.31.2, part 1, glues Stage $\bar\beta$ over $X_M$.

Step 4 (extension to $U$). Steps 2 and 3 give a labelled sequence $S'$ on $U'$ that restricts to $\Pi_i$ on each $U_i$. Its centers are closed in spaces proper over $U'$. The image $N'$ of the union of its centers is $\bigcup_i N_i$: indeed $N_j \cap U_i = N_i \cap U_j$, because $\Pi_i$ and $\Pi_j$ agree on $U_{ij}$, so $N' \cap U_i = N_i$. By (a), the closure of $N'$ in $U$ lies in $U'$. Lemma 12.31.2, part 2, extends $S'$ to a labelled sequence on $U$ that is an isomorphism over $U \setminus N'$, and $N'$ is closed in $U$. Put $N = N'$. By step 0 and Lemma 12.31.2, part 1, the sequence, blown up one component at a time, is a sequence of Lemma 12.16.68. This proves conclusion 1.

Step 5 (the residual set). Let $q \in B_N$ and $Q = \rho_N(q)$. If $Q \notin U'$, then $Q \notin N$, so $\rho_N$ is an isomorphism near $q$, and the pair at $q$ is the pair $(D, G)$ at $Q$. So $Q \in Z \subseteq U'$ by (a), which is false. So $Q \in U_i$ for some $i$, and over $U_i$ the sequence is $\Pi_i$. By step 0, $D_N$ is regular at $q$ unless $q$ lies over $c_i^{-1}(B_{{\rm exc}, i})$. This proves conclusion 2. If every $(F_i, \gamma_i)$ satisfies (T1), then every $B_{{\rm exc}, i}$ is empty (Theorem 12.27.13), so $R = \emptyset$, and Lemma 12.16.68, part 5, gives conclusion 3. $\square$

If $R \ne \emptyset$, the theorem does not treat the points of $R$. Corollary 12.16.35 shows what local input at these points would give K1.

**Corollary 12.31.42 (checking the hypotheses).** In the setting of Theorem 12.31.41:

1. Let (b) be the condition that, at every closed point $Q$ of $U_{ij} \cap (V(J_i) \cup V(J_j))$, the localized charts of $c_i$ and $c_j$ at $Q$ differ by a composite of permutations preserving the polyhedron, diagonal unit changes and two-sided tame shifts. Then (b) implies (b''). Conversely, (b'') gives at each such point only a permutation followed by one element of $\mathcal{G}_\Gamma$, and a formal element of $\mathcal{G}_\Gamma$ is in general not a finite composite of shifts. So (b'') is weaker than (b), and by Theorem 12.31.24 it is the right replacement for (b).
2. Suppose that $U$, the open sets $U_i$, the charts $c_i$ and an affine open cover of each $U_{ij}$ are given by explicit equations over a finitely generated extension $k_0$ of $\mathbb{F}_p$. Then (b'') can be decided by Gröbner bases.
3. (b'') holds on $U_{ij}$ in each of these cases: (i) at each closed point $Q$ of $U_{ij}$ the localized charts differ by a two-sided tame change; (ii) $\Gamma(J_i) = \Gamma(J_j)$ and $c_j^* x_l = u_l \cdot c_i^* x_l$ on $U_{ij}$ for each $l$, with units $u_l$ on $U_{ij}$.
4. (c'') reduces in the same way to ideal membership for the residual ideals in the charts $U_\sigma \cong \mathbb{A}^4$ of the β-structures. But it can be checked only after $X_M$ has been built and the β-structures have been written on it.

Lean: none.

Status: proved here, given [HS, Chapter 10].

*Proof.* Part 1. By Lemma 12.31.21, part 1, and the paragraph after it, a composite of two-sided tame steps does not change $\bar J$, so (b) gives $\bar J_i \hat{\mathcal O}_{U, Q} = \bar J_j \hat{\mathcal O}_{U, Q}$ at the points of $V(J_i) \cup V(J_j)$, and this is (b'') by the remark after Theorem 12.31.41. Conversely, by Lemma 12.31.21, part 2, and Proposition 12.31.18, equal ideals give $\psi = \psi_0 \circ P_\pi$ with $\psi_0 \in \mathcal{G}_\Gamma$, and nothing more.

Part 2. The ideal $\bar J_i$ of $k[x]$ is generated by the finitely many minimal lattice points of $\Gamma(J_i)$, which can be computed from the vertices. So $\mathcal J_i$ is generated on $U_i$ by the pullbacks of finitely many monomials, and likewise for $j$. On each affine open set of the given cover of $U_{ij}$, equality of the two ideals is a pair of ideal memberships in a finitely presented $k_0$-algebra, which Gröbner bases decide. The field extension $k_0 \to k$ is faithfully flat, so the equality over $k_0$ is equivalent to the equality over $k$.

Part 3. Case (i) is part 1 at each point. In case (ii) the pullback of a monomial $x^m$ by $c_j$ is $u^m$ times its pullback by $c_i$, and $u^m$ is a unit, so the two pullbacks of the monomial ideal of $\Gamma(J_i) = \Gamma(J_j)$ agree.

Part 4. The residual ideals are monomial in the toric coordinates of the charts $U_\sigma$, so the argument of part 2 applies once these charts are explicit. $\square$

**Remark 12.31.43 (isolated bad points).** Suppose that $Z$ is finite, and that for each $Q \in Z$ there is an RT-valid étale chart $c_Q$ on a neighborhood $U_Q$ of $Q$. If the sets $U_Q$ are disjoint, (b'') and (c'') are empty, and Theorem 12.31.41 applies if (a) holds. Condition (a) is not automatic: $V(J_Q)$ can be larger than $Z$, for example along $E$, and then $N_Q$ need not be closed in $U$. It holds, for example, if $V(J_Q) \cap U_Q = \{Q\}$. This is the case in Example 12.31.32, where $V(J_0) = V(J_\pm) = \{0\}$. So Theorem 12.31.36 refutes C1' but does not obstruct K1 for that example. The theorem does not give the atlas. It is conditional on an atlas that satisfies (a), (b'') and (c'').

### A conjecture: the coarsest valid ideal

Examples 12.31.25 and 12.31.32 suggest that one should coarsen the charts rather than prepare them. In Example 12.31.25, $\bar J_B \subseteq \bar J_A$, because the change from A to B is tame for $\bar J_A$ and shrinks the polyhedron (Lemma 12.31.27 and Lemma 12.31.5). In Example 12.31.32, $\bar J_{c_\pm} \subseteq \bar J_{c_0}$ (Remark 12.31.39). In both examples the larger ideal comes from a valid chart.

A *valid chart at* a closed point $Q$ of $U$ is an E-adapted étale chart $c$ on an open neighborhood $U_c$ of $Q$, in the sense of the setting of Theorem 12.31.41, that is RT-valid with the fixed data. Its *ideal at* $Q$ is $\bar J_c \hat{\mathcal O}_{U, Q}$, which Lemma 12.31.40 describes in coordinates.

**Conjecture 12.31.44 (the coarsest valid ideal).** Assume that every point of $Z$ has a valid chart. Then there are an open neighborhood $V$ of $Z$ and a coherent ideal $\mathcal J \subseteq \mathcal O_V$ with the following property. For every closed point $Q$ of $V$ that has a valid chart, $\mathcal J \hat{\mathcal O}_{U, Q}$ is the largest element, under inclusion, of the set of ideals at $Q$ of the valid charts at $Q$, and it is the ideal at $Q$ of a valid chart.

Lean: none.

Status: open.

A largest element is unique if it exists. So the content of the conjecture is existence: of a largest element at each point, of a valid chart that realizes it, and of a coherent ideal that interpolates these elements.

**Remark 12.31.45 (what the conjecture would give).**

1. If the largest element at $Q$ exists, it is invariant under every automorphism $\alpha$ of $(U, D, E)$ fixing $Q$, because $c \mapsto c \circ \alpha^{-1}$ maps valid charts at $Q$ to valid charts at $Q$ with the same data. This agrees with Proposition 12.31.38: the chart $c_0$ is $\sigma$-invariant, and $c_\pm$ are not.
2. The conjecture gives an atlas that satisfies (b''). Let $Q \in Z$ and let $c_Q$ be a valid chart on $U_Q$ that realizes $\mathcal J$ at $Q$. At every closed point $Q''$ of $U_Q \cap V$, $c_Q$ is a valid chart at $Q''$, so $\bar J_{c_Q} \hat{\mathcal O}_{U, Q''} \subseteq \mathcal J \hat{\mathcal O}_{U, Q''}$. By the argument after Theorem 12.31.41, $\bar J_{c_Q} \subseteq \mathcal J$ on $U_Q \cap V$. The coherent sheaf $\mathcal J / \bar J_{c_Q}$ vanishes after completion at $Q$, so it vanishes on a neighborhood $W_Q$ of $Q$. On $W_Q$, $\bar J_{c_Q} = \mathcal J$. Finitely many $W_Q$ cover $Z$, and the charts $c_Q|_{W_Q}$ satisfy (b''), because all their ideals equal $\mathcal J$. Hypotheses (a) and (c'') must still be checked.
3. The evidence is weak. In Example 12.31.32, $\bar J_{c_0}$ is the integral closure of $\bar J_{c_+} + \bar J_{c_-}$, so $c_0$ is coarser than both prepared charts. This does not show that $\bar J_{c_0}$ is the largest ideal at the origin. A referee tested, for $p = 5$ and $a = 3$, the 23 changes of $c_0$ given by $y' = y + \alpha w + \beta z + \gamma' z^2$ and $w' = w + \delta z$ with $\alpha \in \{0, 1, 2\}$ and $\beta, \gamma', \delta \in \{0, 1\}$, not all 0. Every one of the 23 charts has between 1 and 5 faces with a singular zero on the torus, so none of them is valid with $r = 0$. This is consistent with the conjecture, and it is not a proof.

### What remains open for K1

**Problem 12.31.46 (open problems on gluing).**

1. Let $U$ be a regular quasi-projective 4-fold whose bad set is covered by valid charts. Construct an atlas of valid charts that satisfies (a), (b'') and (c'') of Theorem 12.31.41, or prove Conjecture 12.31.44.
2. Avoid the gluing: prove the local hypothesis of Corollary 12.16.35, that is, a resolution of an isolated singular point of a complete local ring of dimension 4 and characteristic $p$ by blowups over the closed point, together with a model as in that corollary whose singular set is finite. In the research notes of this project this local problem is called $\mathrm{RelPrinc}_{4, \rm closed}$. It has no number in this handbook.
3. Match (F1) to (F3) with statement numbers in [BM97], [EV98], [Wlo05] or [Kol07].
4. Treat overlaps of charts with different data, and charts of other types than those of Theorem 12.27.13.
5. Extend Theorem 12.31.41 to perfect fields that are not algebraically closed.

Lean: none.

Status: open.

We end with the state of K1 after this section. For a single polynomial on $\mathbb{A}^4$ in good coordinates the toric theorems of this chapter give K1. On a general regular 4-fold the procedures of the charts must glue. Theorem 12.31.41 shows that they glue when the ideals $\bar J$ of the charts agree on the overlaps, and Corollary 12.31.42 shows that this condition is a finite computation once the atlas is explicit. Examples 12.31.25 and 12.31.32 show that validity and preparedness do not give such an atlas, and Proposition 12.31.38 shows that preparation can be forced to break a symmetry of the data. So K1 for a general regular 4-fold whose bad set is covered by valid charts needs one of two things that we do not have: an atlas of valid charts with equal $\bar J$ on the overlaps, for example from Conjecture 12.31.44, or the local problem of Problem 12.31.46, part 2.

### Exercises

1. Show that the noetherian hypothesis in the paragraph after Definition 12.31.4 is needed. Hint: in $k[x_n : n \in \mathbb{Z}]$ let $\psi(x_n) = x_{n+1}$ and $I = (x_n : n \ge 0)$; then $\psi(I) = (x_n : n \ge 1)$.
2. In Example 12.31.25, show that $N(\Gamma(J_B)) = \{(0, p, 5p, 5), (5p, p, 0, 5)\}$. Hint: a facet normal $v$ with $\mu(v) > 0$ has exactly one of $v_x$ and $v_w$ equal to 0; then use the symmetry $x \leftrightarrow w$.
3. In Example 12.31.25, compute $\mu_A(v)$ for $v = (0, p, 5p, 5)$. Hint: the monomial $x y^2$ has weight $2p$.
4. Check the formula for $F_+$ in Example 12.31.32. Hint: $y_+^2 + 2 x y_+ = y^2 - x^2$.
5. Show directly that $x^2$ lies in $\bar J_{c_+} + \bar J_{c_-}$. Hint: $(y + x)^2 - (y - x)^2 = 4 x y$, and $x y_+ = x y - x^2$.
6. In Example 12.31.37, find the facet normals of the polyhedra of $c_0$ and of $c_+$. Hint: the answer is $(p, p, 0, 2)$ for $c_0$, and $(p, p, 0, 2)$ and $(p, p(a - 1), 0, a)$ for $c_+$, up to a positive factor.
7. Show that a diagonal unit change preserves every $\nu_v$, and so is tame for every $\bar J$. Hint: $x^m \mapsto u^m x^m$, and $u^m$ has a nonzero constant term.

### What this section does not prove

- It does not prove K1 for any 4-fold that is not covered by the earlier toric theorems. Theorem 12.31.41 is conditional on an atlas that satisfies (a), (b'') and (c'').
- It does not construct such an atlas. Conjecture 12.31.44 and Problem 12.31.46 are open.
- It does not prove that $c_0$ is the coarsest valid chart in Example 12.31.32. It proves only that $c_0$ is coarser than $c_+$ and $c_-$.
- It does not match (F1) to (F3) with statement numbers in the literature. Every result that uses them says so.
- It does not treat overlaps of charts with different data, or charts of other types than those of Theorem 12.27.13.
- It works over an algebraically closed field.

### Status

- Lemmas 12.31.2, 12.31.5 to 12.31.7, 12.31.9, 12.31.22, 12.31.27, 12.31.33 and 12.31.34, Propositions 12.31.26, 12.31.28 and 12.31.29, Theorem 12.31.36, parts 1 and 2, Examples 12.31.8, 12.31.25 and 12.31.32, and Remarks 12.31.10, 12.31.30 and 12.31.39 are proved here by hand. Lemma 12.31.40, parts 1 and 2, is proved here.
- Lemmas 12.31.17, 12.31.20, 12.31.21 and 12.31.35, Propositions 12.31.18 and 12.31.38, and Corollary 12.31.42 are proved here, given the uniqueness of Rees valuations [HS, Chapter 10].
- Lemma 12.31.12, Theorems 12.31.13, 12.31.23, 12.31.24 and 12.31.41, Proposition 12.31.15, part 3, Theorem 12.31.36, part 3, Example 12.31.37 (the disagreement of the sequences) and Lemma 12.31.40, part 3, are proved here, given (F1) to (F3) or the part of them they name. Theorem 12.31.41 also needs its hypotheses (a) to (d), and Theorem 12.27.13, which is proved given [Kol07, Theorem 68] and [CJS20, Theorem 0.3].
- Conjecture 12.31.44 and Problem 12.31.46 are open. No item depends on a computer.
- The results come from research notes of this project and from referee reports on them. While we checked the notes, we made these corrections. (1) Theorem 12.31.36, part 3, needs Theorem 12.31.24, part 2, and so (F1) to (F3); part 2 has a direct proof. (2) Example 12.31.37 depends on (F1) to (F3), and it obstructs only the atlas $\{c_+, c_-\}$, not K1. (3) In Corollary 12.31.42, part 1, the converse is not claimed: (b'') gives one element of $\mathcal{G}_\Gamma$ after a permutation, not a composite of shifts. (4) Remark 12.31.43 needs hypothesis (a). (5) Remark 12.31.45 does not call $c_0$ the coarsest valid chart. (6) Step 3 of the proof of Theorem 12.31.41 applies Theorem 12.31.24 with $I_E = \emptyset$, because the toric coordinates of the β-structures are not E-adapted. (7) In (b''), the equality is needed only at the points of $V(J_i) \cup V(J_j)$. (8) Hypothesis (c'') compares the residual ideals, after the divisorial parts are split off (Definition 12.31.11). (9) Lemma 12.31.2, part 2, asks that the closure of $N'$ lie in $U'$. (10) We do not use a related example of the notes, which the referee showed to fail when $p$ divides $a - 2$, nor the relative case of a comparison of base coordinates, whose proof was incomplete.

### Notes and references

Hironaka's characteristic polyhedron [Hir67] is the intersection of the Newton polyhedra over all choices of the dependent coordinates, and it is attained by well prepared coordinates. Remark 12.31.39 shows that it does not see the choice between $c_+$ and $c_-$. The algorithms of [BM97], [EV98] and [Wlo05] blow up the maximal strata of an invariant, and this is why they carry labels. The integral closure of a monomial ideal and its Rees valuations are in [HS]. The results of this section are results of this project, not in a journal. A referee of this project checked them.

- [BM97] E. Bierstone and P. Milman, Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant, Invent. Math. 128 (1997), 207-302. Used: properties (F1) to (F3) of Definition 12.31.11, without statement numbers.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Used: Theorem 0.3, through Theorem 12.27.13.
- [EV98] S. Encinas and O. Villamayor, Good points and constructive resolution of singularities, Acta Math. 181 (1998), 109-158. Used: as for [BM97].
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press (1993). Used: fans, star subdivisions and the restriction of toric varieties to invariant open sets, in Lemma 12.31.40.
- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. Used: the characteristic polyhedron, in Remark 12.31.39.
- [HS] C. Huneke and I. Swanson, Integral Closure of Ideals, Rings, and Modules (2006). Used: Section 1.4 (the integral closure of a monomial ideal), in Lemma 12.31.40 and Theorem 12.31.41; Chapter 10 (Rees valuations and their uniqueness), in Lemma 12.31.17 and the results that depend on it.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68, through Theorems 12.25.7 and 12.27.13, and 34.1 in Remark 12.31.3.
- [Mat] H. Matsumura, Commutative ring theory. Used: the faithful flatness of the completion of a noetherian local ring, in Remark 12.31.10 and after Theorem 12.31.41.
- [Stacks] The Stacks project. Used: coherent sheaves, supports and closed points of schemes of finite type over a field.
- [Wlo05] J. Włodarczyk, Simple Hironaka resolution in characteristic zero, J. Amer. Math. Soc. 18 (2005), 779-822. Used: as for [BM97].

### Appendix: reproducibility

All computations are exact: Gröbner bases over $\mathbb{F}_p$ in sympy. No floating point is used. No Lean was run. The programs and the logs belong to the research notes and their referee reports, and they are not in the repository. The folders on the servers are deleted. A face $P$ has a singular zero on the torus exactly when the Gröbner basis over $\mathbb{F}_p$ of $(P, x_l \partial_l P, 1 - T x y w z)$ is not $\{1\}$.

**Part 1: the author.** Scripts in sympy over $\mathbb{F}_p$ on server3, for $p \in \{5, 7\}$ and $a \in \{3, 4\}$, on the weight grid $\{0, \dots, 6\}^4$. For $c_0$: 15 distinct faces, none with a singular zero on the torus, and the single facet normal $v_1$ up to a positive factor; the shift $y \mapsto y + x$ is tame, and $x^2 \in \Gamma_0$. For $c_\pm$: 14 faces, none bad; the facets for $(p, a) = (5, 3)$ are $(5, 10, 5, 3)$ with $\mu = 15$ and $(15, 15, 10, 6)$ with $\mu = 30$, and for $(7, 4)$ they are $(21, 63, 28, 12)$ with $\mu = 84$ and $(21, 21, 14, 6)$ with $\mu = 42$, which are $v_2$ and $v_1$ up to a positive factor; the change from $c_+$ to $c_-$ is not tame, and $x^2 \notin \Gamma_\pm$.

**Part 2: the referee.** Scripts in sympy 1.14 over $\mathbb{F}_p$ on server3, run with a memory limit and a time limit. The charts of Example 12.31.32 and of Example 12.31.37 on the grid $\{0, \dots, 6\}^4$ for $(p, a) = (5, 3)$ and $(7, 4)$: no bad face. The facet values of Lemma 12.31.34 for $(p, a) = (5, 3)$, $(7, 4)$ and $(11, 5)$. The faces of $F_A$ and $F_B$ of Example 12.31.25 for $p = 7$ and $11$ on the grid $\{0, \dots, 6\}^4$. The 23 changes of Remark 12.31.45, part 3, for $p = 5$, $a = 3$, on the grid $\{0, \dots, 7\}^4$.

**Summary.** The table lists each statement, its proof, and the independent check.

| statement | proof | independent check |
|---|---|---|
| Proposition 12.31.26 | by hand | referee ($p = 7, 11$) |
| Lemma 12.31.27 and Propositions 12.31.28 and 12.31.29 | by hand | referee read the proofs |
| Lemma 12.31.33 | by hand | author and referee |
| Lemma 12.31.34 | by hand | author ($p \in \{5, 7\}$, $a \in \{3, 4\}$); referee ($(5, 3)$, $(7, 4)$, $(11, 5)$) |
| Lemma 12.31.35 and Theorem 12.31.36 | by hand | referee read the proofs |
| Example 12.31.37 | by hand, given (F1) to (F3) | referee ($(5, 3)$, $(7, 4)$) |
| Theorem 12.31.41 and Corollary 12.31.42 | by hand, given (F1) to (F3) and the hypotheses | referee read the proofs |
| Conjecture 12.31.44 | open | referee (23 changes, none valid) |
