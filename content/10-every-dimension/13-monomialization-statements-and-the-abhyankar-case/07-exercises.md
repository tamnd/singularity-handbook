---
title: Exercises
nodes: []
sources: [Abh56, NS14]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Exercises

The exercises are of three kinds: checks of statements in the text, computations with the examples of the chapter, and extensions. A hint follows each exercise. Unless an exercise says otherwise, $k$ is perfect, $K$ is a function field in $\Omega$, and E4 is the monomial absolute value of weights $(1, \sqrt2)$ on $k(x, y)$.

**Exercise 13.7.1 (check).** Let $K \subseteq K'$ be function fields in $\Omega$ with $[K' : K]$ finite. Show that $\operatorname{rr}(K') = \operatorname{rr}(K)$, $s(K') = s(K)$ and $\operatorname{cork}(K') = \operatorname{cork}(K)$. Conclude that $K$ is Abhyankar if and only if $K'$ is.

*Hint.* Values and residues of an algebraic extension are algebraic over the old ones: a power of every element of $|K'^\times|$ lies in $|K^\times|$, and $\kappa_{K'}$ is algebraic over $\kappa_K$, by the fundamental inequality (Theorem 4.4.3). The transcendence degrees of $K$ and $K'$ over $k$ agree.

**Exercise 13.7.2 (check).** Let $C$ be a monomial chart of $K$. Show that the monomials of $C$ form a subgroup of $K^\times$, and that the adapted monomials of absolute value at most $1$ are closed under products. In the E4 chart $(k[x, y]_{(x, y)}; x, y; \emptyset; \emptyset)$, show that $y^2/x^3$ and $x^2y$ are adapted monomials while their product $y^3/x$ is not. So the adapted monomials of a chart are not closed under products in general.

*Hint.* Use the description of adapted monomials in Lemma 13.1.8(e): exponent $0$, or positive exponent, or absolute value greater than $1$. The exponent of $y^3/x$ is $(-1, 3)$, and $|y^3/x| = e^{1 - 3\sqrt2} < 1$.

**Exercise 13.7.3 (computation).** Let $K = k(x, y)$ with the monomial absolute value of weights $(1, \sqrt3)$, that is, $|\sum c_{ij}x^iy^j| = \max\{e^{-(i + j\sqrt3)} : c_{ij} \ne 0\}$. Find a monomial chart of $K$ with monomial denominators over $k[x, y]$ in which $y^2 - x^3$ and $y - x^2$ are adapted monomials.

*Hint.* Here $|x^3| > |y^2|$ and $|y| > |x^2|$, so the quotients to control are $y^2/x^3$ and $x^2/y$, with exponents $(-3, 2)$ and $(2, -1)$. The convergents $5/3 < \sqrt3 < 7/4$ of $\sqrt3 = [1; 1, 2, 1, 2, \dots]$ give the regular cone spanned by $(3, 5)$ and $(4, 7)$, which is positive on both exponents. The dual basis gives $x'_1 = x^7/y^4$ and $x'_2 = y^3/x^5$, with $x = x'^{(3, 4)}$, $y = x'^{(5, 7)}$, $y^2 - x^3 = -x'^{(9, 12)}(1 - x'_1x'^2_2)$ and $y - x^2 = x'^{(5, 7)}(1 - x'_1x'_2)$. For the denominators argue as in Example 13.2.6(3).

**Exercise 13.7.4 (computation).** In Example 13.2.7, explain how the regular cone spanned by $b^*_1 = (12, 17, 21)$, $b^*_2 = (5, 7, 8)$ and $b^*_3 = (8, 11, 12)$ can be found, and show that the chart with coordinates $x'_1 = x^4z/y^4$, $x'_2 = y^{24}/(x^{27}z^4)$ and $x'_3 = x^{11}z/y^9$ has monomial denominators over $k[x, y, z]$.

*Hint.* A cone with positive multiples of its generators in the plane $\lambda_x = 1$ is determined by a triangle in that plane. There the conditions are $\lambda_y > 0$, $\lambda_z > 0$ and $2\lambda_y - \lambda_z > 1$, and $\omega$ becomes the point $(\sqrt2, \sqrt3) \approx (1.4142, 1.7321)$. The three generators become $(17/12, 7/4)$, $(7/5, 8/5)$ and $(11/8, 3/2)$, built from approximations of $\sqrt2$ and $\sqrt3$; check that they satisfy the conditions and that the triangle contains $(\sqrt2, \sqrt3)$. In general one starts with a small rational triangle around $\omega$ and subdivides the cone it spans until the cone containing $\omega$ is regular, as in the proof of Proposition 13.2.2(a). For the denominators, a monomial $x'^\alpha$ with $\alpha \ge 0$ of total degree at most $D$ becomes a polynomial after multiplication by $(xyz)^{27D}$, and $xyz$ is a monomial of the new chart lying in $k[x, y, z]$; then argue as in Example 13.2.6(3), or apply Proposition 13.2.2(b), item 2.

**Exercise 13.7.5 (computation).** Let $K = k(s, t)$ with $|\sum c_{ij}s^it^j| = \max\{e^{-(i + j\sqrt2)} : c_{ij} \ne 0\}$ and $A = k[s, t, t^2/s]$, as in the non-example after Definition 13.1.6. Find a monomial chart of $K$ with monomial denominators over $A$ in which $s$, $t$ and $t^2/s$ are adapted monomials.

*Hint.* Proposition 13.2.2 with $\Psi = \{s, t, t^2/s\}$. Concretely, the chart $C_1$ of Example 13.2.6 with $(x, y)$ renamed $(s, t)$ has $s = x_1x_2^2$, $t = x_1x_2^3$ and $t^2/s = x_1x_2^4$, so $A \subseteq k[x_1, x_2]$. The monomials $b$ found in Example 13.2.6(3) lie in $k[s, t] \subseteq A$.

**Exercise 13.7.6 (check).** Show that a function field in $\Omega$ has transcendence degree at least $1$.

*Hint.* Let $a \in \Omega^\times$ be algebraic over $k$, with $a^d + c_{d - 1}a^{d - 1} + \dots + c_0 = 0$, $c_i \in k$, $c_0 \ne 0$. Since $|c_i| \le 1$ and $|c_0| = 1$, if $|a| > 1$ the term $a^d$ dominates, and if $|a| < 1$ the constant term dominates; either way the sum cannot vanish. So the absolute value is trivial on the algebraic closure of $k$ in $\Omega$, and a function field in $\Omega$ is not algebraic over $k$.

**Exercise 13.7.7 (computation).** Let $p \ne 2$ and let $K = k(x, w)$ be a function field in $\Omega$ with $|x| = e^{-1}$, $|w| = 1$ and $\bar w$ transcendental over $k$, so that $|\cdot|$ is the order in $x$ over $k(w)$. Let $\theta \in \Omega$ with $\theta^2 = w + x$.

(a) Show that $\theta \notin K^h$, so $\theta$ is not a Hensel root over any finitely generated $k$-subalgebra of $K$.

(b) Show that $\theta$, with the appropriate sign of $\sqrt w$, is the Hensel root of $X^2 - w - x$ over $k[x, \sqrt w]$ near $\sqrt w$.

(c) Show that $C' = (k[x, \theta]_{(x)}; x; \emptyset; \theta)$ is a monomial chart of $K(\theta) = k(x, \theta)$ with monomial denominators over $k[x, w, \theta]$. Compare it with the chart $C = (k[x, w]_{(x)}; x; \emptyset; w)$ of $K$: show that $R_C \subseteq R_{C'}$, that every monomial of $C$ is a monomial of $C'$, and that $\kappa(R_{C'})$ has degree $2$ over $\kappa(R_C)$. Explain why Proposition 13.3.4(a) applies over $K(\sqrt w)$ but not over $K$.

*Hint.* For (a) use that $K^h/K$ is immediate, by (H1) of Proposition 13.3.2, while $\bar\theta^2 = \bar w$ and $\bar w$ is not a square in $k(\bar w)$. For (b), $G(\sqrt w) = -x$ and $G'(\sqrt w) = 2\sqrt w$ has absolute value $1$. For (c), $w = \theta^2 - x$, so $k[x, w, \theta] = k[x, \theta]$, and the residue field grows from $k(\bar w)$ to $k(\bar\theta)$; the residue coordinate of $C'$ is $\theta$. Proposition 13.3.4(a) keeps the residue field.

**Exercise 13.7.8 (check).** Let $K = k(x) \subseteq K' = k(x, y)$, where $K'$ carries E4 and $K$ the restriction, and let $C = (k[x]_{(x)}; x; \emptyset; \emptyset)$ and $C'$ the E4 chart $(k[x, y]_{(x, y)}; x, y; \emptyset; \emptyset)$. Show that $R_C \subseteq R_{C'}$ and $x = x'^{(1, 0)}$, and that $x$ is an adapted monomial of $C$ but not of $C'$. So the hypothesis in Lemma 13.2.1(b) that the exponents $\alpha_i$ be positive cannot be weakened to $\alpha_i \ge 0$. Then show that the chart $C_1$ of Example 13.2.6 satisfies the hypotheses of Lemma 13.2.1(b) with respect to $C$.

*Hint.* A monomial coordinate is adapted only when $r = 1$ (the remarks after Definition 13.1.5). In $C_1$, $x = x_1x_2^2$.

**Exercise 13.7.9 (extension).** (a) Let $\Lambda = \mathbb Z^2$, $\omega(a) = a_1 + 2a_2$ and $S^+ = \{(1, 0)\}$. Show that there is no basis $b_1, b_2$ of $\Lambda$ as in Proposition 13.2.2(a), and explain how this example corresponds to the non-example after Definition 13.1.4, where $|x|^2 = |y|$. (b) Show that a monomial of absolute value $1$ is a unit in every chart, and that the units of $R_C$ remain units of $R_{C'}$ for the chart $C'$ of Proposition 13.2.2(b). So a given finite set of monomials of absolute value $1$ stays a set of units under every toric refinement.

*Hint.* (a) Here $\omega$ takes integer values, so $\omega(b_j) \ge 1$ for $j = 1, 2$, while $(1, 0) = \alpha_1b_1 + \alpha_2b_2$ with $\alpha_j \ge 1$ would give $1 = \omega(1, 0) \ge 2$. The proof of Proposition 13.2.2(a) uses the injectivity of $\omega$, which is condition (C2). (b) Lemma 13.1.8(b) and (e).

**Exercise 13.7.10 (computation).** Let $K = k(x, y, z)$ with $|f| = e^{-\operatorname{ord}_0f}$, where $\operatorname{ord}_0f$ is the least degree of a monomial of $f \in k[x, y, z]$. This is the valuation of the exceptional divisor of the blowup of $\mathbb A^3$ at the origin. Compute $\operatorname{rr}(K)$, $s(K)$ and the normal form of Proposition 13.4.2. Show that $C = (k[x, y/x, z/x]_{(x)}; x; \emptyset; y/x, z/x)$ is a monomial chart with monomial denominators over $k[x, y, z]$, and that $y$, $z$ and $y^2 - xz$ are adapted monomials of $C$.

*Hint.* Take $x_1 = x$, $W_1 = y/x$, $W_2 = z/x$ and $\theta = 0$. Writing $f = \sum_dx^dg_d(W_1, W_2)$ with $g_d \in k[W_1, W_2]$, from the homogeneous parts of $f$, shows that $|\cdot|$ is the order in $x$ over $k(W_1, W_2)$, so $K_0 = K$. Also $y^2 - xz = x^2(W_1^2 - W_2)$.

**Exercise 13.7.11 (check).** Let $K$ be a function field in $\Omega$ of corank $0$, with $r = \operatorname{rr}(K)$ and $s = s(K)$. Choose $x_1, \dots, x_r \in K$ with multiplicatively independent values and $W_1, \dots, W_s \in K$ with $|W_l| = 1$ and algebraically independent residues, and put $K_1 = k(x, W)$. Show that $K/K_1$ is finite, that $|K_1^\times|$ is generated by the $|x_i|$ and $\kappa_{K_1} = k(\bar W)$, and deduce that $|K^\times| \cong \mathbb Z^r$ and that $\kappa_K$ is finitely generated over $k$. This is the part of Theorem 4.3.2 used in Section 13.4.

*Hint.* A Laurent polynomial $\sum_ac_a(W)x^a$ has absolute value $\max_a|x^a|$ by the independence of values and residues, Step 1 of the proof of Theorem 4.3.2. Then apply the fundamental inequality $e \cdot f \le [K : K_1]$ of Theorem 4.4.3: the index of $|K_1^\times|$ in $|K^\times|$ and the degree of $\kappa_K$ over $\kappa_{K_1}$ are finite. A torsion free group containing $\mathbb Z^r$ with finite index is free of rank $r$.

**Exercise 13.7.12 (extension).** Let $k = \mathbb F_p(\lambda)$, which is not perfect, and $k^{1/p} = \mathbb F_p(\lambda^{1/p})$. Let $f \in xk[[x]]$ be transcendental over $k(x)$, and give $K = k(x, z)$ the absolute value $|g| = e^{-\operatorname{ord}_xg(x, \lambda^{1/p} + f(x))}$, computed in $k^{1/p}((x))$. Show that $K$ is a valued function field with $\operatorname{rr}(K) = 1$, $s(K) = 0$ and residue field $k(\lambda^{1/p})$. Show that for every affine model $B$ containing $z$ the residue field of $R_B$ is $k(\lambda^{1/p})$, so that $R_B$ is not the ring of a monomial chart for any choice of residue coordinates. Deduce that $K$ has no monomial chart with monomial denominators over $A = k[x, z]$, and so does not have LM. Find nevertheless a monomial chart of $K$.

*Hint.* Since $\lambda^{1/p} + f$ is transcendental over $k^{1/p}(x)$, the substitution is injective on $k[x, z]$. The residue field lies in $k^{1/p}$ and contains $\bar z = \lambda^{1/p}$. Since $s = 0$ the list of residue coordinates is empty, and (C3) asks that $\kappa(R)$ be separable over $k$. For the last part try $B = k[x, xz]$, a polynomial ring in two variables whose centre is $(x, xz)$. Section 17.6 returns to imperfect ground fields.

**Exercise 13.7.13 (check).** Let $v_2$ be the valuation of $k(x, y)$ of Example 4.1.6, with values in $\mathbb Z^2$ ordered lexicographically. Show that there is no real absolute value on $k(x, y)$ whose valuation ring is $\mathcal O_{v_2}$. Show that the local ring of the chart $(k[x, y]_{(x)}; x; \emptyset; y)$ of $(k(x, y), e^{-\operatorname{ord}_x})$ is the valuation ring of the rank one coarsening of $v_2$, and explain why Theorem 13.1.11, applied to this absolute value, does not give local uniformization of $v_2$.

*Hint.* An order preserving embedding of $\mathbb Z^2$ with the lexicographic order into $\mathbb R$ would send $(0, 1)$ to some $\varepsilon > 0$ and $(1, 0)$ to some $a$ with $n\varepsilon < a$ for all $n$. The centre of $v_2$ on $k[x, y]$ is $(x, y)$, while the centre of $\operatorname{ord}_x$ is $(x)$.

**Exercise 13.7.14 (extension).** Let $\kappa'$ be another algebraically closed field of infinite transcendence degree over $k$ and $\Omega' = \kappa'((t^{\mathbb R}))$. Show that $\mathrm{LM}_d(\Omega)$ holds if and only if $\mathrm{LM}_d(\Omega')$ holds. So LM does not depend on the choice of $\Omega$.

*Hint.* A function field $K'$ in $\Omega'$ is a field finitely generated over $k$ with a nontrivial real absolute value trivial on $k$. By Proposition 13.1.10(a) it embeds isometrically into $\Omega$, with image a function field of the same transcendence degree, and Proposition 13.1.10(b) transfers LM. For the converse direction, Proposition 14.1.1(b) with $\kappa'$ in place of $\kappa$ embeds a function field in $\Omega$ isometrically into $\Omega'$.

**Exercise 13.7.15 (computation).** Let $K = k(x, y, z)$ and $\mu$ the monomial valuation of $k(y, z)$ with weights $(1, \sqrt2)$. For $0 \ne f \in k[x, y, z]$ write $f = x^ag$ with $x \nmid g$ and put $v(f) = (a, \mu(g(0, y, z))) \in \mathbb Z \times \mathbb R$, ordered lexicographically. Show that $v$ extends to a valuation of $K$ of rank $2$ with $\operatorname{rr}(v) = 3$ and residue field $k$, so that $v$ is Abhyankar although its rank is less than its rational rank. Find its rank one coarsening $w$ and the residue valuation $\bar v$, and verify Proposition 13.5.1 for $v$. Then find an affine model $B \supseteq k[x, y, z]$ in $\mathcal O_v$ whose local ring at the centre is regular, with a regular system of parameters in which $x$ and $z^2 - y^3$ are monomials times units.

*Hint.* The rank one coarsening is $w = \operatorname{ord}_x$, with $\mathcal O_w = k[x, y, z]_{(x)}$ and $\kappa_w = k(y, z)$, and $\bar v = \mu$ is E4 in the variables $(y, z)$. For the model, use the coordinates of Example 13.2.6 in $(y, z)$: $u_1 = y^3/z^2$ and $u_2 = z/y$, so $y = u_1u_2^2$, $z = u_1u_2^3$ and $z^2 - y^3 = u_1^2u_2^6(1 - u_1)$, and take $B = k[x, u_1, u_2]$.

**Exercise 13.7.16 (extension).** Give an example of two function fields $K \ne K'$ in $\Omega$ with $K^h = K'^h$, neither contained in the other.

*Hint.* Two different Hensel roots over $k[x]$, with $|x| = e^{-1}$: the root $Z$ of $X^2 - X - x$ near $0$, as in Example 13.3.8, and the root $Z'$ of $X^3 - X - x$ near $0$. Then $K = k(Z)$ and $K' = k(Z')$ have degrees $2$ and $3$ over $k(x)$, since $x = Z^2 - Z = Z'^3 - Z'$, and both lie in $k(x)^h$ by (H1) of Proposition 13.3.2, so $K^h = K'^h = k(x)^h$ by (H5).
