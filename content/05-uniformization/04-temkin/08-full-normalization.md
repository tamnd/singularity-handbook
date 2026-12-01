---
title: "The full normalization for the step of degree $p$"
nodes: []
sources: [KK05, KK09, Kuh-book, CP08, CP09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The full normalization for the step of degree $p$

Section 4.5 proves the purely inseparable step $z^p = f(x)$ over an Abhyankar base of rank one when $f$ has the special form $g(x^p) + Gx + b$ (Theorem 4.5.16). For a general polynomial $f$ it leaves one case open: the dominant index is $p^a$ with $a \ge 1$, and the change of $z$ by one monomial at a time (the peeling) may not stop. In this section we close this case. One change $z' = z - R(x)$ with a polynomial $R$ is sufficient for each polynomial $f$ with $f' \ne 0$ (Theorem 4.8.3). A rational function gives no new case. So we prove henselian rationality and local uniformization for each purely inseparable step of degree $p$ over $K_0(x)$ (Theorem 4.8.6).

This section proves one case of one step. It does not prove local uniformization in transcendence degree 4 or more. The last part of the section says what it does not prove.

### The idea

The cone theorem (Theorem 4.5.14) says this. If the dominant index is $p^a$ with $a \ge 1$, then the leading term of the coefficient $f_{p^a}(x)$ is a $p$-th power. So, to make the linear term dominant, it is sufficient to make sure that the leading term of $f_q(x)$ is not a $p$-th power for each power $q \ge p$ of $p$ that can be dominant.

Take a center $c \in K$ near $x$ and the Taylor expansion $f = \sum_k f_k(c)(X - c)^k$. For each $k \ge p$ with $p \mid k$, the coefficient $f_k(c)$ is a sum $\sum_e u^e\theta_{k,e}^p$ (Lemma 4.5.2). Its part of the class $0$ is $r_k^p$ with $r_k = \theta_{k,0}$. The sum of these parts, $\sum_{p \mid k} r_k^p(X - c)^k$, is the $p$-th power of the polynomial $R = \sum_{p \mid k} r_k(X - c)^{k/p}$. So the change $z \mapsto z - R(x)$, $f \mapsto f - R^p$, removes all of them at once, and it does not change the field.

After the change, the coefficient $\tilde f_q(x)$ with $p \mid q$ is a sum of terms $\binom{q + j}{q}\tilde f_{q + j}(c)(x - c)^j$. A term with $p \mid j$ is a coefficient with no part of the class $0$ times the $p$-th power $(x - c)^j$, so its leading term is not a $p$-th power. A term with $p \nmid j$ has an index $q + j$ prime to $p$. Lemma 4.5.10 shows that such an index is far from the minimum, so the value of the term is too large to matter when $c$ is near $x$. Thus the leading term of $\tilde f_q(x)$ is not a $p$-th power when $q$ is dominant, and the cone theorem leaves only the index 1. Then the Hensel step (Proposition 4.5.12) gives $x \in K(z')^h$.

### The setting and two facts

We use the setting of Section 4.5 with no change. So $p$ is a prime number, $k$ is an algebraically closed field of characteristic $p$, $m \ge 1$, $K_0 = k(u_1, \dots, u_m)$, $\nu$ is the monomial valuation of Section 4.5 with values $\nu(u_1), \dots, \nu(u_m)$ that are linearly independent over $\mathbb{Q}$, $s(n) = \sum_i n_i\nu(u_i)$, $\Gamma = s(\mathbb{Z}^m)$, and $K = K_0^h$. As in Section 4.5, the proofs use about $k$ only that it is perfect and that it is the residue field, and we do not state the results for other fields $k$. Let $E = \{0, \dots, p - 1\}^m$. We use two parts of Lemma 4.5.2 so often that we give them names.

- (V) Let $(F, \nu)$ be a valued field extension of $K_0$ with value group $\Gamma$, and let $\phi_e \in F$ for $e \in E$. Then $\nu(\sum_e u^e\phi_e^p) = \min_e(s(e) + p\nu(\phi_e))$. So such a sum is zero only if each $\phi_e$ is zero. If $\phi_e = 0$ for $e = 0$ and the sum is not zero, then its value lies in $s(e) + p\Gamma$ for some $e \ne 0$, and the exponent of its leading term (Lemma 4.5.7) is not in $p\mathbb{Z}^m$. (Lemma 4.5.2, part 1.)
- (P) Each $\beta \in K$ is $\beta = \sum_{e \in E} u^e\beta_e^p$ with one family $\beta_e \in K$, and $\beta_e \in K_0$ for each $e$ if $\beta \in K_0$. We call $\beta_0^p$ the *part of the class $0$* of $\beta$. (Lemma 4.5.2, part 2.)

For the last claim of (V): the exponent $n$ of the leading term has $s(n) = s(e) + ps(n')$ with $n' \in \mathbb{Z}^m$, so $n = e + pn'$ because $s$ is injective, and $n \notin p\mathbb{Z}^m$ because $e \ne 0$ lies in $E$.

The uniqueness in (P) has a consequence that we use. Let $\beta \in K_0$. Its decomposition in $K_0$ is also a decomposition in $K$, so by uniqueness it is the decomposition in $K$, and the part of the class $0$ of $\beta$ is the same in $K_0$ and in $K$.

Hasse derivatives. For $h \in K[X]$ we write $h^{[j]}$ for the Hasse derivatives, so that $h(X + T) = \sum_j h^{[j]}(X)T^j$, and $h_j = h^{[j]}$. We use three rules. First, the Taylor formula $h = \sum_n h_n(c)(X - c)^n$ for $c \in K$. Second, $((X - c)^n)^{[k]} = \binom{n}{k}(X - c)^{n - k}$, because $(X + T - c)^n = \sum_k \binom{n}{k}(X - c)^{n - k}T^k$. With the first rule this gives, for each $k \ge 0$,
$$h_k = \sum_{j \ge 0}\binom{k + j}{k}h_{k + j}(c)(X - c)^j. \qquad (1)$$
Third, the theorem of Lucas: if $p \mid n$ and $p \nmid k$, then $\binom{n}{k} \equiv 0 \bmod p$, because the last digit of $n$ in base $p$ is $0$ and the last digit of $k$ is not $0$.

For the data of a polynomial at $x$ we use the notation of Section 4.5: $L$, $\varphi_k$, the leading terms $\gamma_ku^{\mu_k}$, the dominant index $k_*$ (Lemma 4.5.11) and the number $\kappa_0$ of Lemma 4.5.11.

### The normalization at a center

**Definition 4.8.1 (the normalization at a center).** Let $f \in K[X]$ and $c \in K$. For each $k \ge p$ with $p \mid k$ write $f_k(c) = \sum_{e \in E}u^e\theta_{k,e}^p$ as in (P), and let $r_k = \theta_{k,0}$ and $D_k = \sum_{e \ne 0}u^e\theta_{k,e}^p$. Let
$$R_c(X) = \sum_{p \mid k,\ k \ge p} r_k(X - c)^{k/p} \in K[X], \qquad N_cf = f - R_c(X)^p.$$
We call $N_cf$ the *normalization of $f$ at the center $c$*.

The sums are finite, because $f_k = 0$ for $k > \deg f$. The Frobenius map of $K[X]$ is additive, so $R_c^p = \sum_{p \mid k,\ k \ge p} r_k^p(X - c)^k$ and $f_k(c) = r_k^p + D_k$. If $f \in K_0[X]$ and $c \in K_0$, then $f_k(c) \in K_0$, so $r_k \in K_0$ by (P) and the remark after it, and $R_c \in K_0[X]$.

**Lemma 4.8.2 (the coefficients of $N_cf$).** Let $f \in K[X]$, $c \in K$ and $\tilde f = N_cf$.

1. $\tilde f_k(c) = f_k(c)$ for $k = 0$ and for each $k \ge 1$ with $p \nmid k$, and $\tilde f_k(c) = D_k$ for each $k \ge p$ with $p \mid k$.
2. $\tilde f_k = f_k$ as polynomials for each $k \ge 1$ with $p \nmid k$. In particular $\tilde f_1 = f_1 = f'$.
3. Let $q \ge p$ with $p \mid q$, and let $y$ be an element of an extension field of $K$. Then $\tilde f_q(y) = A_q(y) + B_q(y)$, where
$$A_q(y) = \sum_{j \ge 0,\ p \mid j}\binom{q + j}{q}D_{q + j}(y - c)^j, \qquad B_q(y) = \sum_{j \ge 1,\ p \nmid j}\binom{q + j}{q}f_{q + j}(c)(y - c)^j.$$

Lean: `Singularity.hasseDeriv_pow_char_of_not_dvd`, `Singularity.hasseDeriv_mul_pow_char`, `Singularity.hasseDeriv_sub_pow_char_of_not_dvd`, `Singularity.eval_hasseDeriv_mul_sub_pow_char`, `Singularity.exists_pth_normalization`, `Singularity.sub_eval_pow_char`. The decomposition (P) and the values of the coefficients are not in Lean.

*Proof.* Part 1. By the Taylor formula, $f = \sum_k f_k(c)(X - c)^k$, and $\tilde f_k(c)$ is the coefficient of $(X - c)^k$ in $\tilde f$. The polynomial $R_c^p = \sum r_k^p(X - c)^k$ has the coefficient $r_k^p$ at $(X - c)^k$ for $k \ge p$ with $p \mid k$, and the coefficient $0$ at the other $k$. So $\tilde f_k(c) = f_k(c) - r_k^p = D_k$ for $k \ge p$ with $p \mid k$, and $\tilde f_k(c) = f_k(c)$ for the other $k$.

Part 2. Let $g \in K[X]$. In characteristic $p$ we have $g^p(X + T) = (\sum_j g^{[j]}(X)T^j)^p = \sum_j (g^{[j]}(X))^pT^{pj}$. So $(g^p)^{[k]} = 0$ for $p \nmid k$. For $g = R_c$ this gives $\tilde f_k = f_k - (R_c^p)^{[k]} = f_k$ for $p \nmid k$. For $k = 1$, the Hasse derivative of order 1 is the derivative.

Part 3. Apply (1) to $h = \tilde f$ and $k = q$, and evaluate at $y$: $\tilde f_q(y) = \sum_{j \ge 0}\binom{q + j}{q}\tilde f_{q + j}(c)(y - c)^j$. Since $p \mid q$, the number $q + j$ is divisible by $p$ if and only if $p \mid j$, and $q + j \ge q \ge p$. So by part 1, $\tilde f_{q + j}(c) = D_{q + j}$ for $p \mid j$ and $\tilde f_{q + j}(c) = f_{q + j}(c)$ for $p \nmid j$. A number $j$ with $p \nmid j$ is not $0$, so $j \ge 1$ in $B_q$. $\square$

Part 2 can also be read from (1): for $p \nmid k$, the terms of (1) with $p \mid (k + j)$ are zero by the theorem of Lucas, and the other terms have $\tilde f_{k + j}(c) = f_{k + j}(c)$ by part 1.

### The full normalization

From now on $F$ is an immediate extension of $K$, $x \in F$ is transcendental over $K$, and $\Lambda = \sup\{\nu(x - c) : c \in K\}$, as in Section 4.5.

**Theorem 4.8.3 (the full normalization).** Let $\Lambda < \infty$, let $f \in K[X]$ with $f' \ne 0$, and let $z \in F$ with $z^p = f(x)$. Then there is $\lambda_1 < \Lambda$, which depends only on $f$ and $x$, with this property. Let $c \in K$ with $\nu(x - c) \ge \lambda_1$, and let $\tilde f = N_cf$ and $z' = z - R_c(x)$. Then $z'^p = \tilde f(x)$, $K(x, z') = K(x, z)$, and the linear term of $\tilde f$ is dominant at $x$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The equation and the field. The Frobenius map is additive, so $z'^p = z^p - R_c(x)^p = f(x) - R_c(x)^p = \tilde f(x)$. The fields are equal, because $R_c(x) \in K(x)$.

The choice of $\lambda_1$. Let $L' = \{k \in L : k \ge 2,\ p \nmid k\}$. It is a finite set. Let $k \in L'$. Lemma 4.5.10 applies to $k$ and $i = 1$, because $0 < 1 < k$ and $\binom{k}{1} = k \not\equiv 0 \bmod p$. It gives $1 \in L$ and
$$\epsilon_k = (\varphi_k + k\Lambda) - (\varphi_1 + \Lambda) > 0.$$
Choose $\lambda_1 < \Lambda$ such that $\lambda_1 \ge \lambda_h$ for $h = f_k$, $k \in L'$, where $\lambda_h$ is the number of Lemma 4.5.9, part 1, and such that $k(\Lambda - \lambda_1) < \epsilon_k$ for each $k \in L'$. There are only finitely many conditions, so $\lambda_1$ exists. If $L'$ is empty, each $\lambda_1 < \Lambda$ is good. The numbers $\epsilon_k$ and $\lambda_{f_k}$ depend only on $f$ and $x$, so $\lambda_1$ does not depend on $c$.

Now let $c \in K$ with $\lambda = \nu(x - c) \ge \lambda_1$, and let $\tilde f = N_cf$. By Lemma 4.5.7 the supremum $\Lambda$ is not a maximum, so $\lambda < \Lambda$, and $0 < \Lambda - \lambda \le \Lambda - \lambda_1$. We write $\tilde L$, $\tilde\varphi_k$ and $\tilde k_*$ for the data of $\tilde f$ at $x$. By Lemma 4.8.2, part 2, $\tilde f_1 = f_1 \ne 0$. So $\tilde f$ is not constant, $1 \in \tilde L$, and $\tilde\varphi_1 = \varphi_1$.

Step 1 (the terms with $p \nmid j$). Let $q \ge p$ with $p \mid q$. We show that $\nu(B_q(x)) > \varphi_1 - (q - 1)\Lambda$, with $B_q$ as in Lemma 4.8.2, part 3. Consider a term $\binom{q + j}{q}f_{q + j}(c)(x - c)^j$ of $B_q(x)$ that is not zero, and let $k = q + j$. Then $p \nmid j$, so $p \nmid k$, and $k > q \ge p \ge 2$. Also $f_k(c) \ne 0$, so $f_k \ne 0$ and $k \in L'$. The binomial coefficient is a nonzero element of the prime field, so it has the value $0$. By Lemma 4.5.9, part 1, for $h = f_k$ (we have $\lambda \ge \lambda_1 \ge \lambda_{f_k}$), $\nu(f_k(c) - f_k(x)) > \nu(f_k(x))$, so $\nu(f_k(c)) = \varphi_k$. So the term has the value $\varphi_k + (k - q)\lambda$. From the definition of $\epsilon_k$ we get $\varphi_k = \varphi_1 + \Lambda + \epsilon_k - k\Lambda$, so
$$\varphi_k + (k - q)\lambda = \varphi_1 - (q - 1)\Lambda + \epsilon_k - (k - q)(\Lambda - \lambda).$$
We have $(k - q)(\Lambda - \lambda) < k(\Lambda - \lambda_1) < \epsilon_k$. So the value of the term is $> \varphi_1 - (q - 1)\Lambda$. The sum $B_q(x)$ is finite, so its value is at least the least value of its nonzero terms, and it is $\infty$ if all terms are zero. This proves the claim.

Step 2 (the terms with $p \mid j$). Let $q \ge p$ with $p \mid q$, and let $b_j = \binom{q + j}{q}$ for $j \ge 0$ with $p \mid j$. The element $b_j$ of the prime field satisfies $b_j = b_j^p$, and $(x - c)^j = ((x - c)^{j/p})^p$. With $D_{q + j} = \sum_{e \ne 0}u^e\theta_{q + j,e}^p$ and the additivity of the Frobenius map we get
$$A_q(x) = \sum_{e \ne 0}u^e\alpha_e^p, \qquad \alpha_e = \sum_{j \ge 0,\ p \mid j}b_j\theta_{q + j,e}(x - c)^{j/p}.$$
Each $\theta_{q + j,e}$ lies in $K$ and $x - c$ lies in $F$, so $\alpha_e \in F$. The field $F$ is immediate over $K$, so its value group is $\Gamma$. By (V), $A_q(x) = 0$, or the exponent of the leading term of $A_q(x)$ is not in $p\mathbb{Z}^m$.

Step 3 (the dominant index). Assume that $\tilde k_* \ne 1$. By Lemma 4.5.11 for $\tilde f$, the index $\tilde k_*$ is a power $q = p^a$ of $p$, and $a \ge 1$. So $q \ge p$ and $p \mid q$. Since $1 \in \tilde L$ and the function $k \mapsto \tilde\varphi_k + k\Lambda$ on $\tilde L$ has its minimum at $q$, we have $\tilde\varphi_q + q\Lambda \le \tilde\varphi_1 + \Lambda = \varphi_1 + \Lambda$, that is,
$$\tilde\varphi_q \le \varphi_1 - (q - 1)\Lambda < \nu(B_q(x)),$$
by Step 1. By Lemma 4.8.2, part 3, $\tilde f_q(x) = A_q(x) + B_q(x)$, and $\nu(\tilde f_q(x)) = \tilde\varphi_q$. So $A_q(x) = \tilde f_q(x) - B_q(x)$ is not zero, and $\nu(\tilde f_q(x) - A_q(x)) = \nu(B_q(x)) > \nu(\tilde f_q(x))$. Thus $\tilde f_q(x)$ and $A_q(x)$ have the same leading term, and by Step 2 its exponent is not in $p\mathbb{Z}^m$. Now apply Theorem 4.5.14 to $F$, $x$, $\tilde f$ and $z'$. Its hypotheses hold: $\tilde f \in K[X]$ is not constant, $z' \in F$ with $z'^p = \tilde f(x)$, $\Lambda < \infty$, and the linear term of $\tilde f$ is not dominant. It says that the exponent of the leading term of $\tilde f_q(x)$ lies in $p\mathbb{Z}^m$. This is a contradiction. So $\tilde k_* = 1$. $\square$

We add four remarks.

1. The proof uses Theorem 4.5.14 as a black box, for $\tilde f$ and $z'$ in place of $f$ and $z$. The proof of Theorem 4.5.14 uses only that the polynomial lies in $K[X]$ and is not constant, that $z' \in F$ has the $p$-th power $\tilde f(x)$, and that $\Lambda < \infty$. It does not use a center or a property of the coefficients of the polynomial.
2. The threshold $\lambda_1$ uses only the Hasse derivatives $f_k$ of an order $k$ prime to $p$. These are exactly the Hasse derivatives that no change $z \mapsto z - R(x)$ with $R \in K[X]$ can change, because $(R^p)^{[k]} = 0$ for $p \nmid k$ (proof of Lemma 4.8.2, part 2). This is why $\lambda_1$ does not depend on $c$.
3. The center matters. A translation $X \mapsto X + c$ mixes the coefficients: the coefficient of $(X - c)^k$ with $p \mid k$ gets a contribution from each coefficient of $X^n$ with $n > k$ and $\binom{n}{k} \not\equiv 0 \bmod p$, also when $p \nmid n$. So a polynomial with $N_0f = f$ can have a dominant index $p^a \ge p$ at $x$ (Example 4.8.10, item 2; see also Examples 4.8.9 and 4.8.12). Theorem 4.8.3 takes the center near $x$.
4. Theorem 4.5.16 is a special case. Let $\hat f$ be the polynomial that Theorem 4.5.16 writes as $f'$; there the mark is not a derivative. The proof of Theorem 4.5.16 shows that $\hat f_{pl}(c)$ has no term of the class $0$ for each $c \in K$ and $l \ge 1$, and $\hat f_k = 0$ for the other $k \ge 2$. So $R_c = 0$ and $N_c\hat f = \hat f$ for each $c$. The derivative of $\hat f$ is $G \ne 0$, so Theorem 4.8.3 gives item 3 of Theorem 4.5.16 for $\Lambda < \infty$ again. For a general $f$, Theorem 4.8.3 replaces the peeling of the last part of Section 4.5 by one change of $z$.

**Corollary 4.8.4 (henselian rationality over $K$).** Let $f \in K[X]$ with $f' \ne 0$, and let $z \in F$ with $z^p = f(x)$. Then there is $R \in K[X]$ such that $x \in K(z')^h$ for $z' = z - R(x)$, where the henselization is taken in a henselization $F^h$ of $F$. If $f \in K_0[X]$, then we can take $R \in K_0[X]$. If $\Lambda = \infty$, then we can take $R = 0$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Case $\Lambda < \infty$. Let $\lambda_1$ be as in Theorem 4.8.3. By Lemma 4.5.8 the set $X$ of the exponents of the truncations of $x$ is infinite, and $X \cap \{s \le \lambda_1\}$ is finite. So there is $n \in X$ with $s(n) > \lambda_1$, and the element $c = c_n \in K_0$ has $\nu(x - c) = s(n) > \lambda_1$. Let $R = R_c$, $\tilde f = N_cf$ and $z' = z - R(x)$. If $f \in K_0[X]$, then $R \in K_0[X]$ by the remark after Definition 4.8.1, because $c \in K_0$. By Theorem 4.8.3, $z'^p = \tilde f(x)$ and the linear term of $\tilde f$ is dominant at $x$. Let $\tilde\kappa_0 > 0$ be the number of Lemma 4.5.11 for $\tilde f$. The values $\nu(x - c')$, $c' \in K$, come arbitrarily close to $\Lambda$, so there is $c' \in K$ with $\lambda' = \nu(x - c')$ in $(\Lambda - \tilde\kappa_0, \Lambda)$ and $\lambda' \ge \lambda_h$ for $h = \tilde f_k$, $k \in \tilde L$. By Lemma 4.5.9, part 1, $\nu(\tilde f_k(c')) = \tilde\varphi_k$ for $k \in \tilde L$; in particular $\tilde f_1(c') \ne 0$. By Lemma 4.5.11 with $\tilde k_* = 1$, $\tilde\varphi_k + k\lambda' > \tilde\varphi_1 + \lambda'$ for $k \in \tilde L$ with $k \ge 2$. For $k \notin \tilde L$ we have $\tilde f_k(c') = 0$. Also $x \ne c'$, because $x \notin K$. Proposition 4.5.12 for $K_1 = K$, $F_1 = F$, $\tilde f$, $z'$ and $c'$ gives $x \in K(z')^h$.

Case $\Lambda = \infty$. Let $R = 0$, so $z' = z$. Write $f = \sum_{i = 0}^d a_iX^i$ with $a_i \in K$. Since $x$ is transcendental over $K$, $x \ne 0$ and $f_1(x) \ne 0$; let $\varphi_1 = \nu(f_1(x))$. For $c \in K$ with $\lambda = \nu(x - c) > \nu(x)$ we have $\nu(c) = \nu(x)$. So for $k \ge 1$, $f_k(c) = \sum_{i \ge k}\binom{i}{k}a_ic^{i - k}$ is zero or has a value $\ge B$, where $B$ is the least of the numbers $\nu(a_i) + (i - k)\nu(x)$ over the pairs $1 \le k \le i \le d$ with $a_i \ne 0$. Next, $f_1(c) - f_1(x) = \sum_{j \ge 1}f_1^{[j]}(x)(c - x)^j$, and the nonzero terms have the values $\psi_j + j\lambda$ with $\psi_j = \nu(f_1^{[j]}(x))$ finite. So if $\lambda > \max_j(\varphi_1 - \psi_j)/j$, then $\nu(f_1(c) - f_1(x)) > \varphi_1$ and $\nu(f_1(c)) = \varphi_1$. Since $\Lambda = \infty$, there is $c \in K$ with $\lambda = \nu(x - c)$ larger than $\nu(x)$, than $0$, than $\varphi_1 - B$ and than these numbers $(\varphi_1 - \psi_j)/j$. Then $f_1(c) \ne 0$, and for $2 \le k \le d$ with $f_k(c) \ne 0$ we get $\nu(f_k(c)) + k\lambda \ge B + \lambda + (k - 1)\lambda > B + \lambda + (\varphi_1 - B) = \nu(f_1(c)) + \lambda$. For the other $k \ge 2$ we have $f_k(c) = 0$. Also $x \ne c$. Proposition 4.5.12 for $K_1 = K$, $F_1 = F$, $f$, $z$ and $c$ gives $x \in K(z)^h$. $\square$

### The step of degree $p$ over $K_0(x)$

**Lemma 4.8.5 (the case $f' = 0$).** Let $F$ be a valued field extension of $K_0$ with value group $\Gamma$, let $x, z \in F$, and let $f \in K_0[X]$ with $f' = 0$ and $z^p = f(x)$. Then $z \in K_0(x)$. More exactly, $z = g_0(x)$ with $g_0 \in K_0[X]$ as in the proof.

Lean: `Singularity.eq_aeval_of_derivative_eq_zero` (the statement, with (P) for $K_0$ and (V) in $F$ as hypotheses; the family $u^e$ is a finite family $t_e$ in $K_0$ with $t_{e_0} = 1$), `Singularity.exists_expand_eq_sum_mul_pow` (the step $f = \sum_e u^eg_e^p$ of the proof) and `Singularity.eq_aeval_of_derivative_eq_zero_of_valuation` (the form where (V) comes from the values, by `Singularity.eq_zero_of_sum_mul_pow_eq_zero`). The proofs of (P) and (V) for $K_0$ and $F$ are not in Lean here.

*Proof.* Write $f = \sum_i a_iX^i$. Then $f' = \sum_i ia_iX^{i - 1}$, so $f' = 0$ means that $a_i = 0$ for each $i$ with $p \nmid i$, and $f = \sum_i a_{pi}X^{pi}$. By (P) for $K_0$, write $a_{pi} = \sum_e u^ea_{i,e}^p$ with $a_{i,e} \in K_0$, and let $g_e = \sum_i a_{i,e}X^i \in K_0[X]$. Then $g_e^p = \sum_i a_{i,e}^pX^{pi}$, so $f = \sum_e u^eg_e^p$. In characteristic $p$ we have $-g_e(x)^p = (-g_e(x))^p$, so
$$0 = z^p - f(x) = (z - g_0(x))^p + \sum_{e \ne 0}u^e(-g_e(x))^p.$$
By (V) in $F$, each summand is zero. So $z = g_0(x)$. $\square$

For local uniformization we use the definition of Volume 3, Definition 4.1.1, in the affine form of Volume 3, Proposition 4.1.6, as in Section 4.5.

**Theorem 4.8.6 (the step of degree $p$ over $K_0(x)$).** Let $F$ be a valued field extension of $K_0$ that is immediate and of transcendence degree one over $K_0$. Assume that there is $x \in F$ such that $F$ is purely inseparable of degree $1$ or $p$ over $K_0(x)$. Then there is $y \in F$ with $F \subseteq K_0(y)^h$, so $(F/K_0, \nu)$ is henselian rational with the transcendence basis $\{y\}$, and the valuation $\nu$ of $F/k$ has local uniformization. More exactly: if $F = K_0(x)$, take $y = x$. If $[F : K_0(x)] = p$, take $z \in F \setminus K_0(x)$ and write $z^p = g(x)/h(x)$ with $g, h \in K_0[X]$ and $h \ne 0$; then $y = zh(x) - R(x)$ for a polynomial $R \in K_0[X]$, which is the polynomial of Corollary 4.8.4 for $f = gh^{p - 1}$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Preparation. The field $F$ is algebraic over $K_0(x)$ and has transcendence degree one over $K_0$, so $x$ is transcendental over $K_0$. The henselization $K$ of $K_0$ in a henselization $F^h$ of $F$ is algebraic over $K_0$, so $x$ is transcendental over $K$. The extension $F^h/F$ is immediate, so $F^h$ is an immediate extension of $K_0$ and of $K$. As in the proof of Theorem 4.5.16, item 1, we have $K_0(w)^h = K(w)^h$ in $F^h$ for each $w \in F^h$: the field $K_0(w)^h$ is henselian and contains $K_0$, so it contains $K$, and $K_0(w) \subseteq K(w) \subseteq K_0(w)^h$.

Case $F = K_0(x)$. Let $y = x$. Then $F = K_0(y) \subseteq K_0(y)^h$.

Case $[F : K_0(x)] = p$. Let $z \in F \setminus K_0(x)$. The extension is purely inseparable of degree $p$, so the minimal polynomial of $z$ over $K_0(x)$ is $T^{p^r} - a$ with $p^r \mid p$, and $r = 1$. So $z^p \in K_0(x)$, and $F = K_0(x, z)$, because $p$ is prime. Write $z^p = g(x)/h(x)$ with $g, h \in K_0[X]$ and $h \ne 0$; then $h(x) \ne 0$. Let $z_1 = zh(x)$ and $f = gh^{p - 1} \in K_0[X]$. Then $z_1^p = g(x)h(x)^{p - 1} = f(x)$, and $F = K_0(x, z_1)$. If $f' = 0$, Lemma 4.8.5 gives $z_1 \in K_0(x)$, so $z = z_1/h(x) \in K_0(x)$, which is false. So $f' \ne 0$. Corollary 4.8.4 for the immediate extension $F^h$ of $K$, the element $x$, the polynomial $f \in K_0[X]$ and $z_1$ gives $R \in K_0[X]$ such that $y = z_1 - R(x)$ satisfies $x \in K(y)^h = K_0(y)^h$. The element $y$ lies in $F$, because $R \in K_0[X]$. So $F = K_0(x, z_1) = K_0(x, y) \subseteq K_0(y)^h$.

Henselian rationality. In both cases $F \subseteq K_0(y)^h$, and $K_0(y)^h$ is algebraic over $K_0(y)$. So $F$ is algebraic over $K_0(y)$, $y$ is transcendental over $K_0$, and $\{y\}$ is a transcendence basis of $F/K_0$.

Local uniformization. This is the argument of the proof of Theorem 4.5.16, item 2, with $y$ in place of $z'$. We recall its steps. The extension $F^h/K_0$ is immediate and $y \in F^h$ is transcendental over $K_0$. The argument of item 2 of that proof uses only these two facts, Lemma 4.5.7, Corollary 4.5.6 and Volume 9, Lemma 3.23.13. It shows that $y$ has the ball property over $K_0$. Proposition 4.5.15 for $M = F^h$ and $y$ shows that $K_0(y)$ has local uniformization. If $F = K_0(y)$, this is the claim. In the other case the extension $F/K_0(y)$ is finite, because $F$ is finitely generated and algebraic over $K_0(y)$, and $F \subseteq K_0(y)^h$. Volume 9, Theorem 3.23.11, shows that $F$ has local uniformization. $\square$

The next proposition says which fields $F$ satisfy the hypothesis of Theorem 4.8.6.

**Proposition 4.8.7 (which fields).** Let $F$ be a valued field extension of $K_0$ that is immediate, of transcendence degree one and finitely generated over $K_0$. Then $[F : K_0F^p] = p$. There is $x \in F$ such that $F$ is purely inseparable of degree $1$ or $p$ over $K_0(x)$ if and only if the field $K_0F^p$ is a rational function field $K_0(y)$ over $K_0$.

This statement is not in Lean.

*Proof.* The degree. The field $F$ is finitely generated of transcendence degree $m + 1$ over the perfect field $k$, so $[F : F^p] = p^{m + 1}$ by Volume 1, Proposition 6.2.5. The field $k$ is perfect, so $k \subseteq F^p$, and $u_i^p \in F^p$. So $K_0F^p = F^p(u_1, \dots, u_m) = \sum_{e \in E}u^eF^p$. The field $F$ has the value group $\Gamma$, so by (V) the $p^m$ monomials $u^e$, $e \in E$, are linearly independent over $F^p$. So $[K_0F^p : F^p] = p^m$, and $[F : K_0F^p] = p^{m + 1}/p^m = p$.

The equivalence. Let $F = K_0(x)$. Then $F^p = K_0^p(x^p)$, so $K_0F^p = K_0(x^p)$, and $x^p$ is transcendental over $K_0$. Let $F$ be purely inseparable of degree $p$ over $K_0(x)$. As in the proof of Theorem 4.8.6, $w^p \in K_0(x)$ for each $w \in F$, so $K_0F^p \subseteq K_0(x) \subseteq F$. Both fields have the degree $p$ under $F$, so $K_0F^p = K_0(x)$. Conversely, let $K_0F^p = K_0(y)$. Then $w^p \in K_0(y)$ for each $w \in F$, so $F$ is purely inseparable over $K_0(y)$, of degree $[F : K_0F^p] = p$. $\square$

So Theorem 4.8.6 applies exactly to the fields $F$ for which $K_0F^p$ is a rational function field over $K_0$.

**Corollary 4.8.8 (the hypersurface form).** Let $k$ be an algebraically closed field of characteristic $p$, let $m \ge 1$ and $n = m + 1$, let $u_1, \dots, u_m, x$ be algebraically independent over $k$, let $f \in k(u_1, \dots, u_m, x)$, and let $F = k(u_1, \dots, u_m, x, z)$ with $z^p = f$. Let $\nu$ be a valuation of $F/k$ with values in $\mathbb{R}$ such that $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$, the value group of $\nu$ is $\sum_i\mathbb{Z}\nu(u_i)$, and the residue field of $\nu$ is $k$. Then $\nu$ has local uniformization.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $K_0 = k(u_1, \dots, u_m)$. The valuation $\nu$ is trivial on $k$. A Laurent monomial term $au^n$ with $a \in k^\times$ has the value $s(n)$, and distinct monomials have distinct values, because $s$ is injective. So for a Laurent polynomial $P = \sum_n a_nu^n$ the nonzero terms have distinct values, and $\nu(P) = \min\{s(n) : a_n \ne 0\}$. Thus the restriction of $\nu$ to $K_0$ is the valuation of the setting of Section 4.5, with the value group $\Gamma = \sum_i\mathbb{Z}\nu(u_i)$ and the residue field $k$. The field $F$ has the same value group and the same residue field, so $F/K_0$ is immediate, and it has transcendence degree one. If $f$ is a $p$-th power in $K_0(x)$, then $z \in K_0(x)$ and $F = K_0(x)$. In the other case $[F : K_0(x)] = p$ and $F/K_0(x)$ is purely inseparable. Theorem 4.8.6 applies. $\square$

The valuation $\nu$ of Corollary 4.8.8 has the rational rank $n - 1$ and the residue transcendence degree $0$, so its defect number $\operatorname{trdeg}_kF - \text{(rational rank)} - \text{(residue transcendence degree)}$ is $1$. It is not an Abhyankar valuation, so the theorem of Knaf and Kuhlmann [KK05] (Volume 5, Theorem 2.2.1) does not cover it. For $n = 2$ the statement is a case of local uniformization of surfaces (Volume 5, Proposition 3.1.2). For $n = 3$ it follows from the theorem of Cossart and Piltant [CP08, CP09] (Volume 3, Theorem 4.1.5). For $n \ge 4$ we do not know this statement in the literature, but we did not make a full search. Corollary 4.8.8 is a statement on one class of valuations of one class of hypersurfaces. It is not local uniformization in dimension $n \ge 4$.

### Examples

**Example 4.8.9 ($f = X^{p + 1} + G_1^pX$; the center and one change).** Let $G_1 \in K$, $f = X^{p + 1} + G_1^pX = X(X + G_1)^p$, and let $z \in F$ with $z^p = f(x)$ and $\Lambda < \infty$. This is the polynomial of Example 4.5.19. By Example 4.5.19, parts 1 and 2, $f_1 = (X + G_1)^p$, $f_p = X$, $f_{p + 1} = 1$, the other $f_k$ with $k \ge 1$ are zero, and the element $t = z/(x + G_1)$ of $F$ satisfies $x = t^p$ and $z = t^{p + 1} + G_1t$.

1. The normalization. Let $c \in K$. The only $k \ge p$ with $p \mid k$ and $f_k \ne 0$ is $k = p$, because $2p > p + 1$. We have $f_p(c) = c$. Write $c = \sum_eu^ec_e^p$ as in (P). Then $r_p = c_0$, $R_c = c_0(X - c)$, $N_cf = f - c_0^p(X - c)^p$, and $z' = z - c_0(x - c)$. By Lemma 4.8.2, $\tilde f_1 = f_1$, $\tilde f_{p + 1} = 1$, and $\tilde f_p = X - c_0^p$ (the Hasse derivative of order $p$ of $(X - c)^p$ is $1$). In Lemma 4.8.2, part 3, $A_p(x) = D_p = c - c_0^p$ and $B_p(x) = \binom{p + 1}{p}f_{p + 1}(c)(x - c) = x - c$, and indeed $A_p(x) + B_p(x) = x - c_0^p$.
2. The center $0$. Here $f_p(0) = 0$, so $N_0f = f$. The data at $x$ are $\varphi_1 = p\nu(x + G_1)$, $\varphi_p = \nu(x)$ and $\varphi_{p + 1} = 0$. The index $p + 1$ is never a minimum (Lemma 4.5.10). So the index $p$ is dominant for $f$ if and only if $\nu(x) + p\Lambda \le p\nu(x + G_1) + \Lambda$. This inequality is possible, for example when $\nu(x) = 0$ and $\nu(x + G_1) \ge (p - 1)\Lambda/p$; we do not construct such an $x$. In that case Theorem 4.5.14 says that the leading term of $f_p(x) = x = t^p$ is a $p$-th power, which is true. So the cone theorem gives no contradiction at the center $0$, and the normalization at the center $0$ does nothing.
3. A center near $x$, directly. Let $\tau = t - c_0$. Then $\tilde f_p(x) = x - c_0^p = \tau^p$, and $x - c = \tau^p - (c - c_0^p)$ with $c - c_0^p = \sum_{e \ne 0}u^ec_e^p$. By (V), $\lambda = \nu(x - c) = \min(p\nu(\tau), \nu(c - c_0^p))$, so $\tilde\varphi_p = p\nu(\tau) \ge \lambda$. Since $-G_1 \in K$, Lemma 4.5.7 gives $\nu(x + G_1) < \Lambda$, so $\varphi_1 - (p - 1)\Lambda < \Lambda$. Take $c$ with $\lambda > \varphi_1 - (p - 1)\Lambda$. Then $\tilde\varphi_p + p\Lambda > \varphi_1 + \Lambda = \tilde\varphi_1 + \Lambda$, so the index $p$ is not dominant for $\tilde f$, and the index $p + 1$ is not dominant by Lemma 4.5.10. So the linear term of $\tilde f$ is dominant, in accordance with Theorem 4.8.3, and here without the cone theorem.
4. The Hensel step, directly. We have $z' = t^{p + 1} + G_1t - c_0t^p + c_0c$. With $t = c_0 + \tau$ we get $t^{p + 1} - c_0t^p = t^p\tau = (c_0^p + \tau^p)\tau$, so $z' = (c_0^p + G_1)\tau + \tau^{p + 1} + G_1c_0 + c_0c$. Take $c$ with $\lambda > \nu(x + G_1)$; this is possible because $\nu(x + G_1) < \Lambda$, and it implies the condition of item 3, because $p\nu(x + G_1) - (p - 1)\Lambda < \nu(x + G_1)$. We have $x + G_1 = (c_0^p + G_1) + \tau^p$ and $\nu(\tau^p) \ge \lambda > \nu(x + G_1)$, so $\nu(c_0^p + G_1) = \nu(x + G_1) < p\nu(\tau)$. Let $H(T) = (c_0^p + G_1)T + T^{p + 1} \in K[T]$. Then $H(\tau) = z' - G_1c_0 - c_0c \in K(z')$, $H_1(0) = c_0^p + G_1 \ne 0$, $H_{p + 1}(0) = 1$, the other $H_k(0)$ with $k \ge 2$ are zero, $\tau \ne 0$, and $\nu(H_{p + 1}(0)) + (p + 1)\nu(\tau) > \nu(H_1(0)) + \nu(\tau)$. Proposition 4.7.10 for $K_1 = K$, $F_1 = F$, the polynomial $H$, the element $\tau$ in place of $x$, the element $z'$ in place of $y$ and the center $0$ gives $\tau \in K(z')^h$. So $x = (c_0 + \tau)^p \in K(z')^h$, as Corollary 4.8.4 says.

Lean: `Singularity.X_mul_X_add_C_pow_char` ($X(X + G_1)^p = X^{p + 1} + G_1^pX$ in characteristic $p$), `Singularity.hasseDeriv_one_X_pow_succ_add`, `Singularity.hasseDeriv_char_X_pow_succ_add`, `Singularity.hasseDeriv_char_add_one_X_pow_succ_add` and `Singularity.hasseDeriv_X_pow_succ_add_of_ne` ($f_1 = (X + G_1)^p$, $f_p = X$, $f_{p + 1} = 1$ and $f_k = 0$ for the other $k \ge 2$), `Singularity.div_add_pow_eq_of_pow_eq` and `Singularity.eq_div_add_pow_succ_add_mul` ($x = t^p$ and $z = t^{p + 1} + G_1t$ for $t = z/(x + G_1)$, if $x + G_1 \ne 0$), `Singularity.hasseDeriv_X_sub_C_pow_char` (the Hasse derivatives of $(X - c)^p$), `Singularity.hasseDeriv_one_normalize_X_pow_succ_add`, `Singularity.hasseDeriv_char_normalize_X_pow_succ_add` and `Singularity.hasseDeriv_char_add_one_normalize_X_pow_succ_add` (part 1: $\tilde f_1 = f_1$, $\tilde f_p = X - c_0^p$ and $\tilde f_{p + 1} = 1$ for $\tilde f = f - c_0^p(X - c)^p$), `Singularity.pow_char_sub_mul_sub_eq_eval` (part 1: $z'^p = \tilde f(x)$), `Singularity.add_pow_char_sub_eq` (part 3: $x - c = \tau^p - (c - c_0^p)$), `Singularity.add_pow_char_add_eq` and `Singularity.sub_mul_sub_eq_of_eq_add_pow` (part 4: $x + G_1 = (c_0^p + G_1) + \tau^p$ and the formula for $z'$). These are identities over a commutative ring of characteristic $p$, with $c_0$ as a given element. Part 2, the values and the dominant index in part 3, and the Hensel step of part 4 are not in Lean.

**Example 4.8.10 ($p = 2$, degree 7; the center matters).** Let $p = 2$, $m \ge 2$, let $w \in K$ with $\nu(w) = 0$, let $d \in K$ be nonzero with $\nu(d) > 0$ and with no term of the class $0$, let $b \in K$, and let
$$f = X^7 + dX^6 + w^6X + b.$$
The binomial coefficients $\binom{7}{k}$ are odd for all $k$, and $\binom{6}{k}$ is odd exactly for $k = 0, 2, 4, 6$. So $f_1 = X^6 + w^6$, $f_2 = X^4(X + d)$, $f_3 = X^4$, $f_4 = X^2(X + d)$, $f_5 = X^2$, $f_6 = X + d$ and $f_7 = 1$. The polynomial is not of the form of Theorem 4.5.16, because of the term $X^7$.

1. The center $0$. We have $f_2(0) = f_4(0) = 0$, and $f_6(0) = d$ has no part of the class $0$. So $N_0f = f$.
2. The index $2$ can be dominant for $N_0f = f$. Let $x \in F$ be transcendental over $K$ with $0 < \Lambda < \infty$ and $\nu(x - w) \ge \Lambda/2$; then $\nu(x - w) > 0$ and $\nu(x) = 0$. In characteristic 2, $x^6 + w^6 = (x^3 + w^3)^2$ and $x^3 + w^3 = (x - w)((x - w)^2 + xw)$, where $(x - w)^2 + xw$ has the value $0$. So $\varphi_1 = 2\nu(x - w)$. Since $\nu(x) = 0 < \nu(d)$, we get $\varphi_k = 0$ for $2 \le k \le 7$. The values at $\Lambda$ are $2\nu(x - w) + \Lambda$ for $k = 1$ and $k\Lambda$ for $k \ge 2$. Since $\Lambda > 0$ and $2\nu(x - w) + \Lambda \ge 2\Lambda$, the minimum is $2\Lambda$, it is attained at $k = 2$, and the largest index of the minimum is $2$. So $k_* = 2$, and the normalization at the center $0$ does not make the linear term dominant. An $x$ of this kind exists for $m = 2$, $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt 2$. Choose $n^{(1)}, n^{(2)}, \dots \in \mathbb{Z}^2$ whose values $s(n^{(i)})$ are strictly increasing in $[\Lambda/2, \Lambda)$ with limit $\Lambda$, and let $x = w + \sum_iu^{n^{(i)}}$ in the field $H$ of Example 4.7.23, part 2. The argument of Example 4.7.23, part 3, applied to $x - w$, shows that $\Lambda(x) = \Lambda$ and that $x$ is transcendental over $K$ with $K(x)$ immediate over $K$. We do not claim that $f(x)$ is a square for this $x$; the claim is on the dominant index only.
3. A center near $x$. Let $c \in K$ with $\nu(x - c) > 0$, so $\nu(c) = 0$, and write $c = c_0^2 + c'$ with $c' = \sum_{e \ne 0}u^ec_e^2$. We have $f_2(c) = c^4\cdot c + c^4d$, $f_4(c) = c^2\cdot c + c^2d$ and $f_6(c) = c + d$. A product of a square and a series with no term of the class $0$ has no term of the class $0$ (Lemma 4.5.1), so $r_2 = c^2c_0$, $r_4 = cc_0$ and $r_6 = c_0$. With $Y = X - c$ we get $R_c = c_0(c^2Y + cY^2 + Y^3) = c_0((Y + c)^3 - c^3) = c_0(X^3 - c^3)$ in characteristic 2. So
$$z' = z - c_0(x^3 - c^3), \qquad N_cf = X^7 + (d + c_0^2)X^6 + w^6X + b + c_0^2c^6.$$
The new coefficient of $X^6$ has the part $c_0^2$ of the class $0$. The center matters.
4. Lemma 4.8.2, part 3, for $q = 2$. We have $D_2 = c^4(c' + d)$, $D_4 = c^2(c' + d)$ and $D_6 = c' + d$. The coefficient $\binom{4}{2} = 6$ is even and $\binom{6}{2} = 15$ is odd, so $A_2(x) = D_2 + D_6(x - c)^4 = (c' + d)(c^4 + (x - c)^4) = (c' + d)x^4$. The coefficients $\binom{3}{2} = 3$ and $\binom{7}{2} = 21$ are odd and $\binom{5}{2} = 10$ is even, so $B_2(x) = f_3(c)(x - c) + f_7(c)(x - c)^5 = c^4(x - c) + (x - c)^5$. In characteristic 2, $(x - c)^5 = x^5 + x^4c + xc^4 + c^5$, so $A_2(x) + B_2(x) = x^5 + x^4(d + c' + c) = x^5 + x^4(d + c_0^2)$, which is $\tilde f_2(x)$. The element $A_2(x) = \sum_{e \ne 0}u^e(c_ex^2 + d_ex^2)^2$, with $d = \sum_{e \ne 0}u^ed_e^2$, has a leading term of a class $\ne 0$ if it is not zero, as Step 2 of the proof of Theorem 4.8.3 says. The element $B_2(x)$ has the value $\nu(x - c)$, and Step 1 says that this is larger than $\varphi_1 - \Lambda = 2\nu(x - w) - \Lambda$ when $\nu(x - c) \ge \lambda_1$; this is true for $\nu(x - c)$ near $\Lambda$, because $2\nu(x - w) - \Lambda < \Lambda$.

This statement is not in Lean.

**Example 4.8.11 ($p = 2$, a cubic).** Let $p = 2$ and $f = aX^3 + dX^2 + GX + b$ with $a, d, G, b \in K$ and $a \ne 0$. The Hasse derivatives are $f_1 = aX^2 + G$, $f_2 = aX + d$ and $f_3 = a$. The only $k \ge 2$ with $2 \mid k$ and $f_k \ne 0$ is $k = 2$.

1. The normalization. Let $c \in K$, and let $r^2$ be the part of the class $0$ of $f_2(c) = ac + d$. Then $R_c = r(X - c)$, $z' = z - r(x - c)$, and $N_cf = aX^3 + (d - r^2)X^2 + GX + b - r^2c^2$, because $(X - c)^2 = X^2 + c^2$ in characteristic 2.
2. The threshold. Here $L' = \{3\}$, $\epsilon_3 = \nu(a) + 2\Lambda - \varphi_1$ with $\varphi_1 = \nu(ax^2 + G)$, and $\epsilon_3 > 0$ by Lemma 4.5.10. The polynomial $f_3$ is constant, so $\lambda_{f_3}$ can be any number. So $\lambda_1$ is any number with $\Lambda - \epsilon_3/3 < \lambda_1 < \Lambda$.
3. The check. We have $\tilde f_2(x) = A_2(x) + B_2(x)$ with $A_2(x) = D_2 = ac + d - r^2$ and $B_2(x) = \binom{3}{2}a(x - c) = a(x - c)$. For $\nu(x - c) \ge \lambda_1$ we get $\nu(B_2(x)) = \nu(a) + \nu(x - c) > \nu(a) + \Lambda - \epsilon_3 = \varphi_1 - \Lambda$, as Step 1 says. If the index $2$ were dominant for $\tilde f$, the leading term of $\tilde f_2(x)$ would be the leading term of $D_2$, of a class $\ne 0$, against Theorem 4.5.14.

Lean: `Singularity.hasseDeriv_one_cubic_of_charTwo`, `Singularity.hasseDeriv_two_cubic_of_charTwo` and `Singularity.hasseDeriv_three_cubic` (the Hasse derivatives $f_1$, $f_2$ and $f_3$), and `Singularity.cubic_sub_C_sq_mul_X_sub_C_sq` (part 1: the formula for $N_cf$ in characteristic 2, with $r$ as a given element). The choice of $r^2$ as the part of the class $0$, and parts 2 and 3 are not in Lean.

**Example 4.8.12 ($p = 3$, $f = X^4 + (u_1 - 1)X$).** Let $p = 3$, $m = 2$, $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt 2$. Let $f = X^4 + (u_1 - 1)X \in K_0[X]$, and let $z \in F$ with $z^3 = f(x)$. The polynomial is not of the form of Theorem 4.5.16, because $3 \nmid 4$.

1. The data. In characteristic 3, $f_1 = 4X^3 + u_1 - 1 = (X - 1)^3 + u_1$, $f_2 = 6X^2 = 0$, $f_3 = 4X = X$ and $f_4 = 1$. By (V) with $\phi_0 = x - 1$ and $\phi_{(1,0)} = 1$, $\varphi_1 = \min(3\nu(x - 1), 1)$. Also $\varphi_3 = \nu(x)$ and $\varphi_4 = 0$.
2. The center $0$. We have $f_3(0) = 0$, so $N_0f = f$. Let $\Lambda < \infty$ and $\nu(x - 1) > 0$, so $\nu(x) = 0$. The index $3$ is dominant for $f$ if and only if $3\Lambda \le \varphi_1 + \Lambda$, that is, $2\Lambda \le \min(3\nu(x - 1), 1)$; the index $4$ is never dominant, by Lemma 4.5.10. When the index $3$ is dominant, Theorem 4.5.14 says that the leading term of $f_3(x) = x$ is a cube, and it is: it is $1 = 1^3$. So the cone theorem alone does not decide.
3. The center $1$. We have $f_3(1) = 1 = 1^3$, so $r_3 = 1$, $R_1 = X - 1$, $z' = z - x + 1$, and $N_1f = f - (X - 1)^3 = X^4 - X^3 + (u_1 - 1)X + 1$. By Lemma 4.8.2, $\tilde f_1 = f_1$, $\tilde f_2 = 0$, $\tilde f_3 = X - 1$ and $\tilde f_4 = 1$; directly, $\tilde f_3 = 4X - \binom{3}{3} = X - 1$. In part 3 of the lemma, $A_3(x) = D_3 = f_3(1) - 1 = 0$ and $B_3(x) = \binom{4}{3}f_4(1)(x - 1) = x - 1$.
4. The linear term of $\tilde f$ is dominant for each $x$ with $\Lambda < \infty$. Since $1 \in K$, Lemma 4.5.7 gives $\nu(x - 1) < \Lambda$. So $\varphi_1 + \Lambda \le 3\nu(x - 1) + \Lambda < \nu(x - 1) + 3\Lambda = \tilde\varphi_3 + 3\Lambda$, and $\varphi_1 + \Lambda < 3\Lambda + \Lambda = \tilde\varphi_4 + 4\Lambda$. So $\tilde k_* = 1$. This agrees with Theorem 4.8.3.
5. The Hensel step for each $x$. Let $c' \in K$ with $\lambda' = \nu(x - c') > \nu(x - 1)$; such $c'$ exists, also when $\Lambda = \infty$, because the supremum is not a maximum. Then $\nu(c' - 1) = \nu(x - 1)$, and by (V) in $K$, $\nu(\tilde f_1(c')) = \min(3\nu(c' - 1), 1) = \varphi_1$; so $\tilde f_1(c') \ne 0$. We have $\nu(\tilde f_3(c')) + 3\lambda' = \nu(x - 1) + 3\lambda' > \varphi_1 + \lambda'$, because $\varphi_1 \le 3\nu(x - 1) < \nu(x - 1) + 2\lambda'$, and $\nu(\tilde f_4(c')) + 4\lambda' = 4\lambda' > \varphi_1 + \lambda'$, because $\varphi_1 < 3\lambda'$. Also $x \ne c'$. Proposition 4.5.12 for $K_1 = K$, $\tilde f$, $z'$ and $c'$ gives $x \in K(z')^h$. So $K_0(x, z) \subseteq K_0(z - x)^h$.

This statement is not in Lean.

### What this section does not prove

The results above are one case of one step. We list what stays open.

- The separable step for a general polynomial. For $\theta^p - \theta = f(x)$ the change $\theta' = \theta - R(x)$ gives $f - R^p + R$. The term $R$ changes the Hasse derivatives of an order prime to $p$, so the threshold $\lambda_1$ of Theorem 4.8.3 depends on the center, and the proof does not apply. Section 4.9 makes the linear term dominant by a change $\theta' = \theta - r(x)$ with a polynomial $r$ over the larger field $K_A = K(u_1^{1/q}, \dots, u_m^{1/q})$ (Theorem 4.9.8), but it does not treat the descent from $K_A$ to $K$. Question 4.7.25 stays open. An open question is whether a normalization from the top index down, with the values $\nu(r_{pk}) + k\Lambda$ large enough, can work.
- A tower of steps. Theorem 4.8.6 treats one step over $K_0(x)$. For a second step $w^p = f_2$ over the field $F$ of Theorem 4.8.6, the element $f_2 \in F \subseteq K_0(y)^h$ is in general not a rational function of $y$. Section 4.10 treats one purely inseparable step over a field $F_0 \subseteq K_0(y)^h$ when $\Lambda(y) < \infty$, with a generator in the henselization of the field. The section does not treat a tower, and it does not treat a mixed tower with purely inseparable and Artin-Schreier steps.
- An element of $K(x)^h$ that is not a rational function. The proofs use the Taylor expansion of a polynomial. We do not treat $z^p = f$ with $f \in K(x)^h \setminus K(x)$ in this section. Section 4.10 proves forms of Lemma 4.5.9, Lemma 4.5.10 and Theorem 4.5.14 for convergent expansions $\sum_ka_k(x - c)^k$ with $a_k$ in the completion of $K$, and it treats this step when $\Lambda < \infty$ (Theorem 4.10.20).
- A base that is not $k(u)$ with the monomial valuation. The proofs use the admissible series of $K$ (Lemmas 4.5.1, 4.5.2 and 4.5.8). They do not apply over a base that is not an Abhyankar field $k(u_1, \dots, u_m)$ with the monomial valuation, for example over $K(x_1)^h$ with $x_1$ immediate over $K$ and $\Lambda(x_1) < \infty$ (see the last part of Section 4.5). The descent from a tame extension of the base to the base is not treated either.
- Residue fields that are not algebraically closed. The setting asks that $k$ is algebraically closed and that it is the residue field. We do not treat an extension of the residue field.
- Rank more than one. The proofs use values in $\mathbb{R}$, the supremum $\Lambda$ and the numbers $\epsilon_k$. They do not apply to a valuation of rank 2 or more.
- Defect number 2 or more. Let $d(\nu) = \operatorname{trdeg}_kF - \text{(rational rank)} - \text{(residue transcendence degree)}$. The fields of Theorem 4.8.6 and Corollary 4.8.8 have $d(\nu) = 1$. For $d(\nu) \ge 2$ the base of the last step is not a field of admissible series, Lemma 4.5.8 and Lemma 4.5.9 fail for it, and Theorem 4.8.3 does not apply. Lemma 4.8.2 is pure algebra and holds over each field with a $p$-basis of monomials, but this is not sufficient.
- The global problem. The section works along one valuation, for one step. It does not give a regular center of a step of degree $p$ over a general regular model, and it does not give the hypothesis $\mathrm{WLM}(n, k)$ of Section 4.3 or $\mathrm{FLM}(n, k)$ of Section 4.4.

Local uniformization in characteristic $p$ in transcendence degree 4 or more is open (Volume 9, Conjecture 2.3.1, for transcendence degree 4). Resolution of singularities in characteristic $p$ in dimension 4 or more is open. This section does not prove either of them. It proves one case of one step.

We state the status of the parts of this section in plain words.

- Definition 4.8.1, Lemma 4.8.2, Lemma 4.8.5 and Proposition 4.8.7 are elementary. We prove them here in full. The algebra of Lemma 4.8.2 is in Lean.
- Theorem 4.8.3, Corollary 4.8.4, Theorem 4.8.6 and Corollary 4.8.8 are a result of this project. The proofs are new, and they are not yet in a journal. A second reader has checked them. An outside expert has not yet read them.
- The proofs use from Section 4.5 Lemmas 4.5.1, 4.5.2 and 4.5.7 to 4.5.11, Corollary 4.5.6, Proposition 4.5.12, Theorem 4.5.14, Proposition 4.5.15 and the proof of Theorem 4.5.16, item 2; from Section 4.7 Proposition 4.7.10 (in Example 4.8.9 only); from Volume 1 Proposition 6.2.5; and from Volume 9 Lemma 3.23.13 and Theorem 3.23.11.
- No statement of this section other than Lemma 4.8.2 is in Lean.

### References and remarks

Hensel's lemma and the henselization are in [Kuh-book]. Henselian rationality is from F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508; its theorems need a tame or separably tame base, and the base $K$ of this section is not of this kind (see the start of Section 4.5). The use of henselian rationality for local uniformization is in [KK09], and local uniformization of Abhyankar valuations is [KK05]. Local uniformization in dimension 3 is the theorem of Cossart and Piltant [CP08, CP09]. The reduction of local uniformization to steps of degree $p$ is from [Tem13]; see Sections 4.1 to 4.3. Temkin proves local uniformization after a purely inseparable extension [Tem13]; Theorem 4.8.6 is consistent with this theorem and does not use it.
