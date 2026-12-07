---
title: "The additive class on cell two for every prime and the frame supremum zero"
nodes: []
sources: [Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The additive class on cell two for every prime and the frame supremum zero

Section 9.116 left three gaps on the leaf HR-SEP2, property (SEP) on cell 2. The first two concern the additive class $r_1t_1^p + r_2t_2^p$ on the data of Theorem 9.28.23. For $p = 2$, Section 9.116 knew HR only in the regions (N1) and (N2) of Proposition 9.116.46. For $p$ odd, it knew HR only under the condition (ZG) on the exponents of $t_2$ (Theorem 9.116.49). The third gap is the case $D = 0$ of Proposition 9.116.55, where the frame supremum is zero. This section closes the first two gaps for HR, for every prime $p$, and it closes the third for homogeneous frames. It does not prove (SEP) on cell 2.

The main tool is a split of the $t_1$ side of the separated form. The side $D = a_1t_1 + r'_1t_1^p$ is, modulo $\wp(H)$, the sum of an even part $U\sigma$ and an odd part $V$, where $t_1 = \wp(\sigma)$. The support of $V$ lies outside $p\Gamma$. We compare the points of $V$ with the other parts by exact arithmetic in $\Gamma = \mathbb{Z}[\sqrt2]$. This ring has the unit $\varepsilon = \sqrt2 - 1$ of norm $-1$, and no power of $\varepsilon$ is a power of $p$. For $p = 2$ the limit points of both sides lie in $\Gamma$, so the accumulation test of Theorem 9.116.49 gives nothing. A test of cosets modulo $2\Gamma$ replaces it. The failure of (N1) bounds the even part $U\sigma$ from below, and this stops the peeling also when its limit is $v^* = 0$.

We prove these things.

- The arithmetic and the split (Lemmas 9.120.1 and 9.120.2). The ring $\Gamma$ has the properties that the proof needs, and $R_H(D) = R_H(U\sigma) + V_{<0}$.
- The odd part (Lemmas 9.120.3 and 9.120.4). In an infinite peeling only finitely many points of $V$ lie below the limit $v^*$, and the coefficients of $V$ have large values.
- The main theorem (Theorem 9.120.5). On the data of Theorem 9.28.23, for every prime $p$, for all $r_1, r_2 \in K_0$ and with no condition on the exponents of $t_2$: if (N1) fails, the peeling stops; and every defect step in the class of $r_1t_1^p + r_2t_2^p$ is HR in the form (b) of Theorem 9.28.27.
- The two primes (Corollaries 9.120.7 and 9.120.8). For $p = 2$ no step of this family fails HR. For $p$ odd, the HR conclusion of Theorem 9.116.49, part 2, holds without (ZG).
- Where the method stops (Example 9.120.9, Remark 9.120.10). Inside (N1) the supports can match at infinitely many points, and for a term $t_2^4$ at $p = 2$ the coset test gives nothing.
- The frame supremum zero (Remark 9.120.11, Proposition 9.120.12, Corollary 9.120.13, Proposition 9.120.14). Theorem 9.52.4 and Corollary 9.52.5 hold over $k(y)$. At $D = 0$, in a homogeneous frame, the class contains a homogeneous t-coordinate if and only if it contains a t-coordinate. With Proposition 9.116.55 this holds at each $D < \infty$, and at $D = \infty$ in Setting H the step is HR.

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.

### Setting

We keep the Setting of Section 9.116, with its words: HR, presentation, first level $E_a = h(k(x, a))$, minimal step, $\wp$, $[g]_B$, trivial, ramified, defect class, $\mathrm{Gen}(N_2)$ and the conditions (a), (b) of Theorem 9.28.27.

The data. In Parts A to C we take the data of Theorem 9.28.23, with any prime $p$. So $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, and we work in Setting H with $H = k((x^\Gamma))$. The element $t_1 = \wp(\sigma)$ with $\sigma = x_1^{-2}s$ is that of Proposition 4.4.5, and $\lambda_1 = -p$. The exponents $\zeta_i \in \Gamma$ satisfy $0 = \zeta_1 < \zeta_2 < \dots$ with the limit $\lambda_2 = 1/2$, and $t_2 = t_\kappa$ is as in Lemma 9.28.22, part 2. We call such $\zeta_i$ and $t_2$ *admissible*. Of $t_2$ we use only $\operatorname{supp}t_2 = \{\zeta_i\}$ and the properties (E) of Lemma 9.28.22.

The element $\sigma$. Put $\varepsilon = \sqrt2 - 1$, so $0 < \varepsilon < 1$. With $P_j + Q_j\sqrt2 = (1 + \sqrt2)^{j+1}$ we have $P_j - Q_j\sqrt2 = (1 - \sqrt2)^{j+1}$, so $|P_j - Q_j\sqrt2| = \varepsilon^{j+1}$. By the worked examples before Proposition 4.4.5, the exponents of $s$ are $1 - \varepsilon^{j+1}$, so
$$\sigma = \sum_{j \ge 0}x^{e_j}, \qquad e_j = -1 - \varepsilon^{j+1}.$$
All the coefficients are $1$. The $e_j$ lie in $\Gamma$ and increase strictly to $-1$, and $e_0 = -\sqrt2$ is the least of them. We write $\varepsilon$ and not $\theta$, because $\theta$ is the root of the step $\wp(\theta) = g$.

Even and odd parts. As in Part F of Section 9.116, each $c \in K_0$ has a unique form $c = \sum_{e \in \mathcal{E}}x^ec_e^p$ with $c_e \in K_0$. We call $c_0$ the *even root* of $c$, and we call $c$ *odd* if $c_0 = 0$. For $e \ne 0$ and $z \in H$ the support of $x^ez^p$ lies in $\nu(x^e) + p\Gamma$, which does not meet $p\Gamma$ (Lemma 9.116.42, part 1). So the support of an odd element of $K_0$ lies in $\Gamma \setminus p\Gamma$.

The class. For $r_1, r_2 \in K_0$ let $a_i$, $r'_i$, $f_i$ and $z_0$ be as in Proposition 9.116.43, so $a_i = r_{i,0}$, $r'_i = r_i - a_i^p$ is odd, and
$$D = f_1(t_1) = a_1t_1 + r'_1t_1^p \in N_1, \qquad E = f_2(t_2) = a_2t_2 + r'_2t_2^p \in E_2.$$
Then $r_1t_1^p + r_2t_2^p - \wp(z_0) = D + E$. Since $\wp(ct) = c^pt^p - ct$, we have $ct \equiv c^pt^p$ modulo $\wp(N_2)$ for $c \in K_0$ and $t \in N_2$. So the classes of the elements $r_1t_1^p + r_2t_2^p$ are exactly the classes of the separated forms $h_1(t_1) + h_2(t_2)$ with $h_1, h_2 \in K_0T + K_0T^p$. The region (N1) is that of Proposition 9.116.46: $a_1 \ne 0$, and $r'_1 = 0$ or $\nu(a_1) - \nu(r'_1) < (p - 1)\lambda_1 = -p(p - 1)$.

The reduced odd part. $R_H$ is the map of Definition 9.116.32. We use three facts that follow from that definition. (R1) A point $z$ of $\operatorname{supp}R_H(h)$ is negative, lies outside $p\Gamma$, and is $p^{-f}\eta$ for some $f \ge 0$ and some $\eta \in \operatorname{supp}h$. Indeed, the coefficient at $z$ is $\sum_fa_{p^fz}^{p^{-f}}$, and some term of the sum is not $0$. (R2) If $\operatorname{supp}h$ does not meet $p\Gamma$, then $R_H(h) = h_{<0}$, the sum of the terms of $h$ at negative exponents. (R3) Each negative $\gamma \in \Gamma$ is $p^f\gamma'$ for exactly one $f \ge 0$ and one $\gamma' \notin p\Gamma$. So if $h$ has finitely many terms at negative exponents, $R_H(h)$ has finite support.

### Part A. The arithmetic of $\Gamma$ and the split of the $t_1$ side

**Lemma 9.120.1 (the arithmetic of $\Gamma$).** Let $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\varepsilon = \sqrt2 - 1$.
1. $\varepsilon^k \ne p^n$ for every $k \in \mathbb{Z}$ and every $n \ge 1$.
2. $\Gamma \cap \mathbb{Q} = \mathbb{Z}$. So $\alpha + 1/2 \notin \Gamma$ for $\alpha \in \Gamma$, and $\alpha + p/2 \notin \Gamma$ for $\alpha \in \Gamma$ and $p$ odd.
3. $3 \notin 2\Gamma$ and $5 \notin 2\Gamma$.
4. Let $k_n \ge 0$ be integers such that $\varepsilon^{k_n}$ converges to some $c > 0$. Then the sequence $(k_n)$ is eventually constant.
5. $\varepsilon^2 \equiv 1$ modulo $2\Gamma$. So $1 - \varepsilon^{2k} \in 2\Gamma$ for every $k \ge 0$.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* The group $\Gamma$ is the ring $\mathbb{Z}[\sqrt2]$, and $2\Gamma = 2\mathbb{Z} + 2\mathbb{Z}\sqrt2$ is an ideal of it.

(1) The norm $N(u + v\sqrt2) = u^2 - 2v^2$ is multiplicative on $\Gamma$. We have $\varepsilon^{-1} = \sqrt2 + 1 \in \Gamma$, so $\varepsilon^k \in \Gamma$ for every $k \in \mathbb{Z}$, and $N(\varepsilon^k) = N(\varepsilon)^k = (-1)^k$. But $N(p^n) = p^{2n} > 1$.

(2) The numbers $1$ and $\sqrt2$ are linearly independent over $\mathbb{Q}$. Then $1/2 \notin \mathbb{Z}$, and $p/2 \notin \mathbb{Z}$ for $p$ odd.

(3) An element $u + v\sqrt2$ lies in $2\Gamma$ if and only if $u$ and $v$ are even.

(4) Since $0 < \varepsilon < 1$, only finitely many $k \ge 0$ have $\varepsilon^k > c/2$. From some index on, $k_n$ lies in this finite set. A convergent sequence in a finite set of reals is eventually constant, and $k \mapsto \varepsilon^k$ is injective.

(5) $\varepsilon^2 = 3 - 2\sqrt2 = 1 + 2(1 - \sqrt2)$. Since $2\Gamma$ is an ideal, $\varepsilon^{2k} \equiv 1^k = 1$. $\square$

**Lemma 9.120.2 (the split of the $t_1$ side).** Let $r_1 \in K_0$, and let $a_1$, $r'_1$ and $D = a_1t_1 + r'_1t_1^p$ be as in the Setting. Write $a_1 = A^p + A'$ with $A = a_{1,0}$ the even root of $a_1$ and $A' = a_1 - A^p$. Put
$$U = A - a_1, \qquad Q = A' - r'_1, \qquad V = Q\sigma^p + r'_1\sigma^{p^2}.$$
1. $D - \wp(A\sigma) = U\sigma + V$ in $H$.
2. $Q$ is odd, and $\operatorname{supp}V \subseteq \Gamma \setminus p\Gamma$.
3. $R_H(D) = R_H(U\sigma) + V_{<0}$.

Status: proved here. It is elementary, with Lemmas 9.116.33 and 9.116.42.

This statement is not in Lean.

*Proof.* (1) Since $t_1 = \sigma^p - \sigma$ and $t_1^p = \sigma^{p^2} - \sigma^p$,
$$D = -a_1\sigma + (a_1 - r'_1)\sigma^p + r'_1\sigma^{p^2}.$$
Also $\wp(A\sigma) = A^p\sigma^p - A\sigma$, and $a_1 - r'_1 - A^p = A' - r'_1 = Q$. So $D - \wp(A\sigma) = (A - a_1)\sigma + Q\sigma^p + r'_1\sigma^{p^2}$.

(2) Write $a_1 = \sum_ex^ea_{1,e}^p$ and $r_1 = \sum_ex^er_{1,e}^p$. Then $A' = \sum_{e \ne 0}x^ea_{1,e}^p$ and $r'_1 = \sum_{e \ne 0}x^er_{1,e}^p$, so $Q = \sum_{e \ne 0}x^e(a_{1,e} - r_{1,e})^p$ is odd. Hence
$$Q\sigma^p = \sum_{e \ne 0}x^e\big((a_{1,e} - r_{1,e})\sigma\big)^p, \qquad r'_1\sigma^{p^2} = \sum_{e \ne 0}x^e\big(r_{1,e}\sigma^p\big)^p.$$
By the Setting, the support of each term lies in $\Gamma \setminus p\Gamma$.

(3) By part 1 and Lemma 9.116.33, parts 2 and 4, $R_H(D) = R_H(U\sigma) + R_H(V)$. By part 2 and (R2), $R_H(V) = V_{<0}$. $\square$

The decomposition $a_1 = A^p + A'$ is direct. So $a_1 = 0$ if and only if $A = A' = 0$, and then $U = 0$.

### Part B. The odd part cannot feed an infinite peeling

From here to the proof of Theorem 9.120.5 we fix $r_1, r_2 \in K_0$ and a defect step $\wp(\theta') = D + E$ over $N_2$, with $D$ and $E$ as in the Setting. We assume that $[D]_{N_1}$ and $[E]_{E_2}$ are both ramified, and that the peeling of Proposition 9.116.12 for $D + E$ never stops, with $v_n \uparrow v^* \le 0$. We put
$$Z = \operatorname{supp}V \cap (-\infty, v^*).$$
By Lemma 9.120.2, each $z \in Z$ is $\gamma + pe_j$ with $\gamma \in \operatorname{supp}Q$, or $\gamma + p^2e_j$ with $\gamma \in \operatorname{supp}r'_1$. We say that $z$ has the *type* $p^r$, with $r = 1$ in the first case and $r = 2$ in the second. By Proposition 9.116.34, $R_H(D)$ and $-R_H(E)$ agree at all exponents below $v^*$, and $R_H(D)$ has infinitely many points of support below $v^*$.

**Lemma 9.120.3 (odd points).** Let $z_n = \gamma + p^re_{j_n}$ be a strictly increasing sequence in $Z$, with one $\gamma$, one type $p^r$ and $j_n \to \infty$. Then only finitely many $z_n$ lie in $\operatorname{supp}R_H(E)$, and only finitely many $z_n$ lie in $\operatorname{supp}R_H(U\sigma)$.

Status: proved here. It is elementary, with Lemmas 9.116.47 and 9.120.1.

This statement is not in Lean.

*Proof.* The limit of $z_n$ is $\ell = \gamma - p^r$, because $e_{j_n} \to -1$. Since $z_n < v^*$, $\ell \le v^* \le 0$. The element $\gamma$ lies in the support of an odd element, so $\gamma \notin p\Gamma$, while $p^r \in p\Gamma$. So $\ell \notin p\Gamma$, hence $\ell \ne 0$, $\ell < 0$ and $|z_n| > |\ell|$.

(a) The $E$ side. Assume that infinitely many $z_n$ lie in $\operatorname{supp}R_H(E)$, and keep only those. By (R1) there are $f_n \ge 0$ and $\eta_n \in \operatorname{supp}E$ with $\eta_n < 0$ and $z_n = p^{-f_n}\eta_n$. Then $p^{f_n} = |\eta_n|/|z_n| \le |\min\operatorname{supp}E|/|\ell|$, so $f_n$ is bounded. The support of $E$ lies in $(\operatorname{supp}a_2 + \{\zeta_i\}) \cup (\operatorname{supp}r'_2 + \{p\zeta_i\})$. Write $\eta_n = \alpha_n + \zeta_{i_n}$ with $\alpha_n \in \operatorname{supp}a_2$ (form 1) or $\eta_n = \alpha_n + p\zeta_{i_n}$ with $\alpha_n \in \operatorname{supp}r'_2$ (form 2). Since $\eta_n < 0$ and $\zeta_i \ge 0$, we have $\alpha_n < 0$. By Lemma 9.116.47, part 1, only finitely many $\alpha_n$ occur. Pass to a subsequence with one $f$, one form and one $\alpha$. The $\eta_n = p^fz_n$ are distinct, so the $i_n$ are distinct, and on a further subsequence $i_n \to \infty$. Then $\eta_n \to p^f\ell$, which lies in $\Gamma$.
- Form 1. $\eta_n \to \alpha + 1/2$, which is not in $\Gamma$ (Lemma 9.120.1, part 2). This is a contradiction.
- Form 2 with $p$ odd. $\eta_n \to \alpha + p/2$, which is not in $\Gamma$. This is a contradiction.
- Form 2 with $p = 2$. Here $\alpha \in \operatorname{supp}r'_2 \subseteq \Gamma \setminus 2\Gamma$, so $\eta_n = \alpha + 2\zeta_{i_n} \notin 2\Gamma$. If $f \ge 1$, then $\eta_n = 2^fz_n \in 2\Gamma$. So $f = 0$, and $\gamma + 2^re_{j_n} = \alpha + 2\zeta_{i_n}$. Hence $\gamma - \alpha = 2\zeta_{i_n} - 2^re_{j_n}$, which lies in $2\Gamma$ because $r \ge 1$. The left side does not depend on $n$, and the right side tends to $1 + 2^r$. So $\gamma - \alpha = 1 + 2^r \in \{3, 5\}$, and this is not in $2\Gamma$ (Lemma 9.120.1, part 3). This is a contradiction.

(b) The $U\sigma$ side. Assume that infinitely many $z_n$ lie in $\operatorname{supp}R_H(U\sigma)$, and keep only those. By (R1) there are $h_n \ge 0$ and $u_n \in \operatorname{supp}(U\sigma)$ with $u_n < 0$ and $z_n = p^{-h_n}u_n$. Write $u_n = b_n + e_{k_n}$ with $b_n \in \operatorname{supp}U$. As in (a), $h_n$ is bounded. Since $b_n < -e_{k_n} \le 1 + \varepsilon$ and $U \in K_0$, only finitely many $b_n$ occur (Lemma 9.116.47, part 1). Pass to a subsequence with one $h$ and one $b$. The $u_n$ are distinct, so the $k_n$ are distinct, and on a further subsequence $k_n \to \infty$. Now $p^h(\gamma + p^re_{j_n}) = b + e_{k_n}$, that is,
$$(p^h\gamma - p^{h+r}) - p^{h+r}\varepsilon^{j_n+1} = (b - 1) - \varepsilon^{k_n+1}.$$
Both terms with $\varepsilon$ tend to $0$. So $p^h\gamma - p^{h+r} = b - 1$, and then $p^{h+r}\varepsilon^{j_n+1} = \varepsilon^{k_n+1}$, that is, $\varepsilon^{k_n - j_n} = p^{h+r}$ with $h + r \ge 1$. This contradicts Lemma 9.120.1, part 1. $\square$

**Lemma 9.120.4 (the odd part below $v^*$).** In the situation of Part B:
1. $Z \subseteq \operatorname{supp}R_H(U\sigma) \cup \operatorname{supp}R_H(E)$.
2. $Z$ is finite.
3. If $r'_1 \ne 0$, then $\nu(r'_1) > v^* + p^2$. If $Q \ne 0$, then $\nu(Q) > v^* + p$.

Status: proved here, from Proposition 9.116.34 and Lemmas 9.120.1 to 9.120.3.

This statement is not in Lean.

*Proof.* (1) Let $z \in Z$ with $z \notin \operatorname{supp}R_H(U\sigma)$. By Lemma 9.120.2, part 3, the coefficient of $R_H(D)$ at $z$ is that of $V$, which is not $0$. Since $z < v^*$, the coefficient of $R_H(E)$ at $z$ is minus that of $R_H(D)$ (Proposition 9.116.34). So $z \in \operatorname{supp}R_H(E)$.

(2) Each $z = \gamma + p^re_j \in Z$ is negative, so $\gamma < -p^re_j \le p^2(1 + \varepsilon)$. The elements $Q$ and $r'_1$ lie in $K_0$, so only finitely many such $\gamma$ occur (Lemma 9.116.47, part 1). If $Z$ were infinite, infinitely many of its points would have one $\gamma$ and one type, with distinct indices $j$. Ordered by $j$, they form a sequence as in Lemma 9.120.3, because the $e_j$ increase strictly. By part 1, infinitely many of them lie in $\operatorname{supp}R_H(U\sigma)$, or infinitely many lie in $\operatorname{supp}R_H(E)$. This contradicts Lemma 9.120.3.

(3) Let $r'_1 \ne 0$, put $\gamma_0 = \nu(r'_1)$, and put $w_j = \gamma_0 + p^2e_j$. Since $\sigma^{p^2} = \sum_ix^{p^2e_i}$ has all its coefficients equal to $1$, the coefficient of $V$ at $w_j$ is a sum over two kinds of pairs. The first kind are the pairs $(\gamma, i)$ with $\gamma \in \operatorname{supp}r'_1$ and $\gamma + p^2e_i = w_j$. The second kind are the pairs $(\gamma', i)$ with $\gamma' \in \operatorname{supp}Q$ and $\gamma' + pe_i = w_j$. We show that for all but finitely many $j$ the only pair is $(\gamma_0, j)$.
- The first kind. Let $(\gamma, i) \ne (\gamma_0, j)$. Then $\gamma \ne \gamma_0$, so $\gamma > \gamma_0$, $e_i < e_j$, and $\gamma - \gamma_0 = p^2(\varepsilon^{i+1} - \varepsilon^{j+1})$ lies in $(0, p^2\varepsilon)$. Only finitely many such $\gamma$ exist (Lemma 9.116.47, part 1). Fix one, and put $c = (\gamma - \gamma_0)/p^2 > 0$. Assume that infinitely many $j$ have a pair $(\gamma, i_j)$. Then $\varepsilon^{i_j+1} = c + \varepsilon^{j+1} \to c$, so $i_j$ is eventually constant, say $i$ (Lemma 9.120.1, part 4). Then $\varepsilon^{j+1} = \varepsilon^{i+1} - c$ for infinitely many $j$, which is impossible.
- The second kind. Here $\gamma' = w_j - pe_i < \gamma_0 - p^2 + p(1 + \varepsilon)$, so only finitely many $\gamma'$ occur. Fix one, and assume that infinitely many $j$ have a pair $(\gamma', i_j)$. Then $pe_{i_j} = \gamma_0 - \gamma' + p^2e_j$. Distinct $j$ give distinct $i_j$, so on a subsequence $i_j \to \infty$. In the limit $-p = \gamma_0 - \gamma' - p^2$. Then $p\varepsilon^{i_j+1} = p^2\varepsilon^{j+1}$, that is, $\varepsilon^{i_j - j} = p$. This contradicts Lemma 9.120.1, part 1.

So $w_j \in \operatorname{supp}V$ for all large $j$, with the coefficient of $r'_1$ at $\gamma_0$. These points increase strictly to $\gamma_0 - p^2$. If $\gamma_0 - p^2 \le v^*$, all of them lie below $v^*$, so infinitely many lie in $Z$, against part 2. So $\gamma_0 > v^* + p^2$.

Let $Q \ne 0$, and put $w'_j = \nu(Q) + pe_j$. Pairs from $Q\sigma^p$ other than $(\nu(Q), j)$ are excluded as in the first item, with $p$ in the place of $p^2$. A pair $(\gamma, i)$ from $r'_1\sigma^{p^2}$ has $\gamma = w'_j - p^2e_i < \nu(Q) - p + p^2(1 + \varepsilon)$. For a fixed $\gamma$ and infinitely many $j$, the limit gives $\gamma - p^2 = \nu(Q) - p$, and then $p^2\varepsilon^{i_j+1} = p\varepsilon^{j+1}$, that is, $\varepsilon^{j - i_j} = p$. This contradicts Lemma 9.120.1, part 1. Conclude as before: $\nu(Q) > v^* + p$. $\square$

### Part C. The main theorem

**Theorem 9.120.5 (the additive class on the data of Theorem 9.28.23 for every prime).** Take the data of Theorem 9.28.23 with any prime $p$ and any admissible $\zeta_i$ and $t_2$. Let $r_1, r_2 \in K_0$, not both $0$, put $g = r_1t_1^p + r_2t_2^p$, and let $\wp(\theta) = g$ be a defect step over $N_2$. Let $f_i$ and $z_0$ be as in Proposition 9.116.43, and put $D = f_1(t_1)$ and $E = f_2(t_2)$, so that $\wp(\theta - z_0) = D + E$.
1. Assume that (N1) fails, and that $[D]_{N_1}$ and $[E]_{E_2}$ are both ramified. Then the peeling of Proposition 9.116.12 for $D + E$ stops.
2. $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$, and $N_2(\theta)$ is HR in the form (b) of Theorem 9.28.27: $N_2(\theta) = h(k(x, \theta', z))$ with $\theta' - \theta \in N_2$ and $z \in N_2$.

Status: proved here, relative to Corollary 9.28.30, through Proposition 9.116.12, part 4, as for Theorem 9.116.49. Part 1 is elementary, given Propositions 9.116.12 and 9.116.34. In the region (N1), part 2 uses Proposition 9.116.46, which is elementary apart from Theorem 9.28.27 and does not need Setting H.

This statement is not in Lean.

*Proof.* (1) Assume that the peeling never stops, with $v_n \uparrow v^* \le 0$. Then we are in the situation of Part B, with $\theta' = \theta - z_0$, and Lemmas 9.120.3 and 9.120.4 apply.

Step 1: $a_1 = 0$. Then $A = A' = 0$, so $U = 0$ and $R_H(D) = V_{<0}$ by Lemma 9.120.2, part 3. Its support below $v^*$ is $Z$, which is finite by Lemma 9.120.4, part 2. This contradicts Proposition 9.116.34.

Step 2: $a_1 \ne 0$. Since (N1) fails, $r'_1 \ne 0$ and $\nu(a_1) \ge \nu(r'_1) - p(p - 1)$. By Lemma 9.120.4, part 3,
$$\nu(a_1) > v^* + p^2 - p(p - 1) = v^* + p.$$
If $A \ne 0$, then $\nu(a_1) \le p\nu(A)$ by Lemma 9.116.42, part 2, so $\nu(A) > 1 + v^*/p$. Hence
$$\operatorname{supp}U \subseteq \operatorname{supp}A \cup \operatorname{supp}a_1 \subseteq (m, \infty), \qquad m = \min(1 + v^*/p,\ v^* + p).$$

Step 3. By Proposition 9.116.34, $\operatorname{supp}R_H(D)$ has infinitely many points below $v^*$. By Lemma 9.120.2, part 3, they lie in $Z \cup \operatorname{supp}R_H(U\sigma)$, and $Z$ is finite. So $\operatorname{supp}R_H(U\sigma)$ has infinitely many points $z_n < v^*$.
- Case $v^* < 0$. Then $1 + v^*/p > 1 + v^*$ and $v^* + p > 1 + v^*$, so $m > 1 + v^*$. By (R1), $z_n = p^{-h_n}(b_n + e_{k_n})$ with $b_n \in \operatorname{supp}U$ and $b_n + e_{k_n} < 0$. As in Lemma 9.120.3 (b), $h_n$ is bounded, because $|z_n| > |v^*| > 0$, and only finitely many $b_n$ occur. On a subsequence $h_n = h$, $b_n = b$ and $k_n \to \infty$. Then $z_n \to p^{-h}(b - 1)$, and $z_n < v^*$ gives $p^{-h}(b - 1) \le v^*$. So $b \le 1 + p^hv^* \le 1 + v^*$. But $b > m > 1 + v^*$. This is a contradiction.
- Case $v^* = 0$. Then $m = \min(1, p) = 1$, and $\operatorname{supp}U \subseteq (1, \infty)$. A negative point $b + e_k$ of $\operatorname{supp}U + \operatorname{supp}\sigma$ needs $b < -e_k \le 1 + \varepsilon$ and $e_k < -b < -1$. Only finitely many such $b$ occur (Lemma 9.116.47, part 1), and for each $b$ only finitely many $k$, because $e_k \uparrow -1$. So $U\sigma$ has finitely many terms at negative exponents, and $R_H(U\sigma)$ has finite support by (R3). This is a contradiction.

(2) We have $[g]_{N_2} = [D + E]_{N_2}$ and $N_2(\theta - z_0) = N_2(\theta)$. If (N1) holds, Proposition 9.116.46 gives $D + E \in [g]_{N_2} \cap \mathrm{Gen}(N_2)$ with the partner $t_2$, and $N_2(\theta) = h(k(x, \theta - z_0, t_2))$. Let (N1) fail. The data of Theorem 9.28.23 lie in Setting H, and $t_2$ is a t-element over $N_1$ by the properties (E) of Lemma 9.28.22. If $[D]_{N_1}$ or $[E]_{E_2}$ is trivial or a defect class, Corollary 9.28.30 applies to $D + E$. Otherwise both are ramified (Lemma 9.28.1, part 3), the peeling stops by part 1, and Proposition 9.116.12, part 4, applies. Each case gives (a) and the form (b) of Theorem 9.28.27. $\square$

**Remark 9.120.6 (what the proof uses).**
1. Theorem 9.120.5 uses only these facts about the data: $\sigma$ has all its coefficients equal to $1$ and the exponents $-1 - \varepsilon^{j+1}$, with $\varepsilon$ a unit of $\Gamma$ of norm $-1$; $\lambda_1 = -p$, through (N1); $\zeta_i \in \Gamma$, $\zeta_i \ge 0$ and $\zeta_i \to 1/2$; and the properties (E) of $t_2$, through Corollary 9.28.30. It does not use (ZG), the region (N2), the coefficients of $t_2$, or any bound on $r_1$ and $r_2$.
2. Theorem 9.116.49 compared the limit points of $\operatorname{supp}D$ and $\operatorname{supp}E$. For $p = 2$ both lie in $\Gamma$, and the case $v^* = 0$ gives no limit point at all. Theorem 9.120.5 splits $R_H(D)$ instead. The odd part $V$ is compared point by point with both other parts (Lemma 9.120.3), and the even part $U\sigma$ is bounded from below by the failure of (N1) (Step 2). The case $v^* = 0$ is then decided on the $D$ side, with no $p$-adic condition on the $\zeta_i$.
3. Whether defect steps outside (N1) exist on these data is not decided here, and it is not needed. If they exist, Theorem 9.120.5 covers them.

Status: proved here. It is a reading of the proof.

**Corollary 9.120.7 (the case $p = 2$).** Take the data of Theorem 9.28.23 with $p = 2$ and any admissible $\zeta_i$ and $t_2$.
1. Every defect step $\wp(\theta) = g$ over $N_2$ whose class contains $r_1t_1^2 + r_2t_2^2$ with $r_1, r_2 \in K_0$, or equivalently a separated form $h_1(t_1) + h_2(t_2)$ with $h_1, h_2 \in K_0T + K_0T^2$, is HR in the form (b) of Theorem 9.28.27. So no step of this family fails HR.
2. If (N1) fails and both classes of the separated form $D + E$ are ramified, the peeling of $D + E$ stops.
3. The step of Theorem 9.28.23 with $p = 2$, $g = t_1 + x_1x_2^{-2}t_2^2$, lies in the region (N1), and its HR is Theorem 9.28.23, part 4, that is Corollary 9.28.25, part 3.
4. The step of Theorem 9.28.51, part 2, lies in this family only for $p = 2$, where $\lambda_2 = 1/p = 1/2$. Then $g = t_1 + x_1^{-1}t_2^2$ lies in the region (N1), and its HR is Theorem 9.28.51, part 2, through Proposition 9.28.17.

Status: proved here, from Theorem 9.120.5, with its status. Parts 3 and 4 add the cited results with their status.

This statement is not in Lean.

*Proof.* Parts 1 and 2 are Theorem 9.120.5 with $p = 2$, and the Setting shows that the two forms of the family give the same classes. For parts 3 and 4, $t_1 = t_1^2 - \wp(t_1) \equiv t_1^2$, so the class contains $r_1t_1^2 + r_2t_2^2$ with $r_1 = 1$. Then $a_1 = 1$ and $r'_1 = 0$, so (N1) holds, and Proposition 9.116.46 also gives HR. The step of Theorem 9.28.51, part 2, has $\lambda_2 = 1/p$ and $\zeta_1 = 0$, and $t_2$ comes from Lemma 9.28.22, part 2. These are the data of Theorem 9.28.23 if and only if $1/p = 1/2$ (Example 9.28.24, last paragraph). Theorem 9.28.51, part 2, gives $N_2(\theta) = h(k(x, \theta, t_2))$ by Proposition 9.28.17, because $g$ is linear in $t_1$ over $h(k(x, t_2))$. $\square$

Both steps of parts 3 and 4 are of neither kind of Definition 9.26.17, and they still lie in (N1). This is consistent: (N1) is a statement about generators, not about the dominant index. The new content of Corollary 9.120.7 is for general $r_1$, in particular for $a_1 = 0$ or for $r'_1$ with a small value.

**Corollary 9.120.8 (the case $p$ odd without (ZG)).** Take the data of Theorem 9.28.23 with $p$ odd and any admissible $\zeta_i$ and $t_2$, with no condition (ZG). Let $r_1, r_2 \in K_0$, not both $0$, and let $\wp(\theta) = r_1t_1^p + r_2t_2^p$ be a defect step over $N_2$.
1. The step is HR in the form (b) of Theorem 9.28.27. So the HR conclusion of Theorem 9.116.49, part 2, holds without (ZG).
2. If (N1) fails and both classes of $D + E$ are ramified, the peeling stops.
3. If (N1) holds and both classes are ramified, we do not know whether the peeling stops. An infinite peeling would have $v^* = 0$ (Theorem 9.116.49, part 1).

Status: proved here, from Theorems 9.116.49 and 9.120.5, with their status.

This statement is not in Lean.

*Proof.* Parts 1 and 2 are Theorem 9.120.5. Part 3 is Theorem 9.116.49, part 1, which assumes no (ZG). $\square$

So the open item of (ZG) does not disappear, but it changes. It becomes the infinite peeling inside (N1), and this no longer affects HR. Theorem 9.116.49 has three conclusions under (ZG): the peeling stops, the class meets $\mathrm{Gen}(N_2)$, and the step is HR in the form (b). Without (ZG) we now have the second and the third for all steps, and the first outside (N1).

**Example 9.120.9 (coincidence of supports inside (N1)).** Let $p = 2$, and put $\zeta_i = (1 - \varepsilon^{2(i-1)})/2$ for $i \ge 1$.
1. These $\zeta_i$ are admissible: $\zeta_1 = 0$, each $\zeta_i$ lies in $\Gamma$, and the $\zeta_i$ increase strictly to $1/2$.
2. Let $\alpha \in \Gamma$ and $b = 2\alpha + 2$. Then $b + e_{2i-3} = 2(\alpha + \zeta_i)$ for every $i \ge 2$.
3. $\zeta_i \in 2\Gamma$ for odd $i$, and $\zeta_i \equiv 1 + \sqrt2$ modulo $2\Gamma$ for even $i$. For example, $\zeta_2 = -1 + \sqrt2$ and $\zeta_3 = -8 + 6\sqrt2$.
4. Let $\alpha < -1/2$, let $\alpha \in \operatorname{supp}a_2$, and let $b = 2\alpha + 2 \in \operatorname{supp}U$, with $U$ as in Lemma 9.120.2. For $i \ge 2$ let $2^{f_i}$ be the largest power of $2$ that divides $\alpha + \zeta_i$ in $\Gamma$. Then $(\alpha + \zeta_i)/2^{f_i}$ is, by (R1), a possible point of $\operatorname{supp}R_H(U\sigma)$, coming from $b + e_{2i-3}$, and a possible point of $\operatorname{supp}R_H(a_2t_2)$, coming from $\alpha + \zeta_i$. So the two sets of possible points share infinitely many points.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.120.1, part 5, $1 - \varepsilon^{2(i-1)} \in 2\Gamma$, so $\zeta_i \in \Gamma$. Since $0 < \varepsilon^2 < 1$, the numbers $\varepsilon^{2(i-1)}$ decrease strictly to $0$, so the $\zeta_i$ increase strictly to $1/2$, and $\zeta_1 = (1 - 1)/2 = 0$.

(2) $e_{2i-3} = -1 - \varepsilon^{2i-2}$, so $b + e_{2i-3} = 2\alpha + 1 - \varepsilon^{2(i-1)} = 2(\alpha + \zeta_i)$. The index $2i - 3$ is at least $1$ for $i \ge 2$.

(3) We have $\varepsilon^2 = 3 - 2\sqrt2$ and $\varepsilon^4 = 17 - 12\sqrt2$, so $\zeta_2 = -1 + \sqrt2$ and $\zeta_3 = -8 + 6\sqrt2$. Write $\varepsilon^{2k} = u_k + v_k\sqrt2$. Then $\varepsilon^{2k+2} = (3u_k - 4v_k) + (3v_k - 2u_k)\sqrt2$. By induction from $(u_0, v_0) = (1, 0)$: $u_k$ is odd, and $v_k$ is $0$ modulo $4$ for even $k$ and $2$ modulo $4$ for odd $k$. Also $u_k \equiv 1$ modulo $4$ for even $k$ and $u_k \equiv 3$ modulo $4$ for odd $k$. Indeed, $u_{k+1} = 3u_k - 4v_k \equiv 3u_k$ and $v_{k+1} = 3v_k - 2u_k \equiv 3v_k + 2$ modulo $4$, since $u_k$ is odd. Now $\zeta_{k+1} = ((1 - u_k)/2) - (v_k/2)\sqrt2$. For even $k$, that is odd $i = k + 1$, both $(1 - u_k)/2$ and $v_k/2$ are even, so $\zeta_i \in 2\Gamma$. For odd $k$, that is even $i$, both are odd, so $\zeta_i \equiv 1 + \sqrt2$ modulo $2\Gamma$.

(4) Since $\zeta_i < 1/2$ and $\alpha < -1/2$, the point $\alpha + \zeta_i$ is negative, and so is $b + e_{2i-3} = 2(\alpha + \zeta_i)$. Both lie in the same set $2^{f_i}\gamma' \cdot \{1, 2\}$ with $\gamma' = (\alpha + \zeta_i)/2^{f_i} \notin 2\Gamma$, and Definition 9.116.32 sends both to $\gamma'$. A fixed $\gamma'$ comes from finitely many $i$ only: $\alpha + \zeta_i = 2^{f_i}\gamma'$ and $|\alpha + 1/2| < |\alpha + \zeta_i| \le |\alpha|$, so only finitely many $f_i$ occur, and $f_i$ fixes $\zeta_i$. So infinitely many distinct points $\gamma'$ occur. $\square$

Part 3 is why part 4 uses $2^{f_i}$. If $\alpha \in 2\Gamma$, then $\alpha + \zeta_i \in 2\Gamma$ for odd $i$, and both sides are reduced further, by the same power of $2$. If $\alpha \equiv 1 + \sqrt2$ modulo $2\Gamma$, the same happens for even $i$. In all cases both sides go through the same reduction, so infinitely many shared points remain.

The example compares only possible points of support. It does not test the coefficients, so it does not give an infinite peeling. It shows that inside (N1) the support method of Lemma 9.120.3 cannot exclude one for $p = 2$. Inside (N1) nothing bounds $\nu(A)$ from below, so Step 2 of the proof of Theorem 9.120.5 fails there, and $b \in \operatorname{supp}U$ is allowed. Whether an infinite peeling exists inside (N1) is open, and it does not matter for HR, by Proposition 9.116.46.

**Remark 9.120.10 (where the method stops).**
1. A term $t_2^4$ at $p = 2$. Let $E$ have a term $ct_2^4$ with $c$ odd. A point $\eta = \beta + 4\zeta_i$ of this term, with $\beta \in \operatorname{supp}c$, and a point $z = \gamma + 2^re_j$ of $V$ give $\gamma - \beta = 4\zeta_i - 2^re_j \to 2 + 2^r \in \{4, 6\}$. Both numbers lie in $2\Gamma$, so the coset test of Lemma 9.120.3 (a) gives nothing. Additive forms of higher degree in $t_2$ need the coefficients, not only the supports.
2. A term $t_1^8$ at $p = 2$. On the $D$ side a term $ct_1^8$ with $c$ odd does not break the coset test: against form 2 of Lemma 9.120.3 (a), the constant is $1 + 8 = 9 \notin 2\Gamma$. But such a term changes Lemma 9.120.2 and Lemma 9.120.4, and we have not redone them.
3. A heuristic, not a result. On these data an infinite joint peeling needs infinitely many exact matches between $\operatorname{supp}R_H(D)$ and $\operatorname{supp}R_H(E)$. Theorem 9.120.5 shows that the odd part $V$ never supplies them. So they can only come from the even part $U\sigma$, and this is the region where Lemma 9.116.27 already gives a generator. This suggests that for separated classes on data in Setting H one always has the dichotomy: Lemma 9.116.27 applies, or the peeling stops. We have no proof of this beyond Theorem 9.120.5.

Status: parts 1 and 2 are elementary arithmetic in $\Gamma$. Part 3 is a heuristic and is not used.

### Part D. Homogeneous t-coordinates at the frame supremum zero

In Part D we leave the data of Theorem 9.28.23 and go back to the data of the Setting of Section 9.116. We use the names of Proposition 9.116.55. Let $L = N_2(X)$ with $cX^p - X = u$ be a minimal step that is not Galois, in the normal form of Theorem 9.116.15, part 3, with $q = p$. Let $b$, $d$, $y$ and $B = N_2(y)$ be as in Lemma 9.116.18, and put $C = y^bu + \wp(B)$. Let $a \in N_2$, put $B' = E_a(y)$, and let $(B', B, W)$ be a frame over $k(y)$ (Lemma 9.116.52) with $W = y^{e_W}W_0$, $e_W \in \mathbb{Z}^m$ and $W_0 \in N_2$. Put $\Gamma' = \frac1d\Gamma$, $\lambda = \operatorname{dist}(W, B')$ and $D = D_{B'}(y^bu)$. In Part D the letter $D$ always means this frame supremum. A *homogeneous t-coordinate* in $C$ is a t-coordinate of $B$ over $B'$ that lies in $C \cap N_2y^b$. By Lemma 9.116.18, part 3, it is $y^bu''$ with $u'' \in [u]_c$. A polynomial $F = \sum_ic_iS^i \in B'[S]$ is *homogeneous* if $c_i \in E_ay^{b - ie_W}$ for each $i$, with the degree read modulo $d$, as in the proof of Proposition 9.116.55.

**Remark 9.120.11 (Theorem 9.52.4 and Corollary 9.52.5 over $k(y)$).** The list of Lemma 9.116.52 extends by Theorem 9.52.4 and Corollary 9.52.5: they hold for each frame over $k(y)$, with $\Gamma'$ in the place of $\Gamma$. Both are stated for an arbitrary frame. Their proofs use Proposition 9.32.3, parts 1 and 2, Proposition 9.42.1 and Lemma 9.26.10, part 2, which are in the list of Lemma 9.116.52 or in tier (a) of Theorem 9.49.6. They also use Propositions 9.26.6 and 9.26.18, part 2, which are stated over an arbitrary base, and the fact (Luc). The group enters only in Step 2 of the proof of Theorem 9.52.4. There the proof needs an element of the base with a given value in the value group, and a $p$-th root of a residue in $k$. The field $h(k(y))$ inside the base has the monomials $y^\gamma$ of each value $\gamma \in \Gamma'$, and $k$ is algebraically closed. So the proofs go through with $\Gamma'$, as in the proof of Lemma 9.116.52 for Theorem 9.68.1. For a frame over $k(y)$ we put $\mathcal{C}(B') = \lambda + \Gamma'$.

Status: proved here, relative to Theorem 9.49.6, part 1, and its proof, as Lemma 9.116.52.

**Proposition 9.120.12 (homogeneous t-coordinates at the frame supremum zero).** In the situation of Part D, let $D = 0$.
1. Assume that $D$ is attained and that $\lambda \in \Gamma'$. Then $C$ contains a homogeneous t-coordinate $y^bu''$ of $B$ over $B'$ with the distance $0$, and $u'' \in [u]_c$. Also $B = h(k(y, a, y^bu''))$, and $u'' \in \mathrm{Gen}(N_2)$ with the partner $a$. So twisted (a) holds, and $L$ is HR.
2. If $C$ contains a t-coordinate of $B$ over $B'$, then $D$ is attained and $\lambda \in \Gamma'$.
3. The following are equivalent: $C$ contains a homogeneous t-coordinate; $C$ contains a t-coordinate of $B$ over $B'$; $D$ is attained and $\mathcal{C}(B') = \Gamma'$.

Status: proved here, relative to Theorem 9.49.6, part 1, through Lemma 9.116.52 and Remark 9.120.11. It does not use Corollary 9.68.2.

This statement is not in Lean.

*Proof.* (2) This is Corollary 9.52.5 over $k(y)$ (Remark 9.120.11). (3) A homogeneous t-coordinate is a t-coordinate, so (3) follows from (1) and (2).

(1) By Lemma 9.116.18, part 1, $B(y^bX)/B$ is a defect step of degree $p$ with $\wp(y^bX) = y^bu$. So $C$ is a defect class (Lemma 9.28.2, through Lemma 9.116.52).

Step 1 (a homogeneous maximizer). By Proposition 9.32.3, part 1, there is a polynomial representative $F$ of $C$ such that $F(W)$ attains $D = 0$. If $F$ were constant, $C$ would meet $B'$, and $D = \infty$ by Proposition 9.32.3, part 2. So $F$ is not constant, and $\mu_F = \operatorname{dist}(F(W), B') = 0$ by Proposition 9.26.6. So $F$ is a polynomial maximizer. By Proposition 9.116.40, part 4, with $M = E_a$, the polynomial $F_b$ is a polynomial maximizer, and it is homogeneous. Replace $F$ by $F_b$. Then $F(W) \in C \cap N_2y^b$, and $F^{[j]}(W) \in N_2y^{b - je_W}$ for each $j \ge 0$.

Step 2 (one peeling step keeps the grading). Let $F$ be a homogeneous polynomial maximizer with $J = J(F) > 1$. By Proposition 9.26.18, part 2, $J = p^s$ with $s \ge 1$. Then $\beta_J(F) = \mu_F - J\lambda = p\gamma$ with $\gamma = -p^{s-1}\lambda \in \Gamma'$. Step 2 of the proof of Theorem 9.52.4, over $k(y)$, gives $q \in B'$ with $\nu(F^{[J]}(W) - q^p) > p\gamma$. Put $e' = b - (J/p)e_W$ and $q_0 = \pi_{e'}(q)$. By Lemma 9.116.39, part 3, with $M = E_a$, $q_0 \in E_ay^{e'} \subseteq B'$. Since $d$ divides $p - 1$, $(y^ez)^p = y^ex^{(p-1)e/d}z^p$ lies in $N_2y^e$ for $z \in N_2$, so $\pi_e(q^p) = \pi_e(q)^p$ for each $e$. Also $Je_W - (J/p)e_W = (J/p)(p - 1)e_W \in d\mathbb{Z}^m$, so the degree $b - Je_W$ of $F^{[J]}(W)$ is $e'$ modulo $d$. Hence
$$F^{[J]}(W) - q_0^p = \pi_{e'}\big(F^{[J]}(W) - q^p\big),$$
and its value is greater than $p\gamma$ by Lemma 9.116.39, part 1. So $\nu(q_0^p) = \nu(F^{[J]}(W)) = p\gamma$, and $\nu(q_0) = \gamma$. Put
$$F_{new} = F - \wp(q_0S^{J/p}) = F - q_0^pS^J + q_0S^{J/p}.$$
The coefficient $q_0^p$ lies in $E_ay^{b - Je_W}$, and $q_0$ lies in $E_ay^{b - (J/p)e_W}$. So $F_{new}$ is homogeneous, and $F_{new}(W) \in C$.

Step 3 (the end of the peeling). Steps 4 to 6 of the proof of Theorem 9.52.4 use only two facts about $q$: $\nu(F^{[J]}(W) - q^p) > \beta_J(F)$ and $\nu(q) + (J/p)\lambda = 0$. Both hold for $q_0$, because $\nu(q_0) + p^{s-1}\lambda = \gamma + p^{s-1}\lambda = 0$. Step 5 there uses $D = 0$ through Proposition 9.32.3, part 2, which holds over $k(y)$. So $F_{new}$ is a polynomial maximizer with $J(F_{new}) < J$, and it is homogeneous by Step 2. After at most $s$ steps we reach a homogeneous polynomial maximizer $F$ with $M(F) = \{1\}$. By Lemma 9.26.10, part 2, through Lemma 9.116.52, $F(W)$ is a t-coordinate of $B$ over $B'$ with the distance $\mu_F = 0$. It lies in $C \cap N_2y^b$, so it is a homogeneous t-coordinate $y^bu''$.

Step 4 (twisted (a)). By Lemma 9.116.18, part 3, $u'' \in [u]_c$. The field $E_a(y)$ is henselian and contains $k(y, a)$, and $h(k(y, a))$ contains $E_a$ and $y$. So $B' = h(k(y, a))$, and $B = B'(y^bu'')^h = h(k(y, a, y^bu''))$. Proposition 9.116.19, part 4, with the partner $y^0a$, gives $u'' \in \mathrm{Gen}(N_2)$ with the partner $a$, which is twisted (a). Proposition 9.116.19, part 1, gives HR. $\square$

At $D = 0$ the homogeneous criterion and the general criterion of Corollary 9.52.5 are the same. So the grading costs nothing at $D = 0$, and attainment is the only input that remains there.

**Corollary 9.120.13 (the frame line of Q-EG).** Work in Setting H, in the situation of Part D. Let $D < \infty$.
1. $D \le 0$.
2. $C$ contains a homogeneous t-coordinate of $B$ over $B'$ if and only if $C$ contains a t-coordinate of $B$ over $B'$.
3. If it does, then twisted (a) holds with a generator $u'' \in [u]_c$ and the partner $a$, and $L$ is HR.

Status: proved here, relative to Corollary 9.68.2 and Theorem 9.49.6, part 1, through Lemma 9.116.52 and Remark 9.120.11.

This statement is not in Lean.

*Proof.* (1) This is Proposition 9.32.3, part 2, through Lemma 9.116.52. (2) and (3) For $D < 0$ this is Proposition 9.116.55. Its hypothesis that $C$ is a defect class over the base holds by Lemma 9.116.18, part 1, and Lemma 9.28.2, as in its proof. For $D = 0$ this is Proposition 9.120.12. $\square$

This settles the frame line of Q-EG (Question 9.116.23) for homogeneous partners and homogeneous frame coordinates, in the sense of "The next step" of Section 9.116: at each $D < \infty$ the grading costs nothing. A homogeneous partner $y^ea$ gives the same base as $a$, because $h(k(y, y^ea)) = h(k(y, a))$. Corollary 9.120.13 does not decide whether $C$ contains a t-coordinate. At $D = 0$ this is the attainment of $D$, which Question 9.52.23 asks in the last region of the table (III). At $D < 0$ it is the criterion of Corollary 9.68.2. Q-EG for partners or frame coordinates that are not homogeneous stays open.

**Proposition 9.120.14 (the case $D = \infty$ in Setting H).** Work in Setting H, in the situation of Part D, and let $D = \infty$. Then $(a, W_0)$ is a presentation of $N_2$, and $[u]_c$ meets $E_a = h(k(x, a))$, so twisted (Alt1') holds for this presentation. Hence there is $u'' \in [u]_c$ with $E_a = h(k(x, u''))$, twisted (a) holds, and $L = h(k(x, X'', W_0))$ for some $X''$ with $X'' - X \in N_2$. In particular $L$ is HR, with no tame descent. Also $\operatorname{dist}(a, K_0) < \infty$.

Status: proved here, relative to Theorem 4.2.5 ([Kuh10]), Proposition 4.5.12 and Theorem 9.49.6, part 1, through Theorem 9.116.53, with Lemma 9.26.12 for the presentation. It uses no tame descent of HR and no Theorem 4.1.2.

This statement is not in Lean.

*Proof.* By Proposition 9.32.3, part 2, through Lemma 9.116.52, $C$ meets $B'$, say at $z = y^bu - \wp(w)$ with $w \in B$. By Lemma 9.116.39, part 2, $\pi_b(z) = y^bu - \wp(\pi_bw) \in C$, and by part 3 of the same lemma, with $M = E_a$, $\pi_b(z) \in \pi_b(B') = E_ay^b$. Write $\pi_b(z) = y^bu'$ with $u' \in E_a$. By Lemma 9.116.18, part 3, $u' \in [u]_c$. So $[u]_c$ meets $E_a$.

The element $W$ is a t-coordinate of $B$ over $B'$, so $B = B'(W)^h$. Since $B' = h(k(y, a))$ and $W = y^{e_W}W_0$, we get $N_2(y) = h(k(y, a, y^{e_W}W_0))$. Lemma 9.26.12, applied to the field $N_2$ itself as in the proof of Proposition 9.116.19, part 4, gives $N_2 = h(k(x, a, W_0))$. Lemma 9.116.6 gives the same. So $(a, W_0)$ is a presentation of $N_2$ with the first level $E_a$, and twisted (Alt1') holds for it.

Theorem 9.116.53, for the presentation $(t'_1, t'_2) = (a, W_0)$, gives $u''$ and $X''$. Theorem 9.116.51, part 4, gives $\operatorname{dist}(a, K_0) < \infty$. $\square$

So the case $D = \infty$ is not degenerate, and in Setting H it gives HR through Theorem 9.116.53. Outside Setting H we know only the route of Proposition 9.116.40, part 2, which is relative to Theorem 4.1.2.

**Remark 9.120.15 (the open items of Section 9.116 that are answered).**
1. Item 1 of "What stays open" in Section 9.116, the additive class for $p = 2$, is answered for HR by Corollary 9.120.7. What remains of it is the infinite peeling inside (N1), which does not affect HR. Remark 9.116.50, part 1, and item 4 of "What this section does not prove" in Section 9.116 are superseded for HR.
2. Item 2, the additive class for $p$ odd without (ZG), is answered for HR by Corollary 9.120.8. What remains of it is again the infinite peeling inside (N1), which would have $v^* = 0$. Remark 9.116.50, part 2, now concerns only this peeling.
3. Item 3, the case $D = 0$ of Proposition 9.116.55, is answered for homogeneous frames by Proposition 9.120.12 and Corollary 9.120.13. This is also the second task of "The next step" of Section 9.116. Q-EG for partners or frame coordinates that are not homogeneous stays open.
4. Items 4 to 8 are not changed.

So on the data of Theorem 9.28.23 every defect step in the class of some $r_1t_1^p + r_2t_2^p$ is HR, for every prime $p$.

Status: proved here, from Corollaries 9.120.7, 9.120.8 and 9.120.13 and Proposition 9.120.12, with their status.

### What stays open

1. The infinite peeling inside (N1). For any $p$, on the data of Theorem 9.28.23, we do not know whether the peeling of $D + E$ can be infinite when (N1) holds. For $p$ odd it would have $v^* = 0$. Example 9.120.9 shows that the supports alone cannot exclude it for $p = 2$. It does not affect HR.
2. Separated forms of higher degree or that are not additive. This includes a term $t_2^4$ at $p = 2$, where the coset test fails (Remark 9.120.10, part 1), a term $t_1^8$, for which Lemmas 9.120.2 and 9.120.4 have not been redone, and $D \in N_1$ outside $K_0[t_1]$ (item 8 of Section 9.116).
3. General cell-2 data and (SEP2-min). Theorem 9.120.5 uses the unit $\varepsilon$ of $\mathbb{Z}[\sqrt2]$ and $L(t_2) = \{1/2\}$. Classes with no separated form, and the general Question 9.116.41, stay open.
4. Q-EG for partners or frame coordinates that are not homogeneous, and the existence of a t-coordinate. At $D = 0$ this is the attainment of $D$ (Question 9.52.23). At $D < 0$ it is the criterion of Corollary 9.68.2.
5. The case $D = \infty$ outside Setting H. Only the route of Proposition 9.116.40, part 2, relative to Theorem 4.1.2, is known there.
6. The twisted classes with $q = p^a$ and $a \ge 2$ (item 7 of Section 9.116). Part D is for degree $p$ only.

Section 9.127 settles item 1, and the additive part of item 2, on the data of Theorem 9.28.23: there the peeling stops for every additive separated class (Theorem 9.127.16).

### Exercises

1. Check that $N(\varepsilon) = -1$ and $\varepsilon^{-1} = \sqrt2 + 1$, and show that $\varepsilon^k \ne 2$ for every integer $k$. *Hint:* $N(2) = 4$.
2. Show that $e_0 = -\sqrt2$, and that the $e_j = -1 - \varepsilon^{j+1}$ increase strictly to $-1$. *Hint:* $0 < \varepsilon < 1$.
3. Compute $\varepsilon^6$ and $\zeta_4$ in Example 9.120.9, and check that $\zeta_4 \equiv 1 + \sqrt2$ modulo $2\Gamma$. *Hint:* $\varepsilon^6 = \varepsilon^4\varepsilon^2 = 99 - 70\sqrt2$.
4. Check the identity $D - \wp(A\sigma) = U\sigma + Q\sigma^p + r'_1\sigma^{p^2}$ of Lemma 9.120.2 for $p = 3$, $r_1 = x_1^3 + x_1x_2$. *Hint:* $a_1 = x_1$, $A = 0$, $A' = x_1$ and $r'_1 = x_1x_2$, so $U = -x_1$ and $Q = x_1 - x_1x_2$.
5. Show that $1 + 2^r \notin 2\Gamma$ and $2 + 2^r \in 2\Gamma$ for $r = 1, 2$. Explain why this separates Lemma 9.120.3 (a) from Remark 9.120.10, part 1. *Hint:* Lemma 9.120.1, part 3.
6. Let $c \in K_0$ and $t \in N_2$. Show that $ct \equiv c^pt^p$ modulo $\wp(N_2)$, and deduce that $a_1t_1 + b_1t_1^p$ lies in the class of $(a_1^p + b_1)t_1^p$. *Hint:* $\wp(ct) = c^pt^p - ct$.
7. In Step 2 of the proof of Proposition 9.120.12, check that $Je_W \equiv (J/p)e_W$ modulo $d$, and explain why this needs $d \mid p - 1$. *Hint:* $J - J/p = (J/p)(p - 1)$.
8. In the case $v^* = 0$ of the proof of Theorem 9.120.5, let $b > 1$. Show that only finitely many $k$ have $b + e_k < 0$. *Hint:* $b + e_k < 0$ means $\varepsilon^{k+1} > b - 1$.

### What this section does not prove

1. It does not prove (SEP) on cell 2. So it does not close the case $\tau = 2$ of T5-HR (Theorem 9.99.7), and it does not prove Target T5 or $\mathrm{Res}(p, 4)$ (Conjecture 2.2.2).
2. It does not decide whether an infinite peeling exists inside (N1), for any $p$. Example 9.120.9 compares supports only.
3. It does not treat separated forms of additive degree at least $p^2$, forms that are not additive, or classes with no separated form.
4. It does not decide whether a t-coordinate exists in a homogeneous frame, at $D = 0$ or at $D < 0$, and it does not treat partners or frame coordinates that are not homogeneous.
5. It does not treat the case $D = \infty$ outside Setting H, or the twisted classes with $q = p^a$, $a \ge 2$.
6. It does not give a step that is not HR.
7. It does not rewrite Section 9.116. It adds one cross-reference after the list "What stays open" there, and Remark 9.120.11 extends the list of Lemma 9.116.52 without a change to its text.
8. It does not formalize any statement in Lean.

### The next step

Three tasks come first. The first is to test the coefficients in Example 9.120.9, at $p = 2$ inside (N1). This is a finite computation in linear algebra on the first terms of $R_H(U\sigma)$ and $R_H(a_2t_2)$, and it decides whether an infinite peeling can start there. The second is to extend Theorem 9.120.5 to $E = a_2t_2 + \sum_{k \ge 1}c_kt_2^{p^k}$ with odd $c_k$. For $p$ odd Lemma 9.120.3 (a) still works, because the limit points of $E$ lie in $\Gamma + 1/2$. For $p = 2$ the coefficients of $R_H(c_kt_2^{2^k})$ and of $V$ must be compared. The third is to find a replacement of Lemma 9.120.2 for $D = P(t_1)$ with $P \in K_0[T]$, that is, a description of $R_H(D)$ by the Frobenius strata of $P$.

### Status

- All the numbered results of this section are new in this handbook. They are results of this project from the sep2d research notes, checked by the referee report on them. The report found no false claim. Status: proved here, relative to the results named in each status line.
- The repairs of the referee report, which we apply: the inputs of the notes are replaced by the statements of Section 9.116 (Propositions 9.116.12, 9.116.34, 9.116.43 and 9.116.46, Definition 9.116.32, Lemmas 9.116.27, 9.116.33, 9.116.42 and 9.116.47, Corollary 9.116.35 and Theorem 9.116.49); the step of Theorem 9.28.51 lies in the family only for $p = 2$, and its HR comes from Theorem 9.28.51, part 2, through Proposition 9.28.17 (Corollary 9.120.7); the conclusion for $p$ odd covers HR and the peeling outside (N1) only (Corollary 9.120.8); the shared points of Example 9.120.9 are the reductions $(\alpha + \zeta_i)/2^{f_i}$; the frame line of Q-EG is the equivalence of Corollary 9.120.13 and does not decide existence; the case $D = \infty$ goes through Theorem 9.116.53 (Proposition 9.120.14); the transfer of Theorem 9.52.4 and Corollary 9.52.5 goes through Lemma 9.116.52 (Remark 9.120.11), with the frame names of Proposition 9.116.55; the status line of Theorem 9.120.5 is that of Theorem 9.116.49.
- Relativity. Theorem 9.120.5, part 2, and Corollaries 9.120.7 and 9.120.8 are relative to Corollary 9.28.30, through Proposition 9.116.12, part 4. Corollary 9.120.7, parts 3 and 4, also cite Theorems 9.28.23 and 9.28.51 with their status. Remark 9.120.11 and Proposition 9.120.12 are relative to Theorem 9.49.6, part 1. Corollary 9.120.13 adds Corollary 9.68.2. Proposition 9.120.14 is relative to Theorem 4.2.5, so to [Kuh10], to Proposition 4.5.12 and to Theorem 9.49.6, part 1.
- Elementary results, with no outside input: Lemmas 9.120.1 to 9.120.4, Theorem 9.120.5, part 1, given Propositions 9.116.12 and 9.116.34, Example 9.120.9, and Remark 9.120.10, parts 1 and 2. Remark 9.120.10, part 3, is a heuristic and is not used.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No proof uses Theorem 4.1.2.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

Section 9.116 separated the two sides of the additive class by their limit points, and this works only when the parity of $p$ puts them in different cosets of $\Gamma$. Here the $t_1$ side is split once more, along the $p$-basis $x$ of $K_0$. The odd part has its support outside $p\Gamma$, so $R_H$ does not move it, and its points can be compared exactly with the points of the other parts. The comparison uses two facts about $\mathbb{Z}[\sqrt2]$: the fundamental unit $\varepsilon$ has norm $-1$, so no power of it is a power of $p$, and its square is $1$ modulo $2$. The even part is the part that Lemma 9.116.27 controls, and outside (N1) its values are bounded from below. At the frame supremum zero the peeling of Theorem 9.52.4 is a sequence of monomial steps, and the projections of Lemma 9.116.39 commute with $p$-th powers when $d$ divides $p - 1$. So the peeling keeps the grading, as at $D < 0$ in Proposition 9.116.55.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 4.2.5, in Proposition 9.120.14, by way of Theorem 9.116.53.

Cross-references: Section 2.2 (Conjecture 2.2.2), Section 4.2 (Theorem 4.2.5), Section 4.4 (Proposition 4.4.5), Section 4.5 (Proposition 4.5.12), Section 9.26 (Definition 9.26.17, Lemmas 9.26.10 and 9.26.12, Propositions 9.26.6 and 9.26.18), Section 9.28 (Lemmas 9.28.1, 9.28.2 and 9.28.22, Proposition 9.28.17, Theorems 9.28.23, 9.28.27 and 9.28.51, Example 9.28.24, Corollaries 9.28.25 and 9.28.30), Section 9.32 (Proposition 9.32.3), Section 9.42 (Proposition 9.42.1), Section 9.49 (Theorem 9.49.6), Section 9.52 (Theorem 9.52.4, Corollary 9.52.5, Question 9.52.23), Section 9.68 (Theorem 9.68.1, Corollary 9.68.2), Section 9.99 (Theorem 9.99.7), Section 9.116 (Lemmas 9.116.6, 9.116.18, 9.116.27, 9.116.33, 9.116.39, 9.116.42, 9.116.47 and 9.116.52, Definition 9.116.32, Propositions 9.116.12, 9.116.19, 9.116.34, 9.116.40, 9.116.43, 9.116.46 and 9.116.55, Theorems 9.116.15, 9.116.49, 9.116.51 and 9.116.53, Corollary 9.116.54, Remark 9.116.50, Questions 9.116.23 and 9.116.41).
