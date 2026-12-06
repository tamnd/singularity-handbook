---
title: "First entries for the family at p = 2"
nodes: []
sources: [Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## First entries for the family at p = 2

Section 9.106 built a family of fields of characteristic 2 with $\tau(F) = 2$, and it reduced M($F$) for each member to one question: is $F$ in (O2)? A member lies in cell 3 if a good pair generates it, and then M($F$) holds. Corollary 9.106.20 showed that the first entry of such a pair cannot generate $E$ or $U$ over $K_0$, and item 2 of the list "What stays open" of Section 9.106 asked for first entries of the form $t_1 + \Phi(t_2)$ with $\Phi$ additive. This section tests these candidates and several more. Every candidate that we can treat fails.

The method has two halves. The first half is a test that needs only the first entry $w$. If $t_1$ or $t_2$ has algebraic type over $K_0(w)$, then no second entry at all makes a good pair with $w$, not even in the henselization $F^h$ (Proposition 9.108.2). The second half computes the type of $t_2$ over $K_0(w)$. A lower bound for $\operatorname{dist}(t_2, K_0(w)^{ac})$ comes from the Newton polygon, exactly as in Proposition 9.106.10 (Lemma 9.108.7). An upper bound for $\operatorname{dist}(t_2, K_0(w))$ comes from the residue argument of Theorem 9.106.17: at the level of $y_M$, the element $t_2$ has a residue that the elements of $K_0^{ac}(w)$ cannot reach. When the upper bound is less than the lower bound, $t_2$ has algebraic type over $K_0(w)$, and $w$ fails.

The main results are these. Every first entry $w = t_1 + \Phi(t_2) + \beta$ with $\Phi$ additive over $K_0$ and $\beta \in K_0$ fails (Theorems 9.108.12 and 9.108.15, Corollary 9.108.16). In the main case the bound $\operatorname{dist}(t_2, K_0(w)) \le \nu(\rho_2) + \lambda/4$ does not depend on $\Phi$. The Frobenius forms $t_1^{2^s} + \Phi(t_2) + \beta$ fail for each $s \ge 0$ (Theorem 9.108.20), and so do the forms $L(t_1) + \Phi(t_2) + \beta$ with $L$ additive under a check of three coefficients (Theorem 9.108.19). The elements of $(E \cup U) \setminus K_0$ fail (Proposition 9.108.5), and the tower elements $y_M$ and the Newton root $z_1$ are not in $F$ at all (Proposition 9.108.6). We then reduce the search for a datum of Theorem 9.4.6 to M of a field of cell 4 with the same henselization (Proposition 9.108.21), and we list what a proof of $F \in$ (O2) would give (Corollary 9.108.23). We do not decide cell 3 against cell 4.

The section has seven parts. Part A gives the first entry test and the elements of $E$, $U$ and the tower. Part B proves the lower bound. Part C reduces a first entry to one level and treats the case where the dominant index is not $1$. Part D treats the main case with a contraction process. Part E treats the Frobenius forms. Part F reduces the datum of Theorem 9.4.6 and lists the consequences of $F \in$ (O2). Part G gives the numbers of the sample member.

### Setting

We keep the family of Definition 9.106.1 and all its notation: $p = 2$, the Hahn variable $u$, $K_0 = k(u_1, u_2)$ with $u_1 = u$ and $u_2 = u^{\sqrt2}$, the big field $\mathbb{M} = k((u^G))$, the series $t_2 = \sum_ja_ju^{\gamma_j}$, the elements $y_n$ and $s_n$ with $y_n^{2^n} = t_2 - S_n$ and $y_n = s_n + y_{n+1}^2$, the coefficients $c_n = b_nu^{\mu_n}$, the element $t_1 = \sum_nc_ny_n$, the sums $T_N$ and the tails $R_N$, the fields $U = K_0(t_2)$, $E = K_0(t_1)$ and $F = K_0(t_1, t_2)$, and the numbers $\lambda$, $\Delta = \lambda - \gamma_0$, $\nu_n$, $\delta$, $e_n = \mu_n + \lambda/2^n$ and $g_n = 2^n(\delta - \mu_n)$. Recall $t_1 = c_0t_2 + R_1$, so $R_1 = t_1 + c_0t_2 \in F$ (characteristic 2). We use these facts from Section 9.106.

- (F1) $e_n$ increases strictly, and $e_n < \nu_{n+1} < \delta$ (Lemma 9.106.2, part 1). So $g_1 = 2(\delta - \mu_1) > 2(e_1 - \mu_1) = \lambda$.
- (F2) For nonzero $P \in U^{ac}[X]$, $\nu(P(t_1)) = \nu(P(T_M))$ for all large $M$ (Lemma 9.106.16).
- (F3) $\operatorname{dist}(t_2, E^{ac}) = \delta_2 = \Sigma^* < \infty$, and the data are data of T5-R with $\tau(F) = 2$ (Theorem 9.106.11, Corollary 9.106.13).
- (F4) $\operatorname{dist}(t_1, U) = e_1$ (Theorem 9.106.6) and $\lambda_2 = \operatorname{dist}(t_2, E) = e_1 - \mu_0$ (Theorem 9.106.17).
- (F5) The Gauss valuations of Step 3 of the proof of Theorem 9.106.17. Fix a level $M \ge 1$ and put $z = y_M$. For $J > M$ let $\alpha_J \in K_0$ be the partial sum of $z$ given there, put $r_J = \gamma_J/2^M$ and $d = u^{r_J}$, and let $v_J$ be the Gauss valuation on $K_0^{ac}(Z)$ with the centre $\alpha_J$ and the radius $r_J$. Its residue field is $k(\bar Z)$, where $\bar Z$ is the residue of $(Z - \alpha_J)/d$, and $\bar Z$ is transcendental over $k$. For each nonzero $Q \in K_0^{ac}(Z)$, $\nu(Q(z)) = v_J(Q)$ for all large $J$.
- (F6) By Step 2 of the same proof, $y_n = z^{2^{M-n}} + \sigma_n$ for $n \le M$, with $\sigma_n \in K_0$. So $t_2 = z^{2^M} + \sigma_0$.

The trichotomy of Section 9.4 (the text before Lemma 9.4.1) is used many times. Let $L$ be a field with $K_0 \subseteq L \subseteq \hat F$, and let $y \in \hat F$ be transcendental over $L$. Then exactly one of the following holds: $y$ is dense over $L$; $y$ is of transcendental type over $L$ and not dense; $y$ is of algebraic type over $L$.

The letter $w$ always denotes a candidate first entry, and $\eta$ a candidate second entry. Corollary 9.106.20 wrote $(u, v)$ for a good pair; here $u$ is only the Hahn variable.

### Part A. The first entry test

A good pair is a pair of elements. We want to rule out good pairs one first entry at a time, so we need a test that does not mention the second entry.

**Definition 9.108.1 (first entries and (HGP)).** Let $w \in F^h$ be transcendental over $K_0$.

1. $w$ is the first entry of a *generating good pair* if $w \in F$ and there is $v \in F$ with $F = k(x, w, v)$ such that $(w, v)$ is a good pair in the sense of Section 9.1.
2. $w$ is the first entry of a *henselian good pair* if there is $\eta \in F^h$ such that $(w, \eta)$ is a henselian good pair for $N_2 = F^h$ in the sense of Definition 9.24.17, part 1: $\eta$ is transcendental over $K_0(w)$, $F^h = h(K_0(w, \eta))$, and $\eta$ is good over $K_0(w)$.
3. (HGP) is the statement: $F^h$ has a henselian good pair.

Here "good over $K_0(w)$" means dense or of transcendental type over $K_0(w)$. A dense element has the transcendental type (Proposition 9.2.3), so the dense case is included in Definition 9.24.17.

Status: a definition of this project from the CP1 research notes, checked by the referee report on them, with its repair that dense counts as good, which we apply.

This statement is not in Lean.

A generating good pair is a henselian good pair: if $F = k(x, w, v)$, then $F^h = h(K_0(w, v))$, and by Lemma 9.24.15 goodness over $K_0(w)$ is goodness over $h(K_0(w))$. So the statement (S') of Remark 9.106.23 implies (HGP).

**Proposition 9.108.2 (the first entry test).** Let $w \in F^h$ be transcendental over $K_0$, and put $B = K_0(w)$. Let $t \in \{t_1, t_2\}$ be transcendental over $B$ and of algebraic type over $B$. Then no $\eta \in F^h$ with $F \subseteq h(B(\eta))$ is dense over $B$ or of transcendental type over $B$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair R1, which we apply: the hypothesis is on one of $t_1, t_2$ that is transcendental over $B$. It uses Theorem 9.4.10, parts A3 and B, and the trichotomy of Section 9.4.

This statement is not in Lean.

*Proof.* Put $H = F^h$. This is a henselian field of rank one. Let $\eta \in H$ with $F \subseteq h(B(\eta))$. First, $\eta$ is transcendental over $B$. Otherwise $h(B(\eta))$ is algebraic over $B$, so it has transcendence degree $1$ over $K_0$, and it cannot contain $F$, which has transcendence degree $2$. Put $H_0 = h_H(B)$ and $L = h_H(B(\eta))$. Then $L$ is henselian and contains $F$, so $L$ contains $h(F) = H$, and $L = H$. So $t \in L$. Since $t$ is transcendental over $B$ and $H_0$ is algebraic over $B$, $t \notin H_0$.

Suppose that $\eta$ is of transcendental type over $B$ and not dense. Then Theorem 9.4.10, part A3, says that $t$ is of transcendental type over $B$ and not dense. Suppose that $\eta$ is dense over $B$. Then Theorem 9.4.10, part B, says that $t$ is dense over $B$. Since $K_0 \subseteq B$ and $t \in \hat F$, the three cases of the trichotomy are exclusive. So in both cases $t$ is not of algebraic type over $B$, a contradiction. $\square$

**Corollary 9.108.3 (what the test excludes).** Let $w$, $B$ and $t$ be as in Proposition 9.108.2.

1. If $w \in F$, then $w$ is the first entry of no generating good pair.
2. $w$ is the first entry of no henselian good pair.
3. Corollary 9.4.8, part 1, with this $B$ does not apply: no $\eta \in F^h$ with $F \subseteq h(B(\eta))$ is of transcendental type over $B$ and not dense.
4. Every $\eta \in F^h$ with $F \subseteq h(B(\eta))$ is of algebraic type over $B$.
5. Let $w' \in F^h$ with $K_0(w') = K_0(w)$. Then 1 to 4 hold for $w'$.

So if $w$ is the first entry of a generating or of a henselian good pair, then each of $t_1, t_2$ that is transcendental over $K_0(w)$ is dense or of transcendental type over $K_0(w)$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, with their repairs, which we apply: part 4 follows from the trichotomy, and not from Corollary 9.4.12, part 3; the last sentence is on those of $t_1, t_2$ that are transcendental over $K_0(w)$.

This statement is not in Lean.

*Proof.* (1) A generating good pair $(w, v)$ has $F = k(x, w, v) \subseteq h(B(v))$ and $v$ good over $B$. Take $\eta = v$ in Proposition 9.108.2. (2) A henselian good pair $(w, \eta)$ has $F \subseteq F^h = h(B(\eta))$ and $\eta$ good over $B$. (3) This is a special case of the proposition. (4) By the first step of the proof of Proposition 9.108.2, $\eta$ is transcendental over $B$. It is neither dense nor of transcendental type, so the trichotomy (with $L = B \supseteq K_0$ and $\eta \in F^h \subseteq \hat F$) says that it is of algebraic type. (5) The hypothesis and the conclusions depend only on the field $B$. The last sentence is the contrapositive of 1 and 2. $\square$

The test asks for the type of $t_1$ or of $t_2$ over a field of transcendence degree $1$ over $K_0$. The next remark says why this is the right target.

**Remark 9.108.4 ((HGP) gives M).** (HGP) implies M($F$). Indeed, the data are data of T5-R with $\tau(F) = 2$ (F3), and Corollary 9.60.7, part 1, says that a henselian good pair for $N_2 = F^h$ gives M($F$) and puts $F$ outside (O). By Lemma 9.99.3, part 3, $F$ is an NG base with $\tau = 2$ if and only if (HGP) fails. So (HGP) is a statement between (S') and M($F$): (S') implies (HGP), and (HGP) implies M($F$). Proposition 9.108.2 kills (HGP) for each first entry to which it applies.

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, with its repair R4, which we apply: the implication is Corollary 9.60.7, part 1, a refereed result of this project that is not in Lean.

This statement is not in Lean.

The first candidates are the elements of $E$ and of $U$. Corollary 9.106.20 excluded first entries $w$ with $K_0(w) = E$ or $K_0(w) = U$ for generating good pairs. The test gives more.

**Proposition 9.108.5 (subfields of $E$ and $U$).**

1. Let $w \in U \setminus K_0$. Then $t_1$ is transcendental over $K_0(w)$ and of algebraic type over $K_0(w)$.
2. Let $w \in E \setminus K_0$. Then $t_2$ is transcendental over $K_0(w)$ and of algebraic type over $K_0(w)$.

In both cases $w$ is the first entry of no generating good pair and of no henselian good pair.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It uses Theorem 9.106.6, Theorem 9.106.17, Corollary 9.106.19 and Lemma 9.6.1, part 1.

This statement is not in Lean.

*Proof.* We first record a test that we use again below.

(T) Let $B$ be a field with $K_0 \subseteq B \subseteq \hat F$, and let $t \in \{t_1, t_2\}$ be transcendental over $B$ with $\operatorname{dist}(t, B) < \operatorname{dist}(t, B^{ac})$. Then $t$ is of algebraic type over $B$.

Indeed, $\operatorname{dist}(t, B)$ is finite, so $t$ is not dense over $B$. There is $a \in B^{ac}$ with $\nu(t - a) > \operatorname{dist}(t, B)$. If $t$ were of transcendental type over $B$, Lemma 9.6.1, part 1 (in the algebraically closed field $\mathbb{M}$), would give $\nu(t - a) < \operatorname{dist}(t, B)$. So the trichotomy leaves the algebraic type.

(1) $U$ is algebraic over $K_0(w)$, because $w \notin K_0$ and $U$ has transcendence degree $1$ over $K_0$. So $K_0(w)^{ac} = U^{ac}$, and $t_1$ is transcendental over $K_0(w)$. By (F4), $\operatorname{dist}(t_1, K_0(w)) \le \operatorname{dist}(t_1, U) = e_1$. The element $T_1$ lies in $U^{1/2} \subseteq K_0(w)^{ac}$, and $\nu(t_1 - T_1) = \nu_2 > e_1$ by Lemma 9.106.2, parts 1 and 3. So $\operatorname{dist}(t_1, K_0(w)) < \operatorname{dist}(t_1, K_0(w)^{ac})$, and (T) applies.

(2) In the same way $E^{ac} = K_0(w)^{ac}$, and $t_2$ is transcendental over $K_0(w)$. By (F4) and Corollary 9.106.19, part 1, $\operatorname{dist}(t_2, K_0(w)) \le \lambda_2 < \delta_2 = \operatorname{dist}(t_2, K_0(w)^{ac})$. Again (T) applies.

The last sentence is Corollary 9.108.3, parts 1 and 2. $\square$

Two natural elements of $\mathbb{M}$ lie near $F$ but not in it. The first is $y_M$. The second is the Newton approximant of Proposition 9.106.10 for $N = 1$. For $N = 1$ the proof of that proposition gives $t_1^2 = c_0^2z^2 + c_1^2(z + S_1)$ with $S_1 = s_0$. So its element $z$ is a root of
$$G_1(X) = c_0^2X^2 + c_1^2X + t_1^2 + c_1^2s_0 \in E[X],$$
with $\nu(t_2 - z) = M_1$. We call this root $z_1$.

**Proposition 9.108.6 (the tower and the root $z_1$ are not in $F$).**

1. For $M \ge 1$, $y_M \notin F$. More generally, $U^{ac} \cap F = U$.
2. Put $T = t_1 + c_0s_0$ and $v = (c_0z_1 + t_1)/c_1$. Then $c_0v^2 + c_1v = T$, the polynomial $c_0X^2 + c_1X - T$ is irreducible over $E = K_0(T)$, and $[E(z_1) : E] = 2$. So $z_1 \notin F$.

So neither element is a first entry of a generating good pair. Whether $z_1$ lies in $F^h$ is open.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, with the repair R6 of the report on the first of these notes, which we apply: $z_1$ is algebraic over $E$, not over $U$, and the proof uses the quadratic over $E$.

This statement is not in Lean.

*Proof.* (1) $F = U(t_1)$ with $t_1$ transcendental over $U$. A purely transcendental extension of one variable contains no element that is algebraic over the base and not in it. So $U^{ac} \cap F = U$. Now $y_M^{2^M} = t_2 - S_M$, and the polynomial $X^{2^M} - (t_2 - S_M)$ has degree $1$ in $t_2$, with coprime coefficients in $K_0[X]$. By the Gauss lemma it is irreducible over $K_0(t_2) = U$. So $y_M \notin U$, and $y_M \in U^{ac} \setminus U$.

(2) In characteristic 2, $c_0v^2 = c_0(c_0^2z_1^2 + t_1^2)/c_1^2$. From $G_1(z_1) = 0$ we get $c_0^2z_1^2 = c_1^2z_1 + t_1^2 + c_1^2s_0$, so $c_0v^2 = c_0z_1 + c_0s_0$. Also $c_1v = c_0z_1 + t_1$. The sum is $t_1 + c_0s_0 = T$. Since $c_0s_0 \in K_0$, $E = K_0(T)$ and $T$ is transcendental over $K_0$. The polynomial $c_0X^2 + c_1X - T$ in $K_0[X, T]$ has degree $1$ in $T$, and its coefficients in $T$, namely $-1$ and $c_0X^2 + c_1X$, are coprime in $K_0[X]$. So it is irreducible in $K_0[X, T]$, and by the Gauss lemma it is irreducible in $K_0(T)[X]$. So $[E(v) : E] = 2$. Since $v$ is an affine function of $z_1$ over $E$, $E(z_1) = E(v)$. As in part 1, $E$ is relatively algebraically closed in $F = E(t_2)$, so $z_1 \notin F$. $\square$

In the sample member $\nu(t_2 - z_1) = M_1 = 2 > \lambda_2$ (Example 9.106.24). This agrees with the algebraic type of $t_2$ over $E$: $z_1$ is algebraic over $E$ and closer to $t_2$ than every element of $E$.

### Part B. A lower bound for the algebraic distance

The test of Part A needs the type of $t_2$ over $K_0(w)$. For a first entry of degree one in $t_1$ we can bound $\operatorname{dist}(t_2, K_0(w)^{ac})$ from below. The proof is the proof of Proposition 9.106.10 with $t_1$ replaced by $w$.

**Lemma 9.108.7 (a lower bound for the algebraic distance).** Let $\pi_1, \pi_2, \pi_3, \pi_4 \in K_0[X]$ with $(\pi_2\pi_3 - \pi_1\pi_4)(t_2) \ne 0$, and put
$$w = \frac{\pi_1(t_2)t_1 + \pi_2(t_2)}{\pi_3(t_2)t_1 + \pi_4(t_2)}.$$
Then $t_2$ is transcendental over $K_0(w)$, and $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \sup_{n \ge 1}g_n \ge g_1$. If also $w = t_1 + \Phi(t_2) + \beta$ with $\beta \in K_0$ and $\Phi = \sum_{m=0}^Dd_mX^{2^m}$ additive over $K_0$, and $c_0 + d_0 \ne 0$, then also $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \delta - \nu(c_0 + d_0)$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked each step. The proof is elementary, with the Newton polygon over $\mathbb{M}$ [Kuh-book].

This statement is not in Lean.

*Proof.* Since $\pi_2\pi_3 - \pi_1\pi_4 \ne 0$ at $t_2$, the map $X \mapsto (\pi_1X + \pi_2)/(\pi_3X + \pi_4)$ is a bijective Möbius map over $U$. So $w \notin U$, as $t_1 \notin U$. Then $K_0(w, t_2) = F$ has transcendence degree $2$ over $K_0$, and $t_2$ is transcendental over $K_0(w)$.

Fix $N \ge 1$. For $\zeta \in \mathbb{M}$ put $X_\zeta = t_2 + \zeta^{2^N}$. In characteristic 2, $(y_n + \zeta^{2^{N-n}})^{2^n} = X_\zeta - S_n$ for $n \le N$. Put
$$\Pi(\zeta) = \big[w\pi_3(X_\zeta) - \pi_1(X_\zeta)\big]\sum_{n \le N}c_n\big(y_n + \zeta^{2^{N-n}}\big) + w\pi_4(X_\zeta) - \pi_2(X_\zeta).$$
This is a polynomial in $\zeta$ over $\mathbb{M}$. Put $\kappa_0 = w\pi_3(t_2) - \pi_1(t_2)$ and $\kappa_1 = w\pi_4(t_2) - \pi_2(t_2)$. Then $w\pi_3(X_\zeta) - \pi_1(X_\zeta) = \kappa_0 + (\text{terms in } \zeta^{2^Nj},\ j \ge 1)$, and the same holds for $\kappa_1$. From the definition of $w$ we get $\kappa_0t_1 + \kappa_1 = 0$ and
$$\kappa_0 = \frac{(\pi_2\pi_3 - \pi_1\pi_4)(t_2)}{\pi_3(t_2)t_1 + \pi_4(t_2)} \ne 0.$$
For $1 \le n \le N$ the exponent $2^{N-n}$ is less than $2^N$, and these exponents are distinct. So the coefficient of $\zeta^{2^{N-n}}$ in $\Pi$ is $\kappa_0c_n$, of value $\nu(\kappa_0) + \mu_n$. The constant term is $\kappa_0T_N + \kappa_1 = \kappa_0(T_N - t_1) = \kappa_0R_{N+1}$, of value $\nu(\kappa_0) + \nu_{N+1}$. So $\Pi$ has positive degree and $\Pi(0) \ne 0$. By the Newton polygon, $\Pi$ has a root $\zeta_0 \in \mathbb{M}$ with
$$\nu(\zeta_0) \ge \frac{\nu_{N+1} - \mu_n}{2^{N-n}} \quad \text{for each } 1 \le n \le N.$$
Put $X = X_{\zeta_0}$ and $\chi = y_N + \zeta_0$. By (F6) with $M = N$, $y_n = y_N^{2^{N-n}} + \sigma_n$, so $y_n + \zeta_0^{2^{N-n}} = \chi^{2^{N-n}} + \sigma_n$ and $X = \chi^{2^N} + \sigma_0$. Put
$$\Pi^\flat(\Omega) = \big[w\pi_3(\Omega^{2^N} + \sigma_0) - \pi_1(\Omega^{2^N} + \sigma_0)\big]\sum_{n \le N}c_n\big(\Omega^{2^{N-n}} + \sigma_n\big) + w\pi_4(\Omega^{2^N} + \sigma_0) - \pi_2(\Omega^{2^N} + \sigma_0).$$
This polynomial has coefficients in $K_0(w)$, and $\Pi^\flat(\Omega) = \Pi(\Omega - y_N)$. So $\Pi^\flat \ne 0$ and $\Pi^\flat(\chi) = 0$. Hence $\chi$ and $X$ are algebraic over $K_0(w)$, and
$$\nu(t_2 - X) = 2^N\nu(\zeta_0) \ge 2^n(\nu_{N+1} - \mu_n).$$
Fix $n \ge 1$ and let $N \to \infty$. Then $\nu_{N+1} \to \delta$, so $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge 2^n(\delta - \mu_n) = g_n$.

In the additive case take $\pi_1 = 1$, $\pi_2 = \Phi + \beta$, $\pi_3 = 0$ and $\pi_4 = 1$. Then $\kappa_0 = 1$, and by additivity
$$\Pi(\zeta) = R_{N+1} + \sum_{n=1}^Nc_n\zeta^{2^{N-n}} + (c_0 + d_0)\zeta^{2^N} + \sum_{m=1}^Dd_m\zeta^{2^{N+m}}.$$
The coefficient of $\zeta^{2^N}$ gives a root with $2^N\nu(\zeta_0) \ge \nu_{N+1} - \nu(c_0 + d_0)$, and $N \to \infty$ gives the bound $\delta - \nu(c_0 + d_0)$. $\square$

For $w = t_1$ the lemma gives $\delta_2 \ge \sup_ng_n$ for $n \ge 1$. This agrees with $\delta_2 = \Sigma^*$ (Theorem 9.106.11).

**Corollary 9.108.8 (first entries of degree one in $t_1$).** Let $w$ be as in Lemma 9.108.7.

1. If $\operatorname{dist}(t_2, K_0(w)) < g_1$, then $t_2$ is of algebraic type over $K_0(w)$, and $w$ is the first entry of no generating good pair and of no henselian good pair.
2. So a generating or henselian good pair with first entry $w$ needs $\operatorname{dist}(t_2, K_0(w)) \ge g_1 > \lambda$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its request to give the argument through Proposition 9.108.2 and Lemma 9.6.1, which we apply.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.108.7, $\operatorname{dist}(t_2, K_0(w)) < g_1 \le \operatorname{dist}(t_2, K_0(w)^{ac})$. The test (T) of the proof of Proposition 9.108.5 gives the algebraic type, and Corollary 9.108.3 gives the rest. (2) is the contrapositive of 1, with $g_1 > \lambda$ from (F1). $\square$

### Part C. Additive first entries: one level and the dominant index

From now on until Part E,
$$w = t_1 + \Phi(t_2) + \beta, \qquad \Phi = \sum_{m=0}^Dd_mX^{2^m} \in K_0[X] \text{ additive}, \qquad \beta \in K_0.$$
Then $t_2$ is transcendental over $K_0(w)$, and $F = K_0(w, t_2)$. The element $R_1 + \beta$ is the case $\Phi = c_0X$. We put
$$\tilde c_n = c_n \ (n \ge 1), \qquad \tilde c_0 = c_0 + d_0, \qquad \tilde c_{-m} = d_m \ (1 \le m \le D),$$
and for each $n \le M$ with $\tilde c_n \ne 0$ the affine function $\ell_n(\gamma) = \nu(\tilde c_n) + \gamma/2^n$. So $\ell_n(\lambda) = e_n$ for $n \ge 1$.

At a level $M \ge 1$ put $z = y_M$. By (F6), $\Phi(t_2) = \sum_md_mz^{2^{M+m}} + \Phi(\sigma_0)$, so
$$T_M + \Phi(t_2) + \beta = W(z), \qquad W(Z) = \sum_{n=-D}^M\tilde c_nZ^{2^{M-n}} + \kappa, \qquad \kappa \in K_0.$$
The polynomial $W - \kappa$ is additive. For an additive $G \in K_0^{ac}[Z]$ we put $\hat G = G - G(\alpha_J)$. In characteristic 2, $\hat G$ is $G$ applied to $Z - \alpha_J$. So a term $r(Z - \alpha_J)^{2^i}$ of $\hat G$ has $v_J$-value $\nu(r) + 2^ir_J$, and $v_J(\hat G)$ is the least of these values, since the monomials in $Z - \alpha_J$ are distinct. In particular the term $\tilde c_n(Z - \alpha_J)^{2^{M-n}}$ of $\hat W$ has the value $\ell_n(\gamma_J)$.

**Lemma 9.108.9 (reduction to one level).** Let $a \in K_0^{ac}(w)$, and write $a = g(w)/h(w)$ with $g, h \in K_0^{ac}[X]$. For all large $M$ the following holds. Put $a_M(Z) = g(W(Z))/h(W(Z))$. Then $h(W(Z)) \ne 0$, and
$$\nu(t_2 - a) = v_J\big(Z^{2^M} + \sigma_0 - a_M(Z)\big) \quad \text{for all large } J.$$

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct. It is Steps 1 to 3 of the proof of Theorem 9.106.17 with $T_M$ replaced by $W(z)$.

This statement is not in Lean.

*Proof.* Put $c = \Phi(t_2) + \beta \in U$, so $w = t_1 + c$. Put $P_1(Y) = h(Y + c)$ and $P_2(Y) = t_2h(Y + c) - g(Y + c)$ in $U^{ac}[Y]$. Then $P_1 \ne 0$. Also $P_2 \ne 0$: otherwise $t_2h(X) = g(X)$ in $U^{ac}[X]$, since $Y \mapsto Y + c$ is an automorphism, and $t_2 = g_i/h_i \in K_0^{ac}$ for a coefficient $h_i \ne 0$, against Lemma 9.106.2, part 4. By (F2), for all large $M$ we have $\nu(P_i(t_1)) = \nu(P_i(T_M))$ for $i = 1, 2$. Fix such an $M$. Then $h(T_M + c) \ne 0$, and $t_2 - a = P_2(t_1)/P_1(t_1)$ has the value of $P_2(T_M)/P_1(T_M) = t_2 - g(W(z))/h(W(z))$. By (F6) this is $Q(z)$ with $Q = Z^{2^M} + \sigma_0 - a_M(Z) \in K_0^{ac}(Z)$, and $Q \ne 0$. By (F5), $\nu(Q(z)) = v_J(Q)$ for all large $J$. $\square$

Now we find the term of $\hat W$ of least value. For $n \ge 2$ and $\gamma < \lambda$,
$$\ell_n(\gamma) - \ell_1(\gamma) = (e_n - e_1) + (\lambda - \gamma)\Big(\frac12 - \frac1{2^n}\Big) > 0, \qquad \ell_{n+1}(\gamma) - \ell_n(\gamma) = (e_{n+1} - e_n) + \frac{\lambda - \gamma}{2^{n+1}} > 0, \qquad (1)$$
by (F1). Among $n \le 1$ there are finitely many affine functions $\ell_n$, with distinct slopes $2^{-n}$.

**Definition 9.108.10 (the dominant index).** The *dominant index* $n^* = n^*(w)$ is the least $n \le 1$ with $\tilde c_n \ne 0$ that minimizes $\ell_n(\lambda)$. So $n^* \le 1$, and $n^* = 1$ if and only if $\ell_n(\lambda) > e_1$ for each $n \le 0$ with $\tilde c_n \ne 0$.

Status: a definition of this project from the CP1 research notes, checked by the referee report on them.

This statement is not in Lean.

For $w = t_1 + \gamma t_2 + \beta$ with $\gamma \in K_0$ we have $\tilde c_0 = c_0 + \gamma$, and $n^* \le 0$ if and only if $\nu(c_0 + \gamma) + \lambda \le \mu_1 + \lambda/2$, that is, $\nu(c_0 + \gamma) \le \mu_1 - \lambda/2$. For $w = t_1$ we get $n^* = 0$, since $e_0 < e_1$. For $w = R_1 + \beta$ we get $\tilde c_0 = 0$, $D = 0$ and $n^* = 1$.

**Lemma 9.108.11 (the residue lemma).** Fix $M \ge 1$, and put $N = 2^{M - n^*}$. For all large $J$:

1. $\tilde c_{n^*}(Z - \alpha_J)^{2^{M-n^*}}$ is the unique term of least value of $\hat W$, so $v_J(\hat W) = \ell_{n^*}(\gamma_J)$, and the residue of $\hat W/(\tilde c_{n^*}d^N)$ is $\bar Z^N$.
2. Every nonzero $\psi \in K_0^{ac}(W)$ is $\psi = e\psi_0$ with $e \in K_0^{ac}$, $v_J(\psi_0) = 0$, and the residue of $\psi_0$ in $k(\bar Z^N)$.
3. Let $\xi \in K_0^{ac}(Z)$ be nonzero, and let $e \in K_0^{ac}$ have $\nu(e) = v_J(\xi)$. If the residue of $\xi/e$ is not in $k(\bar Z^N)$, then $v_J(\xi + \psi) \le v_J(\xi)$ for every $\psi \in K_0^{ac}(W)$.
4. Let $G = \sum_ir_iZ^{2^i} \in K_0^{ac}[Z]$ be additive and nonzero, and assume that the least value of the terms of $\hat G$ is attained only at exponents $2^i < N$. Then $v_J(\hat G + \psi) \le v_J(\hat G)$ for every $\psi \in K_0^{ac}(W)$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, which found it correct. Part 2 is Step 4 of the proof of Theorem 9.106.17 for $W$, and part 4 is the residue lemma of the second of these notes.

This statement is not in Lean.

*Proof.* (1) For $n \ge 2$, (1) gives $\ell_n(\gamma_J) > \ell_1(\gamma_J)$ for every $J$, since $\gamma_J < \lambda$. Among the indices $n \le 1$ with $\tilde c_n \ne 0$, let $I$ be the set of those that minimize $\ell_n(\lambda)$. For $\gamma < \lambda$ near $\lambda$, the function with the largest slope decreases fastest, so $\ell_{n^*}(\gamma) < \ell_n(\gamma)$ for the other $n \in I$, and by continuity also for $n \notin I$. As $\gamma_J \to \lambda$, this holds at $\gamma_J$ for $J$ large. Also $\ell_{n^*}(\gamma_J) \le \ell_1(\gamma_J) < \ell_n(\gamma_J)$ for $n \ge 2$. So the term $n^*$ is the unique term of least value. Its residue after division by $\tilde c_{n^*}d^N$ is $\bar Z^N$, since $(Z - \alpha_J)/d$ has the residue $\bar Z$.

(2) Put $W' = \hat W/(\tilde c_{n^*}d^N)$. Then $K_0^{ac}(W) = K_0^{ac}(W')$, $v_J(W') = 0$, and the residue of $W'$ is $\bar Z^N$, which is transcendental over $k$. Let $\sum_ie_iW'^i$ be a nonzero polynomial with $e_i \in K_0^{ac}$, and let $\nu(e_{i_0}) = \min_i\nu(e_i)$. The residue of $\sum_i(e_i/e_{i_0})W'^i$ is $\sum_i\overline{e_i/e_{i_0}}\,\bar Z^{Ni} \ne 0$. So this polynomial has the value $\nu(e_{i_0})$ and, after division by $e_{i_0}$, a residue in $k[\bar Z^N]$. A quotient of two such elements gives the claim.

(3) If $\psi = 0$ or $v_J(\psi) \ne v_J(\xi)$, the claim is clear. Let $v_J(\psi) = v_J(\xi)$. By part 2, the residue of $\psi/e$ lies in $k(\bar Z^N)$. The residue of $(\xi + \psi)/e$ is the sum of the two residues, and it is not $0$, since the first is not in $k(\bar Z^N)$. So $v_J(\xi + \psi) = v_J(\xi)$.

(4) Let $\rho_0$ be the least value of the terms of $\hat G$, attained at a set $I'$ of exponents $2^i < N$. Take $e \in K_0^{ac}$ with $\nu(e) = \rho_0$; the value group of $K_0^{ac}$ is $G$, which contains $\rho_0$. Then $v_J(\hat G) = \rho_0$, and the residue of $\hat G/e$ is $\sum_{i \in I'}\kappa_i\bar Z^{2^i}$ with $\kappa_i \in k^\times$. This is a nonzero polynomial in $\bar Z$ whose exponents are less than $N$. It is not in $k(\bar Z^N)$: the ring $k[\bar Z]$ is integral over the polynomial ring $k[\bar Z^N]$, which is integrally closed, so $k(\bar Z^N) \cap k[\bar Z] = k[\bar Z^N]$. Part 3 gives the claim. $\square$

The case $n^* \le 0$ is now short. The dominant term of $W$ lies at the level $n^* \le 0$, so the residue field of $K_0^{ac}(W)$ is at most $k(\bar Z^{2^M})$, and the tail $y_1$ of $t_2$ stays outside it.

**Theorem 9.108.12 (first entries with $n^* \le 0$).** Let $w = t_1 + \Phi(t_2) + \beta$ as above, with $n^*(w) \le 0$, and let $a \in K_0^{ac}(w)$.

1. If $n^* < 0$, then $\nu(t_2 - a) < \lambda$.
2. If $n^* = 0$, then $\nu(t_2 - a) < e_1 - \nu(\tilde c_0)$.

Also $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge g_1 > \lambda$, and $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \delta - \nu(\tilde c_0) > e_1 - \nu(\tilde c_0)$ if $\tilde c_0 \ne 0$. So $t_2$ has algebraic type over $K_0(w)$, and $w$ is the first entry of no generating good pair and of no henselian good pair.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair R3, which we apply: the case of a dominant term of higher degree is the case $n^* < 0$. The proof is elementary, with the facts on Gauss valuations [Kuh-book].

This statement is not in Lean.

*Proof.* Fix $M$ as in Lemma 9.108.9, and then $J$ large for Lemmas 9.108.9 and 9.108.11. Put $Y = Z^{2^M}$, so $\hat Y = (Z - \alpha_J)^{2^M}$ has the value $\gamma_J$ and the residue $\bar Z^{2^M}$ after division by $d^{2^M}$.

(1) Here $N = 2^{M - n^*}$ is a proper multiple of $2^M$. Write $Z^{2^M} + \sigma_0 - a_M = \hat Y + \psi$ with $\psi = \alpha_J^{2^M} + \sigma_0 - a_M \in K_0^{ac}(W)$. Since $2^M < N$, Lemma 9.108.11, part 4, with $G = Y$, gives $v_J(\hat Y + \psi) \le \gamma_J$. By Lemma 9.108.9, $\nu(t_2 - a) \le \gamma_J < \lambda$.

(2) Here $\tilde c_0 \ne 0$ and $N = 2^M$. Put $\vartheta_m = \tilde c_{-m}/\tilde c_0$ for $1 \le m \le D$, $B_1 = \sum_{n=1}^Mc_nZ^{2^{M-n}}$ and $q_0 = (W - \kappa)/\tilde c_0$. Then
$$q_0 = Y + \sum_{m \ge 1}\vartheta_mY^{2^m} + B_1/\tilde c_0.$$
Define $q_{i+1} = q_0 + \sum_m\vartheta_mq_i^{2^m}$, and put $D_i = Y + q_i + B_1/\tilde c_0$. All $q_i$ lie in $K_0[W]$. In characteristic 2, $D_0 = \sum_m\vartheta_mY^{2^m}$, and
$$D_{i+1} = (Y + q_0 + B_1/\tilde c_0) + \sum_m\vartheta_mq_i^{2^m} = \sum_m\vartheta_m(Y + q_i)^{2^m} = \sum_m\vartheta_m\big(D_i + B_1/\tilde c_0\big)^{2^m}.$$
All these polynomials are additive, so the same identities hold for $\hat D_i$, $\hat Y$ and $\hat B_1$. Put $\theta_J = \mu_1 - \nu(\tilde c_0) + \gamma_J/2$. By Step 5 of the proof of Theorem 9.106.17, $v_J(\hat B_1/\tilde c_0) = \theta_J$, and the residue of $\hat B_1/(c_1d^{2^{M-1}})$ is $\bar Z^{2^{M-1}}$. The dominance of $n^* = 0$ at $\gamma_J$ (Lemma 9.108.11, part 1) says $\ell_{-m}(\gamma_J) > \ell_0(\gamma_J)$ and $\ell_1(\gamma_J) > \ell_0(\gamma_J)$, that is,
$$\varepsilon_0 := \min_m\big(\nu(\vartheta_m) + (2^m - 1)\gamma_J\big) > 0, \qquad \theta_J > \gamma_J.$$
For $x \ge \gamma_J$ we get $\nu(\vartheta_m) + 2^mx \ge x + \varepsilon_0$. By induction, $v_J(\hat D_i) \ge \min(\gamma_J + (i + 1)\varepsilon_0, \theta_J + \varepsilon_0)$: for $i = 0$ this is the bound with $x = \gamma_J$, and the step uses $x = v_J(\hat D_i + \hat B_1/\tilde c_0) \ge \min(v_J(\hat D_i), \theta_J) \ge \gamma_J$. So $v_J(\hat D_i) > \theta_J$ for $i$ large. Fix such an $i$. Since $Y = q_i + B_1/\tilde c_0 + D_i$,
$$Z^{2^M} + \sigma_0 - a_M = \hat B_1/\tilde c_0 + \hat D_i + \psi, \qquad \psi = q_i + \sigma_0 - a_M + B_1(\alpha_J)/\tilde c_0 + D_i(\alpha_J) \in K_0^{ac}(W).$$
The element $\xi = \hat B_1/\tilde c_0 + \hat D_i$ has the value $\theta_J$, and its residue after division by $c_1d^{2^{M-1}}/\tilde c_0$ is $\bar Z^{2^{M-1}}$, which is not in $k(\bar Z^{2^M})$. Lemma 9.108.11, part 3, gives $v_J(\xi + \psi) \le \theta_J$. So $\nu(t_2 - a) \le \theta_J < \mu_1 - \nu(\tilde c_0) + \lambda/2 = e_1 - \nu(\tilde c_0)$.

The lower bounds are Lemma 9.108.7, with $g_1 > \lambda$ and $\delta > \nu_2 > e_1$ from (F1). In both cases $\operatorname{dist}(t_2, K_0(w)) < \operatorname{dist}(t_2, K_0(w)^{ac})$, and the test (T) of the proof of Proposition 9.108.5 and Corollary 9.108.3 give the rest. $\square$

For $\Phi = 0$ this is Theorem 9.106.17 again: $n^* = 0$, $\tilde c_0 = c_0$, and the bound is $e_1 - \mu_0 = \lambda_2$.

### Part D. The main case $n^* = 1$

Now the level 1 term $c_1Z^{2^{M-1}}$ dominates $W$, and the residue field of $K_0^{ac}(W)$ is $k(\bar Z^{2^{M-1}})$. The residue $\bar Z^{2^{M-1}}$ of the tail $y_1$ now lies in it, and the obstruction of Theorem 9.108.12 is gone. We must go one level lower. We first treat the simplest case, where the computation is an identity.

**Theorem 9.108.13 (the first entry $R_1 + \beta$).** Let $w = R_1 + \beta = t_1 + c_0t_2 + \beta$ with $\beta \in K_0$, and put
$$\rho_m = \frac{c_2^2c_m + c_1c_{m+1}^2}{c_1^3} \ (m \ge 2), \qquad \rho_2 = \frac{c_2^3 + c_1c_3^2}{c_1^3}.$$
Then $\nu(\rho_2) = \min(3\mu_2, \mu_1 + 2\mu_3) - 3\mu_1$, and
$$\operatorname{dist}(t_2, K_0(w)) \le \nu(\rho_2) + \frac\lambda4 \le 2e_3 - 2\mu_1 < g_1 \le \operatorname{dist}(t_2, K_0(w)^{ac}).$$
So $t_2$ has algebraic type over $K_0(w)$, and $w$ is the first entry of no generating good pair and of no henselian good pair.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked the identity in characteristic 2 and found the theorem correct.

This statement is not in Lean.

*Proof.* Here $\tilde c_0 = 0$, $D = 0$ and $n^* = 1$. Let $a \in K_0^{ac}(w)$, and fix $M \ge 3$ as in Lemma 9.108.9. Put $\xi = Z^{2^{M-1}}$, $B_1 = \sum_{n=1}^Mc_nZ^{2^{M-n}} = c_1\xi + S$ with $S = \sum_{n=2}^Mc_nZ^{2^{M-n}}$. Then $W = B_1 + \kappa$. In characteristic 2, $Y = \xi^2 = (B_1 + S)^2/c_1^2 = (B_1^2 + S^2)/c_1^2$, and
$$S^2 = c_2^2\xi + \sum_{m=2}^{M-1}c_{m+1}^2Z^{2^{M-m}}, \qquad c_2^2\xi = \frac{c_2^2(B_1 + S)}{c_1}.$$
Substitute and collect the terms of $S$. With $c_{M+1} := 0$ in the last coefficient,
$$Y = \frac{B_1^2}{c_1^2} + \frac{c_2^2B_1}{c_1^3} + \rho(Z), \qquad \rho(Z) = \sum_{m=2}^M\rho_mZ^{2^{M-m}}.$$
So $Z^{2^M} + \sigma_0 - a_M = \hat\rho + \psi$ with $\psi \in K_0^{ac}(W)$, because $B_1 = W - \kappa$. The polynomial $\rho$ is additive, and its exponents are at most $2^{M-2} < 2^{M-1} = N$. The coefficient $\rho_2$ is not $0$: $c_2^3$ and $c_1c_3^2$ are monomials with the coefficients $b_2^3$ and $b_1b_3^2$, which are different monomials in the algebraically independent $b_j$. For the same reason $\nu(\rho_2)$ is the least of the two values, even when they are equal. Lemma 9.108.11, part 4, gives $v_J(\hat\rho + \psi) \le v_J(\hat\rho) \le \nu(\rho_2) + 2^{M-2}r_J = \nu(\rho_2) + \gamma_J/4$. By Lemma 9.108.9, $\nu(t_2 - a) \le \nu(\rho_2) + \gamma_J/4 < \nu(\rho_2) + \lambda/4$.

Next, $\nu(\rho_2) \le 2\mu_3 - 2\mu_1$, so $\nu(\rho_2) + \lambda/4 \le 2(\mu_3 + \lambda/8) - 2\mu_1 = 2e_3 - 2\mu_1$. By (F1), $e_3 < \nu_4 < \delta$, so $2e_3 - 2\mu_1 < 2\delta - 2\mu_1 = g_1$. Lemma 9.108.7 gives the last inequality, and Corollary 9.108.8, part 1, gives the rest. $\square$

For a general additive $\Phi$ with $n^* = 1$ there is no closed identity. We replace it by a process that removes, step by step, the terms of nonnegative height, and we keep track of the values by costs.

Fix $M \ge 3$ and write $\xi = Z^{2^{M-1}}$. We say that the monomial $Z^{2^{M-1+h}}$, that is $\xi^{2^h}$, has *height* $h$. So $Y = Z^{2^M}$ has height $1$, and the term of level $n$ of $W$ has height $1 - n$. Write
$$W - \kappa = c_1\xi + V, \qquad V = \sum_{n=2}^Mc_nZ^{2^{M-n}} + \sum_{m=0}^D\tilde c_{-m}Z^{2^{M+m}}.$$
A term $r\xi^{2^h}$ of an additive $\hat G$ has the value $\operatorname{tv}(r, h) = \nu(r) + 2^h\gamma_J/2$. The terms of $V$ of level $n$ have the values $\ell_n(\gamma_J)$. For $n \ne 1$ with $\tilde c_n \ne 0$ we put
$$\varepsilon_n = \ell_n(\gamma_J) - \ell_1(\gamma_J), \qquad \varepsilon_{\min} = \min_n\varepsilon_n.$$
Since $n^* = 1$, $\ell_n(\lambda) > e_1$ for $n \le 0$, so for $J$ large $\varepsilon_n > 0$ for the finitely many $n \le 0$. By (1), $0 < \varepsilon_2 < \varepsilon_3 < \varepsilon_4 < \cdots$. So $\varepsilon_{\min} > 0$.

The process. Put $G_0 = Y$ and $Q_0 = 0$. Given an additive $G_k$, write $G_k = G_k^- + G_k^+$, where $G_k^-$ collects the terms of negative height and $G_k^+ = \sum_{j \ge 0}r_j\xi^{2^j}$ the terms of height at least $0$. Put
$$Q_{k+1}(X) = Q_k(X) + \sum_{j \ge 0}\frac{r_j}{c_1^{2^j}}X^{2^j}, \qquad G_{k+1} = G_k - \sum_{j \ge 0}\frac{r_j}{c_1^{2^j}}(W - \kappa)^{2^j} = G_k^- + \sum_{j \ge 0}\frac{r_j}{c_1^{2^j}}V^{2^j}.$$
The second form of $G_{k+1}$ holds because $(W - \kappa)^{2^j} = c_1^{2^j}\xi^{2^j} + V^{2^j}$ in characteristic 2. A step from a term of height $j \ge 0$ with the term of level $n$ of $V$ goes to the height $j + 1 - n$. Since $n \le M$, all heights stay at least $1 - M$, so each $G_k$ is an additive polynomial in $Z$ over $K_0$.

**Lemma 9.108.14 (the contraction).** Assume $n^*(w) = 1$, $M \ge 3$ and $J$ large as above.

1. $G_k = Y - Q_k(W - \kappa)$ for each $k$, with $Q_k \in K_0[X]$.
2. A step from a term $r\xi^{2^j}$ ($j \ge 0$) with the term of level $n$ of $V$ raises the value by $2^j\varepsilon_n$. So $v_J(\hat G_k^+) \ge \gamma_J + k\varepsilon_{\min}$, which tends to $\infty$ with $k$.
3. For $k \ge 2$, the coefficient of $\xi^{1/2}$ (height $-1$) in $G_k$ is $\rho_2$ plus a sum of terms of value greater than $\nu(\rho_2)$. So the term of height $-1$ of $\hat G_k$ has the value $\nu(\rho_2) + \gamma_J/4$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked the identity of the process, the costs and the count of the chains, and found it correct.

This statement is not in Lean.

*Proof.* (1) By induction: $G_{k+1} = Y - Q_k(W - \kappa) - (Q_{k+1} - Q_k)(W - \kappa) = Y - Q_{k+1}(W - \kappa)$.

(2) The new term is $(r/c_1^{2^j})q^{2^j}\xi^{2^{j+i}}$ for the term $q\xi^{2^i}$ of $V$ of level $n$. Its value is
$$\nu(r) - 2^j\mu_1 + 2^j\nu(q) + 2^{j+i}\frac{\gamma_J}2 = \operatorname{tv}(r, j) + 2^j\big(\operatorname{tv}(q, i) - \operatorname{tv}(c_1, 0)\big) = \operatorname{tv}(r, j) + 2^j\varepsilon_n.$$
Expand the process term by term. A *chain* is a sequence of heights $1 = j_0, j_1, \dots, j_\ell$ with $j_0, \dots, j_{\ell-1} \ge 0$, where each step uses one term of $V$. Its contribution is a monomial at the height $j_\ell$, of value $\gamma_J$ plus the sum of the costs $2^j\varepsilon_n$ of its steps. A chain stops when it reaches a negative height, since $G_k^-$ is kept unchanged. So $G_k$ is the sum of the contributions of the chains of length at most $k$ that end at a negative height, and of the chains of length exactly $k$ that stay at heights at least $0$. The latter make up $G_k^+$, and each of their steps costs at least $\varepsilon_{\min}$. For each $k$ there are finitely many chains.

(3) We list the chains that end at height $-1$. A step with a term $c_n$ ($n \ge 2$) lowers the height by $n - 1 \ge 1$. A step with a term $\tilde c_{-m}$ ($m \ge 0$) raises it by $m + 1 \ge 1$; we call it a $\Phi$ step.

Chains with no $\Phi$ step. From height $1$, a step by $c_n$ with $n \ge 4$ ends at a height at most $-2$. A step by $c_3$ ends at $-1$, with the contribution $c_3^2/c_1^2$ and the cost $2\varepsilon_3$. A step by $c_2$ goes to $0$. From height $0$, $c_2$ ends at $-1$, and $c_n$ with $n \ge 3$ ends at a height at most $-2$. The chain $1 \to 0 \to -1$ by $c_2, c_2$ has the contribution $(c_2^2/c_1^2)(c_2/c_1) = c_2^3/c_1^3$ and the cost $3\varepsilon_2$. The sum of the two contributions is $\rho_2$.

Chains with a $\Phi$ step. Take the last $\Phi$ step. It costs $2^j\varepsilon_{-m} > 0$ and ends at a height $j' = j + m + 1 \ge 1$. After it only steps by $c_n$ with $n \ge 2$ follow. If one step ends the chain at $-1$, it has $n = j' + 2 \ge 3$ and costs $2^{j'}\varepsilon_n \ge 2\varepsilon_3$. If two or more steps follow, the first costs at least $2^{j'}\varepsilon_2 \ge 2\varepsilon_2$, and the last starts at a height at least $0$ and costs at least $\varepsilon_2$. So the total cost is greater than $\min(2\varepsilon_3, 3\varepsilon_2)$.

Two chains that end at the same height have values that differ by the difference of the values of their coefficients. The term of height $-1$ of value $\gamma_J + \min(2\varepsilon_3, 3\varepsilon_2)$ is $\rho_2\xi^{1/2}$, and $\nu(\rho_2)$ is the least of the values of $c_3^2/c_1^2$ and $c_2^3/c_1^3$ (Theorem 9.108.13). So every other contribution at height $-1$ has a coefficient of value greater than $\nu(\rho_2)$, and the coefficient of $\xi^{1/2}$ in $G_k$ has the value $\nu(\rho_2)$. Its term in $\hat G_k$ has the value $\nu(\rho_2) + 2^{-1}\gamma_J/2 = \nu(\rho_2) + \gamma_J/4$. $\square$

**Theorem 9.108.15 (first entries with $n^* = 1$).** Let $w = t_1 + \Phi(t_2) + \beta$ with $\Phi \in K_0[X]$ additive, $\beta \in K_0$ and $n^*(w) = 1$. Equivalently, $w = R_1 + \Psi(t_2) + \beta$ with $\Psi = \Phi + c_0X$ additive and $n^*(w) = 1$. Then $\nu(t_2 - a) < \nu(\rho_2) + \lambda/4$ for every $a \in K_0^{ac}(w)$, and
$$\operatorname{dist}(t_2, K_0(w)) \le \nu(\rho_2) + \frac\lambda4 \le 2e_3 - 2\mu_1 < g_1 \le \operatorname{dist}(t_2, K_0(w)^{ac}).$$
The bound $\nu(\rho_2) + \lambda/4$ does not depend on $\Phi$. So $t_2$ has algebraic type over $K_0(w)$, and $w$ is the first entry of no generating good pair and of no henselian good pair.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which checked the proof line by line and found it correct, including the claim that the bound does not depend on $\Phi$.

This statement is not in Lean.

*Proof.* Let $a \in K_0^{ac}(w)$. Fix $M \ge 3$ as in Lemma 9.108.9, and then $J$ large for Lemmas 9.108.9, 9.108.11 and 9.108.14. By Lemma 9.108.14, part 3, for each $k \ge 2$ the polynomial $\hat G_k$ has a term of height $-1$ of value $\nu(\rho_2) + \gamma_J/4$. By part 2, for $k$ large every term of $\hat G_k^+$ has a larger value. Fix such a $k$. Then the least value of the terms of $\hat G_k$ is at most $\nu(\rho_2) + \gamma_J/4$, and it is attained only at negative heights, that is, at exponents less than $2^{M-1} = N$. By Lemma 9.108.14, part 1, $Y = G_k + Q_k(W - \kappa)$, so
$$Z^{2^M} + \sigma_0 - a_M = \hat G_k + \psi, \qquad \psi = G_k(\alpha_J) + Q_k(W - \kappa) + \sigma_0 - a_M \in K_0^{ac}(W).$$
Lemma 9.108.11, part 4, gives $v_J(\hat G_k + \psi) \le \nu(\rho_2) + \gamma_J/4$, and Lemma 9.108.9 gives $\nu(t_2 - a) \le \nu(\rho_2) + \gamma_J/4 < \nu(\rho_2) + \lambda/4$. The other inequalities are those of Theorem 9.108.13. Only $n^* = 1$ was used, and $\rho_2$ contains no coefficient of $\Phi$. Corollary 9.108.8, part 1, gives the rest. $\square$

For $\Phi = c_0X$ the process stops after two steps and gives the identity of Theorem 9.108.13.

**Corollary 9.108.16 (no additive first entry).** Let $\Phi \in K_0[X]$ be additive and $\beta \in K_0$, and let $w' \in F^h$ with $K_0(w') = K_0(t_1 + \Phi(t_2) + \beta)$. Then $t_2$ has algebraic type over $K_0(w')$, and $w'$ is the first entry of no generating good pair and of no henselian good pair. In particular this holds for $w' = R_1 + \Psi(t_2) + \beta$ with every additive $\Psi$, and for every Möbius image of $t_1 + \Phi(t_2) + \beta$ over $K_0$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them.

This statement is not in Lean.

*Proof.* $n^* \le 1$ always. Theorem 9.108.12 treats $n^* \le 0$, and Theorem 9.108.15 treats $n^* = 1$. The type depends only on the field $K_0(w')$, and Corollary 9.108.3, part 5, gives the last claim. $\square$

### Part E. Frobenius forms

The process of Part D uses only that $w$ is additive in $t_1$ and in $t_2$. So it extends to $L(t_1) + \Phi(t_2) + \beta$ with $L$ additive. The coefficients at the levels change, and we need a check on three of them.

**Lemma 9.108.17 (transfer to $L(t_1)$).** Let $L = \sum_{s=0}^S\omega_sX^{2^s}$ with $\omega_s \in K_0$ and $\omega_S \ne 0$. For $N \ge S$ put $T^L_N = L(T_N)$.

1. $T^L_N = \sum_{i=0}^Nc^L_{N,i}y_i + h(t_2) + \kappa_N$ with $\kappa_N \in K_0$, $c^L_{N,i} = \sum_{s:\, i+s \le N}\omega_sc_{i+s}^{2^s}$, and $h = \sum_{s \ge 1}\sum_{n < s}\omega_sc_n^{2^s}X^{2^{s-n}}$, an additive polynomial with no linear term. For $i \le N - S$, $c^L_{N,i} = c^L_i := \sum_s\omega_sc_{i+s}^{2^s}$.
2. $L(t_1) - T^L_N = L(R_{N+1}) \ne 0$, and $\nu(L(R_{N+1})) \ge \min_s(\nu(\omega_s) + 2^s\nu_{N+1})$, which tends to $\delta^L := \min_s(\nu(\omega_s) + 2^s\delta)$.
3. For nonzero $P \in U^{ac}[X]$, $\nu(P(L(t_1))) = \nu(P(T^L_N))$ for all large $N$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) $T_N^{2^s} = \sum_{n \le N}c_n^{2^s}y_n^{2^s}$. For $n < s$, $y_n^{2^s} = (t_2 - S_n)^{2^{s-n}} = t_2^{2^{s-n}} + S_n^{2^{s-n}}$. For $n \ge s$, iterating $y_m = s_m + y_{m+1}^2$ gives $y_{n-s} = \sum_{i<s}s_{n-s+i}^{2^i} + y_n^{2^s}$. Collect the terms, with $i = n - s$. (2) $L$ is additive, so $L(t_1) - L(T_N) = L(R_{N+1})$. This is not $0$, because $L(t_1)$ is transcendental over $U$ and $T^L_N \in U^{ac}$. The bound follows from $\nu(R_{N+1}) = \nu_{N+1}$. (3) $P(L(t_1)) = Q(t_1)$ with $Q = P \circ L \in U^{ac}[X]$ nonzero, and $Q(T_N) = P(T^L_N)$. Apply (F2). $\square$

Now let $w = L(t_1) + \Phi(t_2) + \beta$ with $\Phi = \sum_md_mX^{2^m}$ additive over $K_0$ and $\beta \in K_0$. At a level $M \ge S$, $T^L_M + \Phi(t_2) + \beta = W^L(z)$ with $W^L(Z) = \sum_n\tilde c^L_nZ^{2^{M-n}} + \kappa$, where $\tilde c^L_n = c^L_{M,n}$ for $n \ge 1$, $\tilde c^L_0 = c^L_0 + d_0$, and $\tilde c^L_{-m} = d_m + h_m$ for $m \ge 1$ ($h_m$ is the coefficient of $X^{2^m}$ in $h$). We put
$$\mu^L_n = \min_s\big(\nu(\omega_s) + 2^s\mu_{n+s}\big), \qquad e^L_n = \mu^L_n + \frac\lambda{2^n} = \min_s\big(\nu(\omega_s) + 2^se_{n+s}\big), \qquad g^L_n = 2^n(\delta^L - \mu^L_n),$$
and $\rho^L_2 = \big((c^L_2)^3 + c^L_1(c^L_3)^2\big)/(c^L_1)^3$. The dominant index $n^*(w)$ is defined from the $\tilde c^L_n$ as in Definition 9.108.10.

**Definition 9.108.18 (the condition (NC)).** The polynomial $L$ satisfies *(NC)* if $\nu(c^L_n) = \mu^L_n$ for every $n \ge 1$, and
$$\nu\big((c^L_2)^3 + c^L_1(c^L_3)^2\big) = \min\big(3\mu^L_2, \mu^L_1 + 2\mu^L_3\big).$$

Status: a definition of this project from the CP1 research notes, checked by the referee report on them. "NC" stands for "no cancellation".

This statement is not in Lean.

If $L = \omega_sX^{2^s}$ has one term, (NC) holds. Indeed $c^L_n = \omega_sc_{n+s}^{2^s}$ has the value $\nu(\omega_s) + 2^s\mu_{n+s} = \mu^L_n$, and
$$(c^L_2)^3 + c^L_1(c^L_3)^2 = \omega_s^3\big(c_{s+2}^3 + c_{s+1}c_{s+3}^2\big)^{2^s}.$$
After we take out the common nonzero factor $\omega_s^3$, the two terms in the bracket have the coefficients $b_{s+2}^3$ and $b_{s+1}b_{s+3}^2$, which are different monomials in the algebraically independent $b_j$. So there is no cancellation. Note that $\omega_s$ need not be a monomial. For several terms (NC) can fail. For example, the monomial $c_{s'+3}^{3 \cdot 2^{s'+1}}$ occurs in $(c^L_2)^3$ with the coefficient $\omega_{s'+1}^3$ and in $c^L_1(c^L_3)^2$ with the coefficient $\omega_{s'+2}\omega_{s'}^2$, and these two terms cancel when $\omega_{s'+1}^3 = \omega_{s'+2}\omega_{s'}^2$.

**Theorem 9.108.19 (additive forms under (NC)).** Let $w = L(t_1) + \Phi(t_2) + \beta$ as above, and assume (NC). Then:

1. $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \sup_{n \ge 1}g^L_n \ge g^L_1 > \lambda$, and $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \delta^L - \nu(\tilde c^L_0)$ if $\tilde c^L_0 \ne 0$.
2. $\operatorname{dist}(t_2, K_0(w)) \le \lambda$ if $n^* < 0$, $\operatorname{dist}(t_2, K_0(w)) \le e^L_1 - \nu(\tilde c^L_0)$ if $n^* = 0$, and $\operatorname{dist}(t_2, K_0(w)) \le \nu(\rho^L_2) + \lambda/4 \le 2e^L_3 - 2\mu^L_1$ if $n^* = 1$.
3. In each case the upper bound of part 2 is less than the lower bound of part 1. So $t_2$ has algebraic type over $K_0(w)$, and $w$ is the first entry of no generating good pair and of no henselian good pair.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: for one term $L = \omega_sX^{2^s}$, (NC) holds after we take out the common nonzero factor $\omega_s^3$, which need not be a monomial.

This statement is not in Lean.

*Proof.* Three facts replace the facts on $t_1$ that Parts B to D used.

(i) The inequalities. Each sequence $n \mapsto 2^se_{n+s}$ increases strictly, so $e^L_n$ increases strictly for $n \ge 1$. Take $s_0$ with $\delta^L = \nu(\omega_{s_0}) + 2^{s_0}\delta$. Then $e^L_n \le \nu(\omega_{s_0}) + 2^{s_0}e_{n+s_0} < \delta^L$ by (F1). So $g^L_1 > 2(e^L_1 - \mu^L_1) = \lambda$ and $2e^L_3 - 2\mu^L_1 < g^L_1$.

(ii) The dominance. For $n \ge 2$, $\tilde c^L_n = c^L_{M,n}$ is a partial sum of the terms of $c^L_n$, so $\nu(\tilde c^L_n) \ge \mu^L_n$. Put $f^L_n(\gamma) = \mu^L_n + \gamma/2^n$. With $e^L$ in place of $e$, the computation (1) gives $f^L_n(\gamma) > f^L_1(\gamma)$ and $f^L_{n+1}(\gamma) > f^L_n(\gamma)$ for $n \ge 2$ and $\gamma < \lambda$. For $M \ge S + 3$, the coefficients $\tilde c^L_1, \tilde c^L_2, \tilde c^L_3$ equal $c^L_1, c^L_2, c^L_3$, and by (NC) they have the values $\mu^L_1, \mu^L_2, \mu^L_3$. So the costs of the steps of level $n \ge 2$ are at least $f^L_n(\gamma_J) - f^L_1(\gamma_J)$, with equality for $n = 2, 3$, and the level 1 term is the unique term of least value among $n \ge 1$. This is all that Lemma 9.108.11 and the count of chains in Lemma 9.108.14 use.

(iii) The lower bound. Run the proof of Lemma 9.108.7 with
$$\Pi(\zeta) = L\Big(\sum_{n \le N}c_n\big(y_n + \zeta^{2^{N-n}}\big)\Big) + \Phi(X_\zeta) + \beta - w = L(R_{N+1}) + L\Big(\sum_{n \le N}c_n\zeta^{2^{N-n}}\Big) + \Phi(\zeta^{2^N}),$$
where the second form follows by additivity. The coefficient of $\zeta^{2^{N-n}}$ is $c^L_n$ for $1 \le n \le N - S$, of value $\mu^L_n$ by (NC), and the coefficient of $\zeta^{2^N}$ is $\tilde c^L_0$, since $h$ has no linear term. The constant term has value at least $\min_s(\nu(\omega_s) + 2^s\nu_{N+1})$ by Lemma 9.108.17, part 2. As before, $\Pi(\Omega - y_N)$ has coefficients in $K_0(w)$, so a root $\zeta_0$ gives $X = X_{\zeta_0}$ algebraic over $K_0(w)$ with $\nu(t_2 - X) \ge 2^n(\nu(L(R_{N+1})) - \mu^L_n)$. Let $N \to \infty$. This gives part 1.

Now part 2. Lemma 9.108.9 holds with Lemma 9.108.17, part 3, in place of (F2). If $n^* \le 0$, the proof of Theorem 9.108.12 applies word for word with the $\tilde c^L_n$: it uses only (ii), and $\mu^L_1 - \nu(\tilde c^L_0) + \gamma_J/2 < e^L_1 - \nu(\tilde c^L_0)$. If $n^* = 1$, the proof of Theorem 9.108.15 applies with $\rho^L_2$ in place of $\rho_2$. The coefficient of height $-1$ has the value $\nu(\rho^L_2) = \min(3\mu^L_2 - 3\mu^L_1, 2\mu^L_3 - 2\mu^L_1)$ by (NC), and the chains with a $\Phi$ step cost more by (ii). Then $\nu(\rho^L_2) + \lambda/4 \le 2e^L_3 - 2\mu^L_1$.

Part 3. For $n^* < 0$, $\lambda < g^L_1$. For $n^* = 0$, $e^L_1 < \delta^L$ by (i). For $n^* = 1$, $2e^L_3 - 2\mu^L_1 < g^L_1$ by (i). The test (T) and Corollary 9.108.3 give the rest. $\square$

**Theorem 9.108.20 (Frobenius forms).** Let $s \ge 0$, let $\Phi \in K_0[X]$ be additive, let $\beta \in K_0$, and put $w = t_1^{2^s} + \Phi(t_2) + \beta$. Then $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge g_{s+1}$, and $t_2$ has algebraic type over $K_0(w)$. So $w$ is the first entry of no generating good pair and of no henselian good pair. This covers $w = R_n^{2^{n-1}} + \beta$ for each $n \ge 1$, which lies in $F$.

Status: a result of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: the identity for $R_n^{2^{n-1}}$ is the computation of the proof of Proposition 9.106.18 applied to $R_n$, and we give it in full.

This statement is not in Lean.

*Proof.* Take $L = X^{2^s}$ in Theorem 9.108.19. Then (NC) holds (one term, $\omega_s = 1$), $\mu^L_n = 2^s\mu_{n+s}$ and $\delta^L = 2^s\delta$. So $g^L_n = 2^n(2^s\delta - 2^s\mu_{n+s}) = g_{n+s}$, and $g^L_1 = g_{s+1}$.

For the last claim, $R_n = t_1 + T_{n-1}$, so in characteristic 2
$$R_n^{2^{n-1}} = t_1^{2^{n-1}} + \sum_{j < n}c_j^{2^{n-1}}y_j^{2^{n-1}} = t_1^{2^{n-1}} + \sum_{j < n}c_j^{2^{n-1}}\big(t_2^{2^{n-1-j}} + S_j^{2^{n-1-j}}\big),$$
since $y_j^{2^{n-1}} = (t_2 - S_j)^{2^{n-1-j}}$ for $j \le n - 1$. This is $t_1^{2^{n-1}} + \Phi_n(t_2) + \kappa$ with $\Phi_n$ additive and $\kappa \in K_0$. This is the computation of the proof of Proposition 9.106.18, applied to $R_n$ in place of $R_1$. So $R_n^{2^{n-1}} \in F$, and $w = R_n^{2^{n-1}} + \beta$ is of the form of the theorem with $s = n - 1$. $\square$

In the main case $n^* = 1$ the upper bound of Theorem 9.108.20 is
$$B_s = \nu(\rho^L_2) + \frac\lambda4 = 2^s\min\big(3\mu_{s+2} - 3\mu_{s+1}, 2\mu_{s+3} - 2\mu_{s+1}\big) + \frac\lambda4,$$
and the theorem says $B_s < g_{s+1}$. Part G gives these numbers for the sample member.

### Part F. The datum of Theorem 9.4.6 and the class (O2)

By Theorem 9.106.22, M($F$) holds if and only if $F$ lies in cell 3 or has a datum of Theorem 9.4.6. Parts A to E remove many candidates for cell 3. We now ask what they say about a datum $(B, \eta)$ with $B = K_0(w)$.

**Proposition 9.108.21 (the reduction of a datum of Theorem 9.4.6).** Let $w \in F^h$ be transcendental over $K_0$ such that $t_1$ or $t_2$ is transcendental over $B = K_0(w)$ and of algebraic type over $B$. For example, $w$ is one of the first entries of Proposition 9.108.5 and Theorems 9.108.12, 9.108.13, 9.108.15, 9.108.19 and 9.108.20. Let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. Then:

1. $h(B(\eta)) = F^h$, $\eta$ is transcendental over $B$, and $\eta$ has algebraic type over $B$.
2. $(x, w, \eta)$ are data of T5-R for the field $B(\eta)$, and $\tau(B(\eta)) = 2$.
3. $B(\eta)$ is not in cell 1 and not in cell 2 for these data.
4. If $B(\eta)$ lies in cell 3, then (HGP) holds, and M($F$) holds.
5. $\operatorname{dist}(\eta, B^{ac}) < \infty$.

So $(B, \eta)$ is a datum of Theorem 9.4.6 if and only if M($B(\eta)$) holds, and this is M of a field with $\tau = 2$ and henselization $F^h$ that lies in cell 4 unless (HGP) holds.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, with their repairs, which we apply: cell 1 is excluded by $\tau(F) = 2$ or by Lemma 9.24.16; the data are data of T5-R; part 5 is Lemma 9.60.2; the field lies in cell 4 unless (HGP) holds; and part 1 is proved directly from Proposition 9.108.2 and the trichotomy, not with Corollary 9.4.12, part 3.

This statement is not in Lean.

*Proof.* (1) $B(\eta) \subseteq F^h$, so $h(B(\eta)) \subseteq F^h$. Also $h(B(\eta))$ contains $F$, so it contains $h(F) = F^h$. As $\operatorname{trdeg}(F/K_0) = 2$ and $\operatorname{trdeg}(B/K_0) = 1$, $\eta$ is transcendental over $B$. If $\eta$ were dense or of transcendental type over $B$, then $(w, \eta)$ would be a henselian good pair of $F^h$ (Definition 9.108.1), against Proposition 9.108.2. By the trichotomy of Section 9.4, $\eta$ has algebraic type over $B$.

(2) $B(\eta) \subseteq F^h \subseteq \hat F$, and $\hat F/K_0$ is immediate, so $K_0(w)/K_0$ and $B(\eta)/K_0(w)$ are immediate. So $(x, w, \eta)$ are data of Target T5 (Definition 9.1.1) for $B(\eta)$. Since $F \subseteq h(B(\eta))$, $F$ is algebraic over $B(\eta)$, and Lemma 9.24.16 gives $\tau(B(\eta)) = 2$, $\operatorname{dist}(w, K_0) < \infty$ and $\operatorname{dist}(\eta, K_0(w)) < \infty$. So these are data of T5-R. Remark 9.19.2 gives $\tau(B(\eta)) = 2$ again, since $h(B(\eta)) = F^h$.

(3) Cell 1 is the case $\operatorname{dist}(w, K_0) = \infty$, which part 2 excludes. Directly: if $\operatorname{dist}(w, K_0) = \infty$, then $w \in \operatorname{cl}(\emptyset)$, so $F \subseteq h(K_0(w, \eta)) \subseteq \operatorname{cl}(\eta)$, and $\tau(F) \le 1$, against (F3). Cell 2 needs $\eta$ of transcendental type over $B$, which part 1 excludes.

(4) In cell 3 a good pair $(s_1, s_2)$ generates $B(\eta)$. Then $h(K_0(s_1, s_2)) = F^h$, and by Lemma 9.24.15, $(s_1, s_2)$ is a henselian good pair of $F^h$. So (HGP) holds, and Remark 9.108.4 gives M($F$).

(5) $\tau(F) = 2$ and $F$ is algebraic over $K_0(w, \eta)$, so Lemma 9.60.2 gives $\operatorname{dist}(\eta, K_0(w)^{ac}) < \infty$.

The last sentence follows from Theorem 9.4.6 and parts 1 to 5, with Proposition 9.20.5, part 4, for the cells. $\square$

So for these $B$ a datum helps only if M($B(\eta)$) has an independent proof, for a field of the same kind as $F$. Remark 9.106.23, part 1, already noted that M($F$) itself makes $(E, t_2)$ a datum. We know no field $B(\eta)$ of this kind with an independent proof of M.

Next we check the proved statements on the class (O) against the family. A member in (O2) must satisfy all of them, and none of them excludes the family.

**Remark 9.108.22 (the proved statements on (O) at the family).**

1. Theorem 9.10.16, part 3, says that each field of (O) has $\lambda_1 < \infty$, $\tau \in \{1, 2\}$, $t_1, t_2 \notin \operatorname{cl}(\emptyset)$, and is algebraic over no $L_{u'}$ with $u' \in \hat F \setminus \operatorname{cl}(\emptyset)$. The family has $\lambda_1 = e_0 < \infty$ and $\tau = 2$ (F3), and $\operatorname{dist}(t_i, K_0) < \infty$, so $t_i \notin \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, part 3). The last clause holds since $\tau(F) = 2$: $F$ algebraic over $L_{u'}$ would give $F \subseteq \operatorname{cl}(u')$.
2. Corollary 9.11.9 and Theorem 9.10.16, part 5, say: if $F$ lies in (O2), then M($K_0(w, \eta)$) fails for all $w \in F$ and $\eta \in F^h$ with $F \subseteq h(K_0(w, \eta))$. This agrees with Proposition 9.108.21. Indeed, Corollary 9.11.9, part 2, says that a datum $(B, \eta)$ of a field of (O) with $\tau = 2$ needs $\operatorname{trdeg}(K_0(B)/K_0) = 2$, and $\operatorname{trdeg}(K_0(w)/K_0) = 1$.
3. Theorem 9.10.16, part 2, says that no field of (O) satisfies one of the cases 1 to 9 of Theorem 9.7.2. For the family, cases 1 and 2 fail (Corollary 9.106.19). Cases 6 and 7 would put $F$ in the closure of one element, against $\tau(F) = 2$. Cases 3 and 4 are cell 3 and (HGP), and case 5 is a datum of Theorem 9.4.6; all three are open. Case 8 needs a root in $F^h$ of a polynomial of Setting S, and we know none. Case 9 does not apply: Question 3.59.23 fixes $k = \overline{\mathbb{F}}_2$, while the family has an algebraically closed $k$ with $\operatorname{trdeg}(k/\mathbb{F}_2) = \infty$. For this $k$ the analogue of case 9 is a presentation of $F$ by a datum of Test 2 type (Definition 9.20.1), which would put $F$ in cell 3 (Corollary 9.31.8, part 1); whether one exists is open (Remark 9.109.19).
4. The routes of Sections 9.100, 9.101 and 9.103 do not apply (Proposition 9.106.21).

Status: a remark of this project from the CP1 research notes, checked by the referee report on them, with its repair, which we apply: the statement from Corollary 9.11.9 is restricted to $w \in F$ and $\eta \in F^h$ with $F \subseteq h(K_0(w, \eta))$; the last clause of Theorem 9.10.16, part 3, holds since $\tau = 2$.

This statement is not in Lean.

**Corollary 9.108.23 (what a member in (O2) would give).** Suppose that some member $F$ of the family lies in (O2). Then:

1. M($F$) fails at data of T5-R, so Target T5-R (Definition 9.1.4) fails.
2. (O2) is not empty, so Question 9.11.18 has the answer no.
3. A field with $\tau = 2$ lies in cell 4, so Question 9.8.26 has the answer yes.
4. $F$ is an NG base with $\tau = 2$ (Lemma 9.99.3, part 3), so (TERM) fails for $F$. This does not answer Question 9.99.19: the weaker form of that question asks whether every NG base with $\tau = 2$ lies in (O2), and one field of (O2) does not decide it.

Also, without the failure of M: if $F^h$ has no henselian good pair, then $F$ is an NG base with $\tau = 2$, by Lemma 9.99.3, part 3.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, which found each implication correct. We make none of these claims for any member: whether a member lies in (O2) is open.

This statement is not in Lean.

*Proof.* The members are data of T5-R with $\tau = 2$ (F3), and M fails on (O2) (Remark 9.19.1). (1) is Definition 9.1.4. (2) is the question itself. (3) holds because (O) lies in cell 4 (Definition 9.10.15, condition 1). (4) is Lemma 9.99.3, part 3, and Corollary 9.60.7, part 3. The last claim is Lemma 9.99.3, part 3, since (C) fails for the family (Corollary 9.106.13, part 3). $\square$

**Remark 9.108.24 (a heuristic for cell 4).** This remark is heuristic, not a proof. In every case that we can treat, the obstruction is a residue one level below the residue field of $K_0^{ac}(W)$. For $w = t_1$ it is $\bar Z^{2^{M-1}}$ against $k(\bar Z^{2^M})$. When a change of $w$ moves the residue field up to $k(\bar Z^{2^{M-1}})$, the obstruction moves down to the level 2 residue, and for $n^* = 1$ the bound $\nu(\rho_2) + \lambda/4$ does not move with $\Phi$. The changes of $w$ that we control do not reach the level 2 residue. This suggests that the family lies in cell 4. A proof must treat every $w \in F$ (Proposition 9.20.6), and the first entries that are not additive are not covered.

Status: a heuristic remark of this project from the CP1 research notes. It is marked heuristic there and in the referee report on it, and no result of this section depends on it.

This statement is not in Lean.

### Part G. The sample member

**Example 9.108.25 (the sample member).** Take the sample member of Example 9.106.24: $\lambda = 1$, $\gamma_0 = 0$, $\Delta = 1$, $\nu_0 = 0$, and the rule of least $|b|$ for $\gamma_j$ and for $\nu_{n+1} - \nu_n$. Then:

1. $\gamma_1 = 12 - 8\sqrt2$, $\gamma_2 = 80 - 56\sqrt2$, $\gamma_3 = -248 + 176\sqrt2$, $\gamma_4 = 544 - 384\sqrt2$, and $\nu_1 = \sqrt2$, $\nu_2 = 2$, $\nu_3 = 1 + \sqrt2$, $\nu_4 = 4 - \sqrt2$. So $\mu_0 = 0$, $\mu_1 = 5\sqrt2 - 6$, $\mu_2 = 14\sqrt2 - 18$, $\mu_3 = 32 - 21\sqrt2$ and $\mu_4 = 23\sqrt2 - 30$.
2. $\lambda_2 = e_1 - \mu_0 = 5\sqrt2 - 11/2 \approx 1.571068$. For $w = t_1 + \gamma t_2 + \beta$, $n^* \le 0$ if and only if $\nu(c_0 + \gamma) \le \mu_1 - \lambda/2 = 5\sqrt2 - 13/2 \approx 0.571068$.
3. $\nu(\rho_2) = 3\mu_2 - 3\mu_1 = 27\sqrt2 - 36$, and $3\mu_2 < \mu_1 + 2\mu_3$, so there is no tie. The bound of Theorems 9.108.13 and 9.108.15 is $\nu(\rho_2) + \lambda/4 = 27\sqrt2 - 143/4 \approx 2.433766$, and $2e_3 - 2\mu_1 = 305/4 - 52\sqrt2 \approx 2.710895$.
4. $g_1 \in [3.3578, 3.3581]$ (the table after Example 9.106.24), so $g_1 \approx 3.358$. So for every additive $\Phi$ with $n^* = 1$, $\operatorname{dist}(t_2, K_0(t_1 + \Phi(t_2) + \beta)) \le 2.433766$, while $\operatorname{dist}(t_2, K_0(t_1 + \Phi(t_2) + \beta)^{ac}) \ge 3.3578$. The gap is at least $0.924$.
5. $\nu(t_2 - z_1) = M_1 = 2$, and $z_1 \notin F$.

Status: a result of this project from the CP1 research notes, checked by the referee reports on them, which recomputed every value exactly in $\mathbb{Q}(\sqrt2)$. The values are exact, and the decimals are evaluations of proved formulas.

This statement is not in Lean.

*Proof.* (1) The values of $\gamma_1$ and $\nu_1, \nu_2, \nu_3$ are Example 9.106.24, part 1, $\gamma_2$ is given in Exercise 1 of Section 9.106, and $\nu_4 = 4 - \sqrt2$ is in the table after Example 9.106.24. The values $\gamma_3$ and $\gamma_4$ come from the same rule by a finite check, as there. Then $\mu_n = \nu_n - \gamma_n/2^n$: for example $\mu_2 = 2 - (20 - 14\sqrt2)$ and $\mu_3 = 1 + \sqrt2 - (-31 + 22\sqrt2)$.

(2) The first claim is Example 9.106.24, part 2. The threshold is the remark after Definition 9.108.10: $\mu_1 - 1/2 = 5\sqrt2 - 13/2$.

(3) $3\mu_2 - 3\mu_1 = 27\sqrt2 - 36$ and $2\mu_3 - 2\mu_1 = 76 - 52\sqrt2$. Their difference is $112 - 79\sqrt2 > 0$, since $112^2 = 12544 > 12482 = 2 \cdot 79^2$. So $\nu(\rho_2) = 27\sqrt2 - 36$, and adding $1/4$ gives $27\sqrt2 - 143/4$. Also $e_3 = \mu_3 + 1/8$, so $2e_3 - 2\mu_1 = 64 + 1/4 - 42\sqrt2 - 10\sqrt2 + 12 = 305/4 - 52\sqrt2$.

(4) The table after Example 9.106.24 gives $g_1 \in [3.3578, 3.3581]$, from $\delta \in [2.74998, 2.75010]$. The rest is Theorem 9.108.15, and $3.3578 - 2.433766 > 0.924$.

(5) $\nu(t_2 - z_1) = M_1$ is Proposition 9.106.10, and $M_1 = 2$ is in the table after Example 9.106.24 and in Exercise 5 of Section 9.106. Proposition 9.108.6 gives $z_1 \notin F$. $\square$

The numbers for other first entries are evaluations of the same formulas, with the bracket $\delta \in [2.74998, 2.75010]$.

| quantity | value |
|---|---|
| $e_0, e_1, e_2, e_3, e_4$ | $1$, $1.571068$, $2.048990$, $2.426515$, $2.589412$ |
| $\mu_1, \mu_2, \mu_3$ | $1.071068$, $1.798990$, $2.301515$ |
| $\nu(\rho_m) + \lambda/2^m$ for $m = 2, \dots, 7$ | $2.433766$, $2.811292$, $2.974188$, $3.042577$, $3.083437$, $3.112737$ |
| $\max_{1 \le n \le 8}g_n$ | at least $4.2844$, at $n = 6$ |

For $2 \le m \le 7$ the two values in $\nu(\rho_m)$ differ, and $m = 2$ gives the least term value, as the proof of Theorem 9.108.13 needs. For the first entries $w = t_1 + \gamma t_2 + \beta$ of Theorem 9.108.12 with $\nu(c_0 + \gamma) = 0$, $1/2$ and $-1$, all below the threshold $0.571068$, the bounds $e_1 - \nu(\tilde c_0) < \delta - \nu(\tilde c_0)$ read $1.571 < 2.750$, $1.071 < 2.250$ and $2.571 < 3.750$.

The Frobenius forms of Theorem 9.108.20 in the main case give the following. The values $B_s$ are exact, and there is no tie in the minimum for $s \le 5$. The lower bounds for $g_{s+1}$ use $\delta \ge 2.74998$.

| $s$ | $B_s$ (exact) | $B_s$ | $g_{s+1} \ge$ | margin $\ge$ |
|---|---|---|---|---|
| 0 | $27\sqrt2 - 143/4$ | 2.433766 | 3.3578 | 0.924 |
| 1 | $36\sqrt2 - 191/4$ | 3.161688 | 3.8039 | 0.642 |
| 2 | $3560\sqrt2 - 20127/4$ | 2.850282 | 3.5877 | 0.737 |
| 3 | $9624\sqrt2 - 54431/4$ | 2.641324 | 3.5690 | 0.927 |
| 4 | $219024\sqrt2 - 1238975/4$ | 2.961285 | 3.9497 | 0.988 |
| 5 | $15750145/4 - 2784256\sqrt2$ | 3.653681 | 4.2844 | 0.630 |

All margins are at least $0.63$. Theorem 9.108.20 proves $B_s < g_{s+1}$ for every $s$; the table shows the size of the gap.

### What stays open

1. First entries that are not additive in $t_1$ and $t_2$, for example $t_1^2 + t_1t_2$ and $t_1 + t_2^3$, and general Möbius forms, where only Lemma 9.108.7 is known. For $w = t_1 + \phi(t_2)$ with $\phi$ not additive, products of levels can fall into the residue field $k(\bar Z^{2^{M-1}})$, for example $(\bar Z^{2^{M-2}})^2$, and Lemma 9.108.11, part 4, does not apply directly. The element $t_1^3$ is not open: it lies in $E \setminus K_0$, so it fails by Proposition 9.108.5, part 2. Section 9.109 treats the polynomial first entries with a leading pair (Theorems 9.109.13, 9.109.14 and 9.109.15); in the sample member $t_1t_2$, $t_1^2 + t_1t_2$, $t_1 + t_2^3$, $t_1t_2^2$ and $t_1t_2 + u^{-5}t_2^2$ fail (Example 9.109.16).
2. Additive forms $L(t_1) + \Phi(t_2) + \beta$ where $L$ has several terms and (NC) fails. Proposition 9.109.17 treats many of them by the leading pair.
3. Elements of $F^h \setminus F$ as first entries of a henselian good pair. In particular: does $z_1$ lie in $F^h$? If it does, case 8 of Theorem 9.7.2 must be checked for it.
4. (S') and (HGP) for the family, and so cell 3 against cell 4. Proposition 9.20.6 asks for every $w \in F$.
5. A datum of Theorem 9.4.6: by Proposition 9.108.21 this is M($B(\eta)$) for a field with $\tau = 2$ and henselization $F^h$, in cell 4 unless (HGP) holds. No such field with an independent proof of M is known.
6. Whether a member lies in (O2). Corollary 9.108.23 lists what a positive answer would give.
7. Cases 3, 4, 5 and 8 of Theorem 9.7.2 for the family are open, and case 9 does not apply (Remark 9.108.22, part 3).
8. None of the statements of this section is in Lean.

### Exercises

1. Check the identity of Theorem 9.108.13 by hand for $M = 3$. *Hint:* $\xi = Z^4$, $B_1 = c_1Z^4 + c_2Z^2 + c_3Z$ and $S = c_2Z^2 + c_3Z$; then $S^2 = c_2^2\xi + c_3^2Z^2$, and $\rho(Z) = \rho_2Z^2 + \rho_3Z$ with $\rho_3 = c_2^2c_3/c_1^3$.
2. Show that for $w = t_1 + \gamma t_2 + \beta$ the dominant index is $0$ if $\nu(c_0 + \gamma) \le \mu_1 - \lambda/2$, and $1$ otherwise, including the case $\gamma = c_0$. *Hint:* compare $\ell_0(\lambda) = \nu(c_0 + \gamma) + \lambda$ with $\ell_1(\lambda) = e_1$; a tie goes to the larger slope.
3. Verify $c_0v^2 + c_1v = T$ in Proposition 9.108.6, and show that $X^4 - (t_2 - S_2)$ is irreducible over $U$. *Hint:* for the second claim, use the Gauss lemma in $K_0[X, t_2]$.
4. Write $R_2^2$ as $t_1^2 + \Phi(t_2) + \kappa$. *Hint:* $R_2 = t_1 + c_0t_2 + c_1y_1$ and $y_1^2 = t_2 + s_0$; the answer is $t_1^2 + c_0^2t_2^2 + c_1^2t_2 + c_1^2s_0$.
5. Show that $k(\bar Z^N) \cap k[\bar Z] = k[\bar Z^N]$ for $\bar Z$ transcendental over $k$ and $N \ge 1$. Deduce that $\bar Z + \bar Z^2$ is not in $k(\bar Z^4)$. *Hint:* $k[\bar Z]$ is integral over $k[\bar Z^N]$, and a polynomial ring over a field is integrally closed.
6. For the sample member, compute $B_1 = 36\sqrt2 - 191/4$. *Hint:* $3\mu_3 - 3\mu_2 = 150 - 105\sqrt2$ and $2\mu_4 - 2\mu_2 = 18\sqrt2 - 24$, which is smaller; multiply by $2$ and add $1/4$.
7. In Lemma 9.108.14, find the chains of length at most $3$ that end at height $-2$ when $\Phi = 0$, and compute their contributions. *Hint:* from height $1$, the step by $c_4$ ends at $-2$, with the contribution $c_4^2/c_1^2$; the chain $1 \to 0 \to -2$ by $c_2, c_3$ has the contribution $c_2^2c_3/c_1^3$; the chain $1 \to -1$ by $c_3$ stops at $-1$; the sum is the coefficient $\rho_3$ of Theorem 9.108.13.

### What this section does not prove

- It does not prove M($F$) for any member, and it does not show that M fails for any member.
- It does not decide whether any member lies in cell 3 or in cell 4. It does not exclude first entries that are not additive, or elements of $F^h \setminus F$ in general.
- It does not prove or refute (S') or (HGP) for any member.
- It gives no datum of Theorem 9.4.6 for any member.
- It does not decide whether (O2) is empty (Question 9.11.18), and it gives no field of (O2).

### The next step

The next step is the first entries that are not additive. The residue argument of Part C works at one level $M$ and one Gauss valuation, and it needs to know the residue field of $K_0^{ac}(W)$ and the residues of $t_2$ modulo it. For $w = t_1^2 + t_1t_2$ or $w = t_1 + t_2^3$ the polynomial $W$ is not additive, and its residue is a polynomial in several powers $\bar Z^{2^{M-n}}$. One route computes the residue field of $K_0^{ac}(W)$ for such $W$ and checks whether $\bar Z^{2^{M-2}}$ or a lower residue stays outside it. A second route aims at the weaker statement that $F^h$ has no henselian good pair: by Corollary 9.108.23 this alone makes $F$ an NG base with $\tau = 2$, which is new even if M($F$) holds. Section 9.109 takes the first route for the polynomial first entries.

### Status

- Every statement of this section is a result of this project from the CP1 research notes, checked by the referee reports on them, with their repairs applied. Remark 9.108.24 is heuristic and is marked so.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one tool on each side. On the side of the algebraic closure, Lemma 9.108.7 moves the Newton approximants of Proposition 9.106.10 from $t_1$ to any first entry of degree one in $t_1$. On the side of $K_0(w)$, the residue lemma 9.108.11 extends Step 6 of Theorem 9.106.17: at the level of $y_M$, every element of $K_0^{ac}(w)$ has a residue in a subfield $k(\bar Z^N)$, and $t_2$ has a residue outside it. The contraction of Lemma 9.108.14 is the new point. It removes the part of $t_2$ that $W$ can reach and leaves the level 2 coefficient $\rho_2$, whose value does not depend on $\Phi$.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hahn series; Gauss valuations and their residue fields, in Lemma 9.108.11 and the theorems of Parts C to E; the Newton polygon, in Lemma 9.108.7.

Cross-references: Section 9.1 (Definition 9.1.1, Definition 9.1.4, the cells, good pairs), Section 9.2 (Proposition 9.2.3), Section 9.4 (the trichotomy before Lemma 9.4.1, Theorem 9.4.6, Corollary 9.4.8, Theorem 9.4.10, Corollary 9.4.12), Section 9.6 (Lemma 9.6.1), Section 9.7 (Theorem 9.7.2), Section 9.8 (Definition 9.8.1, Lemma 9.8.2, Question 9.8.26), Section 9.10 (Definition 9.10.15, Theorem 9.10.16), Section 9.11 (Corollary 9.11.9, Question 9.11.18), Section 9.19 (Remark 9.19.1, Remark 9.19.2), Section 9.20 (Proposition 9.20.5, Proposition 9.20.6), Section 9.24 (Lemma 9.24.15, Lemma 9.24.16, Definition 9.24.17), Section 9.60 (Lemma 9.60.2, Corollary 9.60.7), Section 9.99 (Definition 9.99.1, Lemma 9.99.3, Question 9.99.19), Section 9.106 (Definition 9.106.1, Lemma 9.106.2, Theorem 9.106.6, Proposition 9.106.10, Theorem 9.106.11, Corollary 9.106.13, Lemma 9.106.16, Theorem 9.106.17, Proposition 9.106.18, Corollary 9.106.19, Corollary 9.106.20, Proposition 9.106.21, Theorem 9.106.22, Remark 9.106.23, Example 9.106.24).
