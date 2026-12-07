---
title: "Distances to perfect bases and the two-way reduction of FIN"
nodes: []
sources: [Kap42, Kuh10b, Kuh10c, Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Distances to perfect bases and the two-way reduction of FIN

Section 9.16 reduces the finiteness FIN at $U = k(x, t_2)$ in one direction to a question over the perfect field $K^*$, the perfect hull of the absolute ramification field of $N(U)$. It asks whether the distance of a separable element to a perfect base is its Krasner number (Question 9.16.27, part 1). This section answers that question, and it makes the reduction go both ways. We prove five main facts. First, over a perfect henselian field $K$ of rank one that is its own absolute ramification field, the distance of a separable element $a$ to $K$ is the least value $\mu_K(a)$ of a difference of two conjugates of $a$ (Theorem 9.17.4). The Krasner number $\kappa_K(a)$ is the largest such value, and the two can differ (Examples 9.17.6 and 9.17.7). So the answer to Question 9.16.27, part 1, is no in general. Second, the implicit constant field of $K^*(t_1)/K^*$ is $A(U) \cdot K^*$, so FIN at $U$ holds if and only if this field is finite over $K^*$ (Theorem 9.17.10). Third, $A(U) = N(U)$ if and only if $t_1$ is as close to $K^*$ as to $U^{ac}$ (Theorem 9.17.12). A gap between the two distances gives an Artin-Schreier step with a Krasner approximant of $t_1$ over a finite extension of $K^*$ (Proposition 9.17.13). Fourth, on (O1), FIN holds if and only if $t_1$ is algebraic over the closure of $K^*$, by the theorem of Ax, Sen and Tate in characteristic $p$ (Theorem 9.17.16). Fifth, Artin-Schreier towers with monomial twists in a Hahn field cannot give (IT') if their values stay away from $0$ (Proposition 9.17.20).

The section does not prove FIN on any part of (O), and it gives no field where FIN fails. It ends with an updated map of cell 4 and with the question for the next round (Question 9.17.22).

The tools are Krasner's lemma, Hasse derivatives, Galois theory of profinite groups, and the theorem of Ax, Sen and Tate [Ax70]. The density of the separable closure in the algebraic closure, which [Ax70] also proves, has an elementary proof here (Lemma 9.17.8, part 2). Each statement that uses a result from outside the handbook says so.

### Setting

We keep the Setting of Section 9.16: the data of Target T5 with $\lambda_2 < \infty$, the data of T5-R, the big field $\mathbb{M}$, the fields $U = k(x, t_2) = K_0(t_2)$, $L = L_{t_2} = \hat U$, $N(U) = h(U)$, $A(U)$ and $S_L$, the absolute ramification field $U^r$ of $N(U)$, its perfect hull $K^* = (U^r)^{1/p^\infty}$, the numbers $\delta^{ac} = \operatorname{dist}(t_1, U^{ac})$ and $\delta^* = \operatorname{dist}(t_1, K^*)$, and Facts A, B and C. For a field $B \subseteq \mathbb{M}$ we write $\hat B$ for its closure in $\mathbb{M}$, and $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ as in Definition 9.8.1. So $\operatorname{cl}(t_2)$ is the closure of $U^{ac}$. We write $U^{sep}$ for the separable closure of $U$ in $\mathbb{M}$, and $\operatorname{IC}(K(X)/K) = K^{ac} \cap h(K(X))$ for the implicit constant field.

*The Galois groups.* Put $G = \operatorname{Gal}(U^{sep}/N(U))$ and $G^r = \operatorname{Gal}(U^{sep}/U^r)$. The field $K^*$ is perfect, so its separable closure is $U^{ac}$, and we put $G_{K^*} = \operatorname{Aut}(U^{ac}/K^*)$. Each $\tau \in G$ extends in a unique way to an automorphism of $U^{ac}$, because $U^{ac}$ is purely inseparable over $U^{sep}$. We use the same letter for the extension. Restriction to $U^{sep}$ is an isomorphism of $G_{K^*}$ onto $G^r$, because $K^*$ is purely inseparable over $U^r$. The field $N(U)$ is henselian, so each $\tau \in G$ preserves $\nu$ on $U^{ac}$ (Theorem 4.2.11). So $\nu(\tau a - \tau b) = \nu(a - b)$ for $a, b \in U^{ac}$.

*Two numbers attached to conjugates.* Let $K$ be a henselian field with real values, and let $a$ be separable algebraic over $K$ with $a \notin K$. Let $a'$ run over the conjugates of $a$ over $K$ with $a' \ne a$. As in Section 9.11,
$$\kappa_K(a) = \max_{a'}\nu(a - a')$$
is the Krasner number of $a$. We also put
$$\mu_K(a) = \min_{a'}\nu(a - a').$$
So $\mu_K(a) \le \kappa_K(a)$. Ax [Ax70] writes $\Delta(a)$ for $\mu_K(a)$. For $a \in K$ we put $\mu_K(a) = \infty$.

*Perfect tame bases.* We say that a valued field $K$ is a *perfect tame base* if $K$ is perfect of characteristic $p$, henselian with a valuation of rank one, and $K$ is its own absolute ramification field. That is, $K$ has no proper finite tame extension. By Theorem 9.16.18, part 1, $K^*$ is a perfect tame base. For a perfect tame base $K$ we fix an algebraic closure $K^{ac}$ with the unique extension of $\nu$.

We use these results of other sections by number.

- Theorem 3.1.4 (Ostrowski).
- Theorem 4.2.9 (Krasner's lemma) and Theorem 4.2.11 (henselization).
- Definition 3.58.2 (approximation types), Lemma 3.58.3, part 3, Lemma 3.58.4 and Proposition 3.58.12 (Test 2).
- Proposition 3.59.4, part 3, and Proposition 9.5.2, part 2.
- Question 9.7.4 (FIN) and Question 9.7.6.
- Definition 9.8.1, Lemma 9.8.14, parts 1 and 3, and Theorem 9.8.15, parts 1 and 4 (the field $F_*$).
- Lemma 9.11.2, Theorem 9.11.10, parts 4 and 5, Example 9.11.16 and Questions 9.11.18 to 9.11.20.
- Corollary 9.12.3, parts 1 and 3.
- Theorem 9.13.1 and Remark 9.13.4, part 1.
- Lemma 9.14.9, Lemma 9.14.11, part 3, and Remark 9.14.12, part 1.
- Corollary 9.15.10, part 3, and Corollary 9.15.18.
- Facts A to C, Theorem 9.16.2, part 1, Corollary 9.16.4, Theorem 9.16.8, Proposition 9.16.10, Lemma 9.16.11, part 1, Theorem 9.16.18, Proposition 9.16.19, Remark 9.16.21, Lemma 9.16.23, Proposition 9.16.24 and Question 9.16.27.

### Distances over a perfect tame base

The plan of Section 9.16 needs the distance of an element $a \in U^{ac}$ to $K^*$. Krasner's lemma bounds it above by $\kappa_{K^*}(a)$. We show that the true value is $\mu_{K^*}(a)$. The proof goes up a tower of Artin-Schreier steps. At each step all conjugate differences have the same value, and there the distance is equal to that value.

**Lemma 9.17.1 (perfect tame bases).** Let $K$ be a perfect tame base.

1. The value group of $K$ is divisible, and the residue field of $K$ is algebraically closed. Each finite extension of $K$ is immediate, and its degree is a power of $p$. Each polynomial over $K$ of degree less than $p$ is a product of linear factors over $K$.
2. Each finite extension of $K$ is a perfect tame base.
3. Let $N/K$ be finite and Galois with $N \ne K$. Then $\operatorname{Gal}(N/K)$ is a $p$-group. There is a chain $K = N_0 \subsetneq N_1 \subsetneq \cdots \subsetneq N_r = N$ such that each $N_{j+1}/N_j$ is Galois of degree $p$, and $N_1/K$ is Galois. Each Galois extension of $K$ of degree $p$ is $K(\theta)$ with $\theta^p - \theta \in K$.

Status: standard. [ER2, Lemma 5.1] gives a tower of Galois extensions of degree $p$ as in part 3. That $N_1$ can be taken Galois over $K$ comes from the normal series of a $p$-group. It comes from the round 12 research notes, and the referee report on them checked it, after a repair of the source of part 3. We give the proofs.

This statement is not in Lean.

*Proof.* (1) Let $\ell \ne p$ be a prime, and let $c \in K^\times$. If $\nu(c)/\ell$ is not in the value group, then $K(c^{1/\ell})/K$ has the ramification index $\ell$ and the degree $\ell$. It is a proper finite tame extension, which does not exist. So the value group is $\ell$-divisible. It is $p$-divisible, because $K$ is perfect. A finite separable extension of the residue field lifts to a finite unramified extension of the henselian field $K$, which is tame. So the residue field is separably closed. It is perfect, because $K$ is perfect. So it is algebraically closed. Let $N/K$ be finite. The value group of $N$ lies in the divisible hull of the value group of $K$, which is the value group of $K$, and the residue field of $N$ is algebraic over the residue field of $K$. So $N/K$ is immediate. By Theorem 3.1.4 its degree is its defect, which is a power of $p$. An irreducible factor of degree $d < p$ of a polynomial over $K$ gives an extension of degree $d$. So $d$ is a power of $p$ less than $p$, and $d = 1$.

(2) Let $N/K$ be finite. Then $N$ is perfect, henselian (Theorem 4.2.11) and of rank one. Let $N'/N$ be a finite tame extension. It is finite over $K$, so by part 1 it is immediate over $K$, hence over $N$. A tame extension is defectless, and a finite tame immediate extension is trivial. So $N' = N$.

(3) The order of $\operatorname{Gal}(N/K)$ is $[N : K]$, a power of $p$ by part 1. A finite $p$-group $\Pi \ne 1$ has a chain of subgroups $\Pi = \Pi_0 \supsetneq \Pi_1 \supsetneq \cdots \supsetneq \Pi_r = 1$ in which each $\Pi_{j+1}$ is normal of index $p$ in $\Pi_j$, and $\Pi_1$ can be taken as a maximal subgroup of $\Pi$, which is normal of index $p$. Let $N_j$ be the fixed field of $\Pi_j$. Then $N_{j+1}/N_j$ is Galois with a group of order $p$, and $N_1/K$ is Galois. A Galois extension of degree $p$ of a field of characteristic $p$ is generated by a root of a polynomial $X^p - X - b$ [Lan02, Chapter VI, Theorem 6.4]. $\square$

Rank one is not used in Lemma 9.17.1. It is used in the next lemma, where values tend to $0$.

**Lemma 9.17.2 (one Artin-Schreier root).** Let $K$ be a perfect tame base, and let $\theta \in K^{ac} \setminus K$ satisfy $\theta^p - \theta = b \in K$. Then $\nu(b) < 0$ and $\nu(\theta) = \nu(b)/p$. Each $c \in K$ has $\nu(\theta - c) < 0$, and $\operatorname{dist}(\theta, K) = 0$. The conjugates of $\theta$ are $\theta + i$ with $i \in \mathbb{F}_p$, so $\mu_K(\theta) = \kappa_K(\theta) = 0$.

Status: a result of this project. It comes from the round 12 research notes, and the referee report on them checked it. Compare [Kuh10b, Lemma 2.14(k)], which we do not use. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $c \in K$, and put $\eta = \theta - c$ and $b' = \eta^p - \eta = b - c^p + c \in K$. Suppose $\nu(\eta) \ge 0$. Then $\nu(b') \ge 0$. The residue polynomial of $X^p - X - b'$ is separable, and by Lemma 9.17.1, part 1, it has $p$ roots in the residue field of $K$. By Hensel's lemma $X^p - X - b'$ has a root in $K$. Its roots are $\eta + i$, so $\eta \in K$ and $\theta \in K$, a contradiction. So $\nu(\theta - c) < 0$ for each $c \in K$. With $c = 0$ we get $\nu(\theta) < 0$, so $\nu(\theta^p) < \nu(\theta)$, $\nu(b) = p\nu(\theta) < 0$ and $\nu(\theta) = \nu(b)/p$.

Now let $c \in K$ with $\gamma = \nu(\theta - c) < 0$, and let $\eta$ and $b'$ be as above. Then $\nu(b') = p\gamma$. The field $K$ is perfect, so $b'^{1/p} \in K$. Put $c' = c + b'^{1/p}$. Then $(\eta - b'^{1/p})^p = \eta^p - b' = \eta$, so
$$\nu(\theta - c') = \nu(\eta - b'^{1/p}) = \gamma/p.$$
Start with $c = 0$ and repeat. This gives elements $c_n \in K$ with $\nu(\theta - c_n) = \nu(\theta)/p^n$. These values tend to $0$, because the values are real numbers. So $\operatorname{dist}(\theta, K) = 0$. The conjugates of $\theta$ are roots of $X^p - X - b$, and these are the $\theta + i$. So each difference has the value $\nu(i) = 0$. $\square$

**Lemma 9.17.3 (one Artin-Schreier step).** Let $K$ be a perfect tame base, let $N/K$ be Galois of degree $p$, and let $b \in N \setminus K$. Put $\beta = \operatorname{dist}(b, K)$. Then $\nu(\sigma b - b) = \beta$ for each $\sigma \ne 1$ in $\operatorname{Gal}(N/K)$, and $\nu(b - c) < \beta$ for each $c \in K$. In particular $\mu_K(b) = \kappa_K(b) = \operatorname{dist}(b, K)$.

Status: a result of this project. It comes from the round 12 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Lemma 9.17.1, part 3, $N = K(\theta)$ with $\theta^p - \theta = e \in K$. Each $\sigma \ne 1$ has $\sigma\theta = \theta + j$ with $j \in \mathbb{F}_p^\times$. Put $\theta' = \theta/j$. Then $\theta'^p - \theta' = e/j$, because $j^p = j$, and $\sigma\theta' = \theta' + 1$. So it suffices to prove the claim for one $\sigma$ with $\sigma\theta = \theta + 1$, for each Artin-Schreier generator $\theta$ of $N$. The value $\beta$ does not depend on $\theta$.

Write $b = f(\theta)$ with $f \in K[X]$ of degree $n$, where $1 \le n < p$. For $0 \le i \le n$ let $\partial_if$ be the $i$-th Hasse derivative of $f$. It has degree $n - i < p$, and $\partial_nf$ is the leading coefficient of $f$. So $\partial_if \ne 0$, and $\partial_if(\theta) \ne 0$, because $\theta$ has degree $p$ over $K$. Put $\beta_i = \nu(\partial_if(\theta))$.

*Claim A.* Let $g \in K[X]$ be nonzero of degree less than $p$. Then there is $\gamma_0 < 0$ such that each $c \in K$ with $\nu(\theta - c) > \gamma_0$ has $\nu(g(c)) = \nu(g(\theta))$. Indeed, by Lemma 9.17.1, part 1, $g = a\prod_l(X - r_l)$ with $a, r_l \in K$. By Lemma 9.17.2, $\nu(\theta - r_l) < 0$ for each $l$. Let $\gamma_0$ be the largest of these values. If $\nu(\theta - c) > \gamma_0$, then $\nu(c - r_l) = \nu(\theta - r_l)$ for each $l$, so $\nu(g(c)) = \nu(g(\theta))$.

By Lemma 9.17.2 there are $c_m \in K$ such that $\gamma_m = \nu(\theta - c_m)$ is strictly increasing with the limit $0$. Put $\eta_m = \theta - c_m$. By Claim A, for large $m$ we have $\nu(\partial_if(c_m)) = \beta_i$ for each $i$. For $i \ne i'$ the equation $\beta_i + i\gamma_m = \beta_{i'} + i'\gamma_m$ holds for at most one $m$. So for large $m$ the values $\beta_i + i\gamma_m$ with $1 \le i \le n$ are distinct. The Taylor formula gives
$$b - f(c_m) = \sum_{i=1}^n\partial_if(c_m)\eta_m^i,$$
so $\nu(b - f(c_m)) = M_m$, where $M_m = \min_{1 \le i \le n}(\beta_i + i\gamma_m)$. Each term of this minimum increases strictly with $m$, so $M_m$ increases strictly with the limit $\beta' = \min_{1 \le i \le n}\beta_i$. So $\beta \ge \beta'$.

Let $d \in K$. Apply Claim A to $f - d$, which is nonzero of degree $n$ because $b \notin K$. For large $m$ we get $\nu(f(c_m) - d) = \nu(b - d)$. Suppose $\nu(b - d) \ge \beta'$. Then $\nu(f(c_m) - d) \ge \beta' > M_m = \nu(b - f(c_m))$, so $\nu(b - d) = M_m < \beta'$, a contradiction. So $\nu(b - d) < \beta'$ for each $d \in K$. With the bound above, $\beta = \beta'$, and the supremum is not attained.

Now let $\sigma\theta = \theta + 1$. The Taylor formula at $c_m$ gives
$$\sigma b - b = f(c_m + \eta_m + 1) - f(c_m + \eta_m) = \sum_{i=1}^n\partial_if(c_m)\big((\eta_m + 1)^i - \eta_m^i\big).$$
The bracket is $i\eta_m^{i-1}$ plus terms of smaller degree in $\eta_m$. Here $i \ne 0$ in $K$, because $i < p$, and $\nu(\eta_m) < 0$. So the bracket has the value $(i - 1)\gamma_m$. The terms of the sum then have the values $\beta_i + i\gamma_m - \gamma_m$, which are distinct for large $m$. So $\nu(\sigma b - b) = M_m - \gamma_m$ for each large $m$. The left side does not depend on $m$, and the right side tends to $\beta' - 0 = \beta$. So $\nu(\sigma b - b) = \beta$. $\square$

**Theorem 9.17.4 (distance equals the least conjugate difference).** Let $K$ be a perfect tame base, and let $a \in K^{ac} \setminus K$ be separable over $K$. Then
$$\operatorname{dist}(a, K) = \mu_K(a),$$
and $\nu(a - c) < \mu_K(a)$ for each $c \in K$. So $\operatorname{dist}(a, K) = \kappa_K(a)$ if and only if all differences $a - a'$ of $a$ and a conjugate $a' \ne a$ have the same value. This holds if $[K(a) : K] = p$.

Status: a result of this project. The upper bound $\operatorname{dist}(a, K) \le \mu_K(a)$ is in [Ax70, p. 421], and the lower bound is the supremum form of [Ax70, Proposition 2'(b)] (Remark 9.17.5). It comes from the round 12 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* *Upper bound.* Let $c \in K$, and let $\tau$ be an automorphism over $K$ of the normal closure of $K(a)$ with $\nu(\tau a - a) = \mu_K(a)$. The field $K$ is henselian, so $\tau$ preserves $\nu$, and $\nu(\tau a - c) = \nu(\tau(a - c)) = \nu(a - c)$. So $\mu_K(a) = \nu(a - \tau a) \ge \min(\nu(a - c), \nu(\tau a - c)) = \nu(a - c)$.

*Lower bound.* We use induction on $[N : K]$, where $N$ is the normal closure of $K(a)$ over $K$, for all perfect tame bases at once. The extension $N/K$ is finite and Galois. Put $\mu = \mu_K(a)$, and let $\varepsilon > 0$. Let $N_1$ be as in Lemma 9.17.1, part 3. It is a perfect tame base by Lemma 9.17.1, part 2. If $a \in N_1$, then $K(a) = N_1$, because $[N_1 : K] = p$, and Lemma 9.17.3 gives $\operatorname{dist}(a, K) = \mu$. Let $a \notin N_1$. The conjugates of $a$ over $N_1$ are among its conjugates over $K$, so $\mu_{N_1}(a) \ge \mu$. The normal closure of $N_1(a)$ over $N_1$ lies in $N$, and its degree over $N_1$ is less than $[N : K]$. By induction $\operatorname{dist}(a, N_1) = \mu_{N_1}(a) \ge \mu$. So there is $l \in N_1$ with $\nu(a - l) > \mu - \varepsilon$. If $l \in K$, we are done. Otherwise let $\tau \in \operatorname{Gal}(N/K)$. Then
$$\nu(\tau l - l) \ge \min\big(\nu(\tau l - \tau a), \nu(\tau a - a), \nu(a - l)\big) > \mu - \varepsilon,$$
because $\nu(\tau l - \tau a) = \nu(l - a)$. So $\mu_K(l) > \mu - \varepsilon$. Lemma 9.17.3, applied to $l \in N_1 \setminus K$, gives $\operatorname{dist}(l, K) > \mu - \varepsilon$. Take $d \in K$ with $\nu(l - d) > \mu - \varepsilon$. Then $\nu(a - d) > \mu - \varepsilon$. So $\operatorname{dist}(a, K) \ge \mu$.

*The supremum is not attained.* The extension $K(a)/K$ is immediate (Lemma 9.17.1, part 1), so by Fact C the set $\nu(a - K)$ has no largest element.

The claim on $\kappa_K(a)$ is now clear. Let $[K(a) : K] = p$, and let $N$ be the normal closure of $K(a)$. The subgroup $\operatorname{Gal}(N/K(a))$ has index $p$ in the $p$-group $\operatorname{Gal}(N/K)$, so it is maximal, hence normal. So $K(a)/K$ is Galois of degree $p$, and Lemma 9.17.3 applies. $\square$

So the answer to Question 9.16.27, part 1, is no in general. The equality $\operatorname{dist}(a, K) = \kappa_K(a)$ holds for each $a$ of degree $p$, and it fails for the elements of Examples 9.17.6 and 9.17.7.

**Remark 9.17.5 (two statements of Ax).** Ax [Ax70] works over a field $k$ that is henselian for a nontrivial valuation, and he writes $\Delta(\alpha)$ for $\mu_k(\alpha)$. The upper bound $\nu(\alpha - c) \le \Delta(\alpha)$ for $c \in k$ is on p. 421 of [Ax70]. Corollary 2 of Lemma 6 (p. 424) and Proposition 2'(b) (p. 425) state that, for a value group of rank one, there is $\beta \in k^{1/p^\infty}$ with $\nu(\alpha - \beta) \ge \Delta(\alpha)$. These two statements are false as printed; the supremum form holds. Here is a counterexample. Let $P$ be the field of Puiseux series over $k$ (Example 9.17.6), and let $\alpha$ be a root of $X^p - X - y^{-1}$. Then $\Delta(\alpha) = 0$ and $P^{1/p^\infty} = P$, and Lemma 9.17.2 gives $\nu(\alpha - c) < 0$ for each $c \in P$. The proof in [Ax70] iterates the bound of Lemma 6,
$$\Big(\frac{p-1}{p}\Big)^j\nu(\alpha) + \Big(1 - \Big(\frac{p-1}{p}\Big)^j\Big)\Delta(\alpha),$$
which tends to $\Delta(\alpha)$ as $j \to \infty$. If $\nu(\alpha) < \Delta(\alpha)$, it stays below $\Delta(\alpha)$. So the proof gives elements $\beta$ with $\nu(\alpha - \beta) > \Delta(\alpha) - \varepsilon$ for each $\varepsilon > 0$, and not more. For a perfect tame base this supremum form is Theorem 9.17.4. The main Theorem of [Ax70] (p. 417) is not affected. In characteristic $p$ its proof (Section 3 of [Ax70], pp. 425-426) needs only Proposition 2 (p. 424). That proposition gives, for $\nu(\alpha) \ge 0$ and $l > 1$, an element $\beta \in k^{1/p^\infty}$ with $\nu(\alpha - \beta) \ge (1 - 1/l)\Delta(\alpha)$. The text there cites Propositions 1, 2 and 2', but only Proposition 2 is needed.

Status: a remark. The counterexample and the reading of [Ax70] come from the round 12 research notes, and the referee report on them checked both against the text of [Ax70]. The referee also checked the supremum form in general, through the argument of [Ax70] with an $\varepsilon$. We prove it here only for perfect tame bases.

**Example 9.17.6 (a compositum of two Artin-Schreier extensions).** Let $k$ be algebraically closed of characteristic $p$, and let $P = \bigcup_{n \ge 1}k((y^{1/n}))$ be the field of Puiseux series, with $\nu(y) = 1$. Let $\lambda \in k \setminus \mathbb{F}_p$, and let $\alpha_1$ and $\alpha_2$ be roots of $X^p - X - y^{-1}$ and $X^p - X - \lambda y^{-1}$. Put $a = \alpha_1 + y\alpha_2$.

1. $P$ is a perfect tame base, with the value group $\mathbb{Q}$ and the residue field $k$.
2. $[P(\alpha_1, \alpha_2) : P] = p^2$, and the Galois group is $\mathbb{F}_p \times \mathbb{F}_p$.
3. The conjugates of $a$ are $a + i + jy$ with $(i, j) \in \mathbb{F}_p^2$. So $\mu_P(a) = 0$ and $\kappa_P(a) = 1$, and $\operatorname{dist}(a, P) = 0 < \kappa_P(a)$.

Status: a direct computation. It comes from the round 12 research notes, and the referee report on them checked it.

This statement is not in Lean.

*Proof.* (1) Each field $k((y^{1/n}))$ is complete and discretely valued, hence henselian. A polynomial over $P$ has its coefficients in one of these fields, so Hensel's lemma holds in $P$, and $P$ is henselian. The $p$-th root of $\sum_ic_iy^{i/n}$ is $\sum_ic_i^{1/p}y^{i/(pn)}$, so $P$ is perfect. The value group is $\mathbb{Q}$ and the residue field is $k$. A finite tame extension of $P$ is defectless. Its value group lies in $\mathbb{Q}$, and its residue field is $k$. So it is immediate and defectless, hence trivial.

(2) Work in the Hahn field $k((y^{\mathbb{Q}}))$, which contains $P$. For $c \in k^\times$ put $s_c = \sum_{n \ge 1}c^{1/p^n}y^{-1/p^n}$. Its support is well ordered, and $s_c^p = cy^{-1} + s_c$. So the roots of $X^p - X - cy^{-1}$ in the Hahn field are $s_c + i$ with $i \in \mathbb{F}_p$. Their supports have unbounded denominators, so none of them lies in $P$. So $X^p - X - cy^{-1}$ has no root in $P$, and $[P(\alpha_1) : P] = p$. Suppose $\alpha_2 \in P(\alpha_1)$. Let $\sigma$ generate $\operatorname{Gal}(P(\alpha_1)/P)$ with $\sigma\alpha_1 = \alpha_1 + 1$. Then $\sigma\alpha_2$ is a root of $X^p - X - \lambda y^{-1}$, so $\sigma\alpha_2 = \alpha_2 + j$ with $j \in \mathbb{F}_p$. Put $\beta = \alpha_2 - j\alpha_1$. Then $\sigma\beta = \beta$, so $\beta \in P$, and $\beta^p - \beta = (\lambda - j)y^{-1}$ with $\lambda - j \in k^\times$. This contradicts the first step. So the degree is $p^2$, and the automorphisms are $\alpha_1 \mapsto \alpha_1 + i$, $\alpha_2 \mapsto \alpha_2 + j$.

(3) The conjugate $a + i + jy$ equals $a$ only if $i = j = 0$. For $i \ne 0$ the value of $i + jy$ is $0$, and for $i = 0 \ne j$ it is $1$. So $\mu_P(a) = 0$ and $\kappa_P(a) = 1$. Theorem 9.17.4 gives $\operatorname{dist}(a, P) = 0$. Directly: $\nu(y\alpha_2) = 1 - 1/p > 0$, and $\nu(\alpha_1 - c) < 0$ for each $c \in P$ by Lemma 9.17.2. So $\nu(a - c) = \nu(\alpha_1 - c)$, and $\operatorname{dist}(a, P) = \operatorname{dist}(\alpha_1, P) = 0$. $\square$

**Example 9.17.7 (a cyclic extension of degree 4).** Let $p = 2$, and let $P$ be as in Example 9.17.6. Let $\alpha \in P^{ac}$ be a root of $X^2 + X - y^{-1}$, and let $\eta$ be a root of $X^2 + X - y^{-1}\alpha$.

1. $\nu(\alpha) = -1/2$, and $P(\eta)/P$ is Galois and cyclic of degree $4$.
2. The conjugates of $\eta$ other than $\eta$ differ from $\eta$ by $1$, $\alpha$ and $\alpha + 1$. So $\mu_P(\eta) = -1/2$ and $\kappa_P(\eta) = 0$, and $\operatorname{dist}(\eta, P) = -1/2 < \kappa_P(\eta)$.

Status: a direct computation. It is the example of Nart and Novacoski [NN25, Section 4.2]. It comes from the round 12 research notes, and the referee report on them checked it against [NN25].

This statement is not in Lean.

*Proof.* (1) By Lemma 9.17.2, $\alpha \notin P$ and $\nu(\alpha) = -1/2$. Let $\sigma$ generate $\operatorname{Gal}(P(\alpha)/P)$, so $\sigma\alpha = \alpha + 1$. Let $\tilde\sigma$ extend $\sigma$ to the normal closure of $P(\alpha, \eta)$. Then $\tilde\sigma\eta$ is a root of $X^2 + X - y^{-1}(\alpha + 1)$. In characteristic $2$ we have $(\eta + \alpha)^2 + (\eta + \alpha) = y^{-1}\alpha + y^{-1}$, so $\tilde\sigma\eta = \eta + \alpha + e$ with $e \in \{0, 1\}$. Suppose $\eta \in P(\alpha)$, and write $\eta = c_0 + c_1\alpha$ with $c_0, c_1 \in P$. Then $\tilde\sigma\eta - \eta = c_1$, so $c_1 \in \{\alpha, \alpha + 1\}$, and $\alpha \in P$, a contradiction. So $[P(\alpha, \eta) : P] = 4$. Also $\alpha = y(\eta^2 + \eta) \in P(\eta)$, so $P(\eta) = P(\alpha, \eta)$. It contains the four roots $\eta$, $\eta + 1$, $\eta + \alpha$ and $\eta + \alpha + 1$ of the minimal polynomial of $\eta$, so it is Galois over $P$. Finally $\tilde\sigma^2\eta = \tilde\sigma(\eta + \alpha + e) = \eta + \alpha + e + \alpha + 1 + e = \eta + 1$. So $\tilde\sigma$ has order $4$, and the group is cyclic.

(2) The differences are $1$, $\alpha + e$ and $\alpha + e + 1$, with the values $0$, $-1/2$ and $-1/2$. Theorem 9.17.4 gives $\operatorname{dist}(\eta, P) = -1/2$. $\square$

### The gap and the implicit constant field

Theorem 9.16.18 compares $\delta^* = \operatorname{dist}(t_1, K^*)$ with $\delta^{ac} = \operatorname{dist}(t_1, U^{ac})$, and it shows that $A(U) = N(U)$ if the two are equal. Here we prove the converse, and we compute the implicit constant field of $K^*(t_1)/K^*$. The tool is a description of $A(U)$ by discs around $t_1$. We first record that $\delta^{ac}$ is not attained, because the description needs it.

**Lemma 9.17.8 (the distance to $U^{ac}$ is not attained).** Assume the data of T5-R.

1. Each $a \in U^{ac}$ has $\nu(t_1 - a) < \delta^{ac}$.
2. $U^{sep}$ is dense in $U^{ac}$. So $\operatorname{dist}(t_1, U^{sep}) = \delta^{ac}$, and for each real $s < \delta^{ac}$ some $a \in U^{sep}$ has $\nu(t_1 - a) \ge s$.

Status: part 1 is Fact C, case (b). Part 2 is the second assertion of the Theorem of [Ax70, p. 417]. The elementary proof of part 2 given here comes from the referee report on the round 32 research notes, and it does not use [Ax70]. The order of the proofs, with this lemma first, is the repair asked for by the referee report on the round 12 research notes.

This statement is not in Lean.

*Proof.* (1) If $\delta^{ac} = \infty$, the claim holds, because $t_1$ is transcendental over $U$. Let $\delta^{ac} < \infty$, and suppose that $\gamma = \nu(t_1 - a) = \delta^{ac}$ for some $a \in U^{ac}$. The field $U^{ac}(t_1)$ is algebraic over $F$. So its value group lies in $\mathbb{Q} \otimes \Gamma$, which is the value group of $U^{ac}$, and its residue field is $k$. Take $d \in U^{ac}$ with $\nu(d) = -\gamma$. The residue of $d(t_1 - a)$ is the residue of some $e \in k$, so $\nu(d(t_1 - a) - e) > 0$ and $\nu(t_1 - (a + e/d)) > \gamma$. This is a contradiction.

(2) We first show that $U^{ac}$ lies in the closure of $U^{sep}$. Let $a \in U^{ac}$ be nonzero. Some power $q = p^m$ has $s_0 = a^q \in U^{sep}$. Let $\epsilon \in U$ with $\nu(\epsilon) > (q - 1)\nu(a)$. The monomials of $K_0 \subseteq U$ give such $\epsilon$ of arbitrarily large value. The polynomial $P = X^q - \epsilon X - s_0$ has the derivative $-\epsilon \ne 0$, so it is separable, and its roots are separable over $U(s_0)$, hence lie in $U^{sep}$. Let $y$ be a root. If $\nu(y) < \nu(a)$, then $\nu(\epsilon y) > (q - 1)\nu(a) + \nu(y) > q\nu(y)$ and $\nu(s_0) = q\nu(a) > q\nu(y)$, so $y^q$ alone has the least value in $P(y) = 0$, which is impossible. If $\nu(y) > \nu(a)$, then $\nu(y^q) > \nu(s_0)$ and $\nu(\epsilon y) > q\nu(a) = \nu(s_0)$, so $s_0$ alone has the least value, which is impossible. So $\nu(y) = \nu(a)$. Now $(y - a)^q = y^q - s_0 = \epsilon y$, so $\nu(y - a) = (\nu(\epsilon) + \nu(a))/q$, which is arbitrarily large. Let $s < \delta^{ac}$ be real, and take $a' \in U^{ac}$ with $\nu(t_1 - a') > s$ and $a \in U^{sep}$ with $\nu(a - a') > s$. Then $\nu(t_1 - a) > s$. $\square$

For a real number $s < \delta^{ac}$ let
$$D_s = \{a \in U^{ac} : \nu(t_1 - a) \ge s\}$$
be the disc of radius $s$ around $t_1$ in $U^{ac}$. By Lemma 9.17.8, part 2, $D_s \cap U^{sep}$ is not empty. For each $a \in D_s$ we have $D_s = \{b \in U^{ac} : \nu(b - a) \ge s\}$.

**Proposition 9.17.9 (discs and the group of $A(U)$).** Assume the data of T5-R. For a real number $s < \delta^{ac}$ let $H_s$ be the set of $\tau \in G$ with $\nu(\tau a - a) \ge s$, where $a \in D_s \cap U^{sep}$, and let $N(s)$ be the fixed field of $H_s$ in $U^{sep}$. Put
$$R = \{\tau \in G : \nu(t_1 - \tau a) = \nu(t_1 - a) \text{ for each } a \in U^{sep}\}.$$

1. $H_s$ does not depend on the choice of $a$. It is the set of $\tau \in G$ with $\tau(D_s) = D_s$. It is an open subgroup of $G$, so $N(s)$ is a finite separable extension of $N(U)$. If $s \le s'$, then $H_{s'} \subseteq H_s$ and $N(s) \subseteq N(s')$.
2. $R = \bigcap_{s < \delta^{ac}}H_s$, and $R = \operatorname{Gal}(U^{sep}/A(U))$. So $A(U) = \bigcup_{s < \delta^{ac}}N(s)$.
3. The following are equivalent: (a) $A(U) = N(U)$; (b) $H_s = G$ for each $s < \delta^{ac}$; (c) $\nu(t_1 - a) \le \mu_{N(U)}(a)$ for each $a \in U^{sep} \setminus N(U)$.
4. For $s < \delta^{ac}$ let $H^*_s$ be the set of $\tau \in G_{K^*}$ with $\tau(D_s) = D_s$, and put $R^* = \{\tau \in G_{K^*} : \nu(t_1 - \tau a) = \nu(t_1 - a) \text{ for each } a \in U^{ac}\}$. Then $R^* = \bigcap_sH^*_s$, and $R^* = \operatorname{Gal}(U^{ac}/\operatorname{IC}(K^*(t_1)/K^*))$. Under the restriction map $G_{K^*} \to G^r$, $H^*_s$ corresponds to $H_s \cap G^r$ and $R^*$ corresponds to $R \cap G^r$.

Status: a result of this project. The argument is the one in the proof of [Kuh10c, Lemma 3.7], written out in the form that we need. It uses Lemma 9.17.8, part 2, in parts 1 to 3 and in the last claim of part 4. That lemma now has an elementary proof, so the proposition does not use [Ax70]. It comes from the round 12 research notes, and the referee report on them checked it after two repairs, which we apply: the non-attainment comes first (Lemma 9.17.8), and $F^h$ is the fixed field of the decomposition group in $F^{sep}$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $a, b \in D_s \cap U^{sep}$. Then $\nu(a - b) \ge s$ and $\nu(\tau a - \tau b) = \nu(a - b) \ge s$. So $\nu(\tau a - a) \ge s$ if and only if $\nu(\tau b - b) \ge s$. The disc $\tau(D_s)$ is the disc of radius $s$ around $\tau a$, so $\tau(D_s) = D_s$ if and only if $\nu(\tau a - a) \ge s$. So $H_s$ is the stabilizer of $D_s$, a subgroup. It contains $\operatorname{Gal}(U^{sep}/N(U)(a))$, so it is open, and $N(s) \subseteq N(U)(a)$. Let $s \le s'$, and take $a' \in D_{s'} \cap U^{sep}$. Then $a' \in D_s$, and with $a'$ as the centre of both discs we get $H_{s'} \subseteq H_s$.

(2) Let $\tau \in R$, and let $a \in D_s \cap U^{sep}$. Then $\nu(t_1 - \tau a) = \nu(t_1 - a) \ge s$, so $\tau a \in D_s$ and $\tau \in H_s$. Conversely let $\tau \in H_s$ for each $s < \delta^{ac}$, and let $a \in U^{sep}$. Put $r = \nu(t_1 - a)$. By Lemma 9.17.8, part 1, $r < \delta^{ac}$. Choose $s'$ with $r < s' < \delta^{ac}$ and $b \in D_{s'} \cap U^{sep}$. Then $\nu(a - b) = r$, so $\nu(\tau a - \tau b) = r$. Also $\nu(\tau b - b) \ge s' > r$, because $\tau \in H_{s'}$. So $\nu(\tau a - b) = r$, and with $\nu(t_1 - b) \ge s' > r$ we get $\nu(t_1 - \tau a) = r$. So $\tau \in R$.

Now we identify $R$. Let $\Omega$ be the algebraic closure of $F$ in $\mathbb{M}$, and let $D$ be the set of $\sigma \in \operatorname{Aut}(\Omega/F)$ with $\nu \circ \sigma = \nu$. The henselization $F^h$ is the fixed field of $D$ in the separable closure $F^{sep}$ of $F$ in $\Omega$ [Kuh-book]. The field $U^{sep}$ lies in $F^{sep}$. Each $\sigma \in D$ maps $U^{sep}$ onto itself and preserves $\nu$ there, so its restriction lies in $G$. By Theorem 9.16.2, part 1, $A(U)$ is separable over $N(U)$, so $A(U) = U^{sep} \cap F^h$ is the fixed field of the restriction $\operatorname{res}(D)$ of $D$ to $U^{sep}$. We show that $\operatorname{res}(D) = R$.

If $\sigma \in D$ and $a \in U^{sep}$, then $\nu(t_1 - \sigma a) = \nu(\sigma(t_1 - a)) = \nu(t_1 - a)$. So $\operatorname{res}(D) \subseteq R$. Conversely let $\tau \in R$. First, $\nu(t_1 - \tau a) = \nu(t_1 - a)$ also for $a \in U^{ac}$. Indeed, put $r = \nu(t_1 - a)$, which is finite, and use Lemma 9.17.8, part 2, to take $a' \in U^{sep}$ with $\nu(a - a') > r$. Then $\nu(t_1 - a') = r$, so $\nu(t_1 - \tau a') = r$, and $\nu(\tau a - \tau a') = \nu(a - a') > r$ gives $\nu(t_1 - \tau a) = r$. The element $t_1$ is transcendental over $U^{sep}$, so $\tau$ extends to an automorphism $\tau_1$ of $U^{sep}(t_1)$ with $\tau_1t_1 = t_1$. Let $f \in U^{sep}[X]$ be nonzero, and write $f = c\prod_i(X - a_i)$ with $a_i \in U^{ac}$. Then
$$\nu(\tau_1f(t_1)) = \nu(\tau c) + \sum_i\nu(t_1 - \tau a_i) = \nu(c) + \sum_i\nu(t_1 - a_i) = \nu(f(t_1)).$$
So $\nu \circ \tau_1 = \nu$ on $U^{sep}(t_1)$. Extend $\tau_1$ to an automorphism $\sigma$ of $\Omega$, which is an algebraic closure of $U^{sep}(t_1)$. The valuations $\nu$ and $\nu \circ \sigma$ of $\Omega$ agree on $U^{sep}(t_1)$. Two extensions of a valuation to a normal extension are conjugate [Kuh-book], so $\nu \circ \sigma = \nu \circ \rho$ for some $\rho \in \operatorname{Aut}(\Omega/U^{sep}(t_1))$. Then $\sigma\rho^{-1}$ preserves $\nu$, fixes $t_1$ and $U$, hence $F$, and restricts to $\tau$ on $U^{sep}$. So $\tau \in \operatorname{res}(D)$.

So $R = \operatorname{res}(D)$, and $R$ is closed, because it is an intersection of open subgroups. By Galois theory $R = \operatorname{Gal}(U^{sep}/A(U))$. The subgroup $\bigcap_sH_s$ is the group of the compositum of the fields $N(s)$, and this compositum is the union, because the family is increasing. So $A(U) = \bigcup_sN(s)$.

(3) By part 2, (a) holds if and only if $R = G$, that is, if and only if $H_s = G$ for each $s$. Let (b) hold, and let $a \in U^{sep} \setminus N(U)$. Put $s = \nu(t_1 - a)$, which is less than $\delta^{ac}$ by Lemma 9.17.8, part 1. Then $a \in D_s$, and $H_s = G$ gives $\nu(\tau a - a) \ge s$ for each $\tau \in G$. So $\mu_{N(U)}(a) \ge s$. Conversely let (c) hold, and let $a \in D_s \cap U^{sep}$. If $a \in N(U)$, each $\tau$ fixes $a$. Otherwise $\nu(\tau a - a) \ge \mu_{N(U)}(a) \ge \nu(t_1 - a) \ge s$ for each $\tau$. So $H_s = G$.

(4) The same proofs work over the henselian field $K^*$, with $U^{ac}$ in place of $U^{sep}$, and with $h(K^*(t_1))$ in place of $F^h$. The field $U^{ac}$ is separable over $K^*$, and $\operatorname{IC}(K^*(t_1)/K^*) = U^{ac} \cap h(K^*(t_1))$. Here no density is needed, because the roots $a_i$ above lie in $U^{ac}$. For the last claim, let $\tau \in G_{K^*}$. If $\tau \in R^*$, its restriction lies in $R \cap G^r$. If the restriction lies in $R$, then $\tau \in R^*$ by the density argument in the proof of part 2. A centre $a \in D_s \cap U^{sep}$ serves for both $H^*_s$ and $H_s$. $\square$

**Theorem 9.17.10 (the two-way reduction of FIN).** Assume the data of T5-R. Then
$$\operatorname{IC}(K^*(t_1)/K^*) = A(U) \cdot K^*, \qquad [A(U) : N(U)] = [\operatorname{IC}(K^*(t_1)/K^*) : K^*],$$
where both degrees are finite and equal or both are infinite. So FIN at $U$ holds if and only if $\operatorname{IC}(K^*(t_1)/K^*)$ is finite over $K^*$.

Status: a result of this project. It uses Proposition 9.17.9, and through it the density of Lemma 9.17.8, part 2, which has an elementary proof, so it does not use [Ax70]. It comes from the round 12 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Proposition 9.17.9, part 4, $\operatorname{IC}(K^*(t_1)/K^*)$ is the fixed field in $U^{ac}$ of the group $R \cap G^r$, which acts on $U^{ac}$ through the unique extensions. Its fixed field in $U^{sep}$ is the compositum $B = A(U) \cdot U^r$ of the fixed fields of $R$ and of $G^r$, by Galois theory and Proposition 9.17.9, part 2. An element $y \in U^{ac}$ is fixed by $R \cap G^r$ if and only if $y^{p^n}$ is fixed for some, or each, $n$ with $y^{p^n} \in U^{sep}$. So the fixed field in $U^{ac}$ is the perfect hull $B^{1/p^\infty}$ of $B$. The field $B$ is separable algebraic over $U^r$, so $B = U^r(B^{p^n})$ for each $n$. Let $y^{p^n} \in B$, and write $y^{p^n} = \sum_iu_ib_i^{p^n}$ with $u_i \in U^r$ and $b_i \in B$. Then $y = \sum_iu_i^{1/p^n}b_i \in K^* \cdot B$. So $B^{1/p^\infty} = K^* \cdot B = A(U) \cdot K^*$. The equality of degrees is now Theorem 9.16.18, part 3. $\square$

**Remark 9.17.11 (what changes in Theorem 9.16.18).** Theorem 9.17.10 turns the inequality of Theorem 9.16.18, part 3, into an equality. Theorem 9.17.12 below turns part 4 into an equivalence, and its proof of the direction "$\delta^* = \delta^{ac}$ gives $A(U) = N(U)$" uses only the decomposition group and Theorem 9.16.18, parts 2 and 3. It does not use [Kuh10c, Lemma 3.7]. The research notes of round 12 also use the identity $R \cdot G^r = G$. We do not need it.

Status: a remark.

**Theorem 9.17.12 (the gap criterion).** Assume the data of T5-R, and put $I = \operatorname{IC}(K^*(t_1)/K^*)$.

1. For each real $s < \delta^{ac}$, $\operatorname{dist}(t_1, N(s) \cdot K^*) \ge s$. So $\operatorname{dist}(t_1, I) = \delta^{ac} = \operatorname{dist}(t_1, I^{ac})$.
2. Let $\delta^{ac} < \infty$. Then $t_1$ has transcendental type over $I$.
3. $A(U) = N(U)$ if and only if $\delta^* = \delta^{ac}$.
4. On (O2), $A(U) = N(U)$ if and only if $t_1$ has transcendental type over $K^*$. On (O1), with $F \subseteq \operatorname{cl}(t_2)$, $A(U) = N(U)$ if and only if $t_1 \in \widehat{K^*}$.

Status: a result of this project. Parts 1, 2 and the direction "$A(U) = N(U)$ gives $\delta^* = \delta^{ac}$" of part 3 use the density of Lemma 9.17.8, part 2, which has an elementary proof, so the theorem does not use [Ax70]. Part 2 agrees with [DG, Proposition 8.4] for our $t_1$ and the base $K^*$. It comes from the round 12 research notes, and the referee report on them checked it after a repair of a citation in part 2 and the addition of the converse in part 4, which we apply. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $K' = N(s) \cdot K^*$ is finite over $K^*$. By Lemma 9.17.1, part 2, it is a perfect tame base. As in the proof of Theorem 9.17.10, $K'$ is the fixed field in $U^{ac}$ of $H^*_s$, so $\operatorname{Aut}(U^{ac}/K') = H^*_s$. Take $a \in D_s$. Each $\tau \in H^*_s$ has $\nu(\tau a - a) \ge s$. So either $a \in K'$, or $\mu_{K'}(a) \ge s$ and Theorem 9.17.4 gives $\operatorname{dist}(a, K') \ge s$. In both cases, for each $\varepsilon > 0$ there is $c \in K'$ with $\nu(a - c) > s - \varepsilon$, and then $\nu(t_1 - c) > s - \varepsilon$. So $\operatorname{dist}(t_1, K') \ge s$. By Proposition 9.17.9, part 2, and Theorem 9.17.10, $K' \subseteq A(U) \cdot K^* = I$. So $\operatorname{dist}(t_1, I) \ge \delta^{ac}$. The reverse inequality holds because $I \subseteq I^{ac} = U^{ac}$.

(2) By part 1 and Lemma 9.17.8, part 1, $\nu(t_1 - I)$ has no largest element, its supremum is $\delta^{ac} < \infty$, and each $a \in I^{ac} = U^{ac}$ has $\nu(t_1 - a) < \delta^{ac}$. Lemma 9.16.11, part 1, shows that the approximation type of $t_1$ over $I$ is not algebraic, so it is transcendental. Also $t_1 \notin \hat I$, because $\delta^{ac} < \infty$.

(3) Let $\delta^* = \delta^{ac}$. Let $\tau \in G_{K^*}$ and $a \in U^{ac}$. By Lemma 9.17.8, part 1, $\nu(t_1 - a) < \delta^{ac} = \delta^*$, so there is $d \in K^*$ with $\nu(t_1 - d) > \nu(t_1 - a)$. Then $\nu(a - d) = \nu(t_1 - a)$. Also $\tau d = d$, so $\nu(\tau a - d) = \nu(a - d)$, and $\nu(t_1 - \tau a) = \nu(t_1 - a)$. So $R^* = G_{K^*}$. By Proposition 9.17.9, part 4, $I = K^*$, and Theorem 9.16.18, part 3, gives $A(U) = N(U)$.

Conversely let $\delta^* < \delta^{ac}$. By Lemma 9.17.8, part 2, there is $a \in U^{sep}$ with $s = \nu(t_1 - a) > \delta^*$. By Lemma 9.17.8, part 1, $s < \delta^{ac}$, so $a \in D_s$. For $d \in K^*$ we have $\nu(t_1 - d) \le \delta^* < s$, so $\nu(a - d) = \nu(t_1 - d)$. So $\operatorname{dist}(a, K^*) = \delta^*$, and $a \notin K^*$. Theorem 9.17.4 over $K^*$ gives $\mu_{K^*}(a) = \delta^* < s$. So some $\tau \in G_{K^*}$ has $\nu(\tau a - a) < s$, and its restriction to $U^{sep}$ is an element of $G^r \subseteq G$ that is not in $H_s$. So $H_s \ne G$, and Proposition 9.17.9, part 3, gives $A(U) \ne N(U)$.

(4) On (O2), $\delta^{ac} = \delta_1 < \infty$ (Remark 9.16.21, part 2). Let $A(U) = N(U)$. By part 3, $\delta^* = \delta^{ac} < \infty$. So $t_1 \notin \widehat{K^*}$, and by Theorem 9.16.18, part 4, $t_1$ has transcendental type over $K^*$. Conversely let $t_1$ have transcendental type over $K^*$. By Lemma 3.58.4, part 2, there is a pseudo Cauchy sequence $(c_\rho)$ in $K^*$ of transcendental type with the limit $t_1$ whose values $\gamma_\rho = \nu(t_1 - c_\rho)$ are cofinal in $\nu(t_1 - K^*)$. Each $\gamma_\rho$ is at most $\delta^*$. Suppose some $a \in U^{ac}$ has $\nu(t_1 - a) > \delta^*$. Then $\nu(a - c_\rho) = \gamma_\rho$ for each $\rho$, so $a$ is a limit of $(c_\rho)$. By Lemma 3.58.3, part 3, $a$ is transcendental over $K^*$, which is false. So $\delta^{ac} = \delta^*$, and part 3 gives $A(U) = N(U)$. On (O1), $\delta^{ac} = \infty$, and $\delta^* = \infty$ means $t_1 \in \widehat{K^*}$. $\square$

The direction "transcendental type over $K^*$ gives $\delta^* = \delta^{ac}$" of part 4 also follows from Lemma 9.16.11, part 1, as in the proof of Theorem 9.16.18, part 4. The argument above uses only Kaplansky's lemma.

A gap $\delta^* < \delta^{ac}$ does not give a Krasner approximant of $t_1$ over $K^*$, because by Theorem 9.17.4 the distance of an element of $U^{ac}$ to $K^*$ is $\mu_{K^*}$, which can be less than $\kappa_{K^*}$. It does give one over a finite extension of $K^*$.

**Proposition 9.17.13 (an Artin-Schreier step at the gap).** Assume the data of T5-R and $\delta^* < \delta^{ac}$. Then there are a finite extension $N' \subseteq U^{ac}$ of $K^*$ and an element $b \in U^{ac}$ with these properties: $N'(b)/N'$ is Galois of degree $p$, $\operatorname{dist}(t_1, N') = \delta^* = \kappa_{N'}(b)$, and $\nu(t_1 - b) > \delta^*$. So $b$ is a strict Krasner approximant of $t_1$ over $N'$, and $b \in \operatorname{IC}(N'(t_1)/N') \setminus N'$.

Status: a result of this project. It comes from the round 12 research notes, and the referee report on them checked it. The notes use [Kuh10c, Lemma 2.21] for the last step. We use Krasner's lemma in its place. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Take $a \in U^{ac}$ with $\nu(t_1 - a) > \delta^*$, and let $N$ be the normal closure of $K^*(a)$ over $K^*$. Take a chain $K^* = N_0 \subsetneq \cdots \subsetneq N_r = N$ as in Lemma 9.17.1, part 3. Then $\operatorname{dist}(t_1, N_0) = \delta^*$ and $\operatorname{dist}(t_1, N_r) \ge \nu(t_1 - a) > \delta^*$. Let $j$ be the least index with $\operatorname{dist}(t_1, N_j) > \delta^*$. Then $j \ge 1$. Put $N' = N_{j-1}$. Then $\operatorname{dist}(t_1, N') = \delta^*$, and $N'$ is a perfect tame base by Lemma 9.17.1, part 2. Take $b \in N_j$ with $\nu(t_1 - b) > \delta^*$. For $c \in N'$ we have $\nu(t_1 - c) \le \delta^* < \nu(t_1 - b)$, so $\nu(b - c) = \nu(t_1 - c)$. So $\operatorname{dist}(b, N') = \delta^*$, and $b \notin N'$. So $N'(b) = N_j$, which is Galois of degree $p$ over $N'$. Lemma 9.17.3 gives $\kappa_{N'}(b) = \operatorname{dist}(b, N') = \delta^*$. Let $H = h(N'(t_1))$. The conjugates of $b$ over $H$ are among its conjugates over $N'$, so $\nu(t_1 - b) > \nu(b - b')$ for each conjugate $b' \ne b$ over $H$. Krasner's lemma (Theorem 4.2.9) over $H$ gives $b \in H$. So $b \in N'^{ac} \cap H = \operatorname{IC}(N'(t_1)/N')$. $\square$

Proposition 9.17.13 starts from a gap. By Theorem 9.17.12, part 3, a gap is the same as $A(U) \ne N(U)$, so we cannot use the proposition to aim at $A(U) = N(U)$ directly. On (O2) the open content is the disc condition of Proposition 9.17.9, part 3. The proposition shows what a gap must look like: an Artin-Schreier step over a finite extension of $K^*$ over which $t_1$ has not yet moved closer.

**Remark 9.17.14 (Krasner numbers and dependent defect).** Over the complete field $L$, Lemma 9.14.11, part 3, gives $\operatorname{dist}(\beta_n, L) < \delta_{R_n} \le \kappa_L(\beta_n)$ for the closest roots $\beta_n$. Remark 9.14.12, part 1, notes that this inequality has the shape of a dependent Artin-Schreier defect [Kuh10b], that it holds on (O1-K) too, and that it does not separate the classes. So that remark draws no conclusion about dependent defect. Theorem 9.17.4 agrees with this. Over a perfect base each Artin-Schreier defect extension is independent [Kuh10b, Section 4.1, after Proposition 4.2], and yet $\operatorname{dist} < \kappa$ occurs (Examples 9.17.6 and 9.17.7). So over $K^*$ the inequality $\operatorname{dist} < \kappa$ says nothing about dependence. The number that governs distances over $K^*$ is $\mu_{K^*}$, and at a single Artin-Schreier step it is equal to $\kappa$ (Lemma 9.17.3 and Proposition 9.17.13). Corollary 9.15.10, part 3, which excludes an Artin-Schreier equality tower over $L$ under IMM, has no analogue over $K^*$ yet.

Status: a remark. It replaces Section 2.6 of the round 12 research notes, as the referee report on them asks.

### The continuous classes and the theorem of Ax, Sen and Tate

On (O1) we may assume $F \subseteq \operatorname{cl}(t_2)$, after a swap (Theorem 9.11.10, part 5). Then $t_1$ lies in the closure of $U^{ac}$, and the Galois group $G_{K^*}$ acts on $t_1$ by continuity. The theorem of Ax, Sen and Tate identifies the fixed points of this action, and it turns FIN into a statement about the orbit of $t_1$.

**Theorem 9.17.15 (Ax, Sen and Tate).** Let $K' \subseteq U^{ac}$ be a perfect field that contains $N(U)$. Each $\tau \in \operatorname{Aut}(U^{ac}/K')$ preserves $\nu$, so it extends by continuity to an automorphism $\hat\tau$ of $\operatorname{cl}(t_2)$ that preserves $\nu$. The set of $y \in \operatorname{cl}(t_2)$ with $\hat\tau y = y$ for each $\tau \in \operatorname{Aut}(U^{ac}/K')$ is the closure $\widehat{K'}$ of $K'$.

Status: known. This is the Theorem of [Ax70, p. 417], applied to the henselian field $K'$, whose algebraic closure is $U^{ac}$. Ax proves it for each henselian field with a nontrivial valuation, in each characteristic. In characteristic $p$ his proof (Section 3 of [Ax70]) uses only Proposition 2 of [Ax70], which is correct as printed (Remark 9.17.5). The research notes of round 12 apply it here, and the referee report on them checked this use. We do not reprove it.

This statement is not in Lean.

**Theorem 9.17.16 (FIN on (O1) and the orbit of $t_1$).** Assume the data of T5-R and $t_1 \in \operatorname{cl}(t_2)$. This holds on (O1) when $F \subseteq \operatorname{cl}(t_2)$. Put $I = \operatorname{IC}(K^*(t_1)/K^*)$.

1. $R^* = \{\tau \in G_{K^*} : \hat\tau t_1 = t_1\}$. So $\operatorname{Gal}(U^{ac}/I)$ is the stabilizer of $t_1$.
2. The numbers $[A(U) : N(U)]$, $[I : K^*]$, the number of elements of the orbit $\{\hat\tau t_1 : \tau \in G_{K^*}\}$ and $[\widehat{K^*}(t_1) : \widehat{K^*}]$ are all equal. If one of them is infinite, all are infinite. Here $[\widehat{K^*}(t_1) : \widehat{K^*}]$ is infinite if $t_1$ is transcendental over $\widehat{K^*}$.
3. FIN holds at $U$ if and only if $t_1$ is algebraic over $\widehat{K^*}$. Also $A(U) = N(U)$ if and only if $t_1 \in \widehat{K^*}$.

Status: a result of this project, relative to [Ax70, p. 417] through Theorem 9.17.15. It also uses Lemma 9.17.8, part 2, which has an elementary proof. It comes from the round 12 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $\tau \in R^*$. Take $a_n \in U^{ac}$ with $a_n \to t_1$. Then $\hat\tau t_1 = \lim\tau a_n$, and $\nu(t_1 - \tau a_n) = \nu(t_1 - a_n) \to \infty$. So $\hat\tau t_1 = t_1$. Conversely let $\hat\tau t_1 = t_1$, and let $a \in U^{ac}$. Then $\nu(t_1 - \tau a) = \nu(\hat\tau(t_1 - a)) = \nu(t_1 - a)$, so $\tau \in R^*$. Proposition 9.17.9, part 4, gives the second claim.

(2) Theorem 9.17.10 gives $[A(U) : N(U)] = [I : K^*]$. By part 1 and Galois theory, $[I : K^*]$ is the index of the stabilizer of $t_1$ in $G_{K^*}$, which is the number $n$ of elements of the orbit. Let $n$ be finite. Then $I$ is finite over $K^*$, so it is a perfect field that contains $N(U)$, and $\operatorname{Aut}(U^{ac}/I) = R^*$. By part 1 each element of $R^*$ fixes $t_1$, so Theorem 9.17.15 gives $t_1 \in \hat I$. The field $\widehat{K^*} \cdot I$ is finite over the complete field $\widehat{K^*}$, so it is complete, and it contains $I$. So $\hat I = \widehat{K^*} \cdot I$, and $[\widehat{K^*}(t_1) : \widehat{K^*}] \le [\hat I : \widehat{K^*}] \le [I : K^*] = n$. Now let $t_1$ be algebraic over $\widehat{K^*}$ with the minimal polynomial $P$ of degree $d$. Each $\hat\tau$ with $\tau \in G_{K^*}$ is continuous and fixes $K^*$, so it fixes $\widehat{K^*}$. So $\hat\tau t_1$ is a root of $P$, and $n \le d$. So $n$ is finite if and only if $t_1$ is algebraic over $\widehat{K^*}$, and then $n = d$.

(3) This follows from part 2. $\square$

We note four consequences. Let the data be as in Theorem 9.17.16.

- On (O1-K), FIN fails at $U$ (Corollary 9.16.4, part 1). So the orbit of $t_1$ under $G_{K^*}$ is infinite, and $I$ is infinite over $K^*$. On the fields of (O1-W, disc) with $\delta(F) = 1$, and so on Q3 (Definition 9.101.1, part 1), FIN fails at $U$ with no outside input (Corollary 9.103.16, part 1), and the same holds. On the bi-closed fields of (O1-W, disc) with $\delta(F) = 2$ this is open (Section 9.104).
- On (O1-W, cont), FIN fails at $U$ if and only if $t_1$ is transcendental over $\widehat{K^*}$. By Theorem 9.16.8, relative to [Du22, Theorem 6.2], and Proposition 9.16.10, part 2, this holds if and only if $\hat S_L$ is a closed subfield of $\hat F^p(x, t_2)$ transcendental over $L$.
- Let $t_1$ be transcendental over $\widehat{K^*}$. By Lemma 9.14.9 over the complete field $\widehat{K^*}$, for each $d$ the elements $a \in U^{ac}$ with $[K^*(a) : K^*] \le d$ have $\nu(t_1 - a)$ bounded. So the approximants of $t_1$ in $U^{ac}$ need unbounded degree over $K^*$.
- On (O2), Proposition 9.16.19 is vacuous. If $t_1$ were algebraic over $\widehat{K^*}$, it would lie in $\operatorname{cl}(t_2)$, because $\operatorname{cl}(t_2)$ is closed, algebraically closed and contains $\widehat{K^*}$. But $\delta^{ac} = \delta_1 < \infty$ on (O2) (Remark 9.16.21, part 2).

The bounded derivation $\partial_1$ of (O1-W, cont) does not give a bound on all of $F \cdot U^{sep}$.

**Proposition 9.17.17 (the derivation on $F \cdot U^{sep}$).** Assume the data of T5-R and $t_1 \in \operatorname{cl}(t_2)$. Let $D$ be the unique extension of $\partial_1$ to the separable algebraic extension $F \cdot U^{sep}$ of $F$. Then there is no real number $C'$ with $\nu(Dg) \ge \nu(g) - C'$ for each $g \in F \cdot U^{sep}$.

Status: a result of this project. It uses Lemma 9.17.8, part 2, which has an elementary proof, so it does not use [Ax70]. It comes from the round 12 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The derivation $\partial_1$ vanishes on $U$. Let $a \in U^{sep}$ have the minimal polynomial $f$ over $U$. Then $0 = D(f(a)) = f'(a)Da$, and $f'(a) \ne 0$, so $Da = 0$. Suppose that $C'$ exists. For $a \in U^{sep}$ we have $D(t_1 - a) = 1$, so $0 \ge \nu(t_1 - a) - C'$. So $\operatorname{dist}(t_1, U^{sep}) \le C'$. But $\operatorname{dist}(t_1, U^{sep}) = \delta^{ac} = \infty$ by Lemma 9.17.8, part 2. $\square$

So the argument of Proposition 9.16.10 works only inside $\hat F$, where $U^{sep}$ does not lie. There is no conflict on (O1-W, cont): $\partial_1$ is bounded on $F$, and its extension to $F \cdot U^{sep}$ is not.

### Two test fields and condition H2

The field $F_*$ of Theorem 9.8.15 and the field of Test 2 (Proposition 3.58.12) show a gap at the base $E = k(x, t_1)$. The field $F_*$ lies in cell 3 (Corollary 9.18.2), so it is not in cell 4 and not in (O). Whether the field of Test 2 lies in cell 4 is open. For a field $B$ in place of $U$ we write $K^*_B$ for the perfect hull of the absolute ramification field of $h(B)$, and $A(B)$ for the set of elements of $F^h$ that are algebraic over $B$. If $h(B)$ has the value group $\Gamma$ and the residue field $k$, the proof of Theorem 9.16.18, part 1, shows that $K^*_B$ is a perfect tame base.

**Proposition 9.17.18 (the gap in $F_*$ and in Test 2).** Let $p = 2$.

1. Let $F = F_*$, with $t_1 = \vartheta'^2 + \vartheta'$, $t_2 = \vartheta' + z$ and $\nu(z) = 1 + s_1 > 0$, and let $E = K_0(t_1)$. Then $\operatorname{dist}(t_2, K^*_E) = 0 < 2 = \operatorname{dist}(t_2, E^{ac})$, and $\vartheta' \in A(E) \setminus E^h$.
2. Let $F$ be the field of Test 2, with $t_1 = \vartheta^2 + \vartheta$, $t_2 = \vartheta + z$, $\nu(z) > 0$ and $z$ transcendental over $K_0(\vartheta)$, and let $E = K_0(t_1)$. We compute in an algebraically closed complete field that contains $H$. Then $\operatorname{dist}(t_2, K^*_E) = 0 < \nu(z) \le \operatorname{dist}(t_2, E^{ac})$, and $\vartheta \in A(E) \setminus E^h$.
3. Let $F = F_*$ and $U = K_0(t_2)$. Then $F_*$ is a field of data of T5-R, and $\operatorname{dist}(t_1, U^{ac}) < \infty$. For $B = K^*_U$ and for $B = U^{ac}$ we have $\operatorname{dist}(t_1, B) = \operatorname{dist}(z, B) \ge 2$. So $A(U) = N(U)$ if and only if $\operatorname{dist}(z, K^*_U) = \operatorname{dist}(z, U^{ac})$. By Theorem 9.18.1 both distances are $2$, so $A(U) = N(U)$ for $F_*$.

Status: a result of this project. It comes from the round 12 research notes, and the referee report on them checked it. The notes use [Kuh10c, Lemma 2.21] for the Krasner steps, and we use Krasner's lemma. Theorem 9.17.12 is not used at the base $E$, because the data with $t_1$ and $t_2$ exchanged have not been checked for these fields. For Test 2 we cite Proposition 3.58.12, part 3, for the defect. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We have $E(\vartheta') = K_0(\vartheta')$, so $E^{ac} = K_0(\vartheta')^{ac}$. For $a \in E^{ac}$ we have $t_2 - (\vartheta' + a) = z - a$. By Lemma 9.8.14, part 1, $\nu(z - a) < 2$, and by Lemma 9.8.14, part 3, the elements $z_N \in K_0$ have $\nu(z - z_N) \to 2$. So $\operatorname{dist}(t_2, E^{ac}) = 2$. The field $h(E)$ has the value group $\Gamma$ and the residue field $k$, so $K^*_E$ is a perfect tame base. Suppose that $\vartheta' \in K^*_E$. The element $\vartheta'$ is separable over $h(E)$, and $K^*_E$ is purely inseparable over the absolute ramification field $E^r$ of $h(E)$. So $\vartheta' \in E^r$, and $h(E)(\vartheta')/h(E)$ is a finite subextension of a tame extension, so it is defectless. This contradicts Theorem 9.8.15, part 1. So $\vartheta' \notin K^*_E$, and $\vartheta'^2 + \vartheta' = t_1 \in K^*_E$. Lemma 9.17.2 over $K^*_E$ gives $\nu(\vartheta' - c) < 0$ for each $c \in K^*_E$ and $\operatorname{dist}(\vartheta', K^*_E) = 0$. Since $\nu(z) > 0$, $\nu(t_2 - c) = \nu(\vartheta' - c)$ for each $c \in K^*_E$, and $\operatorname{dist}(t_2, K^*_E) = 0$. The conjugate of $\vartheta'$ over $F^h$, if it is not $\vartheta'$, is $\vartheta' + 1$, and $\nu(t_2 - \vartheta') = \nu(z) > 0 = \nu(1)$. Krasner's lemma (Theorem 4.2.9) over $F^h$ gives $\vartheta' \in F^h$. So $\vartheta' \in A(E)$. By Theorem 9.8.15, part 1, $\vartheta' \notin E^h$.

(2) By Proposition 3.58.12, part 3, $\vartheta \notin E^h$, and $h(E)(\vartheta)/h(E)$ has defect $2$. The argument of part 1 gives $\vartheta \notin K^*_E$ and $\operatorname{dist}(t_2, K^*_E) = 0$. Also $\vartheta \in E^{ac}$, so $\operatorname{dist}(t_2, E^{ac}) \ge \nu(t_2 - \vartheta) = \nu(z)$. Krasner's lemma over $F^h$ gives $\vartheta \in A(E)$, as in part 1.

(3) By Theorem 9.8.15, part 1, $F_*$ is a field of data of Target T5 with $\lambda_2 = -1 < \infty$. By Theorem 9.8.15, part 4, $\vartheta' \notin \operatorname{cl}(t_2)$. The field $\operatorname{cl}(t_2)$ is algebraically closed, and $\vartheta'$ is algebraic over $K_0(t_1)$, so $t_1 \notin \operatorname{cl}(t_2)$, and $\operatorname{dist}(t_1, U^{ac}) < \infty$. In characteristic $2$ we have $t_1 = (t_2 + z)^2 + (t_2 + z) = t_2^2 + t_2 + z^2 + z$, and $t_2^2 + t_2 \in U \subseteq B$. So $\operatorname{dist}(t_1, B) = \operatorname{dist}(z^2 + z, B)$. Let $B$ be one of the two fields. It is henselian and contains $K_0$. Let $c \in B$ with $\gamma = \nu(z - c) > 0$. Then $\nu((z^2 + z) - (c^2 + c)) = \nu((z - c)^2 + (z - c)) = \gamma$. Conversely let $d \in B$ with $\gamma = \nu(z^2 + z - d) > 0$. Then $\nu(d) > 0$, because $\nu(z^2 + z) = \nu(z) > 0$. The residue polynomial of $X^2 + X - d$ is $X^2 + X$, with the simple roots $0$ and $1$. By Hensel's lemma $X^2 + X - d$ has two roots in $B$. If $z'$ is one of them, then $(z - z')^2 + (z - z') = z^2 + z - d$, so $z - z'$ is a root of $X^2 + X - (z^2 + z - d)$. The roots of this polynomial have the values $\gamma$ and $0$. For one of the two roots $z'$ we get $\nu(z - z') = \gamma$. Since $\nu(z - 0) = \nu(z) > 0$ and $\nu(z^2 + z - 0) = \nu(z) > 0$, both distances are positive, and so $\operatorname{dist}(z^2 + z, B) = \operatorname{dist}(z, B)$. The elements $z_N \in K_0 \subseteq B$ give $\operatorname{dist}(z, B) \ge 2$. Theorem 9.17.12, part 3, finishes the proof. $\square$

Part 3 alone does not decide whether $A(U) = N(U)$ for $F_*$; Theorem 9.18.1 does. By Example 9.11.16, $F_*$ is not in (O), and by Corollary 9.18.2 it lies in cell 3. So Proposition 9.17.18 tests the method, and it says nothing about (O).

**Remark 9.17.19 (condition H2 and the base $K^*$).** A root of condition H2 on side 1 is a root $\eta \in F^h$ of a polynomial $g$ of Setting S over $E = k(x, t_1)$. By Proposition 3.59.4, part 3, $g$ is irreducible over $E^h$ of degree $d \ge 2$, so $\eta \in A(E) \setminus E^h$. In the same way a root of condition H2 on side 2 lies in $A(U) \setminus N(U)$, and then $\delta^* < \delta^{ac}$ by Theorem 9.17.12, part 3. In $F_*$ the element $\vartheta'$ is a root of condition H2 on side 1 (Example 9.11.16, part 3), and part 1 of Proposition 9.17.18 shows the gap that it gives. In Test 2 the element $\vartheta$ is a root of condition H2 on side 1 only if $z$ is dense or of transcendental type over $K_0(\vartheta)$. Proposition 3.58.12 does not give this for each choice of $z$, so part 2 of Proposition 9.17.18 claims only $\vartheta \in A(E) \setminus E^h$. On (O) this mechanism is limited. By Theorem 9.11.10, part 4, there is no root of condition H2 on either side on (O2). On (O1) with $F \subseteq \operatorname{cl}(t_2)$, a root on side 2 gives $F \subseteq \operatorname{cl}(t_1)$, so $t_2 \in \operatorname{cl}(t_1)$ and $t_1 \in \operatorname{cl}(t_2)$, and $\operatorname{cl}(t_1) = \operatorname{cl}(t_2)$. So on (O2) a gap $\delta^* < \delta^{ac}$ cannot come from a root of condition H2. Since $F_*$ lies in cell 3 (Corollary 9.18.2), its gap at $E$ lies outside cell 4, and it only tests the method. Proposition 9.18.9 gives a polynomial of Setting S from a gap in a special affine case, but it does not show that its root is a root of condition H2.

Status: a remark. The referee report on the round 12 research notes asks for it.

### Twisted Artin-Schreier towers

By Proposition 9.16.24, FIN fails at some $k(x, u)$ if and only if (IT') holds for some $h(k(x, u))$. Here we test one way to build (IT'): Artin-Schreier towers in a Hahn field with monomial twists, as in the secondary target after Question 9.16.27. We show that such a tower cannot exist if its values stay away from $0$.

Let $\gamma_1, \dots, \gamma_m$ be real numbers that are linearly independent over $\mathbb{Q}$, let $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$, and let $H = k((t^\Gamma))$ be the Hahn field with the valuation $\nu$ given by the least exponent. Put $x_i = t^{\gamma_i}$ and $K_0 = k(x) \subseteq H$. A *monomial* is an element $ct^\gamma$ with $c \in k^\times$ and $\gamma \in \Gamma$. Each monomial lies in $K_0$, because $t^\gamma$ is a Laurent monomial in the $x_i$. The field $H$ is maximal, hence henselian, and it has the value group $\Gamma$ and the residue field $k$.

**Proposition 9.17.20 (twisted towers).** Let $u \in H$ be transcendental over $K_0$ with $\operatorname{dist}(u, K_0) < \infty$, and put $U = K_0(u)$. Take $h(U)$ inside $H$.

1. Let $B$ be the set of elements of $H$ that are separable algebraic over $U$. Then $B$ is a separable immediate algebraic extension of $h(U)$. Let $[B : h(U)] = \infty$, and assume that there is an embedding of the valued field $U$ into $\mathbb{M}$ over $K_0$. Then (IT') holds for the image of $h(U)$, and Proposition 9.16.24, part 2, gives data with $[A(U) : N(U)] = \infty$.
2. Let $\theta_0 = u$, and let $\theta_1, \theta_2, \dots \in H$ satisfy $\theta_{n+1}^p - \theta_{n+1} = \pi_n\theta_n$ with monomials $\pi_n$. Put $\mu_n = \nu(\theta_n)$. Then each $\theta_n$ lies in $B$, and $h(U)(\theta_0, \dots, \theta_{n+1})$ has the degree $1$ or $p$ over $h(U)(\theta_0, \dots, \theta_n)$. If $\nu(\pi_n\theta_n) \ge 0$, the degree is $1$. If $\mu_{n+1} < 0$, then $p\mu_{n+1} = \nu(\pi_n) + \mu_n$.
3. Let $\theta_n$ be as in part 2. Then there is no $n_0$ with $\sup_{n > n_0}\mu_n < 0$.
4. Let $\theta_n$ be as in part 2. Then $\limsup_n\mu_n \ge 0$. So either $\mu_n \ge 0$ for infinitely many $n$, or $\mu_n < 0$ for all large $n$ and $\limsup_n\mu_n = 0$.

Status: a result of this project. It comes from the round 12 research notes, and the referee report on them checked it after two repairs, which we apply: the normalization in part 3 is Remark 9.13.4, part 1, and part 4 says $\limsup_n\mu_n \ge 0$ with its two cases. Part 1 gives only one direction. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $H$ is henselian, so it contains $h(U)$. The set $B$ is a field that is separable algebraic over $h(U)$. The value group of $B$ lies in $\Gamma$, which is the value group of $K_0$, and its residue field is $k$. So $B/h(U)$ is immediate. Let $\iota$ be the embedding. It extends to $h(U)$, and then to $B$, because $\mathbb{M}$ is algebraically closed. The valuation of $h(\iota U)$ extends in a unique way to $\iota B$, so $\iota$ preserves $\nu$ on $B$. So $\iota B$ is an infinite separable immediate algebraic extension of $h(\iota U)$ in $\mathbb{M}$, and Lemma 9.16.23 gives (IT'). The element $\iota u$ satisfies the hypotheses of Proposition 9.16.24, because $K_0(u)/K_0$ is immediate and $\operatorname{dist}(u, K_0) < \infty$.

(2) Each $\theta_{n+1}$ is a root of a separable Artin-Schreier polynomial over $U(\theta_0, \dots, \theta_n)$, so by induction it lies in $B$. An Artin-Schreier polynomial is irreducible or a product of linear factors, because its roots are $\theta_{n+1} + i$ with $i \in \mathbb{F}_p$. So the degree is $1$ or $p$. Let $b = \pi_n\theta_n$ with $\nu(b) \ge 0$. The residue polynomial of $X^p - X - b$ has $p$ simple roots in the algebraically closed field $k$, and the field $h(U)(\theta_0, \dots, \theta_n)$ is henselian, so Hensel's lemma gives a root there. Let $\mu_{n+1} < 0$. Then $\nu(\theta_{n+1}^p) < \nu(\theta_{n+1})$, so $p\mu_{n+1} = \nu(\pi_n\theta_n)$.

(3) Suppose that $\mu_n < 0$ for $n > n_0$ and $\sigma = \sup_{n > n_0}\mu_n < 0$. Put $n_1 = n_0 + 1$. For $n \ge n_1$ we have $\theta_n \ne 0$, $\mu_n \in \Gamma$ and, by part 2, $p\mu_{n+1} = \nu(\pi_n) + \mu_n$. Write $\pi_n = e_nt^{g_n}$ with $e_n \in k^\times$. Put $\rho_{n_1} = t^{\mu_{n_1}}$, and if $\rho_n = f_nt^{\mu_n}$ with $f_n \in k^\times$, put $\rho_{n+1} = (e_nf_n)^{1/p}t^{\mu_{n+1}}$. This is a monomial, because $k$ is perfect and $\mu_{n+1} \in \Gamma$. Then $\rho_{n+1}^p = e_nf_nt^{g_n + \mu_n} = \pi_n\rho_n$. Put $s_n = \theta_n/\rho_n$ and $c_n = \rho_{n+1}^{1-p}$ for $n \ge n_1$. Then $\nu(s_n) = 0$, $c_n \in K_0$, and $\nu(c_n) = (p - 1)(-\mu_{n+1}) \ge \beta = (p - 1)(-\sigma) > 0$. Remark 9.13.4, part 1, with $b_n = \rho_n$ and $a_n = \pi_n\theta_n = \rho_{n+1}^p\theta_n/\rho_n$, gives
$$s_n = s_{n+1}^p - c_ns_{n+1} \quad (n \ge n_1).$$
We apply Theorem 9.13.1 to $V = H$ with $e_n = 1$ and $\varphi_n(Y) = Y^p - c_nY$, to the tower $(s_{n_1 + j})_{j \ge 0}$. Condition (V1) holds, because an element of $\Gamma$ that lies in $p^j\Gamma$ for each $j$ has coordinates divisible by each $p^j$, so it is $0$. Condition (V2) holds with the field $k$ of constants. Let $N$ be the closure of $K_0$ in $H$. It is closed, and it contains $k$ and each $c_n$. Theorem 9.13.1, part 3, gives $s_{n_1} \in N$, so $\theta_{n_1} = \rho_{n_1}s_{n_1} \in N$. For $n < n_1$ we have $\theta_n = (\theta_{n+1}^p - \theta_{n+1})/\pi_n$, so by downward induction $u = \theta_0 \in N$. Then $\operatorname{dist}(u, K_0) = \infty$, a contradiction.

(4) If $\limsup_n\mu_n < 0$, there is $n_0$ with $\sup_{n > n_0}\mu_n < 0$, against part 3. If $\mu_n < 0$ for all large $n$, then $\limsup_n\mu_n \le 0$, so it is $0$. $\square$

In the second case of part 4 the normalization of part 3 works from some $n_1$ on, and $\liminf_n\nu(c_n) = 0$. Theorem 9.13.1 then needs a finer look.

**Remark 9.17.21 (resonance).** Let $\mu_n < 0$ for $n \ge n_1$, and let $s_n$ and $c_n$ be as in the proof of Proposition 9.17.20, part 3. Then $\nu(c_n) > 0$ and $\nu(s_n) = 0$. Let $a_n \in k^\times$ have the residue of $s_n$. Since $\nu(c_ns_{n+1}) > 0$, the relation $s_n = s_{n+1}^p - c_ns_{n+1}$ gives $a_n = a_{n+1}^p$. Put $r_n = s_n - a_n$ and $w_n = \nu(r_n) > 0$. Then
$$r_n = r_{n+1}^p - c_na_{n+1} - c_nr_{n+1}.$$
The term $c_na_{n+1}$ has the value $\nu(c_n)$, and $\nu(c_nr_{n+1}) > \nu(c_n)$. So $\nu(c_n) \ge \min(w_n, pw_{n+1})$. Hence $\inf_nw_n > 0$ if and only if $\inf_n\nu(c_n) > 0$: one direction follows from this inequality, and the other is Theorem 9.13.1, part 2. In the second case of Proposition 9.17.20, part 4, $\liminf_n\nu(c_n) = 0$, so $\liminf_nw_n = 0$. So the constants $a_n$ are poor approximations of $s_n$ for infinitely many $n$, and an argument that excludes these towers must use deeper approximations of $s_n$. For example, it may start the iteration of the proof of Theorem 9.13.1, part 3, at a level that depends on $n$. We do not know whether such towers exist.

Status: a remark. The computation is direct. It comes from the referee report on the round 12 research notes, which also shows that a summability condition on the $\nu(c_n)$ that the notes suggest is not supported. We do not use it.

### The map of cell 4 and the next target

We update the map of Section 9.16. The conventions are those of Section 9.16: the first column names the class up to the swap of $t_1$ and $t_2$, $U = k(x, t_2)$, $L = L_{t_2}$, and on (O1) we take $F \subseteq \operatorname{cl}(t_2)$. On each class, $t_1$ has algebraic type over $U$, $N(U)$ and $L$ (Corollary 9.16.12, part 1), FIN at $U$ holds if and only if $\operatorname{IC}(K^*(t_1)/K^*)$ is finite over $K^*$ (Theorem 9.17.10), and $A(U) = N(U)$ if and only if $\delta^* = \delta^{ac}$ (Theorem 9.17.12, part 3).

| Class | Derivations | What is known |
|---|---|---|
| (O2) | $\partial_1$ and $\partial_2$ continuous | $[\hat F : \hat F^p] = p^{m+2}$ (Corollary 9.12.3, part 1). $\operatorname{dist}(t_1, \hat S_L) \le \delta_1$ and $\hat S_L \subseteq \hat F^p(x, t_2)$ (Proposition 9.16.10). $\delta^{ac} = \delta_1$. $A(U) = N(U)$ if and only if $\delta^* = \delta_1$, if and only if $t_1$ has transcendental type over $K^*$, if and only if each disc $D_s$ is stable under $G$ (Theorem 9.17.12 and Proposition 9.17.9). $t_1$ is transcendental over $\widehat{K^*}$, so Proposition 9.16.19 is vacuous (Section 9.17). There is no root of condition H2, so the mechanism of $F_*$ (a cell 3 field) and of Test 2 does not give a gap (Remark 9.17.19). Under FIN a change of the generator $t_2$ removes the gap at the base (Remark 9.18.13, with unchecked clauses). FIN is open, and M($F$) is Question 9.11.18. |
| (O1-K) | $\partial_1$ not continuous | FIN fails at $k(x, t_2)$ with no outside input (Corollary 9.16.4, part 1). So $\operatorname{IC}(K^*(t_1)/K^*)$ is infinite over $K^*$, and the orbit of $t_1$ under $G_{K^*}$ is infinite (Theorems 9.17.10 and 9.17.16). Whether the class is empty is Question 9.11.19. |
| (O1-W, disc) | $\partial_1$ not continuous | FIN fails at $k(x, t_2)$ when $\delta(F) = 1$, with no outside input (Corollary 9.103.16, part 1). So then the orbit of $t_1$ under $G_{K^*}$ is infinite (Theorem 9.17.16). This holds on Q3. On the bi-closed part with $\delta(F) = 2$ it is open (Section 9.104). If $F \not\subseteq \operatorname{cl}(t_1)$, then $[\hat F : \hat F^p] = p^{m+1}$ (Corollary 9.12.3, part 3). |
| (O1-W, cont) | $\partial_1$ continuous | $[A(U) : N(U)]$ is the number of elements of the orbit of $t_1$ under $G_{K^*}$, and it is the degree of $t_1$ over $\widehat{K^*}$. FIN holds if and only if $t_1$ is algebraic over $\widehat{K^*}$, and $A(U) = N(U)$ if and only if $t_1 \in \widehat{K^*}$ (Theorem 9.17.16). FIN fails if and only if $\hat S_L$ is a closed subfield of $\hat F^p(x, t_2)$ transcendental over $L$, relative to [Du22]. The extension of $\partial_1$ to $F \cdot U^{sep}$ is not bounded (Proposition 9.17.17). If $\partial_2$ is not continuous, FIN fails at $k(x, t_1)$ when $\delta(F) = 1$ (Corollary 9.15.18, part 2), and this is open when $\delta(F) = 2$. M($F$) is Question 9.11.20. |

On (O2) the question is now one about discs: is each disc $D_s$ around $t_1$ in $U^{ac}$ stable under $G$? By Proposition 9.17.13, a disc that is not stable gives an Artin-Schreier step with a Krasner approximant of $t_1$ over a finite extension of $K^*$. The next target is to bring this step down to a finite extension of $N(U)$ and to compare it with the exclusion of condition H2 on (O2).

**Question 9.17.22 (the next target).** Let $U = k(x, t_2)$.

1. Let $F$ lie in (O2). Is each disc $D_s$ with $s < \delta_1$ stable under $G$? Equivalently, is $\delta^* = \delta_1$? Section 9.18 writes $\delta^*$ as a Frobenius limit (Proposition 9.18.7), explains why this equality for a fixed generator $t_2$ is hard (Remark 9.18.12), and proposes FIN at $U$ in its place (Question 9.18.21).
2. For the field $F_*$, is $\operatorname{dist}(z, K^*_U) = \operatorname{dist}(z, U^{ac})$? Equivalently (Proposition 9.17.18, part 3), is $A(U) = N(U)$? Theorem 9.18.1 answers yes: both distances are $2$.
3. In the setting of Proposition 9.17.20, is there an element $u$ with $[B : h(U)] = \infty$?
4. Let $F$ lie in (O1-W, cont). Is the orbit of $t_1$ under $G_{K^*}$ finite?

Status: open.

This statement is not in Lean.

*A strategy for Question 9.17.22.* We state a plan, and we prove none of its steps. It comes from the referee report on the round 12 research notes.

1. A finite level. In Proposition 9.17.13 write $N' = K^* \cdot U_1$ with a finite separable extension $U_1$ of $N(U)$, and $N_j = N'(\theta)$ with $\theta^p - \theta = c \in N'$. Replace $c$ by $c^{p^k}$ and $\theta$ by $\theta^{p^k}$ to put the equation over $U_2 = U_3 \cdot U_1$, where $U_3 \subseteq U^r$ is finite and tame over $N(U)$. The field $N_j$ does not change. The approximant $b$ of Proposition 9.17.13 must then be replaced by an element of $U_2(\theta)$ inside the Krasner radius. Check whether Lemma 9.17.3 still holds over the field $U_2$, which is not perfect. Part 1 should start here.
2. A polynomial of Setting S. If step 1 works, it gives an Artin-Schreier polynomial over $U_2$ with a root in $h(U_2(t_1))$ and a Krasner condition. By Proposition 9.5.2, part 2, with $t_1$ and $t_2$ exchanged, this is a polynomial of Setting S on side 2 over $U_2$ with condition (K).
3. The exclusion of condition H2. Extend Theorem 9.11.10, part 4, from polynomials $P(X) - t_2$ over $k(x)$ to Artin-Schreier polynomials over finite extensions of $N(U)$. The new root $\theta$ has $t_2 \in K_0(\theta)^{ac}$, so $\operatorname{dist}(t_1, K_0(\theta)^{ac}) = \delta^{ac}$, and the question for $t_1 - \theta$ is again a gap question, one level up. Decide whether this recursion stops. Each level is a finite extension of $K^*$ (Theorem 9.17.10).
4. Calibration with $F_*$. Compute the two distances of part 2 from the explicit $z$ of Theorem 9.8.15. Both are at least $2$. If they differ, a gap on side 2 occurs together with $\tau(F) = 2$, and step 3 must use the exclusion of condition H2 in an essential way. If they agree, the gap of $F_*$ is on side 1 only. Theorem 9.18.1 carries out this step: the distances agree, so the gap of $F_*$ is on side 1 only.
5. Towers. For part 3, take $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt 2$, $p = 2$, and negative $\mu_n \in \Gamma$ with $\mu_n \to 0$. Test whether $s_0$ can lie in the image of each composite $\varphi_0 \circ \cdots \circ \varphi_{N-1}$ on $H$ without lying in the closure of $K_0$. For a proof that excludes such towers, start the iteration of Theorem 9.13.1, part 3, at a level $N(n)$ where $w_N$ is not small compared with the $\nu(c_l)$ for $n \le l < N$ (Remark 9.17.21).
6. Orbits. For part 4, combine the bound for $\partial_1$ with Proposition 9.16.10 and Lemma 9.14.9 over $\widehat{K^*}$. If the points $\hat\tau t_1$ of the orbit satisfy the same derivation bound, Lemma 9.14.9 may give finitely many of them. This step is speculative, and Proposition 9.17.17 shows that the bound does not hold on all of $F \cdot U^{sep}$.

### Exercises

1. Let $k$ be algebraically closed of characteristic $p$, and let $\theta$ be a root of $X^p - X - y^{-1}$ over the field $k((y))$, which is complete and not perfect. Show that $\operatorname{dist}(\theta, k((y))) = -1/p$ and that the supremum is attained. Which hypothesis of Lemma 9.17.2 fails? Hint: $\nu(\theta) = -1/p$ and $\nu(c) \in \mathbb{Z} \cup \{\infty\}$ for $c \in k((y))$.
2. Let $p \ge 3$, let $P$ and $\alpha_1$ be as in Example 9.17.6, and put $b = \alpha_1^2$. Show that $\operatorname{dist}(b, P) = -1/p$. Hint: $(\alpha_1 + i)^2 - \alpha_1^2 = 2i\alpha_1 + i^2$, and use Lemma 9.17.3.
3. In Example 9.17.6, show that $\alpha_1 + \alpha_2$ has degree $p$ over $P$ and that $\operatorname{dist}(\alpha_1 + \alpha_2, P) = 0$. Hint: $(\alpha_1 + \alpha_2)^p - (\alpha_1 + \alpha_2) = (1 + \lambda)y^{-1}$, and $1 + \lambda \ne 0$.
4. Show that a closed subgroup of finite index in a profinite group is open. Use this to show that the group $R$ of Proposition 9.17.9 is open in $G$ if $[A(U) : N(U)] < \infty$. Hint: the complement is a finite union of closed cosets.
5. Let $\theta_n$, $\rho_n$, $s_n$ and $c_n$ be as in the proof of Proposition 9.17.20, part 3. Verify $s_n = s_{n+1}^p - c_ns_{n+1}$ directly. Hint: divide $\theta_{n+1}^p - \theta_{n+1} = \pi_n\theta_n$ by $\rho_{n+1}^p = \pi_n\rho_n$.
6. Let $K$ be a perfect tame base, let $a \in K^{ac} \setminus K$, and let $c, d \in K$ with $c \ne 0$. Show that $\mu_K(ca + d) = \nu(c) + \mu_K(a)$, and that $\operatorname{dist}(ca + d, K) = \nu(c) + \operatorname{dist}(a, K)$. Check that this agrees with Theorem 9.17.4. Hint: the conjugates of $ca + d$ are $ca' + d$.
7. In Example 9.17.7, show that $\nu(\eta) = -3/4$, and show without Theorem 9.17.4 that $\nu(\eta - c) \le -1/2$ for each $c \in P$. Hint: apply $\tilde\sigma$ to $\eta - c$, and use $\tilde\sigma\eta - \eta = \alpha + e$.
8. Let $K$ be a perfect tame base, and let $\theta^p - \theta = b \in K$ with $\theta \notin K$. Show that $K(\theta)/K$ is an immediate extension of degree $p$ with defect $p$. Hint: Lemma 9.17.1, part 1, and Theorem 3.1.4.

### What this section does not prove

- It does not prove FIN of Question 9.7.4 at any base on (O), and it gives no field where FIN fails.
- It does not decide whether $\delta^* = \delta_1$ on (O2), or whether the orbit of $t_1$ under $G_{K^*}$ is finite on (O1-W, cont).
- It does not decide whether the field of Test 2 lies in cell 4. Section 9.18 shows that $A(U) = N(U)$ for $F_*$ and that $F_*$ lies in cell 3.
- It does not prove (IT') for any $h(k(x, u))$ with value group $\mathbb{Z}^m$, and it does not exclude the towers of Proposition 9.17.20 with $\limsup_n\mu_n \ge 0$.
- It does not prove that $\operatorname{dist}(a, K) = \mu_K(a)$ over a henselian base that is not a perfect tame base. Remark 9.17.5 states the supremum form of [Ax70] in general, and we prove it only for perfect tame bases.
- It does not reprove the theorem of Ax, Sen and Tate [Ax70]. It does not check [DG, Proposition 8.4], [Kuh10b, Lemma 2.14(k)] or [ER2, Lemma 5.1].
- It does not prove M on any class of cell 4.
- It does not prove $\mathrm{Res}(p, 4)$, or local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Lemma 9.17.1 is standard. We give a full proof. Theorem 9.17.15 is known [Ax70], and part 2 of Lemma 9.17.8 is part of the same theorem of [Ax70]. We give an elementary proof of it.
- Lemmas 9.17.2 and 9.17.3, Theorem 9.17.4, Proposition 9.17.13, Proposition 9.17.18 and Proposition 9.17.20 are results of this project with complete proofs. They rest on the statements of other sections that they cite.
- Proposition 9.17.9, Theorem 9.17.10, Theorem 9.17.12 and Proposition 9.17.17 are results of this project. They use the density of the separable closure only through Lemma 9.17.8, part 2, which has an elementary proof, so they do not use [Ax70]. Theorem 9.17.16 is a result of this project relative to [Ax70, p. 417] through the theorem of Ax, Sen and Tate (Theorem 9.17.15). The direction "$\delta^* = \delta^{ac}$ gives $A(U) = N(U)$" of Theorem 9.17.12, part 3, needs neither, and it no longer needs [Kuh10c, Lemma 3.7]. The consequence after Theorem 9.17.16 on (O1-W, disc) holds at $\delta(F) = 1$ with no outside input (Corollary 9.103.16, part 1), so on Q3, and it is open on the bi-closed part with $\delta(F) = 2$ (Section 9.104). The statement on $\hat S_L$ is relative to [Du22, Theorem 6.2].
- Examples 9.17.6 and 9.17.7 are computations. Remarks 9.17.5, 9.17.11, 9.17.14, 9.17.19 and 9.17.21 are remarks. Question 9.17.22 is open, and the strategy after it is a plan. Section 9.18 answers its part 2 (Theorem 9.18.1).
- A reading inside the project (research notes, round 12, with a referee report on them) checked the proofs of these statements in an earlier form. This section makes these repairs. Lemma 9.17.1, part 3, cites [ER2, Lemma 5.1] only for the tower of steps of degree $p$, and the normal series of a $p$-group for the Galois property of $N_1$. Remark 9.17.5 says that two statements of [Ax70] are false as printed and that the supremum form holds. Lemma 9.17.8 comes before Proposition 9.17.9. Proposition 9.17.9 takes $F^h$ as the fixed field of the decomposition group in $F^{sep}$ and uses the density of Lemma 9.17.8, part 2, which earlier cited [Ax70]. Theorem 9.17.10 does not use the identity $R \cdot G^r = G$ of the notes. Theorem 9.17.12, part 2, cites Lemma 9.16.11, part 1, and part 4 has the converse on (O2). Propositions 9.17.13 and 9.17.18 use Krasner's lemma in place of [Kuh10c, Lemma 2.21]. Theorem 9.17.16 says "a closed subfield of $\hat F^p(x, t_2)$ transcendental over $L$". Remark 9.17.19 restricts the claim for Test 2. Proposition 9.17.20, part 1, asks for an embedding into $\mathbb{M}$, part 3 cites Remark 9.13.4, part 1, and part 4 says $\limsup_n\mu_n \ge 0$ with its two cases. Remark 9.17.21 drops a summability condition of the notes. Remark 9.17.14 keeps Section 2.6 of the notes only as an orientation. It drops the claim of the notes that a passage from $G_{K^*}$-stable to $G$-stable discs is a further step: by Proposition 9.17.9, part 4, and Theorem 9.17.10, $H_s = G$ holds if and only if $H^*_s = G_{K^*}$, disc by disc.
- No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

The statements of this section come from the twelfth round of research notes on Target T5 and from the referee report on it. Lemmas 9.17.1 to 9.17.3, Theorem 9.17.4, Examples 9.17.6 and 9.17.7, Proposition 9.17.9, Theorems 9.17.10, 9.17.12 and 9.17.16, and Propositions 9.17.13, 9.17.17, 9.17.18 and 9.17.20 are from the notes. The repairs listed in the Status, Remark 9.17.21 and the strategy after Question 9.17.22 are from the referee report. The proofs here were written for this section. Remark 9.17.11, the direct proof of the direction "$\delta^* = \delta^{ac}$ gives $A(U) = N(U)$" and the exercises are new.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Used: the Theorem on p. 417, in Theorem 9.17.15, and as a comparison for Lemma 9.17.8, part 2; the bound on p. 421 and the statements of p. 424 and p. 425 in Theorem 9.17.4 and Remark 9.17.5.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Lemma 3.58.3, part 3, and Lemma 3.58.4 in Theorem 9.17.12, part 4, and Fact C.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010). Used: Lemma 2.14(k) as a comparison in Lemma 9.17.2, and the statement after Proposition 4.2 in Section 4.1 (over a perfect base each Artin-Schreier defect extension is independent) in Remark 9.17.14. The first arXiv version, arXiv 1003.5639v1, numbers this statement Corollary 4.3.
- [Kuh10c] F.-V. Kuhlmann, Value groups, residue fields and bad places of rational function fields, Trans. Amer. Math. Soc. 356 (2004), arXiv 1003.5685. Used: the argument of Lemma 3.7 in Proposition 9.17.9. Lemma 2.21 is replaced by Krasner's lemma.
- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), 927-958, arXiv 1701.05508. Used: Lemma 5.1 as the source of the tower in Lemma 9.17.1, part 3.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the henselization as a fixed field of a decomposition group, and the conjugacy of the extensions of a valuation to a normal extension, in Proposition 9.17.9; the absolute ramification field in Proposition 9.17.18.
- [Lan02] S. Lang, Algebra, revised third edition, Springer (2002). Used: Chapter VI, Theorem 6.4 (Artin-Schreier extensions), in Lemma 9.17.1.
- [NN25] E. Nart and J. Novacoski, Depth of Artin-Schreier defect towers, preprint, arXiv 2503.18827. Used: the example of Section 4.2 as Example 9.17.7.
- [DG] A. Dutta and R. Ghosh, Relative approximation degrees and the henselian rationality problem over perfect fields, preprint, arXiv 2609.03451. Used: Proposition 8.4 as a comparison in Theorem 9.17.12. No result of [DG] is used in a proof.
- [Du22] A. Dutta, On the implicit constant fields and key polynomials for valuation algebraic extensions, J. Commut. Algebra 14 (2022), arXiv 2111.14344. Used: Theorem 6.2, through Theorem 9.16.8, in the consequences of Theorem 9.17.16.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Used formerly: Lemma 2.4, through Corollary 9.16.4, part 2, in the consequences of Theorem 9.17.16. These consequences now rest on Corollary 9.103.16, part 1, at $\delta(F) = 1$. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
