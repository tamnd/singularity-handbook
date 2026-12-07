---
title: "Dependent and independent steps of algebraic type"
nodes: [SG0000001E]
sources: [Kuh10b, KR23, Kuh-def, ER2, CKR25, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---

## Dependent and independent steps of algebraic type

Section 14.25 shows that in the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$ each step with the full group has a first witness of degree $p^e$ with $e \ge 1$, and that a root of it generates a defect extension of $E^h$ (Corollary 14.25.4). This section classifies this defect for $e = 1$. Kuhlmann divides the Artin-Schreier defect extensions into dependent and independent ones [Kuh10b, Section 4]. We give the same division for a pseudo Cauchy sequence whose first witnesses have the degree $p$, and we ask which kind can occur at a step and what each kind gives. The results are these.

1. Let $L$ be a henselian field of rank one and of characteristic $p$ with an algebraically closed residue field, and let $(c_n)$ be a pCs in $L$ of algebraic type with no limit in $L$ whose first witnesses have the degree $p$. Let $\lambda$ be the supremum of the values $\nu(c_{n+1} - c_n)$. Call $(c_n)$ dependent if it has a limit $\eta$ with $\eta^p \in L$. The roots of a separable first witness $P$ have pairwise differences of one value $\mu(P) \ge \lambda$, and $(c_n)$ is dependent if and only if $\mu(P) > \lambda$ (Theorem 14.26.5). If $\mu(P) = \lambda$, then each henselian field over $L$ with an algebraically closed residue field that contains a limit of $(c_n)$ contains a root of $P$ (Lemma 14.26.4). For a Galois first witness, and in general after the passage to the absolute ramification field, this division is the division of Kuhlmann (Proposition 14.26.6).
2. A step with the full group whose first witnesses have the degree $p$ is dependent if and only if $\nu(t^p - c) \ge p\lambda$ for some $c \in E$, where $\lambda = \sup\nu(t - E)$ (Proposition 14.26.9). So the division depends only on $E$ and $t$.
3. If the step is independent, then $h(F)$ contains a root $a$ of each separable first witness. So $E^h$ is not relatively algebraically closed in $h(F)$, and no element $x \in h(F)$ of transcendental type over $E$ satisfies $h(E(x)) = h(F)$ (Theorem 14.26.10). The step moves to the finite extension $F(a) \subseteq h(F)$ of $F$, with a larger distance, and local uniformization on $F(a)$ together with HD($F(a)/F$) gives local uniformization on $F$ (Corollary 14.26.11).
4. Both kinds occur in models of one step. Example 14.25.5 is independent (Example 14.26.12), and an example of Kuhlmann gives a dependent pCs of degree $p$ (Example 14.26.13). We do not know which kind occurs at a step of a pair of $\mathcal{K}_3(k)$, because we know no pair of the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ or K3.c$^{\mathrm{w}}$.
5. We found no theorem of local uniformization in the literature with a hypothesis of independent defect. Strong local monomialization fails already in a tower of two independent Artin-Schreier defect extensions, by a theorem of Cutkosky (Remark 14.26.16).

So the answer to the questions of this section is the following. The defect of degree $p$ at a step with the full group is dependent or independent, by a criterion in $E$ and $t$ alone, and both kinds occur in models. For an independent step the root of a first witness lies in $h(F)$, so the step moves to a finite extension of $F$ inside $h(F)$. The open part is to end the chain of such moves and to descend along it (Question 14.26.18). A dependent step and a step with $e \ge 2$ get no new tool here. No half of Definition 14.14.17 becomes proved, and kernel K3, kernel G, kernel P and Target T0 stay open.

### The setting

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$, as in Section 14.9. A pCs, a limit and the approximation type are as in Section 14.25. In particular, an element $b$ is a limit of $(c_n)$ if $\nu(b - c_n) = \nu(c_{n+1} - c_n)$ for each large $n$. For a valued field $(L, \nu)$ and an element $y$ of an extension we write $\nu(y - L)$ for the set of the values $\nu(y - c)$ with $c \in L$. For a pair $(F, \nu) \in \mathcal{K}_3(k)$ we read the henselizations as in Section 14.14, inside an algebraic closure $\Omega_F$ of $F$ with a fixed extension of $\nu$, which we also write $\nu$. The value group of $\Omega_F$ is the divisible hull of $\Gamma$, so it lies in $\mathbb{R}$. Krasner's lemma is Theorem 4.2.9, the fundamental inequality is Theorem 4.2.10, and the henselization is Theorem 4.2.11. We use the results of Kuhlmann in the numbering of the arXiv versions.

### Pseudo Cauchy sequences of degree $p$

**Definition 14.26.1 (a pCs of degree $p$).** Let $(L, \nu)$ be a henselian valued field of rank one and of characteristic $p$ whose residue field is algebraically closed. Let $(\Omega, \nu)$ be an algebraically closed valued field of rank one that extends $(L, \nu)$, and let $L^{ac}$ be the algebraic closure of $L$ in $\Omega$. Let $(c_n)$ be a pCs in $L$ of algebraic type with no limit in $L$. Put $\gamma_n = \nu(c_{n+1} - c_n)$ and $\lambda = \sup_n\gamma_n \in \mathbb{R} \cup \{\infty\}$. By Theorem 14.25.1 the least degree $d$ of a polynomial $P \in L[X]$ such that $\nu(P(c_n))$ is not eventually constant is $p^e$ with $e \ge 1$.

1. A *first witness* of $(c_n)$ is a monic $P \in L[X]$ of degree $d$ such that $\nu(P(c_n))$ is not eventually constant.
2. The pCs $(c_n)$ has the *degree $p$* if $d = p$ and $\lambda < \infty$.
3. Let $(c_n)$ have the degree $p$. It is *dependent* if it has a limit $\eta \in \Omega$ with $\eta^p \in L$, and it is *independent* otherwise.

Status: a definition of this section. The words follow [Kuh10b, Section 4], and Proposition 14.26.6 compares the two notions.

Lean: not in Lean.

**Lemma 14.26.2 (limits and first witnesses).** In the setting of Definition 14.26.1:

1. For each $x \in \Omega$, either $x$ is a limit of $(c_n)$, or $\nu(x - c_n)$ is eventually constant. If $x$ is a limit, then $\nu(x - c_n) = \gamma_n$ for each $n$.
2. Let $x$ be a limit. An element $y \in \Omega$ is a limit if and only if $\nu(x - y) \ge \lambda$.
3. Let $P$ be a first witness. Then $P$ is irreducible, each root of $P$ is a limit, and $\nu(P(c_n)) = d\gamma_n$ for each $n$.
4. Let $a$ be a root of a first witness. Then $\nu(a - c) < \lambda$ for each $c \in L$, the set $\nu(a - L)$ has the supremum $\lambda$ and no largest element, and $L(a)/L$ is immediate of degree $d$.
5. Let $Q \in L[X]$ be nonzero. Then $\nu(Q(c_n))$ is eventually constant if and only if no root of $Q$ is a limit. So $d$ is the least degree $[L(y) : L]$ of a limit $y \in L^{ac}$.
6. Let $(c_n)$ have the degree $p$, let $P$ be a first witness, and let $R \in L[X]$ have a degree less than $p$. Then $\nu(R(c_n))$ is eventually constant, with a value $\rho \in \mathbb{R} \cup \{\infty\}$, where $\rho = \infty$ if $R = 0$. The polynomial $P + R$ is a first witness if and only if $\rho \ge p\lambda$.
7. Let $(c_n)$ have the degree $p$. Each first witness is separable, or it is $X^p - b$ with $b \in L \setminus L^p$. There is a separable first witness. The pCs is dependent if and only if some first witness has the form $X^p - b$.

Status: proved here, given Theorem 14.25.1 and Theorem 4.2.11, part 4.

Lean: not in Lean.

*Proof.* (1) This is the argument of the proof of Theorem 14.25.1, part 1. For $m > n$ we have $\nu(c_m - c_n) = \gamma_n$. If $\nu(x - c_m) < \gamma_m$ for some $m$, then for $n > m$ we get $x - c_n = (x - c_m) + (c_m - c_n)$ with $\nu(c_m - c_n) = \gamma_m > \nu(x - c_m)$, so $\nu(x - c_n) = \nu(x - c_m)$, and the value is eventually constant. Otherwise $\nu(x - c_n) \ge \gamma_n$ for each $n$. If $\nu(x - c_n) > \gamma_n$ for some $n$, then $x - c_{n+1} = (x - c_n) + (c_n - c_{n+1})$ has the value $\gamma_n < \gamma_{n+1}$, against the inequality at $n + 1$. So $\nu(x - c_n) = \gamma_n$ for each $n$, and $x$ is a limit. A limit has the values $\gamma_n$ for each large $n$, and they increase strictly, so they are not eventually constant. So for a limit the second case holds, and $\nu(x - c_n) = \gamma_n$ for each $n$.

(2) Let $y$ be a limit. For each large $n$ we get $\nu(x - y) \ge \min(\nu(x - c_n), \nu(c_n - y)) = \gamma_n$, so $\nu(x - y) \ge \lambda$. Conversely let $\nu(x - y) \ge \lambda$. Since $(\gamma_n)$ increases strictly, $\gamma_n < \lambda$ for each $n$. So $y - c_n = (y - x) + (x - c_n)$ has the value $\gamma_n$ for each $n$, and $y$ is a limit.

(3) By Theorem 14.25.1, part 1, $P$ is irreducible. Write $P = \prod_{i = 1}^d(X - a_i)$ in $\Omega[X]$, with each root repeated by its multiplicity. Since $P$ is irreducible, for each $i$ there is an $L$-automorphism $\sigma$ of $L^{ac}$ with $\sigma(a_1) = a_i$. The map $\nu \circ \sigma$ is a valuation of $L^{ac}$ that extends $\nu$ on $L$, and $L$ is henselian, so $\nu \circ \sigma = \nu$ (Theorem 4.2.11, part 4). So $\nu(c_n - a_i) = \nu(\sigma(c_n - a_1)) = \nu(c_n - a_1)$ for each $n$, and $\nu(P(c_n)) = d\,\nu(c_n - a_1)$. This is not eventually constant, so by part 1 the root $a_1$ is a limit and $\nu(c_n - a_1) = \gamma_n$ for each $n$. The same holds for each $a_i$, and $\nu(P(c_n)) = d\gamma_n$.

(4) If $\nu(a - c) \ge \lambda$ for some $c \in L$, then $c$ is a limit by parts 2 and 3. The hypothesis excludes a limit in $L$. The values $\nu(a - c_n) = \gamma_n$ lie in $\nu(a - L)$ and tend to $\lambda$. By Theorem 14.25.1, part 2, $L(a)/L$ is immediate of degree $d$.

(5) Write $Q = \alpha\prod_i(X - x_i)$ in $\Omega[X]$. Then $\nu(Q(c_n)) = \nu(\alpha) + \sum_i\nu(c_n - x_i)$. By part 1, each term with a root $x_i$ that is not a limit is eventually constant, and each term with a limit $x_i$ is $\gamma_n$. If $j \ge 1$ roots, counted with multiplicity, are limits, then $\nu(Q(c_n))$ is a constant plus $j\gamma_n$ for each large $n$, and it increases strictly. If no root is a limit, then it is eventually constant. For the second claim, the minimal polynomial over $L$ of a limit $y \in L^{ac}$ has the root $y$, so its values are not eventually constant, and its degree is $[L(y) : L]$. Conversely a polynomial whose values are not eventually constant has a root $y$ that is a limit, and its degree is at least $[L(y) : L]$.

(6) The first claim holds because $\deg R < p = d$. By part 3, $\nu(P(c_n)) = p\gamma_n$, which increases strictly and has the supremum $p\lambda$, and $p\gamma_n < p\lambda$. If $\rho \ge p\lambda$, then $\nu(R(c_n)) = \rho > p\gamma_n$ for each large $n$, so $\nu((P + R)(c_n)) = p\gamma_n$ for each large $n$, and $P + R$ is a first witness. If $\rho < p\lambda$, then $p\gamma_n > \rho$ for each large $n$, so $\nu((P + R)(c_n)) = \rho$ for each large $n$, and $P + R$ is not a first witness.

(7) A first witness $P$ is irreducible of degree $p$ by part 3. If it is not separable, then $P = g(X^p)$ for some $g \in L[X]$, so $P = X^p - b$, and $b \notin L^p$ because $P$ is irreducible. Let $P = X^p - b$ be a first witness. The elements $c_n$ are pairwise distinct, so $c_n \ne 0$ for each large $n$, and by part 6 with $R = X$ the value $\nu(c_n)$ is eventually a constant $\rho_1 \in \mathbb{R}$. The valuation of $L$ is not trivial, because $(\gamma_n)$ increases strictly, and it has rank one. So there is $s \in L$, $s \ne 0$, with $\nu(s) \ge p\lambda - \rho_1$. By part 6 with $R = sX$, whose eventual value is $\nu(s) + \rho_1 \ge p\lambda$, the polynomial $X^p + sX - b$ is a first witness. Its derivative is the nonzero constant $s$, so it is separable. Let $(c_n)$ be dependent, with a limit $\eta$ such that $b = \eta^p \in L$. In characteristic $p$ we have $c_n^p - b = (c_n - \eta)^p$, with the value $p\gamma_n$ for each $n$. So $X^p - b$ is a first witness. Conversely, if $X^p - b$ is a first witness, then its root $\eta$ is a limit by part 3, and $\eta^p = b \in L$. $\square$

**Lemma 14.26.3 (the root distance).** Let $(c_n)$ have the degree $p$, and let $P$ be a separable first witness with the roots $a_1, \dots, a_p$ in $\Omega$. Then all the values $\nu(a_i - a_j)$ with $i \ne j$ are equal. We call this value $\mu(P)$. It satisfies $\lambda \le \mu(P) < \infty$.

Status: proved here, given Lemma 14.26.2, [KR23, Proposition 2.13 and Lemma 2.14] and Theorem 4.2.11, part 4.

Lean: not in Lean.

*Proof.* Put $a = a_1$. By Lemma 14.26.2, part 4, $L(a)/L$ is immediate of degree $p$, and the extension of $\nu$ to $L(a)$ is unique, because $L$ is henselian. Let $L^r \subseteq L^{ac}$ be the absolute ramification field of $L$ with respect to $\nu$. By [KR23, Proposition 2.13], $[L^r(a) : L^r] = [L(a) : L] = p$. The residue field of $L$ has the characteristic $p$, so by [KR23, Lemma 2.14] each finite extension of $L^r$ is a tower of normal extensions of degree $p$. The extension $L^r(a)/L^r$ has the degree $p$, so the tower has one step, and $L^r(a)/L^r$ is normal. It is separable, because $P$ is separable. So it is Galois of the prime degree $p$, and its group is generated by one element $\sigma$. The polynomial $P$ is the minimal polynomial of $a$ over $L^r$, so its roots are $\sigma^m(a)$ for $0 \le m < p$. The field $L^r$ is henselian (Theorem 4.2.11, part 4), so $\nu \circ \sigma = \nu$ on $L^r(a)$. Put $\mu = \nu(\sigma(a) - a) < \infty$. For $1 \le m < p$,

$$\sigma^m(a) - a = \sum_{l = 0}^{m - 1}\sigma^l(\sigma(a) - a),$$

and each term has the value $\mu$, so $\nu(\sigma^m(a) - a) \ge \mu$. Since $p$ is prime, $\sigma$ is a power of $\sigma^m$, and the same argument with $\sigma^m$ in place of $\sigma$ gives $\mu \ge \nu(\sigma^m(a) - a)$. So $\nu(\sigma^m(a) - a) = \mu$ for $1 \le m < p$. For $i \ne j$ we have $\sigma^i(a) - \sigma^j(a) = \sigma^j(\sigma^{i - j}(a) - a)$, with the value $\mu$. Each root is a limit (Lemma 14.26.2, part 3), so $\mu \ge \lambda$ by Lemma 14.26.2, part 2. $\square$

**Lemma 14.26.4 (a henselian field swallows the root).** Let $(c_n)$ have the degree $p$, and let $P$ be a separable first witness with $\mu(P) = \lambda$. Let $N \subseteq \Omega$ be a henselian subfield with $L \subseteq N$ whose residue field is algebraically closed, and assume that $N$ contains a limit $b$ of $(c_n)$. Then $N$ contains a root of $P$.

Status: proved here, given Lemmas 14.26.2 and 14.26.3 and Theorems 4.2.9, 4.2.10 and 4.2.11.

Lean: not in Lean.

*Proof.* Let $a_1, \dots, a_p$ be the roots of $P$. They are limits, so $\nu(b - a_i) \ge \lambda$ for each $i$ (Lemma 14.26.2, parts 2 and 3). The roots are separable over $N$, and their conjugates over $N$ are among the roots of $P$, so $\nu(a_i - a') = \lambda$ for each conjugate $a' \ne a_i$ of $a_i$ over $N$.

Case A: $\nu(b - a_i) > \lambda$ for some $i$. Then $\nu(b - a_i) > \nu(a' - a_i)$ for each conjugate $a' \ne a_i$, and Krasner's lemma (Theorem 4.2.9) gives $a_i \in N$.

Case B: $\nu(b - a_i) = \lambda$ for each $i$. Then $P(b) = \prod_i(b - a_i) \in N$ is not $0$ and has the value $p\lambda$. The element $P'(a_1) = \prod_{i \ge 2}(a_1 - a_i)$ lies in $L(a_1)$ and has the value $(p - 1)\lambda$. The extension $L(a_1)/L$ is immediate (Lemma 14.26.2, part 4), so $(p - 1)\lambda$ lies in the value group of $L$. So $\lambda = p\lambda - (p - 1)\lambda$ lies in the value group of $N$. Take $\pi \in N$ with $\nu(\pi) = \lambda$, and put $w = (b - a_1)/\pi \in N(a_1)$. Then $\nu(w) = 0$. By Theorem 4.2.10 the residue field of $N(a_1)$ is a finite extension of the residue field of $N$, which is algebraically closed, so the two residue fields are equal. Take $u \in N$ with $\nu(u) \ge 0$ and with the residue of $w$. Then $\nu(w - u) > 0$, so $b' = b - \pi u \in N$ satisfies $\nu(b' - a_1) > \lambda$. Krasner's lemma, as in case A, gives $a_1 \in N$. $\square$

**Theorem 14.26.5 (the dichotomy by the root distance).** Let $(c_n)$ have the degree $p$.

1. If $(c_n)$ is dependent, then $\mu(P) > \lambda$ for each separable first witness $P$.
2. If $\mu(P) > \lambda$ for some separable first witness $P$, then $(c_n)$ is dependent.

So $(c_n)$ is independent if and only if $\mu(P) = \lambda$ for some separable first witness $P$, and then $\mu(P) = \lambda$ for each separable first witness $P$.

Status: proved here, given Lemmas 14.26.2 to 14.26.4 and Theorem 4.2.11.

Lean: not in Lean.

*Proof.* (1) Let $\eta$ be a limit with $\eta^p \in L$, and assume that $\mu(P) = \lambda$ for a separable first witness $P$. The field $N = L(\eta)$ is henselian (Theorem 4.2.11, part 4), and its residue field is algebraic over that of $L$, so it is algebraically closed. It contains the limit $\eta$. By Lemma 14.26.4, $N$ contains a root $a$ of $P$. The element $a$ is separable over $L$, and it lies in the purely inseparable extension $L(\eta)$ of $L$, so $a \in L$. This is false, because $P$ is irreducible of degree $p \ge 2$ (Lemma 14.26.2, part 3). So $\mu(P) > \lambda$ by Lemma 14.26.3.

(2) Put $\mu = \mu(P) > \lambda$, and let $a_1, \dots, a_p$ be the roots of $P$. Since $\gamma_n$ tends to $\lambda$, we can choose $N$ with $(p - 1)(\lambda - \gamma_N) < \mu - \lambda$. Put $c = c_N$ and $\gamma = \gamma_N$, so that $\gamma < \lambda < \mu$. By Lemma 14.26.2, part 3, $\nu(a_i - c) = \gamma$ for each $i$. Put $\beta_i = a_i - c$ and $\delta_i = \beta_i - \beta_1 = a_i - a_1$. Then $\delta_1 = 0$ and $\nu(\delta_i) = \mu$ for $i \ge 2$. Put

$$D(Y) = \prod_{i = 1}^p(Y - \delta_i) = Y^p + \sum_{j = 1}^{p - 1}q_jY^j.$$

The constant term is $0$, because $\delta_1 = 0$. The coefficient $q_j$ is, up to the sign, a sum of products of $p - j$ of the $\delta_i$, so $\nu(q_j) \ge (p - j)\mu$. Put $Q(X) = P(X + c) \in L[X]$. Then $Q(X) = \prod_i(X - \beta_i) = D(X - \beta_1)$, so

$$Q(X) = X^p - \beta_1^p + \sum_{j = 1}^{p - 1}q_j(X - \beta_1)^j = X^p + \sum_{m = 0}^{p - 1}s_mX^m,$$

with $s_m \in L$. For $1 \le m \le p - 1$ the coefficient $s_m$ is a sum of the terms $\binom{j}{m}q_j(-\beta_1)^{j - m}$ with $m \le j \le p - 1$. Such a term has a value at least $(p - j)\mu + (j - m)\gamma$. Since $\mu > \gamma$, this bound decreases in $j$, so $\nu(s_m) \ge \mu + (p - 1 - m)\gamma$. Put $R(X) = \sum_{m = 1}^{p - 1}s_m(X - c)^m \in L[X]$. For $n > N$ we have $\nu(c_n - c) = \gamma_N = \gamma$, so

$$\nu(R(c_n)) \ge \min_{1 \le m \le p - 1}\left(\mu + (p - 1 - m)\gamma + m\gamma\right) = \mu + (p - 1)\gamma > p\lambda,$$

by the choice of $N$. So the eventual value of $\nu(-R(c_n))$ is larger than $p\lambda$, and by Lemma 14.26.2, part 6, the polynomial

$$P - R = Q(X - c) - R = (X - c)^p + s_0 = X^p - (c^p - s_0)$$

is a first witness. By Lemma 14.26.2, part 7, $(c_n)$ is dependent.

The last claim follows from parts 1 and 2 and from $\mu(P) \ge \lambda$ (Lemma 14.26.3), together with the existence of a separable first witness (Lemma 14.26.2, part 7). $\square$

For a first witness $P = X^p + sX + b$ with $s \ne 0$ the root distance is explicit. The difference $\delta$ of two roots satisfies $\delta^p + s\delta = 0$, so $\delta^{p - 1} = -s$ and $\mu(P) = \nu(s)/(p - 1)$. So such a pCs is independent if and only if $\nu(s) = (p - 1)\lambda$.

**Proposition 14.26.6 (the division of Kuhlmann).** Let $(c_n)$ have the degree $p$, let $P$ be a separable first witness, and let $a$ be a root of $P$.

1. Assume that $L(a)/L$ is Galois. Then $L(a)/L$ is an Artin-Schreier defect extension, and for each Artin-Schreier generator $\vartheta$ of $L(a)/L$ these are equivalent: $(c_n)$ is dependent; there is an immediate purely inseparable extension $L(\eta')/L$ of degree $p$ with $\eta' \sim_L \vartheta$. So $(c_n)$ is dependent if and only if $L(a)/L$ is a dependent Artin-Schreier defect extension in the sense of [Kuh10b, Section 4].
2. In general let $L^r$ be the absolute ramification field of $L$. Then $L^r(a)/L^r$ is Galois of degree $p$, $(c_n)$ is a pCs in $L^r$ of the degree $p$ with the same $\lambda$, and $P$ is a separable first witness of it over $L^r$. The pCs is dependent over $L$ if and only if it is dependent over $L^r$. So $(c_n)$ is dependent if and only if $L^r(a)/L^r$ is a dependent Artin-Schreier defect extension in the sense of [Kuh10b, Section 4], or, by the text after Definition 9.25.3, in the sense of Definition 9.25.3.

Status: proved here, given Lemmas 14.26.2 and 14.26.3, Theorems 14.25.1 and 14.26.5, [Kuh10b, Lemmas 2.17, 2.21 and 2.24 and Section 4], and [KR23, Proposition 2.13 and Lemma 2.14].

Lean: not in Lean.

*Proof.* (1) A Galois extension of degree $p$ of a field of characteristic $p$ is an Artin-Schreier extension, by the theorem of Artin and Schreier. By Lemma 14.26.2, part 4, $L(a)/L$ is immediate of degree $p$, so it is a defect extension. Kuhlmann writes $z \sim_L y$ if $\nu(z - y) > \operatorname{dist}(z, L)$, and this means that $\nu(z - y)$ is larger than each element of the lower cut set $\Lambda^{\mathrm{L}}(z, L)$ (the text before [Kuh10b, Lemma 2.17]). By Lemma 14.26.2, part 4, the set $\nu(a - L)$ lies below $\lambda$ and has the supremum $\lambda$. So $a \sim_L y$ holds if and only if $\nu(a - y) \ge \lambda$, that is, by Lemma 14.26.2, part 2, if and only if $y$ is a limit of $(c_n)$. Since $L(a) = L(\vartheta)$ has the degree $p$ over $L$, there are $f, g \in L[X]$ of degree less than $p$ with $\vartheta = f(a)$ and $a = g(\vartheta)$.

Let $(c_n)$ be dependent, with a limit $\eta$ and $\eta^p \in L$. Then $\eta \notin L$, so $L(\eta)/L$ is purely inseparable of degree $p$. The set $\nu(\eta - L)$ has no largest element, by the argument of Lemma 14.26.2, part 4, so $L(\eta)/L$ is immediate by [Kuh10b, Lemma 2.21, part 1]. Since $a \sim_L \eta$, [Kuh10b, Lemma 2.24] gives $\vartheta = f(a) \sim_L f(\eta)$. If $f(\eta) \in L$, this would give $\nu(\vartheta - f(\eta)) > \operatorname{dist}(\vartheta, L)$, which is false. So $\eta' = f(\eta)$ generates $L(\eta)$, and $L(\eta')/L$ is immediate, purely inseparable and of degree $p$. By [Kuh10b, Lemma 2.17, part 1], $\operatorname{dist}(\eta', L) = \operatorname{dist}(\vartheta, L)$, so $\eta' \sim_L \vartheta$.

Conversely let $L(\eta')/L$ be immediate and purely inseparable of degree $p$ with $\eta' \sim_L \vartheta$. By [Kuh10b, Lemma 2.17, part 1], $\operatorname{dist}(\vartheta, L) = \operatorname{dist}(\eta', L)$, so $\vartheta \sim_L \eta'$. The extension $L(\vartheta)/L$ is immediate, and $\eta'$ is purely inseparable over $L$, so [Kuh10b, Lemma 2.24] gives $a = g(\vartheta) \sim_L g(\eta')$. So $g(\eta')$ is a limit of $(c_n)$. Since $\eta'^p \in L$ and $g \in L[X]$, we have $g(\eta')^p \in L$. So $(c_n)$ is dependent.

(2) As in the proof of Lemma 14.26.3, $L^r(a)/L^r$ is Galois of degree $p$. The field $L^r$ is henselian of rank one and of characteristic $p$, and its residue field is algebraic over that of $L$, so it is algebraically closed. The pCs $(c_n)$ is of algebraic type over $L^r$, because $\nu(P(c_n))$ is not eventually constant. It has no limit in $L^r$. Indeed, by [KR23, Proposition 2.13], $\operatorname{dist}(a, L^r) = \operatorname{dist}(a, L)$, and the lower cut set of $\operatorname{dist}(a, L)$ contains only values less than $\lambda$ (Lemma 14.26.2, part 4). A limit $b \in L^r$ would give $\nu(a - b) \ge \lambda$ in the lower cut set of $\operatorname{dist}(a, L^r)$. By Theorem 14.25.1 over $L^r$, the least degree of a first witness over $L^r$ is a power of $p$ greater than $1$, and it is at most $\deg P = p$. So it is $p$, $P$ is a separable first witness over $L^r$, and $\lambda$ does not change. By Theorem 14.26.5, over $L$ and over $L^r$, each of the two statements "dependent over $L$" and "dependent over $L^r$" is equivalent to $\mu(P) > \lambda$. Part 1 over $L^r$ gives the last claim. $\square$

So the dichotomy of Definition 14.26.1 is the division of Kuhlmann, transported to a first witness that need not be Galois. In rank one Kuhlmann's independent extensions are those whose distance is $0^-$ [KR23, Proposition 3.7], and Theorem 14.26.5 measures the same thing through the roots of a first witness instead of the distance of a generator.

### Steps of degree $p$

**Lemma 14.26.7 (the limits of a step).** Let $(F, \nu) \in \mathcal{K}_3(k)$, and let $(E, t)$ be a step with the full group such that the approximation type of $t$ over $E$ is algebraic. Let $(c_n)$ be a pCs as in Theorem 14.25.3, put $L = E^h$, take $\Omega = \Omega_F$, and put $\lambda_E = \sup\nu(t - E)$. Then:

1. $L$, $\Omega_F$ and $(c_n)$ satisfy the hypotheses of Definition 14.26.1. The element $t$ is a limit of $(c_n)$, and $\lambda = \sup_n\gamma_n = \lambda_E < \infty$.
2. An element $y \in \Omega_F$ is a limit of $(c_n)$ if and only if $\nu(t - y) \ge \lambda$.
3. The degree $d = p^e$ of Definition 14.26.1 is the least degree $[L(y) : L]$ of an element $y \in L^{ac}$ with $\nu(t - y) \ge \lambda$. A monic $P \in L[X]$ of degree $d$ is a first witness if and only if it has a root $y$ with $\nu(t - y) \ge \lambda$.

So the limits, the degree $d$ and the first witnesses depend only on $E$ and $t$, and not on the choice of $(c_n)$.

Status: proved here, given Theorems 14.14.7, 14.25.1 and 14.25.3, Lemma 14.26.2 and Theorem 4.2.11.

Lean: not in Lean.

*Proof.* (1) The field $L$ is henselian (Theorem 4.2.11, part 1), of rank one and of characteristic $p$. The residue field of $E$ lies between $k$ and the residue field $k$ of $F$, and $E^h/E$ is immediate, so the residue field of $L$ is $k$. The field $\Omega_F$ is algebraically closed, its valuation has rank one, and it contains $L$. The approximation type of $t$ over $E$ is algebraic, so by Theorem 14.14.7, part 2, $(c_n)$ is of algebraic type over $L$ and has no limit in $L$. The element $t$ is a limit of $(c_n)$, so $\gamma_n = \nu(t - c_n)$ for each $n$ (Lemma 14.26.2, part 1), and these values are cofinal in $\nu(t - E)$. So $\sup_n\gamma_n = \lambda_E$. Let $a$ be a root of a first witness. It is a limit (Lemma 14.26.2, part 3), and $a \ne t$, because $t$ is transcendental over $E$ and so over $L$. By Lemma 14.26.2, part 2, $\lambda \le \nu(t - a) < \infty$.

(2) This is Lemma 14.26.2, part 2, with $x = t$.

(3) This is Lemma 14.26.2, part 5, with part 2. $\square$

**Definition 14.26.8 (dependent and independent steps).** In the setting of Lemma 14.26.7, the step $(E, t)$ has the *degree $p$* if $d = p$. Then $(c_n)$ has the degree $p$ in the sense of Definition 14.26.1, by Lemma 14.26.7, part 1. A step of the degree $p$ is *dependent* if $(c_n)$ is dependent over $E^h$, and *independent* otherwise. By Lemma 14.26.7 these notions do not depend on the choice of $(c_n)$.

Status: a definition of this section.

Lean: not in Lean.

**Proposition 14.26.9 (a criterion in $E$ and $t$).** Let $(E, t)$ be a step of the degree $p$ of a pair $(F, \nu) \in \mathcal{K}_3(k)$, and let $\lambda = \sup\nu(t - E)$. Then $\nu(t^p - c) < p\lambda$ for each $c \in E^p$, and $\sup\nu(t^p - E) \ge p\lambda$. The step is dependent if and only if there is $c \in E$ with $\nu(t^p - c) \ge p\lambda$.

Status: proved here, given Lemmas 14.26.7, 14.14.6 and 3.58.5.

Lean: not in Lean.

*Proof.* For $c' \in E$ we have $\nu(t^p - c'^p) = p\nu(t - c')$. The set $\nu(t - E)$ has no largest element (Lemma 14.14.6), so $\nu(t - c') < \lambda$. This gives the first two claims. Let the step be dependent, with a limit $\eta$ such that $b = \eta^p \in E^h$. By Lemma 14.26.7, part 2, $\nu(t^p - b) = p\nu(t - \eta) \ge p\lambda$. The element $t^p$ is transcendental over $E$, so $t^p \notin E^h$, and Lemma 3.58.5, part 1, applied to $F$, its subfield $E$ and the element $t^p$, gives $\nu(t^p - E) = \nu(t^p - E^h)$. So there is $c \in E$ with $\nu(t^p - c) = \nu(t^p - b) \ge p\lambda$. Conversely let $c \in E$ with $\nu(t^p - c) \ge p\lambda$, and let $\eta \in \Omega_F$ with $\eta^p = c$. Then $(t - \eta)^p = t^p - c$, so $\nu(t - \eta) \ge \lambda$, and $\eta$ is a limit by Lemma 14.26.7, part 2. Since $\eta^p \in E \subseteq E^h$, the step is dependent. $\square$

**Theorem 14.26.10 (an independent step).** Let $(F, \nu) \in \mathcal{K}_3(k)$, let $(E, t)$ be an independent step of the degree $p$, and let $P$ be a separable first witness over $E^h$ (Lemma 14.26.2, part 7). Then:

1. The field $h(F)$ contains a root $a$ of $P$. So $E^h(a) \subseteq h(F)$, $[E^h(a) : E^h] = p$, and $E^h$ is not relatively algebraically closed in $h(F)$. In the words of Definition 9.16.5, with $\mathbb{M} = \Omega_F$, the implicit constant field $\operatorname{IC}(E(t)/E)$ is larger than $E^h$.
2. Let $x \in h(F)$ be transcendental over $E$ and of transcendental approximation type over $E$. Then $a \notin h(E(x))$, so $h(E(x)) \ne h(F)$. In particular, no $x \in F$ makes $(E, x)$ a step with the full group of transcendental type.

Status: proved here, given Theorem 14.26.5, Lemmas 14.26.2, 14.26.4 and 14.26.7 and Theorem 4.2.11. Part 2 uses in addition Theorem 9.4.10, parts A4 and B, which is a result of this project with no outside reading.

Lean: not in Lean.

*Proof.* (1) By Theorem 14.26.5, $\mu(P) = \lambda$. The field $N = h(F)$ is henselian, it contains $E^h$, its residue field is $k$ (Theorem 4.2.11, part 2), and it contains the limit $t$ (Lemma 14.26.7, part 1). Lemma 14.26.4 gives a root $a$ of $P$ in $h(F)$. Since $P$ is irreducible of degree $p$ (Lemma 14.26.2, part 3), $[E^h(a) : E^h] = p$. Since $E(t) \subseteq F \subseteq h(E(t))$, we have $h(E(t)) = h(F)$. The element $a$ is algebraic over $E$, so $a \in E^{ac} \cap h(E(t)) = \operatorname{IC}(E(t)/E)$, and $a \notin E^h$.

(2) Apply Theorem 9.4.10 with $H = h(F)$, which is henselian of rank one, with $B = E$ and with $\eta = x$. The henselization of $E$ inside $H$ is $E^h$, by the uniqueness in Theorem 4.2.11, part 1. Part A4 of Theorem 9.4.10, if $x$ is not dense over $E$, and part B, if $x$ is dense over $E$, say that $E^h$ is relatively algebraically closed in $h(E(x))$. The element $a$ is algebraic over $E^h$ and $a \notin E^h$, so $a \notin h(E(x))$. Since $a \in h(F)$, $h(E(x)) \ne h(F)$. If $x \in F$ and $(E, x)$ is a step with the full group, then $h(E(x)) = h(F)$, as in part 1, so the type of $x$ over $E$ is algebraic. $\square$

**Corollary 14.26.11 (the next step).** In the setting of Theorem 14.26.10, put $E_1 = E(a)$ and $F_1 = F(a)$. Then:

1. $F \subseteq F_1 \subseteq h(F)$, the extension $F_1/F$ is finite, $h(F_1) = h(F)$, and $(F_1, \nu)$ satisfies conditions 1 to 4 of Definition 14.9.1, with the same value group $\Gamma$.
2. $E_1^h = E^h(a)$, and $\nu(t - E_1)$ contains a value larger than $\lambda = \sup\nu(t - E)$. If $(F_1, \nu)$ satisfies condition 5 of Definition 14.9.1 as well, then $(E_1, t)$ is a step with the full group of $(F_1, \nu)$.
3. If $\nu$ has local uniformization on $F_1$ and HD($F_1/F$) holds (Definition 14.15.8), then $\nu$ has local uniformization on $F$.

Status: proved here, given Theorem 14.26.10 and Theorem 4.2.11. Part 3 is the definition of HD($F_1/F$), and HD is open.

Lean: not in Lean.

*Proof.* (1) The element $a \in h(F)$ is algebraic over $E \subseteq F$, so $F_1 = F(a)$ is a finite extension of $F$ inside $h(F)$. The field $h(F)$ is henselian and contains $F_1$, so $h(F_1) \subseteq h(F)$, and $h(F_1)$ is henselian and contains $F$, so $h(F) \subseteq h(F_1)$. The field $F_1$ is finitely generated over $k$ of transcendence degree $4$. Its value group and its residue field lie between those of $F$ and of $h(F)$, which are equal (Theorem 4.2.11, part 2). So $\nu$ has rank one on $F_1$, with the value group $\Gamma$ and the residue field $k$, and $r$ does not change.

(2) The field $E^h(a)$ is henselian (Theorem 4.2.11, part 4) and contains $E(a)$, so $E_1^h \subseteq E^h(a)$. The field $E_1^h$ contains $E^h$ and $a$, so $E_1^h = E^h(a)$. By Lemma 14.26.7, part 3, $\nu(t - a) \ge \lambda$. If $\nu(t - a) > \lambda$, then this value lies in $\nu(t - E_1)$. Let $\nu(t - a) = \lambda$. Then $\lambda \in \Gamma = \Gamma_E$, so there is $\pi \in E$ with $\nu(\pi) = \lambda$. The element $(t - a)/\pi \in h(F)$ has the value $0$, and its residue lies in $k \subseteq E$. Take $c \in k$ with this residue. Then $\nu(t - a - c\pi) > \lambda$, and $a + c\pi \in E_1$. Now let $(F_1, \nu) \in \mathcal{K}_3(k)$. We have $k \subseteq E_1 \subseteq F_1$, $\operatorname{trdeg}_kE_1 = 3$, and $t \in F_1$ is transcendental over $E_1$, because $E_1/E$ is algebraic. The field $h(E_1(t))$ contains $E(t)$, so it contains $h(E(t)) = h(F) \supseteq F_1$. Finally $\Gamma_E \subseteq \Gamma_{E_1} \subseteq \Gamma$ and $\Gamma_E = \Gamma$. So $(E_1, t)$ satisfies Definition 14.14.3.

(3) This is the definition of HD($F_1/F$), with $F' = F_1$. $\square$

So an independent step does not stay at $E$. Its own defect extension lies in $h(F)$, and the step moves to $(E_1, t)$, closer to $t$. Theorem 14.25.3 and Corollary 14.25.4 then apply to $(E_1, t)$ if $(F_1, \nu) \in \mathcal{K}_3(k)$.

### Examples

**Example 14.26.12 (Example 14.25.5 is independent).** Keep the notation of Example 14.25.5, with $\Omega$ the algebraic closure of $H_G$ of that example, and put $L = h(L_p)$. Then the pCs $(s_n)$ has the degree $p$ over $L$, with $\lambda = 1$. The polynomial $f = X^p - u^{p-1}X - u^{p-1}$ is a separable first witness with $\mu(f) = 1$. So $(s_n)$ is independent. The element $Z = y/u$ satisfies $Z^p - Z - 1/u = 0$, so $L(y)/L$ is an Artin-Schreier defect extension, and over $L_p$ it is the extension of [Kuh10b, Example 4.16], with $u$ in place of $t$. Kuhlmann shows there that it is independent, with the distance $0^-$.

Status: proved here, given Example 14.25.5, Lemmas 14.26.2 and 14.26.3 and Theorem 14.26.5. The example is [Kuh10b, Example 4.16].

Lean: not in Lean.

*Proof.* By Example 14.25.5, parts 3 and 4, $(s_n)$ is a pCs in $L_p \subseteq L$ of algebraic type over $L$ with no limit in $L$, and $d = p$. The field $L$ is henselian of rank one and of characteristic $p$, and its residue field is $k$, which is algebraically closed. We have $\gamma_n = \nu(s_{n+1} - s_n) = 1 - p^{-n-1}$, so $\lambda = 1 < \infty$. By Example 14.25.5, part 3, $\nu(f(s_n)) = p - p^{-n}$, so $f$ is a first witness. Its derivative is $-u^{p-1} \ne 0$, so it is separable. For $i \in \mathbb{F}_p$ we have $i^p = i$, so

$$f(y + iu) = y^p + iu^p - u^{p-1}y - iu^p - u^{p-1} = f(y) = 0.$$

So the roots of $f$ are $y + iu$, $i \in \mathbb{F}_p$, and their differences $(i - j)u$, $i \ne j$, have the value $1$. So $\mu(f) = 1 = \lambda$, and $(s_n)$ is independent by Theorem 14.26.5. The same follows from the remark after Theorem 14.26.5, with $\nu(s) = \nu(u^{p-1}) = p - 1$. By Remark 14.14.1, $y^p = u^{p-1}(1 + y)$, so $Z^p = (1 + y)/u = 1/u + Z$. $\square$

A second proof of the independence: the field $L$ is perfect. Indeed, the Frobenius map $x \mapsto x^p$ is an automorphism of the field $\Omega$, and it maps the valuation ring of $\Omega$ onto itself. So the subfield $L^p$ is henselian, and it contains $L_p^p = L_p$. By Theorem 4.2.11, part 1, $L \subseteq L^p$. So each $\eta$ with $\eta^p \in L$ lies in $L$, and it is not a limit. This is the form of Proposition 9.25.5 and of the statement after [Kuh10b, Proposition 4.2] for a pCs.

**Example 14.26.13 (a dependent pCs of degree $p$).** We follow [Kuh10b, Example 4.19], with $u$ in place of $t$. Let $k(u)$ carry the $u$-adic valuation, with $\nu(u) = 1$. Let $a_1$ be a root of $X^p - X - 1/u$, and let $a_{i+1}$ be a root of $X^p - X + a_i$ for $i \ge 1$. Kuhlmann shows that $\nu(a_i) = -p^{-i}$, that the field $K = k(a_i : i \ge 1)$ has the value group $\frac{1}{p^\infty}\mathbb{Z}$ and the residue field $k$, and, for $\eta$ with $\eta^p = 1/u$ and for $c_i = a_1 + \cdots + a_{i-1}$ with $i \ge 2$, that $\nu(\eta - c_i) = -p^{-i}$ and $\nu(\eta - c) < 0$ for each $c \in K$. Let $\Omega$ be an algebraic closure of $K$ with an extension of $\nu$, and let $L = K^h$ inside $\Omega$. Then $(c_i)_{i \ge 2}$ is a pCs in $L$ of the degree $p$, with $\lambda = 0$, and it is dependent. The polynomial $P = X^p + uX - 1/u$ is a separable first witness, with $\mu(P) = 1/(p - 1) > \lambda$, as Theorem 14.26.5, part 1, requires.

Status: proved here, given [Kuh10b, Example 4.19], Lemma 14.26.2, Theorem 14.25.1 and Theorem 4.2.11, part 3.

Lean: not in Lean.

*Proof.* We have $c_{i+1} - c_i = a_i$, so $\gamma_i = -p^{-i}$, which increases strictly, and $\lambda = 0$. So $(c_i)$ is a pCs, and $\eta$ is a limit, because $\nu(\eta - c_i) = \gamma_i$. Let $b \in L$ be a limit. Then $\nu(\eta - b) \ge 0$ by Lemma 14.26.2, part 2. The field $K$ is dense in $L$ (Theorem 4.2.11, part 3), so there is $c \in K$ with $\nu(b - c) > 0$, and then $\nu(\eta - c) \ge 0$, which is false. So $(c_i)$ has no limit in $L$. We have $c_i^p - 1/u = (c_i - \eta)^p$, with the value $-p^{1-i}$, so $(c_i)$ is of algebraic type over $L$, and $X^p - 1/u$ has a non constant value. The field $L$ is henselian of rank one and of characteristic $p$, with the residue field $k$. By Theorem 14.25.1, $d$ is a power of $p$ greater than $1$, and $d \le p$, so $d = p$. With $\lambda = 0 < \infty$, the pCs has the degree $p$, and it is dependent, because $\eta^p = 1/u \in L$. The values $\nu(a_i) = -p^{-i}$ give $\nu(c_i) = -1/p$ for each $i \ge 2$, so $\nu(uc_i) = 1 - 1/p \ge 0 = p\lambda$, and $P = (X^p - 1/u) + uX$ is a first witness by Lemma 14.26.2, part 6. Its derivative is $u \ne 0$. By the remark after Theorem 14.26.5, $\mu(P) = \nu(u)/(p - 1) = 1/(p - 1)$. $\square$

By [Kuh10b, Proposition 4.3], $K$ has a dependent Artin-Schreier defect extension, generated by a root of $X^p - X - (\eta/u)^p$. Neither example is a pair of $\mathcal{K}_3(k)$. In both the base has the transcendence degree $1$ over $k$, and the limit is algebraic over the base. They show that both kinds of Definition 14.26.1 occur for a pCs of degree $p$ over a henselian field with the residue field $k$. They do not show which kinds occur at a step of a pair of $\mathcal{K}_3(k)$. Theorem 14.27.4 puts the example of Example 14.26.13 into a pair of part 1 of $\mathcal{K}_3(\bar{\mathbb{F}}_p)$ with a dependent step of the degree $p$, and this pair lies in $\mathcal{D}_3$.

### Remarks

**Remark 14.26.14 (the chain of independent steps).** Let $(E, t)$ be an independent step of degree $p$ of $(F, \nu)$. Corollary 14.26.11 gives $(E_1, t)$ and $F_1$. If $(F_1, \nu) \in \mathcal{K}_3(k)$, then Theorem 14.14.7 applies to $(E_1, t)$. Either the type of $t$ over $E_1$ is transcendental, and then $(F_1, \nu) \in \mathcal{D}_3$ and $\nu$ has local uniformization on $F_1$ (Theorem 14.14.7, part 1, and Lemma 14.9.4), or it is algebraic with a degree $p^{e_1}$. If $e_1 = 1$ and the new step is independent, we repeat. As long as the chain continues with pairs of $\mathcal{K}_3(k)$ and independent steps of degree $p$, we get fields $L_m = E_m^h$ with $L_0 = E^h$ and $[L_m : L_0] = p^m$. Each $L_m$ lies in $h(F_m) = h(F)$ and is algebraic over $E$, so $L_m \subseteq \operatorname{IC}(E(t)/E)$. So if $\operatorname{IC}(E(t)/E)$ is finite over $E^h$, the chain has at most $\log_p[\operatorname{IC}(E(t)/E) : E^h]$ independent steps of degree $p$. We do not know whether this finiteness holds. Section 9.16 studies a finiteness of the same kind, FIN of Question 9.7.4, in another setting, and we did not transfer its results. Kuhlmann sketches the same move in [Kuh-def, Example 6.7]: for an independent Artin-Schreier defect extension and an algebraically closed residue field, a special form of Krasner's lemma puts the Artin-Schreier root into $K(x)^h$, and he replaces $K$ by its relative algebraic closure in $K(x)^h$. Theorem 14.26.10, part 1, proves this step for each separable first witness of degree $p$, Galois or not. For the dependent case he notes that Krasner's lemma is of no use, and Theorem 14.26.5, part 1, gives the reason in our setting: then $\mu(P) > \lambda$, and $t$ need not be close enough to a root.

Status: a remark.

**Remark 14.26.15 (henselian rationality).** We asked whether $E^h(t)$ is henselian rational when $E^h$ is not defectless. Kuhlmann calls an immediate function field $F/K$ of transcendence degree one henselian rational if $F^h = K(x)^h$ for some $x \in F$ [Kuh-def, Theorem 5.10, and the text after it], [ER2, Theorems 1.2 and 1.3]. For a step with the full group, $F/E$ is immediate of transcendence degree one, and $h(F) = h(E(t))$ by Definition 14.14.3. So $F/E$ and $E^h(t)/E^h$ are henselian rational, with the generator $t$, for each step, defectless or not. The property that kernel K3 needs is a generator of transcendental type, because Theorem 14.14.7, part 1, needs it. If the base is separable-algebraically maximal, each generator of an immediate transcendental extension has the transcendental type [ER2, Lemma 4.6], and the two properties agree. For a step of the degree $p$, $E^h$ is not separable-algebraically maximal, because a separable first witness gives an immediate separable extension of degree $p$ (Lemma 14.26.2, parts 4 and 7). For $e \ge 2$ we did not check this, because a first witness of degree $p^e$ need not be separable. For an independent step of degree $p$, Theorem 14.26.10, part 2, says that no generator of transcendental type over $E$ exists in $h(F)$. For a dependent step and for $e \ge 2$ we do not know. The open problem (HR) after [Kuh-def, Theorem 5.10] asks whether the hypothesis "tame" can be weakened to "henselian and perfect" or to "perfect", or dropped. The theorem of Dutta and Ghosh [DG26, Theorem 1.6] assumes a perfect base of rank one that equals its absolute ramification field. For a dependent step of the degree $p$, the field $E^h$ is not perfect, because a limit $\eta$ with $\eta^p \in E^h$ does not lie in $E^h$. So their theorem does not apply to $E^h$ in the case that Theorem 14.26.10 leaves open. Their theorem passes to the relative algebraic closure of the base in $F^h$, and Theorem 14.26.10 and Corollary 14.26.11 move the base in the same direction. Their [DG26, Problem 9.2] is the remaining case of their program over such a perfect base.

Status: a remark.

**Remark 14.26.16 (local uniformization and independent defect).** We looked for a theorem of local uniformization whose hypothesis is that only independent defect occurs. We found none.

1. [KK09, Theorem 1.2] gives local uniformization after a finite extension of the function field. [Kuh-def, Theorem 5.11] states it again, and the open problem (LU) after it asks for local uniformization without an extension of the function field. Corollary 14.26.11 extends $F$ only inside $h(F)$, so the missing piece is the descent HD, which is open (Definition 14.15.8).
2. ElHitti and Ghezzi show that an extension of the type of the example of Cutkosky and Piltant is a dependent Artin-Schreier defect extension [EG15, Theorem 4.6]. The open problem (CPE) at the end of [Kuh-def, Section 6] asks whether strong monomialization can be proved when only independent Artin-Schreier defect extensions occur. Cutkosky answers this in the negative in one case: there is a tower of two independent Artin-Schreier defect extensions of two-dimensional valued function fields over an algebraically closed field of characteristic $p$ along which strong local monomialization fails [Cut23, Theorem 4.1]. These results concern the monomialization of a map of regular local rings, and they do not concern local uniformization of one valuation. So independence alone does not give strong local monomialization, and we know no route from independence to local uniformization other than Corollary 14.26.11 and a descent.
3. [CKR25, Theorem 1.4] characterizes independent defect of a Galois extension of prime degree by the vanishing of the module of Kähler differentials of the valuation rings, and [KR23, Proposition 3.7] characterizes it by the distance. We found no use of these characterizations for local uniformization.

Status: a remark.

**Remark 14.26.17 (the six halves).** Each pair of the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$ has a step with the full group, and each such step is of algebraic type, with a degree $p^e$ (Corollary 14.14.8, part 3, and Corollary 14.25.4). Sections 14.25 and 14.26 split such a step into three cases: $e = 1$ and independent, $e = 1$ and dependent, and $e \ge 2$. In the first case Theorem 14.26.10 and Corollary 14.26.11 give the chain of Remark 14.26.14, and the open parts are its end and the descent HD. In the second and third cases this section gives no new tool. The halves K3.a$^{\mathrm{nf}}$, K3.b$^{\mathrm{nf}}$ and K3.c$^{\mathrm{nf}}$ are as in Remark 14.25.7, item 2. So no half of Definition 14.14.17 is proved, and K3.a, K3.b, K3.c, kernel K3, kernel G, kernel P and Target T0 stay open.

Status: a remark.

**Question 14.26.18 (the w halves after the dichotomy).** Let $(F, \nu)$ be a pair of the class of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ or K3.c$^{\mathrm{w}}$, and let $(E, t)$ be a step with the full group, of the degree $p^e$.

1. Let $e = 1$, and let the step be dependent. Does $\nu$ have local uniformization on $F$?
2. Let $e = 1$, and let the step be independent. Let $F_1, F_2, \dots$ be the fields of the chain of Remark 14.26.14.
   - (a) Does each $(F_m, \nu)$ satisfy condition 5 of Definition 14.9.1, so that $(F_m, \nu) \in \mathcal{K}_3(k)$?
   - (b) Does the chain end after finitely many steps with a step of transcendental type? It has finitely many independent steps if $\operatorname{IC}(E(t)/E)$ is finite over $E^h$.
   - (c) Does HD($F_m/F$) hold?
   If (a) and (c) hold and the chain ends at $F_m$ with a step of transcendental type, then $\nu$ has local uniformization on $F$, by Theorem 14.14.7, part 1, and Lemma 14.9.4 on $F_m$, and by the definition of HD($F_m/F$), as in Corollary 14.26.11, part 3.
3. Let $e \ge 2$. Is there a division of the first witnesses of degree $p^e$ in the style of Theorem 14.26.5, and what does it give?

The question does not say whether the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$ are empty, and this is open too. Section 14.27 tests two routes to emptiness and shows that both fail (Remark 14.27.8). A positive answer to parts 1, 2 and 3 for all such pairs would prove the three halves K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$. In part 2 the local uniformization on $F_m$ has the status of Lemma 14.9.4.

Status: open for each prime $p$. Part 2(a) has a positive answer for K3.a$^{\mathrm{w}}$ and K3.b$^{\mathrm{w}}$, and for K3.c$^{\mathrm{w}}$ a negative answer at $F_m$ gives local uniformization on $F_m$ (Proposition 14.29.1). Section 14.29 gives partial results on parts 1, 2(c) and 3 (Propositions 14.29.2 and 14.29.6, Theorem 14.29.4), and Remark 14.29.10 states what remains. For part 1, Section 14.30 studies the descent along the move $F^\natural/F$ of a dependent step: it is no instance of $\mathrm{D}^{\mathrm{ins}}_4$ or $\mathrm{D}^{\mathrm{c}}_4$ (Lemma 14.30.2), it is of singular type (Proposition 14.30.6), at a fixed finite set its conclusion holds in a strong form exactly when a stable model exists (Theorem 14.30.5), and it follows from three instances of T7$^{\mathrm{rc}}$ in the cell 5 (Theorem 14.30.8). Remark 14.30.13 states what remains of part 1. Section 14.31 proves (Par) and the existence of stable models for each finite set when $F^\natural$ is purely transcendental over a subfield $L \subseteq F$ that is dense in $F^\natural$ (Theorem 14.31.4), and it checks this for the dependent step of the pair of Theorem 14.27.4 (Theorem 14.31.6). If $F$ is separably generated over $L$, such a pair lies in $\mathcal{D}_3$ (Proposition 14.31.5). So this does not touch the pairs of the question, and part 1 stays open (Remark 14.31.9). Section 14.32 shows that $F$ is dense in $F^\natural$ if and only if $E(t)$ is dense in $E(t, \eta)$, and that then $\Gamma_{F^\natural} = \Gamma$ (Proposition 14.32.2). A move that is not dense is ramified, or it deforms into a separable dependent Artin-Schreier move outside $h(F)$ (Lemma 14.32.1 and Proposition 14.32.3). At a regular local ring, (Par) is one condition on the form $dc$, and density gives no control of it (Theorem 14.32.4 and Corollary 14.32.5). We could not decide which of these cases occur for the pairs of the question, so part 1 stays open (Remark 14.32.9). Section 14.33 uses the data of the classes. The ramified case does not occur when $\Gamma$ is $p$-divisible, nor along any chain of moves that starts at such a pair (Proposition 14.33.2 and Corollary 14.33.3). In part 3, and in parts 1 and 2 with $\dim_{\mathbb{F}_p}\Gamma/p\Gamma \ge 1$, the group does not exclude it, and a ramified base change gives again a dependent step with the full group (Proposition 14.33.4). The deformed move of the case (N) contradicts no property of the classes: it is a dependent Artin-Schreier defect extension of $h(F)$, and we do not know whether the chain of such moves ends (Propositions 14.33.5 and 14.33.7). Remark 14.33.11 states the open list, and part 1 stays open. Section 14.35 asks whether the chain of deformed moves ends. For $\rho = 0$ in the case (N), the field $h(F)$ has explicit separable immediate extensions of each degree $p^n$, so the bounded degree criterion of Proposition 14.33.7 never applies (Theorem 14.35.4). The distances along the chain lie in a dense group and give no bound (Proposition 14.35.6). An infinite chain gives a pCs of algebraic elements with the limit $t$, or puts $t$ into the completion of $\bigcup_jE_j$, and no contradiction (Proposition 14.35.7). The chain ends when the dependent defect length $\ell(h(F))$ is finite (Corollary 14.35.10). For $\rho = 0$ this length is $0$ or $\infty$, and it is $0$ exactly when the completion of $F$ is perfect, that is, when $F$ is deeply ramified in the sense of Kuhlmann and Rzepka (Proposition 14.35.14). In the case (N) it is $\infty$, so this hypothesis gives no end of the chain for $\rho = 0$ (Corollary 14.35.15). For $\rho \ge 1$ it is undecided. We could not decide whether the chain ends for the pairs of the question, so part 1 stays open (Remark 14.35.13). Section 14.36 restates (Par) for a finite set $Z$ as a $p$-monomial form $u\mu^p\omega_1$ of $dc'$, for some generator $c'$ of $F^p(c)$, on a uniformizing model for $Z$, and with $c' = c$ for $p = 2$ (Theorem 14.36.3). It gives the normal form of $dc$ in monomial coordinates, with the conditions on the exponents modulo $p$ and on the residues (Proposition 14.36.4). If $F$ is deeply ramified, then $\rho = 0$ and the move is of type (D), and this gives no control of $dc$ at a fixed ring (Theorem 14.36.10). We could not prove (Par) in that case, so part 1 stays open (Remark 14.36.13). Section 14.37 shows that in the pair of Theorem 14.27.4 the form $dc$ itself is $p$-monomial on a model for each finite set, and that this pair has the case (D) and $\rho = 0$ without being deeply ramified (Theorem 14.37.3). This pair lies in $\mathcal{D}_3$, so part 1 stays open (Remark 14.37.6).

### Exercises

1. In Lemma 14.26.2, part 7, show that $X^p - b$ with $b \in L$ is a first witness if and only if some $p$-th root of $b$ in $\Omega$ is a limit of $(c_n)$.
2. Let $P = X^p + sX + b \in L[X]$ with $s \ne 0$. Show that the differences of the roots of $P$ are the nonzero roots of $Y^p + sY$, and deduce $\mu(P) = \nu(s)/(p - 1)$.
3. For $p = 2$, check in Example 14.26.13 that the two roots of $X^2 + uX - 1/u$ differ by $u$, and compute $\mu(P)$.
4. Show that a pCs of degree $p$ in a henselian perfect field is independent, and compare with Proposition 9.25.5.
5. Explain why Theorem 14.26.10 does not apply to Example 14.26.12, although its pCs is independent.

### What this section does not prove

- It does not decide which kind of Definition 14.26.8 occurs at a step of a pair of $\mathcal{K}_3(k)$, and it does not show that the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ or K3.c$^{\mathrm{w}}$ are not empty.
- It does not prove local uniformization for a pair with a dependent or an independent step, and it does not treat steps with $e \ge 2$.
- It does not prove that $(F_1, \nu)$ of Corollary 14.26.11 satisfies condition 5 of Definition 14.9.1, that the chain of Remark 14.26.14 ends, or that HD($F_1/F$) holds.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six statements of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Definitions 14.26.1 and 14.26.8: definitions of this section.
- Lemma 14.26.2: proved here, given Theorem 14.25.1 and Theorem 4.2.11, part 4.
- Lemma 14.26.3: proved here, given Lemma 14.26.2, [KR23, Proposition 2.13 and Lemma 2.14] and Theorem 4.2.11.
- Lemma 14.26.4 and Theorem 14.26.5: proved here, given Lemmas 14.26.2 and 14.26.3 and Theorems 4.2.9 to 4.2.11.
- Proposition 14.26.6: proved here, given the results above, [Kuh10b, Lemmas 2.17, 2.21 and 2.24 and Section 4], and [KR23, Proposition 2.13 and Lemma 2.14].
- Lemma 14.26.7 and Proposition 14.26.9: proved here, given Theorems 14.14.7, 14.25.1 and 14.25.3, Lemmas 14.14.6, 3.58.5 and 14.26.2 and Theorem 4.2.11.
- Theorem 14.26.10: proved here, given the results above. Part 2 uses Theorem 9.4.10, a result of this project with no outside reading.
- Corollary 14.26.11: proved here. Part 3 is the definition of HD, which is open.
- Examples 14.26.12 and 14.26.13: proved here, given Example 14.25.5 and [Kuh10b, Examples 4.16 and 4.19].
- Remarks 14.26.14 to 14.26.17: remarks.
- Question 14.26.18: open for each prime $p$. Part 2(a) is answered for K3.a$^{\mathrm{w}}$ and K3.b$^{\mathrm{w}}$ by Proposition 14.29.1, and Remark 14.29.10 states what remains. Section 14.30 reduces the descent along the move of a dependent step at a fixed finite set to a stable model, and Remark 14.30.13 states what remains of part 1. Section 14.31 proves the strong form (Par) in a named case of $\mathcal{D}_3$, and Remark 14.31.9 states what remains.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The dichotomy of Theorem 14.26.5 is the division of Kuhlmann [Kuh10b, Section 4], stated for the first witnesses of a pseudo Cauchy sequence. The criterion by the root distance and the swallowing argument of Lemma 14.26.4 are the argument that Kuhlmann sketches in [Kuh-def, Example 6.7], with the residue argument of Theorem 4.2.10 in place of his special form of Krasner's lemma. The passage to the absolute ramification field follows [KR23, Section 2]. We did not use the correction [Kuh18] of [Kuh10b], which concerns Lemma 4.12 of that paper.

- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: Lemmas 2.17, 2.21 and 2.24 and the definition of a dependent extension in Section 4, in Proposition 14.26.6; Examples 4.16 and 4.19, in Examples 14.26.12 and 14.26.13; Proposition 4.3 and the statement after Proposition 4.2, for comparison.
- [Kuh18] F.-V. Kuhlmann, Correction and notes to the paper "A classification of Artin-Schreier defect extensions and characterizations of defectless fields", Illinois J. Math. 63 (2019), 463-468, arXiv 1812.01836. Not used; it corrects Lemma 4.12 of [Kuh10b].
- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used: Proposition 2.13 and Lemma 2.14, in Lemma 14.26.3 and Proposition 14.26.6; Proposition 3.7, for comparison.
- [Kuh-def] F.-V. Kuhlmann, The defect, arXiv 1004.2135. Used: Theorem 5.10 and the open problem (HR) after it, Theorem 5.11 and the open problem (LU) after it, Example 6.7 and the open problem (CPE) at the end of Section 6, for comparison, in Remarks 14.26.14 to 14.26.16.
- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Theorems 1.2 and 1.3 and Lemma 4.6, for comparison, in Remark 14.26.15.
- [DG26] A. Dutta and R. Ghosh, Relative approximation degrees and the henselian rationality problem over perfect fields, arXiv 2609.03451, not refereed. Used: Theorem 1.6 and Problem 9.2, for comparison, in Remark 14.26.15.
- [EG15] S. ElHitti and L. Ghezzi, Dependent Artin-Schreier defect extensions and strong monomialization, arXiv 1508.06983. Used: Theorem 4.6, for comparison, in Remark 14.26.16.
- [Cut23] S. D. Cutkosky, A counterexample to strong local monomialization in a tower of two independent defect Artin-Schreier extensions, arXiv 2302.07710. Used: Theorem 4.1, for comparison, in Remark 14.26.16.
- [CKR25] S. D. Cutkosky, F.-V. Kuhlmann and A. Rzepka, On the computation of Kähler differentials and characterizations of Galois extensions with independent defect, Math. Nachr. 298 (2025), no. 5, 1549-1577, arXiv 2305.10022. Used: Theorem 1.4, for comparison, in Remark 14.26.16.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Used: Theorem 1.2, for comparison, in Remark 14.26.16.
