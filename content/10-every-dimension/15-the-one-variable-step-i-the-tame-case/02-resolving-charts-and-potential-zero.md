---
title: Resolving charts and potential zero
nodes: [SG0V101506, SG0V101507, SG0V101508, SG0V101509]
sources: [EP, Zar40, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Resolving charts and potential zero

The route in this section follows the anonymous Lean proof posted by Bhatt and Kollár [Anon26].

Before the induction can run, its target must be fixed. We want a monomial chart of $l(U)$ in which $\psi(U)$ is a monomial; the chart must be tied to a given affine model of $l$ by monomial denominators, so that the induction on transcendence degree of Chapter 14 can use it, and it must control $U$ itself, so that a chart over a larger base can be brought back. This section defines such resolving charts and the property $\mathrm{RC}$ that the induction of Chapters 15 to 17 carries; Chapter 17 derives it under Statement X (Theorem 17.3.2, whose other wild hypothesis is Statement O), and both Statements are proved in Lean over perfect fields. It then proves the base case of the induction, potential $0$. In that case $|\psi(U)|$ is decided by approximations of $U$ from $l$, and one toric adjunction produces the chart; this is Zariski's treatment of one variable extensions by Perron's algorithm, carried out over a base that already has LM.

We use the language of Chapter 13: affine models $B$ and their local rings $R_B$ at the centre (Definition 13.1.3), monomial charts $C = (R; x; y; W)$ with monomial coordinates $x = (x_1, \ldots, x_r)$ (Definition 13.1.4), monomials, adapted monomials and the full monomial $x_1 \cdots x_r$ (Definition 13.1.5), monomial denominators (Definition 13.1.6) and local monomialization, LM (Definition 13.1.7). We write $R_C$ for the ring $R$ of a chart $C$.

### Resolving charts

In a step of the induction the base changes from $l$ to $l(a)$ with $a$ close to $U$, and then $(l(a), U)$ need not be a state (see the remark after Proposition 15.1.5). The definition is therefore made for pairs that need not be states.

**Definition 15.2.1 (resolving chart).** Let $l$ be a function field in $\Omega$, $U \in \Omega$ transcendental over $l$ with $|U| \le 1$, $\psi \in l[Y]$ nonzero, $A$ an affine model of $l$ and $\Psi \subseteq l^\times$ finite. A resolving chart for $(l, U, \psi; A, \Psi)$ is a monomial chart $C$ of $l(U)$ such that:

(i) $C$ has monomial denominators over $A[U]$;

(ii) every element of $\Psi$ is an adapted monomial of $C$;

(iii) $\psi(U)$ is a monomial of $C$;

(iv) if $|U| < 1$, some monomial $\beta$ of $C$ has $|\beta| = |U|$ and $U/\beta \in R_C$.

Node: SG0V101506 · Lean: `Singularity.Monomialization.IsResolvingChart`

In (iv) the element $U/\beta$ has absolute value $1$, so it is a unit of $R_C$ by Lemma 13.1.8(b); thus (iv) says that $U$ is a monomial of $C$, and $\beta$ names its monomial part. Condition (i) contains $A[U] \subseteq R_C$, so $U \in R_C$. Condition (ii) is what lets the induction on transcendence degree go on: when $\Psi$ contains the elements of the base that a later step needs as monomials, they stay monomials of the chart of $l(U)$.

For an example, take $l = k(x)$ and the arc $U = x + x^3 + h_0$ of Example 15.2.5, where $h_0 \in x^5k[[x]]$, and put $\zeta = (U - x)/x^3$. That example shows that $(k[x, \zeta]_{(x, \zeta - 1)}; x; \zeta - 1;\,)$ is a resolving chart for $(k(x), U, Y^2 - x^2; k[x], \{x\})$, with $\beta = x$. For a non-example, the chart $(k[x, U]_{(x, U)}; x; U - x;\,)$ has $\psi(U) = (U - x)(U + x)$, and $U - x$ is not a monomial of it: it is a prime of the regular ring $k[x, U]_{(x, U)}$ different from $x$, so not a unit times a power of $x$.

### Small charts and the property RC

A chart over $l(a)$ comes down to $l$ along the element $a$ only if certain ratios become multiples of the full monomial (Lemma 15.5.2). The chart over $l(a)$ is itself produced by recentring, from a chart for $U - a$, and the ratios are values at $U$ of polynomials that are small at $U$. The property that the induction carries must therefore include a smallness clause for such polynomials.

**Definition 15.2.2 (small integral, small charts, the property RC).** Let $l$, $U$ be as in Definition 15.2.1.

(a) A polynomial $h \in l[Y]$ is small integral at $U$ if its coefficients have absolute value at most $1$ and $|h(U)| < 1$. The polynomial $h = 0$ is allowed.

(b) A monomial chart $C$ of $l(U)$ is small for $h$ if $h(U)$ is a multiple of the full monomial of $C$.

(c) For $\psi \in l[Y]$ nonzero, $\mathrm{RC}(l, U, \psi)$ is the property: for every $h \in l[Y]$ small integral at $U$, every affine model $A$ of $l$ and every finite $\Psi \subseteq l^\times$ there is a resolving chart for $(l, U, \psi; A, \Psi)$ that is small for $h$.

Node: SG0V101507 · Lean: `Singularity.Monomialization.ResolvingChartsExist`

Lean: the other notions are `Singularity.Monomialization.IsSmallIntegral` and `Singularity.Monomialization.IsSmallFor`.

When $|U| < 1$, the polynomial $h = Y$ is small integral, and a resolving chart is small for it exactly when $U$ is a multiple of the full monomial, that is, when the monomial $\beta$ of Definition 15.2.1(iv) is a multiple of the full monomial. For a non-example, $h = Y - 1$ at $|U| < 1$ is not small integral, since $|h(U)| = 1$; no chart can make the unit $U - 1$ a multiple of the full monomial. Taking $h = 0$ shows that $\mathrm{RC}(l, U, \psi)$ contains the existence of resolving charts for all $A$ and $\Psi$.

### Potential zero

Suppose that $(l, U)$ is a state with $|U| < 1$ and that no zero of $\psi$ lies in the disc $B_l(U)$. Then each zero $\tau$ of $\psi$ is separated from $U$ by some $c_\tau \in l$, in the sense that $|U - c_\tau| \le |U - \tau|$. After translating $U$ by the best of these elements, all zeros are at least as far from the new variable $u$ as $u$ is from $0$, and $|\psi(U)|$ is the largest of the absolute values of the terms of the expansion of $\psi$ at the translation point. Toric adjunction then makes every term a monomial, the dominant ones with the same unit monomial, and the sum is a unit times the dominant term.

**Theorem 15.2.3 (potential zero).** Let $(l, U)$ be a state with $|U| < 1$, let $\psi \in l[Y]$ be nonzero with $\mathrm{pot}(l, U, \psi) = 0$, and assume that $l$ has LM. Then for every affine model $A$ of $l$ and every finite $\Psi \subseteq l^\times$ there is a resolving chart for $(l, U, \psi; A, \Psi)$.

Node: SG0V101508 · Lean: `Singularity.Monomialization.exists_resolvingChart_of_potential_eq_zero`

Lean: for $k$ perfect and $\Omega$ algebraically closed; the case $c \ne 0$ is Lemma 15.2.4, `Singularity.Monomialization.resolvingChart_recentre`.

*Idea of the proof.* We choose $c \in l$ as close to $U$ as the zeros of $\psi$ require and put $u = U - c$. All zeros $\sigma$ of $\varphi(Y) = \psi(Y + c)$ satisfy $|u - \sigma| = \max(|u|, |\sigma|)$, and the Gauss norm then computes $|\varphi(u)|$ as the largest $|\varphi_i||u|^i$. LM of $l$ makes the coefficients $\varphi_i$ monomials of a chart of $l$, and toric adjunction of $u$ makes every term $\varphi_iu^i$ a monomial of a chart of $l(U)$, with the dominant terms differing by units. The rest is bookkeeping of denominators and one toric refinement.

*Proof.* Fix $A$ and $\Psi$. Write $\psi = \lambda \prod_{i}(Y - \tau_i)$ over $\Omega$.

*Step 1: each zero is separated from $U$ by $l$.* Let $\tau$ be a zero of $\psi$. Since the potential is $0$, $\tau \notin B_l(U)$, so by Definition 15.1.1 there is $c_\tau \in l$ with $|U - c_\tau| \le |U - \tau|$.

*Step 2: the translation.* Among the finitely many elements $0$ and $c_\tau$ choose one, $c$, for which $|U - c|$ is least, and take $c = 0$ unless some $c_\tau$ has $|U - c_\tau| < |U|$. Put $u = U - c$ and $\varphi(Y) = \psi(Y + c) = \sum_i \varphi_i Y^i \in l[Y]$. Then $0 < |u| \le |U| < 1$, the first inequality because $U$ is transcendental over $l$. If $c \ne 0$, then $|U - c| < |U|$ and hence $|c| = |U|$.

*Step 3: the Gauss norm computes $|\varphi(u)|$.* The zeros of $\varphi$ are the elements $\sigma = \tau - c$. For each of them $u - \sigma = U - \tau$, so $|u - \sigma| \ge |U - c_\tau| \ge |U - c| = |u|$ by Step 1 and the choice of $c$. If $|\sigma| \ne |u|$, then $|u - \sigma| = \max(|u|, |\sigma|)$ by the ultrametric inequality; if $|\sigma| = |u|$, then $|u| \le |u - \sigma| \le \max(|u|, |\sigma|) = |u|$. So $|u - \sigma| = \max(|u|, |\sigma|)$ for every zero $\sigma$, and Proposition 14.1.4 (H10) gives
$$|\varphi(u)| = \max_i |\varphi_i| |u|^i.$$

*Step 4: a chart of the base.* Write $c = c_1/c_2$ with $c_1, c_2 \in A$ and $c_2 \ne 0$. Since $l$ has LM, there is a monomial chart $S$ of $l$ with monomial denominators over $A$ in which the elements of $\Psi$, the nonzero coefficients $\varphi_i$, the element $c_2$ and, if $c \ne 0$, the element $c$ are adapted monomials. Write $\varphi_i = e_i x^{\alpha_i}$ with $e_i \in R_S^\times$ and $\alpha_i \in \mathbb Z^r$, where $x = (x_1, \ldots, x_r)$ are the monomial coordinates of $S$. Since $|c| \le 1$ and $|c_2| \le 1$, both lie in $R_S$ (Lemma 13.1.8(e)).

*Step 5: toric adjunction.* Let $I$ be the set of indices with $\varphi_i \ne 0$ and choose $i_0 \in I$ with $|\varphi_{i_0}||u|^{i_0}$ largest. For $i \in I$ the quotient
$$\frac{\varphi_i u^i}{\varphi_{i_0}u^{i_0}} = \frac{e_i}{e_{i_0}}\,x^{\alpha_i - \alpha_{i_0}} u^{i - i_0}$$
has absolute value at most $1$. Let $T \subseteq \mathbb Z^{1 + r}$ consist of the exponents $(i - i_0, \alpha_i - \alpha_{i_0})$ of those quotients that have absolute value less than $1$, together with the exponents $(1, 0)$ of $u$ and $(0, \epsilon_m)$ of the coordinates $x_m$, where $\epsilon_m$ is the $m$-th unit vector. All elements $(u, x)^a$ with $a \in T$ have absolute value less than $1$. The element $u$ is transcendental over $l$ with $|u| < 1$, and $l(u) = l(U)$ has the rational rank and the residue transcendence degree of $l$, because $(l, U)$ is a state. Proposition 13.2.3 (which uses here that $k$ is perfect) gives a chart $C'$ of $l(U)$ and a unit monomial $\zeta = (u, x)^\nu$ with $|\zeta| = 1$, such that every $(u, x)^a$ with $a \in T$ is $x'^{\alpha}\zeta^{\beta}$ with all entries of $\alpha$ positive, where $x'$ are the monomial coordinates of $C'$; $R_{C'}$ is the local ring at the centre of $R_S[x', \zeta]$; the kernel of $a \mapsto |(u, x)^a|$ on $\mathbb Z^{1 + r}$ is $\mathbb Z\nu$; and $C'$ has monomial denominators over $A[u]$.

*Step 6: $\psi(U)$ is a monomial.* By Step 5 the elements $u$ and $x_1, \ldots, x_r$ are monomials of $C'$, and so are the units $e_i$ of $R_S \subseteq R_{C'}$. Consider the sum
$$\Sigma = \sum_{i \in I} \frac{\varphi_i u^i}{\varphi_{i_0}u^{i_0}}, \qquad \varphi(u) = \varphi_{i_0}u^{i_0}\,\Sigma.$$
A term of absolute value $1$ has its exponent in the kernel $\mathbb Z\nu$, so it equals $(e_i/e_{i_0})\zeta^m$ for some integer $m$; it lies in $R_{C'}$ and has absolute value $1$, so it is a unit (Lemma 13.1.8(b)). A term of absolute value less than $1$ equals $(e_i/e_{i_0})x'^{\alpha}\zeta^{\beta}$ with $\alpha$ positive, so it lies in the maximal ideal of $R_{C'}$. Hence $\Sigma \in R_{C'}$. By Step 3, $|\varphi(u)| = |\varphi_{i_0}u^{i_0}|$, so $|\Sigma| = 1$ and $\Sigma$ is a unit of $R_{C'}$. Therefore $\psi(U) = \varphi(u) = e_{i_0}x^{\alpha_{i_0}}u^{i_0}\Sigma$ is a monomial of $C'$.

*Step 7: monomial denominators over $A[U]$.* The chart $C'$ has monomial denominators over $A[u]$. Every element of $A[u]$ is a polynomial $g(U - c)$ with coefficients in $A$, and if its degree is at most $N$, then $c_2^N g(U - c) \in A[U]$, because $c_2 c = c_1 \in A$. The element $c_2^N$ is a monomial of $S$, hence of $C'$ by Lemma 13.2.1(c), and it lies in $A[U]$. So every element of $A[u]$ has a monomial denominator in $A[U]$. Also $A[U] \subseteq R_{C'}$, since $A \subseteq R_S \subseteq R_{C'}$, $c \in R_S$ and $u \in R_{C'}$. Lemma 13.2.1(a) gives monomial denominators of $C'$ over $A[U]$.

*Step 8: adaptedness and the monomial $\beta$.* By Lemma 13.2.1(c) the elements of $\Psi$ and $c$ are monomials of $C'$. Apply toric refinement (Proposition 13.2.2) to $C'$ and the finite set of monomials consisting of $\Psi$, $u$, $\psi(U)$ and, if $c \ne 0$, $c$. The refined chart $C$ dominates $C'$ in the sense of Lemma 13.2.1(b), has monomial denominators over $R_{C'}$ and hence over $A[U]$ (Lemma 13.2.1(a)), and in it the elements of $\Psi$ and the quotient $u/c$, of absolute value $|U - c|/|U| < 1$, are adapted; $\psi(U)$ stays a monomial. If $c = 0$, then $u = U$ is a monomial and we take $\beta = U$. If $c \ne 0$, then $u/c \in R_C$ by Lemma 13.1.8(e), so $U/c = 1 + u/c \in R_C$, and we take $\beta = c$, which has $|\beta| = |U|$ by Step 2. So $C$ is a resolving chart for $(l, U, \psi; A, \Psi)$. $\square$

The theorem includes the states of distance $\delta = 0$, whose disc is the single point $U$ and whose potential is $0$ for every $\psi$. The hypothesis $|U| < 1$ is needed: toric adjunction (Proposition 13.2.3) adjoins an element of absolute value less than $1$, and for a unit start $|U| = 1$ the first step is Proposition 15.4.6, which replaces $U$ by a translate of absolute value less than $1$. The hypothesis that $l$ has LM is used once, in Step 4.

### Recentring

The tame step of Section 15.5 produces a resolving chart for $U - a$ over $l(a)$, and we need one for $U$. When $a$ is close to $U$, compared with $|U|$, the translation costs nothing: $a$ and $U$ have the same absolute value, and $U/a$ is $1$ plus a small element.

**Lemma 15.2.4 (recentring).** Let $l$ be a function field in $\Omega$, $U \in \Omega$ transcendental over $l$, $\psi \in l[Y]$ nonzero, $a \in l$ and $\rho > 0$ with
$$|U - a| < \rho \le |U| \le 1.$$
Suppose that for every affine model $A$ of $l$ and every finite $\Psi \subseteq l^\times$ there is a resolving chart for $(l, U - a, \psi(Y + a); A, \Psi)$. Then for every $A$ and $\Psi$ there are a resolving chart $C$ for $(l, U, \psi; A, \Psi)$ and a monomial $\beta$ of $C$ with $|\beta| < \rho$ and $(U - a)/\beta \in R_C$.

Node: SG0V101509 · Lean: `Singularity.Monomialization.resolvingChart_recentre`

*Proof.* Since $|U - a| < |U|$, we have $|a| = |U| > 0$, so $a \ne 0$. Fix $A$ and $\Psi$, and write $a = a_1/a_2$ with $a_1, a_2 \in A$ and $a_2 \ne 0$. Let $C_0$ be a resolving chart for $(l, U - a, \psi(Y + a); A, \Psi \cup \{a, a_2\})$. Since $|U - a| < 1$, Definition 15.2.1(iv) gives a monomial $\beta$ of $C_0$ with $|\beta| = |U - a| < \rho$ and $(U - a)/\beta \in R_{C_0}$.

The element $\psi(U) = \psi(Y + a)|_{Y = U - a}$ is a monomial of $C_0$, and the elements of $\Psi$ are adapted. The elements $a$ and $a_2$ are adapted monomials of absolute value at most $1$, so they lie in $R_{C_0}$, and $A[U] \subseteq R_{C_0}$ because $U = (U - a) + a$. The chart $C_0$ has monomial denominators over $A[U - a]$. An element of $A[U - a]$ of degree at most $N$ in $U - a$ becomes an element of $A[U]$ after multiplication by $a_2^N$, which is a monomial lying in $A[U]$. By Lemma 13.2.1(a), $C_0$ has monomial denominators over $A[U]$.

It remains to control $U$ when $|U| < 1$. Apply toric refinement (Proposition 13.2.2) to $C_0$ and the set $\{a, \beta\}$. In the refined chart $C$ the quotient $\beta/a$, of absolute value $|U - a|/|U| < 1$, is adapted, so it lies in $R_C$. Then
$$\frac{U}{a} = 1 + \frac{\beta}{a}\cdot\frac{U - a}{\beta} \in R_C,$$
and $a$ is a monomial with $|a| = |U|$. By Lemma 13.2.1(a) and (b), $C$ keeps the other properties of $C_0$: monomial denominators over $A[U]$, the adapted monomials of $\Psi$, the monomial $\psi(U)$, and the monomial $\beta$ with $(U - a)/\beta \in R_{C_0} \subseteq R_C$. So $C$ and $\beta$ are as required. $\square$

### A computed example

**Example 15.2.5 (potential zero for an arc).** Let $p \ne 2$, $l = k(x)$ with $|x| = e^{-1}$, choose $h_0 \in x^5k[[x]]$ transcendental over $k(x)$, and put
$$U = x + x^3 + h_0, \qquad \psi = Y^2 - x^2.$$
The absolute value on $k(x, U)$ is the order of vanishing in $x$ of the power series: $l(U)$ has rational rank $1$ and residue field $k$, like $l$, so $(k(x), U)$ is a state with $|U| = |x|$. We construct a resolving chart for $A = k[x]$ and $\Psi = \{x\}$, small for $h = Y$.

*The disc.* The truncations of $U$ are elements of $l$ arbitrarily close to $U$, so $\delta = 0$. Hence $B_l(U) = \{U\}$ and $\mathrm{pot}(l, U, \psi) = 0$.

*The translation.* The zeros of $\psi$ are $\pm x$. The zero $x$ is separated from $U$ by itself: $c_x = x$, with $|U - x| = |x|^3$. The zero $-x$ has $|U + x| = |2x| = |x|$, and $c_{-x} = 0$ will do. So $c = x$, $u = U - x = x^3 + h_0$ with $|u| = |x|^3$, and
$$\varphi(Y) = \psi(Y + x) = Y^2 + 2xY.$$
Here $|\varphi_1 u| = |2x \cdot u| = |x|^4$ and $|\varphi_2 u^2| = |x|^6$, so the dominant index is $i_0 = 1$, and $|\psi(U)| = |x|^4$ as Step 3 predicts.

*The adjunction.* The chart of $l$ is $S = (k[x]_{(x)}; x;\,;\,)$. The kernel of $(n, m) \mapsto |u^nx^m| = e^{-(3n + m)}$ on $\mathbb Z^2$ is generated by $\nu = (1, -3)$, so $\zeta = u/x^3 = 1 + h_0/x^3$, with $|\zeta| = 1$ and residue $\bar\zeta = 1$. The minimal polynomial of $\bar\zeta$ over $k$ is $Y - 1$, so the corank coordinate is $\zeta - 1$, and the chart is
$$C = (k[x, \zeta]_{(x, \zeta - 1)}; x; \zeta - 1;\,).$$
It is a regular local ring of dimension $2$ with fraction field $k(x, \zeta) = k(x, U)$, its maximal ideal is generated by the monomial coordinate $x$ and the corank coordinate $\zeta - 1$, and $1 + 1 = 2 = \mathrm{trdeg}_k\, k(x, U)$.

*The monomial.* In $C$,
$$\psi(U) = \varphi(u) = u(u + 2x) = x^3\zeta(x^3\zeta + 2x) = 2x^4\zeta\Big(1 + \frac{x^2\zeta}{2}\Big),$$
and $2\zeta(1 + x^2\zeta/2)$ is a unit of $R_C$. So $\psi(U)$ is $x^4$ times a unit.

*Denominators.* Since $\zeta = (U - x)/x^3$, an element $g/h$ of $R_C$, with $g, h \in k[x, \zeta]$ of degree at most $N$ in $\zeta$ and $h(0, 1) \ne 0$, satisfies $x^{3N}g \in k[x, U]$, and $b = x^{3N}h$ is a monomial (a unit times $x^{3N}$) lying in $k[x, U]$, with $(g/h)\,b = x^{3N}g$. So $C$ has monomial denominators over $A[U] = k[x, U]$.

*The monomial $\beta$ and smallness.* We have $U/x = 1 + x^2\zeta \in R_C$, so $\beta = x$, as Step 8 predicts with $c = x$. The element $x \in \Psi$ is the full monomial, hence adapted. Finally $h(U) = U = x(1 + x^2\zeta)$ is a multiple of the full monomial, so $C$ is small for $h = Y$.

Exercise 15.7.8 asks for the same computation with $\psi = Y^3 - x^3$. With Theorem 15.2.3 we have the base case of the induction: a state of potential $0$ over a base with LM has resolving charts. The rest of the chapter reduces positive potential to this case in the tame case, and the two chapters that follow do so in the wild cases, in case W-out by Statement O, which is proved in Lean, and in case W-in under Statement X, which is proved in Lean over perfect fields.
