---
title: Derivations along a valuation
nodes: [SG0V101701, SG0V101702, SG0V101703, SG0V101704, SG0V101705, SG0V101706, SG0V101707]
sources: [Mat, EP, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Derivations along a valuation

Theorem 14.4.1 reduces Statement M over a perfect field to three inputs: local monomialization in corank $0$, the one variable property, and the existence of terminal pairs in positive corank. Chapter 13 supplied the first. This chapter supplies the other two, the third only in part. The tool that decides how far we get with terminal pairs is the derivation. In Section 16.4 thickness was defined by a norm inequality on $p$-th power expansions, and Theorem 16.4.2(vi) showed that it is the same as boundedness of all derivations. In this section we give a second, geometric criterion for boundedness. Choose a separating transcendence basis $t_1, \dots, t_n$ and measure how close each $t_i$ comes to the algebraic functions of the other coordinates. If every such distance is positive, every derivation is bounded. The proof rests on a one line estimate of a logarithmic derivative, $|P'(T)/P(T)| \le \rho^{-1}$, and on an extension argument through henselizations. In Section 17.2 the opposite situation, a coordinate at distance zero, is shown to produce a terminal pair.

### Conventions

In Sections 17.1 to 17.5, $k$ is a perfect field of characteristic $p > 0$ and $\Omega \supseteq k$ is the field of Proposition 14.1.1: algebraically closed, complete for a rank one absolute value $|\cdot|$, with $|\cdot|$ trivial on $k$. A function field in $\Omega$ is a subfield $L \subseteq \Omega$ finitely generated over $k$ on which $|\cdot|$ is not trivial (Definition 13.1.1); its rational rank, residue transcendence degree and corank are $\operatorname{rr}(L)$, $s(L)$ and $\operatorname{cork}(L) = \operatorname{trdeg}_k L - \operatorname{rr}(L) - s(L)$. For $z \in \Omega$ and $S \subseteq \Omega$ we write $\operatorname{dist}(z, S) = \inf_{c \in S}|z - c|$. For a subfield $F \subseteq \Omega$, $F^h$ is its henselization inside $\Omega$, and we use the facts (H1) to (H3) of Proposition 13.3.2 and (H4), (H7) of Proposition 14.1.4: $F^h$ is the set of elements of $\Omega$ that are separable algebraic over $F$ and lie in the closure of $F$, and it is immediate over $F$; a henselian field containing $F$ contains $F^h$, and an algebraic extension of a henselian field is henselian; all conjugates of an algebraic element over a henselian field have the same absolute value; Krasner's lemma; and if $|\cdot|$ is nontrivial on $F$, the separable closure of $F$ in $\Omega$ is dense in its algebraic closure.

A derivation of a field $F$ with values in $\Omega$ is an additive map $D : F \to \Omega$ with $D(ab) = aD(b) + bD(a)$. Since $k$ is perfect, every $c \in k$ is a $p$-th power, $c = b^p$, and then $D(c) = pb^{p-1}D(b) = 0$; so every derivation of a field containing $k$ vanishes on $k$, and $\operatorname{Der}(L) = \operatorname{Der}_k(L)$. We use one standard fact about extensions of derivations.

(D1) Let $F \subseteq F' \subseteq \Omega$ with $F'/F$ separable algebraic. Every derivation $D : F \to \Omega$ has exactly one extension to a derivation $D' : F' \to \Omega$. If $a \in F'$ has minimal polynomial $f$ over $F$, then $D'(a) = -f^D(a)/f'(a)$, where $f^D$ is obtained from $f$ by applying $D$ to the coefficients. In particular $D'(F') \subseteq F'$ if $D(F) \subseteq F$.

For $F' = F(a)$ this is the computation $0 = D'(f(a)) = f^D(a) + f'(a)D'(a)$, which forces the value of $D'(a)$ since $f'(a) \ne 0$; conversely the map $g(a) \mapsto g^D(a) - g'(a)f^D(a)/f'(a)$ on $F[a] = F[X]/(f)$ is well defined (it vanishes on multiples of $f$) and is a derivation, as one sees by expanding $(gh)^D$ and $(gh)'$ with the Leibniz rule. The general case follows by taking unions of finite subextensions, which the uniqueness makes compatible.

### Bounded derivations

**Definition 17.1.1 (bounded derivations).** Let $L$ be a function field in $\Omega$. A derivation $D \in \operatorname{Der}_k(L)$ is *bounded* if there is a constant $B \ge 0$ with $|Dg| \le B|g|$ for every $g \in L$. The field $L$ has *bounded derivations* if every $D \in \operatorname{Der}_k(L)$ is bounded.

Node: SG0V101701 · Lean: `Singularity.Monomialization.HasBoundedDerivations`

A bounded derivation is uniformly continuous, since $|Dg - Dg'| \le B|g - g'|$. An unbounded one moves some elements of small absolute value a long way. The model is the arc valuation of Example 16.4.4: $L = k(x, y)$ with $y \mapsto f(x)$, where $f \in xk[[x]]$ is transcendental over $k(x)$ and $|x| = e^{-1}$. If $f_N \in k[x]$ is the truncation of $f$ at degree $N$, then $|y - f_N| \le e^{-N-1}$ while $\partial_y(y - f_N) = 1$; no constant $B$ bounds $\partial_y$. The monomial valuation of E4, on the other hand, has bounded derivations, as we compute at the end of this section. The bound must hold on all of $L$; it does not suffice to check it on generators (Exercise 17.8.18).

**Lemma 17.1.2 (reduction to partial derivatives).** Let $L$ be a function field in $\Omega$ of transcendence degree $n$ and $t_1, \dots, t_n$ a separating transcendence basis of $L/k$. The derivations $\partial/\partial t_i$ of $k(t_1, \dots, t_n)$ extend uniquely to derivations $\partial_i : L \to L$, and $\partial_1, \dots, \partial_n$ is a basis of the $L$-vector space $\operatorname{Der}_k(L)$, with $D = \sum_i D(t_i)\partial_i$. Hence $L$ has bounded derivations if and only if $\partial_1, \dots, \partial_n$ are bounded.

Node: SG0V101702 · Lean: `Singularity.Monomialization.hasBoundedDerivations_iff`

Lean: the other parts are `Singularity.Monomialization.exists_partialDerivative`, `Singularity.Monomialization.derivation_eq_zero_of_map_eq_zero` and `Singularity.Monomialization.derivation_eq_sum_partialDerivative`.

*Proof.* A separating transcendence basis exists because $k$ is perfect [Mat, Section 26]. On $k(t) = k(t_1, \dots, t_n)$ the partial derivatives $\partial/\partial t_i$ are $k$-derivations with values in $k(t)$. Since $L/k(t)$ is finite and separable, (D1) extends each of them uniquely to a derivation $\partial_i : L \to L$. Let $D \in \operatorname{Der}_k(L)$ and $D_0 = D - \sum_i D(t_i)\partial_i$. Then $D_0$ is a $k$-derivation that vanishes on $t_1, \dots, t_n$, hence on $k[t]$ and on its fraction field $k(t)$; by the uniqueness in (D1), applied to the zero derivation of $k(t)$, $D_0 = 0$. So the $\partial_i$ span $\operatorname{Der}_k(L)$, and they are independent since $\partial_i(t_j)$ is $1$ for $i = j$ and $0$ otherwise. If $|\partial_i g| \le B_i|g|$ for all $i$ and $g$, then $|Dg| \le \max_i |D(t_i)|B_i \cdot |g|$, so $D$ is bounded. The converse is clear. $\square$

### Coordinate distances

The arc valuation suggests what makes a derivation unbounded: the coordinate $y$ is a limit of elements, the truncations $f_N$, that $\partial_y$ treats as constants. We measure this.

**Definition 17.1.3 (coordinate distances).** Let $L$ and $t_1, \dots, t_n$ be as in Lemma 17.1.2. For each $i$ put $M_i = k(t_j : j \ne i)$, let $C_i$ be the algebraic closure of $M_i$ in $\Omega$, and define the $i$-th *coordinate distance* $\varrho_i = \operatorname{dist}(t_i, C_i)$.

Node: SG0V101703 · Lean: `Singularity.Monomialization.coordinateDistance`

Since $\Omega$ is complete, $\varrho_i$ is also the distance from $t_i$ to the closure of $C_i$. For the arc valuation, with $t = (x, y)$, the truncations $f_N$ lie in $k[x] \subseteq C_y$ and $|y - f_N| \to 0$, so $\varrho_y = 0$: this is the non-example. For E4 both distances are positive, $\varrho_x = |x|$ and $\varrho_y = |y|$; we prove this in the worked example below. For the arc valuation $\varrho_x = 0$ as well, since $x$ is a limit of elements algebraic over $k(y)$ (Exercise 17.8.5).

**Lemma 17.1.4 (logarithmic derivative bound).** Let $C \subseteq \Omega$ be an algebraically closed subfield and $T \in \Omega$ with $\rho = \operatorname{dist}(T, C) > 0$. Then $T$ is transcendental over $C$, and the derivation $D = d/dT$ of $C(T)$ over $C$ satisfies $\rho\,|Dg| \le |g|$ for every $g \in C(T)$.

Node: SG0V101704 · Lean: `Singularity.Monomialization.distance_mul_absVal_derivation_le`

Lean: the transcendence of T is `Singularity.Monomialization.transcendental_of_distance_pos`.

*Proof.* Since $\rho > 0$, $T \notin C$, and $T$ is transcendental over $C$ because $C$ is algebraically closed. Let $P \in C[X]$ be nonzero of degree $m$. If $m = 0$, then $DP(T) = 0$. Otherwise $P = a\prod_{j=1}^m(X - c_j)$ with $a, c_j \in C$, and
$$\frac{P'(T)}{P(T)} = \sum_{j=1}^m \frac{1}{T - c_j}, \qquad \Big|\frac{P'(T)}{P(T)}\Big| \le \max_j |T - c_j|^{-1} \le \rho^{-1}.$$
Since $D(P(T)) = P'(T)$, this is the claim for $g = P(T)$. For $g = P(T)/Q(T)$ with $P, Q \ne 0$, the quotient rule gives $Dg/g = P'(T)/P(T) - Q'(T)/Q(T)$, so $|Dg/g| \le \rho^{-1}$. $\square$

The bound is sharp: for $P = X - c$ with $|T - c| = \rho$ there is equality (Exercise 17.8.3).

To pass from $k(t)$ to $L$ we need to control derivations along finite separable extensions. Over a henselian field this costs only a constant.

**Lemma 17.1.5 (coefficient bound over a henselian field).** Let $F \subseteq \Omega$ be a henselian subfield and $g \in \Omega$ separable algebraic over $F$ of degree $d$. There is a constant $K_g \ge 1$, depending only on $g$ and $F$, such that $|P_j| \le K_g|P(g)|$ for every $P = \sum_{j < d}P_jX^j \in F[X]$ and every $j$. Consequently, if $D : F(g) \to \Omega$ is a derivation with $|Dc| \le B|c|$ for all $c \in F$, then $|Dz| \le B'|z|$ for all $z \in F(g)$, where
$$B' = K_g\max\big(B\max_{0 \le j < d}|g|^j,\ \max_{1 \le j < d}|g|^{j-1}|Dg|\big).$$

Node: SG0V101705 · Lean: `Singularity.Monomialization.exists_coeff_bound`

Lean: with the equality of the absolute values of conjugates, which (H3) gives for $F$ henselian, as the hypothesis, `Singularity.Monomialization.exists_coeff_bound`, and the bound on the derivation with the explicit $B'$, `Singularity.Monomialization.absVal_derivation_le_of_coeff_bound`.

*Proof.* Let $g_1 = g, g_2, \dots, g_d$ be the conjugates of $g$ over $F$ in $\Omega$; they are distinct because $g$ is separable. For $P \in F[X]$ of degree less than $d$, Lagrange interpolation at the $g_i$ gives
$$P(X) = \sum_{i=1}^d P(g_i)\prod_{l \ne i}\frac{X - g_l}{g_i - g_l}.$$
Let $e_{ij} \in \Omega$ be the coefficient of $X^j$ in the $i$-th product; it depends on $g$ only. Then $P_j = \sum_i P(g_i)e_{ij}$. For each $i$ there is an $F$-embedding $\sigma$ of $F(g)$ into $\Omega$ with $\sigma(g) = g_i$, and $P(g_i) = \sigma(P(g))$ because the coefficients of $P$ lie in $F$. Since $F$ is henselian, conjugates over $F$ have the same absolute value (H3), so $|P(g_i)| = |P(g)|$. Hence $|P_j| \le |P(g)|\max_i|e_{ij}|$, and $K_g = \max(1, \max_{i, j}|e_{ij}|)$ works.

For the second statement write $z \in F(g)$ as $z = \sum_{j<d}P_jg^j$ with $P_j \in F$. Then $Dz = \sum_j D(P_j)g^j + \sum_{j \ge 1}jP_jg^{j-1}Dg$. The integers $j$ have absolute value at most $1$ (the absolute value is trivial on the prime field), $|D(P_j)| \le B|P_j|$, and $|P_j| \le K_g|z|$. The ultrametric inequality gives $|Dz| \le B'|z|$. $\square$

The proof does not ask whether $F(g)/F$ has defect: it uses only that conjugates have equal absolute value. This is why the derivation argument of this chapter never meets the defect of Chapter 16. The constant $K_g$ can be large when two conjugates of $g$ are close (Exercise 17.8.4).

### Positive distances give bounded derivations

**Theorem 17.1.6 (positive distances give bounded derivations).** Let $L$ be a function field in $\Omega$ of transcendence degree $n$ and $t_1, \dots, t_n$ a separating transcendence basis of $L/k$, with coordinate distances $\varrho_1, \dots, \varrho_n$. If $\varrho_i > 0$, then $\partial_i$ is bounded on $L$. More precisely, write $L = k(t)(g)$ with $g$ separable over $k(t)$, let $d$ be the degree of $g$ over $k(t)^h$ and $K_g$ the constant of Lemma 17.1.5 for $F = k(t)^h$; then $|\partial_iz| \le B_i|z|$ for all $z \in L$, where
$$B_i = K_g\max\big(\varrho_i^{-1}\max_{0 \le j < d}|g|^j,\ \max_{1 \le j < d}|g|^{j-1}|\partial_ig|\big).$$
In particular, if $\varrho_i > 0$ for every $i$, then $L$ has bounded derivations.

Node: SG0V101706 · Lean: `Singularity.Monomialization.hasBoundedDerivations_of_coordinateDistance_pos`

Lean: the bound for one coordinate with the explicit constant $B_i$, `Singularity.Monomialization.absVal_partialDerivative_le`, and for some constant, `Singularity.Monomialization.exists_bound_partialDerivative`.

*Idea of the proof.* On the field $C_i(t_i)$, which contains $k(t)$, Lemma 17.1.4 bounds $d/dt_i$ by $\varrho_i^{-1}$. A bounded derivation extends by continuity to the closure, which contains the henselization $k(t)^h$. Over the henselian field $k(t)^h$, Lemma 17.1.5 carries the bound to $k(t)^h(g) \supseteq L$. Uniqueness of extensions of derivations along separable extensions identifies every derivation that appears with $\partial_i$.

*Proof.* Step 1: the bound on $k(t)$. The field $C_i(t_i)$ contains $t_j$ for $j \ne i$ and $t_i$, hence $k(t)$. By Lemma 17.1.4, $t_i$ is transcendental over $C_i$ and $D_i = d/dt_i$ on $C_i(t_i)$ satisfies $|D_if| \le \varrho_i^{-1}|f|$. On $k(t)$, $D_i$ is a $k$-derivation with $D_i(t_i) = 1$ and $D_i(t_j) = 0$ for $j \ne i$ (since $t_j \in C_i$), so $D_i$ restricts to $\partial/\partial t_i$ on $k(t)$.

Step 2: extension to the henselization. Let $E_i$ be the closure of $C_i(t_i)$ in $\Omega$; it is a subfield. Since $|D_if - D_if'| \le \varrho_i^{-1}|f - f'|$, $D_i$ is uniformly continuous, and since $\Omega$ is complete it extends to a continuous additive map $\hat D_i : E_i \to \Omega$ with $|\hat D_if| \le \varrho_i^{-1}|f|$. The Leibniz rule passes to limits, so $\hat D_i$ is a derivation. By (H1) every element of $k(t)^h$ lies in the closure of $k(t)$, which is contained in $E_i$; so $\hat D_i$ restricts to a derivation of $k(t)^h$ that extends $\partial/\partial t_i$. Since $k(t)^h/k(t)$ is separable algebraic, (D1) shows that this restriction is the unique extension $\partial_i^h$ of $\partial/\partial t_i$ to $k(t)^h$, and $|\partial_i^hc| \le \varrho_i^{-1}|c|$ for $c \in k(t)^h$.

Step 3: the henselian step. The field $F = k(t)^h$ is henselian, and $g$ is separable over $k(t)$, hence over $F$, of some degree $d$. By (D1), $\partial_i^h$ extends uniquely to a derivation $D$ of $F(g)$. Lemma 17.1.5 with $B = \varrho_i^{-1}$ gives $|Dz| \le B'|z|$ for all $z \in F(g)$, with $B'$ the constant of the lemma for $Dg$.

Step 4: identification. The restriction of $D$ to $L = k(t)(g) \subseteq F(g)$ is a derivation $L \to \Omega$ extending $\partial/\partial t_i$, so by (D1) it is $\partial_i$; in particular $Dg = \partial_ig$ and $B' = B_i$. Hence $|\partial_iz| \le B_i|z|$ for $z \in L$. The last sentence follows from Lemma 17.1.2. $\square$

Perfectness of $k$ was used for the existence of a separating transcendence basis; nothing else in the proof depends on $k$. The constant $B_i$ is explicit once $g$ is chosen, and for $L = k(t)$ it is $\varrho_i^{-1}$.

**Proposition 17.1.7 (bounded derivations and thickness).** Let $L$ be a function field in $\Omega$. Then $L$ has bounded derivations if and only if its valuation is thick (Definition 16.4.1).

Node: SG0V101707 · Lean: `Singularity.Monomialization.hasBoundedDerivations_iff_exists_isThickValuation`

Lean: over a perfect field of characteristic $p$, with thickness for some finite $p$-basis, which by Theorem 16.4.2 (`Singularity.Monomialization.isThick_iff_isThickValuation`) is thickness for every finite $p$-basis.

*Proof.* As noted in the conventions, $\operatorname{Der}_k(L) = \operatorname{Der}(L)$ because $k$ is perfect. So $L$ has bounded derivations if and only if every derivation $L \to L$ is bounded, which is form (vi) of Theorem 16.4.2; form (i) is thickness. $\square$

Over an imperfect ground field $k$ the two notions differ: $k$-derivations do not see a $p$-basis of $k$ (Example 16.4.7). Section 17.6 returns to this. From now on in Sections 17.1 to 17.5 we use "thick" and "has bounded derivations" interchangeably.

### Worked example: the monomial valuation E4

Let $L = k(x, y)$ with the monomial valuation of E4, $|x| = e^{-1}$ and $|y| = e^{-\sqrt2}$, and take $t = (x, y)$.

1. *The norm of a polynomial.* For $g = \sum_{a, b}g_{ab}x^ay^b \in k[x, y]$, the monomials in the support have absolute values $e^{-(a + b\sqrt2)}$, which are pairwise distinct because $\sqrt2$ is irrational. Since $|g_{ab}| = 1$ for $g_{ab} \ne 0$, the ultrametric inequality is an equality: $|g| = \max\{|x^ay^b| : g_{ab} \ne 0\}$.
2. *The derivative in $y$.* $\partial_yg = \sum_{a, b \ge 1}bg_{ab}x^ay^{b-1}$ has its support among the pairs $(a, b - 1)$ with $g_{ab} \ne 0$ and $b \ge 1$ (some coefficients $bg_{ab}$ vanish when $p \mid b$). By step 1, $|\partial_yg| \le \max|x^ay^{b-1}| = e^{\sqrt2}\max|x^ay^b| = e^{\sqrt2}|g|$.
3. *Quotients.* For $g = P/Q$ with $P, Q \in k[x, y]$ nonzero, $\partial_yg/g = \partial_yP/P - \partial_yQ/Q$, so $|\partial_yg| \le e^{\sqrt2}|g|$ for all $g \in L$. In the same way $|\partial_xg| \le e|g|$. Both constants are optimal: take $g = y$ and $g = x$.
4. *The distances.* Every nonzero $c$ algebraic over $k(x)$ has $|c|^m \in |k(x)^\times| = e^{\mathbb Z}$ for some $m \ge 1$ (by the fundamental inequality [EP, Theorem 3.3.4] the value group of a finite extension contains the old one with finite index), so $|c| \in e^{\mathbb Q}$, and this never equals $|y| = e^{-\sqrt2}$. Hence $|y - c| = \max(|y|, |c|) \ge |y|$ for every $c \in C_y$, with equality for $c = 0$. So $\varrho_y = |y| = e^{-\sqrt2}$, and similarly $\varrho_x = |x| = e^{-1}$, since $|c| \in e^{\sqrt2\mathbb Q}$ for $c \in C_x \setminus 0$.
5. *Comparison.* Since $L = k(x, y)$, Theorem 17.1.6 applies with $g = 1$, $d = 1$, $K_g = 1$, and gives $B_y = \varrho_y^{-1} = e^{\sqrt2}$ and $B_x = \varrho_x^{-1} = e$: exactly the optimal constants of step 3.

So E4 has bounded derivations and, by Proposition 17.1.7, its valuation is thick. E4 has corank $0$, and its valuation is not discrete, so Proposition 16.4.3 does not apply to it; Theorem 17.1.6 gives thickness directly. Corollary 17.2.4 below shows that every function field of corank $0$ is thick.
