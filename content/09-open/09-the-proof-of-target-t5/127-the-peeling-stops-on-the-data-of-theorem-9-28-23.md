---
title: "The peeling stops on the data of Theorem 9.28.23"
nodes: []
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## The peeling stops on the data of Theorem 9.28.23

Section 9.120 proved HR for the additive class $r_1t_1^p + r_2t_2^p$ on the data of Theorem 9.28.23, for every prime $p$. Two questions stayed open there. The first is item 1 of its list "What stays open": inside the region (N1), can the peeling of Proposition 9.116.12 be infinite? The second is the additive part of item 2: what happens for additive forms of higher degree, such as a term $t_2^4$ or a term $t_1^8$ at $p = 2$? This section answers both questions on the data of Theorem 9.28.23. For every prime $p$ and for every class $f_1(t_1) + f_2(t_2) + c$ with $f_1, f_2$ additive of any degree and $c \in K_0$, the peeling stops. Every defect step in such a class is HR in the form (b) of Theorem 9.28.27, satisfies (a), and has (Alt1') for some presentation. This section does not prove (SEP) on cell 2.

The argument has two new parts. The first is a criterion for the peeling in all of Setting H. On the $t_1$ side, stage $n$ of the peeling is reached exactly when the $n$-th point of $R_H(D)$ lies below $p\operatorname{dist}(h_D, N_1)$, where $D - \wp(h_D) = R_H(D)$. So the peeling depends on two series and two numbers. The second is an exact value of this distance: if the even root $A$ of the coefficient of $t_1$ has $\nu(A) < 1$, the distance is $\nu(A) - 1$. Against this upper bound we play a lower bound for the limit $v^*$, which comes from the even part. The two bounds leave one case, $\nu(A) = 1$ and $v^* = 0$. In that case the points $-\varepsilon^n$ of $R_H(D)$ must all be matched on the $t_2$ side. This gives an equation $-p^f\varepsilon^n = \alpha + p^k\zeta_i$ for all large $n$, and the irrationality of $\log_p(1 + \sqrt2)$ excludes it.

We prove these things.

- Reduced forms and arithmetic (Lemmas 9.127.1 to 9.127.5). Every additive class has a separated form with odd higher coefficients. A coset criterion modulo $2^k\Gamma$, an S-unit equation in powers of $2$ and of $\varepsilon$, and the irrationality of $\log_p(1 + \sqrt2)$ hold in $\Gamma = \mathbb{Z}[\sqrt2]$.
- The peeling criterion (Theorem 9.127.6). In all of Setting H, the peeling is decided by $R_H(D)$, $R_H(E)$ and the two distances $\delta_D$ and $\delta_E$.
- The $t_1$ side (Lemmas 9.127.8 and 9.127.9). The split of Lemma 9.120.2 holds in every additive degree, and $\delta_D = \nu(A) - 1$ when $\nu(A) < 1$ (Lemma Q).
- The odd part (Lemma 9.127.11, Corollary 9.127.12). In every degree, and also for terms $t_2^{2^k}$ at $p = 2$, the odd part feeds only finitely many points below $v^*$.
- The main theorem (Theorems 9.127.14 to 9.127.16). An infinite peeling forces a resonance, and the resonance never holds. So the peeling stops, and every defect step in an additive class is HR.
- The region (N1') (Proposition 9.127.19). Proposition 9.116.46 holds in every additive degree, with the explicit partner $t_2$.
- The case $p = 2$ with the $\zeta_i$ of Example 9.120.9 (Theorem 9.127.21, Proposition 9.127.22, Examples 9.127.23 and 9.127.24). A second proof by the S-unit equation, the coefficient pattern of the resonant configuration, and two worked examples.

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.

### Setting

We keep the Setting of Section 9.116, with its words: HR, presentation, first level $E_a = h(k(x, a))$, $\wp$, $[g]_B$, trivial, ramified, defect class, $\mathrm{Gen}(N_2)$ and the conditions (a), (b) of Theorem 9.28.27. We use the reduced odd part $R_H$ of Definition 9.116.32, and the facts (R1), (R2) and (R3) of the Setting of Section 9.120. In particular, (R1) says that a point $z$ of $\operatorname{supp}R_H(h)$ is negative, lies outside $p\Gamma$, and is $p^{-f}\eta$ for some $f \ge 0$ and some $\eta \in \operatorname{supp}h$ with $\eta < 0$.

The data. Parts A and B do not use special data. From Part C on we take the data of Theorem 9.28.23. So $p$ is any prime, $k$ is any algebraically closed field of characteristic $p$, $m = 2$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, and we work in Setting H with $H = k((x^\Gamma))$. The element $t_1 = \wp(\sigma)$ is that of Proposition 4.4.5, and $\lambda_1 = -p$. As in Section 9.120,
$$\sigma = \sum_{j \ge 0}x^{e_j}, \qquad e_j = -1 - \varepsilon^{j+1}, \qquad \varepsilon = \sqrt2 - 1.$$
The $e_j$ increase strictly to $-1$, and $e_0 = -\sqrt2$ is the least of them.

Admissible data. We call $\zeta_i$ and $t_2$ *admissible* if they are as in Theorem 9.28.23. That is: the $\zeta_i$ lie in $\Gamma$, $0 = \zeta_1 < \zeta_2 < \dots$, and the limit is $1/2$; and $t_2 = t_\kappa = \sum_i\kappa_ix^{\zeta_i}$ with $\kappa \in (k_0^\times)^{\mathbb{N}}$ such that $t_\kappa$ has the properties (E) of Lemma 9.28.22. Part 2 of that lemma gives such a $\kappa$ for each such sequence $(\zeta_i)$. We put $N_1 = h(k(x, t_1))$, $E_2 = h(k(x, t_2))$ and $N_2 = h(k(x, t_1, t_2))$. By "the data of Theorem 9.28.23" we mean the data $(x, t_1, t_2)$, for any $p$, any $k$ and any admissible $\zeta_i$ and $t_2$. We do not mean the single class $t_1 + \kappa_0t_2^p$ of that theorem. Of $t_2$ the proofs use only $\operatorname{supp}t_2 = \{\zeta_i\}$ and the properties (E). So every result of this section also holds for any $\kappa \in (k^\times)^{\mathbb{N}}$ such that $t_\kappa$ has the properties (E).

Even and odd. As in Section 9.120, each $c \in K_0$ has a unique form $c = \sum_{e \in \mathcal{E}}x^ec_e^p$ with $c_e \in K_0$. The element $c_0$ is the *even root* of $c$, and $c$ is *odd* if $c_0 = 0$. The map $c \mapsto c_0$ is additive, so sums and differences of odd elements are odd. The support of an odd element lies in $\Gamma \setminus p\Gamma$.

Distances. For $h \in H$ and a field $B \subseteq H$ we put $\operatorname{dist}(h, B) = \sup\{\nu(h - y) : y \in B\}$, a real number or $\infty$.

### Part A. Reduced forms and the arithmetic of $\Gamma$

An *additive polynomial* is a polynomial $f(T) = \sum_{l=0}^{L}b_lT^{p^l}$ with $b_l \in K_0$.

**Lemma 9.127.1 (reduced additive forms).** Work in the Setting of Section 9.116. Let $f(T) = \sum_{l=0}^{L}b_lT^{p^l}$ be additive. Let $t = t_1$ and $B = N_1$, or $t = t_2$ and $B = E_2$. Then $f(t)$ is congruent modulo $\wp(B)$ to an element $at + \sum_{l=1}^{L}r_lt^{p^l}$ with $a \in K_0$ and every $r_l$ odd.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* If every $b_l$ with $l \ge 1$ is odd, there is nothing to prove. Otherwise let $l \ge 1$ be the largest index such that $b_l$ is not odd. Write $b_l = \beta^p + b'_l$, where $\beta \in K_0$ is the even root of $b_l$ and $b'_l$ is odd. The element $y = \beta t^{p^{l-1}}$ lies in $B$, and $\wp(y) = \beta^pt^{p^l} - \beta t^{p^{l-1}}$. So
$$b_lt^{p^l} \equiv b'_lt^{p^l} + \beta t^{p^{l-1}} \pmod{\wp(B)}.$$
This change makes the coefficient at the index $l$ odd, and it changes only the coefficient at the index $l - 1$. So the largest index with a coefficient that is not odd goes down. After at most $L$ such steps, every coefficient at an index $l \ge 1$ is odd. $\square$

Reduced forms. Let $f_1, f_2$ be additive, let $c \in K_0$, and put $g = f_1(t_1) + f_2(t_2) + c$. By Lemma 9.127.1 there are $D \in N_1$ and $E \in E_2$ with $g - (D + E) \in \wp(N_1) + \wp(E_2) \subseteq \wp(N_2)$ and
$$D = a_1t_1 + \sum_{l=1}^{L}r_lt_1^{p^l}, \qquad E = a_2t_2 + \sum_{k=1}^{K}d_kt_2^{p^k} + c,$$
where $a_1, a_2, r_l, d_k \in K_0$ and every $r_l$ and every $d_k$ is odd. We call $D + E$ a *reduced separated form* of $g$, and we put $d_0 = a_2$. The classes $[D]_{N_1}$ and $[E]_{E_2}$ are those of $f_1(t_1)$ and $f_2(t_2) + c$. The peeling of Proposition 9.116.12 depends on $D$ and $E$ only through the classes $[D - P]_{N_1}$ and $[E + P]_{E_2}$ with $P \in K_0$. So the reduction does not change the peeling. The family of Section 9.120 is the case $L \le 1$, $K \le 1$ and $c = 0$, and then $r_1$ and $d_1$ are the elements $r'_1$ and $r'_2$ there. For a reduced form we put
$$A = \text{the even root of } a_1, \qquad A' = a_1 - A^p, \qquad U = A - a_1,$$
and $a = \nu(A)$ when $A \ne 0$, and $b_0 = \nu(U)$ when $U \ne 0$. The element $A'$ is odd. Since $t_2^{p^k} = \sum_i\kappa_i^{p^k}x^{p^k\zeta_i}$, we have
$$\operatorname{supp}E \subseteq \operatorname{supp}c \cup \bigcup_{k=0}^{K}\big(\operatorname{supp}d_k + p^k\{\zeta_i\}\big).$$

The rest of Part A is arithmetic in $\Gamma = \mathbb{Z}[\sqrt2]$. Here $2^k\Gamma$ is an ideal, and $u + v\sqrt2 \in 2^k\Gamma$ if and only if $2^k$ divides $u$ and $v$. The conjugation $\tau(\sqrt2) = -\sqrt2$ is a ring automorphism of $\Gamma$, and $\tau(\varepsilon) = -1 - \sqrt2 = -\varepsilon^{-1}$. The norm $N(y) = y\tau(y)$ is multiplicative. A unit has the norm $\pm1$, and an element of $p\Gamma$ has a norm that $p^2$ divides. So no unit of $\Gamma$ lies in $p\Gamma$.

**Lemma 9.127.2 (powers of $\varepsilon$ modulo $2$).** Let $n \in \mathbb{Z}$.
1. $\varepsilon^n \equiv 1$ modulo $2\Gamma$ if $n$ is even, and $\varepsilon^n \equiv 1 + \sqrt2$ modulo $2\Gamma$ if $n$ is odd.
2. Let $h, h' \ge 0$ and $n, n' \in \mathbb{Z}$ with $p^h\varepsilon^n = p^{h'}\varepsilon^{n'}$. Then $h = h'$ and $n = n'$.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* (1) We have $\varepsilon = -1 + \sqrt2 \equiv 1 + \sqrt2$ and $\varepsilon^{-1} = \varepsilon + 2 \equiv \varepsilon$ modulo $2\Gamma$, and $\varepsilon^2 \equiv 1$ by Lemma 9.120.1, part 5. Since $2\Gamma$ is an ideal, $\varepsilon^n \equiv \varepsilon^{n'}$ when $n - n'$ is even.

(2) We have $\varepsilon^{n - n'} = p^{h' - h}$. If $h' > h$, this contradicts Lemma 9.120.1, part 1. If $h > h'$, then $\varepsilon^{n' - n} = p^{h - h'}$, which contradicts the same part. So $h = h'$ and $\varepsilon^{n - n'} = 1$. Since $0 < \varepsilon < 1$, $n = n'$. $\square$

**Lemma 9.127.3 (the coset criterion).** Let $k \ge 1$, $r \ge 0$ and $n \ge 0$ be integers, and put $y = 2^{k-1} - 2^r\varepsilon^n$. Then $y \in 2^k\Gamma$ if and only if $r = k - 1$ and $n$ is even.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* Let $r < k - 1$. Then $y = 2^r(2^{k-1-r} - \varepsilon^n)$, and the bracket is $-\varepsilon^n$ modulo $2\Gamma$. The bracket is not in $2\Gamma$, because otherwise the unit $\varepsilon^n$ lies in $2\Gamma$. So $y \notin 2^{r+1}\Gamma$, and $2^k\Gamma \subseteq 2^{r+1}\Gamma$. Let $r > k - 1$. Then $y = 2^{k-1}(1 - 2^{r-k+1}\varepsilon^n)$, and the bracket is $1$ modulo $2\Gamma$. So $y \notin 2^k\Gamma$. Let $r = k - 1$. Then $y = 2^{k-1}(1 - \varepsilon^n)$, and $y \in 2^k\Gamma$ if and only if $1 - \varepsilon^n \in 2\Gamma$. By Lemma 9.127.2, part 1, this holds for $n$ even, and it fails for $n$ odd, because then $1 - \varepsilon^n \equiv -\sqrt2 \notin 2\Gamma$. $\square$

**Lemma 9.127.4 (an S-unit equation).** Fix an integer $G \ge 0$ and $y \in \Gamma$. Consider the equation
$$2^F\varepsilon^a - 2^G\varepsilon^b = y$$
in integers $F, a, b \ge 0$.
1. If $y = 0$, the solutions are exactly the triples with $F = G$ and $a = b$.
2. If $y \ne 0$, there are only finitely many solutions.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* (1) This is Lemma 9.127.2, part 2, with $p = 2$.

(2) Assume that there are infinitely many solutions. For a fixed $b$, the element $2^F\varepsilon^a = y + 2^G\varepsilon^b$ is fixed, so $(F, a)$ is fixed by Lemma 9.127.2, part 2. So infinitely many values of $b$ occur, and we take a sequence of solutions with $b \to \infty$. Then $2^G\varepsilon^b \to 0$, so $2^F\varepsilon^a \to y$. Since $2^F\varepsilon^a > 0$ and $y \ne 0$, we get $y > 0$.

Assume that $a$ is bounded on a subsequence, and pass to a subsequence with one value of $a$. Then $2^F \to y\varepsilon^{-a} > 0$, so $F$ is bounded, and on a further subsequence $F$ is constant. Then $2^G\varepsilon^b = 2^F\varepsilon^a - y$ is constant, against $b \to \infty$. So $a \to \infty$.

Apply $\tau$ to the equation, and multiply by $(-1)^a\varepsilon^{2a}$. Since $\tau(\varepsilon^a) = (-1)^a\varepsilon^{-a}$, this gives
$$2^F\varepsilon^a = (-1)^a\tau(y)\varepsilon^{2a} + (-1)^{a+b}2^G\varepsilon^{2a-b}.$$
The left side tends to $y$, and the first term on the right tends to $0$. So $(-1)^{a+b}2^G\varepsilon^{2a-b} \to y > 0$. Only finitely many $m \in \mathbb{Z}$ have $\varepsilon^m$ in the interval $[y2^{-G}/2, 2y2^{-G}]$, and $m \mapsto \varepsilon^m$ is injective. So $2a - b$ is eventually a constant $n_0$, the sign is eventually $+$, and $y = 2^G\varepsilon^{n_0}$. Put $m = a - n_0$. Then $b - n_0 = 2m$ and $m \to \infty$. The equation becomes $2^F\varepsilon^{n_0+m} = 2^G\varepsilon^{n_0}(1 + \varepsilon^{2m})$, that is,
$$2^{F-G} = \varepsilon^m + \varepsilon^{-m}.$$
Let $m$ be even, and write $\varepsilon^m = u + v\sqrt2$. Then $\tau(\varepsilon^m) = \varepsilon^{-m}$, so the right side is $2u$, and $u$ is odd by Lemma 9.127.2, part 1. Since $2u > 0$ is an even integer, $F - G \ge 1$ and $2^{F-G-1} = u$ is odd, so $u = 1$. Then $\varepsilon^m + \varepsilon^{-m} = 2$, which forces $\varepsilon^m = 1$ and $m = 0$. Let $m$ be odd. Then $\tau(\varepsilon^m) = -\varepsilon^{-m}$, so the right side is $\varepsilon^m - \tau(\varepsilon^m) = 2v\sqrt2$. If $v = 0$, the unit $\varepsilon^m$ lies in $\mathbb{Z}$, so $\varepsilon^m = 1$ and $m = 0$, which is not odd. So $v \ne 0$, and $2v\sqrt2$ is irrational, but $2^{F-G}$ is rational. Both cases contradict $m \to \infty$. $\square$

**Lemma 9.127.5 (density).** Put $\Lambda = \log(1 + \sqrt2)/\log p$.
1. $\Lambda$ is irrational.
2. Let $\beta$ be an irrational real number and let $N \ge 0$. Then the sets $\{n\beta \bmod 1 : n \ge N\}$ and $\{n\beta \bmod 1 : n \ge N, n \text{ odd}\}$ are dense in $\mathbb{R}/\mathbb{Z}$.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* (1) We have $\Lambda > 0$. If $\Lambda = s/t$ with integers $s, t \ge 1$, then $(1 + \sqrt2)^t = p^s$, that is, $\varepsilon^{-t} = p^s$. This contradicts Lemma 9.120.1, part 1.

(2) Let $0 < \delta < 1$, and let $M > 1/\delta$ be an integer. Among the $M + 1$ points $2j\beta \bmod 1$, $0 \le j \le M$, two have a distance less than $\delta$ in $\mathbb{R}/\mathbb{Z}$. So there is an integer $q \ge 1$ such that the distance $\eta$ from $2q\beta$ to $\mathbb{Z}$ is less than $\delta$. Since $\beta$ is irrational, $\eta > 0$. Fix $n_0 \ge N$, odd if we want odd $n$. The points $(n_0 + 2qj)\beta \bmod 1$, $j \ge 0$, move around $\mathbb{R}/\mathbb{Z}$ by steps of length $\eta < \delta$ in one direction. So they meet every arc of length $\delta$. Each $n_0 + 2qj$ is at least $N$ and has the parity of $n_0$. $\square$

### Part B. The peeling criterion in Setting H

In Part B we work in Setting H with arbitrary $D \in N_1$ and $E \in E_2$. Part B does not use the data of Theorem 9.28.23. In Setting H the fields $N_1$ and $E_2$ lie in $H$ (proof of Proposition 9.116.34).

By Lemma 9.116.33, part 1, there is $h_D \in H$ with $D - \wp(h_D) = R_H(D)$. Two such elements differ by an element of $\mathbb{F}_p \subseteq N_1$. So the number
$$\delta_D = \operatorname{dist}(h_D, N_1)$$
does not depend on the choice. We define $h_E$ and $\delta_E = \operatorname{dist}(h_E, E_2)$ in the same way.

We say that the peeling of Proposition 9.116.12 *reaches stage $n$* if $P_n$ is defined and the classes $[D - P_n]_{N_1}$ and $[E + P_n]_{E_2}$ are both ramified. Stage $0$, with $P_0 = 0$, is the hypothesis of that proposition. The peeling *stops* if some stage is not reached.

**Theorem 9.127.6 (the peeling criterion).** Work in Setting H. Let $D \in N_1$ and $E \in E_2$. Let $P$ be a finite sum of terms $cx^v$ with $c \in k$, $v < 0$ and $v \notin p\Gamma$.
1. Assume $R_H(D) \ne P$, and put $u_0 = \min\operatorname{supp}(R_H(D) - P)$. Then $[D - P]_{N_1}$ is ramified if and only if $u_0 < p\delta_D$. In that case its supremum is $u_0$. Otherwise $[D - P]_{N_1}$ is a defect class.
2. Assume $R_H(E) \ne -P$, and put $u'_0 = \min\operatorname{supp}(R_H(E) + P)$. Then $[E + P]_{E_2}$ is ramified if and only if $u'_0 < p\delta_E$, with the supremum $u'_0$. Otherwise it is a defect class.
3. Let $t_2$ be a t-element over $N_1$, and let $\wp(\theta) = D + E$ be a defect step over $N_2$ with $[D]_{N_1}$ and $[E]_{E_2}$ ramified. Put $\rho_D = R_H(D)$ and $\rho_E = -R_H(E)$, and let $u_0 < u_1 < \dots$ be the support of $\rho_D$ in increasing order. If the peeling reaches stage $n$, then $P_n$ is the sum of the first $n$ terms of $\rho_D$ and also the sum of the first $n$ terms of $\rho_E$, and $v_n = u_n$. Stage $n + 1$ is reached if and only if $u_{n+1}$ exists, $u_{n+1} < p\delta_D$, $\rho_E \ne P_{n+1}$ and $\min\operatorname{supp}(\rho_E - P_{n+1}) < p\delta_E$. In particular, an infinite peeling has $v^* \le p\min(\delta_D, \delta_E)$.
4. In the situation of part 3, the peeling never stops if and only if $\rho_D$ and $\rho_E$ have infinite support, the first $n$ terms of $\rho_D$ and of $\rho_E$ agree for every $n$, and every exponent $u_n$ satisfies $u_n < p\delta_D$ and $u_n < p\delta_E$.

Status: proved here. Parts 1 and 2 are elementary, with Lemmas 9.28.1 and 9.116.33, and need no t-element. Parts 3 and 4 add Proposition 9.116.12, parts 1 to 3, which need the t-element only to have the peeling.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.116.33, parts 2 and 4, $R_H(D - P) = R_H(D) - P$, and $D - P - \wp(h_D) = R_H(D) - P$. The class $[D - P]_{N_1}$ is the set of the elements
$$D - P - \wp(y) = (R_H(D) - P) + \wp(z), \qquad z = h_D - y,\ y \in N_1.$$
The support of $R_H(D) - P$ consists of negative points outside $p\Gamma$ (Definition 9.116.32). So $\nu(R_H(D) - P) = u_0 < 0$ and $u_0 \notin p\Gamma$. The field $H$ contains $K_0$ and has the value group $\Gamma$. So Lemma 9.28.1, part 4, over $H$ gives $\nu(\wp(z)) = p\nu(z)$ if $\nu(z) < 0$, and $\nu(\wp(z)) \ge 0$ otherwise.
- Assume that some $z = h_D - y$ has $\nu(z) > u_0/p$. Then $\nu(\wp(z)) > u_0$, so the element $(R_H(D) - P) + \wp(z)$ of the class has the value $u_0$, which is negative and not in $p\Gamma$. By Lemma 9.28.1, part 2, no element of the class has a larger value. So the supremum $u_0$ is attained, and the class is ramified (Lemma 9.28.1, part 3).
- Assume that every $z = h_D - y$ has $\nu(z) \le u_0/p$. Since $\nu(z) \in \Gamma$ and $u_0/p \notin \Gamma$, we get $\nu(z) < u_0/p < 0$. So $\nu(\wp(z)) = p\nu(z) < u_0$, and each element of the class has the value $p\nu(z)$, which lies in $p\Gamma$. No element is $0$, so the class is not trivial. No element has a value outside $p\Gamma$, so the class is not ramified (Lemma 9.28.1, part 3). So it is a defect class.

Some $y \in N_1$ has $\nu(h_D - y) > u_0/p$ if and only if $\delta_D > u_0/p$, by the definition of a supremum. This is $u_0 < p\delta_D$.

(2) The same proof, with $E + P - \wp(h_E) = R_H(E) + P$ and $y \in E_2$.

(3) Let the peeling reach stage $n$. Let $D_n \in [D - P_n]_{N_1}$ attain the supremum $v_n$ (Lemma 9.28.1, part 3). By Proposition 9.116.12, part 2, the coefficient of $D_n$ at $x^{v_n}$, which is the residue of $D_n/x^{v_n}$, is $c_n$. Since $D_n \equiv D - P_n$ modulo $\wp(N_1) \subseteq \wp(H)$, Lemma 9.116.33, parts 2 and 4, gives $R_H(D_n) = \rho_D - P_n$. By Lemma 9.116.33, part 3, this series has the least exponent $\nu(D_n) = v_n$, with the coefficient $c_n$. Since $P_{n+1} = P_n + c_nx^{v_n}$ and $P_0 = 0$, induction on $n$ shows that $P_n$ is the sum of the first $n$ terms of $\rho_D$ and that $v_n = u_n$. On the $E$ side, let $E_n \in [E + P_n]_{E_2}$ attain $v_n$. Its coefficient at $x^{v_n}$ is $-c_n$, because $\nu(D_n + E_n) > v_n$ (Proposition 9.116.12, part 1). So $R_H(E_n) = R_H(E) + P_n = -(\rho_E - P_n)$ has the least term $-c_nx^{v_n}$, and the same induction shows that $P_n$ is the sum of the first $n$ terms of $\rho_E$.

By Proposition 9.116.12, part 3, stage $n + 1$ is reached if and only if $[D - P_{n+1}]_{N_1}$ and $[E + P_{n+1}]_{E_2}$ are both ramified. If $\rho_D = P_{n+1}$, then $D - P_{n+1} \in \wp(H)$ by Lemma 9.116.33, part 2. Then each element of its class over $N_1$ is some $\wp(z)$ with $z \in H$, and its value lies in $p\Gamma$ or is not negative (Lemma 9.28.1, part 4). So the class is not ramified. If $\rho_D \ne P_{n+1}$, then $\min\operatorname{supp}(\rho_D - P_{n+1}) = u_{n+1}$, and part 1 applies. The $E$ side is the same, with part 2. This gives the criterion. For an infinite peeling every $v_n = u_n$ is less than $p\delta_D$ and less than $p\delta_E$, so $v^* = \sup_nv_n \le p\min(\delta_D, \delta_E)$.

(4) If the peeling never stops, part 3 gives the stated properties for every $n$. Conversely, assume the properties. Stage $0$ is reached by hypothesis. If stage $n$ is reached, then $P_{n+1}$ is the sum of the first $n + 1$ terms of both series, so $\min\operatorname{supp}(\rho_E - P_{n+1}) = u_{n+1}$, and part 3 shows that stage $n + 1$ is reached. $\square$

**Remark 9.127.7 (two data per side).** Theorem 9.127.6 turns the peeling into two data per side: the series $R_H(D)$ and the number $\delta_D$, and the series $R_H(E)$ and the number $\delta_E$. Section 9.120 controlled the series only. The new input below is an upper bound for $v^*$ from $\delta_D$ (Lemma 9.127.9), played against a lower bound for $v^*$ from the even part of $R_H(D)$ (Step 2 of the proof of Theorem 9.127.14).

Status: a reading of Theorem 9.127.6.

### Part C. The $t_1$ side in every degree

From here to the end of Part G we take the data of Theorem 9.28.23, and $D$ and $E$ are reduced as in Part A.

**Lemma 9.127.8 (the split in every degree).** Put $C_1 = A' - r_1$, $C_l = r_{l-1} - r_l$ for $2 \le l \le L$, and $C_{L+1} = r_L$. For $L = 0$ put $C_1 = A'$. Put $V = \sum_{l=1}^{L+1}C_l\sigma^{p^l}$.
1. $D - \wp(A\sigma) = U\sigma + V$ in $H$.
2. Every $C_l$ is odd, and $\operatorname{supp}V \subseteq \Gamma \setminus p\Gamma$.
3. $R_H(D) = R_H(U\sigma) + V_{<0}$, where $V_{<0}$ is the sum of the terms of $V$ at negative exponents.
4. $r_l = \sum_{l' > l}C_{l'}$ for $1 \le l \le L$, and $A' = \sum_{l \ge 1}C_l$.

Status: proved here. It is elementary, with Lemmas 9.116.33 and 9.116.42.

This statement is not in Lean.

*Proof.* (1) Since $t_1^{p^l} = \sigma^{p^{l+1}} - \sigma^{p^l}$,
$$D = -a_1\sigma + (a_1 - r_1)\sigma^p + \sum_{l=2}^{L}(r_{l-1} - r_l)\sigma^{p^l} + r_L\sigma^{p^{L+1}},$$
with $r_1 = 0$ if $L = 0$. Also $\wp(A\sigma) = A^p\sigma^p - A\sigma$ and $a_1 - A^p = A'$. Subtract.

(2) $A'$ and the $r_l$ are odd, so the $C_l$ are odd. For an odd $C = \sum_{e \ne 0}x^eC_e^p$ and $l \ge 1$ we have $C\sigma^{p^l} = \sum_{e \ne 0}x^e(C_e\sigma^{p^{l-1}})^p$. The support of each term lies in $\nu(x^e) + p\Gamma$, which does not meet $p\Gamma$ for $e \ne 0$ (Lemma 9.116.42, part 1).

(3) By part 1 and Lemma 9.116.33, parts 2 and 4, $R_H(D) = R_H(U\sigma) + R_H(V)$. By part 2 and (R2), $R_H(V) = V_{<0}$.

(4) The sums telescope. $\square$

The decomposition $a_1 = A^p + A'$ is direct. So $a_1 = 0$ if and only if $A = A' = 0$, and then $U = 0$.

**Lemma 9.127.9 (Lemma Q: the distance of $h_D$).** Assume $A \ne 0$ and $a = \nu(A) < 1$. Assume also that $U = 0$ or $b_0 = \nu(U) > p(a - 1) + 1$. Then $\delta_D = a - 1$, and the supremum is not attained.

Status: proved here, relative to Lemma 9.28.14.

This statement is not in Lean.

*Proof.* Put $\Phi = U\sigma + V$. By Lemma 9.127.8, part 1, $D = \wp(A\sigma) + \Phi$, and $R_H(\Phi) = R_H(D)$. We build $h_\Phi$ with $\Phi - \wp(h_\Phi) = R_H(\Phi)$ as in the proof of Lemma 9.116.33, part 1. Write $\Phi = \Phi_+ + \varphi_0 + \Phi_-$ with $\Phi_+$ supported in $(0, \infty)$ and $\Phi_-$ in $(-\infty, 0)$. By Lemma 9.28.1, part 1, over $H$, there is $z_+ \in H$ with $\wp(z_+) = \Phi_+$. By Lemma 9.28.1, part 4, $\nu(z_+) \ge 0$. If $\nu(z_+) = 0$, the residue of $z_+$ is a root of $X^p - X$, so it lies in $\mathbb{F}_p$, and we subtract it. So we take $\nu(z_+) > 0$. Take $b'_0 \in k$ with $\wp(b'_0) = \varphi_0$. Let
$$c_{\rm tel} = \sum_\gamma\sum_{i=1}^{e(\gamma)}\varphi_\gamma^{p^{-i}}x^{p^{-i}\gamma},$$
where $\gamma$ runs over the points of $\operatorname{supp}\Phi$ with $\gamma < 0$ and $\gamma \in p\Gamma$, $\varphi_\gamma$ is the coefficient of $\Phi$ at $\gamma$, and $\gamma = p^{e(\gamma)}\gamma'$ with $\gamma' \notin p\Gamma$. The proof of Lemma 9.116.33, part 1, shows that this family is summable and that $h_\Phi = z_+ + b'_0 + c_{\rm tel}$ satisfies $\Phi - \wp(h_\Phi) = R_H(\Phi)$. Then $D - \wp(A\sigma + h_\Phi) = R_H(D)$, so we may take $h_D = A\sigma + h_\Phi$.

The low part. A term of $c_{\rm tel}$ at an exponent $p^{-i}\gamma \le a - 1$ needs $\gamma \le p^i(a - 1) \le p(a - 1)$, because $a - 1 < 0$ and $i \ge 1$. Such a $\gamma$ lies in $p\Gamma$, and $\operatorname{supp}V$ does not meet $p\Gamma$ (Lemma 9.127.8, part 2). So $\gamma \in \operatorname{supp}(U\sigma)$, and $U \ne 0$. Then $\gamma = b + e_k$ with $b \in \operatorname{supp}U$ and $k \ge 0$. From $b + e_k \le p(a - 1)$ we get
$$\varepsilon^{k+1} \ge b - 1 - p(a - 1) \ge b_0 - 1 - p(a - 1) > 0,$$
which leaves finitely many $k$, and $b \le p(a - 1) + 1 + \varepsilon$, which leaves finitely many $b$ (Lemma 9.116.47, part 1). So only finitely many terms of $c_{\rm tel}$ have an exponent at most $a - 1$. Let $h_{\rm low}$ be their sum. It is a finite sum of terms $cx^v$ with $c \in k$ and $v \in \Gamma$, so $h_{\rm low} \in K_0 \subseteq N_1$. Put $h_{\rm high} = h_\Phi - h_{\rm low}$. Its support lies in $(a - 1, \infty)$, because $\nu(z_+) > 0 > a - 1$ and $b'_0$ sits at $0$. So $\nu(h_{\rm high}) > a - 1$.

The distance. By Lemma 9.28.14, $\nu(\sigma - y') < -1$ for every $y' \in N_1$. For $y \in N_1$ we have $y/A \in N_1$ and $\nu(A\sigma - y) = a + \nu(\sigma - y/A) < a - 1$, and the supremum of these values is $a - 1$. Now
$$h_D - y = \big(A\sigma - (y - h_{\rm low})\big) + h_{\rm high},$$
with $\nu(A\sigma - (y - h_{\rm low})) < a - 1 < \nu(h_{\rm high})$. So $\nu(h_D - y) = \nu(A\sigma - (y - h_{\rm low}))$. As $y$ runs over $N_1$, so does $y - h_{\rm low}$. Hence $\delta_D = a - 1$, and it is not attained. $\square$

**Remark 9.127.10 (the case $\nu(A) = 1$).** Assume $A \ne 0$, $a = 1$, and $U = 0$ or $\nu(U) \ge 1$. Then $\delta_D = 0$, and it is not attained. Indeed, the negative points of $\operatorname{supp}\Phi$ in $p\Gamma$ lie in $\operatorname{supp}(U\sigma)$, as in the proof of Lemma 9.127.9. A point $b + e_k$ with $b = 1$ is $-\varepsilon^{k+1}$, a unit of $\Gamma$, so it is not in $p\Gamma$. A negative point $b + e_k$ with $b > 1$ needs $\varepsilon^{k+1} > b - 1 > 0$ and $b < 1 + \varepsilon$, so there are finitely many. Hence $c_{\rm tel}$ is a finite sum and lies in $K_0$, and $h_D - y = (A\sigma - (y - b'_0 - c_{\rm tel})) + z_+$ with $\nu(z_+) > 0$. The first summand has a negative value for every $y \in N_1$, and the supremum of these values is $0$ (Lemma 9.28.14). If $\nu(U) < 1$, which can happen at $a = 1$ when $\nu(A') < 1$, this argument does not apply. No result of this section uses this remark. At $a = 1$ the bound $p\delta_D = 0$ gives no information on $v^* \le 0$.

Status: proved here, relative to Lemma 9.28.14.

### Part D. The odd part in every degree

From here to the proof of Theorem 9.127.16 we fix a reduced separated form $D + E$ and a defect step $\wp(\theta') = D + E$ over $N_2$. We assume that $[D]_{N_1}$ and $[E]_{E_2}$ are both ramified, and that the peeling of Proposition 9.116.12 for $D + E$ never stops, with $v_n \uparrow v^* \le 0$. We call this the situation of Part D. By Proposition 9.116.34, $R_H(D)$ and $-R_H(E)$ agree at all exponents below $v^*$, and $R_H(D)$ has infinitely many points below $v^*$. We put
$$Z = \operatorname{supp}V \cap (-\infty, v^*),$$
and we let $J$ be the set of all $j \ge 0$ if $p$ is odd, and the set of all even $j \ge 0$ if $p = 2$.

**Lemma 9.127.11 (one sequence of odd points).** In the situation of Part D, let $1 \le l \le L + 1$ with $C_l \ne 0$, put $\gamma_0 = \nu(C_l)$, and assume $\gamma_0 < p^l$. Put $w_j = \gamma_0 + p^le_j$ for $j \ge 0$.
1. For all large $j$, $w_j \in \operatorname{supp}V$, and the coefficient of $V$ at $w_j$ is the coefficient of $C_l$ at $\gamma_0$.
2. Only finitely many $w_j$ lie in $\operatorname{supp}R_H(U\sigma)$.
3. Only finitely many $w_j$ with $j \in J$ lie in $\operatorname{supp}R_H(E)$.

Status: proved here. It is elementary, with Lemma 9.116.47.

This statement is not in Lean.

*Proof.* The $w_j$ increase strictly to $\ell = \gamma_0 - p^l$. The element $\gamma_0$ lies in the support of the odd element $C_l$, so $\gamma_0 \notin p\Gamma$, while $p^l \in p\Gamma$. So $\ell \notin p\Gamma$, $\ell \ne 0$, and $\ell < 0$ because $\gamma_0 < p^l$. Hence $|w_j| > |\ell| > 0$.

(1) All the coefficients of $\sigma^{p^{l'}} = \sum_ix^{p^{l'}e_i}$ are $1$. So the coefficient of $V$ at $w_j$ is a sum over the triples $(l', \gamma, i)$ with $\gamma \in \operatorname{supp}C_{l'}$ and $\gamma + p^{l'}e_i = w_j$. We show that for all large $j$ the only triple is $(l, \gamma_0, j)$.
- Triples with $l' = l$ and $(\gamma, i) \ne (\gamma_0, j)$. Then $\gamma \ne \gamma_0$, so $\gamma > \gamma_0$, $i < j$, and $\gamma - \gamma_0 = p^l(\varepsilon^{i+1} - \varepsilon^{j+1})$ lies in $(0, p^l\varepsilon)$. Only finitely many such $\gamma$ exist (Lemma 9.116.47, part 1). Fix one, and put $c' = (\gamma - \gamma_0)/p^l > 0$. Assume that infinitely many $j$ have a triple $(l, \gamma, i_j)$. Then $\varepsilon^{i_j+1} = c' + \varepsilon^{j+1} \to c'$, so $i_j$ is eventually a constant $i$ (Lemma 9.120.1, part 4). Then $\varepsilon^{j+1} = \varepsilon^{i+1} - c'$ for infinitely many $j$, which is false.
- Triples with $l' \ne l$. Since $e_i \ge -\sqrt2$, $\gamma = w_j - p^{l'}e_i < \gamma_0 - p^l + p^{l'}\sqrt2$. So finitely many pairs $(l', \gamma)$ occur. Fix one, and assume that infinitely many $j$ have a triple $(l', \gamma, i_j)$. Distinct $j$ give distinct $w_j$, hence distinct $i_j$, and on a subsequence $i_j \to \infty$. In the limit $\gamma - p^{l'} = \gamma_0 - p^l$. Subtract this from $\gamma + p^{l'}e_{i_j} = \gamma_0 + p^le_j$. This gives $p^{l'}\varepsilon^{i_j+1} = p^l\varepsilon^{j+1}$, which contradicts Lemma 9.127.2, part 2, because $l' \ne l$.

(2) Assume that infinitely many $w_j$ lie in $\operatorname{supp}R_H(U\sigma)$, and keep only those. By (R1), $w_j = p^{-h}(b + e_k)$ with $h \ge 0$, $b \in \operatorname{supp}U$ and $b + e_k < 0$. Then $p^h = |b + e_k|/|w_j| \le |\min\operatorname{supp}(U\sigma)|/|\ell|$, so $h$ is bounded. Also $b < -e_k \le \sqrt2$, which leaves finitely many $b$ (Lemma 9.116.47, part 1). On a subsequence $h$ and $b$ are fixed. Distinct $w_j$ give distinct $k$, so on a further subsequence $k \to \infty$. Now
$$p^h(\gamma_0 - p^l) - p^{h+l}\varepsilon^{j+1} = (b - 1) - \varepsilon^{k+1}.$$
In the limit $p^h(\gamma_0 - p^l) = b - 1$. Then $p^{h+l}\varepsilon^{j+1} = \varepsilon^{k+1}$ with $h + l \ge 1$, against Lemma 9.127.2, part 2.

(3) Assume that infinitely many $w_j$ with $j \in J$ lie in $\operatorname{supp}R_H(E)$, and keep only those. By (R1), $w_j = p^{-f}\eta$ with $f \ge 0$, $\eta \in \operatorname{supp}E$ and $\eta < 0$, and $f$ is bounded as in (2). Then $\eta \le w_j < \ell$. Only finitely many points of $\operatorname{supp}c$ lie below $\ell$ (Lemma 9.116.47, part 1), and each of them gives finitely many $w_j$, since $f$ is bounded. So infinitely many of the $\eta$ have the form $\alpha + p^k\zeta_i$ with $0 \le k \le K$ and $\alpha \in \operatorname{supp}d_k$. Since $\zeta_i \ge 0$, $\alpha \le \eta < 0$, so only finitely many $\alpha$ occur. On a subsequence $f$, $k$ and $\alpha$ are fixed. The $\eta = p^fw_j$ are distinct, so the $i$ are distinct, and on a further subsequence $i \to \infty$. Then $\eta \to \alpha + p^k/2$, and also $\eta = p^fw_j \to p^f\ell \in \Gamma$. So $\alpha + p^k/2 \in \Gamma$.
- $p$ odd. Then $p^k/2 \notin \Gamma$, because $\Gamma \cap \mathbb{Q} = \mathbb{Z}$ (Lemma 9.120.1, part 2). This is a contradiction.
- $p = 2$ and $k = 0$. Then $1/2 \in \Gamma$, which is false for the same reason.
- $p = 2$ and $k \ge 1$. Here $\alpha \in \operatorname{supp}d_k$ and $d_k$ is odd, so $\alpha \notin 2\Gamma$, and $\eta = \alpha + 2^k\zeta_i \notin 2\Gamma$. If $f \ge 1$, then $\eta = 2^fw_j \in 2\Gamma$. So $f = 0$, and $\gamma_0 + 2^le_j = \alpha + 2^k\zeta_i$. In the limit $\gamma_0 - 2^l = \alpha + 2^{k-1}$. Subtract:
  $$2^k\zeta_i = 2^{k-1} - 2^l\varepsilon^{j+1}.$$
  The left side lies in $2^k\Gamma$. By Lemma 9.127.3, $j + 1$ is even, so $j$ is odd. This contradicts $j \in J$. $\square$

**Corollary 9.127.12 (the odd part below $v^*$).** In the situation of Part D:
1. $Z \subseteq \operatorname{supp}R_H(U\sigma) \cup \operatorname{supp}R_H(E)$.
2. $\nu(C_l) > v^* + p^l$ for every $l$ with $C_l \ne 0$.
3. $Z$ is finite.

Status: proved here, from Proposition 9.116.34 and Lemma 9.127.11.

This statement is not in Lean.

*Proof.* (1) Let $z \in Z$ with $z \notin \operatorname{supp}R_H(U\sigma)$. By Lemma 9.127.8, part 3, the coefficient of $R_H(D)$ at $z$ is that of $V$, which is not $0$. Since $z < v^*$, Proposition 9.116.34 puts $z$ in $\operatorname{supp}R_H(E)$.

(2) Assume $\gamma_0 = \nu(C_l) \le v^* + p^l$. Then $\gamma_0 - p^l \le v^* \le 0$, and $\gamma_0 - p^l \notin p\Gamma$, so $\gamma_0 - p^l \ne 0$ and $\gamma_0 < p^l$. So Lemma 9.127.11 applies. Every $w_j$ is less than $\gamma_0 - p^l \le v^*$. By Lemma 9.127.11, part 1, $w_j \in Z$ for all large $j$, in particular for infinitely many $j \in J$. By part 1, infinitely many of these lie in $\operatorname{supp}R_H(U\sigma)$, or infinitely many lie in $\operatorname{supp}R_H(E)$. This contradicts Lemma 9.127.11, part 2 or part 3.

(3) A point of $Z$ is $\gamma + p^le_j$ with $\gamma \in \operatorname{supp}C_l$ and $\gamma + p^le_j < v^*$. Then $\gamma < v^* + p^l(1 + \varepsilon^{j+1}) \le v^* + p^l\sqrt2$, so only finitely many pairs $(l, \gamma)$ occur (Lemma 9.116.47, part 1). Fix one. By part 2, $\gamma > v^* + p^l$, and $\gamma + p^le_j < v^*$ needs $\varepsilon^{j+1} > (\gamma - v^* - p^l)/p^l > 0$. This leaves finitely many $j$. $\square$

**Remark 9.127.13 (the replacement test for a term $t_2^4$).** Remark 9.120.10, part 1, showed that for a term $ct_2^4$ at $p = 2$ the limit of $\gamma - \beta$ lies in $2\Gamma$, so the coset of the limit says nothing. The proof of Lemma 9.127.11, part 3, replaces that test in two ways.
1. It uses the exact equation and not only its limit. Once oddness forces $f = 0$, the equation $2^k\zeta_i = 2^{k-1} - 2^l\varepsilon^{j+1}$ is decided in $\Gamma/2^k\Gamma$ by Lemma 9.127.3: it needs $l = k - 1$ and $j$ odd. The second invariant is the parity of $j$, read from $\varepsilon^{j+1}$ modulo $2\Gamma$.
2. It uses one sequence of odd points only, the $w_j$ with $j$ even. Corollary 9.127.12 needs one infinite family of unmatched points, not control of every point of $Z$.

Since $l \ge 1$, a match needs $k = l + 1 \ge 2$. So a term $t_2^2$ never matches, which is the coset test of Section 9.120. For $k = 2$, $l = 1$ and odd $j$, matches can occur: $4\zeta_i = 2 - 2\varepsilon^{j+1}$ means $\zeta_i = (1 - \varepsilon^{j+1})/2$. These are the $\zeta_i$ of Example 9.120.9, with $j + 1 = 2(i - 1)$. So a term $t_2^4$ with those $\zeta_i$ shares infinitely many support points with the odd points of type $2$, and the restriction to even $j$ is needed. The same proof covers every term $t_2^{2^k}$, and Lemma 9.127.8 with Corollary 9.127.12 covers a term $t_1^8$ and every term $t_1^{p^l}$ (Remark 9.120.10, part 2).

Status: proved here, as a reading of the proof of Lemma 9.127.11.

### Part E. The peeling stops

**Theorem 9.127.14 (reduction to a resonance).** In the situation of Part D:
1. $U \ne 0$, $A \ne 0$, $a = \nu(A) = 1$, $b_0 = \nu(U) = 1$ and $v^* = 0$.
2. $R_H(D + E) = 0$. So $R_H(D) = -R_H(E)$, and $D + E \in \wp(H)$.
3. Let $U_1 \in k$ be the coefficient of $U$ at $x^1$. For all large $n$, the point $-\varepsilon^n$ lies in $\operatorname{supp}R_H(D)$, with the coefficient $U_1$. Hence the following resonance holds.

   (RES) For all large $n$, except for finitely many $n$ of the form $-\varepsilon^n = p^{-f}\eta$ with $\eta$ a negative point of $\operatorname{supp}c$, there are $f \ge 0$, $k \in \{0, \dots, K\}$, $\alpha \in \operatorname{supp}d_k$ with $\alpha < 0$, and $i \ge 1$ with
   $$-p^f\varepsilon^n = \alpha + p^k\zeta_i.$$

Status: proved here, relative to Lemma 9.28.14, through Lemma 9.127.9. It is elementary given Propositions 9.116.12 and 9.116.34.

This statement is not in Lean.

*Proof.* Step 1: $U \ne 0$. By Proposition 9.116.34, $R_H(D)$ has infinitely many points below $v^*$. By Lemma 9.127.8, part 3, they lie in $\operatorname{supp}R_H(U\sigma) \cup Z$, and $Z$ is finite (Corollary 9.127.12, part 3). So $R_H(U\sigma)$ has infinitely many points $z_n < v^*$, and $U \ne 0$.

Step 2: $b_0 \le 1 + v^*$. By (R1), $z_n = p^{-h_n}(b_n + e_{k_n})$ with $h_n \ge 0$, $b_n \in \operatorname{supp}U$ and $b_n + e_{k_n} < 0$. So $b_n < \sqrt2$, and only finitely many $b_n$ occur (Lemma 9.116.47, part 1).
- Let $v^* < 0$. Then $|z_n| > |v^*| > 0$, so $h_n$ is bounded. On a subsequence $h_n = h$ and $b_n = b$ are fixed, and $k_n \to \infty$, because the $z_n$ are distinct. Then $z_n \to p^{-h}(b - 1)$, and $z_n < v^*$ gives $p^{-h}(b - 1) \le v^*$. So $b_0 \le b \le 1 + p^hv^* \le 1 + v^*$.
- Let $v^* = 0$, and assume $b_0 > 1$. Then every $b \in \operatorname{supp}U$ is greater than $1$, and $b + e_k < 0$ needs $\varepsilon^{k+1} > b - 1 > 0$ and $b < 1 + \varepsilon$. So $U\sigma$ has finitely many terms at negative exponents, and $R_H(U\sigma)$ has finite support by (R3). This is false. So $b_0 \le 1 = 1 + v^*$.

Step 3: $A \ne 0$ and $b_0 = \nu(A - A^p)$. By Lemma 9.127.8, part 4, and Corollary 9.127.12, part 2, $A' = 0$ or $\nu(A') \ge \min_l\nu(C_l) > v^* + p$. By Step 2, $v^* + p \ge b_0 - 1 + p \ge b_0 + 1$. So $A' = 0$ or $\nu(A') > b_0$. Since $A - A^p = U + A'$ and $\nu(U) = b_0$, we get $\nu(A - A^p) = b_0$. So $A \ne 0$.

Step 4: $a = 1$. If $a < 0$, then $b_0 = \nu(A^p) = pa$. If $a = 0$, then $b_0 \ge 0$. If $a > 0$, then $b_0 = a$. In each case with $a < 1$ we have $b_0 > p(a - 1) + 1$: for $a < 0$ because $pa > pa - p + 1$; for $a = 0$ because $0 > 1 - p$; for $0 < a < 1$ because $a(1 - p) > 1 - p$. So Lemma 9.127.9 gives $\delta_D = a - 1$, and Theorem 9.127.6, part 3, gives $v^* \le p\delta_D = p(a - 1) < b_0 - 1$. This contradicts Step 2. If $a > 1$, then $b_0 = a > 1 \ge 1 + v^*$, which also contradicts Step 2. So $a = 1$. Then $\nu(A) = 1$ and $\nu(A^p) = p > 1$, so $b_0 = \nu(A - A^p) = 1$. By Step 2, $v^* \ge b_0 - 1 = 0$, so $v^* = 0$. This proves part 1.

(2) By Proposition 9.116.34, $\operatorname{supp}R_H(D + E) \subseteq [v^*, 0) = \emptyset$. By Lemma 9.116.33, part 2, $D + E \in \wp(H)$.

(3) Since $\nu(U) = 1$, $\operatorname{supp}U \subseteq [1, \infty)$ and $U_1 \ne 0$. The points $1 + e_{n-1} = -\varepsilon^n$, $n \ge 1$, of $U\sigma$ are units of $\Gamma$, so they are not in $p\Gamma$. We show that for large $n$ the coefficient of $R_H(D) = R_H(U\sigma) + V_{<0}$ at $-\varepsilon^n$ is $U_1$.
- From $U\sigma$. A contribution is a triple $(b, k, h)$ with $b \in \operatorname{supp}U$ and $b + e_k = -p^h\varepsilon^n$, that is, $b - 1 = \varepsilon^{k+1} - p^h\varepsilon^n$. For $b = 1$, Lemma 9.127.2, part 2, forces $h = 0$ and $k + 1 = n$, and this triple gives $U_1$. For $b > 1$ we need $b - 1 < \varepsilon^{k+1} \le \varepsilon$, so finitely many $b$ occur (Lemma 9.116.47, part 1). For each, $\varepsilon^{k+1} > b - 1$ leaves finitely many $k$, and then $p^h\varepsilon^n = \varepsilon^{k+1} - (b - 1)$ is fixed, so $(h, n)$ is fixed by Lemma 9.127.2, part 2. So only finitely many $n$ receive such contributions.
- From $V$. A point $\gamma + p^le_j = -\varepsilon^n$ with $\gamma \in \operatorname{supp}C_l$. By Corollary 9.127.12, part 2, with $v^* = 0$, $\gamma > p^l$. So $0 < \gamma - p^l = p^l\varepsilon^{j+1} - \varepsilon^n < p^l\varepsilon$. This leaves finitely many $(l, \gamma)$ (Lemma 9.116.47, part 1), and for each, finitely many $j$. Each triple $(l, \gamma, j)$ fixes $n$.

So for large $n$ the coefficient of $R_H(D)$ at $-\varepsilon^n$ is $U_1 \ne 0$. By part 2, $-\varepsilon^n \in \operatorname{supp}R_H(E)$. By (R1), $-\varepsilon^n = p^{-f}\eta$ with $f \ge 0$ and $\eta$ a negative point of $\operatorname{supp}E$. So $\eta \in \operatorname{supp}c$, or $\eta = \alpha + p^k\zeta_i$ with $\alpha \in \operatorname{supp}d_k$, and then $\alpha \le \eta < 0$ because $\zeta_i \ge 0$. Only finitely many points of $\operatorname{supp}c$ are negative (Lemma 9.116.47, part 1), and a negative $\eta$ gives at most one $n$, because $p^f\varepsilon^n = |\eta|$ fixes $(f, n)$ (Lemma 9.127.2, part 2). $\square$

**Theorem 9.127.15 (no resonance).** For any prime $p$ and any admissible $\zeta_i$, the resonance (RES) of Theorem 9.127.14, part 3, does not hold.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* Assume (RES). The pairs $(\alpha, k)$ with $0 \le k \le K$, $\alpha \in \operatorname{supp}d_k$ and $\alpha < 0$ form a finite set (Lemma 9.116.47, part 1). Take $n_1$ such that each $n \ge n_1$ has a representation, and choose one representation $(f_n, k_n, \alpha_n, i_n)$ for each such $n$. For each pair $(\alpha, k)$ let $S(\alpha, k)$ be the set of $n \ge n_1$ with $(\alpha_n, k_n) = (\alpha, k)$. These finitely many sets cover all $n \ge n_1$.

Fix $(\alpha, k)$ with $S(\alpha, k)$ infinite. Distinct $n$ give distinct $\eta_n = -p^{f_n}\varepsilon^n$ (Lemma 9.127.2, part 2), hence distinct $\zeta_{i_n}$ and distinct $i_n$. So along $S(\alpha, k)$ we have $i_n \to \infty$, $\zeta_{i_n} \to 1/2$ and
$$p^{f_n}\varepsilon^n = -(\alpha + p^k\zeta_{i_n}) \to \lambda(\alpha, k) := -(\alpha + p^k/2) \ge 0.$$

The case $\lambda = 0$. Then $p^k/2 = -\alpha \in \Gamma \cap \mathbb{Q} = \mathbb{Z}$, which forces $p = 2$ and $k \ge 1$, and $\alpha = -2^{k-1}$. Since $k \ge 1$, $d_k$ is odd, so $\alpha \notin 2\Gamma$. For $k \ge 2$, $-2^{k-1} \in 2\Gamma$. So $k = 1$ and $\alpha = -1$. The equation reads $2\zeta_i = 1 - 2^f\varepsilon^n$. If $f \ge 1$, the right side is $1$ modulo $2\Gamma$, so it is not in $2\Gamma$. So $f = 0$, and $1 - \varepsilon^n \in 2\Gamma$, so $n$ is even (Lemma 9.127.3 with $k = 1$ and $r = 0$). Hence the set with $\lambda = 0$ contains only even $n$.

The case $\lambda > 0$. Put $\Lambda = \log_p(1 + \sqrt2) = -\log_p\varepsilon$. Taking $\log_p$ gives $f_n - n\Lambda \to \log_p\lambda$. Since $f_n$ is an integer, $n\Lambda \bmod 1 \to \vartheta(\alpha, k) := -\log_p\lambda \bmod 1$ in $\mathbb{R}/\mathbb{Z}$ along $S(\alpha, k)$.

Let $\Theta$ be the finite set of the $\vartheta(\alpha, k)$ over the pairs with $\lambda > 0$ and $S(\alpha, k)$ infinite. Let $N'$ be the set of all $n$ if $p$ is odd, and the set of all odd $n$ if $p = 2$. Choose $\delta > 0$ with $2\delta|\Theta| < 1$. Each large $n \in N'$ lies in an infinite set $S(\alpha, k)$, because the finite sets contain finitely many $n$. That set has $\lambda > 0$, because for $p$ odd $\lambda = 0$ is impossible, and for $p = 2$ the set with $\lambda = 0$ contains only even $n$. So for all large $n \in N'$, the distance from $n\Lambda \bmod 1$ to $\Theta$ is less than $\delta$. The $\delta$-neighbourhood of $\Theta$ in $\mathbb{R}/\mathbb{Z}$ has the measure at most $2\delta|\Theta| < 1$, so its complement contains an open arc $I$. By Lemma 9.127.5, $\Lambda$ is irrational, and infinitely many large $n \in N'$ have $n\Lambda \bmod 1 \in I$. This is a contradiction. $\square$

**Theorem 9.127.16 (the peeling stops for every additive class).** Take the data of Theorem 9.28.23, with any prime $p$ and any admissible $\zeta_i$ and $t_2$. Let $f_1, f_2 \in K_0[T]$ be additive polynomials of any degree, let $c \in K_0$, and put $g = f_1(t_1) + f_2(t_2) + c$. Let $\wp(\theta) = g$ be a defect step over $N_2$, and let $D + E$ be a reduced separated form of $g$ (Part A).
1. If $[D]_{N_1}$ and $[E]_{E_2}$ are both ramified, the peeling of Proposition 9.116.12 for $D + E$ stops.
2. $[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$, and $N_2(\theta)$ is HR in the form (b) of Theorem 9.28.27: $N_2(\theta) = h(k(x, \theta', z))$ with $\theta' - \theta \in N_2$ and $z \in N_2$.
3. The condition (a) of Theorem 9.28.27 holds, and (Alt1') holds for some presentation of $N_2$.

Status: proved here, relative to Corollary 9.28.30, through Proposition 9.116.12, part 4, as for Theorem 9.120.5, and relative to Lemma 9.28.14, through Lemma 9.127.9. Part 1 is elementary given Propositions 9.116.12 and 9.116.34 and Lemma 9.28.14.

This statement is not in Lean.

*Proof.* We have $g - (D + E) = \wp(z')$ with $z' \in N_2$. So $\wp(\theta - z') = D + E$ is a defect step over $N_2$, $N_2(\theta - z') = N_2(\theta)$, and $[g]_{N_2} = [D + E]_{N_2}$.

(1) Assume that the peeling never stops. Then we are in the situation of Part D with $\theta' = \theta - z'$. Theorem 9.127.14 gives (RES), and Theorem 9.127.15 excludes it.

(2) The data lie in Setting H, and $t_2$ is a t-element over $N_1$ by the properties (E). If $[D]_{N_1}$ or $[E]_{E_2}$ is trivial or a defect class, Corollary 9.28.30 applies to the step $\wp(\theta - z') = D + E$. Otherwise both classes are ramified (Lemma 9.28.1, part 3), the peeling stops by part 1, and Proposition 9.116.12, part 4, applies. In each case $[D + E]_{N_2}$ meets $\mathrm{Gen}(N_2)$, and $N_2(\theta - z') = h(k(x, \theta', z))$ with $\theta' - (\theta - z') \in N_2$ and $z \in N_2$. Then $\theta' - \theta \in N_2$.

(3) The condition (a) is "$[g]_{N_2}$ meets $\mathrm{Gen}(N_2)$", which is part 2. Proposition 9.116.13, part 5, turns (a) into (Alt1') for some presentation. $\square$

**Remark 9.127.17 (what Theorem 9.127.16 answers).**
1. Item 1 of "What stays open" in Section 9.120, the infinite peeling inside (N1), is answered on the data of Theorem 9.28.23 for every prime $p$: there is none. Corollary 9.120.8, part 3, is superseded. For $p$ odd the full conclusion of Theorem 9.116.49, part 2, holds without (ZG): the peeling stops, the class meets $\mathrm{Gen}(N_2)$, and the step is HR.
2. The additive part of item 2 there is answered on the same data: terms $t_2^4$ and $t_1^8$, every additive degree, and a constant term.
3. The first open case of Theorem 9.116.14, part 4, needs an infinite peeling of a separated step. On the data of Theorem 9.28.23 this never happens for additive separated classes, and every such step has (Alt1') for some presentation.
4. Theorem 9.127.16 does not use (N1), (N2), (ZG), the coefficients $\kappa_i$ of $t_2$, any bound on the coefficients of $f_1$ and $f_2$, or Proposition 9.116.46.

Status: proved here, from Theorem 9.127.16 with its status.

**Proposition 9.127.18 (a direct proof under (ZG)).** Assume that the $\zeta_i$ satisfy the condition (ZG) of Lemma 9.116.48. Then, for any prime $p$, (RES) does not hold. The proof is $p$-adic and does not use Lemma 9.127.5.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* Assume (RES), and use the sets $S(\alpha, k)$ and the numbers $\lambda(\alpha, k)$ of the proof of Theorem 9.127.15. Let $N'$ be as there. Infinitely many $n \in N'$ are represented, and the finitely many sets $S(\alpha, k)$ cover them. The set with $\lambda = 0$ contains only even $n$, and it occurs only for $p = 2$. So some infinite $S(\alpha, k)$ has $\lambda(\alpha, k) > 0$. Along it, $p^{f_n}\varepsilon^n \to \lambda > 0$ and $\varepsilon^n \to 0$, so $f_n \to \infty$. In $\Gamma$ we have $\alpha + p^k\zeta_{i_n} = -p^{f_n}\varepsilon^n \in p^{f_n}\Gamma$, because $\varepsilon^n \in \Gamma$. So $\alpha + p^k\zeta_{i_n} \to 0$ in the $p$-adic topology. By (ZG), $\zeta_{i_n} \to \omega \in (\Gamma \otimes \mathbb{Z}_p) \setminus \Gamma$, because $i_n \to \infty$. So $\alpha + p^k\omega = 0$ in $\Gamma \otimes \mathbb{Z}_p$. If $k = 0$, then $\omega = -\alpha \in \Gamma$, against (ZG). If $k \ge 1$, then $\alpha \in \Gamma \cap p^k(\Gamma \otimes \mathbb{Z}_p)$. Since $\Gamma \cong \mathbb{Z}^2$ and $\mathbb{Z} \cap p^k\mathbb{Z}_p = p^k\mathbb{Z}$, this set is $p^k\Gamma$. But $\alpha \in \operatorname{supp}d_k$ and $d_k$ is odd, so $\alpha \notin p\Gamma$. This is a contradiction. $\square$

Proposition 9.127.18 extends the argument of Theorem 9.116.49, part 2, to every prime and every additive degree. Theorem 9.127.15 supersedes it, but its proof is shorter.

### Part F. An explicit generator in the region (N1')

Theorem 9.127.16 gives HR through Corollary 9.28.30. Where Proposition 9.116.46 applies, it gives more: the explicit generator $g$ with the partner $t_2$, relative to Theorem 9.28.27 only and without Setting H. Its proof works in every additive degree. In Part F we use the data of the Setting of Section 9.116, with $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, N_1)$.

**Proposition 9.127.19 (Proposition 9.116.46 in every degree).** Let $f_1 = a_1T + \sum_{l=1}^{L}r_lT^{p^l}$ and $f_2$ be additive polynomials in $K_0[T]$, let $c \in K_0$, put $g = f_1(t_1) + f_2(t_2) + c$, and let $\wp(\theta) = g$ be a defect step over $N_2$. Assume:

(N1') $a_1 \ne 0$, and $(\nu(a_1) - \nu(r_l))/(p^l - 1) < \lambda_1$ for every $l \ge 1$ with $r_l \ne 0$.

Then $g \in \mathrm{Gen}(N_2)$ with the partner $t_2$, $N_2(\theta) = h(k(x, \theta, t_2))$, and the step is HR. The same holds with $t_1$ and $t_2$ exchanged and $\lambda_2$ in the place of $\lambda_1$.

Status: proved here, from Lemma 9.116.27, Lemma 3.57.3, part 2, and Theorem 9.28.27. Setting H is not needed, and the $r_l$ need not be odd.

This statement is not in Lean.

*Proof.* As in the proof of Proposition 9.116.46, $\Gamma$ is dense in $\mathbb{R}$ (Lemma 3.57.3, part 2). Put $M = h(k(x, g, t_2)) \subseteq N_2$. Then $f_1(t_1) = g - f_2(t_2) - c \in M$. If every $r_l$ is $0$, then $t_1 = f_1(t_1)/a_1 \in M$. Otherwise $t_1$ is a root of $P(T) = f_1(T) - f_1(t_1) \in M[T]$. Since $f_1$ is additive, $P(T_0 + S) = P(T_0) + f_1(S)$ for each $T_0$. So the Hasse derivatives of positive order of $P$ at $T_0$ are $P^{[1]} = a_1$, $P^{[p^l]} = r_l$, and $0$ at the other orders. By (N1') and the density of $\Gamma$, there is $\delta \in \Gamma$ with
$$\max_{l:\ r_l \ne 0}\frac{\nu(a_1) - \nu(r_l)}{p^l - 1} < \delta < \lambda_1.$$
Since $\delta < \lambda_1 = \operatorname{dist}(t_1, K_0)$, there is $c' \in K_0$ with $\nu(t_1 - c') > \delta$. Put $T_0 = c' - x^\delta \in K_0 \subseteq M$. Then $\nu(t_1 - T_0) = \delta \in \nu(M^\times)$, and for each $l$ with $r_l \ne 0$,
$$\nu(P'(T_0)) + \delta = \nu(a_1) + \delta < \nu(r_l) + p^l\delta = \nu(P^{[p^l]}(T_0)) + p^l\delta.$$
The other Hasse derivatives of order at least $2$ are $0$. Lemma 9.116.27 gives $t_1 \in M$. So $M \supseteq k(x, t_1, t_2)$, and $M = N_2$. So $g \in [g]_{N_2} \cap \mathrm{Gen}(N_2)$ with the partner $t_2$. Theorem 9.28.27, (a) implies (b), with the generator $g$ and the partner $t_2$, gives $N_2(\theta) = h(k(x, \theta, t_2))$, as in the proof of Proposition 9.116.46. For the exchanged statement take $M = h(k(x, g, t_1)) \supseteq N_1$, $\delta < \lambda_2 = \operatorname{dist}(t_2, N_1)$, and $c' \in N_1$ with $\nu(t_2 - c') > \delta$. Then $T_0 = c' - x^\delta \in N_1 \subseteq M$. $\square$

For $L \le 1$ and $c = 0$, (N1') is the region (N1) of Proposition 9.116.46.

**Remark 9.127.20 (the residual case lies in (N1')).** Take the data of Theorem 9.28.23, so $\lambda_1 = -p$. In the configuration that Theorem 9.127.14, part 1, leaves, $\nu(A) = 1$ and $v^* = 0$. Then $\nu(a_1) = p$, because $a_1 = A^p + A'$ with $\nu(A') > p$ (Step 3 of that proof). By Lemma 9.127.8, part 4, and Corollary 9.127.12, part 2, $\nu(r_l) > p^{l+1}$ for each $l$ with $r_l \ne 0$. So
$$\frac{\nu(a_1) - \nu(r_l)}{p^l - 1} < \frac{p - p^{l+1}}{p^l - 1} = -p = \lambda_1,$$
and the residual configuration lies in (N1'). So Theorem 9.127.14 and Proposition 9.127.19 give HR for every additive class on these data even without Theorem 9.127.15. Theorem 9.127.15 adds that the peeling itself stops.

Status: proved here, from Theorem 9.127.14, Corollary 9.127.12 and Proposition 9.127.19.

### Part G. The case $p = 2$ with the $\zeta_i$ of Example 9.120.9

**Theorem 9.127.21 (the special $\zeta_i$ at $p = 2$).** Let $p = 2$ and $\zeta_i = (1 - \varepsilon^{2(i-1)})/2$. These $\zeta_i$ are admissible (Example 9.120.9, part 1), and we take any admissible $t_2$ with this support (Lemma 9.28.22, part 2, gives one). Let $g = f_1(t_1) + f_2(t_2) + c$ be an additive class, for example $g = r_1t_1^2 + r_2t_2^2$ with any $r_1, r_2 \in K_0$, and let $\wp(\theta) = g$ be a defect step over $N_2$. Then the peeling of a reduced separated form of $g$ stops whenever it starts. The step is HR in the form (b), satisfies (a), and has (Alt1') for some presentation. Inside (N1') the generator $g$ with the partner $t_2$ of Proposition 9.127.19 works.

Status: proved here, with the status of Theorem 9.127.16. The second proof replaces Lemma 9.127.5 by Lemma 9.127.4.

This statement is not in Lean.

*First proof.* Theorem 9.127.16 and Proposition 9.127.19. $\square$

*Second proof of the stop.* Assume an infinite peeling. By Theorem 9.127.14, (RES) holds: for all large $n$, $-2^f\varepsilon^n = \alpha + 2^k\zeta_i$. Since $2^k\zeta_i = 2^{k-1}(1 - \varepsilon^{2i-2})$ for $k \ge 1$, and $2\zeta_i = 1 - \varepsilon^{2i-2}$, this reads:
- for $k = 0$: $2^{f+1}\varepsilon^n - \varepsilon^{2i-2} = -(2\alpha + 1)$, and the right side is not $0$, because $2\alpha + 1 \notin 2\Gamma$;
- for $k \ge 1$: $2^f\varepsilon^n - 2^{k-1}\varepsilon^{2i-2} = -(\alpha + 2^{k-1})$.

These are equations of Lemma 9.127.4 with $G = 0$ or $G = k - 1$, the unknowns $(F, a, b) = (f + 1, n, 2i - 2)$ or $(f, n, 2i - 2)$, and the right side $y = -(2\alpha + 1)$ or $y = -(\alpha + 2^{k-1})$. There are finitely many pairs $(\alpha, k)$. For a pair with $y \ne 0$, Lemma 9.127.4, part 2, leaves finitely many $n$. For a pair with $y = 0$, Lemma 9.127.4, part 1, gives $n = 2i - 2$, which is even. So only finitely many odd $n$ are represented. This contradicts (RES). $\square$

**Proposition 9.127.22 (the coefficients in the resonant configuration).** Keep $p = 2$ and the $\zeta_i$ of Theorem 9.127.21, and write $t_2 = \sum_i\kappa_ix^{\zeta_i}$. Assume $\nu(A) = \nu(U) = 1$, the configuration that Theorem 9.127.14, part 1, leaves. Let $U_1 \ne 0$ be the coefficient of $U$ at $x^1$, and let $\mu \in k$ be the coefficient of $d_1$ at $x^{-1}$, with $\mu = 0$ if $K = 0$. Then for all large $n$:
1. $R_H(D)$ has the coefficient $U_1$ at $-\varepsilon^n$;
2. $R_H(E)$ has the coefficient $0$ at $-\varepsilon^n$ for $n$ odd, and $\mu\kappa_{n/2+1}^2$ for $n$ even;
3. so $R_H(D + E)$ has the coefficient $U_1$ at $-\varepsilon^n$ for every large odd $n$. In particular $R_H(D + E) \ne 0$, and its support accumulates at $0$.

This contradicts Theorem 9.127.14, part 2, directly, without Lemma 9.127.5. It is a third proof of the stop in Theorem 9.127.21.

Status: proved here. It is elementary.

This statement is not in Lean.

*Proof.* (1) The points $-\varepsilon^n$ are units of $\Gamma$, so they are not in $2\Gamma$. The term $U_1x\sigma$ gives the coefficient $U_1$ at $-\varepsilon^n = 1 + e_{n-1}$, with $h = 0$. Contributions from $b \in \operatorname{supp}U$ with $b > 1$ reach only finitely many $n$, as in the proof of Theorem 9.127.14, part 3. A contribution from $V$ is a point $\gamma + 2^le_j = -\varepsilon^n$ with $\gamma \in \operatorname{supp}C_l$, that is,
$$\varepsilon^n - 2^l\varepsilon^{j+1} = 2^l - \gamma.$$
The right side is not $0$, because $\gamma \notin 2\Gamma$. Also $2^l - 1 < \gamma < 2^l(1 + \varepsilon)$, since $0 < \varepsilon^n \le 1$ and $\varepsilon^{j+1} \le \varepsilon$. So finitely many $(l, \gamma)$ occur (Lemma 9.116.47, part 1), and for each, Lemma 9.127.4, part 2, with $F = 0$ and $G = l$, leaves finitely many $(n, j)$.

(2) By (R1), a contribution to $R_H(E)$ at $-\varepsilon^n$ comes from a point $\eta = -2^f\varepsilon^n$ of $\operatorname{supp}E$. Points of $\operatorname{supp}c$ give finitely many $n$, as in the proof of Theorem 9.127.14, part 3. A point $\eta = \alpha + 2^k\zeta_i$ with $\alpha \in \operatorname{supp}d_k$, $\alpha < 0$, gives an equation of the second proof of Theorem 9.127.21. The pairs $(\alpha, k)$ with $y \ne 0$ give finitely many $n$ in total. The value $y = 0$ needs $\alpha = -2^{k-1}$ with $k \ge 1$. Since $d_k$ is odd, $\alpha \notin 2\Gamma$, so $k = 1$ and $\alpha = -1$. Then Lemma 9.127.4, part 1, gives $f = 0$ and $n = 2i - 2$. The term $d_1t_2^2$ has at $-1 + 2\zeta_i = -\varepsilon^{2i-2}$ the coefficient $\mu\kappa_i^2$, plus contributions from other $\alpha' \in \operatorname{supp}d_1$, which are solutions with $y \ne 0$ and reach finitely many $n$. Since $f = 0$, no root is taken. So for large odd $n$ the coefficient is $0$, and for large even $n$ it is $\mu\kappa_i^2$ with $i = n/2 + 1$.

(3) This follows from parts 1 and 2. $\square$

So one side has $U_1$ at every $-\varepsilon^n$, and the other side can fill only the even $n$, through the single term $x^{-1}t_2^2$, with the coefficients $\mu\kappa_i^2$. Even if these matched at all even $n$, that is, $\kappa_i^2 = -U_1/\mu$ for all large $i$, the odd $n$ stay unmatched. This explains the coincidence of Example 9.120.9. With $b = 2\alpha + 2$, the shared points come from the odd indices $2i - 3$ of $\sigma$. The even indices $k$ of $\sigma$ give the points $b + e_k = 2\alpha + 1 - \varepsilon^{k+1}$. Since $k + 1$ is odd, these are $2\alpha + 1 - (1 + \sqrt2) \equiv \sqrt2$ modulo $2\Gamma$. So they are not reduced, and they have no partner.

### Part H. Two worked examples

In both examples $p = 2$ and the $\zeta_i$ are those of Theorem 9.127.21. The values $u_0$, $u_1$ and $\delta_D$ are proved by hand. They do not depend on $E$ or on $\kappa$. Each example ends with a computed illustration in a model. The model takes all $\kappa_i = 1$ and works over $\mathbb{F}_2$, with $\sigma$ cut at $j \le 81$ and $t_2$ cut at $i \le 42$. Nobody knows whether $t_\kappa$ with all $\kappa_i = 1$ has the properties (E), so the model is not known to be admissible data. The model illustrates supports. It is not a test of defect steps or of the peeling.

**Example 9.127.23 (one step of peeling).** Put $\alpha = \sqrt2 - 2$, $b = 2\alpha + 2 = 2\sqrt2 - 2 \approx 0.828$, $A = x^b = x_1^{-2}x_2^2$, $D = x^{2b}t_1$ and $E = x^\alpha t_2$.
1. $a_1 = A^2$, so $A' = 0$, $U = x^b + x^{2b}$, $V = 0$, $a = b < 1$ and $b_0 = b > 2(b - 1) + 1$. By Lemma 9.127.9, $p\delta_D = 2(b - 1) = 4\sqrt2 - 6 \approx -0.343$.
2. The least point of $R_H(D)$ is $u_0 = \sqrt2 - 2 \approx -0.586$, and the next is $u_1 = 4 - 3\sqrt2 \approx -0.243$. So $u_0 < p\delta_D < u_1$.
3. If $\wp(\theta) = D + E$ is a defect step over $N_2$ with $[D]_{N_1}$ and $[E]_{E_2}$ ramified, then $v_0 = \sqrt2 - 2$, $P_1 = x^{\sqrt2 - 2}$, and $[D - P_1]_{N_1}$ is a defect class. So the peeling stops after one step.
4. The only term of $h_D$ at an exponent at most $a - 1$ is $h_{\rm low} = x^{2\sqrt2 - 3}$. It sits exactly at $a - 1$, and it comes from the point $4\sqrt2 - 6$ of $U\sigma$.

Status: proved here, by hand computation in $\Gamma$, from Lemma 9.127.9 and Theorem 9.127.6. The model computation below is an illustration only.

This statement is not in Lean.

*Proof.* (1) The exponent $2b$ lies in $2\Gamma$, so $x^{2b} = (x^b)^2$ and its even root is $x^b$. So $A = x^b$, $A' = 0$, and $U = A - a_1 = x^b + x^{2b}$ in characteristic $2$. Here $L = 0$ and $C_1 = A' = 0$, so $V = 0$. The inequality $b > 2b - 1$ is $b < 1$.

(2) The points of $U\sigma$ are $2b + e_k = 4\sqrt2 - 5 - \varepsilon^{k+1} > 0.65 - \varepsilon > 0$ and
$$b + e_k = 2\sqrt2 - 3 - \varepsilon^{k+1}.$$
For $k = 0, 1, 2, 4, 6, 8$ these are $\sqrt2 - 2$, $4\sqrt2 - 6$, $4 - 3\sqrt2$, $38 - 27\sqrt2$, $236 - 167\sqrt2$ and $1390 - 983\sqrt2$, from $\varepsilon = \sqrt2 - 1$, $\varepsilon^2 = 3 - 2\sqrt2$, $\varepsilon^3 = 5\sqrt2 - 7$, $\varepsilon^5 = 29\sqrt2 - 41$, $\varepsilon^7 = 169\sqrt2 - 239$ and $\varepsilon^9 = 985\sqrt2 - 1393$. For even $k$, $k + 1$ is odd, so $b + e_k \equiv 2\sqrt2 - 3 - (1 + \sqrt2) \equiv \sqrt2$ modulo $2\Gamma$ (Lemma 9.127.2), and $R_H$ keeps the point. These points increase with $k$ to $2\sqrt2 - 3 \approx -0.172$. For odd $k$, $b + e_k \equiv 2\sqrt2 - 4 \equiv 0$ modulo $2\Gamma$, and $R_H$ moves the point to $(b + e_k)/2^h$ with $h \ge 1$. Since $\varepsilon^{k+1} \le \varepsilon^2$, we have $(b + e_k)/2 \ge (2\sqrt2 - 3 - \varepsilon^2)/2 = 2\sqrt2 - 3$, and a further division by $2$ moves the point toward $0$. So the reduced points from odd $k$ are at least $2\sqrt2 - 3$. The point $\sqrt2 - 2$ gets the coefficient $1$ from $k = 0$ only, because $2(\sqrt2 - 2) < \sqrt2 - 2 = \min\operatorname{supp}(U\sigma)$. The point $4 - 3\sqrt2$ gets the coefficient $1$ from $k = 2$ only: $2(4 - 3\sqrt2) = 8 - 6\sqrt2$ would need $\varepsilon^{k+1} = 8\sqrt2 - 11$, which is not a power of $\varepsilon$ (it lies strictly between $\varepsilon^2$ and $\varepsilon$), and $4(4 - 3\sqrt2) < \sqrt2 - 2$. So $u_0 = \sqrt2 - 2$, and all other points of $R_H(D)$ are at least $4 - 3\sqrt2 = u_1$. Numerically $-0.586 < -0.343 < -0.243$.

(3) By Theorem 9.127.6, part 3, $v_0 = u_0$ and $P_1 = x^{\sqrt2 - 2}$, with the coefficient $1$. Since $u_1 \ge p\delta_D$, Theorem 9.127.6, part 1, with $P = P_1$, shows that $[D - P_1]_{N_1}$ is a defect class.

(4) A term of $c_{\rm tel}$ at an exponent at most $a - 1 = 2\sqrt2 - 3$ needs a point $\gamma \le 2(a - 1) = 4\sqrt2 - 6$ of $U\sigma$ in $2\Gamma$. The points in $2\Gamma$ are the $b + e_k$ with $k$ odd, and $b + e_k \le 4\sqrt2 - 6$ means $\varepsilon^{k+1} \ge \varepsilon^2$, that is, $k = 1$. The point $4\sqrt2 - 6 = 2(2\sqrt2 - 3)$ has $e = 1$, and it gives the term $x^{2\sqrt2 - 3}$. $\square$

The point $\sqrt2 - 2 = \alpha = b + e_0$ also lies in $\operatorname{supp}R_H(E)$, with the coefficient $\kappa_1$, for every admissible $t_2$. In the model with all $\kappa_i = 1$ (computed), $R_H(D)$ starts $\sqrt2 - 2$, $4 - 3\sqrt2$, $38 - 27\sqrt2$, $236 - 167\sqrt2$, $1390 - 983\sqrt2$, and so on. Every point of $R_H(E)$ in range lies in $R_H(D)$, and the points $4 - 3\sqrt2$, $38 - 27\sqrt2$, and so on, are not in $R_H(E)$. The points $b + e_k$ with $k$ even and $k \ge 2$ lie below every reduced shared point. This illustrates the supports of Example 9.120.9 and Remark 9.127.13. It does not test a defect step.

**Example 9.127.24 (the peeling does not start).** Put $b_0 = 2 - \sqrt2 \approx 0.586$, $A = x^{b_0}$, $D = x^{2b_0}t_1$ and $E = x^{-\sqrt2}t_2^2 + x^{-\sqrt2}$. The constant $x^{-\sqrt2}$ removes the point $i = 1$ of $x^{-\sqrt2}t_2^2$ in the model.
1. $A' = 0$, $U = x^{b_0} + x^{2b_0}$, $V = 0$, and $a = \nu(U) = b_0 < 1$. By Lemma 9.127.9, $p\delta_D = 2(b_0 - 1) = -2\varepsilon \approx -0.828$.
2. $u_0 = \min\operatorname{supp}R_H(D) = -\varepsilon(1 + \varepsilon) = \sqrt2 - 2 \approx -0.586$.
3. So $[D]_{N_1}$ is a defect class (Theorem 9.127.6, part 1, with $P = 0$). The peeling does not start, and for every defect step $\wp(\theta) = D + E$ over $N_2$, Corollary 9.28.30 gives HR in the form (b).
4. The only term of $h_D$ at an exponent at most $a - 1$ is $h_{\rm low} = x^{-\varepsilon}$. It comes from the point $-2\varepsilon$ of $U\sigma$.

Status: proved here, by hand computation in $\Gamma$, from Lemma 9.127.9, Theorem 9.127.6 and Corollary 9.28.30. The model computation below is an illustration only.

This statement is not in Lean.

*Proof.* (1) As in Example 9.127.23, since $2b_0 \in 2\Gamma$. The element $d_1 = x^{-\sqrt2} = x_2^{-1}$ is odd, so $E$ is reduced. The inequality $b_0 > 2(b_0 - 1) + 1$ is $b_0 < 1$, and $b_0 - 1 = 1 - \sqrt2 = -\varepsilon$.

(2) The points of $U\sigma$ are $b_0 + e_k = 1 - \sqrt2 - \varepsilon^{k+1} = -\varepsilon(1 + \varepsilon^k)$ and $2b_0 + e_k = \varepsilon^2 - \varepsilon^{k+1}$. The first family runs from $-2\varepsilon \approx -0.828$ at $k = 0$ up toward $-\varepsilon$. The point $-2\varepsilon$ lies in $2\Gamma$, and $R_H$ moves it to $-\varepsilon$. The point $-\varepsilon(1 + \varepsilon) = \sqrt2 - 2$, at $k = 1$, is not in $2\Gamma$, and it gets the coefficient $1$: the second family is at least $\varepsilon^2 - \varepsilon = 4 - 3\sqrt2$, and $2(\sqrt2 - 2) < -2\varepsilon$. Every other point of the first family is greater than $\sqrt2 - 2$, and a division by a power of $2$ moves a point toward $0$. Every point of the second family is greater than $\sqrt2 - 2$. So $u_0 = \sqrt2 - 2$.

(3) $u_0 > -2\varepsilon = p\delta_D$, so Theorem 9.127.6, part 1, applies.

(4) A term of $c_{\rm tel}$ at an exponent at most $a - 1 = -\varepsilon$ needs a point $\gamma \le -2\varepsilon$ of $U\sigma$ in $2\Gamma$. Only $\gamma = -2\varepsilon$ qualifies, with $e = 1$, and it gives the term $x^{-\varepsilon}$. $\square$

The point $4 - 3\sqrt2$ is not in $\operatorname{supp}R_H(D)$. The point $8 - 6\sqrt2 = 2(4 - 3\sqrt2)$ of $x^{b_0}\sigma$, at $k = 2$, contributes $1$ after the reduction, and the point $4 - 3\sqrt2$ of $x^{2b_0}\sigma$, at $k = 0$, contributes $1$. In characteristic $2$ the sum is $0$. In the model with all $\kappa_i = 1$ (computed), $R_H(D)$ and $R_H(E)$ agree, with coefficients, at all $41$ points below $-\varepsilon$ in range, and $\min\operatorname{supp}R_H(D + E) = -\varepsilon$. So in the model, infinitely many exact agreements can sit above $p\delta_D$, where they give no peeling. With an admissible $t_2$ the coefficients on the $E$ side are $\kappa_i^2$, and the agreement would need $\kappa_i = 1$ for all large $i$, which is not known to be compatible with (E). A third model, $D = x^2t_1$ and $E = x^{-1}t_2^2 + x^{-1}$, shows the pattern of Proposition 9.127.22 with $U_1 = \mu = 1$: the points of $R_H(D)$ in range are the $-\varepsilon^n$, those of $R_H(E)$ are the $-\varepsilon^n$ with $n$ even, and those of $R_H(D + E)$ are the $-\varepsilon^n$ with $n$ odd.

**Remark 9.127.25 (what the proof of Theorem 9.127.16 uses).**
1. Besides Setting H and the general results cited, the proof uses only these facts about the data. (i) $\sigma$ has nonzero coefficients $s_j$ and the exponents $e_j = -1 - \varepsilon^{j+1}$, where $\varepsilon$ is a unit of the ring $\Gamma$ with $0 < \varepsilon < 1$, and $\operatorname{dist}(\sigma, N_1) = -1$, not attained (Lemma 9.28.14). (ii) $\varepsilon^a \ne p^b$ for $(a, b) \ne (0, 0)$, so Lemma 9.127.2, part 2, and Lemma 9.127.5, part 1, hold. (iii) $\Gamma \cap \mathbb{Q} = \mathbb{Z}$. (iv) For $p = 2$: no unit lies in $2\Gamma$, $\varepsilon \not\equiv 1$ and $\varepsilon^2 \equiv 1$ modulo $2\Gamma$. (v) $\operatorname{supp}t_2 = \{\zeta_i\}$ with $\zeta_i \ge 0$ increasing to $1/2$. (vi) Lemma 9.116.47, part 1. Items (ii) to (iv) need $\Gamma$ to be a ring that contains $1$ and $\varepsilon^{\pm1}$, as $\mathbb{Z}[\sqrt2]$ does.
2. Parts 2 and 3 of Theorem 9.127.16 also need $t_2$ to be a t-element over $N_1$, for Proposition 9.116.12 and Corollary 9.28.30. Setting H alone does not give this. It is one of the properties (E).
3. If the coefficients $s_j$ of $\sigma$ are not all $1$, the proofs go through. The coefficient in Lemma 9.127.11, part 1, gets a nonzero factor, and $U_1$ in Theorem 9.127.14, part 3, and in Proposition 9.127.22 becomes $U_1s_{n-1}$. Only the nonvanishing is used, so Theorem 9.127.16 is not affected.
4. The proof of Theorem 9.127.16 does not use $\lambda_1 = -p$. Only Remark 9.127.20 uses it.
5. So data in Setting H with these properties give Theorem 9.127.16 with the same proof. Data where the $1 + e_j$ are not, up to sign, the powers of one unit need new versions of Lemma 9.127.11 and Theorem 9.127.15. The structure of the argument stays: an upper bound $p\delta_D$ from Lemma 9.127.9, a lower bound for $v^*$ from the even part, and an S-unit equation for the resonance.
6. HR and (Alt1'). By Theorem 9.28.27, (b) is equivalent to (a), and by Proposition 9.116.13, part 5, (a) gives (Alt1') for some presentation. So HR in the form (b) gives (Alt1'), and every step of Theorem 9.127.16 has (Alt1'). Whether HR in the general form, $N_2(\theta) = h(k(x, s_1, s_2))$ with arbitrary $s_1, s_2$, gives (Alt1') is open. If some HR pair can be chosen with $s_2 \in N_2$ and $s_1 - \theta \in N_2$, then (b) holds and (Alt1') follows.

Status: proved here, as a reading of the proofs of Parts B to E and of the cited results.

### What stays open

1. Separated forms that are not additive, on the data of Theorem 9.28.23. The first case is $D = ct_1^{p+1}$ with $c \in K_0$, or $ct_1^m$ with $m$ not a power of $p$, with $E$ additive. Here $t_1^{p+1} = \sigma^{p^2+p} - \sigma^{p^2+1} - \sigma^{2p} + \sigma^{p+1}$, and the supports of the products $\sigma^{p^a+p^b}$ are double sequences. Two things are missing: the split of Lemma 9.127.8, and the value of $\delta_D$. This is the first class of separated shape on these data that neither Theorem 9.127.16 nor Corollary 9.116.35 covers. The same holds for $ct_2^{p+1}$ on the $E$ side.
2. $D \in N_1$ outside $K_0[t_1]$, and $E \in E_2$ outside $K_0[t_2]$ (item 8 of Section 9.116). Theorem 9.127.6 applies, but there is no formula for $R_H(D)$.
3. Classes with no separated form over cell-2 bases, and the general Question 9.116.41, (SEP2-min). Here the peeling of Proposition 9.116.12 is not defined. This item also contains the classes (F-P), (F-u) and (F-0) over an algebraically maximal $N_1$ (item 6 of Section 9.116).
4. General cell-2 data: data in Setting H without the properties of Remark 9.127.25, and all data outside Setting H, where $R_H$ is not available.
5. Whether HR in the general form implies (Alt1') for some presentation (Remark 9.127.25, part 6).
6. Whether defect steps outside (N1) exist on the data of Theorem 9.28.23 (Remark 9.120.6, part 3). This is not needed for HR.
7. Carried from Section 9.120. Q-EG for partners or frame coordinates that are not homogeneous. For the frame supremum $D$ of Part D of Section 9.120: its attainment at $D = 0$ (Question 9.52.23), and the criterion of Corollary 9.68.2 at $D < 0$. The case $D = \infty$ outside Setting H. The twisted classes with $q = p^a$ and $a \ge 2$ (item 7 of Section 9.116).
8. Whether $t_\kappa$ with all $\kappa_i = 1$, or with any explicit $\kappa$, has the properties (E). Only then do the model computations of Part H describe real steps.

Section 9.133 proves HR for every class $ct_1^m + E$ with $p \nmid m$ of item 1, on any data (Corollary 9.133.5), so for these classes only the question whether the peeling stops stays open.

### Exercises

1. Check that $\varepsilon^{-1} = \varepsilon + 2$, and deduce that $\varepsilon^n \equiv \varepsilon^{-n}$ modulo $2\Gamma$ for every $n$. *Hint:* Lemma 9.127.2, part 1.
2. Show that $\varepsilon^m + \varepsilon^{-m}$ is not a power of $2$ for $1 \le m \le 4$. *Hint:* $\varepsilon^2 + \varepsilon^{-2} = 6$ and $\varepsilon^4 + \varepsilon^{-4} = 34$.
3. Let $k = 2$. List the pairs $(r, n)$ with $0 \le r \le 3$ and $0 \le n \le 3$ such that $2 - 2^r\varepsilon^n \in 4\Gamma$. *Hint:* Lemma 9.127.3 gives $r = 1$ and $n \in \{0, 2\}$.
4. Check the identity of Lemma 9.127.8, part 1, for $p = 2$, $L = 2$, $a_1 = x_1$, $r_1 = x_2$ and $r_2 = x_1x_2$. *Hint:* $A = 0$, $A' = x_1$, $C_1 = x_1 - x_2$, $C_2 = x_2 - x_1x_2$ and $C_3 = x_1x_2$.
5. In Example 9.127.23, compute $b + e_3$ and its reduction. *Hint:* $\varepsilon^4 = 17 - 12\sqrt2$, so $b + e_3 = 14\sqrt2 - 20 = 2(7\sqrt2 - 10)$.
6. In Step 4 of the proof of Theorem 9.127.14, check that $p(a - 1) < b_0 - 1$ for $p = 3$ and $a = 1/2$, with $b_0 = a$. *Hint:* $-3/2 < -1/2$.
7. Let $p = 2$, $k = 1$ and $\alpha = -1$. Show that $-2^f\varepsilon^n = \alpha + 2\zeta_i$ with $\zeta_i$ as in Theorem 9.127.21 holds if and only if $f = 0$ and $n = 2i - 2$. *Hint:* Lemma 9.127.4, part 1.
8. Show that the number $\Lambda$ of Lemma 9.127.5 is irrational for $p = 2$ by a parity argument. *Hint:* $(1 + \sqrt2)^t = u + v\sqrt2$ with $v \ge 1$ for $t \ge 1$.

### What this section does not prove

1. It does not prove (SEP) on cell 2. So it does not close the case $\tau = 2$ of T5-HR (Theorem 9.99.7), and it does not prove Target T5 or $\mathrm{Res}(p, 4)$ (Conjecture 2.2.2).
2. It does not treat separated forms that are not additive, separated forms with parts outside $K_0[t_1]$ and $K_0[t_2]$, or classes with no separated form.
3. It does not treat cell-2 data other than those of Theorem 9.28.23, except through Remark 9.127.25.
4. It does not decide whether defect steps outside (N1) exist on these data.
5. It does not decide whether the model with all $\kappa_i = 1$ is admissible. The model computations of Part H are illustrations of supports only, and no proof depends on them.
6. It does not give a step that is not HR.
7. It does not rewrite Section 9.120. It adds one cross-reference after the list "What stays open" there.
8. It does not formalize any statement in Lean.

### The next step

The first task is the case $D = ct_1^{p+1}$ of item 1 of "What stays open". It needs two things. The first is a split of $R_H(D)$ along the Frobenius strata of $T^{p+1}$, in the place of Lemma 9.127.8. The second is the value of $\delta_D$, in the place of Lemma 9.127.9, where $h_D$ was $A\sigma$ plus an element of $K_0$ plus a high part. The resonance would then lead to S-unit equations in two powers of $\varepsilon$, of the form $p^h(\varepsilon^i + p^s\varepsilon^j) = y$, and Lemma 9.127.4 is the model for them. The second task is item 2: a formula for $R_H(D)$ when $D \in N_1$ is a limit of elements of $K_0[t_1]$.

### Status

- All the numbered results of this section are new in this handbook. They are results of this project from the sep2e research notes, checked by the referee report on them. The report found nothing false and no gap in a result that the main theorem uses. We state only the results that the report lists as safe for the handbook.
- The repairs of the referee report, which we apply: Remark 9.127.10 has the hypothesis $\nu(U) \ge 1$ and its own argument; Remark 9.127.25 adds that parts 2 and 3 of Theorem 9.127.16 need $t_2$ to be a t-element over $N_1$, records the factor $s_{n-1}$ for other coefficients of $\sigma$, and notes that $\Gamma$ must be a ring with $\varepsilon^{\pm1}$ and that $\lambda_1 = -p$ is not used by the main proof; in Example 9.127.24 the agreement with coefficients is stated in the model only; in Example 9.127.23 the points below the shared points are those with $k$ even and $k \ge 2$; "admissible" is defined as in Theorem 9.28.23, and "the data of Theorem 9.28.23" means $(x, t_1, t_2)$; Lemma 9.127.11, part 3, cites $\Gamma \cap \mathbb{Q} = \mathbb{Z}$ for $\alpha + p^k/2 \notin \Gamma$; the list "What stays open" carries the criterion of Corollary 9.68.2 and the classes (F-P), (F-u) and (F-0).
- Relativity. Theorem 9.127.16, parts 2 and 3, and Theorem 9.127.21 are relative to Corollary 9.28.30, through Proposition 9.116.12, part 4. Lemma 9.127.9, Remark 9.127.10, Theorem 9.127.14 and Theorem 9.127.16 are relative to Lemma 9.28.14. Proposition 9.127.19 is relative to Theorem 9.28.27. Example 9.127.24, part 3, cites Corollary 9.28.30.
- Elementary results, with no outside input: Lemmas 9.127.1 to 9.127.5, Theorem 9.127.6, Lemma 9.127.8, Lemma 9.127.11, Corollary 9.127.12, Theorem 9.127.15, Proposition 9.127.18 and Proposition 9.127.22.
- The research notes and the referee report check Lemmas 9.127.2 to 9.127.4, Lemma 9.127.8 and the examples by exact computation in $\mathbb{Z}[\sqrt2]$ and over $\mathbb{F}_2$ and $\mathbb{F}_3$. No proof depends on these computations.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

Section 9.120 compared the points of the odd part $V$ with the other parts and left the even part $U\sigma$ to the region (N1). Here the even part is controlled by a distance. The element $h_D$ with $D - \wp(h_D) = R_H(D)$ is $A\sigma$ plus an element of $K_0$ plus a part of high value, so its distance from $N_1$ is $\nu(A) - 1$ by Lemma 9.28.14. The peeling criterion turns this distance into an upper bound for $v^*$, and the points of $R_H(U\sigma)$ give a lower bound. The two bounds meet only at $\nu(A) = 1$ and $v^* = 0$. There the points $-\varepsilon^n$ of the $t_1$ side must be matched by points $\alpha + p^k\zeta_i$ of the $t_2$ side, up to powers of $p$. Two classical facts about $\mathbb{Z}[\sqrt2]$ exclude this. The fundamental unit $\varepsilon$ has the norm $-1$, so $\log_p(1 + \sqrt2)$ is irrational and the $n\log_p(1 + \sqrt2)$ are dense modulo $1$, also over odd $n$. And $\varepsilon^2 \equiv 1$ modulo $2$, which removes the even $n$ at $p = 2$. The S-unit equation of Lemma 9.127.4 is an elementary case of the finiteness of solutions of S-unit equations in a number field. Its proof here uses only the conjugation and the norm.

Cross-references: Section 2.2 (Conjecture 2.2.2), Section 3.57 (Lemma 3.57.3), Section 4.4 (Proposition 4.4.5), Section 9.28 (Lemmas 9.28.1, 9.28.14 and 9.28.22, Theorems 9.28.23 and 9.28.27, Corollary 9.28.30), Section 9.52 (Question 9.52.23), Section 9.68 (Corollary 9.68.2), Section 9.99 (Theorem 9.99.7), Section 9.116 (Propositions 9.116.12, 9.116.13, 9.116.34, 9.116.43 and 9.116.46, Theorem 9.116.14, Lemma 9.116.27, Definition 9.116.32, Lemmas 9.116.33, 9.116.42, 9.116.47 and 9.116.48, Corollary 9.116.35, Theorem 9.116.49, Question 9.116.41), Section 9.120 (Lemmas 9.120.1 and 9.120.2, Theorem 9.120.5, Remark 9.120.6, Corollary 9.120.8, Example 9.120.9, Remark 9.120.10).
