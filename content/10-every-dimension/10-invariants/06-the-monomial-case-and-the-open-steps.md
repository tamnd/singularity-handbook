---
title: "The monomial case, Theorem B and the open steps"
nodes: []
sources: [Gow05, BenV13, KM16, CJS20, Cos87, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial case, Theorem B and the open steps

Section 10.5 reduces target G10.5 for $e = 1$ to the monomial case: after $\mathrm{LogRes}_n$, the critical locus lies in the boundary (Corollary 10.5.9). This section studies what happens after that point. We write the function as a unit times a monomial, we locate the points where the log-Jacobian ideal is not principal monomial, and we prove Theorem B: if the unit is non-degenerate on the faces of its Newton polyhedron, then blowups of strata of the boundary finish. We prove the converse at the deepest strata, and we show how characteristic $p$ produces degenerate faces. The results are project note 39, Sections 4 and 5, with all the fixes of the referee report 39a (fixes F10 to F17). The section ends with the steps that stay open: the centres and the regular locus (project issue G10-21, which we decide here), the globalization of Theorem B (G10-23), the comparison with the strong monomial case of Benito and Villamayor and the tight monomial case of Kawanoue and Matsuki (G10-24), and the status of $\mathrm{LogRes}_4$ (G10-27).

### Setting

Let $k$ be a perfect field of characteristic $p$. Let $Y$ be a smooth $k$-scheme of pure dimension $n$ with a divisor $E$ with simple normal crossings, as in Section 10.4, and let $g \in \mathcal{O}(Y)$. Put $X = V(z^p + g) \subseteq Y \times_k \mathbb{A}^1_k$, the case $e = 1$. An *admissible blowup* is the blowup $\pi$ of a smooth centre $C$ that has normal crossings with $E$, with the new boundary $E' = \pi^{-1}(E \cup C)_{\mathrm{red}}$. Centres of codimension one are allowed; such a blowup is an isomorphism, and it only adds $C$ to the boundary. A blowup is *combinatorial* if it is so in the sense of Corollary 10.4.7(1), that is, the centre is locally an intersection of components of $E$. For a function $f$ we write $\Theta_E(f)$ for the log-Jacobian ideal of Definition 10.4.1, and "principal monomial" has the meaning of Definition 10.5.1. By Lemma 10.3.2(1), $\Theta_E(f)$ depends only on $f$ modulo $p$-th powers. The *monomial case* is the hypothesis of Problem 10.5.5, and $\mathrm{LogRes}_n$ is the statement defined before Corollary 10.5.9.

**Lemma 10.6.1 (the critical locus and the singular locus).** The projection $X \to Y$ is a homeomorphism, and it maps $\operatorname{Sing}(X)$ onto $\operatorname{Crit}(g) = V(\partial_1 g, \dots, \partial_n g)$.

Status: proved here; project note 39, Section 4.1.

Lean: not in Lean.

*Proof.* The projection is finite, surjective and radicial, because over each point $y$ the fibre is $\operatorname{Spec} k(y)[z]/(z^p + g(y))$, which has one point. A finite morphism is closed, so the projection is a homeomorphism. The scheme $Y \times_k \mathbb{A}^1_k$ is smooth over the perfect field $k$, and $X$ is a hypersurface in it. By the Jacobian criterion, $X$ is regular at a point $\xi$ if and only if some partial derivative of $z^p + g$ does not vanish at $\xi$. The derivative in $z$ is $p z^{p-1} = 0$, and the derivative in $x_i$ is $\partial_i g$. So $\xi \in \operatorname{Sing}(X)$ if and only if its image lies in $\operatorname{Crit}(g)$. $\square$

### The unit-monomial form and the bad locus

**Proposition 10.6.2 (unit-monomial form).** Assume $\mathrm{LogRes}_n$. Let $Y$ be affine, and assume that $g$ is not a $p$-th power on any nonempty open subset and that $g$ does not vanish on any component of $Y$. Apply $\mathrm{LogRes}_n$ to $Z = V(g) \cup \operatorname{Crit}(g)$, and let $\pi \colon Y_k \to Y$ be the result, with boundary $E_k$ and $f = \pi^* g$. Then (1) the monomial case holds for $(Y_k, E_k, f)$; (2) at each point of $Y_k$ there are a unit $u$ and a monomial $x^r$ in the components of $E_k$ through the point such that $f = u\, x^r$ near the point.

Status: proved here; project note 39, Proposition 4.6, with fix F11 of the referee report 39a (the hypotheses on $g$ make $Z$ nowhere dense).

Lean: not in Lean.

*Proof.* The set $V(g)$ is nowhere dense, because $g$ does not vanish on a component of $Y$. The set $\operatorname{Crit}(g)$ is nowhere dense by the first step of the proof of Corollary 10.5.9. So $Z$ is nowhere dense, and $\mathrm{LogRes}_n$ applies. (1) We have $\pi^{-1}(\operatorname{Crit}(g)) \subseteq \pi^{-1}(Z) \subseteq E_k$, so Proposition 10.5.8 gives the monomial case. (2) Let $y \in Y_k$. The local ring $R = \mathcal{O}_{Y_k, y}$ is regular, so it is factorial. Let $q$ be a prime factor of $f$ in $R$. Then $V(q) \subseteq V(f) = \pi^{-1}(V(g)) \subseteq E_k$, and $V(q)$ has codimension one, so $V(q)$ is a component of $E_k$ through $y$, and $q$ is a unit times the local equation $x_i$ of that component. So $f = u\, x^r$ with $u$ a unit. $\square$

**Proposition 10.6.3 (the bad locus lies over $p$-divisible strata).** Let $y \in Y$ and assume that $f = u\, x^r$ near $y$, with $u$ a unit and $r$ supported on $E_y$. Then near $y$
$$\Theta_E(f) = x^r \cdot \bigl( r_i u + x_i \partial_i u \ (i \in E),\ \partial_j u \ (j \notin E) \bigr).$$
1. If $p \nmid r_i$ for some $i \in E_y$, then $\Theta_E(f)_y = (x^r)$, and it is principal monomial.
2. If $p \mid r_i$ for each $i \in E_y$, then $\Theta_E(f)_y = x^r \cdot J$ with $J = \Theta_E(u)$. So $\Theta_E(f)$ is principal monomial at $y$ if and only if $J$ is.
3. Assume the monomial case, and that $f$ has such a form near each point. Then the *bad locus* $B = \{y : \Theta_E(f)_y \text{ is not principal monomial}\}$ lies in $Z_p = \{y \in E : p \mid r_i \text{ for each } i \in E_y\}$, and $J$ is in the monomial case near each point of $Z_p$.

Status: proved here; project note 39, Proposition 4.7.

Lean: not in Lean.

*Proof.* The formula is the Leibniz rule: $x_i \partial_i (u x^r) = x^r (r_i u + x_i \partial_i u)$ for $i \in E$, and $\partial_j (u x^r) = x^r \partial_j u$ for $j \notin E$, since $r_j = 0$. In (1), $r_i u + x_i \partial_i u$ is a unit at $y$, because $r_i u(y) \ne 0$. In (2), $r_i u = 0$, so the generators are $x^r$ times the generators of $\Theta_E(u)$. Since $x^r$ is a monomial and a nonzerodivisor, $x^r J$ is principal monomial if and only if $J$ is. (3) By Proposition 10.5.6, $V(\Theta_E(f)) \subseteq E$. So at a point $y \notin E$ we have $\Theta_E(f)_y = (1)$, which is principal monomial. At a point of $E \setminus Z_p$, (1) applies. So $B \subseteq Z_p$. Near a point of $Z_p$, $V(J) \subseteq V(\Theta_E(f)) \subseteq E$ by (2), so $J$ is in the monomial case by Proposition 10.5.6. $\square$

**Remark 10.6.4 (blowups inside $Z_p$).** Along $Z_p$ we have $f = (x^{r/p})^p\, u$, so $\Theta_E(f) = x^r\, \Theta_E(u)$, and the problem is about the unit $u$ modulo $p$-th powers. Let $C \subseteq Z_p$ be an admissible centre of codimension at least $2$. The order of $\pi^* f$ along the exceptional divisor is $\sum_{C \subseteq E_i} r_i$, because $u$ is a unit, and this sum is divisible by $p$. So blowups inside $Z_p$ never make a component with $p \nmid r$ by themselves, and progress must come from the unit. This is where the walls W1 (termination) and W4 (the defect) of the project notes meet.

**Proposition 10.6.5 (restriction to strata).** Let $y \in Z_p$, let $S$ be the component through $y$ of $E_1 \cap \dots \cap E_s$ with local equations $x_1, \dots, x_s$, and let $E|_S$ be the divisor that the other components cut on $S$. Then $J \cdot \mathcal{O}_S = \Theta_{E|_S}(u|_S)$. On the open stratum $S^\circ$, $V(J) \cap S^\circ = \operatorname{Crit}(u|_{S^\circ})$.

Status: proved here; project note 39, Proposition 4.8.

Lean: not in Lean.

*Proof.* For $i \le s$ the generator $x_i \partial_i u$ restricts to $0$ on $S$. For $i > s$ the derivation $\partial_i$ kills $x_1, \dots, x_s$, so it maps $I_S$ into $I_S$ and induces the derivation $\partial_i$ of $\mathcal{O}_S$. So $x_i \partial_i u$ for $i \in E$, $i > s$, and $\partial_j u$ for $j \notin E$ restrict to the generators of $\Theta_{E|_S}(u|_S)$. On $S^\circ$ the divisor $E|_S$ is empty, so $\Theta_{E|_S}(u|_S) = \operatorname{Jac}(u|_{S^\circ})$ there. $\square$

So on a positive dimensional open stratum the bad locus is the critical locus of the restricted unit, a problem in dimension $n - s$. Over the perfect field $k$ it is all of $S^\circ$ exactly when $u|_{S^\circ}$ is locally a $p$-th power. At a $0$-dimensional stratum the restriction of every $J \subseteq \mathfrak{m}_y$ is $0$, so it carries no information. The next example shows that the restrictions to the positive dimensional strata through $y$ do not decide either.

**Example 10.6.6 (restrictions do not decide principality).** Let $p$ be any prime, $Y = \mathbb{A}^2$, $E = V(x_1 x_2)$, $f = x_1^p x_2^p\, u$ and $u = 1 + x_1 + x_2^a$ with $p \nmid a$. Then
$$J = \Theta_E(u) = (x_1,\ a x_2^a) = (x_1,\ x_2^a).$$
It contains the monomial $x_1$, so $J$ is in the monomial case. Its restriction to $S = E_1 = V(x_1)$ is $\Theta_{V(x_2)}(1 + x_2^a) = (x_2^a)$, and its restriction to $E_2$ is $(x_1)$. Both are principal monomial, but $J$ is not principal at the origin. Blow up the origin; this is combinatorial, so $J$ pulls back exactly (Corollary 10.4.7(1)). In the chart $x_1 = x'_1 x_2$ the boundary is $V(x'_1 x_2)$ and $\pi^* J = x_2 \cdot (x'_1, x_2^{a - 1})$. This is principal for $a = 1$ and not principal at the origin of the chart for $a \ge 2$. In the chart $x_2 = x_1 x'_2$ we get $\pi^* J = (x_1)$, and at the other points of the exceptional divisor in the first chart $x'_1$ is a unit, so $\pi^* J = (x_2)$. Repeat at the origin of the first chart: after $j$ blowups along the chain $x_1 = x_1^{(j)} x_2^j$ the ideal is $x_2^j\, (x_1^{(j)}, x_2^{a - j})$, so $a$ point blowups finish, and one blowup is enough only for $a = 1$. The clean representative of $u$ at the origin is $u_c = x_1 + x_2^a$ (Definition 10.6.7 below; the constant $1$ is a $p$-th power). Its compact faces are the vertices $(1, 0)$ and $(0, a)$ and the edge between them, with classes $(1, 0)$ and $(0, \bar a)$ modulo $p$, which are independent over $\mathbb{F}_p$. So $u_c$ is $\Theta$-non-degenerate (Proposition 10.6.13), and Theorem 10.6.10 predicts a combinatorial finish. Theorem 10.6.10 gives finiteness, not the number of blowups.

Status: proved by the computation above; project note 39, Section 4.2, with fix F12 of the referee report 39a (the earlier claim that one blowup finishes is false for $a \ge 2$, and $p$ odd is not needed).

### Clean representatives and Newton polyhedra

For the rest of this section fix a closed point $y \in Z_p$ and adapted coordinates $x_1, \dots, x_n$ at $y$ with $E_y = \{1, \dots, s\}$, $s \ge 1$. Let $K = k(y)$. It is finite and separable over $k$, so the completion is $\widehat{\mathcal{O}}_{Y, y} = K[[x_1, \dots, x_n]]$ with a coefficient field $K \supseteq k$. Each $k$-derivation of $\mathcal{O}_{Y, y}$ extends to a continuous derivation of the completion, and it kills $K$, because $K$ is separable algebraic over $k$. So in the completion $\Theta_E$ is computed with $x_i \partial_i$ for $i \le s$ and $\partial_j$ for $j > s$. Write $v = (x_{s+1}, \dots, x_n)$ for the free coordinates and $x^a = x_1^{a_1} \cdots x_s^{a_s}$ for $a \in \mathbb{N}^s$. Each element $h$ of the completion has a unique expansion $h = \sum_{a \in \mathbb{N}^s} c_a(v)\, x^a$ with $c_a \in K[[v]]$.

**Definition 10.6.7 (clean representative, Newton polyhedron, initial form).** An element $u_c \in u + \widehat{\mathcal{O}}_{Y, y}^{\,p}$ is a *clean representative* of $u$ at $y$ if for each $a \in p\mathbb{N}^s$ the coefficient $c_a$ is $0$ or not a $p$-th power in $K[[v]]$. Its *support* is $\operatorname{supp}(u_c) = \{a : c_a \ne 0\}$, and its *Newton polyhedron* is $\Gamma_+ = \operatorname{conv}(\operatorname{supp}(u_c) + \mathbb{R}^s_{\ge 0})$. For $w \in \mathbb{R}^s_{>0}$ let $F_w$ be the face of $\Gamma_+$ on which $\langle w, \cdot \rangle$ is minimal, and $\operatorname{in}_w(u_c) = \sum_{a \in F_w} c_a(v)\, x^a$.

Status: a definition; project note 39, Section 5.1.

A clean representative exists: remove from $u$ all the monomials $x^a v^b$ with $a$ and $b$ both in $p\mathbb{N}$, that is, the $p$-th power part. Then $J \cdot \widehat{\mathcal{O}}_{Y, y} = \Theta_E(u_c)$, because the derivations kill $p$-th powers. If the monomial case holds, then $J \ne 0$, so $u_c \ne 0$. The monomials $x^a$ with $a \in \operatorname{supp}(u_c)$ generate a monomial ideal $I_N$ of $K[x_1, \dots, x_s]$, which is finitely generated, so $\Gamma_+$ has finitely many vertices, and its compact faces are the faces $F_w$ with $w \in \mathbb{R}^s_{>0}$. There are finitely many of them.

**Lemma 10.6.8 (independence of the clean representative).** Let $u_c$ and $u'_c$ be two clean representatives of $u$ at $y$, in the same coordinates. Then $\operatorname{supp}(u_c) = \operatorname{supp}(u'_c)$, so they have the same Newton polyhedron and the same compact faces. For each $w \in \mathbb{R}^s_{>0}$, the elements $x_i \partial_i \operatorname{in}_w$ ($i \le s$) and $\partial_j \operatorname{in}_w$ ($j > s$) are the same for $u_c$ and $u'_c$. For each $w \in \mathbb{R}^s_{\ge 0}$, let $\nu_w$ be the monomial order $\nu_w(h) = \min\{\langle w, a \rangle : c_a \ne 0\}$ in the boundary variables. Then $\nu_w(u_c) = \max\{\nu_w(u + h^p) : h \in \widehat{\mathcal{O}}_{Y, y}\}$.

Status: proved here. The first two sentences are the remark of the referee report 39a on Corollary 5.3 of note 39, made explicit.

Lean: not in Lean.

*Proof.* Write $u'_c = u_c + h^p$ and $h = \sum_b d_b(v)\, x^b$. Then $h^p = \sum_b d_b^p\, x^{pb}$, so the coefficients of $u'_c$ and $u_c$ agree at $a \notin p\mathbb{N}^s$, and $c'_{pb} = c_{pb} + d_b^p$. If $c_{pb} = 0$, then $c'_{pb}$ is a $p$-th power, so it is $0$ by cleanness. If $c_{pb} \ne 0$, it is not a $p$-th power, so $c'_{pb}$ is not a $p$-th power, and it is not $0$. So the supports agree. The initial forms differ by $\sum_{pb \in F_w} d_b^p\, x^{pb}$, which is a $p$-th power and is killed by every derivation. For the last sentence, let $m = \nu_w(u_c)$ and take $a \in \operatorname{supp}(u_c)$ with $\langle w, a \rangle = m$. The coefficient of $u_c + h^p$ at $a$ is $c_a$ if $a \notin p\mathbb{N}^s$, and $c_a + d_b^p \ne 0$ if $a = pb$, by the argument above. So $\nu_w(u + h^p) = \nu_w(u_c + h'^p) \le m$ for each $h$, with $h'$ chosen so that $u + h^p = u_c + h'^p$, and equality holds for $u_c$ itself. $\square$

So the function $w \mapsto \min_{\Gamma_+} \langle w, \cdot \rangle$, which determines $\Gamma_+$, is defined without the choice of a clean representative. It still depends on the adapted coordinates.

**Definition 10.6.9 ($\Theta$-non-degenerate).** The clean representative $u_c$ is *$\Theta$-non-degenerate at $y$* if for each $w \in \mathbb{R}^s_{>0}$ the elements
$$x_i \partial_i \operatorname{in}_w(u_c)\big|_{v = 0} \ (1 \le i \le s), \qquad \partial_j \operatorname{in}_w(u_c)\big|_{v = 0} \ (s < j \le n)$$
have no common zero in the torus $(\bar k^*)^s$. A compact face $F_w$ is *degenerate* if they have a common zero there.

Status: a definition; project note 39, Definition 5.1. By Lemma 10.6.8 it does not depend on the clean representative.

Here $\partial_j \operatorname{in}_w(u_c)|_{v = 0} = \sum_{a \in F_w} (\partial_j c_a)(0)\, x^a$, a Laurent polynomial over $K$. The condition depends only on the compact face $F_w$, so it is a finite condition. When $s = n$ there is no $v$, and the condition says that no face polynomial $\operatorname{in}_w(u_c)$ has a critical point in the torus for the log derivations. This is the non-degeneracy of Kouchnirenko, applied to the clean unit.

### Theorem B

**Theorem 10.6.10 (Theorem B: non-degenerate faces give a combinatorial finish).** Let $y \in Z_p$ be a closed point, and assume that $f = u\, x^r$ near $y$ with $u$ a unit and $p \mid r_i$ for $i \in E_y$. Assume that the clean representative $u_c$ is $\Theta$-non-degenerate at $y$.

1. There are an open neighbourhood $V$ of $y$ and a finite sequence of combinatorial blowups $\pi \colon V_k \to V$ such that $\Theta_{E_k}(\pi^* f)$ is principal monomial at each point of $\pi^{-1}(W)$, for an open neighbourhood $W \subseteq V$ of $y$.
2. The sequence depends only on the monomial ideal $I_N$. Let $y_1$ be a closed point of $V(x_1, \dots, x_s) \subseteq V$ at which the clean representative, in the coordinates $x_1, \dots, x_s$ and free coordinates at $y_1$, has the same monomial ideal $I_N$ and is $\Theta$-non-degenerate. Then the same sequence makes $\Theta$ principal monomial over an open neighbourhood of $y_1$.

Status: proved here, with [Gow05] as input; project note 39, Theorem B, with fixes F14 and F15 of the referee report 39a. The monomial case is not used. Not published.

Lean: not in Lean.

*Proof.* Shrink $Y$ to an affine open neighbourhood $V$ of $y$ on which $x_1, \dots, x_n$ are étale coordinates, the components of $E$ are $V(x_1), \dots, V(x_s)$, each intersection $V(x_{i_1}, \dots, x_{i_t})$ is irreducible, and $f = u\, x^r$. The morphism $x = (x_1, \dots, x_s) \colon V \to \mathbb{A}^s_k$ is smooth.

Step 1 (the sequence). By [Gow05] there is a finite sequence of blowups $X_k \to \dots \to X_0 = \mathbb{A}^s_k$, each along an intersection of two components of the boundary (the coordinate hyperplanes and the exceptional divisors), such that $I_N\, \mathcal{O}_{X_k}$ is invertible. The algorithm uses only the exponents of the generators, so it works over every field. Put $V_j = V \times_{\mathbb{A}^s} X_j$. Blowing up commutes with flat base change, so $V_{j+1} \to V_j$ is the blowup of the corresponding stratum of $E_j$, which is combinatorial. Each $X_j$ is a smooth toric variety. It is covered by affine charts $\mathbb{A}^s$ with coordinates $x'_1, \dots, x'_s$ and $x_i = \prod_m x_m'^{A_{im}}$, where $A$ is an invertible integer matrix with entries in $\mathbb{N}$ (its columns are the rays of a maximal cone in $\mathbb{R}^s_{\ge 0}$). On the chart of $V_k$ over it, the free coordinates $v$ do not change, and the boundary $E_k$ is $V(x'_1 \cdots x'_s)$. The ideal $I_N$ becomes $(x'^{A^T a} : a \in \operatorname{supp}(u_c))$. It is principal at the origin of the chart, so it is generated by one of these monomials: there is $a_0 \in \operatorname{supp}(u_c)$ with $\delta := A^T a_0 \le A^T a$ for each $a \in \operatorname{supp}(u_c)$, coordinate by coordinate.

Step 2 (the exact law). Each step is combinatorial, so $\Theta_{E_k}(\pi^* f) = \pi^* \Theta_E(f) = \pi^*(x^r) \cdot \pi^* J$ by Corollary 10.4.9 (last sentence) and Proposition 10.6.3(2). Since $\pi^* x^r = x'^{A^T r}$ is a monomial in $E_k$, it is enough to show that $\pi^* J$ is principal monomial at the points over $y$.

Step 3 (the computation at a closed point over $y$). Let $y'$ be a closed point of the fibre over $y$, in the chart of $A$, and let $T = \{m : x'_m(y') = 0\}$. Let $B$ be the completion of $\mathcal{O}_{V_k, y'}$. The local homomorphism $\widehat{\mathcal{O}}_{Y, y} \to B$ is continuous, and in $B$ the ideal $\pi^* J \cdot B$ is generated by the images of $x_i \partial_i u_c$ ($i \le s$) and $\partial_j u_c$ ($j > s$), because $u - u_c$ is a $p$-th power in the completion. In $B$,
$$\pi^*(x_i \partial_i u_c) = x'^\delta\, U_i, \quad U_i = \sum_a a_i\, c_a(v)\, x'^{A^T a - \delta}, \qquad \pi^*(\partial_j u_c) = x'^\delta\, V_j, \quad V_j = \sum_a (\partial_j c_a)(v)\, x'^{A^T a - \delta}.$$
These series converge in $B$. Indeed $x_i(y') = 0$ for each $i$, so for each $i$ there is $m \in T$ with $A_{im} \ge 1$, and hence $\sum_{m \in T} (A^T a)_m \ge |a|$; the terms tend to $0$ in the $(x'_m)_{m \in T}$-adic topology. So $\pi^* J \cdot B \subseteq (x'^\delta)$. Put $w = \sum_{m \in T} A_{\cdot m}$. By the remark just made, $w \in \mathbb{R}^s_{>0}$. For $a \in \operatorname{supp}(u_c)$ we have $\langle w, a \rangle = \sum_{m \in T} (A^T a)_m \ge \sum_{m \in T} \delta_m = \langle w, a_0 \rangle$, with equality if and only if $(A^T a)_m = \delta_m$ for each $m \in T$. So the set of these $a$ is $\operatorname{supp}(u_c) \cap F_w$, and it is finite. Choose a $\bar k$-point over $y'$, with $t_m = x'_m(y') \in \bar k$; so $t_m = 0$ exactly for $m \in T$, and $v(y') = 0$. In the residue field only the terms with $a \in F_w$ can be nonzero. Put $z_i = \prod_{m \notin T} t_m^{A_{im}}$, so that $z \in (\bar k^*)^s$ and $z^a = \prod_{m \notin T} t_m^{(A^T a)_m}$. Then
$$U_i(y') = \prod_{m \notin T} t_m^{-\delta_m} \cdot x_i \partial_i \operatorname{in}_w(u_c)\big|_{v = 0}(z), \qquad V_j(y') = \prod_{m \notin T} t_m^{-\delta_m} \cdot \partial_j \operatorname{in}_w(u_c)\big|_{v = 0}(z).$$
By Definition 10.6.9 one of these values is not $0$. A section of $B$ is a unit if and only if its value at the $\bar k$-point is not $0$. So $\pi^* J \cdot B = (x'^\delta)$. The $x'_m$ with $m \notin T$ are units at $y'$, so $x'^\delta$ is a unit times $\prod_{m \in T} x_m'^{\delta_m}$, and the $x'_m$ with $m \in T$ are the local equations of the components of $E_k$ through $y'$. Finally, $B$ is faithfully flat over $\mathcal{O}_{V_k, y'}$, and $x'^\delta \in \mathcal{O}_{V_k, y'}$. So $\pi^* J \cdot \mathcal{O}_{V_k, y'} = (x'^\delta)$, because an inclusion of ideals that becomes an equality after a faithfully flat extension is an equality.

Step 4 (all of the fibre, and a neighbourhood). The set of points of $V_k$ at which $\Theta_{E_k}(\pi^* f)$ is principal monomial is open: if $\Theta_{y'} = (x'^\gamma)$, the two finitely generated ideals agree on a neighbourhood, and at the points of that neighbourhood $x'^\gamma$ is a monomial in the components through the point. The fibre $\pi^{-1}(y)$ is of finite type over $K$, so each of its points specializes to a closed point of the fibre, and an open set that contains the closed points of the fibre contains the fibre. So the bad locus $B_k$ is a closed set disjoint from $\pi^{-1}(y)$. Since $\pi$ is proper, $W = V \setminus \pi(B_k)$ is an open neighbourhood of $y$, and $\Theta$ is principal monomial over $W$. This proves (1).

For (2), Steps 1 to 4 at $y_1$ use only that $I_N\, \mathcal{O}_{X_k}$ is invertible and that the clean representative at $y_1$ is $\Theta$-non-degenerate, with the coefficient field $k(y_1)$ and free coordinates at $y_1$ in place of $K$ and $v$. $\square$

The proof never uses that the unit comes from a global function with a global expansion: all the computations are in the completions, and only the centres are global. This is fix F15(d) of the referee report 39a.

**Proposition 10.6.11 (the converse at $0$-dimensional strata).** Let $s = n$ in the setting of Theorem 10.6.10, without the hypothesis of non-degeneracy. If some compact face of $\Gamma_+(u_c)$ is degenerate, then no finite sequence of combinatorial blowups over a neighbourhood of $y$ makes $\Theta$ principal monomial at all the points over $y$.

Status: proved here; project note 39, Proposition 5.2, with the missing paragraph that the referee report 39a supplies (fix F16). Not published.

Lean: not in Lean.

*Proof.* Since $s = n$, the coefficients $c_a$ are constants in the perfect field $K$, so each of them is a $p$-th power. Cleanness then says that no $a \in \operatorname{supp}(u_c)$ lies in $p\mathbb{N}^n$. Let $F_w$ be a degenerate face and $z \in (\bar k^*)^n$ a common zero of the $x_i \partial_i \operatorname{in}_w(u_c)$.

Suppose that a combinatorial sequence $\rho \colon V' \to V$ makes $\Theta$ principal monomial at the points over $y$. After shrinking $V$, $\rho$ is the base change of a toric morphism $X_{\Sigma'} \to \mathbb{A}^n$, where $\Sigma'$ is a smooth fan with support $\mathbb{R}^n_{\ge 0}$, because $V \to \mathbb{A}^n$ is étale near $y$ and each centre near the fibre is an orbit closure. Follow $\rho$ by the sequence of [Gow05] for the monomial ideal $I_N\, \mathcal{O}_{X_{\Sigma'}}$ (monomial in the toric boundary, which has simple normal crossings). Call the final fan $\Sigma$. The composite is still combinatorial, so by Corollary 10.4.7(1) $\Theta$ pulls back exactly, and the pull-back of a principal monomial ideal by a combinatorial blowup is principal monomial, since the equation of each component pulls back to a monomial in the new boundary. So $\Theta$, and hence $\pi^* J$, is principal monomial at the points over $y$ on the final space.

The ideal $I_N$ is invertible on $X_\Sigma$, so for each cone $\tau$ of $\Sigma$ some $a_0 \in \operatorname{supp}(u_c)$ minimizes $\langle w', \cdot \rangle$ on $\Gamma_+$ for every $w' \in \tau$. So $\tau$ lies in the normal cone $N(a_0)$ of the vertex $a_0$. Let $\sigma$ be the cone of $\Sigma$ with $w$ in its relative interior, let $a_0$ be such a vertex for $\sigma$, and let $N(F_w)$ be the normal cone of $F_w$. The vertex $a_0$ minimizes $\langle w, \cdot \rangle$, so $a_0 \in F_w$, and $N(F_w)$ is a face of $N(a_0)$. A linear form that is $\ge 0$ on $\sigma$ and vanishes at a relative interior point vanishes on $\sigma$. Applied to a form that cuts out the face $N(F_w)$ of $N(a_0)$, this gives $\sigma \subseteq N(F_w)$. Applied to the faces of $N(F_w)$, it gives $\operatorname{relint} \sigma \subseteq \operatorname{relint} N(F_w)$. Applied to the coordinate forms, it gives $\operatorname{relint} \sigma \subseteq \mathbb{R}^n_{>0}$, since $w_i > 0$ for each $i$. So the orbit $O_\sigma$ lies over the origin.

Let $\tau \supseteq \sigma$ be a maximal cone of $\Sigma$, $A$ the matrix of its rays, and $T$ the set of the rays of $\sigma$. Let $\delta$ be as in Step 1 of the proof of Theorem 10.6.10. Because $A \in \mathrm{GL}_n(\mathbb{Z})$, the map $t \mapsto (\prod_m t_m^{A_{im}})_i$ is an automorphism of the torus; write $z = A(t)$. For $m \in T$ the ray $A_{\cdot m}$ lies in $\sigma \subseteq N(F_w)$, so each $a \in \operatorname{supp}(u_c) \cap F_w$ has $(A^T a)_m = \delta_m$. So each $x_i \partial_i \operatorname{in}_w(u_c)$, as a function of $t$, is $\prod_{m \in T} t_m^{\delta_m}$ times a function of the $t_m$ with $m \notin T$. Its zero set in the torus is stable under the action of the subtorus $(t_m)_{m \in T}$. Hence $z^\circ = A(t^\circ)$, with $t^\circ_m = 1$ for $m \in T$ and $t^\circ_m = t_m$ for $m \notin T$, is again a common zero. Let $y'$ be the point with $x'_m = 0$ for $m \in T$ and $x'_m = t_m$ for $m \notin T$. It lies in $O_\sigma$, so it lies over $y$. Its vector $\sum_{m \in T} A_{\cdot m}$ lies in $\operatorname{relint} \sigma \subseteq \operatorname{relint} N(F_w)$, so it defines the same face $F_w$, and Step 3 of the proof of Theorem 10.6.10 gives $U_i(y') = \prod_{m \notin T} t_m^{-\delta_m} \cdot x_i \partial_i \operatorname{in}_w(u_c)(z^\circ) = 0$ for each $i$. (After a base change to $\bar k$, which is faithfully flat, we may take $y'$ rational.)

So $\pi^* J \cdot B = x'^\delta \cdot (U_1, \dots, U_n)$ with $(U_1, \dots, U_n) \subseteq \mathfrak{m}_B$. If $\pi^* J$ were principal monomial at $y'$, then $(U_1, \dots, U_n) = (\prod_{m \in T} x_m'^{\varepsilon_m})$ with $\varepsilon \ne 0$, since $B$ is factorial and the $x'_m$ with $m \in T$ are parameters. Take $m \in T$ with $\varepsilon_m > 0$; then each $U_i \in x'_m B$. We show that this fails. Put $s_l = x'_l - t_l$ for $l \notin T$, so that $B = \bar k[[x'_{T}, s]]$. Modulo $x'_m$, $U_i$ is the sum over the $a$ with $(A^T a)_m = \delta_m$. Group its terms by the exponent of $x'_{T \setminus \{m\}}$: for each exponent only finitely many $a$ occur, because $\sum_{l \in T} (A^T a)_l \ge |a|$. The group is a polynomial in the $x'_l = t_l + s_l$ ($l \notin T$) with coefficients $a_i c_a$ at distinct monomials, since $A^T$ is injective. The map $\bar k[x'_l : l \notin T] \to \bar k[[s]]$ is injective, so $U_i \notin x'_m B$ as soon as one coefficient $a_i c_a$ with $(A^T a)_m = \delta_m$ is nonzero. Take $a = a_0$, which has $(A^T a_0)_m = \delta_m$, and $i$ with $p \nmid (a_0)_i$, which exists because $a_0 \notin p\mathbb{N}^n$. This is a contradiction. $\square$

**Corollary 10.6.12 (the answer at a $0$-dimensional stratum).** Let $s = n$. Combinatorial blowups alone make $\Theta$ principal monomial over a neighbourhood of $y$ if and only if $u_c$ is $\Theta$-non-degenerate at $y$. In particular, $\Theta$-non-degeneracy at a $0$-dimensional stratum depends neither on the clean representative nor on the choice of adapted coordinates.

Status: proved here; project note 39, Corollary 5.3, with the referee report 39a.

Lean: not in Lean.

*Proof.* Theorem 10.6.10 and Proposition 10.6.11. The left side is defined without coordinates, because the combinatorial centres are defined by $E$. $\square$

### Where characteristic $p$ enters: degenerate faces

Let $s = n$ and let $h = \operatorname{in}_w(u_c) = \sum_{a \in F_w} c_a x^a$ be a face polynomial. For $a \in \mathbb{N}^n$ let $\bar a \in \mathbb{F}_p^n$ be its class, with representative $\beta \in \{0, \dots, p - 1\}^n$. Group the terms by class: $h = \sum_\beta x^\beta P_\beta^p$, where $P_\beta = \sum_{\bar a = \beta} c_a^{1/p} x^{(a - \beta)/p}$; this uses that $K$ is perfect. By cleanness each class that occurs has $\beta \ne 0$. Since $x_i \partial_i (x^\beta P^p) = \beta_i\, x^\beta P^p$,
$$x_i \partial_i h = \sum_\beta \beta_i\, x^\beta P_\beta^p \qquad (1 \le i \le n).$$

**Proposition 10.6.13 (degenerate faces).** Let $\mathcal{B}$ be the set of classes that occur on $F_w$, and let $M \colon \bar k^{\mathcal{B}} \to \bar k^n$ be the linear map $e_\beta \mapsto \beta$. Then $F_w$ is degenerate if and only if there is $z \in (\bar k^*)^n$ with $(z^\beta P_\beta(z)^p)_{\beta \in \mathcal{B}} \in \ker M$. In particular:

1. a vertex is never degenerate;
2. if the classes in $\mathcal{B}$ are linearly independent over $\mathbb{F}_p$, then $F_w$ is degenerate if and only if the $P_\beta$ have a common zero in the torus; so a face on which all the exponents are congruent modulo $p$ is degenerate as soon as it carries two monomials;
3. an edge that carries exactly two monomials $x^a$ and $x^b$ is degenerate if and only if $\bar a$ and $\bar b$ are linearly dependent over $\mathbb{F}_p$.

Status: proved here; project note 39, Proposition 5.4, checked by the referee report 39a.

Lean: not in Lean.

*Proof.* The first sentence is the displayed formula. (1) A vertex carries one term $c_a x^a$, and $x_i \partial_i (c_a x^a) = a_i c_a x^a$ is nonzero on the torus for an $i$ with $p \nmid a_i$. (2) Vectors of $\mathbb{F}_p^n$ that are independent over $\mathbb{F}_p$ stay independent over $\bar k$, so $\ker M = 0$, and degeneracy means $P_\beta(z) = 0$ for each $\beta$. If there is one class, $P_\beta$ has at least two terms, and a Laurent polynomial with at least two terms has a zero in the torus: choose $\ell \in \mathbb{Z}^n$ that is injective on its exponents, substitute $x_i = \lambda^{\ell_i}$, and take a nonzero root of the resulting Laurent polynomial in $\lambda$. (3) Two nonzero classes are dependent if and only if $\bar b = \lambda \bar a$ with $\lambda \in \mathbb{F}_p^*$. Then $x_i \partial_i h = \bar a_i\, (c_a x^a + \lambda c_b x^b)$, and the binomial has zeros in the torus since $a \ne b$. If the classes are independent, (2) applies with two monomials $P_\beta$, which have no common zero in the torus. $\square$

Compare characteristic $0$. There, two points $a \ne b$ of one compact face are never proportional: $b = \lambda a$ would give $\langle w, b \rangle = \lambda \langle w, a \rangle$, so $\lambda = 1$. So a binomial face is never degenerate, and degeneracy needs special coefficients. In characteristic $p$ the condition $\bar b = \lambda \bar a$ is a congruence, and degenerate binomial faces occur for every choice of coefficients.

**Example 10.6.14 (the kangaroo edge).** Let $p = 2$, $E = V(x y)$, and $u = 1 + x^3 y + x y^3$ near the origin. Then $u_c = x^3 y + x y^3$. Its compact faces are the vertices $(3, 1)$ and $(1, 3)$ and the edge between them, with the equal classes $(1, 1)$. By Proposition 10.6.13(2) the edge is degenerate: $x \partial_x u_c = y \partial_y u_c = x y (x + y)^2$, which vanishes at $z = (1, 1)$. By Proposition 10.6.11 no combinatorial sequence finishes. Here $J = (x y (x + y)^2)$, and $V(J)$ contains the line $x = y$, so the monomial case fails; this germ is the kangaroo germ of Section 10.1, seen as a face.

**Example 10.6.15 (a degenerate edge in the monomial case).** Let $p = 2$, $Y = \mathbb{A}^2$, $E = V(x y)$, $f = x^2 y^2 u$ and $u = 1 + x y^2 + x^3 + y^5$. Then $u_c = x y^2 + x^3 + y^5$, with support $(1, 2)$, $(3, 0)$, $(0, 5)$. The compact edges are $[(0, 5), (1, 2)]$, with classes $(0, 1)$ and $(1, 0)$, which is non-degenerate, and $[(1, 2), (3, 0)]$, with the class $(1, 0)$ twice, which is degenerate. We have
$$J = (x \partial_x u,\ y \partial_y u) = (x y^2 + x^3,\ y^5) = (x (x + y)^2,\ y^5),$$
and $V(J)$ is the origin, so the monomial case holds. Blow up the origin, which is combinatorial. In the chart $y = x y_1$ the boundary is $V(x y_1)$ and $\pi^* J = x^3 \cdot ((1 + y_1)^2, x^2 y_1^5)$. At the point $y_1 = 1$, put $y_1 = 1 + t$. There $y_1$ is a unit, $E' = V(x)$, and
$$\pi^* J = x^3 \cdot (t^2,\ x^2),$$
which is not principal. The next centre must lie over the point $V(x, t)$, which is not a stratum of $E'$, so it is not combinatorial. In the toric picture the point $y_1 = 1$ is the point $z = (1, 1)$ on the orbit of the ray $(1, 1)$, as the proof of Proposition 10.6.11 predicts.

Status: proved by the computation above; project note 39, Section 5.3, checked by the referee report 39a.

**Corollary 10.6.16 (the obstruction).** Let $s = n$. The obstruction to a combinatorial finish at $y$ is the set of degenerate compact faces of $\Gamma_+(u_c)$. If this set is not empty, then some non-combinatorial centre is needed over $y$ (Proposition 10.6.11), and for such a centre $C$ Theorem 10.4.5 gives the lossy law
$$\Theta_{E'}(\pi^* u) = \pi^* \Theta_{E, C}(u), \qquad \pi^* I_C \cdot \pi^* J \subseteq \pi^* \Theta_{E, C}(u) \subseteq \pi^* J,$$
and $\Theta_{E'}(\pi^* f) = \pi^*(x^r) \cdot \Theta_{E'}(\pi^* u)$.

Status: proved here; project note 39, Corollary 5.5, first sentence, with fix F17 of the referee report 39a. The note also says that over a degenerate face the next useful centre passes through a translated point (a zero of the face in the torus). Nothing proves which centre is useful, so that sentence is a heuristic, and we tag it [Q].

Lean: not in Lean.

*Proof.* The first two sentences are Corollary 10.6.12 and Proposition 10.6.11. For the law, apply Theorem 10.4.5 to $u$, and Lemma 10.4.2 for the bounds. Since $p \mid r_i$, each $D \in T(-\log E)$ has $D(x^r) = \sum_i r_i\, x^r\, D(x_i)/x_i = 0$. The order of $\pi^* f$ along the new exceptional divisor is $\sum_{C \subseteq E_i} r_i$, which is divisible by $p$, so $\pi^* x^r$ is a monomial in $E'$ with all exponents divisible by $p$, and $\Theta_{E'}(\pi^* f) = \pi^*(x^r)\, \Theta_{E'}(\pi^* u)$. $\square$

### The centres and the regular locus (G10-21)

With the names of the project target tree, the chain of Section 10.5 reads as follows.

1. $\mathrm{LogRes}_n$ gives the monomial case and the unit-monomial form, with centres over $\operatorname{Crit}(g)$ (Corollary 10.5.9, Proposition 10.6.2). Proved, as an implication.
2. The monomial case and G10.5 give $\Theta$ principal monomial at every point. By project note 97, Theorem 97.2, as quoted in project note 03, Section 10.2, item 9, this means that locally $g \equiv v\, x^s$ modulo $p$-th powers, where $v$ is a unit, $p \nmid s$, and $x^s$ may contain one free coordinate after a change of coordinates; this is the end form $x^r$ or $x^r x_j$ of Proposition 10.3.17 (fix F13 of the referee report 39a). This gives the end condition of $\mathrm{IB}_n$.
3. $\mathrm{IB}_n$ and the toroidal end case G10.4 give $\mathrm{PIRes}_n$. A claim of the project target tree.

Project issue G10-21 asks whether the centres of step 2 can be chosen over $\operatorname{Crit}(g)$, which by Lemma 10.6.1 is the image of $\operatorname{Sing}(X)$. The answer is no.

**Example 10.6.17 (step 2 needs centres outside the critical locus).** Let $Y = \mathbb{A}^2$, $E = V(x_1 x_2)$ and $g = u = 1 + x_1 + x_2$, for any $p$. Then $\partial_1 g = 1$, so $\operatorname{Crit}(g) = \emptyset$, and $X = V(z^p + g)$ is regular by Lemma 10.6.1. The monomial case holds trivially. But $\Theta_E(g) = (x_1, x_2)$ is not principal at the origin. Let $Y_k \to Y$ be any sequence of admissible blowups after which $\Theta$ is principal monomial everywhere. If no centre maps onto a set that contains the origin, then the composite is an isomorphism over a neighbourhood of the origin (the images of the centres are closed, since the maps are proper), and $\Theta$ is still $(x_1, x_2)$ there. So some centre lies over a closed set through the origin, and this set is not in $\operatorname{Crit}(g) = \emptyset$.

Status: proved by the argument above; project note 39, remark after Section 4.4, and the referee report 39a, fix F13.

**Example 10.6.18 (the effect on $X$).** In Example 10.6.17, blow up the origin of $Y$. This is combinatorial, so $\Theta$ becomes principal monomial in one step: in the chart $x_2 = x_1 x'_2$ we get $\pi^* \Theta_E(g) = (x_1, x_1 x'_2) = (x_1)$. Now look at $X$. On $X$ we have $x_1 = -(z^p + 1) - x_2$, so $X \cong \mathbb{A}^2$ with the coordinates $w = z + 1$ and $x_2$, and $(x_1, x_2)\, \mathcal{O}_X = (w^p, x_2)$, since $z^p + 1 = w^p$. In the chart $x_2 = x_1 x'_2$, with $v = 1 + x'_2$, the fibre product $X \times_Y Y'$ is
$$w^p + x_1 v = 0,$$
an irreducible surface with no component in the exceptional divisor. So it is the strict transform of $X$, that is, the blowup of the regular surface $X$ along the ideal $(w^p, x_2)$. It has the singularity $A_{p - 1}$ at $w = x_1 = v = 0$: all the partial derivatives $v$, $x_1$ and $0$ vanish there. So the blowup of $X$ is not an isomorphism over $\operatorname{Reg}(X) = X$, and it makes $X$ worse. The new singularity is toroidal, of the form $z^p + x^r$ that G10.4 treats.

Status: proved by the computation above.

**Remark 10.6.19 (the decision on G10-21).** The examples decide issue G10-21 as follows.

1. The route through regular modifications does not change. $\mathrm{IB}_n$ with G10.4 is meant to give $\mathrm{PIRes}(p, n)$ of Definition 2.5.1, part 4, which asks only for a regular modification of the normalization, and Theorems 2.5.4 and 2.5.6 then give $\mathrm{Mod}(p, n)$ from $\mathrm{AO}(p, n)$. A regular modification may change the regular locus, so centres outside $\operatorname{Crit}(g)$ do no harm there.
2. Resolution in the strict sense of Definition 0.1.1, and the Lean statement `PIResolutionInDim` (Remark 2.5.10), ask that the morphism be an isomorphism over the regular locus. The chain of step 2 does not give this, by Example 10.6.18. It needs one more input, and each candidate is open: either a relative form of $\mathrm{IB}_n$ (Problem 10.6.20), with a relative form of G10.4, or a passage from regular modifications to resolutions. Whether the birational form $\mathrm{G0}^{\mathrm{bir}}$ implies $\mathrm{G0}$ is not known (Remark 0.2.5(3)); the kernel K6 of Volume 9, Section 12.7, is the analogue in dimension $4$.

We do not claim that the inputs in item 2 suffice without more work.

**Problem 10.6.20 ($\mathrm{IB}^{\mathrm{rel}}_n$, the relative form).** For each $(Y, E, g)$ of dimension $n$ with $X = V(z^p + g)$ reduced, there is a finite sequence of admissible blowups, each centre lying over $\operatorname{Crit}(g)$ (the image of $\operatorname{Sing}(X)$ and its transforms), after which $\Theta$ is principal monomial at each point over $\operatorname{Crit}(g)$.

Status: open for each $n \ge 3$. The end condition is asked only over the singular locus, so Example 10.6.17 is not a counterexample. Lean: not in Lean.

### Globalization of Theorem B (G10-23)

Theorem 10.6.10 is local: it finishes over a neighbourhood of one closed point. The next two facts are what a global form can build on.

**Lemma 10.6.21 (combinatorial blowups keep the finished locus).** Let $\pi$ be a combinatorial blowup. If $\Theta_E(f)$ is principal monomial at $y$, then $\Theta_{E'}(\pi^* f)$ is principal monomial at each point of $\pi^{-1}(y)$. The set of points at which $\Theta_E(f)$ is principal monomial is open.

Status: proved here.

Lean: not in Lean.

*Proof.* By Corollary 10.4.7(1), $\Theta_{E'}(\pi^* f) = \pi^* \Theta_E(f)$. If $\Theta_E(f)_y = (x^\gamma)$, then near each point of $\pi^{-1}(y)$ the pull-back of each $x_i$ is a monomial in the components of $E' = \pi^{-1}(E \cup C)_{\mathrm{red}}$ through that point, so $\pi^* x^\gamma$ is such a monomial. Openness is Step 4 of the proof of Theorem 10.6.10. $\square$

**Problem 10.6.22 (G10-23, globalization along a stratum).** Let $(Y, E, f)$ be in the monomial case with $f = u\, x^r$ near each point, and let $S$ be a stratum of $E$ of positive dimension, with closure $\bar S$. Assume that at each closed point of $\bar S \cap Z_p$ the clean representative is $\Theta$-non-degenerate in some adapted coordinates. Then there is a finite sequence of combinatorial blowups after which $\Theta$ is principal monomial over a neighbourhood of $\bar S$.

Status: open. Project issue G10-23 (tamnd/singularity-handbook#1327). Lean: not in Lean.

What is proved. Theorem 10.6.10(1) gives, for each closed point $y$, a sequence that finishes over a neighbourhood $W_y$ of $y$, and Theorem 10.6.10(2) shows that this sequence also finishes near each closed point $y_1$ of the stratum through $y$, near $y$, at which the clean representative has the same monomial ideal $I_N$ and is $\Theta$-non-degenerate. Lemma 10.6.21 shows that a finished point stays finished under later combinatorial blowups. Lemma 10.6.8 shows that the Newton polyhedron does not depend on the clean representative. The set $\bar S \cap Z_p$ is quasi-compact, so finitely many $W_y$ cover it.

What is missing. Run the sequence for $y_1$, extended to $Y$ by blowing up the closures of its centres, which are components of strata, so they are combinatorial. Then $W_{y_1}$ is finished. The sequence for $y_2$ must now run on a space that the first sequence has already changed near $y_2$, and Theorem 10.6.10 gives a finish only over some neighbourhood of $y_2$ that depends on this change, not over $W_{y_2}$. So the covering argument does not close. A proof needs one of the following, and we know a proof of none of them [Q]. (a) $\Theta$-non-degeneracy at $y$ is kept at the points over $y$ after any combinatorial blowup, in the new adapted coordinates, with a new clean representative. (b) The Newton polyhedron at the closed points of a stratum is locally constant, or changes in a way that one toric sequence can follow. (c) A canonical combinatorial algorithm whose centres are defined by the Newton polyhedra at all points at once, as Goward's algorithm is for one monomial ideal. Any of these proofs must keep the points of the proof of Theorem 10.6.10 that the referee report 39a asks for: the points of the fibre with a larger residue field, the points that are not closed, and the passage between the completion and $Y$ by flat base change.

### Comparison with the strong and the tight monomial case (G10-24)

Two published programs have a condition of the same kind as $\Theta$-non-degeneracy, and in both the condition gives a combinatorial finish. We state what each paper says, with the exact places.

Benito and Villamayor [BenV13] (arXiv 1004.1803, version 2) work with a simple differential Rees algebra $G$ and a sequence of transformations $G \leftarrow G_1 \leftarrow \dots \leftarrow G_r$. They define a function $v\text{-}\mathrm{ord}^{(d-1)}(G_r)$ on $\operatorname{Sing}(G_r)$ (Section 7.3) and a monomial algebra $M_r W^s$, the *tight monomial algebra*, supported on the exceptional locus of the sequence (Section 7.4). By (8.1.2), $v\text{-}\mathrm{ord}^{(d-1)}(G_r)(x) \ge \operatorname{ord}(M_r W^s)(x)$ at each closed point $x$ of $\operatorname{Sing}(G_r)$. Definition 8.4: $G_r$ is in the *strong monomial case* at $x$ if equality holds. Theorem 8.5 characterizes this case: either the elimination algebra equals $M_r W^s$, or the algebra spanned by the last coefficient $a_{p^e} W^{p^e}$ has the same integral closure as the algebra of $M_r W^s$. Proposition 8.12 shows that the strong monomial case is stable under a permissible centre near a point $x$ with $\tau_{G_r, x} = 1$. Theorem 8.13 shows that in the strong monomial case each combinatorial resolution of $M_r W^s$ lifts to a sequence of transformations of $G_r$, and that over a closed point $x$ with $\tau_{G_r, x} = 1$ the lifted sequence ends with $\pi^{-1}(x) \cap \operatorname{Sing}(G_N) = \emptyset$. The introduction of [BenV13] says that the open problem is to pass from the monomial case to the strong monomial case, and that this is done for schemes of dimension $2$.

Kawanoue and Matsuki [KM16] (arXiv 1507.05195, version 3) work at a closed point $P$ of an ambient regular space $W$ of dimension $d$, in the monomial case with $\tau = 1$ (Section 4.1). There the unique element is $h = x_1^{p^e} + a_1 x_1^{p^e - 1} + \dots + a_{p^e}$ in Weierstrass form, with $a_i \in k[[x_2, \dots, x_d]]$. For the hypersurface $z^p + g$ over our $Y$ the ambient space has dimension $n + 1$, so their $d = 3$ is our $n = 2$. Definition 1 defines the slope $\min\{\operatorname{ord}_P(a_{p^e})/p^e, \mu(P)\}$ and calls $h$ well-adapted if either the slope is $\mu(P)$ (case A) or it is $\operatorname{ord}_P(a_{p^e})/p^e < \mu(P)$ and the initial form of $a_{p^e}$ is not a $p^e$-th power (case B). Definition 2 defines $H(P)$ as the slope for a well-adapted $h$. Definition 3 defines $M_{\mathrm{tight}} = \prod_{D \in E_{\mathrm{young}}} x_D^{H(\xi_D)}$ and $M_{\mathrm{usual}} = M^{1/a}$. Definition 6 defines $\mathrm{inv}_{\mathrm{MON}, \heartsuit}(P) = H(P) - \operatorname{ord}_P(M_{\mathrm{tight}})$, and Definition 7 says that $P$ is in the *tight monomial case* if this number is $0$. Proposition 2(1) splits the tight monomial case into Type I, $\operatorname{ord}_P(a_{p^e})/p^e = \operatorname{ord}_P(M_{\mathrm{tight}})$, which holds if and only if $a_{p^e} = u \cdot (M_{\mathrm{tight}})^{p^e}$ with $u$ a unit, and Type II, $\operatorname{ord}_P(M_{\mathrm{usual}}) = \operatorname{ord}_P(M_{\mathrm{tight}})$. Proposition 2(2) resolves the tight monomial case with the centre $\{x_1 = 0\} \cap \operatorname{MaxLocus}(\Gamma_{\mathrm{tight}})$, along which the invariant $\Gamma_{\mathrm{tight}}$ strictly decreases. Theorem 1 proves that their algorithm in the monomial case with $\tau = 1$ terminates for $d = 3$. Section 7, item 3, says that for $\dim W = 4$, our $n = 3$, the choice of the centre is "much more involved", and that "Details will be discussed elsewhere."

The differences that we can state.

1. The conditions of [BenV13] and [KM16] are equalities of rational numbers: an inductive order at the point equals the order of a monomial built from boundary components. In [BenV13] the monomial depends on the history of the sequence (Section 7.4). In [KM16] it is built from the components of $E_{\mathrm{young}}$ and the values $H(\xi_D)$ at their generic points. Definition 10.6.9 is a condition on the face polynomials of a clean unit at one point, for an arbitrary boundary with simple normal crossings, and it has no reference to a history.
2. Definition 10.6.9 is finer than a condition on orders: it sees the coefficients on each compact face, not only the polyhedron.
3. The three conditions give a combinatorial finish: [BenV13, Theorem 8.13], [KM16, Proposition 2(2)], and Theorem 10.6.10.
4. [BenV13] and [KM16] treat all $p^e$; Section 10.6 treats only $e = 1$.

Project note 39 also says that Type I of [KM16] is the condition "$\Theta$ principal monomial". We did not check this, and we do not use it.

**Problem 10.6.23 (G10-24).** For $e = 1$ and the hypersurface $z^p + g$, decide whether $\Theta$-non-degeneracy at a point implies, or follows from, the strong monomial case of [BenV13, Definition 8.4] or the tight monomial case of [KM16, Definition 7], for the boundaries that those papers use.

Status: open. Project issue G10-24 (tamnd/singularity-handbook#1328). Lean: not in Lean.

### The status of $\mathrm{LogRes}_4$ (G10-27)

**Proposition 10.6.24 ($\mathrm{LogRes}_n$ contains embedded resolution of divisors).** Assume $\mathrm{LogRes}_n$. Let $(Y, E)$ be as in the setting, of dimension $n$, and let $D \subseteq Y$ be a reduced divisor. Then there is a sequence of admissible blowups $\pi \colon Y_k \to Y$ with centres over $D$ such that the strict transform $D'$ of $D$ is a union of components of the divisor $E_k$ with simple normal crossings. In particular $D'$ is a union of regular components, and $D' \to D$ is proper and birational on each component.

Status: proved here; the referee report 39a, on Section 4.1 of note 39.

Lean: not in Lean.

*Proof.* $D$ is nowhere dense, so $\mathrm{LogRes}_n$ applies to $Z = D$ and gives $\pi^{-1}(D) \subseteq E_k$. The strict transform $D'$ is a divisor in $\pi^{-1}(D)$, so each of its components is a component of $E_k$, which is regular. A centre of codimension one is a component of the boundary after the blowup, and a blowup along it is an isomorphism; a centre of codimension at least $2$ does not contain a component of $D$. So each component of $D$ is birational to its strict transform. $\square$

**Problem 10.6.25 ($\mathrm{LogRes}_4$).** $\mathrm{LogRes}_4$ holds over each perfect field of characteristic $p$.

Status: open in general. We record what is known.

1. By Proposition 10.6.24 with $n = 4$, $\mathrm{LogRes}_4$ gives embedded resolution of reduced divisors in regular $4$-folds, in the form above. This is a statement of the type $\mathrm{Emb}_3^{\mathrm{bd}}$ of Volume 9, Definition 12.7.20, and each part of that definition is open in characteristic $p$.
2. For $n \le 3$ the set $Z$ has dimension at most $2$, and we cite the embedded resolution of excellent schemes of dimension at most $2$ [CJS20]. We did not check that the centres there have normal crossings with the boundary at each step, as Corollary 10.4.9 asks, nor the form with a boundary $E \ne \emptyset$.
3. For $n = 4$, $E = \emptyset$ and $\dim Z \le 2$, over an algebraically closed field and for a quasi-projective $Y$, Volume 9, Lemma 12.7.22 gives from [CJS20, Theorem 0.3 and Corollary 0.4] a composite of blowups along regular centres over $Z$ after which the preimage of $Z$ is a divisor with simple normal crossings. The normal crossings condition on the centres was not checked, and the case with a boundary was not checked.
4. Volume 9, Theorem 12.7.29, gives $\mathrm{Princ}_4^{\mathrm{bl}}$ (Definition 12.7.10, part 2) over an algebraically closed field for quasi-projective $4$-folds, under the open hypothesis $\mathrm{Emb}_3^{\mathrm{bd,iso}}$. This asks that $I\, \mathcal{O}_W$ be invertible, with regular centres over $V(I')$. It does not ask for a divisor with simple normal crossings or for centres with normal crossings, so it is weaker than $\mathrm{LogRes}_4$. The strong form $\mathrm{Princ}_4$ (Definition 12.7.10, part 3) is open, and it does not ask for these conditions either. So the remark of project note 39 that principalization is "paper for $n = 4$" is not supported by Volume 9.
5. Cossart and Piltant resolve $3$-folds [CP08, CP09]. This gives no case of $\mathrm{LogRes}_4$ that we can write down.

We expect $\mathrm{LogRes}_4$ to follow from $\mathrm{Emb}_3^{\mathrm{bd}}$ together with a form of [CJS20, Theorem 0.3] with a boundary for the parts of dimension at most $2$. We did not check this, and we make no claim. Lean: not in Lean.

### Exercises

1. In Example 10.6.6 with $a = 2$, carry out the two point blowups and compute $\Theta$ in all the charts. Check that the end result is principal monomial everywhere.
2. Show directly that a vertex of $\Gamma_+(u_c)$ is never degenerate when $s < n$ as well, using the elements $x_i \partial_i$ only.
3. In Example 10.6.15, compute $\pi^* J$ in the chart $x = x_1 y$. Find the points of this chart where it is not principal monomial. Show that one of them is the point $y_1 = 1$ of the other chart, and that at the other one the problem comes from the non-degenerate edge, so that combinatorial blowups finish there.
4. In Example 10.6.18, compute the chart $x_1 = x'_1 x_2$ and find the singular point of the strict transform of $X$.
5. Let $p = 3$, $E = V(x_1 x_2 x_3)$ and $u_c = x_1 x_2 + x_2 x_3 + x_1 x_3$ near the origin of $\mathbb{A}^3$. Find the compact faces of $\Gamma_+(u_c)$, and decide with Proposition 10.6.13 which of them are degenerate.
6. Prove the second sentence of Proposition 10.6.24 in detail: show that a centre of codimension at least $2$ cannot contain a component of $D$, and that the strict transform of a component is birational to it.

### Status

- Lemma 10.6.1, Propositions 10.6.2, 10.6.3 and 10.6.5, Lemma 10.6.8, Theorem 10.6.10 (Theorem B), Proposition 10.6.11, Corollary 10.6.12, Proposition 10.6.13, Corollary 10.6.16, Lemma 10.6.21 and Proposition 10.6.24: proved here, on paper (project note 39 with the fixes F10 to F17 of the referee report 39a). Not published, not in Lean. Theorem B uses [Gow05].
- Examples 10.6.6, 10.6.14, 10.6.15, 10.6.17 and 10.6.18: proved by the computations.
- G10-21 (centres and the regular locus): decided by Examples 10.6.17 and 10.6.18 and Remark 10.6.19. Step 2 of the chain needs centres outside the critical locus, so it gives regular modifications and not resolutions in the strict sense. $\mathrm{IB}^{\mathrm{rel}}_n$ (Problem 10.6.20): open.
- G10-23 (globalization of Theorem B, Problem 10.6.22): open.
- G10-24 (comparison with [BenV13] and [KM16], Problem 10.6.23): open.
- G10-27 ($\mathrm{LogRes}_4$, Problem 10.6.25): open in general; the known and the conditional cases are listed there.
- The sentence of note 39, Corollary 5.5, on the useful centre, the target R1$'$ (Problem 10.5.10) and the invariant $\iota$ of note 39, Section 5.4: [Q].

### Notes and references

The reduction to the monomial case and Theorem B are project note 39, Sections 4 and 5, and the referee report 39a checks them and gives the fixes F10 to F17 that we include. Goward's algorithm is [Gow05]: R. Goward, A simple algorithm for principalization of monomial ideals, Trans. Amer. Math. Soc. 357 (2005), no. 12, pages 4805 to 4812, DOI 10.1090/S0002-9947-05-03866-3. It blows up intersections of two components of the boundary, and it is combinatorial, so it works in every characteristic; later papers say so, for example Harris, arXiv 1310.1261. The strong monomial case is [BenV13] (arXiv 1004.1803, Definition 8.4, Theorems 8.5 and 8.13, Proposition 8.12). The tight monomial case is [KM16] (arXiv 1507.05195, Definitions 1 to 7, Proposition 2, Theorem 1, Section 7). The embedded resolution of schemes of dimension at most $2$ is [CJS20]. Problem I.B is from [Cos87], and the resolution of $3$-folds is [CP08, CP09]. Non-degeneracy with respect to the Newton polyhedron goes back to Kouchnirenko; here it is applied to the log derivations of a clean unit in characteristic $p$.
