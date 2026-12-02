---
title: The geometric bridge
nodes: []
sources: [Kap42, Kuh10, Mac36, Har, Mat, Ful93]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The geometric bridge

The proof of Theorem 5.1.1 in Section 5.5 ends with a rational subfield $E' = k(x, t)$ of $F$, with $t = V''$ or $t = t'$, such that $k(x, t) \subseteq F \subseteq k(x, t)^h$. It takes M($E'$) from Theorem 3.47.2, part 3, through Proposition 3.50.7. When $G$ is not finitely generated, this is case (a) of Theorem 3.47.2, and Section 3.47 gets the infinite chain of key polynomials from Theorem 3.46.15, and through it from [Kuh10], [Nar21] and [NN]. This section proves M($E'$) for these fields directly. The element $t$ has an infinite support below its distance, and this support generates $G$ over $\Gamma$ (Lemma 5.5.1, Lemma 5.5.2 and Theorem 5.5.3, or Lemmas 3.55.15, 3.55.17 and 3.55.18). The norms of the truncations of $t$ form the chain (Lemma 5.9.3). Then a toric chart (Theorem 5.9.7) makes a given finite set of elements of $E'$ into monomials. The chart has the method of Propositions 3.47.5 and 3.47.7. The cone of [Ful93] is replaced by the lattice lemma, Lemma 3.48.5. Proposition 5.9.8 treats a finitely generated group $G = \Gamma$. Theorem 5.9.9 gives M($E'$), and Corollary 5.9.10 checks the hypotheses in the proof of Theorem 5.1.1. Section 5.10 then moves M from $E'$ to $F$.

### The setting

**Definition 5.9.1 (the bridge setting).** The *bridge setting* consists of the following data.

1. $k$ is an algebraically closed field of characteristic $p > 0$, and $(\Omega, \nu)$ is a henselian valued field with $k \subseteq \Omega$, with values in $\mathbb{R}$, and with $\nu(c) = 0$ for each $c \in k^\times$.
2. $x_1, \dots, x_m \in \Omega$ have positive values $\nu(x_1), \dots, \nu(x_m)$ that are linearly independent over $\mathbb{Q}$. We put $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, $K_0 = k(x_1, \dots, x_m)$ and $L_0 = k[x_1^{\pm 1}, \dots, x_m^{\pm 1}]$. For $\alpha \in \mathbb{Z}^m$ we write $x^\alpha = x_1^{\alpha_1}\cdots x_m^{\alpha_m}$.
3. $G$ is a subgroup of $\mathbb{R}$ with $\Gamma \subseteq G$, and each element of $G/\Gamma$ has a finite order prime to $p$. The map $\varphi \colon G \to \Omega^\times$ is a homomorphism with $\nu(\varphi(g)) = g$ for each $g \in G$ and $\varphi(\sum_i\alpha_i\nu(x_i)) = x^\alpha$ for each $\alpha \in \mathbb{Z}^m$. We write $x^g = \varphi(g)$.
4. $w \in \Omega$, $a_1 < a_2 < \cdots$ is an infinite strictly increasing sequence in $G$, and $c_1, c_2, \dots \in k^\times$. For $n \ge 0$ let $w_{(n)} = \sum_{i \le n}c_ix^{a_i}$. Then $\nu(w - w_{(n)}) = a_{n + 1}$ for each $n \ge 0$, and $G = \Gamma + \sum_j\mathbb{Z}a_j$.
5. $E' = k(x_1, \dots, x_m, w) \subseteq \Omega$, and $\delta = \sup_ja_j \in \mathbb{R} \cup \{\infty\}$.

This statement is not in Lean.

Two values $g \ne g'$ in $G$ give $\nu(x^g) \ne \nu(x^{g'})$. So a finite sum $\sum_gc_gx^g$ with $c_g \in k^\times$ has the value $\min_g g$, and it is not $0$ if it has a term. In particular $\nu$ is the monomial valuation on $K_0$, and the residue field of $K_0$ is $k$. Part 4 says that $w_{(n)}$ is the truncation of $w$ below $a_{n + 1}$. Some statements below also need that the residue field of $E'$ is $k$, or that $G = \Gamma$. We say so in each statement.

### The characters of the monomial ring

**Lemma 5.9.2 (the characters of the monomial ring).** Let $H$ be a subgroup with $\Gamma \subseteq H \subseteq G$ and $H/\Gamma$ finite of order $d$. Let $k[x^H] \subseteq \Omega$ be the $k$-linear span of the $x^h$, $h \in H$.

1. $k[x^H]$ is a subring of $\Omega$, the elements $x^h$, $h \in H$, are linearly independent over $k$, and $k[x^\Gamma] = L_0$. For $b = \sum_hc_hx^h \in k[x^H]$ let $\operatorname{supp}(b) = \{h : c_h \ne 0\}$.
2. The group $X(H) = \operatorname{Hom}(H/\Gamma, k^\times)$ has $d$ elements. For $\chi \in X(H)$ the $k$-linear map $\sigma_\chi$ with $\sigma_\chi(x^h) = \chi(h)x^h$ is a ring automorphism of $k[x^H]$ that is the identity on $L_0$, and $\sigma_\chi\sigma_\psi = \sigma_{\chi\psi}$.
3. The elements of $k[x^H]$ fixed by all $\sigma_\chi$ form the ring $L_0$.
4. Let $b \in k[x^H]$ with $\Gamma + \sum_{h \in \operatorname{supp}(b)}\mathbb{Z}h = H$, and let $\chi \ne 1$. Then $b \ne \sigma_\chi(b)$, and $\nu(b - \sigma_\chi(b)) = \min\{h \in \operatorname{supp}(b) : \chi(h) \ne 1\}$.
5. For each $b \in k[x^H]$ the polynomial $Q_b(Y) = \prod_{\chi \in X(H)}(Y - \sigma_\chi(b))$ is monic of degree $d$, and it lies in $L_0[Y]$.

Status: elementary, and known in substance (Kummer theory for monomials). We give the proof.

This statement is not in Lean.

*Proof.* (1) The map $\varphi$ is a homomorphism, so $x^hx^{h'} = x^{h + h'}$, and the span is a ring. Linear independence follows from the remark after Definition 5.9.1. By part 3 of the definition, $x^g$ for $g \in \Gamma$ runs over the Laurent monomials $x^\alpha$, so $k[x^\Gamma] = L_0$.

(2) The finite abelian group $H/\Gamma$ is a product of cyclic groups $\mathbb{Z}/N_i$. Each element of $H/\Gamma$ has an order prime to $p$, so each $N_i$ is prime to $p$. The polynomial $X^{N_i} - 1$ is separable over $k$, because its derivative $N_iX^{N_i - 1}$ has no common root with it. The field $k$ is algebraically closed, so $X^{N_i} - 1$ has $N_i$ roots in $k$, and they form a cyclic group. So $\operatorname{Hom}(\mathbb{Z}/N_i, k^\times)$ has $N_i$ elements, and $X(H)$ has $\prod_iN_i = d$ elements. The map $\sigma_\chi$ is well defined by part 1. It is multiplicative on the basis, because $\chi(h + h') = \chi(h)\chi(h')$, so it is a ring homomorphism. The rule $\sigma_\chi\sigma_\psi = \sigma_{\chi\psi}$ is clear on the basis, and $\sigma_{\chi^{-1}}$ is the inverse. For $g \in \Gamma$ we have $\chi(g) = 1$, so $\sigma_\chi$ is the identity on $L_0$.

(3) Let $h \in H \setminus \Gamma$. Its class has a nonzero coordinate $q$ in some factor $\mathbb{Z}/N_i$. Let $\zeta \in k^\times$ have the order $N_i$, and let $\chi$ be $\zeta^{(\cdot)}$ on this factor and trivial on the other factors. Then $\chi(h) = \zeta^q \ne 1$. If $b = \sum_hc_hx^h$ is fixed by $\sigma_\chi$, then $\chi(h)c_h = c_h$ for each $h$ by part 1. So $c_h = 0$ for each $h \notin \Gamma$, and $b \in L_0$. Conversely $L_0$ is fixed by part 2.

(4) We have $b - \sigma_\chi(b) = \sum_h(1 - \chi(h))c_hx^h$. Its support is the set of the $h \in \operatorname{supp}(b)$ with $\chi(h) \ne 1$. This set is not empty: otherwise $\chi$ is trivial on a set of generators of $H/\Gamma$, so $\chi = 1$. The value is the least element of the support, by the remark after Definition 5.9.1.

(5) The degree is $|X(H)| = d$. For $\tau \in X(H)$, apply $\sigma_\tau$ to the coefficients. It maps $\prod_\chi(Y - \sigma_\chi(b))$ to $\prod_\chi(Y - \sigma_{\tau\chi}(b))$, which is the same product. So the coefficients are fixed by each $\sigma_\tau$, and they lie in $L_0$ by part 3. $\square$

### The chain from the support

In this subsection and the next three, $G$ is not finitely generated. We define the chain by recursion. Put $H_0 = \Gamma$. For $l \ge 1$ let $j_l$ be the least index $j$ with $a_j \notin H_{l - 1}$, let $H_l = H_{l - 1} + \mathbb{Z}a_{j_l}$, let $e_l$ be the order of $a_{j_l}$ modulo $H_{l - 1}$, and let $d_l = (H_{l - 1} : \Gamma)$. Let $b_l = w_{(j_l - 1)}$, let $Q_l = Q_{b_l}$ be the polynomial of Lemma 5.9.2, part 5, for $H = H_{l - 1}$, and let $\gamma_l = \nu(Q_l(w))$.

**Lemma 5.9.3 (the chain from the support).** Assume that $G$ is not finitely generated.

1. For each $l \ge 1$ the index $j_l$ exists, and $j_1 < j_2 < \cdots$. Each $H_l/\Gamma$ is finite of order prime to $p$, $e_l \ge 2$, $d_1 = 1$ and $d_{l + 1} = e_ld_l$. The union of the $H_l$ is $G$.
2. $Q_l \in L_0[Y]$ is monic of degree $d_l$, and $Q_1 = Y - b_1$ with $b_1 \in L_0$.
3. $\nu(w - b_l) = a_{j_l}$. For $\chi \ne 1$ in $X(H_{l - 1})$ we have $\nu(w - \sigma_\chi(b_l)) = \nu(b_l - \sigma_\chi(b_l)) \in H_{l - 1}$. So $\gamma_l - a_{j_l} \in H_{l - 1}$, the order of $\gamma_l$ modulo $H_{l - 1}$ is $e_l$, and $H_l = H_{l - 1} + \mathbb{Z}\gamma_l$.

Status: a result of this project, from the research notes. The method is the method of key polynomials [Mac36]. We do not claim that the statement is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Assume that $j_l$ exists for each index below $l$. If no $a_j$ lies outside $H_{l - 1}$, then $G = \Gamma + \sum_j\mathbb{Z}a_j \subseteq H_{l - 1}$, and $H_{l - 1} = \Gamma + \sum_{s < l}\mathbb{Z}a_{j_s}$ is finitely generated. This contradicts the hypothesis. So $j_l$ exists. The group $H_l/\Gamma$ is a finitely generated subgroup of the torsion group $G/\Gamma$, so it is finite. Each of its elements has an order prime to $p$, so its order is prime to $p$ by the theorem of Cauchy. The element $a_{j_l}$ is not in $H_{l - 1}$, and $G/\Gamma$ is a torsion group, so $2 \le e_l < \infty$. The index is multiplicative: $d_{l + 1} = (H_l : H_{l - 1})(H_{l - 1} : \Gamma) = e_ld_l$, and $d_1 = (\Gamma : \Gamma) = 1$. All $a_j$ with $j < j_l$ lie in $H_{l - 1} \subseteq H_l$, and $a_{j_l} \in H_l$. So $j_{l + 1} > j_l$. So $j_l \to \infty$, and each $a_j$ lies in $H_l$ once $j_l > j$. So $\bigcup_lH_l \supseteq \Gamma + \sum_j\mathbb{Z}a_j = G$.

(2) The support of $b_l$ is $\{a_i : i < j_l\}$, because the $a_i$ are distinct and the $c_i$ are not $0$. By the choice of $j_l$ each $a_i$ with $i < j_l$ lies in $H_{l - 1}$. Also $j_s < j_l$ for $s < l$. So $\Gamma + \sum_{i < j_l}\mathbb{Z}a_i = H_{l - 1}$, and $b_l \in k[x^{H_{l - 1}}]$. Lemma 5.9.2, part 5, gives the claim. For $l = 1$ we have $H_0 = \Gamma$, $X(H_0) = \{1\}$, $b_1 \in L_0$ and $Q_1 = Y - b_1$.

(3) By Definition 5.9.1, part 4, $\nu(w - b_l) = \nu(w - w_{(j_l - 1)}) = a_{j_l}$. Let $\chi \ne 1$. By part 2 the support of $b_l$ generates $H_{l - 1}$ over $\Gamma$, so Lemma 5.9.2, part 4, gives $\nu(b_l - \sigma_\chi(b_l)) = a_i$ for some $i < j_l$. So this value lies in $H_{l - 1}$, and it is smaller than $a_{j_l}$. Then $w - \sigma_\chi(b_l) = (w - b_l) + (b_l - \sigma_\chi(b_l))$ has the value $\nu(b_l - \sigma_\chi(b_l))$. Now $Q_l(w) = \prod_\chi(w - \sigma_\chi(b_l))$, so $\gamma_l = a_{j_l} + \sum_{\chi \ne 1}\nu(b_l - \sigma_\chi(b_l))$, and the sum lies in $H_{l - 1}$. So $\gamma_l$ and $a_{j_l}$ have the same class modulo $H_{l - 1}$. This gives the order $e_l$ and $H_{l - 1} + \mathbb{Z}\gamma_l = H_{l - 1} + \mathbb{Z}a_{j_l} = H_l$. $\square$

### The box expansion

Fix $n \ge 0$. The *box* of level $n$ is the set $\mathfrak{B}_n$ of the pairs $z = (\alpha, s) \in \mathbb{Z}^m \times \mathbb{Z}^n$ with $0 \le s_l < e_l$ for each $l \le n$. For $z = (\alpha, s) \in \mathbb{Z}^m \times \mathbb{Z}^n$ with $s \ge 0$ put $P_z = x^\alpha Q_1^{s_1}\cdots Q_n^{s_n} \in L_0[Y]$, and put $\omega_n(z) = \sum_i\alpha_i\nu(x_i) + \sum_ls_l\gamma_l$. Then $\nu(P_z(w)) = \omega_n(z)$. We call $c P_z$ with $c \in k^\times$ and $z \in \mathfrak{B}_n$ a *box term* of level $n$.

**Lemma 5.9.4 (the box expansion).** Assume that $G$ is not finitely generated, and let $n \ge 0$.

1. Each $f \in L_0[Y]$ of degree $< d_{n + 1}$ has exactly one expansion $f = \sum_{z \in \mathfrak{B}_n}c_zP_z$ with $c_z \in k$, almost all $0$.
2. The map $\omega_n$ is injective on $\mathfrak{B}_n$, and $\omega_n(\mathfrak{B}_n) = H_n$.
3. Let $f \ne 0$ be as in part 1. Then $\nu(f(w)) = \min\{\omega_n(z) : c_z \ne 0\}$, and it lies in $H_n$.
4. $w$ is transcendental over $K_0$, and the value group of $E'$ is $G$.

Status: a result of this project, from the research notes. The method is the method of key polynomials [Mac36]. We do not claim that the statement is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) We use induction on $n$. For $n = 0$ we have $d_1 = 1$, so $f \in L_0$, and $f$ is a unique $k$-linear combination of the $x^\alpha$. Let $n \ge 1$. The polynomial $Q_n$ is monic of degree $d_n$, and $d_{n + 1} = e_nd_n$. Division with remainder by the monic $Q_n$ in $L_0[Y]$ gives exactly one expansion $f = \sum_{s = 0}^{e_n - 1}f_sQ_n^s$ with $f_s \in L_0[Y]$ of degree $< d_n$. By induction each $f_s$ has exactly one expansion of level $n - 1$. This gives existence and uniqueness.

(2) Let $z = (\alpha, s) \ne z' = (\alpha', s')$ in $\mathfrak{B}_n$ with $\omega_n(z) = \omega_n(z')$. If $s = s'$, then $\sum_i(\alpha_i - \alpha'_i)\nu(x_i) = 0$, so $\alpha = \alpha'$ by linear independence over $\mathbb{Q}$. Otherwise let $l$ be the largest index with $s_l \ne s'_l$. The terms with indices above $l$ cancel. The values $\nu(x_i)$ and $\gamma_i$ for $i < l$ lie in $H_{l - 1}$. So $(s_l - s'_l)\gamma_l \in H_{l - 1}$ with $0 < |s_l - s'_l| < e_l$. This contradicts Lemma 5.9.3, part 3. For the image, $\omega_n(\mathfrak{B}_n) \subseteq H_n$ by Lemma 5.9.3, part 3. We show $H_n \subseteq \omega_n(\mathfrak{B}_n)$ by induction on $n$. The case $n = 0$ is clear. Let $\eta \in H_n = H_{n - 1} + \mathbb{Z}\gamma_n$, and write $\eta = \eta' + q\gamma_n$ with $\eta' \in H_{n - 1}$ and $q = q'e_n + s_n$, $0 \le s_n < e_n$. Then $\eta = (\eta' + q'e_n\gamma_n) + s_n\gamma_n$, and $e_n\gamma_n \in H_{n - 1}$. The first summand is $\omega_{n - 1}$ of a point of $\mathfrak{B}_{n - 1}$ by induction.

(3) A box term $c_zP_z$ with $c_z \ne 0$ has the value $\omega_n(z)$, because $\nu(x^\alpha) = \sum_i\alpha_i\nu(x_i)$ and $\nu(Q_l(w)) = \gamma_l$. By part 2 these values are distinct, so the value of the sum is the least of them.

(4) Let $f \in K_0[Y]$ be nonzero. Multiply it by a nonzero element of $L_0$, so that $f \in L_0[Y]$. Since $d_{l + 1} \ge 2d_l$, there is $n$ with $d_{n + 1} > \deg f$. By part 3, $\nu(f(w)) < \infty$, so $f(w) \ne 0$. Each nonzero element of $E'$ is a quotient $f(w)/f'(w)$ of this form, so its value lies in $\bigcup_nH_n = G$ (Lemma 5.9.3, part 1). Conversely each $\eta \in H_n$ is the value of some $P_z(w)$ by part 2. $\square$

### The relations

By Lemma 5.9.4, part 2, with $n = l - 1$, there is exactly one $m_l \in \mathfrak{B}_{l - 1}$ with $\omega_{l - 1}(m_l) = e_l\gamma_l$, because $e_l\gamma_l \in H_{l - 1}$. Put $M_l = P_{m_l}$.

**Lemma 5.9.5 (the relations).** Assume that $G$ is not finitely generated, and that the residue field of $E'$ is $k$. Let $l \ge 1$.

1. $\gamma_{l + 1} > e_l\gamma_l$.
2. There is $\kappa_l \in k^\times$ with $\nu(Q_l(w)^{e_l} - \kappa_lM_l(w)) > e_l\gamma_l$.
3. The polynomial $J_l = Q_{l + 1} - Q_l^{e_l} + \kappa_lM_l$ has degree $< d_{l + 1}$, and each box term $cP_z$ in its expansion of level $l$ has $\omega_l(z) > e_l\gamma_l$.

Status: a result of this project, from the research notes. We do not claim that the statement is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Both $Q_{l + 1}$ and $Q_l^{e_l}$ are monic of degree $d_{l + 1} = e_ld_l$. So $R = Q_{l + 1} - Q_l^{e_l}$ has degree $< d_{l + 1}$, and $\nu(R(w)) \in H_l$ if $R \ne 0$, by Lemma 5.9.4, part 3. By Lemma 5.9.3, part 3, $\gamma_{l + 1}$ has the class of $a_{j_{l + 1}} \notin H_l$ modulo $H_l$, so $\gamma_{l + 1} \notin H_l$. But $e_l\gamma_l \in H_{l - 1} \subseteq H_l$. So $\gamma_{l + 1} \ne e_l\gamma_l$, and $R \ne 0$. If $\gamma_{l + 1} < e_l\gamma_l$, then $R(w) = Q_{l + 1}(w) - Q_l(w)^{e_l}$ has the value $\gamma_{l + 1} \notin H_l$, which is false. So $\gamma_{l + 1} > e_l\gamma_l$.

(2) The element $Q_l(w)^{e_l}/M_l(w)$ of $E'$ has the value $0$. Its residue is a nonzero element $\kappa_l$ of the residue field $k$. Then $\nu(Q_l(w)^{e_l}/M_l(w) - \kappa_l) > 0$, and we multiply by $M_l(w)$.

(3) The degree of $M_l$ is $\sum_{i < l}s_id_i \le \sum_{i < l}(e_i - 1)d_i = \sum_{i < l}(d_{i + 1} - d_i) = d_l - 1$, where $m_l = (\alpha, s)$. So $\deg J_l < d_{l + 1}$. Now $J_l(w) = Q_{l + 1}(w) - (Q_l(w)^{e_l} - \kappa_lM_l(w))$, and both terms have values $> e_l\gamma_l$ by parts 1 and 2. So $\nu(J_l(w)) > e_l\gamma_l$. If $J_l \ne 0$, then Lemma 5.9.4, part 3, says that $\nu(J_l(w))$ is the least value of a box term of $J_l$. So each box term has a value $> e_l\gamma_l$. $\square$

### The relation lattice

Fix $n \ge 1$. Let $\varepsilon_1, \dots, \varepsilon_{m + n}$ be the standard basis of $\mathbb{Z}^{m + n}$, and let $\omega \colon \mathbb{Z}^{m + n} \to \mathbb{R}$ be the homomorphism with $\omega(\varepsilon_i) = \nu(x_i)$ for $i \le m$ and $\omega(\varepsilon_{m + l}) = \gamma_l$ for $l \le n$. We view $\mathfrak{B}_{l - 1} \subseteq \mathbb{Z}^{m + l - 1}$ as a subset of $\mathbb{Z}^{m + n}$, with zeros in the last coordinates. For $l \le n$ put $r_l = e_l\varepsilon_{m + l} - m_l$.

**Lemma 5.9.6 (the relation lattice).** Assume that $G$ is not finitely generated, and let $n \ge 1$. The elements $r_1, \dots, r_n$ form a basis of $\ker\omega$, and $\omega(\mathbb{Z}^{m + n}) = H_n$. The group $H_n$ is free of rank $m$.

Status: a result of this project. The statement is the form of Lemma 3.47.3 for this chain. We do not claim that it is new.

This statement is not in Lean.

*Proof.* We have $\omega(r_l) = e_l\gamma_l - \omega_{l - 1}(m_l) = 0$. The coordinate of $r_l$ at $\varepsilon_{m + l}$ is $e_l \ne 0$, and its coordinates at $\varepsilon_{m + l'}$ for $l' > l$ are $0$. So the $r_l$ are linearly independent. Let $y \in \ker\omega$. For $l = n, n - 1, \dots, 1$ in turn, subtract a multiple of $r_l$ so that the coordinate at $\varepsilon_{m + l}$ lies in $[0, e_l)$. This step does not change the coordinates at $\varepsilon_{m + l'}$ for $l' > l$. The result $y'$ lies in $\mathfrak{B}_n \cap \ker\omega$. Also $0 \in \mathfrak{B}_n$ and $\omega(0) = 0$. By Lemma 5.9.4, part 2, $y' = 0$. So $y \in \sum_l\mathbb{Z}r_l$. The image of $\omega$ is $\Gamma + \sum_{l \le n}\mathbb{Z}\gamma_l = H_n$ by Lemma 5.9.3, part 3. The group $H_n$ is a finitely generated subgroup of $\mathbb{R}$, so it is free. It contains $\Gamma$ with a finite index, so its rank is $m$. $\square$

### The toric chart

Let $k[X^{\pm 1}] = k[X_1^{\pm 1}, \dots, X_{m + n}^{\pm 1}]$, and write $X^y = \prod_iX_i^{y_i}$ for $y \in \mathbb{Z}^{m + n}$. Let $\Phi \colon k[X^{\pm 1}] \to E'$ be the $k$-algebra homomorphism with $\Phi(X_i) = x_i$ for $i \le m$ and $\Phi(X_{m + l}) = Q_l(w)$ for $l \le n$. These images are not $0$ by Lemma 5.9.4, part 4. Then $\nu(\Phi(X^y)) = \omega(y)$, and $\Phi(X^z) = P_z(w)$ for $z \in \mathfrak{B}_n$.

**Theorem 5.9.7 (the toric chart).** Assume that $G$ is not finitely generated, and that the residue field of $E'$ is $k$. Let $\Sigma \subseteq E'^\times$ be finite. Then there are a state $(A, D)$ of $E'$ with $D = \{u_1, \dots, u_m\}$ and an element $z \in A$ with these properties.

1. $A$ is a regular local ring of dimension $m + 1$, essentially of finite type over $k$, with fraction field $E'$ and dominated by $\nu$, and $(u_1, \dots, u_m, z)$ is a regular system of parameters of $A$. Each $u_i$ has a positive value.
2. Each element of $\Sigma$ is a monomial $vu_1^{c_1}\cdots u_m^{c_m}$ of $(A, D)$ with $v \in A^\times$ and $c \in \mathbb{Z}^m$.
3. $\Sigma$ is totally ordered by divisibility in $A$.

Status: a result of this project, from the research notes, with cited input [Har, Chapter I, Theorem 1.8A] and the known Lemma 3.48.5. Its method is the method of Propositions 3.47.5 and 3.47.7: the same relations, the same parameters and the same count of dimensions. So it is a second written form of that argument, and it is not an independent check of it. The project knows no literature support for a chart of this kind with an infinite chain. The proof is not yet in a journal, and no outside expert has read it.

This statement is not in Lean.

*Proof.* Step 1 (the level $n$ and the finite set). Each $\sigma \in \Sigma$ is a quotient $\sigma = f_\sigma(w)/f'_\sigma(w)$ with $f_\sigma, f'_\sigma \in L_0[Y] \setminus \{0\}$, because $E' = K_0(w)$ and we can clear denominators in $L_0$. Let $Z$ be the set of these polynomials. Choose $n \ge 1$ with $d_{n + 1} > \deg f$ for each $f \in Z$. This is possible because $d_{l + 1} \ge 2d_l$. Expand each $f \in Z$ by Lemma 5.9.4: $f = \sum_{y \in \mathfrak{B}_n}c_yP_y$, and let $y_0(f)$ be the point with $c_y \ne 0$ and the least value $\omega(y)$. Let $S \subseteq H_n$ be the finite set of these elements:

- $\gamma_{l + 1} - e_l\gamma_l = \omega(\varepsilon_{m + l + 1} - m_l)$ for $1 \le l \le n - 1$;
- $\omega(y) - e_l\gamma_l = \omega(y - m_l)$ for $1 \le l \le n - 1$ and each $y$ with a box term in the expansion of $J_l$ of level $l$;
- $\omega(y) - \omega(y_0(f))$ for $f \in Z$ and each $y$ with $c_y \ne 0$ in the expansion of $f$;
- $\nu(\sigma) - \nu(\tau)$ for $\sigma, \tau \in \Sigma$ with $\nu(\sigma) \ge \nu(\tau)$.

Each element of $S$ is $\ge 0$, by Lemma 5.9.5, parts 1 and 3, and by the choice of $y_0(f)$. The elements of the first three kinds are $> 0$.

Step 2 (the basis). By Lemma 5.9.6, $H_n$ is an ordered group, free of rank $m$. Lemma 3.48.5 gives a basis $h_1, \dots, h_m$ of $H_n$ with each $h_i > 0$ and $S \subseteq \mathbb{N}h_1 + \cdots + \mathbb{N}h_m$. Choose $\beta_i \in \mathbb{Z}^{m + n}$ with $\omega(\beta_i) = h_i$. By Lemma 5.9.6 the sequence $0 \to \ker\omega \to \mathbb{Z}^{m + n} \to H_n \to 0$ is exact, and $h_i \mapsto \beta_i$ splits it. So $\beta_1, \dots, \beta_m, r_1, \dots, r_n$ is a basis of $\mathbb{Z}^{m + n}$. Each $y \in \mathbb{Z}^{m + n}$ is $y = \sum_ic_i(y)\beta_i + \sum_lq_l(y)r_l$ with integers, and $\omega(y) = \sum_ic_i(y)h_i$. If $\omega(y) \in \sum_i\mathbb{N}h_i$, then $c(y) \in \mathbb{N}^m$, because the $h_i$ are a basis.

Step 3 (the ring $\mathcal{A}$). Put $\xi_i = X^{\beta_i}$ and $\zeta_l = X^{r_l}$. Then $k[X^{\pm 1}] = k[\xi^{\pm 1}, \zeta^{\pm 1}]$, and $\xi_1, \dots, \xi_m, \zeta_1, \dots, \zeta_n$ are algebraically independent over $k$. Let $\mathcal{A} = k[\xi_1, \dots, \xi_m, \zeta_1^{\pm 1}, \dots, \zeta_n^{\pm 1}]$. For $y \in \mathbb{Z}^{m + n}$ with $\omega(y) \in \sum_i\mathbb{N}h_i$ we have $X^y = \xi^{c(y)}\zeta^{q(y)} \in \mathcal{A}$, and $X^y \in \xi_1\mathcal{A} + \cdots + \xi_m\mathcal{A}$ if also $\omega(y) > 0$. We have $\nu(\Phi(\xi_i)) = h_i > 0$. The element $\Phi(\zeta_l) = Q_l(w)^{e_l}/M_l(w)$ has the value $0$ and the residue $\kappa_l$ of Lemma 5.9.5, part 2. So $A_0 = \Phi(\mathcal{A}) \subseteq \mathcal{O}_\nu$. Let $\mathfrak{p} = (\xi_1, \dots, \xi_m, \zeta_1 - \kappa_1, \dots, \zeta_n - \kappa_n) \subseteq \mathcal{A}$. Then $\mathcal{A}/\mathfrak{p} = k$, so $\mathfrak{p}$ is a maximal ideal. It lies in $\Phi^{-1}(\mathfrak{m}_\nu)$, and this ideal of $\mathcal{A}$ does not contain $1$. So $\mathfrak{p} = \mathcal{A} \cap \Phi^{-1}(\mathfrak{m}_\nu)$. The ring $S_0 = \mathcal{A}_{\mathfrak{p}}$ is the local ring of the polynomial ring $k[\xi, \zeta]$ at the $k$-rational point $(0, \kappa)$, because $\kappa_l \ne 0$. So $S_0$ is a regular local ring of dimension $m + n$, with the regular system of parameters $\xi_1, \dots, \xi_m, \zeta_1 - \kappa_1, \dots, \zeta_n - \kappa_n$.

Step 4 (the relations in $\mathcal{A}$). Let $1 \le l \le n - 1$, and write $J_l = \sum_yc_{l, y}P_y$ for the expansion of level $l$. The definition of $J_l$ gives $Q_{l + 1} = Q_l^{e_l} - \kappa_lM_l + J_l$. We divide by $M_l$ and apply $\Phi$. This gives $\Phi(\zeta_l) - \kappa_l = \Phi(G_l)$ with $G_l = X^{\varepsilon_{m + l + 1} - m_l} - \sum_yc_{l, y}X^{y - m_l}$. All exponents in $G_l$ have values in $S \setminus \{0\}$, by Step 1. By Step 3, $G_l \in (\xi_1, \dots, \xi_m)\mathcal{A}$. So $g_l = \zeta_l - \kappa_l - G_l \in \mathcal{A}$ lies in the kernel of $\Phi$. Let $\mathfrak{n}$ be the maximal ideal of $S_0$. Modulo $\mathfrak{n}^2$, $G_l$ is a $k$-linear combination of $\xi_1, \dots, \xi_m$. So the images of $\xi_1, \dots, \xi_m, g_1, \dots, g_{n - 1}, \zeta_n - \kappa_n$ in $\mathfrak{n}/\mathfrak{n}^2$ arise from the basis of the regular system of Step 3 by a unitriangular change. They form a basis, so these $m + n$ elements form a regular system of parameters of $S_0$. So $S_1 = S_0/(g_1, \dots, g_{n - 1})$ is a regular local ring of dimension $m + 1$, and the images of $\xi_1, \dots, \xi_m, \zeta_n - \kappa_n$ form a regular system of parameters [Mat, Theorem 14.2 and Section 14]. For $n = 1$ there are no $g_l$, and $S_1 = S_0$.

Step 5 (the ring $A$). Let $\mathfrak{p}_0 = \Phi(\mathfrak{p}) = A_0 \cap \mathfrak{m}_\nu$. Then $\Phi^{-1}(\mathfrak{p}_0) \cap \mathcal{A} = \mathfrak{p}$, so $\Phi$ induces a surjection $S_0 \to A = (A_0)_{\mathfrak{p}_0}$, and it kills the $g_l$. So we get a surjection $S_1 \to A$. The ring $A_0$ is a finitely generated $k$-algebra and a domain. Each $X^y$ is a Laurent monomial in the $\xi_i$ and the $\zeta_l$, so each $\Phi(X^y)$ lies in the fraction field of $A_0$. So this fraction field contains $x_1, \dots, x_m$ and $Q_1(w) = w - b_1$, with $b_1 \in L_0$. So the fraction field of $A_0$ is $E'$, which has the transcendence degree $m + 1$ over $k$ by Lemma 5.9.4, part 4. The ideal $\mathfrak{p}_0$ is maximal, because $A_0/\mathfrak{p}_0$ is a quotient of $\mathcal{A}/\mathfrak{p} = k$. The dimension formula [Har, Chapter I, Theorem 1.8A] gives $\dim A = \operatorname{ht}\mathfrak{p}_0 = (m + 1) - \dim A_0/\mathfrak{p}_0 = m + 1$. The ring $S_1$ is a regular local ring, so a domain, of dimension $m + 1$. Let $\mathfrak{q}$ be the kernel of $S_1 \to A$. It is a prime ideal, since $A$ is a domain. If $\mathfrak{q} \ne 0$, then a chain of primes in $S_1/\mathfrak{q}$ of length $m + 1$ lifts to a chain of primes of $S_1$ that starts at $\mathfrak{q}$, and the prime $0$ extends it, so $\dim S_1 \ge m + 2$, which is false. So $\mathfrak{q} = 0$, and $A \cong S_1$. Put $u_i = \Phi(\xi_i)$ and $z = \Phi(\zeta_n) - \kappa_n$. Then $(u_1, \dots, u_m, z)$ is a regular system of parameters of $A$. The ring $A$ is essentially of finite type over $k$, its fraction field is $E'$, and it is dominated by $\nu$, because $A_0 \subseteq \mathcal{O}_\nu$ and $\mathfrak{p}_0 = A_0 \cap \mathfrak{m}_\nu$. So $(A, D)$ with $D = \{u_1, \dots, u_m\}$ is a state of $E'$. This proves part 1.

Step 6 (the monomials). Let $f \in Z$, with $f = \sum_yc_yP_y$ and $y_0 = y_0(f)$. Then
$$f(w) = \sum_yc_y\Phi(X^y) = c_{y_0}\Phi(X^{y_0})\Big(1 + \sum_{y \ne y_0}\frac{c_y}{c_{y_0}}\Phi(X^{y - y_0})\Big).$$
Each $\omega(y - y_0)$ lies in $S \setminus \{0\}$, so $X^{y - y_0} \in (\xi)\mathcal{A}$ by Step 3, and $\Phi(X^{y - y_0}) \in \mathfrak{m}_A$. So the bracket is a unit of $A$. Also $\Phi(X^{y_0}) = u^{c(y_0)}\Phi(\zeta)^{q(y_0)}$, and each $\Phi(\zeta_l)$ is a unit of $A$, because $\zeta_l^{-1} \in \mathcal{A}$. So $f(w) = v_fu^{c(y_0(f))}$ with $v_f \in A^\times$. Then $\sigma = f_\sigma(w)/f'_\sigma(w) = v_\sigma u^{c_\sigma}$ with $v_\sigma \in A^\times$ and $c_\sigma = c(y_0(f_\sigma)) - c(y_0(f'_\sigma)) \in \mathbb{Z}^m$. This proves part 2. The value is $\nu(\sigma) = \sum_i(c_\sigma)_ih_i$.

Step 7 (the order). Let $\sigma, \tau \in \Sigma$ with $\nu(\sigma) \ge \nu(\tau)$. Then $\sigma/\tau = (v_\sigma/v_\tau)u^{c_\sigma - c_\tau}$, and $\sum_i(c_\sigma - c_\tau)_ih_i = \nu(\sigma) - \nu(\tau) \in S \subseteq \sum_i\mathbb{N}h_i$. Since the $h_i$ are a basis, $c_\sigma - c_\tau \in \mathbb{N}^m$. So $\sigma/\tau \in A$, and $\tau$ divides $\sigma$ in $A$. This proves part 3. $\square$

### A finitely generated group

**Proposition 5.9.8 (the case $G = \Gamma$).** Assume that $G = \Gamma$ and that $w$ is transcendental over $K_0$. If $\delta < \infty$, assume also that $\nu(w - c) < \delta$ for each $c$ in the henselization $K_0^h = h_\Omega(K_0)$. Let $\Sigma \subseteq E'^\times$ be finite. Then there is a state $(A, D)$ of $E'$ with the properties 1 to 3 of Theorem 5.9.7.

Status: a result of this project, from the research notes. If $\delta < \infty$, it has the cited input [Kap42, Theorem 3] (Theorem 4.2.6) and [Kuh10, Theorem 1.1] (through Theorem 4.2.5), and the known Lemma 3.48.5. If $\delta = \infty$, only Lemma 3.48.5 is cited. We do not claim that the statement is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Since $G = \Gamma$, each $a_j$ lies in $\Gamma$, so $w_{(r)} \in L_0$ for each $r$. Write $P^{[i]}$ for the Hasse derivatives, so that $P(b + y) = \sum_{i \ge 0}P^{[i]}(b)y^i$.

Step 1 (stable values). Let $L = K_0^h$. We show that $\nu(P(w_{(r)}))$ is eventually constant for each nonzero $P \in L[Y]$. If $\delta = \infty$: $L$ is algebraic over $K_0$, so $w$ is transcendental over $L$ and $P(w) \ne 0$. Also $\nu(P(w_{(r)}) - P(w)) \ge \min_{i \ge 1}(\nu(P^{[i]}(w)) + ia_{r + 1})$, and this tends to $\infty$, since $a_r \to \infty$. So $\nu(P(w_{(r)})) = \nu(P(w))$ for large $r$. If $\delta < \infty$: for $r < r' < r''$ we have $\nu(w_{(r'')} - w_{(r')}) = a_{r' + 1} > a_{r + 1} = \nu(w_{(r')} - w_{(r)})$, so $(w_{(r)})$ is a pseudo Cauchy sequence in $L$. Let $c \in L$ be a limit. Then $\nu(c - w_{(r)}) = a_{r + 1}$ for large $r$, so $\nu(w - c) \ge a_{r + 1}$ for large $r$, and $\nu(w - c) \ge \delta$. This contradicts the hypothesis. So the sequence has no limit in $L$. The field $K_0$ is a function field of transcendence degree $m$ over $k$, with the value group $\Gamma$ of rational rank $m$ and the residue field $k$. So the proof of Theorem 4.2.5 applies to it, and $L$ is algebraically maximal. By Theorem 4.2.6, $\nu(P(w_{(r)}))$ is eventually constant for each nonzero $P \in L[Y]$.

Step 2 (the Taylor bound). Apply Lemma 4.2.22 to $L$, the sequence $(w_{(r)})$ and $z = w$, with $\nu(w - w_{(r)}) = a_{r + 1}$ strictly increasing. Let $P \in L[Y]$ be nonconstant, and let $\beta_i = \nu(P^{[i]}(w))$. For large $r$ we get: $\nu(P(w_{(r)})) = \nu(P(w))$, the value $\psi_r = \nu(P(w) - P(w_{(r)})) = \min_{i \ge 1}(\beta_i + ia_{r + 1})$ increases strictly, and $\nu(P^{[i]}(w_{(r)})) = \beta_i$ for each $i \ge 1$ with $P^{[i]} \ne 0$ (apply the lemma to $P^{[i]}$). If $\psi_r < \nu(P(w))$ for a large $r$, then $\nu(P(w_{(r)})) = \psi_r \ne \nu(P(w))$, which is false. Since $\psi_r$ increases strictly, $\psi_r > \nu(P(w))$ for large $r$. So for large $r$ and each $i \ge 1$ with $P^{[i]} \ne 0$:
$$\nu(P^{[i]}(w_{(r)})) + ia_{r + 1} \ge \psi_r > \nu(P(w)) = \nu(P(w_{(r)})). \qquad (\mathrm{T}_r)$$

Step 3 (the data). Write each $\sigma \in \Sigma$ as $f_\sigma(w)/f'_\sigma(w)$ with $f_\sigma, f'_\sigma \in L_0[Y] \setminus \{0\}$, and let $Z$ be the set of these polynomials. Choose $r$ such that $(\mathrm{T}_r)$ and $\nu(P(w_{(r)})) = \nu(P(w))$ hold for each $P \in Z$. Put $b = w_{(r)} \in L_0$, $a = a_{r + 1} \in \Gamma$, $c = c_{r + 1} \in k^\times$ and $T = (w - b)/x^a \in E'$. Then $\nu(T - c) = \nu(w - w_{(r + 1)}) - a = a_{r + 2} - a_{r + 1} > 0$. For $P \in Z$ write $P(b) = \sum_\lambda p_\lambda x^\lambda$ with $\lambda \in \Gamma$, and let $\lambda_P = \nu(P(b)) = \min\{\lambda : p_\lambda \ne 0\}$. For $i \ge 1$ write $P^{[i]}(b)x^{ia} = \sum_\mu q_{i, \mu}x^\mu$. Each $\mu$ with $q_{i, \mu} \ne 0$ has $\mu \ge \nu(P^{[i]}(b)) + ia > \lambda_P$ by $(\mathrm{T}_r)$. Let $S \subseteq \Gamma$ be the finite set of the elements $\lambda - \lambda_P$ with $p_\lambda \ne 0$, $\mu - \lambda_P$ with $q_{i, \mu} \ne 0$, for $P \in Z$ and $i \ge 1$, and $\nu(\sigma) - \nu(\tau)$ for $\sigma, \tau \in \Sigma$ with $\nu(\sigma) \ge \nu(\tau)$. All are $\ge 0$. Lemma 3.48.5 gives a basis $h_1, \dots, h_m$ of $\Gamma$ with $h_i > 0$ and $S \subseteq \sum_i\mathbb{N}h_i$. Put $u_i = x^{h_i} \in L_0$. For $\lambda \in \Gamma$ write $\lambda = \sum_in_i(\lambda)h_i$. Then $x^\lambda = u^{n(\lambda)}$, so $L_0 = k[u^{\pm 1}]$.

Step 4 (the ring). We have $E' = K_0(w) = k(u, T)$, which has the transcendence degree $m + 1$ over $k$. So $u_1, \dots, u_m, T$ are algebraically independent over $k$. Let $A = k[u, T]_{(u, T - c)}$. It is a regular local ring of dimension $m + 1$ with the regular system of parameters $u_1, \dots, u_m, T - c$, essentially of finite type over $k$, with fraction field $E'$. A polynomial $\phi \in k[u, T]$ is $\phi(0, c)$ plus a polynomial in $u_1, \dots, u_m, T - c$ without constant term. The latter has a positive value. So $\nu(\phi) = 0$ if $\phi(0, c) \ne 0$, and $\nu(\phi) > 0$ otherwise. So $A \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_A = A \cap \mathfrak{m}_\nu$. So $(A, \{u_1, \dots, u_m\})$ is a state of $E'$, and part 1 holds with $z = T - c$.

Step 5 (monomials and order). Let $P \in Z$. The Taylor formula gives
$$P(w) = P(b + x^aT) = u^{n(\lambda_P)}\Big(p_{\lambda_P} + \sum_{\lambda \ne \lambda_P}p_\lambda u^{n(\lambda - \lambda_P)} + \sum_{i \ge 1}\sum_\mu q_{i, \mu}u^{n(\mu - \lambda_P)}T^i\Big).$$
Each exponent $n(\cdot)$ in the bracket lies in $\mathbb{N}^m \setminus \{0\}$, since the differences are positive elements of $\sum_i\mathbb{N}h_i$. So the bracket lies in $p_{\lambda_P} + \mathfrak{m}_A$, and it is a unit. So $P(w)$ is a monomial of $(A, D)$, and so is each $\sigma \in \Sigma$, with an exponent $c_\sigma \in \mathbb{Z}^m$ and $\nu(\sigma) = \sum_i(c_\sigma)_ih_i$. Part 3 follows as in Step 7 of the proof of Theorem 5.9.7. $\square$

### The property M

**Theorem 5.9.9 (the property M for the bridge field).** In the bridge setting assume one of these two conditions.

- (a) $G$ is not finitely generated, and the residue field of $E'$ is $k$.
- (b) The hypotheses of Proposition 5.9.8 hold.

Then M($E'$) holds.

Status: a result of this project, with the input of Theorem 5.9.7 or of Proposition 5.9.8. The proof is new, and it is not yet in a journal. No outside expert has read it.

This statement is not in Lean.

*Proof.* The field $E'$ is finitely generated over $k$, and $\nu$ is trivial on $k$, so $(E', \nu)$ is a valued function field over $k$. Theorem 5.9.7 in case (a), or Proposition 5.9.8 in case (b), with $\Sigma = \{1\}$, gives a state of $E'$. Let $(A_0, D_0)$ be a state of $E'$, and let $\Sigma \subseteq E'^\times$ be finite. Write $A_0 = (k[e_1, \dots, e_s])_{\mathfrak{q}}$ with $e_1, \dots, e_s \in A_0 \setminus \{0\}$ and a prime ideal $\mathfrak{q}$. Let $\Sigma' = \Sigma \cup D_0 \cup \{e_1, \dots, e_s\} \cup \{1\}$. Theorem 5.9.7 or Proposition 5.9.8 for $\Sigma'$ gives a state $(A, D)$ in which each element of $\Sigma'$ is a monomial and $\Sigma'$ is totally ordered by divisibility. Each $e_i$ has $\nu(e_i) \ge 0$ and is comparable with $1$. So $e_i \in A$ by rule (C) of Definition 3.45.2. So $k[e_1, \dots, e_s] \subseteq A$. Since $A_0$ is dominated by $\nu$, we have $\mathfrak{q} = k[e] \cap \mathfrak{m}_\nu$. So each element of $k[e] \setminus \mathfrak{q}$ has the value $0$, and it is a unit of $A$ by rule (U). So $A_0 \subseteq A$. The elements of $D_0$ are monomials of $(A, D)$. So $(A, D)$ is later than $(A_0, D_0)$, and it has the required properties for $\Sigma \subseteq \Sigma'$. $\square$

### The setting in the proof of Theorem 5.1.1

**Corollary 5.9.10 (the bridge setting in Chapter 5).** Let $k$, $m$, $(F, \nu)$, $G$, $x_1, \dots, x_m$, $\Gamma$, $\varphi$, $t$ and $\lambda$ be as in steps (i) to (iii) of the proof of Theorem 5.1.1 in Section 5.5. Put $\Omega = F^h$.

1. Let $\lambda < \infty$, and let $V''$ be as in Theorem 5.5.3. Then the bridge setting holds with $w = V''$, the support $S(V'') = \{a_1 < a_2 < \cdots\}$ of Lemma 5.5.1 and its coefficients, and $\delta = \lambda_V$. The residue field of $k(x, V'')$ is $k$. If $G$ is finitely generated, then the hypotheses of Proposition 5.9.8 hold.
2. Let $\lambda = \infty$, and let $t'$ be as in Lemma 3.55.18. Then the bridge setting holds with $w = t'$, the support of $t'$ of Lemma 3.55.15, part 4, and $\delta = \infty$. The residue field of $k(x, t')$ is $k$. If $G$ is finitely generated, then the hypotheses of Proposition 5.9.8 hold.

In both cases M($k(x, w)$) holds by Theorem 5.9.9, and this does not use Theorem 3.47.2.

Status: a result of this project, from Lemmas 5.5.1 and 5.5.2, Theorem 5.5.3, and Lemmas 3.55.5, 3.55.15, 3.55.17 and 3.55.18. It carries their cited input, among it [Kuh10, Theorem 1.1] through Lemma 5.5.2. The proof is new, and it is not yet in a journal. No outside expert has read it.

This statement is not in Lean.

*Proof.* In both cases $\Omega = F^h$ is henselian with real values, $k \subseteq \Omega$, and $\nu$ is trivial on $k$. The values of the $x_i$ are positive and linearly independent over $\mathbb{Q}$ by step (i). Each element of $G/\Gamma$ has a finite order prime to $p$ by step (i). The homomorphism $\varphi$ of Lemma 3.55.11 has the properties of Definition 5.9.1, part 3. If $G$ is finitely generated, then $\Gamma = G$ by step (i).

(1) By Theorem 5.5.3, part 1, $V''$ is a coordinate of $F^h$ over $B$ with $\operatorname{dist}(V'', B) = \lambda_V$. Lemma 5.5.1, part 2, gives the infinite strictly increasing sequence $a_1 < a_2 < \cdots$ in $G$ with the limit $\lambda_V$, the coefficients $c_i \in k^\times$, and $\nu(V'' - V''_{(n)}) = a_{n + 1}$. Lemma 5.5.2, part 2, and Theorem 5.5.3, part 2, give $\Gamma + \sum_j\mathbb{Z}a_j = G_{V''} = G$, and the residue field of $k(x, V'')$ is $k$. Let $G$ be finitely generated. Then $\Gamma = G$, $K_G = K_0$ and $B = K_0^h$. The coordinate $V''$ is transcendental over $B$, so over $K_0$. The extension $F^h | B$ is immediate, and $V'' \in F^h \setminus B$. So Lemma 4.5.2 gives $\nu(V'' - c) < \lambda_V = \delta$ for each $c \in K_0^h$.

(2) By Lemma 3.55.18, $t' \in F \cap C$, $(x, t')$ is a $p$-basis of $F$, and $G(t') = \Gamma_F = G$. By Lemma 3.55.5, part 2, $t'$ is transcendental over $K_0$. Let $a_1 < a_2 < \cdots$ be the support of $t'$ with the coefficients $c_i$ (Lemma 3.55.15, part 4). If the support were finite, then $t' = t'_{(n)}$ for some $n$, and $t'_{(n)} \in K_\infty$ is algebraic over $K_0$ by Lemma 3.55.14, part 4, which is false. So the support is infinite, $a_n \to \infty$, and $\nu(t' - t'_{(n)}) = a_{n + 1}$. These values are computed in $\hat F$, and $t'$ and $t'_{(n)}$ lie in $F^h \subseteq \hat F$, so the same holds in $\Omega$. Also $\Gamma + \sum_j\mathbb{Z}a_j = G(t') = G$. The residue field of $k(x, t') \subseteq F$ is $k$, because the residue field of $F$ is $k$. If $G$ is finitely generated, then $G = \Gamma$, $w = t'$ is transcendental over $K_0$, and $\delta = \infty$.

In both cases Theorem 5.9.9 applies, in case (a) if $G$ is not finitely generated and in case (b) if it is. Its proof uses Lemma 3.48.5, [Har, Chapter I, Theorem 1.8A], and in case (b) with $\delta < \infty$ Theorems 4.2.5 and 4.2.6 and Lemma 4.2.22. It does not use Theorem 3.47.2, Theorem 3.46.15 or [Ful93]. $\square$

**Remark 5.9.11 (comparison with Section 3.47).** Section 3.47 proves Theorem 3.47.2 in case (a) for each field in Setting RF whose value group is not finitely generated, and it gets the infinite chain from Theorem 3.46.15. This section treats only the fields of the bridge setting. There the chain comes from the support of $w$: the polynomial $Q_l$ is the norm of the truncation $b_l$ just below the first exponent outside $H_{l - 1}$, and Lemma 5.9.2 puts it in $L_0[Y]$ without Lemma 3.46.12. The toric chart of Theorem 5.9.7 has the relations, the parameters and the count of dimensions of Propositions 3.47.5 and 3.47.7. Lemma 3.48.5 replaces the cone of Lemma 3.47.4 and its input [Ful93, Section 2.6]. Lemma 3.48.5 is known, and it is in Lean. So in this use, the inputs [Kuh10], [Nar21], [NN] and [Ful93] of case (a) are not needed for the chart. The chart argument itself is the same, and the warning of Section 5.1 (the quoted input, item 7), that the project knows no literature support for case (a), applies to Theorem 5.9.7 too. In the case $G = \Gamma$ with $\delta < \infty$, Proposition 5.9.8 is a different proof from Proposition 3.47.8, but it uses the algebraic maximality of $K_0^h$, so [Kuh10, Theorem 1.1] through Theorem 4.2.5.

### What this section does not prove

- It does not prove Theorem 3.47.2 or its case (a) in general. It proves M($E'$) only for the fields $E' = k(x, w)$ of the bridge setting, where the support of $w$ gives the chain. It does not prove Theorem 3.46.15.
- The toric chart is not a new method. Theorem 5.9.7 repeats the chart of Propositions 3.47.5 and 3.47.7 for this chain. It is a second written form of that argument and not an independent check, and the project knows no literature support for it.
- It does not treat a finitely generated $G$ with $\Gamma \ne G$ (case (b) of Theorem 3.47.2 at a level $l \ge 1$). The proof of Theorem 5.1.1 avoids this case by step (i).
- It does not remove [Kuh10, Theorem 1.1] from Theorem 5.1.1. It enters through Theorem 5.2.6 and Lemma 5.5.2, which give the hypotheses of Corollary 5.9.10, and through Theorem 4.2.5 in Proposition 5.9.8 when $\delta < \infty$.
- It does not check again Sections 5.2 to 5.5 or Section 3.55, which give the bridge setting in Corollary 5.9.10.
- It does not treat the wild case $\dim_{\mathbb{F}_p}G/pG < m$, and it says nothing on limit key polynomials.
- It gives no bound on the level $n$ or on the basis of Lemma 3.48.5 in terms of $\Sigma$.

### Status

- Lemma 5.9.2 is elementary. Lemmas 5.9.3 to 5.9.6, Theorem 5.9.7, Proposition 5.9.8, Theorem 5.9.9 and Corollary 5.9.10 are results of this project, with a written proof. The proofs are new, and they are not in a journal.
- The argument of the research notes behind Lemmas 5.9.3 to 5.9.6 and Theorem 5.9.7 had one audit inside the project. The audit found that the chain is built directly from the support, and that the chart repeats the chart of Section 3.47. The text of this section had no check by a reader other than its writer.
- No outside expert has read the section.
- The section depends on Lemma 3.48.5 (known, Volume 5, Lemma 2.1.4), on [Har, Chapter I, Theorem 1.8A], on Theorems 4.2.5 and 4.2.6 and Lemma 4.2.22 for Proposition 5.9.8 with $\delta < \infty$, and on Sections 3.55 and 5.5 for Corollary 5.9.10.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The section comes from the research notes on the geometric bridge. The notes take the support of $w$ and the equality $G = \Gamma + \sum_j\mathbb{Z}a_j$ as hypotheses. Corollary 5.9.10 supplies them from Sections 3.55 and 5.5. We changed the notes in these points. The notes build the basis of $H_n$ by a construction in a rational cone with a local reduction of determinants. We use Lemma 3.48.5 instead. It is known (Volume 5, Lemma 2.1.4), and it is in Lean as `Singularity.latticeLemma`. For a finitely generated $G$ and a finite distance, the notes say that defectlessness gives a best approximation, with no more detail. Steps 1 and 2 of the proof of Proposition 5.9.8 give the argument, and they show that it uses Theorem 4.2.5, so [Kuh10, Theorem 1.1]. The table of dependencies in the notes says that this part needs no such input. That claim is wrong. The notes do not state that the residue field of $E'$ must be $k$ for $\kappa_l$ to exist, or that $\Omega$ must be henselian for $K_0^h \subseteq \Omega$. Definition 5.9.1 and the statements add these hypotheses. The last parameter $Q_{n + 1}/M_n$ of the notes is not needed: $u_1, \dots, u_m, z$ already form a regular system of parameters.

- [Mac36] S. MacLane, A construction for absolute values in polynomial rings, Trans. Amer. Math. Soc. 40 (1936), 363-395. Background for the chain of key polynomials.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, in the form of Theorem 4.2.6, and the core lemma in the form of Lemma 4.2.22, in Proposition 5.9.8.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Theorem 4.2.5 in Proposition 5.9.8, and through Lemma 5.5.2 in Corollary 5.9.10.
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press, 1993. Not used in this section: Lemma 3.48.5 takes the place of the cone of Lemma 3.47.4. Lemma 3.48.5 itself cites [Ful93] in its proof.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter I, Theorem 1.8A, the dimension formula, in Theorem 5.9.7.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 14, regular systems of parameters and quotients of regular local rings, in Theorem 5.9.7.
