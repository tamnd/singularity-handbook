---
title: "Non-additive first entries for the family at p = 2"
nodes: []
sources: [Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Non-additive first entries for the family at p = 2

Section 9.108 showed that many first entries of good pairs fail for the family of Section 9.106. A first entry $w$ fails when $t_1$ or $t_2$ has algebraic type over $K_0(w)$. Then $w$ is the first entry of no generating good pair and of no henselian good pair (Corollary 9.108.3). The first entries of Section 9.108 are additive in $t_1$ and in $t_2$. Its list of open items starts with the first entries that are not additive, such as $t_1^2 + t_1t_2$ and $t_1 + t_2^3$. This section treats the polynomial first entries $w \in K_0[t_1, t_2]$.

The method of Section 9.108 has two halves, and we keep both. A Newton polygon gives a lower bound for $\operatorname{dist}(t_2, K_0(w)^{ac})$. A residue argument at one level $y_M$ of the tower gives an upper bound for $\operatorname{dist}(t_2, K_0(w))$. For an additive $w$ the residue field of $K_0^{ac}(w)$ at the level $M$ is fixed by one term, the term of the dominant index. For a polynomial $w$ we write $w = H(R_1, t_2)$ and expand $H$ at one point with Hasse derivatives. Each pair $(i, j)$ of the expansion gives a term with the residue $\bar Z^{2^{M-1}(i + 2j)}$. So the pair has a *weight* $i + 2j$, and a *value* $V_{ij}$ that we can compute from $w$. Among the pairs of least value, the pair of largest weight fixes the residue field of $K_0^{ac}(w)$. We call it the *leading pair*.

The main results are these. If the leading pair has weight at least $3$, then $w$ fails, with no other condition (Theorem 9.109.13). If the leading pair is $(0, 1)$, then $w$ fails when the leading pair of the rest has odd weight (Theorem 9.109.14). If the leading pair is $(1, 0)$, then $w$ fails when the other pairs are far enough above it (Theorem 9.109.15). In the sample member the first entries $t_1t_2$, $t_1^2 + t_1t_2$, $t_1 + t_2^3$, $t_1t_2^2$ and $t_1t_2 + u^{-5}t_2^2$ fail (Example 9.109.16). The theorems also treat many additive forms $L(t_1) + \Phi(t_2) + \beta$ for which the condition (NC) of Section 9.108 fails (Proposition 9.109.17). Failure passes to the subfields: if $w$ fails by the distance test, then every $w' \in K_0(w) \setminus K_0$ fails (Lemma 9.109.2). The element $t_1^3$, which Section 9.108 listed as open, lies in $E$ and fails (Remark 9.109.3). We also reduce the question whether the root $z_1$ of Section 9.108 lies in $F^h$ to an approximation question in $F$ (Proposition 9.109.18). We do not decide cell 3 against cell 4.

The section has eight parts. Part A gives the failure of subfields. Part B expands a polynomial first entry at one level. Part C defines the leading pair and proves the lower bound. Parts D, E and F prove the three theorems. Part G gives the sample member. Part H treats the additive forms without (NC). Part I treats the root $z_1$ and case 9 of Theorem 9.7.2.

### Setting

We keep the family of Definition 9.106.1, the notation of Section 9.108, and the facts (F1) to (F6) listed there. So $p = 2$, $u$ is the Hahn variable, $K_0 = k(u_1, u_2)$, $t_2 = \sum_ja_ju^{\gamma_j}$, $c_n = b_nu^{\mu_n}$, $t_1 = \sum_nc_ny_n$, $T_N = \sum_{n \le N}c_ny_n$, $R_N = t_1 - T_{N-1}$, $\nu_n = \nu(R_n)$, $\delta = \lim\nu_n$, $e_n = \mu_n + \lambda/2^n$, $g_n = 2^n(\delta - \mu_n)$, $E = K_0(t_1)$, $U = K_0(t_2)$ and $F = K_0(t_1, t_2)$. Recall $R_1 = t_1 + c_0t_2$ in characteristic 2. The residue field $k$ is algebraically closed with $\operatorname{trdeg}(k/\mathbb{F}_2) = \infty$, the value group of $K_0$ is $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, and $K_0^{ac}$ has the value group $G = \mathbb{Q}\Gamma_0$.

At a level $M \ge 1$ we use the Gauss valuations $v_J$ of (F5), with the centre $\alpha_J \in K_0$ and the radius $r_J = \gamma_J/2^M$, and the elements $\sigma_n \in K_0$ of (F6), with $y_n = y_M^{2^{M-n}} + \sigma_n$ for $n \le M$. Section 9.108 writes $d$ for the element $u^{r_J}$. In this section $d$ is a weight, so we write $\pi_J = u^{r_J}$. So $\bar Z$ is the residue of $(Z - \alpha_J)/\pi_J$, and we put $X_J = Z - \alpha_J$. The claim in Step 3 of the proof of Theorem 9.106.17 gives more than (F5): for nonzero $Q \in K_0^{ac}[Z]$ and $J$ large, $\nu(\alpha_J - \theta) = \nu(y_M - \theta)$ for each root $\theta$ of $Q$, so also $\nu(Q(\alpha_J)) = \nu(Q(y_M))$.

We use the test (T) of the proof of Proposition 9.108.5: if $K_0 \subseteq B \subseteq \hat F$, and $t \in \{t_1, t_2\}$ is transcendental over $B$ with $\operatorname{dist}(t, B) < \operatorname{dist}(t, B^{ac})$, then $t$ has algebraic type over $B$. The letter $w$ always denotes a candidate first entry.

### Part A. Failure and subfields

Section 9.108 proves failure for one first entry at a time. The next lemma passes failure from a field to its subfields of the same transcendence degree. So one proof covers all rational functions of a failed first entry.

**Definition 9.109.1 (failure).** Let $w \in F^h$ be transcendental over $K_0$, and let $t \in \{t_1, t_2\}$.

1. $w$ *fails through $t$* if $t$ is transcendental over $K_0(w)$ and of algebraic type over $K_0(w)$. We say that $w$ *fails* if it fails through $t_1$ or through $t_2$.
2. $w$ *fails by the distance test through $t$* if $t$ is transcendental over $K_0(w)$ and $\operatorname{dist}(t, K_0(w)) < \operatorname{dist}(t, K_0(w)^{ac})$.

By the test (T), a first entry that fails by the distance test through $t$ fails through $t$. By Corollary 9.108.3, a first entry that fails is the first entry of no generating good pair and of no henselian good pair.

Status: a definition of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: the passage to subfields is stated for failure by the distance test.

This statement is not in Lean.

**Lemma 9.109.2 (monotonicity).** Let $L'$ and $L$ be fields with $K_0 \subseteq L' \subseteq L \subseteq F^h$ and $L$ algebraic over $L'$. Let $t \in \{t_1, t_2\}$ be transcendental over $L'$, with $\operatorname{dist}(t, L) < \operatorname{dist}(t, L^{ac})$. Then $t$ has algebraic type over $L'$. In particular, if $w$ fails by the distance test through $t$ and $w' \in K_0(w) \setminus K_0$, then $w'$ fails by the distance test through $t$, and $w'$ fails.

Every failure that Section 9.108 proves is a failure by the distance test, through $t_2$, or through $t_1$ for $w \in U$. So is every failure that this section proves.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: the hypothesis $K_0 \subseteq L'$ is added, and the passage to $K_0(w')$ is for failure by the distance test only.

This statement is not in Lean.

*Proof.* Since $L$ is algebraic over $L'$, $L'^{ac} = L^{ac}$. Since $L' \subseteq L$, $\operatorname{dist}(t, L') \le \operatorname{dist}(t, L)$. So $\operatorname{dist}(t, L') < \operatorname{dist}(t, L'^{ac})$. We have $K_0 \subseteq L' \subseteq F^h \subseteq \hat F$, so the test (T) applies to $B = L'$, and $t$ has algebraic type over $L'$.

For the second claim, put $L = K_0(w)$ and $L' = K_0(w')$. The field $K_0(w)$ is a rational function field over $K_0$, so $K_0$ is algebraically closed in it, and $w'$ is transcendental over $K_0$. So $L'$ and $L$ both have transcendence degree $1$ over $K_0$, and $L$ is algebraic over $L'$. The element $t$ is transcendental over $L$, so it is transcendental over $L' \subseteq L$. The first part of the proof gives $\operatorname{dist}(t, L') < \operatorname{dist}(t, L'^{ac})$ and the algebraic type.

For the last sentence: Proposition 9.108.5 and Theorems 9.108.12, 9.108.13, 9.108.15, 9.108.19 and 9.108.20 all end with the test (T), and so do Theorems 9.109.13, 9.109.14 and 9.109.15 below. $\square$

**Remark 9.109.3 (the element $t_1^3$).** The element $t_1^3$ lies in $E \setminus K_0$. So Proposition 9.108.5, part 2, applies: $t_2$ is transcendental over $K_0(t_1^3)$ and of algebraic type over it, and $t_1^3$ fails by the distance test through $t_2$. The list "What stays open" of Section 9.108 named $t_1^3$ as an open first entry by mistake. The same holds for every element of $(E \cup U) \setminus K_0$. Example 9.109.16, part 6, checks that the method of this section gives the same bound for $t_1^3$ as Theorem 9.106.17.

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

### Part B. A polynomial first entry at one level

From now on until Part G, $w \in K_0[t_1, t_2] \setminus U$. We first write $w$ as a polynomial in $R_1$ and $t_2$, because $R_1$ is the part of $t_1$ that starts at the level $1$ of the tower.

**Lemma 9.109.4 (the presentation).** Let $w \in K_0[t_1, t_2] \setminus U$.

1. There is exactly one $H \in K_0[X_1, X_2]$ with $w = H(R_1, t_2)$.
2. $t_2$ is transcendental over $K_0(w)$.
3. Define the Hasse derivatives $H_{(i,j)} \in K_0[X_1, X_2]$ by $H(X_1 + Y_1, X_2 + Y_2) = \sum_{i,j \ge 0}H_{(i,j)}(X_1, X_2)Y_1^iY_2^j$, and let $S(H)$ be the set of pairs $(i, j) \ne (0, 0)$ with $H_{(i,j)} \ne 0$. Then $H_{(i,j)}(R_1, t_2) \ne 0$ for each $(i, j) \in S(H)$, and some pair $(i, 0)$ with $i \ge 1$ lies in $S(H)$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) $K_0(R_1, t_2) = K_0(t_1, t_2) = F$ has transcendence degree $2$ over $K_0$, so $R_1$ and $t_2$ are algebraically independent over $K_0$. Substitute $t_1 = R_1 + c_0t_2$ in a polynomial expression of $w$. This gives $H$, and the independence gives its uniqueness.

(2) If $t_2$ were algebraic over $K_0(w)$, then $w$ would be algebraic over $U$, since $\operatorname{trdeg}(F/K_0) = 2$. But $U$ is algebraically closed in the rational function field $F = U(t_1)$ (proof of Proposition 9.108.6, part 1). So $w \in U$, against the hypothesis.

(3) The first claim follows from the independence of $R_1$ and $t_2$. If $H_{(i,0)} = 0$ for each $i \ge 1$, then $H(X_1 + Y_1, X_2) = H(X_1, X_2)$, and $X_1 = 0$ gives $H(Y_1, X_2) = H(0, X_2)$. Then $w = H(0, t_2) \in U$, against the hypothesis. $\square$

**Definition 9.109.5 (weights and values).** Let $w = H(R_1, t_2)$ as in Lemma 9.109.4. For $(i, j) \in S(H)$ put
$$h_{ij} = \nu\big(H_{(i,j)}(R_1, t_2)\big), \qquad \operatorname{wt}(i, j) = i + 2j, \qquad V_{ij} = h_{ij} + ie_1 + j\lambda,$$
and for each $J$ put $V_{ij}(J) = V_{ij} - \frac{\operatorname{wt}(i, j)}2(\lambda - \gamma_J)$. We call $\operatorname{wt}(i, j)$ the *weight* and $V_{ij}$ the *value* of the pair. Also put
$$\varphi_\infty = \min\{h_{i0} + i\delta : (i, 0) \in S(H)\}.$$

Status: a definition of this project from the CP1 research notes, checked by the referee report on them.

This statement is not in Lean.

Since $V_{ij}(J) \to V_{ij}$ as $J \to \infty$, the value $V_{ij}$ is the limit of the values of the term $(i, j)$ in the expansion below. Since $e_1 < \delta$ (F1), $V_{i0} < h_{i0} + i\delta$ for each $(i, 0) \in S(H)$, so $\min_iV_{i0} < \varphi_\infty$.

Now fix a level $M \ge 1$ and put
$$R_{1,M}(Z) = \sum_{n=1}^Mc_n\big(Z^{2^{M-n}} + \sigma_n\big), \qquad Y(Z) = Z^{2^M} + \sigma_0, \qquad w_M = H\big(R_{1,M}(Z), Y(Z)\big) \in K_0[Z].$$
At $Z = y_M$ these give $T_M + c_0t_2$, $t_2$ and $H(T_M + c_0t_2, t_2)$, by (F6). For $J > M$ put $P_J = (R_{1,M}(\alpha_J), Y(\alpha_J)) \in K_0^2$, and
$$\hat R = R_{1,M}(Z) - R_{1,M}(\alpha_J) = \sum_{n=1}^Mc_nX_J^{2^{M-n}}, \qquad \hat Y = Y(Z) - Y(\alpha_J) = X_J^{2^M},$$
where the two equalities hold because $Z \mapsto Z^{2^i}$ is additive in characteristic 2. The Taylor formula at $P_J$ with $Y_1 = \hat R$ and $Y_2 = \hat Y$ gives the exact expansion
$$\hat w_M := w_M - w_M(\alpha_J) = \sum_{(i,j) \in S(H)}H_{(i,j)}(P_J)\,\hat R^i\hat Y^j. \qquad (1)$$

**Lemma 9.109.6 (reduction to one level).** Let $a \in K_0^{ac}(w)$, and write $a = f_1(w)/f_2(w)$ with $f_1, f_2 \in K_0^{ac}[X]$ and $f_2(w) \ne 0$. For all large $M$ the following holds. Put $a_M = f_1(w_M)/f_2(w_M)$. Then $f_2(w_M) \ne 0$, so $a_M \in K_0^{ac}(w_M)$, and
$$\nu(t_2 - a) = v_J\big(Y - a_M\big) \quad \text{for all large } J.$$

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It is Lemma 9.108.9 with $W(Z)$ replaced by $w_M$.

This statement is not in Lean.

*Proof.* Put $P_1(X) = f_2(H(X + c_0t_2, t_2))$ and $P_2(X) = t_2P_1(X) - f_1(H(X + c_0t_2, t_2))$ in $U^{ac}[X]$. Then $P_1(t_1) = f_2(w) \ne 0$ and $P_2(t_1) = f_2(w)(t_2 - a)$. This is not $0$, because $t_2$ is transcendental over $K_0(w)$ (Lemma 9.109.4, part 2) and $a$ is algebraic over $K_0(w)$. By (F2), for all large $M$, $\nu(P_i(t_1)) = \nu(P_i(T_M))$ for $i = 1, 2$. Fix such an $M$. By (F6), $H(T_M + c_0t_2, t_2) = w_M(y_M)$, so $P_1(T_M) = f_2(w_M)(y_M) \ne 0$ and $P_2(T_M)/P_1(T_M) = (Y - a_M)(y_M)$. So $Q = Y - a_M \in K_0^{ac}(Z)$ is not $0$, and $\nu(t_2 - a) = \nu(Q(y_M))$. By (F5), $\nu(Q(y_M)) = v_J(Q)$ for all large $J$. $\square$

**Lemma 9.109.7 (coefficients and terms).** For all large $M$, and then all large $J$:

1. $\nu(H_{(i,j)}(P_J)) = h_{ij}$ for every $(i, j) \in S(H)$.
2. $v_J(\hat R) = \mu_1 + \gamma_J/2$, and the residue of $\hat R/(c_1\pi_J^{2^{M-1}})$ is $\bar Z^{2^{M-1}}$. Also $v_J(\hat Y) = \gamma_J$, and the residue of $\hat Y/\pi_J^{2^M}$ is $\bar Z^{2^M}$.
3. The term $(i, j)$ of (1) has the value $V_{ij}(J)$. Put $\kappa_{ij} = H_{(i,j)}(P_J)c_1^i\pi_J^{2^{M-1}\operatorname{wt}(i,j)} \in K_0$. Then the residue of the term after division by $\kappa_{ij}$ is $\bar Z^{2^{M-1}\operatorname{wt}(i,j)}$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct, including the formula for $V_{ij}(J)$ and the weight $i + 2j$.

This statement is not in Lean.

*Proof.* (1) Fix $(i, j) \in S(H)$, and put $G(X) = H_{(i,j)}(X + c_0t_2, t_2) \in U[X]$. Then $G(t_1) = H_{(i,j)}(R_1, t_2) \ne 0$ (Lemma 9.109.4, part 3), so $G \ne 0$. By (F2), $\nu(G(T_M)) = h_{ij}$ for all large $M$. By (F6), $G(T_M) = Q(y_M)$ with $Q(Z) = H_{(i,j)}(R_{1,M}(Z), Y(Z)) \in K_0[Z]$, and $Q \ne 0$. By the Setting, $\nu(Q(\alpha_J)) = \nu(Q(y_M)) = h_{ij}$ for all large $J$. Also $Q(\alpha_J) = H_{(i,j)}(P_J)$. There are finitely many pairs.

(2) The term $c_nX_J^{2^{M-n}}$ of $\hat R$ has the value $\mu_n + \gamma_J/2^n$. For $n \ge 2$ this is greater than $\mu_1 + \gamma_J/2$, by the inequalities (1) before Definition 9.108.10 with $\gamma = \gamma_J < \lambda$. The monomials in $X_J$ are distinct, so $v_J(\hat R) = \mu_1 + \gamma_J/2$, and only the term $n = 1$ gives the residue. Since $X_J/\pi_J$ has the residue $\bar Z$, the residue of $c_1X_J^{2^{M-1}}/(c_1\pi_J^{2^{M-1}})$ is $\bar Z^{2^{M-1}}$. The claim on $\hat Y$ is the same computation.

(3) By 1, 2 and the multiplicativity of $v_J$, the term has the value $h_{ij} + i(\mu_1 + \gamma_J/2) + j\gamma_J$. This equals $V_{ij}(J)$:
$$V_{ij} - \frac{i + 2j}2(\lambda - \gamma_J) = h_{ij} + i\mu_1 + \frac{i\lambda}2 + j\lambda - \frac{i\lambda}2 - j\lambda + \frac{i\gamma_J}2 + j\gamma_J.$$
The residue is $(\bar Z^{2^{M-1}})^i(\bar Z^{2^M})^j = \bar Z^{2^{M-1}(i + 2j)}$. $\square$

So the weight of a pair is the exponent of its residue, divided by $2^{M-1}$: $R_1$ contributes the residue $\bar Z^{2^{M-1}}$ of the tail $y_1$, and $t_2$ contributes the residue $\bar Z^{2^M}$.

The next two lemmas are Lemma 9.108.11, parts 2, 3 and 4, for a general polynomial in place of $W$.

**Lemma 9.109.8 (the residue field of one polynomial).** Fix $J$. Let $f \in K_0^{ac}[Z]$, put $\hat f = f - f(\alpha_J)$, and assume that $\hat f \ne 0$, that $v_J(\hat f) = \nu(\kappa)$ with $\kappa \in K_0^{ac}$, and that the residue of $\hat f/\kappa$ is $\bar Z^N$ with $N \ge 1$. Then every nonzero $\psi \in K_0^{ac}(f)$ is $\psi = e\psi_0$ with $e \in K_0^{ac}$, $v_J(\psi_0) = 0$, and the residue of $\psi_0$ in $k(\bar Z^N)$. We say that $k(\bar Z^N)$ is the *residue field* of $K_0^{ac}(f)$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It is Step 4 of the proof of Theorem 9.106.17 for a general $f$.

This statement is not in Lean.

*Proof.* Put $s = \hat f/\kappa$. Then $K_0^{ac}(f) = K_0^{ac}(s)$, $v_J(s) = 0$, and the residue $\bar s = \bar Z^N$ is transcendental over $k$. Let $\sum_ie_is^i$ be a nonzero polynomial in $s$ with $e_i \in K_0^{ac}$, and let $\nu(e_{i_0}) = \min_i\nu(e_i)$. The residue of $\sum_i(e_i/e_{i_0})s^i$ is $\sum_i\overline{e_i/e_{i_0}}\,\bar Z^{Ni}$, which is not $0$. So the polynomial has the value $\nu(e_{i_0})$, and after division by $e_{i_0}$ its residue lies in $k[\bar Z^N]$. A quotient of two such elements gives the claim. $\square$

**Lemma 9.109.9 (the obstruction).**

1. Let $N \ge 1$, and let $\rho = \sum_{l \in A}\kappa_l\bar Z^l$ with $A$ a finite nonempty set of integers $l \ge 0$ and $\kappa_l \in k^\times$. If some $l \in A$ is not divisible by $N$, then $\rho \notin k(\bar Z^N)$.
2. Let $f$ and $N$ be as in Lemma 9.109.8. Let $\theta \in K_0^{ac}(Z)$ be nonzero, and let $c \in K_0^{ac}$ with $\nu(c) = v_J(\theta)$. If the residue of $\theta/c$ is not in $k(\bar Z^N)$, then $v_J(\theta + \psi) \le v_J(\theta)$ for every $\psi \in K_0^{ac}(f)$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. Part 2 is Lemma 9.108.11, part 3, for a general $f$.

This statement is not in Lean.

*Proof.* (1) The proof of Lemma 9.108.11, part 4, shows $k(\bar Z^N) \cap k[\bar Z] = k[\bar Z^N]$. Every element of $k[\bar Z^N]$ has only exponents divisible by $N$, and $\rho \in k[\bar Z]$ has an exponent that is not.

(2) If $\psi = 0$ or $v_J(\psi) \ne v_J(\theta)$, the claim is clear. Let $v_J(\psi) = v_J(\theta)$. By Lemma 9.109.8, the residue of $\psi/c$ lies in $k(\bar Z^N)$. The residue of $(\theta + \psi)/c$ is the sum of the residues of $\theta/c$ and of $\psi/c$, and it is not $0$, since the first is not in $k(\bar Z^N)$. So $v_J(\theta + \psi) = v_J(\theta)$. $\square$

### Part C. The leading pair and the lower bound

By Lemma 9.109.7, the terms of (1) have the values $V_{ij}(J)$, and the residues $\bar Z^{2^{M-1}\operatorname{wt}(i,j)}$. As $J$ grows, $V_{ij}(J)$ tends to $V_{ij}$ from below, and the pairs of larger weight approach more slowly. So for $J$ large the least value belongs to a pair of least $V_{ij}$, and among these to the pair of largest weight.

**Definition 9.109.10 (the leading pair).** Let $V^* = \min_{S(H)}V_{ij}$. Among the pairs $(i, j) \in S(H)$ with $V_{ij} = V^*$, take those of the largest weight. If there is exactly one, we call it the *leading pair* $(i_0, j_0)$ of $w$, and we call $d = \operatorname{wt}(i_0, j_0)$ the *weight* of $w$. If there are two, $w$ has no leading pair. For a subset $S' \subseteq S(H)$, the leading pair of $S'$ is defined in the same way with $S'$ in place of $S(H)$.

Status: a definition of this project from the CP1 research notes, checked by the referee report on them. The case of no leading pair is open.

This statement is not in Lean.

Two pairs of the same weight have the form $(i, j)$ and $(i - 2, j + 1)$. So $w$ has no leading pair only if two such pairs both have the least value $V^*$, and no pair of larger weight does. By the remark after Definition 9.109.5, $V^* \le \min_iV_{i0} < \varphi_\infty$.

**Lemma 9.109.11 (the leading term at one level).** Let $w$ have the leading pair $(i_0, j_0)$ of weight $d$. For all large $M$, and then all large $J$:

1. $(i_0, j_0)$ is the only pair of $S(H)$ with the least value $V_{ij}(J)$ in (1). So $v_J(\hat w_M) = V_{i_0j_0}(J)$, and the residue of $\hat w_M/\kappa_{i_0j_0}$ is $\bar Z^{2^{M-1}d}$.
2. The residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^{M-1}d})$, and Lemmas 9.109.8 and 9.109.9, part 2, apply to $f = w_M$ with $N = 2^{M-1}d$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) Take $M$ and $J$ as in Lemma 9.109.7. Let $(i, j) \in S(H)$ be another pair. If $V_{ij} > V^*$, then $V_{ij}(J) - V_{i_0j_0}(J) \to V_{ij} - V^* > 0$. If $V_{ij} = V^*$, then $\operatorname{wt}(i, j) < d$, and
$$V_{ij}(J) - V_{i_0j_0}(J) = \frac{d - \operatorname{wt}(i, j)}2(\lambda - \gamma_J) > 0.$$
There are finitely many pairs, so for $J$ large the pair $(i_0, j_0)$ has the unique least value. The monomials of different pairs may coincide, but the term of least value is unique, so $v_J(\hat w_M) = V_{i_0j_0}(J)$ and the residue is that of Lemma 9.109.7, part 3.

(2) Take $\kappa = \kappa_{i_0j_0}$ and $N = 2^{M-1}d$ in Lemma 9.109.8. $\square$

The lower bound comes from the Newton polygon, as in Lemma 9.108.7. The coefficient that we use is the one of the leading pair.

**Lemma 9.109.12 (the lower bound).** Let $w \in K_0[t_1, t_2] \setminus U$ have a leading pair of weight $d$. Then
$$\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + \frac2d(\varphi_\infty - V^*) > \lambda.$$

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked each contribution, the uniqueness of the leading contribution and the limit, and found it correct. The proof is elementary, with the Newton polygon over $\mathbb{M}$ [Kuh-book].

This statement is not in Lean.

*Proof.* Fix $N \ge 1$, and take the elements $\sigma_n$ of (F6) for $M = N$. For $\omega \in \mathbb{M}$ put
$$f_N(\omega) = H\Big(T_N + c_0t_2 + \sum_{n=1}^Nc_n\omega^{2^{N-n}},\ t_2 + \omega^{2^N}\Big) - w.$$
This is a polynomial in $\omega$ over $\mathbb{M}$. In characteristic 2, $y_n + \omega^{2^{N-n}} = (y_N + \omega)^{2^{N-n}} + \sigma_n$ and $t_2 + \omega^{2^N} = (y_N + \omega)^{2^N} + \sigma_0$. So $f_N(\omega) = g(y_N + \omega)$ with
$$g(\Omega) = H\Big(\sum_{n=1}^Nc_n\big(\Omega^{2^{N-n}} + \sigma_n\big),\ \Omega^{2^N} + \sigma_0\Big) - w \in K_0(w)[\Omega].$$

The constant term. $T_N + c_0t_2 = R_1 - R_{N+1}$, so $f_N(0) = H(R_1 + R_{N+1}, t_2) - H(R_1, t_2) = \sum_{i \ge 1}H_{(i,0)}(R_1, t_2)R_{N+1}^i$. Thus $\nu(f_N(0)) \ge \varphi_N := \min\{h_{i0} + i\nu_{N+1} : (i, 0) \in S(H)\}$. Also $f_N(0) \ne 0$: the element $T_N + c_0t_2$ lies in $U^{ac}$, so $f_N(0) = 0$ would give $w \in U^{ac} \cap F = U$ (Proposition 9.108.6, part 1).

The coefficient of $\omega^m$ with $m = 2^{N-1}d$. Put $\mathrm{pt}_N = (T_N + c_0t_2, t_2)$. By the Taylor formula at $\mathrm{pt}_N$, $f_N(\omega) - f_N(0) = \sum_{(i,j) \in S(H)}H_{(i,j)}(\mathrm{pt}_N)\big(\sum_{n=1}^Nc_n\omega^{2^{N-n}}\big)^i\omega^{2^Nj}$. Expand the $i$-th power. The coefficient $A_m$ of $\omega^m$ is a sum of contributions $\epsilon\,H_{(i,j)}(\mathrm{pt}_N)\prod_{l=1}^ic_{n_l}$, over the pairs $(i, j) \in S(H)$ and the multisets $1 \le n_1 \le \dots \le n_i \le N$ with
$$\sum_{l=1}^i2^{-n_l} + j = \frac d2,$$
where $\epsilon \in \{0, 1\}$ is a multinomial coefficient modulo 2. As in the proof of Lemma 9.109.7, part 1, (F2) gives $\nu(H_{(i,j)}(\mathrm{pt}_N)) = h_{ij}$ for all large $N$. With $\mu_n = e_n - \lambda/2^n$ and the displayed condition, a contribution has the value
$$h_{ij} + \sum_l\mu_{n_l} = h_{ij} + \sum_le_{n_l} + j\lambda - \frac{d\lambda}2 \ge V_{ij} - \frac{d\lambda}2,$$
since $e_n \ge e_1$ for $n \ge 1$ (F1). Since each $n_l \ge 1$, the condition gives $\operatorname{wt}(i, j)/2 \ge d/2$, with equality only if all $n_l = 1$.

The leading pair with all $n_l = 1$ gives one contribution, with $\epsilon = 1$ and the value $h_{i_0j_0} + i_0\mu_1 = V^* - d\lambda/2$. Every other contribution has a larger value, by a gap that does not depend on $N$. Indeed, let a contribution come from $(i, j)$. If $V_{ij} > V^*$, its value exceeds $V^* - d\lambda/2$ by at least $V_{ij} - V^*$. If $V_{ij} = V^*$, then $\operatorname{wt}(i, j) \ge d$ and the choice of the leading pair give $\operatorname{wt}(i, j) = d$ and $(i, j) = (i_0, j_0)$, and then all $n_l = 1$, so the contribution is the leading one. So $\nu(A_m) = V^* - d\lambda/2$ for all large $N$.

The root. By the Newton polygon over the algebraically closed field $\mathbb{M}$, $f_N$ has a root $\omega_0$ with
$$\nu(\omega_0) \ge \frac{\nu(f_N(0)) - \nu(A_m)}m \ge \frac{\varphi_N - V^* + d\lambda/2}{2^{N-1}d}.$$
Then $y_N + \omega_0$ is a root of $g$, and $g \ne 0$ because $g(y_N + \omega) = f_N(\omega)$ and $f_N(0) \ne 0$. So $X = (y_N + \omega_0)^{2^N} + \sigma_0 = t_2 + \omega_0^{2^N}$ is algebraic over $K_0(w)$, and
$$\nu(t_2 - X) = 2^N\nu(\omega_0) \ge \lambda + \frac2d(\varphi_N - V^*).$$
Let $N \to \infty$. Then $\nu_{N+1} \to \delta$, so $\varphi_N \to \varphi_\infty$. The last inequality of the lemma is $V^* < \varphi_\infty$. $\square$

### Part D. Weight at least 3

If the weight $d$ of $w$ is at least $3$, the residue field $k(\bar Z^{2^{M-1}d})$ of $K_0^{ac}(w_M)$ does not contain the residue $\bar Z^{2^M}$ of $t_2$ itself. This is the simplest case.

**Theorem 9.109.13 (weight at least 3).** Let $w \in K_0[t_1, t_2] \setminus U$ have a leading pair of weight $d \ge 3$. Then $\nu(t_2 - a) < \lambda$ for every $a \in K_0^{ac}(w)$, and
$$\operatorname{dist}(t_2, K_0(w)) \le \lambda < \lambda + \frac2d(\varphi_\infty - V^*) \le \operatorname{dist}(t_2, K_0(w)^{ac}).$$
So $t_2$ has algebraic type over $K_0(w)$, and $w$ is the first entry of no generating good pair and of no henselian good pair.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct and noted that no other condition is needed. The proof is elementary, with the facts on Gauss valuations [Kuh-book].

This statement is not in Lean.

*Proof.* Let $a \in K_0^{ac}(w)$. Fix $M$ as in Lemmas 9.109.6, 9.109.7 and 9.109.11, and then $J$ large. Write
$$Y - a_M = \hat Y + \psi, \qquad \psi = Y(\alpha_J) - a_M \in K_0^{ac}(w_M).$$
By Lemma 9.109.7, part 2, $v_J(\hat Y) = \gamma_J$, and the residue of $\hat Y/\pi_J^{2^M}$ is $\bar Z^{2^M}$. The residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^{M-1}d})$ (Lemma 9.109.11). The number $2^{M-1}d$ divides $2^M$ only if $d$ divides $2$, and $d \ge 3$. So $\bar Z^{2^M} \notin k(\bar Z^{2^{M-1}d})$ by Lemma 9.109.9, part 1, and part 2 gives $v_J(\hat Y + \psi) \le \gamma_J$. By Lemma 9.109.6, $\nu(t_2 - a) \le \gamma_J < \lambda$.

So $\operatorname{dist}(t_2, K_0(w)) \le \lambda$. Lemma 9.109.12 gives the lower bound, and it is greater than $\lambda$. The test (T) gives the algebraic type, and Corollary 9.108.3 gives the rest. $\square$

This contains Theorem 9.108.12, part 1: for $w = t_1 + \Phi(t_2) + \beta$ with $n^* < 0$ the leading pair is $(0, 2^m)$ with $m = -n^* \ge 1$ (Part H).

### Part E. The leading pair (0, 1)

Now $d = 2$, and the residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^M})$. It contains the residue of $\hat Y$, so $\hat Y$ must be removed. The terms $(0, 2^m)$ are additive in $\hat Y$, and we remove them with the iteration of the proof of Theorem 9.108.12, part 2. What is left is the rest $S'$ of the expansion.

Put $S' = S(H) \setminus \{(0, 2^m) : m \ge 0\}$. It contains every pair $(i, 0)$ of $S(H)$ with $i \ge 1$, so it is not empty by Lemma 9.109.4, part 3. When $S'$ has a leading pair $b$, we write $d_b = \operatorname{wt}(b)$ and $V_b = \min_{S'}V_{ij}$.

**Theorem 9.109.14 (the leading pair $(0, 1)$).** Let $w \in K_0[t_1, t_2] \setminus U$ have the leading pair $(0, 1)$, and assume that $S'$ has a leading pair $b$ of odd weight $d_b$. Then $\nu(t_2 - a) < V_b - V_{01} + \lambda$ for every $a \in K_0^{ac}(w)$, and
$$\operatorname{dist}(t_2, K_0(w)) \le V_b - V_{01} + \lambda < \varphi_\infty - V_{01} + \lambda \le \operatorname{dist}(t_2, K_0(w)^{ac}).$$
So $t_2$ has algebraic type over $K_0(w)$, and $w$ is the first entry of no generating good pair and of no henselian good pair. The pair $b = (1, 0)$ is the leading pair of $S'$ if and only if $V_{ij} > V_{10}$ for all $(i, j) \in S' \setminus \{(1, 0)\}$. Then the bounds read $h_{10} - h_{01} + e_1 < \varphi_\infty - h_{01}$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked the iteration, the positivity of $\eta$, the inequality $\beta_J > \gamma_J$, the residue of odd weight and the lower bound, and found it correct.

This statement is not in Lean.

*Proof.* Let $a \in K_0^{ac}(w)$. Fix $M$ as in Lemmas 9.109.6, 9.109.7 and 9.109.11. Then fix $J$ large for these lemmas, and so large that $b$ is the only pair of $S'$ with the least value $V_{ij}(J)$; the proof of Lemma 9.109.11, part 1, with $S'$ in place of $S(H)$, gives this. Write $H_{ij} = H_{(i,j)}(P_J) \in K_0$. Put
$$q = \hat w_M/H_{01}, \qquad \vartheta_m = H_{0,2^m}/H_{01} \ (m \ge 1), \qquad B' = \sum_{(i,j) \in S'}\frac{H_{ij}}{H_{01}}\hat R^i\hat Y^j,$$
with $\vartheta_m = 0$ when $(0, 2^m) \notin S(H)$. Then $q \in K_0^{ac}(w_M)$, and by (1), $q = \hat Y + \sum_{m \ge 1}\vartheta_m\hat Y^{2^m} + B'$.

Values. By the choice of $J$ and Lemma 9.109.7, part 3, $B'$ has the value $\beta_J = V_b(J) - h_{01}$, and its residue after division by $\kappa_b/H_{01}$ is $\bar Z^{2^{M-1}d_b}$. The pair $(0, 1)$ has the unique least value at $J$ (Lemma 9.109.11), and $V_{01}(J) = h_{01} + \gamma_J$. So $\beta_J > \gamma_J$, and
$$\eta := \min_{m \ge 1}\big(\nu(\vartheta_m) + (2^m - 1)\gamma_J\big) = \min_{m \ge 1}\big(V_{0,2^m}(J) - V_{01}(J)\big) > 0.$$
So $\nu(\vartheta_m) + 2^mx \ge x + \eta$ for each $x \ge \gamma_J$.

The iteration. Put $q_0 = q$ and $q_{i+1} = q + \sum_m\vartheta_mq_i^{2^m}$. All $q_i$ lie in $K_0^{ac}(w_M)$. Put $D_i = \hat Y + q_i + B'$. In characteristic 2, $D_0 = \sum_m\vartheta_m\hat Y^{2^m}$ and
$$D_{i+1} = (\hat Y + q + B') + \sum_m\vartheta_mq_i^{2^m} = \sum_m\vartheta_m(\hat Y + q_i)^{2^m} = \sum_m\vartheta_m(D_i + B')^{2^m}.$$
By induction, $v_J(D_i) \ge \min(\gamma_J + (i + 1)\eta, \beta_J + \eta)$. For $i = 0$ this is the bound with $x = \gamma_J$. For the step, $x = v_J(D_i + B') \ge \min(v_J(D_i), \beta_J) \ge \gamma_J$, so $v_J(D_{i+1}) \ge x + \eta \ge \min(\gamma_J + (i + 2)\eta, \beta_J + \eta)$. Fix $i$ with $\gamma_J + (i + 1)\eta > \beta_J$. Then $v_J(D_i) > \beta_J$, and
$$Y - a_M = B' + D_i + \psi, \qquad \psi = q_i + Y(\alpha_J) - a_M \in K_0^{ac}(w_M).$$

The obstruction. The element $B' + D_i$ has the value $\beta_J$ and the residue $\bar Z^{2^{M-1}d_b}$ after division by $\kappa_b/H_{01}$. The residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^M})$ (Lemma 9.109.11 with $d = 2$), and $2^M$ does not divide $2^{M-1}d_b$, since $d_b$ is odd. Lemma 9.109.9 gives $v_J(Y - a_M) \le \beta_J$. By Lemma 9.109.6,
$$\nu(t_2 - a) \le \beta_J = V_b - \frac{d_b}2(\lambda - \gamma_J) - h_{01} < V_b - h_{01} = V_b - V_{01} + \lambda.$$

The lower bound. Lemma 9.109.12 with $d = 2$ and $V^* = V_{01}$ gives $\lambda + \varphi_\infty - V_{01}$. Since $S'$ contains every $(i, 0) \in S(H)$, $V_b \le \min_iV_{i0} < \varphi_\infty$. The test (T) and Corollary 9.108.3 give the rest.

For the last two claims: $(1, 0)$ is the only pair of weight $1$, so it is the leading pair of $S'$ exactly when its value is less than every other value in $S'$. Then $V_{10} - V_{01} + \lambda = h_{10} + e_1 - h_{01}$ and $\varphi_\infty - V_{01} + \lambda = \varphi_\infty - h_{01}$. $\square$

This contains Theorem 9.108.12, part 2: for $w = t_1 + \Phi(t_2) + \beta$ with $n^* = 0$, the leading pair is $(0, 1)$, $S' = \{(1, 0)\}$, and the bound $h_{10} - h_{01} + e_1$ is $e_1 - \nu(\tilde c_0)$ (Part H).

### Part F. The leading pair (1, 0)

Now $d = 1$, and the residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^{M-1}})$. This is the main case of Section 9.108, and we use its contraction process. The pairs $(1, 0)$ and $(0, 2^m)$ form an additive part, to which the process applies. The other pairs form a part that is not additive. It can spoil the residue argument, so we need it to lie well above the additive part.

Put
$$\mathcal{N} = S(H) \setminus \big(\{(1, 0)\} \cup \{(0, 2^m) : m \ge 0\}\big), \qquad \operatorname{ex}(w) = \min_{(i,j) \in \mathcal{N}}V_{ij} - V_{10},$$
with $\operatorname{ex}(w) = \infty$ if $\mathcal{N} = \emptyset$, and $C_\rho = \min\big(2(e_3 - e_1), 3(e_2 - e_1)\big)$. We call $\operatorname{ex}(w)$ the *excess* of $w$.

If $(1, 0)$ is the leading pair, then $V_{10} < V_{ij}$ for every other pair of $S(H)$, since every other pair has a larger weight. So $\operatorname{ex}(w) > 0$. Recall $\nu(\rho_2) = \min(3\mu_2 - 3\mu_1, 2\mu_3 - 2\mu_1)$ from Theorem 9.108.13. Since $2(e_3 - e_1) = 2\mu_3 - 2\mu_1 - 3\lambda/4$ and $3(e_2 - e_1) = 3\mu_2 - 3\mu_1 - 3\lambda/4$,
$$\lambda + C_\rho = \nu(\rho_2) + \frac\lambda4.$$

**Theorem 9.109.15 (the leading pair $(1, 0)$).** Let $w \in K_0[t_1, t_2] \setminus U$ have the leading pair $(1, 0)$, and assume
$$2\operatorname{ex}(w) > C_\rho \quad \text{and} \quad \operatorname{ex}(w) + 2(e_2 - e_1) > C_\rho. \qquad \text{(L1c)}$$
Then $\nu(t_2 - a) < \nu(\rho_2) + \lambda/4$ for every $a \in K_0^{ac}(w)$, and
$$\operatorname{dist}(t_2, K_0(w)) \le \lambda + C_\rho = \nu(\rho_2) + \frac\lambda4 \le 2e_3 - 2\mu_1 < g_1 \le \operatorname{dist}(t_2, K_0(w)^{ac}).$$
So $t_2$ has algebraic type over $K_0(w)$, and $w$ is the first entry of no generating good pair and of no henselian good pair.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked the transfer of the process, the chains that enter the height $0$, the bound for the part that is not additive and the lower bound, and found it correct.

This statement is not in Lean.

*Proof.* Let $a \in K_0^{ac}(w)$. Fix $M \ge 3$ as in Lemmas 9.109.6, 9.109.7 and 9.109.11, and then $J$ large for these lemmas. Write $X = X_J$, $\xi = X^{2^{M-1}}$ and $H_{ij} = H_{(i,j)}(P_J) \in K_0$. Here $H_{10} \ne 0$. Put $\vartheta_m = H_{0,2^m}/H_{10}$ for $m \ge 0$, with $\vartheta_m = 0$ when $(0, 2^m) \notin S(H)$, and
$$A = \hat R + \sum_{m \ge 0}\vartheta_mX^{2^{M+m}} = c_1\xi + V, \qquad V = \sum_{n=2}^Mc_nX^{2^{M-n}} + \sum_{m \ge 0}\vartheta_mX^{2^{M+m}}, \qquad N_M = \sum_{(i,j) \in \mathcal{N}}H_{ij}\hat R^i\hat Y^j.$$
By (1), $\hat w_M = H_{10}A + N_M$.

The process. The polynomial $A$ is additive in $X$, of the form of $W - \kappa$ in Section 9.108, with the variable $X$ in place of $Z$, the terms $c_n$ of level $n \ge 2$, and the terms $\vartheta_m$ in place of $\tilde c_{-m}$. As there, the monomial $\xi^{2^h}$ has the height $h$ and a term $r\xi^{2^h}$ has the value $\operatorname{tv}(r, h) = \nu(r) + 2^h\gamma_J/2$. The term of level $n \ge 2$ has the cost $\varepsilon_n = (\mu_n + \gamma_J/2^n) - (\mu_1 + \gamma_J/2)$, and the term $\vartheta_mX^{2^{M+m}}$, at the height $m + 1$, has the cost
$$\varepsilon_{-m} = \nu(\vartheta_m) + 2^m\gamma_J - \Big(\mu_1 + \frac{\gamma_J}2\Big) = V_{0,2^m}(J) - V_{10}(J),$$
by Lemma 9.109.7, part 1. By Lemma 9.109.11, part 1, $\varepsilon_{-m} > 0$, and by (1) of Section 9.108, $0 < \varepsilon_2 < \varepsilon_3 < \cdots$. Run the process before Lemma 9.108.14 with $G_0 = \hat Y = \xi^2$ and with $A$ in place of $W - \kappa$. The proof of Lemma 9.108.14 uses only these properties of the costs, so it applies word for word. It gives additive $G_k \in K_0[X]$ and $Q_k \in K_0[X]$ with $\hat Y = G_k + Q_k(A)$, with $v_J(G_k^+) \ge \gamma_J + k\varepsilon_{\min}$, and, for $k \ge 2$, with a term $\rho_2'\xi^{1/2}$ of height $-1$ in $G_k$ such that $\nu(\rho_2') = \nu(\rho_2)$.

The part that is not additive. Since $Q_k$ is additive and $A = (\hat w_M + N_M)/H_{10}$,
$$Y - a_M = \hat Y + Y(\alpha_J) - a_M = G_k + Q_k(N_M/H_{10}) + \psi, \qquad \psi = Q_k(\hat w_M/H_{10}) + Y(\alpha_J) - a_M \in K_0^{ac}(w_M).$$
Put $\operatorname{ex}_J = \min_{\mathcal{N}}V_{ij}(J) - V_{10}(J)$. By Lemma 9.109.7, part 3, $v_J(N_M/H_{10}) \ge \min_{\mathcal{N}}V_{ij}(J) - h_{10}$. By construction, $Q_k = \sum(r/c_1^{2^j})X^{2^j}$, a sum over the terms $r\xi^{2^j}$ with $j \ge 0$ that the process has removed. The contribution of such a term has the value at least
$$\nu(r) - 2^j\mu_1 + 2^j\Big(\min_{\mathcal{N}}V_{ij}(J) - h_{10}\Big) = \operatorname{tv}(r, j) + 2^j\operatorname{ex}_J.$$
The removed term is the end of a chain that starts at the height $1$, and $\operatorname{tv}(r, j)$ is $\gamma_J$ plus the cost of the chain (proof of Lemma 9.108.14, part 2). If $j \ge 1$, the value is at least $\gamma_J + 2\operatorname{ex}_J$. If $j = 0$, the chain has entered the height $0$. A step by a term $\vartheta_m$ ends at the height at least $1$, so the chain entered the height $0$ by a step with a term $c_n$, $n \ge 2$, from the height $n - 1 \ge 1$. That step costs $2^{n-1}\varepsilon_n \ge 2\varepsilon_2$, so the value is at least $\gamma_J + 2\varepsilon_2 + \operatorname{ex}_J$. So
$$v_J\big(Q_k(N_M/H_{10})\big) \ge \gamma_J + \min\big(2\operatorname{ex}_J, 2\varepsilon_2 + \operatorname{ex}_J\big),$$
for every $k$. As $J \to \infty$, $\operatorname{ex}_J \to \operatorname{ex}(w)$ and $\varepsilon_2 \to e_2 - e_1$, so the right side tends to $\lambda + \min(2\operatorname{ex}(w), 2(e_2 - e_1) + \operatorname{ex}(w))$. By (L1c) this is greater than $\lambda + C_\rho = \nu(\rho_2) + \lambda/4$, which is the limit of $\nu(\rho_2) + \gamma_J/4$. So we may take $J$ so large that $v_J(Q_k(N_M/H_{10})) > \nu(\rho_2) + \gamma_J/4$ for every $k$.

The obstruction. Fix $k \ge 2$ so large that $\gamma_J + k\varepsilon_{\min} > \nu(\rho_2) + \gamma_J/4$. The terms of $G_k$ are monomials $r\xi^{2^h}$ with distinct exponents. Their least value $v_0$ is at most $\nu(\rho_2) + \gamma_J/4$, the value of the term of height $-1$, and it is attained only at negative heights. Take $c \in K_0^{ac}$ with $\nu(c) = v_0$. The residue of $G_k/c$ is a nonzero sum of monomials $\bar Z^{2^{M-1+h}}$ with $h < 0$. By the choice of $J$, $\theta = G_k + Q_k(N_M/H_{10})$ has the value $v_0$ and the same residue after division by $c$. By Lemma 9.109.11 with $d = 1$, the residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^{M-1}})$, and no exponent $2^{M-1+h}$ with $h < 0$ is divisible by $2^{M-1}$. Lemma 9.109.9 gives $v_J(Y - a_M) = v_J(\theta + \psi) \le v_0$. By Lemma 9.109.6, $\nu(t_2 - a) \le \nu(\rho_2) + \gamma_J/4 < \nu(\rho_2) + \lambda/4$.

The bounds. The inequalities $\nu(\rho_2) + \lambda/4 \le 2e_3 - 2\mu_1 < g_1$ are those of Theorem 9.108.13. Lemma 9.109.12 with $d = 1$ and $V^* = V_{10}$ gives $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + 2(\varphi_\infty - V_{10})$. For each $(i, 0) \in S(H)$,
$$h_{i0} + i\delta - V_{10} = (V_{i0} - V_{10}) + i(\delta - e_1) \ge \delta - e_1,$$
since $V_{i0} \ge V_{10}$, $i \ge 1$ and $\delta > e_1$. So $\lambda + 2(\varphi_\infty - V_{10}) \ge \lambda + 2\delta - 2e_1 = 2\delta - 2\mu_1 = g_1$. The test (T) and Corollary 9.108.3 give the rest. $\square$

If $\mathcal{N} = \emptyset$, then (L1c) holds, and $w$ is an additive first entry of Section 9.108. Indeed, the Hasse derivatives compose by $(H_{(a,b)})_{(i,j)} = \binom{a+i}{i}\binom{b+j}{j}H_{(a+i,b+j)}$. If $\mathcal{N} = \emptyset$, this vanishes for $(a, b) = (1, 0)$ and $(i, j) \ne (0, 0)$, and for $(a, b) = (0, 2^m)$ and $(i, j) \ne (0, 0)$, since $\binom{2^{m'}}{j}$ is even for $0 < j < 2^{m'}$. So $H_{(1,0)}$ and all $H_{(0,2^m)}$ are constants, $H = \omega X_1 + \Psi(X_2) + \beta$ with $\omega \in K_0^\times$ and $\Psi$ additive, and $K_0(w) = K_0(R_1 + \omega^{-1}\Psi(t_2) + \omega^{-1}\beta)$. This is the case $n^* = 1$ of Theorem 9.108.15.

### Part G. The sample member

We now compute the weights and the values for five first entries in the sample member. Each of them fails, and each needs a different theorem.

**Example 9.109.16 (the sample member).** Take the sample member of Example 9.108.25: $\lambda = 1$, $\gamma_0 = \mu_0 = \nu_0 = 0$, $\nu(t_2) = 0$, $\nu_1 = \sqrt2$ and $\nu_2 = 2$. Then $e_1 = 5\sqrt2 - 11/2 = 1.571068$, so $\mu_1 = 5\sqrt2 - 6$, and $\delta \in [2.74998, 2.75010]$.

1. The constants. $e_2 - e_1 = 9\sqrt2 - 49/4 = 0.477922$ and $e_3 - e_1 = 301/8 - 26\sqrt2 = 0.855447$. So $C_\rho = 3(e_2 - e_1) = 27\sqrt2 - 147/4 = 1.433766$, which is less than $2(e_3 - e_1) = 1.710894$. The first condition of (L1c) is $\operatorname{ex}(w) > C_\rho/2 = 0.716883$. The second is $\operatorname{ex}(w) > C_\rho - 2(e_2 - e_1) = 0.477922$, so it follows from the first. Also $\lambda + C_\rho = 27\sqrt2 - 143/4 = 2.433766$, $2e_3 - 2\mu_1 = 2.710895$, and $g_1 = 2\delta - 2\mu_1 \ge 3.357824$.
2. $w = t_1t_2$. Here $H = X_1X_2 + c_0X_2^2$, and $H_{(1,0)} = X_2$, $H_{(0,1)} = X_1$, $H_{(1,1)} = 1$ and $H_{(0,2)} = c_0$. So $h_{10} = \nu(t_2) = 0$, $h_{01} = \nu_1$, $h_{11} = 0$ and $h_{02} = \mu_0 = 0$, and $V_{10} = 1.571068$, $V_{01} = 1 + \sqrt2 = 2.414214$, $V_{11} = 2.571068$ and $V_{02} = 2$. The leading pair is $(1, 0)$, $\mathcal{N} = \{(1, 1)\}$ and $\operatorname{ex}(w) = 1 > 0.716883$, with the margin $0.283117$. By Theorem 9.109.15, $t_1t_2$ fails, with $\operatorname{dist}(t_2, K_0(t_1t_2)) \le 2.433766 < 3.357824 \le \operatorname{dist}(t_2, K_0(t_1t_2)^{ac})$.
3. $w = t_1^2 + t_1t_2$. Here $H = X_1^2 + X_1X_2 + (c_0^2 + c_0)X_2^2$, and $H_{(1,0)} = X_2$, $H_{(0,1)} = X_1$, $H_{(2,0)} = 1$, $H_{(1,1)} = 1$ and $H_{(0,2)} = c_0^2 + c_0$. Since $c_0 = b_0$ is transcendental over $\mathbb{F}_2$, $\nu(c_0^2 + c_0) = 0$. So $V_{10} = 1.571068$, $V_{01} = 2.414214$, $V_{20} = 2e_1 = 3.142136$, $V_{11} = 2.571068$ and $V_{02} = 2$. The leading pair is $(1, 0)$, $\mathcal{N} = \{(2, 0), (1, 1)\}$, and $\operatorname{ex}(w) = 2.571068 - 1.571068 = 1$. By Theorem 9.109.15, $t_1^2 + t_1t_2$ fails, with the same bounds as in part 2.
4. $w = t_1 + t_2^3$. Here $H = X_1 + c_0X_2 + X_2^3$, and $H_{(1,0)} = 1$, $H_{(0,1)} = c_0 + X_2^2$, $H_{(0,2)} = X_2$ and $H_{(0,3)} = 1$. The element $c_0 + t_2^2$ has the value $0$, since its constant term $b_0 + a_0^2$ is not $0$. So $V_{10} = 1.571068$, $V_{01} = 1$, $V_{02} = 2$ and $V_{03} = 3$. The leading pair is $(0, 1)$, $S' = \{(1, 0), (0, 3)\}$, and its leading pair is $b = (1, 0)$, of odd weight. By Theorem 9.109.14, $t_1 + t_2^3$ fails, with $\operatorname{dist}(t_2, K_0(w)) \le e_1 = 1.571068 < \delta = \varphi_\infty - h_{01} \le \operatorname{dist}(t_2, K_0(w)^{ac})$.
5. $w = t_1t_2^2$. Here $H = X_1X_2^2 + c_0X_2^3$, and $H_{(1,0)} = X_2^2$, $H_{(0,1)} = c_0X_2^2$, $H_{(0,2)} = X_1 + c_0X_2$, $H_{(0,3)} = c_0$ and $H_{(1,2)} = 1$, while $H_{(1,1)} = 0$. The element $H_{(0,2)}(R_1, t_2) = t_1$ has the value $\nu_0 = 0$. So $V_{10} = 1.571068$, $V_{01} = 1$, $V_{02} = 2$, $V_{03} = 3$ and $V_{12} = 3.571068$. The leading pair is $(0, 1)$, and the leading pair of $S' = \{(1, 0), (0, 3), (1, 2)\}$ is $b = (1, 0)$. By Theorem 9.109.14, $t_1t_2^2$ fails, with the same bounds as in part 4.
6. $w = t_1t_2 + u^{-5}t_2^2$. Here $H = X_1X_2 + (c_0 + u^{-5})X_2^2$, and $H_{(0,2)} = c_0 + u^{-5}$ has the value $-5$. So $V_{02} = -3$, while $V_{10}$, $V_{01}$ and $V_{11}$ are as in part 2. The leading pair is $(0, 2)$, of weight $d = 4$, and $\varphi_\infty = h_{10} + \delta = \delta$. By Theorem 9.109.13, $w$ fails, with $\operatorname{dist}(t_2, K_0(w)) \le 1 < \frac52 + \frac\delta2 \le \operatorname{dist}(t_2, K_0(w)^{ac})$, where $\frac52 + \frac\delta2 \in [3.87499, 3.87505]$.
7. A check with $w = t_1^3 \in E$. Here $H = (X_1 + c_0X_2)^3$, and the nonzero Hasse derivatives are $H_{(1,0)} = t_1^2$, $H_{(0,1)} = c_0t_1^2$, $H_{(2,0)} = t_1$, $H_{(0,2)} = c_0^2t_1$, $H_{(3,0)} = 1$, $H_{(2,1)} = c_0$, $H_{(1,2)} = c_0^2$ and $H_{(0,3)} = c_0^3$, evaluated at $(R_1, t_2)$; here $H_{(1,1)} = 6c_0t_1 = 0$. The values are $V_{01} = 1$, $V_{10} = 1.571068$, $V_{02} = 2$, $V_{03} = 3$, $V_{20} = 3.142136$, $V_{12} = 3.571068$, $V_{21} = 4.142136$ and $V_{30} = 4.713203$. The leading pair is $(0, 1)$, and the leading pair of $S'$ is $b = (1, 0)$. Theorem 9.109.14 gives $\operatorname{dist}(t_2, K_0(t_1^3)) \le h_{10} - h_{01} + e_1 = e_1 - \mu_0 = \lambda_2$. This is the bound of Theorem 9.106.17 for $E$, as it must be, since $K_0(t_1^3)^{ac} = E^{ac}$.

Status: a computation of this project from the CP1 research notes, checked by the referee report on them, which recomputed the five failures and the numbers, including the excess $1 > 0.716883$ for $t_1t_2$.

This statement is not in Lean.

*Proof.* The Hasse derivatives follow from the binomial formula in characteristic 2; for example $H_{(0,1)}$ of $X_1X_2^2$ is $2X_1X_2 = 0$, and $H_{(0,1)}$ of $c_0X_2^3$ is $3c_0X_2^2 = c_0X_2^2$. The values follow from Definition 9.109.5 with $h_{ij}$ read off from $\nu(t_2) = \nu(t_1) = \mu_0 = 0$ and $\nu(R_1) = \nu_1$. The numbers are those of Example 9.108.25 and Theorem 9.108.13, with $\mu_n = e_n - 2^{-n}$. In part 6, $\varphi_\infty$ is the minimum over the one pair $(1, 0)$, with $h_{10} = 0$. $\square$

The first entry $w = R_1^2 + \kappa t_2$ with $\kappa = u^{10\sqrt2 - 12}$ shows that the leading pair can fail to exist. Here $H = X_1^2 + \kappa X_2$, so $S(H) = \{(2, 0), (0, 1)\}$, $H_{(2,0)} = 1$, $H_{(0,1)} = \kappa$, and $V_{20} = 2e_1 = 10\sqrt2 - 11 = V_{01}$. Both pairs have the weight $2$ and the least value. Since $R_1^2 = t_1^2 + c_0^2t_2^2$, this $w$ is the Frobenius form $t_1^2 + c_0^2t_2^2 + \kappa t_2$, and Theorem 9.108.20 treats it.

### Part H. Additive first entries without (NC)

Theorem 9.108.19 treats $L(t_1) + \Phi(t_2) + \beta$ under the condition (NC) of Definition 9.108.18. The three theorems above apply to these forms with no such condition, whenever the leading pair is not $(2, 0)$.

**Proposition 9.109.17 (additive forms).** Let $L = \sum_{s=0}^S\omega_sX^{2^s} \ne 0$ and $\Phi = \sum_{m=0}^Dd_mX^{2^m}$ be additive in $K_0[X]$, let $\beta \in K_0$, and put $w = L(t_1) + \Phi(t_2) + \beta$. Then $H = L(X_1 + c_0X_2) + \Phi(X_2) + \beta$, the set $S(H)$ consists of the pairs $(2^s, 0)$ with $\omega_s \ne 0$ and the pairs $(0, 2^m)$ with $\omega_mc_0^{2^m} + d_m \ne 0$, and
$$V_{2^s,0} = \nu(\omega_s) + 2^se_1, \qquad V_{0,2^m} = \nu\big(\omega_mc_0^{2^m} + d_m\big) + 2^m\lambda,$$
with $\omega_m = 0$ for $m > S$ and $d_m = 0$ for $m > D$. The first entry $w$ fails by the distance test through $t_2$ in each of these cases.

1. The leading pair is $(2^s, 0)$ with $s \ge 2$, or $(0, 2^m)$ with $m \ge 1$ (Theorem 9.109.13).
2. The leading pair is $(0, 1)$, $\omega_0 \ne 0$, and $V_{10} < V_{2^s,0}$ for every $s \ge 1$ with $\omega_s \ne 0$ (Theorem 9.109.14). Equality is not enough: then the leading pair of $S'$ is some $(2^s, 0)$ with $s \ge 1$, of even weight.
3. The leading pair is $(1, 0)$, and (L1c) holds with $\operatorname{ex}(w) = \min\{V_{2^s,0} : s \ge 1, \omega_s \ne 0\} - V_{10}$ (Theorem 9.109.15).

For $L = X$ the leading pair always exists, and it corresponds to the dominant index of Definition 9.108.10: $n^* = 1$ to $(1, 0)$, $n^* = 0$ to $(0, 1)$, and $n^* = -m < 0$ to $(0, 2^m)$. So cases 1, 2 and 3 give Theorems 9.108.12 and 9.108.15 again.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: in case 2 the inequality $V_{10} < V_{2^s,0}$ is strict for every $s \ge 1$ with $\omega_s \ne 0$. These cases replace (NC) for the leading pairs they treat.

This statement is not in Lean.

*Proof.* We have $t_1 = R_1 + c_0t_2$, so $w = H(R_1, t_2)$ with the given $H$, and $w \notin U$ since $L \ne 0$ and $R_1$, $t_2$ are algebraically independent. The polynomial $H - \beta$ is additive, so $H(X_1 + Y_1, X_2 + Y_2) - H(X_1, X_2) = L(Y_1 + c_0Y_2) + \Phi(Y_2) = \sum_s\omega_sY_1^{2^s} + \sum_m(\omega_mc_0^{2^m} + d_m)Y_2^{2^m}$. This gives $S(H)$, constant Hasse derivatives, and the values.

(1) The pair $(2^s, 0)$ has the weight $2^s \ge 4$, and $(0, 2^m)$ has the weight $2^{m+1} \ge 4$. Apply Theorem 9.109.13.

(2) Here $S' = \{(2^s, 0) : \omega_s \ne 0\}$. Under the hypothesis, $(1, 0)$ is its unique pair of least value, so it is its leading pair, of weight $1$. Apply Theorem 9.109.14. If $V_{2^s,0} = V_{10}$ for some $s \ge 1$, or if $\omega_0 = 0$, then the leading pair of $S'$, if it exists, has the weight $2^s$ for some $s \ge 1$, and Theorem 9.109.14 does not apply.

(3) Here $\mathcal{N} = \{(2^s, 0) : s \ge 1, \omega_s \ne 0\}$. Apply Theorem 9.109.15.

For $L = X$: $S(H) \subseteq \{(1, 0)\} \cup \{(0, 2^m)\}$, $V_{10} = e_1 = \ell_1(\lambda)$, and $H_{(0,2^m)} = \tilde c_{-m}$ in the notation of Section 9.108, so $V_{0,2^m} = \ell_{-m}(\lambda)$. The weights $1$ and $2^{m+1}$ are distinct, so a leading pair exists, and the pair of least value and largest weight is the term of least value and least index $n$. That is the definition of $n^*$. Here $\mathcal{N} = \emptyset$. $\square$

The cases that the proposition leaves open are these: the leading pair $(2, 0)$; no leading pair, that is, $V_{2^{m+1},0} = V_{0,2^m}$ at the least value; the leading pair $(0, 1)$ with $\omega_0 = 0$ or with $V_{2^s,0} \le V_{10}$ for some $s \ge 1$; and the leading pair $(1, 0)$ with an excess that fails (L1c). Theorem 9.108.19 still treats these cases when (NC) holds.

### Part I. The root $z_1$ and case 9

Proposition 9.108.6 showed $z_1 \notin F$ and left open whether $z_1 \in F^h$. If it is, then $z_1$ is a root in $F^h$ of a polynomial over $E$, and case 8 of Theorem 9.7.2 can be tested with it. The next proposition reduces the question to an approximation in $F$.

**Proposition 9.109.18 (the root $z_1$ and the henselization).** Put $T = t_1 + c_0s_0$ and $v = (c_0z_1 + t_1)/c_1$ as in Proposition 9.108.6, part 2, and put $\chi = (c_0/c_1)v$ and $\theta = c_0T/c_1^2 \in E$.

1. $\chi^2 + \chi = \theta$, and $T = c_0y_1^2 + R_1$.
2. $z_1 \in F^h$ if and only if there is $g \in F$ with $\nu(\theta - g^2 - g) > 0$.
3. For $g = c_0R_1/c_1^2 \in F$, $\theta - g^2 - g = (c_0^2/c_1^4)R_2^2$, which has the value $2\mu_0 - 4\mu_1 + 2\nu_2$.
4. In the sample member, $\nu(T) = \gamma_1 = 12 - 8\sqrt2 = 0.686292$, $\nu(\theta) = 24 - 18\sqrt2 = -1.455844$, and the value in part 3 is $28 - 20\sqrt2 = -0.284271 < 0$. So the first approximation does not reach a positive value.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked the identity of part 3 and the numbers of part 4 and found them correct. Whether $z_1 \in F^h$ remains open.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.108.6, part 2, $c_0v^2 + c_1v = T$. With $v = (c_1/c_0)\chi$ this reads $(c_1^2/c_0)(\chi^2 + \chi) = T$. Also $t_1 = c_0t_2 + R_1$ and $t_2 = s_0 + y_1^2$, so $T = c_0y_1^2 + R_1$.

(2) The element $z_1$ is an affine function of $\chi$ over $E$, so $z_1 \in F^h$ if and only if $\chi \in F^h$. The two roots of $X^2 + X - \theta$ are $\chi$ and $\chi + 1$. Suppose that $g \in F$ has $\nu(\theta') > 0$ with $\theta' = \theta - g^2 - g$. The polynomial $X^2 + X - \theta'$ has the residue $X^2 + X$, with the simple root $0$. By Hensel's lemma in the henselian field $F^h$, it has a root $\chi' \in F^h$. Then $\chi' + g$ is a root of $X^2 + X - \theta$, so $\chi \in \{\chi' + g, \chi' + g + 1\} \subseteq F^h$. Conversely, let $\chi \in F^h$. The henselization of the rank one field $F$ lies in its completion $\hat F$ [Kuh-book], and $F$ is dense in $\hat F$. So there is $g \in F$ with $\nu(\chi - g) > 0$, and $\theta - g^2 - g = (\chi - g)^2 + (\chi - g)$ has a positive value.

(3) In characteristic 2, $g^2 + g = c_0^2R_1^2/c_1^4 + c_0R_1/c_1^2$ and $\theta = c_0^2y_1^2/c_1^2 + c_0R_1/c_1^2$. So $\theta - g^2 - g = (c_0^2/c_1^4)(c_1^2y_1^2 + R_1^2) = (c_0^2/c_1^4)(c_1y_1 + R_1)^2$, and $c_1y_1 + R_1 = R_2$.

(4) In the sample member $\mu_0 = 0$, $\mu_1 = 5\sqrt2 - 6$ and $\nu_2 = 2$. The term $c_0y_1^2 = c_0(t_2 - s_0)$ has the value $\gamma_1 = 12 - 8\sqrt2 < \nu_1$, so $\nu(T) = \gamma_1$ and $\nu(\theta) = \gamma_1 - 2\mu_1 = 24 - 18\sqrt2$. The value in part 3 is $4 - 4\mu_1 = 28 - 20\sqrt2$. $\square$

Case 9 of Theorem 9.7.2 is the list of data of Question 3.59.23. The next remark says why it does not apply to the family, and which question takes its place.

**Remark 9.109.19 (case 9 and the family).** Question 3.59.23 fixes the residue field $k = \overline{\mathbb{F}}_2$. The family of Section 9.106 takes an algebraically closed $k$ with $\operatorname{trdeg}(k/\mathbb{F}_2) = \infty$, which holds the algebraically independent constants $a_j$ and $b_n$, and $F$ is immediate over $K_0$, so the residue field of $F$ is this $k$. So the data of Question 3.59.23 are not members of the family, and case 9 does not apply to it. The analogue for this $k$ is a presentation of Test 2 type: a datum $(\vartheta^\circ, z)$ of Test 2 type over $k$ (Definition 9.20.1) whose field $K_0(\varphi(\vartheta^\circ), \vartheta^\circ + z)$ is $F$. Corollary 9.31.8 holds for every algebraically closed $k$ of characteristic 2. So such a presentation would put $F$ in cell 3, with M($F$) (part 1), and outside (O2) (part 2). Whether a member of the family has such a presentation is open.

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: the question does not apply to the family, and the open route is a presentation of Test 2 type.

This statement is not in Lean.

**Remark 9.109.20 (a heuristic for cell 4).** This remark is heuristic, not a proof. In each theorem of this section the obstruction lies one step below the residue field of $K_0^{ac}(w_M)$. For the weight $d \ge 3$ it is $\bar Z^{2^M}$ against $k(\bar Z^{2^{M-1}d})$. For the leading pair $(0, 1)$ it is $\bar Z^{2^{M-1}d_b}$ against $k(\bar Z^{2^M})$. For the leading pair $(1, 0)$ it is the level 2 residue against $k(\bar Z^{2^{M-1}})$. For the leading pair $(2, 0)$ the residue field is $k(\bar Z^{2^M})$, and one can subtract $\hat w_M/(H_{20}c_1^2)$ from $\hat Y$; the remainder starts with $(c_2/c_1)^2X^{2^{M-1}}$, which again has a residue outside the residue field. This suggests that the case $(2, 0)$ also fails, and that the family lies in cell 4. It is evidence, not a proof: the terms of the remainder that are not additive are not controlled, and a proof must treat every $w \in F$ (Proposition 9.20.6).

Status: a heuristic remark of this project from the CP1 research notes, checked by the referee report on them, which marks it as heuristic.

This statement is not in Lean.

### What stays open

1. First entries with no leading pair, that is, with two pairs $(i, j)$ and $(i - 2, j + 1)$ at the least value and no pair of larger weight there.
2. The leading pair $(2, 0)$, and the leading pair $(0, 1)$ when $S'$ has no leading pair or a leading pair of even weight.
3. The leading pair $(1, 0)$ with an excess that fails (L1c).
4. Rational first entries $w \in F \setminus K_0[t_1, t_2]$ that do not lie in $K_0(w')$ for a polynomial $w'$ treated here. Lemma 9.109.2 covers the elements of $K_0(w')$.
5. First entries in $F^h \setminus F$. Whether $z_1 \in F^h$ (Proposition 9.109.18); if it is, case 8 of Theorem 9.7.2 can be tested with it.
6. The additive forms $L(t_1) + \Phi(t_2) + \beta$ in the open cases after Proposition 9.109.17 that fail (NC).
7. Cell 3 against cell 4, the statements (S') and (HGP), and the existence of a presentation of Test 2 type of a member (Remark 9.109.19, Corollary 9.31.8).
8. Whether a member lies in (O2).
9. Lean: none of the statements of this section is in Lean.

### Exercises

1. Compute the Hasse derivatives of $X_1X_2 + c_0X_2^2$, and check the values of Example 9.109.16, part 2. Hint: $H(X_1 + Y_1, X_2 + Y_2)$ has the terms $X_2Y_1$, $X_1Y_2$, $Y_1Y_2$ and $c_0Y_2^2$.
2. Show that the term $\hat R^i\hat Y^j$ has the residue $\bar Z^{2^{M-1}(i + 2j)}$ after division by $c_1^i\pi_J^{2^{M-1}(i + 2j)}$. Hint: Lemma 9.109.7, part 2.
3. Show that, whenever Theorem 9.109.14 applies to $w = t_1^3$ with $b = (1, 0)$, its bound is $\lambda_2 = e_1 - \mu_0$. Hint: $h_{10} = 2\nu_0$ and $h_{01} = \mu_0 + 2\nu_0$, where $\nu_0 = \nu(t_1)$.
4. Show that for the weight $d = 1$ the bound of Lemma 9.109.12 is at least $g_1$. Hint: the end of the proof of Theorem 9.109.15.
5. Check the identity $\theta - g^2 - g = (c_0^2/c_1^4)R_2^2$ of Proposition 9.109.18. Hint: $R_1 = c_1y_1 + R_2$.
6. Let $w = R_1^2 + u^{10\sqrt2 - 12}t_2$ in the sample member. Show that $H_{(2,0)} = 1$, $H_{(0,1)} = u^{10\sqrt2 - 12}$ and $V_{20} = V_{01} = 10\sqrt2 - 11$, so $w$ has no leading pair. Show that $w = t_1^2 + c_0^2t_2^2 + u^{10\sqrt2 - 12}t_2$ is a Frobenius form, so Theorem 9.108.20 applies. Hint: $t_1^2 = R_1^2 + c_0^2t_2^2$.
7. Explain why the proof of Theorem 9.109.13 fails for $d \in \{1, 2\}$. Hint: $2^{M-1}d$ divides $2^M$.

### What this section does not prove

It does not prove that every first entry fails, so it does not prove (S') false, (HGP) false, or $F \in$ (O2). It does not treat the cases of the list "What stays open". It does not decide cell 3 against cell 4 for any member of the family, and it does not prove or refute M($F$) for the family. Remark 9.109.20 is a heuristic and proves nothing. Nothing in this section is in Lean.

### The next step

The next step is the leading pair $(2, 0)$, and the case of $S'$ with a leading pair of even weight. Remark 9.109.20 suggests the computation: subtract $\hat w_M/(H_{20}c_1^2)$, and control the terms that are not additive with an excess, as in Theorem 9.109.15. A second step is to decide whether $z_1 \in F^h$ by Proposition 9.109.18, and a third is to look for a presentation of Test 2 type of a member.

### Status

- Every statement of this section is a result of this project from the CP1 research notes, checked by the referee report on them, with its repairs applied. Remark 9.109.20 is heuristic and is marked so.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section adds one idea to Section 9.108: the weight $i + 2j$ of a pair of Hasse derivatives is the exponent of its residue at the level $M$, divided by $2^{M-1}$. The leading pair fixes the residue field of $K_0^{ac}(w)$ at that level, as the dominant index does for an additive $w$, and the Newton polygon of Lemma 9.108.7 extends to it through the coefficient of the leading pair. The contraction of Lemma 9.108.14 applies to the additive part of $w$, and the excess controls the rest.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hahn series; Gauss valuations and their residue fields, in Lemmas 9.109.7 to 9.109.9 and the theorems of Parts D to F; the Newton polygon, in Lemma 9.109.12; Hensel's lemma and the embedding of the henselization of a field of rank one into its completion, in Proposition 9.109.18.

Cross-references: Section 9.4 (Theorem 9.4.6), Section 9.6 (Lemma 9.6.1), Section 9.7 (Theorem 9.7.2), Section 9.20 (Definition 9.20.1, Proposition 9.20.6), Section 9.31 (Corollary 9.31.8), Section 9.106 (Definition 9.106.1, Theorem 9.106.17), Section 9.108 (Corollary 9.108.3, Proposition 9.108.5, Proposition 9.108.6, Lemma 9.108.7, Lemma 9.108.11, Theorems 9.108.12, 9.108.13 and 9.108.15, Lemma 9.108.14, Definition 9.108.18, Theorems 9.108.19 and 9.108.20, Example 9.108.25), Section 3.59 (Question 3.59.23).
