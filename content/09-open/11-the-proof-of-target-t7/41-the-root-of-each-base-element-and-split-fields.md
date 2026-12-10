---
title: The root of each base element and split fields
nodes: []
sources: [Kuh-book, KK05, CP19, CJS20, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The root of each base element and split fields

Problem 11.36.10 asks two questions about the field $L = \mathbb{F}_c(u)$, where $u = s_0^{1/p}$ for an element $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$. The first question is whether $d_L(u) = \rho$, where $\rho = \operatorname{dist}(u, \mathbb{F}_c)$. The weaker question is whether the supremum $\delta = \sup_{f \in L}|du + f\,dy|$ is not attained or rational. This section answers both questions, given the claims of Sections 6.10 and 6.19.

The weaker question has a positive answer for a simple reason: $\delta = \rho$ always (Theorem 11.41.1). For each $c' \in \mathbb{F}_c$ the element $u - c'$ is in $L$, and its differential is $du$ plus a multiple of $dy$. So the distance of $u$ to $\mathbb{F}_c$ is a lower bound for $\delta$. The upper bound is the norm of the derivation $\partial_u$, which Corollary 6.19.9 computes. So $\delta$ is rational, $D(L) = \mathbb{Z}[1/p]$ for each $s_0$, and the general question of Problem 11.27.13 has a positive answer (Corollary 11.41.2).

The first question, as it is stated, has a negative answer. The number $\rho$ depends on the generator $u$ of $L$, and so does the equality. For $p$ odd or even, the element $s_0 = t + x^{-p(p+1)}$ gives the field $L_0 = \mathbb{F}_c(t^{1/p})$ with $\rho = 0$ and $d_{L_0}(u) = -p$ (Proposition 11.41.10). But each field $L$ has a good generator: there is always a generator $s_1$ of $\mathbb{F}_c^p(s_0)$ in the T-class or in the X-class of Theorem 11.36.5 (Corollary 11.41.7). Then $d_L(u_1) = \rho_1$, and Theorem 11.36.4 describes all distances of $L$. Proposition 11.41.9 then decides the equality for each generator by one inequality. For the element $t + t^2/x$ with $p$ odd, which Section 11.36 left open, the equality holds (Example 11.41.12).

The tool for the good generator is a normal form (Theorem 11.41.6). We call a field *split* if its distance is the minimum of two terms, as in Theorem 6.19.19, for a $p$-basis. One step by a $p$-th root over a split field has a normal form in which the new root is as close to the small field as to the large field, if we can bound the distance of the root to all $p$-th powers of $\mathbb{F}_c$. The number $\pi(\xi) = \inf_m \operatorname{dist}(\xi, \mathbb{F}_c^{p^m})$ gives this bound (Lemma 11.41.5). Lemma 6.10.11 shows $\pi(\omega(b)) \ge 0$ for each sequence $b$, and this one fact replaces the explicit approximants of Section 11.36. The normal form needs one more element, a *corrector*, when the two terms of the distance are equal. For $\mathbb{F}_c$ the corrector is $x^{-1}$.

So the method goes further than one step. Each field after two base steps over $\mathbb{F}_c$ is split, and each field after three base steps has $D = \mathbb{Z}[1/p]$. Some towers stay split for each length: the towers of Case 1 steps from $\mathbb{F}_c$, and $\mathbb{F}_c(x^{1/p^n})$ for each $n$, with (G) for $c$ alone (Corollary 11.41.8). What stays open is a tie in a field after two base steps that has no known corrector, for example in $\mathbb{F}_c(x^{1/p^2})$, of the type $(2/p^2, 0)$ (Problem 11.41.14). Section 11.43 answers this problem, given the claims of Sections 6.10 and 6.19: with the other order of the $p$-basis the corrector is $\theta^{-1}$, and each field after a finite number of base steps is split.

We are honest about the value of the results. They give Target T7 and Target T7$^{\mathrm{M}}$ at each field obtained from the field $F$ of Corollary 6.10.17 by the steps of Proposition 11.27.7 with at most three base steps (Corollary 11.41.11). This is conditional on the claims that Theorem 11.27.3 uses and on the claims of Sections 6.10 and 6.19. For $m = 2$ the pairs lie in the cell 1, and Theorem 3.48.7, through [CP19] and [CJS20], already gives M and local uniformization. For each $m$, Theorem 7.14.1, part 1, a result of this project that no outside expert has read, gives HR, M and local uniformization for these fields by another route. So the results are about the method of Section 11.27, the class $\mathcal{W}$. This section does not prove (UP$_3$), Problem 11.9.5 or Target T7 in general.

### The setting

We use the setting and the notation of Section 11.36: $k$ is algebraically closed of characteristic $p > 0$, $H = k((x^{\mathbb{Q}}))$ with $\nu(x) = 1$, $\omega(a) = \sum_{l \ge 1}a_lx^{-1/p^l}$, $c$ is a sequence with (G), $t = \omega(c)$, and $\mathbb{F}_c$ is the closure of $k(x, t)$ in $H$. For $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$ we have $u = s_0^{1/p}$, $L = \mathbb{F}_c(u)$, $\alpha = \bar D_ts_0$, $\beta = \bar D_xs_0$, $\rho = \operatorname{dist}(u, \mathbb{F}_c)$, Case 1 or Case 2, and the element $y$ with $e_y = d_{\mathbb{F}_c}(y)$. For a valued field $N$ we write $d_N(g) = \operatorname{dist}(g, N^p)$ and $D(N) = \{d_N(g) : g \in N \setminus N^p\}$.

We use these facts with their status: Lemma 6.10.11, Theorem 6.10.15, Lemma 6.16.17, the standing setting of Section 6.19 with (K1) to (K4) and (E4), Definition 6.19.2, Proposition 6.19.3, Lemma 6.19.6, Corollary 6.19.9, Lemma 6.19.16, Theorem 6.19.19, and Lemmas 11.36.1 to 11.36.3, Theorem 11.36.4 and Corollary 11.36.6. We also use Exercise 3 of Section 11.9: a finite extension $N'$ of $N$ has $[N' : N'^p] = [N : N^p]$.

### The supremum is the distance to the base

**Theorem 11.41.1 (the supremum is the distance to the base).** Let $M$ be a complete field of rank one and characteristic $p$ with $[M : M^p] = p^2$. Let $s \in M \setminus M^p$, let $\theta = s^{1/p}$ in an algebraic closure, put $M' = M(\theta)$, and let $y \in M$ with $M = M^p(s, y)$. Put $\rho = \operatorname{dist}(\theta, M)$ and $\delta = \sup_{f \in M'}|d\theta + f\,dy|$, with the norm of Definition 6.19.2 on $\Omega_{M'}$.

1. $M'$ is complete of rank one with $[M' : M'^p] = p^2$, and $(\theta, y)$ is a $p$-basis of $M'$.
2. $\delta = \rho = d_M(s)/p$.
3. $D(M') \subseteq (\rho + \Gamma_{M'}) \cup (d_{M'}(y) + \Gamma_{M'})$.

This statement is not in Lean. The formula of Lemma 6.19.6 that part 3 uses is `Singularity.norm_smul_add_smul_eq_max` and `Singularity.exists_norm_smul_add_smul_eq_of_forall_exists_lt`, in multiplicative notation.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses (F1), (K1) to (K3), Definition 6.19.2, Proposition 6.19.3, Lemma 6.19.6 and Corollary 6.19.9 with their status.

*Proof.* (1) $M'$ is a finite extension of $M$, so it is complete of rank one by (F1), and $[M' : M'^p] = p^2$ by Exercise 3 of Section 11.9. We have $M'^p = M^p(s)$, so $M'^p(\theta, y) \supseteq M^p(s, y) = M$, and it contains $\theta$. So $M'^p(\theta, y) = M'$, and $(\theta, y)$ is a $p$-basis because $[M' : M'^p] = p^2$.

(2) Let $\partial_\theta$ and $E$ be the derivations of $M'$ dual to $(\theta, y)$ by (K1). The derivation $\partial_\theta$ is $0$ on $M'^p(y) = M^p(s, y) = M$, so it is the $M$-linear derivation $D_\theta$ of Corollary 6.19.9 for $g = s$. By (K2), $dg = \partial_\theta(g)\,d\theta + E(g)\,dy$ for $g \in M'$. For $g \in M$ this gives $dg = E(g)\,dy$, because $\partial_\theta g = 0$.

Lower bound. Let $b \in M$. Then $d(\theta - b) = d\theta - E(b)\,dy$, and this form is not $0$, because $d\theta$ and $dy$ are a basis. So $\theta - b \notin M'^p$ by (K3), and Proposition 6.19.3, part 3, gives
$$|d\theta + (-E(b))\,dy| = d_{M'}(\theta - b) \ge \nu(\theta - b - 0^p) = \nu(\theta - b).$$
So $\delta \ge \nu(\theta - b)$ for each $b \in M$, and $\delta \ge \rho$.

Upper bound. By Definition 6.19.2 with $D = \partial_\theta$, for each $f \in M'$
$$|d\theta + f\,dy| \le \nu\bigl(\partial_\theta\theta + f\,\partial_\theta y\bigr) - |\partial_\theta| = \nu(1) - |\partial_\theta| = \rho,$$
because $\partial_\theta y = 0$ and $|\partial_\theta| = -\rho$ by Corollary 6.19.9, part 2. So $\delta \le \rho$. Finally $s - b^p = (\theta - b)^p$ for $b \in M$, so $d_M(s) = p\rho$.

(3) By Proposition 6.19.3, part 3, $D(M')$ is the set of the norms $|dg|$ with $g \notin M'^p$, and these forms are not $0$. Lemma 6.19.6 with $e_1 = d\theta$ and $e_2 = dy$ puts each such norm in $|dy| + \Gamma_{M'}$ if $\delta$ is not attained, and in $(\delta + \Gamma_{M'}) \cup (|dy| + \Gamma_{M'})$ if it is attained. Here $\delta = \rho$ by part 2, and $|dy| = d_{M'}(y)$. $\square$

The proof does not use the field $\mathbb{F}_c$. The theorem says that, in $p$-degree two, a root $\theta$ can fail to be close to $M'^p$, but each differential $d\theta + f\,dy$ is never better than $\rho$, and the best ones come from the elements $\theta - b$ with $b \in M$.

**Corollary 11.41.2 (the weaker question of Problem 11.36.10).** Let $c$ satisfy (G), and let $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$, with $u$, $L$, $y$ and $\rho$ as in Section 11.36. Then $\delta = \rho \in \mathbb{Z}[1/p]$. So $\delta$ is rational, $D(L) = \mathbb{Z}[1/p]$, and no distance of $L$ is attained. In particular the general question of Problem 11.27.13 has a positive answer, given the claims.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.41.1, Lemmas 11.36.1 and 11.36.3, Theorem 6.19.19 and Lemma 6.16.17 with their status.

*Proof.* By Lemma 11.36.1, $\mathbb{F}_c$ is complete of rank one with $[\mathbb{F}_c : \mathbb{F}_c^p] = p^2$, and by its proof, part 3, $\mathbb{F}_c = \mathbb{F}_c^p(s_0, y)$. Theorem 11.41.1 with $M = \mathbb{F}_c$, $s = s_0$ and $\theta = u$ gives $\delta = \rho$, and $\rho \in \mathbb{Z}[1/p]$ by Lemma 11.36.1, part 4. By Lemma 11.36.1, part 1, $\Gamma_L = \mathbb{Z}[1/p]$, and $d_L(y) = e_y \in \{0, 2\}$ by Lemma 11.36.3. So Theorem 11.41.1, part 3, gives $D(L) \subseteq \mathbb{Z}[1/p]$. For $e \in L^\times$, Lemma 6.16.17, part 2, gives $d_L(e^py) = e_y + p\nu(e)$, and these numbers fill $\mathbb{Z}[1/p]$. The last claim is Lemma 11.36.1, part 1. $\square$

So Theorem 11.36.4, part 1, applies to each $s_0$. The corollary does not say if $\delta$ is attained, and it does not give a formula for the distances. The rest of the section gives both, through a good generator.

### Split fields

**Definition 11.41.3 (split fields and correctors).** Let $N$ be a complete field of rank one and characteristic $p$ with $[N : N^p] = p^2$.

1. Let $(z_1, z_2)$ be a $p$-basis of $N$, let $\partial_1, \partial_2$ be the dual derivations of (K1), and let $r_1, r_2$ be real numbers. We say that $N$ is *split by $(z_1, z_2)$ with $(r_1, r_2)$* if $d_N(g) = \min(\nu(\partial_1g) + r_1, \nu(\partial_2g) + r_2)$ for each $g \in N \setminus N^p$.
2. We say that $N$ is *well split* by $(z_1, z_2)$ with $(r_1, r_2)$ if it is split by them, if $\mathbb{F}_c \subseteq N \subseteq H$ as valued fields, $\Gamma_N = \mathbb{Z}[1/p]$, the residue field of $N$ is $k$, and $\pi(z_i) \ge r_i$ for $i = 1, 2$, with $\pi$ as in Lemma 11.41.5.
3. Let $N$ be well split by $(z_1, z_2)$ with $(r_1, r_2)$. A *corrector* is an element $q \in N$ with $\partial_1q = 0$, $\nu(\partial_2q) = r_1 - r_2$ and $\pi(q) \ge r_1$.

This statement is not in Lean.

Status: a definition of this section.

By Theorem 6.19.19, $\mathbb{F}_c$ is split by $(t, x)$ with $(0, 2)$. Corollary 11.36.6 says that $L_0$ is split by $(t^{1/p}, x)$ with $(0, 2)$, and Theorem 11.36.4, part 2, says that $L$ is split by $(u, y)$ with $(\rho, e_y)$ when $d_L(u) = \rho$. If $N$ is split, then $r_i = d_N(z_i)$, $\nu(\partial_ih) \ge \nu(h) - r_i$ for each $h \in N$, and $|\partial_i| = -r_i$ (Exercise 3).

**Proposition 11.41.4 (one step over a split field).** Let $N$ be split by $(z_1, z_2)$ with $(r_1, r_2)$. Let $s \in N \setminus N^p$, $\theta = s^{1/p}$, $N' = N(\theta)$, $A = \partial_1s$, $B = \partial_2s$ and $\rho' = \operatorname{dist}(\theta, N)$.

1. If $\nu(A) + r_1 \le \nu(B) + r_2$, put $y' = z_2$ and $e' = r_2$. Otherwise put $y' = z_1$ and $e' = r_1$. Then $N = N^p(s, y')$, $(\theta, y')$ is a $p$-basis of $N'$, and $d_{N'}(y') = e'$.
2. $\rho' = d_N(s)/p = \min(\nu(A) + r_1, \nu(B) + r_2)/p$, and $D(N') \subseteq (\rho' + \Gamma_{N'}) \cup (e' + \Gamma_{N'})$.
3. If $d_{N'}(\theta) = \rho'$, then $N'$ is split by $(\theta, y')$ with $(\rho', e')$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.41.1, (K1) to (K4), Lemma 6.19.6 and Proposition 6.19.3 with their status.

*Proof.* (1) By (K2), $ds = A\,dz_1 + B\,dz_2$, and $ds \ne 0$ by (K3). In the first case $A \ne 0$: otherwise $\nu(A) = \infty$, and the inequality gives $B = 0$. So $ds$ and $dz_2$ are linearly independent, and $N = N^p(s, z_2)$ by (K4). In the second case $B \ne 0$, and $N = N^p(s, z_1)$ in the same way. Theorem 11.41.1, part 1, gives the $p$-basis. For the distance, $N^p \subseteq N'^p$ gives $d_{N'}(y') \ge d_N(y') = e'$. Put $D_s = A\partial_2 - B\partial_1$. It is a derivation of $N$ with $D_ss = 0$, and $D_s \ne 0$. Its kernel is a field that contains $N^p(s)$, and $[N : N^p(s)] = p$ is prime, so the kernel is $N^p(s) = N'^p$. Let $h \in N'$ and put $r = y' - h^p \in N$. Then $D_sr = D_sy'$, which is $A$ in the first case and $-B$ in the second case, so $r \ne 0$. With $\nu(\partial_ir) \ge \nu(r) - r_i$ (Exercise 3),
$$\nu(D_sr) \ge \nu(r) + \min(\nu(A) - r_2, \nu(B) - r_1).$$
In the first case the minimum is $\nu(A) - r_2$, so $\nu(A) \ge \nu(r) + \nu(A) - r_2$ and $\nu(r) \le r_2$. In the second case the minimum is $\nu(B) - r_1$, so $\nu(r) \le r_1$. So $d_{N'}(y') \le e'$.

(2) The first claim is Theorem 11.41.1, part 2, with the formula of Definition 11.41.3. The second claim is Theorem 11.41.1, part 3, with $d_{N'}(y') = e'$.

(3) By Theorem 11.41.1, part 2, $\delta = \rho' = d_{N'}(\theta) = |d\theta + 0 \cdot dy'|$, so the supremum is attained at $f_0 = 0$. Lemma 6.19.6, part 2, gives $|a\,d\theta + b\,dy'| = \min(\nu(a) + \rho', \nu(b) + e')$. For $g \in N' \setminus N'^p$, (K2) and Proposition 6.19.3, part 3, give the formula of Definition 11.41.3 for the derivations dual to $(\theta, y')$. $\square$

So after a step over a split field, two numbers decide everything: the distance $d_{N'}(\theta)$ and the bound $\rho'$. We always have $d_{N'}(\theta) \le \rho'$, because $N'^p \subseteq N$. For the lower bound we use the distance to all $p$-th powers of $\mathbb{F}_c$.

### The distance to the powers of the base

**Lemma 11.41.5 (the distance to all powers).** For $\xi \in H$ put
$$\pi(\xi) = \inf_{m \ge 0}\operatorname{dist}(\xi, \mathbb{F}_c^{p^m}), \qquad \varepsilon(\xi) = \pi(\xi) - \nu(\xi) \quad (\xi \ne 0).$$

1. $\pi(\xi) \ge \nu(\xi)$, so $\varepsilon(\xi) \ge 0$. Also $\pi(\xi + \eta) \ge \min(\pi(\xi), \pi(\eta))$, $\pi(\lambda\xi) = \pi(\xi)$ for $\lambda \in k^\times$, $\pi(\xi^{1/p}) = \pi(\xi)/p$ and $\pi(\xi^p) \ge p\pi(\xi)$.
2. $\varepsilon(\xi\eta) \ge \min(\varepsilon(\xi), \varepsilon(\eta))$ and $\varepsilon(1/\xi) = \varepsilon(\xi)$ for $\xi, \eta \ne 0$.
3. $\pi(\omega(b)) \ge 0$ for each sequence $b$ in $k$.
4. $\pi(t) \ge 0$, $\pi(x^{-1}) \ge 0$, $\pi(x^{1/p^j}) \ge 2/p^j$ for $j \ge 0$, and $\pi(t^{-1}) \ge 2/p$. So $\pi(t) = 0$ and $\pi(x) = 2$.
5. Let $N$ be a complete field with $\mathbb{F}_c \subseteq N \subseteq H$, and let $\theta \in H$ with $\theta^p \in N$. Then $d_{N(\theta)}(\theta) \ge \pi(\theta)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 3 uses Lemma 6.10.11, part 2, with its status, so it needs (G) for $c$. The other parts are elementary.

*Proof.* (1) The element $0$ lies in each $\mathbb{F}_c^{p^m}$, so each distance is at least $\nu(\xi)$. Each $\mathbb{F}_c^{p^m}$ is an additive group, so $\operatorname{dist}(\xi + \eta, \mathbb{F}_c^{p^m}) \ge \min(\operatorname{dist}(\xi, \mathbb{F}_c^{p^m}), \operatorname{dist}(\eta, \mathbb{F}_c^{p^m})) \ge \min(\pi(\xi), \pi(\eta))$. The field $k$ is perfect, so $\lambda\mathbb{F}_c^{p^m} = \mathbb{F}_c^{p^m}$. The Frobenius map of $H$ is a bijection that multiplies the values by $p$, so $\operatorname{dist}(\xi^{1/p}, \mathbb{F}_c^{p^m}) = \operatorname{dist}(\xi, \mathbb{F}_c^{p^{m+1}})/p$. The distances decrease with $m$, so the infimum over $m \ge 0$ and over $m \ge 1$ is the same, and $\pi(\xi^{1/p}) = \pi(\xi)/p$. In the same way $\operatorname{dist}(\xi^p, \mathbb{F}_c^{p^m}) \ge \operatorname{dist}(\xi^p, \mathbb{F}_c^{p^{m+1}}) = p\operatorname{dist}(\xi, \mathbb{F}_c^{p^m}) \ge p\pi(\xi)$.

(2) For the product we may assume $\varepsilon(\xi), \varepsilon(\eta) > 0$. Fix $m$ and $0 < \epsilon < \min(\varepsilon(\xi), \varepsilon(\eta))$. Choose $a, b \in \mathbb{F}_c^{p^m}$ with $\nu(\xi - a) > \pi(\xi) - \epsilon$ and $\nu(\eta - b) > \pi(\eta) - \epsilon$. Then $\nu(a) = \nu(\xi)$, $\nu(b) = \nu(\eta)$, $ab \in \mathbb{F}_c^{p^m}$ and
$$\xi\eta - ab = (\xi - a)\eta + a(\eta - b)$$
has a value larger than $\nu(\xi\eta) + \min(\varepsilon(\xi), \varepsilon(\eta)) - \epsilon$. Let $\epsilon$ tend to $0$ and take the infimum over $m$. For the inverse, take $a$ as before. Then $a \ne 0$, $1/a \in \mathbb{F}_c^{p^m}$, and $1/\xi - 1/a = (a - \xi)/(a\xi)$ has the value $\nu(\xi - a) - 2\nu(\xi) > \nu(1/\xi) + \varepsilon(\xi) - \epsilon$. So $\varepsilon(1/\xi) \ge \varepsilon(\xi)$, and the converse follows with $1/\xi$ in the place of $\xi$.

(3) Fix $m \ge 0$. Let $b^{(m)}$ be the sequence with $b^{(m)}_{l+m} = b_l^{1/p^m}$ for $l \ge 1$ and $b^{(m)}_l = 0$ for $l \le m$. Then $\omega(b)^{1/p^m} = \omega(b^{(m)})$. For each $n \ge 1$, Lemma 6.10.11, part 2, gives $P_n \in k[x^{-1}, t] \subseteq \mathbb{F}_c$ with $\nu(\omega(b^{(m)}) - P_n) \ge -1/p^{n+1}$. Raise to the power $p^m$: $P_n^{p^m} \in \mathbb{F}_c^{p^m}$ and $\nu(\omega(b) - P_n^{p^m}) \ge -p^m/p^{n+1}$. Let $n$ tend to $\infty$. So $\operatorname{dist}(\omega(b), \mathbb{F}_c^{p^m}) \ge 0$ for each $m$.

(4) $t = \omega(c)$ and $x^{-1/p^j} = \omega(e_j)$ for the sequence $e_j$ with the entry $1$ at the place $j$, for $j \ge 1$. So $\pi(t) \ge 0$ and $\pi(x^{-1/p^j}) \ge 0$ by part 3, and $\pi(x^{-1}) \ge p\pi(x^{-1/p}) \ge 0$ by part 1. So $\varepsilon(x^{-1/p^j}) \ge 1/p^j$ for $j \ge 0$, and by part 2 $\pi(x^{1/p^j}) = \nu(x^{1/p^j}) + \varepsilon(x^{-1/p^j}) \ge 2/p^j$. In the same way $\varepsilon(t) \ge 1/p$ and $\pi(t^{-1}) \ge 1/p + 1/p$. For the equalities, $\pi(t) \le \operatorname{dist}(t, \mathbb{F}_c^p) = d_{\mathbb{F}_c}(t) = 0$ and $\pi(x) \le d_{\mathbb{F}_c}(x) = 2$.

(5) $N(\theta)^p = N^p(\theta^p)$ contains $\mathbb{F}_c^p$, so $d_{N(\theta)}(\theta) \ge \operatorname{dist}(\theta, \mathbb{F}_c^p) \ge \pi(\theta)$. $\square$

Part 5 with part 3 gives a short proof of Theorem 11.36.5, parts 3 and 4. In part 3 there, $u_1 = \omega(b^\sharp) + b'^{1/p}$, so $\pi(u_1) \ge \min(0, \nu(b')/p) = 0 = \rho_1$. In part 4 there, $u_1 = x^{1/p} + b^{1/p}$, so $\pi(u_1) \ge \min(2/p, \nu(b)/p) = 2/p = \rho_1$. With $d_L(u_1) \le \rho_1$ this gives $d_L(u_1) = \rho_1$. The explicit approximants of Section 11.36 are still useful: they give elements of $\mathbb{F}_c^p(s_1)$, while part 5 gives no element.

If $N$ is well split by $(z_1, z_2)$ with $(r_1, r_2)$, then $\pi(z_i) = r_i$, because $\pi(z_i) \le \operatorname{dist}(z_i, \mathbb{F}_c^p) \le d_N(z_i) = r_i$.

### The normal form

**Theorem 11.41.6 (a step over a well split field).** Let $N$ be well split by $(z_1, z_2)$ with $(r_1, r_2)$, with $r_1, r_2 \in \mathbb{Z}[1/p]$. Let $s \in N \setminus N^p$, $\theta = s^{1/p}$, $N' = N(\theta)$, $A = \partial_1s$ and $B = \partial_2s$.

1. (No tie, first kind.) If $\nu(A) + r_1 < \nu(B) + r_2$, there are $g \in N^\times$ and $h \in N$ such that $s' = g^ps - h^p$ has the form $s' = z_1 + b''$ with $b'' \in N$ and $\nu(b'') > r_1$. Then $N'$ is well split by $(\theta', z_2)$ with $(r_1/p, r_2)$, where $\theta' = s'^{1/p} = g\theta - h$.
2. (No tie, second kind.) If $\nu(B) + r_2 < \nu(A) + r_1$, there are $g$ and $h$ such that $s' = g^ps - h^p = z_2 + b''$ with $\nu(b'') > r_2$. Then $N'$ is well split by $(\theta', z_1)$ with $(r_2/p, r_1)$.
3. (A tie.) Assume $\nu(A) + r_1 = \nu(B) + r_2$, and let $q$ be a corrector of $N$. There are $g$, $h$ and $\kappa \in k^\times$ such that $s' = g^ps - h^p = z_1 + \kappa q + b''$ with $\nu(b'') > r_1$. Then $N'$ is well split by $(\theta', z_2)$ with $(r_1/p, r_2)$.

In each case $N'^p = N^p(s) = N^p(s')$, $N' = N(\theta')$, and $D(N') = \mathbb{Z}[1/p]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Proposition 11.41.4, Lemma 11.41.5, (F1), Lemma 6.16.17 and Exercise 3 of Section 11.9 with their status.

*Proof.* (1) We have $A \ne 0$. Since $\nu(A)/p \in \mathbb{Z}[1/p] = \Gamma_N$, there is $g_0 \in N$ with $p\nu(g_0) = -\nu(A)$. The residue of $g_0^pA$ is some $\lambda \in k^\times$. Put $g = \mu g_0$ with $\mu \in k$ and $\mu^p = 1/\lambda$. Then $g^pA$ has the value $0$ and the residue $1$. Put $\sigma = g^ps - z_1$. Then $\partial_1\sigma = g^pA - 1$ has a positive value, and $\partial_2\sigma = g^pB$ has the value $\nu(B) - \nu(A) > r_1 - r_2$. If $\sigma \in N^p$, put $h = \sigma^{1/p}$. Otherwise the formula of Definition 11.41.3 gives $d_N(\sigma) > r_1$, so there is $h \in N$ with $\nu(\sigma - h^p) > r_1$. In both cases $b'' = \sigma - h^p$ has $\nu(b'') > r_1$, and $s' = g^ps - h^p = z_1 + b''$.

Now $\theta' = g\theta - h$ lies in $N'$, and $\theta = (\theta' + h)/g$, so $N' = N(\theta')$ and $N'^p = N^p(s')$. We have $\partial_1s' = g^pA$ with the value $0$ and $\partial_2s' = g^pB$ with a value larger than $r_1 - r_2$. So Proposition 11.41.4 for $s'$ is in the first case with $y' = z_2$ and $e' = r_2$, and $\rho' = \operatorname{dist}(\theta', N) = r_1/p$. By Lemma 11.41.5, $\pi(\theta') \ge \min(\pi(z_1)/p, \pi(b'')/p) \ge \min(r_1/p, \nu(b'')/p) = r_1/p$. By Lemma 11.41.5, part 5, $d_{N'}(\theta') \ge r_1/p$, and $d_{N'}(\theta') \le \rho'$ because $N'^p \subseteq N$. So $d_{N'}(\theta') = \rho'$, and Proposition 11.41.4, part 3, shows that $N'$ is split by $(\theta', z_2)$ with $(r_1/p, r_2)$. The other conditions of well split: $N'$ is complete by (F1), $\mathbb{F}_c \subseteq N' \subseteq H$, $[N' : N'^p] = p^2$, $p\Gamma_{N'} \subseteq \Gamma_N = \mathbb{Z}[1/p]$ gives $\Gamma_{N'} = \mathbb{Z}[1/p]$, the residue field lies between $k$ and the residue field $k$ of $H$, $\pi(\theta') \ge r_1/p$, and $\pi(z_2) \ge r_2$.

(2) The same proof with the roles of $z_1$ and $z_2$ exchanged: $g^pB$ has the value $0$ and the residue $1$, $\sigma = g^ps - z_2$, and $\partial_1\sigma = g^pA$ has a value larger than $r_2 - r_1$. Then Proposition 11.41.4 for $s'$ is in the second case with $y' = z_1$, and $\rho' = r_2/p$.

(3) Choose $g$ as in part 1. Then $g^pB$ has the value $\nu(B) - \nu(A) = r_1 - r_2 = \nu(\partial_2q)$, so $g^pB/\partial_2q$ has the value $0$. Let $\kappa \in k^\times$ be its residue, and put $\sigma = g^ps - z_1 - \kappa q$. Then $\partial_1\sigma = g^pA - 1$ has a positive value, because $\partial_1q = 0$, and $\partial_2\sigma = \partial_2q\,(g^pB/\partial_2q - \kappa)$ has a value larger than $r_1 - r_2$. As in part 1 there is $h$ with $\nu(\sigma - h^p) > r_1$, and $s' = z_1 + \kappa q + b''$. Now $\partial_1s' = g^pA$ has the value $0$ and $\partial_2s' = g^pB$ has the value $r_1 - r_2$, so Proposition 11.41.4 for $s'$ is in its first case with $y' = z_2$, and $\rho' = \min(r_1, r_1)/p = r_1/p$. Lemma 11.41.5 gives $\pi(\theta') \ge \min(r_1/p, \pi(q)/p, \nu(b'')/p) = r_1/p$, and the end of the proof of part 1 applies.

For the last claim, $N'$ is split with the numbers $r_1/p$ or $r_2/p$, and $r_1$ or $r_2$, in $\mathbb{Z}[1/p]$, so each distance lies in $\mathbb{Z}[1/p]$. Let $y'$ be the second element of the new $p$-basis, with $d_{N'}(y') = e'$ by Proposition 11.41.4, part 1. This is $z_2$ with $e' = r_2$ in parts 1 and 3, and $z_1$ with $e' = r_1$ in part 2. For $e \in N'^\times$, Lemma 6.16.17, part 2, gives $d_{N'}(e^py') = e' + p\nu(e)$. Since $p\Gamma_{N'} = \mathbb{Z}[1/p]$, these numbers fill $\mathbb{Z}[1/p]$. $\square$

A corrector of the form $q = z_2^{-1}$ is often available. We have $\partial_1(z_2^{-1}) = 0$ and $\partial_2(z_2^{-1}) = -z_2^{-2}$. So $z_2^{-1}$ is a corrector if $r_1 - r_2 = -2\nu(z_2)$, because then Lemma 11.41.5, part 2, gives
$$\pi(z_2^{-1}) = -\nu(z_2) + \varepsilon(z_2) = \pi(z_2) - 2\nu(z_2) \ge r_2 - 2\nu(z_2) = r_1.$$
For $\mathbb{F}_c$ with $(t, x)$ and $(0, 2)$ the corrector is $x^{-1}$: $0 - 2 = -2\nu(x)$.

**Corollary 11.41.7 (every root of a base element).** Let $c$ satisfy (G), and let $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$.

1. $\mathbb{F}_c$ is well split by $(t, x)$ with $(0, 2)$, and $x^{-1}$ is a corrector.
2. In Case 1 there are $c' \in k$ and $b' \in \mathbb{F}_c$ with $\nu(b') > 0$ such that $s_1 = t + c'x^{-1} + b'$ generates $\mathbb{F}_c^p(s_0)$ over $\mathbb{F}_c^p$. So $s_1$ is in the T-class of Theorem 11.36.5, part 3, and $L$ is well split by $(u_1, x)$ with $(0, 2)$, where $u_1 = s_1^{1/p}$. The element $x^{-1}$ is a corrector of $L$.
3. In Case 2 there is $b \in \mathbb{F}_c$ with $\nu(b) > 2$ such that $s_1 = x + b$ generates $\mathbb{F}_c^p(s_0)$. So $s_1$ is in the X-class of Theorem 11.36.5, part 4, and $L$ is well split by $(u_1, t)$ with $(2/p, 0)$. The element $t^{-1}$ is a corrector of $L$.
4. So each field $L' = L(s^{1/p})$ with $s \in L \setminus L^p$ is well split, and each field $L'(s'^{1/p})$ with $s' \in L' \setminus L'^p$ has $D = \mathbb{Z}[1/p]$.

In parts 2 and 3, $d_L(u_1) = \rho_1$, and Theorem 11.36.4, part 2, gives all distances of $L$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 6.19.19, Theorem 11.41.6, Proposition 11.41.4, Lemma 11.41.5 and, through them, Lemma 6.10.11 and the results of Section 6.19 with their status. It needs (G) for $c$ only.

*Proof.* (1) Theorem 6.19.19 gives the split, with $\partial_1 = \bar D_t$ and $\partial_2 = \bar D_x$. The other conditions are in the setting of Section 11.36 and Lemma 11.41.5, part 4. The corrector condition is $0 - 2 = -2\nu(x)$.

(2) and (3). Here $A = \alpha$, $B = \beta$, $r_1 = 0$ and $r_2 = 2$. Case 1 is $\nu(\alpha) \le \nu(\beta) + 2$, that is, part 1 or part 3 of Theorem 11.41.6. In part 1 there, $s_1 = s' = t + b''$, and we put $c' = 0$. In part 3 there, with $q = x^{-1}$, $s_1 = t + \kappa x^{-1} + b''$, and we put $c' = \kappa$. In both, $\nu(b'') > 0$, and $L$ is well split by $(u_1, x)$ with $(0, 2)$. The corrector condition for $x^{-1}$ is again $0 - 2 = -2\nu(x)$. Case 2 is part 2 of Theorem 11.41.6, with $s_1 = x + b''$, $\nu(b'') > 2$, and $L$ well split by $(u_1, t)$ with $(2/p, 0)$. Here $\nu(t) = -1/p$, so $2/p - 0 = -2\nu(t)$, and $t^{-1}$ is a corrector.

(4) By parts 2 and 3, $L$ is well split and has a corrector, so Theorem 11.41.6 applies to each $s \in L \setminus L^p$, also with a tie. So $L'$ is well split, with numbers in $\mathbb{Z}[1/p]$. Then Proposition 11.41.4, part 2, for $L'$ and $s'$ gives $D(L'(s'^{1/p})) \subseteq \mathbb{Z}[1/p]$, because $\Gamma = \mathbb{Z}[1/p]$, $\rho' = d_{L'}(s')/p \in \mathbb{Z}[1/p]$ and $e' \in \mathbb{Z}[1/p]$. The numbers $e' + p\nu(e)$ give the other inclusion, as at the end of the proof of Theorem 11.41.6. $\square$

So, up to a change of generator, the four classes of Theorem 11.36.5 contain each $s_0$, and the T-class and the X-class already suffice. The proof of Theorem 11.41.6 is not constructive in the same way as Theorem 11.36.5: the element $h$ comes from a supremum.

**Corollary 11.41.8 (towers that stay split).** Let $c$ satisfy (G).

1. (Case 1 chains.) Let $N_0 = \mathbb{F}_c$, and let $N_{i+1} = N_i(s_i^{1/p})$, where each $s_i \in N_i \setminus N_i^p$ satisfies $\nu(\partial_1s_i) + 0 \le \nu(\partial_2s_i) + 2$ for the derivations dual to the $p$-basis $(z_1^{(i)}, x)$ of $N_i$. Here $z_1^{(0)} = t$, and $z_1^{(i+1)}$ is the element $\theta'$ that Theorem 11.41.6 gives for the step by $s_i$. Then each $N_i$ is well split by $(z_1^{(i)}, x)$ with $(0, 2)$, and $x^{-1}$ is a corrector of each $N_i$. For example $\mathbb{F}_c(t^{1/p^n})$ is well split by $(t^{1/p^n}, x)$ with $(0, 2)$ for each $n$.
2. (The tower of $x$.) For each $n \ge 1$ the field $\mathbb{F}_c(x^{1/p^n})$ is well split by $(x^{1/p^n}, t)$ with $(2/p^n, 0)$. So $D(\mathbb{F}_c(x^{1/p^n})) = \mathbb{Z}[1/p]$, and this needs (G) for $c$ only.
3. More generally, each field reached from $\mathbb{F}_c$ by a finite chain of steps is well split if each step with a tie is over a field that has a corrector.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is Theorem 11.41.6 applied several times, with its dependences.

*Proof.* (1) By induction with Theorem 11.41.6, parts 1 and 3: the step is in the first kind or a tie, the new pair is $(\theta', x)$ with $(0/p, 2) = (0, 2)$, and $x^{-1}$ is a corrector of each field of the type $(0, 2)$ by $(\,\cdot\,, x)$. For $t^{1/p^n}$ take $s_i = t^{1/p^i}$, with $\partial_1s_i = 1$ and $\partial_2s_i = 0$, and $g = 1$, $h = 0$.

(2) For $n = 1$: $s = x$ has $\bar D_tx = 0$ and $\bar D_xx = 1$, so Theorem 11.41.6, part 2, applies with $g = 1$, $h = 0$, and gives $(x^{1/p}, t)$ with $(2/p, 0)$. For the step from $n$ to $n + 1$: $s = x^{1/p^n}$ has $\partial_1s = 1$ and $\partial_2s = 0$, so part 1 applies with $g = 1$, $h = 0$, and gives $(x^{1/p^{n+1}}, t)$ with $(2/p^{n+1}, 0)$. No step has a tie, so no corrector is needed. The last claim of Theorem 11.41.6 gives $D$.

(3) Theorem 11.41.6. $\square$

Part 2 is the base of the tower of Corollary 11.27.10 in the variable $x_1$. Lemma 11.27.8 and Corollary 11.27.10 need (G) for $\sigma^nc$ to see $\mathbb{F}_c(x^{1/p^n})$ as a field of Section 6.10. For the rationality of the distances of this base, (G) for $c$ is enough.

### All generators and the question as stated

**Proposition 11.41.9 (all generators).** Let $L$ be well split by $(u_1, y_1)$ with $(\rho_1, e_1)$ as in Corollary 11.41.7, with the dual derivations $\partial_1$ and $E_1$. Let $u \in L \setminus \mathbb{F}_c$.

1. $L = \mathbb{F}_c(u)$, $s = u^p \in \mathbb{F}_c \setminus \mathbb{F}_c^p$, $\mathbb{F}_c = \mathbb{F}_c^p(s, y_1)$, and $(u, y_1)$ is a $p$-basis of $L$.
2. $\rho_u = \operatorname{dist}(u, \mathbb{F}_c) = \nu(\partial_1u) + \rho_1$.
3. $d_L(u) = \min(\rho_u, \nu(E_1u) + e_1)$. So $d_L(u) = \rho_u$ if and only if $\nu(E_1u) + e_1 \ge \rho_u$.
4. The supremum $\delta_u = \sup_f|du + f\,dy_1|$ is $\rho_u$, and it is attained at $f_0 = -E_1u$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Corollary 11.41.7, Corollary 6.19.9 and (K1), (K2) with their status.

*Proof.* (1) $[L : \mathbb{F}_c] = p$ is prime, so $\mathbb{F}_c(u) = L$. The Frobenius map of $H$ is injective, so $s \in \mathbb{F}_c^p$ would give $u \in \mathbb{F}_c$. We have $L^p = \mathbb{F}_c^p(s) = \mathbb{F}_c^p(s_1)$, and $\mathbb{F}_c = L^p(y_1)$, because $\mathbb{F}_c = \mathbb{F}_c^p(s_1, y_1)$ by Proposition 11.41.4, part 1. By (K2), $du = \partial_1(u)\,du_1 + E_1(u)\,dy_1$, and $\partial_1u \ne 0$, because $\partial_1$ is $0$ on $L^p(y_1) = \mathbb{F}_c$ and $u \notin \mathbb{F}_c$. So $du$ and $dy_1$ are a basis, and $(u, y_1)$ is a $p$-basis by (K4).

(2) The derivation $\partial_1$ is $0$ on $\mathbb{F}_c$ and $\partial_1u_1 = 1$, so it is the derivation $D_\gamma$ of Corollary 6.19.9 for $\gamma = u_1$. Corollary 6.19.9, part 1, gives $\operatorname{dist}(u, \mathbb{F}_c) = \nu(\partial_1u) + \operatorname{dist}(u_1, \mathbb{F}_c) = \nu(\partial_1u) + \rho_1$.

(3) This is the formula of Definition 11.41.3 for $g = u$.

(4) Theorem 11.41.1, part 2, gives $\delta_u = \rho_u$. With $f_0 = -E_1u$ we get $du + f_0\,dy_1 = \partial_1(u)\,du_1$, and its norm is $\nu(\partial_1u) + |du_1| = \nu(\partial_1u) + d_L(u_1) = \nu(\partial_1u) + \rho_1 = \rho_u$ by Proposition 6.19.3, parts 1 and 3, because $d_L(u_1) = \rho_1$ in a split field (Exercise 3). $\square$

**Proposition 11.41.10 (the question as stated has a negative answer).** Let $c$ satisfy (G), and let $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$.

1. There is $s_0' \in \mathbb{F}_c$ with $\mathbb{F}_c^p(s_0') = \mathbb{F}_c^p(s_0)$, the same field $L$, and $d_L(s_0'^{1/p}) < \operatorname{dist}(s_0'^{1/p}, \mathbb{F}_c)$.
2. Explicitly, let $s_0 = t + x^{-p(p+1)}$ and $u = s_0^{1/p} = t^{1/p} + x^{-(p+1)}$. Then $\beta = 0$, $L = L_0$, $\rho = 0$, and $d_{L_0}(u) = -p < \rho$.

So the equality of Problem 11.36.10 depends on the generator. It holds for the generators $s_1$ of Corollary 11.41.7 and fails for others.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Proposition 11.41.9, Corollary 11.41.7 and, for part 2, Corollary 11.36.6, with their status.

*Proof.* (1) Let $(u_1, y_1)$, $(\rho_1, e_1)$, $\partial_1$ and $E_1$ be as in Proposition 11.41.9. Choose $e \in \mathbb{F}_c^\times$ with $p\nu(e) + e_1 < \rho_1$, for example a power of $x^{-1}$. Put $u' = u_1 + e^py_1$ and $s_0' = u'^p = s_1 + e^{p^2}y_1^p$. Then $u' \in L \setminus \mathbb{F}_c$, and $\mathbb{F}_c^p(s_0') = L^p$. We have $\partial_1u' = 1$ and $E_1u' = e^p$. Proposition 11.41.9 gives $\rho_{u'} = \rho_1$ and $d_L(u') = \min(\rho_1, p\nu(e) + e_1) = p\nu(e) + e_1 < \rho_1$.

(2) $\bar D_x(x^{-p(p+1)}) = -p(p+1)x^{-p(p+1)-1} = 0$, so $\alpha = 1$, $\beta = 0$, Case 1 holds, and $\rho = \min(0, \infty)/p = 0$. The element $x^{-p(p+1)}$ lies in $\mathbb{F}_c^p$, so $\mathbb{F}_c^p(s_0) = \mathbb{F}_c^p(t)$ and $L = L_0$. By Corollary 11.36.6, $L_0$ is split by $(\tau, x)$ with $(0, 2)$, where $\tau = t^{1/p}$, and the derivation $E$ dual to $x$ is $\partial/\partial x$ on $k(x, \tau)$ (Exercise 4 of Section 11.36). So $\partial u = 1$ and $Eu = -(p+1)x^{-(p+2)} = -x^{-(p+2)}$ in characteristic $p$. Then $d_{L_0}(u) = \min(0, -(p+2) + 2) = -p$. $\square$

The upper bound of part 2 also has a direct proof. Let $h \in L_0$. Then $u - h^p$ and $x^{-(p+1)}$ differ by $\tau - h^p$, and $E(u - h^p) = E(x^{-(p+1)}) = -x^{-(p+2)}$, because $E$ is $0$ on $\tau$ and on $L_0^p$. With $\nu(Eg) \ge \nu(g) - 2$ this gives $\nu(u - h^p) \le -p$.

### Target T7

**Corollary 11.41.11 (Target T7 three base steps above the field of Corollary 6.10.17).** Let $m \ge 2$, and let $F = k(x_1, \dots, x_m, t)$ and $\mathbb{F}_1$ be as in Corollary 11.36.7. Call a field *reached* from $F$ if it is obtained from $F$ by a finite sequence of steps $L \mapsto L(a^{1/p})$, each of the kind of Proposition 11.27.7, part 1, 2 or 3, for the data of the field at that moment.

1. For each $a \in k(x_1, t) \setminus k(x_1, t)^p$, the field $F' = F(a^{1/p})$ is in $\mathcal{W}$ with the base $\mathbb{F}_1(a^{1/p})$, which is isomorphic to a field $L$ of Corollary 11.41.7.
2. Each field reached from $F$ with at most three steps of the kind of part 3 is in $\mathcal{W}$.
3. Each field reached from $F$ is in $\mathcal{W}$ if each of its steps of the kind of part 3, except possibly the last one, is a step without a tie, or a step with a tie over a base that has a corrector, in the sense of Theorem 11.41.6. This holds for each number of steps along the chains of Corollary 11.41.8, parts 1 and 2.
4. At each field of parts 1 to 3, Target T7 and Target T7$^{\mathrm{M}}$ hold for each step: for each $b$ in the field and not in its $p$-th powers, HR, M and a good ring hold for the field with $b^{1/p}$, and the valuation has local uniformization on it.

This statement is not in Lean. Target T7 is the Prop `Singularity.LocalUniformizationPthRootStep`, its form for M is `Singularity.PropertyMPthRootStep`, and case D of Target T7 is `Singularity.LocalUniformizationPthRootStepDefect p n`. Lean proves the form for M (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`), and the other two are stated and open.

Status: result of this project, not in a journal. No outside referee has read this proof. It is conditional on the claims that Theorem 11.27.3 uses: (UP$_1$), Theorem 6.11.8, part 1, Theorem 6.16.10, Proposition 3.50.7 and, for the wild pairs, Theorem 3.47.2 in case (a). It also uses Lemma 11.27.2, Proposition 11.27.7, Corollary 11.36.7 and Corollaries 11.41.7 and 11.41.8 with their dependences in Sections 6.10 and 6.19. For $m = 2$ the conclusion is known from Theorem 3.48.7, a result of this project that rests on [CP19] and [CJS20] (Remark 7.1.4, part 1). For each $m$, Theorem 7.14.1, part 1, a result of this project that no outside expert has read, gives the conclusion by another route, and this corollary does not use it. So the corollary is about the reach of the method of Section 11.27.

*Proof.* The steps of Proposition 11.27.7, parts 1 and 2, keep the base. A step of part 3 over a base $N$ with the element $s \in N \setminus N^p$ gives a field in $\mathcal{W}$ with the base $N(s^{1/p})$ if $D(N(s^{1/p})) \subseteq \mathbb{Q}$.

(1) First, $a \notin \mathbb{F}_1^p$. Since $a \notin k(x_1, t)^p$, one of $\partial a/\partial t$ and $\partial a/\partial x_1$ is not $0$. Under the identification of $\mathbb{F}_1$ with $\mathbb{F}_c$ in Corollary 11.36.7, with $x_1$ in the place of $x$, these are $\bar D_ta$ and $\bar D_xa$ (Lemma 6.19.17). So $a \notin \mathbb{F}_1^p$ by Lemma 6.19.16, part 4. The rest is the proof of Corollary 11.36.7, part 1, with Corollary 11.41.2 in the place of Theorem 11.36.5: $D(\mathbb{F}_1(a^{1/p})) = \mathbb{Z}[1/p]$.

(2) The bases of the fields reached with at most three steps of part 3 are $\mathbb{F}_c$, the fields $L$, the fields $L'$ and the fields $L'(s'^{1/p})$ of Corollary 11.41.7, part 4, up to isomorphism. Each has $D = \mathbb{Z}[1/p]$, by Theorem 6.19.19 and Corollaries 11.41.2 and 11.41.7.

(3) The first base is well split by Corollary 11.41.7, part 1. By Theorem 11.41.6 and induction each base of the chain before the last step is well split, so each has $D = \mathbb{Z}[1/p]$, and the last base has $D = \mathbb{Z}[1/p]$ by Proposition 11.41.4, part 2.

(4) Theorem 11.27.3, part 4, for each field in $\mathcal{W}$. $\square$

So the obstruction of Proposition 11.27.12 and Problem 11.27.13 is gone, given the claims, and the class $\mathcal{W}$ goes three base steps deep. It does not follow here that $\mathcal{W}$ is closed under all base steps: the fourth base step needs a split base, and this is Problem 11.41.14. Section 11.43 answers it and removes the bound on the number of steps, given the same claims (Corollary 11.43.6).

### Examples

**Example 11.41.12 (the element $t + t^2/x$).** Let $p$ be odd and $s_0 = t + t^2/x$. Section 11.36 did not decide this element. Here
$$\alpha = 1 + \frac{2t}{x}, \qquad \beta = -\frac{t^2}{x^2}, \qquad \nu(\alpha) = -\frac{p+1}{p}, \qquad \nu(\beta) + 2 = -\frac{2}{p}.$$
So Case 1 holds without a tie, and $\rho = -(p+1)/p^2$. Put $m = (p+1)/2$, $g = xt^{(p-3)/2}$ and $\mu = c_1^{(p-1)/2}$, where $c_1$ is the first entry of $c$. Here $c_1 = D_1(c) \ne 0$ by (G). Then $\nu(g) = (p+3)/(2p)$, and
$$s_0^mg^p = t\,(t^px)^{(p-1)/2}\Bigl(1 + \frac{x}{t}\Bigr)^m.$$
Here $t^px = c_1^p + c_2^px^{1 - 1/p} + \cdots$ and $\nu(x/t) = 1 + 1/p$. So $s_1 = s_0^mg^p/\mu^p = t + b'$ with $\nu(b') \ge 1 - 2/p > 0$, and $s_1$ is in the T-class with $c' = 0$. Since $p \nmid m$, $\mathbb{F}_c^p(s_1) = \mathbb{F}_c^p(s_0)$, and $u_1 = U = u^mg/\mu$. By Corollary 11.41.7, $L$ is split by $(U, x)$ with $(0, 2)$.

Now we use Proposition 11.41.9 for $u = s_0^{1/p}$, with $\nu(u) = -(p+2)/p^2$. The derivation $\partial_U$ is $\mathbb{F}_c$-linear, so $1 = \partial_UU = (g/\mu)mu^{m-1}\partial_Uu$, and
$$\nu(\partial_Uu) = -\nu(g) - (m - 1)\nu(u) = -\frac{p+1}{p^2} = \rho.$$
The derivation $E_1$ dual to $x$ is $0$ on $L^p \ni s_0$ and $E_1x = 1$, so on $\mathbb{F}_c$ it is $\bar D_x - (\beta/\alpha)\bar D_t$. So $E_1t = t^2/(x(x + 2t))$ and
$$\frac{E_1g}{g} = \frac{1}{x}\Bigl(1 + \frac{(p-3)/2}{2 + x/t}\Bigr).$$
The bracket has the residue $1 + (p-3)/4 = (p+1)/4$, which is $1/4 \ne 0$ in $k$. So $\nu(E_1g/g) = -1$. From $E_1U = 0$ we get $E_1u = -(u/m)E_1(g)/g$, so
$$\nu(E_1u) + 2 = \nu(u) + 1 = \frac{(p-2)(p+1)}{p^2} \ge \rho.$$
So $d_L(u) = \rho$ for this element.

**Example 11.41.13 (second steps over $L_0$).** Let $\tau = t^{1/p}$, so $L_0$ is well split by $(\tau, x)$ with $(0, 2)$. The step by $s = \tau$ has $\partial s = 1$ and $Es = 0$, so it is of the first kind, and $\mathbb{F}_c(t^{1/p^2})$ is well split by $(t^{1/p^2}, x)$ with $(0, 2)$. The step by $s = x$ has $\partial x = 0$ and $Ex = 1$, so it is of the second kind, and $L_0(x^{1/p})$ is well split by $(x^{1/p}, \tau)$ with $(2/p, 0)$. Here $\nu(\tau) = -1/p^2$, so $-2\nu(\tau) = 2/p^2 \ne 2/p$, and $\tau^{-1}$ is not a corrector of this field. So a step with a tie over $L_0(x^{1/p})$ is a case of Problem 11.41.14, part 1, like the case of part 2. The step by $s = x + \tau x^3$ is of the second kind (Exercise 5).

The types of the second steps are these. Over a field of Case 1, well split by $(u_1, x)$ with $(0, 2)$, a step of the first kind or with a tie gives the type $(0, 2)$ by $(\theta, x)$ with the corrector $x^{-1}$. A step of the second kind gives the type $(2/p, 0)$ by $(\theta, u_1)$, and $u_1^{-1}$ is a corrector if and only if $\nu(u_1) = -1/p$, that is, $c' \ne 0$. If $c' = 0$, then $\nu(u_1) = -1/p^2$, and we know no corrector. Over a field of Case 2, well split by $(u_1, t)$ with $(2/p, 0)$, a step of the second kind gives the type $(0, 2/p)$ by $(\theta, u_1)$ with $\nu(u_1) = 1/p$, and $u_1^{-1}$ is a corrector. A step of the first kind or with a tie gives the type $(2/p^2, 0)$ by $(\theta, t)$, and we know no corrector for it.

### The open question

**Problem 11.41.14 (ties after two base steps).** Let $c$ satisfy (G).

1. Is each field obtained from $\mathbb{F}_c$ by a finite number of base steps $N \mapsto N(s^{1/p})$, with $s \in N \setminus N^p$, split?
2. The smallest open case. Let $N$ be well split by $(\theta, t)$ with $(2/p^2, 0)$, for example $N = \mathbb{F}_c(x^{1/p^2})$ with $\theta = x^{1/p^2}$, and let $s \in N \setminus N^p$ have a tie, $\nu(\partial_1s) + 2/p^2 = \nu(\partial_2s)$. Is $N(s^{1/p})$ split? A corrector suffices: an element $q \in N^p(t)$ with $\nu(\partial_2q) = 2/p^2$ and $\pi(q) \ge 2/p^2$.

This statement is not in Lean.

Status: answered in Section 11.43, given the claims of Sections 6.10 and 6.19. Part 1 has a positive answer: each field obtained from $\mathbb{F}_c$ by a finite number of base steps is well split by a balanced pair, and its distances are $\mathbb{Z}[1/p]$ (Corollary 11.43.4). Part 2 has a positive answer for $\mathbb{F}_c(x^{1/p^2})$ and for each field that base steps reach, with the corrector $\theta^{-1}$ for the order $(t, \theta)$ (Corollary 11.43.5). The abstract form of part 2, for a field with no known balanced pair, is Problem 11.43.11. Here Corollary 11.41.7 answers part 1 for at most two steps, and Corollary 11.41.8 for the chains named there.

A positive answer to part 1 gives, by Proposition 11.41.4, part 2, and Proposition 11.27.7, part 3, that $\mathcal{W}$ is closed under all base steps over the base $\mathbb{F}_c$, given the claims. Ties exist in part 2: for $h \in N^p$ with $\nu(h) = 2/p^2$ the element $s = \theta + th$ has $\partial_1s = 1$ and $\partial_2s = h$. The element $q = th$ satisfies the first two conditions of a corrector, but $\pi(th) \ge 2/p^2$ needs $\varepsilon(th) \ge 1/p$, and we cannot bound $\varepsilon(h)$: the elements of value $2/p^2$ in $N^p$ come from cancellations, and Lemma 11.41.5, part 2, does not control the excess of a sum. The element $t^{-1}$ has $\nu(\partial_2t^{-1}) = 2/p$, which is the wrong value.

What fails in general. The normal form of Theorem 11.41.6 removes the dominant term of $ds$ by an element of $\pi$-excess large enough. With a tie, both terms must be removed together, and this needs an element whose derivative has the right value and whose distance to all $p$-th powers is large. For the first types such an element is $z_2^{-1}$. For the type $(2/p^2, 0)$ the value $-2\nu(t) = 2/p$ does not match.

### Exercises

1. Let $p$ be odd and $s_0 = tx^2$. Compute $\alpha$, $\beta$, the case and $\rho$. Show that $s_1 = (t^2/c_1^2)^ps_0$ is in the T-class with $\nu(s_1 - t) \ge 1 - 2/p$. Then use Proposition 11.41.9 to show $d_L(u) = \rho$ for $u = s_0^{1/p}$.
2. Let $p = 2$ and $s_0 = t + x^{-6}$. Show that $L = L_0$, $\rho = 0$, $u = \tau + x^{-3}$ and $d_{L_0}(u) = -2$. Find $f_0$ with $|du + f_0\,dx| = 0$.
3. Let $N$ be split by $(z_1, z_2)$ with $(r_1, r_2)$. Show that $d_N(z_i) = r_i$, that $\nu(\partial_ih) \ge \nu(h) - r_i$ for each $h \in N$, and that $|\partial_i| = -r_i$.
4. Show that $\mathbb{F}_c(x^{1/p^2})$ is well split by $(x^{1/p^2}, t)$ with $(2/p^2, 0)$, and compute $d(x^{1/p^2})$ there. Show that $t^{-1}$ is not a corrector for this field.
5. In $L_0$, well split by $(\tau, x)$ with $(0, 2)$, let $s = x + \tau x^3$. Compute $A$ and $B$, show that the step has no tie and is of the second kind, and give the normal form of Theorem 11.41.6.
6. Prove $\pi(t^{-1}) \ge 2/p$ and $\pi(x^{1/p^j}) \ge 2/p^j$ from Lemma 11.41.5, parts 2 and 3. Then check the corrector condition $r_1 - r_2 = -2\nu(z_2)$ for the types $(0, 2)$ by $x$, $(2/p, 0)$ by $t$, and $(0, 2/p)$ by an element of the value $1/p$.

### What this section does not prove

- It does not prove that all fields after finitely many base steps are split, or that their distances are rational. It proves this for at most two steps (split) and three steps (rational distances), and for the chains of Corollary 11.41.8. The tie in the type $(2/p^2, 0)$ is Problem 11.41.14. Section 11.43 proves it for all finite chains, given the same claims (Corollary 11.43.4).
- It does not prove that the equality $d_L(u) = \rho$ holds for each generator. It fails for some generators (Proposition 11.41.10), and Proposition 11.41.9 decides it for each generator by one inequality.
- It does not give an explicit approximant for the generators of Corollary 11.41.7. The element $h$ of Theorem 11.41.6 comes from a supremum.
- It does not prove that $\mathcal{W}$ is closed under all steps. Steps that are not of the kinds of Proposition 11.27.7 stay outside, for example the step of Example 11.27.6.
- It does not prove (UP$_3$), T3($3$), Problem 11.9.5 or Problem 11.9.9 in general, and it gives nothing new for $m = 2$, where Theorem 3.48.7, through [CP19] and [CJS20], gives M and local uniformization.
- It is not a result without hypotheses. It depends on claims with written proofs that no outside referee has read: Lemma 6.10.11, Theorem 6.10.15, the results of Section 6.19 that the setting names, Section 11.36, and for Corollary 11.41.11 the claims of Theorem 11.27.3, among them (UP$_1$) and Theorem 3.47.2 in case (a).

### Status

- Theorem 11.41.1, Corollary 11.41.2, Proposition 11.41.4, Lemma 11.41.5, Theorem 11.41.6, Corollaries 11.41.7, 11.41.8 and 11.41.11, Propositions 11.41.9 and 11.41.10 and Examples 11.41.12 and 11.41.13 are results of this project, proved here from earlier claims of this handbook. Result of this project, not in a journal. No outside referee has read this proof.
- Corollary 11.41.2 answers the weaker question of Problem 11.36.10 and the general question of Problem 11.27.13 positively, given the claims of Sections 6.10 and 6.19. Proposition 11.41.10 answers the question of Problem 11.36.10 as stated negatively for some generators, and Corollary 11.41.7 gives a generator with the equality for each field. Problem 11.41.14 is answered in Section 11.43 for the fields that base steps reach from $\mathbb{F}_c$, given the claims of Sections 6.10 and 6.19 (Corollaries 11.43.4 and 11.43.5).
- Corollary 11.41.11 gives Target T7 and Target T7$^{\mathrm{M}}$ at more fields over the field of Corollary 6.10.17, given the claims that Theorem 11.27.3 uses. For $m = 2$ the conclusion is known via Theorem 3.48.7, a result of this project that rests on [CP19] and [CJS20]. For each $m$, Theorem 7.14.1, part 1, a result of this project that no outside expert has read, also gives HR, M and local uniformization for these fields by another route. We know no result in the literature that gives local uniformization for these pairs with $m \ge 3$: [CP19] and [CJS20] are in dimension at most $3$, the pairs are not Abhyankar pairs, so [KK05] does not apply, and [Tem13] gives local uniformization only after a finite purely inseparable extension. So the new content is about the method.
- The bound of Lemma 11.41.5, part 3, through the $p^m$-th powers of the approximants of Lemma 6.10.11, for $b = c$, $(1, 0, 0, \dots)$ and the sequence of $t^{1/p}$, with $p \in \{2, 3, 5\}$, $m \in \{1, 2\}$ and $n \le 5$ (201 assertions), the numbers of Proposition 11.41.10 for $p \le 7$ (20 assertions), the identity, the values, the residue and the bound $\nu(b') \ge 1 - 2/p$ on truncated Hahn series in Example 11.41.12 for $p \in \{3, 5, 7, 11\}$ (80 assertions), the corrector conditions and the types of the second steps (40 assertions), and the numbers of the exercises (43 assertions) were checked by a computer with sympy, 384 assertions in all. The script is `every-root-of-a-base-element_check.py`, and it uses the exact arithmetic of the script of Section 11.36. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. Lemma 6.19.6, which Theorem 11.41.1 uses, has the Lean forms `Singularity.norm_smul_add_smul_eq_max` and `Singularity.exists_norm_smul_add_smul_eq_of_forall_exists_lt`. The general statements are `Singularity.LocalUniformizationWildCorankOne p 3` for Problem 11.9.5, `Singularity.StepByPthRootProblem p m` for (UP$_m$), `Singularity.LocalUniformizationPthRootStep` for Target T7, `Singularity.LocalUniformizationPthRootStepDefect p n` for its case D, and `Singularity.PropertyMPthRootStep p m` for Target T7$^{\mathrm{M}}$. They are stated. `StepByPthRootProblem p m` (tamnd/singularity-lean#1035), `LocalUniformizationWildCorankOne p 3` (tamnd/singularity-lean#1065) and `Singularity.PropertyMPthRootStep p m` (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`) are proved with no named hypothesis, and the others are open. These Lean proofs go through Theorem 7.14.1 and do not decide Problem 11.41.14.

### Notes and references

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Mentioned: distances of elements to subfields, in the sense used by Sections 6.15 and 6.19.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Mentioned: the pairs of Corollary 11.41.11 are not Abhyankar pairs, so the theorem does not apply to them.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv 1412.0868. Used: through Theorem 3.48.7 for (UP$_1$), and for the pairs with $m = 2$ through Remark 7.1.4, part 1.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, arXiv 0905.2191, Lecture Notes in Math. 2270. Used: with [CP19], through Theorem 3.48.7.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Mentioned: it gives local uniformization after a finite purely inseparable extension, and not for the pairs of this section as they are.
- The comparison of the supremum with the distance to the base, the distance $\pi$ to all $p$-th powers, split fields with correctors and the normal form are the devices of this section. Theorem 11.41.1 is an elementary consequence of Corollary 6.19.9, and we do not claim that the idea is new.
