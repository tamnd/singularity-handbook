---
title: The tame step
nodes: [SG0V10150R, SG0V10150S, SG0V10150T]
sources: [EP, Zar40, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The tame step

The route in this section follows the anonymous Lean proof posted by Bhatt and Kollár [Anon26].

In the tame case the Krasner pair is $(a, 0)$: the element $a$ is algebraic over $l$ and closer to $U$ than any element of $l$. The step has three moves. Over the larger base $l(a)$, the state $(l(a), U - a)$ has smaller measure, so the induction hypothesis gives resolving charts for it. Recentring at $a$ turns them into resolving charts for $U$ over $l(a)$, and the smallness lemma makes them small for a given polynomial. Finally descent brings the charts from $l(a)(U)$ down to $l(U)$, because $a$ is a Hensel root of its minimal polynomial near $U$, so that the two fields have the same henselization at the centre. This section proves the smallness and descent lemmas, which are also used in Chapter 16, proves the tame step, and computes two examples in full.

### Smallness

The property $\mathrm{RC}$ asks for charts that are small for a given small integral polynomial $h$. If $|U| < 1$, the polynomial $h$ has small constant term, and it is enough to make its coefficients adapted. If $|U| = 1$, the constant term can be a unit, and one divides $h$ by the polynomial $Y^q - a$ of a minimal power approximation. The remainder has degree less than $q$, so its zeros are far from $U$, and its coefficients are small.

**Lemma 15.5.1 (smallness).** Let $l$ be a function field in $\Omega$, $U \in \Omega$ transcendental over $l$ with $|U| \le 1$, and $\psi \in l[Y]$ nonzero.

(a) If $|U| < 1$ and there is a resolving chart for $(l, U, \psi; A, \Psi)$ for every affine model $A$ of $l$ and every finite $\Psi \subseteq l^\times$, then $\mathrm{RC}(l, U, \psi)$ holds.

(b) Let $\rho \le 1$, let $(a, j)$ be a minimal power approximation of $U$ over $l$ at radius $\rho$, and $q = p^j$; if $|U| = 1$, assume $\rho = 1$. Suppose that for every $A$ and $\Psi$ there is a resolving chart $C$ for $(l, U, \psi; A, \Psi)$ with $U^q - a = \beta r$, where $\beta$ is a monomial of $C$ with $|\beta| < \rho^q$ and $r \in R_C$. Then for every $h \in l[Y]$ small integral at $U$, every $A$ and every $\Psi$ there is such a chart that is also small for $h$. In particular $\mathrm{RC}(l, U, \psi)$ holds.

Node: SG0V10150R · Lean: `Singularity.Monomialization.resolvingChart_isSmallFor`

Lean: part (a) is `Singularity.Monomialization.resolvingChartsExist_of_absVal_lt_one`.

*Proof.* We first note how charts can be improved. Let $C$ be a resolving chart for $(l, U, \psi; A, \Psi)$ and $\Theta$ a finite set of monomials of $C$. Toric refinement (Proposition 13.2.2) gives a chart $C_1$ in which the elements of $\Theta$ are adapted; it dominates $C$ in the sense of Lemma 13.2.1(b) and has monomial denominators over $R_C$, hence over $A[U]$ by Lemma 13.2.1(a). So $C_1$ is again a resolving chart for $(l, U, \psi; A, \Psi)$, a factorization $U^q - a = \beta r$ in $C$ remains one in $C_1$, and an adapted monomial of $C_1$ of absolute value less than $1$ is a multiple of the full monomial (Lemma 13.1.8(e)). Fix $h = \sum_i h_iY^i$ small integral at $U$, $A$ and $\Psi$, and let $\Psi_h$ be the set of nonzero coefficients of $h$.

*Case $|U| < 1$.* Write $h(Y) = h(0) + Yh_1(Y)$. The coefficients of $h_1$ have absolute value at most $1$, so $|Uh_1(U)| < 1$, and $|h(0)| \le \max(|h(U)|, |Uh_1(U)|) < 1$. Take a resolving chart $C$ for $(l, U, \psi; A, \Psi \cup \Psi_h)$ (with the factorization of $U^q - a$, in the situation of (b)), and let $\beta_U$ be the monomial of Definition 15.2.1(iv). Refine so that $\beta_U$ is adapted. In the refined chart the coefficients of $h$ are adapted monomials of absolute value at most $1$, so they lie in $R$ (Lemma 13.1.8(e)); $h(0)$, if nonzero, has absolute value less than $1$ and is a multiple of the full monomial; and $U = \beta_U \cdot (U/\beta_U)$ is a multiple of the full monomial, since $|\beta_U| = |U| < 1$. Hence $h(U) = h(0) + U h_1(U)$ is a multiple of the full monomial. This proves (a), and (b) when $|U| < 1$.

*Case $|U| = 1$ and $j = 0$.* Then $\rho = 1$ and $|U - a| < 1$, so $|a| = 1$. Divide: $h(Y) = h(a) + (Y - a)h_2(Y)$, where the coefficients of $h_2$ are polynomials with integer coefficients in $a$ and the $h_i$, so they have absolute value at most $1$. Then $|h(a)| \le \max(|h(U)|, |U - a||h_2(U)|) < 1$. Take a chart $C$ as in (b) for $\Psi$ enlarged by $\Psi_h$, $a$, $h(a)$ if it is nonzero, and the nonzero coefficients of $h_2$, and refine so that $\beta$ is adapted. Then $h(a)$ and $\beta$ are multiples of the full monomial, $h_2(U) \in R$, and $h(U) = h(a) + \beta r h_2(U)$ is a multiple of the full monomial.

*Case $|U| = 1$ and $j \ge 1$.* Then $\rho = 1$, and there is no level $0$ approximant at radius $1$ in $l$, so $|U - c| \ge 1$ for all $c \in l$ and $\mathrm{dist}(U, l) = 1$. Thus $(a, j)$ is a minimal power approximation in the sense of Proposition 15.3.7, with $\rho = \mathrm{dist}(U, l) = 1$. Since $|U^q - a| < 1$, we have $|a| = 1$. Divide $h$ by the monic polynomial $Y^q - a$:
$$h(Y) = (Y^q - a)h_3(Y) + r_h(Y), \qquad \deg r_h < q,$$
where the coefficients of $h_3$ and $r_h$ have absolute value at most $1$, as division by a monic polynomial with coefficients of absolute value at most $1$ does not increase the Gauss norm. Then $|r_h(U)| \le \max(|h(U)|, |U^q - a||h_3(U)|) < 1$. Suppose $r_h \ne 0$, and let $\tau$ be one of its zeros. It is algebraic over $l$ with $[l^h(\tau) : l^h] \le \deg r_h < q$, so $|U - \tau| \ge 1$ by Proposition 15.3.7(1). Hence $|U - \tau| = \max(|U|, |\tau|)$: if $|\tau| > 1$ this is the ultrametric equality, and if $|\tau| \le 1$ both sides equal $1$. By Proposition 14.1.4 (H10), the largest absolute value of a coefficient of $r_h$ equals $|r_h(U)| < 1$. Now take a chart $C$ as in (b) for $\Psi$ enlarged by $\Psi_h$, $a$ and the nonzero coefficients of $h_3$ and of $r_h$, and refine so that $\beta$ is adapted. The coefficients of $r_h$ are adapted of absolute value less than $1$, hence multiples of the full monomial, and $U \in R$, so $r_h(U)$ is a multiple of the full monomial. Also $h_3(U) \in R$ and $U^q - a = \beta r$ with $\beta$ a multiple of the full monomial. So $h(U)$ is a multiple of the full monomial. $\square$

With Theorem 15.2.3, part (a) settles the base of the induction: if $(l, U)$ is a state with $|U| < 1$ and $\mathrm{pot}(l, U, \psi) = 0$, and $l$ has LM, then $\mathrm{RC}(l, U, \psi)$ holds. These are exactly the states of first measure entry $0$.

### Descent

The base change from $l$ to $l(a)$ is undone by Proposition 13.3.4(c), descent along a rescaled root. It needs the Hasse ratios of the minimal polynomial $f$ of $a$ at the point $U^q$ to be multiples of the full monomial. By Definition 15.4.1 they are bounded by powers of $|U^q - a|/\rho$, where $\rho$ is the isolation radius of $a$, and the factorization $U^q - a = \beta r$ with $|\beta| < \rho$ turns this bound into divisibility by a monomial.

**Lemma 15.5.2 (descent from $l(a)$).** Let $(l, U)$ be a state such that $l$ has LM, and $\psi \in l[Y]$ nonzero. Let $a \in \Omega$ be separable over $l$, with the same minimal polynomial $f$ over $l$ and over $l^h$. Let $\rho \le 1$ be such that $a$ is an isolated simple root of $f$ at radius $\rho$, and let $q$ be a power of $p$ with $|U^q - a| < \rho$. Assume that for every $h \in l[Y]$ small integral at $U$, every affine model $A'$ of $l(a)$ and every finite $\Psi' \subseteq l(a)^\times$ there is a resolving chart $C'$ for $(l(a), U, \psi; A', \Psi')$, small for $h$, with $U^q - a = \beta r$, where $\beta$ is a monomial of $C'$ with $|\beta| < \rho$ and $r \in R_{C'}$. Then $\mathrm{RC}(l, U, \psi)$ holds.

Node: SG0V10150S · Lean: `Singularity.Monomialization.resolvingChartsExist_of_adjoin`

Lean: in the big field, for $\Omega$ algebraically closed, from Proposition 13.3.4(c), `Singularity.Monomialization.exists_isMonomialChart_rescaledRoot`.

*Proof.* Fix $h \in l[Y]$ small integral at $U$, an affine model $A$ of $l$ and a finite $\Psi \subseteq l^\times$.

*Step 1: $f$ is integral.* Since $|U^q| \le 1$ and $|U^q - a| < \rho \le 1$, we have $|a| \le 1$. The roots of $f$ are the $l^h$-conjugates of $a$ and have absolute value $|a|$ by Proposition 13.3.2 (H3), so the coefficients of $f$ have absolute value at most $1$.

*Step 2: a chart of $l$ and a model of $l(a)$.* Since $l$ has LM, there is a monomial chart $S$ of $l$ with monomial denominators over $A$ in which the elements of $\Psi$ and the nonzero coefficients of $f$ and of $h$ are adapted monomials. Let $B_S$ be an affine model of $l$ with $R_S = R_{B_S}$, and put $D_0 = B_S[A, f_0, \ldots, f_{n-1}]$, where the $f_i$ are the coefficients of $f$; then $D_0 \subseteq R_S$ by Lemma 13.1.8(e) and Definition 13.1.6. The ring $A' = D_0[a]$ is an affine model of $l(a)$: it is finitely generated over $k$, its fraction field contains $l$ and $a$, hence equals $l(a)$, and its elements have absolute value at most $1$ because $|a| \le 1$.

*Step 3: the chart over $l(a)$.* Let $\Psi'$ consist of $\Psi$, the monomial coordinates $x_1, \ldots, x_r$ of $S$, the nonzero coefficients of $h$, the element $f'(a) \ne 0$ and the nonzero Hasse derivatives $f^{[i]}(a)$ with $i \ge 2$. Take a chart $C'$ as in the hypothesis for $h$, $A'$ and $\Psi'$.

*Step 4: the Hasse ratios.* For $i \ge 2$ with $f^{[i]}(a) \ne 0$, Definition 15.4.1 gives
$$\Big|\frac{\beta^{i-1}f^{[i]}(a)}{f'(a)}\Big| \le \Big(\frac{|\beta|}{\rho}\Big)^{i-1} < 1.$$
Refine $C'$ by Proposition 13.2.2 so that these quotients of monomials are adapted; as in the proof of Lemma 15.5.1, the refined chart, still called $C'$, keeps all the properties of Step 3. The quotients are now multiples of the full monomial, and so are the Hasse ratios
$$\eta_i = (U^q - a)^{i-1}\frac{f^{[i]}(a)}{f'(a)} = r^{i-1}\cdot\frac{\beta^{i-1}f^{[i]}(a)}{f'(a)}, \qquad i \ge 2.$$

*Step 5: descent.* Put $K = l(U)$ and $D = D_0[U] \subseteq K$. The polynomial $f \in D[X]$ is irreducible over $K$: its monic factors over $K$ have coefficients that are algebraic over $l$, and $l$ is algebraically closed in the purely transcendental extension $l(U)$. So $[K(a) : K] = \deg f$. The chart $C'$ of $K(a) = l(a)(U)$ has monomial denominators over $A'[U] = D[a]$, the element $f'(a)$ is a monomial of $C'$, and the Hasse ratios at the point $U^q \in D$ are multiples of the full monomial. Proposition 13.3.4(c) gives a chart $C$ of $K$ with monomial denominators over $D$, such that $R_{C'}$ is the local ring at the centre of $R_C[Z]$, where $Z = f'(U^q)(U^q - a)/f(U^q)$ is the element of Proposition 13.3.4(c) for the point $\tau = U^q$ (note $U^q \ne a$, since $U$ is transcendental over $l$) and $R_C[a] \subseteq R_C[Z]$, and such that an element of $K$ is a monomial, an adapted monomial or a multiple of the full monomial of $C$ exactly when it is one of $C'$.

*Step 6: $C$ is a resolving chart, small for $h$.* The elements of $\Psi$ and the coordinates $x_i$ lie in $K$ and are adapted monomials of $C'$, hence of $C$. The element $\psi(U) \in K$ is a monomial of $C'$, hence of $C$, and $h(U) \in K$ is a multiple of the full monomial of $C'$, hence of $C$. If $|U| < 1$, then $U$ is a monomial of $C'$ by Definition 15.2.1(iv), hence of $C$, and $\beta_U = U$ satisfies (iv) for $C$. It remains to show monomial denominators over $A[U]$. The ring $B_S$ lies in $D \subseteq R_C$, and its elements outside the centre have absolute value $1$ and are units of $R_C$ (Lemma 13.1.8(b)); so $R_S \subseteq R_C$. The monomial coordinates of $S$ are monomials of $C$, so every monomial of $S$ is a monomial of $C$ by Lemma 13.2.1(c). Let $g = \sum_i g_iU^i \in D$ with $g_i \in D_0 \subseteq R_S$. Since $S$ has monomial denominators over $A$, each $g_i$ has a monomial $b_i$ of $S$ with $b_i \in A$ and $g_ib_i \in A$; then $b = \prod_i b_i$ is a monomial of $C$ lying in $A$, and $gb \in A[U]$. Since $A[U] \subseteq D \subseteq R_C$, Lemma 13.2.1(a) gives monomial denominators of $C$ over $A[U]$. So $C$ is a resolving chart for $(l, U, \psi; A, \Psi)$, small for $h$. $\square$

In words: $a$ is the Hensel root of $f$ near the point $U^q$, so $l(a)(U)$ and $l(U)$ have the same henselization at the centre, and a chart upstairs comes down. The isolation radius is what makes the Hasse ratios small. Chapter 16 uses the lemma with $q > 1$.

### The tame step

**Theorem 15.5.3 (the tame step).** Let $(l, U)$ be a state, with $l$ of transcendence degree $d$, let $\psi \in l[Y]$ be nonzero, and suppose the first measure entry $n = 2\,\mathrm{pot}(l, U, \psi) + [\,|U| = 1\,]$ is positive and $(a, 0)$ is a Krasner pair for $(l, U)$. Assume $\mathrm{LM}_d(\Omega)$, and assume $\mathrm{RC}(l', U', \psi')$ for every state $(l', U')$ with $l'$ of transcendence degree $d$ and every nonzero $\psi' \in l'[Y]$ with $\mu(l', U', \psi') < \mu(l, U, \psi)$. Then for every $h \in l(a)[Y]$ small integral at $U$, every affine model $A'$ of $l(a)$ and every finite $\Psi' \subseteq l(a)^\times$, there is a resolving chart for $(l(a), U, \psi; A', \Psi')$, small for $h$, with $U - a = \beta r$, where $\beta$ is a monomial with $|\beta| < \delta$ and $r \in R$. Consequently $\mathrm{RC}(l, U, \psi)$ holds.

Node: SG0V10150T · Lean: `Singularity.Monomialization.IsKrasnerPair.resolvingChartsExist_of_tame`

Lean: in the big field $\Omega = \kappa((t^{\mathbb R}))$ of Proposition 14.1.1, for its field of constants $\kappa$ algebraically closed: the small resolving charts over $l(a)$ with $U - a = \beta r$ are `Singularity.Monomialization.IsKrasnerPair.exists_resolvingChart_isSmallFor_of_tame`, and the conclusion $\mathrm{RC}(l, U, \psi)$ is `Singularity.Monomialization.IsKrasnerPair.resolvingChartsExist_of_tame`.

*Proof.* Krasner pairs are defined only for states with $\delta > 0$ (Definition 15.4.2), and by (K3), $|U - a| < \delta \le 1$.

*Step 1: the new state.* By Proposition 15.1.5(a) and (c), $(l(a), U - a)$ is a state, and $l(a)$ has transcendence degree $d$. Since $|U - a| < 1$, its flag $[\,|U - a| = 1\,]$ is $0$.

*Step 2: the measure drops.* By Proposition 15.1.5(e), $\mu(l(a), U - a, \psi(Y + a)) = (n_1, \mathrm{rds}(l(a), \psi))$ with $n_1 = 2\,\mathrm{pot}(l(a), U, \psi)$, and by Proposition 15.1.5(d), $n_1 \le 2\,\mathrm{pot}(l, U, \psi) \le n$. If $n_1 < n$, the measure drops. If $n_1 = n$, then $n$ is even, so $|U| < 1$, and $\mathrm{pot}(l(a), U, \psi) = \mathrm{pot}(l, U, \psi) = n/2 > 0$. Then Lemma 15.4.4(b) applies, its hypotheses being $|U - a| < \delta$ and (K4), and gives $\mathrm{rds}(l(a), \psi(Y + a)) < \mathrm{rds}(l, \psi)$. In both cases $\mu(l(a), U - a, \psi(Y + a)) < \mu(l, U, \psi)$.

*Step 3: the induction hypothesis.* So $\mathrm{RC}(l(a), U - a, \psi(Y + a))$ holds; with $h = 0$ it gives a resolving chart for $(l(a), U - a, \psi(Y + a); A', \Psi')$ for every $A'$ and $\Psi'$.

*Step 4: recentring.* Lemma 15.2.4 over the field $l(a)$, with the element $a \in l(a)$ and $\rho = \delta$, applies since $|U - a| < \delta \le |U| \le 1$ (Lemma 15.1.3(a)). It gives for every $A'$ and $\Psi'$ a resolving chart for $(l(a), U, \psi; A', \Psi')$ with $U - a = \beta r$, $\beta$ a monomial, $|\beta| < \delta$, $r \in R$.

*Step 5: smallness.* The pair $(a, 0)$ is a minimal power approximation of $U$ over $l(a)$ at radius $\delta$, since $|U - a| < \delta$ and there is no lower level. If $|U| = 1$, the radius is $\delta = 1$. Lemma 15.5.1(b) with $q = 1$ and $\rho = \delta$ gives the charts of the theorem.

*Step 6: descent.* By (K1) and (K2), $a$ is separable over $l$ with the same minimal polynomial $f$ over $l$ and $l^h$, and it is an isolated simple root of $f$ at radius $\delta \le 1$; and $|U - a| < \delta$. An $h \in l[Y]$ small integral at $U$ is also an element of $l(a)[Y]$ small integral at $U$. Since $l$ has transcendence degree $d$, it has LM by $\mathrm{LM}_d(\Omega)$. Lemma 15.5.2 with $q = 1$ and $\rho = \delta$ gives $\mathrm{RC}(l, U, \psi)$. $\square$

The theorem uses the hypothesis $\mathrm{LM}_d(\Omega)$ only for $l$ itself, in the descent, and the induction hypothesis once, for the state $(l(a), U - a)$. It assumes no Statement: the tame case is proved outright. Section 17.3 runs the induction on $\mu$: it combines the base case (Theorem 15.2.3 with Lemma 15.5.1(a)), the tame step, and the two wild steps of Chapter 16, which are Statements O and X, both proved in Lean over perfect fields; Theorem 17.3.2 assumes them, since its formal statement takes them as hypotheses.

### Two worked examples

**Example 15.5.4 (the tame step for the square root example).** Let $l = k(x)$, $U = x^{1/2}(1 + f)$ and $\psi = Y^2 - x$ be as in Example 15.1.6, with $p \ne 2$, and let $m \ge 1$ be the order of $f$, so $f = f_mx^m + f_{m+1}x^{m+1} + \cdots$ with $f_m \ne 0$. The Krasner pair is $(t, 0)$ with $t = x^{1/2}$ (Section 15.4), and $\mu(l, U, \psi) = (2, 4)$.

*The new state.* Over $l(t) = k(t)$ we have $u = U - t = tf(t^2)$, a power series in $t$ with $|u| = |t|^{1 + 2m}$. Its truncations lie in $k[t]$, so $\mathrm{dist}(u, k(t)) = 0$ and the new state has potential $0$. The polynomial $\psi(Y + t) = Y^2 + 2tY = Y(Y + 2t)$ has the zeros $0$ and $-2t$, of degree $1$ over $k(t)^h$, so $\mu(k(t), u, \psi(Y + t)) = (0, 2) < (2, 4)$.

*The chart over $k(t)$.* We run the proof of Theorem 15.2.3. Both zeros are separated from $u$ by $c = 0$: $|u - 0| = |u|$ and $|u + 2t| = |t| > |u|$. The terms of $\psi(Y + t)$ at $u$ are $u^2$, of absolute value $|t|^{2 + 4m}$, and $2tu$, of absolute value $|t|^{2 + 2m}$, which dominates. The unit monomial is
$$\zeta = \frac{u}{t^{1 + 2m}} = \frac{f(t^2)}{t^{2m}} = f_m + f_{m+1}t^2 + \cdots, \qquad \bar\zeta = f_m,$$
and the chart is $C' = (k[t, \zeta]_{(t, \zeta - f_m)}; t; \zeta - f_m;\,)$. In it
$$\psi(U) = u(u + 2t) = t^{2 + 2m}\zeta(2 + t^{2m}\zeta),$$
and $\zeta(2 + t^{2m}\zeta)$ is a unit with residue $2f_m \ne 0$. As for recentring, $U/t = 1 + t^{2m}\zeta \in R_{C'}$, so $\beta_U = t$, and $U - t = t^{1 + 2m}\zeta$, so $\beta = t^{1 + 2m}$ with $|\beta| < \delta = |t|$. The chart is small for $h = Y$, since $U = t(1 + t^{2m}\zeta)$.

*The chart over $k(x)$.* Lemma 15.5.2 with $q = 1$ and $\rho = \delta$ applies: the only Hasse ratio of $Y^2 - x$ at the root $t$ and the point $U$ is $(U - t)/(2t) = f(x)/2$, a multiple of the full monomial. It produces a chart of $k(x, U)$, and here that chart can be written down directly, as a chart of $k(x, U)$ itself and not only of an étale neighbourhood. The value group of $k(x, U)$ is $|x|^{\frac12\mathbb Z}$, generated by $|U|$, so $U$ is the natural monomial coordinate. Put
$$\eta = \frac{x}{U^2} = (1 + f)^{-2}, \qquad \eta - 1 = -\frac{f(2 + f)}{(1 + f)^2}, \qquad \zeta' = \frac{\eta - 1}{U^{2m}}.$$
Since $|f| = |x|^m = |U|^{2m}$, the element $\zeta'$ has absolute value $1$, and its residue is $-2f_m$, because $f/U^{2m} = f/(x^m(1 + f)^{2m})$ has residue $f_m$. Then
$$x = U^2(1 + U^{2m}\zeta'), \qquad \psi(U) = U^2 - x = -U^{2m + 2}\zeta'.$$
The chart is $C = (k[U, \zeta']_{(U, \zeta' + 2f_m)}; U; \zeta' + 2f_m;\,)$, a regular local ring of dimension $2$ with fraction field $k(U, \zeta') = k(x, U)$. In it $\psi(U)$ is $U^{2m + 2}$ times the unit $-\zeta'$; the element $x$ is $U^2$ times a unit, and $x/U \in R_C$, so $x$ is adapted; $U$ is the full monomial, so $C$ is small for $h = Y$ and (iv) holds with $\beta_U = U$. For monomial denominators over $k[x, U]$: an element $g/g'$ of $R_C$, with $g, g' \in k[U, \zeta']$ of degree at most $N$ in $\zeta'$ and $g'(0, -2f_m) \ne 0$, satisfies $U^{(2m + 2)N}g \in k[x, U]$, because $U^{2m + 2}\zeta' = x - U^2$; and $b = U^{(2m + 2)N}g'$ is a monomial lying in $k[x, U]$, with $(g/g')\,b \in k[x, U]$. So $C$ is a resolving chart for $(k(x), U, \psi; k[x], \{x\})$, small for $Y$.

The corank coordinates of the two charts correspond: since $\zeta$ has residue $f_m$ and $\zeta'$ has residue $-2f_m$, we have $\zeta' \equiv -2\zeta$ modulo the maximal ideal of $R_{C'}$. Exercise 15.7.17 asks to check that the two charts have the same henselization at the centre.

The next example shows that the potential need not drop in a tame step: only the root degree sum does. It also shows that the tame step can lead to a wild state.

**Example 15.5.5 (a tame step in which the potential stays).** Let $p$ be odd, let $k$ be algebraically closed and let $\Omega$ contain the Puiseux series over $k$, with $|x| = e^{-1}$. Let $l = k(x)$ and put $t = x^{1/2}$ and $s = x^{1/(2p)}$, so that $s^p = t$. Let
$$\tau = t + xs = t + t^{2 + 1/p}, \qquad U = \tau + x^3g,$$
with $g \in k[[x]]$ transcendental over $k(x)$ and $g(0) \ne 0$. Then $\tau^p = t^p + t^{2p}s^p = t^p + t^{2p + 1}$, hence
$$\tau^{2p} = t^{2p}(1 + t^{p + 1})^2 = x^p(1 + x^{(p+1)/2})^2,$$
and we take $\psi = Y^{2p} - x^p(1 + x^{(p+1)/2})^2 \in k[x][Y]$. Since $Y^{2p} - \tau^{2p} = (Y^p - \tau^p)(Y^p + \tau^p) = (Y - \tau)^p(Y + \tau)^p$, the zeros of $\psi$ are $\tau$ and $-\tau$, each of multiplicity $p$.

*The first state.* The expansion of $U = x^{1/2} + x^{1 + 1/(2p)} + x^3g$ has leading exponent $\tfrac12$, and elements of $l$ have integer exponents, so $|U - c| \ge |x|^{1/2}$ for all $c \in l$, with equality at $c = 0$. Thus $\delta = |x|^{1/2} = |t|$, attained, and $(l, U)$ is a state with $|U| < 1$, as in Example 15.1.6. The zero $\tau$ has $|U - \tau| = |x|^3 = |t|^6 < \delta$, and $-\tau$ has $|U + \tau| = |2t| = \delta$. So $\mathrm{pot}(l, U, \psi) = p$. For the degrees: $\tau^p = t(x^{(p-1)/2} + x^p)$, so $t \in k(x, \tau)$, and then $s = (\tau - t)/t^2 \in k(x, \tau)$. Hence $k(x, \tau) = k(s)$, of degree $2p$ over $k(x)$, and since $|s| = |x|^{1/(2p)}$ generates a value group of index $2p$ over $|x|^{\mathbb Z}$, also $[l^h(\tau) : l^h] = 2p$. The same holds for $-\tau$. So $\mathrm{rds}(l, \psi) = 2p \cdot p + 2p \cdot p = 4p^2$ and $\mu(l, U, \psi) = (2p, 4p^2)$.

*The Krasner pair.* As in the square root example, $(t, 0)$ is a Krasner pair: $Y^2 - x$ is separable and irreducible over $l^h$, $t$ is isolated at radius $|2t| = \delta$, $|U - t| = |t|^{2 + 1/p} < \delta$, and for $\tau'$ algebraic with $|U - \tau'| < \delta$ Krasner's lemma gives $t \in l^h(\tau')$. So the step is tame.

*The second state.* Over $k(t)$ the expansion of $U - t = t^{2 + 1/p} + t^6g(t^2)$ has the term $t^{2 + 1/p}$ with non-integral exponent, so $|U - c| \ge |t|^{2 + 1/p}$ for $c \in k(t)$, with equality at $c = t$. The new distance is $\delta' = |t|^{2 + 1/p}$. The zero $\tau$ still has $|U - \tau| = |t|^6 < \delta'$, and $-\tau$ is far, so $\mathrm{pot}(k(t), U, \psi) = p$: the first measure entry stays $2p$. The degree of $\tau = t + t^{2 + 1/p}$ over $k(t)^h$ is $[k(s) : k(t)] = p$, so $\mathrm{rds}(k(t), \psi) = p \cdot p + p \cdot p = 2p^2$. The measure drops from $(2p, 4p^2)$ to $(2p, 2p^2)$, by Lemma 15.4.4(b).

*What follows.* The state $(k(t), U - t)$ is the $p$-th root example in disguise. Its distance is $\delta' = |t|^{2 + 1/p}$, attained at $0$, and $(U - t)^p = t^{2p + 1} + t^{6p}g(t^2)^p$, so $t^{2p + 1}$ is a level $1$ approximant: $|(U - t)^p - t^{2p + 1}| = |t|^{6p} < \delta'^p = |t|^{2p + 1}$. The pair $(t^{2p + 1}, 1)$ is a Krasner pair for this state: (K1), (K2) and (K4) hold trivially because $t^{2p + 1} \in k(t)$, and (K3) holds because $\delta'$ is the distance of $U - t$ to $k(t)$, so there is no approximant of level $0$. The zero $\tau - t = t^2s$ of $\psi(Y + t)$ is purely inseparable of degree $p$ over $k(t)$, and $Y^p - t^{2p + 1}$ is an open disc witness of degree $p$ for $U - t$. The pair is in case W-out, because $|U - t| = |t|^{2 + 1/p} \notin |k(t)^\times| = |t|^{\mathbb Z}$. So the next step is wild, and Section 16.5 treats it by Statement O, which is proved in Lean.

The tame case is now complete: a state with a Krasner pair of level $0$ has resolving charts as soon as all states of smaller measure have them. The remaining cases, W-out and W-in, are the subject of Chapter 16, where the general steps are stated as Statements O and X, which are proved in Lean over perfect fields.
