---
title: "Beyond the first jump"
nodes: [SG00000010]
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Beyond the first jump

Section 6.8 computed the distances of the step $(E', w)$ over the base $E' = k(u, v, t)$ up to the first jump: $\lambda'_0 = \dots = \lambda'_{J-1} = a_J < \lambda'_J$ (Theorem 6.8.7). Its method stops at the level $J$. There the point $a_J$ enters the group $G_J$, an element of $M_J$ removes it, and the next accumulation points can lie in the groups $G_j$ too (Remark 6.8.13, part 3). So Section 6.8 left open the exact value of $\lambda'_J$, the letters after the level $J - 1$ (Problem 6.8.14), and the question of Gap 4 of the plan of target G6: can a level of letter $\mathrm{H}$ follow a level of letter $\mathrm{D}$ (Problem 6.8.16)?

This section goes past the first jump. It has four general tools. The first two say how the levels fit together: the Taylor isometry $\Phi_m$ restricts to $\Phi_i$ on $M_i$ (Lemma 6.9.4), and the least accumulation point of the support of $Y + \Phi_i(z_0)$ is the distance $\lambda'_i$ when it lies outside $G_i$ (Lemma 6.9.5, the level principle). The third tool is a list of the series $x^e\xi_m$ that occur, with the levels at which an element of $M_i$ removes them and the correction that each removal leaves (Lemma 6.9.6). The fourth tool is a self-similarity: the correction of a level of letter $\mathrm{D}$ contains a copy of $Y$, scaled by a power of $p$ (Lemma 6.9.7). Together they give a rule for runs of equal distances (Proposition 6.9.8).

With these tools Theorem 6.9.9 computes $\lambda'_J = \min(P_J, A_{J+1})$ for all data outside one resonant case, with the letter $\mathrm{D}$ at the level $J$, and it treats the resonant case up to a finite comparison. Theorem 6.9.10 computes the levels $J + 1$ to $2J$ under two explicit inequalities (C1) and (C2): the distance there is $\Pi_J$, and the word continues with $\mathrm{H}^{J-1}\mathrm{D}$. So Example 6.8.11 has a word that begins with $\mathrm{H}\,\mathrm{D}\,\mathrm{D}\,\mathrm{H}\,\mathrm{D}$, and the case $J = 3$, $p = 2$ of Remark 6.8.12 has a word that begins with $\mathrm{H}\,\mathrm{H}\,\mathrm{D}\,\mathrm{D}\,\mathrm{H}\,\mathrm{H}\,\mathrm{D}$. A new example with $J = 1$ has a step of degree $p$, with the letter $\mathrm{D}$ at the level $0$ and the letter $\mathrm{H}$ at the level $1$ (Example 6.9.13). So, at finite levels, the letter $\mathrm{H}$ can follow the letter $\mathrm{D}$ (Theorem 6.9.14). This answers Problem 6.8.16 and Gap 4 of the plan at finite levels. The variant at the top of the tower, the letter $\mathrm{H}$ at infinity after the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$, stays open (Problem 6.7.13).

### Setting

We keep the Setting of Section 6.8: $k = \bar{\mathbb{F}}_p$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $\alpha = \sqrt3$, $H_i = k((x^{p^{-i}\Gamma}))$, admissible data (Definition 6.6.1) with no condition on $g_1$ and $g_2$, the series $\eta$, $\xi_j$, $\eta_j$, $\zeta$, $\psi$, $t$, $\tau = t - \eta$, the fields $E' = L(t)$ and $F = E'(w)$ with $w = \eta^p$, the element $q$, and

$$Y = \tau^p - \eta_1^p - x^{pg_1}\tau = \sum_{l \ge 1}Q_l + Y_5, \qquad Q_l = \eta_{l+1}^p - x^{pg_1}\eta_l.$$

We use the blocks, the numbers $A_l$, $B_l$, $J$, $a_J$, $N_J$, $\theta_J$ and the cases A and B of Definition 6.8.3, the fields $L_i$ and $M_i = L_i(\eta^{1/p^i})$, the maps $\sigma_i$ and $\Phi_i : M_i \to E'_i$, and the groups $G_i = p^{-i}\Gamma + \mathbb{Z}\alpha/p^i$ of Section 6.8, with Lemmas 6.8.1 and 6.8.4 to 6.8.6. The levels, distances, letters and degrees of the step $(E', w)$ of $(F, \nu)$ are $E'_i$, $\lambda'_i$, $\ell'_i$ and $d'_i$. Recall that $\tau = \sum_{j \ge 1}\eta_j + \zeta + \psi$, since $\eta_0 = \eta$.

A *Laurent polynomial* is a finite sum of terms $c\,x^e$. Its support is finite, so it has no accumulation point, and adding it to a series does not change the accumulation points of the support (Lemma 6.6.3, parts 1 and 5). A Laurent polynomial with exponents in $p^{-i}\Gamma$ lies in $L_i = k(u^{1/p^i}, v^{1/p^i})$, and $\Phi_i$ fixes it. All accumulation points below are computed up to Laurent polynomials.

**Definition 6.9.1 (the numbers of the level $J$).** Let the data be admissible, and let $J$, $a_J$ and $\theta_J$ be as in Definition 6.8.3. Put $\Delta_J = g_{J+1} - g_J$, $\theta^+_J = \max(pg_{J+1}, pg_1 + g_J)$, $\varepsilon_J = 1$ in case B and $\varepsilon_J = -1$ in case A, and

$$f_J = x^{pg_1 + g_J} - x^{pg_{J+1}} = \varepsilon_J\big(x^{\theta_J} - x^{\theta^+_J}\big),$$

$$P_J = \theta_J + \frac{g_1 + \alpha/p}{p^J}, \quad P^+_J = \theta^+_J + \frac{g_1 + \alpha/p}{p^J}, \quad R_J = \theta_J + \frac{g_2 + \alpha/p^2}{p^J}, \quad \Pi_J = \theta_J + \frac{a_J}{p^{J+1}}.$$

For $e \in \mathbb{Q}\Gamma$ and $m \ge 0$ we call $x^e\xi_m$ the *series of type $m$ at $e$*. Let $A^*_{J+1} = A_{J+1}$ if the block $J + 1$ does not cancel, and $A^*_{J+1} = +\infty$ if it cancels.

Status: a definition. It follows project note 52 of the plan of target G6, where $P^+_J$ is called $S_J$. The number $P_J$ is the accumulation point of the correction term in Remark 6.8.13, part 3. For $J = 1$, $\varepsilon_1 = -\epsilon$ with the sign $\epsilon$ of Theorem 6.6.10.

Lean: not in Lean.

### The blocks and the tail

**Lemma 6.9.2 (the blocks below $J$ and the tail of $Y$).** Let the data be admissible.

1. $(p - 1)g_J = pg_1 - g_1/p^{J-1}$, and $pg_{J+1} - (pg_1 + g_J) = p(\Delta_J - g_1/p^J)$. So case B holds if and only if $\Delta_J > g_1/p^J$.
2. Let $L' \ge 1$. Each accumulation point of $\operatorname{supp}(\sum_{l \ge L'}Q_l + Y_5)$ is one of $A_l$, $B_l$ with $l \ge L'$ and the block $l$ not cancelling, or one of $pg_\infty$, $pg_1 + g_\infty$, $p\beta$, $pg_1 + \beta$. Each of them is at least $\min(A_{L'}, B_{L'})$. The four last points are larger than $\min(A_l, B_l)$ for each $l$.

Status: proved here, given Lemmas 6.6.2, 6.6.3 and 6.8.4 and Step 1 of the proof of Theorem 6.6.10. It is equation (1.1) and Lemma 2.1 of project note 52.

Lean: not in Lean.

*Proof.* (1) The blocks $l < J$ cancel, so $g_{l+1} = g_1 + g_l/p$ for $l < J$, and $g_J = g_1(p^J - 1)/((p - 1)p^{J-1})$, as in the proof of Lemma 6.8.4, part 1. This gives the first identity. Then $pg_{J+1} - pg_1 - g_J = p(g_J + \Delta_J) - pg_1 - g_J = (p - 1)g_J + p\Delta_J - pg_1 = p\Delta_J - g_1/p^{J-1}$. Case B means $pg_1 + g_J < pg_{J+1}$.

(2) If the block $l$ cancels, $Q_l$ is one monomial (Section 6.8). The other blocks are sums of the two series $\eta_{l+1}^p$ and $-x^{pg_1}\eta_l$, with the accumulation points $A_l$ and $B_l$. As in the proof of Lemma 6.8.4, part 3, each accumulation point of the support of the sum is one of these points, or $pg_\infty$, or $pg_1 + g_\infty$, and the accumulation points of $\operatorname{supp}(Y_5)$ are $p\beta$ and $pg_1 + \beta$. By Lemma 6.8.4, part 2, $A_l$ and $B_l$ increase with $l$, $pg_\infty > A_l$ and $pg_1 + g_\infty > B_l$ for each $l$, and $p\beta$ and $pg_1 + \beta$ are larger than $pg_1 + g_\infty$. $\square$

The lemma compares the limits only with the points of their own family. A comparison across the two families is false in general.

**Remark 6.9.3 (no order between the two families).** Put $D = g_\infty - g_1$. Then $pg_\infty - (pg_1 + g_\infty) = (p - 1)D - g_1$, and by (F1) both $(p - 1)D$ and $g_1$ lie in $(\alpha, 2\alpha)$, so this number can have either sign. For example, let $p = 2$, $g_1 = 6 - 2\sqrt2 \approx 3.1716$, and $g_{j+1} - g_j \in (\alpha/2^j, 1.1\alpha/2^j)$ for $j \ge 1$, which is possible since $\Gamma$ is dense. These data are admissible, and $J = 1$. Then $D \le 1.1\alpha$, so $pg_\infty \le 2g_1 + 2.2\alpha = 12 - 4\sqrt2 + 2.2\sqrt3 \approx 10.1537$, while $B_1 = 3g_1 + \alpha/2 = 18 - 6\sqrt2 + \sqrt3/2 \approx 10.3807$. So $pg_\infty < B_1$. Project note 52 also gives admissible data with $A_3 > pg_1 + g_\infty$ and with $pg_1 + \beta < A_6$.

Status: proved here, elementary. The other two cases are computed with exact arithmetic by the script `~/n52/claims.py` of project note 52 on server1 (`python3 claims.py point1`, output `~/n52/point1.out`), and by the independent script `~/ref52/ref52.py` of its referee report 52a on server1. Every proof of Sections 6.6, 6.8 and 6.9 uses only Lemma 6.9.2. Step 4 of the proof of Theorem 6.6.10 and the proof in Remark 6.6.14 use the comparison within each family.

Lean: not in Lean.

### Four tools

The first tool says that the maps $\Phi_i$ fit together.

**Lemma 6.9.4 (restriction).** For $i \le m$, $M_i \subseteq M_m$, and $\Phi_m$ restricts to $\Phi_i$ on $M_i$.

Status: proved here, given Lemma 6.8.5.

Lean: not in Lean.

*Proof.* $L_i \subseteq L_m$ and $\eta^{1/p^i} = (\eta^{1/p^m})^{p^{m-i}} \in M_m$, so $M_i \subseteq M_m$. The maps $\Phi_m|_{M_i}$ and $\Phi_i$ are field homomorphisms that fix $L_i$, and both map $\eta^{1/p^i}$ to $t^{1/p^i}$, since $\Phi_m(\eta^{1/p^i}) = \Phi_m(\eta^{1/p^m})^{p^{m-i}} = (t^{1/p^m})^{p^{m-i}}$. The field $M_i$ is generated over $L_i$ by $\eta^{1/p^i}$, so the two maps agree. $\square$

The second tool turns the least accumulation point of one element into a distance. It is the argument of Theorem 6.8.7, part 1, for an arbitrary element of $E'_i$ in the place of $q$.

**Lemma 6.9.5 (the level principle).** Let $i \ge 0$, $z_0 \in M_i$, and $W = Y + \Phi_i(z_0)$. Then $\operatorname{supp}(W) \subseteq p^{-i}\Gamma$, and the set of the accumulation points of $\operatorname{supp}(W)$ is well ordered.

1. If $\operatorname{supp}(W)$ has no accumulation point, then $\lambda'_i = \infty$. Otherwise let $\mu$ be its least accumulation point. Then $\lambda'_i \ge \mu$.
2. If $\mu$ exists and $\mu \notin G_i$, then $\lambda'_i = \mu$, and $\nu(w - c) < \mu$ for each $c \in E'_i$. So the supremum is not attained.

Status: proved here, given Lemmas 6.6.3, 6.8.5 and 6.8.6 and the proof of Theorem 6.8.7, part 1. It is Lemma 3.2 of project note 52.

Lean: not in Lean.

*Proof.* $Y \in H$ and $\Phi_i(z_0) \in E'_i \subseteq H_i$ (Lemma 6.8.5, part 2), so $W \in H_i$. Let $\mu_1 > \mu_2 > \dots$ be accumulation points of $\operatorname{supp}(W)$. Each $\mu_k$ is a limit from below of points of the support, so there are points $s_k \in \operatorname{supp}(W)$ with $\mu_{k+1} < s_k < \mu_k$. Then $s_1 > s_2 > \dots$, which is impossible in a well ordered set. So the set of accumulation points is well ordered, and it has a least element if it is not empty.

(1) Let $b < \mu$, or let $b$ be any real number if there is no accumulation point. By Lemma 6.6.3, part 6, $\operatorname{supp}(W) \cap (-\infty, b]$ is finite. Let $\ell$ be the sum of the terms of $W$ with these exponents. Its exponents lie in $p^{-i}\Gamma$, so $\ell \in L_i$ and $\Phi_i(\ell) = \ell$. By Lemma 6.8.6, $c = q + \Phi_i(z_0 - \ell)$ lies in $E'_i$ and $w - c = -(W - \ell)$, whose value is larger than $b$. So $\lambda'_i > b$ for each such $b$.

(2) Let $z \in M_i$. Then $Y + \Phi_i(z) = W + \Phi_i(z - z_0)$. Put $\delta_i = (g_1 - \alpha + \alpha/p)/p^i$, which is positive by (F1), and fix $b$ with $\mu - \delta_i < b < \mu$. Let $\ell_b$ be minus the sum of the terms of $W$ with exponents at most $b$; it is a Laurent polynomial in $L_i$ by part 1. Put $W' = W + \ell_b$ and $z' = z - z_0 - \ell_b$. Then $Y + \Phi_i(z) = W' + \Phi_i(z')$, $\mu$ is an accumulation point of $\operatorname{supp}(W')$, and $b < \nu(W') < \mu$. If $z' = 0$, the value is $\nu(W') < \mu$. If $\nu(z') < \nu(W')$, the value is $\nu(z') < \mu$ by Lemma 6.8.5, part 1. Otherwise $\nu(z') > b$. The claim in the proof of Theorem 6.8.7, part 1, with $W'$ and $\mu$ in the place of $Y'$ and $a_J$, shows that $\mu$ is not an accumulation point of $\operatorname{supp}(\Phi_i(z'))$: in its case (a) each such point $a$ satisfies $a > \nu(z') + \delta_i > b + \delta_i > \mu$, and in its case (b) and for $k = 0$ each such point lies in $G_i$, while $\mu \notin G_i$. By Lemma 6.6.3, part 5, in $H_i$, $\mu$ is an accumulation point of $\operatorname{supp}(Y + \Phi_i(z))$, so this support has points below $\mu$, and $\nu(Y + \Phi_i(z)) < \mu$. Lemma 6.8.6 gives $\nu(w - c) < \mu$ for each $c \in E'_i$, so $\lambda'_i \le \mu$, and part 1 gives equality. $\square$

The third tool lists the series that occur. Each of them has one accumulation point, and its type decides the first level at which an element of $M_i$ can remove it.

**Lemma 6.9.6 (the series of type $m$).** Let $e \in \mathbb{Q}\Gamma$ and $m \ge 0$.

1. $\operatorname{supp}(x^e\xi_m)$ has the single accumulation point $e + \alpha/p^m$.
2. Let $e \in p^{-r}\Gamma$ for some $r$, and let $i \ge 0$. Then $e + \alpha/p^m \in G_i$ if and only if $m \le i$ and $e \in p^{-i}\Gamma$.
3. Two series $x^e\xi_m$ and $x^{e'}\xi_{m'}$ have the same accumulation point if and only if $(e, m) = (e', m')$.
4. If $m \le i$ and $e \in p^{-i}\Gamma$, then $x^e\xi_m \in M_i$ and $\Phi_i(x^e\xi_m) = x^e\xi_m + x^e\tau^{1/p^m}$.
5. For $j \ge 1$, $\eta_j^{1/p^m} = x^{g_j/p^m}\xi_{j+m} + \ell$ with a Laurent polynomial $\ell \in L_{j+m}$. The accumulation points of $\operatorname{supp}(x^e\tau^{1/p^m})$ are the points $e + (g_j + \alpha/p^j)/p^m$ of the series of type $m + j$ at $e + g_j/p^m$, for $j \ge 1$, and the points $e + g_\infty/p^m$ and $e + \beta/p^m$. All of them are at least $e + (g_1 + \alpha/p)/p^m$, with equality only for $j = 1$.

Status: proved here, given Lemmas 6.6.2, 6.6.3 and 6.8.5. It is Lemma 3.3 of project note 52.

Lean: not in Lean.

*Proof.* (1) The exponents $e + \gamma_n/p^m$ with $n \ge m$ increase to $e + \alpha/p^m$.

(2) If $m \le i$ and $e \in p^{-i}\Gamma$, then $e + \alpha/p^m = e + p^{i-m}\alpha/p^i \in G_i$. Conversely let $e + \alpha/p^m = \gamma + k\alpha/p^i$ with $\gamma \in p^{-i}\Gamma$ and $k \in \mathbb{Z}$. Then $\alpha(1/p^m - k/p^i) = \gamma - e \in \mathbb{Q}(\sqrt2)$. Since $\sqrt3 \notin \mathbb{Q}(\sqrt2)$, $k = p^{i-m}$, so $m \le i$, and $e = \gamma \in p^{-i}\Gamma$.

(3) The numbers $e$ and $e'$ lie in $\mathbb{Q}(\sqrt2)$. Compare the coefficients of $\sqrt3$: $p^{-m} = p^{-m'}$, so $m = m'$, and then $e = e'$.

(4) $x^e$ is a Laurent monomial in $u^{1/p^i}$ and $v^{1/p^i}$, so $x^e \in L_i$ and $\Phi_i(x^e) = x^e$. For $m \ge 1$, Lemma 6.8.5, part 4, gives $\xi_m \in M_i$ and $\Phi_i(\xi_m) = \xi_m + \tau^{1/p^m}$. For $m = 0$, $\xi_0 = \eta$, and $\Phi_i(\eta) = t = \eta + \tau$ by Lemma 6.8.5, part 5.

(5) $\xi_j^{1/p^m} = \sum_{n \ge j}x^{\gamma_n/p^{j+m}} = \xi_{j+m} + \sum_{j \le n < j+m}x^{\gamma_n/p^{j+m}}$, and $\gamma_n/p^{j+m} \in p^{-(j+m)}\Gamma$. Multiply by $x^{g_j/p^m}$. By (F3), each accumulation point of $\operatorname{supp}(\tau)$ lies in $\{g_j + \alpha p^{-j} : j \ge 1\} \cup \{g_\infty, \beta\}$. By (F2) the supports of the $\eta_j$ lie in ordered disjoint intervals below $g_\infty$, and those of $\zeta$ and $\psi$ lie above $g_\infty$; with Lemma 6.6.3, parts 1 and 5, each point of this set is an accumulation point. Apply $\sigma_m$ and multiply by $x^e$. By (F1), $g_j + \alpha/p^j > g_1 + \alpha/p$ for $j \ge 2$, $g_\infty > g_2$ and $\beta > g_\infty$. $\square$

So, at the level $i$, a series $c\,x^e\xi_m$ of $W$ with $c \in k^\times$, $m \le i$ and $e \in p^{-i}\Gamma$ can be *removed*: replace $z_0$ by $z_0 - c\,x^e\xi_m$. This removes the series and adds the correction $-c\,x^e\tau^{1/p^m}$. By part 5, the accumulation points of the correction are at least $e + \alpha/p^m + (g_1 - \alpha + \alpha/p)/p^m$, so they lie strictly above the removed point. Two series of the same type at the same $e$ merge, and their coefficients add in $k$. A series with $m > i$, or with $e \notin p^{-i}\Gamma$, cannot be removed at the level $i$: its point lies outside $G_i$ by part 2, and Lemma 6.9.5, part 2, applies when it is the least point.

The fourth tool is an identity. It shows that the lowest part of a correction is a scaled copy of $Y$.

**Lemma 6.9.7 (self-similarity).** For $m \ge 0$,

$$\tau^{1/p^m} - \eta_1^{1/p^m} - x^{g_1/p^m}\tau^{1/p^{m+1}} = Y^{1/p^{m+1}}.$$

Let $i \ge m + 1$, and let $f$ be a finite sum of terms $c\,x^e$ with $c \in k$ and $e \in p^{-i}\Gamma$. Then $fx^{g_1/p^m}\xi_{m+1} \in M_i$, and

$$f\tau^{1/p^m} + \Phi_i\big(-fx^{g_1/p^m}\xi_{m+1}\big) = fY^{1/p^{m+1}} + f\ell_m, \qquad \ell_m = x^{g_1/p^m}\sum_{1 \le n \le m}x^{\gamma_n/p^{m+1}} \in L_{m+1}.$$

Status: proved here, given Lemmas 6.8.5 and 6.9.6. It is Lemma 3.4 of project note 52.

Lean: not in Lean.

*Proof.* Apply the automorphism $\sigma_{m+1}$ to $Y = \tau^p - \eta_1^p - x^{pg_1}\tau$. This gives the identity. The exponents of $fx^{g_1/p^m}$ lie in $p^{-i}\Gamma$, since $g_1/p^m \in p^{-m}\Gamma$ and $m < i$. By Lemma 6.9.6, part 4, with the type $m + 1 \le i$, the element $fx^{g_1/p^m}\xi_{m+1}$ lies in $M_i$, and $\Phi_i(-fx^{g_1/p^m}\xi_{m+1}) = -fx^{g_1/p^m}\xi_{m+1} - fx^{g_1/p^m}\tau^{1/p^{m+1}}$. By Lemma 6.9.6, part 5, with $j = 1$, $x^{g_1/p^m}\xi_{m+1} = \eta_1^{1/p^m} - \ell_m$. Substitute and use the identity. $\square$

So, when the lowest series of a correction $f\tau^{1/p^m}$ is removed, the copy $fY^{1/p^{m+1}}$ remains. For $f = x^e$ its accumulation points are the points $e + c/p^{m+1}$, where $c$ runs through the accumulation points of $\operatorname{supp}(Y)$. By Lemma 6.8.4, part 3, the least of them is $e + a_J/p^{m+1}$, and it comes from one series: the point $a_J$ of $Y$ comes from the series $\pm x^{\theta_J}\xi_J$, up to a monomial, and $(x^{\theta_J}\xi_J)^{1/p^{m+1}}$ is the series of type $J + m + 1$ at $\theta_J/p^{m+1}$, up to a Laurent polynomial. In the copy the blocks $l < J$ cancel, as in $Y$.

The four tools give a rule for runs. If the least point of $W$ comes from a series whose type is larger than the level, the distance stays at this point until the level reaches the type.

**Proposition 6.9.8 (runs).** Let $i \ge 0$ and $z_0 \in M_i$, and let

$$W = Y + \Phi_i(z_0) = c\,x^e\xi_m + W_1,$$

with $c \in k^\times$, $m > i$, $e \in p^{-m}\Gamma$, and each accumulation point of $\operatorname{supp}(W_1)$ larger than $\mu = e + \alpha/p^m$. Then $\lambda'_j = \mu$ for $i \le j \le m - 1$, each supremum is not attained, and $\lambda'_m > \mu$. So $\ell'_{m-1} = \mathrm{D}$ with $d'_{m-1} = p$, $\ell'_j = \mathrm{H}$ for $i \le j \le m - 2$, and $d'_{m-2} = p^2$ if $m - i \ge 2$.

Status: proved here, given Lemmas 6.6.3, 6.8.1, 6.9.4, 6.9.5 and 6.9.6. It is Proposition 3.5 of project note 52, in the form of its referee report 52a, which removed a condition on the start of the run that the proof does not use.

Lean: not in Lean.

*Proof.* Let $i \le j \le m - 1$. Then $z_0 \in M_j$ and $\Phi_j(z_0) = \Phi_i(z_0)$ by Lemma 6.9.4, so $Y + \Phi_j(z_0) = W$. The point $\mu$ is the accumulation point of $\operatorname{supp}(c\,x^e\xi_m)$, and it is not one of $\operatorname{supp}(W_1)$. By Lemma 6.6.3, parts 1 and 5, $\mu$ is the least accumulation point of $\operatorname{supp}(W)$. By Lemma 6.9.6, part 2, $\mu \notin G_j$, since $m > j$. Lemma 6.9.5, part 2, gives $\lambda'_j = \mu$, not attained.

At the level $m$, put $z_1 = z_0 - c\,x^e\xi_m$. It lies in $M_m$ by Lemmas 6.9.4 and 6.9.6, part 4, and $Y + \Phi_m(z_1) = W_1 - c\,x^e\tau^{1/p^m}$. The support of $W_1$ lies in $\operatorname{supp}(W) \cup \operatorname{supp}(x^e\xi_m)$, so it is well ordered, and as in Lemma 6.9.5 the set of its accumulation points is well ordered. All its elements are larger than $\mu$, so its least element is larger than $\mu$. The accumulation points of the correction are at least $e + (g_1 + \alpha/p)/p^m > \mu$, by Lemma 6.9.6, part 5, and (F1). So the least accumulation point of $\operatorname{supp}(Y + \Phi_m(z_1))$, if there is one, is larger than $\mu$, and Lemma 6.9.5, part 1, gives $\lambda'_m > \mu$.

So $\lambda'_i = \dots = \lambda'_{m-1} < \lambda'_m$. Lemma 6.8.1 with $j = i$ and $r = m - i$ gives the letters and the degrees. $\square$

For $i = 0$, $z_0 = 0$, $\mu = a_J$ and $m = J$, the proposition gives Theorem 6.8.7, parts 1 and 3, again.

### The level J

The next theorem computes the distance at the level $J$. The element $-Q_J$ of $M_J$ removes the block $J$ and leaves the correction $f_J\tau^{1/p^J}$. The least point of the correction is $P_J$, and the least point of the rest of $Y$ is $A_{J+1}$ or larger. Both have the type $J + 1$, so Proposition 6.9.8 gives a jump at the next level.

**Theorem 6.9.9 (the level $J$).** Let the data be admissible, with no condition on $g_1$ and $g_2$.

1. $Q_J = x^{pg_{J+1}}\xi_{J+1}^p - x^{pg_1 + g_J}\xi_J \in M_J$, and for $i \ge J$, $Y + \Phi_i(-Q_J) = (Y - Q_J) + f_J\tau^{1/p^J}$.
2. $B_{J+1} > P_J$. More precisely, $B_{J+1} - P_J = \Delta_J - g_1/p^J$ in case B, and $B_{J+1} - P_J = (p - 1)(g_1/p^J - \Delta_J)$ in case A.
3. If the block $J + 1$ cancels, or if $P_J \ne A_{J+1}$, then $\lambda'_J = \min(P_J, A^*_{J+1})$, the supremum is not attained, $\lambda'_{J+1} > \lambda'_J$, and $\ell'_J = \mathrm{D}$ with $d'_J = p$.
4. (Resonance.) Let the block $J + 1$ not cancel, and let $P_J = A_{J+1}$. Then $g_1 \in p^J\Gamma$, and the two series with the point $P_J$ merge with the coefficient $\varepsilon_J + 1$. If $\varepsilon_J + 1 \ne 0$ in $k$, that is, in case B with $p$ odd, then the conclusions of part 3 hold with $\lambda'_J = P_J$. If $\varepsilon_J + 1 = 0$ in $k$, that is, in case A, or in case B with $p = 2$, let $\mu$ be the least of the numbers $B_{J+1}$, $A_{J+2}$, $R_J$ and $P^+_J$, where $A_{J+2}$ is omitted if the block $J + 2$ cancels. Assume that $\mu$ is the point of one series, or of several merged series whose coefficients have a nonzero sum. Then $\lambda'_J = \mu$, not attained. If $\mu \in \{B_{J+1}, P^+_J\}$, then $\lambda'_{J+1} > \mu$ and $\ell'_J = \mathrm{D}$ with $d'_J = p$. If $\mu \in \{A_{J+2}, R_J\}$, then $\lambda'_J = \lambda'_{J+1} = \mu < \lambda'_{J+2}$, $\ell'_J = \mathrm{H}$ with $d'_J = p^2$, and $\ell'_{J+1} = \mathrm{D}$ with $d'_{J+1} = p$.

Status: proved here, for all admissible data and each $J \ge 1$, given Lemmas 6.8.4, 6.8.5, 6.9.2, 6.9.4, 6.9.6 and Proposition 6.9.8. It is Theorem 4.1 of project note 52, with the proof of part 2 in case A as corrected by its referee report 52a. Computed checks: the script `~/n52/claims.py` of project note 52 on server1 (`python3 claims.py random`, output `~/n52/random.out`) runs the procedure of `~/n52/levels.py` on 200 random admissible data, 40 each for $p = 2$ with $J = 1, 2, 3$ and for $p = 3$ with $J = 1, 2$, given up to $g_9$, and it finds $\lambda'_J = \min(P_J, A_{J+1})$ and a jump at the level $J + 1$ in all 200 cases. None of them is resonant.

Lean: not in Lean.

*Proof.* (1) By Lemma 6.8.5, part 4, with $i = J$, the elements $\xi_J$ and $\xi_{J+1}^p$ lie in $M_J$, with $\Phi_J(\xi_J) = \xi_J + \tau^{1/p^J}$ and $\Phi_J(\xi_{J+1}^p) = \xi_{J+1}^p + \tau^{1/p^J}$. The monomials $x^{pg_{J+1}}$ and $x^{pg_1 + g_J}$ lie in $L$. So $\Phi_J(-Q_J) = -Q_J - x^{pg_{J+1}}\tau^{1/p^J} + x^{pg_1 + g_J}\tau^{1/p^J} = -Q_J + f_J\tau^{1/p^J}$. For $i > J$ use Lemma 6.9.4.

(2) Case B: $\theta_J = pg_1 + g_J$, so $B_{J+1} - P_J = g_{J+1} - g_J - g_1/p^J = \Delta_J - g_1/p^J$, which is positive by Lemma 6.9.2, part 1. Case A: $\theta_J = pg_{J+1}$, so $B_{J+1} - P_J = pg_1 + g_{J+1} - pg_{J+1} - g_1/p^J = pg_1 - (p - 1)g_{J+1} - g_1/p^J$. By Lemma 6.9.2, part 1, $(p - 1)g_{J+1} = (p - 1)g_J + (p - 1)\Delta_J = pg_1 - g_1/p^{J-1} + (p - 1)\Delta_J$. So $B_{J+1} - P_J = g_1/p^{J-1} - g_1/p^J - (p - 1)\Delta_J = (p - 1)(g_1/p^J - \Delta_J)$, which is positive by Lemma 6.9.2, part 1.

(3) Put $W_J = Y + \Phi_J(-Q_J) = (Y - Q_J) + f_J\tau^{1/p^J}$. We list the accumulation points of its support. In $Y - Q_J$ the blocks $l < J$ are monomials and the block $J$ is gone. By Lemma 6.9.2, part 2, with $L' = J + 1$, the other points are at least $\min(A_{J+1}, B_{J+1})$, and if the block $J + 1$ does not cancel, $A_{J+1}$ comes from one series: $\eta_{J+2}^p = x^{pg_{J+2}}\xi_{J+2}^p$, and $\xi_{J+2}^p = \xi_{J+1} - x^{\gamma_{J+1}/p^{J+1}}$, so up to a monomial this is the series of type $J + 1$ at $pg_{J+2}$. If the block $J + 1$ cancels, $Q_{J+1}$ is a monomial, and by Lemma 6.9.2, part 2, with $L' = J + 2$, the points of $Y - Q_J$ are at least $\min(A_{J+2}, B_{J+2})$, which is larger than $B_{J+1}$ by Lemma 6.8.4, part 2. In $f_J\tau^{1/p^J} = \varepsilon_Jx^{\theta_J}\tau^{1/p^J} - \varepsilon_Jx^{\theta^+_J}\tau^{1/p^J}$, Lemma 6.9.6, part 5, shows that the least point is $P_J$, from the one series $\varepsilon_Jx^{\theta_J + g_1/p^J}\xi_{J+1}$ of type $J + 1$, and that all other points are larger, among them $P^+_J$ and all points of $x^{\theta^+_J}\tau^{1/p^J}$, since $\theta^+_J > \theta_J$. With part 2, the least accumulation point of $\operatorname{supp}(W_J)$ is $\mu = \min(P_J, A^*_{J+1})$. If $P_J \ne A_{J+1}$, or if the block $J + 1$ cancels, $\mu$ comes from one series $\pm x^e\xi_{J+1}$ with $e \in \{\theta_J + g_1/p^J, pg_{J+2}\} \subseteq p^{-J}\Gamma$, and all other points are larger. Proposition 6.9.8 with $i = J$, $z_0 = -Q_J$ and $m = J + 1$ gives part 3.

(4) $P_J = A_{J+1}$ means that the two series of type $J + 1$ at $\theta_J + g_1/p^J$ and at $pg_{J+2}$ have the same point, so $\theta_J + g_1/p^J = pg_{J+2}$ by Lemma 6.9.6, part 3, and $g_1/p^J = pg_{J+2} - \theta_J \in \Gamma$. The coefficient of the series in $f_J\tau^{1/p^J}$ is $\varepsilon_J$, and the coefficient in $Y - Q_J$ is $1$, from $\eta_{J+2}^p$. If $\varepsilon_J + 1 \ne 0$ in $k$, the proof of part 3 applies to the merged series. Let $\varepsilon_J + 1 = 0$ in $k$. Then the merged series is a Laurent polynomial. The remaining points of $W_J$ are $B_{J+1}$ and $P^+_J$, of type $J + 1$, the point $R_J$ of the series of type $J + 2$ at $\theta_J + g_2/p^J$ in $x^{\theta_J}\tau^{1/p^J}$ (Lemma 6.9.6, part 5, with $j = 2$), the point $A_{J+2}$ of the series of type $J + 2$ at $pg_{J+3}$, and larger points: $B_{J+2} > B_{J+1}$, the points with $j \ge 3$ of $x^{\theta_J}\tau^{1/p^J}$, which lie above $R_J$, and the points of Lemma 6.9.2, part 2, with $L' = J + 2$. By the assumption, $\mu$ is the least accumulation point of $\operatorname{supp}(W_J)$, and it comes from a series with a nonzero coefficient. If its type is $J + 1$, Proposition 6.9.8 with $i = J$ and $m = J + 1$ gives the claim. If its type is $J + 2$, its $e$ is $\theta_J + g_2/p^J$ or $pg_{J+3}$, both in $p^{-J}\Gamma$, and Proposition 6.9.8 with $i = J$ and $m = J + 2$ gives the claim. $\square$

For $J = 1$, that is, for the data of Theorem 6.6.10, part 3 gives $\lambda'_1 = \min(P_1, A^*_2)$. This number lies in $p^{-1}\Gamma + \alpha/p^2$, as Remark 6.6.15 and Problem 6.6.16 expect. In the resonant case with $\varepsilon_1 + 1 = 0$ and $\mu$ of type $3$, the distance $\lambda'_1$ lies in $p^{-2}\Gamma + \alpha/p^3$, outside $p^{-1}\Gamma + \alpha/p^2$, and the level $1$ has the letter $\mathrm{H}$. Example 6.9.13 gives such data.

In Example 6.8.11 and in the two cases of Remark 6.8.12, $P_J < A_{J+1}$ (Examples 6.9.11 and 6.9.12). So $\lambda'_J = P_J$ there, about $7.716506$, $9.187943$ and $7.874636$. This settles the question of Remark 6.8.13, part 3, for these data.

### The levels J + 1 to 2J

After the level $J$ the self-similarity takes over. At the level $J + 1$ the lowest series of the correction $f_J\tau^{1/p^J}$ can be removed, and by Lemma 6.9.7 it leaves the copy $f_JY^{1/p^{J+1}}$ of $Y$. The least point of the copy is $\Pi_J$, of type $2J + 1$. If the other parts of $W$ stay above $\Pi_J$, Proposition 6.9.8 gives a run of length $J$ at the levels $J + 1$ to $2J$. The next two inequalities say that the other parts stay above $\Pi_J$.

- (C1) $\Pi_J < A_{J+2}$ and $\Pi_J < B_{J+2}$.
- (C2) For each $X \in \{A_{J+1}, B_{J+1}\}$, if the block $J + 1$ does not cancel: $X + (g_1 - \alpha + \alpha/p)/p^{J+1} > \Pi_J$.

Each $X \in \{A_{J+1}, B_{J+1}\}$ differs from $\Pi_J$, since its type is $J + 1$ and the type of $\Pi_J$ is $2J + 1$ (Lemma 6.9.6, part 3). So (C2) holds when $X > \Pi_J$. If $X < \Pi_J$, the series of $X$ is removed at the level $J + 1$, and (C2) says that its correction stays above $\Pi_J$.

**Theorem 6.9.10 (the levels $J + 1$ to $2J$).** Let the data be admissible, with no condition on $g_1$ and $g_2$, and assume (C1) and (C2). Then $\lambda'_i = \Pi_J$ for $J + 1 \le i \le 2J$, each supremum is not attained, and $\lambda'_{2J+1} > \Pi_J$. If also $\lambda'_J < \Pi_J$, which holds in the case of Theorem 6.9.9, part 3, then $\ell'_i = \mathrm{H}$ for $J + 1 \le i \le 2J - 1$, $\ell'_{2J} = \mathrm{D}$ with $d'_{2J} = p$, and $d'_{2J-1} = p^2$ if $J \ge 2$. So the perfection word of $(E', w)$ continues with $\mathrm{H}^{J-1}\mathrm{D}$ at the levels $J + 1$ to $2J$.

Status: proved here, for all admissible data with (C1) and (C2), given Lemmas 6.8.1, 6.8.4, 6.9.2, 6.9.6, 6.9.7, Proposition 6.9.8 and Theorem 6.9.9. It is Theorem 5.1 of project note 52, with (C2) in the form of one inequality, as its referee report 52a showed: the earlier form "$X > \Pi_J$, or $X + (g_1 - \alpha + \alpha/p)/p^{J+1} > \Pi_J$" is equivalent to it. Computed checks: the script `~/n52/claims.py` on server1 (output `~/n52/random.out`) finds (C1) and (C2) in 87 of its 200 random data (22, 20 and 9 of 40 for $p = 2$ and $J = 1, 2, 3$; 31 and 5 of 40 for $p = 3$ and $J = 1, 2$). In all 87 the procedure of `~/n52/levels.py` gives $\lambda'_i = \Pi_J$ for $J + 1 \le i \le 2J$ and a jump at the level $2J + 1$.

Lean: not in Lean.

*Proof.* First, $P_J < \Pi_J$. We have $\Pi_J - P_J = (a_J - pg_1 - \alpha)/p^{J+1}$ and $a_J = \theta_J + \alpha/p^J$. Here $\theta_J - pg_1$ is $g_J$ or $p(g_{J+1} - g_1)$. Both are larger than $\alpha$: $g_J \ge g_1 > \alpha$, and $p(g_{J+1} - g_1) \ge p(g_2 - g_1) > \alpha$ by (F1), with equality in the first step for $J = 1$. So $a_J > pg_1 + \alpha$. In the case of Theorem 6.9.9, part 3, $\lambda'_J \le P_J < \Pi_J$.

Let $T$ be the set of the $X \in \{A_{J+1}, B_{J+1}\}$ with $X < \Pi_J$; it is empty if the block $J + 1$ cancels. For $X \in T$ let $c_Xx^{e_X}\xi_{J+1}$ be the series of $X$ in $Y$, up to a monomial: $e_X = pg_{J+2}$ and $c_X = 1$ for $X = A_{J+1}$, and $e_X = pg_1 + g_{J+1}$ and $c_X = -1$ for $X = B_{J+1}$. Put

$$z_0 = -Q_J - f_Jx^{g_1/p^J}\xi_{J+1} - \sum_{X \in T}c_Xx^{e_X}\xi_{J+1}.$$

The exponents of $f_Jx^{g_1/p^J}$ and the $e_X$ lie in $p^{-J}\Gamma$, so $z_0 \in M_{J+1}$ by Theorem 6.9.9, part 1, and Lemma 6.9.6, part 4. By Theorem 6.9.9, part 1, Lemma 6.9.7 with $m = J$ and $f = f_J$, and Lemma 6.9.6, part 4, up to a Laurent polynomial in $L_{J+1}$,

$$W = Y + \Phi_{J+1}(z_0) = \Big(Y - Q_J - \sum_{X \in T}c_Xx^{e_X}\xi_{J+1}\Big) + \varepsilon_Jx^{\theta_J}Y^{1/p^{J+1}} - \varepsilon_Jx^{\theta^+_J}Y^{1/p^{J+1}} - \sum_{X \in T}c_Xx^{e_X}\tau^{1/p^{J+1}}.$$

This is an identity also when a series of $T$ is the lowest series of $f_J\tau^{1/p^J}$: then the two terms of $z_0$ cancel, and so do their images. We list the accumulation points of $\operatorname{supp}(W)$.

- (i) The bracket. The blocks $l < J$ are monomials, and the block $J$ and the series of $T$ are gone. The points $X \in \{A_{J+1}, B_{J+1}\} \setminus T$ are larger than $\Pi_J$. By Lemma 6.9.2, part 2, with $L' = J + 2$, all other points are at least $\min(A_{J+2}, B_{J+2})$, which is larger than $\Pi_J$ by (C1).
- (ii) $\varepsilon_Jx^{\theta_J}Y^{1/p^{J+1}}$. Its points are the numbers $\theta_J + c/p^{J+1}$, where $c$ is an accumulation point of $\operatorname{supp}(Y)$. By Lemma 6.8.4, part 3, and the remark after Lemma 6.9.7, the least is $\Pi_J$, from one series $\pm x^{e^*}\xi_{2J+1}$ with $e^* = \theta_J + \theta_J/p^{J+1} \in p^{-(J+1)}\Gamma$, and the others are at least $\theta_J + N_J/p^{J+1} > \Pi_J$. Note $\Pi_J = e^* + \alpha/p^{2J+1}$.
- (iii) $\varepsilon_Jx^{\theta^+_J}Y^{1/p^{J+1}}$. Its points are at least $\theta^+_J + a_J/p^{J+1} > \Pi_J$.
- (iv) The corrections $-c_Xx^{e_X}\tau^{1/p^{J+1}}$. By Lemma 6.9.6, part 5, their points are at least $e_X + (g_1 + \alpha/p)/p^{J+1} = X + (g_1 - \alpha + \alpha/p)/p^{J+1}$, which is larger than $\Pi_J$ by (C2).

So $W = c\,x^{e^*}\xi_{2J+1} + W_1$ with $c = \pm1$, and each accumulation point of $\operatorname{supp}(W_1)$ is larger than $\Pi_J$. Proposition 6.9.8 with $i = J + 1$ and $m = 2J + 1$ gives $\lambda'_i = \Pi_J$ for $J + 1 \le i \le 2J$, not attained, and $\lambda'_{2J+1} > \Pi_J$. If $\lambda'_J < \Pi_J$, the run starts at the level $J + 1$, and Proposition 6.9.8 gives the letters and the degrees. $\square$

For $J = 1$ the theorem gives $\lambda'_2 = \Pi_1$, and $\ell'_2 = \mathrm{D}$ when $\lambda'_1 < \Pi_1$. With Theorem 6.6.10 and Theorem 6.9.9, part 3, data with $J = 1$, $P_1 \ne A_2$, (C1) and (C2) have the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}$ at the levels $0$ to $2$, and $\lambda'_j \in p^{-j}\Gamma + \alpha p^{-j-1}$ for $j \le 2$, as Problem 6.6.16 expects. The value part of the theorem also applies to the resonant data of Example 6.9.13, where $\lambda'_1 = \Pi_1$. The letter part does not apply there, and Theorem 6.9.9, part 4, gives the letters instead.

### Examples

**Example 6.9.11 (Example 6.8.11 beyond the jump).** Let $p = 2$, and let the data be those of Example 6.8.11, with any admissible continuation: $g_1 = 2$, $g_2 = 3$, $g_3 = 5 - \sqrt2$, $g_4 = 1 + 2\sqrt2$, case B, $J = 2$, $\theta_2 = 7$ and $a_2 = 7 + \sqrt3/4$. Then:

1. $\lambda'_2 = P_2 = 15/2 + \sqrt3/8 \approx 7.716506$, not attained, and $\ell'_2 = \mathrm{D}$ with $d'_2 = 2$.
2. $\lambda'_3 = \lambda'_4 = \Pi_2 = 63/8 + \sqrt3/32 \approx 7.929127 < \lambda'_5$, $\ell'_3 = \mathrm{H}$ with $d'_3 = 4$, and $\ell'_4 = \mathrm{D}$ with $d'_4 = 2$.
3. So the perfection word of $(E', w)$ begins with $\mathrm{H}\,\mathrm{D}\,\mathrm{D}\,\mathrm{H}\,\mathrm{D}$, and the levels $2$ and $3$ have the letters $\mathrm{D}$ and $\mathrm{H}$.

Status: proved here, given Theorems 6.8.7, 6.9.9 and 6.9.10. Computed: $\lambda'_5 = 127/16 + \sqrt3/64$ and $\ell'_5 = \mathrm{D}$ for every admissible continuation, so the word begins with $\mathrm{H}\,\mathrm{D}\,\mathrm{D}\,\mathrm{H}\,\mathrm{D}\,\mathrm{D}$. This is computed with exact arithmetic in $\mathbb{Q}(\sqrt2, \sqrt3)$ by two independent scripts on server1: `~/n52/levels.py` of project note 52 (`python3 levels.py cases`, output `~/n52/cases.out`), and `~/ref52/ref52.py` of its referee report 52a (output `~/ref52/ref52.out`, 43 checks, all passed), which proves $\lambda'_6 \ge 2 + 4\sqrt2 + 3\sqrt3/16 \approx 7.981614$ from the given data. The hypotheses of Theorems 6.9.9 and 6.9.10 are also checked by `~/n52/claims.py` (`python3 claims.py cases`, output `~/n52/claims-cases.out`).

Lean: not in Lean.

*Proof.* The levels $0$ and $1$ are Example 6.8.11. (1) $P_2 = 7 + (2 + \sqrt3/2)/4 = 15/2 + \sqrt3/8$. The block $3$ does not cancel, since $2g_4 = 2 + 4\sqrt2 \ne 9 - \sqrt2 = 2g_1 + g_3$, and $A_3 = 2 + 4\sqrt2 + \sqrt3/8 \approx 7.873361 > P_2$. Theorem 6.9.9, part 3, gives part 1.

(2) $\Pi_2 = 7 + a_2/8 = 63/8 + \sqrt3/32$. For (C1): $B_4 = 4 + g_4 + \sqrt3/16 = 5 + 2\sqrt2 + \sqrt3/16 \approx 7.936680$, and $A_4 = 2g_5 + \sqrt3/16 > 2(g_4 + \sqrt3/16) + \sqrt3/16 = 2 + 4\sqrt2 + 3\sqrt3/16 \approx 7.981614$, since $g_5 - g_4 > \alpha/16$. Both are larger than $\Pi_2$. For (C2): $(g_1 - \alpha + \alpha/2)/8 = (2 - \sqrt3/2)/8 \approx 0.141747$, $A_3 + 0.141747 \approx 8.015108$, and $B_3 = 4 + g_3 + \sqrt3/8 = 9 - \sqrt2 + \sqrt3/8 \approx 7.802293$, so $B_3 + 0.141747 \approx 7.944040$. Both are larger than $\Pi_2$. By part 1, $\lambda'_2 = P_2 < \Pi_2$. Theorem 6.9.10 with $J = 2$ gives part 2. Part 3 collects the letters. $\square$

**Example 6.9.12 (the cases of Remark 6.8.12).**

1. $J = 3$, $p = 2$, with $g_1 = 8 - 4\sqrt2$, $g_2 = 12 - 6\sqrt2$, $g_3 = 14 - 7\sqrt2$, $g_4 = 13 - 6\sqrt2$, case B, $\theta_3 = 30 - 15\sqrt2$. Then $\lambda'_3 = P_3 = 31 - (31/2)\sqrt2 + \sqrt3/16 \approx 9.187943$ with $\ell'_3 = \mathrm{D}$, and $\lambda'_4 = \lambda'_5 = \lambda'_6 = \Pi_3 = 255/8 - (255/16)\sqrt2 + \sqrt3/128 \approx 9.349503 < \lambda'_7$, with $\ell'_4 = \ell'_5 = \mathrm{H}$, $d'_5 = 4$, $d'_4 \in \{4, 8\}$ and $\ell'_6 = \mathrm{D}$. So the word begins with $\mathrm{H}\,\mathrm{H}\,\mathrm{D}\,\mathrm{D}\,\mathrm{H}\,\mathrm{H}\,\mathrm{D}$.
2. $J = 2$, $p = 3$, with $g_1 = 6 - 3\sqrt2$, $g_2 = 8 - 4\sqrt2$, $g_3 = 79 - 54\sqrt2$, case B, $\theta_2 = 26 - 13\sqrt2$. Then $\lambda'_2 = P_2 = 80/3 - (40/3)\sqrt2 + \sqrt3/27 \approx 7.874636$ with $\ell'_2 = \mathrm{D}$, and $\lambda'_3 = \lambda'_4 = \Pi_2 = 728/27 - (364/27)\sqrt2 + \sqrt3/243 \approx 7.904397 < \lambda'_5$, with $\ell'_3 = \mathrm{H}$, $d'_3 = 9$ and $\ell'_4 = \mathrm{D}$. So the word begins with $\mathrm{H}\,\mathrm{D}\,\mathrm{D}\,\mathrm{H}\,\mathrm{D}$.

Status: proved here, for every admissible continuation, given Theorems 6.8.7, 6.9.9 and 6.9.10. The hypotheses are checked by hand below and by `~/n52/claims.py` on server1 (output `~/n52/claims-cases.out`). Computed: in case 2, $\ell'_5 = \mathrm{D}$ for every continuation (`~/n52/cases.out` and `~/ref52/ref52.out`). In case 1, the referee script `~/ref52/ref52.py` determines the levels $4$ to $6$ from the given data alone, with the margin of about $0.0047$ below.

Lean: not in Lean.

*Proof.* The levels $0$ to $J - 1$ are Theorem 6.8.7 and Remark 6.8.12. We use $g_{j+1} - g_j > \alpha/p^j$ for the unknown $g_j$.

(1) $\delta = (g_1 - \alpha/2)/16 \approx 0.092320$. $A_4 = 2g_5 + \sqrt3/16 > 2g_4 + 3\sqrt3/16 = 26 - 12\sqrt2 + 3\sqrt3/16 \approx 9.354197$, which is larger than $P_3$, so $\lambda'_3 = P_3$ by Theorem 6.9.9, part 3, whether the block $4$ cancels or not. For (C1): $A_5 = 2g_6 + \sqrt3/32 > 26 - 12\sqrt2 + 7\sqrt3/32 \approx 9.408323$, and $B_5 = 2g_1 + g_5 + \sqrt3/32 > 29 - 14\sqrt2 + 3\sqrt3/32 \approx 9.363390$. Both are larger than $\Pi_3$, the second by about $0.0139$. For (C2): $B_4 = 29 - 14\sqrt2 + \sqrt3/16 \approx 9.309263$, so $B_4 + \delta \approx 9.401583$, and $A_4 + \delta > 9.446517$. Both are larger than $\Pi_3$. Theorem 6.9.10 with $J = 3$ gives the levels $4$ to $6$, the letters, and $d'_5 = 4$. Lemma 6.8.1 gives $d'_4 = 2^{b}$ with $2 \le b \le 3$.

(2) $\delta = (g_1 - 2\alpha/3)/27 \approx 0.022321$. $A_3 = 3g_4 + \sqrt3/27 > 3g_3 + 4\sqrt3/27 \approx 8.154003 > P_2$, so $\lambda'_2 = P_2$. For (C1): $A_4 > 3g_3 + 13\sqrt3/81 \approx 8.175386$, and $B_4 > 3g_1 + g_3 + 4\sqrt3/81 = 97 - 63\sqrt2 + 4\sqrt3/81 \approx 7.990079$. For (C2): $B_3 = 97 - 63\sqrt2 + \sqrt3/27 \approx 7.968696$ and $A_3$ are already larger than $\Pi_2$. Theorem 6.9.10 with $J = 2$ gives the claim. $\square$

The next example is new. It has $J = 1$, so its level $0$ has the letter $\mathrm{D}$ by Theorem 6.6.10, and it is resonant.

**Example 6.9.13 (a step of degree $p$ followed by the letter $\mathrm{H}$).** Let $p = 2$, and let the data be admissible with

$$g_1 = 8\sqrt2 - 8, \quad g_2 = 8\sqrt2 - 7, \quad g_3 = 10\sqrt2 - 9, \quad g_4 = 11\sqrt2 - 10,$$

and any admissible continuation. Then:

1. The data are admissible so far: $g_1 \approx 3.313708 \in (\sqrt3, 2\sqrt3)$, and the steps $g_2 - g_1 = 1$, $g_3 - g_2 = 2\sqrt2 - 2 \approx 0.828427$ and $g_4 - g_3 = \sqrt2 - 1 \approx 0.414214$ lie in $(\sqrt3/2^j, 2\sqrt3/2^j)$ for $j = 1, 2, 3$.
2. $(p + 1)g_1 = 24\sqrt2 - 24 \ne 16\sqrt2 - 14 = pg_2$, so $J = 1$. Also $A_1 = 16\sqrt2 - 14 + \sqrt3/2 \approx 9.493442$ and $B_1 = 24\sqrt2 - 24 + \sqrt3/2 \approx 10.807151$, so we are in case A, $\varepsilon_1 = -1$, $\theta_1 = 16\sqrt2 - 14$ and $\theta^+_1 = 24\sqrt2 - 24$.
3. Resonance: $P_1 = \theta_1 + (g_1 + \sqrt3/2)/2 = 20\sqrt2 - 18 + \sqrt3/4 = 2g_3 + \sqrt3/4 = A_2 \approx 10.717284$, the block $2$ does not cancel, and $\varepsilon_1 + 1 = 0$.
4. The candidates of Theorem 6.9.9, part 4, are $R_1 = 20\sqrt2 - 35/2 + \sqrt3/8 \approx 11.000778$, $A_3 = 22\sqrt2 - 20 + \sqrt3/8 \approx 11.329205$, $B_2 = 24\sqrt2 - 23 + \sqrt3/4 \approx 11.374138$ and $P^+_1 = 28\sqrt2 - 28 + \sqrt3/4 \approx 12.030992$. So $\mu = R_1$, from one series.
5. $\lambda'_0 = a_1 = 16\sqrt2 - 14 + \sqrt3/2$, and the level $0$ has degree $2$ and the letter $\mathrm{D}$. Then $\lambda'_1 = \lambda'_2 = R_1 < \lambda'_3$, $\ell'_1 = \mathrm{H}$ with $d'_1 = 4$, and $\ell'_2 = \mathrm{D}$ with $d'_2 = 2$. So the perfection word of $(E', w)$ begins with $\mathrm{D}\,\mathrm{H}\,\mathrm{D}$.
6. $\lambda'_1 = R_1 \in 2^{-2}\Gamma + \sqrt3/8$, and $\lambda'_1 \notin 2^{-1}\Gamma + \sqrt3/4$.

Status: proved here, for every admissible continuation, given Theorems 6.6.10 and 6.9.9. It is Section 6.4 of project note 52. Computed: $\lambda'_3 = \lambda'_4 = 21\sqrt2 - 147/8 + \sqrt3/32 \approx 11.377611$ with $\ell'_3 = \mathrm{H}$ and $\ell'_4 = \mathrm{D}$, for every admissible continuation, so the word begins with $\mathrm{D}\,\mathrm{H}\,\mathrm{D}\,\mathrm{H}\,\mathrm{D}$. This is computed with exact arithmetic by the two independent scripts `~/n52/levels.py` (output `~/n52/cases.out`) and `~/ref52/ref52.py` (output `~/ref52/ref52.out`, 43 checks, all passed) on server1; the second proves $\lambda'_5 \ge 22\sqrt2 - 20 + 3\sqrt3/16 \approx 11.437458$ from the given data. For four random continuations up to $g_{10}$ the second script gives the word $\mathrm{D}\,\mathrm{H}\,\mathrm{D}\,\mathrm{H}\,\mathrm{D}\,\mathrm{H}\,\mathrm{D}$ at the levels $0$ to $6$.

Lean: not in Lean.

*Proof.* Parts 1 to 3 are direct computations. The block $2$ does not cancel, since $2g_3 = 20\sqrt2 - 18 \ne 24\sqrt2 - 23 = 2g_1 + g_2$, and the block $3$ does not cancel, since $2g_4 = 22\sqrt2 - 20 \ne 26\sqrt2 - 25 = 2g_1 + g_3$. In part 4, $R_1 = \theta_1 + (g_2 + \sqrt3/4)/2$ and $P^+_1 = \theta^+_1 + (g_1 + \sqrt3/2)/2$. The point $R_1$ comes from the series of type $3$ at $20\sqrt2 - 35/2$, and $A_3$ comes from the series of type $3$ at $22\sqrt2 - 20$; they differ, and $R_1$ is the least of the four numbers. The data satisfy $(p + 1)g_1 \ne pg_2$, so Theorem 6.6.10 gives $\lambda'_0 = a_1$ with $a_1 = \min(3g_1, 2g_2) + \sqrt3/2$, the letter $\mathrm{D}$ at the level $0$, and $\lambda'_1 > \lambda'_0$. Theorem 6.9.9, part 4, with $\mu = R_1$ of type $J + 2 = 3$, gives the rest of part 5. For part 6, $R_1 = (20\sqrt2 - 35/2) + \sqrt3/8$ with $20\sqrt2 - 35/2 \in 2^{-1}\Gamma$. If $R_1 = \gamma + \sqrt3/4$ with $\gamma \in 2^{-1}\Gamma$, then $\sqrt3/8 = \gamma - 20\sqrt2 + 35/2 \in \mathbb{Q}(\sqrt2)$, which is false. $\square$

In this example $R_1 = \Pi_1$. This holds for all data with $J = 1$ in case A, since then $a_1 = pg_2 + \alpha/p$ and $\Pi_1 = \theta_1 + g_2/p + \alpha/p^3 = R_1$. The data also satisfy (C1) and (C2): $\Pi_1 < A_3$, $\Pi_1 < B_3 = 26\sqrt2 - 25 + \sqrt3/8 \approx 11.986059$, and $(g_1 - \alpha/2)/4 \approx 0.611921$ lifts $A_2$ to about $11.329205$ and $B_2$ to about $11.986059$, both above $\Pi_1$. So Theorem 6.9.10 gives $\lambda'_2 = \Pi_1$ and $\lambda'_3 > \Pi_1$ again.

### The letter H after the letter D

**Theorem 6.9.14 (the letter $\mathrm{H}$ can follow the letter $\mathrm{D}$).**

1. For the data of Example 6.9.13 the step $(E', w)$ of the pair $(F, \nu) \in \mathcal{C}(4, k)$ has degree $p$ and the letter $\mathrm{D}$ at the level $0$, and the letter $\mathrm{H}$ with degree $p^2$ at the level $1$.
2. For the data of Example 6.8.11 the step $(E', w)$ has $\ell'_2 = \mathrm{D}$ and $\ell'_3 = \mathrm{H}$ with $d'_3 = p^2$.
3. More generally, for all admissible data with $J \ge 2$, $P_J \ne A_{J+1}$ or a cancelling block $J + 1$, (C1) and (C2), the step $(E', w)$ has $\ell'_J = \mathrm{D}$ and $\ell'_{J+1} = \mathrm{H}$.

So there are a step $(E, t)$ of a pair of $\mathcal{C}(m, k)$ and a level $j$ with $\ell_j = \mathrm{D}$ and $\ell_{j+1} = \mathrm{H}$, with $m = 4$, and Problem 6.8.16 has a positive answer.

Status: proved here, given Proposition 6.6.6, part 1, Corollary 6.6.9, part 1, Theorems 6.6.10, 6.9.9 and 6.9.10, and Examples 6.9.11 and 6.9.13. It is the answer of project note 52 to Gap 4 of the plan of target G6, with the scope fixed by its referee report 52a (Remark 6.9.15).

Lean: not in Lean.

*Proof.* By Proposition 6.6.6, part 1, $(F, \nu) \in \mathcal{C}(4, k)$ for all admissible data, and by Corollary 6.6.9, part 1, $(E', w)$ is a step of $(F, \nu)$. Part 1 is Example 6.9.13, part 5, and part 2 is Example 6.9.11. For part 3, Theorem 6.9.9, part 3, gives $\ell'_J = \mathrm{D}$ and $\lambda'_J \le P_J < \Pi_J$, and Theorem 6.9.10 with $J \ge 2$ gives $\ell'_{J+1} = \mathrm{H}$. $\square$

**Remark 6.9.15 (the scope of the answer).**

1. Gap 4 of the plan of target G6 is stated for a step of degree $p$, and Definition 6.1.3 calls a step of degree $p$ a step of letter $\mathrm{D}$ or $\mathrm{I}$. The step of Example 6.9.13 has the letter $\mathrm{D}$ at the level $0$, so it is a step of degree $p$, and a level of degree $p^2$ comes directly after a level of letter $\mathrm{D}$. It answers Gap 4 in its literal form. The step of Example 6.8.11 has the letter $\mathrm{H}$ at the level $0$, so it is a step of degree $p^2$. It answers Problem 6.8.16 directly, and Gap 4 only after the level move of Theorem 6.4.1, which this section does not need.
2. The plan states Gap 4 for pairs of $\mathrm{K3}_m$. That the pair of Proposition 6.6.6 lies in $\mathrm{Z}(2, 2)$ is a claim of the plan (Remark 6.4.4). Problem 6.8.16 asks only for a pair of $\mathcal{C}(m, k)$, so Theorem 6.9.14 does not need this claim.
3. The answer is about finite levels. The variant at the top of the tower, a step with the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ and the letter $\mathrm{H}$ at infinity, is a different question. The plan also calls it Gap 4. This section does not touch it, and it stays open (Proposition 6.7.11 and Problem 6.7.13).
4. No result of this chapter depends on the statement "the letter $\mathrm{H}$ never follows the letter $\mathrm{D}$". Theorem 6.4.3 uses $(\mathrm{H}_{\mathrm{asc}})$ once at each level, whatever the letter. Corollary 6.3.4, part 2, assumes that no letter is $\mathrm{H}$. Lemma 6.8.1 and Corollary 6.8.2 assume no order of the letters $\mathrm{H}$ and $\mathrm{D}$.
5. The heuristic of Remark 6.6.15 and the expected answer to Problem 6.6.16, the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ with $\lambda'_j \in p^{-j}\Gamma + \sqrt3p^{-j-1}$, are false for the data of Example 6.9.13, although these data satisfy $(p + 1)g_1 \ne pg_2$. They are true at the levels $0$ to $2$ for data with $J = 1$, $P_1 \ne A_2$, (C1) and (C2) (the remark after Theorem 6.9.10).

Status: parts 1, 2 and 5 are proved here, given Theorem 6.9.14 and Example 6.9.13. Parts 3 and 4 are comments, from the referee report 52a, Sections 8.3 and 8.4.

Lean: not in Lean.

**Remark 6.9.16 (the computations and the pattern).** The method of this section is mechanical: at the level $i$, take the least accumulation point of $W$; if its series can be removed at the level $i$ (Lemma 6.9.6, parts 2 and 4), remove it and add its correction; if not, Lemma 6.9.5, part 2, gives $\lambda'_i$. The script `~/n52/levels.py` of project note 52 on server1 runs this procedure with exact arithmetic in $\mathbb{Q}(\sqrt2, \sqrt3)$. A computer cannot see an accumulation point of a truncated series, so the script tracks the accumulation points symbolically, as the points $e + \alpha/p^m$ of the series $x^e\xi_m$, and it bounds the unknown part of the data from below with the proved bounds of Lemma 6.9.2 and (F1). So its results rest on Lemmas 6.9.5 to 6.9.7 and Proposition 6.9.8. The referee script `~/ref52/ref52.py` was written from the definitions without the code of `levels.py`, and it uses sharper proved bounds: $A_l > pg_K + (p + 1)\alpha/p^K$ for $l \ge K$, $B_l > pg_1 + g_K + \alpha/p^K + \alpha/p^{K+1}$ for $l \ge K + 1$, $pg_\infty > pg_K + \alpha p^{2-K}/(p - 1)$, $pg_1 + g_\infty > pg_1 + g_K + \alpha p^{1-K}/(p - 1)$, $p\beta > pg_\infty + p$ and $pg_1 + \beta > pg_1 + g_\infty + 1$, where $K$ is the index of the last given $g_K$.

In all computed data every run of equal distances ends, and every letter is $\mathrm{H}$ or $\mathrm{D}$. When (C1) or (C2) fails, other words occur, for example $\mathrm{H}\,\mathrm{D}\,\mathrm{D}\,\mathrm{D}\,\mathrm{D}$ for $J = 2$ and $\mathrm{H}\,\mathrm{H}\,\mathrm{D}\,\mathrm{D}\,\mathrm{D}\,\mathrm{H}\,\mathrm{D}$ for $J = 3$ at the levels $0$ to $2J$. Lemma 6.9.7 suggests that the pattern repeats: the copy $x^{\theta_J}Y^{1/p^{J+1}}$ behaves at the level $J + 1 + i$ as $Y$ at the level $i$, and when the other parts stay above it at every scale, the word is $(\mathrm{H}^{J-1}\mathrm{D}\,\mathrm{D})^\omega$. This holds up to the level $7$ for the computed continuations of the three cases of Examples 6.9.11 and 6.9.12, and up to the level $8$ for four more continuations of Example 6.9.11. Example 6.9.13 does not follow this pattern.

Status: computed, by the scripts named above. The pattern is not proved (Problem 6.9.17).

Lean: not in Lean.

### Open problems

**Problem 6.9.17 (the whole word).** For all admissible data, compute $\lambda'_j$ for $j > 2J$, and for $j \ge J + 1$ without the inequalities (C1) and (C2). Decide whether the perfection word of $(E', w)$ lies in $\{\mathrm{H}, \mathrm{D}\}^\omega$, and whether it is $(\mathrm{H}^{J-1}\mathrm{D}\,\mathrm{D})^\omega$ when the parts of $W$ other than the copy of $Y$ stay above it at every scale. This is the rest of Problems 6.6.16 and 6.8.14.

**Problem 6.9.18 (the resonant case).** In Theorem 6.9.9, part 4, with $\varepsilon_J + 1 = 0$, compute $\lambda'_J$ when the least of $B_{J+1}$, $A_{J+2}$, $R_J$ and $P^+_J$ is the point of merged series whose coefficients have the sum $0$.

**Problem 6.9.19 (the degree after the letter D).** For data with $J = 3$, (C1) and (C2), Theorem 6.9.10 gives $d'_4 = p^b$ with $b \in \{2, 3\}$. Is $d'_4 = p^2$ or $d'_4 = p^3$? This is the question of Problem 6.8.15 one run later. The method of this section sees only the purely inseparable tower $E'_i$, and it cannot detect a limit of degree $p^2$ outside it.

### Exercises

1. Prove Lemma 6.9.2, part 1, for $J = 2$ directly from the condition that the block $1$ cancels.
2. Let $e \in \Gamma$. Show that the point of the series $x^e\xi_2$ does not lie in $G_1$, and that it lies in $G_2$.
3. Check the identity of Lemma 6.9.7 for $m = 0$: $\tau - \eta_1 - x^{g_1}\tau^{1/p} = Y^{1/p}$.
4. In the proof of Theorem 6.9.10, show that $\Pi_J - P_J = (a_J - pg_1 - \alpha)/p^{J+1}$.
5. In Example 6.9.13, check that $P_1 = A_2$, that $R_1 = \Pi_1$, and that the series of $A_2$ and of the correction $f_1\tau^{1/2}$ cancel up to a monomial.
6. In Remark 6.9.3, show that the data are admissible, that $J = 1$, and that $D \le 1.1\sqrt3$.
7. Show that Proposition 6.9.8 with $i = 0$, $z_0 = 0$ and $m = J$ gives Theorem 6.8.7, parts 1 and 3.

### What this section does not prove

- It does not compute the levels $j > 2J$, or the levels $j \ge J + 1$ without (C1) and (C2), and it does not decide whether the perfection word of $(E', w)$ lies in $\{\mathrm{H}, \mathrm{D}\}^\omega$ (Problem 6.9.17).
- It does not compute $\lambda'_J$ in the resonant case when the least candidate cancels (Problem 6.9.18).
- It does not compute the degrees $d'_i$ for $i \le J - 3$ (Problem 6.8.15), or the degree $d'_{J+1}$ for $J = 3$ (Problem 6.9.19).
- It does not decide whether the letter $\mathrm{H}$ occurs at infinity after the word $\mathrm{D}\,\mathrm{D}\,\mathrm{D}\cdots$ (Problem 6.7.13). Theorem 6.9.14 is about finite levels.
- It does not prove that the pair of Proposition 6.6.6 lies in $\mathrm{Z}(2, 2)$ or in $\mathrm{K3}_4$, and it does not decide whether this pair lies in $\mathcal{D}_3$ (Problem 6.6.19).
- It proves no new case of local uniformization.

### Status

- Definition 6.9.1 is a definition. Lemma 6.9.2 is proved here. Remark 6.9.3 is proved here for its first example, and computed for the other two by `~/n52/claims.py` and `~/ref52/ref52.py` on server1.
- Lemmas 6.9.4 to 6.9.7 and Proposition 6.9.8 are proved here, for all admissible data.
- Theorem 6.9.9 is proved here, for all admissible data and each $J \ge 1$; the resonant case is proved up to the finite assumption of part 4. Theorem 6.9.10 is proved here, for all admissible data with (C1) and (C2). Both are checked on 200 random data by `~/n52/claims.py` and `~/n52/levels.py` on server1 (output `~/n52/random.out`).
- Examples 6.9.11, 6.9.12 and 6.9.13 are proved here for the levels $0$ to $2J$ (for $J = 1$, the levels $0$ to $2$), for every admissible continuation. The further levels named in their status lines are computed, for every admissible continuation, by `~/n52/levels.py` (output `~/n52/cases.out`) and by the independent script `~/ref52/ref52.py` (output `~/ref52/ref52.out`, 43 checks, all passed) on server1.
- Theorem 6.9.14 is proved here. It solves Problem 6.8.16 and answers Gap 4 of the plan at finite levels. Remark 6.9.15 is proved here in parts 1, 2 and 5; parts 3 and 4 are comments.
- Remark 6.9.16 is computed. Problems 6.9.17 to 6.9.19 are open.

### Notes and references

- The section follows project note 52 of the plan of target G6, revised after its referee report (project note 52a). The report checked the note line by line and recomputed all its values with an independent script, `~/ref52/ref52.py` on server1, with 43 checks, all passed. Its fixes are in this text: the proof of Theorem 6.9.9, part 2, in case A; the form of (C2) and the inequality $p(g_{J+1} - g_1) \ge p(g_2 - g_1)$ in the proof of Theorem 6.9.10; the removal of a condition on the start of the run in Proposition 6.9.8; the scope of the answer to Gap 4 (Remark 6.9.15); the comparison of the limits within each family (Remark 6.9.3), which also corrects the wording of Step 4 of the proof of Theorem 6.6.10 and of the proof in Remark 6.6.14; and the sharper tail bounds of Remark 6.9.16.
- The scripts of project note 52 are `~/n52/levels.py` and `~/n52/claims.py` on server1, with the outputs `cases.out`, `claims-cases.out`, `random.out` (seed 52) and `point1.out` in `~/n52`. All decisions use exact arithmetic in $\mathbb{Q}(\sqrt2, \sqrt3)$, with signs decided by squaring.
- Gap 4 and the letter $\mathrm{H}$ at infinity are from the plan of target G6. The other inputs are sections of this handbook: Sections 6.1, 6.3, 6.4, 6.6, 6.7 and 6.8 of this volume.
