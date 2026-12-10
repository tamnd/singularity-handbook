---
title: The distances after the root of a base element
nodes: []
sources: [Kuh-book, KK05, CP19, CJS20, Gir83, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The distances after the root of a base element

Problem 11.27.13 asks if the distances of the field $L_0 = \mathbb{F}_c(t^{1/p})$ are rational, and more generally if the distances of $\mathbb{F}_c(s_0^{1/p})$ are rational for each $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$. A positive answer puts the field $F(t^{1/p})$ in the class $\mathcal{W}$ of Section 11.27, and then Target T7 holds at it for each step, given the claims that Theorem 11.27.3 uses. This section answers the first question. Given the claims of Sections 6.10 and 6.19, $D(L_0) = \mathbb{Z}[1/p]$, and no distance of $L_0$ is attained (Corollary 11.36.6). The same holds for the field $\mathbb{F}_c(x^{1/p})$, under hypothesis (G) alone. For the general question we prove a reduction and four classes.

The idea is simple. Let $u = s_0^{1/p}$ and $L = \mathbb{F}_c(u)$. Then $L^p = \mathbb{F}_c^p(s_0)$ is a subfield of $\mathbb{F}_c$. So $u$ is at least as far from $L^p$ as from $\mathbb{F}_c$: $d_L(u) \le \rho$, where $\rho = \operatorname{dist}(u, \mathbb{F}_c)$ is known from Theorem 6.19.19. If equality holds, then the derivation $\partial_u$ of Corollary 6.19.9 and one more derivation $E$ give the whole norm on the differentials of $L$, and all distances of $L$ are rational (Theorem 11.36.4). So the question becomes: can we approximate $u$ by elements of the small field $\mathbb{F}_c^p(s_0)$ as well as by elements of $\mathbb{F}_c$? We answer yes for four classes of $s_0$, by explicit approximants built from Lemma 6.10.11 (Theorem 11.36.5). The classes contain $t$, $x$, $t + x$, $t - c'/x$, $t + tx$, $x + tx^3$ and, for odd $p$, $t + x^{-2}$, and each $s_0$ that gives the same field as one of them.

So Section 11.27 asked for "a pair of derivations of $L_0$, dual to the $p$-basis $(t^{1/p}, x)$, with bounds of the kind of Lemma 6.19.16, part 1". For $L_0$ these are $\partial$ with $|\partial| = 0$ and $E$ with $|E| = -2$, the same bounds as for $\mathbb{F}_c$. The second derivation $E$ is not a restriction from $\mathbb{F}_{c^{1/p}}$, and we do not construct it by a formula. Its bound comes from the norm on the differentials.

The general question stays open. It is now the equality $d_L(u) = \rho$, that is, $\operatorname{dist}(s_0^{1/p}, \mathbb{F}_c^p(s_0)) = \operatorname{dist}(s_0^{1/p}, \mathbb{F}_c)$, or the weaker statement that a certain supremum $\delta$ is not attained or is rational (Problem 11.36.10).

We are honest about the value of the results. They give Target T7 and Target T7$^{\mathrm{M}}$ at the fields $F(a^{1/p})(b^{1/p})$, two steps above the field $F$ of Corollary 6.10.17, for each $b$ and for the elements $a$ of the four classes, for example $a = t$ (Corollary 11.36.7). This is conditional on the claims that Theorem 11.27.3 uses and on the claims of Sections 6.10 and 6.19. For $m = 2$ the pairs lie in the cell 1, and Theorem 3.48.7, through [CP19] and [CJS20], already gives M and local uniformization (Remark 7.1.4, part 1). So the results are new only for $m \ge 3$, and only with respect to the literature: Theorem 7.14.1, part 1, a result of this project that no outside expert has read, gives HR, M and local uniformization for each field of the Setting with $s < m$, and so it covers these fields by another route. Corollary 11.36.7 does not use Theorem 7.14.1. This section does not prove (UP$_3$), Problem 11.9.5 or Target T7 in general.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the notation of Section 11.27: $H = k((x^{\mathbb{Q}}))$ with $\nu(x) = 1$, $\omega(a) = \sum_{l \ge 1}a_lx^{-1/p^l}$ for a sequence $a$ in $k$, a sequence $c$ with (G), $t = \omega(c)$, and the closure $\mathbb{F}_c$ of $k(x, t)$ in $H$. This is the field $\mathbb{F}_0$ of Section 6.19. We have $\Gamma_{\mathbb{F}_c} = \mathbb{Z}[1/p]$, the residue field is $k$, and $(t, x)$ is a $p$-basis of $\mathbb{F}_c$ (Theorem 6.10.15, parts 2 and 3, and (F1) of Section 6.19 for the dense subfield $k(x, t)$). For a valued field $L$ we write $d_L(g) = \operatorname{dist}(g, L^p)$ and $D(L) = \{d_L(g) : g \in L \setminus L^p\}$.

We use these facts with their status.

- Lemma 6.19.16 and Theorem 6.19.19: the derivations $\bar D_t$ and $\bar D_x$ of $\mathbb{F}_c$ satisfy $\bar D_tt = 1$, $\bar D_tx = 0$, $\bar D_xt = 0$, $\bar D_xx = 1$, $\nu(\bar D_th) \ge \nu(h)$ and $\nu(\bar D_xh) \ge \nu(h) - 2$, their kernels are $\mathbb{F}_c^p(x)$ and $\mathbb{F}_c^p(t)$, and $d_{\mathbb{F}_c}(g) = \min(\nu(\bar D_tg), \nu(\bar D_xg) + 2)$ for $g \notin \mathbb{F}_c^p$. In particular $d_{\mathbb{F}_c}(t) = 0$ and $d_{\mathbb{F}_c}(x) = 2$.
- The standing setting of Section 6.19 for a complete field $\mathbb{F}$ of rank one with $[\mathbb{F} : \mathbb{F}^p] = p^2$: the dual derivations (K1), the differentials (K2), (K3), (K4), the norm of Definition 6.19.2, Proposition 6.19.3 ($|dg| = d(g)$), Lemma 6.19.6, Corollary 6.19.9 and (E4).
- Lemma 6.10.11: $w_i = t^{p^i} - Q_i$ with $Q_i = \sum_{l = 1}^ic_l^{p^i}x^{-p^{i-l}}$ lies in $k[x^{-1}, t]$, and for each sequence $b$ and each $n \ge 1$ there are $\lambda_0, \dots, \lambda_{n-1} \in k$ with $\nu(\sum_i\lambda_iw_i - \omega(b)) \ge -1/p^{n+1}$.
- Lemma 6.16.17, part 2: $d_L(e^ph) = d_L(h) + p\nu(e)$ for $e \ne 0$.

Fix $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$. Since $H$ is perfect, $u = s_0^{1/p}$ lies in $H$. Put
$$L = \mathbb{F}_c(u), \qquad \alpha = \bar D_ts_0, \qquad \beta = \bar D_xs_0, \qquad \rho = \operatorname{dist}(u, \mathbb{F}_c), \qquad D_{s_0} = \alpha\bar D_x - \beta\bar D_t.$$
By Lemma 6.19.16, part 4, $(\alpha, \beta) \ne (0, 0)$. We say that $s_0$ is in *Case 1* if $\nu(\alpha) \le \nu(\beta) + 2$, and in *Case 2* otherwise. In Case 1 put $y = x$ and $e_y = 2$. In Case 2 put $y = t$ and $e_y = 0$. So $e_y = d_{\mathbb{F}_c}(y)$. For $i \ge 1$ put $Q_i' = Q_i - c_i^{p^i}x^{-1}$. The other terms of $Q_i$ have exponents $-p^{i-l}$ with $l < i$, so $Q'_i \in k[x^{-p}]$, and $t^{p^i} - Q'_i \in \mathbb{F}_c^p$, because $k$ is perfect.

### The field after the root

**Lemma 11.36.1 (the field $L$).**

1. $L$ is complete of rank one, $[L : L^p] = p^2$, $\Gamma_L = \mathbb{Z}[1/p]$, and the residue field is $k$. For each $g \in L \setminus L^p$ the distance $d_L(g)$ is not attained.
2. $L^p = \mathbb{F}_c^p(s_0) = \operatorname{Ker}D_{s_0}$. So $L$ depends only on the field $\mathbb{F}_c^p(s_0)$: if $\mathbb{F}_c^p(s_0) = \mathbb{F}_c^p(s_1)$, then $\mathbb{F}_c(s_0^{1/p}) = \mathbb{F}_c(s_1^{1/p})$.
3. $(u, y)$ is a $p$-basis of $L$.
4. $\rho = d_{\mathbb{F}_c}(s_0)/p = \min(\nu(\alpha), \nu(\beta) + 2)/p$, and $\rho \in \mathbb{Z}[1/p]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 6.10.15, Lemma 6.19.16, Theorem 6.19.19, Corollary 6.19.9 and (E4) with their status.

*Proof.* (1) $L$ is a finite extension of the complete field $\mathbb{F}_c$, so it is complete of rank one ((F1) of Section 6.19). By Exercise 3 of Section 11.9, $[L : L^p] = [\mathbb{F}_c : \mathbb{F}_c^p] = p^2$. We have $L = \mathbb{F}_c[u]$, so $L^p = \mathbb{F}_c^p[s_0] \subseteq \mathbb{F}_c$. So $p\Gamma_L \subseteq \Gamma_{\mathbb{F}_c} = \mathbb{Z}[1/p]$, and $\mathbb{Z}[1/p] \subseteq \Gamma_L \subseteq p^{-1}\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$. The residue field lies in the residue field $k$ of $H$ and contains $k$. So $\Gamma_L = p\Gamma_L$ and the residue field is perfect, and (E4) shows that no distance is attained.

(2) We saw $L^p = \mathbb{F}_c^p(s_0)$. The map $D_{s_0}$ is a derivation of $\mathbb{F}_c$. We have $D_{s_0}(s_0) = \alpha\beta - \beta\alpha = 0$, $D_{s_0}(x) = \alpha$ and $D_{s_0}(t) = -\beta$, so $D_{s_0} \ne 0$. The kernel of a derivation is a subfield that contains $\mathbb{F}_c^p$. So $\mathbb{F}_c^p(s_0) \subseteq \operatorname{Ker}D_{s_0} \subsetneq \mathbb{F}_c$. Since $s_0 \notin \mathbb{F}_c^p$, the index $[\mathbb{F}_c : \mathbb{F}_c^p(s_0)]$ is $p^2/p = p$, a prime. So $\operatorname{Ker}D_{s_0} = \mathbb{F}_c^p(s_0)$. The Frobenius map of $H$ is injective, so $L = \{h \in H : h^p \in \mathbb{F}_c^p(s_0)\}$, and this depends only on $\mathbb{F}_c^p(s_0)$.

(3) By (K2), $ds_0 = \alpha\,dt + \beta\,dx$ in $\Omega_{\mathbb{F}_c}$. In Case 1 we have $\alpha \ne 0$: if $\alpha = 0$, then $\nu(\alpha) = \infty \le \nu(\beta) + 2$ gives $\beta = 0$ too. So $ds_0$ and $dx$ are linearly independent, and by (K4) $(s_0, x)$ is a $p$-basis of $\mathbb{F}_c$. In Case 2 we have $\beta \ne 0$, and in the same way $(s_0, t)$ is a $p$-basis of $\mathbb{F}_c$. In both cases $\mathbb{F}_c = \mathbb{F}_c^p(s_0, y)$. Then $L^p(u, y) = \mathbb{F}_c^p(s_0)(u, y)$ contains $\mathbb{F}_c^p(s_0, y) = \mathbb{F}_c$ and $u$, so it is $L$. Since $[L : L^p] = p^2$, the pair $(u, y)$ is a $p$-basis of $L$.

(4) $s_0 - b^p = (u - b)^p$ for $b \in \mathbb{F}_c$, so $d_{\mathbb{F}_c}(s_0) = p\rho$. Theorem 6.19.19 gives the formula, and its value lies in $\Gamma_{\mathbb{F}_c} = \mathbb{Z}[1/p]$. So $\rho \in p^{-1}\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$. $\square$

**Lemma 11.36.2 (the derivation along the root).** Let $\partial_u$ be the $\mathbb{F}_c$-linear derivation of $L$ with $\partial_uu = 1$, that is, the derivation $D_\gamma$ of Corollary 6.19.9 for $g = s_0$ and $\gamma = u$. Let $E$ be the derivation of $L$ with $Eu = 0$ and $Ey = 1$ of (K1).

1. $\partial_uy = 0$, so $\partial_u$ and $E$ are the derivations of (K1) for the $p$-basis $(u, y)$, and $dg = \partial_u(g)\,du + E(g)\,dy$ for each $g \in L$.
2. $\nu(\partial_uh) \ge \nu(h) - \rho$ for each $h \in L$, and $|\partial_u| = -\rho$.
3. Put $\delta = \sup_{f \in L}|du + f\,dy|$. Then $d_L(u) \le \delta \le \rho$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Corollary 6.19.9, Proposition 6.19.3 and (K1), (K2) with their status.

*Proof.* (1) $y \in \mathbb{F}_c$ and $\partial_u$ is $\mathbb{F}_c$-linear, so $\partial_uy = y\,\partial_u(1) = 0$. By (K1) the derivations dual to $(u, y)$ are unique, so they are $\partial_u$ and $E$, and (K2) gives the formula for $dg$.

(2) This is Corollary 6.19.9, part 2, with $M_0 = L$.

(3) By Definition 6.19.2 with $D = \partial_u$ we have $|du + f\,dy| \le \nu(\partial_uu + f\,\partial_uy) - |\partial_u| = \nu(1) + \rho = \rho$ for each $f$. So $\delta \le \rho$. By Proposition 6.19.3, part 3, $d_L(u) = |du| = |du + 0 \cdot dy| \le \delta$. $\square$

There is also a direct proof of $d_L(u) \le \rho$: each $h^p$ with $h \in L$ lies in $L^p \subseteq \mathbb{F}_c$, so $\nu(u - h^p) \le \rho$.

**Lemma 11.36.3 (the distance of $y$).** $d_L(y) = e_y$. So $|dy| = e_y$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 6.19.16 and Theorem 6.19.19 with their status.

*Proof.* We have $\mathbb{F}_c^p \subseteq L^p$, so $d_L(y) \ge d_{\mathbb{F}_c}(y) = e_y$. For the upper bound let $h \in L$, and put $r = y - h^p$. Then $r \in \mathbb{F}_c$, because $h^p \in L^p \subseteq \mathbb{F}_c$. By Lemma 11.36.1, part 2, $D_{s_0}$ is $0$ on $L^p$, so $D_{s_0}r = D_{s_0}y$, which is $\alpha$ in Case 1 and $-\beta$ in Case 2. This is not $0$, so $r \ne 0$. Lemma 6.19.16, part 1, gives
$$\nu(D_{s_0}r) \ge \min\bigl(\nu(\alpha) + \nu(r) - 2, \nu(\beta) + \nu(r)\bigr) = \nu(r) + \min(\nu(\alpha) - 2, \nu(\beta)).$$
In Case 1 the minimum is $\nu(\alpha) - 2$, so $\nu(\alpha) \ge \nu(r) + \nu(\alpha) - 2$, and $\nu(r) \le 2$. In Case 2 the minimum is $\nu(\beta)$, so $\nu(\beta) \ge \nu(r) + \nu(\beta)$, and $\nu(r) \le 0$. So $\nu(y - h^p) \le e_y$ for each $h$. The last claim is Proposition 6.19.3, part 3. $\square$

### The reduction

**Theorem 11.36.4 (the reduction to one distance).**

1. If $\delta$ is not attained, or if $\delta \in \mathbb{Q}$, then $D(L) \subseteq \mathbb{Q}$.
2. Assume $d_L(u) = \rho$. Then $\delta = \rho$ is attained at $f = 0$, and for all $a, b \in L$
$$|a\,du + b\,dy| = \min(\nu(a) + \rho, \nu(b) + e_y).$$
So for each $g \in L \setminus L^p$
$$d_L(g) = \min\bigl(\nu(\partial_ug) + \rho, \nu(Eg) + e_y\bigr).$$
We have $\nu(Eh) \ge \nu(h) - e_y$ for each $h \in L$, and $|E| = -e_y$. Finally $D(L) = \mathbb{Z}[1/p]$, and no distance of $L$ is attained.

This statement is not in Lean. The formula of Lemma 6.19.6, part 2, that the proof uses is `Singularity.norm_smul_add_smul_eq_max` in the file `Singularity/Valuation/NormDimensionTwo.lean`, in multiplicative notation.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Proposition 6.19.3 (through Proposition 6.15.10), Lemma 6.19.6, Lemma 6.16.17, (E4) and Lemmas 11.36.1 to 11.36.3 with their status.

*Proof.* By Lemma 11.36.1, $L$ is in the standing setting of Section 6.19 with $N = 2$, and $du, dy$ is a basis of $\Omega_L$ by (K2).

(1) By Proposition 6.19.3, part 3, $D(L)$ is the set of the norms $|dg|$ with $g \notin L^p$, and these forms are not $0$ by (K3). Lemma 6.19.6 with $e_1 = du$ and $e_2 = dy$ puts each norm in $|dy| + \Gamma_L$ if $\delta$ is not attained, and in $(\delta + \Gamma_L) \cup (|dy| + \Gamma_L)$ if it is attained. Here $|dy| = e_y \in \mathbb{Z}$ (Lemma 11.36.3) and $\Gamma_L = \mathbb{Z}[1/p]$. So all norms are rational under the hypothesis.

(2) Lemma 11.36.2, part 3, gives $\rho = d_L(u) \le \delta \le \rho$, and $|du + 0 \cdot dy| = d_L(u) = \delta$. Lemma 6.19.6, part 2, with $f_0 = 0$ and $|e_2| = e_y$ gives the formula for $|a\,du + b\,dy|$. With Lemma 11.36.2, part 1, and Proposition 6.19.3, part 3, this gives the formula for $d_L(g)$. For $h \notin L^p$ the formula gives $\nu(Eh) + e_y \ge d_L(h) \ge \nu(h - 0^p) = \nu(h)$. For $h \in L^p$ we have $Eh = 0$. So $\nu(Eh) \ge \nu(h) - e_y$, and $|E| \ge -e_y$. For $b \in L$ the element $h = y - b^p$ has $Eh = 1$, and $\sup_b\nu(y - b^p) = e_y$, so $|E| \le -e_y$. Each value of the formula lies in $(\rho + \Gamma_L) \cup (e_y + \Gamma_L) = \mathbb{Z}[1/p]$, because $\rho \in \mathbb{Z}[1/p]$ (Lemma 11.36.1, part 4). So $D(L) \subseteq \mathbb{Z}[1/p]$. Conversely, for $e \in L^\times$, Lemma 6.16.17, part 2, gives $d_L(e^py) = e_y + p\nu(e)$, and these numbers fill $e_y + p\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$. The last claim is Lemma 11.36.1, part 1. $\square$

So in the case $d_L(u) = \rho$ the field $L$ behaves like $\mathbb{F}_c$: it has a $p$-basis whose dual derivations have the norms $-\rho$ and $-e_y$, and the distance is the minimum of the two terms, as in Theorem 6.19.19. Note that $\rho$ depends on the element $s_0$, and not only on $L$ (Example 11.36.9).

### Four classes

**Theorem 11.36.5 (classes with $d_L(u) = \rho$).** In each of the following cases $d_L(u_1) = \rho_1$ for the element $s_1$ named there, with $u_1 = s_1^{1/p}$ and $\rho_1 = \operatorname{dist}(u_1, \mathbb{F}_c)$. So, by Theorem 11.36.4, $D(L) = \mathbb{Z}[1/p]$ for $L = \mathbb{F}_c(s_0^{1/p})$ and each $s_0$ with $\mathbb{F}_c^p(s_0) = \mathbb{F}_c^p(s_1)$.

1. $s_1 = t$. Here $\rho_1 = 0$, Case 1, and $L = L_0 = \mathbb{F}_c(t^{1/p})$. Each $s_0 \in \operatorname{Ker}\bar D_x \setminus \mathbb{F}_c^p$ gives this field.
2. $s_1 = x$. Here $\rho_1 = 2/p$, Case 2, and $L = L_1 = \mathbb{F}_c(x^{1/p})$. Each $s_0 \in \operatorname{Ker}\bar D_t \setminus \mathbb{F}_c^p$ gives this field.
3. (The T-class.) $s_1 = t + c'x^{-1} + b'$ with $c' \in k$, $b' \in \mathbb{F}_c$ and $\nu(b') > 0$. Here $\rho_1 = 0$ and Case 1. Examples: $t + x$, $t - c'/x$, $t + tx$.
4. (The X-class.) $s_1 = x + b$ with $b \in \mathbb{F}_c$ and $\nu(b) > 2$. Here $\rho_1 = 2/p$ and Case 2. Examples: $x + tx^3$, and $x^j + b$ with $j \in \mathbb{Z}$, $p \nmid j$ and $\nu(b) > j + 1$ (after a change of generator), so $t + x^{-2}$ for odd $p$.

Explicitly, for each $n \ge 2$ there is $z_n \in \mathbb{F}_c^p(s_1)$ with $\nu(u_1 - z_n) \ge \rho_1 - 1/p^n$. In part 1, $z_n \in k[x^{-p}, t]$, and in part 2, $z_n = 1/f_n$ with $f_n \in k[x^{-1}, t^p]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 6.10.11, Theorem 6.19.19, Lemma 6.19.16 and, for the consequence on $D(L)$, Theorem 11.36.4, with their status. It needs (G) for $c$ only, and not (G) for $\sigma c$. The approximants for $p \le 5$ and $n \le 6$ in parts 1 and 2, for $t - c'/x$ in part 3, and for $t + x$, $t + tx$ and $x + tx^3$ for $p \le 3$ and $n \le 4$, were checked by a computer (see the Status of this section).

*Proof.* Lemma 11.36.2, part 3, applied to $s_1$ gives $d_L(u_1) \le \rho_1$. Each $z_n$ below lies in $\mathbb{F}_c^p(s_1) = L^p$, so $d_L(u_1) \ge \sup_n\nu(u_1 - z_n) \ge \rho_1$, and it remains to find the $z_n$. Here $L = \mathbb{F}_c(u_1)$, because $\mathbb{F}_c^p(s_0) = \mathbb{F}_c^p(s_1)$. Fix $n \ge 2$. Let $c^\flat$ be the sequence with $c^\flat_1 = 0$ and $c^\flat_l = c_{l-1}^{1/p}$ for $l \ge 2$. Then $\tau = t^{1/p} = \sum_{l \ge 1}c_l^{1/p}x^{-1/p^{l+1}} = \omega(c^\flat)$. Let $e_1 = (1, 0, 0, \dots)$, so $\omega(e_1) = x^{-1/p}$. Lemma 6.10.11, part 2, gives elements
$$P = \sum_{i < n}\lambda_iw_i, \qquad f' = \sum_{i < n}\lambda'_iw_i$$
with $\lambda_i, \lambda'_i \in k$, $\nu(P - \tau) \ge -1/p^{n+1}$ and $\nu(f' - x^{-1/p}) \ge -1/p^{n+1}$. Raising to the power $p$ gives $\nu(t - P^p) \ge -1/p^n$ and $\nu(x^{-1} - f'^p) \ge -1/p^n$. Here $f'^p, P^p \in \mathbb{F}_c^p$. For $i \ge 1$ we write $w_i = (t^{p^i} - Q'_i) - c_i^{p^i}x^{-1}$, and $w_0 = t$.

(1) We have $\alpha = 1$ and $\beta = 0$, so $\rho_1 = 0$ by Lemma 11.36.1, part 4, and Case 1 holds. Put $\mu = \sum_{1 \le i < n}\lambda_ic_i^{p^i}$ and
$$z_n = \lambda_0t + \sum_{1 \le i < n}\lambda_i(t^{p^i} - Q'_i) - \mu f'^p \in k[x^{-p}, t] \subseteq \mathbb{F}_c^p(t).$$
Then $P - z_n = -\mu(x^{-1} - f'^p)$ has a value at least $-1/p^n$ ($\mu \in k$). So $\nu(\tau - z_n) \ge \min(-1/p^{n+1}, -1/p^n) = -1/p^n$. If $s_0 \in \operatorname{Ker}\bar D_x \setminus \mathbb{F}_c^p$, then $\mathbb{F}_c^p(s_0) \subseteq \mathbb{F}_c^p(t)$ by Lemma 6.19.16, part 4, and both fields have the degree $p$ over $\mathbb{F}_c^p$, so they are equal.

(2) We have $\alpha = 0$ and $\beta = 1$, so $\rho_1 = 2/p$ and Case 2 holds. Put
$$f_n = f' - \lambda'_0(t - P^p) = \lambda'_0P^p + \sum_{1 \le i < n}\lambda'_iw_i \in k[x^{-1}, t^p] \subseteq \mathbb{F}_c^p(x).$$
Then $\nu(f_n - x^{-1/p}) \ge \min(-1/p^{n+1}, -1/p^n) = -1/p^n$. Since $n \ge 2$, $-1/p^n > -1/p = \nu(x^{-1/p})$, so $\nu(f_n) = -1/p$. Put $z_n = 1/f_n \in \mathbb{F}_c^p(x)$. With $X = x^{1/p} = 1/x^{-1/p}$,
$$X - z_n = \frac{f_n - x^{-1/p}}{x^{-1/p}f_n}, \qquad \nu(X - z_n) \ge -\frac{1}{p^n} + \frac{2}{p}.$$
The claim for $s_0 \in \operatorname{Ker}\bar D_t$ follows as in part 1.

(3) We have $\alpha = 1 + \bar D_tb'$ with $\nu(\bar D_tb') \ge \nu(b') > 0$, so $\nu(\alpha) = 0$, and $\beta = -c'x^{-2} + \bar D_xb'$ with $\nu(\beta) \ge -2$. So $\rho_1 = 0$ and Case 1 holds. Let $b^\sharp$ be the sequence with $b^\sharp_1 = c'^{1/p}$ and $b^\sharp_l = c_{l-1}^{1/p}$ for $l \ge 2$. Then $u_1 = \omega(b^\sharp) + b'^{1/p}$. Lemma 6.10.11, part 2, gives $R = \sum_{i < n}\kappa_iw_i$ with $\nu(R - \omega(b^\sharp)) \ge -1/p^{n+1}$. Put $\mu_R = \sum_{1 \le i < n}\kappa_ic_i^{p^i}$ and $G_0 = \sum_{1 \le i < n}\kappa_i(t^{p^i} - Q'_i) \in \mathbb{F}_c^p$. Then $R = \kappa_0t + G_0 - \mu_Rx^{-1}$. We replace $t$ by $s_1 - c'x^{-1} - b'$ and $x^{-1}$ by $f'^p$, and we put
$$z_n = \kappa_0s_1 + G_0 - (\mu_R + \kappa_0c')f'^p \in \mathbb{F}_c^p(s_1).$$
Then $R - z_n = -(\mu_R + \kappa_0c')(x^{-1} - f'^p) - \kappa_0b'$, with a value at least $\min(-1/p^n, \nu(b')) = -1/p^n$. So
$$u_1 - z_n = (\omega(b^\sharp) - R) + (R - z_n) + b'^{1/p}$$
has a value at least $-1/p^n$, because $\nu(b'^{1/p}) > 0$. Part 1 is the case $c' = 0$, $b' = 0$. In the examples, $b' = x$, $b' = 0$ and $b' = tx$, with $\nu(tx) = 1 - 1/p > 0$.

(4) We have $\alpha = \bar D_tb$ with $\nu(\alpha) \ge \nu(b) > 2$, and $\beta = 1 + \bar D_xb$ with $\nu(\bar D_xb) \ge \nu(b) - 2 > 0$, so $\nu(\beta) = 0$. So $\rho_1 = \min(\nu(\alpha), 2)/p = 2/p$, and Case 2 holds. Let $f_n$ be the element of part 2, and write $f_n = r - \mu'x^{-1}$ with
$$r = \lambda'_0P^p + \sum_{1 \le i < n}\lambda'_i(t^{p^i} - Q'_i) \in \mathbb{F}_c^p, \qquad \mu' = \sum_{1 \le i < n}\lambda'_ic_i^{p^i} \in k.$$
Then $1/f_n = x/(rx - \mu')$, and $rx - \mu' = xf_n$ has the value $1 - 1/p$. We replace $x$ by $s_1$. We have $rs_1 - \mu' = xf_n + rb$, and $\nu(r) \ge \min(\nu(f_n), \nu(\mu'x^{-1})) \ge -1$, so $\nu(rb) > 1 > 1 - 1/p$. So $rs_1 - \mu'$ has the value $1 - 1/p$, and it is not $0$. Put $z_n = s_1/(rs_1 - \mu') \in \mathbb{F}_c^p(s_1)$. A short computation gives
$$z_n - \frac{1}{f_n} = \frac{s_1xf_n - x(xf_n + rb)}{(xf_n + rb)xf_n} = \frac{xb(f_n - r)}{(xf_n + rb)xf_n} = \frac{-\mu'b}{(xf_n + rb)xf_n},$$
with a value at least $\nu(b) - 2 + 2/p > 2/p$. We have $u_1 = X + b^{1/p}$ with $\nu(b^{1/p}) > 2/p$. With part 2,
$$\nu(u_1 - z_n) \ge \min\Bigl(\nu(X - \tfrac{1}{f_n}), \nu(\tfrac{1}{f_n} - z_n), \nu(b^{1/p})\Bigr) \ge \frac{2}{p} - \frac{1}{p^n}.$$
The examples. For $x + tx^3$ we have $\nu(tx^3) = 3 - 1/p > 2$. Let $j \in \mathbb{Z}$ with $p \nmid j$, and let $b \in \mathbb{F}_c$ with $\nu(b) > j + 1$. Choose $j' \in \{1, \dots, p - 1\}$ with $jj' \equiv 1$ modulo $p$, and write $jj' = 1 + pm$ with $m \in \mathbb{Z}$. Then
$$(x^j + b)^{j'}x^{-pm} = x(1 + bx^{-j})^{j'} = x + b'', \qquad b'' = x\bigl((1 + bx^{-j})^{j'} - 1\bigr).$$
Here $\nu(bx^{-j}) > 1$ and $j' \ne 0$ in $k$, so $\nu(b'') = 1 + \nu(b) - j > 2$. The element $s_1 = x + b''$ lies in $\mathbb{F}_c^p(x^j + b)$, and it is not in $\mathbb{F}_c^p$, because $\nu(\beta) = 0$ for it. So $\mathbb{F}_c^p(s_1) = \mathbb{F}_c^p(x^j + b)$, by the degree. For odd $p$ take $j = -2$ and $b = t$, with $\nu(t) = -1/p > -1$: then $j' = (p - 1)/2$, $m = -1$, and $t + x^{-2}$ is in the X-class. $\square$

The proof needs only that the first entries of the approximating sequences can be matched, that is, Lemma 6.10.11, part 2, for the sequence $c$. Lemma 11.27.8 needs (G) for $\sigma c$ to see $L_1$ as a base field of Section 6.10. Part 2 does not need it.

For $p = 2$ the element $t + x^{-2}$ lies in the class of part 1, because $x^{-2} \in \mathbb{F}_c^2$.

**Corollary 11.36.6 (the first question of Problem 11.27.13).** Let $c$ satisfy (G).

1. $D(L_0) = \mathbb{Z}[1/p]$ for $L_0 = \mathbb{F}_c(t^{1/p})$, and no distance of $L_0$ is attained. Let $\partial$ and $E$ be the derivations of $L_0$ dual to the $p$-basis $(t^{1/p}, x)$. Then $\nu(\partial h) \ge \nu(h)$, $\nu(Eh) \ge \nu(h) - 2$, $|\partial| = 0$, $|E| = -2$, and
$$d_{L_0}(g) = \min\bigl(\nu(\partial g), \nu(Eg) + 2\bigr) \quad (g \in L_0 \setminus L_0^p).$$
The derivation $\partial$ is the derivation of Proposition 11.27.11, part 4. With $\tau = t^{1/p}$, the distances are $\operatorname{dist}(\tau^{1/p}, L_0) = 0$ and $\operatorname{dist}(x^{1/p}, L_0) = 2/p$.
2. $D(L_1) = \mathbb{Z}[1/p]$ for $L_1 = \mathbb{F}_c(x^{1/p})$, with $d_{L_1}(g) = \min(\nu(\partial_Xg) + 2/p, \nu(E'g))$, where $\partial_X$ and $E'$ are dual to $(x^{1/p}, t)$.

So the first question of Problem 11.27.13 has a positive answer, given the claims. For the general question the answer is positive for the four classes of Theorem 11.36.5.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It is Theorem 11.36.4 with Theorem 11.36.5, parts 1 and 2, and it has their dependences: Theorem 6.10.15, Lemma 6.10.11, Lemma 6.19.16, Theorem 6.19.19, Proposition 6.19.3 through Proposition 6.15.10, Lemma 6.19.6, Corollary 6.19.9 and (E4). Part 2 needs only (G) for $c$, while Lemma 11.27.8, part 2, used (G) for $\sigma c$.

*Proof.* (1) By Theorem 11.36.5, part 1, $d_{L_0}(\tau) = \rho = 0$ with $y = x$ and $e_y = 2$. Theorem 11.36.4, part 2, gives all claims except the last three. The derivation of Proposition 11.27.11, part 4, is a derivation of $L_0$ with the values $1$ at $\tau$ and $0$ at $x$, so it is $\partial$ by (K1). The last claims are $d_{L_0}(\tau)/p$ and $d_{L_0}(x)/p$, and $d_{L_0}(x) = 2$ by Lemma 11.36.3.

(2) Theorem 11.36.5, part 2, and Theorem 11.36.4, part 2, with $\rho = 2/p$, $y = t$ and $e_y = 0$. $\square$

### What this gives for Target T7

**Corollary 11.36.7 (Target T7 two steps above the field of Corollary 6.10.17).** Let $m \ge 2$, let $F = k(x_1, \dots, x_m, t)$ be the field of Corollary 6.10.17 for $\gamma$ and $c$, and let $\mathbb{F}_1$ be the closure of $k(x_1, t)$, identified with $\mathbb{F}_c$ by $x_1 \mapsto x$ as in Lemma 11.27.2. Let $a \in k(x_1, t)$, let $s_0$ be its image in $\mathbb{F}_c$, and assume that $\mathbb{F}_c^p(s_0) = \mathbb{F}_c^p(s_1)$ for an element $s_1$ of one of the four cases of Theorem 11.36.5. Put $F' = F(a^{1/p})$.

1. $a \notin F^p$, and $F'$ is in $\mathcal{W}$ with the base $L = \mathbb{F}_1(a^{1/p})$, which is isomorphic to $\mathbb{F}_c(s_0^{1/p})$.
2. For each $b \in F' \setminus F'^p$, HR, M and a good ring hold for $F'(b^{1/p})$, and the valuation has local uniformization on it. So Target T7 and Target T7$^{\mathrm{M}}$ hold at $F'$ for each step.

Examples are $a = t$, $x_1$, $t + x_1$, $t - c'/x_1$, $t + tx_1$, $x_1 + tx_1^3$, and $t + x_1^{-2}$ for each $p$. For $a = t$ this is the field $F_1$ of Proposition 11.27.12, and for $m = 3$ it is a pair of the wild part of the cell 4 that Corollary 11.27.10 does not cover.

This statement is not in Lean. Target T7 is the Prop `Singularity.LocalUniformizationPthRootStep`, its form for M is `Singularity.PropertyMPthRootStep`, and case D of Target T7 is `Singularity.LocalUniformizationPthRootStepDefect p n`. Lean proves the form for M (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`), and the other two are stated and open.

Status: result of this project, not in a journal. No outside referee has read this proof. It is conditional on the claims that Theorem 11.27.3 uses: (UP$_1$), Theorem 6.11.8, part 1, Theorem 6.16.10, Proposition 3.50.7 and, for the wild pairs, Theorem 3.47.2 in case (a). It also uses Lemma 11.27.2 with Corollary 6.10.17, Proposition 11.27.7, part 3, with (UP$_1$), and Corollary 11.36.6 or Theorem 11.36.5 with their dependences in Sections 6.10 and 6.19. For $m = 2$ the conclusion is known from Theorem 3.48.7 (Remark 7.1.4, part 1), so it is new with respect to the literature only for $m \ge 3$. Theorem 7.14.1, part 1, a result of this project that no outside expert has read, gives the conclusion for each $m$ by another route, and this corollary does not use it. The step $F'$ itself was already covered by Corollary 11.27.4.

*Proof.* (1) The field $\mathbb{F}_c^p(s_1)$ has the degree $p$ over $\mathbb{F}_c^p$, so $s_0 \notin \mathbb{F}_c^p$ and $a \notin \mathbb{F}_1^p$. Assume $a = h^p$ with $h \in F$. Then $h$ is algebraic over $k(x_1, t)$. The field $k(x_1, t)$ is algebraically closed in the rational function field $F = k(x_1, t)(x_2, \dots, x_m)$, so $h \in k(x_1, t) \subseteq \mathbb{F}_1$, which is false. So $a \notin F^p$. By Lemma 11.27.2, $F$ is in $\mathcal{W}$ with the base $\mathbb{F}_1$, and the isomorphism $\sigma$ there is the identity. So $\sigma(a) = a$, and the hypothesis of Proposition 11.27.7, part 3, holds with the element $a$ of the base. The identification of $\mathbb{F}_1$ with $\mathbb{F}_c$ extends to the $p$-th roots in the perfect fields, as in the proof of Proposition 11.27.12, part 1, so it maps $\mathbb{F}_1(a^{1/p})$ onto $\mathbb{F}_c(s_0^{1/p})$ as valued fields. By Theorem 11.36.5, $D(\mathbb{F}_1(a^{1/p})) = \mathbb{Z}[1/p] \subseteq \mathbb{Q}$, so Proposition 11.27.7, part 3, puts $F'$ in $\mathcal{W}$ with this base.

(2) Theorem 11.27.3, part 4, for $F'$ and the element $b$.

The examples. For $a = t$ and $a = x_1$ use parts 1 and 2 of Theorem 11.36.5, for $t + x_1$, $t - c'/x_1$ and $t + tx_1$ use part 3, and for $x_1 + tx_1^3$ use part 4. For odd $p$ the element $t + x_1^{-2}$ is in part 4, and for $p = 2$ it gives the same field as $t$. The field $F(t^{1/p})$ is not a field of the towers of Corollary 11.27.10, which adjoin only roots of the $x_i$. $\square$

So Problem 11.27.13 no longer blocks the second step through $t$. Corollary 11.27.10 gives the towers of roots of the $x_i$ under (G$\infty$). The corollary above gives one more step through $t$, and through each element of the four classes, but only one: we do not know if the second step $F'(b^{1/p})$ is again in $\mathcal{W}$ for a base step $b$ of $L$. For that we would need the distances of the field $L(s^{1/p})$ for $s \in L$, a question of the same kind over $L$, and $L$ is not known to be a base field of Section 6.10.

### Examples

**Example 11.36.8 (the approximants for $p = 2$).** Let $p = 2$, and let $c$ be the sequence in $\mathbb{F}_2 \subseteq k$ with $c_j = 1$ if $j + 1$ is a power of $2$, and $c_j = 0$ otherwise. So $c = (1, 0, 1, 0, 0, 0, 1, 0, \dots)$, and
$$t = x^{-1/2} + x^{-1/8} + x^{-1/128} + \cdots, \qquad \tau = x^{-1/4} + x^{-1/16} + x^{-1/256} + \cdots.$$
A computer gives $D_n(c) = 1$ for $n \le 40$. We do not know if $D_n(c) \ne 0$ for each $n$, so we do not claim (G) for $c$. The computation below uses only $D_1, \dots, D_4 \ne 0$, through Lemma 6.10.11, part 2, and it consists of identities in $H$. The coefficients of the proof of Theorem 11.36.5 are:

| $n$ | $\lambda$ (for $\tau$) | $\mu$ | $\lambda'$ (for $x^{-1/2}$) |
|---|---|---|---|
| 1 | $(0)$ | $0$ | $(1)$ |
| 2 | $(0, 1)$ | $1$ | $(1, 0)$ |
| 3 | $(0, 1, 0)$ | $1$ | $(0, 0, 1)$ |
| 4 | $(0, 1, 0, 1)$ | $0$ | $(0, 0, 1, 0)$ |

For $n = 2$ we get $z_2 = (t^2 - Q'_1) - t^2 = 0$, since $Q'_1 = 0$ and $f' = t$. The bound is $\nu(\tau) = -1/4$, which is the bound $-1/p^2$. For $n = 3$ we get $P = w_1 = t^2 - x^{-1}$ and $f' = w_2 = t^4 - x^{-2}$, so
$$z_3 = t^2 - (t^4 - x^{-2})^2 = t^2 + t^8 + x^{-4}.$$
Here $t^2 = x^{-1} + x^{-1/4} + x^{-1/64} + \cdots$ and $t^8 = x^{-4} + x^{-1} + x^{-1/16} + x^{-1/4096} + \cdots$, so in characteristic $2$
$$z_3 = x^{-1/4} + x^{-1/16} + x^{-1/64} + x^{-1/4096} + \cdots, \qquad \nu(\tau - z_3) = -\frac{1}{64} \ge -\frac18.$$
For part 2 and $n = 3$ we have $\lambda'_0 = 0$, so $f_3 = f' = t^4 - x^{-2} = x^{-1/2} + x^{-1/32} + \cdots$. Then $\nu(f_3 - x^{-1/2}) = -1/32$, and $\nu(x^{1/2} - 1/f_3) = -1/32 + 1 = 31/32 \ge 7/8$. Both approximants are better than the theorem says.

**Example 11.36.9 (the number $\rho$ depends on the generator).** Let $p = 3$, $s_0 = t + x^{-2}$ and $s_1 = x + tx^3$. Then $s_0x^3 = s_1$ and $x^3 \in \mathbb{F}_c^3$, so $\mathbb{F}_c^3(s_0) = \mathbb{F}_c^3(s_1)$, and the two elements give the same field $L$, with $u_0 = u_1/x$. For $s_0$ we have $\alpha_0 = 1$ and $\beta_0 = -2x^{-3} = x^{-3}$, so $\rho_0 = \min(0, -1)/3 = -1/3$, in Case 2. For $s_1$ we have $\alpha_1 = x^3$ and $\beta_1 = 1 + 3tx^2 = 1$, so $\rho_1 = \min(3, 2)/3 = 2/3$, in Case 2. By Theorem 11.36.5, part 4, $d_L(u_1) = 2/3$. The derivation $E$ for $(u_1, t)$ kills $s_1 \in L^3$, so $E(x) + x^3 = 0$ and $E(x) = -x^3$. Then $\partial_{u_1}(u_0) = x^{-1}$ and $E(u_0) = -u_1E(x)/x^2 = u_1x$, and Theorem 11.36.4 gives
$$d_L(u_0) = \min\bigl(-1 + \tfrac23, \tfrac13 + 1 + 0\bigr) = -\tfrac13 = \rho_0.$$
So here the equality $d_L(u) = \rho$ holds for both generators, although $\rho$ is different for them. We do not know if the equality for one generator implies it for each generator of $\mathbb{F}_c^p(s_0)$.

### The open question

**Problem 11.36.10 (the root of a general base element).** Let $c$ satisfy (G), let $s_0 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$, $u = s_0^{1/p}$ and $L = \mathbb{F}_c(u)$. Is
$$\operatorname{dist}\bigl(s_0^{1/p}, \mathbb{F}_c^p(s_0)\bigr) = \operatorname{dist}\bigl(s_0^{1/p}, \mathbb{F}_c\bigr),$$
that is, $d_L(u) = \rho$? A weaker question that also suffices: is the supremum $\delta = \sup_{f \in L}|du + f\,dy|$ either not attained or rational?

This statement is not in Lean. The general statements that it serves are `Singularity.LocalUniformizationWildCorankOne p 3`, proved in Lean with no named hypothesis (tamnd/singularity-lean#1065), and `Singularity.StepByPthRootProblem p m`, proved in Lean for each $m$ with no named hypothesis (tamnd/singularity-lean#1035). These Lean proofs go through Theorem 7.14.1 and do not decide Problem 11.36.10.

Status: answered in Section 11.41, given the claims of Sections 6.10 and 6.19. The weaker question has a positive answer: $\delta = \rho \in \mathbb{Z}[1/p]$ for each $s_0$ (Corollary 11.41.2). The question as stated depends on the generator: it has a negative answer for some generators (Proposition 11.41.10), and each field $L$ has a generator in the T-class or the X-class of Theorem 11.36.5 (Corollary 11.41.7). For $s_0 = t + t^2/x$ with $p$ odd the equality holds (Example 11.41.12). Theorem 11.36.5 answers it positively for four classes, which contain $t$, $x$ and the elements of Corollary 11.36.7.

A positive answer to either question gives $D(L) \subseteq \mathbb{Q}$ for each $s_0$ (Theorem 11.36.4), and with Proposition 11.27.7, part 3, it shows that each base step from the base $\mathbb{F}_c$ itself stays in $\mathcal{W}$, given the claims. Later base steps need more (Problem 11.41.14, answered in Section 11.43, given the claims). It is the general question of Problem 11.27.13 in a sharper form, because it names one distance. This section did not decide it for a simple element such as $s_0 = t + t^2/x$ with $p$ odd. Example 11.41.12 decides it: the element has a generator in the T-class, and the equality holds. For $p = 2$ the element is in the X-class: $s_0(x/t)^2 = x^2/t + x$, with $(x/t)^2 \in \mathbb{F}_c^2$ and $\nu(x^2/t) = 2 + 1/2 > 2$, so $\mathbb{F}_c^2(s_0) = \mathbb{F}_c^2(x + x^2/t)$ and Theorem 11.36.5, part 4, applies.

What fails in general. The approximants of Theorem 11.36.5 rewrite the series $\omega(b)$ of Lemma 6.10.11 through $s_1$, by the substitution of $s_1$ for $t$ or for $x$. This works when $s_1$ is $t$ or $x$ up to a small term. For a general $s_0$ the root $u$ is a general element of $\mathbb{F}_c^{1/p}$, and we have no expansion of it in powers of $s_0$ with coefficients in $\mathbb{F}_c^p$ whose truncations converge to the bound $\rho$.

What would remain. Even with a positive answer, the fields $F'(b^{1/p})$ of Corollary 11.36.7 need not be in $\mathcal{W}$, Problem 11.9.5 and (UP$_3$) stay open, and the steps of Example 11.27.6 stay outside the class.

### Exercises

1. Let $p = 3$. For $s_0 = t + x$, $t - 1/x$, $x + tx^3$ and $t + x^{-2}$, compute $\alpha$, $\beta$ and $\rho$, decide between Case 1 and Case 2, and find the part of Theorem 11.36.5 that applies.
2. In Example 11.36.8, check $z_3 = t^2 + t^8 + x^{-4}$ and $\nu(\tau - z_3) = -1/64$, and check $\nu(x^{1/2} - 1/f_3) = 31/32$.
3. Let $s_0, s_1 \in \mathbb{F}_c \setminus \mathbb{F}_c^p$ with $\alpha_i = \bar D_ts_i$ and $\beta_i = \bar D_xs_i$. Show that $\mathbb{F}_c^p(s_0) = \mathbb{F}_c^p(s_1)$ if and only if $\alpha_0\beta_1 = \beta_0\alpha_1$.
4. In $L_0$, show that the derivation $E$ of Corollary 11.36.6 is $\partial/\partial x$ on $k(x, \tau)$. Compute $d_{L_0}(x^{-1})$ and $d_{L_0}(\tau x)$.
5. Let $p = 2$. Show that $\mathbb{F}_c^2(t + x^{-2}) = \mathbb{F}_c^2(t)$. Let $p$ be odd, and put $j' = (p - 1)/2$. Show that $(t + x^{-2})^{j'}x^p = x + b''$ with $\nu(b'') = 3 - 1/p$.

### What this section does not prove

- It does not answer the general question of Problem 11.27.13. It reduces it to Problem 11.36.10 and proves it for four classes. We did not decide the element $t + t^2/x$ for odd $p$ (for $p = 2$ it is in the X-class).
- It does not find an irrational distance. No field $\mathbb{F}_c(s_0^{1/p})$ with an irrational distance is known to us.
- It does not prove that the fields $F'(b^{1/p})$ of Corollary 11.36.7 are in $\mathcal{W}$. So it gives Target T7 two steps deep, and not in the whole tower over $F$.
- It does not prove (UP$_3$), T3($3$), Problem 11.9.5 or Problem 11.9.9 in general.
- It gives nothing new for $m = 2$. Then the pairs lie in the cell 1, and Theorem 3.48.7, through [CP19] and [CJS20], gives M and local uniformization (Remark 7.1.4, part 1).
- It is not a result without hypotheses. It depends on claims with written proofs that no outside referee has read: Lemma 6.10.11, Theorem 6.10.15, Corollary 6.10.17, the results of Section 6.19 (Proposition 6.19.3 through Proposition 6.15.10, Lemma 6.19.6, Corollary 6.19.9, Lemma 6.19.16, Theorem 6.19.19 and (E4)), and for Corollary 11.36.7 the claims of Theorem 11.27.3, among them (UP$_1$) and Theorem 3.47.2 in case (a).
- It does not give a formula for the derivation $E$. Its existence comes from (K1), and its bound from the norm.

### Status

- Lemmas 11.36.1 to 11.36.3, Theorem 11.36.4, Theorem 11.36.5, Corollaries 11.36.6 and 11.36.7 and Examples 11.36.8 and 11.36.9 are results of this project, proved here from earlier claims of this handbook. Result of this project, not in a journal. No outside referee has read this proof.
- Corollary 11.36.6 answers the first question of Problem 11.27.13 positively, given the claims of Sections 6.10 and 6.19. The general question is reduced to Problem 11.36.10, which is open in this handbook.
- Corollary 11.36.7 gives new cases of Target T7 and Target T7$^{\mathrm{M}}$ for $m \ge 3$, given the claims that Theorem 11.27.3 uses. For $m = 2$ the conclusion is known via Theorem 3.48.7. For each $m$, Theorem 7.14.1, part 1, a result of this project that no outside expert has read, also gives HR, M and local uniformization for these fields by another route, and Corollary 11.36.7 does not use it. We know no result in the literature that gives local uniformization for these pairs with $m \ge 3$: [CP19] and [CJS20] are in dimension at most $3$, the pairs are not Abhyankar pairs, so [KK05] does not apply, and [Tem13] gives local uniformization only after a finite purely inseparable extension.
- The approximants of Theorem 11.36.5, parts 1 and 2, for $p \in \{2, 3, 5\}$, also over $\mathrm{GF}(9)$, and $n \le 6$, part 3 for $t - c'/x$ with $c' = \pm 1$ and $n \le 6$, parts 3 and 4 for $t + x$, $t + tx$ and $x + tx^3$ with $p \in \{2, 3\}$ and $n \le 4$ (truncated Hahn series), the numbers of Example 11.36.8, the identity of Example 11.36.9 and the numbers of Exercises 1 and 5 were checked by a computer with sympy. The script is `the-distances-after-the-root-of-a-base-element_check.py`. This check is part of this project. It is not an outside referee.
- Nothing in this section is in Lean. Lemma 6.19.6, part 2, which Theorem 11.36.4 uses, has the Lean form `Singularity.norm_smul_add_smul_eq_max`. The general statements are `Singularity.LocalUniformizationWildCorankOne p 3` for Problem 11.9.5, `Singularity.StepByPthRootProblem p m` for (UP$_m$), `Singularity.LocalUniformizationPthRootStep` for Target T7, `Singularity.LocalUniformizationPthRootStepDefect p n` for its case D, and `Singularity.PropertyMPthRootStep p m` for Target T7$^{\mathrm{M}}$. They are stated. `StepByPthRootProblem p m` (tamnd/singularity-lean#1035), `LocalUniformizationWildCorankOne p 3` (tamnd/singularity-lean#1065) and `Singularity.PropertyMPthRootStep p m` (`Singularity.T7OpenProblems.propertyMPthRootStep_holds`) are proved with no named hypothesis, and the others are open.

### Notes and references

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Mentioned: distances of elements to subfields, in the sense used by Sections 6.15 and 6.19.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005). Mentioned: the pairs of Corollary 11.36.7 are not Abhyankar pairs, so the theorem does not apply to them.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv 1412.0868. Used: through Theorem 3.48.7 for (UP$_1$), and for the pairs with $m = 2$ through Remark 7.1.4, part 1.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, arXiv 0905.2191, Lecture Notes in Math. 2270. Used: with [CP19], through Theorem 3.48.7.
- [Gir83] J. Giraud, Forme normale d'une fonction sur une surface de caractéristique positive, Bull. Soc. Math. France 111 (1983). Mentioned: the second route to (UP$_1$), through Corollary 6.13.10.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Mentioned: it gives local uniformization after a finite purely inseparable extension, and not for the pairs of this section as they are.
- The reduction to the distance of one root and the explicit approximants are the devices of this section. The comparison $d_L(u) \le \operatorname{dist}(u, \mathbb{F}_c)$ is elementary, and we do not claim that the idea is new.
