---
title: Arc charts when the value group has rational rank at least two
nodes: []
sources: [Kap42, Kuh10, Kuh-book, KK09, Mat, CP08, CP09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Arc charts when the value group has rational rank at least two

Section 11.14 proves $\mathrm{MJ}(F, \nu)$ for each pair that has an arc chart on each subfield of finite index (Corollary 11.14.11), and it builds arc charts when $\Gamma \cong \mathbb{Z}$ (Theorem 11.14.12). Problem 11.14.15 asks for an arc chart for each pair with $s \ge 1$ and a finitely generated value group. This section studies the problem when $\Gamma \cong \mathbb{Z}^r$ with $r \ge 2$. The answer is negative in general. First we prove a criterion: a regular ring whose first $r$ parameters have independent values carries an arc chart if and only if each other parameter is approximated arbitrarily well by polynomials in the first $r$ parameters (Theorem 11.15.2). Next we show that an arc chart embeds the field into the field of admissible series of Volume 5, Section 4.5, and puts the pair in the complete case of Theorem 2.7.7 (Corollary 11.15.4). The complete case gives such an embedding too (Proposition 11.15.6). Then we find an obstruction: if the values of monomials increase to a finite limit, and an element of the field is approximated along these monomials, then the field has no such embedding (Lemma 11.15.5). For $r \ge 2$ the group $\Gamma$ is dense in $\mathbb{R}$, so this can happen. With the theorem of Kaplansky we build, for each $r \ge 2$, a pair $(F, \nu) \in \mathcal{C}(r + 1, k)$ with $s = 1$ and $\Gamma_F \cong \mathbb{Z}^r$ that has no arc chart and is not in the complete case (Theorem 11.15.7). So the statement of Problem 11.14.15 is false (Corollary 11.15.8). On the positive side, we prove $\mathrm{MJ}$ for a family of subfields of finite index of rational arc pairs (Proposition 11.15.9). Two questions are left: arc charts for the pairs in the complete case (Problem 11.15.10), and $\mathrm{MJ}$ for the new pairs (Problem 11.15.11). Section 11.16 answers the first one in the negative (Theorem 11.16.10). The second one stays open. The results are new in this handbook. We give no new case of local uniformization or of Target T7.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the statement $\mathrm{MJ}(F, \nu)$ of Definition 11.6.1 and the notation of Section 11.14: the series ring $k[[X]] = k[[X_1, \dots, X_r]]$, the monomials $X^\beta$, the support $\operatorname{supp}h$, the monomial valuation $\nu_\gamma$ of Lemma 11.14.1, arc charts (Definition 11.14.2) and rational arc pairs (Proposition 11.14.14). A pair $(F, \nu)$ has rank one, so we take its values in $\mathbb{R}$. For a subfield $M$ of $F$ we write $\Gamma_M = \nu(M^\times)$. A *valued field over $k$* is a field $L \supseteq k$ with a valuation $\nu$ with values in $\mathbb{R}$ that is trivial on $k$.

We use the dense subfields of Definition 3.45.4 and Lemma 3.45.5. A pair $(F, \nu)$ is in the *complete case* if $F$ has a subfunction field $F_0$ such that $\nu$ is an Abhyankar valuation on $F_0$ and $F_0$ is dense in $F$ (Theorem 2.7.7 and Definition 13.8.1). For rank one, $F_0$ is dense in $F$ if and only if $F$ lies in the completion of $F_0$ (the remark after Definition 3.45.4).

We use these results of Volume 5, Section 4.5, for $m = r$ variables. Let $\gamma \in \mathbb{R}^r$ have positive entries that are linearly independent over $\mathbb{Q}$. A formal sum $a = \sum_{\beta \in \mathbb{Z}^r}a_\beta X^\beta$ with $a_\beta \in k$ is *admissible* if for each $\lambda \in \mathbb{R}$ only finitely many $\beta$ with $a_\beta \ne 0$ have $\beta \cdot \gamma \le \lambda$. We write $S_\gamma$ for the set of the admissible series, and $\nu_S(a)$ for the least value $\beta \cdot \gamma$ on the support of $a \ne 0$. Lemma 4.5.1 of Volume 5: $S_\gamma$ is a complete field, $\nu_S$ is a valuation with the value group $\bigoplus_i\mathbb{Z}\gamma_i$ and the residue field $k$, and for $K_0 = k(u_1, \dots, u_r)$ with the values $\nu(u_i) = \gamma_i$ and a henselization $K$ of $K_0$ there is one embedding of $K$ in $S_\gamma$ over $K_0$, with $u_i \mapsto X_i$, that maps $\nu$ to $\nu_S$. Theorem 4.5.3 of Volume 5, part 1 [Kap42, Theorem 2]: a pseudo Cauchy sequence of transcendental type with no limit in $L$ has a limit $y$ in an immediate transcendental extension $L(y)$. Corollary 4.5.6 of Volume 5: $K$ is algebraically maximal, and each pseudo Cauchy sequence in $K$ with no limit in $K$ is of transcendental type. We use the definitions of a pseudo Cauchy sequence, a limit and the transcendental type of Volume 5, Section 4.5.

A *valued embedding* of a valued field $(L, \nu)$ over $k$ into $S_\gamma$ is a homomorphism of $k$-algebras $\sigma : L \to S_\gamma$ with $\nu_S(\sigma(a)) = \nu(a)$ for each $a \in L$.

### Where the method of Section 11.14 stops

The proof of Theorem 11.14.12 builds the arc by the $t$-adic expansion. Each element $g$ of a regular ring is approximated by polynomials $G_j$ in $t$, and the value $\nu(g - G_j)$ grows by at least $\gamma_1$ at each step. The values lie in the discrete group $\mathbb{Z}\gamma_1$, so the expansion cannot stop below a finite bound. For $r \ge 2$ the group $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$ is dense in $\mathbb{R}$. A sequence of values in $\Gamma$ can increase to a finite limit $\Lambda$. An element $z$ can be the limit of the sums of monomials whose values are these values. Then each expansion of $z$ in monomials has infinitely many terms of value less than $\Lambda$. A power series in $k[[X]]$ has only finitely many terms below each bound, so such a $z$ is not a power series in any parameters. This section makes this precise. The leading term of an element in an arc chart is defined by its value (Lemma 11.14.1). The obstruction is that the next terms are not.

### Polynomials in parameters and a criterion for arc charts

**Lemma 11.15.1 (parameters of independent values).** Let $(L, \nu)$ be a valued field over $k$.

1. Let $x_1, \dots, x_r \in L^\times$ have the values $\gamma_i = \nu(x_i)$, linearly independent over $\mathbb{Q}$. Let $P = \sum_\beta c_\beta X^\beta \in k[X_1^{\pm 1}, \dots, X_r^{\pm 1}]$ be a nonzero Laurent polynomial. Then $\nu(P(x)) = \min\{\beta \cdot \gamma : c_\beta \ne 0\}$, and exactly one $\beta$ attains the minimum. In particular $x_1, \dots, x_r$ are algebraically independent over $k$, and $\nu(P(x)) = \nu_\gamma(P)$ for each $P \in k[X]$.
2. Let $R \subseteq L$ be a regular local ring with $k \subseteq R$, the residue field $k$ and the maximal ideal $\mathfrak{m}$, dominated by $\nu$, and let $u_1, \dots, u_n$ be a regular system of parameters of $R$. Let $\varepsilon = \min_i\nu(u_i)$. Then $\varepsilon > 0$, and each element of $\mathfrak{m}^N$ has a value at least $N\varepsilon$. For each $g \in R$ and each $N \ge 1$ there is a polynomial $P \in k[U_1, \dots, U_n]$ of degree less than $N$ with $g - P(u) \in \mathfrak{m}^N$.
3. In part 2, the completion of $R$ is $k[[U_1, \dots, U_n]]$ with $u_i \mapsto U_i$, the map $R \to \hat R$ is injective, and $u_1, \dots, u_n$ are algebraically independent over $k$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. Each $c_\beta \ne 0$ lies in $k^\times$ and has the value $0$, so the term $c_\beta x^\beta$ has the value $\beta \cdot \gamma$. Two distinct $\beta$ have distinct values, because the $\gamma_i$ are linearly independent over $\mathbb{Q}$. So exactly one term has the least value, and the value of the sum is this least value. In particular $P(x) \ne 0$. For $P \in k[X]$ the minimum is $\nu_\gamma(P)$ by the definition of $\nu_\gamma$.

Part 2. Each $u_i$ lies in $\mathfrak{m}$, and $\nu$ dominates $R$, so $\nu(u_i) > 0$. The ideal $\mathfrak{m}^N$ is generated by the monomials $u^\alpha$ with $|\alpha| = N$, and each of them has a value at least $N\varepsilon$. The elements of $R$ have values at least $0$, so each element of $\mathfrak{m}^N$ has a value at least $N\varepsilon$. We find $P$ by induction on $N$. For $N = 1$ let $P$ be the residue of $g$ in $k$. Then $g - P \in \mathfrak{m}$. Let $g - P(u) \in \mathfrak{m}^N$, and write $g - P(u) = \sum_{|\alpha| = N}h_\alpha u^\alpha$ with $h_\alpha \in R$. Let $c_\alpha \in k$ be the residue of $h_\alpha$. Then $(h_\alpha - c_\alpha)u^\alpha \in \mathfrak{m}^{N+1}$. So the polynomial $P + \sum_{|\alpha| = N}c_\alpha U^\alpha$ has a degree less than $N + 1$, and $g$ minus its value at $u$ lies in $\mathfrak{m}^{N+1}$.

Part 3. The residue field of $R$ is $k$, and $k \subseteq R$. So the structure theorem of Cohen gives $\hat R = k[[U]]$ with $u_i \mapsto U_i$ [Mat, Section 29], as in Lemma 11.14.3, part 3. The kernel of $R \to \hat R$ is the intersection of the ideals $\mathfrak{m}^N$, and it is $0$ by the intersection theorem of Krull [Mat, Section 8]. Let $Q \in k[U]$ with $Q(u) = 0$. The image of $Q(u)$ in $\hat R$ is the polynomial $Q(U)$, so $Q = 0$. $\square$

**Theorem 11.15.2 (a criterion for an arc chart).** Let $(M, \nu) \in \mathcal{C}(n, k)$. Let $R$ be the local ring at the center of $\nu$ of an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$, and let $R$ be regular with the maximal ideal $\mathfrak{m}$. Let $x_1, \dots, x_r, y_1, \dots, y_{n-r}$ be a regular system of parameters of $R$ with $r \ge 1$, such that the values $\gamma_i = \nu(x_i)$ are linearly independent over $\mathbb{Q}$. Then the following are equivalent.

1. There is a homomorphism $\iota$ such that $(R, x, y, \iota)$ is an arc chart.
2. For each $l$ and each $\lambda \in \mathbb{R}$ there is a polynomial $\Phi \in k[X_1, \dots, X_r]$ with $\nu(y_l - \Phi(x)) > \lambda$.

If they hold, then $\iota$ is unique. For each $l$ and each $\beta \in \mathbb{N}^r$, the coefficient of $X^\beta$ in $\varphi_l = \iota(y_l)$ is the coefficient of $X^\beta$ in each $\Phi \in k[X]$ with $\nu(y_l - \Phi(x)) > \beta \cdot \gamma$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* By Proposition 11.2.5, part 4, the residue field of $R$ is $k$. So Lemma 11.15.1 applies to $R$ with the parameters $x, y$. Let $\varepsilon$ be the least value of a parameter. Then $\varepsilon \le \gamma_i$ for each $i$.

From 1 to 2. Let $\lambda \in \mathbb{R}$, and let $\Phi$ be the sum of the terms of $\varphi_l$ whose exponents $\beta$ have $\beta \cdot \gamma \le \lambda$. There are only finitely many such exponents (the proof of Lemma 11.14.1, part 1), so $\Phi$ is a polynomial. The element $\Phi(x)$ lies in $R$, and $\iota(\Phi(x)) = \Phi(X)$. Each exponent of $\varphi_l - \Phi$ has a value larger than $\lambda$. So $\nu(y_l - \Phi(x)) = \nu_\gamma(\varphi_l - \Phi) > \lambda$. The same argument proves the claim on the coefficients: if $\nu(y_l - \Phi(x)) > \beta \cdot \gamma$, then $\nu_\gamma(\varphi_l - \Phi) > \beta \cdot \gamma$, so the coefficient of $X^\beta$ in $\varphi_l - \Phi$ is $0$.

From 2 to 1. The arc. Fix $l$. For $\beta \in \mathbb{N}^r$ choose $\Phi$ with $\nu(y_l - \Phi(x)) > \beta \cdot \gamma$, and let $c_\beta$ be the coefficient of $X^\beta$ in $\Phi$. This does not depend on the choice: if $\Phi'$ is another choice, then $\nu((\Phi - \Phi')(x)) > \beta \cdot \gamma$, so $\nu_\gamma(\Phi - \Phi') > \beta \cdot \gamma$ by Lemma 11.15.1, part 1, and $\Phi - \Phi'$ has no term $X^\beta$. Let $\varphi_l = \sum_\beta c_\beta X^\beta \in k[[X]]$. If $\nu(y_l - \Phi(x)) > \lambda$, then $\varphi_l$ and $\Phi$ have the same coefficient at each $\beta$ with $\beta \cdot \gamma \le \lambda$, so $\nu_\gamma(\varphi_l - \Phi) > \lambda$. We have $c_0 = 0$: take $\Phi$ with $\nu(y_l - \Phi(x)) > 0$. Then $y_l - \Phi(x) \in \mathfrak{m}$, and $y_l$ and $\Phi(x) - \Phi(0)$ lie in $\mathfrak{m}$, so $\Phi(0) \in \mathfrak{m} \cap k = 0$. So $\varphi_l \in (X)$.

The map. By Lemma 11.15.1, part 3, $\hat R = k[[X, Y]]$ with $x_i \mapsto X_i$ and $y_l \mapsto Y_l$, and $R \subseteq \hat R$. The substitution $Y_l \mapsto \varphi_l$ is a continuous homomorphism $k[[X, Y]] \to k[[X]]$ of $k$-algebras, because $\varphi_l \in (X)$. Let $\iota$ be its restriction to $R$. Then $\iota(x_i) = X_i$, $\iota(y_l) = \varphi_l$, and $\iota(\mathfrak{m}^N) \subseteq (X)^N$. Each element of $(X)^N$ has a value $\nu_\gamma$ at least $N\varepsilon$.

The valuation. Let $g \in R$ be nonzero, and let $v = \nu(g)$. Choose $N$ with $N\varepsilon > v$. By Lemma 11.15.1, part 2, there is $P \in k[X, Y]$ with $g - P(x, y) \in \mathfrak{m}^N$. Then $\nu(g - P(x, y)) > v$ and $\nu_\gamma(\iota(g) - P(X, \varphi)) > v$. For each $l$ choose $\Phi_l \in k[X]$ with $\nu(y_l - \Phi_l(x)) > v$, so that $\nu_\gamma(\varphi_l - \Phi_l) > v$. Let $Q = P(X, \Phi(X)) \in k[X]$. There are polynomials $H_l \in k[X, Y, Z]$ with $P(X, Y) - P(X, Z) = \sum_l(Y_l - Z_l)H_l(X, Y, Z)$. With $Y = y$ and $Z = \Phi(x)$ we get $P(x, y) - Q(x) = \sum_l(y_l - \Phi_l(x))H_l(x, y, \Phi(x))$, and $H_l(x, y, \Phi(x)) \in R$ has a value at least $0$. So $\nu(P(x, y) - Q(x)) > v$. In the same way $P(X, \varphi) - Q = \sum_l(\varphi_l - \Phi_l)H_l(X, \varphi, \Phi)$, so $\nu_\gamma(P(X, \varphi) - Q) > v$. Then $\nu(g - Q(x)) > v$, so $\nu(Q(x)) = v$, and $\nu_\gamma(Q) = v$ by Lemma 11.15.1, part 1. Also $\nu_\gamma(\iota(g) - Q) > v$, so $\nu_\gamma(\iota(g)) = v = \nu(g)$. So $(R, x, y, \iota)$ is an arc chart.

Uniqueness. Let $(R, x, y, \iota')$ be an arc chart. By the claim on the coefficients, $\iota'(y_l) = \varphi_l$. So $\iota$ and $\iota'$ agree on $k[x, y]$. By Lemma 11.14.3, part 1, $\iota'$ is local, so $\iota'(\mathfrak{m}^N) \subseteq (X)^N$. For $g \in R$ and $N \ge 1$ choose $P$ with $g - P(x, y) \in \mathfrak{m}^N$. Then $\iota(g) - \iota'(g) \in (X)^N$ for each $N$. So $\iota(g) = \iota'(g)$. $\square$

Condition 2 depends on the ring and on the parameters, not only on the field (Example 11.15.13). For $r = 1$ and $\Gamma_M = \mathbb{Z}\gamma_1$ it is the $t$-adic expansion of the proof of Theorem 11.14.12.

### Admissible series and the complete case

**Lemma 11.15.3 (admissible series).** Let $\gamma \in \mathbb{R}^r$ have positive entries that are linearly independent over $\mathbb{Q}$.

1. $S_\gamma$ is a complete field, and $\nu_S$ is a valuation with the value group $\bigoplus_i\mathbb{Z}\gamma_i$ and the residue field $k$.
2. $k[[X]]$ is a subring of $S_\gamma$, and $\nu_S = \nu_\gamma$ on $k[[X]]$. So the fraction field of $k[[X]]$ is a subfield of $S_\gamma$, and $\nu_S$ extends the valuation $\nu_\gamma$ of Lemma 11.14.1, part 2.
3. For $a \in S_\gamma$ and $\lambda \in \mathbb{R}$ the *truncation* $a_{\le\lambda} = \sum_{\beta \cdot \gamma \le \lambda}a_\beta X^\beta$ is a Laurent polynomial, and $\nu_S(a - a_{\le\lambda}) > \lambda$. If $b \in S_\gamma$ and $\nu_S(a - b) > \lambda$, then $a$ and $b$ have the same coefficient at each $\beta$ with $\beta \cdot \gamma \le \lambda$.
4. Let $(L, \nu)$ be a valued field over $k$, let $E$ be a dense subfield of $L$ with $k \subseteq E$, and let $\tau : E \to S_\gamma$ be a valued embedding. Then $\tau$ extends in exactly one way to a valued embedding $\sigma : L \to S_\gamma$.

This statement is not in Lean.

Status: part 1 is Volume 5, Lemma 4.5.1. Parts 2 to 4 are elementary, and we do not claim that they are new.

*Proof.* Part 1. This is Volume 5, Lemma 4.5.1, with $m = r$, the variables $X_i$ in place of $u_i$, and $\nu(u_i) = \gamma_i$.

Part 2. A series $h \in k[[X]]$ has its support in $\mathbb{N}^r$, and only finitely many $\beta \in \mathbb{N}^r$ have $\beta \cdot \gamma \le \lambda$. So $h \in S_\gamma$. The sum and the product in $S_\gamma$ are given by the same formulas as in $k[[X]]$: the coefficient of $X^v$ in $ab$ is $\sum_{\beta + \beta' = v}a_\beta b_{\beta'}$. So $k[[X]]$ is a subring. On it, $\nu_S$ is the least value on the support, that is, $\nu_\gamma$. The field $S_\gamma$ contains the domain $k[[X]]$, so it contains its fraction field, and $\nu_S(g/h) = \nu_\gamma(g) - \nu_\gamma(h)$.

Part 3. The support of $a$ has only finitely many points of value at most $\lambda$, so $a_{\le\lambda}$ is a Laurent polynomial. Each point of the support of $a - a_{\le\lambda}$ has a value larger than $\lambda$, so $\nu_S(a - a_{\le\lambda}) > \lambda$. If $\nu_S(a - b) > \lambda$, then no point of the support of $a - b$ has a value at most $\lambda$. This is the last claim.

Part 4. Let $y \in L$. By Lemma 3.45.5, part 4, there are $e_j \in E$ with $\nu(y - e_j) > j$ for $j \ge 1$. For $i > j$ we have $\nu_S(\tau(e_i) - \tau(e_j)) = \nu(e_i - e_j) > j$. So $(\tau(e_j))$ is a Cauchy sequence, and it has a limit in $S_\gamma$ by part 1. Let $\sigma(y)$ be this limit. A second choice $e'_j$ has $\nu(e_j - e'_j) > j$, so it gives the same limit. For $y \in E$ we can take $e_j = y$, so $\sigma$ extends $\tau$. Let $y, y' \in L$ with the sequences $e_j$ and $e'_j$. Then $e_j + e'_j$ is a sequence for $y + y'$, so $\sigma$ is additive. Let $c = \min(\nu(y), \nu(y'), 0)$. For $j \ge -c$ we have $\nu(e'_j) \ge c$, and $yy' - e_je'_j = y(y' - e'_j) + e'_j(y - e_j)$ has a value at least $j + c$. So $\sigma(yy') = \lim\tau(e_je'_j) = \sigma(y)\sigma(y')$, because the multiplication is continuous. So $\sigma$ is a homomorphism of $k$-algebras. Let $y \ne 0$ and $j > \nu(y)$. Then $\nu(e_j) = \nu(y)$. For large $i$ both $\sigma(y) - \tau(e_i)$ and $\tau(e_i) - \tau(e_j)$ have values larger than $j$. So $\nu_S(\sigma(y) - \tau(e_j)) > j > \nu(y)$, and $\nu_S(\sigma(y)) = \nu_S(\tau(e_j)) = \nu(y)$. So $\sigma$ is a valued embedding. If $\sigma'$ is a second valued embedding that extends $\tau$, then $\nu_S(\sigma'(y) - \tau(e_j)) = \nu(y - e_j) > j$, so $\sigma'(y)$ is the limit of $(\tau(e_j))$, and $\sigma' = \sigma$. $\square$

**Corollary 11.15.4 (what an arc chart gives).** Let $(R, x, y, \iota)$ be an arc chart of $(M, \nu) \in \mathcal{C}(n, k)$, with the values $\gamma_i = \nu(x_i)$ and the arc $\varphi$, and let $s = n - r$.

1. The map $\iota$ extends in exactly one way to a valued embedding $\sigma : M \to S_\gamma$. It has $\sigma(x_i) = X_i$ and $\sigma(y_l) = \varphi_l$.
2. For each $a \in M$ and each $\lambda \in \mathbb{R}$ there is a Laurent polynomial $P$ with $\nu(a - P(x)) > \lambda$. So $k(x_1, \dots, x_r)$ is dense in $M$, $\nu$ is an Abhyankar valuation on $k(x)$, and $(M, \nu)$ is in the complete case.
3. The elements $x_1, \dots, x_r, y_1, \dots, y_s$ are a transcendence basis of $M/k$, and $\varphi_1, \dots, \varphi_s$ are algebraically independent over $k(X)$. Let $E = k(x, y)$. Then $M/E$ is finite, and the map $x_i \mapsto x_i$, $z_l \mapsto y_l$ is an isomorphism of the rational arc pair $k(x, z)$ with the values $\gamma$ and the arc $\varphi$ onto $(E, \nu)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. By Lemma 11.14.3, part 1, $\iota$ is injective. By Lemma 11.15.3, part 2, $\iota$ maps $R$ into $S_\gamma$ with $\nu_S(\iota(g)) = \nu_\gamma(\iota(g)) = \nu(g)$. The fraction field of $R$ is $M$, and $S_\gamma$ is a field. So $\sigma(g/h) = \iota(g)/\iota(h)$ is a well defined homomorphism of $k$-algebras, and $\nu_S(\sigma(g/h)) = \nu(g) - \nu(h) = \nu(g/h)$. Each extension of $\iota$ to $M$ has this form.

Part 2. Let $P = \sigma(a)_{\le\lambda}$, a Laurent polynomial by Lemma 11.15.3, part 3. Since $\sigma(x_i) = X_i$, we have $\sigma(P(x)) = P$. So $\nu(a - P(x)) = \nu_S(\sigma(a) - P) > \lambda$. So $k(x)$ is dense in $M$ (Definition 3.45.4). By Lemma 11.15.1, part 1, the value group of $k(x)$ is $\bigoplus_i\mathbb{Z}\gamma_i$, of rational rank $r = \operatorname{trdeg}_kk(x)$. So $\nu$ is an Abhyankar valuation on the subfunction field $k(x)$, and $(M, \nu)$ is in the complete case.

Part 3. By Lemma 11.15.1, part 3, the $n$ parameters $x, y$ are algebraically independent over $k$. The field $M$ has the transcendence degree $n$, so they are a transcendence basis, and $M/E$ is algebraic and finitely generated, so it is finite. Let $H \in k[X][Y]$ with $H(X, \varphi) = 0$. Then $\sigma(H(x, y)) = H(X, \varphi) = 0$, so $H(x, y) = 0$ and $H = 0$. So the $\varphi_l$ are algebraically independent over $k(X)$, and the rational arc pair of Proposition 11.14.14 is defined. For $g \in k(X, Y)$ we have $\nu(g(x, y)) = \nu_S(g(X, \varphi)) = \nu_\gamma(g(X, \varphi))$ by part 1 and Lemma 11.15.3, part 2. This is the valuation of the rational arc pair. $\square$

So a field with an arc chart is a finite extension of a rational arc pair, and it is in the complete case. In particular the method of Section 11.14 reaches only pairs in the complete case, where local uniformization is already known (Theorem 2.7.7). The new content of Section 11.14 for these pairs is the statement $\mathrm{MJ}$, not local uniformization.

### Accumulating values

**Lemma 11.15.5 (accumulating values).** Let $(L, \nu)$ be a valued field over $k$. Let $x_1, \dots, x_r \in L^\times$, let $\alpha_1, \alpha_2, \dots \in \mathbb{Z}^r$, and let $w_j = \nu(x^{\alpha_j})$. Assume that $w_1 < w_2 < \cdots$ and that $\Lambda = \lim_jw_j$ is finite. Let $\psi_N = \sum_{j=1}^Nx^{\alpha_j}$, and let $z \in L$ satisfy $\nu(z - \psi_N) > w_N$ for each $N \ge 1$. Then $(L, \nu)$ has no valued embedding into $S_{\gamma'}$, for each $r' \ge 1$ and each $\gamma' \in \mathbb{R}^{r'}$ with positive entries that are linearly independent over $\mathbb{Q}$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Assume that $\sigma : L \to S_{\gamma'}$ is a valued embedding. We write $X'$ for the variables of $S_{\gamma'}$.

The monomials. Let $d_iX'^{\beta_i}$ be the term of least value of $\sigma(x_i)$, with $d_i \in k^\times$ and $\beta_i \in \mathbb{Z}^{r'}$. Then $\sigma(x_i) = d_iX'^{\beta_i}(1 + \varepsilon_i)$ with $\nu_S(\varepsilon_i) > 0$. Choose $\delta > 0$ with $\delta \le \nu_S(\varepsilon_i)$ for each $i$. We have $(1 + \varepsilon_i)^{-1} = 1 - \varepsilon_i(1 + \varepsilon_i)^{-1}$, and $\nu_S(1 + \varepsilon_i) = 0$. So $(1 + \varepsilon_i)^{\pm 1}$ is $1$ plus an element of value at least $\delta$, and a product of such elements has the same form. So for $\alpha \in \mathbb{Z}^r$
$$\sigma(x^\alpha) = d^\alpha X'^{\mu(\alpha)}(1 + \eta_\alpha), \qquad \mu(\alpha) = \sum_i\alpha_i\beta_i, \qquad \nu_S(\eta_\alpha) \ge \delta,$$
with $d^\alpha = \prod_id_i^{\alpha_i} \in k^\times$. Let $\mu_j = \mu(\alpha_j)$. Then $\mu_j \cdot \gamma' = \nu_S(\sigma(x^{\alpha_j})) = w_j$. The $w_j$ are distinct, so the $\mu_j$ are distinct. The coefficient of $X'^{\mu_j}$ in $\sigma(x^{\alpha_j})$ is $d^{\alpha_j} \ne 0$, and each other point of its support has a value at least $w_j + \delta$.

The partial sums. Choose $J$ with $w_{J+1} > \Lambda - \delta$. Then $w_j + \delta > \Lambda$ for each $j > J$. Let $G = \sigma(\psi_J)$, and let $E$ be the set of the points of its support with a value less than $\Lambda$. It is finite, because $G$ is admissible. Let $j > J$ with $\mu_j \notin E$. We have $\sigma(\psi_j) = G + \sum_{J < i \le j}\sigma(x^{\alpha_i})$. The coefficient of $X'^{\mu_j}$ in $G$ is $0$, because $w_j < \Lambda$ and $\mu_j \notin E$. For $J < i \le j$ with $i \ne j$, the coefficient of $X'^{\mu_j}$ in $\sigma(x^{\alpha_i})$ is $0$, because $\mu_i \ne \mu_j$ and the other points of its support have values larger than $\Lambda > w_j$. So the coefficient of $X'^{\mu_j}$ in $\sigma(\psi_j)$ is $d^{\alpha_j} \ne 0$.

The contradiction. We have $\nu_S(\sigma(z) - \sigma(\psi_j)) = \nu(z - \psi_j) > w_j = \mu_j \cdot \gamma'$. By Lemma 11.15.3, part 3, the coefficient of $X'^{\mu_j}$ in $\sigma(z)$ is $d^{\alpha_j} \ne 0$. This holds for each $j > J$ with $\mu_j \notin E$. The $\mu_j$ are distinct and $E$ is finite, so the support of $\sigma(z)$ has infinitely many points with a value less than $\Lambda$. This contradicts the admissibility of $\sigma(z)$. $\square$

The hypothesis needs values that increase to a finite limit. If the values of $x_1, \dots, x_r$ lie in a discrete group $\mathbb{Z}\gamma_1$, then this is impossible (Exercise 4).

**Proposition 11.15.6 (the complete case embeds into admissible series).** Let $(M, \nu) \in \mathcal{C}(n, k)$ be in the complete case. Then $\Gamma_M \cong \mathbb{Z}^r$ with $r = n - s$. Let $\gamma_1, \dots, \gamma_r$ be a basis of $\Gamma_M$ with positive entries. Then $(M, \nu)$ has a valued embedding into $S_\gamma$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Volume 5, Corollary 4.5.6, and so on [Kuh10, Theorem 1.1] and [Kap42, Theorem 3], and on facts of [Kuh-book].

*Proof.* By Proposition 2.7.9, part 1, $\Gamma_M \cong \mathbb{Z}^r$, and $r = \operatorname{rr}\Gamma_M = n - s$ by Definition 11.1.1. A basis with positive entries exists: change the sign of the negative entries of a basis. Let $F_0 \subseteq M$ be a subfunction field such that $\nu$ is an Abhyankar valuation on $F_0$ and $F_0$ is dense in $M$. By Lemma 3.45.5, part 2, $\Gamma_{F_0} = \Gamma_M$ and the residue field of $F_0$ is $k$. So $\operatorname{trdeg}_kF_0 = \operatorname{rr}\Gamma_{F_0} = r$. Choose $u_i \in F_0$ with $\nu(u_i) = \gamma_i$, and let $K_0 = k(u_1, \dots, u_r)$. By Lemma 11.15.1, part 1, the $u_i$ are algebraically independent, and $\nu$ is the monomial valuation of Volume 5, Section 4.5, on $K_0$, with the value group $\Gamma_M$. The field $F_0$ is finitely generated and algebraic over $K_0$, so $F_0/K_0$ is finite.

Let $\hat M$ be the completion of $(M, \nu)$. It has the value group $\Gamma_M$ and the residue field $k$, and it is henselian, because it is complete of rank one [Kuh-book]. By the universal property of the henselization [Kuh-book], $\hat M$ contains a henselization $K$ of $K_0$, with the restriction of the valuation of $\hat M$. The extension $K/K_0$ is immediate. The compositum $F_0K \subseteq \hat M$ is a finite extension of $K$, because $F_0/K_0$ is finite. Its value group lies between $\Gamma_K = \Gamma_M$ and $\Gamma_{\hat M} = \Gamma_M$, and its residue field lies between $k$ and $k$. So $F_0K/K$ is immediate and algebraic. By Volume 5, Corollary 4.5.6, $K$ is algebraically maximal, so $F_0K = K$ and $F_0 \subseteq K$.

By Volume 5, Lemma 4.5.1, there is a valued embedding $\tau : K \to S_\gamma$ with $u_i \mapsto X_i$. Its restriction to $F_0$ is a valued embedding, and $k \subseteq F_0$. The field $F_0$ is dense in $M$, so Lemma 11.15.3, part 4, extends it to a valued embedding $\sigma : M \to S_\gamma$. $\square$

### A pair with a finitely generated value group and no arc chart

**Theorem 11.15.7 (a pair with no arc chart).** Let $r \ge 2$, and let $\gamma \in \mathbb{R}^r$ have positive entries that are linearly independent over $\mathbb{Q}$. Let $K_0 = k(x_1, \dots, x_r)$ be a rational function field with the monomial valuation $\nu(P(x)/Q(x)) = \nu_\gamma(P) - \nu_\gamma(Q)$. Let $\alpha_1, \alpha_2, \dots \in \mathbb{Z}^r$ with $w_j = \alpha_j \cdot \gamma$ such that $0 < w_1 < w_2 < \cdots$ and $\Lambda = \lim_jw_j$ is finite. Such sequences exist. Let $\psi_N = \sum_{j=1}^Nx^{\alpha_j} \in K_0$.

1. The sequence $(\psi_N)$ is pseudo Cauchy. It has no limit in a henselization $K$ of $K_0$, and it is of transcendental type over $K$. There are an element $z$, transcendental over $K_0$, and an extension of $\nu$ to $F = K_0(z)$, such that $F/K_0$ is immediate and $\nu(z - \psi_N) = w_{N+1}$ for each $N \ge 1$. The pair $(F, \nu)$ lies in $\mathcal{C}(r + 1, k)$, with $s = 1$ and $\Gamma_F = \bigoplus_i\mathbb{Z}\gamma_i \cong \mathbb{Z}^r$.
2. $\nu(z - b) < \Lambda$ for each $b \in K_0$, and the supremum of these values is $\Lambda$. So $z$ has the finite distance $\Lambda$ to $K_0$, and $K_0$ is not dense in $F$.
3. Let $(L, \nu')$ be a valued field over $k$ that contains $(F, \nu)$, that is, $F \subseteq L$ and $\nu'$ restricts to $\nu$. Then $(L, \nu')$ has no valued embedding into any $S_{\gamma'}$. If $(L, \nu') \in \mathcal{C}(n', k)$, then $(L, \nu')$ is not in the complete case and has no arc chart. In particular $(F, \nu)$ is not in the complete case and has no arc chart.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Kaplansky [Kap42, Theorem 2] (Volume 5, Theorem 4.5.3, part 1) and on Volume 5, Corollary 4.5.6, which uses [Kuh10, Theorem 1.1], [Kap42, Theorem 3] and [Kuh-book].

*Proof.* The sequences exist. The group $G = \mathbb{Z}\gamma_1 + \mathbb{Z}\gamma_2$ is not cyclic, because $\gamma_1/\gamma_2 \notin \mathbb{Q}$. Let $g = \inf(G \cap (0, \infty))$. If $g > 0$, then $g \in G$, because otherwise two elements of $G$ in $(g, 2g)$ have a difference in $(0, g)$. Then each element $h$ of $G$ has $h - \lfloor h/g\rfloor g \in G \cap [0, g)$, so it is a multiple of $g$, and $G$ is cyclic. This is not so. So $g = 0$, and each interval of positive length contains an element of $G$. Choose $\Lambda > 0$ and, by induction, $w_j \in G$ with $\max(w_{j-1}, \Lambda - 1/j) < w_j < \Lambda$, where $w_0 = 0$. Each $w_j$ is $\alpha_j \cdot \gamma$ for one $\alpha_j \in \mathbb{Z}^r$.

Part 1. The pseudo Cauchy property. For $j < l$ we have $\psi_l - \psi_j = \sum_{j < i \le l}x^{\alpha_i}$, and its terms have the distinct values $w_{j+1}, \dots, w_l$. So $\nu(\psi_l - \psi_j) = w_{j+1}$. For $i < j < l$ this gives $\nu(\psi_l - \psi_j) = w_{j+1} > w_{i+1} = \nu(\psi_j - \psi_i)$.

The limits. Let $y$ be an element of a valued field extension of $K_0$. We show that $y$ is a limit of $(\psi_N)$ if and only if $\nu(y - \psi_N) = w_{N+1}$ for each $N$. If the values are $w_{N+1}$, they increase strictly. Conversely, let $\nu(y - \psi_N)$ increase strictly, and let $a = \nu(y - \psi_N)$. We have $y - \psi_{N+1} = (y - \psi_N) - x^{\alpha_{N+1}}$. If $a < w_{N+1}$, then $\nu(y - \psi_{N+1}) = a$. If $a > w_{N+1}$, then $\nu(y - \psi_{N+1}) = w_{N+1} < a$. Both contradict $\nu(y - \psi_{N+1}) > a$. So $a = w_{N+1}$.

No limit in $K$. By Volume 5, Lemma 4.5.1, with $u_i = x_i$, there is a valued embedding $\tau : K \to S_\gamma$. If $y \in K$ is a limit, then $\nu(y - \psi_N) = w_{N+1} > w_N$ for each $N$, and Lemma 11.15.5 for $L = K$ and $z = y$ says that $\tau$ does not exist. So $(\psi_N)$ has no limit in $K$. By Volume 5, Corollary 4.5.6, it is of transcendental type.

The extension. By Volume 5, Theorem 4.5.3, part 1, there is an immediate transcendental extension $K(z)$ of $K$ in which $z$ is a limit of $(\psi_N)$. So $\nu(z - \psi_N) = w_{N+1}$. Let $F = K_0(z)$ with the restriction of the valuation. The element $z$ is transcendental over $K$, so over $K_0$. The extension $K/K_0$ is immediate, so $\Gamma_{K_0} \subseteq \Gamma_F \subseteq \Gamma_{K(z)} = \Gamma_{K_0}$, and the residue field of $F$ lies between $k$ and the residue field $k$ of $K(z)$. So $F/K_0$ is immediate, $\Gamma_F = \bigoplus_i\mathbb{Z}\gamma_i$ by Lemma 11.15.1, part 1, and $F\nu = k$. The field $F$ is finitely generated over $k$ of transcendence degree $r + 1$, and $\nu$ is trivial on $k$ with values in $\mathbb{R}$, so it has rank one. So $(F, \nu) \in \mathcal{C}(r + 1, k)$ with $s = r + 1 - r = 1$.

Part 2. Let $b \in K_0$ with $\nu(z - b) \ge \Lambda$. For each $N$ we have $\nu(z - \psi_N) = w_{N+1} < \Lambda$, so $\nu(b - \psi_N) = w_{N+1}$. So $b$ is a limit of $(\psi_N)$ in $K_0 \subseteq K$, against part 1. So $\nu(z - b) < \Lambda$ for each $b \in K_0$. The values $\nu(z - \psi_N) = w_{N+1}$ tend to $\Lambda$, so the supremum is $\Lambda$. The group $\Gamma_F$ has an element $\gamma_0 \ge \Lambda$, for example a multiple of $\gamma_1$. No $b \in K_0$ has $\nu(z - b) > \gamma_0$, so $K_0$ is not dense in $F$.

Part 3. In $L$ the elements $x_i$, the vectors $\alpha_j$ and the element $z$ satisfy the hypotheses of Lemma 11.15.5: $\nu'(x^{\alpha_j}) = w_j$, and $\nu'(z - \psi_N) = w_{N+1} > w_N$. So $(L, \nu')$ has no valued embedding into any $S_{\gamma'}$. Let $(L, \nu') \in \mathcal{C}(n', k)$. If it is in the complete case, then Proposition 11.15.6 gives a valued embedding. If it has an arc chart, then Corollary 11.15.4, part 1, gives one. Both are impossible. $\square$

Part 3 applies to each finite extension of $F$ with an extension of $\nu$, for example to $F(x_1^{1/p})$. This pair lies in $\mathcal{C}(r + 1, k)$ with $s = 1$ and a finitely generated value group, by Proposition 11.2.6. Lemma 11.15.5 also gives a sufficient condition: if a pair $(L, \nu) \in \mathcal{C}(n, k)$ contains elements $x_i$ and $z$ as in Lemma 11.15.5, then it is not in the complete case, by Proposition 11.15.6. Section 13.11 notes, after Proposition 13.11.5, that we know no test that decides if a field with $\Gamma \cong \mathbb{Z}^2$ and an element at a finite distance is in the complete case (Remark 8.1.6). The condition above decides this question for some of these fields, but it is not a full test.

**Corollary 11.15.8 (the answer to Problem 11.14.15).** For each $n \ge 3$ there is a pair $(F, \nu) \in \mathcal{C}(n, k)$ with $s = 1$ and $\Gamma_F \cong \mathbb{Z}^{n-1}$ that has no arc chart and is not in the complete case. So the statement of Problem 11.14.15 is false. For such a pair, Corollary 11.14.11 does not give $\mathrm{MJ}(F, \nu)$: its part 2 does not apply, and its part 1 does not apply to $M = F$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on the inputs of Theorem 11.15.7.

*Proof.* Let $r = n - 1 \ge 2$. The field $\mathbb{R}$ is a vector space over $\mathbb{Q}$ of infinite dimension, because $\mathbb{Q}$ is countable and $\mathbb{R}$ is not. So there are $r$ real numbers that are linearly independent over $\mathbb{Q}$. Their absolute values are positive and still linearly independent. Theorem 11.15.7 gives the pair. The field $M = F$ is a subfield of finite index of $F$, and it has no arc chart. $\square$

For $n = 3$ the pair has $s = 1$ and $\Gamma_F \cong \mathbb{Z}^2$. Local uniformization holds for it by [CP08], [CP09], but $\mathrm{MJ}(F, \nu)$ is open (Problem 11.15.11). For $n = 4$ the pair has $\Gamma_F \cong \mathbb{Z}^3$ and is not in the complete case, so it lies in the kernel K1 of Conjecture 2.7.10. So K1 contains pairs. By Exercise 3 the subfield $F^q$ has no arc chart either, for each power $q$ of $p$. For $r = 1$ the construction is impossible, because the values cannot accumulate (Exercise 4). This agrees with Theorem 11.14.12.

### Frobenius subfields of rational arc pairs

Problem 11.14.16 asks for $\mathrm{MJ}(F, \nu)$ for a rational arc pair, that is, for each subfield of finite index. The next proposition treats a family of such subfields. It uses the Frobenius map, which preserves power series.

**Proposition 11.15.9 (Frobenius subfields of rational arc pairs).** Let $(F, \nu)$ be a rational arc pair, $F = k(x_1, \dots, x_r, z_1, \dots, z_s)$ with the values $\gamma$ and the arc $\varphi_1, \dots, \varphi_s$. Let $q_1, \dots, q_r, q'_1, \dots, q'_s$ be powers of $p$ with $q_i \le q'_l$ for each $i$ and $l$, and let
$$M = k(x_1^{q_1}, \dots, x_r^{q_r}, z_1^{q'_1}, \dots, z_s^{q'_s}).$$
Write $\varphi_l = \sum_\beta a_{l\beta}X^\beta$, and let $\varphi'_l = \sum_\beta a_{l\beta}^{q'_l}X'^{\beta'}$ with $\beta'_i = q'_l\beta_i/q_i$, a series in new variables $X'_1, \dots, X'_r$. Then $F/M$ is finite, and $(M, \nu)$ is the rational arc pair with the parameters $x'_i = x_i^{q_i}$ and $z'_l = z_l^{q'_l}$, the values $\gamma'_i = q_i\gamma_i$ and the arc $\varphi'$. So $(M, \nu)$ has an arc chart, and $\mathrm{MJ}(F, \nu)$ holds for $M$, each affine model $A$ and each $f$ of Definition 11.6.1. This holds in particular for $M = F^q = k(x^q, z^q)$, for each power $q$ of $p$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The series $\varphi'_l$. Since $q_i$ and $q'_l$ are powers of $p$ with $q_i \le q'_l$, $q_i$ divides $q'_l$, so $\beta'_i$ is an integer. Distinct $\beta$ give distinct $\beta'$, so $\varphi'_l \in k[[X']]$. We have $a_{l0} = 0$, so $\varphi'_l \in (X')$. Let $\rho : k[[X']] \to k[[X]]$ be the continuous homomorphism with $\rho(X'_i) = X_i^{q_i}$. It maps $X'^{\beta'}$ to $X^{\beta''}$ with $\beta''_i = q_i\beta'_i$, and it maps distinct monomials to distinct monomials. So $\rho$ is injective, and $\nu_\gamma(\rho(h)) = \nu_{\gamma'}(h)$, because $\beta'' \cdot \gamma = \beta' \cdot \gamma'$. The entries of $\gamma'$ are positive and linearly independent over $\mathbb{Q}$. In characteristic $p$ the map $h \mapsto h^{q'_l}$ is additive and continuous, so $\varphi_l^{q'_l} = \sum_\beta a_{l\beta}^{q'_l}X^{q'_l\beta} = \rho(\varphi'_l)$.

The field. Each generator of $F$ has a power in $M$, so $F/M$ is algebraic and finitely generated, and it is finite. So $\operatorname{trdeg}_kM = r + s$, and the $r + s$ generators $x', z'$ of $M$ are algebraically independent. The embedding of $F$ into the fraction field of $k[[X]]$ with $x \mapsto X$ and $z \mapsto \varphi$ (Proposition 11.14.14) maps $x'_i$ to $\rho(X'_i)$ and $z'_l$ to $\rho(\varphi'_l)$. The map $\rho$ extends to the fraction fields, with $\nu_\gamma \circ \rho = \nu_{\gamma'}$. So for $g \in k(X', Z)$
$$\nu(g(x', z')) = \nu_\gamma(\rho(g(X', \varphi'))) = \nu_{\gamma'}(g(X', \varphi')).$$
The map $g(x', z') \mapsto g(X', \varphi')$ is injective, so $\varphi'_1, \dots, \varphi'_s$ are algebraically independent over $k(X')$. So $(M, \nu)$ is the rational arc pair with the values $\gamma'$ and the arc $\varphi'$. Proposition 11.14.14 gives the arc chart $k[x', z']_{(x', z')}$ of $(M, \nu)$. Corollary 11.14.11, part 1, applied to $(F, \nu)$ and the subfield $M$, gives $\mathrm{MJ}(F, \nu)$ for $M$, each $A$ and each $f$. For $M = F^q$ take $q_i = q'_l = q$. Since $k$ is perfect, $F^q = k(x^q, z^q)$. $\square$

The condition $q_i \le q'_l$ is needed for this proof. For $M = k(x_1^p, x_2, \dots, x_r, z)$ the series $\varphi_l$ is not a series in $X_1^p, X_2, \dots, X_r$ in general. Corollary 11.16.8 gives an arc chart for such $M$ when $\Gamma_M = \Gamma_F$, for example when $\varphi_1$ has the leading exponent $e_1$ (Example 11.16.14). We do not know an arc chart for the other such $M$. So Problem 11.14.16 stays open.

### The open questions

**Problem 11.15.10 (arc charts in the complete case).** Let $(M, \nu) \in \mathcal{C}(n, k)$ with $s \ge 1$, and let $(M, \nu)$ be in the complete case. Show that $(M, \nu)$ has an arc chart, or give a counterexample.

Status: answered in the negative in this handbook by Theorem 11.16.10. Corollary 11.15.4 shows that the complete case is necessary, and Theorem 11.16.6 gives a criterion for an arc chart in the complete case. Result of this project, not in a journal. No outside referee has read this proof. This statement is not in Lean.

This is the corrected form of Problem 11.14.15. By Proposition 11.15.6, $M$ has a valued embedding into $S_\gamma$. An arc chart asks for more: by Corollary 11.15.4, the images of the parameters $y_l$ must be power series in the images of the $x_i$. The support of an admissible series can come close to the hyperplane $\beta \cdot \gamma = 0$ along a sequence of points that does not lie in any translate of a rational cone in the half space $\beta \cdot \gamma > 0$. The problem asks if a choice of other parameters always avoids this. A positive answer would give $\mathrm{MJ}(F, \nu)$ for each pair whose subfields of finite index are all in the complete case. Section 11.16 shows that other parameters do not always avoid this: Theorem 11.16.10 builds a pair in the complete case with $s = 1$ and no arc chart.

**Problem 11.15.11 (MJ for the pairs of Theorem 11.15.7).** Let $(F, \nu)$ be a pair of Theorem 11.15.7. Prove $\mathrm{MJ}(F, \nu)$, or show that it fails.

Status: open in this handbook. We do not know a proof. Problem 11.16.11 asks the same question for the pairs of Theorem 11.16.10, which are in the complete case. This statement is not in Lean.

The method of Section 11.14 does not apply, by Theorem 11.15.7, part 3. For $r = 2$ the pair lies in $\mathcal{C}(3, k)$, so a solution decides $\mathrm{MJ}$ for a part of the pairs of $\mathcal{C}(3, k)$ with $s = 1$ (Problem 11.13.13).

### Worked examples

**Example 11.15.12 (the pair for $\gamma = (1, \sqrt{2})$).** Let $r = 2$ and $\gamma = (1, \sqrt{2})$. Write $(1 + \sqrt{2})^j = P_j + Q_j\sqrt{2}$ with $P_j, Q_j \in \mathbb{N}$. Then $(1 - \sqrt{2})^j = P_j - Q_j\sqrt{2}$ and $(\sqrt{2} - 1)^j = (-1)^j(P_j - Q_j\sqrt{2})$. Let
$$\alpha_j = \big(1 - (-1)^jP_j,\ (-1)^jQ_j\big), \qquad w_j = \alpha_j \cdot \gamma = 1 - (\sqrt{2} - 1)^j.$$
Since $0 < \sqrt{2} - 1 < 1$, the $w_j$ increase strictly to $\Lambda = 1$, and $w_1 = 2 - \sqrt{2} > 0$. The first values are

| $j$ | $(P_j, Q_j)$ | $\alpha_j$ | $w_j$ | $w_j$ (approximately) |
|---|---|---|---|---|
| 1 | $(1, 1)$ | $(2, -1)$ | $2 - \sqrt{2}$ | $0.58579$ |
| 2 | $(3, 2)$ | $(-2, 2)$ | $2\sqrt{2} - 2$ | $0.82843$ |
| 3 | $(7, 5)$ | $(8, -5)$ | $8 - 5\sqrt{2}$ | $0.92893$ |
| 4 | $(17, 12)$ | $(-16, 12)$ | $12\sqrt{2} - 16$ | $0.97056$ |

So $\psi_1 = x_1^2/x_2$ and $\psi_2 = x_1^2/x_2 + x_2^2/x_1^2$. Theorem 11.15.7 gives $F = k(x_1, x_2, z) \in \mathcal{C}(3, k)$ with $s = 1$, $\Gamma_F = \mathbb{Z} + \mathbb{Z}\sqrt{2}$ and $\nu(z - \psi_N) = w_{N+1}$. The first values are
$$\nu(z) = 2 - \sqrt{2}, \qquad \nu(z - x_1^2/x_2) = 2\sqrt{2} - 2, \qquad \nu(x_2z - x_1^2) = 3\sqrt{2} - 2.$$
Indeed $\nu(z - \psi_1) = w_2 > w_1 = \nu(\psi_1)$ gives $\nu(z) = w_1$, and $x_2z - x_1^2 = x_2(z - \psi_1)$ has the value $\sqrt{2} + w_2$. The element $a = x_1^2x_2^{-2}(z - x_1^2/x_2)$ has the value $0$ and the residue $1$, and $\nu(a - 1) = 10 - 7\sqrt{2} \approx 0.1005$ (Exercise 2). Each element $b \in k(x_1, x_2)$ has $\nu(z - b) < 1$.

The ring $R_0 = k[x_1, x_2, z]_{(x_1, x_2, z)}$ shows the criterion at work. The elements $x_1, x_2, z$ are algebraically independent and have positive values, so the center of $\nu$ on $k[x_1, x_2, z]$ is $(x_1, x_2, z)$, and $R_0$ is regular with the parameters $x_1, x_2, z$. Let $P \in k[X_1, X_2]$ with $\nu(z - P(x)) > 2 - \sqrt{2}$. Then $\nu(P(x)) = \nu(z) = 2 - \sqrt{2}$, so $\nu_\gamma(P) = 2 - \sqrt{2}$ by Lemma 11.15.1, part 1. But $\nu_\gamma(P) = \beta_1 + \beta_2\sqrt{2}$ for some $\beta \in \mathbb{N}^2$, and $\beta_1 + \beta_2\sqrt{2} = 2 - \sqrt{2}$ forces $\beta_2 = -1$. So no such $P$ exists, and condition 2 of Theorem 11.15.2 fails for $y = z$ and $\lambda = 2 - \sqrt{2}$. The Laurent polynomial $x_1^2/x_2$ approximates $z$ better. The Laurent polynomials $\psi_N$ approximate $z$ up to values close to $1$, but no element of $k(x_1, x_2)$ reaches $1$.

This statement is not in Lean.

**Example 11.15.13 (the criterion depends on the parameters).** Let $(F, \nu)$ be the rational arc pair of Example 11.14.18, with $\gamma = (1, \sqrt{2})$, the arc $\varphi = Y^2 + X^3 + X^6g(X)$ and $\nu(z) = 2\sqrt{2}$. It has the arc chart $k[x, y, z]_{(x, y, z)}$. Let $y' = z + x^2/y$. The image of $y'$ is $\varphi + X^2Y^{-1}$, so $\nu(y') = 2 - \sqrt{2} > 0$. We have $F = k(x, y, y')$, so $x, y, y'$ are algebraically independent, and the center of $\nu$ on $k[x, y, y']$ is $(x, y, y')$. So $R_2 = k[x, y, y']_{(x, y, y')}$ is regular with the parameters $x, y, y'$, and the values of $x$ and $y$ are linearly independent over $\mathbb{Q}$. Let $P \in k[X, Y]$. Then
$$\nu(y' - P(x, y)) = \nu_\gamma(Y\varphi + X^2 - YP) - \sqrt{2}.$$
The series $Y\varphi$ and $YP$ have only exponents with a positive power of $Y$, so the coefficient of $X^2Y^0$ in $Y\varphi + X^2 - YP$ is $1$. So $\nu_\gamma(Y\varphi + X^2 - YP) \le 2$ and $\nu(y' - P(x, y)) \le 2 - \sqrt{2}$. By Theorem 11.15.2, $R_2$ with the parameters $(x, y; y')$ is not an arc chart. Still $k(x, y)$ is dense in $F$ (Corollary 11.15.4, part 2): the Laurent polynomial $x^2/y$ gives $\nu(y' - x^2/y) = \nu(z) = 2\sqrt{2}$, and $\nu(y' - x^2/y - y^2) = 3$. So condition 2 of Theorem 11.15.2 is a property of the ring and the parameters, not of the field.

This statement is not in Lean.

### Exercises

1. In Example 11.15.12, check the table, and prove $w_j = 1 - (\sqrt{2} - 1)^j$ for each $j$. Hint: $(\sqrt{2} - 1)^j = (-1)^j(P_j - Q_j\sqrt{2})$.
2. In Example 11.15.12, let $a = x_1^2x_2^{-2}(z - x_1^2/x_2)$. Show that $\nu(a) = 0$, that the residue of $a$ is $1$, and that $\nu(a - 1) = 10 - 7\sqrt{2}$. Hint: $a - 1 = (z - \psi_2)/x^{\alpha_2}$.
3. Let $(F, \nu)$ be a pair of Theorem 11.15.7, and let $q$ be a power of $p$. Show that $(F^q, \nu) \in \mathcal{C}(r + 1, k)$ with $s = 1$, and that it has no arc chart. Hint: apply Lemma 11.15.5 in $F^q$ to the elements $x_i^q$ and $z^q$.
4. Let $(L, \nu)$ be a valued field over $k$ with $\nu(L^\times) = \mathbb{Z}\gamma_1$. Show that the hypotheses of Lemma 11.15.5 never hold in $L$. Compare with Theorem 11.14.12 and Proposition 2.7.9, part 3. Hint: a bounded interval contains only finitely many multiples of $\gamma_1$.

### What this section does not prove

- It does not decide whether a pair in the complete case with $s \ge 1$ and $\Gamma \cong \mathbb{Z}^r$, $r \ge 2$, has an arc chart (Problem 11.15.10). Section 11.16 decides it: Theorem 11.16.10 gives such a pair with $s = 1$ and no arc chart.
- It does not prove $\mathrm{MJ}(F, \nu)$ for the pairs of Theorem 11.15.7 (Problem 11.15.11). It does not show that $\mathrm{MJ}$ fails for any pair. It shows only that the method of Section 11.14 does not reach these pairs.
- It does not prove $\mathrm{MJ}(3, k)$. The pairs of $\mathcal{C}(3, k)$ with $s = 1$ stay open (Problem 11.13.13), and Corollary 11.15.8 shows that arc charts do not cover all of them.
- It does not prove $\mathrm{MJ}(F, \nu)$ for a rational arc pair with $r \ge 2$ and $s \ge 1$. It proves $\mathrm{MJ}$ only for the subfields of Proposition 11.15.9. Problem 11.14.16 stays open.
- It builds pairs without an arc chart only with $s = 1$. Each pair of $\mathcal{C}(n', k)$ that contains a pair of Theorem 11.15.7 has no arc chart, but we do not construct such pairs with $s \ge 2$ here.
- It shows that a pair $(F, \nu)$ of Theorem 11.15.7 and its subfields $F^q$ have no arc chart (Theorem 11.15.7, part 3, and Exercise 3). It does not decide this for the other subfields of finite index of $F$. Corollary 11.15.8 does not need them, because part 2 of Corollary 11.14.11 asks for an arc chart on each subfield of finite index, $M = F$ included.
- It gives no new case of local uniformization or of Target T7.
- It does not prove the theorem of Kaplansky [Kap42], the generalized stability theorem [Kuh10], the facts of [Kuh-book] on completions and henselizations, the structure theorem of Cohen or the intersection theorem of Krull. It uses them.

### Status

- Lemma 11.15.1 and Lemma 11.15.3 are proved here in full. They are elementary, and we do not claim that they are new. Lemma 11.15.3, part 1, is Volume 5, Lemma 4.5.1.
- Theorem 11.15.2, Corollary 11.15.4, Lemma 11.15.5, Proposition 11.15.6, Theorem 11.15.7, Corollary 11.15.8 and Proposition 11.15.9 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof.
- Proposition 11.15.6 and Theorem 11.15.7 rest on Volume 5, Lemma 4.5.1 and Corollary 4.5.6, and so on [Kuh10, Theorem 1.1], [Kap42, Theorem 3] and [Kuh-book]. Theorem 11.15.7 also rests on [Kap42, Theorem 2] through Volume 5, Theorem 4.5.3, part 1.
- Corollary 11.15.8 shows that the statement of Problem 11.14.15 is false. Problem 11.15.10 is its corrected form.
- Problem 11.15.10 is answered in the negative in this handbook by Theorem 11.16.10. Problem 11.15.11 is open in this handbook.
- Examples 11.15.12 and 11.15.13 are elementary computations, checked by hand.
- A referee check of this section read each proof, both examples and the solutions of the exercises again. It checked that the pair of Theorem 11.15.7 has the value group $\bigoplus_i\mathbb{Z}\gamma_i$ and no larger group, because $K(z)/K$ is immediate, and that "no arc chart" holds for each model and each choice of parameters, because each arc chart gives a valued embedding (Corollary 11.15.4). It found no error in the statements. It made two small changes: the proof of Proposition 11.15.9 now cites Corollary 11.14.11, part 1, for $\mathrm{MJ}$ on the subfield $M$, and the solution to Exercise 4 no longer calls Proposition 2.7.9, part 3, a consequence of Theorem 11.14.12, because the proof of Theorem 11.14.12 uses that statement through Proposition 11.9.2. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. Definition 3.45.4 of a dense subfield is in Lean as `Singularity.DenseSubfield`.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 2, the immediate transcendental extension for a pseudo Cauchy sequence of transcendental type, through Volume 5, Theorem 4.5.3, part 1, in Theorem 11.15.7. Theorem 3, through Volume 5, Corollary 4.5.6, in Proposition 11.15.6 and Theorem 11.15.7.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Volume 5, Corollary 4.5.6, for the algebraic maximality of the henselization of a field with a monomial valuation. Volume 5, Theorem 4.5.24 gives a second proof of the algebraic maximality that does not use [Kuh10].
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a complete field of rank one is henselian, the universal property of the henselization, and the value group and the residue field of the completion, in Proposition 11.15.6 and through Volume 5, Lemma 4.5.1.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Mentioned: Theorem 1.5, the complete case, through Theorem 2.7.7. Corollary 11.15.4 shows that an arc chart puts the pair in the complete case.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 29, the structure theorem of Cohen, and Section 8, the intersection theorem of Krull, in Lemma 11.15.1.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization holds for the pairs of Corollary 11.15.8 with $n = 3$.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned with [CP08].
- The obstruction of Lemma 11.15.5 is the finite distance of Proposition 2.7.9, part 2, seen in the admissible series: the expansion of $z$ in monomials has infinitely many terms below $\Lambda$.
