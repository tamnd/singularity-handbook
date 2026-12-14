---
title: The dichotomy
nodes: [SG0V101708, SG0V101709, SG0V10170A, SG0V10170B, SG0V10170C, SG0V10170D, SG0V10170E, SG0V10170F, SG0V10170G, SG0V10170V, SG0V10170W, SG0V10170X]
sources: [EP, BGR, Kuh10b, Mat, Lip78, CP08, CP09, CJS20, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The dichotomy

Theorem 14.4.1 needs a terminal pair (Definition 14.2.1) for every function field of positive corank. Two situations occur. Either some coordinate is a limit of algebraic functions of the other coordinates, as $y$ is a limit of polynomials in $x$ for the arc valuation; then the valuation itself exhibits $L$, up to henselization, as a one variable extension of a field that already has all the values and residues of $L$, and this is a terminal pair. Or every coordinate stays at positive distance, and then all derivations are bounded by Theorem 17.1.6. The first branch is proved in this section in full. For the second we state the existence of terminal pairs as Statement T. Example 17.2.6 shows that the second branch is not empty: there are function fields of corank $1$ with bounded derivations. The last subsection shows that a monomial chart gives a terminal pair in either branch, and [proves Statement T in transcendence degree at most $3$ from resolution theorems proved outside the book]{.unproved latex-cmd="hbwarn"}.

### Separable descent of henselizations

The terminal pair in the first branch is built from separable algebraic elements over the other coordinates. The next lemma shows that finitely many of them suffice.

**Lemma 17.2.1 (separable descent of henselizations).** Let $K$ and $M$ be subfields of $\Omega$ finitely generated over $k$, let $M^s$ be the separable closure of $M$ in $\Omega$, and let $T \in \Omega$. Assume $M \subseteq K^h$, $T \in K^h$ and $K \subseteq (M^s(T))^h$. Then there is a field $l$, finitely generated over $k$, with $M \subseteq l \subseteq M^s \cap K^h$ and $(l(T))^h = K^h$.

Node: SG0V101708 · Lean: `Singularity.Monomialization.exists_separableDescent`

*Proof.* Step 1: a henselian field between. Put $H = K^h$, $E = M^s \cap H$ and $F = (E(T))^h$. Since $E \subseteq H$, $T \in H$ and $H$ is henselian, (H2) gives $F \subseteq H$. Also $M \subseteq E$, since $M \subseteq H$ and $M \subseteq M^s$.

Step 2: $K$ lies in the compositum $FM^s$. The field $FM^s$ is algebraic over the henselian field $F$, so it is henselian (H2). It contains $M^s(T)$, hence $(M^s(T))^h$ by (H2), hence $K$.

Step 3: $K \subseteq F$. Let $a \in K$. By Step 2, $a \in F(\gamma_1, \dots, \gamma_r)$ for finitely many $\gamma_i \in M^s$. The extension $M(\gamma_1, \dots, \gamma_r)/M$ is finite and separable, so it has a primitive element $\gamma \in M^s$, and $a \in F(\gamma)$ since $M \subseteq F$. Let $g$ be the minimal polynomial of $\gamma$ over $H$. Its roots are conjugates of $\gamma$ over $M$, and these lie in $M^s$, because the separable closure of $M$ in the algebraically closed field $\Omega$ contains all conjugates of its elements. So the coefficients of $g$ lie in $M^s \cap H = E \subseteq F$. A factorization of $g$ over $F$ would be one over $H \supseteq F$, so $g$ is also the minimal polynomial of $\gamma$ over $F$, and with $m = \deg g$ the elements $1, \gamma, \dots, \gamma^{m-1}$ form a basis both of $F(\gamma)$ over $F$ and of $H(\gamma)$ over $H$. Write $a = \sum_{j<m}a_j\gamma^j$ with $a_j \in F$. Since $a \in K \subseteq H$, the expression $a = a\cdot\gamma^0$ is also a representation of $a$ in the basis over $H$, and the $a_j$ lie in $F \subseteq H$; by uniqueness of coordinates over $H$, $a_0 = a$. Hence $a \in F$.

Step 4: $K^h = (E(T))^h$. By Step 3, $F$ is a henselian field containing $K$, so $K^h \subseteq F$ by (H2), and $F \subseteq H = K^h$ by Step 1.

Step 5: finitely many elements suffice. For a finite subset $S \subseteq E$ put $F_S = (M(S)(T))^h$. The fields $F_S$ form a directed system contained in $F$, and their union $U$ is a field containing $E(T)$. The field $U$ is henselian: if $z$ is algebraic over $U$, its minimal polynomial over $U$ has its coefficients in some $F_S$, so every conjugate of $z$ over $U$ is a conjugate over $F_S$ and has the absolute value of $z$ (H3 for $F_S$), and (H3) for $U$ applies. So $F \subseteq U$ by (H2), and $U = F = K^h$. Now $K = k(b_1, \dots, b_m)$ is finitely generated, and each $b_i$ lies in some $F_{S_i}$. For $S = S_1 \cup \dots \cup S_m$ the henselian field $F_S$ contains $K$, so $K^h \subseteq F_S \subseteq K^h$. The field $l = M(S)$ is finitely generated over $k$ and satisfies $M \subseteq l \subseteq E = M^s \cap K^h$ and $(l(T))^h = F_S = K^h$. $\square$

The field $l$ need not be contained in $K$; it is contained in $K^h$. Definition 14.2.1 allows this, and the one variable step of Section 17.4 works over $l$.

### A zero distance gives a terminal pair

**Proposition 17.2.2 (a zero distance gives a terminal pair).** Let $L$ be a function field in $\Omega$ of transcendence degree $n$, $t_1, \dots, t_n$ a separating transcendence basis of $L/k$, and $M_i$, $C_i$, $\varrho_i$ as in Definition 17.1.3. If $\varrho_i = 0$, there is a field $l$, finitely generated over $k$, with $M_i \subseteq l \subseteq M_i^s \cap L^h$, such that $(l, t_i)$ is a terminal pair for $L$.

Node: SG0V101709 · Lean: `Singularity.Monomialization.exists_isTerminalPair_of_coordinateDistance_eq_zero`

Lean: in the big field, with $l$ also inside the separable closure of $k(t_j : j \ne i)$, as in Lemma 17.2.1.

*Proof.* Write $x = t_i$, $M = M_i$, $C = C_i$, and let $M^s \subseteq C$ be the separable closure of $M$ in $\Omega$.

Step 1: the absolute value is nontrivial on $M$, and $\operatorname{dist}(x, M^s) = 0$. Suppose $|\cdot|$ is trivial on $M$. Then it is trivial on $C$: if $c \in C$ is nonzero with $c^m + a_{m-1}c^{m-1} + \dots + a_0 = 0$, $a_j \in M$, then $|c| > 1$ would make $|c^m|$ larger than every other term, so $|c| \le 1$, and the same argument for $c^{-1}$ gives $|c| = 1$. Since $\varrho_i = 0$ there are $c_m \in C$ with $|x - c_m| \to 0$; then $|c_m - c_{m'}| < 1$ for large $m, m'$, which forces $c_m = c_{m'}$, so the $c_m$ are eventually equal to some $c \in C$ with $|x - c| = 0$. This contradicts the transcendence of $x$ over $M$. So $|\cdot|$ is nontrivial on $M$, and by (H7) $M^s$ is dense in $C$. Hence $\operatorname{dist}(x, M^s) = \operatorname{dist}(x, C) = 0$.

Step 2: $L \subseteq (M^s(x))^h$. Let $\hat C$ be the closure of $C$ in $\Omega$. It is algebraically closed, since the completion of an algebraically closed valued field is algebraically closed [BGR, Proposition 3.4.1/3], and it contains $x$ by Step 1, hence $k(t) = M(x)$. Since $L$ is algebraic over $k(t)$, $L \subseteq \hat C$. By Step 1, $\hat C$ is also the closure of $M^s$, so every element of $L$ lies in the closure of $M^s(x)$. Every element of $L$ is separable algebraic over $k(t) \subseteq M^s(x)$, hence over $M^s(x)$. By (H1), $L \subseteq (M^s(x))^h$.

Step 3: the field $l$. Lemma 17.2.1 applies with $K = L$, $M$, and $T = x$: indeed $M \subseteq L \subseteq L^h$, $x \in L^h$, and $L \subseteq (M^s(x))^h$ by Step 2. It gives $l$, finitely generated over $k$, with $M \subseteq l \subseteq M^s \cap L^h$ and $(l(x))^h = L^h$. Since $l$ is algebraic over $M$, $\operatorname{trdeg} l = n - 1$, and $|\cdot|$ is nontrivial on $l$ by Step 1, so $l$ is a function field in $\Omega$.

Step 4: the invariants. Henselization is immediate (H1), so $l(x)$, $L^h$ and $L$ have the same value group and residue field. It remains to show $\operatorname{rr}(l(x)) = \operatorname{rr}(l)$ and $s(l(x)) = s(l)$. Let $z = P(x)/Q(x) \in l(x)$ be nonzero, $P, Q \in l[X]$. The separable closure of $l$ in $\Omega$ is $M^s$, and $\operatorname{dist}(x, M^s) = 0$. By continuity of polynomials we may choose $c \in M^s$ with $|P(x) - P(c)| < |P(x)|$ and $|Q(x) - Q(c)| < |Q(x)|$; then $w = P(c)/Q(c)$ satisfies $|z - w| < |z|$. So $|z| = |w|$, and if $|z| = 1$, then $z$ and $w$ have the same residue. Since $w$ lies in the finite extension $l(c)$ of $l$, its value lies in the divisible hull of $|l^\times|$ and, if $|w| = 1$, its residue is algebraic over the residue field of $l$ [EP, Theorem 3.3.4]. Hence the value group of $l(x)$ lies in the divisible hull of that of $l$, and its residue field is algebraic over that of $l$: $\operatorname{rr}(l(x)) = \operatorname{rr}(l)$ and $s(l(x)) = s(l)$. Together with $\operatorname{trdeg} l + 1 = n$ and $(l(x))^h = L^h$, this says that $(l, x)$ is a terminal pair for $L$. $\square$

**Theorem 17.2.3 (unbounded derivations give a terminal pair).** Let $L$ be a function field in $\Omega$. If $L$ does not have bounded derivations, then $L$ has a terminal pair.

Node: SG0V10170A · Lean: `Singularity.Monomialization.exists_isTerminalPair_of_not_hasBoundedDerivations`

*Proof.* Choose a separating transcendence basis $t_1, \dots, t_n$ of $L/k$ (Lemma 17.1.2). By Theorem 17.1.6 some coordinate distance $\varrho_i$ is $0$, and Proposition 17.2.2 gives a terminal pair. $\square$

**Corollary 17.2.4 (corank $0$ gives bounded derivations).** Every function field $L$ in $\Omega$ with $\operatorname{cork}(L) = 0$ has bounded derivations; equivalently (Proposition 17.1.7), its valuation is thick.

Node: SG0V10170B · Lean: `Singularity.Monomialization.hasBoundedDerivations_of_corank_eq_zero`

Lean: in the big field, with $\Omega$ algebraically closed. The form with thickness, through Proposition 17.1.7, is `Singularity.Monomialization.exists_isThickValuation_of_corank_eq_zero`.

*Proof.* Otherwise Theorem 17.2.3 gives a terminal pair, and Lemma 14.2.2 gives $\operatorname{cork}(L) \ge 1$. $\square$

Corollary 17.2.4 extends Proposition 16.4.3, which treats discrete valuations, to all valuations of corank $0$; E4 is an instance that is not discrete.

**Example 17.2.5 (the arc valuation).** Let $L = k(x, y) \subseteq \Omega$ with $x = t$ and $y = f(t)$, where $f \in tk[[t]]$ is transcendental over $k(t)$; this is the arc valuation $y \mapsto f(x)$ with $|x| = e^{-1}$. We saw in Section 17.1 that $\varrho_y = 0$ for the basis $(x, y)$, and that $\partial_y$ is unbounded. Proposition 17.2.2 produces a terminal pair $(l, y)$ with $k(x) \subseteq l$; here $l = M_y = k(x)$ already works. Indeed $l(y) = L$, and $L \subseteq k((t))$ has value group $\mathbb Z\log|x|$ and residue field $k$, like $k(x)$; so $\operatorname{rr}(k(x)) = \operatorname{rr}(L) = 1$ and $s(k(x)) = s(L) = 0$, and $\operatorname{trdeg} k(x) + 1 = 2$.

Node: SG0V10170C · Lean: in parts, below

Lean: the terminal pair, for any $f \in k((t))$ transcendental over $k(t)$, is `Singularity.Monomialization.arc_terminalPair`. The two facts recalled from Section 17.1 are proved for any $k$ and any such $f$: $\partial_y$ is unbounded by `Singularity.Monomialization.not_bounded_derivation_arc`, so that $k(t, f)$ does not have bounded derivations, `Singularity.Monomialization.not_hasBoundedDerivations_arc`, and $\varrho_y = 0$ is `Singularity.Monomialization.coordinateDistance_arc`, with the distance $0$ of the state $(k(t), y)$ as `Singularity.Monomialization.distance_arc`.

### Corank one with bounded derivations

The next example shows that Theorem 17.2.3 does not cover all fields of positive corank.

**Example 17.2.6 (corank one with bounded derivations).** Let $\ell_1 < \ell_2 < \cdots$ be the prime numbers different from $p$, put $q_m = 1 - 1/\ell_m$, and let
$$x = t, \qquad y = \sum_{m \ge 1}t^{q_m} \in k((t^{\mathbb Q})) \subseteq \Omega,$$
a Hahn series whose support $\{q_1 < q_2 < \cdots\}$ is well ordered with supremum $1$. Let $L = k(x, y)$ and let $C$ be the algebraic closure of $k(x)$ in $\Omega$. Then:

1. every $z \in C$ satisfies $|y - z| > |x|$, and $\operatorname{dist}(y, C) = |x| = e^{-1}$; in particular $y$ is transcendental over $k(x)$;
2. $\operatorname{rr}(L) = 1$, $s(L) = 0$ and $\operatorname{cork}(L) = 1$;
3. $L$ has bounded derivations: $|\partial_yg| \le e|g|$ and $|\partial_xg| \le e^{1 + 1/\ell_1}|g|$ for all $g \in L$, where $\partial_x, \partial_y$ are the partial derivatives for the basis $(x, y)$; so $L$ is thick;
4. $(k(x), y)$ is a terminal pair for $L$.

Node: SG0V10170D · Lean: in parts, below

Lean: in $\Omega = \kappa((t^{\mathbb R}))$, for $y$ built from any increasing sequence of primes, (2) is `Singularity.Charts.CorankOnePoint.corank_corankOne` and (4) is `Singularity.Charts.CorankOnePoint.isTerminalPair_corankOne`, from `Singularity.Charts.CorankOnePoint.corank_adjoin_pair` and `Singularity.Charts.CorankOnePoint.isTerminalPair_adjoin_pair` for any $y$ with rational exponents and coefficients in $k$ that is transcendental over $k[x]$. That $y$ is transcendental is `Singularity.Charts.CorankOnePoint.transcendental_tail`. Part (1) is `Singularity.Charts.CorankOnePoint.distance_algebraicClosure_tail`, with `Singularity.Charts.CorankOnePoint.absVal_x_lt_absVal_sub_of_isAlgebraic` and `Singularity.Charts.CorankOnePoint.not_isAlgebraic_tail`. Part (3), when every $\ell_m$ is nonzero in $k$ and $\Omega$ is algebraically closed, is `Singularity.Charts.CorankOnePoint.hasBoundedDerivations_corankOne`, with `Singularity.Charts.CorankOnePoint.exists_partials`, `Singularity.Charts.CorankOnePoint.absVal_partial_y_le`, `Singularity.Charts.CorankOnePoint.absVal_partial_x_le`, `Singularity.Charts.CorankOnePoint.eulerDerivation` and `Singularity.Charts.CorankOnePoint.support_subset_unitDenom`.

*Proof.* (1) For $N \ge 0$ let $y_N = \sum_{m \le N}t^{q_m}$ and $L_N = \ell_1\cdots\ell_N$. Then $y_N \in k(t^{1/L_N}) \subseteq C$, and $|y - y_N| = e^{-q_{N+1}} \to e^{-1}$, so $\operatorname{dist}(y, C) \le e^{-1}$. Now let $z \in C$, of degree $d$ over $k(x)$, and choose $N$ with $\ell_{N+1} > d$. Suppose $|y - z| < e^{-q_{N+1}}$. Since $y - y_N = t^{q_{N+1}} + (\text{terms of larger exponent})$ has absolute value $e^{-q_{N+1}}$, the ultrametric inequality gives $|z - y_N| = e^{-q_{N+1}}$. The field $F_N = k(t^{1/L_N})$ is a rational function field in $t^{1/L_N}$ with value group $\frac{1}{L_N}\mathbb Z$ (in additive notation, $-\log|\cdot|$), and $F_N(z)$ has degree at most $d$ over $F_N$. Its value group contains $\frac{1}{L_N}\mathbb Z$ and $q_{N+1} = 1 - 1/\ell_{N+1}$, hence $\frac{1}{L_N}\mathbb Z + \frac{1}{\ell_{N+1}}\mathbb Z = \frac{1}{L_N\ell_{N+1}}\mathbb Z$, since $\ell_{N+1}$ is prime to $L_N$. So the ramification index of $F_N(z)/F_N$ is at least $\ell_{N+1} > d$, which contradicts the fundamental inequality [EP, Theorem 3.3.4]. Hence $|y - z| \ge e^{-q_{N+1}} > e^{-1}$. If $y$ were algebraic over $k(x)$, $z = y$ would give $0 > e^{-1}$; so $y$ is transcendental.

(2) $L$ lies in the Hahn field $k((t^{\mathbb Q}))$, whose value group is $\mathbb Q$ and whose residue field is $k$. So the value group of $L$ is a nonzero subgroup of $\mathbb Q$ and its residue field is $k$: $\operatorname{rr}(L) = 1$ and $s(L) = 0$. By (1), $\operatorname{trdeg} L = 2$, and $\operatorname{cork}(L) = 2 - 1 - 0 = 1$.

(3) The derivation in $y$. The coordinate distance $\varrho_y$ is $\operatorname{dist}(y, C) = e^{-1}$ by (1). Since $L = k(x, y)$, Theorem 17.1.6 with $g = 1$ gives $|\partial_yg| \le \varrho_y^{-1}|g| = e|g|$.

The derivation in $x$. We do not compute $\varrho_x$; instead we use an Euler operator. Let $\mathbb Z_{(p)}$ be the ring of rationals with denominator prime to $p$, and let $q \mapsto \bar q$ be the reduction map $\mathbb Z_{(p)} \to \mathbb F_p$, a ring homomorphism. The exponents $1$ and $q_m$ lie in $\mathbb Z_{(p)}$, since $\ell_m \ne p$, so $L$ lies in the Hahn field $H = k((t^{\mathbb Z_{(p)}}))$. Define $E : H \to H$ by $E(\sum_qa_qt^q) = \sum_q\bar qa_qt^q$. It is $k$-linear, and it is a derivation: the coefficient of $t^q$ in a product $gh$ is $\sum_{q_1 + q_2 = q}a_{q_1}b_{q_2}$, a finite sum, and $\bar q = \bar q_1 + \bar q_2$ for each term. Its support is contained in that of its argument, so $|Eg| \le |g|$. Restricted to $L$, $E$ is a $k$-derivation $L \to \Omega$ with $E(x) = x$ and $E(y) = y'$, where $y' = \sum_m\bar q_mt^{q_m}$ has $|y'| \le e^{-q_1}$. The derivations $E$ and $x\partial_x + y'\partial_y$ of $L$ agree on $x$ and $y$, so they are equal (as in the proof of Lemma 17.1.2). Hence, for $g \in L$,
$$|x|\,|\partial_xg| = |Eg - y'\partial_yg| \le \max(|g|,\ e^{-q_1}e|g|) = e^{1/\ell_1}|g|,$$
since $e^{1 - q_1} = e^{1/\ell_1} > 1$. So $|\partial_xg| \le e^{1 + 1/\ell_1}|g|$. By Lemma 17.1.2, $L$ has bounded derivations, and by Proposition 17.1.7 it is thick.

(4) $\operatorname{trdeg} k(x) + 1 = 2 = \operatorname{trdeg} L$, $k(x)(y) = L$, and $k(x) \subseteq k((t))$ has rational rank $1$ and residue field $k$, as $L$ does by (2). $\square$

So $L$ has positive corank and bounded derivations: Theorem 17.2.3 does not apply. A terminal pair exists anyway, and here it is visible. Statement T below asks for a terminal pair for every field in this situation.

**Remark 17.2.7 (the translation flow).** The field of Example 17.2.6 is the corank one point of Example 18.3.9. There the translation $g(x, y) \mapsto g(x, y + \tau)$ along $y$ is studied as an approximate additive flow in the sense of Definition 18.3.4, of radius $e^{-1} = \varrho_y$. The coincidence of the radius with the coordinate distance is not an accident: by Lemma 17.1.4 applied to the Hasse derivatives along $y$, the $m$-th coefficient of the translation is bounded by $\varrho_y^{-m}$ (Exercise 17.8.9). Approximate additive flows are the subject of Part V; we only record that the bounded branch of the dichotomy is where they live.

### Two choices of terminal pair

A field may have several terminal pairs, and the choice changes how hard the one variable step is. The next example, over the base of Kuhlmann used in Chapter 16, shows two choices for one field: one leads to the wild case W-in, the other to the case of potential zero.

**Example 17.2.8 (two choices of terminal pair).** Let $E_0 = k(u, w) \subseteq k((u^{\mathbb Z[1/p]}))$ be the base of Example 16.1.2, with $|u| = e^{-1}$, value group $|u|^{\mathbb Z[1/p]}$, residue field $k$ and transcendence degree $2$; we take $u = t$, so that $E_0 \subseteq \Omega$. Let $s \in \Omega$ be a root of $X^p - uX - u^{-1}$, so $|s| = e^{1/p}$. Let $\varphi \in u^2k[[u]]$ be transcendental over $E_0(s)$, chosen as in Example 16.6.5, and put $t_0 = s + \varphi$ and $F = E_0(t_0)$. Then:

1. $(E_0, t_0)$ is a terminal pair for $F$;
2. $(E_0(s), t_0)$ is a terminal pair for $F$, and $\operatorname{dist}(t_0, E_0(s)) = 0$.

Node: SG0V10170E · Lean: none

*Proof.* The element $t_0$ is transcendental over $E_0$: otherwise $\varphi = t_0 - s$ would be algebraic over $E_0(s)$. So $\operatorname{trdeg} F = 3$, and $\operatorname{trdeg} E_0 = \operatorname{trdeg} E_0(s) = 2$.

(1) Here $E_0(t_0) = F$, so it remains to compare invariants. Let $\varphi_N \in k[u]$ be the truncation of $\varphi$ at degree $N$. Then $s + \varphi_N \in E_0(s)$ and $|t_0 - (s + \varphi_N)| = |\varphi - \varphi_N| \to 0$, so $\operatorname{dist}(t_0, E_0(s)) = 0$. The argument of Step 4 of the proof of Proposition 17.2.2, with $l = E_0(s)$, $x = t_0$ and $c = s + \varphi_N$ for large $N$, shows that every value and every residue of $E_0(s)(t_0)$ is the value or residue of an element of $E_0(s)$. So $E_0(s, t_0)$ and $E_0(s)$ have the same value group and residue field. Since $E_0(s)$ is algebraic over $E_0$, $\operatorname{rr}(E_0(s)) = \operatorname{rr}(E_0) = 1$ and $s(E_0(s)) = s(E_0) = 0$. Since $F \subseteq E_0(s, t_0)$ and $E_0(s,t_0)$ is algebraic over $F$, the same invariants hold for $F$. This proves (1).

(2) The polynomial $X^p - uX - u^{-1}$ is separable, its derivative being $-u \ne 0$. Its roots are $s + \epsilon$ with $\epsilon^p = u\epsilon$, that is, $\epsilon = 0$ or $\epsilon^{p-1} = u$; so two distinct roots are at distance $|u|^{1/(p-1)} = e^{-1/(p-1)}$. Since $|t_0 - s| = |\varphi| \le e^{-2} < e^{-1/(p-1)}$, Krasner's lemma (H4) gives $s \in F^h(t_0) = F^h$. Hence $F \subseteq E_0(s)(t_0) \subseteq F^h$ and $(E_0(s)(t_0))^h = F^h$ by (H2). The invariants were compared in (1), and $\operatorname{dist}(t_0, E_0(s)) = 0$ was shown there. $\square$

Now normalize as in Lemma 14.2.4 with $U = ut_0$, so $|U| = e^{-1 + 1/p} < 1$.

*The second choice.* The state $(E_0(s), U)$ has distance $\delta = |u|\operatorname{dist}(t_0, E_0(s)) = 0$. Since $U \notin E_0(s)$, the disc $B_{E_0(s)}(U)$ of Definition 15.1.1 is $\{U\}$, and since $U$ is transcendental over $E_0(s)$, no nonzero $\psi \in E_0(s)[Y]$ vanishes there. So every potential is $0$, and Theorem 15.2.3 gives resolving charts at once, given local monomialization of $E_0(s)$.

*The first choice.* The state $(E_0, U)$ is the state of Example 16.6.5, with $\chi = \varphi$. The computation there, which uses the facts on $E_0$ recorded in Section 16.1, finds the polynomial $\psi = Y^p - u^pY - u^{p-1}$ with all $p$ roots in the disc, so potential $p$, and a Krasner pair in case W-in. Along this choice the one variable step passes through the inside step, Statement X.

So the difficulty of the one variable step depends on the terminal pair, while its truth does not: Theorem 13.3.7 transfers local monomialization between fields with the same henselization. This is one reason why Statement T asks only for the existence of some terminal pair.

### Statement T

**Statement 17.2.9 (Statement T, terminal pairs under bounded derivations).** Let $n \ge 1$. Every function field $L$ in $\Omega$ with $\operatorname{trdeg} L \le n$, $\operatorname{cork}(L) > 0$ and bounded derivations has a terminal pair.

Node: SG0V10170F · Lean: `Singularity.Monomialization.StatementT`

We write $\mathrm T_n$ for the Statement with a given $n$ (over a given perfect field $k$), and Statement T for all $n$ and all perfect $k$. By Theorem 17.2.3, Statement T is equivalent to the assertion that every function field in $\Omega$ of positive corank has a terminal pair, which is hypothesis (iii) of Theorem 14.4.1.

[The book proves $\mathrm T_n$ for $n \le 3$ through monomial charts (Corollary 17.2.14), citing resolution of surfaces for $n = 2$ and resolution of threefolds for $n = 3$]{.unproved latex-cmd="hbwarn"}. For $n \ge 4$ it does not prove Statement T. The route through charts then needs resolution in dimension $n$, which is what the book sets out to prove (Remark 17.2.15), and the only other route we know goes through Part V. By Proposition 17.1.7, the fields in Statement T are the thick ones of positive corank, that is, those with $\operatorname{rr}(L) + s(L) < \operatorname{trdeg} L$ and bounded derivations. These are exactly the fields to which Statement F (Section 19.1) attaches an approximate additive flow. Over a perfect field such a flow does produce a terminal pair: Question 25.2.2 has a positive answer, by a proof in Lean outlined in Section 19.3. Statement F is open, so this does not prove Statement T.

**Remark 17.2.10 (what Statement T does and does not follow from).** Statement T is not a consequence of Statements O and X, which concern the one variable step and assume a terminal pair is given. Theorem 17.2.3 does not cover it either, since in Statement T all derivations are bounded. Proposition 17.2.12 below derives a terminal pair from a monomial chart, and [Corollary 17.2.14 proves $\mathrm T_n$ for $n \le 3$ in this way, with charts that come from resolution theorems proved outside the book]{.unproved latex-cmd="hbwarn"}. For $n \ge 4$ this route is circular (Remark 17.2.15). So Statement M in transcendence degree $n \ge 4$, as proved in this Part (Theorem 17.5.1), rests on Statement $\mathrm T_n$, and the only known approach to $\mathrm T_n$ for $n \ge 4$ that does not presuppose resolution in dimension $n$ is through Statement F. As text, Part IV does not use Part V; as mathematics, the two parts are not independent.

**Question 17.2.11 (transcendence degree two).** Let $L$ be a function field in $\Omega$ of transcendence degree $2$ and corank $1$ (so $\operatorname{rr}(L) = 1$ and $s(L) = 0$) with bounded derivations. Does $L$ have a terminal pair, by an argument that does not use Statement F?

Node: SG0V10170G · Lean: none

A function field of transcendence degree $2$ has corank at most $1$, because $\operatorname{rr}(L) \ge 1$. So a positive answer is Statement $\mathrm T_2$, and with Statements O and X in transcendence degree $1$ it would give local monomialization in transcendence degree $2$ by the method of this Part alone. If $L$ is purely transcendental over a subfield with the same invariants, as in Example 17.2.6, the answer is immediate; the difficulty lies with fields $L$ that are not of this form. [Corollary 17.2.14(a) below answers the Question positively for all such $L$: a monomial chart exists by resolution of surfaces, and it gives a terminal pair by Proposition 17.2.12]{.unproved latex-cmd="hbwarn"}. The argument uses neither Statement F nor the hypothesis of bounded derivations.

### Monomial charts give terminal pairs

A terminal pair can also be read off from a monomial chart, whether or not the derivations are bounded. By Lemma 13.3.3 a chart presents the field as an étale extension of a polynomial ring, generated by one element $\theta$ with minimal polynomial $G$. If we set the monomial and corank coordinates equal to $0$ in the coefficients of $G$, a polynomial over the residue coordinates remains, and its Hensel root $\theta_0$ near $\theta$ is algebraic over the residue coordinates. Replacing $\theta$ by $\theta_0$ and leaving out the last corank coordinate gives a subfield of $K^h$ with all the values and residues of $K$, over which $K$ is, up to henselization, an extension in one variable. The construction needs a chart, so it helps only where charts are known to exist; Remark 17.2.15 says where that is.

**Proposition 17.2.12 (a monomial chart gives a terminal pair).** Let $K$ be a function field in $\Omega$ with $\operatorname{cork}(K) \ge 1$, and let $C = (R;\ x_1, \dots, x_r;\ y_1, \dots, y_c;\ W_1, \dots, W_s)$ be a monomial chart of $K$. Let $\theta$ and $G$ be as in Lemma 13.3.3(c), and let $G_0 \in k[W][X]$ be the polynomial obtained from $G$ by setting $x_1, \dots, x_r, y_1, \dots, y_c$ equal to $0$ in its coefficients. Then $G_0$ has a Hensel root $\theta_0$ near $\theta$ over $k[x, y, W, \theta]$, with $|\theta_0 - \theta| < 1$; it lies in $K^h$ and is separable algebraic over $k(W)$. Put
$$l = k(x_1, \dots, x_r, y_1, \dots, y_{c - 1}, W_1, \dots, W_s, \theta_0), \qquad T = y_c.$$
Then $(l, T)$ is a terminal pair for $K$, $l \subseteq K^h$, and $\operatorname{cork}(l) = c - 1$.

Node: SG0V10170V · Lean: `Singularity.Monomialization.exists_isTerminalPair_of_isMonomialChart_of_root`

Lean: for $\Omega$ algebraically closed and every $\theta$ and $G$ as in Lemma 13.3.3(c), `Singularity.Monomialization.exists_isTerminalPair_of_isMonomialChart_of_root`: $G_0$ has a Hensel root $\theta_0 \in K^h$ near $\theta$ with $|\theta_0 - \theta| < 1$, separable algebraic over $k(W)$, and $(l, y_c)$ is a terminal pair with $l \subseteq K^h$ and $\operatorname{cork}(l) = c - 1$.

*Proof.* Let $n = \operatorname{trdeg}_kK$ and $z = (z_1, \dots, z_n) = (x, y, W)$. By (C4), $c = \operatorname{cork}(K) \ge 1$, so the coordinate $y_c$ exists. The elements of $R$ have absolute value at most $1$, because $R$ is dominated by $\mathcal O_K$ (Definition 13.1.3), and $z_1, \dots, z_n, \theta \in R$.

Step 1 (two estimates). Let $h \in k[z]$ be a coefficient of $G$ and $h_0 = h(0, 0, W)$ the coefficient of $G_0$ in the same degree. Then $h - h_0$ lies in the ideal $(x, y)k[z]$, so it is a finite sum of products of one of the $x_i$ or $y_j$ with an element of $k[z]$. Each $x_i$ and $y_j$ lies in $\mathfrak m_R$ by (C1), so it has absolute value less than $1$, and each element of $k[z]$ has absolute value at most $1$. By the ultrametric inequality $|h - h_0| < 1$. The coefficients of $G' - G_0'$ are integer multiples of those of $G - G_0$, so they also have absolute value less than $1$. Hence for every $u \in \Omega$ with $|u| \le 1$:

(E1) $|G(u) - G_0(u)| < 1$ and $|G'(u) - G_0'(u)| < 1$.

Next, let $P$ be a polynomial whose coefficients have absolute value at most $1$, and let $u, u' \in \Omega$ with $|u|, |u'| \le 1$. For every $i \ge 1$ we have $u^i - u'^i = (u - u')(u^{i - 1} + u^{i - 2}u' + \cdots + u'^{i - 1})$, and the second factor has absolute value at most $1$. So:

(E2) $|P(u) - P(u')| \le |u - u'|$.

We apply (E2) to $G'$, whose coefficients lie in $k[z]$, and to $G_0'$, whose coefficients lie in $k[W]$.

Step 2 (the root $\theta_0$). Let $A = k[z, \theta] \subseteq R$. It is a finitely generated $k$-subalgebra of $K$ whose elements have absolute value at most $1$. The polynomial $G$ is monic, and setting variables equal to $0$ in the coefficients does not change the leading coefficient $1$, so $G_0$ is monic, with coefficients in $k[W] \subseteq A$. By Lemma 13.3.3(c), $G(\theta) = 0$ and $|G'(\theta)| = 1$. So (E1) with $u = \theta$ gives $|G_0(\theta)| < 1$ and $|G_0'(\theta)| = 1$. Hence $|G_0(\theta)| < 1 = |G_0'(\theta)|^2$, and by Definition 13.3.1 the polynomial $G_0$ has a Hensel root $\theta_0$ near $\theta$ over $A$. It is the unique root of $G_0$ in $D^-(\theta, 1)$, so $|\theta_0 - \theta| < 1$, and therefore $|\theta_0| \le \max(|\theta|, |\theta_0 - \theta|) \le 1$. By the paragraph after Proposition 13.3.2, $\theta_0 \in K^h$. By (E2) for $G_0'$, $|G_0'(\theta_0) - G_0'(\theta)| \le |\theta_0 - \theta| < 1$, so $|G_0'(\theta_0)| = 1$. Thus $\theta_0$ is a simple root of $G_0 \in k[W][X]$, and it is separable algebraic over $k(W)$.

Step 3 (the field $l$ and condition 1). By Lemma 13.3.3(a), $z_1, \dots, z_n$ is a transcendence basis of $K/k$. So the $n - 1$ elements $x_1, \dots, x_r, y_1, \dots, y_{c - 1}, W_1, \dots, W_s$ are algebraically independent over $k$. The element $\theta_0$ is algebraic over $k(W)$, which is contained in the field generated by these $n - 1$ elements. Hence $\operatorname{trdeg}_kl = n - 1$, which is condition 1 of Definition 14.2.1. This is the place where it matters that $\theta_0$ is algebraic over $k(W)$ alone. The element $\theta$ is algebraic over $k(z)$, but in general not over $k(x, y_1, \dots, y_{c - 1}, W)$, and the field generated by $x, y_1, \dots, y_{c - 1}, W$ and $\theta$ can have transcendence degree $n$. The field $l$ is a subfield of $\Omega$, finitely generated over $k$. The absolute value of $K$ is not trivial, so its value group is a nontrivial subgroup of $\mathbb R_{>0}$; this group is torsion free, so $r = \operatorname{rr}(K) \ge 1$. Then $x_1 \in l$ and $|x_1| < 1$, so the absolute value of $l$ is not trivial, and $l$ is a function field in $\Omega$. Finally $l \subseteq K^h$, because $x, y, W \in K$ and $\theta_0 \in K^h$.

Step 4 (condition 2). We have $l(T) = k(z, \theta_0)$. This field lies in $K^h$ by Step 3, and $K^h$ is henselian, so $l(T)^h \subseteq K^h$ by (H2). For the other inclusion let $A' = k[z, \theta_0] \subseteq l(T)$. Its elements have absolute value at most $1$, since $|z_i| \le 1$ and $|\theta_0| \le 1$, and $G \in A'[X]$ is monic. Since $G_0(\theta_0) = 0$, (E1) with $u = \theta_0$ gives $|G(\theta_0)| < 1$. By (E2) for $G'$, $|G'(\theta_0) - G'(\theta)| \le |\theta_0 - \theta| < 1$, and $|G'(\theta)| = 1$, so $|G'(\theta_0)| = 1$. Hence $|G(\theta_0)| < 1 = |G'(\theta_0)|^2$, and $G$ has a Hensel root near $\theta_0$ over $A'$. It is the unique root of $G$ in $D^-(\theta_0, 1)$ (Definition 13.3.1 and the paragraph after it). The element $\theta$ is a root of $G$ with $|\theta - \theta_0| < 1$, so $\theta$ is this Hensel root, and $\theta \in l(T)^h$ by the paragraph after Proposition 13.3.2. By Lemma 13.3.3(c), $R$ is the local ring at the centre of $k[z, \theta]$, so $K = \operatorname{Frac}R = k(z, \theta) \subseteq l(T)^h$. The field $l(T)^h$ is henselian, so $K^h \subseteq l(T)^h$ by (H2). Hence $l(T)^h = K^h$.

Step 5 (condition 3). By (H1) the extension $K^h/K$ is immediate, so $|(K^h)^\times| = |K^\times|$ and $\kappa_{K^h} = \kappa_K$. Since $l \subseteq K^h$, we get $|l^\times| \subseteq |K^\times|$, so $\operatorname{rr}(l) \le \operatorname{rr}(K) = r$. Also $\mathcal O_l \subseteq \mathcal O_{K^h}$ and $\mathfrak m_l = \mathfrak m_{K^h} \cap l$, so $\kappa_l$ is a subfield of $\kappa_{K^h} = \kappa_K$, and $s(l) \le s(K) = s$. Conversely, $x_1, \dots, x_r \in l$, and their values are multiplicatively independent by (C2), so $\operatorname{rr}(l) \ge r$. The elements $W_1, \dots, W_s \in l$ have absolute value at most $1$. Their residues in $\kappa_l \subseteq \kappa_K$ are the images of the residues $\bar W_1, \dots, \bar W_s \in \kappa(R)$ under the map $\kappa(R) \to \kappa_K$, which is injective because $\mathcal O_K$ dominates $R$. By (C3) these residues are algebraically independent over $k$, so $s(l) \ge s$. Hence $\operatorname{rr}(l) = r$ and $s(l) = s$, which is condition 3.

So $(l, T)$ is a terminal pair for $K$, and $\operatorname{cork}(l) = (n - 1) - r - s = c - 1$, as Lemma 14.2.2 also says. $\square$

The proof does not use bounded derivations, and any corank coordinate can play the part of $y_c$. For the arc valuation, with the chart $(k[x, y]_{(x, y)};\ x;\ y;\ )$, one can take $\theta = 0$ and $G = X$ in Lemma 13.3.3(c). Then $G_0 = X$ and $\theta_0 = 0$, and the proposition gives the terminal pair $(k(x), y)$ of Example 17.2.5.

So Statement T in transcendence degree $n$ follows from the existence of monomial charts at the function fields of transcendence degree $n$ and positive corank. Charts are a weak form of local uniformization: they ask for one regular local ring at the centre, of the right dimension, with a regular system of parameters split by values. The next proposition obtains them from resolution of singularities.

**Proposition 17.2.13 (monomial charts from resolution).** Let $n \ge 1$, and assume the following two properties of schemes over $k$.

(a) Every integral affine scheme $X_0$ of finite type over $k$ and of dimension $n$ admits a proper birational morphism $X_1 \to X_0$ from a regular integral scheme $X_1$.

(b) For every regular integral scheme $X$ of finite type over $k$ and of dimension $n$ and every reduced divisor $D \subseteq X$ there is a proper birational morphism $X' \to X$ with $X'$ regular such that the preimage of $D$, with its reduced structure, is an snc divisor.

Then every function field $K$ in $\Omega$ of transcendence degree $n$ has a monomial chart. If $\operatorname{rr}(K) = 1$, property (a) alone suffices.

Node: SG0V10170W · Lean: `Singularity.Monomialization.exists_isMonomialChart_of_resolves`

Lean: `Singularity.Monomialization.exists_isMonomialChart_of_resolves`, with properties (a) and (b) as `Singularity.Monomialization.ResolvesIntegralAffine` and `Singularity.Monomialization.ResolvesDivisors`, (b) for integral varieties over $k$. Steps 2 and 3 of the proof are `Singularity.Monomialization.exists_monomial_of_resolves`, for a valuation ring of any rank, and Steps 4 and 5 are `Singularity.Monomialization.exists_isMonomialChart_of_isRegularSystemOfParameters`.

*Proof.* Let $r = \operatorname{rr}(K)$, $s = s(K)$ and $c = \operatorname{cork}(K)$, so that $r + c + s = n$. As in Step 3 of the proof of Proposition 17.2.12, $r \ge 1$.

Step 1 (an affine model). Let $a_1, \dots, a_m$ generate $K$ as a field over $k$. Replacing $a_i$ by $a_i^{-1}$ when $|a_i| > 1$, we may assume $|a_i| \le 1$. Choose $w_1, \dots, w_s \in \mathcal O_K$ whose residues are algebraically independent over $k$. The group $|K^\times| \otimes \mathbb Q$ has dimension $r$ and is spanned by values of elements of $K^\times$, so there are $f_1, \dots, f_r \in K^\times$ with multiplicatively independent values. Each $|f_j|$ differs from $1$, and replacing $f_j$ by $f_j^{-1}$ we may assume $|f_j| < 1$. Then $B_0 = k[a, w, f]$ is an affine model of $K$ (Definition 13.1.3), and $X_0 = \operatorname{Spec}B_0$ is integral, of finite type over $k$ and of dimension $n$, by the dimension formula [Mat, Theorem 15.6] at a maximal ideal.

Step 2 (a regular model). By (a) there is a proper birational morphism $X_1 \to X_0$ with $X_1$ regular and integral. If $r = 1$, put $X_2 = X_1$. If $r \ge 2$, let $h = f_1\cdots f_r \in B_0$. The valuation has a centre on $X_1$ by Proposition 4.2.4(a), and $h$ lies in it because $|h| < 1$; so the closed subset $V(h\mathcal O_{X_1})$ is not empty, and it has pure codimension $1$ by Krull's principal ideal theorem. With its reduced structure it is a reduced divisor $D_1$ on $X_1$. By (b) there is a proper birational morphism $X_2 \to X_1$ with $X_2$ regular such that the preimage $D_2$ of $D_1$, with its reduced structure, is an snc divisor. The irreducible components of a regular Noetherian scheme are disjoint, so they are open and closed; replacing $X_2$ by the component that maps onto $X_1$, we may assume $X_2$ integral.

Step 3 (the centre). The composite $X_2 \to X_0$ is proper and birational and induces the identity of $K$, so by Proposition 4.2.4(a) the valuation has exactly one centre $P$ on $X_2$. As in Step 3 of the proof of Proposition 22.3.2, an affine open set $\operatorname{Spec}B \subseteq X_2$ containing $P$ gives an affine model $B \supseteq B_0$ of $K$, and its local ring at the centre is $R = R_B = \mathcal O_{X_2, P}$, which is regular. The ring $R$ is dominated by $\mathcal O_K$, so $\kappa(R)$ is a subfield of $\kappa_K$. It contains the residues of $w_1, \dots, w_s \in B_0 \subseteq R$, which are algebraically independent over $k$, and $\operatorname{trdeg}_k\kappa_K = s$. Hence $\operatorname{trdeg}_k\kappa(R) = s$. By the dimension formula [Mat, Theorem 15.6], $\dim R = \operatorname{trdeg}_kK - \operatorname{trdeg}_k\kappa(R) = n - s = r + c$.

Step 4 (the monomial coordinates). Every element of a regular system of parameters of $R$ lies in $\mathfrak m_R \subseteq \mathfrak m_K$, so its value is less than $1$. If $r = 1$, let $u_1, \dots, u_{1 + c}$ be any regular system of parameters. The single value $|u_1| \ne 1$ is multiplicatively independent. If $r \ge 2$, the point $P$ lies on $D_2$, because $h \in \mathfrak m_R$. By Definition 8.1.1 there is a regular system of parameters $u_1, \dots, u_{r + c}$ of $R$ and an $e \ge 1$ such that the ideal of $D_2$ in $R$ is $(u_1\cdots u_e)$. As in Step 3 of the proof of Proposition 22.3.2, $R$ is factorial, and every prime element of $R$ dividing $h$ generates a height one prime containing $u_1\cdots u_e$, hence equal to one of $(u_1), \dots, (u_e)$. Each $f_j$ lies in $B_0 \subseteq R$ and divides $h$ in $R$, so $f_j$ is a unit of $R$ times a monomial in $u_1, \dots, u_e$. Let $\Gamma \subseteq \mathbb R_{>0}$ be the group generated by $|u_1|, \dots, |u_{r + c}|$. Then $|f_1|, \dots, |f_r| \in \Gamma$, so $\dim_{\mathbb Q}(\Gamma \otimes \mathbb Q) \ge r$, and $\Gamma \subseteq |K^\times|$ gives $\dim_{\mathbb Q}(\Gamma \otimes \mathbb Q) \le r$. The values $|u_1|, \dots, |u_{r + c}|$ span the vector space $\Gamma \otimes \mathbb Q$ of dimension $r$, so $r$ of them form a basis. We renumber the parameters so that $|u_1|, \dots, |u_r|$ are multiplicatively independent. In both cases put $x = (u_1, \dots, u_r)$ and $y = (u_{r + 1}, \dots, u_{r + c})$.

Step 5 (the residue coordinates). The field $\kappa(R)$ is finitely generated over $k$, as the residue field of a local ring of $B$, and $k$ is perfect, so $\kappa(R)$ has a separating transcendence basis over $k$ (Proposition 3.2.5). It has $s$ elements. Let $W_1, \dots, W_s \in R$ be lifts of its elements. Then (C1) holds because $x, y$ is a regular system of parameters, (C2) by Step 4, (C3) by the choice of $W$, and (C4) because $r + c + s = n$. So $(R;\ x;\ y;\ W)$ is a monomial chart of $K$. If $r = 1$, property (b) was not used. $\square$

**Corollary 17.2.14 (Statement T in transcendence degree at most three).** (a) Every function field in $\Omega$ of transcendence degree at most $2$ and positive corank has a terminal pair. In particular $\mathrm T_2$ holds over every perfect field $k$, and Question 17.2.11 has a positive answer, by an argument that uses neither Statement F nor bounded derivations. The proof uses resolution of surfaces, A.7.1 [Lip78].

(b) Let $p > 0$. Every function field in $\Omega$ of transcendence degree $3$ and positive corank has a terminal pair, so $\mathrm T_3$ holds over every perfect field $k$. The proof uses resolution of threefolds, A.7.3 [CP08, CP09], and embedded resolution on regular threefolds, A.7.2(b) [CJS20, Corollary 0.4].

Node: SG0V10170X · Lean: `Singularity.Monomialization.exists_isTerminalPair_of_trdeg_le_two`, `Singularity.Monomialization.exists_isTerminalPair_of_trdeg_le_three`

Lean: for every function field of positive corank, (a) is `Singularity.Monomialization.exists_isTerminalPair_of_trdeg_le_two` over every perfect field, with A.7.1 `Singularity.LipmanSurfaceResolution` as a hypothesis, and (b) is `Singularity.Monomialization.exists_isTerminalPair_of_trdeg_le_three` for $p > 0$, with A.7.3 `Singularity.ThreefoldResolution` and A.7.2(b) `Singularity.EmbeddedResolutionOfDivisors` as hypotheses and not A.7.1, since A.7.3 covers dimension two as well; Proposition 17.2.13 enters as `Singularity.Monomialization.exists_isMonomialChart_of_resolves`. With them $\mathrm T_2$ is `Singularity.Monomialization.statementT_two` and $\mathrm T_3$ is `Singularity.Monomialization.statementT_three`.

*Proof.* By Proposition 17.2.12 it suffices to show that the fields in question have a monomial chart, and by Proposition 17.2.13 it suffices to check its hypotheses.

First, let $X_0$ be an integral affine scheme of finite type over $k$, and let $\pi\colon Y \to X_0$ be a resolution in the sense of Definition 1.1.3. The regular locus of $X_0$ contains the generic point, whose local ring is the function field. So $\pi^{-1}(\operatorname{Reg}X_0)$ is isomorphic to the irreducible space $\operatorname{Reg}X_0$, and it is dense in $Y$. Hence $Y$ is irreducible, and it is reduced because it is regular. So $Y$ is integral, and $\pi$ is proper and birational. Thus a resolution of $X_0$ gives what property (a) of Proposition 17.2.13 asks.

(a) A function field of transcendence degree $1$ has $\operatorname{rr} \ge 1$, so its corank is at most $0$, and there is nothing to show. Let $K$ have transcendence degree $2$ and positive corank. Then $\operatorname{rr}(K) \ge 1$ and $\operatorname{rr}(K) + \operatorname{cork}(K) + s(K) = 2$ give $\operatorname{rr}(K) = 1$, $\operatorname{cork}(K) = 1$ and $s(K) = 0$. An integral affine scheme of finite type over $k$ is excellent, so for $n = 2$ property (a) holds by A.7.1. Since $\operatorname{rr}(K) = 1$, Proposition 17.2.13 gives a monomial chart without property (b).

(b) Let $K$ have transcendence degree $3$ and positive corank. Then $(\operatorname{rr}(K), \operatorname{cork}(K), s(K))$ is one of $(1, 1, 1)$, $(1, 2, 0)$ and $(2, 1, 0)$. An integral affine scheme of finite type over $k$ is reduced and separated, so for $n = 3$ property (a) holds by A.7.3. A regular integral scheme of finite type over $k$ is excellent, so for $n = 3$ property (b) holds by A.7.2(b). Property (b) is used only in the case $(2, 1, 0)$. Proposition 17.2.13 gives a monomial chart in each case. $\square$

**Remark 17.2.15 (what the reduction gives, and where it is circular).** Propositions 17.2.12 and 17.2.13 are implications: monomial charts in transcendence degree $n$ give $\mathrm T_n$, and resolution with property (b) in dimension $n$ gives monomial charts. They prove $\mathrm T_n$ only where their hypotheses are known by other means, and inside Part IV this is a real restriction. Theorem 14.4.1 proves $\mathrm{LM}_n$ by induction on $n$, Theorem 17.5.1 obtains $\mathrm M_n(k)$ from it, and both use $\mathrm T_n$. Local monomialization gives monomial charts (Definition 13.1.7), so $\mathrm{LM}_n$ gives $\mathrm T_n$ by Proposition 17.2.12; but inside the induction $\mathrm{LM}_n$ is the conclusion, and deriving $\mathrm T_n$ from it is circular. In the same way, resolution in dimension $n$ is the conclusion of the main theorem over a perfect field (Theorem 22.1.3), whose proof uses $\mathrm T_n$; deriving $\mathrm T_n$ from resolution in dimension $n$ is circular as part of a proof of resolution. The uses that are not circular are those where the charts come from theorems proved outside the book: $n \le 2$, from Lipman's theorem, and $n = 3$ with $p > 0$, from the theorems of Cossart-Piltant and of Cossart, Jannsen and Saito. These are exactly the cases of Corollary 17.2.14. For $n \ge 4$ resolution in characteristic $p > 0$ is open, the reduction gives nothing that the book can use, and Statement $\mathrm T_n$ remains open. Over a perfect field it follows from Statement F (Question 25.2.2), which is open.

What the cited theorems give should be said precisely. The theorems of [CP08] and [CP09] give resolution of threefolds: a proper birational morphism from a regular scheme. They do not give monomial charts in the sense of Definition 13.1.4. Proposition 17.2.13 adds the two missing steps. The residue coordinates come from putting lifts of a residue transcendence basis into the affine model before resolving, and, when $\operatorname{rr}(K) = 2$, the monomial coordinates come from making the divisor of $f_1f_2$ an snc divisor, which is A.7.2(b). No algorithm of Jacobi and Perron type is needed, unlike in Remark 22.3.3. A chart asks only that $\operatorname{rr}(K)$ of the parameters have independent values, while the form of Section 8.3 asks that given elements become monomials in those parameters. For the same reason Corollary 17.2.14 does not give local monomialization in transcendence degree $2$ or $3$: it gives charts, without monomial denominators over a given affine model.

[Corollary 17.2.14 removes the hypothesis $\mathrm T_n$ for $n \le 3$ from Corollary 17.4.2, Theorem 17.5.1 and Proposition 20.4.5]{.unproved latex-cmd="hbwarn"}, and it shows that $\mathrm T_n$ is needed only from $n = 4$ on. It does not remove Statement X, and Statements O and X are proved in Lean over perfect fields (Sections 16.5 and 16.6). [Over bases of transcendence degree $1$ Statement X is also proved by Corollary 22.3.5, from the resolution of surfaces, so for $n = 2$ Theorem 17.5.1 uses no open Statement]{.unproved latex-cmd="hbwarn"}; for $n = 3$ it still uses Statement X over bases of transcendence degree $2$, which is proved in Lean. Nor does it touch the other hypotheses of the main theorem. Statements F and C, Statement P and Question 8.4.3 are open in dimensions $2$ and $3$ as well (Section 22.3), so the main theorem is not made unconditional in any dimension at least $2$.

### Worked example: the dichotomy on three fields

We place three fields of transcendence degree $2$, with the basis $(x, y)$, in the dichotomy. Figure 17.2.1 records the result: the columns say whether the derivations are bounded, the rows give the corank.

1. *E4.* By the worked example of Section 17.1, $\varrho_x = e^{-1}$ and $\varrho_y = e^{-\sqrt2}$, both positive, and the derivations are bounded with constants $e$ and $e^{\sqrt2}$. The corank is $0$, so no terminal pair is needed, and none exists (Lemma 14.2.2).
2. *The arc valuation.* $\varrho_y = 0$ and $\partial_y$ is unbounded. The corank is $2 - 1 - 0 = 1$, and Example 17.2.5 gives the terminal pair $(k(x), y)$, as Proposition 17.2.2 predicts.
3. *Example 17.2.6.* $\varrho_y = e^{-1} > 0$, and the derivations are bounded with constants $e^{1 + 1/\ell_1}$ and $e$. The distance $\varrho_x$ is not computed: the bound on $\partial_x$ comes from an Euler operator, not from Theorem 17.1.6. The corank is $1$. This field is in the branch of Statement T; it happens to have the terminal pair $(k(x), y)$.

**Figure 17.2.1 (the dichotomy on three fields).** Position of the three fields.

| | unbounded derivations | bounded derivations |
|---|---|---|
| corank $1$ | arc valuation, $\varrho_y = 0$: terminal pair by Proposition 17.2.2 | Example 17.2.6, $\varrho_y > 0$: Statement T |
| corank $0$ | empty, by Corollary 17.2.4 | E4, $\varrho_x, \varrho_y > 0$: no terminal pair needed |

The lower left box is empty because a field of corank $0$ has bounded derivations (Corollary 17.2.4); the upper right box is the one that Statement T is about. The coordinate distances are related to the columns in one direction only. If all coordinate distances of some separating transcendence basis are positive, the derivations are bounded (Theorem 17.1.6). If one of them is $0$, the field has a terminal pair (Proposition 17.2.2), so its corank is positive (Lemma 14.2.2); hence a field of corank $0$ has all coordinate distances positive, for every separating transcendence basis. [The converse is not proved: we do not know whether a zero coordinate distance forces an unbounded derivation, that is, whether a field with bounded derivations has all its coordinate distances positive.]{.unproved latex-cmd="hbwarn"} For the dichotomy this does not matter, since a field with a zero coordinate distance has a terminal pair either way.
