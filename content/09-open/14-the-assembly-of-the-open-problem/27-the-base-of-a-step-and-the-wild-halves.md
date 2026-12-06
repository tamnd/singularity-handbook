---
title: "The base of a step and the wild halves"
nodes: [SG0000001E]
sources: [Kuh10b, Kuh10, Kuh-def]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The base of a step and the wild halves

Sections 14.25 and 14.26 study a step with the full group of a pair in the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$, but they do not say whether these classes contain a pair. This section asks whether the classes are empty. A pair of these classes is outside $\mathcal{D}_3$, and it has a step with the full group $(E, t)$. By Corollary 14.14.8, part 3, the henselization $E^h$ is then not algebraically maximal. So the classes are empty if the base $E$ of each step has a defectless henselization. We test this route, and we test the converse route, which looks for an explicit pair. The results are these.

1. The base $E$ of a step with the full group is a valued function field of transcendence degree $3$ with the value group $\Gamma$ and the residue field $k$. Its transcendence defect is $3 - r \ge 1$, so it is not an Abhyankar valuation, and the generalized stability theorem of Kuhlmann does not apply to $E$ over $k$ (Proposition 14.27.2).
2. Over the Hahn field $H_G$ with $G = \mathbb{Z}[1/p]$ we realize the example of Kuhlmann [Kuh10b, Example 4.20] inside a valued function field $E_0 = k(u, w)$ of transcendence degree $2$. Its henselization has an immediate purely inseparable extension of degree $p$, at the distance $0$ (Example 14.27.3). We prove all the claims of the example that we use.
3. For $k = \bar{\mathbb{F}}_p$ we give an explicit pair $(F, \nu)$ in part 1 of $\mathcal{K}_3(k)$ with a step with the full group $(E, t)$ of algebraic type. The step has the degree $p$, and it is dependent. The pair still lies in $\mathcal{D}_3$, through another witness (Theorem 14.27.4). So the property M of $E$ does not make $E^h$ defectless, and the approximation type of one step does not decide whether a pair lies in $\mathcal{D}_3$ (Corollary 14.27.5).
4. If the base of a step contains an element of the closure of a subfield of transcendence degree $2$ that generates the base up to the henselization, then the pair lies in $\mathcal{D}_3$ (Proposition 14.27.6). So no step of a pair of the w classes has such a base (Corollary 14.27.7).

So the answer is the following. We do not prove that the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$ are empty, and Theorem 14.27.4 shows that the two routes above do not prove it. We do not find a pair of these classes either. The explicit pair of Theorem 14.27.4 has a defect at a step, and it lies in $\mathcal{D}_3$. For the halves K3.a$^{\mathrm{nf}}$, K3.b$^{\mathrm{nf}}$ and K3.c$^{\mathrm{nf}}$ we prove nothing new (Remark 14.27.9). Each of the six halves of Definition 14.14.17 stays open, and kernel K3, kernel G, kernel P and Target T0 stay open.

### The setting

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$, as in Section 14.9. A pCs, a limit and the approximation type are as in Definitions 3.58.1 and 3.58.2. For a valued field $(L, \nu)$ and an element $y$ of an extension we write $\nu(y - L)$ for the set of the values $\nu(y - c)$ with $c \in L$. For a subgroup $G \subseteq \mathbb{R}$, $H_G = k((u^G))$ is the field of the Hahn series with exponents in $G$ and a well ordered support, as in Section 14.9. Its valuation $\nu$ is the least exponent, its residue field is $k$, and its value group is $G$. For $x = \sum_\gamma x_\gamma u^\gamma \in H_G$ and $N \in \mathbb{R}$ we put $x_{<N} = \sum_{\gamma < N}x_\gamma u^\gamma$. In characteristic $p$ the $p$-th power of $x$ is $\sum_\gamma x_\gamma^p u^{p\gamma}$, because the products of $p$ factors with exponents that are not all equal cancel in orbits of size $p$ under the cyclic permutations. Krasner's lemma is Theorem 4.2.9, the fundamental inequality is Theorem 4.2.10, and the henselization is Theorem 4.2.11. The closures of Section 8.2 are taken in a complete field with real values, and $\bar A$ is the closure of $A$.

**Lemma 14.27.1 (the Hahn field is complete).** Let $G \subseteq \mathbb{R}$ be a subgroup.

1. The field $H_G$ is complete. So it is henselian, and for each subfield $A \subseteq H_G$ the closure $\bar A$ of $A$ in $H_G$ is a complete and henselian subfield (Lemma 8.2.5, part 1).
2. For each $x \in H_G$ and $N \in \mathbb{R}$ we have $\nu(x - x_{<N}) \ge N$. If $\mathbb{Z} \subseteq G$, then each element of $k[[u]]$ lies in the closure of $k(u)$.
3. Let $\Omega$ be an algebraic closure of $H_G$, with the unique extension of $\nu$. Let $A \subseteq H_G$ be a subfield, and let $A^h$ be its henselization inside $\Omega$. Then $A^h \subseteq \bar A \subseteq H_G$, and $A^h$ is the field $h(A)$ of Section 8.2 for the complete field $H_G$.

Status: known. We give the proof.

Lean: not in Lean.

*Proof.* (1) Let $(x_n)$ be a Cauchy sequence in $H_G$. For each $N \in \mathbb{R}$ there is $n_N$ with $\nu(x_n - x_m) > N$ for all $n, m \ge n_N$. Then $x_n$ and $x_m$ have the same coefficients at all exponents $\gamma \le N$. So for each $\gamma \in G$ the coefficient of $x_n$ at $\gamma$ is eventually constant, and we let $x_\gamma$ be this coefficient. Put $x = \sum_\gamma x_\gamma u^\gamma$. For each $N$, the part of the support of $x$ below or at $N$ is the part of the support of $x_{n_N}$ below or at $N$, so it is well ordered. Let $S$ be a nonempty subset of the support of $x$, and let $s \in S$. Then $S \cap (-\infty, s]$ is a nonempty subset of a well ordered set, so it has a least element, and this is the least element of $S$. So $x \in H_G$, and $\nu(x - x_n) > N$ for $n \ge n_N$. So $x_n \to x$. A complete field with real values is henselian (Lemma 8.2.4, part 1). The rest is Lemma 8.2.5, part 1, with $\Omega = H_G$.

(2) The support of $x - x_{<N}$ lies in $[N, \infty)$. If $x \in k[[u]]$, then $x_{<N}$ is a polynomial in $u$, and $\nu(x - x_{<N}) \ge N$ for each $N$. So $x$ is a limit of elements of $k(u)$.

(3) The field $\bar A$ is henselian by part 1, and it is a subfield of $\Omega$ that contains $A$. By Theorem 4.2.11, part 1, $A^h \subseteq \bar A$. So $A^h$ is a henselization of $A$ inside $H_G$. By Lemma 8.2.3 there is exactly one embedding of $A^h$ in $H_G$ over $A$ that respects the valuations, so $A^h = h_{H_G}(A) = h(A)$. $\square$

So for a pair $(F, \nu)$ with $F \subseteq H_G$ we may take the completion $\hat F$ of Section 14.9 to be the closure of $F$ in $H_G$ (Lemma 8.2.5, part 5). The closure of a subfield $A \subseteq F$ in $\hat F$ is then its closure in $H_G$, because $\hat F$ is closed in $H_G$. By Lemma 8.2.5, part 3, the henselization $h(A)$ inside $\hat F$ is $h_{H_G}(A)$, and by part 3 of the lemma it is the henselization of $A$ inside $\Omega$. For the henselizations of Section 14.14 we take $\Omega_F$ to be the algebraic closure of $F$ in $\Omega$. So all the closures and henselizations below lie in $H_G$, and we write $A^h$ for each of them.

### The base of a step

**Proposition 14.27.2 (the base of a step is not Abhyankar).** Let $(F, \nu) \in \mathcal{K}_3(k)$, with the rational rank $r$, and let $(E, t)$ be a step with the full group.

1. $(E, \nu)$ is a valued function field over $k$ of rank one with $\operatorname{trdeg}_kE = 3$, with the value group $\Gamma_E = \Gamma$ of rational rank $r \in \{1, 2\}$ and with the residue field $k$.
2. The transcendence defect $3 - r - \operatorname{trdeg}_k\kappa_E$ of $(E, \nu)$ is $3 - r \ge 1$. So $\nu$ is not an Abhyankar valuation of $E/k$, and the generalized stability theorem (Volume 5, Theorem 2.2.2, which is [Kuh10, Theorem 1.1]) with $K_0 = k$ does not apply to $E$.

Status: elementary, given Definitions 14.9.1 and 14.14.3.

Lean: not in Lean.

*Proof.* (1) By Definition 14.14.3, $k \subseteq E \subseteq F$, $\operatorname{trdeg}_kE = 3$ and $\Gamma_E = \Gamma$. The field $F$ is finitely generated over $k$, so its subfield $E$ is finitely generated over $k$ too. The group $\Gamma$ is a nonzero subgroup of $\mathbb{R}$ of rational rank $r \in \{1, 2\}$ (Definition 14.9.1, parts 2 and 4). The residue field of $E$ lies between $k$ and the residue field $k$ of $F$ (Definition 14.9.1, part 3).

(2) By part 1 the transcendence defect is $3 - r - 0$, and $r \le 2$. The valuation is Abhyankar if and only if this number is $0$, and Volume 5, Theorem 2.2.2, asks that $F/K_0$ be without transcendence defect. $\square$

The theorem of Kuhlmann applies to $E$ over a subfield $K_0$ only if $E/K_0$ has no transcendence defect and $K_0$ is defectless. Since $\kappa_E = k$, the first condition says $\operatorname{trdeg}_{K_0}E = \dim_\mathbb{Q}((\Gamma_E/\Gamma_{K_0}) \otimes \mathbb{Q}) \le r$. So $\operatorname{trdeg}_kK_0 \ge 3 - r \ge 1$, and the second condition is a question of the same kind for $K_0$. Example 14.27.3 shows that a valued function field of transcendence degree $2$ with the residue field $k$ need not have a defectless henselization.

### A field of transcendence degree two with a dependent defect

**Example 14.27.3 (the example of Kuhlmann inside a function field).** Let $G = \mathbb{Z}[1/p]$, let $H = H_G$, and let $\Omega$ be an algebraic closure of $H$. For $x \in H$ with a support in $\{-p^{-m} : m \ge i\}$ for some $i \ge 0$ put $\sigma(x) = \sum_{j \ge 1}x^{1/p^j}$, where $x^{1/p^j} = \sum_\gamma x_\gamma^{1/p^j}u^{\gamma/p^j}$. Put $a_0 = -u^{-1}$ and $a_i = \sigma(-a_{i-1})$ for $i \ge 1$. Put $K_i = k(u, a_1, \dots, a_i)$ for $i \ge 0$, $K = \bigcup_iK_i$, $c_1 = 0$ and $c_i = a_1 + \cdots + a_{i-1}$ for $i \ge 2$, and $\eta = u^{-1/p} \in H$. Finally put

$$w = \sum_{i \ge 1}u^ia_i \quad\text{and}\quad E_0 = k(u, w).$$

Then:

1. Each $a_i$ lies in $H$, with a support in $\{-p^{-m} : m \ge i\}$ and $\nu(a_i) = -p^{-i}$, and $a_i^p - a_i = -a_{i-1}$ for $i \ge 1$. So $a_1$ is a root of $X^p - X - 1/u$, and $a_{i+1}$ is a root of $X^p - X + a_i$, as in [Kuh10b, Example 4.20] with $u$ in place of $t$.
2. $\Gamma_{K_i} = p^{-i}\mathbb{Z}$ and $[K_i : K_{i-1}] = p$ for $i \ge 1$. So $\Gamma_K = \mathbb{Z}[1/p]$.
3. $\nu(\eta - c_i) = -p^{-i}$ for $i \ge 1$, and $\nu(\eta - c) \le -p^{-i}$ for each $c \in K_{i-1}$. So $\nu(\eta - c) < 0$ for each $c \in K$, and $\nu(\eta - z) < 0$ for each $z$ in the closure $\bar K$ of $K$ in $H$.
4. $w \in H$ and $w \in \bar K$. The element $w$ is transcendental over $k(u)$, so $\operatorname{trdeg}_kE_0 = 2$. The henselization $E_0^h$ contains $K$, and $K \subseteq E_0^h \subseteq \bar K$. The field $E_0$ has the value group $\mathbb{Z}[1/p]$, which is not finitely generated, and the residue field $k$.
5. $\eta \notin E_0^h$, and $E_0^h(\eta)/E_0^h$ is a purely inseparable immediate extension of degree $p$. The set $\nu(\eta - E_0^h)$ consists of negative numbers and contains $-p^{-i}$ for each $i$, so its supremum is $0$, and it has no largest element. So $E_0^h$ is not defectless and not algebraically maximal.

Status: proved here. Parts 1 to 3 are the claims of [Kuh10b, Example 4.20] that we use, with the proof of Kuhlmann for part 3, realized in $H$. Parts 4 and 5 are new in this form. The proof uses Theorems 4.2.9 to 4.2.11 and Lemma 14.27.1.

Lean: not in Lean.

*Proof.* (1) Let $x \in H$ have a support in $S_i = \{-p^{-m} : m \ge i\}$. The support of $x^{1/p^j}$ lies in $S_{i+j}$, and a number $-p^{-M}$ lies in the support of $x^{1/p^j}$ only if $j \le M - i$. So each exponent occurs in finitely many terms of the sum $\sigma(x)$, and the union of the supports lies in $S_{i+1}$, which is well ordered, since it is an increasing sequence. So $\sigma(x) \in H$, with a support in $S_{i+1}$. The $p$-th power acts on the terms, so $\sigma(x)^p = \sum_{j \ge 0}x^{1/p^j} = x + \sigma(x)$. If $\nu(x) = -p^{-m}$, then the term $x^{1/p}$ has the least exponent $-p^{-m-1}$, and each term $x^{1/p^j}$ with $j \ge 2$ has its exponents at least $-p^{-m-j} > -p^{-m-1}$. So $\nu(\sigma(x)) = \nu(x)/p$. Now $-a_0 = u^{-1}$ has the support $\{-1\} \subseteq S_0$ and the value $-1$. Induction on $i$ gives all claims, with $a_i^p - a_i = -a_{i-1}$.

(2) The valuation of $H$ restricted to $k[u]$ is the order in $u$, so $\Gamma_{K_0} = \Gamma_{k(u)} = \mathbb{Z}$. Let $i \ge 1$, and assume $\Gamma_{K_{i-1}} = p^{-(i-1)}\mathbb{Z}$. The element $a_i$ is a root of $X^p - X + a_{i-1} \in K_{i-1}[X]$, so $[K_i : K_{i-1}] \le p$. The value $-p^{-i}$ of $a_i$ has the order $p$ modulo $p^{-(i-1)}\mathbb{Z}$, so the ramification index of $K_i/K_{i-1}$ is at least $p$. By Theorem 4.2.10 it is $p$, $[K_i : K_{i-1}] = p$, and $\Gamma_{K_i}$ is the group $p^{-i}\mathbb{Z}$, which contains $p^{-(i-1)}\mathbb{Z}$ with the index $p$.

(3) By part 1, $\sum_{j=1}^{i-1}a_j^p = \sum_{j=1}^{i-1}(a_j - a_{j-1}) = a_{i-1} - a_0$. Since $\eta^p = u^{-1} = -a_0$, we get $(\eta - c_i)^p = -a_0 - a_{i-1} + a_0 = -a_{i-1}$. So $p\nu(\eta - c_i) = -p^{-(i-1)}$, and $\nu(\eta - c_i) = -p^{-i}$. Let $c \in K_{i-1}$, and assume $\nu(\eta - c) > -p^{-i}$. Then $\nu(c - c_i) = \nu((\eta - c_i) - (\eta - c)) = -p^{-i}$. But $c - c_i \in K_{i-1}$, and $-p^{-i} \notin p^{-(i-1)}\mathbb{Z} = \Gamma_{K_{i-1}}$ by part 2. This is false. So $\nu(\eta - c) \le -p^{-i}$. Each $c \in K$ lies in some $K_{i-1}$, so $\nu(\eta - c) < 0$. Let $z \in \bar K$, and assume $\nu(\eta - z) \ge 0$. Choose $c \in K$ with $\nu(z - c) \ge 0$. Then $\nu(\eta - c) \ge 0$, which is false.

(4) The support of $u^ia_i$ lies in $[i - p^{-i}, i)$, so the supports of the terms of $w$ lie in pairwise disjoint intervals that increase with $i$. Each of them is well ordered, so their union is well ordered, and $w \in H$. The partial sum $w_n = \sum_{i \le n}u^ia_i$ lies in $K$, and $\nu(w - w_n) = n + 1 - p^{-n-1}$. So $w_n \to w$, and $w \in \bar K$. Since $u \in K$ and $\bar K$ is a field (Lemma 14.27.1, part 1), $E_0 \subseteq \bar K$, and $E_0^h \subseteq \bar E_0 \subseteq \bar K$ by Lemma 14.27.1, part 3.

We show by induction on $i \ge 1$ that $a_i \in E_0^h$. Assume $a_1, \dots, a_{i-1} \in E_0^h$, and put $e_i = (w - \sum_{j < i}u^ja_j)/u^i \in E_0^h$. Then $e_i - a_i = \sum_{j > i}u^{j-i}a_j$, and as above its value is the value $1 - p^{-i-1}$ of its first term. So $\nu(e_i - a_i) > 0$. The element $a_i$ is a root of $X^p - X + a_{i-1}$, which has its coefficients in $E_0^h$ (with $a_0 = -u^{-1} \in E_0$). This polynomial is separable, its roots are $a_i + j$ with $j \in \mathbb{F}_p$, and the differences of the roots have the value $0$. By Krasner's lemma (Theorem 4.2.9) for the henselian field $E_0^h$, $a_i \in E_0^h(e_i) = E_0^h$. So $K \subseteq E_0^h$.

By Theorem 4.2.11, part 2, $\Gamma_{E_0} = \Gamma_{E_0^h} \supseteq \Gamma_K = \mathbb{Z}[1/p]$ (part 2). Since $E_0 \subseteq H$, $\Gamma_{E_0} \subseteq G = \mathbb{Z}[1/p]$. So $\Gamma_{E_0} = \mathbb{Z}[1/p]$, which is not finitely generated. If $w$ were algebraic over $k(u)$, then $E_0/k(u)$ would be finite, and by Theorem 4.2.10 the index of $\Gamma_{k(u)} = \mathbb{Z}$ in $\Gamma_{E_0}$ would be finite. The index of $\mathbb{Z}$ in $\mathbb{Z}[1/p]$ is infinite. So $w$ is transcendental over $k(u)$, and $\operatorname{trdeg}_kE_0 = 2$. The residue field of $E_0$ lies between $k$ and the residue field $k$ of $H$.

(5) By parts 3 and 4, $\nu(\eta - b) < 0$ for each $b \in E_0^h \subseteq \bar K$. So $\eta \notin E_0^h$. The element $\eta$ is a root of $X^p - u^{-1} = (X - \eta)^p$, so its minimal polynomial over $E_0^h$ is $(X - \eta)^m$ for some $m$ with $1 \le m \le p$. Its coefficient at $X^{m-1}$ is $-m\eta$. If $m < p$, then $m$ is a unit in $\mathbb{F}_p$ and $\eta \in E_0^h$, which is false. So $[E_0^h(\eta) : E_0^h] = p$, and the extension is purely inseparable. The field $E_0^h(\eta)$ lies in $H$, so its value group lies in $G = \Gamma_{E_0^h}$ and its residue field is $k$. So the extension is immediate, and its defect is $p$. The values $\nu(\eta - c_i) = -p^{-i}$ with $c_i \in K \subseteq E_0^h$ give the last claim. A field with a proper immediate algebraic extension is not algebraically maximal, and a henselian field with an extension of defect $p$ is not defectless. $\square$

In the words of Definition 14.26.1, the pCs $(c_i)$ of part 3 lies in the henselian field $E_0^h$, and it is dependent with $\lambda = 0$, by the argument of Example 14.26.13 with $L = E_0^h$. Example 14.26.13 cites part 3 from [Kuh10b]. Here we prove it, and the base is a function field of transcendence degree $2$ over $k$, where the base of Example 14.26.13 has transcendence degree $1$. The example is of the kind of Volume 5, the remark after Theorem 2.2.2: a valued function field with a transcendence defect over $k$ whose henselization carries a defect.

### A dependent step of a pair of $\mathcal{K}_3(k)$

**Theorem 14.27.4 (a pair of part 1 with a dependent step and a witness).** Let $k = \bar{\mathbb{F}}_p$, and keep the notation of Example 14.27.3. Put $L_0 = k(u, w, \eta)$. The field $L_0$ is countable, so the algebraic closure of $L_0$ in $H$ is countable, and $k[[u]]$ and $uk[[u]]$ are not. Choose $\varphi \in k[[u]]$ transcendental over $L_0$, and choose $\psi \in uk[[u]]$ transcendental over $L_0(\varphi)$. Put

$$E = k(u, w, \varphi), \quad t = \eta + \psi, \quad F = E(t), \quad E' = k(u, w, t).$$

Then:

1. $(F, \nu) \in \mathcal{K}_3(k)$, with $\Gamma = \mathbb{Z}[1/p]$. The pair is in part 1 and in the cell $(1, 3)$.
2. $(E, t)$ is a step with the full group of $(F, \nu)$, and $F = E(t)$.
3. $\sup\nu(t - E) = 0$, and the approximation type of $t$ over $E$ is algebraic. So $(E, t)$ is not a witness (Theorem 14.14.7, part 2).
4. The step $(E, t)$ has the degree $p$ (Definition 14.26.8), and it is dependent.
5. $E^h(\eta)/E^h$ is a purely inseparable immediate extension of degree $p$. So $E^h$ is not defectless and not algebraically maximal, although M($E$) holds (Theorem 3.48.7).
6. $(E', \varphi)$ is a witness. So $(F, \nu) \in \mathcal{D}_3$, and $\nu$ has local uniformization (Lemma 14.9.4).

Status: proved here, given Example 14.27.3, Lemmas 14.27.1, 3.58.4, 14.9.2, 14.9.4 and 14.26.7, Theorems 14.14.7 and 14.25.1, Proposition 14.26.9 and Theorem 4.2.11. The claim M($E$) has the status of Theorem 3.48.7, and the local uniformization has the status of Lemma 14.9.4.

Lean: not in Lean.

*Proof.* We first collect the transcendence. The elements $u, w$ are algebraically independent over $k$ (Example 14.27.3, part 4), and $\eta$ is algebraic over $k(u)$. So $\operatorname{trdeg}_kL_0 = 2$, and $L_0(\varphi, \psi)$ has the transcendence degree $4$ with the transcendence basis $u, w, \varphi, \psi$. If $t$ were algebraic over $E$, then $\psi = t - \eta$ would be algebraic over $E(\eta) = L_0(\varphi)$, which is false. So $u, w, \varphi, t$ are algebraically independent, $\operatorname{trdeg}_kE = 3$ and $\operatorname{trdeg}_kF = 4$. If $\varphi$ were algebraic over $E'$, then $\varphi$ would be algebraic over $E'(\eta) = L_0(\psi)$, which is false, because $\varphi, \psi$ are algebraically independent over $L_0$. So $\operatorname{trdeg}_kE' = 3$, and $\varphi$ is transcendental over $E'$.

All the fields lie in $H$, and we read the closures and henselizations as after Lemma 14.27.1. The elements $\varphi$ and $\psi$ lie in the closure of $k(u)$ (Lemma 14.27.1, part 2), and $k(u) \subseteq K$. So $\varphi, \psi \in \bar K$, and with Example 14.27.3, part 4, $E \subseteq \bar K$. By Lemma 14.27.1, part 3, $E^h \subseteq \bar E \subseteq \bar K$.

(1) The field $F$ is generated over $k$ by four elements, and $\operatorname{trdeg}_kF = 4$. Since $E_0 \subseteq F \subseteq H$, Example 14.27.3, part 4, gives $\mathbb{Z}[1/p] = \Gamma_{E_0} \subseteq \Gamma \subseteq G = \mathbb{Z}[1/p]$. So $\nu$ has rank one, $r = 1$, and $\Gamma$ is not finitely generated. The residue field of $F$ lies between $k$ and the residue field $k$ of $H$. So $(F, \nu)$ has properties 1 to 4 of Definition 14.9.1, and by Lemma 14.9.2, part 3, $(F, \nu) \in \mathcal{K}_3(k)$. Since $r = 1$, it is in the cell $(1, 3)$, and by Lemma 14.9.2, part 1, it is in part 1.

(2) We have $k \subseteq E \subseteq F$, $\operatorname{trdeg}_kE = 3$, $t$ is transcendental over $E$, and $F = E(t) \subseteq h(E(t))$. As in part 1, $\Gamma_E = \mathbb{Z}[1/p] = \Gamma$. So $(E, t)$ satisfies Definition 14.14.3.

(3) Let $b \in E^h$. Then $b - \psi \in \bar K$, so $\nu(t - b) = \nu(\eta - (b - \psi)) < 0$ by Example 14.27.3, part 3. Let $n \ge 1$. By Example 14.27.3, part 4, $c_n \in K \subseteq E_0^h$, and $E_0$ is dense in $E_0^h$ (Theorem 4.2.11, part 3). Choose $e_n \in E_0 \subseteq E$ with $\nu(e_n - c_n) > 0$. Then

$$t - e_n = (\eta - c_n) + \psi + (c_n - e_n),$$

and the three terms have the values $-p^{-n}$, at least $1$, and a positive value. So $\nu(t - e_n) = -p^{-n}$. Hence $\nu(t - E)$ consists of negative numbers and contains $-p^{-n}$ for each $n$. So $\sup\nu(t - E) = 0$, the set $\nu(t - E)$ has no largest element, and the values $\nu(t - e_n)$ are cofinal in it. For $n < m$ we have $\nu(e_m - e_n) = \nu((t - e_n) - (t - e_m)) = -p^{-n}$, which increases strictly with $n$. So $(e_n)$ is a pCs in $E$, and $t$ is a limit of it (Definition 3.58.1). Let $f = X^p - u^{-1} \in E[X]$. Then $f(e_n) = e_n^p - \eta^p = (e_n - \eta)^p$, and $e_n - \eta = (e_n - t) + \psi$ has the value $-p^{-n}$. So $\nu(f(e_n)) = -p^{1-n}$, which increases strictly, and $(e_n)$ is of algebraic type. By Lemma 3.58.4, part 2, the approximation type of $t$ over $E$ is not transcendental. Since $\nu(t - E)$ has no largest element, it is algebraic (Definition 3.58.2). Theorem 14.14.7, part 2, says that $(E, t)$ is not a witness.

(4) Lemma 14.26.7 applies to $(E, t)$, by parts 1 to 3. By its part 1, $\lambda = \sup\nu(t - E) = 0$. Put $L = E^h$. The element $\eta$ is algebraic over $L$, with $[L(\eta) : L] \le p$, and $\nu(t - \eta) = \nu(\psi) \ge 1 > \lambda$. By Lemma 14.26.7, part 3, the degree $d$ is at most $p$. By Theorem 14.25.1, as recalled in Definition 14.26.1, $d = p^e$ with $e \ge 1$. So $d = p$, and the step has the degree $p$. Now $u^{-1} \in E$, and $t^p - u^{-1} = \eta^p + \psi^p - u^{-1} = \psi^p$, with the value $p\nu(\psi) \ge p > 0 = p\lambda$. By Proposition 14.26.9 the step is dependent.

(5) By the proof of part 3, $\nu(t - b) < 0$ for each $b \in E^h$. Since $t - \eta = \psi$ has a positive value, $\nu(\eta - b) < 0$ for each $b \in E^h$, so $\eta \notin E^h$. As in Example 14.27.3, part 5, $[E^h(\eta) : E^h] = p$, the extension is purely inseparable, and it is immediate, because $E^h(\eta) \subseteq H$ and $\Gamma_{E^h} = \Gamma_E = G$. The field $E$ is a valued function field over $k$ with $\operatorname{trdeg}_kE = 3$, so M($E$) holds by Theorem 3.48.7.

(6) We have $k \subseteq E' \subseteq F$, $\operatorname{trdeg}_kE' = 3$, and $\varphi \in F$ is transcendental over $E'$. The element $\varphi$ lies in the closure of $k(u) \subseteq E'$, so $\varphi \in \bar{E'}$. Finally $E'(\varphi) = k(u, w, t, \varphi) = F$, so $F \subseteq h(E'(\varphi))$. So $(E', \varphi)$ is a witness (Definition 14.9.3), $(F, \nu) \in \mathcal{D}_3$, and Lemma 14.9.4 gives local uniformization. $\square$

The pair answers a point of Section 14.26. The examples there do not show which kinds of Definition 14.26.8 occur at a step of a pair of $\mathcal{K}_3(k)$. Theorem 14.27.4 shows that a dependent step of the degree $p$ occurs at a step with the full group of a pair of $\mathcal{K}_3(\bar{\mathbb{F}}_p)$. The pair lies in $\mathcal{D}_3$, so it is not a pair of the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ or K3.c$^{\mathrm{w}}$.

**Corollary 14.27.5 (what one step does not decide).** Let $k = \bar{\mathbb{F}}_p$.

1. There is a pair $(F, \nu) \in \mathcal{K}_3(k) \cap \mathcal{D}_3$ with a step with the full group $(E, t)$ such that the approximation type of $t$ over $E$ is algebraic and $E^h$ is not algebraically maximal. So the converse of Corollary 14.14.8, part 3, is false: a step of algebraic type does not put a pair outside $\mathcal{D}_3$.
2. There is a valued function field $(E, \nu)$ over $k$ of rank one with $\operatorname{trdeg}_kE = 3$, with the residue field $k$, and with the value group of a pair of $\mathcal{K}_3(k)$, such that M($E$) holds and $E^h$ is not defectless. So a proof that the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$ are empty cannot use a claim that M($E$) makes $E^h$ defectless, or algebraically maximal, for each base $E$ of a step.

Status: proved here, given Theorem 14.27.4. The claim M($E$) in part 2 has the status of Theorem 3.48.7.

Lean: not in Lean.

*Proof.* Take the pair and the step of Theorem 14.27.4. Part 1 is its parts 3, 5 and 6. Part 2 is its parts 1, 2 and 5. $\square$

### A second witness from the base of a step

In Theorem 14.27.4 the pair lies in $\mathcal{D}_3$ because the base $E$ is generated by a field of transcendence degree $2$ and an element of its closure. This holds in general.

**Proposition 14.27.6 (the exchange of a closure element).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with $\operatorname{trdeg}_kF = 4$, let $E \subseteq F$ be a subfield with $k \subseteq E$ and $\operatorname{trdeg}_kE = 3$, and let $t \in F$ be transcendental over $E$ with $F \subseteq h(E(t))$. Let $E_0 \subseteq E$ be a subfield with $k \subseteq E_0$ and $\operatorname{trdeg}_kE_0 = 2$, and let $\varphi \in E$ be transcendental over $E_0$, with $\varphi \in \bar E_0$ and $E \subseteq h(E_0(\varphi))$. Then $(E_0(t), \varphi)$ is a witness, and $(F, \nu) \in \mathcal{D}_3$. In particular this holds if $E = E_0(\varphi)$.

Status: proved here, given Definition 14.9.3 and Lemma 8.2.5.

Lean: not in Lean.

*Proof.* The closures and henselizations are those of Section 14.9, inside $\hat F$. The field $h(E_0(\varphi))$ is algebraic over $E_0(\varphi)$, so $E$ is algebraic over $E_0(\varphi)$. The element $t$ is transcendental over $E$, so it is transcendental over $E_0(\varphi)$. So $\operatorname{trdeg}_kE_0(\varphi, t) = 3 + 1 = 4$. Hence $\operatorname{trdeg}_kE_0(t) = 3$, and $\varphi$ is transcendental over $E_0(t)$. We have $k \subseteq E_0(t) \subseteq F$ and $\varphi \in F$. Since $E_0 \subseteq E_0(t)$, $\varphi \in \bar E_0 \subseteq \overline{E_0(t)}$. So property 1 of Definition 14.9.3 holds. Put $M = h(E_0(t)(\varphi))$. It is henselian, and it contains $E_0(\varphi)$, so $h(E_0(\varphi)) \subseteq M$ by Lemma 8.2.5, part 3. So $E \subseteq M$ and $t \in M$, and $E(t) \subseteq M$. Again by Lemma 8.2.5, part 3, $h(E(t)) \subseteq M$. So $F \subseteq M$, which is property 2. If $E = E_0(\varphi)$, then $E \subseteq h(E_0(\varphi))$. $\square$

**Corollary 14.27.7 (the base of a step in the w classes).** Let $(F, \nu)$ be a pair of the class of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ or K3.c$^{\mathrm{w}}$, and let $(E, t)$ be a step with the full group. Then there are no subfield $E_0 \subseteq E$ with $k \subseteq E_0$ and $\operatorname{trdeg}_kE_0 = 2$ and no element $\varphi \in E$ transcendental over $E_0$ with $\varphi \in \bar E_0$ and $E \subseteq h(E_0(\varphi))$. In particular $E$ is not of the form $E_0(\varphi)$ with such $E_0$ and $\varphi$.

Status: proved here, given Proposition 14.27.6 and Definition 14.14.17.

Lean: not in Lean.

*Proof.* A step with the full group satisfies the hypotheses of Proposition 14.27.6 on $E$ and $t$ (Definition 14.14.3). If $E_0$ and $\varphi$ existed, the pair would lie in $\mathcal{D}_3$. A pair of the three classes is not in $\mathcal{D}_3$ (Definition 14.14.17). $\square$

### Remarks

**Remark 14.27.8 (the emptiness of the w classes).** By Definition 14.14.17, the class of K3.$x^{\mathrm{w}}$ is empty if and only if each pair of the corresponding part of $\mathcal{K}_3(k)$ (and outside $\mathcal{T}_5$ for $x = \mathrm{c}$) that has a step with the full group lies in $\mathcal{D}_3$. We tested two routes to this statement.

1. The route through the base. Corollary 14.14.8, part 2, puts a pair in $\mathcal{D}_3$ if some step has a base $E$ with an algebraically maximal henselization. Proposition 14.27.2 shows that the generalized stability theorem does not give this, because $E$ has a transcendence defect over $k$. Theorem 3.48.7 gives M($E$) for every base, and Theorem 14.27.4 gives a base with M($E$) whose henselization is not algebraically maximal. So M($E$) does not give it either.
2. The route through one step. The approximation type of one step does not decide membership in $\mathcal{D}_3$ (Corollary 14.27.5, part 1). A proof of emptiness must produce a witness from other data, as Proposition 14.27.6 does in a special case. We found no general way to do this.

For the converse, a pair of a w class needs a proof that no witness exists. Theorem 14.26.10, part 2, excludes generators of transcendental type over one fixed base $E$ for an independent step, but a witness may use another base, as in Theorem 14.27.4. We know no invariant of a pair that excludes all witnesses. The test pairs of Examples 14.9.20 and 14.9.22 have steps with the full group (Corollary 14.14.5), so each of them lies in $\mathcal{D}_3$ or in the class of K3.a$^{\mathrm{w}}$ or K3.b$^{\mathrm{w}}$, and we do not know which. They have local uniformization by Theorem 14.24.11 in each case. So the emptiness of the three w classes stays open.

Status: a remark.

**Remark 14.27.9 (the nf halves).** A pair of the class of K3.$x^{\mathrm{nf}}$ has no step with the full group. To decide whether these classes are empty, one must decide whether each pair of $\mathcal{K}_3(k)$ has a subfield $E$ with $\operatorname{trdeg}_kE = 3$ and $\Gamma_E = \Gamma$ and an element $t$ with $F \subseteq h(E(t))$. Then $F/E$ is immediate of transcendence degree one, and the condition $F \subseteq h(E(t))$ is a form of henselian rationality of $F/E$ (Remark 14.26.15). The general question of henselian rationality is open (the problem (HR) after [Kuh-def, Theorem 5.10], as recalled in Remark 14.26.15), and we found no special argument for the pairs of $\mathcal{K}_3(k)$. Proposition 14.14.4 gives steps in Hahn form, and Theorem 14.27.4 gives one more pair with a step, but neither result says anything about a pair without a step. So we prove nothing new on the three nf halves.

Status: a remark.

**Remark 14.27.10 (the six halves).** The verdicts of this section are these. K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$: open; emptiness is not proved, the two natural routes to it fail (Remark 14.27.8), and no member is known. A pair of part 1 with a dependent step of the degree $p$ exists, and it lies in $\mathcal{D}_3$ (Theorem 14.27.4). K3.a$^{\mathrm{nf}}$, K3.b$^{\mathrm{nf}}$ and K3.c$^{\mathrm{nf}}$: open, with no new result (Remark 14.27.9). So no half of Definition 14.14.17 is proved, and K3.a, K3.b, K3.c, kernel K3, kernel G, kernel P and Target T0 stay open.

Status: a remark.

### Exercises

1. In Example 14.27.3, compute $a_1$ and $a_2$ up to the exponent $-p^{-4}$, and check $a_2^p - a_2 = -a_1$ on these terms.
2. In Example 14.27.3, show that $\nu(e_i - a_i) = 1 - p^{-i-1}$, and explain why Krasner's lemma needs only $\nu(e_i - a_i) > 0$ here.
3. Show that the pCs $(c_i)_{i \ge 1}$ of Example 14.27.3 is a pCs in $E_0^h$ of the degree $p$ in the sense of Definition 14.26.1, and that it is dependent.
4. In Theorem 14.27.4, show that $(E', \varphi)$ is a step with the full group.
5. In Theorem 14.27.4, show that $E = E_0(\varphi)$ with $\varphi \in \bar E_0$, and deduce part 6 from Proposition 14.27.6.

### What this section does not prove

- It does not prove that the class of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ or K3.c$^{\mathrm{w}}$ is empty, and it does not show that any of them is not empty.
- It does not prove that the class of K3.a$^{\mathrm{nf}}$, K3.b$^{\mathrm{nf}}$ or K3.c$^{\mathrm{nf}}$ is empty or not empty.
- It does not decide whether the pairs of Examples 14.9.20 and 14.9.22 lie in $\mathcal{D}_3$.
- It does not give a pair of part 2 or part 3 of $\mathcal{K}_3(k)$ with a dependent step, and it gives the pair of Theorem 14.27.4 only for $k = \bar{\mathbb{F}}_p$.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six statements of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Lemma 14.27.1: known. We give the proof.
- Proposition 14.27.2: elementary, given Definitions 14.9.1 and 14.14.3.
- Example 14.27.3: proved here. Parts 1 to 3 are the claims of [Kuh10b, Example 4.20] that we use, with a complete proof.
- Theorem 14.27.4 and Corollary 14.27.5: proved here, given Example 14.27.3 and the results of Sections 3.58, 4.2, 14.9, 14.14, 14.25 and 14.26 cited in the proof. The claims M($E$) and local uniformization have the status of Theorem 3.48.7 and Lemma 14.9.4.
- Proposition 14.27.6 and Corollary 14.27.7: proved here, given Lemma 8.2.5.
- Remarks 14.27.8 to 14.27.10: remarks. The six statements of Definition 14.14.17 stay open for each prime $p$.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The tower of Artin-Schreier roots and the dependent purely inseparable extension of Example 14.27.3 are from [Kuh10b, Example 4.20]. We put the tower into the Hahn field $H_{\mathbb{Z}[1/p]}$ and pack it into one transcendental element $w$, so that the base is a function field of transcendence degree $2$. The pair of Theorem 14.27.4 then adds a closure element and a small perturbation of the $p$-th root, in the style of Examples 14.9.19 to 14.9.22.

- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: Example 4.20, in Example 14.27.3.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Volume 5, Theorem 2.2.2, in Proposition 14.27.2, to show that it does not apply.
- [Kuh-def] F.-V. Kuhlmann, The defect, arXiv 1004.2135. Used: the problem (HR) after Theorem 5.10, through Remark 14.26.15, in Remark 14.27.9.
