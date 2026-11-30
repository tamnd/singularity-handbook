---
title: Examples and checks
nodes: []
sources: [Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Examples and checks

This section gives four examples. Example 5.6.1 has a value group that is not finitely generated, a defect step over the base $K_G(t)^h$, and a tie with $\beta_J \in pG \setminus p\Gamma$. Example 5.6.2 shows that the first form of Theorem 5.5.3 is false (Remark 5.5.4), and it shows the correction. Example 5.6.3 gives fields with $m = 1$ and a finite distance. Example 5.6.4 is a test of Step 2 of the proof of Theorem 5.5.3 with an infinite set of primes. The section ends with the list of the things that were checked by a computer and the things that were not checked.

In each example the field lies in a Hahn field $H_G = k((X^G))$, with $\nu$ the least exponent, and $k$ is algebraically closed of characteristic $p$. The field $H_G$ is henselian (Lemma 5.2.4, part 3), and the henselization of a subfield is taken inside $H_G$. The step (a) of the proof of Lemma 5.5.2 (the induction with roots of $1$-units) works in each henselian field that contains the elements $x_j$ and $W$, and we use it in this form.

**Example 5.6.1 (a value group that is not finitely generated).** Let $p = 3$, $m = 2$, $x_1 = X^1$, $x_2 = X^{\sqrt2}$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $G = \mathbb{Z}[1/2] + \mathbb{Z}\sqrt2$.

1. The group. Each element of $G/\Gamma \cong \mathbb{Z}[1/2]/\mathbb{Z}$ has an order that is a power of $2$, so $(G, \Gamma)$ is a union base pair. Lemma 5.2.2, part 2, gives $G/3G \cong (\mathbb{Z}/3)^2$, with the classes of $1$ and $\sqrt2$ as a basis. Also $\mathbb{Z}[1/2] = 2\mathbb{Z}[1/2]$, so $G/2G \cong \mathbb{Z}/2$.
2. The elements. Put $e_i = -(2^i + 1)/2^{i + 2}$ for $i \ge 1$. Then $e_1 = -3/8$, and the $e_i$ increase strictly to $-1/4$. Put
$$\sigma = \sum_{i \ge 1}x_1^{e_i} \in H_G, \qquad t = \sigma^3 - \sigma = \sum_{i \ge 1}x_1^{3e_i} - \sum_{i \ge 1}x_1^{e_i}.$$
The numbers $3e_i$ lie in the interval $[-9/8, -3/4)$, with $3e_1 = -9/8$, and they increase to $-3/4$. They lie below all the $e_i$. So $\operatorname{acc}(\sigma) = -1/4$ and $\operatorname{acc}(t) = -3/4$. By Lemma 4.2.15, part 2, read over the union base (Proposition 5.3.3, item 3), $\operatorname{dist}(\sigma, K_G) = -1/4$ and $\lambda = \operatorname{dist}(t, K_G) = -3/4$. Here $K_G = k(X^G)$, and the homomorphism $\varphi$ is $g \mapsto X^g$.
3. The field. Let $F = k(x_1, x_2, \sigma) \subseteq H_G$. The element $t$ is transcendental over $K_G$: otherwise $K_G^h(t) \subseteq H_G$ is an immediate algebraic extension of $K_G^h$, so $t \in K_G^h$ by Theorem 5.2.6, and $\lambda = \infty$. So $\sigma$ is transcendental over $K_G$, and $\operatorname{trdeg}_kF = 3 = m + 1$. The residue field of $F$ is $k$, and $\Gamma_F \subseteq G$. The step (a) of the proof of Lemma 5.5.2, in $h_{H_G}(F)$ with $W = \sigma$ and $d$ a power of $2$, gives $X^{e_i} \in h_{H_G}(F)$ for each $i$. The $e_i$ have odd numerators and the denominators $2^{i + 2}$, so $\Gamma + \sum_i\mathbb{Z}e_i = G$. So $\Gamma_F = G$. The rational rank is $2$, and $\dim_{\mathbb{F}_3}G/3G = 2$. So $(F, \nu)$ satisfies the hypotheses of Theorem 5.1.1, with these $x_1, x_2$, and $X^g \in F^h = h_{H_G}(F)$ for each $g \in G$. As a separate check, a computer found polynomials $P_1, P_2, P_3$ in one variable, of the degrees $8$, $16$ and $32$, with coefficients in $\mathbb{F}_3[x_1, x_1^{-1}]$ and with $\nu(P_j(\sigma)) = -47/16, -187/32, -747/64$. These values lie in $G$ and have the exact denominators $2^4$, $2^5$ and $2^6$.
4. The $p$-basis. $F = F^3(x_1, x_2, t)$, because $\sigma = \sigma^3 - t$. So $(x_1, x_2, t)$ is a $p$-basis of $F$, as in Proposition 3.55.7, part 1.
5. The defect step. Let $N = K_G(t)^h$. Then $F^h = N(\sigma)$, with $\wp(\sigma) = t$. We show that $\sigma \notin N$. Assume $\sigma \in N$. Lemma 4.2.29, read over $K_G$ (Proposition 5.3.3), gives $f \in K_G[X]$ with $\nu(\sigma - f(t)) > 0$. The polynomial $f$ is not constant, because $\operatorname{dist}(\sigma, K_G) = -1/4 < 0$. Put $h = X - f^3 + f$. Then $h(t) = \wp(\sigma - f(t))$, so $\nu(h(t)) > 0$ by Lemma 4.2.21, part 2. Lemma 4.2.26, read over $K_G$, gives $\operatorname{dist}(h(t), K_G) = \min_j(\beta_j(h) + j\lambda)$, and this distance is at least $\nu(h(t) - 0) > 0$. So $\beta_1(h) + \lambda > 0$. In characteristic $3$, $h^{[1]} = 1 + f^{[1]}$, so $\nu(1 + f^{[1]}(t)) > 3/4$, and $\beta_1(f) = 0$. Lemma 4.2.26 for $f$ gives $\operatorname{dist}(f(t), K_G) \le \beta_1(f) + \lambda = -3/4$. But $\operatorname{dist}(\sigma - f(t), K_G) \ge \nu(\sigma - f(t)) > 0$, so Lemma 4.2.15, part 4, gives $\operatorname{dist}(f(t), K_G) = \operatorname{dist}(\sigma, K_G) = -1/4$. This is a contradiction. So $\sigma \notin N$, and $[N(\sigma) : N] = 3$ by Lemma 4.2.21, part 1. The field $N(\sigma)$ lies in $H_G$, and $N$ contains $K_G$, so both fields have the value group $G$ and the residue field $k$. So $N(\sigma)$ is a defect step over $N$.
6. A tie. Let $b = x_1^{1/2} \in K_G$. The element $\sigma - bt$ has $\wp(\sigma - bt) = t - \wp(bt) = f(t)$ with $f = (1 + b)T - b^3T^3$. Then $\beta_1 = \nu(1 + b) = 0$, $\beta_2 = \infty$, because $\binom32 = 3 = 0$ in $k$, and $\beta_3 = \nu(b^3) = 3/2$. So $\beta_1 + \lambda = \beta_3 + 3\lambda = -3/4$, $M(f) = \{1, 3\}$ and $J = 3$. Here $\beta_J = 3/2 = 3 \cdot \frac12$ lies in $3G$ and not in $3\Gamma$. This agrees with Theorem 5.3.7, and it shows that its conclusion $\beta_J \in pG$ cannot be replaced by $\beta_J \in p\Gamma$. Also $(J - 1)\lambda = -3/2 \in G$, as in Step 0 of the proof of Theorem 5.3.7.
7. The reduction. For this $f$ the data of Proposition 5.3.6 are $E = 1$, $d_3 = f^{[3]}(a_r) = -b^3$ and $c_r = -b(S - a_r)$. For each $a$ and $\rho$,
$$f(a + \rho) - \wp(-b\rho) = f(a) + \rho,$$
because $(a + \rho)^3 = a^3 + \rho^3$ in characteristic $3$. So $f^{(r)} = f(a_r) + (S - a_r)$, the first coefficient is $b_1 = (1 + b) - b = 1$, the polynomial $Q_1 = (1 + b)^3 - b^3$ of Proposition 5.3.6 is $1$, and $\mu' = \nu(b_1) + \lambda = -3/4 < 0$. This is Case 1 of the proof of Theorem 5.3.8. The coefficients of $c_r$ lie in $K_G$, so $c_r$ has only the component of degree $0$, $f^0 = f^{(r)}$, and $J(f^0) = 1$. The new root is $(\sigma - bt) - c_r(t) = \sigma - ba_r$, which differs from $\sigma$ by an element of $K_G$.
8. The chain and the descent. The extension $F^h | N$ is Galois of degree $3$, so the group $\Pi_1$ of Proposition 5.4.10 is a $3$-group, and $n_0 = 1$. The chain has one step, $L_1 = N(\sigma) = F^h$. The element $\sigma$ is a coordinate of $F^h$ over $B$: it is transcendental over $B$, $B(\sigma)^h$ contains $t = \sigma^3 - \sigma$ and so $N$ and $F^h$, $F^h | B$ is immediate, and $\operatorname{dist}(\sigma, B) = -1/4$. The proof of Theorem 5.5.3 uses only that $V$ is a coordinate of $F^h$ over $B$, so we can take $V = \sigma$. Then $S(\sigma) = \{e_i : i \ge 1\}$, $G_\sigma = G$, Step 2 is empty, and $V'' = \sigma$. So $E' = k(x, \sigma) = F$, and M($F$) is Theorem 3.47.2, part 3, in case (a), for $F$ itself. This M($F$) is not new. The example tests the parts of the proof over a union base: a defect step over $K_G(t)^h$, the class $pG$ in Theorem 5.3.7 and the reduction of Theorem 5.3.8. The representative $g = t$ itself has $f = T$ and $J = 1$.
9. The Kummer degree. For $n_0 = 2$, Lemma 5.4.5 gives the degree $|G/2G| = 2$, and not $n_0^m = 4$ (Example 5.4.6, part 1).

**Example 5.6.2 (the first form of Theorem 5.5.3 is false).** Let $p = 5$, $m = 1$, $x = X^1$, $\Gamma = \mathbb{Z}$, $G = \frac13\mathbb{Z}[1/2]$, and
$$s = \sum_{n \ge 1}X^{1 - 2^{-n}} \in H_G, \qquad F = k(x^{1/3}, s) \subseteq H_G,$$
with $x^{1/3} = X^{1/3}$.

1. The group. Each element of $G/\mathbb{Z}$ has an order $3 \cdot 2^j$ or $2^j$, which is prime to $5$. So $(G, \mathbb{Z})$ is a union base pair. The number $3$ is a unit modulo $5$, and $\frac13 = 2 - 5 \cdot \frac13$, so $\frac13 \equiv 2 \cdot 1$ modulo $5G$. So $G/5G \cong \mathbb{Z}/5$, with the class of $\nu(x) = 1$ as a basis.
2. The field. The support of $s$ is $\{1 - 2^{-n}\}$, so $\operatorname{acc}(s) = 1$ and $\operatorname{dist}(s, K_G) = 1$. The step (a) of the proof of Lemma 5.5.2, in $h_{H_G}(F)$ with $d = 2^n$, which is prime to $5$, gives $X^{1 - 2^{-n}} \in h_{H_G}(F)$ for each $n$. With $X^{1/3} \in F$ this gives $\Gamma_F = G$. If $s$ were algebraic over $k(x^{1/3})$, then $\Gamma_F$ would contain $\frac13\mathbb{Z}$ with a finite index, which is false. So $\operatorname{trdeg}_kF = 2 = m + 1$, the residue field is $k$, and $(F, \nu)$ satisfies the hypotheses of Theorem 5.1.1.
3. The $p$-basis. $x^{1/3} = x^2(x^{-1/3})^5$, so $F = F^5(x, s)$, and $(x, s)$ is a $p$-basis of $F$. We take $t = s$. Then $\lambda = \operatorname{dist}(s, B) = 1$.
4. The descent. $F^h$ contains $X^{1/3}$ and the elements $X^{1 - 2^{-n}}$, so it contains $K_G$. It also contains $s$, and $F \subseteq K_G(s)$. So $F^h = K_G(s)^h = N$. The chain is empty, $n_0 = 1$, and $V = s$ is a coordinate of $F^h$ over $B$ with $\lambda_V = 1$.
5. The failure. $S(s) = \{1 - 2^{-n} : n \ge 1\}$, so $G_s = \mathbb{Z} + \sum_n\mathbb{Z}(1 - 2^{-n}) = \mathbb{Z}[1/2]$, and $\frac13 \notin G_s$. So $G_s \ne G$. By Lemma 5.5.1, part 3, and Lemma 5.5.2, part 2, each $V'' \in F$ with $\nu(V'' - s) > 1$ has $\Gamma_{k(x, V'')} = \mathbb{Z}[1/2] \ne G$. This is Remark 5.5.4.
6. The correction. The class of $g_1 = \frac13$ generates $G/G_s \cong \mathbb{Z}/3$. Put $g'_1 = \frac13 - 1 = -\frac23 < 1$, $b = x^{-2/3} \in F$ and $V_1 = s + x^{-2/3} \in F$. Then $S(V_1) = S(s) \cup \{-\frac23\}$, and $G_{V_1} = \mathbb{Z}[1/2] + \mathbb{Z}\frac23 = G$. So $V'' = V_1$ works in Theorem 5.5.3, and $k(x, V_1) \subseteq F \subseteq k(x, V_1)^h$.

The field $F$ is also $k(u, s)$ with $u = x^{1/3}$, and its value group is $G$, so M($F$) also follows from Theorem 3.47.2 with the base $k(u)$. The example does not give a new case of M. It shows that the choice of $x$ in Lemma 5.1.2, with a class that is a basis of $G/pG$, does not give $G_V = G$ in general. With the choice $u$ in place of $x$ the failure does not occur, because then $\Gamma = \frac13\mathbb{Z}$ and $G_s = G$.

**Example 5.6.3 (the groups $\mathbb{Z}[1/\ell]$).** Let $m = 1$, $x = X^1$, $\Gamma = \mathbb{Z}$, and let $(\ell, p)$ be one of the pairs $(2, 3)$, $(3, 2)$, $(2, 5)$ and $(5, 3)$. Let $G = \mathbb{Z}[1/\ell]$, $s = \sum_{n \ge 1}X^{1 - \ell^{-n}} \in H_G$ and $F = k(x, s)$. This is the field $E$ of Example 3.46.17, with $u = X$ and $y = s$. Each element of $G/\mathbb{Z}$ has an order that is a power of $\ell$, so $(G, \mathbb{Z})$ is a union base pair, and $G/pG \cong \mathbb{Z}/p$ with the class of $1$ as a basis. Example 3.46.17 shows $\Gamma_F = G$ and that $s$ is transcendental over $k(x)$. The pair $(x, s)$ is a $p$-basis of $F$, and $\lambda = \operatorname{dist}(s, K_G) = \operatorname{acc}(s) = 1$. So the case $\lambda < \infty$ of Theorem 5.1.1 occurs with $m = 1$. Chapter 4 excludes this case for $m = 1$ over the base $k(x)$ (Remark 4.6.7). Here $F^h = K_G(s)^h$, $V = s$, $S(s) = \{1 - \ell^{-n}\}$ and $G_s = \mathbb{Z} + \sum_n\mathbb{Z}(1 - \ell^{-n}) = G$. So Step 2 of the proof of Theorem 5.5.3 is empty, $V'' = s$, and M($F$) is Theorem 3.47.2, part 3, in case (a), for $F$ itself. Example 3.55.21 gives other elements of the same kind.

**Example 5.6.4 (an infinite set of primes).** Let $p = 5$, $m = 1$, $x = X^1$, $\Gamma = \mathbb{Z}$, let $P$ be the set of the primes $\ell \ne 5$, and let $G = \sum_{\ell \in P}\mathbb{Z}\frac1\ell$. Put
$$s = \sum_{\ell \in P,\ \ell \ne 3}X^{1 - 1/\ell} \in H_G, \qquad F = k(x^{1/3}, s),$$
where the sum runs over the primes in increasing order, so the support is well ordered and has the accumulation point $1$.

1. Each element of $G/\mathbb{Z}$ has a square free order with prime factors in $P$, so $(G, \mathbb{Z})$ is a union base pair. For $\ell \in P$ take $c \in \mathbb{Z}$ with $c\ell \equiv 1$ modulo $5$. Then $\frac1\ell - c = 5 \cdot \frac{(1 - c\ell)/5}{\ell} \in 5G$. So $G/5G \cong \mathbb{Z}/5$, with the class of $1$ as a basis.
2. As in Example 5.6.2, step (a) of the proof of Lemma 5.5.2 with $d = \ell$ gives $\Gamma_F = G$, and $(x, s)$ is a $p$-basis of $F$. Also $\lambda = 1$, $F^h = K_G(s)^h$ and $V = s$.
3. $G_s = \mathbb{Z} + \sum_{\ell \ne 3}\mathbb{Z}(1 - \frac1\ell) = \sum_{\ell \in P, \ell \ne 3}\mathbb{Z}\frac1\ell$. The denominators of its elements are not divisible by $3$, so $\frac13 \notin G_s$, and $G_s \ne G$.
4. Step 2 of the proof of Theorem 5.5.3 with $g_1 = \frac13$ and $g'_1 = -\frac23 < 1$ gives $V_1 = s + x^{-2/3} \in F$ with $G_{V_1} = G$.

### What was checked by a computer

The scripts use only the standard library of Python 3, and they were run with `python3 -I`. The first three print a line for each check and end with "ALL CHECKS PASSED". The fourth prints the computed values, and each value is the expected one.

- The first script checks: the $e_i$ and the interval $[-9/8, -3/4)$ of the $3e_i$; $\Gamma + \sum_i\mathbb{Z}e_i = G$ on the first $10$ terms; the tie of Example 5.6.1, part 6, $\beta_3 = 3/2 \in 3G \setminus 3\Gamma$ and $(J - 1)\lambda \in G$; the classes $e_a$ modulo $3G$ of item 4 of the proof of Theorem 5.3.8; $G = \Gamma + 3G$ on samples; $|G/2G| = 2$; the identity of Example 5.6.1, part 7, on all $729$ triples $(b, a, \rho)$ of $\mathbb{F}_9$; the groups of Example 5.6.2, with $\frac13 \notin \mathbb{Z} + \mathbb{Z}S(s)$, $g'_1 = -\frac23$ and the basis of $G/5G$; the four pairs of Example 5.6.3; and $\frac19 \notin \frac13\mathbb{Z}$ for Example 5.4.6, part 2. It has $21$ checks.
- The second script checks the exponents and accumulation points of Example 5.6.1, the values of the polynomials $P_1, P_2, P_3$ of part 3, the tie, the classes modulo $3G$, $|G/2G| = 2$, the identity of part 7 and the numbers $b_1 = Q_1 = 1$ and $\mu' = -3/4$.
- The third script checks that $\wp(\sum_ix^{-1/p^i})$ telescopes to $1/x$, $G = \Gamma + 3G$ on samples, the number $\frac19$ of Example 5.4.6, part 2, and the levels of Remark 5.4.4.
- The fourth script checks the groups of Examples 5.6.2 and 5.6.4 with truncated supports (the primes below $200$ in Example 5.6.4).

The identity of Example 5.6.1, part 7, is a polynomial identity of degree at most $3$ in each of $b$, $a$ and $\rho$ over $\mathbb{F}_3$. A check on all of $\mathbb{F}_9^3$ proves it, because a polynomial of degree less than $9$ in each variable that vanishes on $\mathbb{F}_9^3$ is $0$. The text also gives a proof by hand.

### What was not checked

- A reader of the project who did not write them checked the group computations of the four examples by computer, and the identities of Example 5.6.1, parts 6 and 7, by hand. Parts 4 and 5 of Example 5.6.1 had no check by a second person.
- The scripts check groups and identities with truncated data. They do not check that the fields are henselian, that the extensions are immediate, or the claims on distances. These claims rest on the lemmas cited in the examples.
- The claim $\sigma \notin N$ of Example 5.6.1, part 5, uses Lemmas 4.2.26 and 4.2.29 read over a union base (Proposition 5.3.3). These ports had one line by line check against Section 4.2, and the claim itself had no check by a second person.
- The values of $P_1, P_2, P_3$ in Example 5.6.1, part 3, were computed with truncated series. The text does not give a proof by hand of these values. The proof of $\Gamma_F = G$ does not use them.
- No example gives a new case of M($F$). In Examples 5.6.1 and 5.6.3, $F$ is itself the field $E'$, and in Example 5.6.2 the field $F$ is rational over $k$ in other coordinates. The project has no example where Theorem 5.1.1 gives M($F$) and no other result of the handbook gives it.

### What this section does not prove

- The section does not prove Theorem 5.1.1 again. It tests its parts on examples.
- It does not give an example of a field $F$ with a nontrivial tame part, $n_0 > 1$, and a finite distance.
- It does not give a field where Theorem 5.1.1 is the only source of M($F$).

### Status

- The examples are results of this project. They are elementary, given the cited lemmas.
- A reader of the project who did not write them checked the group computations of the four examples by computer, and the identities of Example 5.6.1, parts 6 and 7, by hand. Parts 4 and 5 of Example 5.6.1 had no check by a second person.
- The four scripts are not published with this text. The first three end with "ALL CHECKS PASSED", and the fourth prints the expected values. Each check in the list above is an identity of rational numbers or of finitely many group elements, and a reader can repeat it by hand or with a short program.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

Example 5.6.3 is Example 3.46.17, and Example 3.55.21 gives the same group in the complete case. The test field of Example 5.6.4 was chosen so that $S(V)$ misses one prime and $F$ contains an element whose value has this prime as its denominator.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hahn fields and henselizations, in the form of Sections 4.2 and 3.55. The section numbers were not compared.
