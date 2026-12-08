---
title: "Sharp thresholds for the separable cell and the tie class"
nodes: []
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Sharp thresholds for the separable cell and the tie class

Section 9.133 reduced the separated part of cell 2 to the case (O-sep): a defect step $D + E$ with neither (S1) nor (S2). It then looked for candidates on the data of Theorem 9.28.23. The shift test of Lemma 9.133.19 gives (S1) for $[c_1t_1^{2p}]_{N_1}$ when $\nu(c_1) > p^2(1 + \sqrt2)$, and the same holds for $c_1t_1^6$ when $p = 2$ and for $c_2t_2^{2p}$ and $c_2t_2^6$ on the $E$ side (Corollary 9.133.20). Below these bounds Remark 9.133.22 gave necessary conditions only. Other shifts might close part of the range. The tie class $t_1^{p+1} - a^pt_1$ of Example 9.133.18 was a second open candidate. This section closes both questions for the candidates of Section 9.133.

The main tool is simple. Let $u_0$ have its least accumulation point $A < 0$, and let the support of $u_0$ just below $A$ avoid $p\Gamma$. Then no shift by an element of $\wp(H)$ moves the accumulation point up. So $u_0$ is a maximizer of its class. If the bare polynomial of $u_0$ has a dominant index $j \ge 2$ with $\beta_j \notin p\Gamma$, Theorem 9.68.1 then excludes every generator from the class. This decides (S1) without a search over shifts.

We prove these things.

- Odd accumulation gives a maximizer (Proposition 9.137.1). We compute the accumulation points of the candidates (Lemma 9.137.2).
- For odd coefficients the bounds of Corollary 9.133.20 are sharp: below them no element of the class is a generator, whatever the shift (Theorem 9.137.3). The same proof decides the two-term forms $c''t_1^{2p} + dt_1^2$ off one tie (Corollary 9.137.5).
- A pair of odd candidates below the bounds is never a defect step (Theorem 9.137.6). So every defect step of this shape is HR (Corollary 9.137.7).
- The tie class $t_1^{p+1} - a^pt_1$ has (S1) for every $a \in h(K_0)$ (Theorem 9.137.8). A shift by $\wp$ of a polynomial of degree one in $t_1$ recenters it.
- In an infinite peeling, $s_1(D) = v^*$, with an exact formula for the distance of each element of the class (Lemma 9.137.9). Distances lie in $\Gamma$ on the $N_1$ side and in $\Gamma + 1/2$ on the $E_2$ side when $p$ is odd (Lemma 9.137.10). So for $p$ odd one side of an infinite peeling is a boundary case (Theorem 9.137.11).
- The open case that remains has a list of necessary conditions (Proposition 9.137.12).
- For $p$ odd, every class with a representative of total degree at most $2$ in $(t_1, t_2)$ is separated in some presentation (Proposition 9.137.14).

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.

### Setting

We keep the Setting of Section 9.133, with its words: HR, presentation, $\wp$, $[g]_B$, trivial, ramified, defect class, $\mathrm{Gen}(N_1)$, $\mathrm{Gen}(E_2)$, (S1), (S2), the peeling, $R_H$, $h_D$, $\delta_D$ and $s_1(D)$. We work on the data of Theorem 9.28.23, as in Parts D and E of Section 9.133. So $p$ is any prime, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, and we are in Setting H with $H = k((x^\Gamma))$. Then
$$t_1 = \wp(\sigma), \qquad \sigma = \sum_{j \ge 0}x^{e_j}, \qquad e_j = -1 - \varepsilon^{j+1}, \qquad \varepsilon = \sqrt2 - 1,$$
so $\nu(t_1) = -p\sqrt2$ and $\lambda_1 = -p$. The element $t_2 = t_\kappa$ has the support $\{\zeta_i\}$ with $0 = \zeta_1 < \zeta_2 < \dots$ in $\Gamma$ and the limit $1/2$, and the properties (E) of Lemma 9.28.22. So $\nu(t_2) = 0$ and $\operatorname{dist}(t_2, K_0) = 1/2$. The fields $N_1$, $E_2$ and $N_2$ lie in $H$.

Accumulation. For $w \in H$ let $\operatorname{acc}(w)$ be the least accumulation point of $\operatorname{supp}(w)$, and $\infty$ if there is none. Lemma 4.2.15 gives these facts. If $c < \operatorname{acc}(w)$, then $\operatorname{supp}(w)$ has finitely many points below $c$. If $\operatorname{acc}(w) < \infty$, then $\operatorname{supp}(w)$ has infinitely many points in $(\operatorname{acc}(w) - \eta, \operatorname{acc}(w))$ for each $\eta > 0$. Also $\operatorname{dist}(w, K_0) = \operatorname{dist}(w, h(K_0)) = \operatorname{acc}(w)$, and the supremum is not attained when it is finite. Next, $\operatorname{acc}(w^p) = p\operatorname{acc}(w)$, and $\operatorname{dist}(cu, K_0) = \nu(c) + \operatorname{dist}(u, K_0)$ for $c \in h(K_0)$ nonzero. The elements of $h(K_0)$ have no accumulation point.

Odd coefficients. A nonzero $c \in h(K_0)$ is *odd* if $\nu(c) \notin p\Gamma$. For $u \in H$ with $A = \operatorname{acc}(u)$ finite we use the condition:

(OA) there is $\eta > 0$ such that $\operatorname{supp}(u) \cap (A - \eta, A) \subseteq \Gamma \setminus p\Gamma$.

The two numbers. For $c_1, c_2 \in h(K_0)$ nonzero we put
$$A_D = \nu(c_1) - p^2(1 + \sqrt2), \qquad A_E = \nu(c_2) + p/2 \qquad (p \text{ odd}),$$
$$A_D = \nu(c_1) - 4 - 8\sqrt2, \qquad A_E = \nu(c_2) + 1 \qquad (p = 2).$$
The thresholds of Corollary 9.133.20 are exactly $A_D = 0$ and $A_E = 0$.

Frames. We use the frames, weights, frame suprema and polynomial maximizers of Definition 9.32.1. By Theorem 9.28.41, part 1, with $n_0 = 1$, the pairs $(t_1, t_2)$ and $(t_2, t_1)$ are independent over $h(K_0)$. So $t_1$ and $t_2$ are t-elements over $h(K_0)$ (Definition 9.28.38). The fields $N_1$ and $E_2$ are henselizations of $h(K_0)(t_1)$ and $h(K_0)(t_2)$, and they are immediate over $h(K_0)$, since all three have the value group $\Gamma$ and the residue field $k$. So
$$(h(K_0), N_1, t_1) \quad \text{with } \lambda = -p, \qquad (h(K_0), E_2, t_2) \quad \text{with } \lambda = 1/2$$
are frames. Their weights agree with those of Definition 4.2.3 that Section 9.133 uses, because the distance to $K_0$ and to $h(K_0)$ is the same. The frame supremum of $[D]_{N_1}$ over $h(K_0)$ is $s_1(D)$, and we write it $D_{h(K_0)}(D)$. By Lemma 9.32.2, part 2, each element of $\mathrm{Gen}(N_1)$ is a t-coordinate of $N_1$ over $h(K_0)$, and the same holds for $E_2$.

### Part A. Odd accumulation

**Proposition 9.136.1 (odd accumulation gives a maximizer).** Let $L$ be $N_1$ or $E_2$, and let $u_0 \in L$ have $A = \operatorname{acc}(u_0) < 0$ and satisfy (OA). Then $\operatorname{acc}(u_0 - \wp(y)) \le A$ for every $y \in H$. Hence:
1. $D_{h(K_0)}(u_0) = A = \operatorname{dist}(u_0, h(K_0))$, and $u_0$ is a maximizer of $[u_0]_L$;
2. $[u_0]_L$ does not meet $h(K_0)$.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct. The proof works for every $y \in H$, not only for $y \in L$.

This statement is not in Lean.

*Proof.* Let $y \in H$, put $a = \operatorname{acc}(y)$, and put $u = u_0 - \wp(y) = u_0 - y^p + y$. The support of $y^p$ is $p\operatorname{supp}(y)$, a subset of $p\Gamma$, and $\operatorname{acc}(y^p) = pa$.

Case 1: $a < 0$ and $pa \le A$. Then $pa < a$. Choose $c$ with $pa < c < a$. The support of $y$ has finitely many points below $c$. If $pa < A$, the support of $u_0$ has finitely many points below $c' = \min(c, A)$. If $pa = A$, the points of $u_0$ in $(A - \eta, A)$ are not in $p\Gamma$, and the points of $y^p$ are in $p\Gamma$, so they do not cancel. In both cases, for every small $\eta' > 0$, all but finitely many of the infinitely many points of $y^p$ in $(pa - \eta', pa)$ stay in $\operatorname{supp}(u)$. So $\operatorname{acc}(u) \le pa \le A$.

Case 2: otherwise. Then $a > A$ and $pa > A$. Indeed, if $a \ge 0$, then $pa \ge 0 > A$. If $a < 0$ and $pa > A$, then $a > pa > A$. If $a = \infty$, both are $\infty$. Choose $c$ with $A < c < \min(a, pa)$. Then $y$ and $y^p$ have finitely many points below $c$, and $u_0$ has infinitely many points in $(A - \eta', A)$ for every $\eta' > 0$. So $\operatorname{acc}(u) \le A$.

The class $[u_0]_L$ is the set of the $u_0 - \wp(y)$ with $y \in L \subseteq H$, and $\operatorname{dist}(u, h(K_0)) = \operatorname{acc}(u)$ by Lemma 4.2.15, parts 2 and 5. So every element of the class has a distance at most $A$, and $u_0$ has the distance $A$. This gives part 1. The elements of $h(K_0)$ have the distance $\infty$, and this gives part 2. $\square$

**Lemma 9.136.2 (the accumulation of the candidates).** Let $c \in h(K_0)$ be nonzero, and write $c = c_0x^{\nu(c)} + c'$ with $c_0 \in k^\times$ and $\nu(c') > \nu(c)$.
1. $p$ odd. $\operatorname{acc}(t_1^{2p}) = -p^2(1 + \sqrt2)$. The points of $\operatorname{supp}(t_1^{2p})$ below it are exactly $-p^2(1 + \sqrt2) - p^2\varepsilon^{k+1}$ with $k \ge 0$. The coefficient is $1$ for $k = 0$ and $2$ for $k \ge 1$. So $\operatorname{acc}(ct_1^{2p}) = A_D$, and $ct_1^{2p}$ satisfies (OA) if $c$ is odd.
2. $p = 2$. $\operatorname{acc}(t_1^6) = -4 - 8\sqrt2$. The points below it are exactly $-4 - 8\sqrt2 - 4\varepsilon^{k+1}$ with $k \ge 0$, each with the coefficient $1$. So $\operatorname{acc}(ct_1^6) = A_D$, and $ct_1^6$ satisfies (OA) if $c$ is odd.
3. $p$ odd. $\operatorname{acc}(t_2^{2p}) = p/2$, and up to finitely many points the points of $\operatorname{supp}(t_2^{2p})$ just below $p/2$ are the $p\zeta_j$. So $\operatorname{acc}(ct_2^{2p}) = A_E$, which lies in $\Gamma + 1/2$, and $ct_2^{2p}$ satisfies (OA) if $c$ is odd.
4. $p = 2$. $\operatorname{acc}(t_2^6) = 1$, and up to finitely many points the points of $\operatorname{supp}(t_2^6)$ just below $1$ are the $2\zeta_i$, with the coefficients $\kappa_1^4\kappa_i^2$. So $\operatorname{acc}(ct_2^6) = A_E$, which lies in $\Gamma$, and $ct_2^6$ satisfies (OA) if $c$ is odd.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct and checked parts 1 and 2 for $p \in \{2, 3, 5, 7\}$, and parts 3 and 4 on a sample $t_2$, by exact computation on truncations.

This statement is not in Lean.

*Proof.* (1) We have $t_1 = \sum_j(x^{pe_j} - x^{e_j})$ with $pe_j = -p - p\varepsilon^{j+1}$ and $e_j = -1 - \varepsilon^{j+1}$. The square $t_1^2$ has the exponents $p(e_j + e_k)$, $pe_j + e_k$ and $e_j + e_k$. The exponents $p(e_0 + e_k) = -p - p\sqrt2 - p\varepsilon^{k+1}$ increase to $-p - p\sqrt2$. All other exponents lie above $-p - p\sqrt2$:
- for $j, k \ge 1$, $p(e_j + e_k) \ge -2p - 2p\varepsilon^2 > -2p - p\varepsilon = -p - p\sqrt2$, because $2\varepsilon^2 < \varepsilon$;
- $pe_j + e_k \ge -p\sqrt2 - \sqrt2 > -p - p\sqrt2$, because $p > \sqrt2$;
- $e_j + e_k \ge -2\sqrt2 > -p - p\sqrt2$.

So $\operatorname{acc}(t_1^2) = -p - p\sqrt2$, and the points below it are the $p(e_0 + e_k)$. The pairs $(0, k)$ and $(k, 0)$ give the coefficient $2$ for $k \ge 1$, which is not $0$ since $p$ is odd. The pair $(0, 0)$ gives $1$. The $p$-th power multiplies the exponents by $p$ and raises the coefficients to the $p$-th power, and $2^p = 2$ in $\mathbb{F}_p$. This gives the points of $t_1^{2p}$. For $c$, we have $\operatorname{acc}(c't_1^{2p}) = \nu(c') + \operatorname{acc}(t_1^{2p}) > A_D$. So near $A_D$ the support of $ct_1^{2p}$ is $\nu(c) + \operatorname{supp}(t_1^{2p})$ up to finitely many points. This set lies in $\nu(c) + p\Gamma$, which avoids $p\Gamma$ when $c$ is odd.

(2) In characteristic $2$, $t_1^2 = \sum_j(x^{4e_j} + x^{2e_j})$, and $t_1^6 = t_1^2(t_1^2)^2$ has the exponents $4e_j + 8e_k$, $2e_j + 8e_k$, $4e_j + 4e_k$ and $2e_j + 4e_k$. The exponents $4e_j + 8e_0 = -4 - 8\sqrt2 - 4\varepsilon^{j+1}$ increase to $-4 - 8\sqrt2$. Each exponent with $k \ge 1$ is at least $4e_0 + 8e_1 = -12 - 4\varepsilon - 8\varepsilon^2 \approx -15.03$, which is above $-4 - 8\sqrt2 \approx -15.31$. The exponents $2e_j + 8e_0 \ge -10\sqrt2$ and the exponents with the factor $4e_k$ are larger still. So the points below $-4 - 8\sqrt2$ are the $4e_j + 8e_0$, each from one pair, with the coefficient $1$. The rest is as in part 1, with $2\Gamma$.

(3) We have $t_2^2 = \sum_{i,j}\kappa_i\kappa_jx^{\zeta_i + \zeta_j}$. With $\zeta_1 = 0$, the points $\zeta_j$ carry the term $2\kappa_1\kappa_j$ and increase to $1/2$. A sum $\zeta_i + \zeta_j < 1/2$ with $i, j \ge 2$ needs $\zeta_i, \zeta_j < 1/2 - \zeta_2$, and this has finitely many solutions. So $\operatorname{acc}(t_2^2) = 1/2$, and up to finitely many points the points just below $1/2$ are the $\zeta_j$, with nonzero coefficients. Then $t_2^{2p} = (t_2^2)^p$ has the accumulation point $p/2$, and the points just below it are the $p\zeta_j \in p\Gamma$. Since $p$ is odd, $p/2 \in \Gamma + 1/2$. The coefficient $c$ is handled as in part 1.

(4) In characteristic $2$, $s = t_2^2 = \sum_i\kappa_i^2x^{2\zeta_i}$, and $t_2^6 = s \cdot s^2$ has the exponents $2\zeta_i + 4\zeta_j$. Below $1$ these are the $2\zeta_i$ with $j = 1$, with the coefficients $\kappa_1^4\kappa_i^2$, and, for the finitely many $j \ge 2$ with $4\zeta_j < 1$, finitely many more. All exponents lie in $2\Gamma$. $\square$

### Part B. Sharp thresholds

**Theorem 9.136.3 (sharp thresholds for odd coefficients).** Let $c_1, c_2 \in h(K_0)$ be odd.
1. $p$ odd. $[c_1t_1^{2p}]_{N_1}$ has (S1) if and only if $\nu(c_1) > p^2(1 + \sqrt2)$.
2. $p = 2$. $[c_1t_1^6]_{N_1}$ has (S1) if and only if $\nu(c_1) > 4 + 8\sqrt2$.
3. $p$ odd. $[c_2t_2^{2p}]_{E_2}$ has (S2) if and only if $\nu(c_2) > -p/2$.
4. $p = 2$. $[c_2t_2^6]_{E_2}$ has (S2) if and only if $\nu(c_2) > -1$, except at $\nu(c_2) = -1$, which stays open.

In parts 1 to 3 equality cannot occur: the numbers $p^2(1 + \sqrt2)$ and $4 + 8\sqrt2$ lie in $p\Gamma$, and $-p/2 \notin \Gamma$. In part 4 an odd $c_2$ can have $\nu(c_2) = -1$, since $-1 \notin 2\Gamma$. Then $A_E = 0$, and Proposition 9.137.1 needs $A < 0$. Below the bounds the conclusion holds for every element of the class, so no shift of any kind gives (S1) or (S2).

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct and checked the weights for $p \in \{2, 3, 5, 7\}$ by exact computation. We use the repair of the report: the "if" direction is Corollary 9.133.20, extended to $h(K_0)$.

This statement is not in Lean.

*Proof.* "If". This is Lemma 9.133.19 with Corollary 9.133.20. Both are stated for coefficients in $K_0$. Their proofs use only $\nu(c_1)$, $\nu(c_2)$ and a monomial $d = x^v$, and Lemma 9.133.11, part 1, allows $f \in h(K_0)[X]$. So they hold verbatim for $c_1, c_2 \in h(K_0)$.

"Only if", part 1. Let $\nu(c_1) < p^2(1 + \sqrt2)$, so $A_D < 0$. Put $D = c_1t_1^{2p}$ and $F = c_1X^{2p}$, so $D = F(t_1)$. In base $p$ the number $2p$ has the digits $0, 2$. By Lucas' theorem only $j = p$ and $j = 2p$ give nonzero Hasse derivatives: $F^{[p]} = 2c_1X^p$ and $F^{[2p]} = c_1$. With $\nu(t_1) = -p\sqrt2$ and $\lambda = -p$,
$$w_p(F) = \nu(c_1) - p^2\sqrt2 - p^2, \qquad w_{2p}(F) = \nu(c_1) - 2p^2.$$
So $M(F) = \{p\}$, $\mu_F = A_D$, and $\beta_p(F) = \nu(c_1) - p^2\sqrt2$ is not in $p\Gamma$, because $c_1$ is odd. By Lemma 9.137.2, part 1, $D$ satisfies (OA) with $\operatorname{acc}(D) = A_D < 0$. Proposition 9.137.1 gives $D_{h(K_0)}(D) = A_D$, attained by $D = F(t_1)$. So $F$ is a polynomial maximizer. Now assume (S1). Then $[D]_{N_1}$ contains an element of $\mathrm{Gen}(N_1)$, which is a t-coordinate of $N_1$ over $h(K_0)$ (Lemma 9.32.2, part 2). Theorem 9.68.1 in the frame $(h(K_0), N_1, t_1)$, with $D_{h(K_0)}(D) < 0$, says that each $j \ge 2$ in $M(F)$ has $\beta_j(F) \in p\Gamma$. This fails at $j = p$. So (S1) fails.

Part 2 is the same with $F = c_1X^6$. Modulo $2$, the nonzero Hasse derivatives are at $j = 2, 4, 6$, and
$$w_2 = \nu(c_1) - 8\sqrt2 - 4, \qquad w_4 = \nu(c_1) - 4\sqrt2 - 8, \qquad w_6 = \nu(c_1) - 12.$$
So $M(F) = \{2\}$, $\mu_F = A_D$, and $\beta_2 = \nu(c_1) - 8\sqrt2 \notin 2\Gamma$. Use Lemma 9.137.2, part 2.

Parts 3 and 4 are the same in the frame $(h(K_0), E_2, t_2)$ with $\lambda = 1/2$ and $\nu(t_2) = 0$. For $F = c_2X^{2p}$ we get $w_p = \nu(c_2) + p/2 < w_{2p} = \nu(c_2) + p$ and $\beta_p = \nu(c_2) \notin p\Gamma$. For $F = c_2X^6$ we get $w_2 = \nu(c_2) + 1 < w_4 = \nu(c_2) + 2 < w_6 = \nu(c_2) + 3$ and $\beta_2 = \nu(c_2) \notin 2\Gamma$. Lemma 9.137.2, parts 3 and 4, and Proposition 9.137.1 make $F$ a polynomial maximizer with $\mu_F = A_E < 0$. $\square$

**Remark 9.136.4 (a second route, and the meaning of the thresholds).**
1. In parts 1 and 2 of Theorem 9.137.3 there is a second proof through Proposition 9.32.3, part 3. Let $W'$ be a t-coordinate in $[D]_{N_1}$. Its distance $\mu'$ to $h(K_0)$ is at most $A_D < 0$. Part 3 of Proposition 9.32.3 then gives $D_{h(K_0)}(D) = \mu' = A_D$. Since $A_D \in \Gamma \setminus p\Gamma$, every polynomial maximizer has $M = \{1\}$. But $F$ is a polynomial maximizer with $M(F) = \{p\}$, resp. $\{2\}$. This route fails in part 3, because $A_E \notin \Gamma$. In part 4 it works only when $A_E \notin 2\Gamma$. For instance $\nu(c_2) = -3$ is odd and gives $A_E = -2 \in 2\Gamma$. So Theorem 9.68.1 is needed on the $E$ side.
2. The thresholds of Corollary 9.133.20 are exactly $A_D = 0$ and $A_E = 0$. Above them, $\operatorname{dist}(D, h(K_0)) = A_D > 0$, so $D_{h(K_0)}(D) > 0$, and by Proposition 9.32.3, part 2, the class meets $h(K_0)$. Below them, the bare representative is a maximizer whose dominant index is $p$, resp. $2$, with $\beta \notin p\Gamma$.
3. The method applies on any data in Setting H. Let $[u_0]_L$ satisfy (OA) with $A < 0$, and let the bare polynomial $F$ of $u_0$ have an index $j \ge 2$ in $M(F)$ with $\beta_j(F) \notin p\Gamma$. Then the class has no t-coordinate. This is the converse of the shift test of Lemma 9.133.19.

Status: a reading of the proofs, checked by the referee report on the sep2g research notes, which gives the route of part 1.

**Corollary 9.136.5 (two-term normal form).** Let $c_1, d \in h(K_0)$ with $d \ne 0$. Put $c'' = c_1 - d^p$, $\gamma' = \nu(c'')$ and $\delta = \nu(d)$. Assume that $c''$ is odd, and that $\gamma' < p^2(1 + \sqrt2)$ if $p$ is odd, resp. $\gamma' < 4 + 8\sqrt2$ if $p = 2$. Then
$$[c_1t_1^{2p}]_{N_1} = [c''t_1^{2p} + dt_1^2]_{N_1} \quad (p \text{ odd}), \qquad [c_1t_1^6]_{N_1} = [c''t_1^6 + dt_1^3]_{N_1} \quad (p = 2),$$
and:
1. if $\gamma' - \delta > p(p - 1)(1 + \sqrt2)$, resp. $> 2 + 4\sqrt2$, then (S1) holds;
2. if $\gamma' - \delta < p(p - 1)(1 + \sqrt2)$, resp. $< 2 + 4\sqrt2$, then (S1) fails.

The case of equality stays open. The class does not depend on $d$, so two choices of $d$ cannot give different answers.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct and checked the criterion on random values for $p \in \{2, 3, 5, 7\}$ by exact computation.

This statement is not in Lean.

*Proof.* The identities $d^pt_1^{2p} = \wp(dt_1^2) + dt_1^2$ and $d^2t_1^6 = \wp(dt_1^3) + dt_1^3$ give the equality of classes. Part 1 is Lemma 9.133.19, parts 1 and 2, with Lemma 9.133.11, part 1. As in Theorem 9.137.3, these hold for coefficients in $h(K_0)$.

Part 2, $p$ odd. Put $f = c''X^{2p} + dX^2$. The weights at $t_1$ are those of Lemma 9.133.19, part 1:
$$W_1 = \delta - p\sqrt2 - p, \quad W_2 = \delta - 2p, \quad W_p = \gamma' - p^2\sqrt2 - p^2, \quad W_{2p} = \gamma' - 2p^2.$$
Put $A = \gamma' - p^2(1 + \sqrt2) = W_p$. The hypothesis of part 2 says $W_1 > A$. Now $\operatorname{acc}(dt_1^2) = \delta - p - p\sqrt2 = W_1$ (Lemma 9.137.2, proof of part 1), so $dt_1^2$ has finitely many points near $A$. Hence $f(t_1)$ satisfies (OA) with $\operatorname{acc}(f(t_1)) = A < 0$, by Lemma 9.137.2, part 1. Proposition 9.137.1 makes $f$ a polynomial maximizer with $\mu_f = A$. Also $W_2 > W_1 > A$ and $W_{2p} > W_p$, so $M(f) = \{p\}$, with $\beta_p = \gamma' - p^2\sqrt2 \notin p\Gamma$. Theorem 9.68.1 excludes a t-coordinate, as in Theorem 9.137.3.

Part 2, $p = 2$. Put $f = c''X^6 + dX^3$. Then $\operatorname{acc}(dt_1^3) = \delta - 2 - 4\sqrt2 = W_1$, and the hypothesis says $W_1 > A = \gamma' - 4 - 8\sqrt2$. The Hasse derivative $f^{[2]} = c''X^4 + dX$ gives two terms with the values $\gamma' - 8\sqrt2$ and $\delta - 2\sqrt2$. Since $\gamma' - \delta < 2 + 4\sqrt2 < 6\sqrt2$, the first is smaller, so $\beta_2 = \gamma' - 8\sqrt2 \notin 2\Gamma$ and $W_2 = A$. The other weights are $W_3 = \delta - 6 > W_1$, $W_4 = \gamma' - 4\sqrt2 - 8 > A$ and $W_6 = \gamma' - 12 > A$. So $M(f) = \{2\}$, and the argument of the odd case applies. $\square$

At the equality $\gamma' - \delta = p(p - 1)(1 + \sqrt2)$, resp. $2 + 4\sqrt2$, the weights $W_1$ and $W_p$ tie. Then $dt_1^2$ may cancel points near $A$, and the polynomial $f$ has $1$ in $M(f)$. Neither direction of the argument applies.

### Part C. Pairs of odd candidates

**Theorem 9.136.6 (pairs of odd candidates are not defect steps).** Let $c_1, c_2 \in h(K_0)$ be odd. Assume $\nu(c_1) < p^2(1 + \sqrt2)$ and $\nu(c_2) < -p/2$ if $p$ is odd, resp. $\nu(c_1) < 4 + 8\sqrt2$ and $\nu(c_2) < -1$ if $p = 2$. Put $D = c_1t_1^{2p}$ and $E = c_2t_2^{2p}$, resp. $D = c_1t_1^6$ and $E = c_2t_2^6$. Then $[D + E]_{N_2}$ is not a defect class.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct and checked Step 4 on truncations for $p \in \{3, 5\}$. We use the repair of the report: the sentence in Step 4 on why the support of $R_H(u)$ below $A - \eta$ is finite.

This statement is not in Lean.

*Proof.* Assume that $[D + E]_{N_2}$ is a defect class. By Lemma 9.28.2, $\wp(\theta) = D + E$ is a defect step over $N_2$.

Step 1: every shifted class is ramified. Let $a \in h(K_0)$. The class $[D - a]_{N_1}$ is not trivial, since otherwise $a \in [D]_{N_1}$, against Proposition 9.137.1, part 2. It is not a defect class. Otherwise Proposition 9.28.29 (Setting H and $\lambda_1 < \infty$) gives $c \in N_1$ with $N_1 = h(k(x, D - a - \wp(c)))$. Then (S1) holds for $D - a$, and for $D$ by Lemma 9.133.11, part 2, against Theorem 9.137.3. So $[D - a]_{N_1}$ is ramified. The same holds for $[E + a]_{E_2}$, with Proposition 9.28.29 over $E_2$, which needs only that $t_2$ is transcendental over $K_0$ with $\operatorname{dist}(t_2, K_0) < \infty$.

Step 2: the peeling never stops. By Step 1 with $a = 0$, Proposition 9.116.12 applies. Its elements $P_n$ lie in $K_0$, so by Step 1 the classes $[D - P_n]_{N_1}$ and $[E + P_n]_{E_2}$ are never trivial or defect classes. So the peeling never stops. Proposition 9.116.34 gives
$$R_H(D) = \sum_jc_jx^{v_j} + r_D, \qquad R_H(E) = -\sum_jc_jx^{v_j} + r_E,$$
with $v_j$ increasing to $v^* \le 0$, $c_j \ne 0$, and $r_D$, $r_E$ supported in $[v^*, 0)$.

Step 3: $\operatorname{acc}(R_H(D)) = \operatorname{acc}(R_H(E)) = v^*$. Below $v^*$ the support of $R_H(D)$ is $\{v_j\}$, which accumulates at $v^*$ and nowhere below. The same holds for $E$.

Step 4: $\operatorname{acc}(R_H(u)) = \operatorname{acc}(u)$ for $u = D, E$. Let $u \in H$ satisfy (OA) with $A = \operatorname{acc}(u) < 0$. By Definition 9.116.32, for $\gamma' < 0$ with $\gamma' \notin p\Gamma$, the coefficient of $R_H(u)$ at $\gamma'$ is $a_{\gamma'}$ plus the terms $a_{p^e\gamma'}^{p^{-e}}$ with $e \ge 1$. Take $\eta$ as in (OA) with also $A - \eta > pA$. For $\gamma' \in (A - \eta, A)$ and $e \ge 1$ we have $p^e\gamma' \le p\gamma' < pA$. The support of $u$ has finitely many points below $pA$, and each of them gives at most one $\gamma'$. So in $(A - \eta, A)$ the series $R_H(u)$ and $u$ have the same points and coefficients up to finitely many points, since $u$ has no points in $p\Gamma$ there. Below $A - \eta$ the support of $R_H(u)$ is finite. Indeed, each point $\gamma'$ of $\operatorname{supp}R_H(u)$ comes from a point $\gamma = p^e\gamma' \le \gamma'$ of $\operatorname{supp}(u)$, and each point of $\operatorname{supp}(u)$ gives at most one $\gamma'$. So below $A - \eta$ the series $R_H(u)$ has at most as many points as $\operatorname{supp}(u)$ has below $A - \eta$, and this number is finite by Lemma 4.2.15, part 1. Hence $\operatorname{acc}(R_H(u)) = A$. By Lemma 9.137.2 this applies to $u = D$ with $A = A_D$ and to $u = E$ with $A = A_E$.

Step 5, $p$ odd. By Steps 3 and 4, $A_D = v^* = A_E$. But $A_D \in \Gamma$, and $A_E = \nu(c_2) + p/2 \in \Gamma + 1/2$. This is a contradiction.

Step 5, $p = 2$. Now $A_D = A_E = v^* =: A$. The sum $R_H(D) + R_H(E)$ has no points below $v^*$, so $R_H(D)$ and $R_H(E)$ have the same points below $A$. By Step 4, $D$ and $E$ then have the same points in $(A - \eta, A)$ up to finitely many. By Lemma 9.137.2, part 2, the points of $D$ there are $A - 4\varepsilon^{l+1}$ for large $l$, up to finitely many. By part 4, the points of $E$ there are $A - (1 - 2\zeta_i)$ for large $i$, up to finitely many. So $4\varepsilon^{l+1} = 1 - 2\zeta_i$ for some $l$ and $i$, that is, $1 = 2\zeta_i + 4\varepsilon^{l+1} \in 2\Gamma$. But $2\Gamma = 2\mathbb{Z} + 2\mathbb{Z}\sqrt2$ does not contain $1$. This is a contradiction. $\square$

**Corollary 9.136.7 (HR for the odd pairs).** Let $\wp(\theta) = g$ be a defect step over $N_2$ whose class contains $c_1t_1^{2p} + c_2t_2^{2p}$ (resp. $c_1t_1^6 + c_2t_2^6$ for $p = 2$), with $c_1, c_2 \in h(K_0)$ odd, and with $\nu(c_2) \ne -1$ when $p = 2$. Then (S1) or (S2) holds for this separated form, and $N_2(\theta)$ is HR in the form (b) of Theorem 9.28.27.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct. It is relative to Corollary 9.28.28, through Theorem 9.133.12, part 1.

This statement is not in Lean.

*Proof.* Put $D = c_1t_1^{2p}$ and $E = c_2t_2^{2p}$ (resp. $t_1^6$, $t_2^6$). Equality with the thresholds is impossible, by Theorem 9.137.3 and the hypothesis for $p = 2$. If both $\nu(c_1)$ and $\nu(c_2)$ lie below the thresholds, Theorem 9.137.6 says that $[D + E]_{N_2} = [g]_{N_2}$ is not a defect class, against Lemma 9.28.2. So one of them lies above, and Theorem 9.137.3 gives (S1) or (S2). Choose $z \in N_2$ with $g - \wp(z) = D + E$. Theorem 9.133.12, part 1, applied to $\wp(\theta - z) = D + E$, gives HR in the form (b). $\square$

With Theorem 9.137.3, this closes the candidates of Remark 9.133.22 for odd coefficients.

### Part D. The tie class

**Theorem 9.136.8 (the tie class has (S1)).** Let $p$ be any prime, let $a \in h(K_0)$, and put $D = t_1^{p+1} - a^pt_1$ and $l = \nu(t_1 - a)$. Then $l < -p$, and $[D]_{N_1}$ contains $F(t_1)$ with $F \in h(K_0)[X]$ and $M(F) = \{1\}$. So (S1) holds, and every defect step whose class contains $D + E$ with $E \in E_2$ is HR in the form (b) of Theorem 9.28.27. More exactly:
1. if $l < -p - \varepsilon$, the bare polynomial $X^{p+1} - a^pX$ has $M = \{1\}$;
2. if $l = -p - \varepsilon$, it has $M = \{1, p\}$, and if $-p - \varepsilon < l < -p$, it has $M = \{p\}$;
3. if $l \ge -p - \varepsilon$, let $J \ge 1$ be the number of $j$ with $pe_j < l$, and put $y = t_1 - a$, $\tau' = \sum_{j < J}x^{e_j} \in K_0$ and $r = a - \tau'^p \in h(K_0)$. Then $\nu(r) \ge l$,
$$D = y^{p+1} + ry^p + \tau'y + \wp(\tau'y),$$
and $F(X) = \hat f(X - a)$ with $\hat f = Y^{p+1} + rY^p + \tau'Y$ has $M(F) = \{1\}$.

This settles the question at the end of Example 9.133.18, and the tie in Remark 9.133.22: the tie class is not a candidate for (O-sep).

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct and checked the identity as a polynomial identity over $\mathbb{F}_p$ and the weights on Hahn expansions for $p \in \{2, 3, 5, 7\}$ by exact computation. The research notes treat $a \in K_0$ with $l \in (-p - \varepsilon, -p)$. The extension to the endpoint $l = -p - \varepsilon$ and to $a \in h(K_0)$ comes from the report.

This statement is not in Lean.

*Proof.* The bound. We have $\nu(t_1 - a) \le \operatorname{dist}(t_1, h(K_0)) = -p$. If $\nu(t_1 - a) = -p$, choose $a' \in K_0$ with $\nu(a - a') > -p$, which is possible because $K_0$ is dense in $h(K_0)$. Then $\nu(t_1 - a') = -p$, and the supremum $\lambda_1 = -p$ is attained over $K_0$, against Lemma 4.2.15, part 2. So $l < -p$.

The bare polynomial. Let $f = X^{p+1} - a^pX$. As in Example 9.133.10, the only nonzero Hasse derivatives of order at least $1$ are $f^{[1]} = X^p - a^p$, $f^{[p]} = X$ and $f^{[p+1]} = 1$. At $t_1$, $\beta_1 = \nu(t_1^p - a^p) = pl$, $\beta_p = -p\sqrt2$ and $\beta_{p+1} = 0$. So the weights are
$$w_1 = pl - p, \qquad w_p = -p\sqrt2 - p^2, \qquad w_{p+1} = -p^2 - p.$$
Always $w_p < w_{p+1}$. And $w_1 < w_p$ if and only if $l < 1 - p - \sqrt2 = -p - \varepsilon$. This gives parts 1 and 2. In part 1, Lemma 9.133.11, part 1, gives (S1).

The recentering. Let $l \ge -p - \varepsilon$. Since $-p - \varepsilon > -p\sqrt2 = pe_0$, we have $J \ge 1$. Since $pe_j$ increases to $-p > l$, $J$ is finite. In $H$, the terms of $t_1$ below $-p$ are the $x^{pe_j}$, because $e_j \ge -\sqrt2 > -p$. Since $\nu(t_1 - a) = l$, the series $a$ has the same terms as $t_1$ below $l$, that is, the $x^{pe_j}$ with $j < J$. These are the terms of $\tau'^p$. So $\nu(r) = \nu(a - \tau'^p) \ge l$. Also $\nu(\tau') = e_0 = -\sqrt2$. Now $t_1^{p+1} - a^pt_1 = t_1(t_1 - a)^p$, so
$$D = (y + a)y^p = y^{p+1} + ry^p + (\tau'y)^p = y^{p+1} + ry^p + \tau'y + \wp(\tau'y).$$
Since $\tau'y \in N_1$, $D$ is congruent to $\hat f(y) = F(t_1)$ modulo $\wp(N_1)$, and $F \in h(K_0)[X]$.

The Hasse derivatives of $\hat f$ of order $j$ with $2 \le j \le p - 1$ vanish, because $\binom{p+1}j$ and $\binom pj$ vanish modulo $p$. The others are
$$\hat f^{[1]} = Y^p + \tau', \qquad \hat f^{[p]} = Y + r, \qquad \hat f^{[p+1]} = 1.$$
For $p = 2$ all three indices $1, 2, 3$ occur, and the formulas are the same. Hasse derivatives commute with translation, so $\beta_j(F)$ at $t_1$ equals $\nu(\hat f^{[j]}(y))$. Now:
- $\beta_1 = \nu(y^p + \tau') = pl$, since $pl < -p^2 < -\sqrt2 = \nu(\tau')$, so $w_1 = pl - p$;
- $\beta_p = \nu(y + r) \ge l$, so $w_p \ge l - p^2$;
- $w_{p+1} = -(p + 1)p$.

Then $w_1 - w_p \le (p - 1)(l + p) < 0$ and $w_1 - w_{p+1} = p(l + p) < 0$. So $M(F) = \{1\}$, and Lemma 9.133.11, part 1, gives (S1). HR follows from Theorem 9.133.12, part 1. $\square$

So the bare representative has the dominant index $p$ with $\beta_p \in p\Gamma$ in the range of Example 9.133.18, and a shift by $\wp$ of the polynomial $\tau'(t_1 - a)$ of degree one moves the dominant index to $1$. The lower bound on $l$ is used only to get $J \ge 1$.

### Part E. The structure of an infinite peeling

**Lemma 9.136.9 (the exact supremum of an infinite peeling).** Work in Setting H. Let $\wp(\theta) = D + E$ be a defect step over $N_2$ with $D \in N_1$, $E \in E_2$, and $[D]_{N_1}$ and $[E]_{E_2}$ both ramified. Assume that the peeling never stops, with the limit $v^*$. Then:
1. $\operatorname{acc}(R_H(D)) = v^*$;
2. for each $y \in N_1$, $\operatorname{dist}(D - \wp(y), K_0) = \min(v^*, p\operatorname{acc}(h_D - y))$;
3. $\sup_{y \in N_1}\operatorname{acc}(h_D - y) = \delta_D$, so $s_1(D) = \min(v^*, p\delta_D)$;
4. $v^* \le p\delta_D$ and $s_1(D) = v^*$. The supremum $s_1(D)$ is attained if and only if $v^* < p\delta_D$, or $v^* = p\delta_D$ and $\operatorname{acc}(h_D - y) = \delta_D$ for some $y \in N_1$.

The same holds for $E$, with $E_2$ in the place of $N_1$.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct with one repair. We use the repair: part 2 in the case $v^* = 0$ and $\operatorname{acc}(h_D - y) \ge 0$.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.116.34, below $v^*$ the support of $R_H(D)$ is $\{v_j\}$, with $v_j$ increasing to $v^*$.

(2) Put $w = h_D - y$ and $b = \operatorname{acc}(w)$. Then $D - \wp(y) = R_H(D) + \wp(w) = R_H(D) + w^p - w$. The support of $R_H(D)$ is negative and outside $p\Gamma$, with the accumulation point $v^*$.
- $b \ge 0$ and $v^* < 0$. Take $c$ with $v^* < c < 0$. Then $w$ and $w^p$ have finitely many points below $c$. So the accumulation of $R_H(D)$ at $v^*$ survives, nothing accumulates below it, and the value is $v^* = \min(v^*, pb)$.
- $b \ge 0$ and $v^* = 0$. Below any $c < 0$ all three series have finitely many points, so $\operatorname{acc}(D - \wp(y)) \ge 0$. If it were positive, $D - \wp(y)$ would have finitely many negative support points, and then $R_H(D - \wp(y))$ would have finite support by Definition 9.116.32. But $R_H(D - \wp(y)) = R_H(D)$ by Lemma 9.116.33, part 2, and this has infinite support by Proposition 9.116.34. So the value is $0 = \min(v^*, pb)$.
- $b < 0$. Then $pb < b$, and $w$ has finitely many points near $pb$. If $pb < v^*$, the points of $w^p$ near $pb$ survive and nothing accumulates below $pb$, so the value is $pb$. If $pb > v^*$, the points of $R_H(D)$ near $v^*$ survive, so the value is $v^*$. If $pb = v^*$, the points of $R_H(D)$, outside $p\Gamma$, and those of $w^p$, in $p\Gamma$, do not cancel, so the value is $v^*$.

Lemma 4.2.15, part 2, turns $\operatorname{acc}$ into $\operatorname{dist}$.

(3) Since $y + K_0 \subseteq N_1$, $\operatorname{acc}(h_D - y) = \operatorname{dist}(h_D - y, K_0) \le \operatorname{dist}(h_D, N_1) = \delta_D$. Also $\operatorname{acc}(h_D - y) \ge \nu(h_D - y)$, and the supremum of $\nu(h_D - y)$ over $y \in N_1$ is $\delta_D$. The formula for $s_1(D)$ follows from part 2.

(4) Let $n \ge 0$. By Proposition 9.116.12, part 3, $[D - P_n]_{N_1}$ is ramified with the supremum $v_n$. By Lemma 9.28.1, part 3, it contains an element $D_n$ with $\nu(D_n) = v_n$. Then $D_n + P_n \in [D]_{N_1}$, and $\operatorname{dist}(D_n + P_n, K_0) = \operatorname{dist}(D_n, K_0) \ge \nu(D_n) = v_n$, since $P_n \in K_0$. So $s_1(D) \ge v_n$ for each $n$, and $s_1(D) \ge v^*$. With part 3, $\min(v^*, p\delta_D) \ge v^*$, so $v^* \le p\delta_D$ and $s_1(D) = v^*$. The claim on attainment follows from part 2. $\square$

Lemma 9.137.9 complements Lemma 9.133.13. That lemma gives $s_1(D) \le v^*$ and $v^* \le p\delta_D$, the second through Theorem 9.127.6. Lemma 9.137.9 adds the equality $s_1(D) = v^*$, the formula of part 2, and a second proof of $v^* \le p\delta_D$ from Proposition 9.116.12, part 3, alone.

**Lemma 9.136.10 (distances lie in $\Gamma$ or in $\Gamma + 1/2$).** Let $u \in N_1$ with $\operatorname{dist}(u, K_0) < \infty$. Then $\operatorname{dist}(u, K_0) \in \Gamma$. Let $u \in E_2$ with $\operatorname{dist}(u, K_0) < \infty$. Then $\operatorname{dist}(u, K_0) = \beta + p^e/2$ with $\beta \in \Gamma$ and $e \ge 0$. So it lies in $\Gamma + 1/2$ if $p$ is odd.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Let $u \in N_1$. By Lemma 4.2.29 there is $f \in K_0[X]$ with $\nu(u - f(t_1)) > \operatorname{dist}(u, K_0)$. By Lemma 4.2.15, part 4, $\operatorname{dist}(f(t_1), K_0) = \operatorname{dist}(u, K_0)$. So $f$ is not constant. By Lemma 4.2.26 this distance is $\min_j(\beta_j(f) + j\lambda_1)$, with $\beta_j(f) \in \Gamma$ and $\lambda_1 = -p \in \Gamma$. For $u \in E_2$ the same argument gives $\beta_j(f) + j/2$ at an index $j \in M(f)$, and $j$ is a power $p^e$ by Lemma 4.2.27. The pair $(K_0, t_2)$ is admissible by Lemma 4.2.28, so these lemmas apply. $\square$

**Theorem 9.136.11 (one side is a boundary case).** Let $p$ be odd. Let $\wp(\theta) = D + E$ be as in Lemma 9.137.9, with an infinite peeling and the limit $v^*$. Then $s_1(D)$ or $s_1(E)$ is not attained. So that side is a boundary case: for instance on the $E$ side, $v^* = p\delta_E$ and $\operatorname{acc}(h_E - y) < \delta_E$ for every $y \in E_2$. If $D$ satisfies (OA) with $\operatorname{acc}(D) < 0$, then $s_1(D)$ is attained, $v^* = \operatorname{acc}(D) \in \Gamma$, and the $E$ side is the boundary side.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Assume that both suprema are attained. By Lemma 9.137.9, part 4, $v^* = \operatorname{dist}(D', K_0)$ for some $D' \in [D]_{N_1}$, and $v^* = \operatorname{dist}(E', K_0)$ for some $E' \in [E]_{E_2}$. By Lemma 9.137.10 the first lies in $\Gamma$ and the second in $\Gamma + 1/2$. This is a contradiction. A side that is not attained has $v^* = p\delta$ and no $y$ with $\operatorname{acc}(h - y) = \delta$, by Lemma 9.137.9, part 4. If $D$ satisfies (OA) with $\operatorname{acc}(D) < 0$, Proposition 9.137.1 makes $D$ a maximizer. So $s_1(D) = \operatorname{acc}(D)$ is attained, and $v^* = \operatorname{acc}(D)$ by Lemma 9.137.9, part 4. $\square$

For $p = 2$ the number $p^e/2$ lies in $\Gamma$ for $e \ge 1$, and Theorem 9.137.11 does not hold as stated. Theorem 9.137.6 used the explicit points of $t_2^6$ instead.

### Part F. The open case that remains

By Theorems 9.137.3, 9.137.6 and 9.137.8, the candidates of Section 9.133 that remain open for odd coefficients are pairs in which only one side has the shape of a candidate. We take the $D$ side.

(O-sep-odd) $D = c_1t_1^{2p}$ with $c_1 \in h(K_0)$ odd and $\nu(c_1) < p^2(1 + \sqrt2)$, resp. $D = c_1t_1^6$ with $\nu(c_1) < 4 + 8\sqrt2$ for $p = 2$. So (S1) fails by Theorem 9.137.3. And $E \in E_2$ such that $\wp(\theta) = D + E$ is a defect step over $N_2$ and (S2) fails.

**Proposition 9.136.12 (necessary conditions for (O-sep-odd)).** Let $D$ and $E$ be as in (O-sep-odd), and write $c_1 = c_{1,0}x^{\nu(c_1)} + c'$ with $c_{1,0} \in k^\times$ and $\nu(c') > \nu(c_1)$. Then:
1. for every $a \in h(K_0)$ the classes $[D - a]_{N_1}$ and $[E + a]_{E_2}$ are ramified, and the peeling never stops;
2. $v^* = A_D$, which lies in $\Gamma \setminus p\Gamma$;
3. $R_H(E)$ agrees with $-R_H(D)$ below $A_D$. So $R_H(E)$ has the points $A_D - p^2\varepsilon^{k+1}$ for all large $k$, with the coefficient $-2c_{1,0}$, for $p$ odd, resp. the points $A_D - 4\varepsilon^{k+1}$ with the coefficient $-c_{1,0}$ for $p = 2$;
4. for $p$ odd, the $E$ side is the boundary side: $p\delta_E = A_D$, and $\operatorname{acc}(h_E - y) < \delta_E$ for every $y \in E_2$. The frame supremum of $[E]_{E_2}$ over $h(K_0)$ is $A_D < 0$ and is not attained;
5. for $p$ odd, $\operatorname{acc}(E) = p\operatorname{acc}(h_E) < A_D$. So the least accumulation point of $\operatorname{supp}(E)$ lies strictly below $A_D$;
6. $[E]_{E_2}$ contains no $c_2t_2^{2p}$ with $c_2$ odd (resp. no $c_2t_2^6$ with $c_2$ odd and $\nu(c_2) \ne -1$ for $p = 2$), and no $f(t_2)$ with $f \in h(K_0)[X]$ and $M(f) = \{1\}$.

Whether such an $E$ exists is open.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct. Part 5 is the addition of the report.

This statement is not in Lean.

*Proof.* (1) The $D$ side is Step 1 of the proof of Theorem 9.137.6, which uses only $D$. On the $E$ side, let $a \in h(K_0)$. If $[E + a]_{E_2}$ were a defect class, Proposition 9.28.29 over $E_2$ and Lemma 9.133.11, part 2, would give (S2). If it were trivial, then $g \equiv D - a$ modulo $\wp(N_2)$, and the ramified class $[D - a]_{N_1}$ has an element of negative value outside $p\Gamma$. This element would lie in $[g]_{N_2}$, which would then be ramified by Lemma 9.28.1, parts 3 and 4, against Lemma 9.28.2. So $[E + a]_{E_2}$ is ramified. The elements $P_n$ of the peeling lie in $K_0$, so the peeling never stops. This is also Theorem 9.133.12, part 3.

(2) By Lemma 9.137.2, $D$ satisfies (OA) with $\operatorname{acc}(D) = A_D < 0$. Proposition 9.137.1 gives $s_1(D) = A_D$, and Lemma 9.137.9, part 4, gives $s_1(D) = v^*$. Since $c_1$ is odd and $p^2(1 + \sqrt2) \in p\Gamma$, resp. $4 + 8\sqrt2 \in 2\Gamma$, $A_D \notin p\Gamma$.

(3) By Proposition 9.116.34, $R_H(D) + R_H(E)$ has no points below $v^* = A_D$. By Step 4 of the proof of Theorem 9.137.6, $R_H(D)$ and $D$ have the same points and coefficients near $A_D$, up to finitely many. Lemma 9.137.2, parts 1 and 2, gives the points of $D$ there, with the coefficients $2c_{1,0}$, resp. $c_{1,0}$.

(4) By Theorem 9.137.11 the $E$ side is not attained, so $v^* = p\delta_E$ and no $y$ attains $\delta_E$ (Lemma 9.137.9, part 4). The frame supremum of $[E]_{E_2}$ over $h(K_0)$ is $s_1(E) = v^* = A_D$. This also shows again that (S2) fails: a t-coordinate in the class would attain the frame supremum, by Proposition 9.32.3, part 3.

(5) Lemma 9.137.9, part 2, with $y = 0$ on the $E$ side gives $\operatorname{dist}(E, K_0) = \min(A_D, p\operatorname{acc}(h_E))$. By Lemma 9.137.10 this number lies in $\Gamma + 1/2$, so it is not $A_D \in \Gamma$. Hence $\operatorname{acc}(E) = \operatorname{dist}(E, K_0) = p\operatorname{acc}(h_E) < A_D$.

(6) Let $[E]_{E_2}$ contain $c_2t_2^{2p}$ (resp. $c_2t_2^6$) with $c_2$ odd, and $\nu(c_2) \ne -1$ if $p = 2$. By Theorem 9.137.3 the value $\nu(c_2)$ is not equal to the threshold. If it lies above, (S2) holds, against the hypothesis. If it lies below, $[D + E]_{N_2} = [D + c_2t_2^{2p}]_{N_2}$ is not a defect class by Theorem 9.137.6, against Lemma 9.28.2. The last claim is Lemma 9.133.11, part 1. $\square$

For $p = 2$ the case $E \equiv c_2t_2^6$ with $\nu(c_2) = -1$ is not excluded. There $A_E = 0$, and Proposition 9.137.1 does not apply.

**Remark 9.136.13 (a test on supports).** Part 3 of Proposition 9.137.12 asks $R_H(E)$ to copy the points $A_D - p^2\varepsilon^{k+1}$ of $R_H(D)$. One may ask whether the parity argument of Theorem 9.137.6 already excludes this for $E$ of degree two in $t_2$. It does not, by support arithmetic alone. For $E$ a polynomial in $t_2$, the points of $E$ just below a non-least accumulation point of $\operatorname{supp}(E)$ can have the form of that point minus a sum $\eta_a + \eta_b$, where $\eta_i = 1/2 - \zeta_i$. For instance $\nu(c) + 1 = \nu(c) + 1/2 + 1/2$ is approached by sums of two $\eta$. A computation for $p = 3$ builds $16$ distinct values $\zeta$ in $\Gamma$ with $0 < \zeta < 1/2$, increasing, such that each $9\varepsilon^{k+1}$ with $3 \le k \le 13$ equals $\eta_a + \eta_b$ for some $a, b$. When $k + 1$ is even, one $\eta$ equals $9\varepsilon^{k+1}/2$, which lies in $\Gamma$. When $k + 1$ is odd, the pair is $(9\varepsilon^{k+1} \pm \sqrt2\varepsilon^{k+2})/2$. So the points of $\Gamma \setminus p\Gamma$ that part 3 asks for are compatible with the supports of $t_2$.

The test models only a non-least accumulation point of $\operatorname{supp}(E)$. It does not model the folding of $R_H$, the coefficient condition $-2c_{1,0}$ of part 3, or the strict inequality of part 5. It does not produce a defect step, and it says nothing on the existence of $E$.

Status: a computation of this project from the sep2g research notes, checked by the referee report on them, which reproduced it and asked for this framing.

### Part G. Separation at total degree two

Section 9.116 calls a pair $(a, b)$ with $N_2 = h(k(x, a, b))$ a presentation of $N_2$. A class is separated in the presentation $(a, b)$ if it contains $D' + E'$ with $D' \in h(k(x, a))$ and $E' \in h(k(x, b))$.

**Proposition 9.136.14 (separation at total degree two).** Let $p$ be odd, and let $[g]_{N_2}$ contain $G(t_1, t_2)$ with $G \in h(K_0)[T_1, T_2]$ of total degree at most $2$. Then $g$ is separated in a presentation $(s_1, s_2)$ that comes from $(t_1, t_2)$ by an invertible linear change over $h(K_0)$.

Status: a result of this project from the sep2g research notes, checked by the referee report on them, which found it correct and checked the identities over $\mathbb{F}_p$ for $p \in \{3, 5, 7, 11, 13\}$ on random coefficients.

This statement is not in Lean.

*Proof.* Write $G = \alpha T_1^2 + \beta T_1T_2 + \gamma T_2^2 + L(T_1, T_2) + c$ with $L$ linear and $c$ constant. Since $p$ is odd, $2$ is invertible.
- If $\alpha \ne 0$, put $s_1 = t_1 + (\beta/2\alpha)t_2$ and $s_2 = t_2$. Then $\alpha T_1^2 + \beta T_1T_2 + \gamma T_2^2 = \alpha S_1^2 + (\gamma - \beta^2/4\alpha)S_2^2$ under $S_1 = T_1 + (\beta/2\alpha)T_2$, $S_2 = T_2$. The linear part stays linear in $(s_1, s_2)$.
- If $\alpha = 0$ and $\gamma \ne 0$, exchange the roles of $t_1$ and $t_2$.
- If $\alpha = \gamma = 0$, put $s_1 = t_1 + t_2$ and $s_2 = t_1 - t_2$. Then $t_1t_2 = (s_1^2 - s_2^2)/4$.

In each case $G(t_1, t_2) = D'(s_1) + E'(s_2)$ with polynomials $D'$, $E'$ over $h(K_0)$. The change is invertible over $h(K_0)$, so $h(k(x, s_1, s_2))$ contains $h(K_0)$, $t_1$ and $t_2$. Hence it is $N_2$, and $(s_1, s_2)$ is a presentation. $\square$

For defect steps the separation is already known. A representative of total degree at most $2$ has degree at most $2 < p$ in $t_2$ over $N_1$. So Proposition 9.26.18 says that the step is of the first or the second kind (Definition 9.26.17). The first kind puts an element of $N_1$ in the class, which is separated with $E' = 0$. The second kind gives (a), and Proposition 9.133.26, part 1, then gives a separated form with (S1) in some presentation. Proposition 9.137.14 adds two things: the explicit linear change, and a statement for every class, not only for defect classes. It does not use the t-element property of $t_2$. The background fact that every class contains some $G(t_1, t_2)$ with $G$ over $K_0$ is Proposition 9.133.24, and that fact does need $t_2$ to be a t-element over $N_1$.

**Remark 9.136.15 (what each result uses).**
- Proposition 9.137.1, Lemma 9.137.9 and Lemma 9.137.10 hold on any data in Setting H. Lemma 9.137.9 needs an infinite peeling and no t-element hypothesis. Lemma 9.137.10 needs only the admissible pairs and Lemmas 4.2.26 to 4.2.29.
- Lemma 9.137.2 uses the explicit $t_1$ and $t_2$ of Theorem 9.28.23. So do the numbers in Theorems 9.137.3, 9.137.6 and 9.137.8.
- Theorem 9.137.3 and Corollary 9.137.5 use Proposition 9.137.1, Lemma 9.137.2, Theorem 9.68.1 (any frame), Lemma 9.32.2, part 2, and Lemma 9.133.11. On other data in Setting H the same proof decides (S1) for every class with (OA), $A < 0$ and a bare polynomial with an index $j \ge 2$ in $M$ and $\beta_j \notin p\Gamma$.
- Theorem 9.137.6 uses Theorem 9.137.3, Propositions 9.28.29, 9.116.12 and 9.116.34, and the arithmetic of $A_D$ and $A_E$. On other data it holds whenever $\operatorname{acc}(R_H(D))$ and $\operatorname{acc}(R_H(E))$ are forced to differ.
- Theorem 9.137.8 uses the Hahn expansion of $t_1$ and the value $\nu(t_1 - a)$ through the terms of $t_1$ below $-p$. So it uses Setting H on these data. The recentering idea itself needs only that $a$ has the terms of $t_1$ below $l$, and that these terms are $p$-th powers in $K_0$.
- Theorem 9.137.11 uses Lemmas 9.137.9 and 9.137.10 and the fact that $p^a\lambda_1 - p^b\lambda_2 \notin \Gamma$ for all $a, b \ge 0$. This fails for $p = 2$ on these data.
- Proposition 9.137.14 needs only $p$ odd.

No result of this section uses the t-element property of $t_2$. Proposition 9.137.14 relies on Proposition 9.133.24 for its context only, and that proposition does use it. Proposition 9.28.29 over $E_2$, used in Theorem 9.137.6, does not need it.

Status: a reading of the proofs, checked by the referee report on the sep2g research notes.

### Worked examples

**Example 9.136.16 (the threshold for $p = 3$ on the $N_1$ side).** Let $p = 3$. The threshold of Theorem 9.137.3, part 1, is $9 + 9\sqrt2 \approx 21.728$.
- $c_1 = x_1^{20}$. Then $\nu(c_1) = 20 \notin 3\Gamma$, so $c_1$ is odd, and $20 < 21.728$. So (S1) fails for $[x_1^{20}t_1^6]_{N_1}$. The accumulation point is $A_D = 20 - 9 - 9\sqrt2 \approx -1.728$.
- $c_1 = x_1^{21} = (x_1^7)^3$. This coefficient is even. The class contains $x_1^7t_1^2$, since $x_1^{21}t_1^6 = \wp(x_1^7t_1^2) + x_1^7t_1^2$. The weights of $X^2$ at $t_1$ give $M = \{1\}$, so (S1) holds, as in Lemma 9.133.19.
- $c_1 = x_1^{21} + x_1^{20}$. Take $d = x_1^7$. Then $c'' = x_1^{20}$, $\gamma' = 20$ and $\delta = 7$. So $\gamma' - \delta = 13 < 6 + 6\sqrt2 \approx 14.485$, and Corollary 9.137.5, part 2, says that (S1) fails.
- $c_1 = x_1^6 + x_1^{20}$. Take $d = x_1^2$. Then $c'' = x_1^{20}$, $\delta = 2$, and $\gamma' - \delta = 18 > 14.485$. Corollary 9.137.5, part 1, says that (S1) holds.

The last two cases have the same odd part $x_1^{20}$. The even part decides the answer.

**Example 9.136.17 (the $E$ side, and a pair).** Let $p = 3$ and $c_2 = x_1^{-2}$. Then $\nu(c_2) = -2$ is odd and $-2 < -3/2$, so (S2) fails for $[x_1^{-2}t_2^6]_{E_2}$, with $A_E = -2 + 3/2 = -1/2$. Now put $D = x_1^{20}t_1^6$ and $E = x_1^{-2}t_2^6$. Both are odd candidates below their thresholds. By Theorem 9.137.6, $[D + E]_{N_2}$ is not a defect class. Here the obstruction is visible: $A_D \approx -1.728$ lies in $\Gamma$, and $A_E = -1/2$ does not.

**Example 9.136.18 (the tie at the endpoint, $p = 2$).** Let $p = 2$, so $pe_0 = -2\sqrt2$ and $pe_1 = -2 - 2\varepsilon^2 = -8 + 4\sqrt2 \approx -2.343$. Put $a = x_2^{-2} + x_1^{-1}x_2^{-1}$. The series $t_1$ starts with $x^{pe_0} = x_2^{-2}$, and its next term lies at $pe_1 \approx -2.343$. The term $x_1^{-1}x_2^{-1}$ sits at $-1 - \sqrt2 \approx -2.414$, below $pe_1$. So $l = \nu(t_1 - a) = -1 - \sqrt2 = -p - \varepsilon$, which is the endpoint of Theorem 9.137.8, part 2.
- The bare weights are $w_1 = pl - p = -4 - 2\sqrt2$, $w_2 = -2\sqrt2 - 4$ and $w_3 = -6$. So $M = \{1, 2\}$.
- Here $J = 1$, $\tau' = x^{e_0} = x_2^{-1}$, and $r = a - \tau'^2 = x_1^{-1}x_2^{-1}$, with $\nu(r) = l$.
- After recentering, $w_1 = -4 - 2\sqrt2 \approx -6.83$. Next, $y + r = t_1 - x_2^{-2}$ has the value $pe_1 = -8 + 4\sqrt2$, so $w_2 = -8 + 4\sqrt2 - 4 = -12 + 4\sqrt2 \approx -6.34$. Finally $w_3 = -6$. So $M = \{1\}$, and (S1) holds.

**Example 9.136.19 (total degree two, $p = 3$).** Let $p = 3$ and $G = T_1^2 + T_1T_2 + T_2^2$. Then $\alpha = 1$ and $\beta/2\alpha = 1/2 = 2 = -1$ in $\mathbb{F}_3$. So $s_1 = t_1 - t_2$, and $\gamma - \beta^2/4\alpha = 1 - 1/4 = 1 - 1 = 0$. Indeed $t_1^2 + t_1t_2 + t_2^2 = (t_1 - t_2)^2$ in characteristic $3$, and the class of $G(t_1, t_2)$ lies in $h(k(x, s_1))$. For $G = T_1T_2$ the third case gives $t_1t_2 = (s_1^2 - s_2^2)/4 = s_1^2 - s_2^2$, since $4 = 1$ in $\mathbb{F}_3$.

**Example 9.136.20 (the threshold for $p = 5$).** For $p = 5$ the threshold is $25(1 + \sqrt2) \approx 60.355$. The coefficient $x_1^{59}$ is odd, since $59 \notin 5\Gamma$, and it lies below the threshold. So $[x_1^{59}t_1^{10}]_{N_1}$ has no (S1). The coefficient $x_1^{61}$ is odd and lies above the threshold, so $[x_1^{61}t_1^{10}]_{N_1}$ has (S1) by Corollary 9.133.20. The coefficient $x_1^{60} = (x_1^{12})^5$ is even, and Corollary 9.137.5 applies to it only after a choice of $d$.

### What stays open

1. (O-sep-odd). On the data of Theorem 9.28.23, is there $E \in E_2$ such that $c_1t_1^{2p} + E$ (resp. $c_1t_1^6 + E$) is a defect step without (S2), with $c_1$ odd below the threshold? Proposition 9.137.12 gives the necessary conditions: the peeling is infinite with $v^* = A_D$, $R_H(E)$ copies $-R_H(D)$ below $A_D$, and for $p$ odd the $E$ side is a boundary case that is not attained, with $\operatorname{acc}(E) < A_D$. If no such $E$ exists, the $D$ side of an (O-sep) example is never of odd type.
2. Even coefficients. Corollary 9.137.5 decides (S1) once $c_1 - d^p$ is odd for some $d$ and there is no tie. Open: the tie $\gamma' - \nu(d) = p(p - 1)(1 + \sqrt2)$ (resp. $2 + 4\sqrt2$), and coefficients $c_1$ for which $c_1 - d^p$ is never odd with $\gamma'$ below the threshold. The same questions stand on the $E$ side. There the analogue of Corollary 9.137.5 holds by the same proof, with $c_2t_2^{2p} = c''t_2^{2p} + dt_2^2 + \wp(dt_2^2)$, $W_1 = \delta + 1/2$ and $A = \gamma' + p/2$. The cases with $\nu(c_2) \in p\Gamma$ that this does not decide, and its tie, are open.
3. The case $p = 2$. The boundary value $\nu(c_2) = -1$ of Theorem 9.137.3, part 4, where $A_E = 0$. Also an infinite peeling with both sides attained, which Theorem 9.137.11 excludes only for $p$ odd.
4. Tie-type classes other than $t_1^{p+1} - a^pt_1$: classes whose bare maximizer has $M = \{p^e\}$ with $\beta_{p^e} \in p\Gamma$. Theorem 9.137.8 suggests that a recentering always works for them. This is a conjecture without proof.
5. Whether the peeling of $ct_1^{p+1} + E$ stops. HR for it is known (Corollary 9.133.5, Proposition 9.28.44).
6. (O3). Whether every class has a separated form in some presentation. For $p$ odd this is open beyond total degree $2$. For $p = 2$ it is open already at total degree $2$, for instance for the mixed term $t_1t_2$, because Proposition 9.137.14 needs $2$ to be invertible.
7. (O4). Data in Setting H outside the list of Remark 9.127.25, and all data outside Setting H. Proposition 9.137.1 and Lemmas 9.137.9 and 9.137.10 hold in Setting H. Theorems 9.137.6 and 9.137.11 need the arithmetic separation of the accumulation points.
8. Items 5 to 11 of the list "What stays open" of Section 9.133: HR in the general form and (Alt1'), steps outside (N1), Q-EG for partners that are not homogeneous, $D = \infty$ outside Setting H and the twisted case $q = p^a$, the properties (E) for an explicit $t_\kappa$, Question 9.28.43, and the independence of $(t_1, t_2 - c)$.

### Exercises

1. Let $p = 3$. List the four smallest points of $\operatorname{supp}(t_1^6)$ below $-9 - 9\sqrt2$, with their coefficients. *Hint.* Use Lemma 9.137.2, part 1, with $k = 0, 1, 2, 3$.
2. Show that the conclusion of Proposition 9.137.1 fails for $u_0 = t_1$, and find the hypothesis that fails. *Hint.* $\operatorname{acc}(t_1) = -p$, the points of $t_1$ just below $-p$ are the $pe_j \in p\Gamma$, and $t_1 - \wp(\sigma) = 0$ with $\sigma \in H$.
3. Check the weights in the proof of Theorem 9.137.3, part 2, by Lucas' theorem modulo $2$. Which Hasse derivatives of $X^6$ vanish?
4. Let $p = 3$ and $c_1 = x_1^{22}$. Is $c_1$ odd? Does $[c_1t_1^6]_{N_1}$ have (S1)? *Hint.* $22 \notin 3\Gamma$ and $22 > 9 + 9\sqrt2$.
5. Let $p = 3$ and $c_1 = x_1^{18} + x_1^{20}$. Use Corollary 9.137.5 with $d = x_1^6$ to decide (S1). *Hint.* $\gamma' - \delta = 14$.
6. In the proof of Theorem 9.137.8, show that the Hasse derivatives of $\hat f = Y^{p+1} + rY^p + \tau'Y$ of order $2$ to $p - 1$ vanish. *Hint.* $\binom{p+1}{j} \equiv 0$ and $\binom pj \equiv 0$ modulo $p$ for $2 \le j \le p - 1$.
7. Let $p = 3$ and $a = x^{pe_0} + x^{pe_1} + x^{-2-\sqrt2}$. Compute $l$, $J$, $\tau'$ and $r$, and the set $M$ of the bare polynomial. *Hint.* $pe_1 = -3 - 3\varepsilon^2 \approx -3.515$, $pe_2 = -3 - 3\varepsilon^3 \approx -3.213$, and $-2 - \sqrt2 = -p - \varepsilon$ lies between them.
8. Explain why Theorem 9.137.11 fails for $p = 2$ as stated. *Hint.* Lemma 9.137.10 gives $\beta + 2^e/2$, and $2^e/2 \in \Gamma$ for $e \ge 1$.
9. Let $p = 5$ and $G = 2T_1^2 + T_1T_2$. Find $s_1$ and $s_2$ as in Proposition 9.137.14. *Hint.* $\beta/2\alpha = 1/4 = 4$ in $\mathbb{F}_5$.
10. Prove the analogue of Corollary 9.137.5 on the $E$ side for $p$ odd. *Hint.* $W_1 = \delta + 1/2$ and $A = \gamma' + p/2$. The weights of $c''X^{2p} + dX^2$ at $t_2$ with $\lambda = 1/2$ are $\delta + 1/2$, $\delta + 1$, $\gamma' + p/2$ and $\gamma' + p$.

### What this section does not prove

1. It does not decide (O-sep-odd). It gives only necessary conditions.
2. It does not decide (S1) for even coefficients at the tie of Corollary 9.137.5, nor for coefficients whose odd part lies above the threshold for every choice of $d$.
3. It does not treat $p = 2$ with $\nu(c_2) = -1$.
4. It does not prove HR for all of cell 2. Corollary 9.137.7 covers only defect steps whose class contains a pair of odd candidates.
5. It does not prove that recentering works for tie-type classes other than $t_1^{p+1} - a^pt_1$.
6. It does not give separation beyond total degree $2$, nor for $p = 2$.
7. No statement here is in Lean.

### The next step

The open case is (O-sep-odd). Proposition 9.137.12 makes it narrow: the $E$ side must be a boundary case that is not attained, its accumulation must lie strictly below $A_D$, and $R_H(E)$ must copy the odd points of $R_H(D)$ with the coefficient $-2c_{1,0}$. A next step is to test these conditions on $E$ of degree two in $t_2$, now with the folding of $R_H$ and the coefficients, not only the supports of Remark 9.137.13. A second step is the tie of Corollary 9.137.5, where a shift by $\wp$ of a polynomial in $t_1$ with three terms may decide (S1).

### Status

- All the numbered results of this section are new in this handbook. They are results of this project from the sep2g research notes, checked by the referee report on them, which found no gap and nothing false among the results that we use. We state only the results that the report lists as safe for the handbook. No statement is in Lean.
- The repairs of the referee report, which we apply: the "if" direction of Theorem 9.137.3 is Corollary 9.133.20 extended to $h(K_0)$, and the "only if" direction holds for every shift, with the second route of Remark 9.137.4; Step 4 of Theorem 9.137.6 says why the support of $R_H(u)$ below $A - \eta$ is finite; Theorem 9.137.8 covers the endpoint $l = -p - \varepsilon$ and every $a \in h(K_0)$; Lemma 9.137.9, part 2, treats the case $v^* = 0$ with $\operatorname{acc}(h_D - y) \ge 0$; Proposition 9.137.12, part 5, adds $\operatorname{acc}(E) < A_D$, and Remark 9.137.13 is a test on supports only; the text after Proposition 9.137.14 says what it adds to Proposition 9.26.18 and Proposition 9.133.26, part 1; Remark 9.137.15 says that Theorem 9.137.8 uses Setting H on these data and that Proposition 9.133.24 uses the t-element property of $t_2$. All citations use the numbers of Section 9.133.
- The section answers item 1 of the list "What stays open" of Section 9.133 for odd coefficients (Theorem 9.137.3) and for the tie of Example 9.133.18 (Theorem 9.137.8).

### Notes and references

- Section 9.133 sets up the separated part of cell 2, the shift test (Lemma 9.133.19, Corollary 9.133.20), the candidate list (Remark 9.133.22) and the tie (Example 9.133.18) that this section decides.
- Theorem 9.68.1 and Proposition 9.32.3 are the frame results that turn an odd maximizer into the absence of a t-coordinate.
- Section 4.2 gives the accumulation, distance and weight facts (Lemmas 4.2.15 and 4.2.26 to 4.2.29).
- Section 9.116 gives the peeling and the map $R_H$ (Proposition 9.116.12, Definition 9.116.32, Lemma 9.116.33, Proposition 9.116.34).
- Section 9.28 gives the data (Theorem 9.28.23), the frame facts on $t_1$ and $t_2$ (Theorem 9.28.41) and the generator criterion (Proposition 9.28.29).
- Proposition 9.26.18 gives the first and second kinds for representatives of low degree.
- The computations behind the checks use exact arithmetic in $\mathbb{Q}(\sqrt2)$ and truncated Hahn series over $\mathbb{F}_p$ for $p \in \{2, 3, 5, 7\}$.
Cross-references: Section 4.2 (Definition 4.2.3, Lemmas 4.2.15 and 4.2.26 to 4.2.29), Section 9.26 (Definition 9.26.17, Proposition 9.26.18), Section 9.28 (Lemmas 9.28.1, 9.28.2, 9.28.22 and 9.28.39, Theorems 9.28.23, 9.28.27 and 9.28.41, Corollary 9.28.28, Propositions 9.28.29 and 9.28.44, Definition 9.28.38), Section 9.32 (Definition 9.32.1, Lemma 9.32.2, Proposition 9.32.3), Section 9.68 (Theorem 9.68.1), Section 9.116 (Proposition 9.116.12, Definition 9.116.32, Lemma 9.116.33, Proposition 9.116.34), Section 9.127 (Theorem 9.127.6, Remark 9.127.25), Section 9.133.
