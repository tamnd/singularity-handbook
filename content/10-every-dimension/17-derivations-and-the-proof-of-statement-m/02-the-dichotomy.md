---
title: The dichotomy
nodes: [SG0V101708, SG0V101709, SG0V10170A, SG0V10170B, SG0V10170C, SG0V10170D, SG0V10170E, SG0V10170F, SG0V10170G]
sources: [EP, BGR, Kuh10b]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The dichotomy

Theorem 14.4.1 needs a terminal pair (Definition 14.2.1) for every function field of positive corank. Two situations occur. Either some coordinate is a limit of algebraic functions of the other coordinates, as $y$ is a limit of polynomials in $x$ for the arc valuation; then the valuation itself exhibits $L$, up to henselization, as a one variable extension of a field that already has all the values and residues of $L$, and this is a terminal pair. Or every coordinate stays at positive distance, and then all derivations are bounded by Theorem 17.1.6. The first branch is proved in this section in full. For the second we state the existence of terminal pairs as Statement T. Example 17.2.6 shows that the second branch is not empty: there are function fields of corank $1$ with bounded derivations.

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

Node: SG0V101709 · Lean: none

Lean: without the inclusion $k(t_j : j \ne i) \subseteq l$, `Singularity.Monomialization.exists_isTerminalPair_of_coordinateDistance_eq_zero`.

*Proof.* Write $x = t_i$, $M = M_i$, $C = C_i$, and let $M^s \subseteq C$ be the separable closure of $M$ in $\Omega$.

Step 1: the absolute value is nontrivial on $M$, and $\operatorname{dist}(x, M^s) = 0$. Suppose $|\cdot|$ is trivial on $M$. Then it is trivial on $C$: if $c \in C$ is nonzero with $c^m + a_{m-1}c^{m-1} + \dots + a_0 = 0$, $a_j \in M$, then $|c| > 1$ would make $|c^m|$ larger than every other term, so $|c| \le 1$, and the same argument for $c^{-1}$ gives $|c| = 1$. Since $\varrho_i = 0$ there are $c_m \in C$ with $|x - c_m| \to 0$; then $|c_m - c_{m'}| < 1$ for large $m, m'$, which forces $c_m = c_{m'}$, so the $c_m$ are eventually equal to some $c \in C$ with $|x - c| = 0$. This contradicts the transcendence of $x$ over $M$. So $|\cdot|$ is nontrivial on $M$, and by (H7) $M^s$ is dense in $C$. Hence $\operatorname{dist}(x, M^s) = \operatorname{dist}(x, C) = 0$.

Step 2: $L \subseteq (M^s(x))^h$. Let $\hat C$ be the closure of $C$ in $\Omega$. It is algebraically closed, since the completion of an algebraically closed valued field is algebraically closed [BGR, Proposition 3.4.1/3], and it contains $x$ by Step 1, hence $k(t) = M(x)$. Since $L$ is algebraic over $k(t)$, $L \subseteq \hat C$. By Step 1, $\hat C$ is also the closure of $M^s$, so every element of $L$ lies in the closure of $M^s(x)$. Every element of $L$ is separable algebraic over $k(t) \subseteq M^s(x)$, hence over $M^s(x)$. By (H1), $L \subseteq (M^s(x))^h$.

Step 3: the field $l$. Lemma 17.2.1 applies with $K = L$, $M$, and $T = x$: indeed $M \subseteq L \subseteq L^h$, $x \in L^h$, and $L \subseteq (M^s(x))^h$ by Step 2. It gives $l$, finitely generated over $k$, with $M \subseteq l \subseteq M^s \cap L^h$ and $(l(x))^h = L^h$. Since $l$ is algebraic over $M$, $\operatorname{trdeg} l = n - 1$, and $|\cdot|$ is nontrivial on $l$ by Step 1, so $l$ is a function field in $\Omega$.

Step 4: the invariants. Henselization is immediate (H1), so $l(x)$, $L^h$ and $L$ have the same value group and residue field. It remains to show $\operatorname{rr}(l(x)) = \operatorname{rr}(l)$ and $s(l(x)) = s(l)$. Let $z = P(x)/Q(x) \in l(x)$ be nonzero, $P, Q \in l[X]$. The separable closure of $l$ in $\Omega$ is $M^s$, and $\operatorname{dist}(x, M^s) = 0$. By continuity of polynomials we may choose $c \in M^s$ with $|P(x) - P(c)| < |P(x)|$ and $|Q(x) - Q(c)| < |Q(x)|$; then $w = P(c)/Q(c)$ satisfies $|z - w| < |z|$. So $|z| = |w|$, and if $|z| = 1$, then $z$ and $w$ have the same residue. Since $w$ lies in the finite extension $l(c)$ of $l$, its value lies in the divisible hull of $|l^\times|$ and, if $|w| = 1$, its residue is algebraic over the residue field of $l$ [EP, Theorem 3.3.4]. Hence the value group of $l(x)$ lies in the divisible hull of that of $l$, and its residue field is algebraic over that of $l$: $\operatorname{rr}(l(x)) = \operatorname{rr}(l)$ and $s(l(x)) = s(l)$. Together with $\operatorname{trdeg} l + 1 = n$ and $(l(x))^h = L^h$, this says that $(l, x)$ is a terminal pair for $L$. $\square$

**Theorem 17.2.3 (unbounded derivations give a terminal pair).** Let $L$ be a function field in $\Omega$. If $L$ does not have bounded derivations, then $L$ has a terminal pair.

Node: SG0V10170A · Lean: `Singularity.Monomialization.exists_isTerminalPair_of_not_hasBoundedDerivations`

*Proof.* Choose a separating transcendence basis $t_1, \dots, t_n$ of $L/k$ (Lemma 17.1.2). By Theorem 17.1.6 some coordinate distance $\varrho_i$ is $0$, and Proposition 17.2.2 gives a terminal pair. $\square$

**Corollary 17.2.4 (corank $0$ gives bounded derivations).** Every function field $L$ in $\Omega$ with $\operatorname{cork}(L) = 0$ has bounded derivations; equivalently (Proposition 17.1.7), its valuation is thick.

Node: SG0V10170B · Lean: none

Lean: bounded derivations, `Singularity.Monomialization.hasBoundedDerivations_of_corank_eq_zero`. The equivalence with thickness, Proposition 17.1.7, is not in Lean.

*Proof.* Otherwise Theorem 17.2.3 gives a terminal pair, and Lemma 14.2.2 gives $\operatorname{cork}(L) \ge 1$. $\square$

Corollary 17.2.4 extends Proposition 16.4.3, which treats discrete valuations, to all valuations of corank $0$; E4 is an instance that is not discrete.

**Example 17.2.5 (the arc valuation).** Let $L = k(x, y) \subseteq \Omega$ with $x = t$ and $y = f(t)$, where $f \in tk[[t]]$ is transcendental over $k(t)$; this is the arc valuation $y \mapsto f(x)$ with $|x| = e^{-1}$. We saw in Section 17.1 that $\varrho_y = 0$ for the basis $(x, y)$, and that $\partial_y$ is unbounded. Proposition 17.2.2 produces a terminal pair $(l, y)$ with $k(x) \subseteq l$; here $l = M_y = k(x)$ already works. Indeed $l(y) = L$, and $L \subseteq k((t))$ has value group $\mathbb Z\log|x|$ and residue field $k$, like $k(x)$; so $\operatorname{rr}(k(x)) = \operatorname{rr}(L) = 1$ and $s(k(x)) = s(L) = 0$, and $\operatorname{trdeg} k(x) + 1 = 2$.

Node: SG0V10170C · Lean: none

### Corank one with bounded derivations

The next example shows that Theorem 17.2.3 does not cover all fields of positive corank.

**Example 17.2.6 (corank one with bounded derivations).** Let $\ell_1 < \ell_2 < \cdots$ be the prime numbers different from $p$, put $q_m = 1 - 1/\ell_m$, and let
$$x = t, \qquad y = \sum_{m \ge 1}t^{q_m} \in k((t^{\mathbb Q})) \subseteq \Omega,$$
a Hahn series whose support $\{q_1 < q_2 < \cdots\}$ is well ordered with supremum $1$. Let $L = k(x, y)$ and let $C$ be the algebraic closure of $k(x)$ in $\Omega$. Then:

1. every $z \in C$ satisfies $|y - z| > |x|$, and $\operatorname{dist}(y, C) = |x| = e^{-1}$; in particular $y$ is transcendental over $k(x)$;
2. $\operatorname{rr}(L) = 1$, $s(L) = 0$ and $\operatorname{cork}(L) = 1$;
3. $L$ has bounded derivations: $|\partial_yg| \le e|g|$ and $|\partial_xg| \le e^{1 + 1/\ell_1}|g|$ for all $g \in L$, where $\partial_x, \partial_y$ are the partial derivatives for the basis $(x, y)$; so $L$ is thick;
4. $(k(x), y)$ is a terminal pair for $L$.

Node: SG0V10170D · Lean: none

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

The book does not prove Statement T. The only route we know goes through Part V. By Proposition 17.1.7, the fields in Statement T are the thick ones of positive corank, that is, those with $\operatorname{rr}(L) + s(L) < \operatorname{trdeg} L$ and bounded derivations. These are exactly the fields to which Statement F (Section 19.1) attaches an approximate additive flow. Section 19.3 outlines how such a flow should produce a terminal pair. That outline is not a proof, and whether Statement F implies Statement T is Question 25.2.2.

**Remark 17.2.10 (what Statement T does and does not follow from).** Statement T is not a consequence of Statements O and X, which concern the one variable step and assume a terminal pair is given. Theorem 17.2.3 does not cover it either, since in Statement T all derivations are bounded. So Statement M, as proved in this Part (Theorem 17.5.1), rests on Statement T, and the only known approach to Statement T is through Statement F. As text, Part IV does not use Part V; as mathematics, the two parts are not independent.

**Question 17.2.11 (transcendence degree two).** Let $L$ be a function field in $\Omega$ of transcendence degree $2$ and corank $1$ (so $\operatorname{rr}(L) = 1$ and $s(L) = 0$) with bounded derivations. Does $L$ have a terminal pair, by an argument that does not use Statement F?

Node: SG0V10170G · Lean: none

A function field of transcendence degree $2$ has corank at most $1$, because $\operatorname{rr}(L) \ge 1$. So a positive answer is Statement $\mathrm T_2$, and with Statements O and X in transcendence degree $1$ it would give local monomialization in transcendence degree $2$ by the method of this Part alone. If $L$ is purely transcendental over a subfield with the same invariants, as in Example 17.2.6, the answer is immediate; the difficulty lies with fields $L$ that are not of this form.

### Worked example: the dichotomy on three fields

We place three fields of transcendence degree $2$, with the basis $(x, y)$, in the dichotomy. Figure 17.2.1 records the result: the columns say whether some coordinate distance vanishes, the rows give the corank.

1. *E4.* By the worked example of Section 17.1, $\varrho_x = e^{-1}$ and $\varrho_y = e^{-\sqrt2}$, both positive, and the derivations are bounded with constants $e$ and $e^{\sqrt2}$. The corank is $0$, so no terminal pair is needed, and none exists (Lemma 14.2.2).
2. *The arc valuation.* $\varrho_y = 0$ and $\partial_y$ is unbounded. The corank is $2 - 1 - 0 = 1$, and Example 17.2.5 gives the terminal pair $(k(x), y)$, as Proposition 17.2.2 predicts.
3. *Example 17.2.6.* $\varrho_y = e^{-1} > 0$, and the derivations are bounded with constants $e^{1 + 1/\ell_1}$ and $e$. The corank is $1$. This field is in the branch of Statement T; it happens to have the terminal pair $(k(x), y)$.

**Figure 17.2.1 (the dichotomy on three fields).** Position of the three fields.

| | some $\varrho_i = 0$ (unbounded) | all $\varrho_i > 0$ (bounded) |
|---|---|---|
| corank $1$ | arc valuation: terminal pair by Proposition 17.2.2 | Example 17.2.6: Statement T |
| corank $0$ | empty, by Corollary 17.2.4 | E4: no terminal pair needed |

The lower left box is empty because a field of corank $0$ has bounded derivations; the upper right box is the one that Statement T is about.
