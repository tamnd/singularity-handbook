---
title: "Key polynomials over a monomial base"
nodes: [SG0000000Z, SG00000010]
sources: [Kuh10, San17, Vaq07, Mac36, KK05, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Key polynomials over a monomial base

This section reports the forty-sixth research result. It studies a valuation $\nu$ of a rational function field $E = K_0(y)$, where $K_0 = k(u_1, \dots, u_m)$ carries a monomial valuation. Here $k$ is algebraically closed of characteristic $p > 0$, the valuation $\nu$ has rank one and residue field $k$, and the values $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$. The main point is that the MacLane-Vaquié chain of $\nu$ on $K_0[y]$ has no limit augmentation (Lemma 3.46.13). So the key polynomials form one chain $Q_1, Q_2, \dots$ of an elementary kind, and this chain has exactly three outcomes (Theorem 3.46.15): a value outside $\mathbb{Q}\Gamma_0$ (case V), an infinite chain (case (a)), or a plateau (case (b)). Case (a) occurs if and only if the value group is not finitely generated, and there is no condition on $p$. On the plateau the valuation is given by an expansion in one polynomial of large value (Proposition 3.46.16). Section 3.47 uses these results to build regular charts and to prove local uniformization for these fields. The field $E$ has transcendence degree $m + 1$ over $k$, and its transcendence defect $m + 1 - \operatorname{rr}\Gamma$ is 0 in case V and 1 in cases (a) and (b). So the section treats one family of fields of transcendence defect at most one. Local uniformization in characteristic $p$ in dimension 4 or more is open, and this section does not prove it.

### Motivation

Section 3.43 shows that, in transcendence degree 4 over an algebraically closed field $k$, the open part of local uniformization is the class of the valuations of rank one with residue field $k$. The simplest fields of this class contain a subfield $K_0 = k(u_1, \dots, u_m)$ on which the valuation is monomial, and they have transcendence degree one over $K_0$. If the field is $K_0(y)$ with $y$ transcendental, then the valuation is a valuation of the polynomial ring $K_0[y]$, and the theory of key polynomials of Volume 3, Section 3.3, describes it.

In general this description needs limit key polynomials (Volume 3, Definition 3.3.25), and these are the source of defect (Volume 3, Section 3.2). The theorem of Vaquié, in the form of the defect formula, says that a limit step gives defect in a finite extension of the base. The base $K_0$ with a monomial valuation is defectless by the generalized stability theorem of Kuhlmann [Kuh10]. So there is no limit step, and the chain of key polynomials is a chain of ordinary augmentations. We prove this directly with a count of ramification (Lemma 3.46.13). Then we describe the chain with elementary words: a sequence of monic polynomials $Q_j$ of maximal value in their degree, with $\deg Q_{j+1} = e_j \deg Q_j$, where $e_j$ is the order of the new value modulo the old value group.

### Setting

**Definition 3.46.1 (Setting RF).** Let $k$ be an algebraically closed field of characteristic $p > 0$, let $m \ge 1$, let $K_0 = k(u_1, \dots, u_m)$ be a rational function field, and let $E = K_0(y)$ with $y$ transcendental over $K_0$. Let $\nu$ be a valuation of $E$ that is trivial on $k$, has rank one and residue field $k$, and such that $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$. We regard the values as real numbers. We write $\Gamma_0 = \bigoplus_i \mathbb{Z}\nu(u_i)$, $\Gamma = \nu(E^\times) \subset \mathbb{R}$, $L_0 = k[u_1^{\pm 1}, \dots, u_m^{\pm 1}]$, $u^a = u_1^{a_1} \cdots u_m^{a_m}$ for $a \in \mathbb{Z}^m$, and $\operatorname{rr}\Gamma = \dim_{\mathbb{Q}} (\Gamma \otimes \mathbb{Q})$ for the rational rank.

This statement is not in Lean.

The restriction of $\nu$ to $K_0[y]$ is a valuation of $K_0[y]$ with support 0, because $y$ is transcendental over $K_0$. It extends the restriction $v = \nu|_{K_0}$. We use the same letter $\nu$ for it. The residue field of $\nu$ is $k$; so for each $g \in E$ with $\nu(g) = 0$ there is exactly one $c \in k^\times$ with $\nu(g - c) > 0$, the *residue* of $g$.

**Lemma 3.46.2 (the monomial base).** In Setting RF:

1. For $b = \sum_a c_a u^a \in L_0 \setminus \{0\}$ with $c_a \in k$, the values $\nu(c_au^a) = \sum_i a_i\nu(u_i)$ of the terms with $c_a \ne 0$ are pairwise different, and $\nu(b)$ is the least of them.
2. $\nu(K_0^\times) = \Gamma_0$.
3. The residue field of $\nu$ on $K_0$ is $k$.

This statement is not in Lean.

*Proof.* (1) If $\sum_i a_i\nu(u_i) = \sum_i a'_i\nu(u_i)$, then $a = a'$, because the $\nu(u_i)$ are linearly independent over $\mathbb{Q}$. So different exponents give different values. If the least value of a term is attained only once, then $\nu(b)$ is this value, by the strict triangle inequality. (2) Each $b \in K_0^\times$ is a quotient of two elements of $k[u] \setminus \{0\}$, so $\nu(b) \in \Gamma_0$ by (1). The values $\nu(u_i)$ generate $\Gamma_0$. (3) Let $b = b_1/b_2$ with $b_1, b_2 \in k[u] \setminus \{0\}$ and $\nu(b) = 0$. Let $c_1u^{a_1}$ and $c_2u^{a_2}$ be the terms of $b_1$ and $b_2$ of least value. Then $\nu(u^{a_1}) = \nu(b_1) = \nu(b_2) = \nu(u^{a_2})$, so $a_1 = a_2$ by (1). Write $b_i = c_iu^{a_i}(1 + g_i)$ with $g_i \in L_0$. Each term of $g_i$ has a positive value, so $\nu(g_i) > 0$. Then $b = (c_1/c_2)(1 + g_1)/(1 + g_2)$, and $\nu(b - c_1/c_2) > 0$. So the residue of $b$ is $c_1/c_2 \in k$. $\square$

### The cited input

We use three results from the literature. The first one is the generalized stability theorem. A valued function field $(F/K, v)$ is *without transcendence defect* if $\operatorname{trdeg}(F/K) = \operatorname{rr}(v(F^\times)/v(K^\times)) + \operatorname{trdeg}(\kappa_F/\kappa_K)$, where $\kappa_F$ and $\kappa_K$ are the residue fields. A valued field is *defectless* if each of its finite extensions satisfies $\sum_i e_if_i = n$, with the sum over all extensions of the valuation (Volume 3, Section 3.2).

**Theorem 3.46.3 (Kuhlmann, the generalized stability theorem).** "Let $(F|K, v)$ be a valued function field without transcendence defect. If $(K, v)$ is a defectless field, then $(F, v)$ is a defectless field." [Kuh10, Theorem 1.1]

This statement is not in Lean.

The second input is the theory of MacLane-Vaquié chains in the form of Nart [Nar21]. We cite the numbers of the arXiv version 1911.01714 (version 4). The published numbers can differ. Let $(K, v)$ be a valued field with values in $\mathbb{R}$, and let $\mu$ be a valuation of $K[y]$ that extends $v$, with values in $\mathbb{R} \cup \{\infty\}$. We write $\mu \le \mu'$ if $\mu(f) \le \mu'(f)$ for each $f$, and $\mu < \mu'$ if also $\mu \ne \mu'$. Two polynomials $f, g$ are *$\mu$-equivalent*, $f \sim_\mu g$, if $\mu(f - g) > \mu(f)$. A polynomial $\varphi$ *$\mu$-divides* $f$ if $f \sim_\mu \varphi h$ for some $h$. The polynomial $\varphi$ is *$\mu$-minimal* if each $f$ that $\varphi$ $\mu$-divides has $\deg f \ge \deg \varphi$, and *$\mu$-irreducible* if $\varphi$ $\mu$-divides $f$ or $g$ when it $\mu$-divides $fg$. The set $\mathrm{KP}(\mu)$ of *key polynomials* is the set of the monic polynomials that are $\mu$-minimal and $\mu$-irreducible. For $\mu$ with support 0 this agrees with Volume 3, Definition 3.3.3. The *degree* $\deg \mu$ is the least degree of a key polynomial. The group $\Gamma_\mu$ is generated by the finite values of $\mu$, and $\Gamma_{\mu, n}$ is the set of the values $\mu(a)$ of the nonzero $a$ with $\deg a < n$. The valuation $\mu$ is *commensurable* over $v$ if $\Gamma_\mu/v(K^\times)$ is a torsion group. For $\mu < \nu$, $\Phi_{\mu, \nu}$ is the set of the monic polynomials $\varphi$ of least degree with $\mu(\varphi) < \nu(\varphi)$. For $\varphi \in \mathrm{KP}(\mu)$ and $\gamma \in \mathbb{R} \cup \{\infty\}$ with $\gamma > \mu(\varphi)$, the *augmentation* $[\mu; \varphi, \gamma]$ is $[\mu; \varphi, \gamma](\sum_s a_s\varphi^s) = \min_s(\mu(a_s) + s\gamma)$, for the $\varphi$-expansion with $\deg a_s < \deg \varphi$ (Volume 3, Definition 3.3.4).

A key polynomial $\chi$ of $\mu$ is *proper* if there is a key polynomial $\varphi$ of $\mu$ of least degree with $\chi \not\sim_\mu \varphi$ [Nar21, Definition 1.6]. A *continuous family* of augmentations of $\mu$ is a family $\mathcal{A} = (\rho_i)_{i \in I}$, indexed by a totally ordered set $I$ without a largest element, with $\rho_i = [\mu; \chi_i, \beta_i]$, where the $\chi_i$ are key polynomials of $\mu$ of one degree, the $\beta_i > \mu(\chi_i)$ increase with $i$, and for $i < j$ the polynomial $\chi_j$ is a key polynomial of $\rho_i$ with $\chi_j \not\sim_{\rho_i} \chi_i$ and $\rho_j = [\rho_i; \chi_j, \beta_j]$ [Nar21, Definition 3.2]. A polynomial $f$ is *stable* if $\rho_i(f)$ is constant for all large $i$, and $\rho_{\mathcal{A}}(f)$ is this value (Volume 3, Definition 3.3.22). If each polynomial is stable, $\rho_{\mathcal{A}}$ is the *stable limit*. A *limit key polynomial* is a monic polynomial that is not stable, of least degree among these. For a limit key polynomial $\varphi$ and $\gamma > \rho_i(\varphi)$ for all $i$, the *limit augmentation* is $[\mathcal{A}; \varphi, \gamma](\sum_s a_s\varphi^s) = \min_s(\rho_{\mathcal{A}}(a_s) + s\gamma)$ (Volume 3, Definition 3.3.28).

**Theorem 3.46.4 (facts from the MacLane-Vaquié theory).** In the notation above:

1. [Nar21, Lemma 1.2, Theorem 1.4] If $\varphi \in \mathrm{KP}(\mu)$, then $\mu(f) = \min_s(\mu(a_s) + s\mu(\varphi))$ for the $\varphi$-expansion $f = \sum_s a_s\varphi^s$. Key polynomials are irreducible in $K[y]$. If $\varphi \in \mathrm{KP}(\mu)$ and $f$ is monic, then $\mu(f)/\deg f \le \mu(\varphi)/\deg \varphi$, with equality if and only if $f$ is $\mu$-minimal. In particular two key polynomials of $\mu$ of the same degree have the same value.
2. [Nar21, Definition 1.6, Lemma 1.7] If the relative ramification index $(\Gamma_\mu : \Gamma_{\mu, \deg \mu})$ is 1, each key polynomial of $\mu$ is proper. If $\chi$ is a proper key polynomial of $\mu$, then $\Gamma_{\mu, \deg \chi} = \Gamma_\mu$.
3. [Nar21, Theorem 1.10] If $\mu$ has support 0, $\mu$ is commensurable over $v$ and $\mathrm{KP}(\mu) \ne \emptyset$, then the residue field of $\mu$ on $K(y)$ contains an element that is transcendental over the residue field of $v$.
4. [Nar21, Proposition 2.1] If $\varphi \in \mathrm{KP}(\mu)$ and $\gamma > \mu(\varphi)$, then $\mu' = [\mu; \varphi, \gamma]$ is a valuation with $\mu < \mu'$, with support $\varphi K[y]$ if $\gamma = \infty$. If $\gamma < \infty$, then $\varphi$ is a key polynomial of $\mu'$ of least degree.
5. [Nar21, Proposition 2.2, Corollary 2.5] If $\mu < \nu$, then $\Phi_{\mu, \nu} \subseteq \mathrm{KP}(\mu)$, and $\Phi_{\mu, \nu}$ is one class of $\mu$-equivalence. If $\mu < \mu' < \nu$, then $\Phi_{\mu, \mu'} = \Phi_{\mu, \nu}$.
6. [Nar21, Proposition 3.1, Lemma 3.4] For a continuous family $\mathcal{A}$ of augmentations of $\mu$, the group $\Gamma_{\mathcal{A}} = \Gamma_{\rho_i}$ and the class $\Phi_{\mu, \mathcal{A}} = \Phi_{\mu, \rho_i} = [\chi_i]_\mu$ do not depend on $i$. If $\rho_{\mathcal{A}}$ is a stable limit, then $\rho_i < \rho_{\mathcal{A}}$ for each $i$. If the class $\Phi_{\mu, \mathcal{A}}$ is proper, then $\Gamma_\mu = \Gamma_{\mathcal{A}}$.
7. [Nar21, Proposition 3.5] Let $\varphi$ be a limit key polynomial of $\mathcal{A}$ and $\gamma > \rho_i(\varphi)$ for all $i$, with $\gamma \in \mathbb{R} \cup \{\infty\}$. Then $\mu' = [\mathcal{A}; \varphi, \gamma]$ is a valuation, with support $\varphi K[y]$ if $\gamma = \infty$, and $\rho_i < \mu'$ for each $i$. If $\gamma < \infty$, then $\varphi$ is a key polynomial of $\mu'$ of least degree. If the class $\Phi_{\mu, \mathcal{A}}$ is proper, then $\Gamma_{\mu'} = \langle \Gamma_\mu, \gamma \rangle$ if $\gamma < \infty$, and $\Gamma_{\mu'} = \Gamma_\mu$ if $\gamma = \infty$.
8. [Nar21, Section 4, Definition 4.1, Section 4.1, Theorem 4.3] Let $\nu$ be a valuation of $K[y]$ with support 0 that extends $v$. Then $\nu$ has a complete MacLane-Vaquié chain $\mu_0 \to \mu_1 \to \cdots$ with $\mu_0 < \mu_1 < \cdots \le \nu$. Here $\mu_0$ has depth zero, $\varphi_0 = y - a_0$ with $a_0 \in K$, and each step is ordinary, $\mu_{n+1} = [\mu_n; \varphi_{n+1}, \gamma_{n+1}]$, or limit, $\mu_{n+1} = [\mathcal{A}_n; \varphi_{n+1}, \gamma_{n+1}]$ with a continuous family $\mathcal{A}_n$ of augmentations of $\mu_n$ and a limit key polynomial $\varphi_{n+1}$. The polynomial $\varphi_n$ is a key polynomial of $\mu_n$ of least degree, $m_n = \deg \varphi_n$, and $\gamma_n = \mu_n(\varphi_n)$. For an ordinary step, $\Phi_{\mu_n, \mu_{n+1}} = [\varphi_{n+1}]_{\mu_n}$ and $m_n < m_{n+1}$. For a limit step, $\deg \Phi_{\mu_n, \mu_{n+1}} = m_n < m_{n+1}$ and $\varphi_n \notin \Phi_{\mu_n, \mu_{n+1}}$. With $\Gamma_{\mu_{-1}} = v(K^\times)$, each class $\Phi_{\mu_n, \mu_{n+1}}$ is proper and $\Gamma_{\mu_n} = \langle \Gamma_{\mu_{n-1}}, \gamma_n \rangle$. Exactly one of these holds: (finite depth) $\mu_r = \nu$ for some $r$; (quasi-finite depth $r$) the chain $\mu_0 \to \cdots \to \mu_r$ is finite, and $\nu$ is the stable limit of a continuous family $\mathcal{A} = (\rho_i)$ of augmentations of $\mu_r$, with $\deg \Phi_{\mu_r, \nu} = m_r$ and $\varphi_r \notin \Phi_{\mu_r, \nu}$; (infinite depth) the chain is infinite and $\nu$ is its stable limit.
9. [Nar21, Section 6.1, formula (19)] Let $e_n = (\Gamma_{\mu_n} : \Gamma_{\mu_{n-1}})$, let $f_n$ be the degree of the extension of the algebraic residue fields of the step $n$, and let $d_n = 1$ for an ordinary step and $d_n = m_{n+1}/m_n$ for a limit step. Then $m_{n+1} = e_nf_nd_nm_n$.

This statement is not in Lean.

In Setting RF the residue field of $v$ is the algebraically closed field $k$, so $f_n = 1$ in item 9. The third input is a lemma of Nart and Novacoski on the henselization. Let $K^h$ be the henselization of $(K, v)$ (Volume 3, Definition 3.1.3).

**Theorem 3.46.5 (Nart and Novacoski).** Assume that $v$ and $\mu$ have rank one and that $\mathrm{KP}(\mu) \ne \emptyset$. Then each key polynomial of $\mu$ is irreducible in $K^h[y]$. [NN, Section 7, Lemma "kp=kp"]

This statement is not in Lean.

The lemma of [NN] states more: "If $\mathrm{KP}(\mu) \ne \emptyset$, then $\mathrm{KP}(\mu^h) \cap K[x] = \mathrm{KP}(\mu)$. In particular, all key polynomials for $\mu$ are irreducible in $K^h[x]$." We use only the last sentence. We also use a standard fact [Kuh-book]: if $\varphi \in K[y]$ is irreducible, then the extensions of $v$ to the field $K[y]/(\varphi)$ correspond to the irreducible factors of $\varphi$ in $K^h[y]$. So if $\varphi$ is irreducible in $K^h[y]$, then $v$ has exactly one extension to $K[y]/(\varphi)$.

### The base field

**Lemma 3.46.6 (the base field).** In Setting RF:

1. $(K_0, v)$ is a defectless field.
2. For each $b \in K_0^\times$ and each $N \in \mathbb{R}$ there is $b' \in L_0$ with $\nu(b - b') > N$.

Status: a result of this project, with cited input ([Kuh10, Theorem 1.1]). The proof is new, and it is not yet in a journal.

Pointer: Corollary 5.12.4, part 1, gives part 1 without [Kuh10, Theorem 1.1].

This statement is not in Lean.

*Proof.* (1) The field $K_0$ is a function field over $k$ of transcendence degree $m$. Its value group $\Gamma_0$ has rational rank $m$ (Lemma 3.46.2), and its residue field is $k$. So $m = \operatorname{rr}(\Gamma_0/0) + \operatorname{trdeg}(k/k)$, and $(K_0/k, v)$ is without transcendence defect. The field $k$ with the trivial valuation is defectless: $k$ is algebraically closed, so it has no finite extension except $k$. Theorem 3.46.3 gives (1).

(2) Write $b = b_1/b_2$ with $b_1, b_2 \in k[u] \setminus \{0\}$. Let $cu^a$ be the term of $b_2$ of least value (Lemma 3.46.2). Then $b_2 = cu^a(1 - g)$ with $g \in L_0$, and each term of $g$ has a positive value, so $\nu(g) > 0$ and $\nu(1 - g) = 0$. If $g = 0$, take $b' = b$. Otherwise, for $n \ge 1$,
$$\frac{1}{b_2} = c^{-1}u^{-a}\sum_{j < n} g^j + c^{-1}u^{-a}\frac{g^n}{1 - g},$$
because $\sum_{j<n} g^j = (1 - g^n)/(1 - g)$. Let $b' = b_1c^{-1}u^{-a}\sum_{j<n} g^j \in L_0$. Then $b - b' = b_1c^{-1}u^{-a}g^n/(1 - g)$, and
$$\nu(b - b') = \nu(b_1) - \nu(u^a) + n\nu(g).$$
The number $\nu(g)$ is a positive real number, so this value is larger than $N$ for large $n$. $\square$

Part 2 uses rank one: $n\nu(g) \to \infty$ is the archimedean property of $\mathbb{R}$.

### The elementary chain

The idea is to build the key polynomials with no theory. In each degree $d$ we look at the values of the monic polynomials of degree $d$. If there is a largest value, we take a polynomial with this value as the next element of the chain. The new value is not in the group of the old values, and its order modulo this group gives the next degree.

For $d \ge 1$ let $S(d) = \{\nu(g) : g \in K_0[y] \text{ monic of degree } d\}$.

**Definition 3.46.7 (admissible sequence, box monomial).** In Setting RF, an *admissible sequence* of length $l \ge 0$ is a sequence $Q_1, \dots, Q_l$ of monic polynomials in $K_0[y]$ with these properties. Put $d_1 = 1$, $d_j = \deg Q_j$, $\gamma_j = \nu(Q_j)$, $\Gamma_j = \Gamma_{j-1} + \mathbb{Z}\gamma_j$ (with $\Gamma_0$ as in Setting RF), and $e_j = (\Gamma_j : \Gamma_{j-1})$. Then for each $j \le l$: $\gamma_j = \max S(d_j)$, $e_j < \infty$, and $d_{j+1} = e_jd_j$ if $j < l$. We define $d_{l+1} = e_ld_l$ (and $d_1 = 1$ if $l = 0$). Let $B_l = \prod_{j \le l}\{0, 1, \dots, e_j - 1\}$, and for $\alpha \in B_l$ write $Q^\alpha = Q_1^{\alpha_1} \cdots Q_l^{\alpha_l}$. A *box monomial* of level $l$ is a product $u^aQ^\alpha$ with $a \in \mathbb{Z}^m$ and $\alpha \in B_l$.

This statement is not in Lean.

Lemma 3.46.9 (iii) below shows $\gamma_j \notin \Gamma_{j-1}$ for $j \ge 1$, so $e_j \ge 2$. The first polynomial is $Q_1 = y - c$ for some $c \in K_0$.

**Lemma 3.46.8 (box expansion).** Let $Q_1, \dots, Q_l$ be admissible.

(i) Each $g \in K_0[y]$ of degree $< d_{l+1}$ has exactly one expansion $g = \sum_{\alpha \in B_l} b_\alpha Q^\alpha$ with $b_\alpha \in K_0$. If $g$ and the $Q_j$ are in $L_0[y]$, then each $b_\alpha$ is in $L_0$.

(ii) The map $B_l \to \Gamma_l/\Gamma_0$, $\alpha \mapsto \sum_j \alpha_j\gamma_j + \Gamma_0$, is a bijection. So for each $\gamma \in \Gamma_l$ there is exactly one box monomial of level $l$ with value $\gamma$. For $g$ as in (i), $\nu(g) = \min_\alpha(\nu(b_\alpha) + \sum_j \alpha_j\gamma_j)$, exactly one $\alpha$ gives the minimum, and $\nu(g) \in \Gamma_l$. If the $b_\alpha$ are in $L_0$, then $g$ is a finite sum $\sum c\,u^aQ^\alpha$ of box monomials with coefficients $c \in k^\times$, these terms have pairwise different values, and $\nu(g)$ is the least of them.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (i) The numbers $\sum_j \alpha_jd_j$ for $\alpha \in B_l$ are the integers $0, 1, \dots, d_{l+1} - 1$, each one time. This is the expansion of an integer in the mixed radix $(e_1, \dots, e_l)$, because $d_1 = 1$ and $d_{j+1} = e_jd_j$. The polynomial $Q^\alpha$ is monic of degree $\sum_j \alpha_jd_j$. So the $Q^\alpha$ form a basis of the $K_0$-space of the polynomials of degree $< d_{l+1}$, and the matrix that expresses them in the basis $1, y, \dots, y^{d_{l+1}-1}$ is triangular with 1 on the diagonal. If the $Q_j$ are in $L_0[y]$, then this matrix has entries in $L_0$, and so has its inverse. So each $b_\alpha$ is in $L_0$ if $g$ is in $L_0[y]$.

(ii) The group $\Gamma_l/\Gamma_0$ has $e_1 \cdots e_l$ elements, because $(\Gamma_j : \Gamma_{j-1}) = e_j$ for each $j$. The set $B_l$ has the same number of elements. The map is surjective, by induction on $l$. For $l = 0$ both sets have one element. For $l \ge 1$, the group $\Gamma_l/\Gamma_{l-1}$ is cyclic of order $e_l$ with the generator $\gamma_l$. So each element of $\Gamma_l$ is $\delta + \alpha_l\gamma_l$ with $\delta \in \Gamma_{l-1}$ and $0 \le \alpha_l < e_l$, and $\delta$ is in the image of $B_{l-1}$ modulo $\Gamma_0$ by induction. So the map is a bijection. For two box monomials with the same value $\gamma$, the bijection gives the same $\alpha$, and then $\nu(u^a) = \nu(u^{a'})$ gives $a = a'$ (Lemma 3.46.2). Now let $g = \sum_\alpha b_\alpha Q^\alpha$. The number $\nu(b_\alpha) + \sum_j\alpha_j\gamma_j$ is the value of the term $b_\alpha Q^\alpha$, and it lies in the class of $\alpha$ modulo $\Gamma_0$, because $\nu(b_\alpha) \in \Gamma_0$ (Lemma 3.46.2). So the values of the nonzero terms are in pairwise different classes, and in particular they are pairwise different. The strict triangle inequality gives the minimum rule with exactly one $\alpha$ at the minimum. The minimum is in $\Gamma_l$. If the $b_\alpha$ are in $L_0$, write each $b_\alpha$ as a sum of terms $cu^a$ with $c \in k^\times$. Two terms $cu^aQ^\alpha$ and $c'u^{a'}Q^{\alpha'}$ with the same value have $\alpha = \alpha'$, as above, and then $a = a'$. So the terms have pairwise different values, and $\nu(g)$ is the least value. $\square$

**Lemma 3.46.9 (maximal values).** Let $Q_1, \dots, Q_l$ be admissible, and let $d = d_{l+1}$.

(iii) If $S(d)$ has a maximum $\gamma$, then $\gamma \notin \Gamma_l$.

(iii') If $\gamma \in S(d)$ and $\gamma \notin \Gamma_l$, then $\gamma = \max S(d)$.

(iv) If $l \ge 1$, then $e_l\gamma_l \in \Gamma_{l-1}$, and $e_l\gamma_l$ is an element of $S(d)$ that is not the maximum of $S(d)$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (iii) Let $Q$ be monic of degree $d$ with $\nu(Q) = \gamma$, and assume $\gamma \in \Gamma_l$. By Lemma 3.46.8 (ii) there is a box monomial $N$ of level $l$ with $\nu(N) = \gamma$. It has degree $\sum_j\alpha_jd_j < d$. The residue field of $E$ is $k$, so $Q/N$ has a residue $c \in k^\times$, and $\nu(Q - cN) > \gamma$. But $Q - cN$ is monic of degree $d$. So $\gamma$ is not the maximum of $S(d)$, a contradiction. (iii') Let $\nu(Q) = \gamma$ with $Q$ monic of degree $d$, and assume that there is a monic $Q'$ of degree $d$ with $\nu(Q') > \gamma$. Then $\deg(Q - Q') < d$, so $\nu(Q - Q') \in \Gamma_l$ by Lemma 3.46.8 (ii). But $\nu(Q - Q') = \min(\nu(Q), \nu(Q')) = \gamma \notin \Gamma_l$, a contradiction. (iv) The number $e_l$ is the order of $\gamma_l$ modulo $\Gamma_{l-1}$, so $e_l\gamma_l \in \Gamma_{l-1}$. The polynomial $Q_l^{e_l}$ is monic of degree $e_ld_l = d$ with the value $e_l\gamma_l \in \Gamma_l$. By (iii), $S(d)$ has no maximum or a maximum outside $\Gamma_l$. In both cases $e_l\gamma_l$ is not the maximum. $\square$

In (iii) with $d = d_l$ and the sequence $Q_1, \dots, Q_{l-1}$, the maximum $\gamma_l$ of $S(d_l)$ is not in $\Gamma_{l-1}$. So $e_l \ge 2$ and $d_{l+1} > d_l$.

**Lemma 3.46.10 (the relation).** Let $Q_1, \dots, Q_l$ be admissible with $l \ge 1$, and let $\psi$ be monic of degree $d_{l+1}$ with $\nu(\psi) > e_l\gamma_l$. Let $M_l$ be the box monomial of level $l$ with value $e_l\gamma_l$. Then the exponent of $Q_l$ in $M_l$ is 0. Let $c_l \in k^\times$ be the residue of $Q_l^{e_l}/M_l$. Then
$$\psi = Q_l^{e_l} - c_lM_l + H_\psi, \qquad \deg H_\psi < d_{l+1}, \qquad \nu(H_\psi) > e_l\gamma_l.$$
$M_l$ and $c_l$ do not depend on $\psi$. If the $Q_j$ and $\psi$ are in $L_0[y]$, then $H_\psi$ is a sum of box monomials of level $l$ with coefficients in $k^\times$, and each of them has a value $> e_l\gamma_l$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* By Lemma 3.46.9 (iv), $e_l\gamma_l \in \Gamma_{l-1}$. The box monomials of level $l$ with $\alpha_l = 0$ are the box monomials of level $l - 1$, and they give all classes of $\Gamma_{l-1}/\Gamma_0$ (Lemma 3.46.8 (ii) for $l - 1$). The box monomial with value $e_l\gamma_l$ is unique, so it is one of them, and $M_l$ has $\alpha_l = 0$. Its definition does not use $\psi$, and so neither does $c_l$. Define $H_\psi = \psi - Q_l^{e_l} + c_lM_l$. The polynomials $\psi$ and $Q_l^{e_l}$ are monic of degree $d_{l+1}$, and $\deg M_l < d_{l+1}$, so $\deg H_\psi < d_{l+1}$. The value of $\psi$ is $> e_l\gamma_l$ by assumption, and the value of $Q_l^{e_l} - c_lM_l$ is $> e_l\gamma_l$ by the choice of $c_l$. So $\nu(H_\psi) > e_l\gamma_l$. If all polynomials are in $L_0[y]$, then Lemma 3.46.8 (ii) writes $H_\psi$ as a sum of box monomials with pairwise different values, and the least of them is $\nu(H_\psi) > e_l\gamma_l$. $\square$

For $\psi = Q_{l+1}$, when the sequence continues, we write $H_l = H_{Q_{l+1}}$. So $Q_{l+1} = Q_l^{e_l} - c_lM_l + H_l$. Here $\nu(Q_{l+1}) > e_l\gamma_l$ holds by Lemma 3.46.9 (iv).

**Proposition 3.46.11 (the elementary chain).** In Setting RF exactly one of the following holds. The outcome, the length $l$, the numbers $d_j, \gamma_j, e_j$ and the groups $\Gamma_j$ do not depend on the choice of the $Q_j$.

- (V) There is an admissible sequence $Q_1, \dots, Q_l$ with $l \ge 0$ and a monic $Q_{l+1}$ of degree $d_{l+1}$ with $\gamma_{l+1} = \nu(Q_{l+1}) = \max S(d_{l+1})$ and $\gamma_{l+1} \notin \mathbb{Q}\Gamma_0$. Then each $g \in K_0[y]$ is $g = \sum_j g_jQ_{l+1}^j$ with $\deg g_j < d_{l+1}$, $\nu(g) = \min_j(\nu(g_j) + j\gamma_{l+1})$ with exactly one $j$ at the minimum, and $\Gamma = \Gamma_l \oplus \mathbb{Z}\gamma_{l+1}$ is free of rank $m + 1$.
- (A) There is an infinite admissible sequence. Then $d_l \to \infty$, $\Gamma = \bigcup_l \Gamma_l$, the chain of the $\Gamma_l$ is strictly increasing, $\Gamma \subset \mathbb{Q}\Gamma_0$, and $\Gamma$ is not finitely generated.
- (P) There is an admissible sequence $Q_1, \dots, Q_l$ with $l \ge 0$ such that $S(d_{l+1})$ has no maximum. Then $S(d_{l+1}) \subset \Gamma_l$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* We build the sequence by induction. Let $Q_1, \dots, Q_l$ be admissible (for $l = 0$ the empty sequence). If $S(d_{l+1})$ has no maximum, we are in (P), and $S(d_{l+1}) \subset \Gamma_l$ by (iii'). If $S(d_{l+1})$ has a maximum $\gamma$, take a monic $Q_{l+1}$ of degree $d_{l+1}$ with $\nu(Q_{l+1}) = \gamma$. By (iii), $\gamma \notin \Gamma_l$. If $\gamma \notin \mathbb{Q}\Gamma_0$, we are in (V). Otherwise $\gamma \in \mathbb{Q}\Gamma_0 = \mathbb{Q}\Gamma_l$, so $e_{l+1} < \infty$, and the sequence $Q_1, \dots, Q_{l+1}$ is admissible. If this never stops, we are in (A). The data are canonical: $\gamma_1 = \max S(1)$ depends only on $\nu$, then $\Gamma_1$, $e_1$ and $d_2$ depend only on $\gamma_1$, then $\gamma_2 = \max S(d_2)$, and so on. So the outcome does not depend on the choices, and the three cases exclude each other.

(V) The group $\Gamma_l$ is in $\mathbb{Q}\Gamma_0$, so $\gamma_{l+1} \notin \mathbb{Q}\Gamma_l$, and $\nu(g_j) \in \Gamma_l$ by Lemma 3.46.8 (ii). So the values $\nu(g_j) + j\gamma_{l+1}$ of the nonzero terms are pairwise different, and the strict triangle inequality gives the minimum rule. So $\Gamma = \Gamma_l + \mathbb{Z}\gamma_{l+1}$, and the sum is direct. The group $\Gamma_l$ is a finitely generated subgroup of $\mathbb{R}$, so it is torsion free and free, and its rank is $\operatorname{rr}\Gamma_0 = m$. So $\Gamma$ is free of rank $m + 1$.

(A) Each $e_j \ge 2$, so $d_l \to \infty$ and $\Gamma_{l-1} \subsetneq \Gamma_l$. Each $g$ has degree $< d_{l+1}$ for some $l$, so $\nu(g) \in \Gamma_l$ by Lemma 3.46.8 (ii). So $\Gamma = \bigcup_l \Gamma_l \subset \mathbb{Q}\Gamma_0$. A finite set of generators of $\Gamma$ lies in one $\Gamma_l$, and then $\Gamma = \Gamma_l \ne \Gamma_{l+1}$, a contradiction. So $\Gamma$ is not finitely generated. $\square$

In case (A) we call $l$ the length $\infty$. In cases (V) and (P), $l$ is the length of the admissible sequence.

**Lemma 3.46.12 (coefficients in $L_0$).** In Setting RF:

1. In Proposition 3.46.11 the polynomials $Q_j$, and $Q_{l+1}$ in case (V), can be chosen in $L_0[y]$.
2. In case (P), for each real number $N < \sup S(d_{l+1})$ there is a monic $\psi \in L_0[y]$ of degree $d_{l+1}$ with $\nu(\psi) > N$.

Status: a result of this project. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $Q = y^d + \sum_{s<d} q_sy^s \in K_0[y]$ be monic of degree $d$, and let $\gamma \ge \nu(Q)$ be a real number. By Lemma 3.46.6 (2) choose $q'_s \in L_0$ with $\nu(q_s - q'_s) > \gamma - s\nu(y)$, and $q'_s = 0$ if $q_s = 0$. Put $Q' = y^d + \sum_s q'_sy^s$. Then $\nu(Q - Q') \ge \min_s(\nu(q_s - q'_s) + s\nu(y)) > \gamma \ge \nu(Q)$, so $\nu(Q') = \nu(Q)$. The definition of an admissible sequence and the outcomes of Proposition 3.46.11 depend only on the degrees and on the values of the $Q_j$. So we can replace each $Q_j$, and $Q_{l+1}$ in case (V), by such a $Q'_j$. This gives (1). For (2), choose a monic $Q$ of degree $d_{l+1}$ with $\nu(Q) > N$ and take $\psi = Q'$. $\square$

From now on all $Q_j$ are in $L_0[y]$. Then the division by a monic polynomial in $L_0[y]$ stays in $L_0[y]$, and all expansions of Lemmas 3.46.8 and 3.46.10 have coefficients in $L_0$. This is the reason for Lemma 3.46.12: without it, the expansion of a polynomial has coefficients in $K_0$, and these coefficients are not monomials in the charts of Section 3.47.

### No limit augmentation

The elementary chain does not yet say which case occurs for a given value group, and it does not describe the valuation on the plateau. For both points we compare it with the MacLane-Vaquié chain of Theorem 3.46.4, item 8. The first step is to show that this chain has no limit step. The idea: a limit step gives a field $K_0[y]/(\varphi)$ of degree $D$ over $K_0$ with only one extension of the valuation, and this extension has ramification index at most $m_n < D$ and residue degree 1. This is defect, and $K_0$ is defectless.

In Theorem 3.46.4, item 8, the index $e_n$ and the value $\gamma_n$ belong to the MacLane-Vaquié chain. In this subsection and the next one we write $e^*_n = (\Gamma_{\mu_n} : \Gamma_{\mu_{n-1}})$ and $\gamma^*_n = \mu_n(\varphi_n)$ for them, and we keep $e_j$ and $\gamma_j$ for an admissible sequence.

**Lemma 3.46.13 (no limit augmentation).** In Setting RF the MacLane-Vaquié chain of $\nu$ on $K_0[y]$ has no limit step.

Status: a result of this project, with cited input ([Kuh10, Theorem 1.1], [Nar21], [NN, Section 7]). The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Assume the contrary. Let $\mu_n \to \mu_{n+1}$ be the first limit step, with the continuous family $\mathcal{A} = (\rho_i)$ of augmentations of $\mu_n$ and the limit key polynomial $\varphi = \varphi_{n+1}$ of degree $D = m_{n+1}$. By Theorem 3.46.4, item 8, $D > m_n$.

*The index.* The residue field of $v$ is $k$, so $f_j = 1$ for each $j$ in Theorem 3.46.4, item 9. The steps $j < n$ are ordinary, so $m_{j+1} = e^*_jm_j$ for $j < n$. For the step $n$, $d_n = m_{n+1}/m_n$, so $m_{n+1} = e^*_nd_nm_n$ gives $e^*_n = 1$. We have $m_0 = \deg(y - a_0) = 1$ and $\Gamma_{\mu_{-1}} = v(K_0^\times) = \Gamma_0$ (Lemma 3.46.2). So
$$(\Gamma_{\mu_n} : \Gamma_0) = e^*_0e^*_1 \cdots e^*_n = m_n.$$

*The values of degree $< D$.* For each $i$ we have $\mu_n < \rho_i < \mu_{n+1}$ (Theorem 3.46.4, items 4 and 7), so $\Phi_{\mu_n, \mathcal{A}} = \Phi_{\mu_n, \rho_i} = \Phi_{\mu_n, \mu_{n+1}}$ by item 5. This class is proper by item 8. So $\Gamma_{\mathcal{A}} = \Gamma_{\mu_n}$ by item 6. Let $g$ be a nonzero polynomial with $\deg g < D$. The limit key polynomial $\varphi$ is an unstable polynomial of least degree, so $g$ is stable, and $\rho_{\mathcal{A}}(g) = \rho_i(g)$ for all large $i$. The $\varphi$-expansion of $g$ is $g$ itself, so $\mu_{n+1}(g) = \rho_{\mathcal{A}}(g)$. Next, $\mu_{n+1}(g) = \nu(g)$. If $\mu_{n+1} = \nu$, this is clear. Otherwise $\mu_{n+1} < \nu$, and $\gamma^*_{n+1} = \mu_{n+1}(\varphi) \le \nu(\varphi) < \infty$ because $\nu$ has support 0. So $\varphi$ is a key polynomial of $\mu_{n+1}$ of least degree (item 7), and $\Phi_{\mu_{n+1}, \nu} \subseteq \mathrm{KP}(\mu_{n+1})$ (item 5) has degree $\ge D$. So $\mu_{n+1}$ and $\nu$ agree on the polynomials of degree $< D$. In both cases
$$\nu(g) = \mu_{n+1}(g) = \rho_i(g) \in \Gamma_{\rho_i} = \Gamma_{\mathcal{A}} = \Gamma_{\mu_n} \quad \text{for large } i.$$

*The field $L$.* The polynomial $\varphi$ is a key polynomial of $\mu_{n+1}$, so it is irreducible in $K_0[y]$ (item 1). Let $L = K_0[y]/(\varphi)$, a field of degree $D$ over $K_0$, and let $\theta$ be the class of $y$. Each element of $L$ is $g(\theta)$ for exactly one $g$ with $\deg g < D$. By item 7 with $\gamma = \infty$, the limit augmentation $[\mathcal{A}; \varphi, \infty]$ is a valuation of $K_0[y]$ with support $\varphi K_0[y]$. On a polynomial $g$ of degree $< D$ its value is $\rho_{\mathcal{A}}(g) = \nu(g)$. So it induces the valuation $w$ of $L$ with $w(g(\theta)) = \nu(g)$ for $\deg g < D$, and $w$ extends $v$. The values of $w$ are in $\Gamma_{\mu_n}$ by the last display (item 7 also gives $w(L^\times) = \Gamma_{\mu_n}$, because the class $\Phi_{\mu_n, \mathcal{A}}$ is proper). So the ramification index $e(w/v) = (w(L^\times) : \Gamma_0)$ is at most $m_n$. The residue field of $w$ is $k$: if $w(g(\theta)) = 0$ with $\deg g < D$, then $\nu(g) = 0$, and $g$ has a residue $c \in k^\times$ in $E$. Since $D > m_n \ge 1$, $\deg(g - c) < D$, and $w(g(\theta) - c) = \nu(g - c) > 0$. So the residue degree $f(w/v)$ is 1.

*The contradiction.* Here $v$ and $\mu_{n+1}$ have rank one, and $\varphi \in \mathrm{KP}(\mu_{n+1})$. By Theorem 3.46.5, $\varphi$ is irreducible in $K_0^h[y]$. So $v$ has exactly one extension to $L$ [Kuh-book], and this extension is $w$. The field $K_0$ is defectless (Lemma 3.46.6), so $e(w/v)f(w/v) = [L : K_0] = D$. But $e(w/v)f(w/v) \le m_n < D$. $\square$

There is a cross-check, which we do not use. By the defect formula of Nart and Novacoski [NN, Theorem DF of Section 6], the defect of $L/K_0$ is the product of the ratios $\deg\mu_{j+1}/\deg\mu_j$ over the limit steps $j \le n$. This product is $D/m_n > 1$. Nart states the same in [Nar21, Corollary "mainDef"] for an extension with one extension of the valuation, and he attributes it to Vaquié. The statement of Lemma 3.46.13 is a special case of a result of San Saturnino (see "Notes and references" at the end of this section).

### The identification and the three cases

**Proposition 3.46.14 (identification).** Let $\mu_0 \to \mu_1 \to \cdots$ be the MacLane-Vaquié chain of $\nu$ on $K_0[y]$. All its steps are ordinary (Lemma 3.46.13).

1. Let $n \ge 0$ be such that the step $\mu_n \to \mu_{n+1}$ exists. Then $\gamma^*_n = \nu(\varphi_n) \notin \Gamma_{\mu_{n-1}}$, and $Q_1 = \varphi_0, Q_2 = \varphi_1, \dots, Q_{n+1} = \varphi_n$ is an admissible sequence with $d_{j+1} = m_j$, $\gamma_{j+1} = \gamma^*_j$ and $\Gamma_{j+1} = \Gamma_{\mu_j}$ for $j \le n$.
2. Finite depth gives case (V) of Proposition 3.46.11. Infinite depth gives case (A). Quasi-finite depth $r$ gives case (P) with $l = r$, and then $\Gamma = \Gamma_r$.

Status: a result of this project, with cited input ([Kuh10, Theorem 1.1], [Nar21], [NN, Section 7]). The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) We use induction on $n$, with this hypothesis for $n$: the sequence $Q_{j+1} = \varphi_j$ for $j < n$ is admissible, with $d_{n+1} = m_n$ and $\Gamma_n = \Gamma_{\mu_{n-1}}$. For $n = 0$ the sequence is empty, $d_1 = 1 = m_0$, and $\Gamma_0 = \Gamma_{\mu_{-1}}$ (Lemma 3.46.2). Assume the hypothesis for $n$, and assume that the step $\mu_n \to \mu_{n+1}$ exists. It is ordinary, so $m_{n+1} = e^*_nm_n$ (Theorem 3.46.4, item 9, with $f_n = d_n = 1$), and $m_{n+1} > m_n$ (item 8). So $e^*_n \ge 2$. Since $\Gamma_{\mu_n} = \langle \Gamma_{\mu_{n-1}}, \gamma^*_n \rangle$, this gives $\gamma^*_n \notin \Gamma_{\mu_{n-1}} = \Gamma_n$. Next, $\Phi_{\mu_n, \nu} = \Phi_{\mu_n, \mu_{n+1}} = [\varphi_{n+1}]_{\mu_n}$ (items 5 and 8; if $\mu_{n+1} = \nu$ the first equality is trivial), and this class has degree $m_{n+1} > m_n$. So $\mu_n(g) = \nu(g)$ for each $g$ of degree $< m_{n+1}$, and in particular $\nu(\varphi_n) = \mu_n(\varphi_n) = \gamma^*_n$. The polynomial $\varphi_n$ is monic of degree $m_n = d_{n+1}$, and its value is not in $\Gamma_n$. By Lemma 3.46.9 (iii'), $\gamma^*_n = \max S(d_{n+1})$. Put $Q_{n+1} = \varphi_n$. Then $\gamma_{n+1} = \gamma^*_n$, $\Gamma_{n+1} = \Gamma_n + \mathbb{Z}\gamma^*_n = \Gamma_{\mu_n}$, $e_{n+1} = e^*_n < \infty$, and $d_{n+2} = e_{n+1}d_{n+1} = e^*_nm_n = m_{n+1}$. This is the hypothesis for $n + 1$.

(2) Infinite depth: (1) holds for each $n$, so there is an infinite admissible sequence, and this is case (A).

Finite depth $r$: $\mu_r = \nu$, and (1) for $n < r$ gives the admissible sequence $Q_1, \dots, Q_r$ with $d_{r+1} = m_r$ and $\Gamma_r = \Gamma_{\mu_{r-1}}$. The polynomial $\varphi_r$ is a key polynomial of $\mu_r = \nu$, so $\mathrm{KP}(\nu) \ne \emptyset$. The residue field of $\nu$ on $E$ is $k$, so it has no element transcendental over $k$, and $\nu$ is not commensurable over $v$ by Theorem 3.46.4, item 3. So $\Gamma/\Gamma_0$ is not a torsion group. Now $\Gamma = \Gamma_{\mu_r} = \langle \Gamma_{\mu_{r-1}}, \gamma^*_r \rangle$, and $\Gamma_{\mu_{r-1}} = \Gamma_r \subset \mathbb{Q}\Gamma_0$. So $\gamma^*_r \notin \mathbb{Q}\Gamma_0$. The polynomial $\varphi_r$ is monic of degree $m_r = d_{r+1}$ with $\nu(\varphi_r) = \gamma^*_r \notin \Gamma_r$, so $\gamma^*_r = \max S(d_{r+1})$ by Lemma 3.46.9 (iii'). This is case (V) with $l = r$ and $Q_{r+1} = \varphi_r$.

Quasi-finite depth $r$: (1) for $n < r$ gives the admissible sequence $Q_1, \dots, Q_r$ with $d_{r+1} = m_r$ and $\Gamma_r = \Gamma_{\mu_{r-1}}$. Let $\mathcal{A} = (\rho_i)$ be the continuous family of item 8 with the stable limit $\nu$. The class $\Phi_{\mu_r, \nu}$ has degree $m_r$ and does not contain $\varphi_r$. It is one class (item 5), so each of its elements is not $\mu_r$-equivalent to the key polynomial $\varphi_r$ of least degree, and it is a proper class. By Theorem 3.46.4, item 2, $\Gamma_{\mu_r} = \Gamma_{\mu_r, m_r}$, the set of the values $\mu_r(a)$ with $\deg a < m_r$. For such $a$, $\mu_r(a) = \nu(a)$, because $m_r$ is the degree of $\Phi_{\mu_r, \nu}$. And $\nu(a) \in \Gamma_r$ by Lemma 3.46.8 (ii), because $\deg a < d_{r+1}$. So $\Gamma_{\mu_r} \subseteq \Gamma_r$. Next, $\rho_i < \nu$ (item 6), so $\Phi_{\mu_r, \mathcal{A}} = \Phi_{\mu_r, \rho_i} = \Phi_{\mu_r, \nu}$ by item 5. This class is proper, so $\Gamma_{\mathcal{A}} = \Gamma_{\mu_r}$ by item 6. Since $\nu$ is the stable limit, each value $\nu(g)$ is $\rho_i(g)$ for a large $i$, so it lies in $\Gamma_{\rho_i} = \Gamma_{\mathcal{A}} = \Gamma_{\mu_r} \subseteq \Gamma_r$. So $\Gamma = \Gamma_r$. Then $S(d_{r+1}) \subset \Gamma_r$, and $S(d_{r+1})$ has no maximum by Lemma 3.46.9 (iii). This is case (P) with $l = r$. $\square$

**Theorem 3.46.15 (the three cases).** In Setting RF exactly one of the cases of Proposition 3.46.11 occurs, and:

1. (V) holds if and only if $\operatorname{rr}\Gamma = m + 1$. Then $\Gamma$ is free of rank $m + 1$.
2. (A) holds if and only if $\Gamma$ is not finitely generated.
3. (P) holds if and only if $\Gamma$ is free of rank $m$. Then $\Gamma = \Gamma_l$.

There is no condition on $p$. We call (A) *case (a)* and (P) *case (b)*. The transcendence defect $m + 1 - \operatorname{rr}\Gamma$ of $(E/k, \nu)$ is 0 in case V and 1 in cases (a) and (b).

Status: a result of this project, with cited input ([Kuh10, Theorem 1.1], [Nar21], [NN, Section 7]). The proof is new, and it is not yet in a journal. Reading status: a reading inside the project (research notes, full-reading-2-chapter3) checked the proof line by line, with the index computation and the induction, given the quoted results, and found no false step. An outside expert has not read it.

This statement is not in Lean.

*Proof.* By Proposition 3.46.11, in (V) the group $\Gamma$ is free of rank $m + 1$, and in (A) it is not finitely generated and lies in $\mathbb{Q}\Gamma_0$. Assume (P) at level $l$. The MacLane-Vaquié chain has finite, quasi-finite or infinite depth (Theorem 3.46.4, item 8). By Proposition 3.46.14 (2), finite depth gives (V) and infinite depth gives (A). The cases of Proposition 3.46.11 exclude each other, so the depth is quasi-finite, of some depth $r$, and Proposition 3.46.14 (2) gives (P) at level $r$ with $\Gamma = \Gamma_r$. The level is canonical (Proposition 3.46.11), so $r = l$ and $\Gamma = \Gamma_l$. This group is a finitely generated subgroup of $\mathbb{R}$ with $\Gamma_0 \subseteq \Gamma_l \subset \mathbb{Q}\Gamma_0$, so it is free of rank $m$. So each case implies its property. In summary: in (V) the group is finitely generated of rational rank $m + 1$; in (A) it is not finitely generated and has rational rank $m$, because it lies in $\mathbb{Q}\Gamma_0$; in (P) it is finitely generated of rational rank $m$. Exactly one case occurs. If $\operatorname{rr}\Gamma = m + 1$, the case is not (A) or (P), so it is (V). If $\Gamma$ is not finitely generated, the case is not (V) or (P), so it is (A). If $\Gamma$ is free of rank $m$, the case is not (V), because of the rational rank, and not (A), so it is (P). The rational rank is $m + 1$ in case V and $m$ in cases (a) and (b), and this gives the transcendence defect. $\square$

The direction "(A) implies that $\Gamma$ is not finitely generated" is elementary. The direction "$\Gamma$ not finitely generated implies (A)" uses Lemma 3.46.13: it excludes a plateau with a value group larger than $\Gamma_l$.

### Stability on the plateau

In case (b) the elementary chain stops at a level $l$, and $S(d_{l+1})$ has no maximum. The next proposition says that the valuation is still an augmentation: for each polynomial $f$, the expansion of $f$ in one monic polynomial $\psi$ of degree $d_{l+1}$ with a large value computes $\nu(f)$ by the minimum rule. This is the form of the continuous family of Theorem 3.46.4, item 8, that Section 3.47 uses.

**Proposition 3.46.16 (stability on the plateau).** Assume (P) at level $l$, and let $d = d_{l+1}$. For each $f \in K_0[y]$ there is $\alpha_f \in \mathbb{R}$ with these properties.

1. For each monic $\psi \in K_0[y]$ of degree $d$ with $\beta = \nu(\psi) \ge \alpha_f$, and the $\psi$-expansion $f = \sum_j b_j\psi^j$ with $\deg b_j < d$,
$$\nu(f) = \min_j(\nu(b_j) + j\beta).$$
2. If $\psi$ is as in (1) and $\psi' \in K_0[y]$ is monic of degree $d$ with $\nu(\psi' - \psi) \ge \beta$, then $\nu(f) = \min_j(\nu(b'_j) + j\beta)$ for the $\psi'$-expansion $f = \sum_j b'_j\psi'^j$.
3. $S(d)$ contains elements $> \alpha_f$.

Status: a result of this project, with cited input ([Kuh10, Theorem 1.1], [Nar21], [NN, Section 7]). The proof is new, and it is not yet in a journal. Reading status: a reading inside the project (research notes, full-reading-2-chapter3) checked the proof line by line, properties (1) to (3) of $\alpha_f$, given the quoted results, and found no false step. An outside expert has not read it.

This statement is not in Lean.

*Proof.* By Theorem 3.46.15 and Proposition 3.46.14, $\nu$ has quasi-finite depth $r = l$. It is the stable limit of a continuous family $\rho_i = [\mu_r; \chi_i, \beta_i]$ of augmentations of $\mu_r$, with $\deg\chi_i = m_r = d$ (Theorem 3.46.4, items 6 and 8, and Proposition 3.46.14 (1)). Let $\gamma^*_r = \mu_r(\varphi_r)$.

*Step 1.* The valuations $\mu_r$ and $\nu$ agree on the polynomials of degree $< d$, because $d$ is the degree of $\Phi_{\mu_r, \nu}$. Also $\nu(\varphi_r) = \gamma^*_r$, because $\varphi_r$ has degree $d$ and $\varphi_r \notin \Phi_{\mu_r, \nu}$.

*Step 2.* Let $\psi$ be monic of degree $d$ with $\nu(\psi) > \gamma^*_r$. Write $\psi = \varphi_r + a$ with $\deg a < d$. Then $\nu(a) = \gamma^*_r$, because $\nu(\varphi_r) = \gamma^*_r < \nu(\psi)$, and $\mu_r(a) = \gamma^*_r$ by Step 1. The $\varphi_r$-expansion of $\psi$ is $a + 1 \cdot \varphi_r$, so $\mu_r(\psi) = \min(\gamma^*_r, \gamma^*_r) = \gamma^*_r < \nu(\psi)$ by Theorem 3.46.4, item 1. So $\psi \in \Phi_{\mu_r, \nu} \subseteq \mathrm{KP}(\mu_r)$ (item 5). For $\beta > \gamma^*_r$ let $[\psi, \beta] = [\mu_r; \psi, \beta]$. By item 4 and Step 1 this is a valuation with
$$[\psi, \beta]\Big(\sum_j b_j\psi^j\Big) = \min_j(\nu(b_j) + j\beta)$$
for the $\psi$-expansion. This value increases with $\beta$.

*Step 3.* Let $\psi, \psi'$ be as in Step 2, and let $\beta > \gamma^*_r$ with $\nu(\psi' - \psi) \ge \beta$. Then $[\psi, \beta] = [\psi', \beta]$. Proof: $\psi' = \psi + a$ with $\deg a < d$ and $\nu(a) \ge \beta$. The $\psi$-expansion of $\psi'$ is $a + 1 \cdot \psi$, so $[\psi, \beta](\psi') = \min(\nu(a), \beta) = \beta$. Let $f = \sum_j b'_j\psi'^j$ be the $\psi'$-expansion. Then
$$[\psi, \beta](f) \ge \min_j([\psi, \beta](b'_j) + j[\psi, \beta](\psi')) = \min_j(\nu(b'_j) + j\beta) = [\psi', \beta](f),$$
because $[\psi, \beta](b'_j) = \nu(b'_j)$ for $\deg b'_j < d$. The same argument with $\psi$ and $\psi'$ exchanged gives the other inequality. (This is a case of Volume 3, Lemma 3.3.16.)

*Step 4.* For each $i$, $\beta_i > \mu_r(\chi_i)$, because $\rho_i$ is an augmentation. Also $\mu_r(\chi_i) = \gamma^*_r$: the polynomials $\chi_i$ and $\varphi_r$ are key polynomials of $\mu_r$ of the same degree $m_r$, so they have the same value by Theorem 3.46.4, item 1. And $\nu(\chi_i) \ge \rho_i(\chi_i) = \beta_i$, because $\rho_i < \nu$. Now fix $f$. Since $\nu$ is the stable limit, there is $i$ with $\rho_i(f) = \nu(f)$. Put $\alpha_f = \beta_i$. Then $\alpha_f > \gamma^*_r$.

Proof of (1). Let $\psi$ be monic of degree $d$ with $\beta = \nu(\psi) \ge \beta_i$. Then $\nu(\psi - \chi_i) \ge \min(\nu(\psi), \nu(\chi_i)) \ge \beta_i$, and Step 3 gives $[\psi, \beta_i] = [\chi_i, \beta_i] = \rho_i$. Each term $\nu(b_j) + j\beta$ is $\nu(b_j\psi^j)$. So, with Step 2,
$$\nu(f) = \rho_i(f) = [\psi, \beta_i](f) \le [\psi, \beta](f) = \min_j \nu(b_j\psi^j) \le \nu(f).$$
So all terms are equal, and $\nu(f) = [\psi, \beta](f) = \min_j(\nu(b_j) + j\beta)$.

Proof of (2). We have $\nu(\psi') \ge \min(\nu(\psi), \nu(\psi' - \psi)) \ge \beta > \gamma^*_r$, so Step 3 applies to $\psi, \psi'$ and $\beta$. With (1), $\nu(f) = [\psi, \beta](f) = [\psi', \beta](f) = \min_j(\nu(b'_j) + j\beta)$.

Proof of (3). We have $\nu(\chi_i) \in S(d)$ and $\nu(\chi_i) \ge \beta_i = \alpha_f$. The set $S(d)$ has no maximum, so it contains an element larger than $\nu(\chi_i)$, and this element is $> \alpha_f$. $\square$

For $l = 0$ the plateau is the case of an immediate extension $E/K_0$, and then Proposition 3.46.16 is a statement on pseudo-convergent sequences. For $l \ge 1$ we know no proof that avoids the structure theory of MacLane-Vaquié chains.

### Examples

**Example 3.46.17 (case (a) with $\Gamma = \mathbb{Z}[1/\ell]$).** Let $m = 1$, $u = u_1$, and let $\ell \ne p$ be a prime. Let $H = k((t^{\mathbb{Q}}))$ be the field of Hahn series $\sum_q c_qt^q$ with $c_q \in k$ and a well ordered support in $\mathbb{Q}$, with the valuation $\nu$ given by the least exponent. It has rank one and residue field $k$. Put $u = t$ and
$$y = \sum_{i \ge 1} u^{1 - \ell^{-i}} \in H, \qquad E = k(u, y) \subset H.$$
The exponents $1 - \ell^{-i}$ increase, so the support is well ordered. We show that $\Gamma = \nu(E^\times) = \mathbb{Z}[1/\ell]$ and that $y$ is transcendental over $k(u)$.

The Hahn series with exponents in $\mathbb{Z}[1/\ell]$ form a subfield of $H$ that contains $u$ and $y$. So $E$ lies in it, and $\Gamma \subseteq \mathbb{Z}[1/\ell]$. For the other inclusion fix $n \ge 1$. Let $\pi_n = u^{1/\ell^n} \in H$ and $y_n = \sum_{i=1}^n u^{1 - \ell^{-i}} \in k(\pi_n)$. The polynomial $Y^{\ell^n} - u$ is irreducible over $k(u)$ (it is Eisenstein at $u$), and its roots are $\zeta\pi_n$ for the $\ell^n$-th roots of unity $\zeta \in k$. These are $\ell^n$ different roots, because $\ell \ne p$. So $k(\pi_n)/k(u)$ is a Galois extension of degree $\ell^n$, with the automorphisms $\sigma_\zeta(\pi_n) = \zeta\pi_n$. Since $u^{1 - \ell^{-i}} = u\pi_n^{-\ell^{n-i}}$, we get $\sigma_\zeta(u^{1-\ell^{-i}}) = \zeta^{-\ell^{n-i}}u^{1-\ell^{-i}}$. The polynomial
$$P_n(Y) = \prod_\zeta (Y - \sigma_\zeta(y_n))$$
has coefficients in $k(u)$ and degree $\ell^n$. We compute $\nu(P_n(y))$. Let $\zeta$ have order $\ell^s$ with $0 \le s \le n$. Then $\zeta^{\ell^{n-i}} = 1$ if and only if $i \le n - s$. So
$$y - \sigma_\zeta(y_n) = \sum_{i = n-s+1}^n (1 - \zeta^{-\ell^{n-i}})u^{1-\ell^{-i}} + \sum_{i > n} u^{1 - \ell^{-i}}.$$
For $s \ge 1$ the first term of the first sum has a nonzero coefficient and the value $1 - \ell^{-(n+1-s)}$, and all other terms have larger values. For $s = 0$ the first sum is empty, and the value is $1 - \ell^{-(n+1)}$. In both cases $\nu(y - \sigma_\zeta(y_n)) = 1 - \ell^{-(n+1-s)}$. The number of $\zeta$ of order $\ell^s$ is $N_0 = 1$ and $N_s = \ell^s - \ell^{s-1}$ for $s \ge 1$. So
$$\nu(P_n(y)) = \sum_{s=0}^n N_s\big(1 - \ell^{s-n-1}\big) = \ell^n - \frac{A_n}{\ell^{n+1}}, \qquad A_n = 1 + \sum_{s=1}^n \ell^{2s-1}(\ell - 1).$$
Here $A_n \equiv 1 \pmod{\ell}$, so $A_n$ is prime to $\ell^{n+1}$. The group $\Gamma$ contains $1 = \nu(u)$ and $A_n/\ell^{n+1}$, so it contains $1/\ell^{n+1}$ (write $1 = xA_n + z\ell^{n+1}$ with integers $x, z$). So $\mathbb{Z}[1/\ell] \subseteq \Gamma$, and $\Gamma = \mathbb{Z}[1/\ell]$.

If $y$ were algebraic over $k(u)$, then $E/k(u)$ would be finite, and the fundamental inequality (Volume 3, Theorem 3.1.2) would give $(\Gamma : \mathbb{Z}) \le [E : k(u)] < \infty$. But $(\mathbb{Z}[1/\ell] : \mathbb{Z})$ is infinite. So $y$ is transcendental, and $(E, \nu)$ is in Setting RF with $m = 1$, $\nu(u) = 1$ and $\Gamma_0 = \mathbb{Z}$. The group $\Gamma$ is not finitely generated, so this is case (a) by Theorem 3.46.15.

The first two elements of the chain are elementary. The value $\nu(y) = 1 - 1/\ell$ is not in $\Gamma_0 = \mathbb{Z}$, so $Q_1 = y$ and $\gamma_1 = 1 - 1/\ell = \max S(1)$ by Lemma 3.46.9 (iii'). Then $\Gamma_1 = \mathbb{Z} + \mathbb{Z}(1 - 1/\ell) = \frac{1}{\ell}\mathbb{Z}$, $e_1 = \ell$ and $d_2 = \ell$. The box monomial of value $e_1\gamma_1 = \ell - 1$ is $M_1 = u^{\ell-1}$. Write $y = u^{1-1/\ell}(1 + s)$ with $s = \sum_{i \ge 2} u^{\ell^{-1} - \ell^{-i}}$ and $\nu(s) = (\ell - 1)/\ell^2$. Then $Q_1^\ell/M_1 = (1 + s)^\ell$ has the residue $c_1 = 1$, and
$$Q_2 = y^\ell - u^{\ell-1} = u^{\ell-1}\big((1 + s)^\ell - 1\big) = u^{\ell-1}(\ell s + \cdots)$$
has the value $\gamma_2 = \ell - 1 + (\ell - 1)/\ell^2$, because $\ell \ne 0$ in $k$. This value is not in $\Gamma_1$, so $\gamma_2 = \max S(\ell)$ by Lemma 3.46.9 (iii'), and $H_1 = Q_2 - Q_1^\ell + c_1M_1 = 0$. Section 3.47 computes the chart of this example.

**Example 3.46.18 (case (b) at level $l = 1$).** Let $p$ be odd, $m = 1$, $u = u_1$, and let $\lambda \in k^\times$ with $\lambda^2 \ne 1$. Let $H = k((u^{1/2}))$ be the field of Laurent series in $u^{1/2}$, with the valuation given by the order and normalized by $\nu(u) = 1$. Let $g = u + u^3 + u^5h$ with $h \in \mathbb{F}_p[[u]]$ transcendental over $k(u)$. Put $y = \lambda u^{1/2} + g \in H$ and $E = k(u, y)$.

Such an $h$ exists. First, if $f \in \mathbb{F}_p[[u]]$ is algebraic over $k(u)$, then $f$ is algebraic over $\mathbb{F}_p(u)$. Proof: let $\sum_j a_jf^j = 0$ with $a_j \in k[u]$ not all 0. Choose an $\mathbb{F}_p$-basis $(c_i)$ of the $\mathbb{F}_p$-span of the coefficients of the $a_j$, and write $a_j = \sum_i c_ia_{j,i}$ with $a_{j,i} \in \mathbb{F}_p[u]$. Then $\sum_i c_i(\sum_j a_{j,i}f^j) = 0$, and the series in the brackets have coefficients in $\mathbb{F}_p$. The $c_i$ are linearly independent over $\mathbb{F}_p$, so a comparison of the coefficients of each $u^N$ gives $\sum_j a_{j,i}f^j = 0$ for each $i$. Some $i$ has a nonzero vector $(a_{j,i})_j$. Second, the field $\mathbb{F}_p(u)$ is countable, so the set of the elements of $\mathbb{F}_p[[u]]$ that are algebraic over it is countable. The set $\mathbb{F}_p[[u]]$ is not countable. So $h$ exists. Then $g$ is transcendental over $k(u)$.

The field $E$ is in Setting RF. The element $y$ is transcendental over $k(u)$, because $u^{1/2}$ is algebraic over $k(u)$ and $g = y - \lambda u^{1/2}$ is transcendental. The valuation is trivial on $k$, has rank one and residue field $k$. The group $\Gamma$ lies in $\frac12\mathbb{Z}$, because $E \subset H$, and it contains $\nu(y) = \frac12$, because $\lambda \ne 0$. So $\Gamma = \frac12\mathbb{Z}$ is free of rank $m = 1$, and this is case (b) by Theorem 3.46.15.

The chain. For $c \in K_0$ the value $\nu(c)$ is an integer, so $\nu(y - c) = \min(\frac12, \nu(c))$, and $\max S(1) = \frac12$. So $Q_1 = y$, $\gamma_1 = \frac12$, $\Gamma_1 = \frac12\mathbb{Z} = \Gamma$, $e_1 = 2$ and $d_2 = 2$. Since $S(2) \subset \Gamma = \Gamma_1$, Lemma 3.46.9 (iii) shows that $S(2)$ has no maximum. This is (P) at level $l = 1$. The box monomial of value $e_1\gamma_1 = 1$ is $M_1 = u$, and $c_1$ is the residue of $y^2/u$, so $c_1 = \lambda^2$. The set $S(2)$ is not bounded: for the truncation $g_N \in k[u]$ of $g$ in degree $N$, the polynomial $(y - g_N)^2 - \lambda^2u = 2\lambda u^{1/2}(g - g_N) + (g - g_N)^2$ has the value $\frac12 + \nu(g - g_N) \ge N + \frac32$. So $\sup S(2) = \infty$. The two polynomials
$$\psi = y^2 - \lambda^2u = 2\lambda u^{1/2}g + g^2, \qquad \psi'' = (y - u)^2 - \lambda^2u = 2\lambda u^{1/2}(u^3 + u^5h) + (u^3 + u^5h)^2$$
have the values $\frac32$ and $\frac72$, because $2\lambda \ne 0$. Section 3.47 uses them for the chart of this example.

### What this section does not prove

- It does not prove local uniformization or resolution of singularities in characteristic $p$ and transcendence degree 4 or more. These problems are open. Section 3.47 proves local uniformization only for the fields of Setting RF, a family of fields of transcendence defect at most one.
- It treats only a rational function field $K_0(y)$ over a base $K_0 = k(u_1, \dots, u_m)$ with a monomial valuation, with rank one and residue field $k$. It says nothing on a field that is not of this form, on a valuation of rank at least two, or on a residue field larger than $k$.
- It does not give the level $l$, the polynomials $Q_j$ or the numbers $\alpha_f$ of Proposition 3.46.16 by an algorithm. The numbers $\alpha_f$ come from the continuous family of Theorem 3.46.4, item 8, which is not explicit.
- The examples have $m = 1$. In Example 3.46.18 the plateau is not bounded. A plateau with $\sup S(d) < \infty$ needs $m \ge 2$ (Exercise 4), and no example here has one. Example 3.47.12 gives one at level 0.
- Lemma 3.46.13 is not a new statement (see "Notes and references" below). No statement of this section is in Lean.

### Exercises

1. Show that each integer $N$ with $0 \le N < d_{l+1}$ has exactly one expansion $N = \sum_{j \le l} \alpha_jd_j$ with $\alpha \in B_l$, if $d_1 = 1$ and $d_{j+1} = e_jd_j$.
2. Let $m = 1$, $\nu(u) = 1$, and let $\nu$ be the valuation of $k(u, y)$ with $\nu(\sum_{i,j} c_{ij}u^iy^j) = \min\{i + j\sqrt2 : c_{ij} \ne 0\}$. Show that this is case V with $l = 0$ and $Q_1 = y$, and that $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$.
3. In Example 3.46.17 with $\ell = 2$ (so $p \ne 2$) and $n = 1$, show that $P_1(Y) = Y^2 - u$, and check $\nu(P_1(y)) = 2 - A_1/4 = \frac54$ directly from $y^2 = u + 2u^{5/4} + \cdots$. Compare with $\gamma_2$.
4. Let $m = 1$ and assume case (b) at level $l$. Show that $\Gamma = \Gamma_l$ is a cyclic subgroup of $\mathbb{R}$, and that each subset of $\Gamma$ that is bounded above has a maximum. Deduce that $\sup S(d_{l+1}) = \infty$.
5. In Example 3.46.18, find the box expansion of $H_\psi$ for $\psi = y^2 - \lambda^2u$ and for $\psi'' = (y - u)^2 - \lambda^2u$ (Lemma 3.46.10). Show that $H_\psi = 0$ and $H_{\psi''} = -2uy + u^2$.

### Status

The lemmas of the elementary chain (Lemmas 3.46.8 to 3.46.10, Proposition 3.46.11 and Lemma 3.46.12) are proved here with elementary arguments. Lemma 3.46.6 uses the generalized stability theorem of Kuhlmann. Lemma 3.46.13, Proposition 3.46.14, Theorem 3.46.15 and Proposition 3.46.16 use the structure theory of MacLane-Vaquié chains in the form of Nart [Nar21] (Theorem 3.46.4) and the lemma of Nart and Novacoski on the henselization (Theorem 3.46.5). We checked the statements that we quote against the arXiv versions of these papers, but not their proofs. The examples are computed by hand. A reading inside the project (research notes, full-reading-2-chapter3) checked Definition 3.46.1, Lemma 3.46.2, the uses of the quoted Theorem 3.46.4, the property (P), Theorem 3.46.15 and Proposition 3.46.16 line by line, given the quoted results. It found no false step. It did not compare the quoted results with the sources. An outside expert has not yet read the result.

### Notes and references

The elementary chain is the chain of MacLane [Mac36] and Vaquié [Vaq07] in a special case: over a defectless base with a monomial valuation and residue field $k$, each key polynomial of the chain has the largest value in its degree, and the degrees multiply by the ramification indices. We do not claim that Lemma 3.46.13 is a new theorem. San Saturnino states in [San17, Proposition 5.1]: "If $K$ is defectless, there exists a $1$-complete set of key polynomials $\lbrace Q_i\rbrace_{i\in\Lambda}$ such that $\Lambda$ is a finite set or $\mathbb N^*$. In particular, there is no limit key polynomial for valuations of rank $1$ over defectless fields." His key polynomials are those of Herrera Govantes, Olalla Acosta, Mahboub and Spivakovsky, and his setting is a simple transcendental extension with a valuation of rank one on the base. We did not compare the two notions of key polynomials in detail, so we give a direct proof in the language of [Nar21]. The status label on Lemma 3.46.13 refers to this direct proof. The defect formula of Vaquié, in the form [NN, Theorem DF of Section 6], gives a second proof.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727, arXiv 1003.5678. Used: Theorem 1.1 (Theorem 3.46.3), in Lemma 3.46.6.
- [Nar21] E. Nart, MacLane-Vaquié chains of valuations on a polynomial ring, Pacific J. Math. 311 (2021), 165-195, arXiv 1911.01714. Used: the statements of Theorem 3.46.4, with the numbers of the arXiv version 4. The published numbers can differ.
- [NN] E. Nart and J. Novacoski, The defect formula, arXiv 2207.11119. Used: Section 7, Lemma "kp=kp" (Theorem 3.46.5), in Lemma 3.46.13. Theorem DF of Section 6 is used only in the cross-check after Lemma 3.46.13.
- [San17] J.-C. San Saturnino, Defect of an extension, key polynomials and local uniformization, J. Algebra 481 (2017), 91-119, arXiv 1412.7697. Used: Proposition 5.1, in the numbering of the arXiv version, for the comparison with Lemma 3.46.13. We did not check the journal version. No proof of this section uses it.
- [Mac36] S. MacLane, A construction for absolute values in polynomial rings, Trans. Amer. Math. Soc. 40 (1936), 363-395. Background for the chain.
- [Vaq07] M. Vaquié, Extension d'une valuation, Trans. Amer. Math. Soc. 359 (2007), 3439-3481. Background for the chain and for the defect formula.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. They restate the generalized stability theorem of [Kuh10] in the form of Theorem 3.46.3.
- [Kuh-book] F.-V. Kuhlmann, the book on valuation theory. Used: the extensions of a valuation to a simple algebraic extension and the irreducible factors over the henselization, in Lemma 3.46.13.
