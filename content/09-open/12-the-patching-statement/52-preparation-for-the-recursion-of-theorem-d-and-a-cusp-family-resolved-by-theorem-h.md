---
title: Preparation for the recursion of Theorem D, and a cusp family resolved by Theorem H
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CJS20, Kol07, Hir67]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Preparation for the recursion of Theorem D, and a cusp family resolved by Theorem H

Section 12.45 stated the preparation step of the recursion of Theorem D (Problem 12.45.13). Before a step is made at a node, the free coordinates are translated by power series in the toric coordinates, so that no face that a translation can remove is left. In this section we collect what can be proved about this step, and we study one family of nodes at which the recursion in the coordinates of the node does not give a finite list of children.

Remark 12.52.1 records that the preparation of the germ $H_0$ of Example 12.41.8 is a polynomial change of coordinates, so that it is defined on a Zariski neighbourhood of the point and not only on the formal germ. Propositions 12.52.2 and 12.52.3 treat a regular curve of singular points that is transversal to the toric divisor and does not lie in $\operatorname{Supp} G$. After a toric preparation the curve is the axis of the toric coordinate, and no step of Definition 12.45.1 has a point of its chart over the curve minus the origin. This holds for every number of free coordinates and for every dimension $k$ of the cone of the step, $k = n$ included.

The main object of the section is the node $(H, 1, (b))$ with
$$H = (a^2 - u m - m^3)^2 + u m^5,$$
where $u$ is the toric coordinate and $G = b \operatorname{div}(u)$. At $u = 0$ the polynomial $a^2 - u m - m^3$ is the cusp $a^2 = m^3$, and the term $u m$ moves it with $u$. Example 12.52.4 shows that the relevant face at $w = (4, 3, 2)$ is the square of a trinomial, that every fan of the recursion contains the ray of $w$, and that on the orbit of $w$ the singular points of the strict transform form a curve $S^\circ$ inside a divisor with the coefficient $4b - 12$ in $G$. The curve $S^\circ$ is not a coset of a subtorus. Proposition 12.52.5 shows that a recursion by closed points in the coordinates of the node has infinitely many children along $S^\circ$. This is infinite branching. The example shows no infinite chain, and at each child the germ is a normal crossing of two regular branches.

Corollary 12.52.6 shows that Theorem 12.28.10 (Theorem H) applies to the same pair on $\mathbb{A}^4$, with the hidden coordinate $q = a^2 - u m - m^3$, and that no face is exceptional. So K1 holds in the strong form for the pair, and the node is a base case, in the same way as the node of $H_0$ is a base case through Proposition 12.45.10. The example is a companion to Proposition 12.28.14. There a trinomial face of the instance of Section 12.28 has no binomial model. Here a trinomial face occurs at a node of the recursion of Theorem D, so Theorem H is needed already inside that recursion. Remark 12.52.7 shows how Stage Q of Theorem H blows up the closure of $S^\circ$ times a line. Remark 12.52.8 is the curve form of Corollary 12.45.6. Problem 12.52.9 lists what the preparation step still needs.

All proofs are by hand. Corollary 12.52.6 and Remark 12.52.7 use Theorem 12.28.10, and so they depend on [Kol07, Theorem 68] and [CJS20, Theorem 0.3] through Theorems 12.25.7 and 12.16.14. No item depends on a computer.

### Conventions

We keep the notation of Sections 12.28, 12.41 and 12.45. A node, a step, its chart and its child are as in Definition 12.45.1, and a preparation is as in Problem 12.45.13. For a step $(\tau, M, c)$ with $k$ rays, let $U_\tau = \mathbb{A}^k \times \mathbb{G}_m^{n - k}$ be the open set of the chart where $y_i \ne 0$ for $i > k$. The rows $1, \dots, k$ of $M$ have non-negative entries, so the chart $x_j = \prod_i y_i^{M_{ij}}$ is a morphism $\pi_\tau \colon U_\tau \to \mathbb{A}^n$, and the child lies at the point $(0, c)$ of $U_\tau$. For $w, e \in \mathbb{R}^n$ we write $\langle w, e \rangle = \sum_j w_j e_j$. We use the criterion of Section 12.28, Conventions: a minimum of finitely many linear functions is linear on a convex cone if and only if one of them attains the minimum at each ray. By Dickson's lemma, $\operatorname{supp} H$ has finitely many minimal elements, and $\operatorname{val}$ is the minimum over them, so the criterion applies to $\operatorname{val}$ and to $\mu = \min(g, \operatorname{val})$ with $g(v) = \sum_j \gamma_j v_j$.

By the *point recursion in the coordinates of a node* we mean the descent of Section 12.41 and Problem 12.45.13 in which each step is a step of Definition 12.45.1 in the coordinates of its node, possibly after a preparation, and a step is made at each closed point where the strict transform is not regular inside $\operatorname{Supp} G$. The recursion of Theorem D is not a procedure of the handbook beyond its first level (Section 12.41), so this is a model, in the sense of Remark 12.45.2.

### The germ $H_0$ inside a run

Let $k$ have characteristic $p \ge 3$, and let $H_0$, $y$ and $z$ be as in Example 12.41.8, part 2, with the toric coordinate $u$ and the node $(H_0, 1, (b))$.

**Remark 12.52.1 (the preparation of $H_0$ is polynomial).**

1. $y = a - f_2(u)$ and $z = m - f_3(u)$ with $f_2 = -u^p (1 + u^p)/2$ and $f_3 = u^2 (1 + u)^2 / 4$. These are polynomials in $u$ with no constant term, so the change of coordinates is a preparation in the sense of Problem 12.45.13.
2. The change $(u, a, m) \mapsto (u, y, z)$ is an automorphism of the polynomial ring $k[u, a, m]$, with the inverse $a = y + f_2(u)$, $m = z + f_3(u)$. Let $V$ be an open set of a variety on which $u, a, m$ are regular functions whose differentials form a basis of the cotangent space at each point. Then $y$ and $z$ are regular on $V$, and the differentials of $u, y, z$ form a basis at each point, because the Jacobian matrix of the change is triangular with 1 on the diagonal. So the preparation is defined on the same open set $V$, and not only on the formal germ.
3. In the coordinates $u, y, z$ the node is $(y^2 + z^p, 1, (b))$, and no face of $y^2 + z^p$ has a singular zero on the torus (proof of Proposition 12.45.10). So the prepared recursion makes no step at this node.

Status: proved here, for parts 1 to 3. The conclusion inside a run of Theorem 12.37.9 is not proved; see the caveats below.

The identity $H_0 = y^2 + z^p$, the non-degeneracy and the conclusion on $\mathbb{A}^4$ are in Example 12.41.8 and Proposition 12.45.10, and the text after Problem 12.45.13 already says that $y, z$ answer part 1 of that problem at $H_0$. The new point is part 2: the preparation is polynomial. Three caveats remain. (i) The preparation of a general node uses power series $f_j$, as in Proposition 12.52.3 below, and then it is defined only on the formal germ. Part 2 is special to $H_0$. (ii) Example 12.41.8 presents $H_0$ as a model of the germ at the point $q$ of Proposition 12.37.3, part 4. We do not check the hypotheses (D0), (D1) and (D3) of Theorem 12.37.9 at $q$. (iii) We do not prove that a run near $q$ in the coordinates $u, y, z$ patches with the rest of the run by Proposition 12.27.12.

### Transversal curves of singular points

**Proposition 12.52.2 (no chart point over the axis of the toric coordinate).** Let $k$ be a field, let $n \ge 2$, and let $(H, 1, \varphi)$ be a node in the coordinates $u = x_1, x_2, \dots, x_n$ with $H(u, 0, \dots, 0) = 0$. Let $(\tau, M, c)$ be a step at the node, with $1 \le k \le n$. Then for every field $K \supseteq k$, no $K$-point of $U_\tau$ maps by $\pi_\tau$ to a point with $x_1 \ne 0$ and $x_2 = \dots = x_n = 0$. In particular:

1. the strict transform of the $u$-axis $C = \{x_2 = \dots = x_n = 0\}$, that is, the closure of $\pi_\tau^{-1}(C \setminus \{0\})$, does not meet $U_\tau$, and the child of the step does not lie on it;
2. with $K = k((s))$, the formal curve $s \mapsto (s, 0, \dots, 0)$ has no lift to a $k((s))$-point of $U_\tau$.

Lean: none.

Status: proved here.

*Proof.* Let $y \in U_\tau(K)$, and suppose that $x = \pi_\tau(y)$ has $x_1 \ne 0$ and $x_j = 0$ for $j \ge 2$. Put $I = \{i \le k : y_i = 0\}$. The coordinates $y_i$ with $i > k$ are units, and $M_{ij} \ge 0$ for $i \le k$. So $x_j = 0$ if and only if $M_{ij} > 0$ for some $i \in I$. Since $x_1 \ne 0$, every $i \in I$ has $M_{i1} = 0$. Since $x_j = 0$ for $j \ge 2$, each $j \ge 2$ has some $i \in I$ with $M_{ij} > 0$. So $I \ne \emptyset$, and $\sigma = \sum_{i \in I} \rho_i$ has the first entry 0 and every other entry positive.

For $i \in I$ the first entry of $\rho_i$ is 0, so $\varphi(\rho_i) = \varphi_1 \cdot 0 - \operatorname{val}(\rho_i) = -\operatorname{val}(\rho_i) \le 0$, because $\rho_i$ and the exponents of $H$ have non-negative entries. By (R2), $\varphi(\rho_i) \ge 0$, so $\operatorname{val}(\rho_i) = 0$ for each $i \in I$. By (R1) and the criterion of the Conventions, some exponent $e \in \operatorname{supp} H$ attains $\operatorname{val}$ at every ray of $\tau$. Then $\langle \sigma, e \rangle = \sum_{i \in I} \operatorname{val}(\rho_i) = 0$. Since $e$ has non-negative entries and $\sigma_j > 0$ for $j \ge 2$, we get $e_j = 0$ for $j \ge 2$. So $u^{e_1}$ is a monomial of $H$, and it is a term of $H(u, 0, \dots, 0)$, which is 0. This is a contradiction.

Part 1 follows, because the closure of a set that does not meet the open set $U_\tau$ does not meet it. Part 2 is the case $K = k((s))$. $\square$

The proof uses only (R1) and (R2). It covers $k = n$, where the child is the torus fixed point of the chart and lies on every coordinate line of the chart through it. We make no claim that $\pi_\tau$ is an isomorphism near the generic point of $C$. For $n = 3$ each ray of $\tau$ with the first entry 0 is $e_2$ or $e_3$ (Exercise 3). For $n \ge 4$ this fails: if $H$ contains a monomial $u^i x_4^j$, the ray $(0, 1, 1, 0)$ has $\operatorname{val} = 0$ and $\varphi = 0$, and (R2) allows it in a cone together with a ray with $\varphi > 0$. The proof above does not use the form of the rays.

**Proposition 12.52.3 (transversal regular curves).** Let $k$ be a field, let $(H, 1, \varphi)$ be a node in the coordinates $u = x_1, x_2, \dots, x_n$, and let $C$ be a formal curve $x(s)$ at the node (Definition 12.45.3) with $H(x(s)) = 0$.

1. If $\operatorname{ord}_s x_1(s) = 1$, there are $f_2, \dots, f_n \in u \, k[[u]]$ such that, after a change of the parameter, $C$ is $u \mapsto (u, f_2(u), \dots, f_n(u))$.
2. In this case let $x'_j = x_j - f_j(u)$ for $j \ge 2$, and put $H'(u, x') = H(u, x' + f(u))$. Then $(H', 1, \varphi)$ is a node, it is obtained from $(H, 1, \varphi)$ by a preparation, $H'(u, 0, \dots, 0) = 0$, and $C$ is the $u$-axis in the new coordinates. So Proposition 12.52.2 applies to $(H', 1, \varphi)$ and $C$.
3. Let $C$ be regular, that is, $\min_j \operatorname{ord}_s x_j(s) = 1$, and let $\operatorname{ord}_s x_1(s) \ge 2$. Then no preparation makes $C$ the $u$-axis.

Lean: none.

Status: proved here.

*Proof.* Part 1. $x_1(s) = s \cdot \epsilon(s)$ with a unit $\epsilon$, so there is $\sigma \in u \, k[[u]]$ with $x_1(\sigma(u)) = u$, by the formal inverse function theorem. Put $f_j(u) = x_j(\sigma(u))$. Since $x_j(0) = 0$ and $\sigma(0) = 0$, $f_j \in u \, k[[u]]$.

Part 2. The map $x \mapsto (x_1, x' )$ is an automorphism of $k[[x_1, \dots, x_n]]$ that fixes the origin and the toric coordinate, so $\operatorname{ord}_0 H' = \operatorname{ord}_0 H \ge 2$ and $\varphi$ does not change. It is a preparation because each $f_j$ is a power series in $u$ with $f_j(0) = 0$. Finally $H'(u, 0, \dots, 0) = H(u, f(u)) = H(x(\sigma(u))) = 0$, and along $C$ we have $x'_j = 0$ for $j \ge 2$.

Part 3. A preparation does not change $x_1$, so along $C$ the toric coordinate still has the order $e \ge 2$. Let $j$ be an index with $\operatorname{ord}_s x_j(s) = 1$, so $j \ge 2$. For a preparation with $f_j \in k[[u]]$ and $f_j(0) = 0$, the series $f_j(x_1(s))$ has the order at least $e \ge 2$, so $x'_j(s) = x_j(s) - f_j(x_1(s))$ has the order 1 and is not 0. So $C$ is not contained in the $u$-axis. $\square$

If $C$ is a curve of singular points of $V(H)$ that is transversal to $\{u = 0\}$, part 2 makes it harmless for the recursion: it lies outside $\operatorname{Supp} G$ away from the origin, and no step at the prepared node has a chart point over it. If $u$ has the order $e \ge 2$ on $C$, only Theorem 12.45.5 applies, and it needs (H') at every node. The series $f_j$ of part 1 are formal in general, so caveat (i) of Remark 12.52.1 applies to them. Section 12.60 shows that, after the release of a toric coordinate of weight 0 (Definition 12.60.13), part 2 applies at the chain nodes with $r = 2$ of the runs of Remark 12.45.12, and Lemma 12.60.17 handles the formal series by truncation.

### A cusp family

In this part let $k$ be algebraically closed of characteristic $p \ge 3$, and let $b \ge 1$ be an integer. On $\mathbb{A}^3$ with the coordinates $u, a, m$ put
$$g = a^2 - u m - m^3, \qquad H = g^2 + u m^5, \qquad w = (4, 3, 2).$$
The coordinate $u$ is toric with $G = b \operatorname{div}(u)$, so the node is $(H, 1, (b))$, and $\mu = \min(b v_u, \operatorname{val})$.

**Example 12.52.4 (a cusp family).** In this setting the following hold.

1. (The face.) $g$ is $w$-homogeneous of the weight 6, and $u m^5$ has the weight 14. So $\operatorname{in}_w H = g^2$, $\operatorname{val}(w) = 12$ and $\varphi(w) = 4b - 12$. The six exponents of $g^2$ span the plane $\langle w, \cdot \rangle = 12$, so the face is 2-dimensional and its normal cone is the ray of $w$. The face is degenerate: every zero of $g$ on the torus is a singular zero of $g^2$. It is relevant, that is, $\varphi(w) > 0$, when $b \ge 4$.
2. (The singular locus.) $\operatorname{Sing} V(H)$ is the $u$-axis $\{a = m = 0\}$. In particular $\operatorname{Sing} V(H) \cap \{u = 0\} = \{0\}$. The $u$-axis is regular, transversal to $\{u = 0\}$ and not in $\operatorname{Supp} G$ away from the origin, and $H(u, 0, 0) = 0$. So Proposition 12.52.2 applies to it.
3. (Toric preparations.) For $f, h \in u \, k[[u]]$ put $H'(u, a', m') = H(u, a' + f(u), m' + h(u))$. Then $\operatorname{in}_w H' = g(u, a', m')^2$, and $\operatorname{val}(w) = 12$ for $H'$ too.
4. (The ray of $w$ is forced.) Let $b \ge 4$, and let $\tau \subseteq \mathbb{R}^3_{\ge 0}$ be a convex cone with $w$ in its relative interior. If $\operatorname{val}$ or $\mu$ is linear on $\tau$, then $\tau = \mathbb{R}_{\ge 0} w$. The same holds on $\mathbb{A}^4$, with a fourth coordinate $x_4$ that does not occur in $H$, for the point $(w, 0)$.
5. (The step at $w$ and the curve $S^\circ$.) Let $b \ge 4$. The matrix $M$ with the rows $(4, 3, 2)$, $(1, 1, 0)$ and $(0, 0, 1)$ has the determinant 1. With $t = y_1$ its chart is $u = t^4 y_2$, $a = t^3 y_2$, $m = t^2 y_3$, and
$$H = t^{12} \big( \tilde g^2 + t^2 y_2 y_3^5 \big), \qquad \tilde g = y_2^2 - y_2 y_3 - y_3^3.$$
The characters $Y = u / m^2 = y_2 / y_3^2$ and $X = a^2 / m^3 = y_2^2 / y_3^3$ are coordinates of the orbit $O_w = \{t = 0, \ y_2 y_3 \ne 0\} \cong \mathbb{G}_m^2$, and $\tilde g = y_3^3 (X - Y - 1)$. The singular locus of the strict transform $V(\tilde g^2 + t^2 y_2 y_3^5)$ on $O_w$ is the curve
$$S^\circ = \{X = Y + 1\} \subseteq O_w.$$
It is regular and irreducible, and it lies in the exceptional divisor $E_w = \{t = 0\}$, whose coefficient in $G$ is $4b - 12 > 0$.
6. (Not a coset.) $S^\circ$ is not a coset of a subtorus of $O_w$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The monomials $a^2$, $u m$ and $m^3$ have the $w$-weights 6, 6 and 6, and $u m^5$ has the weight $4 + 10 = 14$. In characteristic $p \ge 3$,
$$g^2 = a^4 + u^2 m^2 + m^6 - 2 a^2 u m - 2 a^2 m^3 + 2 u m^4,$$
with six nonzero coefficients, and $u m^5$ is not among these monomials. So $\operatorname{in}_w H = g^2$, $\operatorname{val}(w) = 12$, and $\varphi(w) = 4b - 12$ by Definition 12.45.1. In the order $u, a, m$ the exponents are $(0, 4, 0)$, $(2, 0, 2)$, $(0, 0, 6)$, $(1, 2, 1)$, $(0, 2, 3)$ and $(1, 0, 4)$. Their differences from $(0, 0, 6)$ are $(0, 4, -6)$, $(2, 0, -4)$, $(1, 2, -5)$, $(0, 2, -3)$ and $(1, 0, -2)$, and they span the plane spanned by $(0, 2, -3)$ and $(1, 0, -2)$, which is $w^\perp$. So the face is 2-dimensional, and the only directions on which all its exponents have the same weight are the multiples of $w$. For $a, m \in k^*$ with $a^2 \ne m^3$, the point $u = (a^2 - m^3)/m$ is a zero of $g$ on the torus, and $d(g^2) = 2 g \, dg$ vanishes there.

Part 2. The partial derivatives are
$$\partial_a H = 4 a g, \qquad \partial_u H = -2 m g + m^5, \qquad \partial_m H = -2 g (u + 3 m^2) + 5 u m^4.$$
On the $u$-axis $g = 0$ and $m = 0$, so $H$ and all three derivatives vanish. Conversely let $(u, a, m)$ be a singular point of $V(H)$. If $g = 0$, then $H = u m^5 = 0$ and $\partial_u H = m^5 = 0$, so $m = 0$, and $g = a^2 = 0$ gives $a = 0$. If $g \ne 0$, then $\partial_a H = 0$ gives $a = 0$ and $g = -m (u + m^2)$, so $m \ne 0$. Then $\partial_u H = m^2 (2 u + 2 m^2 + m^3) = 0$ gives $u + m^2 = -m^3/2$, and $H = m^2 (u + m^2)^2 + u m^5 = 0$ gives $(u + m^2)^2 + u m^3 = 0$, so $m^6/4 + u m^3 = 0$ and $u = -m^3/4$. Then $-m^3/4 + m^2 = -m^3/2$, so $m = -4$ and $u = 16$. At this point $u + m^2 = 32$ and $u + 3 m^2 = 64$, so $g = 128$ and
$$\partial_m H = 2 m (u + m^2)(u + 3 m^2) + 5 u m^4 = -16384 + 20480 = 4096 = 2^{12},$$
which is not 0 since $p \ne 2$. So this point is not singular, and $\operatorname{Sing} V(H)$ is the $u$-axis. The axis meets $\{u = 0\}$ only at the origin, with the intersection multiplicity 1, and $u \ne 0$ on the rest of it. Finally $H(u, 0, 0) = g(u, 0, 0)^2 = 0$.

Part 3. Expand each monomial $u^\alpha (a' + f)^\beta (m' + h)^\gamma$ of $H'$. The term $u^\alpha a'^\beta m'^\gamma$ has the weight $\langle w, (\alpha, \beta, \gamma) \rangle$. In every other term a factor $a'$, of the weight 3, or $m'$, of the weight 2, is replaced by a power $u^i$ with $i \ge 1$, of the weight $4i \ge 4$. So every other term has a larger weight than the monomial it comes from. The monomials of $H$ have the weights at least 12, and those of the weight 12 are the monomials of $g^2$. So the terms of $H'$ of the weight 12 are the terms of $g(u, a', m')^2$, and all other terms have larger weights.

Part 4. Suppose that $\operatorname{val}$ is linear on $\tau$. By the criterion of the Conventions there is $e \in \operatorname{supp} H$ with $\operatorname{val} = \langle \cdot, e \rangle$ on $\tau$. Suppose instead that $\mu$ is linear on $\tau$. Then one of the linear functions in the minimum equals $\mu$ on $\tau$. At $w$ we have $b w_u = 4b > 12 = \operatorname{val}(w)$, so this function attains $\operatorname{val}(w)$ at $w$ and is $\langle \cdot, e \rangle$ for some $e \in \operatorname{supp} H$. In both cases $\langle \cdot, e \rangle \le \operatorname{val}$ on $\tau$, with equality at $w$, so $e$ is an exponent of $g^2$. Let $e'$ be another exponent of $g^2$. Then $\langle v, e' - e \rangle \ge \operatorname{val}(v) - \langle v, e \rangle \ge 0$ for $v \in \tau$, and it is 0 at $v = w$, by part 1. A linear function that is at least 0 on a convex cone and 0 at a point of its relative interior is 0 on the cone. So $\tau \subseteq (e' - e)^\perp$ for each $e'$. By part 1 the vectors $e' - e$ span $w^\perp$, so $\tau \subseteq \mathbb{R} w$, and $\tau = \mathbb{R}_{\ge 0} w$. On $\mathbb{A}^4$, write the point $(w, 0)$ of the relative interior of $\tau$ as a combination of generators of $\tau$ with positive coefficients. The generators have non-negative entries, so their fourth entries are 0, and $\tau \subseteq \mathbb{R}^3_{\ge 0} \times 0$. The functions $\operatorname{val}$ and $\mu$ do not depend on $v_4$, and the argument above applies.

Part 5. Expanding the determinant along the last row gives $4 \cdot 1 - 3 \cdot 1 = 1$. The columns of $M$ give the chart. Then $a^2 = t^6 y_2^2$, $u m = t^6 y_2 y_3$, $m^3 = t^6 y_3^3$ and $u m^5 = t^{14} y_2 y_3^5$, which gives the identity. The exponents $(1, 0, -2)$ of $Y$ and $(0, 2, -3)$ of $X$ lie in $w^\perp$, and their cross product is $(4, 3, 2) = w$, which is primitive. So they form a basis of $w^\perp \cap \mathbb{Z}^3$, and $X, Y$ are coordinates of $O_w$. In the chart, $u / m^2 = y_2 / y_3^2$ and $a^2 / m^3 = y_2^2 / y_3^3$, and $\tilde g / y_3^3 = X - Y - 1$. Put $\tilde h = \tilde g^2 + t^2 y_2 y_3^5$. On $\{t = 0\}$ we have $\tilde h = \tilde g^2$, so $V(\tilde h) \cap O_w = V(\tilde g) \cap O_w = S^\circ$. At a point of $S^\circ$, $\tilde g = 0$ and $t = 0$, so every partial derivative of $\tilde h$ vanishes there. So $S^\circ$ is the singular locus of $V(\tilde h)$ on $O_w$. In the coordinates $X, Y$ of $O_w$, $S^\circ$ is the graph $\{(Y + 1, Y) : Y \ne 0, -1\}$, a line minus two points, so it is regular and irreducible. By the paragraph after Definition 12.45.1, that is, by Lemma 12.41.7, part 1, the coefficient of $E_w$ in $G$ is $\varphi(w) = 4b - 12$, and it is positive for $b \ge 4$.

Part 6. A coset of a subtorus of dimension 1 in $\mathbb{G}_m^2$ is the zero set of $\chi^\nu - \lambda$ with a primitive $\nu$ and $\lambda \in k^*$, and this binomial generates its ideal. The ideal of $S^\circ$ in $k[X^{\pm 1}, Y^{\pm 1}]$ is generated by the irreducible polynomial $X - Y - 1$. Two generators of the same principal ideal differ by a unit, and the units of the Laurent ring are the monomials $c X^i Y^j$ with $c \in k^*$. A monomial times $X - Y - 1$ has three terms, and $\chi^\nu - \lambda$ has two. So $S^\circ$ is not a coset. $\square$

**Proposition 12.52.5 (infinite branching along $S^\circ$).** Let $b \ge 4$.

1. Let $\Sigma$ be a fan with the support $\mathbb{R}^3_{\ge 0}$ on whose cones $\operatorname{val}$ or $\mu$ is linear, and let $\Sigma'$ be obtained from $\Sigma$ by star subdivisions at cones of dimension at least 2. Then the ray of $w$ is a cone of $\Sigma'$, the toric morphism $X_{\Sigma'} \to X_\Sigma$ is an isomorphism over a neighbourhood of $O_w$, and in $X_{\Sigma'}$ the strict transform of $V(H)$ is singular at each point of $S^\circ$, which lies in $E_w$, of the coefficient $4b - 12$ in $G$.
2. For each closed point $c = (c_2, c_3)$ of $S^\circ$, in the coordinates $y_2, y_3$ of Example 12.52.4, part 5, the triple $(\mathbb{R}_{\ge 0} w, M, c)$ is a step of Definition 12.45.1 with a child. The closed points of $S^\circ$ are infinitely many. So the node has infinitely many children at the one ray $w$, and the point recursion in the coordinates of the node branches infinitely there.
3. At each child of part 2 the germ $H^\tau$ has the order 2. There is a regular system of parameters $t, \tilde y, v$ of $k[[t, y'_2, y'_3]]$, with the same $t$, in which $H^\tau = \tilde y^2 + \varepsilon t^2$ with a unit $\varepsilon$. The formal germ $V(H^\tau)$ is the union of two regular hypersurfaces that meet transversally along $\{t = \tilde y = 0\}$, the germ of the closure of $S^\circ$.

Lean: none.

Status: proved here.

*Proof.* Part 1. By Example 12.52.4, part 4, the cone of $\Sigma$ whose relative interior contains $w$ is the ray of $w$. A star subdivision at a cone $\sigma$ removes only the cones that contain $\sigma$, and it is an isomorphism outside $V(\sigma)$, the union of the orbits $O_\kappa$ with $\kappa \supseteq \sigma$. A ray does not contain a cone of dimension at least 2, so the ray of $w$ stays a cone, and $O_w$ does not meet the centers. The chart of the ray in $X_\Sigma$ is the chart of Example 12.52.4, part 5, restricted to $y_2 y_3 \ne 0$, so part 5 of that example gives the rest.

Part 2. The ray sum is $w$, with positive entries, so (R0) holds. A cone with one ray satisfies (R1). $\varphi(w) = 4b - 12 > 0$, which is (R2). The point $c$ lies in $(k^*)^2$ because $S^\circ \subseteq O_w$. Put $\tilde h = \tilde g^2 + t^2 y_2 y_3^5$ as in the proof of the example, so that $H^\tau(t, y') = \tilde h(t, c + y')$. Since $\tilde g(c) = 0$, every term of $H^\tau$ has the order at least 2, and part 3 shows that the order is 2. So the step has a child. The curve $S^\circ$ is a line minus two points over the infinite field $k$, so it has infinitely many closed points, and different points $c$ give different children.

Part 3. In the proof of Example 12.52.4, part 5, $\tilde g = y_3^3 (X - Y - 1)$, and $X - Y - 1$ has a nonzero differential at every point of $O_w$, because $X, Y$ are coordinates. So $d \tilde g (c) \ne 0$ in the directions $y'_2, y'_3$, and $\tilde y = \tilde g(c + y')$ is part of a regular system of parameters $\tilde y, v$ of $k[[y'_2, y'_3]]$. Then $H^\tau = \tilde y^2 + \varepsilon t^2$ with $\varepsilon = (c_2 + y'_2)(c_3 + y'_3)^5$, a unit. Since $k$ is algebraically closed and $p \ne 2$, Hensel's lemma gives a unit $\delta$ with $\delta^2 = \varepsilon$, and with $i^2 = -1$,
$$H^\tau = (\tilde y + i \delta t)(\tilde y - i \delta t).$$
The linear parts $d \tilde y \pm i \delta(0) \, dt$ of the two factors are linearly independent. So each factor defines a regular hypersurface, and the two meet transversally along $\{t = \tilde y = 0\}$. $\square$

So the example gives infinite branching and no infinite chain. The change of the free coordinates that makes $\tilde y$ a coordinate is not a preparation in the sense of Problem 12.45.13, because $\tilde y$ depends on the free coordinates, and so the child, in its own coordinates, may still have degenerate faces. We do not follow these children further. The patching of Proposition 12.27.12 joins finitely many runs on closed sets, so a step at each point of $S^\circ$ does not give a run that it can patch. Problem 12.45.13, part 2, asks for an invariant that drops along every chain of the prepared recursion, and the example does not answer it. It answers in the negative only a stronger form of part 2 that also asks for finitely many children at each node, and only for the point recursion in the coordinates of the node. A toric preparation does not remove the branching, at least by polynomials: by Example 12.52.4, part 3, it replaces $g$ by $g(u, a', m') + \psi$, where every term of $\psi$ has the $w$-weight at least 7. In the chart of part 5 this gives $\tilde h' = (\tilde g + t \tilde \psi)^2 + t^2 B$ with regular $\tilde\psi$ and $B$, which lies in the square of the ideal $(t, \tilde g)$, so the strict transform is still singular along $S^\circ$.

The face $g^2$ is the square of a polynomial that is not a binomial times a monomial, and its singular zeros on the orbit form the curve $S^\circ$, which is not a coset. The binomial structures of Sections 12.27 and 12.37 isolate singular zeros by one translated character, so they do not apply to it.

### Theorem H for the cusp family

**Corollary 12.52.6 (Theorem H makes the cusp family a base case).** Let $k$ be algebraically closed of characteristic $p \ge 3$, and let $b \ge 1$. On $\mathbb{A}^4_k$ with the coordinates $u, a, m, x_4$ put $F = H = (a^2 - u m - m^3)^2 + u m^5$ and $\gamma = (b, 0, 0, 0)$, and in Definition 12.28.1 take
$$q = a^2 - u m - m^3, \qquad P = s^2 + u m^5, \qquad L = s - q.$$
Then (T0) and (H0) to (H4) hold, no face of the orthant is exceptional, and $S_{\rm exc} = \emptyset$. So by Theorem 12.28.10, K1 holds for $(\mathbb{A}^4_k, (H, u^b))$ in the strong form $\mathrm{Princ}_4$, by a finite sequence of blowups of Lemma 12.16.68 with centers that are regular, irreducible and closed.

Lean: none.

Status: proved here, given Theorem 12.28.10, that is, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* (T0). $F$ contains the monomials $a^4$ and $m^6$, so it is divisible by none of $u$, $a$, $m$ and $x_4$, and $\gamma \ne 0$.

(H0). Each face $\operatorname{in}_v q$, for $v$ in the closed orthant, is the sum of a nonempty subset of the terms $a^2$, $-u m$ and $-m^3$. If it contains $a^2$, its derivative in $a$ is $2a$, which does not vanish on the torus. The other faces are $-u m$ and $-m^3$, which have no zero on the torus, and $-m (u + m^2)$, whose derivative in $u$ is $-m$. So no face of $q$ has a singular zero on the torus, and $q$ is non-degenerate.

(H1). $P(x, q) = q^2 + u m^5 = F$.

(H2). We have $\operatorname{val}_P(v, t) = \min(2t, v_u + 5 v_m)$. For $v \in \mathbb{R}^4_{\ge 0}$ the terms of $q^2$ of the weight $2 \operatorname{val}_q(v)$ form $(\operatorname{in}_v q)^2 \ne 0$, and all other terms have larger weights, so $\operatorname{val}_{q^2}(v) = 2 \operatorname{val}_q(v)$. The monomial $u m^5$ is not a monomial of $q^2$ (proof of Example 12.52.4, part 1), so no term cancels in $F = q^2 + u m^5$, and $\operatorname{val}_F(v) = \min(2 \operatorname{val}_q(v), v_u + 5 v_m) = \operatorname{val}_P(v, \operatorname{val}_q(v))$.

(H3). Let $\operatorname{val}_F$ be linear on $\tau$, and let $\operatorname{in}_\tau F$ not be a monomial. Since $\operatorname{val}_F$ is linear on $\tau$, the monomials of $\operatorname{in}_\tau F$ attain $\operatorname{val}_F$ at every ray of $\tau$, as in the proof of the criterion of the Conventions. There are at least two of them, so one of them, with the exponent $e$, is a monomial of $q^2$. Write $e = e_1 + e_2$ with exponents $e_1, e_2$ of $q$. At each ray $\rho$ of $\tau$, by (H2),
$$\langle \rho, e_1 \rangle + \langle \rho, e_2 \rangle = \operatorname{val}_F(\rho) \le 2 \operatorname{val}_q(\rho) \le \langle \rho, e_1 \rangle + \langle \rho, e_2 \rangle.$$
So the inequalities are equalities, and $\langle \rho, e_1 \rangle = \operatorname{val}_q(\rho)$ at each ray. By the criterion, $\operatorname{val}_q$ is linear on $\tau$.

(H4). We show that no $(v, t)$ with $t \ge \operatorname{val}_q(v)$ has a common zero $\zeta \in \hat T(k)$ of $\operatorname{in}_{(v, t)} P$ and $\operatorname{in}_{(v, t)} L$ at which their differentials are dependent. Then (H4) holds, and no face is exceptional. Write $q_v = \operatorname{in}_v q$, and use the notation of Definition 12.28.1.

Case $t > \operatorname{val}_q(v)$. Then $\operatorname{in} L = -q_v$ does not contain $s$. If $\operatorname{in} P$ contains $s^2$, its derivative in $s$ is $2s \ne 0$ on $\hat T$, so in a relation $\alpha \, d(\operatorname{in} P) + \beta \, d(\operatorname{in} L) = 0$ we get $\alpha = 0$ and $\beta \, dq_v(\zeta) = 0$ with $\beta \ne 0$. Then $\zeta$ gives a singular zero of $q_v$ on the torus, which (H0) excludes. Otherwise $\operatorname{in} P = u m^5$, which has no zero on the torus.

Case $t = \operatorname{val}_q(v)$. Then $\operatorname{in} L = s - q_v$. If $\operatorname{in} P$ is $s^2$ or $u m^5$, it has no zero on $\hat T$. Let $\operatorname{in} P = s^2 + u m^5$. The differential of $\operatorname{in} L$ has the $s$-entry 1, so dependence means $d(\operatorname{in} P) = \lambda \, d(\operatorname{in} L)$. The $s$-entry gives $\lambda = 2s$, and with $s = q_v$ the other entries give $d(u m^5) = -2 q_v \, dq_v$. So a dependent common zero is the same as a zero on the torus of $\Phi = q_v^2 + u m^5$ at which $d\Phi = 0$. There is none:

- If $q_v$ contains $a^2$, then $\partial_a \Phi = 4 a q_v$, so $q_v = 0$, and then $\Phi = u m^5 \ne 0$.
- If $q_v = -u m$, then $\partial_u \Phi = m^2 (2 u + m^3)$, so $m^3 = -2u$, and $\partial_m \Phi = u m (2 u + 5 m^3) = -8 u^2 m \ne 0$.
- If $q_v = -m^3$, then $\partial_u \Phi = m^5 \ne 0$.
- If $q_v = -(u m + m^3)$, then $\Phi$ is $H$ restricted to $a = 0$, and the computation of Example 12.52.4, part 2, gives $m = -4$, $u = 16$ and $\partial_m \Phi = 2^{12} \ne 0$.

So $S_{\rm exc} = \emptyset$, and Theorem 12.28.10 gives the conclusion. $\square$

The last case occurs at weights with $v_u = v_m = 0$, where all of $q$ is the face and $u m^5$ has the weight 0. The pair $(H, u^b)$ is a base case on $\mathbb{A}^4$ in the same way as the pair $(H_0, u^b)$ is through Proposition 12.45.10. In both cases a change of coordinates outside the toric structure of the node turns the pair into an input of a theorem of the handbook. For $H_0$ it is a translation, and Theorem 12.27.13 applies. Here it is the graph of $q$ in a toric variety of dimension 5, and Theorem 12.28.10 applies. Two hedges remain. First, the corollary is on $\mathbb{A}^4 = \mathbb{A}^3 \times \mathbb{A}^1$. A version on $\mathbb{A}^3$ needs the proof of Theorem 12.28.10 in dimension 3, and we have not checked it. Second, inside a run of Theorem 12.37.9 the caveats (ii) and (iii) of Remark 12.52.1 apply unchanged. Caveat (i) is satisfied, because $q$ is a polynomial in the coordinates of the node.

Proposition 12.28.14 shows that the zero set of the trinomial $q$ of Section 12.28 on the torus is not a finite union of cosets, so that its face $q^2$ has no binomial model, and Theorem H was made for this obstruction. Example 12.52.4 meets the same obstruction at a node of Definition 12.45.1: the face $g^2$ has a trinomial root, and its zero set $S^\circ$ on the orbit is not a coset. Here $S^\circ$ is rational, a line minus two points, while the curve of Proposition 12.28.14 has genus 1. What blocks the binomial method in both cases is that the zero set is not a coset. Corollary 12.52.6 removes the obstruction by Theorem H, as Corollary 12.28.22 does for case (R).

**Remark 12.52.7 (how Stage Q treats $S^\circ$).** Let $b \ge 4$, and use the notation of Section 12.28 for the data of Corollary 12.52.6.

1. By Example 12.52.4, part 4, the ray of $(w, 0)$ is a cone of $\Sigma_M$, and it is a q-cone. Its orbit $O_{(w, 0)} \cong \mathbb{G}_m^3$ has the coordinates $X, Y, x_4$, and the strict transform of $V(H)$ is singular along $S^\circ \times \mathbb{G}_m = \{X = Y + 1\}$ in it, which lies in $E_{(w, 0)}$, of the coefficient $4b - 12$ in $G_M$.
2. Since $\operatorname{val}_q(w, 0) = 6$, the cone $\hat\tau = \operatorname{cone}((w, 0, 6), e_s)$ is a cone of $\hat\Sigma$. For $\lambda, \kappa \ge 0$, $\operatorname{val}_P(\lambda (w, 0, 6) + \kappa e_s) = \min(12 \lambda + 2 \kappa, 14 \lambda)$ and $\hat g = 4 b \lambda \ge 16 \lambda$, so $\hat\mu = \min(12 \lambda + 2 \kappa, 14 \lambda)$ on $\hat\tau$. It is not linear on $\hat\tau$: at $(w, 0, 6)$ only $s^2$ attains it, and at $e_s$ only $u m^5$ and $\hat g$ attain it.
3. So $\hat\tau$ is not a cone of $\Sigma_Q$. A star subdivision at $\gamma_j$ removes only the cones that contain $\gamma_j$, and the only face of $\hat\tau$ of dimension at least 2 is $\hat\tau$. So there is a step $i$ of Stage Q with $\gamma_i = \hat\tau$. For $j < i$, $\hat\tau$ does not contain $\gamma_j$, so $V(\gamma_j)$ does not meet $O_{\hat\tau}$, and the steps before $i$ are isomorphisms near $O_{\hat\tau}$.
4. $\widehat W \cap O_{\hat\tau} = \Psi(S^\circ \times \mathbb{G}_m)$. So the closure of $\Psi(S^\circ \times \mathbb{G}_m)$ in $\widehat W_i$ is a component of $\widehat W_i \cap V(\gamma_i)$, and Stage Q blows it up at the step $i$. Through $\Psi$, this is the blowup of the closure of $S^\circ \times \mathbb{G}_m$, a surface in the 4-fold $X_{M, i}$.

Status: proved here, given Theorem 12.25.7.

*Proof.* Part 1 is Example 12.52.4, parts 4 and 5, times the factor $\mathbb{G}_m$ of $x_4$. Every ray is a q-cone, because a function is linear on a ray. Part 2 is the computation of the weights: $s^2$ has the weight $2(6 \lambda + \kappa)$ and $u m^5$ has the weight $14 \lambda$. At $(w, 0, 6)$ the three functions have the values 12, 14 and $4b \ge 16$, and at $e_s$ they have the values 2, 0 and 0. No one function attains the minimum at both rays, so $\hat\mu$ is not linear by the criterion. Part 3: Stage Q ends at a fan $\Sigma_Q$ on whose cones $\hat\mu$ is linear, and a star subdivision at $\gamma$ is an isomorphism outside $V(\gamma)$. For part 4, take $m_q = 3 e_m$, which attains $\operatorname{val}_q$ on the ray of $(w, 0)$. By Lemma 12.28.4, parts 2 and 4, $U_{\hat\tau} = U_{(w, 0)} \times \mathbb{A}^1_S$ and $\widehat W \cap U_{\hat\tau} = V(S - q / m^3)$. The orbit $O_{\hat\tau}$ is $O_{(w, 0)} \times \{S = 0\}$, and on $O_{(w, 0)}$ the function $q / m^3 = a^2/m^3 - u/m^2 - 1$ restricts to $X - Y - 1$. So $\widehat W \cap O_{\hat\tau} = \Psi(S^\circ \times \mathbb{G}_m)$, and by part 3 the same holds in the fan of step $i$. By Lemma 12.28.9, the components of $\widehat W_i \cap V(\gamma_i)$ have the codimension 2 in $\widehat W_i$, that is, the dimension 2. The closure of $\Psi(S^\circ \times \mathbb{G}_m)$ is irreducible of the dimension 2 and contained in $\widehat W_i \cap V(\gamma_i)$, so it is a component. $\square$

So Theorem H blows up the closure of the curve $S^\circ$, times a line, as one center, and the toric structure of dimension 5 controls the closed points of this closure as well: after $\Pi_H$, $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ (Corollary 12.52.6). The point recursion of Proposition 12.52.5 makes no such blowup.

### Curve centers inside one component of $G$

**Remark 12.52.8 (curve centers inside one component of $G$).** This is the curve form of Corollary 12.45.6. Let $U_0$ be a regular variety, and let $D_0$ and $G_0$ be effective divisors on it with no common component. Consider a sequence of blowups $U_{t+1} \to U_t$ along $S_t \subseteq U_t$, for $0 \le t < N$, with the pairs $(D_t, G_t)$ of Lemma 12.16.68, where:

- $S_t$ is regular, irreducible and closed, of codimension 2;
- $\operatorname{ord}_{S_t} D_t \ge 2$;
- $S_t$ lies in exactly one component $E_t$ of $\operatorname{Supp} G_t$, and $E_t$ is regular at the generic point of $S_t$;
- for $t \ge 1$, $E_t$ is the exceptional divisor of the blowup along $S_{t-1}$.

Let $\varphi_t$ be the coefficient of $E_t$ in $G_t$. Then each $S_t$ is a center of Lemma 12.16.68, $\varphi_{t+1} = \varphi_t - \min(\operatorname{ord}_{S_t} D_t, \varphi_t) \le \varphi_t - 2$ for $t + 1 < N$, and
$$N \le \frac{\varphi_0 - 1}{2} + 1.$$

Status: proved here.

*Proof.* $S_t \subseteq E_t \subseteq \operatorname{Supp} G_t$, and $S_t \subseteq \operatorname{Supp} D_t$ because $\operatorname{ord}_{S_t} D_t \ge 2$. So $S_t$ is a center of Lemma 12.16.68. Since $E_t$ is the only component of $G_t$ through $S_t$ and it is regular at the generic point of $S_t$, $\operatorname{ord}_{S_t} G_t = \varphi_t$. So $m_t = \min(\operatorname{ord}_{S_t} D_t, \varphi_t)$, and the exceptional divisor $E_{t+1}$ has the coefficient $\varphi_t - m_t$ in $G_{t+1}$, by the definition of $G_{t+1}$ in Lemma 12.16.68. For $t + 1 < N$ the set $S_{t+1}$ lies in $E_{t+1} \subseteq \operatorname{Supp} G_{t+1}$, so $\varphi_{t+1} \ge 1$. Then $m_t < \varphi_t$, so $m_t = \operatorname{ord}_{S_t} D_t \ge 2$ and $\varphi_{t+1} \le \varphi_t - 2$. So $1 \le \varphi_{N-1} \le \varphi_0 - 2(N - 1)$. $\square$

In Example 12.52.4, take for $S_0$ an open part of the closure of $S^\circ$ that does not meet the other orbits and the singular point of the closure. Lemma 12.16.68 needs closed centers, so in a run one first blows up these points, which are closed points of $\operatorname{Supp} D \cap \operatorname{Supp} G$ and so are allowed centers. Near the generic point of $S^\circ$, Proposition 12.52.5, part 3, gives $\operatorname{ord}_{S^\circ} D = 2$ and $\varphi_0 = 4b - 12 \ge 4$. In the chart $\tilde y = t \tilde y_1$ of the blowup, $H^\tau = t^2 (\tilde y_1^2 + \varepsilon)$, and $\tilde y_1^2 + \varepsilon$ is regular, because at a zero $\tilde y_1^2 = -\varepsilon \ne 0$ and the derivative in $\tilde y_1$ at $t = 0$ is $2 \tilde y_1 \ne 0$ since $p \ne 2$. In the other chart the strict transform $1 + \varepsilon t_1^2$ does not meet the strict transform $\{t_1 = 0\}$ of $E_w$. So one blowup makes $D$ regular near the generic point of $S^\circ$, and the new coefficient is $4b - 12 - 2 = 4b - 14$. The remark says nothing about the closed points of the closure of $S^\circ$. For this example Theorem H controls them (Remark 12.52.7), and in general they are part 1 of the next problem.

### What the preparation step still needs

**Problem 12.52.9 (what the preparation step still needs).** Let $k$ be algebraically closed of characteristic $p > 0$, and consider the prepared recursion of Problem 12.45.13.

1. (An invariant at closed points.) Find an invariant of nodes, with values in a well ordered set, that drops at every step at the closed points of a curve of singular points inside $\operatorname{Supp} G$. Kangaroo points may occur there (the discussion after Problem 12.45.13), and one face may need more than one hidden coordinate (Question 12.28.24). The order $\Psi_C$ of Theorem 12.45.5 controls only curves that are not in $G$, and Remark 12.52.8 controls only generic points.
2. (A wider preparation.) Show that every node has a preparation, in a sense that also allows a re-embedding along a non-degenerate hidden polynomial $q$ as in Theorem 12.28.10, after which the node is a base case. The base class should contain the inputs of Theorem 12.27.13, such as the node of Proposition 12.45.10, and the inputs of Theorem 12.28.10, such as the node of Corollary 12.52.6. At a single node this contains Question 12.28.24, and it widens Problem 12.45.13, part 1.
3. (Patching inside a run.) For a node at a point $q$ of a run of Theorem 12.37.9, check (D0), (D1) and (D3) at $q$, find the global coordinate that Proposition 12.27.12 needs, and patch the run near $q$ with the rest of the run. Treat formal preparations, whose series $f_j$ are defined only on the formal germ (Proposition 12.52.3).
4. (Locality.) Make the invariant of part 1 depend only on the formal germ of the pair, with its boundary, at the image point in a fixed model. It must not depend on the choice of the toric coordinates up to units, on the completion of $M$ (Example 12.45.8), or on the order in which the faces are prepared. A candidate is a minimum over all preparations and completions, as for Hironaka's characteristic polyhedron [Hir67], and then one must show that the minimum is attained. The research notes of this project call this condition (A3).

Lean: none.

Status: open.

Example 12.52.4 shows that part 1 cannot be solved by the point recursion in the coordinates of the node alone: it has infinitely many children along $S^\circ$. Corollary 12.52.6 shows that the node is still a base case in the sense of part 2. So the example is evidence for the wider preparation of part 2, and it gives no evidence against the existence of an invariant.

### Exercises

1. In Example 12.52.4, part 5, check that the columns of $M$ give $u = t^4 y_2$, $a = t^3 y_2$, $m = t^2 y_3$, and that $H = t^{12} (\tilde g^2 + t^2 y_2 y_3^5)$. Hint: the weight of $x^e$ at $w$ is the exponent of $t$.
2. Show that $(1, 0, -2)$ and $(0, 2, -3)$ form a basis of $w^\perp \cap \mathbb{Z}^3$ for $w = (4, 3, 2)$. Hint: a pair of vectors in a lattice of rank 2 is a basis of its saturation if and only if the $2 \times 2$ minors have the greatest common divisor 1.
3. Let $n = 3$ and $H(u, 0, 0) = 0$ in Proposition 12.52.2. Show that each ray of a step with the first entry 0 is $e_2$ or $e_3$. Then let $n = 4$, let $H = x_2^2 + x_3^2 + u x_4$ with $\varphi = (5)$, and show that $\operatorname{cone}((0, 1, 1, 0), (1, 1, 1, 1))$ satisfies (R0), (R1) and (R2). Hint: for $n = 3$ a ray $(0, \rho_2, \rho_3)$ with $\rho_2, \rho_3 > 0$ has $\operatorname{val} \ge 1$; for $n = 4$ the monomial $u x_4$ attains $\operatorname{val}$ at both rays.
4. Show that $q = a^2 - u m - m^3$ is non-degenerate, and that $q^2$ and $u m^5$ have no common monomial. Hint: list the seven nonempty subsets of the terms of $q$.
5. In Example 12.52.4, let $f = \lambda u$ with $\lambda \in k^*$ and $h = 0$. Compute the part of $w$-weight 13 of $H(u, a' + \lambda u, m')$, and check that it is a multiple of $g(u, a', m')$. Hint: $g(u, a' + \lambda u, m') = g(u, a', m') + 2 \lambda u a' + \lambda^2 u^2$.
6. In Remark 12.52.8, let $\varphi_0$ be odd, let $\operatorname{ord}_{S_t} D_t = 2$ for each $t$, and let $N = (\varphi_0 + 1)/2$. Show that $\varphi_{N-1} = 1$, so that the bound is an equality for such a sequence. Hint: $\varphi_t = \varphi_0 - 2t$.

### What this section does not prove

This section does not prove that the recursion of Theorem D terminates, at $H_0$, at the cusp family or for any class of nodes. Remark 12.52.1 proves that the preparation of $H_0$ is polynomial; it does not prove the conclusion inside a run, because (D0), (D1) and (D3) of Theorem 12.37.9 and the patching are not checked. Propositions 12.52.2 and 12.52.3 concern transversal curves that are not in $G$; they make no claim about curves inside $\operatorname{Supp} G$, and they do not claim that the chart is an isomorphism near the generic point of the curve. Proposition 12.52.5 concerns the point recursion in the coordinates of the node; it shows infinite branching and no infinite chain, and it says nothing about recursions that change the toric structure. Corollary 12.52.6 proves K1 in the strong form for the pair $(H, u^b)$ on $\mathbb{A}^4$, not on $\mathbb{A}^3$, and not for a germ inside a run. We do not prove that the cusp family occurs in a run of Theorem 12.37.9. We make no claim that an invariant with the properties of Problem 12.52.9 exists, and no claim that it does not.

### Status

- Remark 12.52.1, parts 1 to 3, Propositions 12.52.2, 12.52.3 and 12.52.5, Example 12.52.4 and Remark 12.52.8 are proved here by hand.
- Corollary 12.52.6 is proved here, given Theorem 12.28.10, that is, given Theorems 12.25.7 and 12.16.14, and so given [Kol07, Theorem 68] and [CJS20, Theorem 0.3]. Remark 12.52.7 is proved here, given Theorem 12.25.7.
- Problem 12.52.9 is open. Problem 12.45.13 and Question 12.28.24 stay open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. The referee also checked the identities, the singular loci and the face conditions of the cusp family with sympy 1.14.0 over $\mathbb{F}_p$ for $p = 3, 5, 7$, and for some of them $p = 11$. No item depends on these runs. While we wrote this section we made these corrections. (1) The note proved the transversal case with a condition on the step, that the child has at least one orbit coordinate, which is not in Definition 12.45.1, since $k = n$ is allowed. Proposition 12.52.2 has a proof from (R1) and (R2) alone. (2) The note said that every ray of a step other than a coordinate ray has a positive entry at the toric coordinate. This holds for $n = 3$ and fails for $n \ge 4$, so it is dropped. (3) The note did not mention that the singular locus of the cusp family contains the $u$-axis. Example 12.52.4, part 2, adds it. (4) The note said that the cusp family is an obstruction that no second toric structure can treat, and that it rules out a terminating invariant. Both are wrong: Theorem 12.28.10 treats it (Corollary 12.52.6), and the note's argument concerns only the point recursion in the coordinates of the node. The claim about invariants is dropped. (5) The note said that the example answers Problem 12.45.13, part 2, in the negative. It shows infinite branching and no infinite chain, so this is weakened to the statement after Proposition 12.52.5. (6) A table of the note on late preparation at $p = 3$ and $b = 45$ is evidence only, partly not reproducible, and it is dropped.

### Notes and references

Sections 12.41 and 12.45 introduced the recursion of Theorem D, its model of a step, and the preparation step. Section 12.28 introduced re-embedding along a hidden coordinate, and Proposition 12.28.14 is the obstruction that it was made for. This section shows that the same obstruction occurs at a node of the recursion, and that the same theorem removes it. The cusp family and the results are results of this project, not in a journal. A referee of this project checked them.

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Used: Theorem 0.3, through Theorem 12.16.14 and Theorem 12.28.10, in Corollary 12.52.6.
- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. Not used in a proof. Cited as the model for the locality condition of Problem 12.52.9, part 4.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68 (order reduction for ideals), through Theorem 12.25.7 and Theorem 12.28.10, in Corollary 12.52.6 and Remark 12.52.7.
