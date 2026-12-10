---
title: The tower with an alternating base
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The tower with an alternating base

This section decides the existence question of Problem 6.26.30, which Section 6.28 states again as Problem 6.28.17. We give a rational complete field $\mathbb{F}$ of rational rank $2$ of the analytic regime with the value group $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}[1/p]w_2$. So $\Gamma = p\Gamma$ and $s_{\mathbb{F}} = 0$. The field has the essential rank $2$, and it has an element $t \notin \mathbb{F}^p$ whose distance $d(t)$ to $\mathbb{F}^p$ lies outside $\Gamma \otimes \mathbb{Q}$ (Theorem 6.31.10). So Problem 6.26.30 has the answer yes. The field is the closure of $k(x_1, x_2, t)$ in a Hahn field. The element $t$ is a tower in the sense of Section 6.20, but the base variable of the tower alternates between $x_1$ and $x_2$: the tails $y_i$ of $t$ satisfy $y_i^{p^{g_i}} = z_i(1 + y_{i+1})$ with $z_i \in \{x_1, x_2\}$. If $z_i = x_1$ for each $i$, then $t$ is the tower of Section 6.20 in the variable $x_1$, and under the hypotheses of Proposition 6.28.12 the closure of $k(x_1, x_2, t)$ has the essential rank $1$. The alternation puts unbounded powers of $p$ in the denominators of both coordinates of the value group. So the value group is $p$-divisible, and Proposition 6.26.8, part 2, gives the essential rank $2$.

The section proves the following. Lemma 6.31.1 gives the series and the Frobenius relation of the tower. Propositions 6.31.2 to 6.31.6 show that $\mathbb{F}$ is a rational complete field of rational rank $2$ of the analytic regime in the open class, with $s_{\mathbb{F}} = 0$ and essential rank $2$. Proposition 6.31.7 computes $d(t) = A + Bw_2$, where the real numbers $A$ and $B$ depend only on the data of the tower. Lemma 6.31.8 gives an explicit choice of the data, and Lemma 6.31.9 shows $d(t) \notin \Gamma \otimes \mathbb{Q}$. Theorem 6.31.10 collects these facts. Proposition 6.31.11 bounds the distances of $x_1$ and $x_2$. Corollary 6.31.12 shows that the value group, together with $s$ and the essential rank, does not decide whether the distances lie in $\Gamma \otimes \mathbb{Q}$. Corollary 6.31.13 gives a field of rational rank $3$ in the open class with essential rank $2$ and a mixed tie. Proposition 6.31.14 shows that $\mathbb{F}$ is not one of the earlier fields of the chapter, also after a change of the scale of the valuation.

The section does not do more than this. It does not prove (UP) for $\mathbb{F}$: for a field of rational rank $2$, (UP) is (U2), with its status. It does not decide the ties over this base beyond the one mixed tie of Corollary 6.31.13, and it does not prove (UP) for the field of rational rank $3$ of that corollary. It does not compute $d(x_1)$ and $d(x_2)$. It does not decide Problems 6.28.18 and 6.28.20, and it gives no field of the kind of Problem 6.26.30 with $s = 1$. It proves no case of (UP) for a general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. It proves no case of local uniformization or of resolution of singularities, and resolution of singularities in characteristic $p$ in dimension $4$ and higher is not solved.

### The setting and the notation

We use the conventions of Sections 6.10, 6.11, 6.16, 6.20, 6.26 and 6.28. So $k$ is algebraically closed of characteristic $p > 0$. For a set $S$ in a valued field and an element $c$ we put $\operatorname{dist}(c, S) = \sup_{a \in S}\nu(c - a)$, as in Section 6.10. For a valued field $L$ we write $d_L(h) = d(h) = \operatorname{dist}(h, L^p)$, $\Gamma_L$ for the value group, $s_L = \dim_{\mathbb{F}_p}\Gamma_L/p\Gamma_L$, and $D_L$ for the set of the distances $d_L(h)$ with $h \in L \setminus L^p$, as in Section 6.28. For a subgroup $\Gamma \subseteq \mathbb{R}$ we identify $\Gamma \otimes \mathbb{Q}$ with the subgroup $\mathbb{Q}\Gamma$ of $\mathbb{R}$. A field $L \subseteq L'$ with the restriction of the valuation has the value group $\Gamma_L \subseteq \Gamma_{L'}$, and we use the same letter $\nu$ for the valuation on all fields of the section.

We recall Definition 6.11.7. Let $m \ge 1$. A *rational complete field of rational rank $m$* is a valued field $(\mathbb{F}, \nu)$ with $k \subseteq \mathbb{F}$ such that $\mathbb{F}$ is complete, $\nu$ has rank one and is trivial on $k$, the residue field is $k$, the value group has the rational rank $m$, and there are $T, X_1, \dots, X_m \in \mathbb{F}$, algebraically independent over $k$, such that $\nu(X_1), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$ and $k(T, X)$ is dense in $\mathbb{F}$. Then $(T, X)$ is a *rational coordinate system*, or a *system*, of $\mathbb{F}$. The field is *of the analytic regime* if $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$. It is in the *open class* if $s_{\mathbb{F}} < m$ (Section 6.12). The *essential rank* $\operatorname{er}(\mathbb{F})$ is the number of Definition 6.26.5: for a system $(T, X)$ and a set $I \subseteq \{1, \dots, m\}$ with $I \ne \emptyset$, the set $I$ is essential if the rational rank of $\Gamma_{k(T, X_I)}$ is $|I|$, and $\operatorname{er}(\mathbb{F})$ is the least $|I|$ over all systems and all essential sets.

We use these facts of other sections. (F4) of Section 6.1: if $L | K$ is a finite extension of valued fields, then $[L : K] \ge e(L | K)f(L | K)$, and a dense subfield has the same value group and the same residue field. In particular the index $e(L | K) = [\Gamma_L : \Gamma_K]$ is at most $[L : K]$, so $[L : K]!\,\Gamma_L \subseteq \Gamma_K$. Lemma 6.10.1, with the variable of the Hahn field written $\varpi$: for a perfect field $k$ and a subgroup $G \subseteq \mathbb{R}$ the Hahn field $H = k((\varpi^G))$ of the formal sums $\sum_\gamma a_\gamma\varpi^\gamma$ with $a_\gamma \in k$ and well ordered support, with $\nu(w) = \min\operatorname{supp}(w)$, is a field with a valuation of rank one, trivial on $k$, with the value group $G$ and the residue field $k$ (part 1); $H$ is complete (part 2); $(\sum_\gamma a_\gamma\varpi^\gamma)^p = \sum_\gamma a_\gamma^p\varpi^{p\gamma}$ (part 3); and for $k$ algebraically closed, a completion $\Omega_H$ of an algebraic closure of $H$ is algebraically closed, and $\nu$ has exactly one extension to the algebraic closure (part 5). The other statements that the proofs use are quoted in the proofs, with the hypotheses that we check.

The letter $s$ in $s_i(l)$ below is not the invariant $s_L$, as in Section 6.20. The letter $y$ with an index, $y_i$, denotes a tail of the tower and not the variable of the Hahn field. In Corollary 6.31.13 we write $Y$ for a spectator coordinate of Definition 6.16.2.

### The data and the hypotheses

Fix a prime $p$ and an algebraically closed field $k$ of characteristic $p$. The *data* are integers $g_i \ge 1$ and letters $z_i \in \{x_1, x_2\}$ for $i \ge 0$, and a real number $w_2 > 0$ with $w_2 \notin \mathbb{Q}$. Put $c_i = 1$ if $z_i = x_1$, and $c_i = w_2$ if $z_i = x_2$. Put $G = \mathbb{Z}[1/p] + \mathbb{Z}[1/p]w_2 \subseteq \mathbb{R}$. The sum is direct, because $w_2 \notin \mathbb{Q}$. Let $H = k((\varpi^G))$ be the Hahn field of Lemma 6.10.1, and let $\Omega = \Omega_H$ be as in Lemma 6.10.1, part 5. Put $x_1 = \varpi^1$ and $x_2 = \varpi^{w_2}$, so $\nu(x_1) = 1$, $\nu(x_2) = w_2$ and $\nu(z_i) = c_i$.

As in Section 6.20, put $n_0 = 0$, $n_r = g_0 + \dots + g_{r-1}$ for $r \ge 1$, and $s_i(l) = g_i + \dots + g_{i+l-1}$ for $l \ge 0$, so $s_i(0) = 0$ and $s_i(l) \ge l$. For $i \ge 0$ and $r \ge 0$ put
$$e_i(r) = \sum_{l=0}^{r-1}p^{-s_i(l+1)}c_{i+l}, \qquad \delta_i = \lim_{r \to \infty}e_i(r), \qquad y_i = \sum_{r \ge 1}\varpi^{e_i(r)}.$$
So $e_i(0) = 0$. Put $t = y_0$, $\delta = \delta_0$ and $K = k(x_1, x_2)$, and let $\mathbb{F}$ be the closure of $k(x_1, x_2, t)$ in $H$. Since $s_0(l+1) = n_{l+1}$, we have $\delta = A + Bw_2$ with
$$A = \sum_{l \ge 0,\ z_l = x_1}p^{-n_{l+1}}, \qquad B = \sum_{l \ge 0,\ z_l = x_2}p^{-n_{l+1}}.$$
The numbers $A$ and $B$ depend only on the sequences $(g_i)$ and $(z_i)$, and not on $w_2$. We put $\kappa = \max(1, w_2)/(p - 1)$. If $z_i = x_1$ for each $i$, then $e_i(r)$, $\delta_i$ and $y_i$ are the numbers $E_i(r)$, $\alpha_i$ and the elements $y_i$ of Section 6.20, with $x = x_1$, and $\delta = A = \alpha$.

We name three hypotheses on the data. Each statement names the hypotheses that it uses. A statement that names none of them uses none of them.

- (AB1) The set $\{g_i : z_i = x_1\}$ is unbounded, and the set $\{g_i : z_i = x_2\}$ is unbounded.
- (AB2) For each $M \ge 1$ there is $j \ge 1$ with $z_j = z_0$, $g_j > g_0$, and $(g_{j+l}, z_{j+l}) = (g_l, z_l)$ for $1 \le l \le M$.
- (AB3) $A \notin \mathbb{Q}$ or $B \notin \mathbb{Q}$, and $w_2 \notin \mathbb{Q}(A, B)$.

The hypothesis (AB2) is the analog of the property (R) of Section 6.20, which asks for each $M \ge 1$ an index $j \ge 1$ with $g_j > g_0$ and $g_{j+l} = g_l$ for $1 \le l \le M$. Besides the conditions of (R), (AB2) has conditions on the letters: $z_j = z_0$ and $z_{j+l} = z_l$ for $1 \le l \le M$.

The *dyadic data* are as follows. For an integer $l \ge 1$, $v_2(l)$ is the exponent of $2$ in $l$, for each prime $p$, as in Section 6.20. Put $g_0 = 1$ and $z_0 = x_1$. For $l \ge 1$ put $g_l = 1 + v_2(l)$, and put $z_l = x_1$ if $v_2(l)$ is even and $z_l = x_2$ if $v_2(l)$ is odd. So $g_0, \dots, g_8 = 1, 1, 2, 1, 3, 1, 2, 1, 4$ and $z_0, \dots, z_8 = x_1, x_1, x_2, x_1, x_1, x_1, x_2, x_1, x_2$. The sequence $(g_i)$ is the sequence of Example 6.20.11, part 2. For the dyadic data we take any real number $w_2 > 0$ outside the countable field $\mathbb{Q}(A, B)$.

### The tower and its value group

**Lemma 6.31.1 (the series and the Frobenius relation).** Let the data be as above. No hypothesis (AB1) to (AB3) is used.

1. For each $i$ the sequence $e_i(r)$ is strictly increasing in $r$, and $e_i(r) < \delta_i \le \kappa$ for each $r$. Each $y_i$ lies in $H$, and $\nu(y_i) = e_i(1) = p^{-g_i}c_i < \delta_i$.
2. $p^{g_i}e_i(r) = c_i + e_{i+1}(r - 1)$ for $r \ge 1$. So $y_i^{p^{g_i}} = z_i(1 + y_{i+1})$ and $\delta_i = p^{-g_i}(c_i + \delta_{i+1})$.
3. For $j \ge 0$ and $r \ge j$ we have $e_0(r) = e_0(j) + p^{-n_j}e_j(r - j)$. So $\delta = e_0(j) + p^{-n_j}\delta_j$.
4. For $j \ge 0$ put $t_j = \sum_{r=1}^{j}\varpi^{e_0(r)}$ and $m_j = \prod_{l < j}z_l^{p^{n_j - n_{l+1}}}$. Then $t_j^{p^{n_j}} \in k[x_1, x_2]$, $m_j \in k[x_1, x_2]$, $\nu(m_j) = p^{n_j}e_0(j)$, $(t - t_j)^{p^{n_j}} = m_jy_j$ and $\nu(t - t_j) = e_0(j+1)$. So $y_j = m_j^{-1}(t^{p^{n_j}} - t_j^{p^{n_j}}) \in k(x_1, x_2, t)$.
5. Let $i, i' \ge 0$ and $M \ge 1$, and assume $(g_{i+l}, z_{i+l}) = (g_{i'+l}, z_{i'+l})$ for $0 \le l \le M - 1$. Then $\nu(y_i - y_{i'}) > e_i(M)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.10.1, parts 1 and 3, with their status. Parts 2 and 4 extend Lemma 6.20.1, parts 1 to 3, to letters that alternate.

This statement is not in Lean.

*Proof.* (1) The step from $e_i(r)$ to $e_i(r+1)$ adds the number $p^{-s_i(r+1)}c_{i+r}$, which is positive. So the sequence is strictly increasing, and its limit $\delta_i$ is larger than each term. Each $c_l$ is at most $\max(1, w_2)$, and $s_i(l+1) \ge l + 1$. So $e_i(r) \le \max(1, w_2)\sum_{l \ge 0}p^{-(l+1)} = \max(1, w_2)/(p - 1) = \kappa$, and so $\delta_i \le \kappa$. Each $e_i(r)$ is a sum of elements $p^{-a}$ and $p^{-a}w_2$ of $G$, so it lies in $G$. The support of $y_i$ is the strictly increasing sequence $e_i(1) < e_i(2) < \dots$. Each subset of it that is not empty has a least element, so the support is well ordered, and $y_i \in H$ by Lemma 6.10.1, part 1. All coefficients of $y_i$ are $1$, so $\nu(y_i)$ is the least exponent $e_i(1) = p^{-s_i(1)}c_i = p^{-g_i}c_i$. It is less than $\delta_i$.

(2) We have $s_i(1) = g_i$, and $s_i(l+1) = g_i + s_{i+1}(l)$ for $l \ge 1$. So
$$p^{g_i}e_i(r) = c_i + \sum_{l=1}^{r-1}p^{-s_{i+1}(l)}c_{i+l} = c_i + \sum_{l'=0}^{r-2}p^{-s_{i+1}(l'+1)}c_{i+1+l'} = c_i + e_{i+1}(r-1).$$
Apply Lemma 6.10.1, part 3, $g_i$ times. All coefficients are $1$, and $1^p = 1$. So $y_i^{p^{g_i}} = \sum_{r \ge 1}\varpi^{p^{g_i}e_i(r)} = \sum_{r \ge 1}\varpi^{c_i + e_{i+1}(r-1)}$. The term with $r = 1$ is $\varpi^{c_i}$, because $e_{i+1}(0) = 0$. So $y_i^{p^{g_i}} = \varpi^{c_i}\bigl(1 + \sum_{r' \ge 1}\varpi^{e_{i+1}(r')}\bigr) = z_i(1 + y_{i+1})$, because $\varpi^{c_i} = z_i$. The relation for $\delta_i$ is the limit of the relation for $e_i(r)$ as $r \to \infty$.

(3) For $l \ge j$ we have $s_0(l+1) = n_{l+1} = n_j + (g_j + \dots + g_l) = n_j + s_j(l - j + 1)$. Split the sum that defines $e_0(r)$ into the terms with $l < j$ and the terms with $j \le l \le r - 1$. The first part is $e_0(j)$. The second part is $p^{-n_j}\sum_{l'=0}^{r-j-1}p^{-s_j(l'+1)}c_{j+l'} = p^{-n_j}e_j(r - j)$. The relation for $\delta$ is the limit as $r \to \infty$.

(4) Let $1 \le r \le j$. Then $p^{n_j}e_0(r) = \sum_{l<r}p^{n_j - n_{l+1}}c_l$, and $n_j - n_{l+1} \ge 0$ because $l + 1 \le j$. So $\varpi^{p^{n_j}e_0(r)} = \prod_{l<r}\varpi^{p^{n_j - n_{l+1}}c_l} = \prod_{l<r}z_l^{p^{n_j - n_{l+1}}}$ is a monomial in $x_1, x_2$. By Lemma 6.10.1, part 3, applied $n_j$ times, $t_j^{p^{n_j}}$ is the sum of these monomials for $1 \le r \le j$, so it lies in $k[x_1, x_2]$. The case $r = j$ gives $m_j = \varpi^{p^{n_j}e_0(j)}$, so $m_j \in k[x_1, x_2]$ and $\nu(m_j) = p^{n_j}e_0(j)$. For $j = 0$ we have $t_0 = 0$ and $m_0 = 1$. By part 3,
$$t - t_j = \sum_{r > j}\varpi^{e_0(r)} = \sum_{r' \ge 1}\varpi^{e_0(j) + p^{-n_j}e_j(r')}.$$
Its least exponent is $e_0(j) + p^{-n_j}e_j(1) = e_0(j+1)$, by part 3 with $r = j + 1$. So $\nu(t - t_j) = e_0(j+1)$. By Lemma 6.10.1, part 3, applied $n_j$ times, $(t - t_j)^{p^{n_j}} = \sum_{r' \ge 1}\varpi^{p^{n_j}e_0(j) + e_j(r')} = m_jy_j$. In characteristic $p$ we have $(t - t_j)^{p^{n_j}} = t^{p^{n_j}} - t_j^{p^{n_j}}$. Since $m_j \ne 0$ and $m_j, t_j^{p^{n_j}} \in k[x_1, x_2]$, we get $y_j = m_j^{-1}(t^{p^{n_j}} - t_j^{p^{n_j}}) \in k(x_1, x_2, t)$.

(5) The number $e_i(r)$ depends only on the pairs $(g_{i+l}, c_{i+l})$ with $l < r$, and $c_{i+l}$ depends only on $z_{i+l}$. So $e_i(r) = e_{i'}(r)$ for $r \le M$. In $y_i - y_{i'}$ the terms $\varpi^{e_i(r)}$ and $\varpi^{e_{i'}(r)}$ with $r \le M$ cancel. Each other exponent of $y_i$ or of $y_{i'}$ is at least $e_i(M+1)$ or at least $e_{i'}(M+1)$. By part 1, both numbers are larger than $e_i(M) = e_{i'}(M)$. If $y_i = y_{i'}$, then $\nu(y_i - y_{i'}) = \infty$. In each case $\nu(y_i - y_{i'}) > e_i(M)$. $\square$

**Proposition 6.31.2 (the distance of $t$ to the algebraic closure of the base).** Assume that the set $\{g_i : i \ge 0\}$ is unbounded. This follows from (AB1). Let $\tilde K$ be the algebraic closure of $K = k(x_1, x_2)$ in $\Omega$.

1. $\Gamma_K = \mathbb{Z} + \mathbb{Z}w_2$, and $x_1, x_2$ are algebraically independent over $k$.
2. For each $a \in \tilde K$ we have $\nu(t - a) < \delta$.
3. $\operatorname{dist}(t, \tilde K) = \delta$, and the distance is not attained. The element $t$ is transcendental over $K$. So $x_1, x_2, t$ are algebraically independent over $k$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is the analog of Proposition 6.20.6. It depends on Lemma 6.31.1, on Lemma 6.10.1, parts 1, 3 and 5, and on (F4), with their status.

This statement is not in Lean.

*Proof.* (1) The monomials $x_1^ax_2^b$ with $a, b \ge 0$ have the values $a + bw_2$. These values are pairwise different, because $w_2 \notin \mathbb{Q}$. In a nonzero polynomial $f \in k[x_1, x_2]$ the monomials with a nonzero coefficient have pairwise different values, so $\nu(f)$ is the least of these values. In particular $\nu(f) \ne \infty$, so $f \ne 0$ in $H$. This shows that $x_1, x_2$ are algebraically independent over $k$. It also shows that $\nu(k[x_1, x_2] \setminus \{0\})$ is the set of the numbers $a + bw_2$ with $a, b \ge 0$. The value of a quotient $f/f'$ of two nonzero polynomials is the difference $\nu(f) - \nu(f')$ of two such numbers. It lies in $\mathbb{Z} + \mathbb{Z}w_2$, and each element of $\mathbb{Z} + \mathbb{Z}w_2$ is such a difference. So $\Gamma_K = \mathbb{Z} + \mathbb{Z}w_2$.

(2) Let $a \in \tilde K$, and assume $\nu(t - a) \ge \delta$. Let $n = [K(a) : K]$, which is finite. For $j \ge 1$ put $\tilde y_j = m_j^{-1}(a^{p^{n_j}} - t_j^{p^{n_j}})$. By Lemma 6.31.1, part 4, $m_j$ and $t_j^{p^{n_j}}$ lie in $K$, so $\tilde y_j \in K(a)$. Also by Lemma 6.31.1, part 4, $\tilde y_j - y_j = m_j^{-1}(a^{p^{n_j}} - t^{p^{n_j}}) = m_j^{-1}(a - t)^{p^{n_j}}$. So
$$\nu(\tilde y_j - y_j) \ge p^{n_j}\delta - p^{n_j}e_0(j) = \delta_j,$$
by Lemma 6.31.1, part 3. By Lemma 6.31.1, part 1, $\nu(y_j) = p^{-g_j}c_j < \delta_j$. So $\nu(\tilde y_j) = \nu(y_j) = p^{-g_j}c_j$. By (F4), $n!\,\Gamma_{K(a)} \subseteq \Gamma_K = \mathbb{Z} + \mathbb{Z}w_2$. So $n!\,p^{-g_j}c_j \in \mathbb{Z} + \mathbb{Z}w_2$. The element $c_j$ is $1$ or $w_2$, and the group $\mathbb{Z} + \mathbb{Z}w_2$ is free with the basis $1, w_2$. So $n!\,p^{-g_j}$ is an integer, that is, $p^{g_j}$ divides $n!$. This holds for each $j \ge 1$. The $g_j$ with $j \ge 1$ are unbounded, and $n!$ is fixed. This is a contradiction.

(3) Let $j \ge 1$. The element $t_j$ lies in $H \subseteq \Omega$, and $t_j^{p^{n_j}} \in K$ by Lemma 6.31.1, part 4. So $t_j$ is algebraic over $K$, and $t_j \in \tilde K$. By Lemma 6.31.1, part 4, $\nu(t - t_j) = e_0(j+1)$, and $e_0(j+1)$ tends to $\delta$ as $j \to \infty$. Together with part 2 this gives $\operatorname{dist}(t, \tilde K) = \delta$, and the distance is not attained. If $t$ were algebraic over $K$, then $a = t$ would lie in $\tilde K$ with $\nu(t - a) = \infty \ge \delta$, against part 2. So $t$ is transcendental over $K$, and with part 1 the elements $x_1, x_2, t$ are algebraically independent over $k$. $\square$

**Proposition 6.31.3 (the value group and the residue field).** Assume (AB1). Then $\mathbb{F}$ is complete, $\nu$ has rank one on $\mathbb{F}$ and is trivial on $k$, the residue field of $\mathbb{F}$ is $k$, and
$$\Gamma_{\mathbb{F}} = G = \mathbb{Z}[1/p] \oplus \mathbb{Z}[1/p]w_2.$$
So $\Gamma_{\mathbb{F}} = p\Gamma_{\mathbb{F}}$, $s_{\mathbb{F}} = 0$, and the rational rank of $\Gamma_{\mathbb{F}}$ is $2$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.31.1, parts 1 and 4, on Lemma 6.10.1, parts 1 and 2, and on (F4), with their status.

This statement is not in Lean.

*Proof.* The field $H$ is complete by Lemma 6.10.1, part 2. The field $\mathbb{F}$ is closed in $H$, so it is complete. The valuation has values in $\mathbb{R}$ and is not trivial on $\mathbb{F}$, because $\nu(x_1) = 1$, so it has rank one. It is trivial on $k$. The residue field of $\mathbb{F}$ contains $k$ and lies in the residue field $k$ of $H$ (Lemma 6.10.1, part 1), so it is $k$. By (F4), $\Gamma_{\mathbb{F}}$ is the value group of its dense subfield $E = k(x_1, x_2, t)$. This field lies in $H$, whose value group is $G$, so $\Gamma_{\mathbb{F}} \subseteq G$. By Lemma 6.31.1, part 4, each $y_j$ lies in $E$, so $p^{-g_j}c_j = \nu(y_j) \in \Gamma_{\mathbb{F}}$ by Lemma 6.31.1, part 1. Let $N \ge 1$. By (AB1) there are indices $j, j'$ with $c_j = 1$, $c_{j'} = w_2$, $g_j \ge N$ and $g_{j'} \ge N$. Then $p^{-N} = p^{g_j - N}\cdot p^{-g_j} \in \Gamma_{\mathbb{F}}$ and $p^{-N}w_2 = p^{g_{j'} - N}\cdot p^{-g_{j'}}w_2 \in \Gamma_{\mathbb{F}}$. These elements for all $N$ generate $G$, so $G \subseteq \Gamma_{\mathbb{F}}$. The sum $G = \mathbb{Z}[1/p] + \mathbb{Z}[1/p]w_2$ is direct because $w_2 \notin \mathbb{Q}$. We have $pG = G$, because $p\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$. So $\Gamma_{\mathbb{F}}/p\Gamma_{\mathbb{F}} = 0$ and $s_{\mathbb{F}} = 0$. The elements $1, w_2$ of $G$ are linearly independent over $\mathbb{Q}$, and $\mathbb{Q}G = \mathbb{Q} + \mathbb{Q}w_2$, so the rational rank is $2$. $\square$

### The analytic regime and the essential rank

**Proposition 6.31.4 (the distance of a coordinate to the algebraic closure of the other two).** Assume (AB1). Let $\{a, b\} = \{1, 2\}$, put $\gamma_a = \nu(x_a)$ and $\gamma_b = \nu(x_b)$, and let $L_a = k(x_b, t)$. Let $\tilde L_a$ be the algebraic closure of $L_a$ in $\Omega$. Then $\nu(x_a - \rho) < \gamma_a + \kappa$ for each $\rho \in \tilde L_a$. So $\delta'_a = \operatorname{dist}(x_a, \tilde L_a) \le \gamma_a + \kappa$ is finite. The element $x_a$ is transcendental over $L_a$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is the analog of Theorem 6.20.13. It depends on Proposition 6.31.2, Lemma 6.31.1, Lemma 6.10.1, parts 1 and 5, (F4), and Volume 3, Definition 2.2.3 and Corollary 2.2.4, with their status.

This statement is not in Lean.

*Proof.* By Proposition 6.31.2, part 3, the elements $x_1, x_2, t$ are algebraically independent over $k$. So $x_a$ is transcendental over $L_a$, and $L_a$ has the transcendence degree $2$ over $k$.

Step 1: the value group of $L_a$. The group $\Gamma_{L_a}$ lies in $G$, so its rational rank is at most $2$. It contains $\gamma_b \ne 0$, so its rational rank is $1$ or $2$. The residue field of $L_a$ contains $k$ and lies in the residue field $k$ of $H$, so it is $k$. We use Volume 3, Definition 2.2.3: a valuation $v$ of a function field $L/k$ is an Abhyankar valuation if $\operatorname{rr}\Gamma_v + \operatorname{trdeg}(Lv/k) = \operatorname{trdeg}(L/k)$. We use Volume 3, Corollary 2.2.4: if $v$ is an Abhyankar valuation of a function field $L/k$ with the rational rank $r$, then $\Gamma_v \cong \mathbb{Z}^r$ as a group. The field $L_a$ is finitely generated over $k$, and $\nu$ is trivial on $k$. If the rational rank of $\Gamma_{L_a}$ is $2$, then $2 + \operatorname{trdeg}(k/k) = 2 = \operatorname{trdeg}(L_a/k)$. So $\nu$ is an Abhyankar valuation of $L_a/k$, and Corollary 2.2.4 gives $\Gamma_{L_a} \cong \mathbb{Z}^2$. So $\Gamma_{L_a}$ is generated by two elements of $G$. Each element of $G$ lies in $p^{-N}(\mathbb{Z} + \mathbb{Z}w_2)$ for some $N$, so there is $N \ge 0$ with $\Gamma_{L_a} \subseteq p^{-N}(\mathbb{Z} + \mathbb{Z}w_2)$. If the rational rank of $\Gamma_{L_a}$ is $1$, then each element of $\Gamma_{L_a}$ is a rational multiple of $\gamma_b$, so $\Gamma_{L_a} \subseteq \mathbb{Q}\gamma_b$.

Step 2: the recursion. Let $\rho \in \tilde L_a$, and assume $\nu(x_a - \rho) \ge \gamma_a + \kappa$. Then $\nu(\rho) = \gamma_a$, so $\rho \ne 0$. Put $\beta = (\rho - x_a)/x_a$. Then $\rho = x_a(1 + \beta)$ and $\nu(\beta) \ge \kappa > 0$, so $\nu(1 + \beta) = 0$. For $i \ge 0$ put $\rho_i = \rho$ if $z_i = x_a$, and $\rho_i = x_b$ if $z_i = x_b$. Put $\eta_0 = t$ and $\eta_{i+1} = \eta_i^{p^{g_i}}/\rho_i - 1$. By induction each $\eta_i$ lies in $L_a(\rho)$. Put $\varepsilon_i = \eta_i - y_i$. We show $\nu(\varepsilon_i) \ge \kappa$ by induction on $i$. For $i = 0$ we have $\varepsilon_0 = 0$. Assume $\nu(\varepsilon_i) \ge \kappa$. In characteristic $p$ and by Lemma 6.31.1, part 2,
$$\eta_i^{p^{g_i}} = y_i^{p^{g_i}} + \varepsilon_i^{p^{g_i}} = z_i(1 + y_{i+1}) + \varepsilon_i^{p^{g_i}}.$$
We use $p\kappa - \gamma = \kappa + \max(1, w_2) - \gamma \ge \kappa$ for $\gamma \in \{1, w_2\}$, and $p^{g_i}\kappa \ge p\kappa$.

- If $z_i = x_b$, then $\rho_i = x_b = z_i$, so $\eta_{i+1} = y_{i+1} + \varepsilon_i^{p^{g_i}}/x_b$ and $\varepsilon_{i+1} = \varepsilon_i^{p^{g_i}}/x_b$. Its value is at least $p\kappa - \gamma_b \ge \kappa$.
- If $z_i = x_a$, then $\rho_i = \rho = x_a(1 + \beta)$, so $\eta_{i+1} = (1 + y_{i+1})/(1 + \beta) + \varepsilon_i^{p^{g_i}}/\rho - 1$. So
$$\varepsilon_{i+1} = \frac{1 + y_{i+1}}{1 + \beta} - (1 + y_{i+1}) + \frac{\varepsilon_i^{p^{g_i}}}{\rho} = -\frac{(1 + y_{i+1})\beta}{1 + \beta} + \frac{\varepsilon_i^{p^{g_i}}}{\rho}.$$
The first term has the value $\nu(\beta) \ge \kappa$, because $\nu(1 + y_{i+1}) = 0$ and $\nu(1 + \beta) = 0$. The second term has a value at least $p\kappa - \gamma_a \ge \kappa$. So $\nu(\varepsilon_{i+1}) \ge \kappa$.

By Lemma 6.31.1, part 1, $\nu(y_i) = p^{-g_i}c_i \le \max(1, w_2)/p < \kappa$. So $\nu(\eta_i) = \nu(y_i) = p^{-g_i}c_i$ for each $i \ge 0$.

Step 3: the contradiction. The element $\rho$ is algebraic over $L_a$, so $n = [L_a(\rho) : L_a]$ is finite. By (F4), $n!\,\Gamma_{L_a(\rho)} \subseteq \Gamma_{L_a}$. Assume first that the rational rank of $\Gamma_{L_a}$ is $2$, and take $N$ as in Step 1. Then $n!\,p^{-g_i}c_i \in p^{-N}(\mathbb{Z} + \mathbb{Z}w_2)$ for each $i$. Since $c_i$ is $1$ or $w_2$, and $1, w_2$ is a basis of the free group $\mathbb{Z} + \mathbb{Z}w_2$, the number $n!\,p^{N - g_i}$ is an integer. So $p^{g_i - N}$ divides $n!$ for each $i$ with $g_i > N$. By (AB1) the $g_i$ are unbounded, and this is false for large $g_i$. Assume now that the rational rank of $\Gamma_{L_a}$ is $1$. By (AB1) there is $i$ with $z_i = x_a$. Then $\nu(\eta_i) = p^{-g_i}\gamma_a$, and $n!\,p^{-g_i}\gamma_a \in \Gamma_{L_a} \subseteq \mathbb{Q}\gamma_b$. This is false, because $\gamma_a$ and $\gamma_b$ are the numbers $1$ and $w_2$, which are linearly independent over $\mathbb{Q}$. In both cases we have a contradiction. So $\nu(x_a - \rho) < \gamma_a + \kappa$ for each $\rho \in \tilde L_a$, and $\delta'_a \le \gamma_a + \kappa$. $\square$

In the rank one case, Theorem 6.20.13, the group $\Gamma_{k(t)} = p^{-g_0}\mathbb{Z}$ plays the role of Step 1. Here Step 1 is direct when $x_b \ne z_0$. Then $\nu(t) = p^{-g_0}c_0 = p^{-g_0}\gamma_a$ and $\gamma_b$ are linearly independent over $\mathbb{Q}$, and the argument of Proposition 6.31.2, part 1, for the monomials in $x_b$ and $t$ gives $\Gamma_{L_a} = \mathbb{Z}p^{-g_0}\gamma_a + \mathbb{Z}\gamma_b$. Volume 3, Corollary 2.2.4, is needed only for the field $k(z_0, t)$, that is, for $x_b = z_0$.

**Proposition 6.31.5 (the coordinates and the $p$-degree).** Assume (AB1).

1. $\mathbb{F}$ is a rational complete field of rational rank $2$ (Definition 6.11.7), and $(T, X_1, X_2) = (t, x_1, x_2)$ is a rational coordinate system of $\mathbb{F}$.
2. There are continuous derivations $\bar D_t, \bar D_1, \bar D_2$ of $\mathbb{F}$, all zero on $\mathbb{F}^p$, with $\bar D_tt = 1$, $\bar D_tx_1 = \bar D_tx_2 = 0$, and, for $\{a, b\} = \{1, 2\}$, $\bar D_ax_a = 1$ and $\bar D_ax_b = \bar D_at = 0$. They satisfy $\nu(\bar D_th) \ge \nu(h) - \delta$ and $\nu(\bar D_ah) \ge \nu(h) - \delta'_a$ for each $h \in \mathbb{F}^\times$, with $\delta'_a$ as in Proposition 6.31.4.
3. $[\mathbb{F} : \mathbb{F}^p] = p^3$. So $\mathbb{F}$ is of the analytic regime.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is the analog of Proposition 6.20.12 and Corollary 6.20.14. It depends on Propositions 6.31.2 to 6.31.4, Definition 6.11.7, Lemmas 6.10.4, part 2, 6.10.5, 6.10.6 and 6.10.7, with their status.

This statement is not in Lean.

*Proof.* (1) By Proposition 6.31.3, $\mathbb{F}$ is complete, $\nu$ has rank one and is trivial on $k$, the residue field is $k$, and the value group has the rational rank $2$. By Proposition 6.31.2, part 3, $t, x_1, x_2$ are algebraically independent over $k$. The values $\nu(x_1) = 1$ and $\nu(x_2) = w_2$ are linearly independent over $\mathbb{Q}$. The field $k(t, x_1, x_2)$ is dense in $\mathbb{F}$, because $\mathbb{F}$ is its closure. These are the conditions of Definition 6.11.7.

(2) Let $E = k(x_1, x_2, t)$. It is a dense subfield of the complete field $\mathbb{F}$ of rank one. We quote three lemmas. Lemma 6.10.4, part 2: if $K' \subseteq N$ is a subfield, $D \colon K' \to N$ is a derivation, $u \in N$ is transcendental over $K'$ and $c \in N$, then $D$ has exactly one extension to a derivation $D' \colon K'(u) \to N$ with $D'u = c$. Lemma 6.10.7: if $\Omega$ is an algebraically closed valued field of rank one, $K' \subseteq \Omega$ is a subfield, $u \in \Omega$ is transcendental over $K'$, and $\operatorname{dist}(u, \tilde K')$ is a finite number $\delta''$, where $\tilde K'$ is the algebraic closure of $K'$ in $\Omega$, then the $K'$-linear derivation $D$ of $K'(u)$ with $Du = 1$ satisfies $\nu(Dh) \ge \nu(h) - \delta''$ for each $h \in K'(u)^\times$. Lemma 6.10.6: if $N$ is a complete valued field of rank one, $E \subseteq N$ is a dense subfield, $C$ is a real number and $D \colon E \to N$ is a derivation with $\nu(Dh) \ge \nu(h) - C$ for each $h \in E^\times$, then $D$ has exactly one continuous extension $\bar D \colon N \to N$, it is a derivation with $\nu(\bar Dh) \ge \nu(h) - C$ for each $h \in N^\times$ (part 1), $\bar D$ is zero on $N^p$ (part 2), and if $A \subseteq N$ with $\bar D(A) = 0$ and $u \in N$ with $\bar Du \ne 0$, then $u \notin N^p(A)$ (part 3).

The field $\Omega$ is algebraically closed, and $\nu$ has rank one on it (Lemma 6.10.1, part 5). Its valuation extends the valuation of $H$, so the values of the elements of $E$ are the same in $\mathbb{F}$ and in $\Omega$. By Proposition 6.31.2, part 3, $t$ is transcendental over $K$, and $E = K(t)$. Lemma 6.10.4, part 2, with $N = E$, $K' = K$, $D = 0$, $u = t$ and $c = 1$ gives the $K$-linear derivation $D_t$ of $E$ with $D_tt = 1$. By Proposition 6.31.2, part 3, $\operatorname{dist}(t, \tilde K) = \delta$ is finite. Lemma 6.10.7 with $\Omega$, $K' = K$ and $u = t$ gives $\nu(D_th) \ge \nu(h) - \delta$ for each $h \in E^\times$. Lemma 6.10.6, parts 1 and 2, with $N = \mathbb{F}$ and $C = \delta$ gives $\bar D_t$. Since $D_t$ is $K$-linear, $\bar D_tx_1 = \bar D_tx_2 = 0$. In the same way, $x_a$ is transcendental over $L_a = k(x_b, t)$ and $E = L_a(x_a)$ (Proposition 6.31.4). Lemma 6.10.4, part 2, gives the $L_a$-linear derivation $D_a$ of $E$ with $D_ax_a = 1$. Lemma 6.10.7 with $K' = L_a$, $u = x_a$ and the finite distance $\delta'_a$ of Proposition 6.31.4 gives $\nu(D_ah) \ge \nu(h) - \delta'_a$. Lemma 6.10.6, parts 1 and 2, gives $\bar D_a$, with $\bar D_ax_b = \bar D_at = 0$.

(3) The field $k$ is perfect, so $k \subseteq E^p$, and $E = E^p(x_1, x_2, t)$. Lemma 6.10.5 says: if $N$ is a complete valued field of rank one, $E \subseteq N$ is a dense subfield and $B \subseteq E$ is finite with $E = E^p(B)$, then $N = N^p(B)$. With $N = \mathbb{F}$ and $B = \{x_1, x_2, t\}$ it gives $\mathbb{F} = \mathbb{F}^p(x_1, x_2, t)$. Consider the chain $\mathbb{F}^p \subseteq \mathbb{F}^p(x_1) \subseteq \mathbb{F}^p(x_1, x_2) \subseteq \mathbb{F}^p(x_1, x_2, t) = \mathbb{F}$. By Lemma 6.10.6, part 3: $\bar D_1x_1 \ne 0$, so $x_1 \notin \mathbb{F}^p$; $\bar D_2$ is zero on $x_1$ and $\bar D_2x_2 \ne 0$, so $x_2 \notin \mathbb{F}^p(x_1)$; $\bar D_t$ is zero on $x_1, x_2$ and $\bar D_tt \ne 0$, so $t \notin \mathbb{F}^p(x_1, x_2)$. Let $L$ be a field with $\mathbb{F}^p \subseteq L \subseteq \mathbb{F}$, and let $u \in \mathbb{F} \setminus L$. Then $[L(u) : L] = p$. Indeed, $u^p \in L$, so the minimal polynomial $f$ of $u$ over $L$ divides $X^p - u^p = (X - u)^p$. So $f = (X - u)^r$ with $1 \le r \le p$. The coefficient of $X^{r-1}$ in $f$ is $-ru$, and it lies in $L$. If $r < p$, then $r$ is invertible in $\mathbb{F}_p \subseteq L$, so $u \in L$, which is false. So $r = p$. So each step of the chain has the degree $p$, and $[\mathbb{F} : \mathbb{F}^p] = p^3 = p^{2+1}$. $\square$

**Proposition 6.31.6 (the essential rank and the open class).** Assume (AB1). Then $\operatorname{er}(\mathbb{F}) = 2$, and $\mathbb{F}$ is in the open class with $s_{\mathbb{F}} = 0 \le 1$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It applies Proposition 6.26.8, part 2, to the field $\mathbb{F}$, and it depends on that statement, through Proposition 6.26.7, with its status. It also depends on Propositions 6.31.3 and 6.31.5.

This statement is not in Lean.

*Proof.* By Propositions 6.31.3 and 6.31.5, $\mathbb{F}$ is a rational complete field of rational rank $m = 2$ of the analytic regime, with $\Gamma_{\mathbb{F}} = p\Gamma_{\mathbb{F}}$. These are the hypotheses of Proposition 6.26.8, part 2, in the setting of Section 6.26, where $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime. Its statement is: if $\Gamma = p\Gamma$, then $\operatorname{er}(\mathbb{F}) = m$. Its proof goes through Proposition 6.26.8, part 1, and so through Proposition 6.26.7, which assumes $m \ge 2$, and here $m = 2$. So $\operatorname{er}(\mathbb{F}) = 2$. By Proposition 6.31.3, $s_{\mathbb{F}} = 0 < 2 = m$, so $\mathbb{F}$ is in the open class. $\square$

This gives the essential rank $2$ through a $p$-divisible value group, as Problem 6.28.20 proposes for another element. Here the $p$-divisibility of the value group is proved (Proposition 6.31.3).

### The distance of $t$ and the answer to Problem 6.26.30

**Proposition 6.31.7 (the distance of $t$).** Assume (AB1) and (AB2). Then $t \notin \mathbb{F}^p$ and $d(t) = \operatorname{dist}(t, \mathbb{F}^p) = \delta = A + Bw_2$. If also (AB3) holds, then the distance is not attained.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is the analog of Lemma 6.20.9 and Theorem 6.20.10. It depends on Lemma 6.31.1, Proposition 6.31.5, part 2, and Lemma 6.31.9, with their status.

This statement is not in Lean.

*Proof.* Upper bound. Let $b \in \mathbb{F}$. By Proposition 6.31.5, part 2, $\bar D_t$ is zero on $\mathbb{F}^p$ and $\bar D_tt = 1$, so $\bar D_t(t - b^p) = 1$. So $t - b^p \ne 0$, and the bound of Proposition 6.31.5, part 2, gives $0 = \nu(1) \ge \nu(t - b^p) - \delta$. So $\nu(t - b^p) \le \delta$ for each $b \in \mathbb{F}$. This gives $t \notin \mathbb{F}^p$ and $d(t) \le \delta$.

Lower bound. Let $M \ge 1$, and take $j$ as in (AB2). Put $w = y_j^{p^{g_j - g_0}}$. We have $g_j - g_0 \ge 1$, and $y_j \in \mathbb{F}$ by Lemma 6.31.1, part 4. So $w \in \mathbb{F}^p$. By Lemma 6.31.1, part 2, and $z_j = z_0$,
$$(t - w)^{p^{g_0}} = y_0^{p^{g_0}} - y_j^{p^{g_j}} = z_0(1 + y_1) - z_0(1 + y_{j+1}) = z_0(y_1 - y_{j+1}).$$
By (AB2), $(g_{1+l}, z_{1+l}) = (g_{j+1+l}, z_{j+1+l})$ for $0 \le l \le M - 1$. Lemma 6.31.1, part 5, with $i = 1$ and $i' = j + 1$ gives $\nu(y_1 - y_{j+1}) > e_1(M)$. So $p^{g_0}\nu(t - w) = c_0 + \nu(y_1 - y_{j+1}) > c_0 + e_1(M)$, and
$$d(t) \ge \nu(t - w) > p^{-g_0}(c_0 + e_1(M)).$$
As $M \to \infty$ the right side tends to $p^{-g_0}(c_0 + \delta_1)$, which is $\delta_0 = \delta$ by Lemma 6.31.1, part 2. So $d(t) \ge \delta$, and $d(t) = \delta = A + Bw_2$.

The distance is not attained under (AB3). For each $b \in \mathbb{F}$ we have $t - b^p \ne 0$, so $\nu(t - b^p) \in \Gamma_{\mathbb{F}} \subseteq \Gamma_{\mathbb{F}} \otimes \mathbb{Q}$. By Lemma 6.31.9, (AB3) gives $\delta \notin \mathbb{Q} + \mathbb{Q}w_2$, and $\mathbb{Q} + \mathbb{Q}w_2$ contains $\Gamma_{\mathbb{F}} \subseteq G$. So $\nu(t - b^p) \ne \delta$ for each $b$. Lemma 6.31.9 comes later in the text, but this is not circular: the proof of Lemma 6.31.9 uses only the definitions of $A$ and $B$ and the hypothesis (AB3), and no other result of this section. $\square$

**Lemma 6.31.8 (the dyadic data).** The dyadic data satisfy (AB1) and (AB2). For them $A + B$ is the number $\alpha = \sum_{r \ge 1}p^{-n_r}$ of Section 6.20 for the sequence $g_0 = 1$, $g_l = 1 + v_2(l)$, and $A + B \notin \mathbb{Q}$. So $A$ and $B$ are not both rational, and (AB3) holds for each real number $w_2 > 0$ outside the countable field $\mathbb{Q}(A, B)$. Such numbers $w_2$ exist in each open interval of $\mathbb{R}_{>0}$, for example with $1 < w_2 < p$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The irrationality of $A + B$ is also Lemma 6.20.2 for this sequence, with its status.

This statement is not in Lean.

*Proof.* (AB1). Let $K' \ge 1$. For $l = 2^{2K'}$ we have $v_2(l) = 2K'$, which is even, so $z_l = x_1$ and $g_l = 1 + 2K'$. For $l = 2^{2K'+1}$ we have $v_2(l) = 2K' + 1$, which is odd, so $z_l = x_2$ and $g_l = 2K' + 2$. Both sets of (AB1) are unbounded.

(AB2). Let $M \ge 1$. Take an even integer $K' \ge 2$ with $2^{K'} > M$, and put $j = 2^{K'}$. Then $v_2(j) = K'$ is even, so $z_j = x_1 = z_0$, and $g_j = 1 + K' > 1 = g_0$. Let $1 \le l \le M$. Then $l < 2^{K'}$, so $v_2(l) < K'$, and $v_2(2^{K'} + l) = v_2(l)$. So $g_{j+l} = g_l$ and $z_{j+l} = z_l$.

The number $A + B$. Each index $l \ge 0$ contributes $p^{-n_{l+1}}$ to $A$ or to $B$, so $A + B = \sum_{l \ge 0}p^{-n_{l+1}} = \sum_{r \ge 1}p^{-n_r} = \alpha$.

Irrationality. Assume $\alpha = u/v$ with integers $u$ and $v \ge 1$. Let $j \ge 1$. Then $p^{n_j}\alpha = \sum_{r \le j}p^{n_j - n_r} + \varphi_j$ with $\varphi_j = \sum_{r > j}p^{-(n_r - n_j)}$. The first sum is an integer, and $vp^{n_j}\alpha$ is an integer, so $v\varphi_j$ is an integer. Since $\varphi_j > 0$, we get $\varphi_j \ge 1/v$. For $r > j$ we have $n_r - n_j = g_j + \dots + g_{r-1} \ge g_j + (r - 1 - j)$. So $\varphi_j \le p^{-g_j}\sum_{q \ge 0}p^{-q} \le 2p^{-g_j}$. The $g_j$ are unbounded by (AB1), so $2p^{-g_j} < 1/v$ for some $j$. This is a contradiction. So $A + B \notin \mathbb{Q}$, and $A$ and $B$ are not both rational. The field $\mathbb{Q}(A, B)$ is countable, and each open interval of $\mathbb{R}_{>0}$ is not countable. So there are numbers $w_2$ in each such interval outside $\mathbb{Q}(A, B)$. Such a number is not rational, because $\mathbb{Q} \subseteq \mathbb{Q}(A, B)$, so it is admissible data. $\square$

For the dyadic data the first values are $n_1, \dots, n_9 = 1, 2, 4, 5, 8, 9, 11, 12, 16$, so $A = p^{-1} + p^{-2} + p^{-5} + p^{-8} + p^{-9} + p^{-12} + \dots$ and $B = p^{-4} + p^{-11} + p^{-16} + \dots$. The table gives computed values of the partial sums of $A$, $B$ and $A + B$ over the first $79$ indices $l = 0, \dots, 78$, rounded to seven digits. These are computed values of partial sums, not proved bounds, and no proof in this section uses them. For $p = 2$ and $p = 3$ the values of $A + B$ agree with the values of $\alpha$ in Example 6.20.11, part 2.

| $p$ | $A$ | $B$ | $A + B$ |
|---|---|---|---|
| $2$ | $0.7873623$ | $0.0630055$ | $0.8503677$ |
| $3$ | $0.4487648$ | $0.0123513$ | $0.4611161$ |
| $5$ | $0.2403231$ | $0.0016000$ | $0.2419231$ |

**Lemma 6.31.9 (the distance is outside the rational span of the value group).** Assume (AB3). Then $\delta = A + Bw_2 \notin \mathbb{Q} + \mathbb{Q}w_2$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It uses no other statement.

This statement is not in Lean.

*Proof.* Assume $A + Bw_2 = q + rw_2$ with $q, r \in \mathbb{Q}$. If $r \ne B$, then $w_2 = (A - q)/(r - B) \in \mathbb{Q}(A, B)$, against (AB3). If $r = B$, then $B \in \mathbb{Q}$, and $A = q \in \mathbb{Q}$, against (AB3). $\square$

**Theorem 6.31.10 (a base of rational rank 2 in the open class with a distance outside the rational span of the value group).** Let the data satisfy (AB1), (AB2) and (AB3). For example, take the dyadic data with a real number $w_2 > 0$ outside $\mathbb{Q}(A, B)$. Then $\mathbb{F}$ is a rational complete field of rational rank $2$ of the analytic regime with the rational coordinate system $(t, x_1, x_2)$, and:

- the value group is $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}[1/p]w_2 = p\Gamma$, and the residue field is $k$;
- $s_{\mathbb{F}} = 0 \le 1$, so $\mathbb{F}$ is in the open class;
- $\operatorname{er}(\mathbb{F}) = 2$;
- $t \in \mathbb{F} \setminus \mathbb{F}^p$, and $d(t) = A + Bw_2 \notin \Gamma \otimes \mathbb{Q} = \mathbb{Q} + \mathbb{Q}w_2$. The distance is not attained.

So Problem 6.26.30, which is Problem 6.28.17, has the answer yes.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Propositions 6.31.3 and 6.31.5 to 6.31.7 and Lemmas 6.31.8 and 6.31.9, and through them on Lemmas 6.10.1, 6.10.4, 6.10.5, 6.10.6 and 6.10.7, (F4), Definition 6.11.7, Volume 3, Corollary 2.2.4, and Proposition 6.26.8, part 2, with their status.

This statement is not in Lean.

*Proof.* The data satisfy (AB1), (AB2) and (AB3): by hypothesis, or by Lemma 6.31.8 for the dyadic data. Proposition 6.31.5 gives the rational complete field of rational rank $2$ of the analytic regime and the system $(t, x_1, x_2)$. Proposition 6.31.3 gives the value group, the residue field and $s_{\mathbb{F}} = 0$. Proposition 6.31.6 gives $\operatorname{er}(\mathbb{F}) = 2$ and the open class. Proposition 6.31.7 gives $t \notin \mathbb{F}^p$, $d(t) = A + Bw_2$, and that the distance is not attained. Lemma 6.31.9 gives $A + Bw_2 \notin \mathbb{Q} + \mathbb{Q}w_2$, and $\mathbb{Q} + \mathbb{Q}w_2 = \mathbb{Q}\Gamma = \Gamma \otimes \mathbb{Q}$. Problem 6.26.30 asks whether there is a rational complete field $\mathbb{F}_2$ of rational rank $2$ of the analytic regime with $s_{\mathbb{F}_2} \le 1$ and $\operatorname{er}(\mathbb{F}_2) = 2$ that has an element $g \in \mathbb{F}_2 \setminus \mathbb{F}_2^p$ with $d_2(g) \notin \Gamma_2 \otimes \mathbb{Q}$. The field $\mathbb{F}_2 = \mathbb{F}$ and the element $g = t$ satisfy each of these conditions. Problem 6.28.17 asks the same question. $\square$

### The distances of the coordinates

**Proposition 6.31.11 (bounds on the distances of $x_1$ and $x_2$).** Assume (AB1). Let $a \in \{1, 2\}$, $\gamma_a = \nu(x_a)$, and let $\delta'_a$ be as in Proposition 6.31.4. Then $x_a \notin \mathbb{F}^p$, and
$$\gamma_a + \sup\{p^{-g_{i+1}}c_{i+1} : z_i = x_a\} \le d(x_a) \le \delta'_a \le \gamma_a + \kappa.$$
For the dyadic data this gives $1 + 1/p \le d(x_1) \le 1 + \kappa$ and $w_2 + 1/p \le d(x_2) \le w_2 + \kappa$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is the analog of Proposition 6.20.8 and Corollary 6.20.14. It depends on Lemma 6.31.1 and Propositions 6.31.4 and 6.31.5, with their status.

This statement is not in Lean.

*Proof.* By (AB1) the set of the indices $i$ with $z_i = x_a$ is not empty. Lower bound. Let $i$ be such an index. Then $y_i \in \mathbb{F}$ by Lemma 6.31.1, part 4, and $g_i \ge 1$, so $y_i^{p^{g_i}} \in \mathbb{F}^p$. By Lemma 6.31.1, part 2, $x_a - y_i^{p^{g_i}} = x_a - x_a(1 + y_{i+1}) = -x_ay_{i+1}$. By Lemma 6.31.1, part 1, its value is $\gamma_a + p^{-g_{i+1}}c_{i+1}$. So $d(x_a) \ge \gamma_a + p^{-g_{i+1}}c_{i+1}$ for each such $i$. Upper bound. Let $b \in \mathbb{F}$. By Proposition 6.31.5, part 2, $\bar D_a(x_a - b^p) = 1$. So $x_a \ne b^p$, and $0 \ge \nu(x_a - b^p) - \delta'_a$. So $x_a \notin \mathbb{F}^p$ and $d(x_a) \le \delta'_a$. Proposition 6.31.4 gives $\delta'_a \le \gamma_a + \kappa$. For the dyadic data, $i = 0$ has $z_0 = x_1$, $g_1 = 1$ and $z_1 = x_1$, so $c_1 = 1$, and this gives $1 + 1/p$. The index $i = 2$ has $z_2 = x_2$, $g_3 = 1$ and $z_3 = x_1$, so $c_3 = 1$, and this gives $w_2 + 1/p$. $\square$

The lower bounds for the dyadic data use one index each, and they are not the supremum in general. For example, if $w_2 > p$, then the index $i = 1$ has $z_1 = x_1$, $g_2 = 2$ and $z_2 = x_2$, and it gives the larger bound $1 + w_2/p^2$ for $d(x_1)$. We do not know whether $d(x_1)$ and $d(x_2)$ lie in $\Gamma \otimes \mathbb{Q}$ (Problem 6.31.15). For the field of Section 6.20 the analog $d_0(x)$ is also not computed.

### The value group does not decide the distances

**Corollary 6.31.12 (the value group, $s$ and the essential rank do not decide the distances).**

1. The following claim (N) is false: each rational complete field $\mathbb{F}_2$ of rational rank $2$ of the analytic regime with $s_{\mathbb{F}_2} \le 1$ and $\operatorname{er}(\mathbb{F}_2) = 2$ has $d_2(g) \in \Gamma_2 \otimes \mathbb{Q}$ for each $g \in \mathbb{F}_2 \setminus \mathbb{F}_2^p$.
2. Let $w_2$ be a real number with $1 < w_2 < p$ and $w_2 \notin \mathbb{Q}(A, B)$, where $A$ and $B$ are the numbers of the dyadic data. Let $\mathbb{F}$ be the field of Theorem 6.31.10 for the dyadic data and this $w_2$. Let $\mathbb{F}'$ be a field of Theorem 6.22.18 with $m = 2$, $w_1 = 1$ and this $w_2$. Then $\mathbb{F}$ and $\mathbb{F}'$ are rational complete fields of rational rank $2$ of the analytic regime with the same value group $\mathbb{Z}[1/p] \oplus \mathbb{Z}[1/p]w_2$ as a subgroup of $\mathbb{R}$. Both have $s = 0$ and essential rank $2$. The field $\mathbb{F}'$ has $D_{\mathbb{F}'} \subseteq \Gamma_{\mathbb{F}'}$, and the field $\mathbb{F}$ has a distance outside $\Gamma_{\mathbb{F}} \otimes \mathbb{Q}$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.31.10, Lemma 6.31.8, Proposition 6.22.16, parts 2 and 5, Lemma 6.22.13, part 3, Proposition 6.26.9 and Example 6.26.10, part 2, with their status.

This statement is not in Lean.

*Proof.* (1) The field of Theorem 6.31.10 for the dyadic data is a counterexample. Numbers $w_2$ as in that theorem exist by Lemma 6.31.8.

(2) Numbers $w_2$ with $1 < w_2 < p$ and $w_2 \notin \mathbb{Q}(A, B)$ exist by Lemma 6.31.8. Such a number is not rational, so $1$ and $w_2$ are linearly independent over $\mathbb{Q}$, and $1 = w_1 < w_2 < p$. These are the conditions on the weights in the setting of Theorem 6.22.18 for $m = 2$. Sequences $(a_r)$ with $(\mathrm{G}_T)$ exist by Lemma 6.22.13, part 3, so a field $\mathbb{F}'$ exists. By Proposition 6.22.16, parts 2 and 5, $\mathbb{F}'$ is a rational complete field of rational rank $2$ of the analytic regime with the value group $\mathbb{Z}[1/p]w_1 \oplus \mathbb{Z}[1/p]w_2 = \mathbb{Z}[1/p] \oplus \mathbb{Z}[1/p]w_2$ and $s = 0$. By Example 6.26.10, part 2, $\operatorname{er}(\mathbb{F}') = 2$. By Proposition 6.26.9, $D_{\mathbb{F}'} \subseteq \Gamma_{\mathbb{F}'}$. For $\mathbb{F}$ all claims are in Theorem 6.31.10. $\square$

So no lemma whose hypotheses are only $m = 2$, the analytic regime, conditions on $s$ and on the essential rank, and the value group, as an abstract group or as a subgroup of $\mathbb{R}$, can give $D \subseteq \Gamma \otimes \mathbb{Q}$. The field of Proposition 6.28.10, part 1, with $1 < w_2 < p$, $\rho_\infty > 0$ and $\rho_0 > 0$, also has the value group $\mathbb{Z}[1/p] \oplus \mathbb{Z}[1/p]w_2$, $s = 0$ and essential rank $2$, and its distances lie in its value group.

A natural proof of (N) would have two steps. Step (a) would draw a conclusion on $\Gamma$ from $\operatorname{er} = 2$ and $s \le 1$. No conclusion on the value group follows from Proposition 6.26.8, part 1: for $\operatorname{er} = m = 2$ it says only $\Gamma \cong \Gamma \oplus \mathbb{Z}^0$. By Proposition 6.26.8, part 1, a value group with no direct summand isomorphic to $\mathbb{Z}$ forces $\operatorname{er} = 2$ when $m = 2$, and Proposition 6.28.14 uses this for one group. The converse of Proposition 6.28.14 is not known: we do not know whether $\operatorname{er} = 2$ and $s \le 1$ exclude a direct summand $\mathbb{Z}$ of $\Gamma$. Step (b) would show that the distances are pinned to $\Gamma \otimes \mathbb{Q}$ by the value group. This step fails. A distance is a supremum of values in $\Gamma$, and a group $\Gamma \ne 0$ with $\Gamma = p\Gamma$ is dense in $\mathbb{R}$, so such a supremum can be any real number. The step already fails for $m = 1$: in Theorem 6.20.15 the value group is $\mathbb{Z}[1/p]$, and $d_0(t) = \alpha \notin \mathbb{Q}$. Theorem 6.31.10 shows that it fails for $m = 2$ with $\operatorname{er} = 2$ and $s = 0$.

**Corollary 6.31.13 (rational rank 3, essential rank 2 and a mixed tie).** Let $\mathbb{F}$ be a field of Theorem 6.31.10, with the system $(t, x_1, x_2)$. Let $J = \{1\}$, and let $Y$ be a spectator coordinate with the weight $w = \delta = d(t)$ (Definition 6.16.2).

1. The weight $w$ is independent modulo $\Gamma_{\mathbb{F}} \otimes \mathbb{Q}$, and $\mathbb{F}\langle Y\rangle$ is a rational complete field of rational rank $3$ of the analytic regime.
2. $s_{\mathbb{F}\langle Y\rangle} = 0 + 1 = 1 < 3$, so $\mathbb{F}\langle Y\rangle$ is in the open class.
3. $\operatorname{er}(\mathbb{F}\langle Y\rangle) = 2$.
4. The element $t + Y$ has a mixed tie.
5. The hypothesis of Remark 6.26.13, part 6, other than (U2), is false: $\mathbb{F}$ is a base of rational rank $2$ in the open class with $\operatorname{er}(\mathbb{F}) = 2$, and $D_{\mathbb{F}} \not\subseteq \Gamma_{\mathbb{F}} \otimes \mathbb{Q}$.
6. Under (U2) for the field $\mathbb{F}$, the element $t + Y$ is an instance of Problem 6.16.16 with $m_0 = 2$, over a base in the open class with essential rank $2$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.31.10, Lemma 6.31.9, Proposition 6.31.6, Definition 6.16.2, Proposition 6.16.4, parts 1, 3 and 5, Proposition 6.16.19, part 2, Proposition 6.26.7, part 6, and Proposition 6.26.8, part 1, with their status. Parts 5 and 6 quote Remark 6.26.13, parts 2 and 6, and Problem 6.16.16. Part 6 also depends on (U2), with its status.

This statement is not in Lean.

*Proof.* By Theorem 6.31.10, $\mathbb{F}$ is a rational complete field of rational rank $m_0 = 2$ of the analytic regime, so it is a base as in Definition 6.16.2.

(1) Definition 6.16.2 asks: if $c \in \mathbb{Z}^J$ and $c \cdot w \in \Gamma_{\mathbb{F}} \otimes \mathbb{Q}$, then $c = 0$. Let $c \in \mathbb{Z}$ with $c\delta \in \mathbb{Q} + \mathbb{Q}w_2$. If $c \ne 0$, then $\delta \in \mathbb{Q} + \mathbb{Q}w_2$, against Lemma 6.31.9. So $c = 0$. Proposition 6.16.4, parts 1 and 3, gives that $\mathbb{F}\langle Y\rangle$ is a rational complete field of rational rank $2 + 1 = 3$ of the analytic regime.

(2) Proposition 6.16.4, part 5, gives $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = s_{\mathbb{F}} + |J| = 0 + 1 = 1$, and $1 < 3$.

(3) Proposition 6.26.8, part 1, for the field $\mathbb{F}\langle Y\rangle$ with $m = 3$ gives $\operatorname{er}(\mathbb{F}\langle Y\rangle) \ge m - s = 3 - 1 = 2$. Proposition 6.26.7, part 6, says $\operatorname{er}(\mathbb{F}_0\langle y\rangle) \le \operatorname{er}(\mathbb{F}_0)$ for each field $\mathbb{F}_0\langle y\rangle$ of Definition 6.16.2. With Proposition 6.31.6 it gives $\operatorname{er}(\mathbb{F}\langle Y\rangle) \le 2$. This is the argument of Example 6.26.10, part 3.

(4) Proposition 6.16.19, part 2, says: if $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has $d_0(g) \notin \Gamma_0 \otimes \mathbb{Q}$, then for $J = \{1\}$ and the weight $w = d_0(g)$ the element $g + y$ has a mixed tie. Take $\mathbb{F}_0 = \mathbb{F}$ and $g = t$. Then $d(t) = \delta \notin \Gamma_{\mathbb{F}} \otimes \mathbb{Q}$ by Theorem 6.31.10, and $w = \delta$.

(5) The hypothesis of Remark 6.26.13, part 6, other than (U2), is that each base $\mathbb{F}_2$ of the open class with $\operatorname{er}(\mathbb{F}_2) = 2$ has $D_2 \subseteq \Gamma_2 \otimes \mathbb{Q}$. The field $\mathbb{F}$ is such a base, and $d(t) \in D_{\mathbb{F}}$ lies outside $\Gamma_{\mathbb{F}} \otimes \mathbb{Q}$ by Theorem 6.31.10.

(6) Problem 6.16.16 assumes $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$, and it concerns $g + g'y^n$ with $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$, $g' \in \mathbb{F}_0^\times$, $p \nmid n$ and $d_0(g) = \nu(g') + nw$. For the field $\mathbb{F}$ of rational rank $2$, the condition $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ is (UP) for $\mathbb{F}$, and this is what (U2) gives for $\mathbb{F}$ (Remark 6.26.13, part 2). Take $g = t$, $g' = 1$ and $n = 1$. Then $d(t) = \delta = \nu(1) + 1 \cdot w$. $\square$

So, by part 5, Remark 6.26.13, part 6, gives no route to (UP) for the fields of rational rank $3$ in the open class with essential rank $2$. Remark 6.28.16 applies to the field $\mathbb{F}$: the tie of $t + Y$ is the tie of that remark for $g = t$. This section does not decide whether $t + Y$ lies in $\mathcal{S}(\mathbb{F}\langle Y\rangle)$. Pure ties over $\mathbb{F}$, as in Problem 6.16.15, need two elements of $\mathbb{F} \setminus \mathbb{F}^p$ whose distances differ by $pw$ for a weight $w$ that is independent modulo $\Gamma_{\mathbb{F}} \otimes \mathbb{Q}$, and this section gives no such pair.

### Comparison with the earlier fields

**Proposition 6.31.14 (the field is new up to a scale of the valuation).** Let $\mathbb{F}$ be a field of Theorem 6.31.10. Let $(\mathbb{F}_1, \nu_1)$ be a valued field with $k \subseteq \mathbb{F}_1$, let $\sigma \colon \mathbb{F} \to \mathbb{F}_1$ be an isomorphism of fields with $\sigma(k) = k$, and let $\lambda > 0$ be a real number with $\nu_1 \circ \sigma = \lambda\nu$, as in Lemma 6.26.1.

1. $\mathbb{F}_1$ is a rational complete field of rational rank $2$ of the analytic regime with $\Gamma_{\mathbb{F}_1} = \lambda\Gamma_{\mathbb{F}}$, $s_{\mathbb{F}_1} = 0$ and $\operatorname{er}(\mathbb{F}_1) = 2$. Also $D_{\mathbb{F}_1} = \lambda D_{\mathbb{F}}$, and $d_{\mathbb{F}_1}(\sigma(t)) = \lambda d(t) \notin \Gamma_{\mathbb{F}_1} \otimes \mathbb{Q}$. So the rational rank, the analytic regime, $s$, the essential rank, and the property of having a distance outside the rational span of the value group do not change under $\sigma$.
2. So $\mathbb{F}_1$ is none of these fields. (a) The fields of essential rank $1$: the fields $\mathbb{F}_0$ of Theorem 6.28.4 (Proposition 6.28.7, part 1), the field $\mathbb{F}_{20}\langle x_2\rangle$ of Proposition 6.28.12 (part 4 there), and the closures of the fields of Corollary 6.10.17 with $m = 2$ (Example 6.26.10, part 4). (b) The fields with $s = 2$: the field $\mathbb{F}_2$ of Example 6.26.11, whose value group is $\mathbb{Z}w_1 \oplus \mathbb{Z}w_2$, the fields of Section 6.23 with $m = 2$, whose value group is free of rank $2$ (Example 6.26.10, part 1), and the fields $\mathbb{F}'$ of Lemma 6.28.8 and Proposition 6.28.11 (Lemma 6.28.8, part 2). (c) The fields with $D \subseteq \Gamma$: the fields of Theorem 6.22.18 with $m = 2$ (Proposition 6.26.9), and the field of Proposition 6.28.10, part 1.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.31.10, Lemma 6.26.1, part 1, Proposition 6.26.7, part 5, and the cited statements of the other sections, with their status.

This statement is not in Lean.

*Proof.* (1) Lemma 6.26.1, part 1, says: $\mathbb{F}$ is a rational complete field of rational rank $m$ if and only if $\mathbb{F}_1$ is one; in this case $\sigma(\mathbb{F}^p) = \mathbb{F}_1^p$, and $\mathbb{F}$ is of the analytic regime if and only if $\mathbb{F}_1$ is. With Theorem 6.31.10 this gives the first claims. We have $\Gamma_{\mathbb{F}_1} = \nu_1(\sigma(\mathbb{F}^\times)) = \lambda\nu(\mathbb{F}^\times) = \lambda\Gamma_{\mathbb{F}}$. Multiplication by $\lambda$ is an isomorphism of groups $\Gamma_{\mathbb{F}} \to \lambda\Gamma_{\mathbb{F}}$, and it maps $p\Gamma_{\mathbb{F}}$ onto $p\lambda\Gamma_{\mathbb{F}}$. So $s_{\mathbb{F}_1} = s_{\mathbb{F}} = 0$. Proposition 6.26.7, part 5, says $\operatorname{er}(\mathbb{F}) = \operatorname{er}(\mathbb{F}_1)$ for $\sigma$ as in Lemma 6.26.1, so $\operatorname{er}(\mathbb{F}_1) = 2$. Let $h \in \mathbb{F}$. Since $\sigma(\mathbb{F}^p) = \mathbb{F}_1^p$, we have $h \in \mathbb{F}^p$ if and only if $\sigma(h) \in \mathbb{F}_1^p$, and
$$d_{\mathbb{F}_1}(\sigma(h)) = \sup_{b \in \mathbb{F}}\nu_1(\sigma(h) - \sigma(b)^p) = \sup_{b \in \mathbb{F}}\lambda\nu(h - b^p) = \lambda d(h).$$
So $D_{\mathbb{F}_1} = \lambda D_{\mathbb{F}}$. Finally $\Gamma_{\mathbb{F}_1} \otimes \mathbb{Q} = \mathbb{Q}\lambda\Gamma_{\mathbb{F}} = \lambda(\Gamma_{\mathbb{F}} \otimes \mathbb{Q})$, so $\lambda d(t) \in \Gamma_{\mathbb{F}_1} \otimes \mathbb{Q}$ if and only if $d(t) \in \Gamma_{\mathbb{F}} \otimes \mathbb{Q}$, which is false by Theorem 6.31.10.

(2) Each field in (a) has the essential rank $1$, by the statement cited for it, and $\operatorname{er}(\mathbb{F}_1) = 2$. Each field in (b) has a value group that is free of rank $2$, so its value group modulo $p$ times the value group is $(\mathbb{Z}/p\mathbb{Z})^2$ and $s = 2$; for the fields of Lemma 6.28.8 and Proposition 6.28.11 this is Lemma 6.28.8, part 2. But $s_{\mathbb{F}_1} = 0$. Each field in (c) has all its distances in its value group, by Proposition 6.26.9, which says that each field of Theorem 6.22.18 has $D_0 \subseteq \Gamma_0$, and by Proposition 6.28.10, part 1, which says $D_{\mathbb{F}} \subseteq \Gamma_{\mathbb{F}}$ for its field. So all distances lie in the rational span of the value group. But $\mathbb{F}_1$ has a distance outside $\Gamma_{\mathbb{F}_1} \otimes \mathbb{Q}$. $\square$

The decided constructions of Section 6.28 fail to be a base of the kind of Problem 6.26.30 in three ways: the essential rank is $1$ (Theorem 6.28.4 with Proposition 6.28.7, part 1, and Proposition 6.28.12), the distances lie in the value group (Proposition 6.28.10, part 1), or the value group is free with $s = 2$ (Lemma 6.28.8 and Proposition 6.28.11). The alternating tower avoids all three, because its Frobenius relation runs through both variables. It is neither the aligned double tower of Problem 6.28.20 nor the tower at its accumulation point of Problem 6.28.18, and this section does not decide these two problems.

### Problems

**Problem 6.31.15 (the distances of the coordinates).** Let $\mathbb{F}$ be the field of Theorem 6.31.10 for the dyadic data. Compute $d(x_1)$ and $d(x_2)$, and decide whether they lie in $\Gamma_{\mathbb{F}} \otimes \mathbb{Q} = \mathbb{Q} + \mathbb{Q}w_2$.

Status: open.

This statement is not in Lean.

Proposition 6.31.11 gives bounds. A possible route is an analog of Lemma 6.20.9: for indices $i < j$ with $z_i = z_j = x_a$ and $g_j > g_i$, compare $y_i$ with the $p$-th power $w = y_j^{p^{g_j - g_i}}$, and take the supremum over all such pairs.

**Problem 6.31.16 (the distance formula and the direction property).** Let $\mathbb{F}$ be a field of Theorem 6.31.10. Decide whether
$$d(h) = \min\bigl(\nu(\bar D_th) + \delta, \nu(\bar D_1h) + d(x_1), \nu(\bar D_2h) + d(x_2)\bigr) \quad \text{for each } h \in \mathbb{F},$$
with the derivations of Proposition 6.31.5, as in Corollary 6.20.16 for $m = 1$. Decide whether suitable images of $t$, $x_1$ and $x_2$ form an orthogonal family (Definition 6.22.4). Decide whether $\mathbb{F}$ has (DIR) (Definition 6.26.22).

Status: open in general, in particular for the dyadic data. For the one field $\mathbb{F}_2$ of the cyclic design of Section 6.32, which is a field of Theorem 6.31.10 (Remark 6.32.17, part 1), each answer is yes: the distance formula holds (Theorem 6.32.15, part 3), the differentials of $t$, $x_1$ and $x_2$ are orthogonal (Remark 6.32.16, part 1), and $\mathbb{F}_2$ has (DIR) (Theorem 6.32.15, part 4).

This statement is not in Lean.

If $\mathbb{F}$ has (DIR), then Proposition 6.26.23 applies to $\mathbb{F}\langle Y\rangle$ of Corollary 6.31.13 with $n = 1$, and it gives $t + Y \in \mathcal{S}(\mathbb{F}\langle Y\rangle)$. So a positive answer to the last question decides the mixed tie of Corollary 6.31.13, part 4, without (UP) for $\mathbb{F}$.

**Problem 6.31.17 (unique presentation over the new base).** Let $\mathbb{F}$ be a field of Theorem 6.31.10. Prove or disprove (UP) for $\mathbb{F}$ without (U2), and prove or disprove (UP) for the field $\mathbb{F}\langle Y\rangle$ of Corollary 6.31.13. Decide the pure ties over $\mathbb{F}$, that is, Problem 6.16.15 with $m_0 = 2$ over this base. Also decide whether a variant of the construction gives a base of the kind of Problem 6.26.30 with $s = 1$, for example with the value group $\mathbb{Z}[1/p] \oplus \mathbb{Z}w_2$.

Status: the first three questions are answered with yes for each field of Theorem 6.31.10 by Theorem 7.14.1, part 2, which proves (UP$_m$) for each $m \ge 1$. The fields $\mathbb{F}$ and $\mathbb{F}\langle Y\rangle$ are rational complete fields of the analytic regime (Theorem 6.31.10 and Corollary 6.31.13, part 1), so (UP) holds for both, without (U2), and each pure tie over $\mathbb{F}$ lies in $\mathcal{S}$, as in the status of Problem 6.16.15. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The last question (a variant with $s = 1$) is open. Before Theorem 7.14.1, the first three questions were answered for the one field $\mathbb{F}_2$ of the cyclic design of Section 6.32: (UP) holds without (U2) (Theorem 6.32.15, part 5), (UP) holds for $\mathbb{F}_2\langle Y\rangle$ of Corollary 6.31.13 (Example 6.32.23, part 4), and each pure tie in $\mathbb{F}_2\langle y\rangle$, with weights independent modulo $\Gamma \otimes \mathbb{Q}$, has two terms and satisfies (NF) (Corollary 6.32.22, part 1, with Theorem 6.32.21).

This statement is not in Lean.

### What this section does not prove

This section does not prove (UP) for the field $\mathbb{F}$ of Theorem 6.31.10. For a field of rational rank $2$, (UP) is (U2), with its status. It does not decide the ties over this base beyond the one mixed tie of Corollary 6.31.13, part 4, and for that tie it shows only that the tie exists; it does not show that $t + Y$ lies in $\mathcal{S}(\mathbb{F}\langle Y\rangle)$. It decides no pure tie over this base, so Problem 6.16.15 with $m_0 = 2$ stays open here. It does not prove (UP) for the field $\mathbb{F}\langle Y\rangle$ of rational rank $3$. It does not compute $d(x_1)$ and $d(x_2)$ (Problem 6.31.15), and it does not prove the distance formula or (DIR) for $\mathbb{F}$ (Problem 6.31.16). It does not decide Problems 6.28.18 and 6.28.20. It gives no base of the kind of Problem 6.26.30 with $s = 1$. Theorem 7.14.1 solves Problem 6.11.13 by another route. This section proves no local uniformization and no resolution of singularities in any new case. Resolution of singularities in dimension $4$ and higher in positive characteristic stays open.

### Status

Each statement of this section is new in this text. The numbered statements had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. The check corrected this list of hypotheses and the wording of Corollary 6.31.13, part 5, and it added statements to four status paragraphs. No expert outside the project has read the statements, and they are not in a journal. Lemma 6.31.1 and Lemma 6.31.8 use none of (AB1) to (AB3). Proposition 6.31.2 uses that the $g_i$ are unbounded, a consequence of (AB1). Statements 6.31.3, 6.31.4, 6.31.5, 6.31.6 and 6.31.11 use (AB1). Proposition 6.31.7 uses (AB1) and (AB2). Lemma 6.31.9 uses (AB3). Theorem 6.31.10, Corollaries 6.31.12 and 6.31.13 and Proposition 6.31.14 use (AB1), (AB2) and (AB3), and Lemma 6.31.8 shows (AB1) and (AB2) for the dyadic data. Only Corollary 6.31.13, part 6, uses (U2). No other statement of this section uses (U2), (G) or (UP).

The proofs take as given the following statements of the handbook, with their status: (F4); Lemma 6.10.1, parts 1, 2, 3 and 5; Lemmas 6.10.4, part 2, 6.10.5, 6.10.6 and 6.10.7; Definition 6.11.7; Definition 6.16.2 and Proposition 6.16.4, parts 1, 3 and 5; Proposition 6.16.19, part 2; Lemma 6.20.2; Lemma 6.22.13, part 3; Proposition 6.22.16, parts 2 and 5; Theorem 6.22.18; Lemma 6.26.1, part 1; Definition 6.26.5; Propositions 6.26.7, parts 5 and 6, 6.26.8, parts 1 and 2, and 6.26.9; Example 6.26.10, parts 1, 2 and 4; Example 6.26.11; Remark 6.26.13, part 2; Theorem 6.28.4 with Proposition 6.28.7, part 1; Lemma 6.28.8, part 2; Proposition 6.28.10, part 1; Proposition 6.28.11; Proposition 6.28.12, part 4; and Volume 3, Definition 2.2.3 and Corollary 2.2.4.

With this section, the text of Problems 6.26.30 and 6.28.17, of Remark 6.26.13, parts 5 and 6, of the paragraph after Example 6.26.11, of Remark 6.28.16, and of the opening and the end of Section 6.28 refers to Theorem 6.31.10. Corollary 6.31.13, part 5, shows that the hypothesis of Remark 6.26.13, part 6, other than (U2), is false.

No statement of this section is in Lean, and the map has no nodes for them.

### Notes and references

The idea of the section is to let the Frobenius relation of the tower of Section 6.20 alternate between two coordinates of independent values. Each step of the tower then adds a value in $\mathbb{Z}[1/p]$ or in $\mathbb{Z}[1/p]w_2$, so the value group is $p$-divisible and the essential rank is $2$, while the distance of $t$ is the sum $A + Bw_2$ of two series. A condition on the numbers $A$, $B$ and $w_2$, (AB3), puts this sum outside the rational span of the value group. The Abhyankar equality of Volume 3 makes the value group of a field generated by two of the three coordinates finitely generated when its rational rank is $2$, and this bounds the denominators in the proof of Proposition 6.31.4.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the theorem of Hahn that a Hahn field is a field, through Lemma 6.10.1, part 1, for the field $H = k((\varpi^G))$ of this section.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, the unique extension of the valuation and the fundamental inequality, through (F4) and Lemma 6.10.1, parts 2 and 5.
