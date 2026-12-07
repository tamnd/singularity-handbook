---
title: "Descent of Krasner approximability and the condition O5"
nodes: []
sources: [EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Descent of Krasner approximability and the condition O5

Section 9.125 asked for the converse transfer, which we call O5: if $v$ is Krasner approximable over a complete field $B$ and $g' \ne 0$, is $g(v)$ Krasner approximable over $B$? Section 9.130 settled the dense case, where $v$ lies in the closure of $B(g(v))$ (Corollary 9.130.8, part 2). What is left is the attained case. There the stabilizer $T$ of $g(v)$ in $G_B$ moves $v$, and $g(v)$ is Krasner approximable exactly when $v$ has captured roots of unbounded depth that are equivariant under $T$ (Corollary 9.130.8, parts 3 and 4). This section studies the attained case for additive $g$. It gives a family of elements where the equivariant roots can be built by hand, it reduces additive $g$ to Artin-Schreier steps, and it turns one Artin-Schreier step into a descent problem along one Artin-Schreier extension of complete fields.

The main idea is a measure of how much an Artin-Schreier extension $A = E(\Theta)$ costs. Put $\ell = -\operatorname{dist}(\Theta, E)$. We call $\ell$ the loss of the extension. An element $x$ of $A$ that $\tau$ moves only a little is close to $E$, and the price is at most $\ell$ (Lemma 9.135.18). The levels of the Galois tower of $v$ give such an extension at each depth $D$, with a loss $\ell_D$. If $v$ has captured roots that beat $D$ by more than $\ell_D$, then O5 holds for the Artin-Schreier polynomial. In particular O5 holds when the gap between depth and conjugate distance is bounded below by a positive number. We call this the uniform case. The open case is the marginal one, where the gap of every good approximant is eaten by the loss.

We prove these things.

- Uniform Krasner approximability (Definition 9.135.1, Lemmas 9.135.2 to 9.135.4). We define $s$-Krasner elements and give a level form of the definition. We show that it behaves well under affine maps and Frobenius. We prove ascent to finite extensions, descent when the levels see the extension, and descent along Galois extensions of degree prime to $p$.
- Design elements (Lemmas 9.135.5 to 9.135.7, Theorem 9.135.8, Corollary 9.135.9, Example 9.135.10). A per-root test decides when $g(\alpha)$ is a captured root of $g(v)$. For series in Artin-Schreier roots with a depth margin, we build $T$-equivariant captured roots by hand. So O5 holds for these elements for every additive $g$, also in the attained case.
- Reduction to Artin-Schreier steps (Theorem 9.135.11, Remark 9.135.12). When the cocycle of $T$ takes values in $B$, additive O5 is a chain of Artin-Schreier steps.
- One Artin-Schreier step (Propositions 9.135.13 and 9.135.14, Theorem 9.135.15, Corollary 9.135.16). O5 for $\wp(X) = X^p - X$ is equivalent to the descent of Krasner approximability of one element $Y$ from $B_1 = B_0(\Theta)$ to $B_0$.
- The loss (Lemmas 9.135.17 and 9.135.18, Proposition 9.135.19, Example 9.135.20). We bound the distance to $E$ of an element of $A$ in terms of $\ell$. The bound is $\ell$ at one level and $(p - 1)$ times the drop of the loss between two levels. A perfect $E$ has $\ell = 0$.
- O5 with a margin (Theorem 9.135.21, Corollary 9.135.22, Theorem 9.135.23, Corollary 9.135.24, Remark 9.135.25, Example 9.135.26). O5 holds for $\wp$ under a margin condition. It holds in the uniform case for every additive $g$ whose kernel lies in $B$, and for every additive $g$ of degree $p$. At $p = 2$ this answers the exceptional ratios of Section 9.125 in the uniform case.
- The Artin-Schreier pencils of one $\beta$ (Lemma 9.135.27, Propositions 9.135.28 and 9.135.29). They form a linear system. A linear move of a pair of them leads to the new pencil $s_0 = t_1^p + \beta(t_2)$, and we prove what we can about it.

No proof here uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No statement of this section decides whether R_bi is empty or whether M holds on R_bi.

### Setting

We keep the setting of Sections 9.125 and 9.130. So $k$ is algebraically closed of characteristic $p > 0$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$ and $m \ge 2$, $\Gamma = \bigoplus_i\mathbb Z\nu(x_i)$, and $\mathbb{M}$ is the big field of Section 9.8, with valuation $\nu$. For a subfield $A$ of $\mathbb{M}$, $\operatorname{clos}(A)$ is its closure in $\mathbb{M}$, and $L_a = \operatorname{clos}(K_0(a))$.

The Galois setting. Let $B$ be a complete subfield of $\mathbb{M}$. As in Section 9.130, $C_B$ is the closure of $B^{ac}$, $G_B = \operatorname{Gal}(B^{sep}/B)$, and $\hat\sigma$ is the isometric extension of $\sigma \in G_B$ to $C_B$. For $y \in C_B$ we use $d_y(\sigma) = \nu(\hat\sigma y - y)$, $H^y_D = \{\sigma \in G_B : d_y(\sigma) \ge D\}$, and the fixed field $M^y_D$ of $H^y_D$ in $B^{sep}$. By Lemma 9.105.2, part 1, $H^y_D$ is open, $M^y_D$ is finite over $B$, so it is complete, and $M^y_D$ grows with $D$. We put $\operatorname{Stab}(y) = \{\sigma \in G_B : \hat\sigma y = y\}$.

Captured roots. For $\alpha$ separable algebraic over $B$, $\kappa_B(\alpha)$ is the conjugate distance of Section 9.125, with $\kappa_B(\alpha) = -\infty$ if $\alpha \in B$. A captured root of $y$ of depth $\gamma$ is an $\alpha$, separable algebraic over $B$, with $\nu(y - \alpha) = \gamma > \kappa_B(\alpha)$. We call $\gamma - \kappa_B(\alpha)$ its gap. An element that has captured roots of unbounded depth lies in $C_B$, since the roots lie in $B^{sep}$ and tend to it.

Notation. We write $\wp(X) = X^p - X$ and $\operatorname{dist}(z, E) = \sup\{\nu(z - e) : e \in E\}$. An additive polynomial is $g = \sum_{j=0}^re_jX^{p^j}$ with $e_r \ne 0$. We always assume $e_0 \ne 0$, so $g$ is separable, and its kernel $V$ in $\mathbb{M}$ is an $\mathbb F_p$-space of order $p^r$. We put
$$R_V = \max\{\nu(r) : r \in V \setminus \{0\}\}, \qquad m_V(\Delta) = \max\{\nu(\Delta - r) : r \in V\},$$
with $R_V = -\infty$ if $V = 0$. The top coefficient $e_r$ is written $e_{\rm top}$ when its index does not matter.

The condition O5. O5 is the converse transfer, item 4 of "What stays open" in Section 9.125. For data $(B, v, g)$ with $B$ complete, $v \in C_B$ transcendental over $B$ and $g' \ne 0$, O5 says: if $v$ is Krasner approximable over $B$, then so is $g(v)$. We write O5-AS for O5 with $g = \wp$. The attained case is item 3 of "What stays open" in Section 9.130.

### Part A. Uniform Krasner approximability

A captured root has a depth and a conjugate distance. Krasner approximability asks only that the depth beats the conjugate distance. The proofs of Part F need a little more room, so we measure the gap.

**Definition 9.135.1 ($s$-Krasner elements).** Let $B$ be complete, let $s \ge 0$, and let $t \in \mathbb{M}$ be transcendental over $B$. Then $t$ is *$s$-Krasner* over $B$ if it has captured roots $\alpha$ over $B$ of unbounded depth $\gamma$ with $\gamma - \kappa_B(\alpha) > s$. It is *uniformly Krasner* over $B$ if it is $s$-Krasner for some $s > 0$.

Status: a definition of this project from the cp3ac research notes, checked by the referee report on them.

This statement is not in Lean.

So $t$ is $0$-Krasner if and only if it is Krasner approximable. An $s$-Krasner element lies in $C_B$.

**Lemma 9.135.2 (the level form).** Let $B$ be complete, let $t \in C_B$ be transcendental over $B$, and let $s \ge 0$. Then $t$ is $s$-Krasner over $B$ if and only if for unboundedly many real $D$ there is $a \in M^t_D$ with $\nu(t - a) > D + s$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* "Only if". Let $\alpha$ be a captured root with $\gamma = \nu(t - \alpha)$ and $\kappa_B(\alpha) < \gamma - s$. Let $D$ be real with $\kappa_B(\alpha) < D \le \gamma$, and let $\sigma \in H^t_D$. Then
$$\nu(\sigma\alpha - \alpha) \ge \min(\nu(\sigma\alpha - \hat\sigma t), \nu(\hat\sigma t - t), \nu(t - \alpha)) = \min(\gamma, d_t(\sigma)) \ge D > \kappa_B(\alpha),$$
since $\hat\sigma$ is an isometry. So $\sigma\alpha = \alpha$, and $\alpha \in M^t_D$. The interval $(\max(\kappa_B(\alpha), \gamma - s - 1), \gamma - s)$ is not empty, since $\kappa_B(\alpha) < \gamma - s$. Choose $D$ in it. Then $D \le \gamma$, $\nu(t - \alpha) = \gamma > D + s$ and $D > \gamma - s - 1$. Since $\gamma$ is unbounded, so is $D$.

"If". Let $a \in M^t_D$ with $\nu(t - a) > D + s$. Then $a \in B^{sep}$. If $\sigma \in G_B$ moves $a$, then $\sigma \notin H^t_D$, so $d_t(\sigma) < D$. In $\sigma a - a = (\sigma a - \hat\sigma t) + (\hat\sigma t - t) + (t - a)$ the two outer terms have value $\nu(t - a) > D$, and the middle term has value $d_t(\sigma) < D$. So $\nu(\sigma a - a) = d_t(\sigma) < D$. Hence $\kappa_B(a) < D < \nu(t - a) - s$, and $a$ is a captured root of depth greater than $D + s$ with gap greater than $s$. $\square$

**Lemma 9.135.3 (affine maps and Frobenius).** Let $B$ be complete, and let $t \in C_B$ be transcendental over $B$.

1. For $c \in B^\times$ and $b \in B$, $t$ is $s$-Krasner over $B$ if and only if $ct + b$ is.
2. $d_{t^p} = p\,d_t$. So $H^{t^p}_D = H^t_{D/p}$ and $M^{t^p}_D = M^t_{D/p}$. If $t$ is $s$-Krasner over $B$, then $t^p$ is $ps$-Krasner over $B$. In particular, if $t$ is Krasner approximable over $B$, then so is $t^p$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) The map $\alpha \mapsto c\alpha + b$ sends captured roots of $t$ to captured roots of $ct + b$. It adds $\nu(c)$ to the depth and to the conjugate distance, so it keeps the gap. The inverse map does the same. (2) $\hat\sigma(t^p) - t^p = (\hat\sigma t - t)^p$, so $d_{t^p} = p\,d_t$, and the two equalities follow. If $a \in M^t_D$ has $\nu(t - a) > D + s$, then $a^p \in M^t_D = M^{t^p}_{pD}$ and $\nu(t^p - a^p) = p\,\nu(t - a) > pD + ps$. Lemma 9.135.2 applies to $t^p$. $\square$

**Lemma 9.135.4 (ascent and two descents).** Let $B$ be complete, let $t \in C_B$ be transcendental over $B$, and let $B'/B$ be a finite extension inside $B^{sep}$. Then $B'$ is complete, and:

1. (ascent) $\kappa_{B'}(\alpha) \le \kappa_B(\alpha)$ for every $\alpha \in B^{sep}$. So if $t$ is $s$-Krasner over $B$, then $t$ is $s$-Krasner over $B'$.
2. (descent when the levels see $B'$) If $H^t_{D_0} \subseteq G_{B'}$ for some $D_0$, then $t$ is Krasner approximable over $B$ if and only if it is Krasner approximable over $B'$.
3. (prime-to-$p$ descent) If $B'/B$ is Galois of degree prime to $p$ and $t$ is Krasner approximable over $B'$, then $t$ is Krasner approximable over $B$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) The $B'$-conjugates of $\alpha$ are among its $B$-conjugates, and $B'^{sep} = B^{sep}$.

(2) For $D \ge D_0$, the group $H^t_D$ formed over $B'$ is $H^t_D \cap G_{B'} = H^t_D$. So the fields $M^t_D$ over $B$ and over $B'$ are the same. The criterion of Corollary 9.105.3, part 1, then reads the same over $B$ and over $B'$.

(3) Let $D$ be real, let $H = H^t_D$ over $B$, and let $H' = H \cap G_{B'}$. Since $G_{B'}$ is normal in $G_B$, $H'$ is normal in $H$, and $H/H'$ embeds in $\operatorname{Gal}(B'/B)$. So $k = [H : H']$ is prime to $p$. Let $M$ and $M'$ be the fixed fields of $H$ and $H'$. The field $M'$ is $M^t_D$ over $B'$. By Corollary 9.105.3, part 1, over $B'$, for unboundedly many $D$ there is $b' \in M'$ with $\nu(t - b') \ge D$. Put $b = k^{-1}\sum_{h \in H/H'}h(b')$, which lies in $M$. For $h \in H$,
$$\nu(h(b') - t) \ge \min(\nu(\hat h(b' - t)), \nu(\hat ht - t)) \ge D,$$
since $\hat h$ is an isometry and $h \in H^t_D$. Since $k$ is a unit, $b - t = k^{-1}\sum_h(h(b') - t)$ has value at least $D$. Corollary 9.105.3, part 1, over $B$ gives the claim. $\square$

Part 1 is uniform, but part 3 is not. The average keeps the depth $D$ and loses the gap. So part 3 gives Krasner approximability, and not $s$-Krasner. Whether a uniform version holds is open.

### Part B. Design elements and the attained case

In the attained case the stabilizer $T$ of $g(v)$ moves $v$. A captured root $\alpha$ of $v$ gives the root $g(\alpha)$ of $g(v)$, but the conjugates of $g(\alpha)$ can come too close. The first lemma decides when this happens, root by root.

**Lemma 9.135.5 (the additive partner criterion).** Let $B$ be a subfield of $\mathbb{M}$, and let $g \in B[X]$ be additive with $e_0 \ne 0$ and kernel $V$. Let $v \in \mathbb{M}$, let $\alpha \in \mathbb{M}$ be separable algebraic over $B$, and assume that $R_V < \gamma = \nu(v - \alpha) < \infty$.

1. $g = e_{\rm top}\prod_{r' \in V}(X - r')$ and $e_0 = e_{\rm top}\prod_{r' \ne 0}(-r')$. For every $\delta \in \mathbb{M}$ with $\nu(\delta) > R_V$, $\nu(g(\delta)) = \nu(e_0) + \nu(\delta)$. In particular $\nu(g(v) - g(\alpha)) = \nu(e_0) + \gamma$.
2. The conjugates of $g(\alpha)$ over $B$ are the elements $g(\alpha')$, for the conjugates $\alpha'$ of $\alpha$. We have $g(\alpha') = g(\alpha)$ if and only if $\Delta = \alpha' - \alpha \in V$. If $\Delta \notin V$, then $\nu(g(\alpha') - g(\alpha)) \le \nu(e_0) + m_V(\Delta)$.
3. $g(\alpha)$ is a captured root of $g(v)$ over $B$, of depth $\nu(e_0) + \gamma$, if and only if every conjugate $\alpha'$ of $\alpha$ with $\Delta = \alpha' - \alpha \notin V$ has $m_V(\Delta) < \gamma$.

Status: a result of this project from the cp3ab research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) The roots of $g$ are the elements of $V$, each simple. Comparing the coefficients of $X$ gives the formula for $e_0$, so $\nu(e_0) = \nu(e_{\rm top}) + \sum_{r' \ne 0}\nu(r')$. If $\nu(\delta) > R_V$, then $\nu(\delta - r') = \nu(r')$ for $r' \ne 0$, so $\nu(g(\delta)) = \nu(e_{\rm top}) + \nu(\delta) + \sum_{r' \ne 0}\nu(r') = \nu(e_0) + \nu(\delta)$. Since $g$ is additive, $g(v) - g(\alpha) = g(v - \alpha)$.

(2) Every $B$-embedding $\psi$ of $B(\alpha)$ into $\mathbb{M}$ has $\psi(g(\alpha)) = g(\psi\alpha)$, and every $B$-embedding of $B(g(\alpha))$ extends to $B(\alpha)$. This gives the conjugates. Next, $g(\alpha') - g(\alpha) = g(\Delta)$, which is $0$ exactly when $\Delta \in V$. Let $\Delta \notin V$, put $m = m_V(\Delta)$, and choose $r_0 \in V$ with $\nu(\Delta - r_0) = m$. For $r' \ne r_0$ we have $\nu(\Delta - r') \le m$, so $\nu(r_0 - r') \ge \min(\nu(\Delta - r'), m) = \nu(\Delta - r')$. Hence
$$\nu(g(\Delta)) = \nu(e_{\rm top}) + m + \sum_{r' \ne r_0}\nu(\Delta - r') \le \nu(e_{\rm top}) + m + \sum_{r' \ne r_0}\nu(r_0 - r').$$
Since $V$ is a group, the last sum is $\sum_{r'' \ne 0}\nu(r'')$. By part 1 the bound is $\nu(e_0) + m$.

(3) "If". Each conjugate $g(\alpha') \ne g(\alpha)$ has $\nu(g(\alpha') - g(\alpha)) \le \nu(e_0) + m_V(\Delta) < \nu(e_0) + \gamma = \nu(g(v) - g(\alpha))$. There are finitely many conjugates, so $\kappa_B(g(\alpha)) < \nu(g(v) - g(\alpha))$. "Only if". Let $\alpha'$ have $\Delta \notin V$ and $\nu(\Delta - r) \ge \gamma$ for some $r \in V$. Then $g(\alpha') - g(\alpha) = g(\Delta) = g(\Delta - r) \ne 0$, and $\nu(\Delta - r) \ge \gamma > R_V$. By part 1, $\nu(g(\alpha') - g(\alpha)) = \nu(e_0) + \nu(\Delta - r) \ge \nu(g(v) - g(\alpha))$. So $g(\alpha)$ is not captured. $\square$

Lemma 9.135.5 needs no capture hypothesis on $\alpha$, and it holds for every $p$ and every additive separable $g$. Proposition 9.119.21, part 2, is the case $p = 2$ with $V = \{0, \rho\}$ for a captured $\alpha$.

**Lemma 9.135.6 (Artin-Schreier roots are at negative distance).** Let $B$ be a henselian subfield of $\mathbb{M}$ with $k \subseteq B$ and residue field $k$. Let $a \in B$, and let $\theta \notin B$ be a root of $Y^p - Y - a$. Then $\nu(\theta - b) < 0$ for every $b \in B$. So $\operatorname{dist}(\theta, B) \le 0$, and the value $0$ is never attained.

Status: a result of this project from the cp3ab research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Suppose that $\nu(\theta - b) \ge 0$, and put $u = \theta - b$. Then $\wp(u) = a' := a - \wp(b)$ lies in $B$, with $\nu(a') \ge 0$. The residue of $a'$ lies in $k$. Choose $r \in k$ with $\wp(r)$ equal to it. Since $\nu$ is trivial on $k$ and the residue field is $k$, $\nu(a' - \wp(r)) > 0$. Put $u' = u - r$. Then $\wp(u') = a''$ with $\nu(a'') > 0$. The reduction of $Y^p - Y - a''$ is $Y^p - Y$, with the $p$ simple roots $\mathbb F_p$. By Hensel's lemma all $p$ roots of $Y^p - Y - a''$ lie in $B$. They are $u' + \mathbb F_p$. So $u' \in B$, and $\theta = u' + r + b \in B$, a contradiction. $\square$

This sharpens Lemma 9.105.32, part 3. It applies to every $L_a$ and to every finite extension of $L_a$ in $\mathbb{M}$ with residue field $k$.

Setting of designs. Let $B$ be complete. Fix the following data.

- (D1) Elements $a_n \in B$ for $n \ge 1$ whose classes in $B/\wp(B)$ are linearly independent over $\mathbb F_p$, and roots $\theta_n \in B^{sep}$ of $\wp(Y) = a_n$. Put $B_N = B(\theta_1, \dots, \theta_N)$.
- (D2) Elements $c_n \in B^\times$ with $\omega_n = \nu(c_n)$ strictly increasing, and $l_n \in B$ with $\nu(c_n\theta'_n) \to \infty$, where $\theta'_n = \theta_n - l_n$.
- (D3) $\varepsilon_n = \operatorname{dist}(\theta_n, B)$. It lies in $(-\infty, 0]$ by Lemma 9.105.32, part 3.

Put $v = \sum_nc_n\theta'_n$, which lies in $C_B$, and $\Phi = \{\sum_ni_nc_n : i \in \mathbb F_p^{\mathbb N}\} \subseteq B$. We call $v$ a *design element* over $B$. The values $\omega_n$ play the role of the $w_n$ of Definition 9.105.30. Here (AS2) is not assumed, and the base need not be of the form $L$.

**Lemma 9.135.7 (the facts of a design).** In the Setting of designs:

0. $\omega_n \to \infty$.
1. For $\sigma \in G_B$ there is a vector $i(\sigma) \in \mathbb F_p^{\mathbb N}$ with $\sigma\theta_n = \theta_n + i_n(\sigma)$ for all $n$. Every vector occurs.
2. $\varphi(\sigma) := \hat\sigma v - v = \sum_ni_n(\sigma)c_n$, so $\varphi(G_B) = \Phi$. The map $i \mapsto \sum_ni_nc_n$ is $\mathbb F_p$-linear and injective. A nonzero $i$ gives the value $\omega_{n_0}$, where $n_0$ is the least index with $i_{n_0} \ne 0$. So $d_v(\sigma) = \omega_{n_0}$ for $n_0$ the least index with $i_{n_0}(\sigma) \ne 0$. The set $\Phi$ is an $\mathbb F_p$-subspace of $B$, and it is closed in $\mathbb{M}$.
3. $v$ is transcendental over $B$.
4. Let $g \in B[X]$ be additive with $e_0 \ne 0$ and kernel $V$, put $W = V \cap \Phi$ and $T = \operatorname{Stab}(g(v))$. Then $T = \{\sigma : \varphi(\sigma) \in W\}$. So $T \not\subseteq \operatorname{Stab}(v)$ if and only if $W \ne 0$.
5. For $D \in (\omega_N, \omega_{N+1}]$, $H^v_D = G_{B_N}$ and $M^v_D = B_N$.

Status: a result of this project from the cp3ab research notes, checked by the referee report on them, which found it correct, with its repair, which we apply: the setting states that $\omega_n \to \infty$, which is part 0. Part 5 is from the cp3ac research notes, and the referee report on them found it correct.

This statement is not in Lean.

*Proof.* (0) Taking $b = 0$ in the distance, $\operatorname{dist}(\theta'_n, B) \ge \nu(\theta'_n)$, and $\operatorname{dist}(\theta'_n, B) = \varepsilon_n$ by Lemma 9.105.32, part 1. So $\omega_n \ge \omega_n + \varepsilon_n \ge \nu(c_n\theta'_n) \to \infty$.

(1) By Artin-Schreier theory, (D1) gives $\operatorname{Gal}(B_N/B) \cong \mathbb F_p^N$, through $\sigma \mapsto (i_1(\sigma), \dots, i_N(\sigma))$. For a given vector $i$, the sets $\{\sigma : i_n(\sigma) = i_n$ for $n \le N\}$ are nonempty, closed and decreasing. $G_B$ is compact, so their intersection is not empty.

(2) The partial sums of $v$ lie in $B^{sep}$ and $\hat\sigma$ is continuous, so $\hat\sigma v - v = \sum_ni_n(\sigma)c_n$. The values $\omega_n$ are distinct, and the $i_n \in \mathbb F_p^\times$ are units, which gives the value of a nonzero sum and the injectivity. $\Phi$ is the image of the compact space $\mathbb F_p^{\mathbb N}$ under a continuous map, so it is compact and closed.

(3) If $v$ were algebraic over $B$, every $\hat\sigma v$ would be a root of its minimal polynomial. But $\hat\sigma v$ runs through $v + \Phi$, which is infinite.

(4) $\hat\sigma g(v) - g(v) = g(\varphi(\sigma))$, since $g$ is additive with coefficients in $B$. So $\sigma \in T$ if and only if $\varphi(\sigma) \in V \cap \Phi = W$. Also $\operatorname{Stab}(v) = \{\varphi = 0\}$ and $\varphi(G_B) = \Phi \supseteq W$.

(5) By part 2, $\sigma \in H^v_D$ if and only if $i_n(\sigma) = 0$ for $n \le N$, that is, if and only if $\sigma$ fixes $B_N$. $\square$

For Theorem 9.135.8 we need some bookkeeping. In part 4, for $r \in V \setminus W$ put $R_r = \sup\{\nu(r - \varphi) : \varphi \in \Phi\}$. It is finite, since $\Phi$ is closed and $r \notin \Phi$. Put $R_* = \max(R_V, \max_{r \in V \setminus W}R_r)$. Fix a basis $r_1, \dots, r_d$ of $W$, with $r_j = \sum_ne^{(j)}_nc_n$. The vectors $e^{(j)}$ are linearly independent, by the injectivity in part 2. For a set $J_0 = \{m_1 < \dots < m_d\}$ of indices let $\mathcal E_{J_0}$ be the $d \times d$ matrix over $\mathbb F_p$ with entries $(\mathcal E_{J_0})_{lj} = e^{(j)}_{m_l}$. Some $J_0$ makes $\mathcal E_{J_0}$ invertible. When it is invertible, let $\varepsilon(J_0)$ be the least value of $\operatorname{dist}(\xi, B)$ over the nonzero $\mathbb F_p$-combinations $\xi$ of $\theta_{m_1}, \dots, \theta_{m_d}$. Such a $\xi$ is a root of $\wp(Y) = b$ for some $b \in B \setminus \wp(B)$, by (D1), so $\varepsilon(J_0)$ is finite (Lemma 9.105.32, part 3). If $W = 0$, then $J_0 = \emptyset$ and $\varepsilon(\emptyset) = \infty$.

**Theorem 9.135.8 (O5 for design elements with a depth margin).** In the Setting of designs, let $g$, $V$, $W$ and $T$ be as in Lemma 9.135.7, part 4. Suppose that there are infinitely many $N$ with a set $J_0 \subseteq \{1, \dots, N\}$ such that $\mathcal E_{J_0}$ is invertible and

- (M1) $\inf_{n > N}(\omega_n + \varepsilon_n) > \omega_N$,
- (M2) $\omega_{N+1} + \varepsilon(J_0) > \omega_N$.

Then for each such $N$ with $\omega_N \ge R_*$ there is $\alpha = \alpha^{(N)} \in B_N$ with these properties.

1. $\gamma_N := \nu(v - \alpha) > \omega_N$, and $\alpha$ is a captured root of $v$ over $B$ of depth $\gamma_N$.
2. $\tau\alpha - \alpha = \varphi(\tau)$ for every $\tau \in T$. So $\alpha$ is $T$-equivariant.
3. $g(\alpha)$ is a captured root of $g(v)$ over $B$ of depth $\nu(e_0) + \gamma_N$.

Hence $v$ and $g(v)$ are Krasner approximable over $B$. This holds for every additive separable $g \in B[X]$, also in the attained case $W \ne 0$.

Status: a result of this project from the cp3ab research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Step 1 (the construction). Let $\mu = \mathcal E_{J_0}^{-1}$. For a vector $i$ put $\lambda_j(i) = \sum_l\mu_{jl}i_{m_l}$ and $e_\lambda = \sum_j\lambda_j(i)e^{(j)}$. Since $\mathcal E_{J_0}\mu = 1$, the vector $e_\lambda$ agrees with $i$ on $J_0$. Fix $\eta > 0$ so small that (M1) and (M2) still hold with $\eta$ subtracted from the left sides. For $n > N$ choose $b_n \in B$ with $\nu(\theta'_n - b_n) \ge \varepsilon_n - \eta$. This is possible, since $\operatorname{dist}(\theta'_n, B) = \varepsilon_n$. Then $\nu(c_nb_n) \ge \min(\nu(c_n\theta'_n), \omega_n + \varepsilon_n - \eta) \to \infty$. For each $j$, the combination $\sum_l\mu_{jl}\theta_{m_l}$ is nonzero, since $\mu$ is invertible. Its distance to $B$ is at least $\varepsilon(J_0)$, and it does not change when we replace $\theta_{m_l}$ by $\theta'_{m_l}$. So we can choose $b'_j \in B$ with $\nu(\xi_j) \ge \varepsilon(J_0) - \eta$, where $\xi_j = \sum_l\mu_{jl}\theta'_{m_l} - b'_j$. Put $r_j^{>N} = \sum_{n > N}e^{(j)}_nc_n \in B$ and
$$\alpha = \sum_{n \le N}c_n\theta'_n + \sum_{n > N}c_nb_n + \sum_jr_j^{>N}\xi_j.$$
It lies in $B_N$, since $B$ is complete.

Step 2 (the depth). We have $v - \alpha = \sum_{n > N}c_n(\theta'_n - b_n) - \sum_jr_j^{>N}\xi_j$. The first sum has value at least $\min_{n > N}(\omega_n + \varepsilon_n) - \eta > \omega_N$. The second has value at least $\omega_{N+1} + \varepsilon(J_0) - \eta > \omega_N$. So $\gamma_N > \omega_N$, and $\gamma_N$ is finite by Lemma 9.135.7, part 3.

Step 3 (the conjugate differences). Let $\sigma \in G_B$ have the vector $i$. Then $\sigma\theta'_n = \theta'_n + i_n$, $\sigma b_n = b_n$ and $\sigma\xi_j = \xi_j + \lambda_j(i)$. So
$$\Delta(\sigma) := \sigma\alpha - \alpha = \sum_{n \le N}i_nc_n + \sum_j\lambda_j(i)r_j^{>N}.$$
Put $r_\lambda = \sum_j\lambda_j(i)r_j \in W$, and let $i'$ be the restriction of $i - e_\lambda$ to $\{1, \dots, N\}$. Since $r_j^{>N} = r_j - \sum_{n \le N}e^{(j)}_nc_n$, we get $\Delta(\sigma) = \sum_{n \le N}i'_nc_n + r_\lambda$, and $i'$ vanishes on $J_0$. In particular $\Delta(\sigma) \in \Phi$.

Step 4 (the partner test). Let $\Delta = \Delta(\sigma) \notin V$, and let $r \in V$. We show $\nu(\Delta - r) \le \omega_N$. If $r \notin W$, then $\nu(\Delta - r) \le R_r \le R_* \le \omega_N$, since $\Delta \in \Phi$. Let $r \in W$, and put $r' = r - r_\lambda \in W$, with vector $e'$ in the span of the $e^{(j)}$. Then $\Delta - r = \sum_n(i'_n - e'_n)c_n$, with $i'_n = 0$ for $n > N$. If $r' \ne 0$, then $e'$ is not zero on $J_0$, since $\mathcal E_{J_0}$ is invertible. But $i'$ vanishes on $J_0$. So $i' - e'$ is not zero at some index $\le N$, and $\nu(\Delta - r) \le \omega_N$ by Lemma 9.135.7, part 2. If $r' = 0$, then $\Delta - r = \sum_{n \le N}i'_nc_n$, and $i' \ne 0$, since otherwise $\Delta = r_\lambda \in V$. Again $\nu(\Delta - r) \le \omega_N$. So $m_V(\Delta) \le \omega_N < \gamma_N$. Also $\gamma_N > \omega_N \ge R_* \ge R_V$. Lemma 9.135.5, part 3, gives part 3 of the theorem.

Step 5 (capture of $\alpha$). By Step 3, the vector of $\Delta(\sigma)$ is $i$ on $\{1, \dots, N\}$. If $i$ vanishes there, then $\lambda(i) = 0$, since $\lambda$ depends only on $i$ on $J_0$, and $\Delta(\sigma) = 0$. Otherwise $\nu(\Delta(\sigma)) \le \omega_N < \gamma_N$ by Lemma 9.135.7, part 2. So $\kappa_B(\alpha) \le \omega_N < \gamma_N$, which is part 1.

Step 6 (equivariance). Let $\tau \in T$. By Lemma 9.135.7, part 4, $r = \varphi(\tau) \in W$, and $i(\tau)$ is the vector of $r$, say $\sum_j\kappa_je^{(j)}$. Then $\lambda(i(\tau)) = \mu\mathcal E_{J_0}\kappa = \kappa$. So $r_\lambda = r$ and $i' = 0$, and $\Delta(\tau) = r = \varphi(\tau)$. This is part 2.

Since there are infinitely many such $N$, $\gamma_N > \omega_N \to \infty$. $\square$

The roots of Theorem 9.135.8 satisfy the equivariance condition of Corollary 9.130.8, part 4, as they must.

**Corollary 9.135.9 (bounded depths).** In the Setting of designs, let $\Lambda \ge 0$ satisfy $\varepsilon_n \ge -\Lambda$ for all $n \ge 1$, and let $\omega_{N+1} - \omega_N > \Lambda$ for infinitely many $N$. Then the hypotheses of Theorem 9.135.8 hold for every additive separable $g \in B[X]$. So $v$ and every $g(v)$ are Krasner approximable over $B$, with $T$-equivariant captured roots.

Status: a result of this project from the cp3ab research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* Fix one $J_0$ with $\mathcal E_{J_0}$ invertible, and use only the $N \ge \max J_0$ with $\omega_{N+1} - \omega_N > \Lambda$ and $\omega_N \ge R_*$. For (M1): if $n > N$, then $\omega_n + \varepsilon_n \ge \omega_{N+1} - \Lambda > \omega_N$. For (M2): a nonzero $\mathbb F_p$-combination $\xi$ of $\theta_{m_1}, \dots, \theta_{m_d}$ has $\operatorname{dist}(\xi, B) \ge \min_l\operatorname{dist}(\theta_{m_l}, B) \ge -\Lambda$. To see this, approximate each term and use the ultrametric inequality. So $\omega_{N+1} + \varepsilon(J_0) > \omega_N$. $\square$

Three remarks. For $g = X$, Corollary 9.135.9 is the conclusion of Theorem 9.105.33, part 5, over any complete base, with the bound for all $n$. What is new is the conclusion for every additive image $g(v)$ in the attained case. If $\varepsilon_n \ge -\Lambda$ holds only for large $n$, the same proof works as soon as infinitely many gaps exceed $\max(\Lambda, -\varepsilon(J_0))$ for one fixed $J_0$. By Lemma 9.135.6, when $B$ contains $k$ and has residue field $k$, each $\varepsilon_n$ is negative or is an unattained $0$. The proof uses only distances, so this changes nothing.

**Example 9.135.10 (an explicit attained instance).** Replace $x_1$ by $1/x_1$ if needed, so that $\nu_1 := \nu(x_1) > 0$. Let $B = \operatorname{clos}(K_0)$. Choose $u_1, u_2, \dots \in k$ linearly independent over $\mathbb F_p$, put $a_n = u_nx_1^{-1}$, and let $\theta_n$ be a root of $\wp(Y) = a_n$. Put $c_n = x_1^n$, $l_n = 0$ and $v = \sum_{n \ge 1}x_1^n\theta_n$.

1. These data satisfy the Setting of designs, with $\omega_n = n\nu_1$ and $\varepsilon_n = -\nu_1/p$, attained at $b = 0$. Corollary 9.135.9 applies with $\Lambda = \nu_1/p$. So $v$ is transcendental and Krasner approximable over $B$, and so is $g(v)$ for every additive separable $g \in B[X]$.
2. Put $\rho = \sum_{n \ge 1}x_1^n = x_1/(1 - x_1) \in K_0$. Then $\rho \in \Phi$. For $g = X^p - \rho^{p-1}X$ the kernel is $V = \mathbb F_p\rho = W$, so we are in the attained case, and $v \notin \operatorname{clos}(B(g(v)))$.
3. Theorem 9.135.8 with $J_0 = \{1\}$, $\mu = 1$, $\xi_1 = \theta_1$ and $b_n = 0$ gives
$$\alpha_N = \sum_{n=1}^Nx_1^n\theta_n + \frac{x_1^{N+1}}{1 - x_1}\theta_1,$$
with $\tau\alpha_N = \alpha_N + \varphi(\tau)$ for $\tau \in T$, and $\nu(v - \alpha_N) = (N + 1 - 1/p)\nu_1$ exactly. So $g(\alpha_N)$ is a captured root of $g(v)$ of depth $(N + p - 1/p)\nu_1$.
4. Let $p = 2$, so $g = X^2 + \rho X$ and $V = \{0, \rho\}$. Then $g(\alpha_N)$ has depth $(N + 3/2)\nu_1$. The naive partial sum $\alpha'_N = \sum_{n \le N}x_1^n\theta_n$ fails: $g(\alpha'_N)$ is not a captured root of $g(v)$.

Status: a result of this project from the cp3ab research notes, checked by the referee report on them, which found it correct, at $p = 2$ and in its general form $g = X^p - \rho^{p-1}X$, with the exact depth $(N + 1 - 1/p)\nu_1$ and the failure of the naive partial sums.

This statement is not in Lean.

*Proof.* (1) $K_0$ has value group $\Gamma$ and residue field $k$, and so does its completion $B$. A nonzero $\mathbb F_p$-combination of the $a_n$ is $ux_1^{-1}$ with $u \in k^\times$, of value $-\nu_1$. If it were $\wp(b)$ with $b \in B$, then $\nu(b) < 0$, since otherwise the value would be $\ge 0$. Then $-\nu_1 = p\nu(b) \in p\Gamma$. But $\nu(x_1)$ is a basis element of $\Gamma$, so $-\nu_1 \notin p\Gamma$. So (D1) holds. For $b \in B$, $\theta_n - b$ is a root of $\wp(Y) = a_n - \wp(b)$. If $\nu(b) \ge 0$, this right side has value $-\nu_1$. If $\nu(b) < 0$, then $\nu(\wp(b)) = p\nu(b) \ne -\nu_1$, and the right side has value $\le -\nu_1$. A root of $\wp(Y) = c$ with $\nu(c) < 0$ has value $\nu(c)/p$. So $\nu(\theta_n - b) \le -\nu_1/p$, with equality at $b = 0$. The gaps $\omega_{N+1} - \omega_N = \nu_1$ exceed $\Lambda$. (2) $\rho$ is the image of $i = (1, 1, 1, \dots)$. The roots of $g$ are the $c\rho$ with $c^{p-1} = 1$ or $c = 0$, that is, $\mathbb F_p\rho$. By Lemma 9.135.7, parts 1 and 4, some $\tau$ has $\varphi(\tau) = \rho$ and $\tau \in T$. It fixes $g(v)$ and moves $v$, so $v \notin \operatorname{clos}(B(g(v)))$ by Corollary 9.130.8, part 1. (3) Here $d = 1$, $e^{(1)} = (1, 1, \dots)$, $r_1^{>N} = x_1^{N+1}/(1 - x_1)$, $R_* = R_V = \nu_1$, and $\varepsilon(\{1\}) = -\nu_1/p$. We have $v - \alpha_N = \sum_{n > N}x_1^n(\theta_n - \theta_1)$. Each $\theta_n - \theta_1$ is a root of $\wp(Y) = (u_n - u_1)x_1^{-1}$, so it has value $-\nu_1/p$. The terms have strictly increasing values, so $\nu(v - \alpha_N) = (N + 1)\nu_1 - \nu_1/p$. The linear coefficient of $g$ has value $(p - 1)\nu_1$. (4) Take $\sigma$ with $i(\sigma) = (1, \dots, 1, 0, 0, \dots)$, with $N$ ones. Then $\Delta = \sigma\alpha'_N - \alpha'_N = \rho - x_1^{N+1}/(1 - x_1)$, which is not in $V$, while $\nu(\Delta - \rho) = (N + 1)\nu_1 > \nu(v - \alpha'_N) = (N + 1/2)\nu_1 > R_V$. Lemma 9.135.5, part 3, applies. $\square$

So the equivariant condition of Corollary 9.130.8, part 4, can hold in the attained case, and it cannot be refuted from its shape alone. This example is not a field of R_bi.

### Part C. Reduction to Artin-Schreier steps

Setting of Part C. Let $B$ be complete, let $v \in C_B$ be transcendental over $B$, and let $g \in B[X]$ be additive with $e_0 \ne 0$ and kernel $V$, a finite $\mathbb F_p$-space in $B^{sep}$. Put $w = g(v)$, $T = \operatorname{Stab}(w)$ and $S = \operatorname{Stab}(v)$. For $\sigma \in T$ put $\varphi(\sigma) = \hat\sigma v - v$. Since $g(\hat\sigma v) = \hat\sigma g(v) = w$, $\varphi(\sigma) \in V$. The cocycle rule is $\varphi(\sigma\tau) = \varphi(\sigma) + \sigma(\varphi(\tau))$. We consider the hypothesis

- (HB) $\varphi(T) \subseteq B$.

**Theorem 9.135.11 (reduction to Artin-Schreier steps).** In the Setting of Part C, assume (HB).

1. $\varphi$ is a homomorphism on $T$, $W = \varphi(T)$ is an $\mathbb F_p$-subspace of $V \cap B$, and $S$ is its kernel.
2. Let $r_1, \dots, r_k$ be a basis of $W$, put $W_j = \operatorname{span}(r_1, \dots, r_j)$ and $P_j = \prod_{r \in W_j}(X - r)$, so $P_0 = X$. Then $\rho_j = P_{j-1}(r_j) \in B^\times$, and $P_j = Q_j \circ P_{j-1}$ with $Q_j = X^p - \rho_j^{p-1}X$. Each $P_j$ is additive. Also $g = g_1 \circ P_k$ with $g_1 \in B[X]$ additive and separable.
3. Put $v_j = P_j(v)$ and $y_j = v_{j-1}/\rho_j$. Then $v_j = \rho_j^p\wp(y_j)$, each $y_j$ is transcendental over $B$, $u := v_k$ has $\operatorname{Stab}(u) = T$, and $w = g_1(u)$.
4. If for each $j$, $\wp(y_j)$ is Krasner approximable over $B$ whenever $y_j$ is, then $v$ Krasner approximable over $B$ implies $w$ Krasner approximable over $B$.
5. For each $j$, every $\sigma \in G_B$ that fixes $v_{j-1}$ fixes $w$, so it lies in $T$. Hence $\operatorname{Stab}(y_j) = \varphi^{-1}(W_{j-1})$, strictly inside $\operatorname{Stab}(\wp(y_j)) = \varphi^{-1}(W_j)$, and each pair $(y_j, \wp(y_j))$ satisfies the Setting of Part D. Let $v$ be $s$-Krasner with $s > 0$, and assume that each step takes $y_j$ from $s_1$-Krasner to $s_2$-Krasner whenever $0 < s_2 < s_1$. Then $w$ is $s'$-Krasner over $B$ for every $s' < s$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct, with its repair, which we apply: part 5 says why each step lies in the Setting of Part D, through the stabilizers of $y_j$ and $\wp(y_j)$.

This statement is not in Lean.

*Proof.* (1) If $\varphi(T) \subseteq B$, then each $\sigma$ fixes $\varphi(\tau)$, so $\varphi(\sigma\tau) = \varphi(\sigma) + \varphi(\tau)$. The image of a homomorphism into the elementary abelian group $V$ is an $\mathbb F_p$-subspace. $\varphi(\sigma) = 0$ means $\sigma \in S$.

(2) We argue by induction on $j$. $P_{j-1}$ is additive, monic, with coefficients in $B$, since its roots form $W_{j-1} \subseteq B$, and its kernel is $W_{j-1}$. Since $r_j \notin W_{j-1}$, $\rho_j \ne 0$. As $W_j = W_{j-1} + \mathbb F_pr_j$, we get $P_{j-1}(W_j) = \mathbb F_p\rho_j$, and $Q_j$ vanishes on $\mathbb F_p\rho_j$, since $Q_j(c\rho_j) = (c^p - c)\rho_j^p$. So $Q_j \circ P_{j-1}$ is monic of degree $p|W_{j-1}| = |W_j|$, and it vanishes on the $|W_j|$ elements of $W_j$. Hence it equals $P_j$, and it is additive as a composite of additive polynomials. For the factorization, divide on the right in the ring of additive polynomials over $B$, where the product is composition. Since $P_k$ is monic, $g = g_1 \circ P_k + r$ with $r$ additive of degree $< |W|$. Both $g$ and $g_1 \circ P_k$ vanish on $W \subseteq V$, so $r$ has at least $|W|$ roots. Hence $r = 0$. The linear coefficient of $g$ is the product of those of $g_1$ and $P_k$, so both are nonzero, and $g_1$ is separable.

(3) $v_j = Q_j(v_{j-1}) = \rho_j^p((v_{j-1}/\rho_j)^p - v_{j-1}/\rho_j)$. Each $v_j$ is a nonconstant polynomial in $v$ over $B$, so it is transcendental. For $\sigma \in T$, $\hat\sigma u = P_k(v + \varphi(\sigma)) = u + P_k(\varphi(\sigma)) = u$. Conversely, if $\hat\sigma u = u$, then $\hat\sigma w = g_1(\hat\sigma u) = w$.

(4) By Lemma 9.135.3, part 1, $v_{j-1}$ is Krasner approximable if and only if $y_j$ is, and $\wp(y_j)$ is if and only if $v_j$ is. By induction $u$ is Krasner approximable. Since $\operatorname{Stab}(u) = \operatorname{Stab}(w)$, Corollary 9.130.8, part 1, puts $u$ in $\operatorname{clos}(B(w))$, and Corollary 9.130.8, part 2, applied to $g_1$, makes $w$ Krasner approximable.

(5) By part 2, $w = g_1(Q_k \circ \dots \circ Q_j(v_{j-1}))$ is a polynomial in $v_{j-1}$ over $B$. So $\sigma \in \operatorname{Stab}(v_{j-1})$ fixes $w$ and lies in $T$. For $\sigma \in T$, $\hat\sigma v_{j-1} - v_{j-1} = P_{j-1}(\varphi(\sigma))$, which is $0$ exactly when $\varphi(\sigma) \in W_{j-1}$. So $\operatorname{Stab}(y_j) = \operatorname{Stab}(v_{j-1}) = \varphi^{-1}(W_{j-1})$, and in the same way $\operatorname{Stab}(\wp(y_j)) = \operatorname{Stab}(v_j) = \varphi^{-1}(W_j)$. Since $\varphi$ maps $T$ onto $W$ and $r_j \in W_j \setminus W_{j-1}$, the first group is strictly smaller. Now choose $s = s_0 > s_1 > \dots > s_k > s'$. By Lemma 9.135.3, part 1, and the assumption, $y_j$ is $s_{j-1}$-Krasner, $\wp(y_j)$ and $v_j$ are $s_j$-Krasner, and so $u$ is $s_k$-Krasner. For the last step, let $e'_0$ be the linear coefficient of $g_1$, and apply Theorem 9.130.7, part 2, with $y = u$, $b = w$ and $P = Y - g_1(X)$. Lemma 9.130.4 gives $\theta = -\nu(e'_0)$. So $H^w_D = T\cdot H^u_{D - \nu(e'_0)} = H^u_{D - \nu(e'_0)}$ for large $D$, since $T = \operatorname{Stab}(u)$ lies in every $H^u_{D'}$. Let $a \in M^u_{D''}$ with $\nu(u - a) > D'' + s_k$ and $D''$ large, and put $D = D'' + \nu(e'_0)$. Then $g_1(a) \in M^u_{D''} = M^w_D$, and Lemma 9.135.5, part 1, gives $\nu(w - g_1(a)) = \nu(e'_0) + \nu(u - a) > D + s_k$. Lemma 9.135.2 shows that $w$ is $s_k$-Krasner, so it is $s'$-Krasner. $\square$

The hypothesis of part 5 holds by Theorem 9.135.21, part 2. This gives Theorem 9.135.23, part 1.

**Remark 9.135.12 (Artin-Schreier steps satisfy (HB)).** If $\sigma \in G_B$ fixes $\wp(y)$, then $\hat\sigma y - y$ is a root of $\wp$, so it lies in $\mathbb F_p \subseteq B$. So O5-AS needs no extra hypothesis. Over a fixed complete $B$, O5-AS for all $v$ implies, by Theorem 9.135.11, part 4, additive O5 under (HB) for all $v$, and the converse is the case $g = \wp$. Without (HB), the cocycle $\varphi$ takes values in $V$ outside $B$, and the flag of part 2 is not defined over $B$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

### Part D. The Artin-Schreier step as a descent

Setting of Part D. Let $B$ be complete, let $v \in C_B$ be transcendental over $B$, and put $w = \wp(v)$, $T = \operatorname{Stab}(w)$ and $S = \operatorname{Stab}(v)$. Assume $T \ne S$. Then $\varphi(\sigma) = \hat\sigma v - v$ is a homomorphism from $T$ onto $\mathbb F_p$ with kernel $S$ (Remark 9.135.12). Fix $\tau_0 \in T$ with $\varphi(\tau_0) = 1$. Let $D_1$ be the constant of Theorem 9.130.7, part 2, for $y = v$, $b = w$ and $P = Y - \wp(X)$. Here $P_X = P_Y = 1$, so $\theta = 0$, and $H^w_D = T\cdot H^v_D$ for $D \ge D_1$. Put $D_* = \max(D_1, 1)$.

**Proposition 9.135.13 (the structure of the levels).** In the Setting of Part D, let $D \ge D_*$.

1. $T$ normalizes $H^v_D$, and $T \cap H^v_D = S$.
2. Put $A_D = M^v_D$ and let $E_D = A_D^T$ be the fixed field of $T$ in $A_D$. Then $E_D = M^w_D$, and $A_D/E_D$ is cyclic of degree $p$, generated by the restriction of $\tau_0$.
3. Fix $D_0 \ge D_*$. There is $\Theta \in A_{D_0}$ with $\sigma\Theta = \Theta + \varphi(\sigma)$ for all $\sigma \in T$. We call such a $\Theta$ admissible. For every admissible $\Theta$, $c_\Theta = \wp(\Theta)$ lies in $E_{D_0}$, and $A_D = E_D(\Theta)$ for every $D \ge D_0$.
4. For admissible $\Theta$, $Y = v - \Theta$ is fixed by $\hat\sigma$ for every $\sigma \in T$, and $Y$ lies in $N = \operatorname{clos}(B(w))$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) Let $\tau \in T$ and $\sigma \in H^v_D$, and put $\delta = \hat\sigma v - v$. Since $\varphi(\tau) \in \mathbb F_p$, $\hat\tau^{-1}v = v - \varphi(\tau)$. So $\widehat{\tau\sigma\tau^{-1}}v = \hat\tau(v + \delta - \varphi(\tau)) = v + \hat\tau\delta$, and $\nu(\hat\tau\delta) = \nu(\delta) \ge D$. If $\sigma \in T \cap H^v_D$, then $\varphi(\sigma) \in \mathbb F_p$ has value $\ge D > 0$, so $\varphi(\sigma) = 0$. Conversely $S \subseteq T$ and $S \subseteq H^v_D$.

(2) By part 1, $T$ acts on $A_D$. Its fixed field in $A_D$ is the fixed field of the group $T\cdot H^v_D$, which is $H^w_D$. So $E_D = M^w_D$. The group $(T\cdot H^v_D)/H^v_D$ is isomorphic to $T/(T \cap H^v_D) = T/S$, which is cyclic of order $p$, generated by the class of $\tau_0$. Galois theory for the open normal subgroup $H^v_D$ of $T\cdot H^v_D$ gives the claim.

(3) The element $1$ has trace $p = 0$ in the cyclic extension $A_{D_0}/E_{D_0}$. Additive Hilbert 90 gives $\Theta \in A_{D_0}$ with $\tau_0\Theta = \Theta + 1$. For $\sigma \in T$, $\sigma\tau_0^{-\varphi(\sigma)} \in S \subseteq H^v_{D_0}$, which acts trivially on $A_{D_0}$. So $\sigma\Theta = \Theta + \varphi(\sigma)$. For any admissible $\Theta$, $\wp(\Theta + \varphi(\sigma)) = \wp(\Theta)$, so $c_\Theta$ is fixed by $T$ and lies in $E_{D_0}$. For $D \ge D_0$, $A_{D_0} \subseteq A_D$, $\Theta \notin E_D$ since $\tau_0$ moves it, and $[A_D : E_D] = p$ is prime.

(4) $\hat\sigma Y = v + \varphi(\sigma) - \Theta - \varphi(\sigma) = Y$. Also $v$ is separable algebraic over $B(w)$, since $\wp' = -1$, and $\Theta \in B^{sep}$. So $Y$ is separable algebraic over $N$, and Lemma 9.130.2 with $b = w$ puts $Y$ in $N$. $\square$

**Proposition 9.135.14 (the correspondence).** In the Setting of Part D, let $\Theta$ be admissible, let $D \ge D_0$, and let $\mu > 0$.

1. If $z \in E_D$ has $\nu(Y - z) = \mu$, then $b = \wp(z + \Theta)$ lies in $M^w_D$ and $\nu(w - b) = \mu$.
2. If $b \in M^w_D$ has $\nu(w - b) = \mu$, then there is $z \in E_D$ with $\nu(Y - z) = \mu$ and $\wp(z + \Theta) = b$.
3. The map $x \mapsto x + \Theta$ is a bijection of $A_D = M^v_D$ onto itself, and $\nu(v - (x + \Theta)) = \nu(Y - x)$.

Hence $w$ is Krasner approximable over $B$ if and only if for unboundedly many $D$ some $z \in E_D$ has $\nu(Y - z) \ge D$. And $v$ is Krasner approximable over $B$ if and only if the same holds with $A_D$ in place of $E_D$. With $> D + s$ in place of $\ge D$, Lemma 9.135.2 gives the same two equivalences for $s$-Krasner.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) $z + \Theta \in A_D$, and $\sigma(z + \Theta) = z + \Theta + \varphi(\sigma)$ for $\sigma \in T$. So $b$ is fixed by $T$, and $b \in E_D = M^w_D$. Also $w - b = \wp(v) - \wp(z + \Theta) = \wp(Y - z)$, which has value $\mu$, since $\mu > 0$.

(2) The polynomial $\wp(Z) - (w - b)$ has exactly one root $Z_0$ in $C_B$ of positive value, and $\nu(Z_0) = \mu$. The other roots are $Z_0 + j$ with $j \in \mathbb F_p^\times$, of value $0$. Put $a = v - Z_0$. Then $\wp(a) = b$, so $a \in B^{sep}$. Let $\sigma \in H^v_D$. Since $H^v_D \subseteq H^w_D$, $\sigma$ fixes $b$, so $\sigma a$ is a root of $\wp(X) = b$ and $\sigma a - a \in \mathbb F_p$. Also $\nu(\sigma a - a) \ge \min(\nu(\hat\sigma v - v), \nu(\hat\sigma Z_0 - Z_0)) \ge \min(D, \mu) > 0$, since $\hat\sigma$ is an isometry. So $\sigma a = a$, and $a \in A_D$. Let $\sigma \in T$. Then $\hat\sigma Z_0$ is a root of $\wp(Z) = \hat\sigma(w - b) = w - b$ of positive value, so $\hat\sigma Z_0 = Z_0$ and $\sigma a = a + \varphi(\sigma)$. Hence $z = a - \Theta$ is fixed by $T$, so $z \in E_D$, and $Y - z = Z_0$.

(3) $\Theta \in A_D$, and $v - (x + \Theta) = Y - x$.

The equivalences follow from Corollary 9.105.3, part 1, applied to $w$ and to $v$. The values are finite, since $v$, $w$ and $Y$ are transcendental over $B$. $\square$

**Theorem 9.135.15 (O5-AS is a descent along one Artin-Schreier extension).** In the Setting of Part D, let $\Theta$ be admissible, and put $B_0 = B(c_\Theta)$ and $B_1 = B(\Theta) = B_0(\Theta)$. Then $B_1/B_0$ is an Artin-Schreier extension of degree $p$, and:

1. $v$ is Krasner approximable over $B$ if and only if $Y$ is Krasner approximable over $B_1$.
2. $w$ is Krasner approximable over $B$ if and only if $Y$ is Krasner approximable over $B_0$.
3. So O5 holds for $(B, v, \wp)$ if and only if Krasner approximability of $Y$ over $B_1$ implies Krasner approximability of $Y$ over $B_0$. The converse implication always holds, by Lemma 9.135.4, part 1.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* $\Theta \notin E_{D_0} \supseteq B_0$, and $\wp(\Theta) = c_\Theta \in B_0$. So $B_1/B_0$ is Artin-Schreier of degree $p$. Both fields are finite over $B$, so they are complete.

(1) $\Theta \in A_{D_0}$, so $H^v_{D_0} \subseteq G_{B_1}$. Lemma 9.135.4, part 2, shows that $v$ is Krasner approximable over $B$ if and only if it is over $B_1$. Over $B_1$, Lemma 9.135.3, part 1, replaces $v$ by $Y = v - \Theta$.

(2) $c_\Theta \in E_{D_0} = M^w_{D_0}$, so $H^w_{D_0} \subseteq G_{B_0}$, and Lemma 9.135.4, part 2, shows that $w$ is Krasner approximable over $B$ if and only if it is over $B_0$. Over $B_0$, $w = \wp(Y) + c_\Theta$, so $w$ is Krasner approximable if and only if $\wp(Y)$ is (Lemma 9.135.3, part 1). Every $\sigma \in G_{B_0}$ that fixes $\wp(Y)$ fixes $w$. So it lies in $T$, and it fixes $Y$ by Proposition 9.135.13, part 4. Corollary 9.130.8, part 1, over $B_0$ puts $Y$ in $\operatorname{clos}(B_0(\wp(Y)))$, and Corollary 9.130.8, part 2, shows that $Y$ Krasner approximable over $B_0$ implies $\wp(Y)$ Krasner approximable over $B_0$. The converse is Lemma 9.125.2 with $g = \wp$.

(3) This follows from parts 1 and 2. $\square$

For designs the descent compares one element over $B$ and over one Artin-Schreier extension of $B$.

**Corollary 9.135.16 (designs).** Take the Setting of designs, and assume that $1 \in \Phi$, say $1 = \sum_ne_nc_n$ with $e \in \mathbb F_p^{\mathbb N}$. Then $T = \{\sigma : i(\sigma) \in \mathbb F_pe\}$, and $T \ne S$. Choose $m_0$ with $e_{m_0} \ne 0$, put $\vartheta_n = \theta_n - e_ne_{m_0}^{-1}\theta_{m_0}$, and
$$Y = \sum_{n \ne m_0}c_n(\vartheta_n - l_n) - c_{m_0}l_{m_0}.$$
1. For $D > \omega_{m_0}$, $H^v_D$ fixes $\theta_{m_0}$. The element $\Theta = e_{m_0}^{-1}\theta_{m_0}$ is admissible, and $Y = v - \Theta$. Also $c_\Theta = e_{m_0}^{-1}a_{m_0} \in B$, so $B_0 = B$ and $B_1 = B(\theta_{m_0})$.
2. $Y + c_{m_0}l_{m_0}$ is a design element over $B$, with the roots $\vartheta_n$ ($n \ne m_0$) of $\wp(X) = a_n - e_ne_{m_0}^{-1}a_{m_0}$. It is also a design element over $B_1$. For it over $B$ and $g = \wp$ we have $W = 0$, which is the dense case.
3. So O5 for $(B, v, \wp)$ says: if the design element $Y$ is Krasner approximable over $B(\theta_{m_0})$, then it is Krasner approximable over $B$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct, with its two repairs, which we apply: the term $n = m_0$ of $v - \Theta$ is the constant $-c_{m_0}l_{m_0}$, which lies in $B$ (one may also take $l_{m_0} = 0$), and $\Theta$ lies in $A_D$ because $H^v_D$ fixes $\theta_{m_0}$ for $D > \omega_{m_0}$.

This statement is not in Lean.

*Proof.* By Lemma 9.135.7, part 2, $\sum_ni_nc_n \in \mathbb F_p = \mathbb F_p\cdot 1$ if and only if $i \in \mathbb F_pe$, and $\wp$ has kernel $\mathbb F_p$. Part 4 of that lemma gives $T$. By part 1 some $\tau_0$ has $i(\tau_0) = e$, so $\varphi(\tau_0) = 1$ and $T \ne S$.

(1) If $\sigma \in G_B$ has $i_{m_0}(\sigma) \ne 0$, then $d_v(\sigma) = \omega_{n_0} \le \omega_{m_0}$, with $n_0$ the least index where $i(\sigma)$ is not zero. So for $D > \omega_{m_0}$ every $\sigma \in H^v_D$ fixes $\theta_{m_0}$, and $\Theta \in A_D$. For $\sigma \in T$ with $i(\sigma) = je$ we get $\sigma\Theta = \Theta + j$ and $\varphi(\sigma) = \sum_nje_nc_n = j$. So $\Theta$ is admissible. Since $\sum_ne_nc_n = 1$ converges in $B$,
$$v - \Theta = \sum_nc_n(\theta'_n - e_ne_{m_0}^{-1}\theta_{m_0}) = \sum_nc_n(\vartheta_n - l_n),$$
and the term $n = m_0$ is $-c_{m_0}l_{m_0}$, since $\vartheta_{m_0} = 0$. Finally $c_\Theta = e_{m_0}^{-1}\wp(\theta_{m_0}) = e_{m_0}^{-1}a_{m_0}$, since $\wp$ is $\mathbb F_p$-linear.

(2) The classes of $a_n - e_ne_{m_0}^{-1}a_{m_0}$ for $n \ne m_0$, together with that of $a_{m_0}$, span the same $\mathbb F_p$-space as the classes of all $a_n$. So they are independent modulo $\wp(B)$. Over $B_1$, $\wp(B_1) \cap B = \wp(B) + \mathbb F_pa_{m_0}$, so they stay independent modulo $\wp(B_1)$. The values $\nu(c_n(\vartheta_n - l_n))$ tend to $\infty$, since $\nu(c_n\theta'_n) \to \infty$ and $\omega_n \to \infty$. If $\sum_{n \ne m_0}i_nc_n = j \in \mathbb F_p^\times$, then $i = je$ by the injectivity in Lemma 9.135.7, part 2. But $i_{m_0} = 0 \ne je_{m_0}$. So $W = 0$.

(3) This is Theorem 9.135.15, part 3, with Lemma 9.135.3, part 1, for the constant $c_{m_0}l_{m_0}$. $\square$

Over $B(\theta_{m_0})$ the distances $\varepsilon_n$ can only grow, so Theorem 9.135.8 is easier to apply there. The question is whether Krasner approximability can hold over $B(\theta_{m_0})$ and fail over $B$.

### Part E. The loss of an Artin-Schreier extension

The descent of Theorem 9.135.15 asks how far an element of $B_1$ that is nearly fixed by the Galois group lies from $B_0$. This part answers that question for any Artin-Schreier extension of a complete field of rank one.

Setting of Part E. Let $E$ be a complete subfield of $\mathbb{M}$, let $\Theta$ be algebraic over $E$ with $\wp(\Theta) \in E$ and $\Theta \notin E$, put $A = E(\Theta)$, and let $\tau \in \operatorname{Gal}(A/E)$ have $\tau\Theta = \Theta + 1$. Put $\ell = -\operatorname{dist}(\Theta, E)$, the *loss* of $A/E$. The fields $E$ and $A$ are henselian, so every $E$-automorphism is an isometry. For $e \in E$, $\tau(\Theta - e) - (\Theta - e) = 1$, so $\nu(\Theta - e) \le 0$. Hence $0 \le \ell \le -\nu(\Theta)$. For a polynomial $f$ we write $f^{[j]}$ for its $j$-th Hasse derivative, so $f(X + h) = \sum_jf^{[j]}(X)h^j$.

**Lemma 9.135.17 (the root lemma).** In the Setting of Part E, every $\rho$ separable algebraic over $E$ of degree $n < p$ satisfies $\nu(\Theta - \rho) \le -\ell$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct, including the defect case.

This statement is not in Lean.

*Proof.* Let $f$ be the minimal polynomial of $\rho$ over $E$. Since $[A : E] = p$ and $n < p$ are coprime, $[A(\rho) : E] = pn$, so $f$ is irreducible over $A$. Its roots $\rho_1, \dots, \rho_n$ are conjugate over $A$. The automorphisms over $A$ fix $\Theta$ and are isometries, so $\nu(\Theta - \rho_i) = \nu(\Theta - \rho)$ for all $i$. The mean $\bar\rho = n^{-1}\sum_i\rho_i$ lies in $E$, since $n$ is a unit. And $\nu(\Theta - \bar\rho) \ge \min_i\nu(\Theta - \rho_i) = \nu(\Theta - \rho)$. So $\nu(\Theta - \rho) \le \nu(\Theta - \bar\rho) \le -\ell$. $\square$

**Lemma 9.135.18 (the loss lemma).** In the Setting of Part E:

1. Let $f \in E[X]$ be nonzero of degree $d \le p - 1$. Then $\nu(f^{[j]}(\Theta)) \ge \nu(f(\Theta)) + j\ell$ for $0 \le j \le d$.
2. For every $x \in A$, $\operatorname{dist}(x, E) \ge \nu(\tau x - x) - \ell$. Equality holds for $x = \Theta$.
3. (two levels) Let $E \subseteq E'$ with $E'$ complete and $\Theta \notin E'$, and put $\ell' = -\operatorname{dist}(\Theta, E')$, so $\ell' \le \ell$. Let $x \in A$ and $y' \in E'$ with $\nu(x - y') \ge \lambda$. Then $\operatorname{dist}(x, E) \ge \lambda - (p - 1)(\ell - \ell')$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct, including the defect case, with its repair, which we apply: part 2 is attained, and the factor $p - 1$ in part 3 is attained for $p = 2$ but is not shown to be needed for $p \ge 3$ (Example 9.135.20).

This statement is not in Lean.

*Proof.* (1) An irreducible factor of $f$ has degree $< p$, so it is separable, and every root $\rho_i$ of $f$ is separable of degree $< p$ over $E$. Write $f = c\prod_{i=1}^d(X - \rho_i)$. Then $f(\Theta + h) = c\prod_i(\Theta - \rho_i + h)$, so $f^{[j]}(\Theta) = c\,e_{d-j}(\Theta - \rho_1, \dots, \Theta - \rho_d)$, where $e_{d-j}$ is the elementary symmetric function. Each monomial of $e_{d-j}$ is the full product $\prod_i(\Theta - \rho_i)$ with $j$ factors removed. Each removed factor has value $\le -\ell$ by Lemma 9.135.17. So each monomial has value $\ge \nu(\prod_i(\Theta - \rho_i)) + j\ell$.

(2) Write $x = R(\Theta)$ with $R \in E[X]$ of degree $d \le p - 1$. If $d = 0$, then $x \in E$ and there is nothing to prove. Put $(\Delta R)(X) = R(X + 1) - R(X)$ and $\delta = \nu(\tau x - x) = \nu((\Delta R)(\Theta))$.

On polynomials of degree $< p$, the derivative is
$$R' = \sum_{k=1}^{p-1}\frac{(-1)^{k+1}}{k}\Delta^kR.$$
Over $\mathbb Q$, the shift by $1$ is $e^{d/dX}$, so $d/dX = \log(1 + \Delta)$. On polynomials of degree $< p$ the series stops at $k = p - 1$, its coefficients are $p$-integral, and $\Delta$ preserves $\mathbb Z[X]$. So the identity holds on $X^j$ for $j < p$ in $\mathbb Z_{(p)}[X]$, and it reduces mod $p$. Both sides are $E$-linear in $R$.

Next, $(\Delta^kR)(\Theta) = \sum_{i=0}^{k-1}(-1)^{k-1-i}\binom{k-1}{i}(\Delta R)(\Theta + i)$, and $(\Delta R)(\Theta + i) = \tau^i((\Delta R)(\Theta))$ has value $\delta$. So $\nu(R'(\Theta)) \ge \delta$. Since $1 \le d < p$, $R'$ is nonzero of degree $\le p - 2$. For $1 \le j \le d$ we have $jR^{[j]} = (R')^{[j-1]}$ (Exercise 4), and $j$ is a unit. Part 1 for $f = R'$ gives $\nu(R^{[j]}(\Theta)) \ge \delta + (j - 1)\ell$.

Let $\eta > 0$, and pick $e \in E$ with $\nu(\Theta - e) \ge -\ell - \eta$. Taylor's formula gives $x - R(e) = -\sum_{j=1}^dR^{[j]}(\Theta)(e - \Theta)^j$. Each term has value at least $\delta + (j - 1)\ell - j(\ell + \eta) \ge \delta - \ell - (p - 1)\eta$. Since $R(e) \in E$, $\operatorname{dist}(x, E) \ge \delta - \ell - (p - 1)\eta$ for every $\eta > 0$. For $x = \Theta$ we have $\delta = 0$ and $\operatorname{dist}(\Theta, E) = -\ell$.

(3) Write $x = R(\Theta)$ with $R \in E[X]$ of degree $\le p - 1$. If $R$ is constant there is nothing to prove. Otherwise $f = R - y'$ is a nonconstant polynomial over $E'$ of degree $< p$ with $f(\Theta) = x - y'$. The Setting of Part E holds for $E'$ and $\Theta$. Part 1 over $E'$ gives $\nu(R^{[j]}(\Theta)) = \nu(f^{[j]}(\Theta)) \ge \lambda + j\ell'$ for $j \ge 1$. With $e \in E$ and $\nu(\Theta - e) \ge -\ell - \eta$, the Taylor terms of $x - R(e)$ have value at least $\lambda + j\ell' - j(\ell + \eta) \ge \lambda - (p - 1)(\ell - \ell') - (p - 1)\eta$. $\square$

No step of this proof uses that $A/E$ is defectless. So the lemma holds in the defect case.

**Proposition 9.135.19 (the loss and the defect).** In the Setting of Part E, let $x \in A$ and $\delta = \nu(\tau x - x)$.

1. $\operatorname{dist}(x, E) \le \delta$. So $\delta - \ell \le \operatorname{dist}(x, E) \le \delta$.
2. If $\ell = 0$, then $\operatorname{dist}(x, E) = \delta$.
3. If $E$ is perfect, then $\ell = 0$.

Status: a result of this project from the referee report on the cp3ac research notes, which proves it.

This statement is not in Lean.

*Proof.* (1) For $e \in E$, $\tau x - x = \tau(x - e) - (x - e)$, and $\tau$ is an isometry. So $\delta \ge \nu(x - e)$. The lower bound is Lemma 9.135.18, part 2.

(2) This follows from part 1.

(3) Suppose $\ell > 0$. Since $-p\ell < -\ell$, there is $e \in E$ with $\gamma = \nu(\Theta - e) \in (-p\ell, -\ell]$. Put $\Theta' = \Theta - e$ and $c' = \wp(\Theta') \in E$. Since $\gamma < 0$, $\nu(c') = p\gamma$. As $E$ is perfect, $c'^{1/p} \in E$, of value $\gamma$. Now $\wp(\Theta' - c'^{1/p}) = c' - (c' - c'^{1/p}) = c'^{1/p}$, which has negative value $\gamma$. So $\nu(\Theta' - c'^{1/p}) = \gamma/p > -\ell$. This contradicts $\operatorname{dist}(\Theta, E) = -\ell$. $\square$

So a positive loss needs an imperfect $E$. It occurs for ramified extensions and for defect extensions with dependent defect. On R_bi the relevant fields are imperfect. Indeed, let $B$ be a complete field with $K_0 \subseteq B \subseteq \hat F$, for example $B = L_u$ with $u \in F$. By Lemma 9.1.2, part 2, $F$ is immediate over $K_0$, so $B$ has value group $\Gamma$. If a finite separable extension $E$ of $B$ were perfect, then $x_1^{1/p}$ would lie in $E$. It is purely inseparable over $B$ and separable over $B$, so it would lie in $B$. But it has value $\nu(x_1)/p \notin \Gamma$. So every finite separable extension of $B$ is imperfect, and the levels $E_D$ of Part F over such a base can have positive loss.

**Example 9.135.20 (the two-level loss in a ramified model).** Let $E = \mathbb F_p((t))$ and $E' = \mathbb F_p((t^{1/p}))$, with the $t$-adic valuation. Let $m \ge 1$ be prime to $p$, and let $\wp(\Theta) = t^{-m}$. Put $c = t^{-m/p} \in E'$ and $\Theta' = \Theta - c$.

1. $\ell = m/p$, and for $x = \sum_{k=0}^{p-1}r_k\Theta^k$ with $r_k \in E$, $\operatorname{dist}(x, E) = \min_{k \ge 1, r_k \ne 0}(\nu(r_k) - km/p)$.
2. $\wp(\Theta') = c$, $\Theta \notin E'$, and $\ell' = m/p^2$.
3. For every $x \in A$, $\operatorname{dist}(x, E') \le \operatorname{dist}(x, E) + \ell - \ell'$.
4. For $x = \Theta^{p-1}$ equality holds in part 3, and $\operatorname{dist}(x, E') - \operatorname{dist}(x, E) = \ell - \ell' = m(p - 1)/p^2$.

So in this model the two-level loss is at most $\ell - \ell'$, which is the fraction $1/(p - 1)$ of the bound $(p - 1)(\ell - \ell')$ of Lemma 9.135.18, part 3. The factor $p - 1$ is attained for $p = 2$, where it is $1$. For $p \ge 3$ this model does not need it.

Status: a result of this project from the referee report on the cp3ac research notes, which proves it. The report replaces the claim of the research notes that the factor $p - 1$ cannot be improved, which is false for $p \ge 3$.

This statement is not in Lean.

*Proof.* (1) $\Theta$ is a root of $\wp(Y) = t^{-m}$ of negative value, so $\nu(\Theta) = -m/p$. The values $-km/p$ for $0 \le k \le p - 1$ are distinct modulo $\mathbb Z$, since $p \nmid m$. So $1, \Theta, \dots, \Theta^{p-1}$ is a valuation basis of $A$ over $E$, and $\nu(\sum_kr_k\Theta^k) = \min_k(\nu(r_k) - km/p)$. Subtracting $e \in E$ changes only $r_0$, which gives the formula, with the minimum attained at $e = r_0$. For $x = \Theta$ it gives $\ell = m/p$.

(2) $\wp(\Theta - c) = t^{-m} - (c^p - c) = c$. The field $E'$ has value group $p^{-1}\mathbb Z$, and $\nu(c) = -m/p$. An element $\wp(b)$ with $b \in E'$ has value $\ge 0$ or value $p\nu(b) \in \mathbb Z$. So $c \notin \wp(E')$, and $\Theta \notin E'$. As in part 1, over $E'$, $1, \Theta', \dots, \Theta'^{p-1}$ is a valuation basis with $\nu(\Theta') = -m/p^2$, and $\operatorname{dist}(y, E') = \min_{j \ge 1}(\nu(y_j) - jm/p^2)$ for $y = \sum_jy_j\Theta'^j$. So $\ell' = m/p^2$.

(3) Write $x = \sum_kr_k(\Theta' + c)^k = \sum_jy_j\Theta'^j$. The coefficient of $\Theta'$ is $y_1 = \sum_{k \ge 1}kr_kc^{k-1}$. For $1 \le k \le p - 1$ and $r_k \ne 0$, the term $kr_kc^{k-1}$ has value $\nu(r_k) - (k - 1)m/p$, and these values are distinct modulo $\mathbb Z$. So $\nu(y_1) = \min_{k \ge 1}(\nu(r_k) - km/p) + m/p = \operatorname{dist}(x, E) + \ell$. Hence $\operatorname{dist}(x, E') \le \nu(y_1) - m/p^2 = \operatorname{dist}(x, E) + \ell - \ell'$.

(4) Here $\operatorname{dist}(x, E) = -(p - 1)m/p$. The coefficient of $\Theta'^j$ in $(\Theta' + c)^{p-1}$ is $\binom{p-1}{j}c^{p-1-j}$, with $\binom{p-1}{j} \equiv (-1)^j \bmod p$. So $\operatorname{dist}(x, E') = \min_{j \ge 1}(-(p - 1 - j)m/p - jm/p^2)$. The expression increases with $j$, so the minimum is at $j = 1$. It equals $-(p - 1)m/p + (p - 1)m/p^2$. $\square$

### Part F. O5 with a margin

We return to the Setting of Part D, with an admissible $\Theta \in A_{D_0}$. For $D \ge D_0$, the extension $A_D/E_D$ is in the Setting of Part E, with $\tau$ the restriction of $\tau_0$. Put
$$\ell_D = -\operatorname{dist}(\Theta, E_D), \qquad K_\Theta = -\nu(\Theta).$$
By Part E, $0 \le \ell_D \le K_\Theta$. Since $E_D$ grows with $D$, $\ell_D$ is nonincreasing. For large $D$ it does not depend on the choice of $\Theta$ (Exercise 5).

**Theorem 9.135.21 (O5-AS with a margin).** In the Setting of Part D:

1. If for unboundedly many $D \ge D_0$ some $a \in M^v_D$ has $\nu(v - a) > D + \ell_D$, then $w = \wp(v)$ is Krasner approximable over $B$.
2. If $v$ is $s$-Krasner over $B$ with $s > 0$, then $w$ is $s'$-Krasner over $B$ for every $s' < s$.
3. If $w$ is weak over $B$, then $v$ is not uniformly Krasner, and there is $D'$ such that $\nu(v - a) \le D + \ell_D$ for every $D \ge D'$ and every $a \in M^v_D$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) Let $a$ be such an element at level $D$. Put $x = a - \Theta \in A_D$ and $\lambda = \nu(Y - x) = \nu(v - a) > D + \ell_D$. Since $\hat\tau_0$ fixes $Y$, $\tau_0x - x = \hat\tau_0(x - Y) - (x - Y)$ has value $\ge \lambda$. Lemma 9.135.18, part 2, over $E = E_D$ gives $\operatorname{dist}(x, E_D) \ge \lambda - \ell_D > D$. Pick $z \in E_D$ with $\nu(x - z) > D$. Then $\nu(Y - z) > D$, and Proposition 9.135.14, part 1, gives $b \in M^w_D$ with $\nu(w - b) > D$. Corollary 9.105.3, part 1, applies.

(2) Suppose that $w$ is not $s'$-Krasner. By Lemma 9.135.2 and Proposition 9.135.14, part 1, there is $D'$ such that for all $D \ge D'$ no $z \in E_D$ has $\nu(Y - z) > D + s'$. By Lemma 9.135.2 and Proposition 9.135.14, part 3, there are unboundedly many levels $D$ with some $x \in A_D$ and $\nu(Y - x) > D + s$. Choose such levels $D_{(1)} < D_{(2)} < \cdots$ with $D_{(1)} \ge \max(D', D_0)$, elements $x_i \in A_{D_{(i)}}$ with $\lambda_i = \nu(Y - x_i) > D_{(i)} + s$, and $D_{(i+1)} > \lambda_i + K_\Theta + 1$. The $\lambda_i$ are finite, since $Y$ is transcendental over $B$.

Step a. As in part 1, $\operatorname{dist}(x_{i+1}, E_{D_{(i+1)}}) \ge \lambda_{i+1} - \ell_{D_{(i+1)}} \ge \lambda_{i+1} - K_\Theta$. Pick $y' \in E_{D_{(i+1)}}$ with $\nu(x_{i+1} - y') > \lambda_{i+1} - K_\Theta - 1/2$. Then $\nu(Y - y') > \lambda_{i+1} - K_\Theta - 1/2 > D_{(i+1)} - K_\Theta - 1/2 > \lambda_i$, so $\nu(x_i - y') \ge \lambda_i$.

Step b. Lemma 9.135.18, part 3, with $E = E_{D_{(i)}}$, $E' = E_{D_{(i+1)}}$ and $x = x_i \in A_{D_{(i)}} = E_{D_{(i)}}(\Theta)$, gives $\operatorname{dist}(x_i, E_{D_{(i)}}) \ge \lambda_i - (p - 1)(\ell_{D_{(i)}} - \ell_{D_{(i+1)}})$.

Step c. For $\eta > 0$ pick $z \in E_{D_{(i)}}$ with $\nu(x_i - z) \ge \operatorname{dist}(x_i, E_{D_{(i)}}) - \eta$. Then $\nu(Y - z) \ge \min(\lambda_i, \operatorname{dist}(x_i, E_{D_{(i)}}) - \eta)$. Since $\lambda_i > D_{(i)} + s'$, the failure at $D_{(i)}$ forces $\operatorname{dist}(x_i, E_{D_{(i)}}) - \eta \le D_{(i)} + s'$. Letting $\eta \to 0$ and using Step b, $(p - 1)(\ell_{D_{(i)}} - \ell_{D_{(i+1)}}) \ge \lambda_i - D_{(i)} - s' > s - s'$.

Summing over $i = 1, \dots, k$ gives $(p - 1)K_\Theta \ge (p - 1)(\ell_{D_{(1)}} - \ell_{D_{(k+1)}}) > k(s - s')$. This fails for large $k$.

(3) This is the contrapositive of parts 1 and 2. Part 1 uses a single level at a time, so its contrapositive holds at all large levels. $\square$

The proof of part 2 works with any finite constant in place of $p - 1$. Part 1 has the following consequence.

**Corollary 9.135.22 (zero loss gives O5-AS).** In the Setting of Part D, if $\ell_{D'} = 0$ for some $D' \ge D_0$ and $v$ is Krasner approximable over $B$, then $w = \wp(v)$ is Krasner approximable over $B$. So O5-AS can fail for $(B, v)$ only if $\ell_D > 0$ for every $D \ge D_0$. By Proposition 9.135.19, part 3, this needs every $E_D$ to be imperfect.

Status: a result of this project from the referee report on the cp3ac research notes, which proves it.

This statement is not in Lean.

*Proof.* $\ell_D$ is nonincreasing and nonnegative, so $\ell_D = 0$ for $D \ge D'$. Lemma 9.135.2 with $s = 0$ gives, for unboundedly many $D$, some $a \in M^v_D$ with $\nu(v - a) > D = D + \ell_D$. Theorem 9.135.21, part 1, applies. $\square$

**Theorem 9.135.23 (additive O5 in the uniform case).** In the Setting of Part C, let $v$ be $s$-Krasner over $B$ with $s > 0$.

1. Under (HB), $g(v)$ is $s'$-Krasner over $B$ for every $s' < s$.
2. If $[B(V) : B]$ is prime to $p$, then $g(v)$ is Krasner approximable over $B$. This holds in particular when $\deg g = p$, since then $\operatorname{Gal}(B(V)/B)$ embeds in $\mathbb F_p^\times$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) Theorem 9.135.11, part 5, with Theorem 9.135.21, part 2, at each step. If $W = 0$, there are no steps and $u = v$.

(2) $B' = B(V)$ is the splitting field of the separable polynomial $g$, so $B'/B$ is finite and Galois. By Lemma 9.135.4, part 1, $v$ is $s$-Krasner over $B'$. Over $B'$ the kernel $V$ lies in the base, so (HB) holds, and part 1 makes $g(v)$ Krasner approximable over $B'$. Lemma 9.135.4, part 3, makes $g(v)$ Krasner approximable over $B$. If $\deg g = p$, then $g = e_1(X^p - aX)$ and $V = \mathbb F_pr_0$ with $r_0^{p-1} = a$. Each $\sigma$ has $\sigma(r_0) = \chi(\sigma)r_0$ with $\chi(\sigma) \in \mathbb F_p^\times$, and $\chi$ is an injective homomorphism on $\operatorname{Gal}(B(r_0)/B)$ (Exercise 8). $\square$

Part 2 gives Krasner approximability and not $s'$-Krasner, because Lemma 9.135.4, part 3, is not uniform.

**Corollary 9.135.24 (the quadratic move at every ratio, in the uniform case).** Take the hypotheses of Proposition 9.125.31: $p = 2$, data $(x, t_1, t_2)$ of T5-R with $\delta(F) = 2$, $e, f, c \in K_0^\times$, $h = eX^2 + fX$, $u = ct_2 + h(t_1)$ and $\rho = f/e$. If $t_1$ is $s$-Krasner over $L_u$ with $s > 0$, then $t_2$ is $s'$-Krasner over $L_u$ for every $s' < s$. This holds at every ratio $\rho$, also when $\rho \in \varphi(G_L)$. Then $u$ is a Krasner direction of $F$, and both $t_1$ and $t_2$ are Krasner approximable over $L_u$. The converse, that $t_2$ Krasner approximable over $L_u$ makes $t_1$ Krasner approximable over $L_u$, is Lemma 9.125.2.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct, with its repair of the wording, which we apply: what is proved is that a uniformly Krasner $t_1$ makes $t_2$ $s'$-Krasner at every ratio, and the converse direction is Lemma 9.125.2. The sentence on the Krasner direction has the status of Proposition 9.125.31.

This statement is not in Lean.

*Proof.* $B = L_u$ is complete, and $t_1$ is transcendental over it (Proposition 9.125.31, proof of part 2). The polynomial $h = e(X^2 + \rho X)$ has kernel $\{0, \rho\} \subseteq K_0 \subseteq L_u$, so (HB) holds, and Theorem 9.135.23, part 1, makes $h(t_1)$ $s'$-Krasner over $L_u$. Then $t_2 = (u - h(t_1))/c$ with $u \in L_u$ and $c \in K_0^\times$, and Lemma 9.135.3, part 1, applies. The direction is Proposition 9.125.31, part 1. For the converse, $t_2 = (u - h(t_1))/c$ is a polynomial in $t_1$ over $L_u$ with derivative $f/c \ne 0$, since $h' = f$ in characteristic $2$. $\square$

This answers the exceptional ratios of item 4 of "What stays open" in Section 9.125 in the uniform case only. The same argument applies to the Artin-Schreier pencils of Proposition 9.130.21, which are item 2 of "What stays open" in Section 9.130. There $p = 2$, the base is $L_s$, and $X^2 + aX$ has kernel $\{0, a\} \subseteq K_0 \subseteq L_s$. So if $t_1$ is uniformly Krasner over $L_s$, then $G = t_1^2 + at_1$ is Krasner approximable over $L_s$, and so is $w = \beta(t_2)$ by Theorem 9.130.18, part 0. This adds nothing to the direction question there, since by Proposition 9.130.21, part 1, $s$ is already a direction when $t_1$ is Krasner approximable over $L_s$. Corollary 9.135.24 does not contradict Proposition 9.125.31, part 3. At an exceptional ratio $K_0(t_2, u)$ is not dense in $F$, so $t_2$ is still not a witness for $u$, even when it is Krasner approximable over $L_u$.

**Remark 9.135.25 (the witness $t_1$ in (KD-AS)).** Let $s_a = t_1^p - at_1 + \beta(t_2)$ be as in Theorem 9.125.19, let $B = L_{s_a}$, and let $t_1$ be transcendental and $s$-Krasner over $B$ with $s > 0$. Then $g_a(t_1) = t_1^p - at_1$ is Krasner approximable over $B$ by Theorem 9.135.23, part 2, since $\deg g_a = p$. So $\beta(t_2) = s_a - g_a(t_1)$ is Krasner approximable over $B$, by Lemma 9.101.12 for the map $X \mapsto s_a - X$. The element $t_2$ is transcendental over $B$, since otherwise $\beta(t_2)$, then $g_a(t_1)$, then $t_1$ would be algebraic over $B$. Since $\beta' \ne 0$, Lemma 9.125.2 makes $t_2$ Krasner approximable over $B$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

Corollary 9.130.8, part 2, already settles the non-additive $\beta$ in the dense case. Remark 9.135.25 adds the attained case of the step $t_1 \mapsto g_a(t_1)$, but only for a uniformly Krasner $t_1$. The step $t_2 \mapsto \beta(t_2)$ in the attained case is O5 for a non-additive polynomial, and it stays open.

The uniform case is not everything. The next example is Krasner approximable but not uniformly so, and Theorem 9.135.21, part 1, still applies to it.

**Example 9.135.26 (a marginal element with a margin).** Let $B = \operatorname{clos}(K_0)$. Its value group $\Gamma$ has rank $m \ge 2$ and is dense in $\mathbb R$, and each coset of $p\Gamma$ in $\Gamma$ is dense. Choose $\omega_n \in \Gamma$ strictly increasing to $\infty$ with gaps $\delta_n = \omega_{n+1} - \omega_n \to 0$, for instance $\omega_n \in \Gamma \cap (\sqrt n, \sqrt n + 1/n^2)$ for $n \ge 2$. Choose $\zeta_n \in \Gamma \setminus p\Gamma$, positive, strictly decreasing to $0$, with $\zeta_n + \zeta_{n+1} < p\delta_n$ for all $n$. Let $a_n = 1/m_n$ with $m_n$ a monomial in $x$ of value $\zeta_n$, let $\theta_n$ be a root of $\wp(X) = a_n$, let $c_n$ be a monomial of value $\omega_n$, and put $v = \sum_nc_n\theta_n$.

1. These data satisfy the Setting of designs with $l_n = 0$. We have $\nu(\theta_n) = -\zeta_n/p$, and $\nu(c_n\theta_n) = \omega_n - \zeta_n/p$ increases strictly to $\infty$. So $v \in C_B$, and $v$ is transcendental over $B$.
2. For $D \in (\omega_N, \omega_{N+1}]$, $M^v_D = B_N = B(\theta_1, \dots, \theta_N)$.
3. $v$ is Krasner approximable over $B$.
4. $v$ is not $s$-Krasner for any $s > 0$.
5. Put $\rho = \sum_nc_n$, $g = X^p - \rho^{p-1}X$ and $y = v/\rho$, so $g(v) = \rho^p\wp(y)$. Then the pair $(y, \wp(y))$ satisfies the Setting of Part D, $\Theta = \theta_1$ is admissible, and $\ell_D \le \zeta_N/p$ when $D + \omega_1 \in (\omega_N, \omega_{N+1}]$. Theorem 9.135.21, part 1, applies, so $g(v)$ is Krasner approximable over $B$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct, with its repair of the reason in part 1, which we apply: $\omega_n - \zeta_n/p$ increases strictly because $\omega_n$ increases and $\zeta_n$ decreases.

This statement is not in Lean.

*Proof.* The choice of $\zeta_n$ is possible: take $\zeta_n$ in $(\nu(x_1) + p\Gamma) \cap (0, \min(\zeta_{n-1}, p\delta_{n-1}/2, p\delta_n/2, 1/n))$. For $n \ge 2$, $\sqrt{n + 1} - \sqrt n > 1/n^2$, so the $\omega_n$ increase, and the gaps tend to $0$.

(1) A nonzero $\mathbb F_p$-combination of the $a_n$ has value $-\zeta_{n_0}$ for the least $n_0$ in its support, since the $\zeta_n$ are distinct and decrease. That value is not in $p\Gamma$, while each element of $\wp(B)$ of negative value has its value in $p\Gamma$. So (D1) holds. $\nu(\theta_n) = \nu(a_n)/p$. The values $\omega_n - \zeta_n/p$ increase strictly, since $\omega_n$ increases and $\zeta_n$ decreases, and they tend to $\infty$. Transcendence is Lemma 9.135.7, part 3.

(2) This is Lemma 9.135.7, part 5.

(3) The tail $\sum_{n > N}c_n\theta_n$ has value $\omega_{N+1} - \zeta_{N+1}/p$, since the values of its terms increase strictly. So $\alpha_N = \sum_{n \le N}c_n\theta_n$ lies in $M^v_D$ and has $\nu(v - \alpha_N) \ge D$ for $D \in (\omega_N, \omega_{N+1} - \zeta_{N+1}/p]$. This interval is not empty, since $\zeta_{N+1} < p\delta_N$. Corollary 9.105.3, part 1, applies.

(4) Let $\sigma$ have $i(\sigma)$ equal to $1$ at $N + 1$ and $0$ elsewhere. It fixes $B_N$ and has $d_v(\sigma) = \omega_{N+1}$. By Corollary 9.105.3, part 2, $\operatorname{dist}(v, B_N) \le \omega_{N+1}$. Let $D \in (\omega_N, \omega_{N+1}]$ and $a \in M^v_D = B_N$ with $\nu(v - a) > D + s$. Then $\omega_N + s < D + s < \omega_{N+1}$, so $s < \delta_N$. Since $\delta_N \to 0$, this happens only for finitely many $N$. Lemma 9.135.2 excludes $s$-Krasner.

(5) By Lemma 9.135.7, part 2, $\sum_ni_nc_n \in \mathbb F_p\rho$ exactly when $i$ is constant. Also $\hat\sigma y - y = \varphi(\sigma)/\rho$. So $\operatorname{Stab}(\wp(y)) = \{\sigma : i(\sigma)$ constant$\}$, and Lemma 9.135.7, part 1, gives $\tau_0$ with $i(\tau_0) = (1, 1, \dots)$. So the stabilizers of $\wp(y)$ and of $y$ differ. For $\sigma$ in the first with $i(\sigma) = (j, j, \dots)$, $\sigma\theta_1 = \theta_1 + j = \theta_1 + (\hat\sigma y - y)$. Also $d_y = d_v - \omega_1$, so $H^y_D = H^v_{D+\omega_1}$, and $A_D = M^y_D = B_N$ when $D + \omega_1 \in (\omega_N, \omega_{N+1}]$. For $N \ge 1$ this contains $\theta_1$, so $\theta_1$ is admissible. The differences $\theta_1 - \theta_n$ for $n \le N$ are fixed by the stabilizer of $\wp(y)$, and they lie in $A_D$, so they lie in $E_D$. So $\operatorname{dist}(\theta_1, E_D) \ge \nu(\theta_n) = -\zeta_n/p$ for each $n \le N$, and $\ell_D \le \zeta_N/p$. Now take $D = \omega_N + \eta' - \omega_1$ with small $\eta' > 0$, and $a = \alpha_N/\rho \in A_D$. Then $\nu(y - a) - D = \delta_N - \zeta_{N+1}/p - \eta'$. This exceeds $\zeta_N/p \ge \ell_D$ for small $\eta'$, since $\zeta_N + \zeta_{N+1} < p\delta_N$. As $N$ grows, $D$ is unbounded. Theorem 9.135.21, part 1, makes $\wp(y)$ Krasner approximable, and Lemma 9.135.3, part 1, gives $g(v) = \rho^p\wp(y)$. $\square$

Example 9.135.26 is again a design element, so it is not a new instance of O5. Theorem 9.135.8 applies with $J_0 = \{N\}$, where $\varepsilon_n = -\zeta_n/p$. Condition (M1) reads $\delta_N > \zeta_{N+1}/p$, and (M2) reads $\delta_N > \zeta_N/p$. Both follow from $\zeta_N + \zeta_{N+1} < p\delta_N$. The role of the example is to show that Theorem 9.135.21, part 1, reaches beyond the uniform case. If instead $\rho = c_1$, then $\Theta = \theta_1$, $Y = \sum_{n \ge 2}(c_n/c_1)\theta_n$ and $B_0 = B$, and $Y$ is a design element of the same shape over $B$ with $W = 0$. Then $Y$ is Krasner approximable over $B$ by the argument of part 3, and O5 holds there by Theorem 9.135.15, part 2, whatever the values of $\ell_D$. So the margin of Theorem 9.135.21, part 1, is a sufficient condition, and O5-AS can hold without it.

The residual case of O5-AS is now precise. The element $v$ is Krasner approximable over $B$ but not uniformly, and for all large $D$ every $a \in M^v_D$ has $\nu(v - a) \le D + \ell_D$. In the form of Theorem 9.135.15, $Y$ is Krasner approximable over $B_1$ only with margins that the loss $\ell_D$ can absorb. By Corollary 9.135.22 this needs $\ell_D > 0$ at every level. We know no example where O5 fails, and no proof in this case.

### Part G. The Artin-Schreier pencils of one $\beta$

We fix $\beta \in K_0[Y]$ of degree $q$ prime to $p$, with $q \ge 2$, as in Theorem 9.125.19. For $a \in K_0$ put
$$s_a = t_1^p - at_1 + \beta(t_2), \qquad G_a = t_1^p - at_1, \qquad w = \beta(t_2), \qquad E' = K_0(t_1, w).$$
For $a \ne 0$ this is the pencil of Theorem 9.125.19 and Part D of Section 9.130. The field $E'$ does not depend on $a$. A de Jonquières move $(a, b) \mapsto (a, b')$ of Definition 9.114.21 is *linear* if $b' = \mu b + \lambda a + c$ with $\lambda, \mu \in K_0^\times$ and $c \in K_0$. The move $(G, w) \mapsto (G, G + w)$ of Theorem 9.130.20 is linear.

**Lemma 9.135.27 (the symmetric form of a linear move).** Let $a, b \in \mathbb{M}$ be algebraically independent over $K_0$. Let $u = \lambda a + \mu b + c$ with $\lambda, \mu \in K_0^\times$ and $c \in K_0$, and assume that $a$ is transcendental over $L_u$. Then $b$ is transcendental over $L_u$, and $a$ is Krasner approximable over $L_u$ if and only if $b$ is.

Status: a result of this project from the cp3ab research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* $b = (u - c - \lambda a)/\mu$ is an affine function of $a$ with coefficients in $K_0(u) \subseteq L_u$ and leading coefficient $-\lambda/\mu \ne 0$. So $b$ is transcendental over $L_u$, and Lemma 9.101.12 with $B = L_u$ applies to the map $X \mapsto (u - c - \lambda X)/\mu$. $\square$

So the linear case of Question 9.114.24 at a bi-weak pair $(a, b)$ asks about the pencil $K_0(u)$ alone: is $a$, or equivalently $b$, weak over $L_u$?

**Proposition 9.135.28 (the Artin-Schreier pencils of one $\beta$ form a linear system).** Let $a, a' \in K_0^\times$ with $a \ne a'$.

1. $s_a - s_{a'} = (a' - a)t_1$. So $K_0(s_a, s_{a'}) = K_0(s_a, t_1) = E'$.
2. For $\lambda, \mu \in K_0$ with $\lambda + \mu \ne 0$, $\lambda s_a + \mu s_{a'} = (\lambda + \mu)s_{a''}$ with $a'' = (\lambda a + \mu a')/(\lambda + \mu)$. For $\lambda + \mu = 0$, $\lambda s_a + \mu s_{a'} = \lambda(a' - a)t_1$.
3. Let $t_1$ be transcendental over $L_{s_a}$. Then $s_{a'}$ is transcendental over $L_{s_a}$, and $t_1$ is Krasner approximable over $L_{s_a}$ if and only if $s_{a'}$ is.
4. For $a \in K_0^\times$ put $\kappa(a) = \mathrm K$ if $t_1$ is Krasner approximable over $L_{s_a}$, and $\kappa(a) = \mathrm W$ otherwise. Assume that $t_1$ is transcendental over every $L_{s_a}$. Then the pair $(s_a, s_{a'})$ of $E'$ is bi-weak if and only if $\kappa(a) = \kappa(a') = \mathrm W$. A linear move of $(s_a, s_{a'})$ asks for $\kappa(a'')$ with $a'' \in K_0$, where $a'' = 0$ is possible and then asks for the pencil $s_0$, or, when $\lambda + \mu = 0$, for $s_a$ (equivalently $w$) over $L_{t_1}$. On R_bi the latter is weak, since $s_a$ is weak over $L_{t_1}$ there (Theorem 9.125.19, part 4).

Status: a result of this project from the cp3ab research notes, checked by the referee report on them, which found parts 1 to 3 and the first sentence of part 4 correct, with its repair of the last sentence of part 4, which we apply: $a'' = 0$ is possible, since $a's_a - as_{a'} = (a' - a)s_0$, and the case $\lambda + \mu = 0$ asks about $s_a$ over $L_{t_1}$.

This statement is not in Lean.

*Proof.* (1) Subtract. So $t_1 \in K_0(s_a, s_{a'})$, and $w = s_a - G_a(t_1)$ is in it too. Conversely $s_a, s_{a'} \in E'$. (2) Direct computation. (3) $s_{a'} = s_a + (a - a')t_1$ is affine in $t_1$ with coefficients in $K_0(s_a) \subseteq L_{s_a}$. Apply Lemma 9.101.12 with $B = L_{s_a}$.

(4) The two orders of $(s_a, s_{a'})$ are "$s_{a'}$ over $L_{s_a}$" and "$s_a$ over $L_{s_{a'}}$". By part 3 they are decided by $\kappa(a)$ and $\kappa(a')$. A linear move gives $(s_a, b')$ with $b' = \mu s_{a'} + \lambda s_a + c$. The order "$b'$ over $L_{s_a}$" is again $\kappa(a)$, by Lemma 9.101.12. For the order "$s_a$ over $L_{b'}$" there are two cases. If $\lambda + \mu \ne 0$, then $b' = (\lambda + \mu)s_{a''} + c$, so $L_{b'} = L_{s_{a''}}$. Here $a'' \ne a$, since $\mu \ne 0$, and $s_a = s_{a''} + (a'' - a)t_1$, so the question is whether $t_1$ is Krasner approximable over $L_{s_{a''}}$. For $a'' \ne 0$ this is $\kappa(a'')$. For $\lambda = a'$ and $\mu = -a$ we get $a'' = 0$, and $a's_a - as_{a'} = (a' - a)s_0$. If $\lambda + \mu = 0$, then $b' = \lambda(a' - a)t_1 + c$ and $L_{b'} = L_{t_1}$. Since $s_a = G_a(t_1) + w$ with $G_a(t_1) \in L_{t_1}$, Lemma 9.101.12 makes "$s_a$ over $L_{t_1}$" equivalent to "$w$ over $L_{t_1}$". As $\beta' \ne 0$, Lemma 9.125.2 shows that $w$ Krasner approximable over $L_{t_1}$ forces $t_2$ Krasner approximable over $L_{t_1}$. $\square$

Consequences. Let $F$ lie in R_bi, and let $E'$ be dense in $F$. By Theorem 9.130.18, part 2, $\kappa(a) = \mathrm K$ if and only if $s_a$ is a Krasner direction of $F$. So "every Artin-Schreier pencil of fixed $\beta$ has kind W" is the statement that $\kappa \equiv \mathrm W$ on $K_0^\times$. By part 4 it is the statement that every pair $(s_a, s_{a'})$ of $E'$ is bi-weak. This reformulates (KD-AS) of Question 9.125.21 for fixed $\beta$. It does not decide it.

The new pencil $s_0 = t_1^p + \beta(t_2)$ is of a different nature. The field $F$ is purely inseparable of degree $p$ over $K_0(s_0, t_2) = K_0(t_1^p, t_2)$, so $(s_0, t_2)$ is not a generating pair, and Theorem 9.125.19 does not cover $s_0$. We put $\kappa(0) = \mathrm K$ if $t_1$ is Krasner approximable over $L_{s_0}$, and $\kappa(0) = \mathrm W$ otherwise.

**Proposition 9.135.29 (the pencil $s_0$).** Let $B = L_{s_0}$, and assume that $t_1$ is transcendental over $B$.

1. $t_2$ is transcendental over $B$.
2. If $\kappa(0) = \mathrm K$, then $t_1^p$, $\beta(t_2)$ and $t_2$ are Krasner approximable over $B$.
3. If $t_1$ is $s$-Krasner over $B$, then $t_1^p$ and $\beta(t_2)$ are $ps$-Krasner over $B$.

Status: a result of this project from the cp3ac research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

*Proof.* (1) If $t_2$ were algebraic over $B$, then so would be $t_1^p = s_0 - \beta(t_2)$, and so would $t_1$. (2) Lemma 9.135.3, part 2, makes $t_1^p$ Krasner approximable. Then $\beta(t_2) = s_0 - t_1^p$ is Krasner approximable by Lemma 9.135.3, part 1, and $t_2$ is by Lemma 9.125.2, since $\beta' \ne 0$. (3) Lemma 9.135.3, parts 2 and 1. $\square$

So $\kappa(0) = \mathrm K$ would give the second Krasner approximable element $t_2$ over $L_{s_0}$. The converse needs two things that are open. The first is O5 for the non-additive $\beta$. The second is Frobenius descent: if $t^p$ is Krasner approximable over a complete $B$, is $t$? The same descent would decide whether $s_0$ is weak over $L$ on R_bi. Indeed $s_0 - \beta(t_2) = t_1^p$ with $\beta(t_2) \in L$, so $s_0$ is Krasner approximable over $L$ exactly when $t_1^p$ is, and $t_1$ is weak over $L$ on R_bi. We give an analysis, not a theorem, of why Frobenius descent is not formal. The base $B$ is not perfect. A captured root $a$ of $t^p$ has $a^{1/p}$ purely inseparable over $M^t_D$, and separable approximations of $a^{1/p}$ have conjugate distance at least their distance to $a^{1/p}$, unless $a$ is already close to $(M^t_D)^p$.

### What stays open

1. O5-AS in the marginal case. Let $B$ be complete, and let $v \in C_B$ be transcendental and Krasner approximable over $B$, with $\operatorname{Stab}(\wp(v)) \ne \operatorname{Stab}(v)$, $v$ not uniformly Krasner, and $\nu(v - a) \le D + \ell_D$ for all large $D$ and all $a \in M^v_D$. Is $\wp(v)$ Krasner approximable over $B$? Equivalently (Theorem 9.135.15), does Krasner approximability of $Y$ descend from $B_1 = B_0(\Theta)$ to $B_0$ in this regime? For designs (Corollary 9.135.16): if the dense design element $Y$ is Krasner approximable over $B(\theta_{m_0})$, is it Krasner approximable over $B$? This case can occur only when $\ell_D > 0$ at every level (Corollary 9.135.22).
2. The loss in the dependent-defect case. Is $\lim_D\ell_D = 0$ whenever the levels $E_D$ have defect extensions $A_D/E_D$, for instance over the bases of R_bi? A positive loss needs imperfect $E_D$ (Proposition 9.135.19, part 3), and the bases of R_bi have only imperfect finite separable extensions. If $\ell_D$ tends to $0$ fast enough compared with the margins of $v$, item 1 follows from Theorem 9.135.21, part 1. No dependent-defect model has been computed.
3. Additive O5 without (HB) when $p$ divides $[B(V) : B]$. Here $\varphi(T) \not\subseteq B$, Theorem 9.135.11 does not apply, and Lemma 9.135.4, part 3, does not descend from $B(V)$. This includes additive $h$ of degree $p^r$ over $L_u$ in item 4 of "What stays open" in Section 9.125, outside the uniform case with kernel in $L_u$.
4. Non-additive O5 in the attained case. For non-additive $g$ with $g' \ne 0$, in particular the $\beta$ of (KD-AS), and $\operatorname{Stab}(g(v)) \ne \operatorname{Stab}(v)$: is $g(v)$ Krasner approximable over $B$ when $v$ is? The dense case is Corollary 9.130.8, part 2. In the attained case not even the uniform case is known, since the cocycle $\varphi$ is then not a homomorphism.
5. Uniform prime-to-$p$ descent. If $B'/B$ is Galois of degree prime to $p$ and $t$ is $s$-Krasner over $B'$, is $t$ $s'$-Krasner over $B$ for some $s' > 0$? Theorem 9.135.23, part 2, stops at Krasner approximability for this reason.
6. Uniform Krasner approximability on R_bi. At a Krasner direction $u$ of a field near R_bi, is $t_1$ uniformly Krasner over $L_u$? A positive answer would put Corollary 9.135.24 and Remark 9.135.25 into force. The Krasner approximable elements that we can control, the design elements of Corollary 9.135.9 with infinitely many large gaps, are uniformly Krasner. Example 9.135.26 shows that marginal ones exist in general.
7. $\kappa(0)$. Is $t_1$ Krasner approximable over $L_{s_0}$ for $s_0 = t_1^p + \beta(t_2)$? Proposition 9.135.29 gives one direction of the link with $t_2$. A subquestion is Frobenius descent: for $B$ complete and not perfect, does Krasner approximability of $t^p$ over $B$ imply that of $t$? A positive answer would also make $s_0$ weak over $L$ on R_bi.
8. Whether the factor $p - 1$ in Lemma 9.135.18, part 3, is needed for $p \ge 3$. In the ramified model of Example 9.135.20 the factor $1$ suffices. Nothing here depends on it.
9. The Artin-Schreier pencils that are not generic, item 2 of "What stays open" in Section 9.130, outside the uniform case. The paragraph after Corollary 9.135.24 handles only a uniformly Krasner $t_1$.
10. (KD-AS), Question 9.125.21, item 2 of "What stays open" in Section 9.125 and item 1 in Section 9.130.
11. O2, the converse of Theorem 9.125.11 (item 3 of "What stays open" in Section 9.125, item 4 in Section 9.130). It is needed to know whether (KD) is also necessary for M.
12. The independence of $\tau_x(F)$ from the value basis $x$, at least on R_bi. Section 9.66 expects, but does not prove, that $\tau_x(F)$ does not depend on $x$. This is needed before a counterexample to R-CP3 on R_bi could be said to leave M2$_m$ of Definition 9.113.1 untouched. This section makes no claim about M2$_m$.
13. (KD) at a single field: does every field of R_bi have a Krasner direction (item 1 of "What stays open" in Section 9.125)? The special case of a pencil $K_0(u)$ of kind K with $u$ near $t_2$, reached by Lemma 9.114.28, is open.
14. Items 5 to 8 of "What stays open" in Section 9.130: pencils of kind W only, a transfer between maximal pencils, a decreasing invariant along $E_n$, and type PP. This section does not touch them.
15. An explicit field of R_bi, or the emptiness of R_bi beyond the self-similar family and the bases of Corollary 9.123.4, part 3 (item 6 of "What stays open" in Section 9.125, items 1 and 2 in Section 9.123).
16. R-CP3 itself: every field of R_bi has property M. Items 1 to 4 together would settle O5 for polynomials, which is the converse transfer that (KD-AS) needs to move the question onto the witness $w = \beta(t_2)$. A positive answer to item 13 settles R-CP3, relative to Lemma 9.100.5 (Theorem 9.125.11). In Lean, none of the results of this section is formalized, and Lemma 9.100.5 is the named hypothesis `LemmaQFChoices`.

### Exercises

1. Show that a $0$-Krasner element is the same as a Krasner approximable element, and that an $s$-Krasner element is $s'$-Krasner for $0 \le s' < s$. *Hint:* a gap greater than $s$ is greater than $s'$, and a captured root has a positive gap.
2. Let $p = 2$ and let $W$ have the basis $r_1, r_2$. Show that $P_1 = X^2 - r_1X$, $\rho_2 = r_2^2 - r_1r_2$, and that $P_2 = P_1^2 - \rho_2P_1$ vanishes at $r_1 + r_2$. *Hint:* $P_1$ is additive with kernel $\{0, r_1\}$, so $P_1(r_1 + r_2) = P_1(r_2) = \rho_2$.
3. Let $p = 3$. Check the formula $R' = \Delta R - \Delta^2R/2$ of the proof of Lemma 9.135.18 on $R = X^2$. *Hint:* $\Delta X^2 = 2X + 1$ and $\Delta^2X^2 = 2$, so the right side is $2X + 1 - 1 = 2X$.
4. Show that $j\binom{d}{j} = d\binom{d-1}{j-1}$, and deduce that $jR^{[j]} = (R')^{[j-1]}$ for every polynomial $R$ and every $j \ge 1$. *Hint:* both sides of the identity equal $d!/((j - 1)!(d - j)!)$. Apply it to $R = X^d$.
5. In Part F, let $\Theta$ and $\Theta'$ be admissible, in $A_{D_0}$ and $A_{D'_0}$. Show that $\operatorname{dist}(\Theta, E_D) = \operatorname{dist}(\Theta', E_D)$ for $D \ge \max(D_0, D'_0)$. *Hint:* $\Theta' - \Theta$ is fixed by $T$ and lies in $A_D$, so it lies in $E_D$. Use Lemma 9.105.32, part 1.
6. In Example 9.135.10, put $\alpha_0 = \rho\theta_1$, the formula for $\alpha_N$ at $N = 0$. Show that $\tau\alpha_0 = \alpha_0 + \varphi(\tau)$ for every $\tau \in T$, and that $g(\alpha_0) = \rho^pa_1 \in B$ for $g = X^p - \rho^{p-1}X$. *Hint:* for $\tau \in T$, $i(\tau) = (j, j, \dots)$ and $\varphi(\tau) = j\rho$.
7. Let $p$ be odd, $E = \mathbb F_p((t))$ and $\wp(\Theta) = t^{-1}$. Show that $\ell = 1/p$, $\operatorname{dist}(\Theta^2, E) = -2/p$ and $\nu(\tau\Theta^2 - \Theta^2) = -1/p$. So Lemma 9.135.18, part 2, is an equality at $x = \Theta^2$. *Hint:* use the valuation basis of Example 9.135.20 with $m = 1$, and $\tau\Theta^2 - \Theta^2 = 2\Theta + 1$.
8. Let $g = X^p - aX$ with $a \in B^\times$, and let $r_0 \ne 0$ be a root. Show that $B(V) = B(r_0)$, and that $\sigma \mapsto \sigma(r_0)/r_0$ is an injective homomorphism from $\operatorname{Gal}(B(V)/B)$ into $\mathbb F_p^\times$. Conclude that $[B(V) : B]$ divides $p - 1$. *Hint:* $V = \mathbb F_pr_0$, and $\sigma(r_0)$ is a nonzero root.
9. Check that $a's_a - as_{a'} = (a' - a)s_0$ for $a, a' \in K_0^\times$. *Hint:* the terms in $t_1$ cancel.

### What this section does not prove

1. It does not prove R-CP3, Target T5 or $\mathrm{Res}(p, 4)$ (Conjecture 2.2.2). It does not decide whether R_bi is empty, or whether M holds on R_bi.
2. It does not prove O5 in general. It leaves open the marginal case of O5-AS, additive O5 without (HB) when $p$ divides $[B(V) : B]$, and non-additive O5 in the attained case.
3. It does not decide $\kappa(0)$ or Frobenius descent.
4. It does not decide (KD), (KD-AS), O2, Question 9.114.24 or Question 9.125.21.
5. It does not show that the factor $p - 1$ of Lemma 9.135.18, part 3, is needed for $p \ge 3$. Example 9.135.20 shows that one model does not need it.
6. It does not prove that $\tau_x(F)$ is independent of $x$, and it makes no claim about M2$_m$.
7. It does not show that any field of R_bi has a uniformly Krasner $t_1$ over any $L_u$, or a level with $\ell_D = 0$.
8. It does not edit Sections 9.125 or 9.130.
9. It does not formalize any statement in Lean.

### The next step

The uniform case of O5 is settled for additive polynomials with kernel in the base and for additive polynomials of degree $p$. So what is left is the marginal case, and there the loss $\ell_D$ is the only obstruction. A bound on $\ell_D$ for the levels of a Krasner approximable $v$ would decide it. Over a perfect level the loss is $0$, so the question is about defect Artin-Schreier extensions of imperfect complete fields with dependent defect. The natural test is a design element whose levels have dependent defect, where the distance of $\theta_{m_0}$ to the levels $E_D$ can be computed. A proof that $\ell_D \to 0$ fast enough would settle O5-AS. An example where the loss absorbs every margin would be the first candidate for a failure of O5.

### Status

- All the numbered results of this section are new in this handbook. They are results of this project from the cp3ab and cp3ac research notes, checked by the referee reports on them. The reports found no false theorem. We state only the results that the reports list as safe for the handbook, and the three facts and the corollary that the referee report on the cp3ac research notes adds (Proposition 9.135.19, Example 9.135.20 and Corollary 9.135.22).
- The repairs of the referee report on the cp3ab research notes, which we apply: the Setting of designs states that $\omega_n \to \infty$ (Lemma 9.135.7, part 0); the last sentence of Proposition 9.135.28, part 4, says that a linear move can lead to $a'' = 0$ and to the pencil $s_0$, and, when $\lambda + \mu = 0$, to $s_a$ over $L_{t_1}$; the questions $\kappa(0)$ and the independence of $\tau_x$ from $x$ are on the open list.
- The repairs of the referee report on the cp3ac research notes, which we apply: Theorem 9.135.11, part 5, has the sentence on the stabilizers of $y_j$ and $\wp(y_j)$; Corollary 9.135.16 has the constant $-c_{m_0}l_{m_0}$ and the reason why $H^v_D$ fixes $\theta_{m_0}$; Lemma 9.135.18 claims that part 2 is attained and that the factor $p - 1$ of part 3 is attained for $p = 2$ only, and no longer claims that $p - 1$ is needed for $p \ge 3$; Corollary 9.135.24 says that a uniform $t_1$ gives $t_2$ $s'$-Krasner at every ratio and that the converse is Lemma 9.125.2; Example 9.135.26, part 1, gives the right reason; the open list has the items that the report adds.
- Dropped. From the cp3ab research notes we do not state the results on all-W fields, on Kaplansky transport and on the self-similar bases, the assembly of Section 9.119 at the ratio $a$, and the remarks on scope. They are outside the subject of this section, and some of them need the repairs of their referee report on M2$_m$. We do not state the analysis of the cp3ac research notes on pencils near $t_2$ and on R_bi, which is not a theorem. The question of $\tau_x$ appears only as an open item. The false sharpness claim for the factor $p - 1$ when $p \ge 3$ is dropped.
- Theorem 9.135.23 answers item 4 of "What stays open" in Section 9.125, and item 3 in Section 9.130, in the uniform case for additive polynomials with kernel in the base or of degree $p$. Corollary 9.135.24 answers the exceptional ratios of Section 9.125 in the uniform case.
- Relativity. The last sentences of Corollary 9.135.24 have the status of Proposition 9.125.31. The consequences after Proposition 9.135.28 use Theorem 9.130.18. (KD-AS) as a route to R-CP3 is relative to Lemma 9.100.5, through Theorem 9.125.11. Every other result of this section has no relative input.
- The research notes check the identities of Lemma 9.135.18, the loss lemma in ramified models, the flag of Theorem 9.135.11 and the bookkeeping of Theorem 9.135.8 by computation, and the referee reports repeat these checks independently, including one defect model with $\ell = 0$ and the inequalities of Example 9.135.26. No proof depends on these computations.
- No proof uses [KT18, Lemma 2.4], (LOC), (LOC*), (TERM), (PURE), the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean. Lemma 9.100.5 is the named hypothesis `LemmaQFChoices` in Lean.
- No outside expert has read this section.

### Notes and references

The attained case of O5 is a problem of equivariant approximation. A captured root of $v$ must be corrected so that the stabilizer $T$ of $g(v)$ moves it in the same way as it moves $v$. For design elements the correction can be written down, and its cost is the depth of the Artin-Schreier generators used, which is what the margin (M2) pays for. For general $v$ and $g = \wp$, the correction is additive Hilbert 90 in the level extension $A_D/E_D$, and its cost is the loss $\ell_D$. The loss lemma bounds that cost with Hasse derivatives and the identity $d/dX = \log(1 + \Delta)$ on polynomials of degree less than $p$. The loss is zero over perfect fields and for independent defect. It can be positive only for ramified extensions and for dependent defect, which needs an imperfect base. This is the situation on R_bi.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: a finite extension of a complete field of rank one is complete, and a complete field of rank one is henselian, so the valuation has one extension to each algebraic extension and automorphisms are isometries, in the Galois setting, Lemma 9.135.4 and Part E; Hensel's lemma, in Lemma 9.135.6.

Cross-references: Section 2.2 (Conjecture 2.2.2), Section 9.1 (Lemma 9.1.2), Section 9.8 (the big field $\mathbb{M}$), Section 9.66 (the dependence of $\tau_x$ on $x$), Section 9.86 (Remark 9.86.16), Section 9.100 (Lemma 9.100.5), Section 9.101 (Lemma 9.101.12), Section 9.105 (the Galois setting, Lemma 9.105.2, Corollary 9.105.3, Lemma 9.105.32, Definition 9.105.30 and Theorem 9.105.33), Section 9.113 (Definition 9.113.1), Section 9.114 (Definition 9.114.21, Question 9.114.24 and Lemma 9.114.28), Section 9.119 (Proposition 9.119.21), Section 9.123 (Corollary 9.123.4), Section 9.125 (Lemma 9.125.2, Theorem 9.125.11, Theorem 9.125.19, Question 9.125.21, Proposition 9.125.31 and its open list), Section 9.130 (Lemmas 9.130.2 and 9.130.4, Theorem 9.130.7, Corollary 9.130.8, Theorem 9.130.18, Theorem 9.130.20, Proposition 9.130.21 and its open list).
