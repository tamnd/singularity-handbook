---
title: "Weak Artin-Schreier designs and the seed problem"
nodes: []
sources: [EP, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Weak Artin-Schreier designs and the seed problem

Section 9.107 left one concrete question about Artin-Schreier designs at $p = 2$. Does a weak design exist over some $L$? Part F of Section 9.107 gives exact laws for the budget and the depths of a design at $p = 2$. Proposition 9.107.65 gives real numbers that satisfy all of these laws and make $t_1$ weak. Remark 9.107.42 and item 4 of "What stays open" in Section 9.107 ask whether some design has such numbers. This section continues Section 9.107 on this question. It does not decide it. It reduces it to a statement about the first layer of depths, it shows why the most natural construction fails, and it reduces it further, for one base $L$, to one element: a seed.

The plan is as follows. A design has a first layer of depths, the depths $d_{n,0}$ of its roots over $L$. At $p = 2$ the exact laws of Section 9.107 compute every other depth from this first layer, when the first layer increases strictly. Then a good choice of the coefficients $c_n$ makes $t_1$ weak. So the depth arithmetic is not the obstacle. The obstacle is the immediacy (AS2) of the tower. We build roots with any prescribed first layer, and we show that the tower that they generate is in general ramified. Roots inside the Hahn field $H$ avoid this problem, because every field between $K_0$ and $H$ is immediate over $K_0$. With a scaling of $H$ that maps $L$ onto $L$, one root in $H$ of negative depth gives a whole weak design.

The main results are these.

- Increasing depths give weak designs (Theorems 9.110.2 and 9.110.4). Take a design at $p = 2$ whose depths over $L$ increase strictly to $\infty$. Shift its roots by elements of $L$, and choose new coefficients $c_n$. The result is a weak design with $\delta(F) = 2$. With constant gaps it has the numbers of Proposition 9.107.65 (Corollary 9.110.3). This is a sufficient condition only (Remark 9.110.5).
- The natural candidate (Part B). At every $p$ there is a base $L$ and Artin-Schreier roots over $L$ with any prescribed first layer of depths, each with an immediate step over $L$ (Proposition 9.110.9). But two such roots in general generate a ramified extension (Proposition 9.110.11). At $p = 2$ this shows that the immediacy hypothesis of Theorem 9.107.60 is needed (Corollary 9.110.13).
- Roots inside $H$ (Part C). If $L \subseteq H$ has roots in $H$ of unbounded negative depth, then a weak design over $L$ with $\delta(F) = 2$ exists (Corollary 9.110.17). A criterion decides at $p = 2$ which elements of $H$ have an Artin-Schreier root in $H$ (Lemma 9.110.18). There is a base with one root in $H$ of negative depth (Proposition 9.110.19).
- The seed problem (Part D). For $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ there is a base $L \subseteq H$ that a scaling of $H$ maps onto itself. One seed over this $L$ gives a weak design with $\delta(F) = 2$ (Theorem 9.110.22). The obvious elements give no seed (Proposition 9.110.25), and the roots of the natural candidate never lie in $H$ (Corollary 9.110.27). Whether a seed exists is open (Question 9.110.28).

No proof uses [KT18, Lemma 2.4], Remark 9.86.16, or any statement that Section 9.104 refutes.

### Setting

We keep the setting of Section 9.105 and of Section 9.107. So $k$ is algebraically closed of characteristic $p$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$ and $m \ge 2$, $\mathbb{M}$ is the big field, and $C = \operatorname{cl}(\emptyset)$. In Parts B, C and D we use the first paragraph of Setting 9.80.11: $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$ with $\gamma_1, \dots, \gamma_m$ linearly independent over $\mathbb{Q}$, $H = k((t^\Gamma))$, $\mathbb{M} = k((t^{\mathbb{Q}\Gamma}))$ and $x_i = t^{\gamma_i}$. Each monomial $t^\gamma$ with $\gamma \in \Gamma$ lies in $K_0$, and $\Gamma$ is dense in $\mathbb{R}$. The field $H$ is complete, so it is closed in $\mathbb{M}$. Every field between $K_0$ and $H$ has the value group $\Gamma$ and the residue field $k$, so it is immediate over $K_0$. The big field $\mathbb{M}$ is algebraically closed (Section 9.8).

We write $\wp(Y) = Y^p - Y$. An Artin-Schreier root over a field $E$ is a root of $\wp(Y) - a$ with $a \in E$. Artin-Schreier designs, the fields $B_N$, the roots $\theta_n$, the coefficients $c_n$ with $w_n = \nu(c_n)$, the element $t_1 = \sum_nc_n\theta_n$ and the depths $d_{n,N} = \operatorname{dist}(\theta_n, B_N)$ are as in Definition 9.105.30. Admissible fields, $B^\sharp$, $\varpi = t_2^{1/p}$ and the budget $\chi(B)$ are as in Definition 9.105.37. As in Part F of Section 9.107 we put $\chi_N = \chi(B_N)$ and $D_N = |d_{N+1,N}|$. We say that $t_1$ is *weak* over $L$ if it is not Krasner approximable over $L$.

The *first layer* of a design is the family of its depths $d_{n,0}$ over $L$. When these depths are negative we write $d_{n,0} = -\kappa_n$ with $\kappa_n > 0$.

We use one fact many times. Let $b_n \in L$. Replace $\theta_n$ by $\theta_n - b_n$ and $a_n$ by $a_n - \wp(b_n)$. The new datum has the same class in $L/\wp(L)$, and the new root generates the same fields. So (AS1) and (AS2) still hold, and the fields $B_N$ do not change. Since $b_n \in L \subseteq B_N$, Lemma 9.105.32, part 1, shows that no depth $d_{n,N}$ changes. This is the remark after Definition 9.105.30.

For $f = \sum_\gamma f_\gamma t^\gamma \in H$ we write $\operatorname{supp}f$ for the set of the $\gamma$ with $f_\gamma \ne 0$. A real number $q$ is an *accumulation point* of a set $A \subseteq \mathbb{R}$ if every neighbourhood of $q$ contains infinitely many points of $A$. A well-ordered subset of $\mathbb{R}$ has no strictly decreasing sequence. So it accumulates at a point $q$ only from below.

We use [EP] for the facts that a complete field of rank one is henselian and that a finite extension of a valued field satisfies the fundamental inequality. We use [Kap42] only through Lemmas 3.58.3 and 3.58.4.

### Part A. Weak designs from increasing depths

In this part $p = 2$. The first result computes every depth of a design from its first layer, when the first layer increases strictly.

**Proposition 9.110.1 (designs with increasing depths over $L$).** Take an Artin-Schreier design over $L$ with $p = 2$. Assume that $d_{n,0} = -\kappa_n$ with real numbers $0 < \kappa_1 < \kappa_2 < \cdots$. Put $\sigma_0 = 0$, and for $N \ge 0$ put $D'_N = \kappa_{N+1} - \sigma_N$ and $\sigma_{N+1} = \sigma_N + D'_N/2$. Then for all $n > N \ge 0$:

1. $\kappa_n - \sigma_N > 0$ and $d_{n,N} = -(\kappa_n - \sigma_N)$. In particular $D_N = D'_N$ and $\chi_N = \chi(L) + \sigma_N$.
2. $D_{N+1} = (\kappa_{N+2} - \kappa_{N+1}) + D_N/2 > D_N/2$. So $d_{N+2,N} < d_{N+1,N}$ for every $N$, and (W2) of Theorem 9.105.33, part 6, fails at every level.
3. $\sum_ND_N = \infty$ if and only if $\kappa_n \to \infty$. So $\delta(F) = 2$ if and only if $\kappa_n \to \infty$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* (1) We use induction on $N$. For $N = 0$ the claim is the hypothesis, since $\sigma_0 = 0$. Assume the claim for $N$. Then $D_N = |d_{N+1,N}| = \kappa_{N+1} - \sigma_N = D'_N > 0$. Let $n > N + 1$. Then $|d_{n,N}| = \kappa_n - \sigma_N > \kappa_{N+1} - \sigma_N = D_N$. So Corollary 9.107.61, part 3, gives $|d_{n,N+1}| = \kappa_n - \sigma_N - D_N/2 = \kappa_n - \sigma_{N+1}$. This number is positive, because it equals $(\kappa_n - \kappa_{N+1}) + D_N/2$. For the budget, Corollary 9.107.61, part 1, gives $\chi_{N+1} - \chi_N = D_N/2 = \sigma_{N+1} - \sigma_N$, and $\chi_0 = \chi(L)$.

(2) By part 1, $D_{N+1} = \kappa_{N+2} - \sigma_{N+1} = \kappa_{N+2} - \sigma_N - D_N/2 = (\kappa_{N+2} - \kappa_{N+1}) + D_N/2$. This is more than $D_N/2$. Corollary 9.107.61, part 4, gives $d_{N+2,N} < d_{N+1,N}$. But (W2) at the level $N$ requires $d_{N+2,N} \ge d_{N+1,N}$.

(3) By part 1, $\sum_{j < N}D_j = 2\sigma_N$. If $\kappa_n \le K$ for all $n$, then $\sigma_N < \kappa_{N+1} \le K$ by part 1, so $\sum_ND_N = 2\lim_N\sigma_N \le 2K$. If $\kappa_n \to \infty$ and $\sum_ND_N < \infty$, then $\sigma_N$ is bounded, and $D_N = \kappa_{N+1} - \sigma_N \to \infty$. This is false. The last claim is Corollary 9.107.61, part 2. $\square$

So the first layer fixes the whole table of depths, and the table always breaks (W2). Theorem 9.107.40 shows that a design that satisfies (W2) gives a Krasner approximable $t_1$. So a weak design must break (W2), and a strictly increasing first layer does so at every level. The next result shows that, with constant gaps, a choice of the coefficients makes $t_1$ weak.

**Theorem 9.110.2 (constant gaps give weak designs).** Take an Artin-Schreier design over $L$ with $p = 2$ and $d_{n,0} = -\kappa_n$, where $\kappa_n = \kappa_1 + (n - 1)g$ with a real $g > 0$ and $\kappa_1 \ge 2g$. Choose $h \in \Gamma$ with $g < h < 2g$. For each $n$ choose $b_n \in L$ with $\nu(\theta_n - b_n) > -\kappa_n - 1$. Replace $\theta_n$ by $\theta_n - b_n$, $a_n$ by $a_n - \wp(b_n)$, and $c_n$ by $t^{nh}$. Let $t_1$ and $F$ be the element and the field of the new data.

1. The new data are an Artin-Schreier design over $L$ with the same fields $B_N$ and the same depths $d_{n,N}$.
2. $D_N = 2g + (\kappa_1 - 2g)2^{-N} \ge 2g$ for all $N \ge 0$, $\sum_ND_N = \infty$, $\delta(F) = 2$, and (W2) fails at every level.
3. $\operatorname{dist}(t_1, B_N) = (N + 1)h - D_N < Nh = w_N$ for all $N \ge 0$. So $t_1$ is weak over $L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* (1) The element $b_n$ exists, because $\operatorname{dist}(\theta_n, L) = -\kappa_n$. By the fact in the setting, (AS1) and (AS2) still hold, and the fields and the depths do not change. For (AS3): $nh \in \Gamma$, so $c_n = t^{nh} \in K_0 \subseteq L$. The values $w_n = nh$ increase strictly to $\infty$. Also $\nu(c_n(\theta_n - b_n)) > nh - \kappa_n - 1 = (h - g)n - \kappa_1 + g - 1$, and this tends to $\infty$, since $h > g$.

(2) Proposition 9.110.1 applies to the new design, since the depths are the same. Its part 2 gives $D_{N+1} = g + D_N/2$, and $D_0 = \kappa_1$. Induction on $N$ gives the formula for $D_N$, and $\kappa_1 \ge 2g$ gives $D_N \ge 2g$. Since $\kappa_n \to \infty$, Proposition 9.110.1, parts 2 and 3, gives the rest.

(3) Fix $N$. For $n > N$ put $e_n = w_n + d_{n,N} = nh - \kappa_n + \sigma_N$, by Proposition 9.110.1, part 1. Then $e_{n+1} - e_n = h - g > 0$. So $\inf_{n \ge N+2}e_n \ge e_{N+2} > e_{N+1}$, and Lemma 9.107.41 gives $\operatorname{dist}(t_1, B_N) = e_{N+1} = (N + 1)h - \kappa_{N+1} + \sigma_N = (N + 1)h - D_N$. Since $D_N \ge 2g > h$, this is less than $Nh$. By Theorem 9.105.33, part 2, $t_1$ is Krasner approximable over $L$ if and only if $\operatorname{dist}(t_1, B_N) > w_N$ for infinitely many $N$. This holds for no $N$. $\square$

The theorem is conditional. It starts from a design with constant gaps in its first layer, and we do not know whether such a design exists.

**Corollary 9.110.3 (the numbers of Proposition 9.107.65).** Let $1 \in \Gamma$, for example with $\gamma_1 = 1$. In Theorem 9.110.2 take $g = \frac34$, $h = 1$ and $\kappa_1 = \frac32$. Then $\kappa_n = \frac34(n + 1)$, $D_N = \frac32$, $\sigma_N = \frac34N$, $w_n = n$, $d_{n,N} = -\frac34(n + 1 - N)$ and $\operatorname{dist}(t_1, B_N) = N - \frac12$. These are the numbers of Proposition 9.107.65.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* Here $\kappa_1 = 2g$, so $D_N = 2g = \frac32$ by Theorem 9.110.2, part 2. Then $\sigma_N = \frac34N$, and Proposition 9.110.1, part 1, gives $d_{n,N} = -\frac34(n + 1) + \frac34N$. Theorem 9.110.2, part 3, gives $\operatorname{dist}(t_1, B_N) = (N + 1) - \frac32$. $\square$

So the numbers of Proposition 9.107.65 follow from one layer of depths: a design over $L$ whose roots have the depths $-\frac34(n + 1)$ over $L$. The next theorem drops the constant gaps.

**Theorem 9.110.4 (increasing unbounded depths give weak designs).** Take an Artin-Schreier design over $L$ with $p = 2$ and $d_{n,0} = -\kappa_n$, where $0 < \kappa_1 < \kappa_2 < \cdots$ and $\kappa_n \to \infty$. Define $\sigma_N$ as in Proposition 9.110.1, and put $G_n = \kappa_{n+1} - \kappa_n > 0$.

1. $D_N = G_N + D_{N-1}/2$ for $N \ge 1$. So $D_N > G_N$.
2. Choose $w_1 \in \Gamma$, and for $n \ge 1$ choose $w_{n+1} \in \Gamma$ with
$$G_n + \frac{D_{n-1}}4 \le w_{n+1} - w_n \le G_n + \frac{D_{n-1}}2.$$
For each $n$ choose $b_n \in L$ with $\nu(\theta_n - b_n) > -\kappa_n - 1$. Replace $\theta_n$ by $\theta_n - b_n$, $a_n$ by $a_n - \wp(b_n)$, and $c_n$ by $t^{w_n}$. Then the new data are an Artin-Schreier design over $L$ with the same fields $B_N$ and the same depths. In it, (W2) fails at every level, $\sum_ND_N = \infty$, $\delta(F) = 2$, and
$$\operatorname{dist}(t_1, B_N) = w_{N+1} - D_N \le w_N \quad \text{for all } N \ge 1.$$
So $t_1$ is weak over $L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* (1) This is Proposition 9.110.1, part 2, at the level $N - 1$. Also $D_{N-1} > 0$ by Proposition 9.110.1, part 1.

(2) The interval for $w_{n+1} - w_n$ has the positive length $D_{n-1}/4$, and $\Gamma$ is dense. So the choice is possible. The element $b_n$ exists, because $\operatorname{dist}(\theta_n, L) = -\kappa_n$.

The new data. By the fact in the setting, (AS1) and (AS2) hold, and the fields and the depths do not change. For (AS3): $c_n = t^{w_n} \in K_0 \subseteq L$, and $w_{n+1} - w_n \ge G_n > 0$. Also $w_n \ge w_1 + \kappa_n - \kappa_1 \to \infty$. Put $\omega_n = w_n - \kappa_n$. Then $\omega_{n+1} - \omega_n = (w_{n+1} - w_n) - G_n \ge D_{n-1}/4$. By Proposition 9.110.1, part 3, $\sum_ND_N = \infty$, so $\omega_n \to \infty$. Since $\nu(c_n(\theta_n - b_n)) > \omega_n - 1$, (AS3) holds.

Proposition 9.110.1 gives the failure of (W2), $\sum_ND_N = \infty$ and $\delta(F) = 2$.

The distance. Fix $N \ge 0$. For $n > N$ put $e_n = w_n + d_{n,N} = \omega_n + \sigma_N$. This increases strictly in $n$, since $\omega_{n+1} - \omega_n \ge D_{n-1}/4 > 0$. So $\inf_{n \ge N+2}e_n \ge e_{N+2} > e_{N+1}$, and Lemma 9.107.41 gives $\operatorname{dist}(t_1, B_N) = e_{N+1} = w_{N+1} - \kappa_{N+1} + \sigma_N = w_{N+1} - D_N$. For $N \ge 1$, part 1 gives $w_{N+1} - w_N \le G_N + D_{N-1}/2 = D_N$, so $\operatorname{dist}(t_1, B_N) \le w_N$. By Theorem 9.105.33, part 2, $t_1$ is Krasner approximable over $L$ if and only if $\operatorname{dist}(t_1, B_N) > w_N$ for infinitely many $N$. This holds for no $N \ge 1$. $\square$

The key identity is part 1: $D_N - (\kappa_{N+1} - \kappa_N) = D_{N-1}/2 > 0$. The step depth $D_N$ always exceeds the gap of the first layer. The coefficients use this room: the gaps $w_{n+1} - w_n$ lie between the two, so the coefficients grow fast enough for (AS3) and slowly enough for weakness.

**Remark 9.110.5 (a sufficient condition only).** Theorems 9.110.2 and 9.110.4 are reductions. Each starts from a design and changes only the shifts of the roots and the coefficients. So one design over some $L$ whose first layer increases strictly to $\infty$ is a sufficient condition for a weak design at $p = 2$. We do not know that it is necessary. A weak design could have a first layer of another form, and Theorem 9.110.4 says nothing about it. An impossibility proof must exclude every design with constant gap $g$ and $\kappa_1 \ge 2g$. The laws, applied to the chain $(B_N)$ and to pairs over $B_N$, do not exclude such designs: Proposition 9.110.1 computes all depths of such a design from these laws, and Proposition 9.107.65 checks the laws for the numbers of Corollary 9.110.3. More generally, an impossibility proof must show that no design over any $L$ has a first layer that increases strictly to $\infty$. With constant gaps, it must show that no design over any $L$ has constant-gap depths over $L$ with $\kappa_1 \ge 2g$.

Status: a remark of this project, checked line by line in a separate reading, with two repairs of scope, which we apply; it needs no outside input.

This statement is not in Lean.

### Part B. The natural candidate

By Part A, a weak design at $p = 2$ needs only a first layer that increases strictly to $\infty$, together with (AS2). In this part $p$ is any prime. We build Artin-Schreier roots with any prescribed first layer, and we show that the tower that they generate is in general ramified. So the difficulty is (AS2), not the depths.

Lemma 9.107.36 holds at every $p$ as stated. Lemma 9.107.58 is stated for $p = 2$, but its proof uses only Lemma 9.105.32, part 1. So it holds at every $p$.

**Lemma 9.110.6 (linear elements at every $p$).** Let $p$ be any prime, let $B \subseteq B'$ be admissible, and let $w = \alpha + \beta\varpi$ with $\alpha, \beta \in B^\sharp$ and $\beta \ne 0$. Then $\operatorname{dist}(w, B^\sharp) = \nu(\beta) + \chi(B)$ and $\operatorname{dist}(w, B'^\sharp) = \nu(\beta) + \chi(B')$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Lemma 9.105.32, part 1, with $E = B^\sharp$, $X = \varpi$, the shift $\alpha$ and the factor $\beta$ gives the first claim. The same lemma with $E = B'^\sharp$ gives the second, since $\alpha, \beta \in B^\sharp \subseteq B'^\sharp$. $\square$

The rest of the proof of Theorem 9.107.60, and the proof of Theorem 9.107.59, use $p = 2$. We now fix the base of the candidate.

The candidate base. Choose $\delta_j \in \Gamma$ for $j \ge 1$, strictly increasing, with a real limit $\delta$. Put $u = \sum_{j \ge 1}t^{\delta_j} \in H$ and $u_\rho = \sum_{j \le \rho}t^{\delta_j} \in K_0$. So $\delta_1 = \nu(u)$. Put $t_2 = u^p$, so that $\varpi = u$. Let $L$ be the closure of $K_0(t_2)$ in $\mathbb{M}$. It lies in $H$, since $H$ is closed.

The next lemma computes a distance to $L$. We state it in a general form, because Part C uses it again.

**Lemma 9.110.7 (the distance from a $p$-th root).** Let $u \in \mathbb{M}$, and let $(u_\rho)$ be a pCs in $K_0$ of transcendental type with the limit $u$, such that the values $\gamma_\rho = \nu(u - u_\rho)$ increase strictly to a real number $\delta$. Put $t_2 = u^p$, and let $L$ be the closure of $K_0(t_2)$ in $\mathbb{M}$. Then $\nu(u - l) < \delta$ for every $l \in L$, and $\operatorname{dist}(u, L) = \delta$.

Status: a result of this project, checked line by line in a separate reading in the two cases that this section uses (Lemma 9.110.8 and Proposition 9.110.19); the general form has the same proof. It needs no outside input beyond Lemma 3.58.3 ([Kap42]).

This statement is not in Lean.

*Proof.* Let $f = P(t_2)/Q(t_2)$ with $P, Q \in K_0[T]$ and $Q(t_2) \ne 0$. Put $G(T) = TQ(T^p) - P(T^p)$. The exponents of $T$ in $TQ(T^p)$ are $1$ modulo $p$, and those in $P(T^p)$ are $0$ modulo $p$. So $G \ne 0$. The first Hasse derivative of a polynomial in $T^p$ is $0$, so $G^{[1]} = Q(T^p) \ne 0$. Lemma 3.58.3, parts 3 and 4, for the pCs $(u_\rho)$ gives, for all large $\rho$,
$$\nu(G(u)) = \nu(G(u_\rho)) < \nu(Q(u_\rho^p)) + \gamma_\rho = \nu(Q(u^p)) + \gamma_\rho.$$
Since $u - f = G(u)/Q(u^p)$, we get $\nu(u - f) < \gamma_\rho < \delta$. The elements $u_\rho \in K_0$ give $\sup\nu(u - K_0(t_2)) \ge \delta$. So $\operatorname{dist}(u, K_0(t_2)) = \delta$, and no element of $K_0(t_2)$ attains it. Let $l \in L$ with $\nu(u - l) \ge \delta$. Choose $f \in K_0(t_2)$ with $\nu(l - f) > \delta$. Then $\nu(u - f) \ge \delta$, which is false. So $\nu(u - l) < \delta$ for every $l \in L$. Since $K_0(t_2) \subseteq L$, $\operatorname{dist}(u, L) = \delta$. $\square$

**Lemma 9.110.8 (the base of the candidate).** Keep the candidate base, with any $p$.

1. The element $t_2$ satisfies the hypotheses of Definition 9.105.30, and $L$ is admissible.
2. $\operatorname{dist}(u, L) = \delta$, and no element of $L$ attains it.
3. $\chi(L) = \delta$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond Lemmas 3.58.3 and 3.58.4 ([Kap42]).

This statement is not in Lean.

*Proof.* (1) By Lemma 9.5.47 with $g = u$, the element $u$ is transcendental over $K_0$, $K_0(u)/K_0$ is immediate, $\operatorname{dist}(u, K_0) = \delta$, and the approximation type of $u$ over $K_0$ is transcendental. Also $\nu(u - u_\rho) = \delta_{\rho+1}$, and these values are cofinal in $\nu(u - K_0)$, since $\operatorname{dist}(u, K_0) = \delta$ is not attained. So $(u_\rho)$ is a pCs in $K_0$ with the limit $u$, and it is of transcendental type by Lemma 3.58.4, part 2. Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$, the field $K_0$ and $y = u$, gives $\nu(u - a) < \delta$ for each $a \in \mathbb{M}$ algebraic over $K_0$. So $\operatorname{dist}(u, K_0^{ac}) \le \delta < \infty$, and $u \notin C$ by Lemma 9.8.2, part 3. The field $C$ is perfect, so $t_2 = u^p \notin C$. The element $u$ is algebraic over $K_0(t_2)$ and transcendental over $K_0$, so $t_2$ is transcendental over $K_0$. The field $K_0(t_2)$ lies in $H$, so it is immediate over $K_0$. These are the hypotheses of Definition 9.105.30. The field $L$ is complete, it has the value group $\Gamma$ and the residue field $k$, and $y = (x, t_2)$ is a $p$-basis of $L$ by the paragraph after Definition 9.105.30. So $L$ is admissible.

(2) Lemma 9.110.7.

(3) By Lemma 9.105.38, part 1, $L^\sharp = \bigoplus_eLx^{e/p}$. Let $y' = \sum_el_ex^{e/p}$ with $l_e \in L$. The series $u - l_0$ has its support in $\Gamma$, since $L \subseteq H$. For $e \ne 0$ the series $l_ex^{e/p}$ has its support in the coset $\nu(x^{e/p}) + \Gamma$, and these cosets are distinct and differ from $\Gamma$. So the supports are disjoint, and $\nu(u - y') \le \nu(u - l_0) < \delta$ by part 2. So $\chi(L) = \operatorname{dist}(u, L^\sharp) \le \delta$. The reverse inequality holds, since $L \subseteq L^\sharp$. $\square$

**Proposition 9.110.9 (single roots of the candidate).** Keep the candidate base, with any $p$. Let $s$ be a nonzero finite $k$-linear combination of monomials $t^\eta$ with $\eta \in \Gamma$ and $\eta + \delta \le 0$ for each $\eta$. Put $e = \nu(s) + \delta$ and $z = su$, and assume that $e < 0$ and $\nu(z) > pe$. The last condition holds if and only if $\delta - \delta_1 < (p - 1)|e|$. Put $a = z^p = s^pt_2 \in L$ and $\theta = \sum_{k \ge 0}z^{1/p^k}$.

1. $\theta \in \mathbb{M}$ and $\theta^p - \theta = a$.
2. $\operatorname{dist}(\theta, L) = e$, and no element of $L$ attains it. So $\theta \notin L$, $[L(\theta) : L] = p$, and $L(\theta)/L$ is immediate.
3. Let $s_n = t^{\eta_n}$ for $n \ge 1$ be monomials with distinct $\eta_n \in \Gamma$, each of which satisfies the hypotheses on $s$, and put $a_n = (s_nu)^p$. Then the classes of the $a_n$ in $L/\wp(L)$ are linearly independent over $\mathbb{F}_p$. So the $a_n$ and their roots of part 1 satisfy (AS1).

Status: a result of this project, checked line by line in a separate reading, with one hypothesis repair, which we apply: $s$ is a finite sum of monomials with $\eta + \delta \le 0$. It needs no outside input beyond [EP] and Lemma 3.58.3 ([Kap42]).

This statement is not in Lean.

*Proof.* First, $\nu(z) = \nu(s) + \delta_1$ and $pe = p\nu(s) + p\delta$. So $\nu(z) > pe$ if and only if $\delta - \delta_1 < (p - 1)(-\nu(s) - \delta) = (p - 1)|e|$.

(1) The support of $z^{1/p^k}$ lies in the set of the numbers $(\eta + \delta_j)/p^k$, where $\eta$ runs over the finite support of $s$. Each of these numbers is negative, since $\eta + \delta_j < \eta + \delta \le 0$. Each is at least $\nu(z)/p^k$. Suppose that $x_1 > x_2 > \cdots$ is a strictly decreasing sequence of such exponents, with $x_i$ taken from the term of index $k_i$. If the $k_i$ are bounded on a subsequence, then one $k$ occurs infinitely often, and the support of $z^{1/p^k}$ contains a strictly decreasing sequence. This is false. Otherwise $k_i \to \infty$ on a subsequence, and $x_i \ge \nu(z)/p^{k_i} \to 0$ there. This is false too, since $x_i < x_1 < 0$. So the union of the supports is well ordered. A given exponent $x < 0$ occurs only for $p^k \le \nu(z)/x$, and for each $k$ only for finitely many pairs $(\eta, j)$. So the family $(z^{1/p^k})_k$ is summable, and $\theta \in \mathbb{M}$. Raising to the power $p$ is additive on summable families in characteristic $p$. So $\theta^p = \sum_{k \ge 0}z^{p/p^k} = z^p + \theta$.

(2) We have $\theta = z + \theta^{1/p}$, and $\nu(\theta^{1/p}) = \nu(\theta)/p = \nu(z)/p > e$. Since $s \in L^\times$, Lemma 9.105.32, part 1, and Lemma 9.110.8, part 2, give $\operatorname{dist}(z, L) = \nu(s) + \delta = e$, and no element of $L$ attains it. Let $b \in L$. Then $\nu(z - b) < e < \nu(\theta^{1/p})$, so $\nu(\theta - b) = \nu(z - b)$. So $\operatorname{dist}(\theta, L) = e$, not attained, and $\theta \notin L$. The roots of $Y^p - Y - a$ are $\theta + i$ with $i \in \mathbb{F}_p$, and none lies in $L$. So the polynomial is irreducible over $L$, and $[L(\theta) : L] = p$. The residue field $k$ is algebraically closed, so $L(\theta)/L$ has the residue degree $1$. Suppose that its ramification index is not $1$. By the fundamental inequality it is $p$. Take $y \in L(\theta)$ with $\nu(y) \notin \Gamma$. Then $1, y, \dots, y^{p-1}$ have values in distinct cosets of $\Gamma$, so they form a valuation basis of $L(\theta)$ over $L$. Write $\theta = \sum_il_iy^i$ with $l_i \in L$. For $b \in L$, $\nu(\theta - b) = \min(\nu(l_0 - b), \min_{i \ge 1}\nu(l_iy^i)) \le \nu(\theta - l_0)$. So $l_0$ attains the distance. This is false. So $L(\theta)/L$ is immediate.

(3) Let $\lambda_n \in \mathbb{F}_p$, not all $0$, and only finitely many nonzero. Then $\sum_n\lambda_na_n = (\sum_n\lambda_ns_n)^pu^p = (s'u)^p$ with $s' = \sum_n\lambda_ns_n \ne 0$, since $\lambda_n^p = \lambda_n$. Here $\nu(s') = \eta_{n_0}$, where $\eta_{n_0}$ is the least $\eta_n$ with $\lambda_n \ne 0$. So $s'$ satisfies the hypotheses on $s$, with the same $e$ as $s_{n_0}$. By part 2, no root of $Y^p - Y - (s'u)^p$ lies in $L$. So the class of $\sum_n\lambda_na_n$ is not $0$. $\square$

**Remark 9.110.10 (a prescribed first layer).** Let $0 < \kappa_1 < \kappa_2 < \cdots$ be real numbers with $\kappa_n + \delta \in \Gamma$ for all $n$ and $\kappa_1 > (\delta - \delta_1)/(p - 1)$. Put $\eta_n = -\delta - \kappa_n$ and $s_n = t^{\eta_n}$. Then $\eta_n + \delta = -\kappa_n < 0$, and $\delta - \delta_1 < (p - 1)\kappa_1 \le (p - 1)\kappa_n$. So each $s_n$ satisfies the hypotheses of Proposition 9.110.9 with $e = -\kappa_n$. The roots $\theta_n$ of Proposition 9.110.9 satisfy (AS1), each step $L(\theta_n)/L$ is immediate, and $\operatorname{dist}(\theta_n, L) = -\kappa_n$. So every strictly increasing first layer, in particular the first layer of Corollary 9.110.3 when $\delta \in \Gamma$, occurs over the candidate base. What is missing for a design is (AS2).

Status: a remark of this project, checked line by line in a separate reading, with one hypothesis repair, which we apply: the condition on $\kappa_1$. It needs no outside input beyond [EP] and Lemma 3.58.3 ([Kap42]).

This statement is not in Lean.

The next proposition shows that (AS2) fails already for two roots, unless the exponents satisfy a divisibility condition.

**Proposition 9.110.11 (the candidate is ramified at the second step).** Keep the candidate base, with any $p$. Let $s_1 = t^{\eta_1}$ and $s_2 = t^{\eta_2}$ with $\eta_2 < \eta_1$, each of which satisfies the hypotheses of Proposition 9.110.9, and let $\theta_1$ and $\theta_2$ be their roots from Proposition 9.110.9. Put $r = s_2/s_1 \in K_0$ and $\psi = \theta_2 - r\theta_1 \in L(\theta_1, \theta_2)$. Then
$$\nu(\psi) = (\eta_2 - \eta_1) + \frac{\eta_1 + \delta_1}p.$$
If $\eta_1 + \delta_1 \notin p\Gamma$, then $\nu(\psi) \notin \Gamma$. Then $L(\theta_1, \theta_2)/L$ is not immediate, and no Artin-Schreier design over $L$ has both $\theta_1$ and $\theta_2$ among its roots.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* We have $\psi = \sum_{k \ge 0}\big((s_2u)^{1/p^k} - r(s_1u)^{1/p^k}\big)$. The term of index $k = 0$ is $s_2u - rs_1u = 0$. All coefficients of $u$ are $1$, so $(s_nu)^{1/p^k} = \sum_jt^{(\eta_n + \delta_j)/p^k}$. The least exponent of $r(s_1u)^{1/p}$ is $\varepsilon = \eta_2 - \eta_1 + (\eta_1 + \delta_1)/p$, with the coefficient $1$. All other exponents of $\psi$ are larger:

- In $r(s_1u)^{1/p}$, the exponents with $j \ge 2$ are larger, since $\delta_j > \delta_1$.
- In $r(s_1u)^{1/p^k}$ with $k \ge 2$, the least exponent is $\eta_2 - \eta_1 + (\eta_1 + \delta_1)/p^k > \varepsilon$, since $\eta_1 + \delta_1 = \nu(s_1u) < 0$.
- In $(s_2u)^{1/p^k}$ with $k \ge 1$, the least exponent is $(\eta_2 + \delta_1)/p^k \ge (\eta_2 + \delta_1)/p$, since $\eta_2 + \delta_1 < 0$. Also $(\eta_2 + \delta_1)/p - \varepsilon = (\eta_1 - \eta_2)(1 - 1/p) > 0$.

So the term $t^\varepsilon$ does not cancel, and $\nu(\psi) = \varepsilon$. Since $\eta_2 - \eta_1 \in \Gamma$, $\varepsilon \in \Gamma$ if and only if $(\eta_1 + \delta_1)/p \in \Gamma$, that is, $\eta_1 + \delta_1 \in p\Gamma$. If $\varepsilon \notin \Gamma$, the field $L(\theta_1, \theta_2)$ has an element with a value outside $\Gamma$. So it is not immediate over $L$. In a design with roots $\theta_i = \theta_1$ and $\theta_j = \theta_2$, the field $B_N$ with $N \ge \max(i, j)$ contains $L(\theta_1, \theta_2)$, so (AS2) fails. $\square$

**Corollary 9.110.12 (a necessary condition for (AS2)).** Let $s_n = t^{\eta_n}$ be as in Proposition 9.110.9, part 3, with the roots $\theta_n$. If $L(\theta_1, \dots, \theta_N)/L$ is immediate for every $N$, then $\eta_n + \delta_1 \in p\Gamma$ for every $n$ except possibly the one index with the least $\eta_n$.

Status: a result of this project, checked line by line in a separate reading, with one wording repair, which we apply: the index with the least $\eta_n$ is the exception. It needs no outside input.

This statement is not in Lean.

*Proof.* Let $n$ be an index such that $\eta_n$ is not the least $\eta$. Choose $n'$ with $\eta_{n'} < \eta_n$. The field $L(\theta_n, \theta_{n'})$ lies in $L(\theta_1, \dots, \theta_N)$ for $N \ge \max(n, n')$, so it is immediate over $L$. Proposition 9.110.11 with $s_1 = s_n$ and $s_2 = s_{n'}$ gives $\eta_n + \delta_1 \in p\Gamma$. $\square$

In Remark 9.110.10 the $\eta_n$ decrease strictly, so they have no least element. There the condition is needed for every $n$.

At $p = 2$ the candidate also shows that a hypothesis of Section 9.107 cannot be dropped. Theorem 9.107.60 assumes that $B'(\theta)/B'$ is immediate.

**Corollary 9.110.13 (the immediacy hypothesis of Theorem 9.107.60 is needed).** Let $p = 2$, and keep Proposition 9.110.11 with $\eta_1 + \delta_1 \notin 2\Gamma$. Put $B = L$, $B' = L(\theta_1)$, $\theta = \theta_2$ and $d_n = \eta_n + \delta = \operatorname{dist}(\theta_n, L)$. Then $B \subseteq B'$ are admissible, $\theta^2 - \theta \in B$, $\theta \notin B'$, and
$$\Delta = \chi(B') - \chi(B) = \frac{|d_1|}2 < \frac{|d_2|}2, \qquad \operatorname{dist}(\theta_2, B') = \nu(\psi) = d_2 + \frac{|d_1|}2 - \frac{\delta - \delta_1}2 < d_2 + \Delta.$$
The element $r\theta_1 \in B'$ attains this distance. So the conclusion of Theorem 9.107.60, part 1, fails for $B \subseteq B'$ and $\theta$. The one hypothesis of that theorem that fails here is that $B'(\theta)/B'$ is immediate. The conclusion of Theorem 9.107.37 fails too.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40. The last sentence is written for this section.

This statement is not in Lean.

*Proof.* The field $L$ is admissible by Lemma 9.110.8, part 1. The extension $L(\theta_1)/L$ is finite, separable and immediate by Proposition 9.110.9, part 2. So $B'$ is admissible, by the paragraph after Definition 9.105.37. By Proposition 9.110.9, part 3, the classes of $a_1$ and $a_2$ are independent, so $\theta_2 \notin L(\theta_1)$ by Artin-Schreier theory. Theorem 9.107.59 with $B = L$ and the root $\theta_1$ gives $\Delta = |d_1|/2$. Since $\eta_2 < \eta_1$, $|d_1| < |d_2|$. Proposition 9.110.11 with $p = 2$ gives $\nu(\psi) = \eta_2 - \eta_1/2 + \delta_1/2$, and this equals $d_2 + |d_1|/2 - (\delta - \delta_1)/2$, since $|d_1| = -\eta_1 - \delta$. Let $b \in B'$. If $\nu(\theta_2 - b) > \nu(\psi)$, then $\nu(b - r\theta_1) = \nu(\psi) \notin \Gamma$. But $b - r\theta_1 \in B'$, and $B'$ has the value group $\Gamma$. So $\nu(\theta_2 - b) \le \nu(\psi)$, with equality at $b = r\theta_1$. Finally $\delta - \delta_1 > 0$.

For Theorem 9.107.37, put $d = d_2$ and $d' = \nu(\psi)$. Then $d' < 0$, and $d' - d = (|d_1| - (\delta - \delta_1))/2 < |d_1|/2 = \Delta$. Also $|d'| = |d_2| - |d_1|/2 + (\delta - \delta_1)/2 > |d_1|/2 > d' - d$. So $d' - d < \min(|d'|, \Delta)$, against the inequality of Theorem 9.107.37 at $p = 2$. $\square$

Without the immediacy of $B'(\theta)/B'$, one half of Theorem 9.107.60, part 1, survives.

**Proposition 9.110.14 (half of the dichotomy without immediacy).** Let $p = 2$, let $B \subseteq B'$ be admissible, let $a \in B$, and let $\theta \in \mathbb{M} \setminus B$ with $\theta^2 - \theta = a$ and $B(\theta)/B$ immediate. Put $d = \operatorname{dist}(\theta, B)$ and $\Delta = \chi(B') - \chi(B)$, and assume that $d < 0$ and $\Delta < |d|/2$.

1. $\operatorname{dist}(\theta, B'^\sharp) = d + \Delta$, and no element of $B'^\sharp$ attains it. So $\theta \notin B'^\sharp$.
2. $B'(\theta)/B'$ is immediate if and only if $\operatorname{dist}(\theta, B') = d + \Delta$. Otherwise $\operatorname{dist}(\theta, B')$ is attained, it lies in $\frac12\Gamma \setminus \Gamma$, and $d \le \operatorname{dist}(\theta, B') < d + \Delta$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP], through Lemma 9.105.36.

This statement is not in Lean.

*Proof.* (1) Since $d + \Delta < d/2$, we have $2(d + \Delta) < d$, and $2d \le 2(d + \Delta)$. So there is $b_0 \in B$ with $\nu(\theta - b_0) > 2(d + \Delta) \ge 2d$. Put $\theta' = \theta - b_0$, $a' = \theta'^2 - \theta' \in B$ and $z = a'^{1/2}$. Then $z = \theta' + \theta'^{1/2}$, and $h = \nu(\theta'^{1/2}) = \nu(\theta')/2 > d + \Delta$.

As in the claim in the proof of Theorem 9.107.60, $\operatorname{dist}(z, B'^\sharp) = d + \Delta$. Indeed, Lemma 9.105.36 with $E = B$ gives $\operatorname{dist}(z, B) = d$, and $B(z)/B$ is immediate. Lemma 9.107.36 gives $\operatorname{dist}(z, B^\sharp) = d$. By Lemma 9.105.38, part 2, $z = \alpha + \beta\varpi$ with $\alpha, \beta \in B^\sharp$, and $\beta \ne 0$, since $z \notin B^\sharp$. Lemma 9.107.58 gives $d = \nu(\beta) + \chi(B)$ and $\operatorname{dist}(z, B'^\sharp) = \nu(\beta) + \chi(B') = d + \Delta$. These steps use only $B$, not $B'(\theta)$.

No element of $B'^\sharp$ attains $d + \Delta$. Indeed, $z \in B'^{1/2} \setminus B'^\sharp$. Suppose that $\nu(z - b) = d + \Delta$ with $b \in B'^\sharp$. The extension $B'^{1/2}/B'^\sharp$ is immediate (Lemma 9.105.38, part 2). So there is $c \in B'^\sharp$ with $\nu(z - b - c) > \nu(z - b)$, which is false.

Now let $b \in B'^\sharp$. If $\nu(\theta' - b) \ge h$, then $\nu(z - b) \ge \min(\nu(\theta' - b), \nu(\theta'^{1/2})) \ge h > d + \Delta$, which is false. So $\nu(\theta' - b) < h = \nu(\theta'^{1/2})$, and $\nu(z - b) = \nu(\theta' - b)$. Hence $\operatorname{dist}(\theta', B'^\sharp) = d + \Delta$, not attained. Since $b_0 \in B'^\sharp$, the same holds for $\theta$.

(2) If $B'(\theta)/B'$ is immediate, Lemma 9.107.36 for $B'$ gives $\operatorname{dist}(\theta, B') = \operatorname{dist}(\theta, B'^\sharp) = d + \Delta$. Conversely, let $\operatorname{dist}(\theta, B') = d + \Delta$. No element of $B' \subseteq B'^\sharp$ attains it, by part 1. The argument in the proof of Proposition 9.110.9, part 2, then shows that $B'(\theta)/B'$ is immediate. If $B'(\theta)/B'$ is not immediate, it has the ramification index $2$ and the residue degree $1$. Take a valuation basis $1, y$ with $\nu(y) \notin \Gamma$, and write $\theta = l_0 + l_1y$. Then the distance is $\nu(l_1y) \notin \Gamma$, and $l_0$ attains it. It is at least $d$, since $B \subseteq B'$. It is negative, since it is at most $0$ (Lemma 9.105.32, part 3) and not in $\Gamma$. So $2\nu(\theta - l_0) = \nu\big(a - (l_0^2 - l_0)\big) \in \Gamma$, and the distance lies in $\frac12\Gamma$. It is less than $d + \Delta$, since $l_0 \in B'^\sharp$ and part 1 says that no element of $B'^\sharp$ attains $d + \Delta$. $\square$

Corollary 9.110.13 is an instance of the second alternative of part 2. So in any construction, (AS2) must be checked by other means.

**Remark 9.110.15 (the refined candidate).** Let $p = 2$, and take all $\eta_n$ and all $\delta_j$ in $2\Gamma$. Then the condition of Corollary 9.110.12 holds, and Proposition 9.110.11 does not apply. A direct computation for one pair goes as follows. In $\psi$ the terms of index $k = 1$ have their exponents in $\Gamma$, since $(\eta + \delta_j)/2 \in \Gamma$. The terms of index $k \ge 2$ have exponents at least $\eta_2 - \eta_1 + (\eta_1 + \delta_1)/4$, by the bounds in the proof of Proposition 9.110.11. This number exceeds $d_2 + |d_1|/2$ if and only if $\delta - \delta_1 < |d_1|$. So under this condition, the pair gives no element of a value outside $\Gamma$ below the depth that Theorem 9.107.60 predicts. We do not know whether (AS2) holds for the whole tower of the refined candidate. By Corollary 9.110.27 below, its roots do not lie in $H$, so the criterion of Part C does not apply to it.

Status: a computation of this project for one pair of roots, checked line by line in a separate reading; it needs no outside input. The claim (AS2) for the refined candidate is open.

This statement is not in Lean.

### Part C. Roots inside $H$

Part B shows that the natural roots lie in $\mathbb{M}$ outside $H$, and that they can make the tower ramified. If all roots lie in $H$, immediacy comes free. The first lemma holds at every $p$. The rest of this part is at $p = 2$.

**Lemma 9.110.16 (the $H$-criterion).** Let $p$ be any prime, let $t_2 \in H$ satisfy the hypotheses of Definition 9.105.30, and let $L$ be the closure of $K_0(t_2)$ in $\mathbb{M}$. Then $L \subseteq H$. Put $\Theta = \{\theta \in H \setminus L : \wp(\theta) \in L\}$.

1. For $\theta_1, \dots, \theta_N \in \Theta$, the field $L(\theta_1, \dots, \theta_N)$ lies in $H$, and it is immediate over $L$.
2. Every $\theta \in \Theta$ has $-\infty < \operatorname{dist}(\theta, L) \le 0$.
3. Let $\theta_1, \theta_2, \dots \in \Theta$ have pairwise distinct depths over $L$. Then the classes of the $a_n = \wp(\theta_n)$ in $L/\wp(L)$ are linearly independent over $\mathbb{F}_p$.

Status: a result of this project, checked line by line in a separate reading, with one repair of the proof of part 3 at $p \ge 3$, which we apply; it needs no outside input beyond [EP].

This statement is not in Lean.

*Proof.* The field $K_0(t_2)$ lies in $H$, and $H$ is closed in $\mathbb{M}$. So $L \subseteq H$.

(1) The field $L(\theta_1, \dots, \theta_N)$ lies in $H$, so its value group lies in $\Gamma$ and its residue field is $k$. It contains $K_0$, whose value group is $\Gamma$. The field $L$ also has the value group $\Gamma$ and the residue field $k$. So the extension is immediate.

(2) The element $0 \in L$ gives $\operatorname{dist}(\theta, L) \ge \nu(\theta) > -\infty$. The field $L$ is complete of rank one, so it is henselian [EP]. Lemma 9.105.32, part 3, gives $\operatorname{dist}(\theta, L) \le 0$.

(3) Let $S$ be a finite nonempty set of indices, and let $\lambda_n \in \mathbb{F}_p^\times$ for $n \in S$. By Lemma 9.105.32, part 1, $\operatorname{dist}(\lambda_n\theta_n, L) = \operatorname{dist}(\theta_n, L)$. Let $n_0 \in S$ have the least depth. It is unique, since the depths are distinct. The rest $Z = \sum_{n \in S \setminus \{n_0\}}\lambda_n\theta_n$ has $\operatorname{dist}(Z, L) \ge \min_{n \ne n_0}\operatorname{dist}(\theta_n, L) > \operatorname{dist}(\theta_{n_0}, L)$. By Lemma 9.105.32, part 2, $\operatorname{dist}(\sum_{n \in S}\lambda_n\theta_n, L) = \operatorname{dist}(\theta_{n_0}, L)$, which is finite. So $\sum_{n \in S}\lambda_n\theta_n \notin L$. Suppose that $\sum_{n \in S}\lambda_na_n = \wp(b)$ with $b \in L$. The map $\wp$ is additive, and $\wp(\lambda\theta) = \lambda\wp(\theta)$ for $\lambda \in \mathbb{F}_p$. So $\wp(\sum_{n \in S}\lambda_n\theta_n - b) = 0$, and $\sum_{n \in S}\lambda_n\theta_n - b \in \mathbb{F}_p \subseteq L$. This is false. $\square$

**Corollary 9.110.17 (unbounded depths inside $H$ give a weak design).** Let $p = 2$, and keep Lemma 9.110.16. Suppose that the set $\{\operatorname{dist}(\theta, L) : \theta \in \Theta\}$ is not bounded below. Then there is a weak Artin-Schreier design over $L$ with $\delta(F) = 2$, with monomials $c_n \in K_0$, and with $B_\infty \subseteq H$. Its first layer $-\kappa_n$ increases strictly to $\infty$ in absolute value, and for all $n > N \ge 0$:

1. $B_N$ has the value group $\Gamma$ and the residue field $k$, and $[B_{N+1} : B_N] = 2$;
2. $d_{n,N} = -(\kappa_n - \sigma_N)$, with $\sigma_N$ as in Proposition 9.110.1;
3. the step $B_{N+1}/B_N$ has the depth $d_{N+1,N} = -D_N$, with $D_N = \kappa_{N+1} - \sigma_N > 0$.

Status: a result of this project, checked line by line in a separate reading, with one repair, which we apply: the coefficients $c_n$ are chosen, so that (AS3) holds, before Theorem 9.110.4 is applied. It needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40.

This statement is not in Lean.

*Proof.* By Lemma 9.110.16, part 2, and the hypothesis, we can choose $\theta_1, \theta_2, \dots \in \Theta$ recursively with depths $-\kappa_n$ over $L$, such that $\kappa_1 > 0$ and $\kappa_{n+1} > \max(\kappa_n, n)$. Then the $\kappa_n$ increase strictly to $\infty$. Put $a_n = \wp(\theta_n) \in L$. The roots lie in $L^{sep}$. Lemma 9.110.16, part 3, gives (AS1), and Lemma 9.110.16, part 1, gives (AS2), the value group and the residue field. Shift each $\theta_n$ by some $b_n \in L$ with $\nu(\theta_n - b_n) > -\kappa_n - 1$, and put $c_n = t^{w_n}$ with $w_n \in \Gamma$ and $w_n > \max(w_{n-1}, \kappa_n + n)$. Then $\nu(c_n(\theta_n - b_n)) > w_n - \kappa_n - 1 > n - 1$, so (AS3) holds, and the data are a design. Under (AS1), $\operatorname{Gal}(B_N/L) \cong \mathbb{F}_2^N$, so each step has degree $2$. Apply Theorem 9.110.4 and Proposition 9.110.1. The shifts of Theorem 9.110.4 are by elements of $L \subseteq H$, so the roots stay in $H$, and $B_\infty \subseteq H$. $\square$

To use Corollary 9.110.17 we must decide which elements of $H$ have an Artin-Schreier root in $H$. At $p = 2$ the next lemma does this. For $a \in H$ and $\gamma \in \Gamma$ we write $a_\gamma$ for the coefficient of $t^\gamma$ in $a$.

**Lemma 9.110.18 (the $\rho$-criterion).** Let $p = 2$ and $a \in H$. Write $a = a_- + a_0 + a_+$, where $a_-$ collects the terms with negative exponents, $a_0 \in k$ is the constant term, and $a_+$ collects the terms with positive exponents.

1. The family $(a_-^{1/2^i})_{i \ge 1}$ is summable in $\mathbb{M}$, and $\theta_- = \sum_{i \ge 1}a_-^{1/2^i}$ satisfies $\wp(\theta_-) = a_-$. The element $\theta_+ = \sum_{i \ge 0}a_+^{2^i}$ lies in $H$, and $\wp(\theta_+) = a_+$. Let $\theta_0 \in k$ be a root of $Y^2 - Y - a_0$. The roots of $Y^2 - Y - a$ in $\mathbb{M}$ are $\theta_- + \theta_0 + \theta_+$ and this element plus $1$.
2. For a negative $\gamma' \in \Gamma \setminus 2\Gamma$ put $\rho_{\gamma'}(a) = \sum_{e \ge 0}a_{2^e\gamma'}^{1/2^e}$. This sum is finite. Then $a \in \wp(H)$ if and only if $\rho_{\gamma'}(a) = 0$ for every negative $\gamma' \in \Gamma \setminus 2\Gamma$.
3. Assume that $\operatorname{supp}(a) \cap (-\infty, -\varepsilon)$ is finite for every $\varepsilon > 0$. Let $\theta \in H$ be a root of $Y^2 - Y - a$. Then $\operatorname{dist}(\theta, E) \ge 0$ for every subfield $E \subseteq \mathbb{M}$ with $K_0 \subseteq E$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) We may assume $a_- \ne 0$, so $\nu(a) < 0$. The support of $a_-^{1/2^i}$ is $S_i = 2^{-i}\operatorname{supp}(a_-)$. For $i \ge 1$ it lies in $[\nu(a)/2, 0)$. Let $s_1/2^{i_1} > s_2/2^{i_2} > \cdots$ be a strictly decreasing sequence with $s_j \in \operatorname{supp}(a_-)$. If the $i_j$ are bounded on a subsequence, one $i$ occurs infinitely often, and $\operatorname{supp}(a_-)$ contains a strictly decreasing sequence. This is false. Otherwise $i_j \to \infty$ on a subsequence, and there $s_j/2^{i_j} \ge \nu(a)/2^{i_j} \to 0$. This is false too, since all terms are less than the first term, which is negative. So the union of the $S_i$ is well ordered. A given exponent $x < 0$ lies in $S_i$ only if $2^i \le \nu(a)/x$, so only for finitely many $i$, and once in each $S_i$. So the family is summable. In characteristic $2$, squaring is additive on summable families. So $\theta_-^2 - \theta_- = \sum_{i \ge 0}a_-^{1/2^i} - \sum_{i \ge 1}a_-^{1/2^i} = a_-$. For $\theta_+$, the values $2^i\nu(a_+)$ tend to $\infty$, so the series converges in $H$, and $\theta_+^2 - \theta_+ = \sum_{i \ge 1}a_+^{2^i} - \sum_{i \ge 0}a_+^{2^i} = -a_+ = a_+$. The root $\theta_0$ exists, since $k$ is algebraically closed. The map $\wp$ is additive, so the sum is a root, and the two roots differ by an element of $\mathbb{F}_2$.

(2) The term of index $e$ is $0$ once $2^e\gamma' < \nu(a)$, so the sum is finite. Since $\theta_0, \theta_+, 1 \in H$, the polynomial has a root in $H$ if and only if $\theta_- \in H$, that is, if and only if every exponent of $\theta_-$ lies in $\Gamma$. Let $x < 0$ be an exponent of $\theta_-$ with $x \notin \Gamma$. Then $x \in 2^{-i}\Gamma$ for some $i$. Let $j \ge 1$ be the least such $i$, and put $\gamma' = 2^jx$. Then $\gamma' \in \Gamma \setminus 2\Gamma$, by the choice of $j$, and $\gamma' < 0$. The term $a_-^{1/2^i}$ contributes to the exponent $x$ the coefficient $a_s^{1/2^i}$ with $s = 2^ix$, if $s \in \operatorname{supp}(a)$. For $i < j$, $s = \gamma'/2^{j-i} \notin \Gamma$, so there is no contribution. So the coefficient of $\theta_-$ at $x$ is $\sum_{i \ge j}a_{2^{i-j}\gamma'}^{1/2^i} = \rho_{\gamma'}(a)^{1/2^j}$, with $i = e + j$. Conversely, each negative $\gamma' \in \Gamma \setminus 2\Gamma$ gives the number $x = \gamma'/2 \notin \Gamma$, and the coefficient of $\theta_-$ at $x$ is $\rho_{\gamma'}(a)^{1/2}$. So $\theta_- \in H$ if and only if every $\rho_{\gamma'}(a)$ is $0$.

(3) Write $\theta = \theta_- + \theta_0 + \theta_+ + i$ with $i \in \mathbb{F}_2$. Then $\theta_- \in H$. Fix $\varepsilon > 0$. An exponent $s/2^i < -\varepsilon$ of $\theta_-$, with $s \in \operatorname{supp}(a_-)$ and $i \ge 1$, has $s < -\varepsilon$ and $2^i < \nu(a)/(-\varepsilon)$. So there are only finitely many such exponents. The part $f$ of $\theta_-$ below $-\varepsilon$ is a finite sum of monomials with exponents in $\Gamma$. So $f \in K_0$, and $\nu(\theta_- - f) \ge -\varepsilon$. So $\operatorname{dist}(\theta_-, K_0) \ge 0$. Also $\theta_0 + i \in k \subseteq E$, and $\operatorname{dist}(\theta_+, E) \ge \nu(\theta_+) > 0$. The ultrametric inequality gives $\operatorname{dist}(\theta, E) \ge 0$. $\square$

Part 3 shows that a root in $H$ of negative depth needs an element $a$ whose support accumulates below $0$. The next proposition gives one such root. Its base is a variant of the candidate base of Part B.

**Proposition 9.110.19 (one root of negative depth inside $H$).** Let $p = 2$. Let $\beta_1 < \beta_2 < \cdots$ be elements of $\Gamma$ with a real limit $\beta^* < 0$ and $\beta_1 > 2\beta^*$. Put $v = \sum_{j \ge 1}t^{\beta_j}$, $u = v^2 + v$, $t_2 = u^2$, and $\theta = v^2$. Let $L$ be the closure of $K_0(t_2)$ in $\mathbb{M}$.

1. The element $u$ is transcendental over $K_0$, $K_0(u)/K_0$ is immediate, and the approximation type of $u$ over $K_0$ is transcendental. The element $t_2$ satisfies the hypotheses of Definition 9.105.30.
2. $\operatorname{dist}(u, L) = 2\beta^*$, and no element of $L$ attains it.
3. $\theta \in H \setminus L$, $\theta^2 - \theta = t_2$, and $\operatorname{dist}(\theta, L) = 2\beta^*$, not attained. The extension $L(\theta)/L$ has degree $2$, the value group $\Gamma$ and the residue field $k$. So it is immediate.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input beyond [EP] and Lemmas 3.58.3 and 3.58.4 ([Kap42]).

This statement is not in Lean.

*Proof.* (1) Put $g = v^2 = \sum_jt^{2\beta_j}$ and $g_\rho = \sum_{j \le \rho}t^{2\beta_j} \in K_0$. The exponents $2\beta_j \in \Gamma$ increase strictly to $2\beta^*$. By Lemma 9.5.47, $\nu(g - d) < 2\beta^*$ for each $d \in K_0$, $\operatorname{dist}(g, K_0) = 2\beta^*$, and the approximation type of $g$ over $K_0$ is transcendental. Now $u - g = v$ and $\nu(v) = \beta_1 > 2\beta^*$. So $\nu(u - d) = \nu(g - d)$ for each $d \in K_0$. Lemma 9.5.44, with the field $H$, $E = K_0$, $s = g$ and $s' = u$, gives the first sentence. Also $\operatorname{dist}(u, K_0) = 2\beta^*$. Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$, the field $K_0$ and $y = u$, gives $\nu(u - a) < 2\beta^*$ for each $a \in \mathbb{M}$ algebraic over $K_0$. So $\operatorname{dist}(u, K_0^{ac}) \le 2\beta^* < \infty$, and $u \notin C$ by Lemma 9.8.2, part 3. The field $C$ is algebraically closed (Lemma 9.8.2, part 1), so $t_2 = u^2 \notin C$. The element $t_2$ is transcendental over $K_0$, because $u$ is algebraic over $K_0(t_2)$. Also $K_0(t_2) \subseteq K_0(u)$, so $K_0(t_2)$ is immediate over $K_0$.

(2) We have $\nu(u - g_\rho) = \nu(g - g_\rho + v) = 2\beta_{\rho+1}$, because $\nu(v) = \beta_1 > 2\beta^* > 2\beta_{\rho+1}$. These values increase strictly to $2\beta^* = \operatorname{dist}(u, K_0)$, so they are cofinal in $\nu(u - K_0)$. So $(g_\rho)$ is a pCs in $K_0$ with the limit $u$, and it is of transcendental type by Lemma 3.58.4, part 2. Lemma 9.110.7 with $p = 2$ gives the claim.

(3) In characteristic $2$, $\theta^2 - \theta = v^4 + v^2 = (v^2 + v)^2 = t_2$, and $\theta = v^2 = u + v$. Also $\operatorname{dist}(v, L) \ge \nu(v) = \beta_1 > 2\beta^*$. Lemma 9.105.32, part 2, gives $\operatorname{dist}(\theta, L) = \operatorname{dist}(u, L) = 2\beta^*$. If $\nu(\theta - b) \ge 2\beta^*$ for some $b \in L$, then $\nu(u - b) \ge \min(\nu(\theta - b), \nu(v)) \ge 2\beta^*$, against part 2. So $\theta \notin L$, and $Y^2 - Y - t_2$ is irreducible over $L$. Since $\theta \in H$, Lemma 9.110.16, part 1, gives the rest. $\square$

So one class with a negative depth occurs inside $H$. We know no second root in $H$ over this $L$ with a different depth.

### Part D. A scaling and the seed problem

In this part $p = 2$, $m = 2$, $\gamma_1 = 1$ and $\gamma_2 = \sqrt2$. So $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, which Setting 9.80.11 allows. Put $\lambda = 1 + \sqrt2$. A scaling of $H$ by $\lambda$ multiplies all depths over a stable base by $\lambda$. So one root of negative depth gives roots of all the depths $\lambda^n e_0$, and Part A applies.

**Lemma 9.110.20 (the scaling).** Put $\mu(\sum_\gamma f_\gamma t^\gamma) = \sum_\gamma f_\gamma t^{\lambda\gamma}$ for $\sum_\gamma f_\gamma t^\gamma \in H$.

1. $\lambda\Gamma = \Gamma$, and $\gamma \mapsto \lambda\gamma$ is an order-preserving automorphism of the group $\Gamma$.
2. $\mu$ is a field automorphism of $H$ with $\nu(\mu f) = \lambda\nu(f)$. So $\mu$ and $\mu^{-1}$ are continuous.
3. $\mu(x_1) = x_1x_2$, $\mu(x_2) = x_1^2x_2$, $\mu^{-1}(x_1) = x_1^{-1}x_2$ and $\mu^{-1}(x_2) = x_1^2x_2^{-1}$. So $\mu(K_0) = K_0$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) $\lambda \cdot 1 = 1 + \sqrt2$, $\lambda\sqrt2 = 2 + \sqrt2$, $\lambda^{-1} = \sqrt2 - 1$ and $\lambda^{-1}\sqrt2 = 2 - \sqrt2$. All four lie in $\Gamma$. Since $\lambda > 0$, the map preserves the order. (2) An order-preserving automorphism of $\Gamma$ maps well-ordered sets to well-ordered sets and respects sums of exponents. So $\mu$ is a ring automorphism of $H$, with the inverse given by $\lambda^{-1}$. The value of $\mu f$ is $\lambda$ times the least exponent of $f$. (3) This is part 1 with $x_1 = t^1$ and $x_2 = t^{\sqrt2}$. $\square$

Choose $\alpha, \beta \in \Gamma$ with $\beta < \lambda q$, where $q = \alpha/(\lambda - 1)$. For $n \ge 0$ put
$$\zeta_n = \lambda^{-(n+1)}\beta + \alpha\sum_{i=1}^n\lambda^{-i}, \qquad T = \sum_{n \ge 0}t^{\zeta_n}.$$

**Lemma 9.110.21 (a self-similar base).**

1. $\zeta_n \in \Gamma$, the $\zeta_n$ increase strictly, and $\zeta_n \to q$.
2. $\mu(T) = t^\alpha T + t^\beta$.
3. The element $t_2 = T$ satisfies the hypotheses of Definition 9.105.30, and $\operatorname{dist}(T, K_0) = q$. The closure $L$ of $K_0(T)$ in $\mathbb{M}$ lies in $H$, and $\mu(L) = L$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* (1) $\lambda^{-1}\Gamma = \Gamma$ gives $\zeta_n \in \Gamma$. Next, $\zeta_{n+1} - \zeta_n = \lambda^{-(n+1)}(\alpha - \beta(1 - \lambda^{-1})) = \lambda^{-(n+2)}(\lambda - 1)(\lambda q - \beta) > 0$. The limit is $\alpha\sum_{i \ge 1}\lambda^{-i} = \alpha/(\lambda - 1) = q$.

(2) $\lambda\zeta_0 = \beta$, and for $n \ge 1$, $\lambda\zeta_n = \lambda^{-n}\beta + \alpha\sum_{i=0}^{n-1}\lambda^{-i} = \alpha + \zeta_{n-1}$. So $\mu(T) = t^\beta + \sum_{n \ge 1}t^{\alpha + \zeta_{n-1}} = t^\beta + t^\alpha T$.

(3) By Lemma 9.5.47, $T$ is transcendental over $K_0$, $K_0(T)/K_0$ is immediate, $\operatorname{dist}(T, K_0) = q$, and the approximation type of $T$ over $K_0$ is transcendental. As in the proof of Proposition 9.110.19, part 1, Lemma 9.6.1, part 1, and Lemma 9.8.2, part 3, give $T \notin C$. The field $K_0(T)$ lies in $H$, and $H$ is closed, so $L \subseteq H$. By Lemma 9.110.20, part 3, and part 2, $\mu(K_0(T)) = K_0(t^\alpha T + t^\beta) = K_0(T)$. Since $\mu$ is a homeomorphism of $H$ onto itself, it maps the closure $L$ of $K_0(T)$ onto itself. $\square$

**Theorem 9.110.22 (one seed gives a weak design).** Keep Lemma 9.110.21. Let $\theta_0 \in H \setminus L$ with $\wp(\theta_0) \in L$ and $e_0 = \operatorname{dist}(\theta_0, L) < 0$. We call such an element a *seed*. For $n \ge 1$ put $\theta_n = \mu^n(\theta_0)$ and $a_n = \mu^n(\wp(\theta_0))$. Then $a_n \in L$, $\wp(\theta_n) = a_n$, $\theta_n \in H \setminus L$ and $\operatorname{dist}(\theta_n, L) = \lambda^ne_0$. After shifts of the $\theta_n$ by elements of $L$ and a choice of monomials $c_n \in K_0$, these data are a weak Artin-Schreier design over $L$ with $\delta(F) = 2$ and $B_\infty \subseteq H$. The conclusions 1 to 3 of Corollary 9.110.17 hold with $\kappa_n = \lambda^n|e_0|$, and
$$\sigma_N = \frac{|e_0|\lambda(\lambda^N - 2^{-N})}{2\lambda - 1}, \qquad D_N = \frac{|e_0|\lambda\big(2(\lambda - 1)\lambda^N + 2^{-N}\big)}{2\lambda - 1}, \qquad d_{n,N} = -(\lambda^n|e_0| - \sigma_N).$$

Status: a result of this project, checked line by line in a separate reading, with one repair, which we apply: the coefficients $c_n$ are chosen, so that (AS3) holds, before Theorem 9.110.4 is applied. It needs no outside input beyond [EP], through Lemmas 9.105.36 and 9.105.40. The existence of a seed is open.

This statement is not in Lean.

*Proof.* Since $\mu(L) = L$, $a_n \in L$. The map $\mu$ is a field automorphism, so it commutes with $\wp$, and $\wp(\theta_n) = a_n$. For $f \in H$,
$$\operatorname{dist}(\mu f, L) = \sup_{l \in L}\nu(\mu f - l) = \sup_{l' \in L}\nu(\mu(f - l')) = \lambda\operatorname{dist}(f, L),$$
since $\mu(L) = L$. Induction gives $\operatorname{dist}(\theta_n, L) = \lambda^ne_0$, which is finite, so $\theta_n \notin L$. These depths are pairwise distinct, and $\kappa_n = \lambda^n|e_0|$ increases strictly to $\infty$. Lemma 9.110.16 gives (AS1), (AS2), the value group and the residue field. Shift each $\theta_n$ by some $b_n \in L$ with $\nu(\theta_n - b_n) > -\kappa_n - 1$, and put $c_n = t^{w_n}$ with $w_n \in \Gamma$ and $w_n > \max(w_{n-1}, \kappa_n + n)$. Then (AS3) holds, as in the proof of Corollary 9.110.17, so the data are a design. Theorem 9.110.4 and Proposition 9.110.1 give the rest, as in the proof of Corollary 9.110.17.

For the closed form, Proposition 9.110.1 gives $\sigma_{N+1} = \sigma_N + (\kappa_{N+1} - \sigma_N)/2 = \sigma_N/2 + \kappa_{N+1}/2$ with $\sigma_0 = 0$. So
$$\sigma_N = \sum_{i=1}^N\kappa_i2^{-(N-i+1)} = |e_0|2^{-(N+1)}\sum_{i=1}^N(2\lambda)^i = |e_0|2^{-(N+1)}\frac{2\lambda\big((2\lambda)^N - 1\big)}{2\lambda - 1},$$
which is the stated value. Then $D_N = \kappa_{N+1} - \sigma_N$. $\square$

The only missing input is a seed. The rest of this part shows that the obvious elements of $L$ give no seed. We need two facts on supports.

**Lemma 9.110.23 (elements of $K_0$ have discrete support).** For $c \in K_0$, every bounded interval contains only finitely many points of $\operatorname{supp}(c)$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Let $c \ne 0$. Write $c = P/Q$ with $P$ and $Q$ finite sums of monomials, and $Q = q_bt^b(1 - \epsilon)$, where $q_b \in k^\times$, $b = \nu(Q)$, and $\epsilon$ is a finite sum of monomials with positive exponents. Then $c = q_b^{-1}t^{-b}P\sum_{k \ge 0}\epsilon^k$. Its support lies in $-b + \operatorname{supp}(P) + M_\epsilon$, where $M_\epsilon$ is the monoid generated by the finitely many exponents of $\epsilon$. These exponents are positive, so $M_\epsilon$ has only finitely many elements below each bound. $\square$

**Lemma 9.110.24 (one negative accumulation point).** Let $p = 2$, $a \in H$ and $q < 0$. Assume that $\operatorname{supp}(a) \cap (q - \varepsilon, q)$ is infinite for every $\varepsilon > 0$, and that $\operatorname{supp}(a) \cap I$ is finite for every bounded interval $I$ whose closure does not contain $q$. Then $a \notin \wp(H)$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* Fix $\varepsilon$ with $0 < \varepsilon < |q|/3$, and put $W = (q - \varepsilon, q + \varepsilon)$. The set $A_0 = \operatorname{supp}(a) \cap \big([\nu(a), q - \varepsilon] \cup [q + \varepsilon, 0]\big)$ is finite. Let $s \in \operatorname{supp}(a) \cap (q - \varepsilon, q)$. Since $\Gamma$ is free of finite rank, there is an integer $j(s) \ge 0$ with $s \in 2^{j(s)}\Gamma \setminus 2^{j(s)+1}\Gamma$. Put $\gamma'(s) = 2^{-j(s)}s$. It lies in $\Gamma \setminus 2\Gamma$, and it is negative. The terms of $\rho_{\gamma'(s)}(a)$ sit at the points $2^is$ with $i \ge -j(s)$. For $i \ge 1$, $2^is \le 2s < 2q < q - \varepsilon$. For $i \le -1$, $2^is \in [s/2, 0)$, and $s/2 > (q - \varepsilon)/2 > q + \varepsilon$. So every point other than $s$ lies outside $W$ and is negative, and it carries a term only if it lies in $A_0$. A point $r \in A_0$ equals $2^is$ only for $s = 2^{-i}r$. Since $(q - \varepsilon)/q < 2$, at most one $i$ puts $2^{-i}r$ in $(q - \varepsilon, q)$. So only finitely many $s$ have another point of their chain in $A_0$. For every other $s$ in the infinite set $\operatorname{supp}(a) \cap (q - \varepsilon, q)$, $\rho_{\gamma'(s)}(a) = a_s^{1/2^{j(s)}} \ne 0$. Lemma 9.110.18, part 2, gives $a \notin \wp(H)$. $\square$

**Proposition 9.110.25 (no seed from $T + K_0$).** Keep Lemma 9.110.21, and let $c \in K_0$.

1. If $q < 0$, then $T + c \notin \wp(H)$.
2. If $q \ge 0$, then every root $\theta \in H$ of $Y^2 - Y - (T + c)$ has $\operatorname{dist}(\theta, L) \ge 0$.

So no root of $Y^2 - Y - (T + c)$ is a seed.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The support of $T$ is the set of the $\zeta_n$, which increase to $q$. By Lemma 9.110.23, adding $c$ changes only finitely many points of the support in each bounded interval. (1) So $T + c$ satisfies the hypotheses of Lemma 9.110.24. (2) Let $\varepsilon > 0$. Only finitely many $\zeta_n$ lie below $-\varepsilon$, since $\zeta_n \to q \ge 0$. The support of $c$ is bounded below, so by Lemma 9.110.23 only finitely many of its points lie below $-\varepsilon$. Lemma 9.110.18, part 3, with $E = L$ gives the claim. $\square$

The next lemma shows that the same happens for every element with an affine relation of this form.

**Lemma 9.110.26 (affine self-similarity forces one accumulation point).** Let $\lambda > 1$ be real with $\lambda\Gamma = \Gamma$, let $\mu$ be the scaling by $\lambda$ as in Lemma 9.110.20, and let $T' \in H$ satisfy $\mu(T') = t^\alpha T' + c$ with $\alpha \in \Gamma$ and $c \in K_0$. Then the set $S$ of the accumulation points of $\operatorname{supp}(T')$ lies in $\{\alpha/(\lambda - 1)\}$.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The closure of a well-ordered subset $A$ of $\mathbb{R}$ is well ordered. Indeed, let $x_1 > x_2 > \cdots$ lie in the closure. Each point of the closure outside $A$ is approached from below by points of $A$, so we may pick points of $A$ in $(x_{i+1}, x_i]$ for each $i$. They form a strictly decreasing sequence in $A$, which is false. So $S$ is closed, well ordered and bounded below. Scaling multiplies the accumulation points by $\lambda$, and the factor $t^\alpha$ shifts them by $\alpha$. By Lemma 9.110.23, adding $c$ changes no accumulation point. So $\lambda S = \alpha + S$. Put $q' = \alpha/(\lambda - 1)$ and $\phi(s) = \lambda s - \alpha$. Then $\phi$ is a bijection of $S$ onto itself, and $q'$ is its fixed point. If $s \in S$ and $s < q'$, then $\phi^n(s) = q' + \lambda^n(s - q') \to -\infty$, which is false, since $S$ is bounded below. If $s > q'$, then $\phi^{-n}(s) = q' + \lambda^{-n}(s - q')$ is a strictly decreasing sequence in $S$, which is false. $\square$

So, for an affine relation of this form: if $S = \{q'\}$ with $q' < 0$, the element has no root in $H$ (Lemma 9.110.24). If $S$ is empty, or $S = \{q'\}$ with $q' \ge 0$, then its roots in $H$ have depth $0$ over $L$ (Lemma 9.110.18, part 3, and Lemma 9.110.16, part 2). In each case it gives no seed. In the first case we use that a well-ordered set accumulates only from below, so that the hypotheses of Lemma 9.110.24 hold.

**Corollary 9.110.27 (the candidate has no root in $H$).** Let $p = 2$, keep the candidate base of Part B, and let $s = t^\eta$ be a monomial with $\eta \in \Gamma$ and $e = \eta + \delta < 0$. Then $s^2t_2 \notin \wp(H)$. So the roots of $Y^2 - Y - s^2t_2$ lie in $\mathbb{M} \setminus H$, and Lemma 9.110.16 cannot give (AS2) for the natural candidate or for the refined candidate of Remark 9.110.15.

Status: a result of this project, checked line by line in a separate reading; it needs no outside input.

This statement is not in Lean.

*Proof.* The support of $s^2t_2 = (su)^2$ is the set of the numbers $2\eta + 2\delta_j$, which increase strictly to $2e < 0$. So Lemma 9.110.24 applies. A shift of a root by an element of $L \subseteq H$ does not change whether it lies in $H$. $\square$

We now state the open problem of this part.

**Question 9.110.28 (the seed problem).** Keep Setting 9.80.11 with $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $p = 2$. Are there $\alpha, \beta$ as in Lemma 9.110.21, or more generally an element $T \in H$ that satisfies the hypotheses of Definition 9.105.30 with $\mu(L) = L$ for the closure $L$ of $K_0(T)$, such that some element of $L$ has a root in $H \setminus L$ of negative depth over $L$?

Status: open.

This statement is not in Lean.

By Theorem 9.110.22, a positive answer gives a weak Artin-Schreier design at $p = 2$ with $\delta(F) = 2$ and $B_\infty \subseteq H$. By Lemma 9.110.18, part 2, an element $a \in L$ has a root in $H$ if and only if all its sums $\rho_{\gamma'}(a)$ vanish. So the seed problem asks for an element of $L$ whose sums $\rho_{\gamma'}$ all vanish and whose roots in $H$ have negative depth over $L$. By Lemma 9.110.18, part 3, its support must accumulate below $0$. By Proposition 9.110.25 and Lemma 9.110.26, it cannot satisfy an affine relation of the form of Lemma 9.110.26.

**Remark 9.110.29 (what a weak design gives).** Suppose that a weak Artin-Schreier design exists. By Corollary 9.107.67, part 1, $\delta(F) = 2$, $(x, t_1, t_2)$ are data of T5-R, and the order $(t_1, t_2)$ is of kind WD. Since $t_1$ is weak over $L = L_{t_2}$, Theorem 9.107.4 shows that $F$ lies in R_bi if and only if $F$ lies in (O) and $t_2$ is weak over $L' = L_{t_1}$. If $t_2$ is Krasner approximable over $L'$, then M($F$) holds by Corollary 9.100.15 in its mirror order, where the roles of $t_1$ and $t_2$ are exchanged. For the designs of Corollary 9.110.17 and Theorem 9.110.22, $\hat F$ is the closure of $B_\infty$ (Lemma 9.105.31, part 4), so $\hat F \subseteq H$, and $\hat F$ has the value group $\Gamma$ and the residue field $k$. We do not know whether such a field lies in (O), whether $t_2$ is weak over $L'$, or whether M($F$) holds. We claim no counterexample.

Status: a remark of this project, checked line by line in a separate reading, with one citation repair, which we apply: the case in which $t_2$ is Krasner approximable over $L'$ uses Corollary 9.100.15 in its mirror order. This case is relative to Lemma 9.100.5, through Corollary 9.100.15.

This statement is not in Lean.

### What stays open

1. The seed problem, Question 9.110.28.
2. Whether a weak Artin-Schreier design exists at $p = 2$. By Theorem 9.110.4 it suffices to find one design over some $L$ whose first layer increases strictly to $\infty$, and by Corollary 9.110.17 it suffices to find one $L \subseteq H$ with roots in $H$ of unbounded negative depth. Conversely, an impossibility proof must at least exclude these cases (Remark 9.110.5).
3. (AS2) for the refined candidate of Remark 9.110.15. Its roots do not lie in $H$ (Corollary 9.110.27), so a proof must control the parts of its roots outside $H$ directly.
4. Designs at $p \ge 3$. Lemmas 9.110.6, 9.110.8 and 9.110.16, Proposition 9.110.9 and Proposition 9.110.11 hold at every $p$. But the budget law is only an inequality there (Theorem 9.105.41), and Part A has no analogue. The criterion of Lemma 9.110.18 and the obstructions of Part D are proved only at $p = 2$.
5. Orders of kind WD that do not come from designs.
6. For a weak design, if one exists: whether $F$ lies in (O), whether $t_2$ is weak over $L'$, and whether M($F$) holds (Remark 9.110.29).
7. A second root in $H$ over the base of Proposition 9.110.19 with a depth different from $2\beta^*$.
8. The Lean form of this section.

### Exercises

1. Check Corollary 9.110.3 from Theorem 9.110.2 and Proposition 9.110.1. *Hint:* with $\kappa_1 = 2g$ the formula for $D_N$ gives a constant.
2. In Theorem 9.110.4 take $\kappa_n = n$. Show that $D_N = 2 - 2^{-N}$ and $\sigma_N = N - 1 + 2^{-N}$. *Hint:* $G_n = 1$ and $D_0 = \kappa_1 = 1$.
3. Show that the closed forms of Theorem 9.110.22 satisfy $\sigma_{N+1} = \sigma_N/2 + \kappa_{N+1}/2$ and $D_N = \kappa_{N+1} - \sigma_N$. *Hint:* $\kappa_{N+1} = \lambda^{N+1}|e_0|$, and $\lambda^{N+1} - \lambda(\lambda^N - 2^{-N})/(2\lambda - 1) = \lambda\big(2(\lambda - 1)\lambda^N + 2^{-N}\big)/(2\lambda - 1)$.
4. Let $p = 2$, and let $\gamma' \in \Gamma \setminus 2\Gamma$ be negative. Show that $t^{\gamma'} \notin \wp(H)$ and that $t^{2\gamma'} + t^{\gamma'} \in \wp(H)$. *Hint:* Lemma 9.110.18, part 2. For the second element, $\rho_{\gamma'} = 1 + 1$, and it is $\wp(t^{\gamma'})$.
5. Check the identity $\nu(\psi) = d_2 + |d_1|/2 - (\delta - \delta_1)/2$ of Corollary 9.110.13. *Hint:* $d_n = \eta_n + \delta$ with $\eta_n + \delta < 0$, and Proposition 9.110.11 with $p = 2$.
6. Show that $\lambda = 1 + \sqrt2$ satisfies $\lambda^2 = 2\lambda + 1$, and deduce $\lambda^{-1} = \lambda - 2$. Use this to check Lemma 9.110.20, part 1. *Hint:* $\lambda^{-1}\sqrt2 = (\lambda - 2)\sqrt2$.
7. In Proposition 9.110.19, show that $\theta + 1$ is the other root of $Y^2 - Y - t_2$, and that it has the same depth over $L$. *Hint:* Lemma 9.105.32, part 1.

### What this section does not prove

1. It does not construct or exclude a weak Artin-Schreier design, at any $p$.
2. It does not prove that a weak design must have a first layer that increases strictly to $\infty$. Theorems 9.110.2 and 9.110.4 give sufficient conditions only.
3. It does not decide (AS2) for the refined candidate, or the existence of a seed.
4. It does not prove exact laws at $p \ge 3$, or the criterion of Lemma 9.110.18 at $p \ge 3$.
5. It does not decide M on R_bi, so it does not prove CP3'.
6. It does not edit the sections whose questions it continues, except for one sentence in "What stays open" of Section 9.107.
7. It does not formalize any statement in Lean.

### The next step

The most concrete next step is the seed problem. It asks for one element of one field $L \subseteq H$, and Lemma 9.110.18 turns it into a question about supports: the element must have all its sums $\rho_{\gamma'}$ equal to $0$ and a support that accumulates below $0$, and it cannot satisfy an affine relation under the scaling. A second route is (AS2) for the refined candidate, which needs control of the parts of the roots outside $H$. A third route is an obstruction: a proof that no design over any $L$ has a first layer that increases strictly to $\infty$. Such a proof would not by itself exclude weak designs (Remark 9.110.5).

### Status

- Every statement of Parts A to D is a result of this project, checked line by line in a separate reading, except Question 9.110.28, which is open. Each status line above names its outside inputs.
- The repairs found in that reading, which we apply: two repairs of scope in Remark 9.110.5; the hypothesis on $s$ in Proposition 9.110.9; the condition on $\kappa_1$ in Remark 9.110.10; the exceptional index in Corollary 9.110.12; the proof of Lemma 9.110.16, part 3, at $p \ge 3$; the choice of the coefficients in Corollary 9.110.17 and Theorem 9.110.22; the case of an empty set of accumulation points in the paragraph after Lemma 9.110.26; and a citation in Remark 9.110.29.
- Written for this section: the exercises, the general form of Lemma 9.110.7, the use of Lemma 9.107.41 in the proofs of Theorems 9.110.2 and 9.110.4, the last sentence of Corollary 9.110.13, and the comparisons with earlier sections.
- Relativity: Remark 9.110.29 is relative to Lemma 9.100.5, through Corollary 9.100.15. The rest uses only [EP] and [Kap42], as named in the status lines.
- No proof uses [KT18, Lemma 2.4], Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

At $p = 2$ the exact laws of Section 9.107 do more than constrain a design. When the first layer of depths increases strictly, they compute the whole table of depths, and the table leaves room for coefficients that make $t_1$ weak. So the question whether a weak design exists moves from the depth arithmetic to the immediacy of the tower. The natural roots, built from one Hahn series with one accumulation point, have exact depths but make the tower ramified, by a simple count of exponents. Roots inside $H$ avoid ramification, and the $\rho$-criterion decides at $p = 2$ which elements of $H$ have such roots. The scaling of $H$ by $1 + \sqrt2$ turns one root of negative depth into a whole weak design. The seed problem is the one question left in this route.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a complete field of rank one is henselian, and a finite extension satisfies the fundamental inequality, in Parts B and C, and through Lemmas 9.105.36 and 9.105.40 in Parts A, C and D.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: only through Lemmas 3.58.3 and 3.58.4, in Lemmas 9.110.7 and 9.110.8 and Proposition 9.110.19.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495. Not used as an input.

Cross-references: Section 3.58 (Lemmas 3.58.3 and 3.58.4), Section 9.5 (Lemmas 9.5.44 and 9.5.47), Section 9.6 (Lemma 9.6.1), Section 9.8 (Lemma 9.8.2), Section 9.80 (Setting 9.80.11), Section 9.100 (Lemma 9.100.5, Corollary 9.100.15), Section 9.105 (Definitions 9.105.30 and 9.105.37, Lemmas 9.105.31, 9.105.32, 9.105.36, 9.105.38 and 9.105.40, Theorems 9.105.33 and 9.105.41), Section 9.107 (Theorem 9.107.4, Lemmas 9.107.36, 9.107.41 and 9.107.58, Theorems 9.107.37, 9.107.40, 9.107.59 and 9.107.60, Corollaries 9.107.61 and 9.107.67, Remark 9.107.42, Proposition 9.107.65).
