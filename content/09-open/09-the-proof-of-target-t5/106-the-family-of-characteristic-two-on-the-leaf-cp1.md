---
title: "The family of characteristic two on the leaf CP1"
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The family of characteristic two on the leaf CP1

Remark 9.69.11 splits M on the class (O) into three leaves. CP2' is M on (O1-K), and CP3' is M on (O1-W, disc). In this section we call the third leaf *CP1*: the statement that M holds on each field of (O) of full $p$-degree. By Remark 9.69.11, item 4, these are the fields of (O2) and of (O1-W, cont), and the part on (O2) is Question 9.11.18. Status note: by Corollary 9.93.9, part 4, the fields of (O) of full $p$-degree are exactly the fields of (O2), so (O1-W, cont) adds nothing here. Since M fails on each field of (O2) (Remark 9.19.1), CP1 is the statement that (O2) is empty. Sections 9.69 to 9.104 give explicit fields for the first two leaves, but no explicit field with $\tau = 2$ in cell 4 is known. A field of (O2) must have $\tau(F) = 2$, full $p$-degree, finite distances on both sides, and no good pair. This section builds a family of fields that has the first three properties. It proves that each member lies in cell 3 or in cell 4, and that M holds for a member if and only if the member is not in (O2).

The family lives in characteristic 2, in the Hahn fields of Section 9.9. The element $t_2$ is a series whose exponents $\gamma_j$ lie in $2^j\Gamma_0$ and increase to a limit $\lambda$. So $t_2$ has square roots, fourth roots and so on of its tails in the same field: the elements $y_n$ with $y_n^{2^n} = t_2 - (\text{a polynomial})$. The element $t_1$ is a sum $\sum_n c_ny_n$ with monomial coefficients $c_n$ that put the $n$-th term in its own block of exponents. The family has two parameters that matter: the limit $\lambda$ and the gaps $\nu_{n+1} - \nu_n$ between the blocks.

The main results are these. The distance of $t_1$ to $U^{1/2^l}$ is the end $e_{l+1}$ of block $l + 1$ (Theorem 9.106.6). A shift lemma describes all isometric embeddings of $F$ over $E = K_0(t_1)$ (Lemmas 9.106.8 and 9.106.9). With it we compute $\delta_2 = \operatorname{dist}(t_2, E^{ac})$ exactly: it is the finite number $\Sigma^* = \sup_n g_n$ (Theorem 9.106.11). So every member is data of T5-R with $\tau(F) = 2$ and full $2$-degree (Corollary 9.106.13). A residue argument with Gauss valuations computes $\lambda_2 = \operatorname{dist}(t_2, E)$ exactly: it is $e_1 - \mu_0$, which is less than $\delta_2$ (Theorem 9.106.17). So the type of $t_2$ over $E$ is algebraic, and each member lies in exactly one of the cells 3 and 4 (Corollary 9.106.19). A good pair that generates $F$ cannot start with $E$ or with $U$ (Corollary 9.106.20). The routes of Sections 9.100, 9.101 and 9.103 do not reach the family (Proposition 9.106.21). Finally, for each member, M($F$) holds if and only if $F$ is not in (O2), if and only if $F$ lies in cell 3 or has a datum of Theorem 9.4.6 (Theorem 9.106.22). We do not know whether any member lies in cell 3 or in cell 4.

The section has seven parts. Part A builds the family and proves that it gives data of Target T5. Part B computes the distances of $t_1$ on the side of $U = K_0(t_2)$. Part C proves the shift lemma. Part D computes $\delta_2$ and draws the consequences: T5-R, $\tau = 2$, full $2$-degree. Part E computes $\lambda_2$. Part F places the family in the cells and reduces M to the question of (O2). Part G treats the sample member and the tests of the chapter that need $\tau = 1$.

### Setting

We keep the fields of the Setting of Section 9.9, but not its test data. So $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $G = \mathbb{Q}\Gamma_0$, $H = k((u^{\Gamma_0}))$, $\mathbb{M} = k((u^G))$, $u_1 = u$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$, $x = (u_1, u_2)$ and $m = 2$. For $\gamma \in \Gamma_0$ the monomial $u^\gamma$ lies in $K_0$, and for $g \in G$ the monomial $u^g$ is algebraic over $K_0$. The valuation $\nu$ of a series is its least exponent. We use these facts on $\mathbb{M}$.

- $\mathbb{M}$ is complete of rank one and algebraically closed (Lemma 9.9.1, part 1, with the cited input [Kap42]).
- The value group of $\mathbb{M}$ is $G$, and its residue field is $k$.
- A limit in $\mathbb{M}$ of series with support in $\Gamma_0$ has support in $\Gamma_0$. So $H$ is closed in $\mathbb{M}$, and the closure $\hat F$ of a subfield $F$ of $H$ lies in $H$.
- For each subfield $F$ of $H$, $\mathbb{M}$ is complete, algebraically closed and of rank one, and it contains $\hat F$. So it is a big field in the sense of Section 9.8, and we use it as the big field. The closures $\operatorname{cl}(S)$, the fields $L_u$ and the invariant $\tau(F)$ of Definition 9.8.1 are defined in it. By Lemma 9.8.2, part 2, and the text after Lemma 9.8.5, the numbers $\delta_1$, $\delta_2$ and $\tau(F)$ do not depend on this choice.

For a subfield $L \subseteq \mathbb{M}$, $L^{ac}$ is its algebraic closure in $\mathbb{M}$ (Section 9.9 writes $L^a$), and $\operatorname{dist}(y, L) = \sup\nu(y - L)$. For a set $S \subseteq \mathbb{M}$, $k_S$ is the field of Section 9.9: the algebraic closure in $k$ of the field generated over $\mathbb{F}_2$ by the coefficients of the elements of $S$. In characteristic 2 we have $a - b = a + b$, and $a \mapsto a^{1/2^n}$ is a well defined isometry onto its image up to the factor $2^{-n}$ on values. We use these two facts without comment.

The constants. Let $k$ be algebraically closed with $\operatorname{trdeg}(k/\mathbb{F}_2) = \infty$. Fix elements $a_j \in k$ ($j \ge 0$) that are algebraically independent over $\mathbb{F}_2$, and elements $b_n \in k$ ($n \ge 0$) that are algebraically independent over $\mathbb{F}_2(a_j : j \ge 0)$.

**Definition 9.106.1 (the family).** Choose the following data.

1. Exponents $\gamma_j \in 2^j\Gamma_0$ ($j \ge 0$) that increase strictly to a real number $\lambda > 0$. Put $\Delta = \lambda - \gamma_0 > 0$.
2. Values $\nu_n \in \Gamma_0$ ($n \ge 0$) with $\nu_{n+1} - \nu_n \in \Gamma_0 \cap (\Delta/2^n, 2\Delta/2^n)$ for each $n$. Put $\delta = \lim_n\nu_n$.

Since $2^j\Gamma_0$ is dense in $\mathbb{R}$ for each $j$, such data exist. Put
$$t_2 = \sum_{j \ge 0}a_ju^{\gamma_j}, \qquad S_n = \sum_{j < n}a_ju^{\gamma_j}, \qquad y_n = \sum_{j \ge n}a_j^{1/2^n}u^{\gamma_j/2^n}, \qquad s_n = a_n^{1/2^n}u^{\gamma_n/2^n},$$
$$\mu_n = \nu_n - \gamma_n/2^n, \qquad c_n = b_nu^{\mu_n}, \qquad t_1 = \sum_{n \ge 0}c_ny_n,$$
and $T_N = \sum_{n \le N}c_ny_n$, $R_N = \sum_{n \ge N}c_ny_n$, $U = K_0(t_2)$, $E = K_0(t_1)$, $F = K_0(t_1, t_2)$. Finally put
$$e_n = \nu_n + \frac{\lambda - \gamma_n}{2^n} = \mu_n + \frac{\lambda}{2^n}, \qquad g_n = \gamma_n + 2^n(\delta - \nu_n) = 2^n(\delta - \mu_n), \qquad \Sigma^* = \sup_ng_n.$$

Status: a definition of this project from the CP1 research notes, checked by the referee reports on them. It is the repaired form of an earlier construction, with its coefficients at the exponents $\nu_n$ made generic.

This statement is not in Lean.

We note the elementary facts. Since $\gamma_j/2^n \in \Gamma_0$ for $j \ge n$, each $y_n$ lies in $H$, and $s_n, S_n \in K_0$. Since $\nu_n, \gamma_n/2^n \in \Gamma_0$, each $c_n$ lies in $K_0$. We have $y_0 = t_2$, $\nu(y_n) = \gamma_n/2^n$, $\nu(c_ny_n) = \nu_n$, and
$$y_n^{2^n} = t_2 - S_n, \qquad y_n = s_n + y_{n+1}^2. \qquad (1)$$
For the second identity, $y_{n+1}^2 = \sum_{j \ge n+1}a_j^{1/2^n}u^{\gamma_j/2^n}$. Also $t_1 = c_0t_2 + R_1$ and $t_1 = T_N + R_{N+1}$.

### Part A. The blocks and the data of Target T5

The series $t_1$ is a union of blocks. Block $n$ is the support of $c_ny_n$. The first lemma shows that the blocks are disjoint and ordered, and that the generic coefficients make $t_1$ far from everything algebraic over $U$.

**Lemma 9.106.2 (the blocks).**

1. Block $n$ is the set of the numbers $\nu_n + (\gamma_j - \gamma_n)/2^n$ for $j \ge n$. It lies in $[\nu_n, e_n)$, and $e_n$ is its supremum, which is not attained. Also $e_n < \nu_{n+1} < e_{n+1}$. So the blocks are disjoint and ordered, $\nu(R_N) = \nu_N$, and the coefficient of $t_1$ at $\nu_n + (\gamma_j - \gamma_n)/2^n$ is $b_na_j^{1/2^n}$.
2. $\delta - \nu_n \in (2\Delta/2^n, 4\Delta/2^n)$ for each $n$. So $\gamma_n + 2\Delta < g_n < \gamma_n + 4\Delta$, and $\lambda + 2\Delta \le \Sigma^* \le \lambda + 4\Delta$.
3. $t_1$ is transcendental over $U$, and $\nu(t_1 - a) < \delta$ for each $a \in U^{ac}$. Also $T_N \in U^{1/2^N}$ and $\nu(t_1 - T_N) = \nu_{N+1}$. So $\operatorname{dist}(t_1, U^{ac}) = \delta$, and the supremum is not attained.
4. $t_2$ is transcendental over $K_0$, $\nu(t_2 - a) < \lambda$ for each $a \in K_0^{ac}$, and $\operatorname{dist}(t_2, K_0) = \lambda$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them. The proof is elementary, with the cited input of Lemma 9.9.1.

This statement is not in Lean.

*Proof.* (1) The value of $c_n$ is $\nu_n - \gamma_n/2^n$, and the exponents of $y_n$ are the $\gamma_j/2^n$ with $j \ge n$. This gives the set. Its elements increase with $j$ to $\nu_n + (\lambda - \gamma_n)/2^n = e_n$. Since $\gamma_n \ge \gamma_0$, we get $\nu_{n+1} - \nu_n > \Delta/2^n = (\lambda - \gamma_0)/2^n \ge (\lambda - \gamma_n)/2^n$, that is $e_n < \nu_{n+1}$. Also $\nu_{n+1} < e_{n+1}$, since $\nu_{n+1}$ is the least element of block $n + 1$. The other claims follow, since $k$ is perfect and the coefficient of $y_n$ at $\gamma_j/2^n$ is $a_j^{1/2^n}$.

(2) $\delta - \nu_n = \sum_{m \ge n}(\nu_{m+1} - \nu_m)$, and each term lies strictly between $\Delta/2^m$ and $2\Delta/2^m$. Multiply by $2^n$ and add $\gamma_n$. Then $g_n < \gamma_n + 4\Delta < \lambda + 4\Delta$, and $\sup_ng_n \ge \lim_n(\gamma_n + 2\Delta) = \lambda + 2\Delta$.

(3) Take $S = \{t_2\}$ in Lemma 9.9.1, part 3. Then $k_S$ is the algebraic closure of $\mathbb{F}_2(a_j : j \ge 0)$ in $k$, and it contains each $a_n^{1/2^n}$. By part 1 the coefficient of $t_1$ at the exponent $\nu_n$ is $b_na_n^{1/2^n}$. These coefficients are algebraically independent over $k_S$, because the $b_n$ are algebraically independent over $\mathbb{F}_2(a_j : j \ge 0)$. The exponents $\nu_n$ increase to $\delta$. So Lemma 9.9.1, part 3, gives $\nu(t_1 - a) < \delta$ for each $a \in K_0(t_2)^{ac} = U^{ac}$, and $t_1$ is transcendental over $U$. By (1), $y_n^{2^n} \in U$, so $y_n \in U^{1/2^n} \subseteq U^{1/2^N}$ for $n \le N$, and $T_N \in U^{1/2^N} \subseteq U^{ac}$. By part 1, $\nu(t_1 - T_N) = \nu(R_{N+1}) = \nu_{N+1}$, and these values tend to $\delta$.

(4) Take $S = \emptyset$ and $\theta = t_2$ in Lemma 9.9.1, part 3. The coefficients $a_j$ at the exponents $\gamma_j$ are algebraically independent over $k_\emptyset = \overline{\mathbb{F}}_2$, and $\gamma_j$ increases to $\lambda$. This gives the first two claims. The elements $S_J \in K_0$ have $\nu(t_2 - S_J) = \gamma_J \to \lambda$. $\square$

The next lemma is a small fact on the big field. It replaces several arguments of the form "take the leading coefficient".

**Lemma 9.106.3 (distances to algebraically closed fields are not attained).** Let $L$ be a subfield of $\mathbb{M}$ with $K_0 \subseteq L$, and let $y \in \mathbb{M}$ with $d = \operatorname{dist}(y, L^{ac}) < \infty$. Then $\nu(y - a) < d$ for each $a \in L^{ac}$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them. The proof is elementary.

This statement is not in Lean.

*Proof.* Suppose $a \in L^{ac}$ has $\nu(y - a) = d$. Then $d \in G$, so $u^d$ is algebraic over $K_0$ and lies in $L^{ac}$. The element $(y - a)/u^d$ has value $0$. Let $r \in k^\times$ be its leading coefficient. Then $\nu(y - a - ru^d) > d$, and $a + ru^d \in L^{ac}$. This contradicts the definition of $d$. $\square$

**Proposition 9.106.4 (the data of Target T5).**

1. $(x, t_1, t_2)$ and $(x, t_2, t_1)$ are data of Target T5 (Definition 9.1.1), with $\Gamma = \Gamma_0$.
2. $\lambda_1 = \operatorname{dist}(t_1, K_0) = e_0 < \infty$. So $F$ is not in cell 1.
3. $\delta_1 = \operatorname{dist}(t_1, U^{ac}) = \delta$, and $t_1$ has transcendental type over $U^{ac}$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, with the repair R1 of the report on the second note, which we apply: the family is data of Target T5, and the swapped data are data of T5-R by Corollary 9.106.7 below. The proof is elementary, with the cited input of Lemma 9.9.1 and Lemma 9.6.1.

This statement is not in Lean.

*Proof.* (1) The field $k$ is algebraically closed, the valuation of $H$ has rank one and is trivial on $k$, and the values $1, \sqrt2$ of $u_1, u_2$ are linearly independent over $\mathbb{Q}$ and form a basis of $\Gamma_0$. The field $H$ has the value group $\Gamma_0$ and the residue field $k$, so each field between $K_0$ and $H$ is immediate over $K_0$. In particular $E/K_0$, $U/K_0$, $F/E$ and $F/U$ are immediate. By Lemma 9.106.2, parts 3 and 4, $t_2$ is transcendental over $K_0$ and $t_1$ is transcendental over $U$. So $\operatorname{trdeg}(F/K_0) = 2$, $t_1$ is transcendental over $K_0$, and $t_2$ is transcendental over $E$.

(2) Take $S = \emptyset$ and $\theta = t_1$ in Lemma 9.9.1, part 3, with the exponents of block 0. The coefficients there are the $b_0a_j$, which are algebraically independent over $\overline{\mathbb{F}}_2$, and the exponents increase to $e_0$. So $\nu(t_1 - a) < e_0$ for each $a \in K_0^{ac}$. The elements $c_0S_J \in K_0$ give $\nu(t_1 - c_0S_J) = \min(\mu_0 + \gamma_J, \nu_1) = \mu_0 + \gamma_J$, since $\nu_1 > e_0$, and these values tend to $e_0$. Cell 1 is the case $\lambda_1 = \infty$ (Section 9.1).

(3) Lemma 9.106.2, part 3, and Lemma 9.6.1, part 2, with $\Omega' = \mathbb{M}$ and $L = U^{ac}$. $\square$

### Part B. The side of $U$: the Frobenius levels

We now compute how close $t_1$ comes to the fields $U^{1/q}$ for $q = 2^l$. The answer is exact: the level-$l$ field reaches the blocks $0$ to $l$ through $T_l$, and the part of block $l + 1$ that the truncations of $y_{l+1}$ give, but nothing beyond. The tool is a lemma on substitutions of $p$-th powers.

**Lemma 9.106.5 ($p$-th power substitutions).** Let $K \subseteq \mathbb{M}$ be a field of characteristic $p$, let $y \in \mathbb{M}$ be transcendental over $K$, and let $c \in K(y^p)$. Then there are finitely many $a_1, \dots, a_r \in K^{ac}$, with $r \ge 1$, such that $\nu(y - c) \le \max_i\nu(y - a_i)$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them. The proof is elementary.

This statement is not in Lean.

*Proof.* Write $c = g(y^p)/h(y^p)$ with $g, h \in K[X]$ and $h \ne 0$. Put $f(X) = Xh(X^p) - g(X^p)$. Each exponent of $Xh(X^p)$ is $1$ modulo $p$, and no exponent of $g(X^p)$ is, so $f \ne 0$ and $\deg f \ge 1$. The derivative of $X^{pn+1}$ is $X^{pn}$, and the derivative of $X^{pn}$ is $0$, so $f'(X) = h(X^p)$. Let $a_1, \dots, a_r$ be the roots of $f$ in $K^{ac}$, with multiplicity. Since $y$ is transcendental over $K$, $f(y) \ne 0$ and $h(y^p) \ne 0$. Then
$$y - c = \frac{yh(y^p) - g(y^p)}{h(y^p)} = \frac{f(y)}{f'(y)} = \Big(\sum_i\frac{1}{y - a_i}\Big)^{-1}.$$
The sum has value at least $\min_i(-\nu(y - a_i)) = -\max_i\nu(y - a_i)$. So $\nu(y - c) \le \max_i\nu(y - a_i)$. $\square$

**Theorem 9.106.6 (the distances to the Frobenius levels of $U$).** For each $l \ge 0$, with $q = 2^l$,
$$\operatorname{dist}(t_1, U^{1/q}) = e_{l+1} = \nu_{l+1} + \frac{\lambda - \gamma_{l+1}}{2^{l+1}},$$
and $\nu(t_1 - c) < e_{l+1}$ for each $c \in U^{1/q}$. In particular $\operatorname{dist}(t_1, U) = e_1$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them. The proof is elementary, with the cited input of Lemma 9.9.1. It does not use the hypothesis $\lambda_2 < \infty$.

This statement is not in Lean.

*Proof.* Step 1 (the field). Frobenius is an isomorphism, so $U^{1/q} = K_0^{1/q}(t_2^{1/q})$. By (1), $t_2 = S_l + y_l^q$, so $t_2^{1/q} = S_l^{1/q} + y_l$, and $y_l = s_l + y_{l+1}^2$ with $s_l \in K_0$. Put $K = K_0^{1/q}$. Then $U^{1/q} = K(y_{l+1}^2)$.

Step 2 ($y_{l+1}$ is far from $U^{1/q}$). Put $\Lambda = \lambda/2^{l+1}$. By (1), $y_{l+1}^{2^{l+1}} = t_2 - S_{l+1}$. Since $t_2$ is transcendental over $K_0$, and $K$ is algebraic over $K_0$, $y_{l+1}$ is transcendental over $K$. The coefficients of $y_{l+1}$ at the exponents $\gamma_j/2^{l+1}$ ($j \ge l + 1$) are the $a_j^{1/2^{l+1}}$, which are algebraically independent over $\overline{\mathbb{F}}_2$, and these exponents increase to $\Lambda$. Lemma 9.9.1, part 3, with $S = \emptyset$ gives $\nu(y_{l+1} - a) < \Lambda$ for each $a \in K_0^{ac} = K^{ac}$. Now let $c' \in U^{1/q} = K(y_{l+1}^2)$. Lemma 9.106.5 with $p = 2$ gives finitely many $a_i \in K^{ac}$ with $\nu(y_{l+1} - c') \le \max_i\nu(y_{l+1} - a_i) < \Lambda$.

Step 3 (the upper bound). Let $c \in U^{1/q}$, and put $c' = (c - T_l)/c_{l+1}$. Since $T_l \in U^{1/q}$ (Lemma 9.106.2, part 3) and $c_{l+1} \in K_0^\times$, $c' \in U^{1/q}$. Then
$$t_1 - c = c_{l+1}(y_{l+1} - c') + R_{l+2}.$$
By Step 2, the first term has value less than $\mu_{l+1} + \Lambda = e_{l+1}$. The second term has value $\nu_{l+2} > e_{l+1}$ (Lemma 9.106.2, part 1). So $\nu(t_1 - c) < e_{l+1}$.

Step 4 (the supremum). For $J > l + 1$ put $z_J = \sum_{l+1 \le j < J}a_j^{1/2^{l+1}}u^{\gamma_j/2^{l+1}} \in K_0$ and $c = T_l + c_{l+1}z_J \in U^{1/q}$. Then $\nu(y_{l+1} - z_J) = \gamma_J/2^{l+1}$, so $\nu(t_1 - c) = \mu_{l+1} + \gamma_J/2^{l+1}$, and this tends to $e_{l+1}$. $\square$

So the distances $\operatorname{dist}(t_1, U^{1/2^l}) = e_{l+1}$ increase strictly to $\delta$, and each one is less than $\nu_{l+2} < \delta$. Corollary 9.106.14 below turns this into statements on $U^r$ and on $A(U)$, once we know that the data are data of T5-R.

**Corollary 9.106.7 (the swapped data are data of T5-R).** The data $(x, t_2, t_1)$ are data of T5-R: the distance of $t_1$ to $K_0(t_2) = U$ is $e_1 < \infty$. The type of $t_1$ over $U$ is algebraic.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them. The proof is elementary.

This statement is not in Lean.

*Proof.* Proposition 9.106.4, part 1, and Theorem 9.106.6 with $l = 0$. For the type, $T_1 \in U^{1/2}$ is algebraic over $U$, and $\nu(t_1 - T_1) = \nu_2 > e_1$. If the type were transcendental, Lemma 9.6.1, part 1, would give $\nu(t_1 - T_1) < e_1$. The type is not dense, since $e_1 < \infty$. $\square$

### Part C. The shift lemma

To bound $\delta_2 = \operatorname{dist}(t_2, E^{ac})$ from above we need to know which elements $a$ of $\mathbb{M}$ can replace $t_2$ over $E$: that is, for which $a$ there is an isometric embedding of $F$ into $\mathbb{M}$ that fixes $E$ and sends $t_2$ to $a$. If such an $a$ is close to $t_2$ and is not algebraic over $E$, it gives nothing; but an algebraic $a$ close to $t_2$ would have to be such an image, and this gives a contradiction. The shift $\eta = a - t_2$ acts on $y_n$ as $y_n \mapsto y_n + \eta^{1/2^n}$, so on $t_1$ it acts through the additive map below.

For $\eta \in \mathbb{M}$ and $M \ge 0$ put
$$P_M(\eta) = \sum_{n \le M}c_n\eta^{1/2^n}.$$
The map $P_M$ is additive. We say that $\eta$ is *admissible* if $\nu(\eta) \ge \lambda$ and condition (Adm) holds: for each $r < \delta$ there is $M$ with $\nu_{M+1} > r$ and $\nu(P_M(\eta)) > r$.

**Lemma 9.106.8 (the shift lemma).** Let $\eta \in \mathbb{M}$ be admissible. Then there is a field embedding $\sigma : F \to \mathbb{M}$ with $\nu \circ \sigma = \nu$, $\sigma|_E = \mathrm{id}$ and $\sigma(t_2) = t_2 + \eta$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them. The proof is elementary, with the cited input of Lemma 9.9.1 and the conjugacy of the extensions of a valuation in a normal extension [Kuh-book].

This statement is not in Lean.

*Proof.* Step 1 (the field $U$). By Lemma 9.106.2, part 4, $\nu(t_2 - \alpha) < \lambda \le \nu(\eta)$ for each $\alpha \in K_0^{ac}$. So $\nu(t_2 + \eta - \alpha) = \nu(t_2 - \alpha)$, and $t_2 + \eta$ is transcendental over $K_0$. For $f \in K_0[X]$, write $f = c\prod_i(X - \alpha_i)$ with $\alpha_i \in K_0^{ac}$. Then $\nu(f(t_2 + \eta)) = \nu(f(t_2))$. So $t_2 \mapsto t_2 + \eta$ defines an isometric $K_0$-embedding $\sigma$ of $U$ into $\mathbb{M}$.

Step 2 (the field $U^{ac}$). Since $\mathbb{M}$ is algebraically closed, $\sigma$ extends to $U^{ac}$. Then $\nu \circ \sigma$ is a valuation of $U^{ac}$ that extends $\nu|_U$. All such extensions are conjugate under $\operatorname{Aut}(U^{ac}/U)$ [Kuh-book]. So after we compose $\sigma$ with an automorphism of $U^{ac}$ over $U$, $\sigma$ is isometric on $U^{ac}$. By (1), $\sigma(y_n)^{2^n} = \sigma(t_2) - S_n = y_n^{2^n} + \eta$, and $2^n$-th roots are unique in characteristic 2. So $\sigma(y_n) = y_n + \eta^{1/2^n}$.

Step 3 (the element $R_1$). Put $R' = R_1 + c_0\eta$ and $\theta_M = \sum_{1 \le n \le M}c_ny_n \in U^{ac}$. Since $c_n \in K_0$, $\sigma(\theta_M) = \theta_M + \sum_{1 \le n \le M}c_n\eta^{1/2^n}$, so
$$R' - \sigma(\theta_M) = R_{M+1} + P_M(\eta).$$
Let $\theta \in U^{ac}$. Then $R_1 - \theta = t_1 - (c_0t_2 + \theta)$, so $r := \nu(R_1 - \theta) < \delta$ by Lemma 9.106.2, part 3. Choose $r'$ with $r < r' < \delta$, and choose $M$ as in (Adm) for $r'$. Then $\nu(R' - \sigma(\theta_M)) > r'$ and $\nu(R_1 - \theta_M) = \nu_{M+1} > r'$. So $\nu(\theta_M - \theta) = r$, and
$$\nu(R' - \sigma(\theta)) = \nu\big((R' - \sigma(\theta_M)) + \sigma(\theta_M - \theta)\big) = r = \nu(R_1 - \theta).$$
In particular $R'$ is not in the algebraically closed field $\sigma(U^{ac})$, so it is transcendental over it. Also $R_1$ is transcendental over $U^{ac}$. For $f \in U^{ac}[X]$, write $f = c\prod_i(X - \theta_i)$. Then $\nu(f^\sigma(R')) = \nu(f(R_1))$. So $\sigma$ extends to an isometric embedding of $U^{ac}(R_1)$ with $\sigma(R_1) = R'$.

Step 4. Since $t_1 = c_0t_2 + R_1$, $F \subseteq U^{ac}(R_1)$. And $\sigma(t_1) = c_0(t_2 + \eta) + R_1 + c_0\eta = t_1$. So $\sigma$ fixes $E$. $\square$

For the converse we need two numbers. For $n \ge 1$ put
$$v_{0n} = \frac{\mu_n - \mu_0}{1 - 2^{-n}} = \frac{g_0 - 2^{-n}g_n}{1 - 2^{-n}}, \qquad s_{\min}(M) = \min_{1 \le n \le M}v_{0n}, \qquad s_\infty = \inf_{n \ge 1}v_{0n}.$$
The second form of $v_{0n}$ comes from $\mu_n = \delta - g_n/2^n$. Since the $g_n$ are bounded (Lemma 9.106.2, part 2), $v_{0n} \to g_0$, so $s_\infty \le g_0 \le \Sigma^*$. Also $v_{0n} > \lambda$ for each $n \ge 1$, since this inequality is $\mu_n + \lambda/2^n > \mu_0 + \lambda$, that is $e_n > e_0$. For $\nu(\eta) < v_{0n}$ is the same as $\mu_0 + \nu(\eta) < \mu_n + \nu(\eta)/2^n$: the term $c_0\eta$ of $P_M(\eta)$ is then smaller than the term $c_n\eta^{1/2^n}$.

**Lemma 9.106.9 (the converse of the shift lemma).** Let $\sigma : F \to \mathbb{M}$ be an isometric embedding over $E$, and put $\eta = \sigma(t_2) - t_2$. Then $\nu(\eta) \ge \lambda$, $\nu(P_M(\eta)) \ge \nu_{M+1}$ for each $M$, and $\nu(\eta) \ge s_\infty$. In particular $\eta$ is admissible. So the images of $t_2$ under the isometric embeddings of $F$ over $E$ are exactly the elements $t_2 + \eta$ with $\eta$ admissible.

Status: a result of this project from the CP1 research notes, checked by the referee report on them. The proof is elementary.

This statement is not in Lean.

*Proof.* Since $S_J \in K_0$, $\nu(\sigma(t_2) - S_J) = \nu(t_2 - S_J) = \gamma_J$. So $\nu(\eta) \ge \gamma_J$ for each $J$, and $\nu(\eta) \ge \lambda$. Extend $\sigma$ to $F^{ac}$, and make it isometric as in Step 2 of Lemma 9.106.8: the automorphism fixes $F$. As there, $\sigma(y_n) = y_n + \eta^{1/2^n}$, and $\sigma(R_1) = \sigma(t_1 - c_0t_2) = R_1 + c_0\eta$. So $\sigma(R_1 - \theta_M) = R_{M+1} + P_M(\eta)$ has the value $\nu_{M+1}$, and $\nu(P_M(\eta)) \ge \nu_{M+1}$. Since $\nu_{M+1} \to \delta$, (Adm) holds.

Suppose $\nu(\eta) < s_\infty$. Then $\nu(\eta) < v_{0n}$ for each $n \ge 1$. So $c_0\eta$ is the unique term of least value in $P_M(\eta)$, and $\nu(P_M(\eta)) = \mu_0 + \nu(\eta) < \mu_0 + g_0 = \delta$ for each $M$. This contradicts $\nu(P_M(\eta)) \ge \nu_{M+1} \to \delta$. The last claim follows from Lemma 9.106.8. $\square$

### Part D. The side of $E$: the number $\delta_2$

First we find algebraic approximants of $t_2$ over $E$. We undo the maps $y_n \mapsto y_{n+1}$ by square roots, and we solve one additive equation by the Newton polygon. For $N \ge 0$ put
$$M_N = \max_{n \le N}\big[2^n(\nu_{N+1} - \nu_n) + \gamma_n\big].$$

**Proposition 9.106.10 (the Newton approximants).** For each $N$ there is $z \in \mathbb{M}$, algebraic over $E$, with $\nu(t_2 - z) = M_N$. So $\delta_2 = \operatorname{dist}(t_2, E^{ac}) \ge M_N$ for each $N$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair R6, which we apply: the index of $M_N$ is as above, $M_0 = \sqrt2$ in the sample, and the sample values $2$ and $3.7645$ are $M_1$ and $M_7$. The proof is elementary.

This statement is not in Lean.

*Proof.* For $w \in \mathbb{M}$ put $Y_0(w) = w$ and $Y_n(w) = (Y_{n-1}(w) + s_{n-1})^{1/2}$. By (1), $Y_n(t_2) = y_n$. By induction, $Y_n(w) - Y_n(w') = (w - w')^{1/2^n}$ and $Y_n(w)^{2^n} = w + S_n$. Put $\Phi(w) = \sum_{n \le N}c_nY_n(w)$. Then $\Phi(t_2) = T_N = t_1 + R_{N+1}$.

Let $Q(\eta) = \sum_{n \le N}c_n\eta^{2^{N-n}} + R_{N+1}$. Its constant term is $R_{N+1} \ne 0$, and its monomial of degree $2^{N-n}$ has the coefficient $c_n$ of value $\mu_n$. By the Newton polygon, $Q$ has a root $\eta \in \mathbb{M}$ with
$$\nu(\eta) = \max_{n \le N}\frac{\nu_{N+1} - \mu_n}{2^{N-n}}.$$
Put $z = t_2 + \eta^{2^N}$. Then $\Phi(t_2) - \Phi(z) = \sum_nc_n(\eta^{2^N})^{1/2^n} = \sum_nc_n\eta^{2^{N-n}} = R_{N+1}$, so $\Phi(z) = t_1$. Hence
$$t_1^{2^N} = \Phi(z)^{2^N} = \sum_{n \le N}c_n^{2^N}(z + S_n)^{2^{N-n}},$$
a polynomial in $z$ over $K_0$ of degree $2^N$ with the leading coefficient $c_0^{2^N} \ne 0$. So $z$ is algebraic over $E$. Finally $\nu(t_2 - z) = 2^N\nu(\eta) = \max_n2^n(\nu_{N+1} - \mu_n) = \max_n[2^n(\nu_{N+1} - \nu_n) + \gamma_n] = M_N$. $\square$

**Theorem 9.106.11 ($\delta_2 = \Sigma^*$).** $\delta_2 = \operatorname{dist}(t_2, E^{ac}) = \Sigma^* = \sup_ng_n$. In particular $\lambda + 2\Delta \le \delta_2 \le \lambda + 4\Delta$, and $\delta_2$ is finite. No $a \in E^{ac}$ has $\nu(t_2 - a) = \delta_2$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them. The proof is elementary, with the cited input of Lemma 9.106.8.

This statement is not in Lean.

*Proof.* Upper bound. Suppose $a \in E^{ac}$ has $\nu(t_2 - a) > \Sigma^*$. Put $\eta = a - t_2$. Then $\nu(\eta) > \Sigma^* > \lambda$. For each $n$, $\nu(c_n\eta^{1/2^n}) = \mu_n + \nu(\eta)/2^n > \mu_n + g_n/2^n = \delta$. So $\nu(P_M(\eta)) > \delta$ for each $M$, and $\eta$ is admissible. Lemma 9.106.8 gives an embedding $\sigma$ of $F$ over $E$ with $\sigma(t_2) = a$. If $f \in E[X]$ is nonzero with $f(a) = 0$, then $\sigma(f(t_2)) = f(a) = 0$, so $f(t_2) = 0$. This contradicts the transcendence of $t_2$ over $E$. So $\delta_2 \le \Sigma^*$.

Lower bound. By Proposition 9.106.10, $\delta_2 \ge M_N$ for each $N$. For a fixed $n$, the entry $2^n(\nu_{N+1} - \nu_n) + \gamma_n$ of $M_N$ tends to $2^n(\delta - \nu_n) + \gamma_n = g_n$ as $N \to \infty$. So $\sup_NM_N \ge g_n$ for each $n$, and $\delta_2 \ge \Sigma^*$.

The bounds on $\Sigma^*$ are Lemma 9.106.2, part 2. The last claim is Lemma 9.106.3 with $L = E$. $\square$

Since $\nu_{N+1} < \delta$, also $M_N \le \max_{n \le N}g_n$, so $\sup_NM_N = \Sigma^*$. The Newton approximants of Proposition 9.106.10 are therefore optimal in the limit.

Let $\partial_2$ be the derivation of $F$ over $E$ with $\partial_2t_2 = 1$. As in Proposition 9.12.1, "$\partial_2$ is bounded with the constant $\beta$" means $\nu(\partial_2g) \ge \nu(g) - \beta$ for each $g \in F$.

**Corollary 9.106.12 (the derivation over $E$ and the element $y_1$).**

1. $\partial_2$ is bounded with the constant $\Sigma^*$, and $t_2 \notin \hat F^2(x, t_1)$.
2. $\nu(y_1 - f) \le \Sigma^*/2$ for each $f \in F$.
3. $y_1 \notin \hat F$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them. It uses Proposition 9.12.1, parts 1 and 3, with the indices exchanged; their hypotheses are only that $\mathbb{M}$ is complete, algebraically closed and of rank one, and that $t_2$ is transcendental over $K_0(t_1)$.

This statement is not in Lean.

*Proof.* (1) Proposition 9.12.1, part 1, with the indices exchanged gives the bound, since $\delta_2 = \Sigma^* < \infty$ (Theorem 9.106.11). Part 3 with the indices exchanged says: if $t_2 \in \hat F^2(x, t_1)$, then $\partial_2$ is not bounded. So $t_2 \notin \hat F^2(x, t_1)$.

(2) Let $f \in F$. By (1) with $n = 0$, $t_2 = s_0 + y_1^2$. Put $w = t_2 - s_0 - f^2 = (y_1 - f)^2$. Then $w \in F$, and $\partial_2w = 1$, because $\partial_2$ kills $K_0$ and all squares. By part 1, $0 = \nu(\partial_2w) \ge \nu(w) - \Sigma^*$. So $2\nu(y_1 - f) \le \Sigma^*$.

(3) If $y_1 \in \hat F$, then $t_2 = s_0 + y_1^2 \in K_0 + \hat F^2 \subseteq \hat F^2(x, t_1)$, since $k = k^2 \subseteq \hat F^2$. This contradicts part 1. $\square$

So $y_1$ is not in the completion of $F$. This is the key point: if $y_1$ were in $\hat F$, an induction would put every $y_n$ in $\hat F$, and then $F$ would be dense in $K_0(t_1, y_1, y_2, \dots)$ and would have $\tau(F) = 1$ (Exercise 4).

**Corollary 9.106.13 (T5-R, $\tau = 2$ and the full $2$-degree).**

1. $\lambda_2 \le \delta_2 < \infty$. So $(x, t_1, t_2)$ are data of T5-R (Definition 9.1.4), and so are $(x, t_2, t_1)$ (Corollary 9.106.7).
2. $F \not\subseteq \operatorname{cl}(t_1)$ and $F \not\subseteq \operatorname{cl}(t_2)$. So $\tau(F) = 2$.
3. Condition (C) of Section 9.8 holds at no $V$.
4. $[\hat F : \hat F^2] = 2^{m+2} = 16$, and $(x, t_1, t_2)$ is a $2$-basis of $\hat F$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair R1, which we apply: condition (C) at $V$ is the condition $F \subseteq L_V$ of Section 9.8, and its failure follows from $\tau(F) = 2$, not from the definition of $\tau$. It uses Lemma 9.8.2, Lemma 9.8.5, Proposition 9.8.8 and Theorem 9.12.2.

This statement is not in Lean.

*Proof.* (1) $E \subseteq E^{ac}$, so $\lambda_2 \le \delta_2$, and $\delta_2 < \infty$ by Theorem 9.106.11.

(2) If $F \subseteq \operatorname{cl}(t_1)$, then $t_2 \in \operatorname{cl}(t_1)$, and Lemma 9.8.2, part 3, gives $\delta_2 = \infty$. This contradicts Theorem 9.106.11. If $F \subseteq \operatorname{cl}(t_2)$, then $t_1 \in \operatorname{cl}(t_2)$, and Lemma 9.8.2, part 3, gives $\delta_1 = \infty$. This contradicts Proposition 9.106.4, part 3. By Lemma 9.8.5, $\tau(F) \le 1$ if and only if $F \subseteq \operatorname{cl}(t_1)$ or $F \subseteq \operatorname{cl}(t_2)$. So $\tau(F) = 2$. Theorem 9.93.7 gives the same, since its condition (e), that $\delta_1$ and $\delta_2$ are finite, holds.

(3) Condition (C) at $V$ asks that $V \in \hat F$, that $K_0(V)/K_0$ is immediate, and that $F \subseteq L_V$, the closure of $K_0(V)$ (Section 9.8). Then $F \subseteq L_V \subseteq \operatorname{cl}(V)$ by Lemma 9.8.2, part 4, so $\tau(F) \le 1$ by Definition 9.8.1. This contradicts part 2. Proposition 9.8.8, part 2, gives the same, since its hypothesis $\tau(F) = 2$ holds and Section 9.8 assumes the data of T5-R, which hold by part 1.

(4) Theorem 9.12.2, part 2, which assumes the data of T5-R; they hold by part 1. $\square$

Now we return to the side of $U$, where Section 9.18 applies.

**Corollary 9.106.14 (the side of $U$ in the language of Section 9.18).** Let $U^r$ be the absolute ramification field of $N(U) = h(U)$, and let $A(U)$ be the field of Section 9.16. For each $l \ge 0$, with $q = 2^l$:

1. $D_l := \operatorname{dist}(t_1, (U^r)^{1/q}) = q^{-1}\operatorname{dist}(t_1^q, U) = e_{l+1} < \nu_{l+2} < \delta$;
2. $t_1^q$ has algebraic type over $U$;
3. $\delta^* = \delta^{ac} = \delta$, and $A(U) = N(U)$. So FIN holds at $U$ (Question 9.7.4).

Status: a result of this project from the CP1 research notes, checked by the referee reports on them. It uses Proposition 9.18.7, parts 1, 2 and 4, whose hypothesis, the data of T5-R, holds by Corollary 9.106.13.

This statement is not in Lean.

*Proof.* (1) Proposition 9.18.7, part 1, gives the first equality. The Frobenius map $c \mapsto c^{1/q}$ is a bijection from $U$ onto $U^{1/q}$ that divides values by $q$, so $q^{-1}\operatorname{dist}(t_1^q, U) = \operatorname{dist}(t_1, U^{1/q})$, which is $e_{l+1}$ by Theorem 9.106.6. The inequalities are Lemma 9.106.2, part 1.

(2) $\operatorname{dist}(t_1^q, U) = qe_{l+1} < \infty$. The element $T_{l+1}^q$ lies in $U^{1/2}$, so it is algebraic over $U$, and $\nu(t_1^q - T_{l+1}^q) = q\nu_{l+2} > qe_{l+1}$. If the type were transcendental, Lemma 9.6.1, part 1, would give $\nu(t_1^q - T_{l+1}^q) < qe_{l+1}$.

(3) By part 1, $2^{-l}\operatorname{dist}(t_1^{2^l}, U) = e_{l+1}$, which tends to $\delta$. Proposition 9.18.7, part 2, gives $\delta^* = \delta$. By Proposition 9.106.4, part 3, $\delta^{ac} = \operatorname{dist}(t_1, U^{ac}) = \delta$. Proposition 9.18.7, part 4, gives $A(U) = N(U)$. $\square$


### Part E. The number $\lambda_2$

The number $\delta_2$ measures $t_2$ against $E^{ac}$. The cell of $F$ depends on $\lambda_2 = \operatorname{dist}(t_2, E)$, which measures $t_2$ against $E$ only. If $\lambda_2 = \delta_2$, the type of $t_2$ over $E$ is transcendental, and $F$ lies in cell 2. If $\lambda_2 < \delta_2$, the type is algebraic. In this part we compute $\lambda_2$. First a lower bound, and a reduction to the element $y_1$.

**Lemma 9.106.15 (the lower bound and the reduction to $y_1$).**

1. $\lambda_2 = \operatorname{dist}(R_1, E) - \mu_0$.
2. $\lambda_2 \ge e_1 - \mu_0$.
3. $\lambda_2 > e_1 - \mu_0$ if and only if $\nu(y_1 - f) > \lambda/2$ for some $f \in E$. Since $\operatorname{dist}(y_1, E) \ge \lambda/2$, we have $\lambda_2 = e_1 - \mu_0$ if and only if $\operatorname{dist}(y_1, E) = \lambda/2$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them. The proof is elementary.

This statement is not in Lean.

*Proof.* (1) For $f \in E$, $t_2 - f = (t_1 - c_0f - R_1)/c_0$, and $f \mapsto t_1 - c_0f$ is a bijection of $E$ onto itself.

(2) For $J \ge 2$ put $z_J = \sum_{1 \le j < J}a_j^{1/2}u^{\gamma_j/2} \in K_0$ and $f_J = (t_1 + c_1z_J)/c_0 \in E$. Then $c_0(t_2 - f_J) = R_1 + c_1z_J = c_1(y_1 - z_J) + R_2$. The first term has value $\mu_1 + \gamma_J/2 < e_1 < \nu_2$. So $\nu(t_2 - f_J) = \mu_1 + \gamma_J/2 - \mu_0$, and this tends to $\mu_1 + \lambda/2 - \mu_0 = e_1 - \mu_0$.

(3) $R_1 = c_1y_1 + R_2$, and $\nu(R_2) = \nu_2 > e_1 = \mu_1 + \lambda/2$. So for $f \in E$, $\nu(R_1 - f) > e_1$ if and only if $\nu(y_1 - f/c_1) > \lambda/2$. With part 1 this gives the first claim. The bound $\operatorname{dist}(y_1, E) \ge \lambda/2$ comes from $z_J \in E$ and $\nu(y_1 - z_J) = \gamma_J/2$. $\square$

The next lemma lets us evaluate polynomials in $t_1$ by the finite sums $T_M$.

**Lemma 9.106.16 (evaluation by truncations).** Let $P \in U^{ac}[X]$ be nonzero. Then $\nu(P(t_1)) = \nu(P(T_M))$ for all large $M$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them. The proof is elementary.

This statement is not in Lean.

*Proof.* Write $P = e\prod_i(X - \theta_i)$ with $e \in U^{ac}$ and $\theta_i \in U^{ac}$. By Lemma 9.106.2, part 3, $r_i = \nu(t_1 - \theta_i) < \delta$ for each $i$. Also $\nu(t_1 - T_M) = \nu_{M+1}$, and $\nu_{M+1} \to \delta$. For each $M$ with $\nu_{M+1} > \max_ir_i$ we get $\nu(T_M - \theta_i) = r_i$ for each $i$, so $\nu(P(T_M)) = \nu(e) + \sum_ir_i = \nu(P(t_1))$. $\square$

Now the main theorem of this part. Its proof reduces $t_2 - a$ to a rational function of one element $z = y_M$, and it computes the value of this function by a Gauss valuation. The point is a residue: the tail $y_1$ of $t_2$ has the residue $\bar Z^{2^{M-1}}$, while every element of $K_0^{ac}(T_M)$ has a residue in $k(\bar Z^{2^M})$.

**Theorem 9.106.17 (the value of $\lambda_2$).** For every member of the family and every $a \in K_0^{ac}(t_1)$,
$$\nu(t_2 - a) < e_1 - \mu_0.$$
Hence $\lambda_2 = \operatorname{dist}(t_2, E) = \operatorname{dist}(t_2, K_0^{ac}(t_1)) = e_1 - \mu_0$, and no element of $K_0^{ac}(t_1)$ attains this value. Also $\operatorname{dist}(y_1, E) = \lambda/2$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. The proof is elementary, with the cited input of Lemma 9.9.1 and the facts on Gauss valuations [Kuh-book].

This statement is not in Lean.

*Proof.* The lower bound $\lambda_2 \ge e_1 - \mu_0$ is Lemma 9.106.15, part 2. Since $E \subseteq K_0^{ac}(t_1)$, it is enough to prove the strict upper bound for $a \in K_0^{ac}(t_1)$. The last claim then follows from Lemma 9.106.15, part 3.

Step 1 (reduction to a finite level). Write $a = g(t_1)/h(t_1)$ with $g, h \in K_0^{ac}[X]$ and $h(t_1) \ne 0$. Put $P = t_2h - g \in U^{ac}[X]$. Then $P \ne 0$: otherwise $t_2 = g_i/h_i \in K_0^{ac}$ for a coefficient $h_i \ne 0$, which contradicts Lemma 9.106.2, part 4. Apply Lemma 9.106.16 to $P$ and to $h$. For all large $M$, $\nu(P(t_1)) = \nu(P(T_M))$ and $\nu(h(t_1)) = \nu(h(T_M))$. Fix such an $M \ge 1$. Then $h(T_M) \ne 0$, and $\nu(t_2 - a) = \nu(t_2 - a_M)$ with $a_M = g(T_M)/h(T_M) \in K_0^{ac}(T_M)$.

Step 2 (one variable). Put $z = y_M$. By (1), $y_n = z^{2^{M-n}} + \sigma_n$ for $n \le M$, with $\sigma_n = \sum_{i=n}^{M-1}s_i^{2^{i-n}} \in K_0$. Put
$$W(Z) = \sum_{n=0}^Mc_nZ^{2^{M-n}} + \kappa_M, \qquad \kappa_M = \sum_{n \le M}c_n\sigma_n, \qquad B(Z) = \sum_{n=1}^M\frac{c_n}{c_0}Z^{2^{M-n}}.$$
Then $T_M = W(z)$ and $t_2 = z^{2^M} + \sigma_0$. From $W(z) = c_0z^{2^M} + c_0B(z) + \kappa_M$ we get
$$t_2 - a_M = B(z) + \varphi, \qquad \varphi = \frac{W(z) - \kappa_M}{c_0} + \sigma_0 - a_M \in K_0^{ac}(W(z)).$$
So $\nu(t_2 - a) = \nu(B(z) - \Phi(W(z)))$ for a rational function $\Phi \in K_0^{ac}(X)$.

Step 3 (Gauss valuations). For $J > M$ put $\alpha_J = \sum_{M \le j < J}a_j^{1/2^M}u^{\gamma_j/2^M} \in K_0$ and $r_J = \gamma_J/2^M \in \Gamma_0$. Then $\nu(z - \alpha_J) = r_J$, and $r_J$ increases to $\lambda/2^M$. Put $d = u^{r_J} \in K_0$. Let $v_J$ be the Gauss valuation on $K_0^{ac}(Z)$ with the centre $\alpha_J$ and the radius $r_J$: $v_J(\sum_ie_i(Z - \alpha_J)^i) = \min_i(\nu(e_i) + ir_J)$. Its residue field is $k(\bar Z)$, where $\bar Z$ is the residue of $(Z - \alpha_J)/d$, and $\bar Z$ is transcendental over $k$ [Kuh-book].

We claim: for each nonzero $Q \in K_0^{ac}[Z]$, $\nu(Q(z)) = v_J(Q)$ for all large $J$. Write $Q = e\prod_i(Z - \theta_i)$ with $\theta_i \in K_0^{ac}$. As in Step 2 of the proof of Theorem 9.106.6, Lemma 9.9.1, part 3, with $S = \emptyset$ gives $\nu(z - \theta_i) < \lambda/2^M$. Take $J$ with $r_J > \nu(z - \theta_i)$ for each $i$. Then $\nu(\alpha_J - \theta_i) = \nu(z - \theta_i)$, so $v_J(Z - \theta_i) = \min(\nu(\alpha_J - \theta_i), r_J) = \nu(z - \theta_i)$. Since $v_J$ is multiplicative, $v_J(Q) = \nu(e) + \sum_i\nu(z - \theta_i) = \nu(Q(z))$.

The element $t_2 - a$ is not zero, since $t_2$ is transcendental over $E$. Apply the claim to the numerator and to the denominator of $B(Z) - \Phi(W(Z))$. For all large $J$,
$$\nu(t_2 - a) = v_J\big(B(Z) - \Phi(W(Z))\big). \qquad (2)$$

Step 4 (the image of $W$). In characteristic 2, $(Z - \alpha_J)^{2^i} = Z^{2^i} - \alpha_J^{2^i}$. So
$$W(Z) - W(\alpha_J) = \sum_{n=0}^Mc_n(Z - \alpha_J)^{2^{M-n}}.$$
The $n$-th term has the $v_J$-value $\mu_n + \gamma_J/2^n$. For $n \ge 1$,
$$\Big(\mu_n + \frac{\gamma_J}{2^n}\Big) - (\mu_0 + \gamma_J) = (1 - 2^{-n})(v_{0n} - \gamma_J) > 0,$$
because $\gamma_J < \lambda < v_{0n}$ (Part C). So the term $n = 0$ is the unique term of least value. Put $W' = (W - W(\alpha_J))/(c_0d^{2^M})$. Then $v_J(W') = 0$, and the residue of $W'$ is $\bar Z^{2^M}$, which is transcendental over $k$. Let $\sum_ie_iW'^i$ be a nonzero polynomial in $W'$ with $e_i \in K_0^{ac}$, and let $\nu(e_{i_0}) = \min_i\nu(e_i)$. The residue of $\sum_i(e_i/e_{i_0})W'^i$ is $\sum_i\overline{e_i/e_{i_0}}\,\bar Z^{2^Mi} \ne 0$. So $v_J(\sum_ie_iW'^i) = \nu(e_{i_0})$. Since $K_0^{ac}(W) = K_0^{ac}(W')$, every nonzero $\psi \in K_0^{ac}(W)$ is $\psi = e\psi_0$ with $e \in K_0^{ac}$, $v_J(\psi_0) = 0$, and the residue of $\psi_0$ in $k(\bar Z^{2^M})$.

Step 5 (the image of $B$). In the same way $B(Z) - B(\alpha_J) = \sum_{n=1}^M(c_n/c_0)(Z - \alpha_J)^{2^{M-n}}$, and the $n$-th term has the value $\mu_n - \mu_0 + \gamma_J/2^n$. For $n \ge 2$, Lemma 9.106.2, part 1, gives $e_n > e_1$, that is $\mu_n - \mu_1 > \lambda(1/2 - 2^{-n})$. Since $1/2 - 2^{-n} > 0$ and $\lambda > \gamma_J$,
$$\Big(\mu_n + \frac{\gamma_J}{2^n}\Big) - \Big(\mu_1 + \frac{\gamma_J}{2}\Big) = (\mu_n - \mu_1) - \gamma_J\Big(\frac12 - 2^{-n}\Big) > 0.$$
So the term $n = 1$ is the unique term of least value. Put $\rho_J = \mu_1 - \mu_0 + \gamma_J/2$ and $e^* = c_1d^{2^{M-1}}/c_0 \in K_0$, of value $\rho_J$. Then $\beta = B - B(\alpha_J)$ has $v_J(\beta) = \rho_J$, and the residue of $\beta/e^*$ is $\bar Z^{2^{M-1}}$.

Step 6 (conclusion). $B(Z) - \Phi(W) = \beta - \psi$ with $\psi = \Phi(W) - B(\alpha_J) \in K_0^{ac}(W)$, because $B(\alpha_J) \in K_0$. If $\psi = 0$ or $v_J(\psi) \ne \rho_J$, then $v_J(\beta - \psi) \le \rho_J$. If $v_J(\psi) = \rho_J$, then by Step 4 the residue of $\psi/e^*$ lies in $k(\bar Z^{2^M})$. But $\bar Z^{2^{M-1}} \notin k(\bar Z^{2^M})$, because $[k(\bar Z^{2^{M-1}}) : k(\bar Z^{2^M})] = 2$. So the residues of $\beta/e^*$ and $\psi/e^*$ differ, and $v_J(\beta - \psi) = \rho_J$. In all cases, by (2),
$$\nu(t_2 - a) \le \rho_J = \mu_1 - \mu_0 + \frac{\gamma_J}{2} < \mu_1 - \mu_0 + \frac{\lambda}{2} = e_1 - \mu_0. \qquad \square$$

The shift lemma cannot give this result. First, $s_\infty > e_1 - \mu_0$. Indeed $v_{01} = 2(\mu_1 - \mu_0)$ and $v_{01} > \lambda$, so $e_1 - \mu_0 = (v_{01} + \lambda)/2 < v_{01}$. For $n \ge 2$ the inequality $e_n > e_1$ gives $(1 - 2^{-n})\big(v_{0n} - (e_1 - \mu_0)\big) > 2^{-n-1}(v_{01} - \lambda) > 0$. And $v_{0n} \to g_0 > e_1 - \mu_0$ (Corollary 9.106.19, part 1). Second, by Lemma 9.106.9, every isometric embedding of $F$ over $E$ moves $t_2$ by an element of value at least $s_\infty$. So an argument with shifts, as in the upper bound of Theorem 9.106.11, gives no bound on $\lambda_2$ below $s_\infty$, and it cannot reach $e_1 - \mu_0$. Step 6 is where the tail $y_1$, which lies half a level below $T_M$, becomes visible.

The element $y_1$ also lies at a controlled distance from the larger field $F$.

**Proposition 9.106.18 (the distance of $y_1$ to $F$).** For each $N \ge 1$,
$$2^{N-1}(\nu_{N+1} - \nu_N) + \frac{\gamma_N}{2} \le \operatorname{dist}(y_1, F) \le \frac{\Sigma^*}{2}.$$
Each lower bound is less than $\Delta + \lambda/2$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, with the repair R5 of the report on the second note, which we apply: the lower bounds are less than $\Delta + \lambda/2$. The proof is elementary.

This statement is not in Lean.

*Proof.* The upper bound is Corollary 9.106.12, part 2. For the lower bound, $R_1 = t_1 - c_0t_2 \in F$ and $R_1^{2^{N-1}} = \sum_{n \ge 1}c_n^{2^{N-1}}y_n^{2^{N-1}}$. For $1 \le n < N$, $y_n^{2^{N-1}} = (t_2 - S_n)^{2^{N-1-n}} \in K_0[t_2]$. By (1), $y_1 = \sum_{1 \le i < N}s_i^{2^{i-1}} + y_N^{2^{N-1}}$, so $y_N^{2^{N-1}} = y_1 + \kappa$ with $\kappa \in K_0$. So there is $f_N \in F$ with
$$y_1 - f_N = \sum_{n > N}\Big(\frac{c_n}{c_N}\Big)^{2^{N-1}}y_n^{2^{N-1}}.$$
The terms have the values $2^{N-1}(\nu_n - \mu_N)$, which increase strictly with $n$. So $\nu(y_1 - f_N) = 2^{N-1}(\nu_{N+1} - \mu_N) = 2^{N-1}(\nu_{N+1} - \nu_N) + \gamma_N/2$. Finally $2^{N-1}(\nu_{N+1} - \nu_N) < 2^{N-1} \cdot 2\Delta/2^N = \Delta$ and $\gamma_N < \lambda$. $\square$

### Part F. The cells and the reduction of M

We now place the family in the cells of Section 9.1, and we reduce M for the family to one question.

**Corollary 9.106.19 (the algebraic type, and cells 3 and 4).** For every member of the family:

1. $\lambda_2 = e_1 - \mu_0 < \delta - \mu_0 = g_0 \le \Sigma^* = \delta_2$. More exactly, $\delta_2 - \lambda_2 \ge \delta - e_1 > \nu_2 - e_1 > 0$.
2. $t_2$ has algebraic type over $E$.
3. $F$ is not in cell 1 and not in cell 2. It lies in exactly one of the cells 3 and 4.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It uses Lemma 9.6.1, part 1, and Proposition 9.20.5, part 4.

This statement is not in Lean.

*Proof.* (1) $e_1 < \nu_2 < \delta$ by Lemma 9.106.2, part 1. So $e_1 - \mu_0 < \delta - \mu_0 = g_0$, and $g_0 \le \Sigma^* = \delta_2$ by Theorem 9.106.11. Also $\delta_2 - \lambda_2 \ge g_0 - (e_1 - \mu_0) = \delta - e_1$.

(2) Since $\lambda_2 < \infty$, the type is not dense. Since $\lambda_2 < \delta_2$, there is $a \in E^{ac}$ with $\nu(t_2 - a) > \lambda_2$. If the type were transcendental, Lemma 9.6.1, part 1, would give $\nu(t_2 - a) < \lambda_2$. So the type is algebraic.

(3) Cell 1 is the case $\lambda_1 = \infty$, and $\lambda_1 = e_0 < \infty$ (Proposition 9.106.4, part 2). Cell 2 needs $t_2$ dense or of transcendental type over $E$, which part 2 rules out. By Proposition 9.20.5, part 4, the algebraic type puts $F$ in exactly one of the cells 3 and 4. $\square$

**Corollary 9.106.20 (good pairs).** For every member of the family, let $(u, v)$ be a good pair with $F = k(x, u, v)$. Then $K_0(u) \ne E$ and $K_0(u) \ne U$, and $v$ is of transcendental type over $K_0(u)$ and not dense over $K_0(u)$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It uses Proposition 9.20.5, part 3, and Definition 9.8.1.

This statement is not in Lean.

*Proof.* Let $K_0(u) = E$. Then $F = E(v)$, and by Proposition 9.20.5, part 3, the type of $v$ over $E$ equals the type of $t_2$ over $E$. This type is algebraic (Corollary 9.106.19, part 2). So $v$ is neither dense nor of transcendental type over $K_0(u)$, and $(u, v)$ is not good. Let $K_0(u) = U$. Then $F = U(v)$. Proposition 9.20.5, part 3, for the data $(x, t_2, t_1)$ of Target T5 (Proposition 9.106.4, part 1) says that the type of $v$ over $U$ equals the type of $t_1$ over $U$. By Corollary 9.106.7 this type is algebraic, so again $(u, v)$ is not good. Last, if $v$ were dense over $K_0(u)$, then $v \in \operatorname{cl}(u)$, so $F = K_0(u, v) \subseteq \operatorname{cl}(u)$, and $\tau(F) \le 1$ by Definition 9.8.1. This contradicts Corollary 9.106.13, part 2. Since $v$ is good over $K_0(u)$, it is of transcendental type. $\square$

Next we check that the proved routes to M in Sections 9.100, 9.101 and 9.103 do not reach the family. Krasner approximability over a subfield $B$ of $\mathbb{M}$ is the condition CKA($B, y$) of Definition 9.98.3, as in Section 9.101.

**Proposition 9.106.21 (the Krasner routes and Section 9.103 do not apply).** For every member of the family:

1. $t_1$ is not Krasner approximable over $L_{t_2}$, and $t_2$ is not Krasner approximable over $L_{t_1}$. So the hypotheses of Corollary 9.100.15 and of Corollary 9.100.17, part 1, fail in both orders.
2. $t_1$ has no Krasner tower over $U$ (Definition 9.100.1), and $t_2$ has no Krasner tower over $E$. The variant of Theorem 9.96.18 in Remark 9.100.11, item 4, also fails in both orders.
3. No elements $u, v \in F$ with $F = K_0(u, v)$ form a Krasner pair in the sense of Proposition 9.101.24.
4. The hypotheses of the results of Section 9.103 fail. Theorem 9.103.10 and Corollary 9.103.13 need $F \subseteq \operatorname{cl}(t_2)$. Corollary 9.103.11 and Theorem 9.103.19 need a derivation $\partial_1$ that is not continuous. Corollary 9.103.14 and Theorem 9.103.15 need $\tau = 1$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repairs R1 to R3, which we apply: the closure facts are cited from Lemma 9.8.2, parts 1 and 4; the mirror tower is treated; and the hypotheses of Section 9.103 are given result by result. The proof is elementary.

This statement is not in Lean.

*Proof.* (1) Suppose that $t_1$ is Krasner approximable over $L_{t_2}$. Then there are elements $b_n$, separable algebraic over $L_{t_2}$, with $\nu(t_1 - b_n) \to \infty$. By Lemma 9.8.2, parts 4 and 1, $L_{t_2} \subseteq \operatorname{cl}(t_2)$, and $\operatorname{cl}(t_2)$ is algebraically closed and complete. So each $b_n$ lies in $\operatorname{cl}(t_2)$, and $t_1 \in \operatorname{cl}(t_2)$. Then $F \subseteq \operatorname{cl}(t_2)$, which contradicts Corollary 9.106.13, part 2. The mirror order gives $F \subseteq \operatorname{cl}(t_1)$ in the same way, which is again a contradiction.

(2) Condition (R4) of Definition 9.96.1 asks for $b_n$ algebraic over $U$ with $\nu(t_1 - b_n) \to \infty$. This gives $\delta_1 = \infty$, which contradicts Proposition 9.106.4, part 3. For the mirror tower, (R4) asks for $b_n$ algebraic over $E$ with $\nu(t_2 - b_n) \to \infty$. This gives $\delta_2 = \infty$, which contradicts Theorem 9.106.11. The variant of Remark 9.100.11, item 4, keeps (R4), so it fails in both orders for the same reason.

(3) If $v$ is Krasner approximable over $L_u$, then $v \in \operatorname{cl}(u)$ as in part 1. So $F = K_0(u, v) \subseteq \operatorname{cl}(u)$, and $\tau(F) \le 1$ by Definition 9.8.1. This contradicts Corollary 9.106.13, part 2.

(4) $F \not\subseteq \operatorname{cl}(t_2)$ and $\tau(F) = 2$ by Corollary 9.106.13, part 2. The derivations $\partial_1$ and $\partial_2$ are bounded, by Proposition 9.12.1, part 1, and its exchanged form, since $\delta_1$ and $\delta_2$ are finite. So they are continuous (Lemma 9.11.2, part 1). Also the deficit $\delta(F)$ of Definition 9.78.1 is $0$, by Corollary 9.106.13, part 4. $\square$

Even where they apply, the general results of Section 9.103 give density or (HR-R), and not M. So no proved route that we know reaches M for the family. The next theorem says exactly what is left.

**Theorem 9.106.22 (M for the family).** For every member of the family the following are equivalent.

1. M($F$) holds.
2. $F$ is not in (O). Since $\tau(F) = 2$, this is the same as: $F$ is not in (O2).
3. $F$ lies in cell 3, or $F$ lies in cell 4 and has a datum $(B, \eta)$ of Theorem 9.4.6: a field $B$ with $k \subseteq B \subseteq F$ and an element $\eta \in F^h$ with $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$.

In particular, if M($F$) fails, then $F$ is a field of (O2).

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found both directions correct. It uses Corollary 3.59.11, Definition 9.10.15, Theorem 9.11.17, Remark 9.19.1 and Corollary 9.46.4.

This statement is not in Lean.

*Proof.* By Corollary 9.106.19, part 3, $F$ lies in exactly one of the cells 3 and 4. By Corollary 9.106.13, part 3, (C) fails. By Theorem 9.11.17, (O2) is the part of (O) with $\tau(F) = 2$, so for the family (O) and (O2) agree.

Cell 3. A good pair generates $F$, and Corollary 3.59.11 gives M($F$). The class (O) lies in cell 4 (Definition 9.10.15, condition 1), so $F$ is not in (O). So 1, 2 and 3 hold.

Cell 4. Since (C) fails, Definition 9.10.15 says that $F$ lies in (O) if and only if $F$ has no datum of Theorem 9.4.6. This gives 2 $\Leftrightarrow$ 3. Remark 9.19.1, for cell 4 and $\tau(F) = 2$, gives 1 $\Leftrightarrow$ 2. Corollary 9.46.4, parts 1 and 2, give the same, since the data are not bi-closed: $t_1 \notin \operatorname{cl}(t_2)$ by Corollary 9.106.13, part 2. $\square$

**Remark 9.106.23 (the scope of item 3, and a sufficient statement).**

1. Since $\delta_2 < \infty$, M($F$) itself makes $(E, t_2)$ a datum of Theorem 9.4.6: $F = E(t_2)$ and $\operatorname{dist}(t_2, E^{ac}) = \delta_2 < \infty$. So item 3 of Theorem 9.106.22 is not weaker than M($F$). A datum $(B, \eta)$ helps only when M($B(\eta)$) has an independent proof. If $\operatorname{trdeg}(K_0(B)/K_0) \le 1$, then $F \not\subseteq \operatorname{cl}(B)$, because $\tau(F) = 2$, and so $\operatorname{dist}(\eta, B^{ac}) < \infty$ holds automatically by Lemma 9.11.8. For a member in (O), Theorem 9.10.16, part 5, and Corollary 9.11.9, part 2, say more: every $(B, \eta)$ with $F \subseteq h(B(\eta))$ and M($B(\eta)$) has $\operatorname{trdeg}(K_0(B)/K_0) = 2$ and $\operatorname{dist}(\eta, B^{ac}) = \infty$. These statements are about the members in (O), and they do not restrict the data of a member outside (O).
2. A natural sufficient statement for M($F$) is this.

(S') There are $u, v \in F$ with $F = k(x, u, v)$ such that $v$ is transcendental over $K_0(u)$ and of transcendental type over $K_0(u)$.

By Corollary 3.59.11, (S') gives M($F$), and it puts $F$ in cell 3. By Corollary 9.106.20, every such pair has $K_0(u) \ne E$ and $K_0(u) \ne U$. If (S') fails, then $F$ lies in cell 4, and M($F$) holds if and only if $F$ has a datum of Theorem 9.4.6 as in part 1. If both fail, the member is a field of (O2), and M fails on it.

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, with its remarks on the scope of item 3 and on (S'), which we apply.

This statement is not in Lean.

### Part G. The sample member and the tests that need $\tau = 1$

**Example 9.106.24 (the sample member).** Take $\lambda = 1$ and $\gamma_0 = 0$, so $\Delta = 1$, and $\nu_0 = 0$. For $j \ge 1$ let $\gamma_j$ be the element $a + b\sqrt2$ of $2^j\Gamma_0 \cap (1 - 2^{-j}, 1 - 2^{-j-1})$ with the least $|b|$, and let $\nu_{n+1} - \nu_n$ be the element of $\Gamma_0 \cap (2^{-n}, 2^{1-n})$ with the least $|b|$, and the smaller one if there are two. Then:

1. $\gamma_1 = 12 - 8\sqrt2$, $\nu_1 = \sqrt2$, $\nu_2 = 2$, $\nu_3 = 1 + \sqrt2$, and $\mu_0 = 0$, $\mu_1 = 5\sqrt2 - 6$.
2. $\lambda_2 = e_1 - \mu_0 = 5\sqrt2 - 11/2 \approx 1.571068$, and $3 \le \delta_2 \le 5$. Also $\delta_2 - \lambda_2 > \nu_2 - e_1 = 15/2 - 5\sqrt2 \approx 0.428932$.
3. $\operatorname{dist}(t_1, U) = e_1 = 5\sqrt2 - 11/2$, and $\lambda_1 = e_0 = 1$.
4. $0.928932 \le 8 - 5\sqrt2 \le \operatorname{dist}(y_1, F)$.
5. The sample member lies in exactly one of the cells 3 and 4, and M($F$) holds if and only if $F$ is not in (O2).

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, with the repair R3 of the report on the third note, which we apply: the values here are exact, and the decimals are evaluations of proved formulas. The proof is elementary.

This statement is not in Lean.

*Proof.* (1) For $j = 1$ the elements $a + b\sqrt2$ of $2\Gamma_0$ have $a$ and $b$ even. A check of the finitely many cases with $|b| < 8$ shows that none lies in $(1/2, 3/4)$, and $12 - 8\sqrt2 \approx 0.686292$ is the only one with $|b| = 8$. For the increments, $\sqrt2$ and $3 - \sqrt2$ lie in $(1, 2)$, and no integer does, so the rule takes $\sqrt2$. Next $2 - \sqrt2$ is the only element of $(1/2, 1)$ with $|b| \le 1$, and $\sqrt2 - 1$ is the only one in $(1/4, 1/2)$. So $\nu_1 = \sqrt2$, $\nu_2 = 2$ and $\nu_3 = 1 + \sqrt2$. Then $\mu_0 = \nu_0 - \gamma_0 = 0$ and $\mu_1 = \sqrt2 - (6 - 4\sqrt2) = 5\sqrt2 - 6$.

(2) Theorem 9.106.17 gives $\lambda_2 = e_1 - \mu_0 = \mu_1 + 1/2 = 5\sqrt2 - 11/2$. Lemma 9.106.2, part 2, and Theorem 9.106.11 give $3 = \lambda + 2\Delta \le \delta_2 \le \lambda + 4\Delta = 5$. Corollary 9.106.19, part 1, gives $\delta_2 - \lambda_2 > \nu_2 - e_1 = 2 - 5\sqrt2 + 11/2$.

(3) Theorem 9.106.6 with $l = 0$ and Proposition 9.106.4, part 2, with $e_0 = \nu_0 + 1 - \gamma_0 = 1$.

(4) Proposition 9.106.18 with $N = 1$ gives the lower bound $\nu_2 - \nu_1 + \gamma_1/2 = 2 - \sqrt2 + 6 - 4\sqrt2 = 8 - 5\sqrt2$.

(5) Corollary 9.106.19 and Theorem 9.106.22. $\square$

The other numbers of the sample are decimals of exact elements of $\Gamma_0$, or of formulas in $\delta$. For $\delta$ we use the rigorous bracket $\delta \in [2.74998, 2.75010]$, which comes from Lemma 9.106.2, part 2, at a large index. The table lists the first values.

| quantity | value |
|---|---|
| $e_0, e_1, e_2, e_3$ | $1.000000$, $1.571068$, $2.048990$, $2.426515$ |
| $\nu_1, \nu_2, \nu_3, \nu_4$ | $1.414214$, $2.000000$, $2.414214$, $2.585786$ |
| $g_0, g_1, g_2$ | $[2.7500, 2.7501]$, $[3.3578, 3.3581]$, $[3.8040, 3.8044]$ |
| $\delta_2 = \Sigma^*$ | $[4.2844, 5]$, from $g_6 \ge 4.2844$ |
| $M_0, \dots, M_8$ | $1.4142$, $2.0000$, $2.6863$, $3.1472$, $3.4315$, $3.5980$, $3.7157$, $3.7645$, $3.9763$ |
| $v_{01}, v_{02}, v_{03}$ | $2.142136$, $2.398653$, $2.630303$ |
| $\lambda_2 = e_1 - \mu_0$ | $1.571068$ |

The values $\operatorname{dist}(t_1, U^{1/2^l}) = e_{l+1}$ for $l = 0, \dots, 7$ are $1.571068$, $2.048990$, $2.426515$, $2.589412$, $2.657800$, $2.698661$, $2.727961$, $2.740124$. They increase to $\delta$, and each lies below $\nu_{l+2}$, as Corollary 9.106.14 says. The exact values $M_0 = \sqrt2$ and $M_1 = 2$ are Exercise 5. For the sample, $\lambda_2 = 1.571068$ lies far below $\delta_2 \ge 4.2844$.

Last, the tests of the chapter that need $\tau = 1$. The family has $\tau(F) = 2$ (Corollary 9.106.13), so none of them applies.

**Remark 9.106.25 (the tests that need $\tau = 1$).**

1. Corollary 9.99.4, Proposition 9.102.5 and Corollary 9.102.6 assume $\tau = 1$. They do not apply. The reduction that applies is Theorem 9.99.7 with $\tau_0 = 2$: (HR-R) for the data with $\tau = 2$ is equivalent to (SEP) together with (SEP-NG)$_{\tau = 2}$.
2. Theorem 9.12.2, parts 3 and 5, need a derivation $\partial_i$ that is not continuous. Both $\partial_1$ and $\partial_2$ are bounded (Proposition 9.106.21, part 4).
3. Theorem 9.94.7 says that a henselian good pair forces the full $p$-degree. The full $2$-degree holds here (Corollary 9.106.13, part 4), so the theorem gives no contradiction and no information on good pairs.
4. All the conditions (a) to (f) of Theorem 9.93.7 hold for the family, in agreement with $\tau(F) = 2$.
5. Theorem 9.102.3 needs its condition (ii): $N'$ lies in the closure of $A_L(s_i)$. We have not checked it for the family.

Status: a remark of this project from the CP1 research notes, checked by the referee reports on them.

This statement is not in Lean.

### What stays open

1. Cell 3 or cell 4, for the sample member and for every other member. By Theorem 9.106.22, this question decides M($F$) in cell 3, and in cell 4 M($F$) is the question whether $F$ is in (O2). The statement "$F$ is not in (O2)" is equivalent to M($F$) for the family, so no smaller statement is equivalent to M.
2. The sufficient statement (S') of Remark 9.106.23. A good pair needs $K_0(u) \ne E$ and $K_0(u) \ne U$ (Corollary 9.106.20). Natural candidates are $u = t_1 + \Phi(t_2)$ with $\Phi$ additive over $K_0$, chosen so that the residue obstruction of Step 6 of Theorem 9.106.17 disappears for $K_0(u)$. Section 9.108 shows that no first entry $t_1 + \Phi(t_2) + \beta$ with $\Phi$ additive and $\beta \in K_0$ works, and that the forms $t_1^{2^s} + \Phi(t_2) + \beta$ do not work either (Corollary 9.108.16, Theorem 9.108.20).
3. If a member lies in cell 4, does it have a datum of Theorem 9.4.6 with an independent proof of M($B(\eta)$)? If not, M fails on it, the member lies in (O2), and Question 9.11.18 has a negative answer.
4. The exact value of $\operatorname{dist}(y_1, F)$, which lies between the bounds of Proposition 9.106.18.
5. Condition (ii) of Theorem 9.102.3 for the family.
6. None of the statements of this section is in Lean.

### Exercises

1. Show that $e_n < \nu_{n+1} < e_{n+1}$ for each $n$, and compute $e_0$, $e_1$ and $e_2$ for the sample member. *Hint:* use Lemma 9.106.2, part 1, and the values of Example 9.106.24; for $e_2$ you need $\gamma_2 = 80 - 56\sqrt2$, the element of $4\Gamma_0 \cap (3/4, 7/8)$ with the least $|b|$.
2. Show that $v_{0n} > \lambda$ for each $n \ge 1$, and that $v_{0n} \to g_0$. *Hint:* $v_{0n} > \lambda$ is the inequality $e_n > e_0$; for the limit use the second form of $v_{0n}$ and the bound $g_n < \lambda + 4\Delta$.
3. Carry out Steps 4 to 6 of the proof of Theorem 9.106.17 by hand for $M = 1$. *Hint:* $W(Z) = c_0Z^2 + c_1Z + \kappa_1$ and $B(Z) = (c_1/c_0)Z$; the residues are $\bar Z^2$ and $\bar Z$, and $\bar Z \notin k(\bar Z^2)$.
4. Suppose, contrary to Corollary 9.106.12, that $y_1 \in \hat F$. Show by induction that every $y_n$ lies in $\hat F$, and deduce that $F \subseteq \operatorname{cl}(t_1)$. *Hint:* use the decomposition $h = \sum_ah_a^2X_a$ of each $h \in H$ with $X_a \in \{1, u_1, u_2, u_1u_2\}$, which is unique because $0, 1, \sqrt2, 1 + \sqrt2$ represent $\Gamma_0/2\Gamma_0$; then $t_2 \in K_0(y_1, y_2, \dots)$ and Lemma 9.8.2, part 3.
5. Show that $M_0 = \sqrt2$ and $M_1 = 2$ for the sample member, and that $M_N \le \max_{n \le N}g_n$ in general. *Hint:* $M_1 = \max(\nu_2 - \nu_0 + \gamma_0, 2(\nu_2 - \nu_1) + \gamma_1)$ and $16 - 10\sqrt2 < 2$.
6. Show that the root $z$ of Proposition 9.106.10 for $N = 0$ is $t_2 + R_1/c_0$, and that it lies in $E$. Deduce again that $\lambda_2 \ge \nu_1 - \mu_0$, and compare this bound with Theorem 9.106.17. *Hint:* for $N = 0$ the polynomial $Q$ is $c_0\eta + R_1$.

### What this section does not prove

- It does not prove M($F$) for any member of the family, and it does not show that M fails for any member.
- It does not decide whether any member lies in cell 3 or in cell 4.
- It does not decide whether (O2) is empty (Question 9.11.18), and it gives no field of (O2).
- It does not compute $\operatorname{dist}(y_1, F)$ exactly.
- It does not treat other primes $p$.

### The next step

The next step is to decide between cell 3 and cell 4 for the sample member. One route tests (S') with first entries $u = t_1 + \Phi(t_2)$, where $\Phi$ is additive over $K_0$ and mixes the two generators at the right level. Theorem 9.106.17 shows exactly why $u = t_1$ fails: the residue of the tail $y_1$ is not a function of the residue of $T_M$. The other route proves cell 4 by a version of the residue argument of Theorem 9.106.17 for an arbitrary $u \in F$. Cell 4 alone does not give M, so this route must then answer the question of the datum in Theorem 9.106.22.

### Status

- Every statement of this section is a result of this project from the CP1 research notes, checked by the referee reports on them, with their repairs applied.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea on each side, and one on the boundary between them. On the side of $U$, the generic coefficients $b_na_j^{1/2^n}$ make $t_1$ far from $U^{ac}$, and Lemma 9.106.5 shows that a field $K(y^2)$ cannot approximate $y$ better than $K^{ac}$ does. On the side of $E$, the shift $t_2 \mapsto t_2 + \eta$ fixes $E$ exactly when $\eta$ is admissible. Large shifts bound $\delta_2$ from above, and the Newton approximants bound it from below. The value of $\lambda_2$ needs a different tool: a Gauss valuation at the level of $y_M$, where the residue of the tail $y_1$ is a square root of the residue of $T_M$.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: through Lemma 9.9.1, part 1, the field $\mathbb{M}$ is algebraically closed.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hahn series; the conjugacy of the extensions of a valuation in a normal algebraic extension, in Lemmas 9.106.8 and 9.106.9; Gauss valuations and their residue fields, in Theorem 9.106.17.

Cross-references: Section 3.59 (Corollary 3.59.11), Section 9.1 (Definition 9.1.1, Definition 9.1.4, the cells, good pairs), Section 9.4 (Theorem 9.4.6), Section 9.6 (Lemma 9.6.1), Section 9.7 (Question 9.7.4), Section 9.8 (Definition 9.8.1, Lemma 9.8.2, Lemma 9.8.5, Proposition 9.8.8, condition (C)), Section 9.9 (the Setting, Lemma 9.9.1), Section 9.10 (Definition 9.10.15, Theorem 9.10.16), Section 9.11 (Lemma 9.11.2, Lemma 9.11.8, Corollary 9.11.9, Theorem 9.11.17, Question 9.11.18), Section 9.12 (Proposition 9.12.1, Theorem 9.12.2), Section 9.16 (the field $A(U)$), Section 9.18 (Proposition 9.18.7), Section 9.19 (Remark 9.19.1), Section 9.20 (Proposition 9.20.5), Section 9.46 (Corollary 9.46.4), Section 9.69 (Remark 9.69.11), Section 9.78 (Definition 9.78.1), Section 9.93 (Theorem 9.93.7), Section 9.94 (Theorem 9.94.7), Section 9.96 (Definition 9.96.1, Theorem 9.96.18), Section 9.98 (Definition 9.98.3), Section 9.99 (Corollary 9.99.4, Theorem 9.99.7), Section 9.100 (Definition 9.100.1, Remark 9.100.11, Corollary 9.100.15, Corollary 9.100.17), Section 9.101 (Proposition 9.101.24), Section 9.102 (Theorem 9.102.3, Proposition 9.102.5, Corollary 9.102.6), Section 9.103 (Theorem 9.103.10, Corollary 9.103.11, Corollary 9.103.13, Corollary 9.103.14, Theorem 9.103.15, Theorem 9.103.19).
