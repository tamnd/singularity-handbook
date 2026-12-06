---
title: Re-toricization along binomial faces
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CJS20, Ful93, Kol07, Mat, Stacks, Moh87, HP19a]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Re-toricization along binomial faces

Section 12.25 proves the strong form of K1 for case (R) with two toric structures. The first is the toric structure of $\mathbb{A}^4$. The second makes the character $w^2 / y^3$ a coordinate, so that the degenerate face $(w^2 - y^3)^2$ becomes the square of a coordinate. In this section we show that this method is general. Let $F \in k[x_1, x_2, x_3, x_4]$, and let $x^\gamma$ be a monomial. Suppose that each face of the Newton polyhedron of $F$ with a singular zero on the torus is a monomial times a product of powers of binomials $\chi^{m_0} - \lambda$, for finitely many characters $\chi^{m_0}$ and values $\lambda$. Then Theorem 12.27.13 (Theorem RT) gives the strong form of K1 for $(\mathbb{A}^4_k, (F, x^\gamma))$ under the hypotheses (T0) to (T3) of Definition 12.27.2. These hypotheses are finite checks on faces. A second procedure and a patching lemma (Proposition 12.27.12) treat some faces that are not of this form.

We apply the theorem to case (S), $F = z^p + (w^2 - y^3)^2 + w^5$ and $G = x^a y^b$, for every $p \ge 7$, $a \ge 1$ and $b \ge 0$ (Theorem 12.27.21). This proves the strong form for the ideals of Example 12.16.30 for all $b$ (Corollary 12.27.22), and for the pairs $(z^p + g_0, x^a)$ for all $p \ge 7$ and $a \ge 1$ (Corollary 12.27.23). The second corollary gives the strong form in Theorem 12.16.58, and it closes two items of the open list of Section 12.16. Theorem 12.27.13 also gives a second proof of Theorem 12.25.18 (Corollary 12.27.24). Then we describe the limits of the method: faces that are $p$-th powers (Example 12.27.28 and Example 12.27.29), and faces that are powers of trinomials (Problem 12.27.31).

We say which parts are proved by hand and which parts use a computer. All the proofs in this section are by hand. We cite two results and do not prove them: [Kol07, Theorem 68], through Theorem 12.25.7, and [CJS20, Theorem 0.3], through Theorem 12.16.14 and Lemma 12.16.68, part 5. No item depends on a computer. Remark 12.27.34 describes the computer checks of the author and of two referees.

First we show the face that the method of Section 12.25 does not treat.

**Example 12.27.1 (a degenerate face that is not a power).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $g_0 = (w^2 - y^3)^2 + w^5$, and let $F = z^p + g_0$ on $\mathbb{A}^4_k$ with the coordinates $x, y, w, z$. For $v = (v_x, v_y, 0, 0)$ with $v_y > 0$, the sum of the terms of $F$ of minimal $v$-weight is $z^p + w^4 + w^5$. Its singular zeros on the torus are the points with $w = -4/5$ and $z = z_1$, where $z_1^p = -256/3125$. They form a surface in the torus. This face is not of the form $c \chi^n q^e$ with $e \ge 2$ and $q \in k[M]$.

Lean: none.

Status: proved here.

*Proof.* The weights of $z^p$, $w^4$ and $w^5$ at $v$ are 0, and the weights of $w^2 y^3$ and $y^6$ are $3 v_y > 0$ and $6 v_y > 0$. So the face is $f = z^p + w^4 + w^5$. Its partial derivatives in $x$, $y$ and $z$ are 0, because $p z^{p - 1} = 0$. Its derivative in $w$ is $w^3 (4 + 5 w)$. On the torus this is 0 only at $w = -4/5$, because $p \ne 2, 5$. There $w^4 + w^5 = w^4 (1 + w) = (256/625)(1/5) = 256/3125$, so $f = 0$ if and only if $z^p = -256/3125$. The Frobenius map of $k$ is injective, so this gives one value $z_1$. So the singular zeros are the points $(x, y, -4/5, z_1)$ with $x, y \ne 0$. This is a surface. Suppose that $f = c \chi^n q^e$ with $e \ge 2$. Then $q$ is not a monomial, because $f$ is not a monomial. So $q$ is not a unit of $k[M]$, and $V(q) \cap T_N$ is a hypersurface of the torus, of dimension 3. At each zero of $q$ on the torus, $f$ and its partial derivatives vanish, because each of them is a multiple of $q^{e - 1}$. So the singular zeros of $f$ contain a set of dimension 3. This is false. $\square$

In case (R) of Section 12.25 the corresponding face is $z^p + w^4 + x w^5$, and its derivative in $x$ is $w^5 \ne 0$. So Section 12.25 does not meet this face. In this section we allow such faces on a few cones of the orthant, and we treat them with a second procedure.

### Conventions

We keep the conventions of Section 12.25: the toric notation, the charts of a regular fan, "linear on a cone", and singular zeros (Section 12.25, Conventions). We use "K1 holds in the strong form" as in Section 12.16, that is, the strong form $\mathrm{Princ}_4$ of Definition 12.8.1, and the two-sided bookkeeping of Lemma 12.16.68. We use Lemma 12.25.3 for regular fans of any support and for Laurent polynomials, as it is stated.

Let $N = M = \mathbb{Z}^4$, with the coordinates $x_1, \dots, x_4$ of $\mathbb{A}^4$, so that $\chi^m = x^m$. Let $\Sigma_0$ be the fan of the orthant $\mathbb{R}^4_{\ge 0}$, with the rays $e_1, \dots, e_4$, so that $X_{\Sigma_0} = \mathbb{A}^4_k$. For a face $\omega$ of the orthant, $O_\omega$ is the orbit of $\omega$ in $\mathbb{A}^4$. For $F \in k[x_1, \dots, x_4]$ the Newton polyhedron $\Gamma(F)$ is the convex hull of the exponents of $F$ plus $\mathbb{R}^4_{\ge 0}$. For $v \in \mathbb{R}^4_{\ge 0}$, $\operatorname{in}_v F$ is the sum of the terms of $F$ of minimal $v$-weight. A *face* of $F$ is a polynomial $\operatorname{in}_v F$ with $v \in \mathbb{R}^4_{\ge 0}$. There are finitely many faces. In the examples we use the coordinates $x, y, w, z$, in this order, and we write $X = V(x)$ and $Y = V(y)$.

### The setting

**Definition 12.27.2 (the setting).** Let $k$ be algebraically closed of characteristic $p \ge 0$.

1. (T0) $F \in k[x_1, \dots, x_4]$ is divisible by no coordinate, and $\gamma \in \mathbb{Z}^4_{\ge 0}$ with $\gamma \ne 0$. Put $D := \operatorname{div} F$, $G := \operatorname{div} x^\gamma$ and $I = (F, x^\gamma)$, so that $I = \mathcal{O}(-D) + \mathcal{O}(-G)$ and $Z = \operatorname{Supp} D \cap \operatorname{Supp} G = V(I)$.
2. Put $\operatorname{val}(v) = \min \langle v, m \rangle$ over the exponents $m$ of $F$, $g(v) = \langle v, \gamma \rangle$, $\varphi = g - \operatorname{val}$ and $\mu = \min(g, \operatorname{val})$. Let $J$ be the ideal generated by $x^\gamma$ and the monomials $x^m$ with $m$ a vertex of $\Gamma(F)$. A ray $\rho$ is *G-side* if $\varphi(\rho) > 0$, and *D-side* if $\varphi(\rho) < 0$.
3. A fan $\Sigma$ is *reached* if there are fans $\Sigma_0, \dots, \Sigma_r = \Sigma$, where $\Sigma_{i+1}$ is the star subdivision of $\Sigma_i$ at a cone $\tau_i$ with $\dim \tau_i \ge 2$, such that the blowups of $X_{\Sigma_i}$ along $V(\tau_i)$ form a sequence of Lemma 12.16.68 for $U = \mathbb{A}^4_k$, $D$ and $G$. We write $(D_\Sigma, G_\Sigma)$ for the pair of Lemma 12.16.68 on $X_\Sigma$. For a cone $\tau$, $M(\tau)$ and $f_\tau$ are as in Lemma 12.25.3 for $h = F$.
4. *Directions.* Fix $r \ge 0$ and pairs $(m_{0,j}, \Lambda_j)$ for $j = 1, \dots, r$, where $m_{0,j} \in M$ is primitive, the $m_{0,j}$ are pairwise different up to sign, and $\Lambda_j \subseteq k^*$ is finite. Put $P_j = m_{0,j}^\perp \subseteq N_{\mathbb{R}}$ and $b_j = \chi^{m_{0,j}}$.
5. *The flat form.* Fix $j$ and $\lambda \in \Lambda_j$, and write $m_0$, $P$ and $b_0$. Choose $E \in N$ with $\langle E, m_0 \rangle = 1$. Then $N = P_N \oplus \mathbb{Z} E$ with $P_N = P \cap N$, and each $m \in M$ is $m = m' + \langle E, m \rangle m_0$ with $m' \in E^\perp$. We identify $E^\perp$ with the dual lattice of $P_N$. Group the terms of $F$ into classes $C$ of equal $m'$, and write $F = \sum_C \chi^{m'_C} Q_C(b_0)$ with Laurent polynomials $Q_C$ in one variable. Let $k_{\min}$ be the least exponent of $b_0$ that occurs. Put $\beta = b_0 / \lambda - 1$ and
$$\tilde h = \sum_C \chi^{m'_C} q_C(\beta), \qquad q_C(\beta) = (\lambda (1 + \beta))^{-k_{\min}} Q_C(\lambda (1 + \beta)) \in k[\beta],$$
so that $F = b_0^{k_{\min}} \tilde h$. Let $e_C$ be the order of $q_C$ at $\beta = 0$, that is, the multiplicity of $\lambda$ as a root of $Q_C$, and let $l_C \ne 0$ be the coefficient of $\beta^{e_C}$ in $q_C$. Put $\gamma' = \gamma - \langle E, \gamma \rangle m_0$ and
$$F^\flat = \sum_C l_C \chi^{m'_C} \beta^{e_C}, \qquad J' = (\chi^{\gamma'}) + (\chi^{m'_C} \beta^{e_C} : \text{all } C).$$
These are Laurent polynomials on the torus $T'$ of the lattice $N' = P_N \oplus \mathbb{Z} e_\beta$, where $\beta$ is the character dual to $e_\beta$. For a weight $(v, w_\beta) \in N'_{\mathbb{R}}$ put $\operatorname{val}'(v, w_\beta) = \min_C (\langle v, m'_C \rangle + e_C w_\beta)$, $\varphi' = \langle \cdot, \gamma' \rangle - \operatorname{val}'$ and $\mu' = \min(\langle \cdot, \gamma' \rangle, \operatorname{val}')$. We write $F^\flat_{j, \lambda}$, $J'_{j, \lambda}$ and $\mu'_{j, \lambda}$ when we need the indices.
6. (T1') For each $v \in \mathbb{R}^4_{\ge 0}$ and each singular zero $q$ of $\operatorname{in}_v F$ on the torus, one of these holds. (a) $b_j(q) \in \Lambda_j$ for some $j$ with $v \in P_j$. (b) $v$ lies in the relative interior of a face $\omega$ of the orthant on which $\mu$ is linear. A face $\omega$ for which (b) occurs is *exceptional*. If no face is exceptional, we say that (T1) holds.
7. (T2) For each $j$, each $\lambda \in \Lambda_j$, each $v \in P_j \cap \mathbb{R}^4_{\ge 0}$ and each $w_\beta > 0$, the sum of the terms of $F^\flat_{j, \lambda}$ of minimal $(v, w_\beta)$-weight has no singular zero on $T'$.
8. (T3) For $i \ne j$, $\varphi \le 0$ on $P_i \cap P_j \cap \mathbb{R}^4_{\ge 0}$.
9. $B_{\rm exc}$ is the closure in $\mathbb{A}^4$ of the union of the sets $\operatorname{Sing} V(F) \cap O_\omega$ over the exceptional faces $\omega$.

Lean: none.

On $\mathbb{R}^4_{\ge 0}$ the minimum of $\langle v, \cdot \rangle$ on $\Gamma(F)$ is attained at a vertex, so $\operatorname{val}$ is the minimum over the vertices, and $\mu$ is the minimum of the weights of the generators of $J$. A typical face for (T1') is $\operatorname{in}_v F = c \chi^n \prod_l (b_0 - \lambda_l)^{e_l}$ with some $e_l \ge 2$. Its singular zeros on the torus lie in the sets $\{b_0 = \lambda_l\}$ with $e_l \ge 2$. It is the face of an edge of $\Gamma(F)$ with the direction $m_0$, so its weights lie in $m_0^\perp$. The classes $C$ do not depend on $E$: two exponents are in the same class if and only if they differ by a multiple of $m_0$. If $\beta$ divides $\tilde h$, then $e_\beta$ is a D-side ray of the fans of Stage β below, and $\{\beta = 0\}$ is a toric component of $D$ there. For this reason we do not assume that $D$ is irreducible.

**Lemma 12.27.3 (the pair on a reached fan).** Assume (T0), and let $\Sigma$ be reached. Then
$$G_\Sigma = \sum_{\varphi(\rho) > 0} \varphi(\rho) E_\rho, \qquad D_\Sigma = H_\Sigma + \sum_{\varphi(\rho) < 0} (-\varphi(\rho)) E_\rho,$$
where $H_\Sigma$ is the closure in $X_\Sigma$ of the divisor $\operatorname{div}(F)|_{T_N}$, the part of $\operatorname{div} F$ with no toric component.

Lean: none.

Status: proved here.

*Proof.* As for Lemma 12.25.4. By Lemma 12.16.68, part 4, $G_\Sigma - D_\Sigma$ is the pullback of $G - D = \operatorname{div}(x^\gamma / F)$. By Lemma 12.25.3, part 1, $\operatorname{div} x^\gamma = \sum_\rho g(\rho) E_\rho$ and $\operatorname{div} F = H_\Sigma + \sum_\rho \operatorname{val}(\rho) E_\rho$. So $G_\Sigma - D_\Sigma = \sum_\rho \varphi(\rho) E_\rho - H_\Sigma$. By Lemma 12.16.68, part 1, $G_\Sigma$ and $D_\Sigma$ are effective with no common component, and $H_\Sigma$ has no toric component. So $G_\Sigma$ is the positive part and $D_\Sigma$ is the negative part of this divisor. $\square$

### Stage M

**Lemma 12.27.4 (linearity of $\mu$).** Assume (T0), let $\Sigma$ be reached, and let $\tau \in \Sigma$.

1. $M(\tau) \ne \emptyset$ if and only if $M(\tau)$ contains $x^m$ for a vertex $m$ of $\Gamma(F)$.
2. $\mu$ is not linear on $\tau$ if and only if $\tau$ has a G-side ray, and $\tau$ has a D-side ray or $M(\tau) = \emptyset$.
3. If $\mu$ is not linear on $\tau$, then $\dim \tau \ge 2$ and $V(\tau) \subseteq \operatorname{Supp} D_\Sigma \cap \operatorname{Supp} G_\Sigma$.
4. If $\mu$ is linear on $\tau$ and $q \in O_\tau \cap \operatorname{Supp} D_\Sigma \cap \operatorname{Supp} G_\Sigma$, then $\tau$ has a G-side ray and no D-side ray, $M(\tau) \ne \emptyset$, and $D_\Sigma = H_\Sigma$ near $q$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The rays of $\Sigma$ lie in $\mathbb{R}^4_{\ge 0}$. For a ray $\rho$ let $F_\rho$ be the face of $\Gamma(F)$ on which $\langle \rho, \cdot \rangle$ attains its minimum $\operatorname{val}(\rho)$. Let $x^m \in M(\tau)$. Then $m \in F_\rho$ for each ray $\rho$ of $\tau$. Let $\Phi$ be the smallest face of $\Gamma(F)$ that contains $m$. A face of $\Gamma(F)$ that contains $m$ contains $\Phi$, so $\Phi \subseteq F_\rho$ for each ray $\rho$ of $\tau$. The polyhedron $\Gamma(F)$ lies in $\mathbb{R}^4_{\ge 0}$, so it contains no line, and each of its nonempty faces has a vertex. A vertex $m_1$ of $\Phi$ is a vertex of $\Gamma(F)$, so it is an exponent of $F$, and it lies in each $F_\rho$. So $x^{m_1} \in M(\tau)$. The converse is clear.

Part 2. If $\tau$ has no G-side ray, then $g(\rho) \le \operatorname{val}(\rho)$ at each ray, so $x^\gamma$ attains $\mu$ at each ray, and $\mu$ is linear on $\tau$. Let $\rho_g$ be a G-side ray of $\tau$. Then $x^\gamma$ does not attain $\mu$ at $\rho_g$, so $\mu$ is linear on $\tau$ if and only if a vertex monomial $x^m$ attains $\mu$ at each ray. If $\tau$ has a D-side ray $\rho_d$, then $\mu(\rho_d) = g(\rho_d) < \operatorname{val}(\rho_d) \le \langle \rho_d, m \rangle$ for each vertex $m$, so $\mu$ is not linear on $\tau$. If $\tau$ has no D-side ray, then $\mu = \operatorname{val}$ at each ray, and a vertex monomial attains $\mu$ at each ray if and only if $M(\tau)$ contains a vertex monomial. By part 1 this holds if and only if $M(\tau) \ne \emptyset$.

Part 3. On one ray some generator attains the minimum, so $\dim \tau \ge 2$. By part 2, $\tau$ has a G-side ray $\rho$, and $V(\tau) \subseteq E_\rho \subseteq \operatorname{Supp} G_\Sigma$ by Lemma 12.27.3. Also $\tau$ has a D-side ray $\rho'$, and then $V(\tau) \subseteq E_{\rho'} \subseteq \operatorname{Supp} D_\Sigma$, or $M(\tau) = \emptyset$, and then $V(\tau) \subseteq H_\Sigma$ by Lemma 12.25.3, part 2.

Part 4. By Lemma 12.27.3, $\operatorname{Supp} G_\Sigma$ is the union of the $E_\rho$ with $\rho$ G-side, and $E_\rho$ contains $q \in O_\tau$ if and only if $\rho$ is a ray of $\tau$. So $\tau$ has a G-side ray. By part 2 it has no D-side ray, and $M(\tau) \ne \emptyset$. So the only component of $D_\Sigma$ through $q$ is $H_\Sigma$. $\square$

**Lemma 12.27.5 (images of the Stage M centers).** Assume (T0), let $\Sigma$ be reached, and let $\tau \in \Sigma$. Let $x^m$ be a generator of $J$, and let $I(m)$ be the set of the indices $i$ with $m_i > 0$. If each ray of $\tau$ has the entry 0 at each $i \in I(m)$, then $\mu$ is linear on $\tau$. So if $\mu$ is not linear on $\tau$, then for each generator $x^m$ of $J$ some ray of $\tau$ has a positive entry at some $i \in I(m)$. If moreover $x^m = x_i^e$ is a pure power, then the image of $V(\tau)$ in $\mathbb{A}^4$ lies in $\{x_i = 0\}$.

Lean: none.

Status: proved here.

*Proof.* The generator $x^m$ has the weight 0 at each ray of $\tau$, and each generator has a weight at least 0 on the orthant. So $x^m$ attains $\mu = 0$ at each ray, and $\mu$ is linear on $\tau$. For the image, let $\rho$ be a ray of $\tau$ with $\rho_i > 0$. In the chart $U_\tau$ the pullback of $x_i$ is $\prod_l T_l^{\langle \rho_l, e_i^* \rangle}$, and the factor of $\rho$ has a positive exponent. So the pullback of $x_i$ vanishes on $O_\tau$, and so on its closure $V(\tau)$. $\square$

The next lemma is part 4 of Lemma 12.25.3 for all the points $q_c$ at once. We need all of them in Proposition 12.27.7.

**Lemma 12.27.6 (the pointwise test).** Let $k$ be algebraically closed, let $\Sigma$ be a regular fan, let $h \in k[M]$ be nonzero, and let $\tau \in \Sigma$ with the rays $\rho_1, \dots, \rho_r$ and $M(\tau) \ne \emptyset$. Use the coordinates $T_1, \dots, T_n$ of $U_\tau$. Let $q$ be a closed point of $O_\tau \cap H_\Sigma$ at which $H_\Sigma$ is not regular. For $c \in (k^*)^r$ let $q_c \in T_N(k)$ be the point with $T_i(q_c) = c_i$ for $i \le r$ and $T_j(q_c) = T_j(q)$ for $j > r$. Then each $q_c$ is a singular zero of $f_\tau$.

Lean: none.

Status: proved here.

*Proof.* By Lemma 12.25.3, part 1, $h = \big( \prod_{i \le r} T_i^{\operatorname{val}_h(\rho_i)} \big) h_\tau$ in $U_\tau$, and $H_\Sigma \cap U_\tau = V(h_\tau)$. Put $g = h_\tau(0, \dots, 0, T_{r+1}, \dots, T_n)$. This is the sum of the terms of $h_\tau$ that come from the monomials in $M(\tau)$, so $f_\tau = \big( \prod_{i \le r} T_i^{\operatorname{val}_h(\rho_i)} \big) g$, and $g \ne 0$ because $M(\tau) \ne \emptyset$. The point $q$ has $T_i(q) = 0$ for $i \le r$. Since $V(h_\tau)$ is not regular at $q$, the value $h_\tau(q)$ and the partial derivatives of $h_\tau$ at $q$ are 0. For $j > r$, setting $T_1, \dots, T_r$ to 0 commutes with $\partial / \partial T_j$, so $g(q) = 0$ and $\partial g / \partial T_j (q) = 0$. The polynomial $g$ does not depend on $T_1, \dots, T_r$, so $g$ and its partial derivatives vanish at each $q_c$. On the torus $f_\tau$ is a monomial times $g$, so at a zero of $g$ the differential of $f_\tau$ is the monomial times the differential of $g$. So $f_\tau$ and its partial derivatives in $T_1, \dots, T_n$ vanish at $q_c$. The $T_i$ are the characters of a basis of $M$, so $q_c$ is a singular zero of $f_\tau$. $\square$

**Proposition 12.27.7 (Stage M and its bad points).** Assume (T0) and (T1').

1. There are reached fans $\Sigma_0, \Sigma_1, \dots, \Sigma_s = \Sigma_M$, where $\Sigma_{i+1}$ is the star subdivision of $\Sigma_i$ at a cone $\tau_i$ on which $\mu$ is not linear, and $\mu$ is linear on each cone of $\Sigma_M$. Each exceptional face $\omega$ is a cone of $\Sigma_M$.
2. Let $q$ be a closed point of $\operatorname{Supp} D_{\Sigma_M} \cap \operatorname{Supp} G_{\Sigma_M}$, and let $q \in O_\tau$ with $\tau \in \Sigma_M$. Then $D_{\Sigma_M}$ is regular at $q$, except in these two cases. (Case 1) $\tau \subseteq P_j$ and $b_j(q) \in \Lambda_j$ for some $j$. (Case 2) $\tau$ is an exceptional face $\omega$, and the image of $q$ in $\mathbb{A}^4$ is a singular point of $V(F)$ in $O_\omega$.

We call the points of these two cases the *bad points* of case 1 and of case 2. In case 1, $b_j$ is a unit on $U_\tau$, so $b_j(q)$ is defined.

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* Part 1. Apply Theorem 12.25.7 to the orthant $\Sigma_0$ and to the generators of $J$, which are regular on $\mathbb{A}^4$. This gives the fans. By induction on $i$, $\Sigma_i$ is reached: by Lemma 12.27.4, part 3, $\dim \tau_i \ge 2$ and $V(\tau_i) \subseteq \operatorname{Supp} D_{\Sigma_i} \cap \operatorname{Supp} G_{\Sigma_i}$, and by Lemma 12.25.3, part 5, $V(\tau_i)$ is closed, irreducible and regular of codimension at least 2, and the blowup along it is $X_{\Sigma_{i+1}}$. Let $\omega$ be exceptional. It is a cone of $\Sigma_0$. Suppose that $\omega \in \Sigma_i$. The fan $\Sigma_i$ contains $\tau_i$ and $\omega$, so if $\tau_i \subseteq \omega$, then $\tau_i = \tau_i \cap \omega$ is a face of $\omega$. Since $\mu$ is linear on $\omega$, it is linear on each face of $\omega$, and it is not linear on $\tau_i$. So $\omega$ does not contain $\tau_i$. A star subdivision at $\tau_i$ changes only the cones that contain $\tau_i$, so $\omega \in \Sigma_{i+1}$.

Part 2. Since $\mu$ is linear on $\tau$, Lemma 12.27.4, part 4, gives $M(\tau) \ne \emptyset$ and $D_{\Sigma_M} = H_{\Sigma_M}$ near $q$. Suppose that $H_{\Sigma_M}$ is not regular at $q$. Let $v$ be a point in the relative interior of $\tau$. By Lemma 12.25.3, part 6, $f_\tau = \operatorname{in}_v F$. By Lemma 12.27.6 each $q_c$ is a singular zero of $\operatorname{in}_v F$ on the torus.

Suppose first that $v$ is not in the relative interior of an exceptional face. By (T1'), for each $c$ there is a $j$ with $v \in P_j$ and $b_j(q_c) \in \Lambda_j$. Let $j$ be an index with $v \in P_j$ and $\tau \not\subseteq P_j$. Write $v = \sum_i t_i \rho_i$ with all $t_i > 0$. Then $\sum_i t_i \langle \rho_i, m_{0,j} \rangle = 0$, and some term is not 0, so $\tau$ has rays of both signs for $m_{0,j}$. In the coordinates of $U_\tau$, $b_j(q_c) = \prod_{i \le r} c_i^{\langle \rho_i, m_{0,j} \rangle} \cdot \prod_{l > r} T_l(q)^{\langle \rho_l, m_{0,j} \rangle}$, which is a non-constant character of $c$. So the set of the $c$ with $b_j(q_c) \in \Lambda_j$ is a proper closed subset of $(k^*)^r$. There are finitely many such $j$, so a general $c$ avoids all these sets. For this $c$, the index $j$ that (T1') gives has $\tau \subseteq P_j$. Then $\langle \rho_i, m_{0,j} \rangle = 0$ for $i \le r$, so $b_j$ is a monomial in $T_{r+1}, \dots, T_n$, and $b_j(q) = b_j(q_c) \in \Lambda_j$. This is case 1.

Suppose next that $v$ is in the relative interior of an exceptional face $\omega$. By part 1, $\omega \in \Sigma_M$. The relative interiors of two different cones of a fan are disjoint, and $v$ lies in both relative interiors, so $\tau = \omega$. The cone $\omega$ is a cone of $\Sigma_M$ and of $\Sigma_0$, so the toric morphism $X_{\Sigma_M} \to \mathbb{A}^4$ maps the chart $U_\omega$ of $X_{\Sigma_M}$ by the identity onto the open set $U_\omega$ of $\mathbb{A}^4$. Since no coordinate divides $F$, $\operatorname{val}(e_i) = 0$ for each $i$, so $h_\omega = F$ in Lemma 12.25.3, part 1, and $H_{\Sigma_M} \cap U_\omega = V(F) \cap U_\omega$. So $H_{\Sigma_M}$ is not regular at $q$ if and only if $V(F)$ is not regular at the image of $q$, which lies in $O_\omega$. This is case 2. $\square$

### The β-structure

Assume (T0) and (T1'), and let $\Sigma_M$ be the fan of Proposition 12.27.7. Put $X_M = X_{\Sigma_M}$. Fix $j$ and $\lambda \in \Lambda_j$, and use the notation of Definition 12.27.2, part 5. Let $\Sigma^P$ be the set of the cones of $\Sigma_M$ that lie in $P$. It is a subfan, and we put $U_P = X_{\Sigma^P} \subseteq X_M$, an open toric subvariety. A cone $\tau \in \Sigma_M$ is *mixed* for $P$ if it has a ray $\rho$ with $\langle \rho, m_0 \rangle > 0$ and a ray $\rho'$ with $\langle \rho', m_0 \rangle < 0$. Let $\Sigma^P \times e_\beta$ be the fan in $N'_{\mathbb{R}}$ whose cones are $\sigma$ and $\sigma + \operatorname{cone}(e_\beta)$ for $\sigma \in \Sigma^P$, and put $Y_P = X_{\Sigma^P \times e_\beta}(N')$. We write $\sigma + e_\beta$ for $\sigma + \operatorname{cone}(e_\beta)$.

**Lemma 12.27.8 (the β-structure).** In this setting:

1. $U_P \cong X_{\Sigma^P}(P_N) \times \mathbb{G}_m$, where $b_0$ is the coordinate of $\mathbb{G}_m$. With $\beta = b_0 / \lambda - 1$, this identifies $U_P$ with the open set $\{\beta \ne -1\}$ of $Y_P = X_{\Sigma^P}(P_N) \times \mathbb{A}^1_\beta$. The fan $\Sigma^P \times e_\beta$ is regular, and $Y_P$ is quasi-projective over every field.
2. On $U_P$, $F = b_0^{k_{\min}} \tilde h$ and $x^\gamma = b_0^{\langle E, \gamma \rangle} \chi^{\gamma'}$. The function $\tilde h$ and the generators of $J'$ are regular on $Y_P$.
3. For $v \in P_N$, $\operatorname{val}'(v, 0) = \operatorname{val}(v)$, $\langle (v, 0), \gamma' \rangle = g(v)$ and $\mu'(v, 0) = \mu(v)$. More precisely, the generator $x^\gamma$ of $J$ and its *partner* $\chi^{\gamma'}$ have the same weight at $(v, 0)$, and so have a generator $x^m$ and its partner $\chi^{m'_C} \beta^{e_C}$, where $C$ is the class of $m$. For $w_\beta \ge 0$ and $v \in \operatorname{Supp} \Sigma^P$, $\operatorname{val}'(v, w_\beta)$ is the valuation of $\tilde h$ at $(v, w_\beta)$. For $w_\beta > 0$, $\operatorname{in}_{(v, w_\beta)} \tilde h = \operatorname{in}_{(v, w_\beta)} F^\flat$.
4. Let $W \subseteq U_P$ be open. Let $\Sigma'$ be a regular fan obtained from $\Sigma^P \times e_\beta$ by star subdivisions, put $Y' = X_{\Sigma'}$, and let $X' \to X_M$ be a sequence of blowups that continues the sequence of Proposition 12.27.7 in the sense of Lemma 12.16.68. Assume that the preimage of $W$ in $X'$ is identified over $W$ with the preimage of $W$ in $Y'$. Then over $W$ the pair of Lemma 12.16.68 on $X'$ is
$$G' = \sum_{\varphi'(\rho) > 0} \varphi'(\rho) E_\rho, \qquad D' = H' + \sum_{\varphi'(\rho) < 0} (-\varphi'(\rho)) E_\rho,$$
where $H'$ is the closure in $Y'$ of $\operatorname{div}(\tilde h)|_{T'}$.
5. In the setting of part 4, let $\tau' \in \Sigma'$, and let $M'(\tau')$ be the set of the monomials of $\tilde h$ that attain $\operatorname{val}'$ at each ray of $\tau'$. Then $\mu'$ is not linear on $\tau'$ if and only if $\tau'$ has a ray with $\varphi' > 0$, and $\tau'$ has a ray with $\varphi' < 0$ or $M'(\tau') = \emptyset$. If $\mu'$ is not linear on $\tau'$, then $\dim \tau' \ge 2$, and over $W$, $V(\tau') \subseteq \operatorname{Supp} D' \cap \operatorname{Supp} G'$. If $\mu'$ is linear on $\tau'$ and $q \in O_{\tau'}$ lies over $W$ and in $\operatorname{Supp} D' \cap \operatorname{Supp} G'$, then $M'(\tau') \ne \emptyset$ and $D' = H'$ near $q$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The cones of $\Sigma^P$ lie in $P_{\mathbb{R}}$, and $N = P_N \oplus \mathbb{Z} E$. So $X_{\Sigma^P}(N) = X_{\Sigma^P}(P_N) \times X_{\{0\}}(\mathbb{Z} E)$, and the second factor is $\mathbb{G}_m$ with the character $b_0 = \chi^{m_0}$, because $\langle E, m_0 \rangle = 1$ and $m_0 \perp P_N$. The map $b_0 \mapsto b_0 / \lambda - 1$ identifies $\mathbb{G}_m$ with $\mathbb{A}^1 \setminus \{-1\}$. Let $\sigma \in \Sigma^P$. Its rays are part of a basis of $N$, so the group that they generate is saturated in $N$, and so in $P_N$. So they are part of a basis of $P_N$, and with $e_\beta$ they are part of a basis of $N'$. So $\Sigma^P \times e_\beta$ is regular. The set $U_P \cap \{b_0 = \lambda\}$ is closed in $U_P$ and isomorphic to $X_{\Sigma^P}(P_N)$. The variety $X_M$ is a sequence of blowups of $\mathbb{A}^4$, so it is quasi-projective, and so are its open subset $U_P$, the closed subset $X_{\Sigma^P}(P_N)$ of $U_P$, and $Y_P = X_{\Sigma^P}(P_N) \times \mathbb{A}^1$. This holds over every field, in particular over $\bar{\mathbb{Q}}$.

Part 2. Write each exponent $m$ of $F$ as $m'_C + k m_0$ with $k = \langle E, m \rangle$. Then the sum of the terms of class $C$ is $\chi^{m'_C} Q_C(b_0)$, and $Q_C(b_0) = b_0^{k_{\min}} q_C(\beta)$ by the definition of $q_C$. This gives $F = b_0^{k_{\min}} \tilde h$, and the formula for $x^\gamma$ is the same computation. Let $\rho$ be a ray of $\Sigma^P$. Then $\langle \rho, m_0 \rangle = 0$, so $\langle \rho, m'_C \rangle = \langle \rho, m \rangle \ge 0$ for each $m$ in the class $C$, because $\rho$ and $m$ lie in the orthants. In the same way $\langle \rho, \gamma' \rangle = g(\rho) \ge 0$. Also $\beta$ and the $q_C(\beta)$ are regular on $\mathbb{A}^1_\beta$. So $\tilde h$ and the generators of $J'$ are regular on $Y_P$.

Part 3. For $v \in P_N$ and $m$ in the class $C$, $\langle v, m \rangle = \langle v, m'_C \rangle$, which is the weight of $\chi^{m'_C} \beta^{e_C}$ at $(v, 0)$. The same holds for $\gamma$ and $\gamma'$. Since $\operatorname{val}$ is the minimum over all exponents and $\operatorname{val}'(v, 0)$ is the minimum over the classes, the two are equal, and so $\mu'(v, 0) = \mu(v)$. The terms of $\tilde h$ of the class $C$ are $\chi^{m'_C} \beta^i$ with $i \ge e_C$, and the coefficient of $\beta^{e_C}$ is $l_C \ne 0$. For $w_\beta \ge 0$ the weight of $\chi^{m'_C} \beta^i$ is at least the weight of $\chi^{m'_C} \beta^{e_C}$, so the valuation of $\tilde h$ is $\operatorname{val}'$. For $w_\beta > 0$ the inequality is strict for $i > e_C$, so the terms of minimal weight are terms $l_C \chi^{m'_C} \beta^{e_C}$, which are terms of $F^\flat$.

Part 4. As in Lemma 12.27.3. By Lemma 12.16.68, part 4, $G' - D'$ is the pullback of $G - D = \operatorname{div}(x^\gamma / F)$. Over $W \subseteq U_P$ the pullback of $b_0$ is a unit, so by part 2, $G' - D'$ is $\operatorname{div}(\chi^{\gamma'}) - \operatorname{div}(\tilde h)$ over $W$. The rays of $\Sigma'$ lie in $\operatorname{Supp}(\Sigma^P \times e_\beta)$, so they have $w_\beta \ge 0$. By Lemma 12.25.3, part 1, and part 3, $\operatorname{div} \tilde h = H' + \sum_\rho \operatorname{val}'(\rho) E_\rho$ and $\operatorname{div} \chi^{\gamma'} = \sum_\rho \langle \rho, \gamma' \rangle E_\rho$. By Lemma 12.16.68, part 1, $G'$ and $D'$ are effective with no common component, and $H'$ has no toric component. This gives the formula.

Part 5. The proof of Lemma 12.27.4, parts 2 to 4, applies, with these changes. The function $\operatorname{val}'$ is the minimum of the weights of the generators $\chi^{m'_C} \beta^{e_C}$ on $\operatorname{Supp} \Sigma'$, and each generator is a monomial of $\tilde h$ up to the factor $l_C$. If a monomial $\chi^{m'_C} \beta^i$ of $\tilde h$ attains $\operatorname{val}'$ at each ray of $\tau'$, then the generator $\chi^{m'_C} \beta^{e_C}$ also attains it, because its weight is at most the weight of the monomial at each ray, as in part 3. This replaces part 1 of Lemma 12.27.4. Part 4 replaces Lemma 12.27.3, and Lemma 12.25.3, part 2, for $\tilde h$ gives $V(\tau') \subseteq H'$ when $M'(\tau') = \emptyset$. $\square$

**Lemma 12.27.9 (mixed cones).** In this setting:

1. $\mu'$ is linear on each cone $\sigma \in \Sigma^P$ (as a cone of $\Sigma^P \times e_\beta$), and on $\operatorname{cone}(e_\beta)$.
2. Let $\tau \in \Sigma_M$ be mixed for $P$, and let $\sigma'$ be a face of $\tau$ with $\sigma' \subseteq P$. Then $\mu'$ is linear on $\sigma' + e_\beta$.
3. Let $\sigma \in \Sigma^P$, and assume that $x^\gamma$ attains $\mu$ at each ray of $\sigma$. Then $\mu'$ is linear on $\sigma + e_\beta$.

Lean: none.

Status: proved here.

*Proof.* Part 1. By Proposition 12.27.7, $\mu$ is linear on $\sigma$, so some generator of $J$ attains $\mu$ at each ray of $\sigma$. By Lemma 12.27.8, part 3, its partner attains $\mu'$ at each ray of $\sigma$. On a cone with one ray, each function is linear.

At the ray $e_\beta$ the weight of $\chi^{\gamma'}$ is 0, and the weight of each generator of $J'$ is $e_C \ge 0$ or 0. So $\mu'(e_\beta) = 0$, and a generator attains $\mu'$ at $e_\beta$ if and only if its weight there is 0.

Part 3. The partner $\chi^{\gamma'}$ attains $\mu'$ at each ray of $\sigma$ by Lemma 12.27.8, part 3, and at $e_\beta$ by the remark above.

Part 2. By Proposition 12.27.7, $\mu$ is linear on $\tau$, so some generator of $J$ attains $\mu$ at each ray of $\tau$. If it is $x^\gamma$, then part 3 applies to $\sigma'$. Let it be $x^m$, with $m$ a vertex of $\Gamma(F)$ in the class $C$. Let $\rho_+$ and $\rho_-$ be rays of $\tau$ with $\langle \rho_+, m_0 \rangle > 0$ and $\langle \rho_-, m_0 \rangle < 0$. Let $m_1 = m + t m_0$ with $t \ne 0$ be an exponent of $F$ in the class $C$. If $t < 0$, then $\langle \rho_+, m_1 \rangle < \langle \rho_+, m \rangle = \mu(\rho_+) \le \operatorname{val}(\rho_+)$, which is false. If $t > 0$, the ray $\rho_-$ gives the same contradiction. So $m$ is the only exponent of $F$ in $C$. Then $Q_C$ is a monomial, $q_C$ is a constant times a power of $1 + \beta$, and $e_C = 0$. So the partner $\chi^{m'_C}$ has the weight 0 at $e_\beta$, and it attains $\mu'$ at each ray of $\sigma'$ by Lemma 12.27.8, part 3. $\square$

**Lemma 12.27.10 (closedness).**

1. In this setting, let $\sigma' \in \Sigma^P$ be a cone that is not a face of a cone of $\Sigma_M$ that is mixed for $P$. Then $S = V(\sigma') \cap U_P \cap \{b_0 = \lambda\}$ is closed in $X_M$.
2. Let $X$ be a topological space, let $O \subseteq X$ be open, let $T \subseteq X$ be closed with $T \subseteq O$, and let $S \subseteq T$ be closed in $O$. Then $S$ is closed in $X$.

Lean: none.

Status: proved here.

*Proof.* Part 2. There is a closed $C \subseteq X$ with $S = O \cap C$. Since $S \subseteq T \subseteq O$, $S = C \cap T$, which is closed.

Part 1. The sets $U_\tau$ with $\tau \in \Sigma_M$ cover $X_M$, so it is sufficient to show that $S \cap U_\tau$ is closed in $U_\tau$. If $\tau$ does not contain $\sigma'$, then $V(\sigma') \cap U_\tau = \emptyset$. Let $\tau \supseteq \sigma'$. If $\tau \subseteq P$, then $U_\tau \subseteq U_P$, $b_0$ is regular on $U_\tau$, and $S \cap U_\tau = V(\sigma') \cap U_\tau \cap \{b_0 = \lambda\}$ is closed. If $\tau \not\subseteq P$, then $\tau$ is not mixed, by the hypothesis. So $\langle \rho, m_0 \rangle \ge 0$ for each ray $\rho$ of $\tau$, or $\le 0$ for each ray. In the first case $b_0$ is regular on $U_\tau$. A point of $U_\tau$ lies in $O_\kappa$ for a face $\kappa$ of $\tau$. If $\kappa \not\subseteq P$, then $\kappa$ has a ray with $\langle \rho, m_0 \rangle > 0$, so $b_0 = 0$ on $O_\kappa$. So $\{b_0 = \lambda\} \cap U_\tau \subseteq U_P$, and $S \cap U_\tau = V(\sigma') \cap U_\tau \cap \{b_0 = \lambda\}$ is closed in $U_\tau$. In the second case use $1 / b_0$ and $1 / \lambda$. $\square$

**Lemma 12.27.11 (the end of Stage β).** In this setting, assume (T2). Let $\Sigma'$ be a fan obtained from $\Sigma^P \times e_\beta$ by star subdivisions at cones $\gamma_1, \gamma_2, \dots$ on which $\mu'$ is not linear, such that $\mu'$ is linear on each cone of $\Sigma'$, and put $Y' = X_{\Sigma'}$.

1. Each $\gamma_i$ has a ray with $w_\beta > 0$. The cones of $\Sigma'$ in $P_{\mathbb{R}} \times 0$ are the cones of $\Sigma^P$. For such a cone $\tau'$ the preimage of $U_{\tau'} \subseteq Y_P$ in $Y'$ is $U_{\tau'}$, and $\beta$ is a unit on $U_{\tau'}$.
2. Let $W$ and $X'$ be as in Lemma 12.27.8, part 4. Let $q$ be a closed point of $Y'$ over $W$ in $\operatorname{Supp} D' \cap \operatorname{Supp} G'$, and let $q \in O_{\tau'}$. (a) If $\tau'$ has a ray with $w_\beta > 0$, then $D'$ is regular at $q$. (b) If $\tau' \subseteq P_{\mathbb{R}} \times 0$, then $X' \to X_M$ is an isomorphism near $q$, and $D'$ is regular at $q$ except when the image $p$ of $q$ in $X_M$ is a bad point of case 1 for a pair $(j', \lambda') \ne (j, \lambda)$, or a bad point of case 2.

Lean: none.

Status: proved here.

*Proof.* Part 1. By Lemma 12.27.9, part 1, $\mu'$ is linear on the cones of $\Sigma^P$. A star subdivision at $\gamma_i$ changes only the cones that contain $\gamma_i$, and its new ray lies in the relative interior of $\gamma_i$. By induction on $i$, the cones of the fan in $P_{\mathbb{R}} \times 0$ are the cones of $\Sigma^P$, and $\gamma_i$, on which $\mu'$ is not linear, is not one of them. So $\gamma_i$ has a ray with $w_\beta > 0$, because all rays have $w_\beta \ge 0$. The preimage of $U_{\tau'}$ in $Y'$ is the toric variety of the cones of $\Sigma'$ that lie in $\tau'$. These cones lie in $P_{\mathbb{R}} \times 0$, so they are the faces of $\tau'$. On $U_{\tau'}$, $\beta$ is a unit because $\langle \rho, \beta \rangle = 0$ for each ray $\rho$ of $\tau'$.

Part 2. The rays of $\Sigma'$ have $w_\beta \ge 0$, so (a) or (b) holds. Since $\mu'$ is linear on $\tau'$, Lemma 12.27.8, part 5, gives $M'(\tau') \ne \emptyset$ and $D' = H'$ near $q$. Suppose that $H'$ is not regular at $q$. In case (a), let $(v, w_\beta)$ be a point of the relative interior of $\tau'$. Then $w_\beta > 0$, and $v \in P \cap \mathbb{R}^4_{\ge 0}$ because the rays of $\Sigma^P$ lie in $P$ and in the orthant. By Lemma 12.25.3, part 6, and Lemma 12.27.8, part 3, $f_{\tau'} = \operatorname{in}_{(v, w_\beta)} \tilde h = \operatorname{in}_{(v, w_\beta)} F^\flat$. By Lemma 12.27.6 this face has a singular zero on $T'$. This contradicts (T2). In case (b), by part 1 the map $Y' \to Y_P$ is an isomorphism over $U_{\tau'}$, so $X' \to X_M$ is an isomorphism near $q$, and the pair at $q$ is the pair of $X_M$ at $p$, because the pair of Lemma 12.16.68 changes only over the centers. By Proposition 12.27.7, part 2, $D'$ is regular at $q$ unless $p$ is a bad point. If $p$ is a bad point of case 1 for $(j, \lambda)$, then $b_0(p) = \lambda$, that is, $\beta(p) = 0$. This is false, because $\beta$ is a unit on $U_{\tau'}$. $\square$

### Patching

**Proposition 12.27.12 (patching).** Let $k$ be a field, let $U$ be a regular quasi-projective variety over $k$ of dimension at most 4, and let $D$ and $G$ be effective divisors on $U$ with no common component. For $l = 1, \dots, s$ let $V_l \subseteq U$ be open and let $K_l \subseteq V_l$ be closed in $U$, such that $V_l \cap K_{l'} = \emptyset$ for $l \ne l'$. For each $l$ let $\Pi_l \colon V'_l \to V_l$ be a sequence of blowups of Lemma 12.16.68 for $(V_l, D|_{V_l}, G|_{V_l})$ whose centers lie over $K_l$. Then there is a sequence of blowups $X \to U$ of Lemma 12.16.68 for $(U, D, G)$ such that, for each $l$, the preimage of $V_l$ is $V'_l$ over $V_l$, with the pair of $\Pi_l$, and $X \to U$ is an isomorphism over $U \setminus (K_1 \cup \dots \cup K_s)$.

Lean: none.

Status: proved here.

The sets $V_l$ can overlap. The sets $K_l$ are disjoint, because $K_l \subseteq V_l$ and $V_l \cap K_{l'} = \emptyset$.

*Proof.* We do $\Pi_1$, then $\Pi_2$, and so on. Let $X_{< l} \to U$ be the composite of $\Pi_1, \dots, \Pi_{l - 1}$ that we have already made. By induction, it is an isomorphism over $U \setminus (K_1 \cup \dots \cup K_{l - 1})$, and this set contains $V_l$. So the preimage $O$ of $V_l$ in $X_{< l}$ is identified with $V_l$, with the same pair. Let $C$ be the first center of $\Pi_l$. It is closed in $O$, and it lies in the preimage $T$ of $K_l$, which is closed in $X_{< l}$ and contained in $O$. By Lemma 12.27.10, part 2, $C$ is closed in $X_{< l}$. The blowup of $X_{< l}$ along $C$ is the blowup of $O$ along $C$, glued with the identity outside $C$. The conditions of Lemma 12.16.68 on a center, and the pair that the lemma attaches, are local on $X_{< l}$, so the blowup continues the sequence of Lemma 12.16.68. The same argument applies to each later center of $\Pi_l$, with $O$ and $T$ replaced by their preimages. At the end, the preimage of $V_l$ is $V'_l$. For $l' \ne l$ the centers of $\Pi_l$ lie over $K_l$, which does not meet $V_{l'}$, so the preimage of $V_{l'}$ does not change. $\square$

### The theorem

**Theorem 12.27.13 (Theorem RT, re-toricization).** Let $k$ be algebraically closed, and assume (T0), (T1'), (T2) and (T3) of Definition 12.27.2. Then there is a finite sequence of blowups $X_N \to \mathbb{A}^4_k$ of Lemma 12.16.68 for $D$ and $G$, with centers that are regular and closed, such that $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that does not lie over $B_{\rm exc}$. If (T1) holds, then $B_{\rm exc} = \emptyset$, and K1 holds for $(\mathbb{A}^4_k, I)$ in the strong form $\mathrm{Princ}_4$.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* Step 1 (Stage M). Proposition 12.27.7 gives $X_M \to \mathbb{A}^4$, a sequence of Lemma 12.16.68.

Step 2 (the fans of Stage β). For each pair $l = (j, \lambda)$ with $\lambda \in \Lambda_j$, use the β-structure for $P = P_j$ and $\lambda$. By Lemma 12.27.8, parts 1 and 2, Theorem 12.25.7 applies to $\Sigma^P \times e_\beta$ and the generators of $J'$. It gives star subdivisions at cones $\gamma_1, \dots, \gamma_t$ on which $\mu'$ is not linear, and a fan $\Sigma'_l$ on which $\mu'$ is linear. Let $\gamma_i$ be one of these cones. By Lemma 12.27.11, part 1, it has a ray with $w_\beta > 0$. So the smallest cone of $\Sigma^P \times e_\beta$ that contains $\gamma_i$ is $\sigma'_i + e_\beta$ for a cone $\sigma'_i \in \Sigma^P$. The function $\mu'$ is not linear on $\sigma'_i + e_\beta$, because it is not linear on the subcone $\gamma_i$. By Lemma 12.27.9, part 1, $\sigma'_i \ne 0$. By Lemma 12.27.9, part 2, $\sigma'_i$ is not a face of a mixed cone. By Lemma 12.27.9, part 3, $x^\gamma$ does not attain $\mu$ at some ray of $\sigma'_i$, so $\sigma'_i$ has a G-side ray. The image of $V(\gamma_i)$ in $Y_P$ lies in $V(\sigma'_i + e_\beta) = V(\sigma'_i) \times \{\beta = 0\}$, and its intersection with $U_P$ is
$$S_i = V(\sigma'_i) \cap U_{P_j} \cap \{b_j = \lambda\}.$$
By Lemma 12.27.10, part 1, $S_i$ is closed in $X_M$. Put $K_l = \bigcup_i S_i$. It is closed in $X_M$, and $K_l \subseteq U_{P_j} \cap \{b_j = \lambda\}$.

Step 3 (disjointness). Let $l = (j, \lambda)$ and let $i \ne j$. We show that $K_l \cap U_{P_i} = \emptyset$. Let $p \in S_{i_0} \cap U_{P_i}$ for one of the sets $S_{i_0}$ of $l$, and let $p \in O_\tau$. Then $\tau \supseteq \sigma'_{i_0}$ because $p \in V(\sigma'_{i_0})$, $\tau \subseteq P_j$ because $p \in U_{P_j}$, and $\tau \subseteq P_i$ because $p \in U_{P_i}$. So $\sigma'_{i_0} \subseteq P_i \cap P_j \cap \mathbb{R}^4_{\ge 0}$, and $\sigma'_{i_0}$ has a ray with $\varphi > 0$. This contradicts (T3). For $l' = (j, \lambda')$ with $\lambda' \ne \lambda$, $K_l \cap K_{l'} = \emptyset$ because $b_j$ takes the value $\lambda$ on $K_l$ and $\lambda'$ on $K_{l'}$.

Step 4 (patching). Put $V_l = U_{P_j} \setminus \bigcup_{l' \ne l} K_{l'}$. It is open, and by step 3 it contains $K_l$. Let $\Pi_l$ be the sequence of the blowups of the preimages of $V_l$ along the sets $V(\gamma_i)$, $i = 1, \dots, t$. By induction on $i$, Lemma 12.27.8, part 4, applies to $W = V_l$ after $i$ blowups. So by Lemma 12.27.8, part 5, each center is irreducible (or empty, and then we omit it), regular, of codimension $\dim \gamma_i \ge 2$, and contained in the intersection of the supports of the pair. So $\Pi_l$ is a sequence of Lemma 12.16.68 for $V_l$, and its centers lie over $S_i \subseteq K_l$ by step 2. Proposition 12.27.12, applied to $U = X_M$ with its pair, gives $X_N \to X_M$. The composite $X_N \to \mathbb{A}^4$ is a sequence of Lemma 12.16.68.

Step 5 (the end). Let $q$ be a closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that does not lie over $B_{\rm exc}$, and let $p$ be its image in $X_M$.

(i) Let $p \in K_l$, with $l = (j, \lambda)$. Over $V_l$, $X_N$ is $Y'_l = X_{\Sigma'_l}$, and $q \in O_{\tau'}$ for a cone $\tau' \in \Sigma'_l$. The image of $q$ in $Y_P$ has $\beta = 0$, because $b_j(p) = \lambda$. If $\tau' \subseteq P_{\mathbb{R}} \times 0$, then $q \in U_{\tau'}$, where $\beta$ is a unit by Lemma 12.27.11, part 1, which is false. So $\tau'$ has a ray with $w_\beta > 0$, and $D_N$ is regular at $q$ by Lemma 12.27.11, part 2 (a).

(ii) Let $p$ lie in no $K_l$. Then $X_N \to X_M$ is an isomorphism near $p$, and the pair at $q$ is the pair of $X_M$ at $p$. So $p \in \operatorname{Supp} D_M \cap \operatorname{Supp} G_M$, and by Proposition 12.27.7, part 2, $D_M$ is regular at $p$ unless $p$ is a bad point. A bad point of case 2 lies over $B_{\rm exc}$, which we excluded. Let $p$ be a bad point of case 1: $p \in O_\tau$ with $\tau \subseteq P_j$ and $b_j(p) = \lambda \in \Lambda_j$. Put $l = (j, \lambda)$. Then $p \in U_{P_j}$ and $p$ lies in no $K_{l'}$, so $p \in V_l$. As a point of $Y_P$, $p$ lies in $O_\tau \times \{\beta = 0\} = O_{\tau + e_\beta}$. We show that $\tau + e_\beta$ is a cone of $\Sigma'_l$. If it is not, let $\gamma_i$ be the first center that is contained in $\tau + e_\beta$. Before this subdivision $\tau + e_\beta$ is a cone of the fan, so $\gamma_i$ is a face of $\tau + e_\beta$, and it has a ray with $w_\beta > 0$. So $\gamma_i = \sigma'' + e_\beta$ with $\sigma''$ a face of $\tau$, and $\sigma'_i = \sigma''$. Then $p \in O_\tau \subseteq V(\sigma'')$, $p \in U_{P_j}$ and $b_j(p) = \lambda$, so $p \in S_i \subseteq K_l$, which is false. So $\tau + e_\beta \in \Sigma'_l$. As in Lemma 12.27.11, part 1, $Y'_l \to Y_P$ is an isomorphism over $U_{\tau + e_\beta}$, so $q \in O_{\tau + e_\beta}$ in $Y'_l$. This cone has the ray $e_\beta$, and $D_N$ is regular at $q$ by Lemma 12.27.11, part 2 (a).

Let $\xi$ be a point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that is not closed and does not lie over $B_{\rm exc}$. The points of the closure of $\xi$ that do not lie over $B_{\rm exc}$ form a nonempty open subset of the closure, and this subset contains a closed point $q$. The point $q$ lies in $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$, so $\mathcal{O}_{D_N, q}$ is regular, and its localization $\mathcal{O}_{D_N, \xi}$ is regular [Mat, Theorem 19.3].

Step 6. If (T1) holds, no face is exceptional, so $B_{\rm exc} = \emptyset$, and $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. Lemma 12.16.68, part 5, gives the conclusion of Theorem 12.16.14 for $(\mathbb{A}^4_k, I)$, that is, the strong form. $\square$

**Remark 12.27.14 (the role of (T3)).** We use (T3) only in step 3 of the proof of Theorem 12.27.13. It makes the sets $K_l$ for different directions disjoint, so that the Stage β sequences do not meet. If (T3) fails, a center of Stage β for $P_i$ can lie in $P_i \cap P_j$, where the flat form for $P_j$ is also needed. Then one would need a joint re-toricization of rank 2 along $P_i \cap P_j$. We do not do this here. Proposition 12.27.15, part 3, gives an example where (T3) fails.

### Several faces and the characteristic

**Proposition 12.27.15 (several degenerate faces).** Assume (T0).

1. Faces $c \chi^n \prod_l (b_j - \lambda_l)^{e_l}$ with several roots $\lambda_l$ in the same direction need no extra hypothesis: in Theorem 12.27.13 the sets $K_{j, \lambda}$ for different $\lambda$ lie in different level sets of $b_j$.
2. Faces in different directions $m_{0, i} \ne \pm m_{0, j}$ need (T3), which is a condition only on $P_i \cap P_j \cap \mathbb{R}^4_{\ge 0}$. It holds if this set is $\{0\}$, or if $g \le \operatorname{val}$ on it.
3. Let $F = z^p + (w^2 - y^3 - x^6)^2 + w^5$ and $x^\gamma = x^a y^b$, with $p \ge 7$. The faces $(w^2 - y^3)^2$ and $(w^2 - x^6)^2 = (w - x^3)^2 (w + x^3)^2$ need the directions $m_{0,1} = (0, -3, 2, 0)$ and $m_{0,2} = (-3, 0, 1, 0)$ in (T1'). For these two directions (T3) fails, for all $a$ and $b$. If $a + 2b > 12$, then $\varphi > 0$ also at the weights of $P_1 \cap P_2$ where the face is $(w^2 - y^3 - x^6)^2$. (T1') also fails for this $F$.

Lean: none.

Status: proved here.

*Proof.* Parts 1 and 2 are step 3 of the proof of Theorem 12.27.13 and the definition of (T3).

Part 3. The exponents of $F$ are $(0, 0, 0, p)$, the six exponents of $(w^2 - y^3 - x^6)^2$, and $(0, 0, 5, 0)$. For $v = (v_x, 2k, 3k, v_z)$ with $k > 0$ and $v_x > k$ and $p v_z > 12 k$, the terms $w^4$, $w^2 y^3$ and $y^6$ have the weight $12 k$, and the other terms have a larger weight. So the face is $(w^2 - y^3)^2$. Its singular zeros on the torus fill the set $\{w^2 = y^3\} = \{b_1 = 1\}$, with $b_1 = w^2 / y^3$. In the same way, for $v = (k, v_y, 3k, v_z)$ with $v_y > 2k$ and large $v_z$, the face is $(w^2 - x^6)^2$, with the singular zeros $\{w / x^3 = \pm 1\}$. So (T1') needs these two directions. The set $P_1 \cap P_2 \cap \mathbb{R}^4_{\ge 0}$ consists of the weights $v = (k, 2k, 3k, v_z)$ with $k, v_z \ge 0$, and $g(v) = (a + 2b) k$. For $k > 0$ and $v_z = 0$, $\operatorname{val}(v) = 0$, the weight of $z^p$, so $\varphi(v) > 0$, and (T3) fails. For $k > 0$ and $p v_z \ge 12 k$, the six terms of $(w^2 - y^3 - x^6)^2$ have the weight $12 k$, $w^5$ has $15 k$, and $z^p$ has $p v_z \ge 12 k$. So $\operatorname{val}(v) = 12 k$, and $\varphi(v) > 0$ if $a + 2b > 12$. For $p v_z > 12 k$ the face is $(w^2 - y^3 - x^6)^2$. Its singular zeros on the torus fill the hypersurface $\{w^2 = y^3 + x^6\}$, which is irreducible. If it lay in a finite union of sets $\{b_j = \lambda\}$, it would be equal to one of them, and $w^2 - y^3 - x^6$ would be a unit of $k[M]$ times a binomial, which is false. The weight $v$ lies in the interior of the orthant, and $\mu$ is not linear there: at $e_x$, $e_y$ and $e_w$ the generator $z^p$ is the only one with the weight 0 at all three, and its weight at $e_z$ is $p > 0 = \mu(e_z)$, because $x^a y^b$ has the weight 0 at $e_z$. So (T1') fails at $v$. $\square$

So the instance of part 3 does not separate the two gaps: the failure of (T3) and the trinomial face occur at the same weights.

**Lemma 12.27.16 (affine independence).** Let $k$ be a field of characteristic $p \ge 0$, and let $f = \sum_{i=0}^{s} c_i \chi^{n_i} \in k[M]$ with $c_i \ne 0$ and $s \ge 1$. Assume that the images of the vectors $n_i - n_0$, $i = 1, \dots, s$, in $\mathbb{F}_p^4$ are linearly independent (over $\mathbb{Q}$ if $p = 0$). Then $f$ has no singular zero on the torus.

Lean: none.

Status: proved here.

*Proof.* For $a \in \mathbb{Z}^4$ let $\theta_a = \sum_l a_l x_l \partial / \partial x_l$, a toric derivation. Then $\theta_a f = \sum_i c_i \langle a, n_i \rangle \chi^{n_i}$. On the torus the $x_l$ are units, so $f$ has a singular zero $z$ on the torus if and only if $f(z) = 0$ and $\theta_a f(z) = 0$ for all $a$. Put $y_i = c_i \chi^{n_i}(z) \ne 0$. Then $\sum_i y_i = 0$ and $\sum_i y_i n_i = 0$ in $k^4$, where we map $\mathbb{Z} \to k$. So $\sum_{i \ge 1} y_i (n_i - n_0) = 0$ in $k^4$. By the hypothesis, the $s \times 4$ matrix of the vectors $n_i - n_0$ has an $s \times s$ minor that is not 0 in $\mathbb{F}_p$. This minor is not 0 in $k \supseteq \mathbb{F}_p$, so the images of the vectors in $k^4$ are linearly independent over $k$. So all $y_i$ with $i \ge 1$ are 0, which is false. $\square$

**Corollary 12.27.17 (binomials).** Let $k$ be algebraically closed of characteristic $p \ge 0$, and let $f = c_1 \chi^{n_1} + c_2 \chi^{n_2}$ with $c_1, c_2 \ne 0$ and $n_1 \ne n_2$. Then $f$ has a singular zero on the torus if and only if $p > 0$ and $n_1 - n_2 \in p M$. Then $f$ is a monomial times the $p$-th power of a binomial.

Lean: none.

Status: proved here.

*Proof.* If $n_1 - n_2 \notin pM$, then its image in $\mathbb{F}_p^4$ is not 0, and Lemma 12.27.16 applies. If $n_1 - n_2 = p m$, then $m \ne 0$, and $f = \chi^{n_2} (c'_1 \chi^m + c'_2)^p$ with $c'^p_i = c_i$. The binomial $c'_1 \chi^m + c'_2$ has zeros on the torus, because $m \ne 0$, and at each of them all the partial derivatives of $f$ vanish. $\square$

### Case (S)

In this part, $k$ is algebraically closed of characteristic $p \ge 7$, we use the coordinates $x, y, w, z$, and
$$F = z^p + g_0, \qquad g_0 = (w^2 - y^3)^2 + w^5, \qquad x^\gamma = x^a y^b, \quad a \ge 1, \ b \ge 0.$$
Put $w_0 = -4/5$ and $z_1 = -256/3125$. Then $z_1 \in \mathbb{F}_p$ and $z_1^p = z_1 = -g_0(0, w_0)$. Put $L_1 = \{y = w = z = 0\}$ and $L_2 = \{y = 0, \ w = w_0, \ z = z_1\}$, two lines in $\mathbb{A}^4$. The vertices of $\Gamma(F)$ are $z^p$, $w^4$ and $y^6$, so $J = (x^a y^b, z^p, w^4, y^6)$. Put $m_0 = (0, -3, 2, 0)$, so that $b_0 = w^2 / y^3$, and $P = m_0^\perp$.

**Lemma 12.27.18 (the faces of $F$).**

1. $\operatorname{Sing} V(F) = L_1 \cup L_2$.
2. Let $v \in P \cap \mathbb{R}^4_{\ge 0}$, so that $v = (v_x, 2k, 3k, v_z)$ with $k, v_x, v_z \ge 0$. For $k > 0$ the face $\operatorname{in}_v F$ is $(w^2 - y^3)^2$, $(w^2 - y^3)^2 + z^p$ or $z^p$. For $k = 0$ it is $g_0$ or $F$. Only $(w^2 - y^3)^2$ has singular zeros on the torus, and they lie in $\{b_0 = 1\}$.
3. Let $v \in \mathbb{R}^4_{\ge 0} \setminus P$. Then $\operatorname{in}_v F$ is a monomial, $z^p + w^4$, $z^p + y^6$, $w^4 + w^5$ or $z^p + w^4 + w^5$. Only the last one has singular zeros on the torus. It occurs if and only if $v_w = v_z = 0 < v_y$, that is, $v$ lies in the relative interior of $\operatorname{cone}(e_y)$ or of $\operatorname{cone}(e_x, e_y)$.
4. (T1') holds with $r = 1$, $m_{0,1} = m_0$ and $\Lambda_1 = \{1\}$. The exceptional faces are $\operatorname{cone}(e_y)$ and $\operatorname{cone}(e_x, e_y)$, and $B_{\rm exc} = L_2$.

Lean: none.

Status: proved here.

*Proof.* Part 1. This is Example 12.16.30, part 1, times the line of $x$: $\partial_x F = \partial_z F = 0$, and the common zeros of $\partial_y g_0 = -6 y^2 (w^2 - y^3)$ and $\partial_w g_0 = 4 w (w^2 - y^3) + 5 w^4$ have $y = 0$ and $w \in \{0, w_0\}$. Then $F = 0$ gives $z = 0$ or $z^p = z_1^p$, that is, $z = z_1$.

Part 2. At $v$ the weights are $p v_z$ for $z^p$, $12 k$ for $w^4$, $w^2 y^3$ and $y^6$, and $15 k$ for $w^5$. This gives the list. The face $(w^2 - y^3)^2 + z^p$ has $\partial_z = 0$, and its other derivatives vanish on the torus only where $w^2 = y^3$, where the face is $z^p \ne 0$. The faces $g_0$ and $F$ have no singular zero on the torus, because the critical points of $g_0$ lie in $\{y = 0\}$, by the computation of part 1. The singular zeros of $(w^2 - y^3)^2$ are the points with $w^2 = y^3$, that is, $b_0 = 1$.

Part 3. The weights are $p v_z$, $4 v_w$, $2 v_w + 3 v_y$, $6 v_y$ and $5 v_w$. Since $v \notin P$, $4 v_w \ne 6 v_y$. So $w^2 y^3$, whose weight is the mean of the weights of $w^4$ and $y^6$, is not in the face, and $w^4$ and $y^6$ are not both in it. If $w^5$ is in the face, then $5 v_w \le 4 v_w$, so $v_w = 0$, and $w^4$ is in the face too. This gives the list. The face $z^p + w^4$ has $\partial_w = 4 w^3 \ne 0$ on the torus, $z^p + y^6$ has $\partial_y = 6 y^5 \ne 0$, and $w^4 + w^5$ is 0 only at $w = -1$, where $\partial_w = w^3 (4 + 5 w) = 1 \ne 0$. The face $z^p + w^4 + w^5$ is the face of Example 12.27.1. It contains $z^p$, $w^4$ and $w^5$, and not $y^6$, if and only if $v_z = v_w = 0 < v_y$.

Part 4. By parts 2 and 3, the singular zeros of the faces at $v \in P$ lie in $\{b_0 = 1\}$, and the other singular zeros come from weights in the relative interiors of $\operatorname{cone}(e_y)$ and $\operatorname{cone}(e_x, e_y)$. On these two cones $\mu$ is linear, because $z^p$ has the weight 0 at $e_x$ and $e_y$, and each generator has a weight at least 0. So (T1') holds. The orbits of the two cones are $\{y = 0, \ w z \ne 0\}$ with $x \ne 0$ or $x = 0$. On $L_1$, $w = 0$, and $L_2 \subseteq \{y = 0, \ wz \ne 0\}$. So $B_{\rm exc}$ is the closure of $L_2$, which is $L_2$. $\square$

**Lemma 12.27.19 (the β-structure for (S)).** Take $E = (0, 1, 2, 1)$ and $\lambda = 1$, and put $u = y^2 / w$ and $t = z / y$.

1. $\langle E, m_0 \rangle = 1$, and $x, u, t$ is a basis of $E^\perp$. The determinant of $x, u, t, b_0$ in the basis $x, y, w, z$ is $-1$. Also $y = u^2 b_0$, $w = u^3 b_0^2$ and $z = t u^2 b_0$.
2. $F = b_0^6 u^{12} h_S$ with $h_S = \beta^2 + u^{2p - 12} t^p (1 + \beta)^{p - 6} + u^3 (1 + \beta)^4$, so $k_{\min} = 6$, $\tilde h = u^{12} h_S$, and
$$F^\flat = u^{12} \beta^2 + u^{2p} t^p + u^{15}, \qquad \chi^{\gamma'} = x^a u^{2b}, \qquad J' = (x^a u^{2b}, \ u^{12} \beta^2, \ u^{2p} t^p, \ u^{15}).$$
3. (T2) holds. (T3) holds, because $r = 1$.
4. Each center of Stage M of Theorem 12.27.13 maps into $L_1 \cap Z$, and each center of Stage β maps into $Z \cap \{w z = 0\}$.

Lean: none.

Status: proved here.

*Proof.* Part 1. In the basis $x, y, w, z$ the exponents are $u = (0, 2, -1, 0)$, $t = (0, -1, 0, 1)$ and $m_0 = (0, -3, 2, 0)$, and $\langle E, u \rangle = \langle E, t \rangle = 0$, $\langle E, m_0 \rangle = -3 + 4 = 1$. The determinant of $e_x, u, t, m_0$ is the $3 \times 3$ determinant of the $y, w, z$ entries of $u, t, m_0$, which is $-1$. So these four vectors form a basis of $M$, and $x, u, t$ is a basis of $E^\perp$. The formulas follow: $u^2 b_0 = y^4 w^{-2} \cdot w^2 y^{-3} = y$, then $w = y^2 / u = u^3 b_0^2$ and $z = t y$.

Part 2. By part 1, $z^p = u^{2p} t^p b_0^p$, $w^4 = u^{12} b_0^8$, $w^2 y^3 = u^{12} b_0^7$, $y^6 = u^{12} b_0^6$ and $w^5 = u^{15} b_0^{10}$. So $(w^2 - y^3)^2 = u^{12} b_0^6 (b_0 - 1)^2$, and with $b_0 = 1 + \beta$ the formula for $F$ follows. The classes are $\{w^4, w^2 y^3, y^6\}$ with $e_C = 2$, $\{z^p\}$ and $\{w^5\}$ with $e_C = 0$, and $l_C = 1$ for each class. Also $\langle E, \gamma \rangle = b$, so $\gamma' = (a, b, 0, 0) - b (0, -3, 2, 0) = (a, 4b, -2b, 0)$, which is $x^a u^{2b}$.

Part 3. In the coordinates $x, \beta, u, t$ the exponents of $F^\flat$ are $(0, 2, 12, 0)$, $(0, 0, 2p, p)$ and $(0, 0, 15, 0)$. Modulo $p$ the differences from the first are $(0, -2, -12, 0)$ and $(0, -2, 3, 0)$. Their minor in the entries of $\beta$ and $u$ is $(-2)(3) - (-12)(-2) = -30$, which is not 0 in $\mathbb{F}_p$ for $p \ge 7$. So the three exponents are affinely independent modulo $p$, and so is each subset. Each face of $F^\flat$ is the sum of the terms of a subset, so it has no singular zero on the torus, by Lemma 12.27.16.

Part 4. By Lemma 12.27.5 with the pure powers $z^p$, $w^4$ and $y^6$, each Stage M center maps into $\{z = 0\} \cap \{w = 0\} \cap \{y = 0\} = L_1$. By Lemma 12.16.68, part 3, it also maps into $Z$. For Stage β, by step 2 of the proof of Theorem 12.27.13, a center maps into $V(\sigma')$ for a cone $\sigma' \ne 0$ of $\Sigma_M^P$ that is not a face of a mixed cone, and with $\mu'$ not linear on $\sigma' + e_\beta$. The rays of $\sigma'$ are $(v_x, 2k, 3k, v_z)$. If a ray has $k > 0$, the image lies in $\{w = 0\}$, as in the proof of Lemma 12.27.5. If a ray has $v_z > 0$, the image lies in $\{z = 0\}$. Otherwise $\sigma' = \operatorname{cone}(e_x)$. The generator $u^{2p} t^p$ of $J'$ has the weight 0 at $e_x$ and at $e_\beta$, so $\mu'$ is linear on $\operatorname{cone}(e_x) + e_\beta$, and this case does not occur. $\square$

The face $z^p + w^4 + w^5$ is not a binomial power, so (T1) fails, and Theorem 12.27.13 leaves the points over $B_{\rm exc} = L_2$. We treat them with a second toric structure, in which $L_2$ is the line $\{y = w' = z' = 0\}$. Put $w' = w - w_0$ and $z' = z - z_1$. In characteristic $p$, $z^p = z_1^p + z'^p$, and the Taylor expansion of $g_0$ at $(0, w_0)$ gives
$$F_2 := F = z'^p + c_2 (w'^2 + y^3) + c_3 w'^3 + c_4 w'^4 + w'^5 + \tfrac{16}{5} w' y^3 - 2 w'^2 y^3 + y^6,$$
with $c_2 = -32/25$, $c_3 = 16/5$ and $c_4 = -3$. Here $c_2 = 6 w_0^2 + 10 w_0^3$, $c_3 = 4 w_0 + 10 w_0^2$ and $c_4 = 1 + 5 w_0$ are the Taylor coefficients of $w^4 + w^5$, the coefficient of $y^3$ is $-2 w_0^2 = c_2$, and the constant term is $z_1^p + w_0^4 + w_0^5 = 0$. In the coordinates $x, y, w', z'$ the vertices of $\Gamma(F_2)$ are $z'^p$, $w'^2$ and $y^3$, so $J_2 = (x^a y^b, z'^p, w'^2, y^3)$. The automorphism $(x, y, w, z) \mapsto (x, y, w', z')$ of $\mathbb{A}^4$ fixes $x$ and $y$, so it does not change $x^a y^b$.

**Lemma 12.27.20 (the faces of $F_2$).** Use the coordinates $x, y, w', z'$ and $v = (v_x, v_y, v_{w'}, v_{z'}) \in \mathbb{R}^4_{\ge 0}$.

1. If $v_y, v_{w'}, v_{z'} > 0$, then $\operatorname{in}_v F_2$ is the sum of some of $z'^p$, $c_2 w'^2$ and $c_2 y^3$, and it has no singular zero on the torus.
2. If exactly one of $v_y, v_{w'}, v_{z'}$ is 0, the face is $c_2 y^3 + y^6$, $c_2 w'^2 + c_3 w'^3 + c_4 w'^4 + w'^5$ or $z'^p$. None has a singular zero on the torus.
3. If $v_y = v_{w'} = 0 < v_{z'}$, the face is $g_0 - g_0(0, w_0)$, with no singular zero on the torus.
4. If $v_{w'} = v_{z'} = 0 < v_y$, the face is $z'^p + g_0(0, w) - g_0(0, w_0)$. Its singular zeros on the torus are the points with $w = 0$ and $z = 0$, and they have $y \ne 0$. The singular points of $V(F)$ in the orbits of $\operatorname{cone}(e_y)$ and $\operatorname{cone}(e_x, e_y)$ lie on $L_1$.
5. If $v_y = v_{z'} = 0 < v_{w'}$, the face is $z'^p + c_2 y^3 + y^6$. Its singular zeros on the torus are the points with $y^3 = 16/25$ and $z'^p = 256/625$. The orbits of $\operatorname{cone}(e_{w'})$ and $\operatorname{cone}(e_x, e_{w'})$ contain no singular point of $V(F)$, because they lie in $\{y \ne 0\}$.
6. If $v_y = v_{w'} = v_{z'} = 0$, the face is $F_2$, with no singular zero on the torus.

So (T0) and (T1') hold for $F_2$ and $x^a y^b$ with $r = 0$. The exceptional faces are $\operatorname{cone}(e_y)$, $\operatorname{cone}(e_x, e_y)$, $\operatorname{cone}(e_{w'})$ and $\operatorname{cone}(e_x, e_{w'})$, and $B_{\rm exc} = L_1$. Each center of Theorem 12.27.13 for $F_2$ maps into $Z \cap L_2$.

Lean: none.

Status: proved here.

*Proof.* The variable $x$ does not occur in $F_2$, so the face depends only on $v_y$, $v_{w'}$ and $v_{z'}$.

Part 1. Each term of $F_2$ other than $z'^p$, $w'^2$ and $y^3$ is divisible by $w'^3$, $w' y^3$ or $y^6$, so its weight is larger than the weight of $w'^2$ or of $y^3$. The exponents $(0, 0, 0, p)$, $(0, 0, 2, 0)$ and $(0, 3, 0, 0)$ have the differences $(0, 0, 2, -p)$ and $(0, 3, 0, -p)$ from the first, which are $(0, 0, 2, 0)$ and $(0, 3, 0, 0)$ modulo $p$, and are independent because $p \ne 2, 3$. Lemma 12.27.16 applies to each subset.

Part 2. The faces are the sums of the terms without $w'$ and $z'$, without $y$ and $z'$, and without $y$ and $w'$ (only $z'^p$). The derivative of $c_2 y^3 + y^6$ is $3 y^2 (c_2 + 2 y^3)$, which vanishes on the torus only at $y^3 = 16/25$, where the face is $-512/625 + 256/625 \ne 0$. The second face is $h(w) - h(w_0)$ with $h(w) = w^4 + w^5$ and $w = w_0 + w'$. Its derivative is $w^3 (4 + 5 w)$, which vanishes for $w' \ne 0$ only at $w = 0$, where the face is $-h(w_0) = -256/3125 \ne 0$.

Part 3. The face is the sum of the terms without $z'$, that is, $g_0(y, w) - g_0(0, w_0)$. The critical points of $g_0$ lie in $\{y = 0\}$ (Lemma 12.27.18, part 1).

Part 4. The face is the sum of the terms without $y$, that is, $z'^p + h(w) - h(w_0)$. Its singular zeros on the torus have $w' \ne 0$ and $h'(w) = 0$, so $w = 0$, and then $z'^p = h(w_0) = -z_1^p$, so $z^p = z_1^p + z'^p = 0$ and $z = 0$. These are torus points, so $y \ne 0$. The orbits of the two cones lie in $\{y = 0, \ w' \ne 0, \ z' \ne 0\}$, and the singular points of $V(F)$ there are the points of $(L_1 \cup L_2) \setminus \{w' = 0\} = L_1$, because $w_0 \ne 0$ and $z_1 \ne 0$.

Part 5. The face is the sum of the terms without $w'$. Its derivative in $y$ vanishes on the torus only at $y^3 = 16/25$, where $c_2 y^3 + y^6 = -256/625$, so $z'^p = 256/625$. The orbits lie in $\{y \ne 0\}$, and $\operatorname{Sing} V(F) \subseteq \{y = 0\}$.

Part 6. The singular zeros of $F_2$ are the singular points of $V(F)$, which lie in $\{y = 0\}$.

On the four exceptional faces $\mu$ is linear, because $z'^p$ has the weight 0 at $e_x$, $e_y$ and $e_{w'}$. By parts 4 and 5, $B_{\rm exc}$ is the closure of $L_1$, which is $L_1$. Since $r = 0$, there is no Stage β, and by Lemma 12.27.5 with the pure powers $z'^p$, $w'^2$ and $y^3$, each center maps into $\{y = w' = z' = 0\} = L_2$, and into $Z$ by Lemma 12.16.68, part 3. $\square$

**Theorem 12.27.21 (case (S)).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a \ge 1$ and $b \ge 0$, let $F = z^p + (w^2 - y^3)^2 + w^5$, and let $I = (F, x^a y^b)$ on $\mathbb{A}^4_k$. There is a finite sequence of blowups of $\mathbb{A}^4_k$ of Lemma 12.16.68 for $D := \operatorname{div} F$ and $G := aX + bY$, such that $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. So K1 holds for $(\mathbb{A}^4_k, I)$ in the strong form $\mathrm{Princ}_4$.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* Procedure 1 is the sequence of Theorem 12.27.13 for $F$ and $x^a y^b$ in the coordinates $x, y, w, z$, with the data of Lemma 12.27.18, part 4. Its hypotheses hold by Lemmas 12.27.18 and 12.27.19. Procedure 2 is the sequence of Theorem 12.27.13 for $F_2$ and $x^a y^b$ in the coordinates $x, y, w', z'$, with $r = 0$. Its hypotheses hold by Lemma 12.27.20. For $b = 0$, $Y$ is on neither side, and nothing in Lemmas 12.27.3 to 12.27.11 uses $b \ge 1$.

Put $K_1 = Z \cap \{w z = 0\}$, $V_1 = \mathbb{A}^4 \setminus L_2$, $K_2 = Z \cap L_2$ and $V_2 = \{w z \ne 0\}$. Since $w_0 \ne 0$ and $z_1 \ne 0$, $L_2 \subseteq \{w z \ne 0\}$. So $K_1 \subseteq V_1$, $K_2 \subseteq V_2$, $V_1 \cap K_2 = \emptyset$, $V_2 \cap K_1 = \emptyset$, and $V_1 \cup V_2 = \mathbb{A}^4$. By Lemma 12.27.19, part 4, the centers of procedure 1 lie over $K_1$, and by Lemma 12.27.20 the centers of procedure 2 lie over $K_2$. The restriction of procedure $l$ over $V_l$ is a sequence of Lemma 12.16.68 for $V_l$, because the conditions are local (we omit the centers that do not meet the preimage of $V_l$). Proposition 12.27.12 gives a sequence $X_N \to \mathbb{A}^4$.

Let $q$ be a point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$, and let $l$ be an index such that the image of $q$ lies in $V_l$. Over $V_l$, $X_N$ with its pair is the output of procedure $l$ over $V_l$. By Theorem 12.27.13, $D_N$ is regular at $q$ unless $q$ lies over $B_{\rm exc}$ of procedure $l$. This set is $L_2$ for $l = 1$ (Lemma 12.27.18, part 4) and $L_1 \subseteq \{w z = 0\}$ for $l = 2$ (Lemma 12.27.20). Neither meets $V_l$. So $D_N$ is regular at $q$. Lemma 12.16.68, part 5, gives the strong form. $\square$

**Corollary 12.27.22 (Example 12.16.30 in the strong form).** Let $k$ be a field of characteristic $p \ge 7$, let $g_0 = (w^2 - y^3)^2 + w^5$, let $c, q \in k[x, y, w]$, and let $a, b \ge 1$. Then K1 holds in the strong form for the ideal $(z^p + g_0 + c^p + x^a y^b q, \ x^a y^b)$. In particular this holds for every $b$ in Example 12.16.30, part 2, and in Example 12.16.44.

Lean: none.

Status: proved here, given Theorem 12.27.21.

*Proof.* The ideal is equal to $(z^p + g_0 + c^p, x^a y^b)$. The automorphism $z \mapsto z - c$ of $\mathbb{A}^4_k$ fixes $x$ and $y$, and it maps $z^p + c^p$ to $(z - c)^p + c^p = z^p$. So we can assume $c = q = 0$. All the centers of the proof of Theorem 12.27.21 are defined over $\mathbb{F}_p$: procedure 1 uses orbit closures for the toric structures of $x, y, w, z$ and of $x, \beta, u, t$, with $\lambda = 1$, and procedure 2 uses the coordinates $w' = w + 4/5$ and $z' = z - z_1$ with $z_1 = -256/3125 \in \mathbb{F}_p$. These centers are orbit closures, so they are geometrically irreducible. So the same centers define a sequence of Lemma 12.16.68 over $k$, and its base change to an algebraic closure $\bar k$ is the sequence of Theorem 12.27.21, because blowups commute with flat base change [Stacks, Tag 0805]. Let $\xi$ be a point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ over $k$, and let $\xi'$ be a point over $\xi$. The map $\mathcal{O}_{D_N, \xi} \to \mathcal{O}_{D_N \otimes \bar k, \xi'}$ is flat and local, and the target is regular, so the source is regular [Mat, Theorem 23.7]. Lemma 12.16.68, part 5, gives the strong form. This proof works over every field of characteristic $p \ge 7$, and in particular over the perfect fields of Example 12.16.30. $\square$

**Corollary 12.27.23 (the pairs $(z^p + g_0, x^a)$).** Let $k$ be algebraically closed of characteristic $p \ge 7$, and let $a \ge 1$. Then K1 holds in the strong form $\mathrm{Princ}_4$ for $(\mathbb{A}^4_k, (z^p + g_0, x^a))$. In particular, the strong form holds in Theorem 12.16.58 ($p = 7$, $a = 2$), and the pairs $(z^p + g_0, x^2)$ with $p > 7$ and $(z^p + g_0, x^a)$ with $a \ge 3$ are settled.

Lean: none.

Status: proved here, given Theorem 12.27.21.

*Proof.* Theorem 12.27.21 with $b = 0$. $\square$

**Corollary 12.27.24 (a second proof of Theorem 12.25.18).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a, b \ge 1$, and let $F_R = z^p + (w^2 - y^3)^2 + x w^5$. Then (T0), (T1), (T2) and (T3) hold for $F_R$ and $x^a y^b$, with $r = 1$, $m_{0,1} = (0, -3, 2, 0)$ and $\Lambda_1 = \{1\}$. So Theorem 12.27.13 gives the strong form of K1 for $(\mathbb{A}^4_k, (F_R, x^a y^b))$. This is a second proof of Theorem 12.25.18.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* A face of $F_R$ that contains $x w^5$ has the derivative $x \partial_x = x w^5 \ne 0$ on the torus. A face that does not contain $x w^5$ is the face of $z^p + (w^2 - y^3)^2$ at the same weight. As in the proof of Lemma 12.27.18, parts 2 and 3, the only such face with singular zeros on the torus is $(w^2 - y^3)^2$, with $v \in P$ and the zeros in $\{b_0 = 1\}$. So (T1) holds. As in Lemma 12.27.19, $x w^5 = x u^{15} b_0^{10}$, so $F^\flat = u^{12} \beta^2 + u^{2p} t^p + x u^{15}$, with the exponents $(0, 2, 12, 0)$, $(0, 0, 2p, p)$ and $(1, 0, 15, 0)$ in $x, \beta, u, t$. The differences from the first are $(0, -2, -12, 0)$ and $(1, -2, 3, 0)$ modulo $p$. The first has the $x$-entry 0 and is not 0 modulo $p$, and the second has the $x$-entry 1. So they are linearly independent modulo $p$, and so is each subset of the exponents. So (T2) holds by Lemma 12.27.16. (T3) is empty. $\square$

### The limits of the method

**Remark 12.27.25 (where the characteristic enters).** In Theorem 12.27.13 the characteristic enters only through (T1') and (T2). Lemma 12.16.68, Theorem 12.16.14 and Theorem 12.25.7 hold in every characteristic. Both (T1') and (T2) are finite checks on the faces of $\Gamma(F)$ and of the $F^\flat_{j, \lambda}$. In case (S) we use $p \ge 7$ so that $2, 3, 5$ and $30$ are units, and so that the singular locus is $L_1 \cup L_2$.

**Proposition 12.27.26 (large $p$).** Let $A_1, \dots, A_s \subseteq \mathbb{Z}^4$ be finite sets, each affinely independent over $\mathbb{Q}$. Then there is a finite set $B$ of primes with this property. Let $p \notin B$, let $k$ have the characteristic $p$, and let $F^\flat = F^\flat_{j, \lambda}$ be such that the support of each face of $F^\flat$ in (T2) is one of the sets $A_i$. Then (T2) holds for $F^\flat$.

Lean: none.

Status: proved here.

*Proof.* For each $i$ the difference vectors of $A_i$ are linearly independent over $\mathbb{Q}$, so a maximal minor $d_i$ of their matrix is a nonzero integer. Let $B$ be the set of the primes that divide some $d_i$. For $p \notin B$, $d_i \ne 0$ in $\mathbb{F}_p$, and Lemma 12.27.16 applies to each face. $\square$

In case (S) the supports depend on $p$, through $z^p$ and $u^{2p} t^p$. Then one must first reduce the exponents modulo $p$, as in Lemma 12.27.19, part 3, where the minor is $-30$ for all $p$.

**Proposition 12.27.27 (three classes for (T2)).** Fix $j$ and $\lambda$, and let $\mathcal{F}$ be the set of the faces of $F^\flat = F^\flat_{j, \lambda}$ at the weights $(v, w_\beta)$ with $v \in P_j \cap \mathbb{R}^4_{\ge 0}$ and $w_\beta > 0$. Then (T2) holds in each of these cases.

1. Each face in $\mathcal{F}$ has exponents that are affinely independent modulo $p$.
2. Each face in $\mathcal{F}$ has at most two terms, and no two exponents of $F^\flat$ are congruent modulo $p M'$, where $M'$ is the character lattice of $T'$.
3. There are a basis of $M'$, with the coordinates $y_1, \dots, y_4$, and an index $k$, such that exactly one term of $F^\flat$ has a nonzero exponent in $y_k$, and this exponent is 1. Each face in $\mathcal{F}$ with at least two terms contains this term, or satisfies the condition of case 1 or of case 2.

Lean: none.

Status: proved here.

*Proof.* A monomial has no zero on the torus. Case 1 is Lemma 12.27.16, and case 2 is Corollary 12.27.17. In case 3, let $f \in \mathcal{F}$ contain the term $c \chi^n$ with the $y_k$-exponent 1. Then $y_k \partial f / \partial y_k = c \chi^n$, which has no zero on the torus. So $f$ has no singular zero on the torus. The other faces fall under case 1 or case 2. $\square$

The condition on the other faces in case 3 is necessary, as the next example shows.

**Example 12.27.28 (a term of degree 1 is not sufficient).** Let $p \ge 7$, let
$$F = (w^2 - y^3)^p + y^{2p - 3} w^2 z^p + x y^{3p},$$
and let $x^\gamma \ne 1$ be a monomial. Then (T0), (T1) and (T3) hold with $r = 1$, $m_0 = (0, -3, 2, 0)$ and $\Lambda = \{1\}$. With $E$, $u$ and $t$ as in Lemma 12.27.19, $F = b_0^{3p} u^{6p} (\beta^p + t^p (1 + \beta) + x)$, and $F^\flat = u^{6p} (\beta^p + t^p + x)$. The term $x u^{6p}$ is the only term with the variable $x$, and its $x$-exponent is 1. But (T2) fails.

Lean: none.

Status: proved here.

*Proof.* In characteristic $p$, $(w^2 - y^3)^p = w^{2p} - y^{3p}$. So $F$ has the four terms $w^{2p}$, $-y^{3p}$, $C = y^{2p - 3} w^2 z^p$ and $x y^{3p}$, and no coordinate divides $F$. Let $f$ be a face of $F$ with at least two terms. If $f$ contains $x y^{3p}$, then $x \partial_x f = x y^{3p} \ne 0$ on the torus. If $f$ contains $C$ and not $x y^{3p}$, then $y \partial_y f = (2p - 3) C + 3p (\dots) = -3 C \ne 0$ on the torus, because the $y$-exponents of the other terms are $0$ and $3p$. Otherwise $f = w^{2p} - y^{3p} = (w^2 - y^3)^p$, and its weight $v$ satisfies $2 v_w = 3 v_y$, so $v \in P$. Its singular zeros on the torus are the points with $w^2 = y^3$, that is, $b_0 = 1$. So (T1) holds, and (T3) is empty. By Lemma 12.27.19, part 1, $w^{2p} = u^{6p} b_0^{4p}$, $y^{3p} = u^{6p} b_0^{3p}$, $C = u^{6p} b_0^{3p + 1} t^p$ and $x y^{3p} = x u^{6p} b_0^{3p}$. With $b_0 = 1 + \beta$, $b_0^{4p} - b_0^{3p} = b_0^{3p} \beta^p$. This gives the formulas for $F$ and $F^\flat$. Take the weight with the values $v_x > p$, $0$ and $1$ on $x$, $u$ and $t$, and $w_\beta = 1$. Then $v = (v_x, 0, 0, 1)$ in the coordinates $x, y, w, z$, which lies in $P \cap \mathbb{R}^4_{\ge 0}$. The weights of the three terms of $F^\flat$ are $p$, $p$ and $v_x$, so the face is $u^{6p} (\beta^p + t^p) = u^{6p} (\beta + t)^p$. Its singular zeros on the torus fill the set $\{\beta = -t\}$. So (T2) fails. $\square$

The pair of this example can be harmless for other reasons: $\partial_x \tilde h = u^{6p}$, so $V(\tilde h)$ is regular where $u \ne 0$. We do not claim more. Theorem 12.30.28 proves the strong form of K1 for this pair with $x^\gamma = x^a y^b$, for all $p \ge 3$, by a change of the coordinate $\beta$ in the chart of Lemma 12.27.8. The example shows only that Theorem 12.27.13 does not apply.

**Example 12.27.29 (the $p$-th power of a trinomial).** Let $p \ge 7$, let $F = (w - y + y z)^p + x y^{p + 1}$, and let $x^\gamma = x^a y^b$ with $a, b \ge 1$.

1. For $v = (v_x, k, k, 0)$ with $k > 0$, $\operatorname{in}_v F = (w - y + y z)^p$. Its singular zeros on the torus fill the irreducible hypersurface $\{w = y - y z\}$ of the torus, which is not contained in a finite union of level sets $\{\chi^{m_0} = \lambda\}$.
2. The weight $v$ lies in the relative interior of $\operatorname{cone}(e_y, e_w)$ or of $\operatorname{cone}(e_x, e_y, e_w)$, and $\mu$ is linear on neither cone. So (T1') fails for every choice of directions.
3. After the automorphism $w' = w - y + y z$, which fixes $x$ and $y$, $F = w'^p + x y^{p + 1}$. Then (T0), (T1), (T2) and (T3) hold with $r = 0$, and Theorem 12.27.13 gives the strong form of K1 for $(\mathbb{A}^4_k, (F, x^a y^b))$.

Lean: none.

Status: proved here.

*Proof.* Part 1. In characteristic $p$, $(w - y + y z)^p = w^p - y^p + y^p z^p$. At $v$ these three terms have the weight $p k$, and $x y^{p + 1}$ has the weight $v_x + (p + 1) k > p k$. All the partial derivatives of a $p$-th power vanish, so the singular zeros of the face are its zeros. The polynomial $w - y + y z$ has degree 1 in $w$, so it is irreducible. A set $\{\chi^{m_0} = \lambda\}$ with $m_0$ primitive is irreducible of dimension 3. If the hypersurface lay in a finite union of such sets, it would be equal to one of them, and $w - y + y z$ would be a unit of $k[M]$ times a binomial, which is false.

Part 2. The vertices of $\Gamma(F)$ are $w^p$ and $y^p$, so $J = (x^a y^b, w^p, y^p)$. At $e_y$ only $w^p$ has the weight 0. At $e_w$ the generators with the weight 0 are $x^a y^b$ and $y^p$. So no generator attains $\mu$ at both rays, and $\mu$ is not linear on $\operatorname{cone}(e_y, e_w)$, nor on the larger cone. So the face is not exceptional, and by part 1 condition (a) of (T1') fails at some zeros.

Part 3. The exponents of $w'^p$ and $x y^{p + 1}$ differ by $(1, p + 1, -p, 0)$, which is not in $pM$. So by Corollary 12.27.17 the binomial face has no singular zero on the torus, and the other faces are monomials. So (T1) holds with $r = 0$, and (T2) and (T3) are empty. $\square$

**Remark 12.27.30 (coordinate changes in characteristic $p$).** In Example 12.27.29 a coordinate change that is not toric removes the bad face. In general such changes need not be sufficient. In characteristic $p$ the residual order can increase under a point blowup, by an example of Moh [Moh87] (Volume 7, Example 1.4.2), and along an infinite sequence of blowups the residual order can tend to infinity [HP19a] (Volume 7, Theorem 1.4.3). We do not know if finitely many re-toricizations and coordinate changes are sufficient for each pair $(F, x^\gamma)$ on $\mathbb{A}^4$.

### What stays open

**Problem 12.27.31 (open statements).**

1. Let $k$ be algebraically closed of characteristic $p \ge 7$, and let $F$ and $x^\gamma$ satisfy (T0). Assume that each face of $F$ with a singular zero on the torus is a face that (T1') allows (with the binomial directions and the exceptional faces), or is $c \chi^n q^e$ with $e \ge 2$ and $q \in k[M]$ irreducible with at least three terms, and that at least one face of the last kind occurs. Show that K1 holds in the strong form for $(\mathbb{A}^4_k, (F, x^\gamma))$.
2. Let $U$ be a regular quasi-projective 4-fold over an algebraically closed field of characteristic $p > 0$, and let $D_0$ and $D_1$ be effective divisors on $U$ with no common component, such that $\operatorname{Supp} D_1$ has simple normal crossings near $Z = \operatorname{Supp} D_0 \cap \operatorname{Supp} D_1$. Show that K1 holds for $(U, D_0, D_1)$. This is the case $D^s = 0$ of Conjecture 12.16.25, with $D := D_1$ and $G := D_0$.

The smallest instance of part 1 that we know is $F = z^p + (w^2 - y^3 - x^6)^2 + w^5$ with $x^\gamma = x^a y^b$. The face $(w^2 - y^3 - x^6)^2$ has singular zeros on the hypersurface $\{w^2 = y^3 + x^6\}$ of the torus (Proposition 12.27.15, part 3). Referee A found by computer, for $p = 7, 11, 13$, five faces with singular zeros on the torus: $(w^2 - y^3 - x^6)^2$, the three binomial powers $(w^2 - y^3)^2$, $(w^2 - x^6)^2$ and $(x^6 + y^3)^2$, and $z^p + w^4 + w^5$. By Proposition 12.27.15, part 3, (T3) also fails, and for $a + 2b > 12$ it fails at the weights of the trinomial face, so the instance combines the two gaps. A binomial re-toricization does not reach the trinomial face. One possible route is to make $q = w^2 - y^3 - x^6$ a new coordinate, by the re-embedding of Teissier into $\mathbb{A}^5$, and to principalize there. We know no other result of Section 12.16 that covers this instance: $F$ involves $x$, $y$ and $w$, so it is not of product type, and it is not Newton non-degenerate. We did not check all coordinate systems.

**Remark 12.27.32 (the boundary must be monomial).** K1 in general reduces to part 2 of Problem 12.27.31 only through an embedded resolution of the 3-fold $\operatorname{Supp} D_1$ near the surface $Z$, inside a 4-fold. The 3-dimensional results that we use do not give this. Also, even when $\operatorname{Supp} D_1$ has simple normal crossings, Theorem 12.27.13 uses one coordinate system on all of $\mathbb{A}^4$. On a general $U$ the charts in which $D_1$ is monomial are local, the Newton polyhedron of $D_0$ depends on the chart, and the toric sequences of two charts need not agree on the overlap. This is the problem of "Why this does not glue" after Proposition 12.16.9. A method for part 2 would need a choice of the toric sequence that does not depend on the chart.

**Remark 12.27.33 (Theorem 12.16.57).** Corollary 12.27.23 gives the strong form for the instance of Theorem 12.16.58. The strong form in Theorem 12.16.57 in general stays open: a double structure on a surface need not have the form $(F, x^\gamma)$ with $F$ as in Theorem 12.27.13 in any coordinate system that we know.

**Remark 12.27.34 (computer checks).** No item of this section depends on these runs. They test Theorem 12.27.21 and the face lemmas for some parameters.

1. The author. An engine in Python with exact integer arithmetic ran procedure 1 (Stage M and Stage β, in the coordinates $x, \beta, u, t$ with $J'$ of Lemma 12.27.19) and procedure 2 (Stage M for $J_2$) with the Newton rule of Section 12.25, with a time limit of 900 s. At each center it checked that the center is a face of the fan, that $\mu$ is not linear on it, the condition of Lemma 12.27.4, part 2, and the images of Lemmas 12.27.19 and 12.27.20. At the end it checked that $\mu$, $\mu'$ and $\mu_2$ are linear on each cone, that each cone is regular, and Lemma 12.27.9, part 2. The counts (centers / maximal cones of the final fan) for Stage M, Stage β and procedure 2 are: $(p, a, b) = (7, 1, 0)$: 31/121, 12/54, 13/48; $(7, 1, 1)$: 96/360, 12/54, 38/132; $(7, 1, 3)$: 64/221, 12/51, 11/23; $(7, 2, 1)$: 220/929, 11/51, 71/263; $(11, 1, 1)$: 179/681, 86/367, 79/288. Then Singular over $\mathbb{F}_p$ tested on each final chart that $D$ is regular at $\operatorname{Supp} D \cap \operatorname{Supp} G$ in the region of Theorem 12.27.21: 3,643 chart tests in total, and all pass. The negative controls fail, as they must: N1 (the Stage M test without the restriction to $\{w z = 0\}$) fails on 6 charts (7 for $p = 11$), at the bad points over $L_2$; N2 (the Stage β test before Stage β) fails on 2 of 11, 11, 8 and 14 charts, and on 10 of 26 for $p = 11$; N3 (the procedure 2 test without the localization at $w z$) fails on 6 charts (8 for $p = 11$), at the points over $L_1$. The runs with $b = 0$ have only $a = 1$, which is a weak test, because then $G = X$ is regular.
2. Referee A. Gröbner bases over $\mathbb{F}_p$ in sympy for $p = 7, 11, 13$: the faces of $F$, of $F^\flat$ and of $F_2$ with singular zeros on the torus (Lemmas 12.27.18 to 12.27.20), the formula for $h_S$ and the determinant $-1$ (Lemma 12.27.19), the expansion of $F_2$, the faces of the case (R) polynomial (Corollary 12.27.24), the counterexample of Example 12.27.28, and the five faces of Problem 12.27.31. These test the face lemmas and the algebra, not the full sequences.
3. Referee B. An engine written from the text, with the rules `maxdef_any` and `mindim`, for $p = 7, 11, 13, 17$, in 24 rows of parameters, among them $(p, a, b) = (7, 2, 0)$, $(7, 3, 0)$ and $(11, 2, 0)$. Singular gave 44,205 result lines, with no errors and no time-outs. The tests M1, M2, B1, P1, P2 and G pass, and the negative controls N1M, N2, N3P and NG fail, as they must. With the rule `mindim` the counts agree exactly with the author's for $(7, 1, 0)$, $(7, 1, 1)$ and $(11, 1, 1)$. The regression runs for case (R) give 96/360 with 14/51, and 179/679 with 116/466. Referee B also tested the identity of Corollary 12.27.22.

### Exercises

1. Show that $(w^2 - y^3)^p = w^{2p} - y^{3p}$ in characteristic $p$, and that all the partial derivatives of a $p$-th power vanish. Hint: the Frobenius map is a ring homomorphism.
2. Compute the coefficients $c_2$, $c_3$ and $c_4$ of $F_2$. Hint: they are $h''(w_0)/2$, $h'''(w_0)/6$ and $h''''(w_0)/24$ for $h = w^4 + w^5$ and $w_0 = -4/5$.
3. Show that $z_1 = -256/3125$ lies in $\mathbb{F}_p$ and that $z_1^p = -g_0(0, w_0)$. Hint: $c^p = c$ for $c \in \mathbb{F}_p$, and $w_0^4 (1 + w_0) = 256/3125$.
4. In case (S) with $b \ge 1$, show that $\mu$ is linear on $\operatorname{cone}(e_y, e_w)$ and not linear on $\operatorname{cone}(e_y, e_w, e_z)$. In Example 12.27.29, show that $\mu$ is not linear on $\operatorname{cone}(e_y, e_w)$. Hint: list the generators with the weight 0 at each ray.
5. Verify $y = u^2 b_0$, $w = u^3 b_0^2$, $z = t u^2 b_0$, and the formula for $h_S$ in Lemma 12.27.19. Hint: compare exponent vectors.
6. Show that the determinant of $e_x, u, t, m_0$ in Lemma 12.27.19 is $-1$. Hint: expand along the first column.
7. Let $f = c_1 \chi^{n_1} + c_2 \chi^{n_2}$ with $n_1 - n_2 = p m$. Write $f$ as a monomial times the $p$-th power of a binomial. Hint: $k$ is perfect.
8. Show that the centers of procedure 2 in Theorem 12.27.21 map into $L_2$. Hint: Lemma 12.27.5 with $z'^p$, $w'^2$ and $y^3$.
9. For $F = z^p + (w^2 - y^3 - x^6)^2 + w^5$, find weights at which the faces $(w^2 - y^3)^2$, $(w^2 - x^6)^2$, $(x^6 + y^3)^2$ and $(w^2 - y^3 - x^6)^2$ occur. Hint: for the third, the weight of $w$ must be large, and the weights of $x$ and $y$ are in the ratio $1 : 2$.
10. In Proposition 12.27.15, part 3, compute $\varphi$ on $P_1 \cap P_2 \cap \mathbb{R}^4_{\ge 0}$, and find the weights there with $\varphi > 0$. Hint: $\operatorname{val}(k, 2k, 3k, v_z) = \min(p v_z, 12 k)$ and $g = (a + 2b) k$.

### What this section does not prove

- It does not prove K1 in general, nor Conjecture 12.16.24 or Conjecture 12.16.25. Problem 12.27.31 states the two smallest open statements that we see.
- It does not treat faces that are powers of polynomials with three or more terms (Problem 12.27.31, part 1), nor pairs for which (T3) fails (Remark 12.27.14), nor $F^\flat$ with a degenerate face (Example 12.27.28).
- It does not prove the strong form in Theorem 12.16.57 in general (Remark 12.27.33).
- It does not compute $b_0(g_0)$. Corollary 12.27.22 makes this number unnecessary for Example 12.16.30.
- Theorem 12.27.13 works on $\mathbb{A}^4$ with one coordinate system. It does not give a method on a general regular 4-fold (Remark 12.27.32).

### Status

- Example 12.27.1, Lemmas 12.27.3 to 12.27.6, 12.27.8 to 12.27.11 and 12.27.16, Corollary 12.27.17, Lemmas 12.27.18 to 12.27.20, Propositions 12.27.12, 12.27.15, 12.27.26 and 12.27.27, and Examples 12.27.28 and 12.27.29 are proved here by hand.
- Proposition 12.27.7 is proved here, given Theorem 12.25.7, that is, given [Kol07, Theorem 68].
- Theorem 12.27.13, Theorem 12.27.21 and Corollaries 12.27.22 to 12.27.24 are proved here, given Theorem 12.25.7 and Theorem 12.16.14, that is, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] through Lemma 12.16.68, part 5. They do not depend on a computer.
- Remark 12.27.30 is a literature remark. Problem 12.27.31 is open. Remark 12.27.34 describes computer checks, and no item depends on them.
- The results come from a research note of this project on re-toricization and from two referee reports. Referee A read the hand proofs and checked the face lemmas by computer. Referee B checked Theorem 12.27.21 by computer, with its own engine. While we checked the note, we corrected these points. (1) The proof of Lemma 12.27.4 now uses the smallest face of $\Gamma(F)$ that contains an exponent. (2) Lemma 12.27.6 needs $M(\tau) \ne \emptyset$. (3) In Proposition 12.27.7 the exceptional faces stay cones of the fan because no center is a face of them, and $h_\omega = F$ because $\operatorname{val}(e_i) = 0$. (4) Lemma 12.25.3 is used for any regular fan. (5) Lemma 12.27.11, part 2, also excludes the bad points of case 2. (6) $Y_P$ is quasi-projective because $X_{\Sigma^P}(P_N)$ is closed in $U_P$, as in Lemma 12.25.12, part 2. (7) Lemma 12.27.16 states how the minor passes from $\mathbb{F}_p$ to $k$. (8) In Lemma 12.27.20, part 4, the singular points in the exceptional orbits lie on $L_1$, while the singular zeros of the face have $y \ne 0$. (9) Corollary 12.27.22 needs the descent from $\bar k$ to $k$. (10) Theorem 12.27.21 holds for $b \ge 0$, which gives Corollary 12.27.23. (11) Class 3 of Proposition 12.27.27 needs the condition on the other faces (Example 12.27.28). (12) In Example 12.27.29 the zeros form a hypersurface, (T1') fails, and Theorem 12.27.13 applies with $r = 0$ after the change of coordinates. The remark on Moh and on Hauser and Perlega is a literature remark. (13) Problem 12.27.31, part 1, now allows the faces of (T1'), and its instance has five degenerate faces. (14) The note said that it had no instance where (T3) fails. Proposition 12.27.15, part 3, gives one.

### Notes and references

The method is the method of Section 12.25, made general: a toric structure for the Newton polyhedron of $F$, and a second toric structure for each binomial direction of a degenerate face. The new parts are the conditions (T1') to (T3), the treatment of several directions, and the patching of Proposition 12.27.12, which allows a second procedure in other coordinates. The results are results of this project, not in a journal. Two referees of this project checked them.

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Used: Theorem 0.3, through Theorem 12.16.14 and Lemma 12.16.68, part 5.
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press (1993). Used: fans, star subdivisions, orbits and the charts of regular cones, as in Section 12.25.
- [HP19a] H. Hauser and S. Perlega, Cycles of singularities appearing in the resolution problem in positive characteristic, J. Algebraic Geom. 28 (2019), 391-403, arXiv 1802.05010. Cited through Volume 7, Theorem 1.4.3.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68 (order reduction for ideals), through Theorem 12.25.7.
- [Mat] H. Matsumura, Commutative ring theory. Used: Theorem 19.3 (a localization of a regular local ring is regular), in Theorem 12.27.13; Theorem 23.7 (regularity under flat local homomorphisms), in Corollary 12.27.22.
- [Moh87] T. T. Moh, Publ. RIMS 23 (1987). Cited through Volume 7, Example 1.4.2.
- [Stacks] The Stacks project. Used: Tag 0805 (blowups commute with flat base change), in Corollary 12.27.22.

### Appendix: reproducibility

All computations are exact: integer arithmetic for the fans, Gröbner bases over $\mathbb{F}_p$ in sympy for referee A, and Gröbner bases over $\mathbb{F}_p$ in Singular for the chart tests. No floating point is used. No Lean was run. The programs and the logs belong to the research note and its referee reports, and they are not in the repository. The folders on the servers are deleted.

**Part 1: the author.** An engine for procedure 1 (Stage M from the orthant of $x, y, w, z$, then Stage β on $\Sigma_M^P \times e_\beta$ in the coordinates $x, \beta, u, t$) and procedure 2 (Stage M from the orthant of $x, y, w', z'$), with the Newton rule and the combinatorial checks of Remark 12.27.34, item 1. The Singular chart tests M (procedure 1, Stage M charts, restricted to $\{w z = 0\}$ and to the complement of $U_P$), B (Stage β charts, localized at $1 + \beta$) and P (procedure 2 charts, localized at $w z$), and the negative controls N1, N2 and N3.

**Part 2: referee A.** Scripts in sympy: Gröbner bases over $\mathbb{F}_p$ of $(f, x \partial_x f, y \partial_y f, w \partial_w f, z \partial_z f, s x y w z - 1)$ for each face $f$, with the faces found by a scan of integer weights in $[0, 16]^4$ (and in $[-16, 16]^4$ for $F^\flat$), for $p = 7, 11, 13$.

**Part 3: referee B.** `eng.py` (engine and test writer, with the rules `maxdef_any` and `mindim`), `collect.py` and `table.py`, and the shell runners `one.sh`, `eng_all.sh`, `sing_all.sh` and `master.sh`.

**Summary.** The table lists each statement, its proof, and the independent check.

| statement | proof | independent check |
|---|---|---|
| Theorem 12.27.13 | by hand, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] | referee A read the proof |
| Lemmas 12.27.18 to 12.27.20 | by hand | referee A (sympy, $p = 7, 11, 13$) |
| Theorem 12.27.21 | by hand, given Theorem 12.27.13 | author (3,643 chart tests); referee B (24 rows, 44,205 Singular result lines) |
| Corollary 12.27.22 | by hand, given Theorem 12.27.21 | referee B tested the identity |
| Corollary 12.27.23 | Theorem 12.27.21 with $b = 0$ | referee B, $(7, 2, 0)$, $(7, 3, 0)$ and $(11, 2, 0)$ |
| Corollary 12.27.24 | by hand, given Theorem 12.27.13 | referee A (faces of the case (R) polynomial) |
| Example 12.27.28 | by hand | referee A ($p = 7, 11, 13$) |
| Problem 12.27.31, the five faces | computer | referee A ($p = 7, 11, 13$) |
