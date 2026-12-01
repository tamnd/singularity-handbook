---
title: One defect step and the chain
nodes: []
sources: [Kap42, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## One defect step and the chain

This section does Steps 1 and 2 of the plan of Section 4.1. It first restates Theorem 4.4.4, the result of Sections 4.2 to 4.4. It then proves some lemmas over a henselian monomial base: density, sequences of transcendental type, the Kummer extension of the base, the Taylor value of a polynomial at a coordinate, the swap, and the index $J = 1$ for two coordinates. Proposition 4.5.12 moves Theorem 4.4.4 to each henselian monomial base and to each coordinate (Step 1). Proposition 4.5.14 cuts the extension $F^h | k(x, t)^h$ into a tame part and a chain of Artin-Schreier defect steps, and it gives a coordinate of $F^h(y)$ over $K'$ (Step 2). Lemma 4.5.16 proves the standard fact (St1), and Remark 4.5.17 shows why the chain is built after the base change. Lemma 4.5.18 gives a second proof of the perturbation lemma, Lemma 4.5.9, without the hypothesis $m \ge 2$.

### Setting and notation

Each symbol below is defined here once. Section 4.6 uses the same symbols.

Some symbols of this list have another meaning in Sections 4.2 to 4.4. There a monomial base is a field $k(z)$ that is not henselized (Definition 4.2.1), $K'$ is the field $k(x^{\Gamma'})$ for a group $\Gamma' = \Gamma + \mathbb{Z}\lambda$ with $\lambda \in \mathbb{Q}\Gamma$, $y$ is a system of roots of order $p^E$ of the $x_i$, $G$ is a group of degrees, and $T$ is a variable or the element $\theta - c_r(t)$. The dominant set $M(f)$ of Sections 4.2 to 4.4 is $M_W(f)$ here, and Section 4.6 uses the letter $M$ for a field and $T$ for a coordinate. From this section on, each symbol has the meaning of the list below, or the meaning that Section 4.6 gives. Sections 4.5 to 4.7 use Sections 4.2 to 4.4 only through the statement of Theorem 4.4.4, which is restated below, and through Proposition 4.2.41 in the second proofs of Lemmas 4.5.3 and 4.5.6. So no proof of Sections 4.5 to 4.7 uses a symbol with its first meaning.

- $k$ is an algebraically closed field of characteristic $p > 0$. $\mu_n \subset k$ is the group of the $n$-th roots of unity. $\wp(X) = X^p - X$.
- $m \ge 1$ is an integer, $x = (x_1, \dots, x_m)$ and $K = k(x)$. The valuation $\nu$ of $K$ is trivial on $k$ and has real values, and $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. Then $\nu(\sum_ac_ax^a) = \min\{\sum_ia_i\nu(x_i) : c_a \ne 0\}$ for a Laurent polynomial (Section 3.52, the paragraph before Lemma 3.52.11). So $\nu$ is the monomial valuation, the residue field of $K$ is $k$, and the value group is $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$.
- A *henselian monomial base* is a field $B = k(z)^h$, where $z = (z_1, \dots, z_m)$ is algebraically independent over $k$, and the valuation of $k(z)$ is trivial on $k$, with real values $\nu(z_1), \dots, \nu(z_m)$ that are linearly independent over $\mathbb{Q}$. Its value group is $\Gamma_B = \bigoplus_i\mathbb{Z}\nu(z_i)$, and its residue field is $k$. We may replace $z_i$ by $z_i^{-1}$. This does not change $k(z)$ or $\Gamma_B$. So we may assume $\nu(z_i) > 0$ when we use Section 3.54. In this chapter the base is $K^h$ (with $z = x$) or $K'$ (with $z = y$, see below). A henselian monomial base is the field $K$ of the setting of Volume 5, Section 4.5, with $u = z$.
- Henselizations. All fields below lie in one fixed field $\Omega$. For Theorem 4.1.2 it is an algebraic closure of a fixed henselization $F^h$ of $F$, with the unique extension of $\nu$ (Section 3.45, fact (b)). The field $\Omega$ is henselian. For a subfield $E \subseteq \Omega$ we write $E^h = h_\Omega(E)$ for the henselization of $E$ inside $\Omega$ (Lemma 3.52.1). By Lemma 3.52.1, parts 3 and 0, for the inclusion $F^h \to \Omega$, we have $h_\Omega(F) = F^h$. So the notation agrees with the given $F^h$.
- $\mathrm{dist}(u, E) = \sup\{\nu(u - c) : c \in E\} \in \mathbb{R} \cup \{\infty\}$, for $u \in \Omega$, or for $u$ in a valued field extension of $E$.
- A *coordinate of $L$ over $B$* is an element $W$ of a field $L \subseteq \Omega$ such that $W$ is transcendental over $B$, $L = B(W)^h$, $L | B$ is immediate, and $\mathrm{dist}(W, B) < \infty$.
- Let $W$ be a coordinate with $\delta = \mathrm{dist}(W, B)$, and let $f \in B[X]$. Then $f^{[i]}$ is the Hasse derivative of order $i$, defined by $f(X + Y) = \sum_{i \ge 0}f^{[i]}(X)Y^i$. For $i \ge 1$ put $\beta_i(f) = \nu(f^{[i]}(W)) \in \mathbb{R} \cup \{\infty\}$. $M_W(f)$ is the set of the indices $i \ge 1$ where $\beta_i(f) + i\delta$ is minimal, and $J_W(f) = \max M_W(f)$. When the base is $K^h$ and $W = t$, these are the symbols $\beta_j$, $M(f)$ and $J(f)$ of Theorem 4.4.4 below.
- "For $c$ close to $W$" means: for each $c \in B$ with $\nu(W - c) \ge \alpha$, for some $\alpha \in \nu(W - B)$ that the context fixes.
- A *defect step* over a henselian field $L$ is an extension $L(\theta) | L$ of degree $p$, immediate, with $\wp(\theta) = g \in L$.
- $n_0 \ge 1$ is an integer prime to $p$. It is fixed in Proposition 4.5.14. $y = (y_1, \dots, y_m) \in \Omega^m$ with $y_i^{n_0} = x_i$, and $K' = k(y)^h$. $\Gamma' = \frac{1}{n_0}\Gamma$ and $A = \Gamma'/\Gamma$. For $a \in A$, $y^a$ is the monomial in $y$ with exponents in $\{0, \dots, n_0 - 1\}$ and the class $a$. $G = \mathrm{Gal}(K' | K^h)$, and $\chi_a(\sigma) = \sigma(y^a)/y^a$ for $\sigma \in G$.
- $N = K(t)^h$ for the element $t$ of Theorem 4.1.2, and $\lambda = \mathrm{dist}(t, K)$.
- HR($F$) is statement (3) of Proposition 3.50.7: there are $x'_1, \dots, x'_m, t' \in F$ with $\nu(x'_1), \dots, \nu(x'_m)$ linearly independent over $\mathbb{Q}$ and $k(x', t') \subseteq F \subseteq k(x', t')^h$. M($F$) is always the property of Definition 3.45.3 (states and monomials). The two are different statements. For $F$ in the Setting of Section 3.50 they are equivalent only through Proposition 3.50.7, and its proof uses Theorem 3.47.2. The first route of Section 4.6 gets M($F$) from HR($F$) in this way. The second route (Theorem 4.6.15 and Proposition 4.6.16) gets M($F$) directly, without Proposition 3.50.7.
- $H_B = k((z^{\Gamma_B}))$ is the field of Hahn series of the base $B$ (Section 3.54, with $x_i = z_i$ and $w_i = \nu(z_i)$), and $\hat K_B$ is the closure of $k(z)$ in $H_B$.

### The result of Sections 4.2 to 4.4

We use the first half of the chapter only through Theorem 4.4.4. We restate it here with all its hypotheses, in the form that we use.

> Setting of Theorem 4.4.4. $k$ is an algebraically closed field of characteristic $p$, and $m \ge 1$. $K = k(x_1, \dots, x_m)$ has the monomial valuation, with values $\nu(x_i) > 0$ that are real and linearly independent over $\mathbb{Q}$. $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i) \subset \mathbb{R}$, $H = k((x^\Gamma))$, and $\Omega_H$ is an algebraic closure of $H$ with the unique extension of the valuation. $t \in H$ is transcendental over $K$, $t \notin \hat K$, and $\lambda = \mathrm{dist}(t, K)$. $(a_r)$ is a sequence in $K$ with $\gamma_r = \nu(t - a_r)$ strictly increasing to $\lambda$, and $N = K(t)^h$. For $f \in K^h[T]$: $\beta_j = \nu(f^{[j]}(t))$, $\lambda_g = \min_{j \ge 1}(\beta_j + j\lambda)$ for $g = f(t)$, $M(f)$ is the set of the indices $j \ge 1$ where this minimum is attained, and $J(f) = \max M(f)$. A defect step is $N(\theta)$, with $\theta \in \Omega_H$ and $\wp(\theta) = g \in N$, of degree $p$ over $N$ and immediate.

> **Theorem 4.4.4.** In this setting, let $\wp(\theta) = g$, $g \in N$, give a defect step $N(\theta) | N$. Then there are $c \in N$ and $f_1 \in K^h[T]$ with $g - \wp(c) = f_1(t)$ and $J(f_1) = 1$. So $N(\theta) = K(\theta - c)^h$, and $\theta - c$ is transcendental and immediate over $K$, with a finite distance to $K$.

We read Theorem 4.4.4 as follows.

1. The value $\lambda_g$ is $\mathrm{dist}(g, K)$. Over the base $K^h$ this is Volume 9, Lemma 4.5.7, part 2, together with Lemma 4.5.1.
2. The field $N(\theta)$ is in each use below also the henselization of a function field of transcendence degree $m + 1$ over $k$ (Proposition 4.5.12, part (e) of the proof).
3. The element $\theta$ lies in $\Omega_H$. It need not lie in $H$. The field $H$ is henselian (Lemma 3.54.1).
4. $K(\theta - c)^h$ is the henselization inside $N(\theta)$. It contains $K^h$, so it is $K^h(\theta - c)^h$.
5. The theorem needs $t \notin \hat K$. So it has no instance with $m = 1$ (Remark 4.6.7).

### Density and sequences

In the rest of this section, up to Proposition 4.5.14, $B = k(z)^h$ is a henselian monomial base inside $\Omega$, $L \subseteq \Omega$ is a field, and $W$ is a coordinate of $L$ over $B$ with $\delta = \mathrm{dist}(W, B)$, a real number. The base can be $K^h$ or $K'$. The proofs do not depend on the choice.

**Lemma 4.5.1 (density).** Let $E \subseteq \Omega$ be a subfield on which $\nu$ is not trivial. Then $E$ is dense in $E^h$, and $\mathrm{dist}(u, E) = \mathrm{dist}(u, E^h)$ for each $u \in \Omega$. In particular $k(z)$ is dense in $B$, $K$ is dense in $K^h$, $F$ is dense in $F^h$, and $B(W)$ is dense in $L$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* The valuation $\nu$ has rank one, so the completion $\hat E$ is henselian (Section 3.45, fact (b)). By fact (a) there is an embedding of $E^h$ in $\hat E$ over $E$ that respects the valuations. So each element of $E^h$ is a limit of elements of $E$. This is the density argument of Section 3.52. For the distances, $E \subseteq E^h$ gives $\le$. Let $c \in E^h$. If $\gamma = \nu(u - c) < \infty$, choose $e \in E$ with $\nu(c - e) > \gamma$. Then $\nu(u - e) = \gamma$. If $u = c$, density gives $\mathrm{dist}(u, E) = \infty$. So the two suprema are equal. $B(W)$ is dense in $L$, because $L = B(W)^h$. $\square$

**Lemma 4.5.2 (no largest approximation).** Let $L' | B$ be an immediate extension in $\Omega$, and let $u \in L' \setminus B$. Then $\nu(u - B)$ has no largest element. So each element of $\nu(u - B)$ is smaller than $\mathrm{dist}(u, B)$, and the supremum is not attained.

Status: known (Volume 5, Lemma 4.5.7). We give a direct proof.

This statement is not in Lean.

*Proof.* Let $c \in B$, and let $\gamma = \nu(u - c) < \infty$. The value groups are equal, so there is $b \in B$ with $\nu(b) = \gamma$. The residue fields are equal, so there is $e \in B$ with $\nu((u - c)/b - e) > 0$. Then $\nu(u - (c + eb)) > \gamma$. $\square$

**Lemma 4.5.3 (a sequence in $k(z)$).** There are $d_s \in k(z)$, $s \ge 1$, such that $\nu(W - d_s)$ is strictly increasing with the limit $\delta$. Each such sequence is pseudo Cauchy with $\rho_s = \nu(d_{s+1} - d_s) = \nu(W - d_s)$, $W$ is a limit of it, it has no limit in $B$, and it is of transcendental type over $B$.

Status: a result of this project with cited input (Volume 5, Corollary 4.5.6, with [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]). A second proof of the transcendental type uses Proposition 4.2.41, part 2, in the place of Volume 5, Corollary 4.5.6, and it does not use [Kap42, Theorem 3]. We do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* $\mathrm{dist}(W, k(z)) = \delta$ by Lemma 4.5.1. By Lemma 4.5.2 the supremum is not attained. So we can choose $d_s \in k(z)$ with $\nu(W - d_s) > \max(\nu(W - d_{s-1}), \delta - 1/s)$. Then $\nu(d_{s+1} - d_s) = \nu(W - d_s)$, because $\nu(W - d_{s+1}) > \nu(W - d_s)$. So $\rho_s$ is strictly increasing, and $W$ is a limit. Let $b \in B$ be a limit, so $\nu(b - d_s) = \rho_s$. Then $\nu(W - b) \ge \rho_s$ for each $s$, so $\nu(W - b) \ge \delta$, against Lemma 4.5.2. The sequence lies in $B$ and has no limit in $B$. So Volume 5, Corollary 4.5.6, says that it is of transcendental type. $\square$

A second proof of the transcendental type. Invert some $z_i$ so that $\nu(z_i) > 0$ for each $i$. Then $k(z)$ is the monomial base $K$ of Definition 4.2.1 for the variables $z$ and the group $\Gamma_0 = \Gamma_B$. Lemmas 4.5.1 and 4.5.2 say that $\mathrm{dist}(W, k(z)) = \delta < \infty$ and that the supremum is not attained. So $(k(z), W)$ is an admissible pair in the sense of Definition 4.2.3, and $k(z)^h = B$. The proof of Proposition 4.2.41 uses only the density of $k(z)$ in $B$ and Lemma 4.2.40 for the finite extensions of $B$. So it holds in the field $\Omega$ of this section. Its part 2, for the sequence $(d_s)$, says that $\nu(P(d_s))$ is constant for large $s$, for each nonzero $P \in B[X]$. So $(d_s)$ is of transcendental type over $B$.

Here pseudo Cauchy sequences, limits and the transcendental type are as in Lemma 3.54.2.

### The Kummer extension of the base

**Lemma 4.5.4 (the Kummer extension of the base).** Let $B_1 \subseteq \Omega$ be a henselian field with $K^h \subseteq B_1$, with the value group $\Gamma$ and the residue field $k$. Then $B_1(y) | B_1$ is Galois of degree $n_0^m$, $B_1(y)$ has the value group $\Gamma'$ and the residue field $k$, and $(y^a)_{a \in A}$ is a basis of $B_1(y)$ over $B_1$. Also $K' = K^h(y)$. Restriction gives an isomorphism $\mathrm{Gal}(B_1(y) | B_1) \to G$. The map $a \mapsto \chi_a$ is a bijection of $A$ onto the group of the characters $G \to k^\times$, and $\sum_{a \in A}\chi_a(\sigma)$ is $|G|$ for $\sigma = 1$ and $0$ for $\sigma \ne 1$. The number $|G| = n_0^m$ is a unit in $k$.

Status: elementary, with the fundamental inequality as cited input. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* We have $\mu_{n_0} \subset k \subseteq B_1$ and $y_i^{n_0} = x_i \in B_1$. So $B_1(y) | B_1$ is a Kummer extension. It is Galois of degree at most $n_0^m$, and it is separable because $p \nmid n_0$. Its value group contains $\Gamma'$, and $(\Gamma' : \Gamma) = n_0^m$, because $\nu(x_1), \dots, \nu(x_m)$ is a basis of $\Gamma$. The fundamental inequality (St6) gives $e = n_0^m = [B_1(y) : B_1]$ and $f = 1$. So the value group is $\Gamma'$, and the residue field is $k$. Each monomial in $y$ is $x^cy^a$ with $a \in \{0, \dots, n_0 - 1\}^m$. So the $n_0^m$ elements $y^a$ span $B_1(y) = B_1[y]$, and they are a basis. $K^h(y)$ is henselian (fact (b)) and contains $k(y)$, so it contains $K' = k(y)^h$ (Lemma 3.52.1, part 1). $K'$ is henselian and contains $k(x)$ and $y$, so it contains $K^h$ and $K^h(y)$. So $K' = K^h(y)$. The restriction to $K' = K^h(y)$ is injective, because $B_1(y)$ is generated by $y$ over $B_1$. Both groups have the order $n_0^m$ (apply the first part to $B_1 = K^h$). So the restriction is an isomorphism. The number $\chi_a(\sigma)$ is in $\mu_{n_0}$, and it does not depend on the choice of the representative of $a$, because two choices differ by a monomial in $x$. The map $\sigma \mapsto (\sigma(y_i)/y_i)_i$ is an injective homomorphism $G \to \mu_{n_0}^m$ (injective because $K' = K^h(y)$). So $G$ is abelian of exponent dividing $n_0$. Its character group has the order $|G|$, because $\mu_{n_0} \subset k$ and $p \nmid n_0$. The values of $\chi_a$ lie in $k$, so $\chi_a$ is a homomorphism, and $\chi_{a+b} = \chi_a\chi_b$. If $\chi_a = 1$, then $y^a$ is fixed by $G$, so $y^a \in K^h$ and $\nu(y^a) \in \Gamma$, so $a = 0$. So $a \mapsto \chi_a$ is injective, and so bijective. For $\sigma \ne 1$ there is $b$ with $\chi_b(\sigma) \ne 1$, and $S = \sum_a\chi_a(\sigma)$ satisfies $\chi_b(\sigma)S = S$, so $S = 0$. $\square$

**Lemma 4.5.5 (cosets).** Let $B_1$ be as in Lemma 4.5.4.

1. Let $b_a \in B_1$ for $a \in A$. Then $\nu(\sum_ay^ab_a) = \min_a(\nu(y^a) + \nu(b_a))$.
2. Let $u \in B_1$. Then $\mathrm{dist}(u, K') = \mathrm{dist}(u, K^h)$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) The nonzero terms have values in the cosets $\nu(y^a) + \Gamma$ of $\Gamma$ in $\Gamma'$, and these cosets are distinct for distinct $a$. So the values of the nonzero terms are distinct, and the value of the sum is the least of them. (2) $K^h \subseteq K'$ gives $\ge$. Let $c \in K'$. By Lemma 4.5.4 for $K^h$, $c = \sum_ay^ac_a$ with $c_a \in K^h \subseteq B_1$. Then $u - c = (u - c_0) + \sum_{a \ne 0}y^a(-c_a)$, and part 1 for $B_1$ gives $\nu(u - c) \le \nu(u - c_0)$. So $\mathrm{dist}(u, K') \le \mathrm{dist}(u, K^h)$. $\square$

### Values at a coordinate

**Lemma 4.5.6 (stable values).** For each nonzero $h \in B[X]$ there is $\alpha \in \nu(W - B)$ such that $\nu(h(c)) = \nu(h(W)) < \infty$ for each $c \in B$ with $\nu(W - c) \ge \alpha$.

Status: known in substance (Volume 5, Lemma 4.5.9, part 1). We give a direct proof, with cited input Lemma 3.54.2, part 2. Proposition 4.2.41, part 1, gives a second proof of the bound $e_j < \delta$.

This statement is not in Lean.

*Proof.* If $h$ is constant, there is nothing to prove. Otherwise write $h = c_0\prod_j(X - r_j)$ with $c_0 \in B^\times$ and $r_j \in \Omega$. Each $r_j$ is algebraic over $B$, so $r_j \ne W$, and $e_j = \nu(W - r_j)$ is finite. We claim that $e_j < \delta$. Assume $e_j \ge \delta$. Take $(d_s)$ from Lemma 4.5.3. Then $\nu(W - d_s) = \rho_s < \delta \le e_j$, so $\nu(r_j - d_s) = \rho_s$. So $r_j$ is a limit of $(d_s)$ in the valued field extension $\Omega$ of $B$. The sequence is of transcendental type over $B$ (Lemma 4.5.3). So Lemma 3.54.2, part 2 (with $L = B$ and $y_1 = y_2 = r_j$), says that $r_j$ is transcendental over $B$. This is false. So $e_j < \delta$ for each $j$. Choose $\alpha \in \nu(W - B)$ with $\alpha > \max_je_j$. For $c \in B$ with $\nu(W - c) \ge \alpha$ we get $\nu(c - r_j) = e_j$ for each $j$, so $\nu(h(c)) = \nu(c_0) + \sum_je_j = \nu(h(W))$. $\square$

A second proof of the bound $e_j < \delta$. As in the second proof of Lemma 4.5.3, $(k(z), W)$ is an admissible pair, and Proposition 4.2.41, part 1, holds in $\Omega$. It gives $\nu(W - r_j) < \delta$ for each $r_j$, because $r_j$ is algebraic over $k(z)$. This proof does not use Lemma 4.5.3, so it does not use Volume 5, Corollary 4.5.6, or [Kap42, Theorem 3].

**Lemma 4.5.7 (Taylor value and distance).** Let $f \in B[X]$ be nonconstant, and let $J = J_W(f)$.

1. For $c$ close to $W$, with $\gamma = \nu(W - c)$, we have $\nu(f(W) - f(c)) = \beta_J(f) + J\gamma$, and the index $J$ gives the unique least value among the terms of the Taylor expansion.
2. $\mathrm{dist}(f(W), B) = \min_{i \ge 1}(\beta_i(f) + i\delta) = \beta_J(f) + J\delta$.

Status: a result of this project, from Lemmas 4.5.2 and 4.5.6. We do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* The coefficient of the highest degree of $f$ is $f^{[\deg f]}$, so $\beta_{\deg f} < \infty$, and the minimum $m_0 = \min_{i \ge 1}(\beta_i + i\delta)$ is a real number. (1) $f(W) - f(c) = \sum_{i \ge 1}f^{[i]}(c)(W - c)^i$. Lemma 4.5.6 for each nonzero $f^{[i]}$ (a finite number of them) gives a threshold above which $\nu(f^{[i]}(c)) = \beta_i$. For $i \in M_W(f)$, $\beta_i + i\gamma = m_0 - i(\delta - \gamma)$, and this is smallest for $i = J$ when $\gamma < \delta$. For $i \notin M_W(f)$ with $\beta_i < \infty$, the difference $(\beta_i + i\gamma) - (\beta_J + J\gamma)$ tends to $\beta_i + i\delta - m_0 > 0$ when $\gamma$ tends to $\delta$. So above a second threshold the index $J$ gives the unique least value. "Close" means above the larger threshold. (2) By part 1 and Lemma 4.5.2, $\mathrm{dist}(f(W), B) \ge \sup_\gamma(\beta_J + J\gamma) = m_0$. Assume that there is $d \in B$ with $\nu(f(W) - d) > m_0$. For $c$ close to $W$, $\nu((f - d)(c)) = \nu(f(c) - f(W) + f(W) - d) = \beta_J + J\gamma$. These values are pairwise distinct for distinct $\gamma$, because $J \ge 1$, and $\nu(W - B)$ has infinitely many elements above each of its elements (Lemma 4.5.2). Lemma 4.5.6 for the nonconstant polynomial $f - d$ says that the value is constant for $c$ close to $W$. This is a contradiction. $\square$

**Lemma 4.5.8 (density of $B[W]$).** For each $u \in L$ and each real number $\Lambda$ there is $f \in B[X]$ with $\nu(u - f(W)) > \Lambda$.

Status: elementary, from Lemma 4.5.1. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* By Lemma 4.5.1 there is $q = g(W)/h(W) \in B(W)$ with $\nu(u - q) > \Lambda$. If $g = 0$, take $f = 0$. Otherwise $h(W) \ne 0$ lies in $L$, and $L | B$ is immediate. So there is $b \in B$ with $\nu(h(W) - b) > \nu(h(W))$: take $b$ with $\nu(b) = \nu(h(W))$ and the same residue of $h(W)/b$. This is the argument of Lemma 4.5.2 with $c = 0$ and $u = h(W)$. Put $\varepsilon = 1 - h(W)/b \in B[W]$, so $\nu(\varepsilon) > 0$. Then $q - g(W)b^{-1}\sum_{i < n}\varepsilon^i = g(W)b^{-1}\varepsilon^n/(1 - \varepsilon)$ has the value $\nu(g(W)) - \nu(b) + n\nu(\varepsilon)$, which is $> \Lambda$ for large $n$. Take $f = gb^{-1}\sum_{i < n}(1 - h/b)^i$. $\square$

**Lemma 4.5.9 (perturbation).** Let $m \ge 2$, and let $W' \in L$ with $\nu(W' - W) > \delta$. Then $W'$ is a coordinate of $L$ over $B$, and $\mathrm{dist}(W', B) = \delta$.

Status: a result of this project with cited input (Lemma 3.52.12, Theorem 3.52.6 and Lemma 3.52.1). We do not claim that it is new. The proof is new, and it is not yet in a journal. Lemma 4.5.18 gives a second proof without $m \ge 2$, Theorem 3.52.6 and Lemma 3.52.12.

This statement is not in Lean.

*Proof.* (i) The distance. For $c \in B$, $\nu(W - c) < \delta < \nu(W' - W)$ (Lemma 4.5.2), so $\nu(W' - c) = \nu(W - c)$. So $\mathrm{dist}(W', B) = \delta$. (ii) The field. Take $(d_s)$ from Lemma 4.5.3. It is a pseudo Cauchy sequence in $k(z)$ in the sense of Lemma 3.52.12, with no limit in $B = k(z)^h$, with $\lim_s\rho_s = \delta$ finite, and $W \in L$ is a limit with $\nu(W - d_s)$ strictly increasing. $L$ is a valued field extension of $k(z)$ with real values, and $m \ge 2$. So Lemma 3.52.12 applies with $\Omega = L$ and $t = W$. Its part 4 says that $((W, z), \nu)$ is analytically bounded, with the bound $C_0 = \delta$ and $C_i = \nu(z_i) + \delta - \nu(W)$. Now $L$ is a henselization of $k(z, W)$. Indeed, by Lemma 3.52.1, part 3, for the inclusion $L \to \Omega$, $h_L(k(z)) = h_\Omega(k(z)) = B$. The field $h_L(k(z, W))$ is henselian and contains $k(z)$ and $W$, so it contains $B$ and then $B(W)^h = L$ (Lemma 3.52.1, part 1). By the remark after Definition 3.52.3, the bound does not depend on the choice of the henselization. Apply Theorem 3.52.6 with $n = m$, $\zeta = (W, z_1, \dots, z_m)$ and $\zeta' = (W', z_1, \dots, z_m)$. Here $\nu(W' - W) > \delta = C_0$, and $\nu(z_i - z_i) = \infty > C_i$. So $W', z_1, \dots, z_m$ are algebraically independent over $k$, and $h_L(k(z, W')) = L$. So $W'$ is transcendental over $k(z)$, and so over $B$. Also $L = h_L(k(z, W')) \subseteq h_L(B(W')) \subseteq L$, so $L = B(W')^h$. $L | B$ is immediate by hypothesis, and the distance is finite by (i). $\square$

**Lemma 4.5.10 (the swap).** Let $P \in B[X]$ be nonconstant, with $\beta_1(P) + \delta < \beta_i(P) + i\delta$ for each $i \ge 2$ with $P^{[i]} \ne 0$. Then $P(W)$ is a coordinate of $L$ over $B$, and $\mathrm{dist}(P(W), B) = \beta_1(P) + \delta$.

Status: a result of this project with cited input (Krasner's lemma, Section 3.45, fact (c), and Volume 5, Lemma 4.10.1). We do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* First $\beta_1 < \infty$. Let $d = \deg P \ge 1$. If $d = 1$, then $P^{[1]}$ is the coefficient of the highest degree, which is not $0$. If $d \ge 2$ and $\beta_1 = \infty$, the hypothesis for $i = d$ reads $\infty < \beta_d + d\delta$, which is false. So $P^{[1]}(W) \ne 0$. Put $M' = B(P(W))^h \subseteq L$. The polynomial $Q(X) = P(X) - P(W) \in M'[X]$ has the root $W$, and $Q'(W) = P^{[1]}(W) \ne 0$. So $W$ is a simple root, and it is separable over $M'$. Let $W''$ be another root of $Q$ in $\Omega$, and let $\varepsilon = W'' - W$. Then $0 = \sum_{i \ge 1}P^{[i]}(W)\varepsilon^i$. If $e = \nu(\varepsilon) \ge \delta$, then for each $i \ge 2$ with $P^{[i]} \ne 0$ we have $(\beta_i + ie) - (\beta_1 + e) = (\beta_i + i\delta - \beta_1 - \delta) + (i - 1)(e - \delta) > 0$. So the term $i = 1$ has the strictly least value, and the sum is not $0$. So $\nu(W'' - W) < \delta$ for each root $W'' \ne W$. There are finitely many roots, so $\kappa = \max\nu(W'' - W) < \delta$, or there is no other root. By Lemma 4.5.2 there is $b \in B$ with $\nu(W - b) > \kappa$. Each conjugate of $W$ over $M'$ is a root of $Q$. Krasner's lemma for the henselian field $M'$ gives $M'(W) \subseteq M'(b) = M'$. So $L = B(W)^h \subseteq M' \subseteq L$. The element $P(W)$ is transcendental over $B$, because otherwise $W$ would be algebraic over $B$. $B(P(W)) | B$ is immediate, because it lies in $L$. Finally $M_W(P) = \{1\}$, so Volume 9, Lemma 4.5.7, part 2, gives the distance $\beta_1 + \delta < \infty$. $\square$

**Lemma 4.5.11 ($J = 1$ for two coordinates).** Let $W$ and $W'$ be coordinates of the same field $L$ over $B$, with the distances $\delta$ and $\delta'$. There is $\varepsilon \ge \delta'$ such that each $f \in B[X]$ with $\nu(W' - f(W)) > \varepsilon$ has $J_W(f) = 1$. For such $f$, $M_W(f) = \{1\}$ and $\beta_1(f) + \delta = \delta'$.

Status: a result of this project, from Lemmas 4.5.6, 4.5.7 and 4.5.8. We do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* By Lemma 4.5.8 for $W'$ there is $g \in B[X]$ with $\nu(W - g(W')) > \delta$. Let $\beta'_j = \nu(g^{[j]}(W'))$. Choose $\varepsilon \ge \delta'$ with $\beta'_j + j\varepsilon > \delta$ for each $j \ge 1$ with $\beta'_j < \infty$ (a finite number of $j$). Let $f$ be as in the claim, $J_1 = J_W(f)$ and $J_2 = J_{W'}(g)$. The polynomials $f$ and $g$ are not constant: a constant $c_0$ with $\nu(W' - c_0) > \delta'$ or $\nu(W - c_0) > \delta$ contradicts Lemma 4.5.2. As in part (i) of the proof of Lemma 4.5.9, $\mathrm{dist}(f(W), B) = \delta'$. So Volume 9, Lemma 4.5.7, part 2, gives $\delta' = \beta_{J_1}(f) + J_1\delta$.

Step 1. Let $c$ be close to $W$, $\gamma = \nu(W - c)$ and $e = f(c) \in B$. By Volume 9, Lemma 4.5.7, part 1, $\nu(f(W) - e) = \beta_{J_1} + J_1\gamma = \delta' - J_1(\delta - \gamma) =: \delta(\gamma)$. This is $< \delta' \le \varepsilon < \nu(W' - f(W))$, so $\nu(W' - e) = \delta(\gamma)$. Volume 9, Lemma 4.5.7, part 1, for $(W', g)$ gives a threshold $\alpha' \in \nu(W' - B)$ with $\alpha' < \delta'$. Since $\delta(\gamma)$ tends to $\delta'$ when $\gamma$ tends to $\delta$, there is a bound on $\gamma$ above which $\delta(\gamma) \ge \alpha'$. Above it, $\nu(g(W') - g(e)) = \beta'_{J_2} + J_2\delta(\gamma)$.

Step 2. $g(e) \in B$, so $\nu(W - g(e)) < \delta < \nu(W - g(W'))$ (Lemma 4.5.2). So $\nu(W - g(e)) = \nu(g(W') - g(e)) = \beta'_{J_2} + J_2\beta_{J_1} + J_1J_2\gamma$.

Step 3. Let $Q = g \circ f$. Then $g(f(W)) - g(W') = \sum_{j \ge 1}g^{[j]}(W')(f(W) - W')^j$, and each term has a value $> \beta'_j + j\varepsilon > \delta$. So $\nu(Q(W) - W) > \delta$. If $Q - X$ is not $0$, Lemma 4.5.6 for $Q - X$ (or the trivial case of a nonzero constant) gives $\nu(Q(c) - c) = \nu(Q(W) - W) > \delta > \gamma$ for $c$ close to $W$. In both cases $\nu(W - Q(c)) = \gamma$, and $Q(c) = g(e)$.

So $\gamma = \beta'_{J_2} + J_2\beta_{J_1} + J_1J_2\gamma$ for each $\gamma \in \nu(W - B)$ above the largest of the finitely many thresholds. There are two such distinct $\gamma$ (Lemma 4.5.2), so $J_1J_2 = 1$ and $J_1 = 1$. Then $M_W(f) = \{1\}$ and $\delta' = \beta_1(f) + \delta$. $\square$

### Step 1: one defect step over a henselian monomial base

**Proposition 4.5.12 (one defect step over a henselian monomial base).** Let $B = k(z)^h$ be a henselian monomial base, let $W$ be a coordinate of $L$ over $B$ with $\delta = \mathrm{dist}(W, B)$, and let $L(\theta) | L$ be a defect step in $\Omega$ with $\wp(\theta) = g \in L$. Then there are $c \in L$ and $f_1 \in B[X]$ with $g - \wp(c) = f_1(W)$ and $J_W(f_1) = 1$, and $W' = \theta - c$ is a coordinate of $L(\theta)$ over $B$.

Status: a result of this project with cited input (Theorem 4.4.4; Lemmas 3.52.1 and 3.54.2; Volume 5, Corollary 4.5.6, through Lemma 4.5.3, or Proposition 4.2.41 in its place). The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (a) The field of Hahn series. Invert some $z_i$ so that $\nu(z_i) > 0$ for each $i$. Let $H_B = k((z^{\Gamma_B}))$. The setting of Section 3.54 applies with $x_i = z_i$, and $H_B$ is henselian (Lemma 3.54.1). By fact (a) there is an embedding $\iota_0 \colon B \to H_B$ over $k(z)$ that respects the valuations. Its image is $h_{H_B}(k(z))$, by Lemma 3.52.1, part 0, for the henselization $\iota_0(B)$ of $k(z)$, and Lemma 3.52.1, part 3, for the inclusion $\iota_0(B) \to H_B$. So $\iota_0(B)$ is the field $K^h$ of Theorem 4.4.4 for $K = k(z)$.

(b) The embedding of $L$. Take $(d_s)$ from Lemma 4.5.3. It is a pseudo Cauchy sequence in $k(z) \subseteq H_B$, so it has a limit $s \in H_B$ by Lemma 3.54.2, part 1. We regard $H_B$ as a valued field extension of $B$ through $\iota_0$. The sequence is of transcendental type over $B$ (Lemma 4.5.3), and $W \in L$ and $s \in H_B$ are limits of it. By Lemma 3.54.2, part 2, there is exactly one isomorphism $B(W) \to \iota_0(B)(s)$ that extends $\iota_0$ and sends $W$ to $s$, and it respects the valuations. $L$ and $H_B$ are henselian. So by Lemma 3.54.2, part 3, it extends to an isomorphism $\iota \colon L = h_L(B(W)) \to h_{H_B}(\iota_0(B)(s))$ that respects the valuations. By Lemma 3.52.1, part 2, $h_{H_B}(\iota_0(B)(s)) = h_{H_B}(k(z, s))$, because $k(z, s) \subseteq \iota_0(B)(s) \subseteq h_{H_B}(k(z, s))$. So $\iota(L) = k(z)(s)^h$. This is the field $N$ of Theorem 4.4.4 for $t = s$.

(c) The setting of Theorem 4.4.4 holds for $K = k(z)$, $\Gamma = \Gamma_B$, $H = H_B$ and $t = s$. The valuation of $k(z)$ is monomial. The element $s \in H_B$ is transcendental over $k(z)$ by Lemma 3.54.2, part 2. The map $\iota$ is the identity on $k(z)$ and respects the valuations. So $\nu(s - c) = \nu(W - c)$ for $c \in k(z)$, and $\mathrm{dist}(s, k(z)) = \mathrm{dist}(W, k(z)) = \delta$ by Lemma 4.5.1. So the $\lambda$ of Theorem 4.4.4 is $\delta$, a real number. Then $s \notin \hat K$, because $K$ is dense in $\hat K$, and so each element of $\hat K$ has the distance $\infty$ to $K$. The sequence $(a_r) = (d_r)$ is in $K$, with $\nu(s - a_r) = \nu(W - d_r)$ strictly increasing to $\delta$.

(d) The step moves with $\iota$. Let $\Omega_H$ be an algebraic closure of $H_B$ with the unique extension of the valuation (fact (b)). The polynomial $X^p - X - g$ is irreducible over $L$, because $[L(\theta) : L] = p$. So $X^p - X - \iota(g)$ is irreducible over $\iota(L)$. Let $\theta' \in \Omega_H$ be a root. Then $\iota$ extends to a field isomorphism $\iota' \colon L(\theta) \to \iota(L)(\theta')$ with $\iota'(\theta) = \theta'$. The valuation of $\Omega_H$ composed with $\iota'$ is a valuation of $L(\theta)$ that extends $\nu$ on $L$. $L$ is henselian, so this extension is unique (fact (b)), and $\iota'$ respects the valuations. So $\iota(L)(\theta') | \iota(L)$ has degree $p$, it is immediate, and $\wp(\theta') = \iota(g)$. It is a defect step in the sense of Theorem 4.4.4.

(e) The field of the step is the henselization of a function field. $L(\theta)$ is henselian (fact (b)) and contains $E = k(z, W, \theta)$. As in the proof of Lemma 4.5.9, $h_\Omega(k(z, W)) = L$. So $h_\Omega(E)$ contains $L$ and $\theta$, and $h_\Omega(E) = L(\theta)$. So $L(\theta)$ is the henselization of the function field $E$, of transcendence degree $m + 1$ over $k$. By Lemma 3.52.1, part 3, for $\iota' \colon L(\theta) \to \Omega_H$, the field $\iota'(L(\theta))$ is the henselization of $\iota'(E) = k(z, s, \theta')$.

(f) Theorem 4.4.4 gives $c' \in \iota(L)$ and $f'_1 \in \iota_0(B)[T]$ with $\iota(g) - \wp(c') = f'_1(s)$ and $J(f'_1) = 1$. It also gives $\iota(L)(\theta') = k(z)(\theta' - c')^h$, with $\theta' - c'$ transcendental and immediate over $k(z)$, with a finite distance.

(g) Back to $L$. Put $c = \iota^{-1}(c') \in L$, $f_1 = \iota_0^{-1}(f'_1) \in B[X]$ (with the coefficients mapped by $\iota_0^{-1}$), and $W' = \iota'^{-1}(\theta' - c') = \theta - c$. The map $\iota$ extends $\iota_0$, sends $W$ to $s$ and respects the valuations. So $g - \wp(c) = f_1(W)$, the values $\beta_i(f_1)$ over $(W, \delta)$ are those of $f'_1$ over $(s, \delta)$, and $J_W(f_1) = J(f'_1) = 1$. By Lemma 3.52.1, part 3, for $\iota'^{-1}$, $L(\theta) = h_{L(\theta)}(k(z, W'))$, and this field is contained in $B(W')^h \subseteq L(\theta)$. So $L(\theta) = B(W')^h$. The element $W'$ is transcendental over $k(z)$, and so over $B$. $L(\theta) | B$ is immediate, because $L(\theta) | L$ and $L | B$ are. Finally $\mathrm{dist}(W', B) = \mathrm{dist}(W', k(z)) = \mathrm{dist}(\theta' - c', k(z)) < \infty$, by Lemma 4.5.1 and because $\iota'$ is an isometry that is the identity on $k(z)$. So $W'$ is a coordinate. $\square$

**Remark 4.5.13 (the induction changes the generator).** The new field $L(\theta)$ is again $B(W')^h$, with $W'$ transcendental over $B$, $L(\theta) | B$ immediate and $\mathrm{dist}(W', B) < \infty$. So it is again in the setting of Proposition 4.5.12, over the same base. The base $B$ does not change. The generator and the embedding $\iota$ change at each step. Theorem 4.4.4 is applied each time to a new $t = s$ and a new embedding, and no compatibility between the embeddings of two steps is needed. The embedding is built from Lemma 3.54.2, parts 1 to 3, and Lemma 4.5.3.

### The standard facts

Proposition 4.5.14 uses these standard facts of valuation theory and Galois theory. We quote (St2), (St3), (St4) and (St6), and we do not prove them. Lemma 4.5.16 proves (St1), and the proof of (St5) is in the list.

- (St1) Ramification theory of a henselian field $N$ with an algebraically closed residue field $k$ of characteristic $p$. For a finite Galois extension $M_1 | N$ with group $G_1$, the inertia group is $G_1$. The ramification group $P$ is the unique $p$-Sylow subgroup of $G_1$, and it is normal. $G_1/P$ is abelian of order prime to $p$, and it embeds into $\mathrm{Hom}(\Gamma_{M_1}/\Gamma_N, k^\times)$. We use: $P$ is a normal $p$-subgroup, and $G_1/P$ is abelian of order prime to $p$. Lemma 4.5.16 proves (St1).
- (St2) Kummer theory. If $\mu_n \subset N$ and $p \nmid n$, then each finite abelian extension of $N$ of exponent dividing $n$ is $N(b_1^{1/n}, \dots, b_s^{1/n})$ with $b_j \in N^\times$.
- (St3) Artin and Schreier. A cyclic extension of degree $p$ of a field $L$ of characteristic $p$ is $L(\theta)$ with $\wp(\theta) \in L$.
- (St4) Hensel's lemma for $1$-units. In a henselian field with residue field of characteristic $p$, a $1$-unit $u$ (that is, $\nu(u - 1) > 0$) has an $n$-th root for each $n$ prime to $p$, because $X^n - u$ has a simple root modulo the maximal ideal.
- (St5) Chains in $p$-groups. If $S$ is a subgroup of a finite $p$-group $Q$, there is a chain $S = S_n \subset S_{n-1} \subset \dots \subset S_0 = Q$ with $S_{i+1}$ normal of index $p$ in $S_i$. Proof: if $S \ne Q$, then $S$ is a proper subgroup of its normalizer $N_Q(S)$. A subgroup of order $p$ of $N_Q(S)/S$ gives $S' \supset S$ with $[S' : S] = p$ and $S$ normal in $S'$. Repeat with $S'$.
- (St6) The fundamental inequality $\sum_ie_if_i \le [L' : L]$ for a finite extension $L' | L$, and $ef \le [L' : L]$ in the henselian case.

### Step 2: the chain

From here to the end of Section 4.6 the hypotheses of Theorem 4.1.2 hold. So $m \ge 2$, $t$ is transcendental over $K^h$, $K^h(t) | K^h$ is immediate, $\lambda = \mathrm{dist}(t, K^h) = \mathrm{dist}(t, K) < \infty$ (Lemma 4.5.1), and $F$ is a finite separable immediate extension of $k(x, t)$. The hypotheses on $t$ depend only on $(k(x, t), \nu)$, as Section 4.1 explains after Theorem 4.1.2. So the distance $\lambda$ in Theorem 4.1.2 (over $K^h$) and the distance in Theorem 4.4.4 (over $K$) are the same number.

**Proposition 4.5.14 (the chain).** In the setting of Theorem 4.1.2:

1. $F^h | N$ is finite, separable and immediate, $\Gamma_F = \Gamma$, and the residue field of $F$ is $k$.
2. There is $n_0 \ge 1$ prime to $p$ such that, with $y$ and $K'$ as in the setting, $F^h(y)$ is the top of a tower $N(y) = L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = F^h(y)$ of defect steps $L_{i+1} = L_i(\theta_i)$, $\wp(\theta_i) = g_i \in L_i$.
3. $t$ is a coordinate of $L_0$ over $K'$, and $\mathrm{dist}(t, K') = \lambda$.
4. $F^h(y) = K'(W_n)^h$ for a coordinate $W_n$ of $F^h(y)$ over $K'$.

Status: a result of this project with cited input (Proposition 4.5.12, and through it Theorem 4.4.4; the standard facts (St2) to (St4) and (St6)). The fact (St1) is Lemma 4.5.16. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (a) $N = h_\Omega(k(x, t)) \subseteq F^h$, and $N = K^h(t)^h$, because it contains $h_\Omega(k(x)) = K^h$ and $t$. The field $F \cdot N$ is finite over $N$, so it is henselian (fact (b)). It contains $F$, so it contains $F^h$. So $F^h = F \cdot N$. This field is finite over $N$, and separable, because $F$ is generated by elements that are separable over $k(x, t)$. The extensions $F | k(x, t)$ and $k(x, t) | k(x)$ are immediate (Section 4.1, after Theorem 4.1.2), and the henselizations are immediate. So $\Gamma_{F^h} = \Gamma_F = \Gamma$, the residue fields are $k$, and $F^h | N$ is immediate. This is part 1.

(b) Let $M_1 \subseteq \Omega$ be the Galois closure of $F^h$ over $N$. It exists because $F^h | N$ is separable. Let $G_1 = \mathrm{Gal}(M_1 | N)$. By (St1) (Lemma 4.5.16) the $p$-Sylow subgroup $P$ of $G_1$ is normal, and $G_1/P$ is abelian of an order $n_0$ prime to $p$. Let $E_1 = M_1^P$. Then $E_1 | N$ is Galois and abelian of exponent dividing $n_0$.

(c) $E_1 \subseteq N(y)$. By (St2), $E_1 = N(b_1^{1/n_0}, \dots, b_s^{1/n_0})$ with $b_j \in N^\times$. Let $b \in N^\times$. $N | k(x)$ is immediate, so there are $e \in \mathbb{Z}^m$ with $\nu(x^e) = \nu(b)$ and $c_0 \in k^\times$ with $\nu(b/(c_0x^e) - 1) > 0$. The $1$-unit $u = b/(c_0x^e)$ has an $n_0$-th root $v \in N$ (St4). Also $c_0 = c_1^{n_0}$ with $c_1 \in k$, and $x^e = (y^e)^{n_0}$. So each $n_0$-th root of $b$ is $\zeta c_1y^ev$ with $\zeta \in \mu_{n_0} \subset k$, and it lies in $N(y)$. If $n_0 = 1$, then $y = x$, $K' = K^h$ and $E_1 = N$.

(d) $L_0 = N(y)$ is $K'(t)^h$. The field $K'(t)^h$ is henselian and contains $k(x, t)$ and $y$, so it contains $N$ and $N(y)$. The field $N(y)$ is henselian (fact (b)) and contains $K' = K^h(y)$ (Lemma 4.5.4) and $t$, so it contains $K'(t)^h$. So $L_0 = K'(t)^h$. The element $t$ is transcendental over $K'$, because $K' | K^h$ is algebraic. Lemma 4.5.4 for $B_1 = N$ and for $B_1 = K^h$ gives the value group $\Gamma'$ and the residue field $k$ for $N(y)$ and for $K'$. So $L_0 | K'$ is immediate. Lemma 4.5.5, part 2, for $B_1 = N$ and $u = t$ gives $\mathrm{dist}(t, K') = \mathrm{dist}(t, K^h) = \lambda < \infty$. This is part 3.

(e) The $p$-part. $M_1(y) | N(y)$ is Galois. Let $Q_0 = \mathrm{Gal}(M_1(y) | N(y))$. Restriction to $M_1$ is injective, because $M_1(y)$ is generated by $M_1$ over $N(y)$. Its image fixes $M_1 \cap N(y) \supseteq E_1$, so it lies in $\mathrm{Gal}(M_1 | E_1) = P$. So $Q_0$ is a $p$-group. Let $S = \mathrm{Gal}(M_1(y) | F^h(y)) \subseteq Q_0$. (St5) gives a chain $S = S_n \subset \dots \subset S_0 = Q_0$ with $S_{i+1}$ normal of index $p$ in $S_i$. Let $L_i$ be the fixed field of $S_i$. Then $L_0 = N(y)$, $L_n = F^h(y)$, and $L_{i+1} | L_i$ is Galois of degree $p$, so cyclic, and (St3) gives $\theta_i$ with $L_{i+1} = L_i(\theta_i)$ and $\wp(\theta_i) = g_i \in L_i$. Lemma 4.5.4 for $B_1 = F^h$ gives the value group $\Gamma'$ and the residue field $k$ for $F^h(y)$, and $L_0$ has the same ones. So each $L_{i+1} | L_i$ is immediate, and it is a defect step. This is part 2. The case $n = 0$ is possible.

(f) Induction. Put $W_0 = t$. It is a coordinate of $L_0$ over $K'$ by (d). If $W_i$ is a coordinate of $L_i$ over $K'$, then Proposition 4.5.12, with $B = K'$, $z = y$, $L = L_i$, $W = W_i$ and the step $L_i(\theta_i) | L_i$, gives a coordinate $W_{i+1} = \theta_i - c_i$ of $L_{i+1}$ over $K'$. Here $K'$ is a henselian monomial base, because $\nu(y_1), \dots, \nu(y_m)$ are linearly independent over $\mathbb{Q}$. This is part 4. $\square$

**Remark 4.5.15 (separability and the change of base).** The separability of $F | k(x, t)$ is used twice. First, in (a) and (b): $F^h | N$ is separable, so it has a Galois closure, and Galois theory gives the tame part $E_1$ and the $p$-group $Q_0$. Second, in (e): the steps of the chain are Galois of degree $p$, so they are Artin-Schreier steps, and these are the only steps that Theorem 4.4.4 treats. If $F | k(x, t)$ had a purely inseparable part, the chain would contain steps $L(b^{1/p}) | L$. Neither Theorem 4.4.4 nor this chapter treats them (Remark 4.6.8). The Kummer step (c) is separable in any case, because $p \nmid n_0$. The change of base from $K^h$ to $K'$ has this reason: the steps $L_{i+1} | L_i$ are Artin-Schreier steps over fields that contain $K'$, and not over $K^h(t)^h$. Proposition 4.5.12 needs a henselian monomial base, and $K' = k(y)^h$ is one. Section 4.6 goes back from $K'$ to $K^h$.

### The ramification character

The next lemma proves (St1) in the form that Proposition 4.5.14 uses. It needs only fact (b) and Cauchy's theorem on finite groups.

**Lemma 4.5.16 (the ramification character).** Let $N_0 \subseteq \Omega$ be a henselian field that contains $k$, with the residue field $k$ and the value group $\Gamma_0$. Let $M_1 \subseteq \Omega$ be a finite Galois extension of $N_0$ with the group $G_1$ and the value group $\Gamma_1$.

1. Each $\sigma \in G_1$ keeps $\nu$, and the residue field of $M_1$ is $k$. For each $z \in M_1$ with $\nu(z) \ge 0$ we have $\nu(\sigma(z) - z) > 0$. So the inertia group of $M_1 | N_0$ is $G_1$.
2. For $\sigma \in G_1$ and $z \in M_1^\times$ let $\chi_\sigma(\nu(z) + \Gamma_0)$ be the residue of $\sigma(z)/z$. This is a well defined homomorphism $\chi_\sigma : \Gamma_1/\Gamma_0 \to k^\times$, and $\chi_{\sigma\tau} = \chi_\sigma\chi_\tau$.
3. Let $P$ be the kernel of $\sigma \mapsto \chi_\sigma$. Then $P = \{\sigma \in G_1 : \nu(\sigma(z) - z) > \nu(z) \text{ for each } z \in M_1^\times\}$, $P$ is the unique $p$-Sylow subgroup of $G_1$, it is normal, and $G_1/P$ is abelian of order prime to $p$. It embeds into $\mathrm{Hom}(\Gamma_1/\Gamma_0, k^\times)$.

So (St1) holds for $N_0 = N$, with the ramification group $P$.

Status: known (ramification theory of henselian fields). We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) Let $\sigma \in G_1$. The map $\nu \circ \sigma$ is a valuation of $M_1$ that extends $\nu$ on $N_0$. The field $N_0$ is henselian, so this extension is unique (fact (b)), and $\nu(\sigma(z)) = \nu(z)$ for each $z \in M_1$. The residue field of $M_1$ is algebraic over $k$, and $k$ is algebraically closed, so it is $k$. Let $\nu(z) \ge 0$. Then $z = c + \varepsilon$ with $c \in k$ and $\nu(\varepsilon) > 0$. The map $\sigma$ fixes $c$, so $\sigma(z) - z = \sigma(\varepsilon) - \varepsilon$, and its value is at least $\nu(\varepsilon) > 0$.

(2) Let $z \in M_1^\times$. By (1), $\nu(\sigma(z)/z) = 0$, so its residue is in $k^\times$. Let $z' \in M_1^\times$ with $\nu(z') - \nu(z) \in \Gamma_0$. Take $b \in N_0$ with $\nu(b) = \nu(z') - \nu(z)$, and put $u = z'/(zb)$. Then $\nu(u) = 0$, so $u = c(1 + \varepsilon)$ with $c \in k^\times$ and $\nu(\varepsilon) > 0$. The map $\sigma$ fixes $b$ and $c$, so $\sigma(z')/z' = (\sigma(z)/z)(1 + \sigma(\varepsilon))/(1 + \varepsilon)$. By (1), $\nu(\sigma(\varepsilon)) = \nu(\varepsilon) > 0$, so the last factor has the residue $1$. So $\chi_\sigma$ is well defined. The identity $\sigma(zz')/(zz') = (\sigma(z)/z)(\sigma(z')/z')$ shows that $\chi_\sigma$ is a homomorphism. For $\sigma, \tau \in G_1$, $\sigma\tau(z)/z = (\sigma(\tau(z))/\tau(z))(\tau(z)/z)$. By (1), $\nu(\tau(z)) = \nu(z)$, so the residue of the first factor is $\chi_\sigma(\nu(z) + \Gamma_0)$. So $\chi_{\sigma\tau} = \chi_\sigma\chi_\tau$.

(3) By (2), $\sigma \mapsto \chi_\sigma$ is a homomorphism of $G_1$ into the abelian group $\mathrm{Hom}(\Gamma_1/\Gamma_0, k^\times)$. So $P$ is normal, and $G_1/P$ embeds into this group. The residue of $\sigma(z)/z$ is $1$ exactly when $\nu(\sigma(z)/z - 1) > 0$, that is when $\nu(\sigma(z) - z) > \nu(z)$. This gives the description of $P$. Let $\chi$ be an element of $\mathrm{Hom}(\Gamma_1/\Gamma_0, k^\times)$ with $\chi^p = 1$. Each value $\zeta$ of $\chi$ has $(\zeta - 1)^p = \zeta^p - 1 = 0$, so $\zeta = 1$ and $\chi = 1$. So the finite abelian group $G_1/P$ has no element of order $p$, and by Cauchy's theorem its order is prime to $p$. Now let $\ell \ne p$ be a prime, and assume that $\ell$ divides $|P|$. By Cauchy's theorem there is $\sigma \in P$ of order $\ell$. Let $M_\sigma$ be the fixed field of $\sigma$. Then $\sigma$ is an $M_\sigma$-linear map of $M_1$ with $\sigma^\ell = 1$. The polynomial $X^\ell - 1$ has $\ell$ distinct roots in $k \subseteq M_\sigma$, because $\ell \ne p$. So $\sigma$ is diagonalizable over $M_\sigma$, and its eigenvalues are in $\mu_\ell$. Since $\sigma \ne 1$, there are $\zeta \in \mu_\ell$ with $\zeta \ne 1$ and $z \in M_1^\times$ with $\sigma(z) = \zeta z$. Then $\chi_\sigma(\nu(z) + \Gamma_0) = \zeta \ne 1$, so $\sigma \notin P$. This is a contradiction. So $|P|$ is a power of $p$. Since $[G_1 : P]$ is prime to $p$, $P$ is a $p$-Sylow subgroup. It is normal, so it is the only one. $\square$

**Remark 4.5.17 (why the chain is built over $N(y)$).** Let $S_1 = \mathrm{Gal}(M_1 | F^h)$ in step (b) of the proof of Proposition 4.5.14. One can ask for a chain of subgroups from $S_1$ up to $G_1$ with each step of index $p$. Such a chain need not exist. Take $p = 2$ and $G_1 = A_4$. Then $P = V_4$, the group $G_1/P$ is cyclic of order $3$, and $G_1$ satisfies Lemma 4.5.16. Let $S_1$ be a subgroup of order $3$. Then $[G_1 : S_1] = 4$, and a chain with steps of index $2$ needs a subgroup of order $6$. The group $A_4$ has no subgroup of order $6$. So $M_1^{S_1} | N$ has no intermediate field of degree $2$ over $N$. We do not know whether $A_4$ occurs as the group $G_1$ for some $F$ in Theorem 4.1.2, and the proof does not need to know. The proof of Proposition 4.5.14 first adjoins $y$. Then the group $Q_0$ of step (e) is a $p$-group, and (St5) gives the chain. In the example, $S_1 \cap P = 1$, so $F^hE_1 = M_1$, and $E_1 \subseteq N(y)$ by step (c). So $F^h(y) = M_1(y)$ and $S = 1$. The image of $Q_0$ in $G_1$ is a normal subgroup of $G_1$ inside $V_4$ with an abelian quotient, because $N(y) | N$ is abelian. So it is $V_4$, and the chain has two steps of degree $2$. In general $S_1P = G_1$. Indeed, Lemma 4.5.4 for $B_1 = N$ and for $B_1 = F^h$ gives $[N(y) : N] = [F^h(y) : F^h] = n_0^m$, so $[F^h : N] = [F^h(y) : N(y)] = p^n$ by Proposition 4.5.14. So the index of the subgroup $S_1P$ divides $[G_1 : S_1] = p^n$ and $[G_1 : P]$, which is prime to $p$.

### A second proof of the perturbation lemma

The next lemma has the conclusion of Lemma 4.5.9. Its proof does not use $m \ge 2$, Theorem 3.52.6 or Lemma 3.52.12. It uses a derivation, the separability of $B(W, W') | B(W')$, a root of a polynomial over $B(W')^h$ that we find by hand, and Krasner's lemma.

**Lemma 4.5.18 (perturbation without analytic bounds).** Let $B = k(z)^h$ be a henselian monomial base, let $W$ be a coordinate of $L$ over $B$ with $\delta = \mathrm{dist}(W, B)$, and let $W' \in L$ with $\nu(W' - W) > \delta$. Then $W'$ is a coordinate of $L$ over $B$, and $\mathrm{dist}(W', B) = \delta$.

Status: a result of this project, with cited input (Lemma 3.54.2, part 2; Lemma 3.52.1; Section 3.45, facts (a), (b) and (c)). We do not claim that it is new. The proof is new, and it is not yet in a journal. Reading status: its author checked it line by line. Then a second reader of the project, who did not write it, checked it line by line. The reader found no false step. The reader found two missing lines in part (iv): the inequalities at the point $a$, and the value of the constant coefficient $h_0$. These lines are in this text. An outside expert has not read the proof.

This statement is not in Lean.

*Proof.* (i) The distance and the transcendence. The distance is $\delta$ as in part (i) of the proof of Lemma 4.5.9. Take $(d_s)$ from Lemma 4.5.3. For each $s$, $\nu(W - d_s) < \delta < \nu(W' - W)$, so $\nu(W' - d_s) = \nu(W - d_s)$. So $W'$ is a limit of $(d_s)$ in the valued field extension $\Omega$ of $B$. The sequence is of transcendental type over $B$ (Lemma 4.5.3). So Lemma 3.54.2, part 2 (with $L = B$ and $y_1 = y_2 = W'$), says that $W'$ is transcendental over $B$. The field $L$ is henselian and contains $B(W')$, so $D_0 = B(W')^h \subseteq L$ (Lemma 3.52.1, part 1). The extension $L | B$ is immediate by hypothesis. It remains to show $L = D_0$.

(ii) A derivation. Let $E = B(W)$, and let $\partial$ be the derivation of $E$ over $B$ with $\partial W = 1$. It exists because $W$ is transcendental over $B$, and $\partial(P(W)) = P^{[1]}(W)$ for $P \in B[X]$. Let $P \in B[X]$ be nonconstant. Then $P(W) \notin B$, and Lemma 4.5.2 with $c = 0$ gives $\nu(P(W)) < \mathrm{dist}(P(W), B)$. Volume 9, Lemma 4.5.7, part 2, gives $\mathrm{dist}(P(W), B) \le \beta_1(P) + \delta$. So $\nu(P^{[1]}(W)) > \nu(P(W)) - \delta$. This also holds for a nonzero constant $P$, because then $P^{[1]} = 0$. Let $u = P(W)/Q(W) \in E^\times$ with $P, Q \in B[X]$. Then $\partial u = P^{[1]}(W)/Q(W) - u\,Q^{[1]}(W)/Q(W)$, and each of the two terms has a value larger than $\nu(u) - \delta$. So $\nu(\partial u) \ge \nu(u) - \delta$ for each $u \in E$. Since $\partial$ is additive, $\nu(\partial u - \partial u') \ge \nu(u - u') - \delta$. So $\partial$ maps Cauchy sequences to Cauchy sequences, and it extends by continuity to an additive map $\hat\partial$ of the completion $\hat E$ into itself, with $\nu(\hat\partial u) \ge \nu(u) - \delta$. The product rule holds on $\hat E$ by continuity, and $\hat\partial$ is $0$ on $B$. As in the proof of Lemma 4.5.1, fact (a) gives an embedding $j : L = E^h \to \hat E$ over $E$ that respects the valuations. Put $D = \hat\partial \circ j$. This is a derivation of $L$ into the $L$-module $\hat E$, with $D(W) = 1$ and $D(b) = 0$ for $b \in B$. Its kernel is a subfield of $L$ that contains $B$ and $L^p$. Last, $\nu(D(W') - 1) = \nu(\hat\partial(j(W' - W))) \ge \nu(W' - W) - \delta > 0$. So $D(W') \ne 0$.

(iii) Separability. Let $C = B(W, W') \subseteq L$. The element $W'$ lies in $L = E^h$, which is separable algebraic over $E$ (fact (a)). So $C | E$ is finite and separable. For a finite separable extension $C | E$ we have $C = E(\alpha)$ with $\alpha$ separable over $E$, and $\alpha$ is separable and purely inseparable over $E(\alpha^p)$, so $\alpha \in E(\alpha^p)$. So $C = E \cdot C^p$, the field generated by $E$ and $C^p$. Let $C_0$ be the field generated by $B$ and $C^p$. Then $C = C_0(W)$. By (ii), $D$ is $0$ on $C_0$ and $D(W) = 1$. So $W \notin C_0$. Since $W^p \in C_0$, $[C : C_0] = p$. Since $D(W') \ne 0$, $W' \notin C_0$, and $W'^p \in C_0$. So $C = C_0(W')$, and $C$ is generated by $E' = B(W')$ and $C^p$. The field $C$ has transcendence degree $1$ over $B$, and $W'$ is transcendental over $B$ by (i). So $W$ is algebraic over $E'$, and $C | E'$ is finite. Let $E_s$ be the separable closure of $E'$ in $C$. Then $C | E_s$ is purely inseparable and finite, so $C^{p^e} \subseteq E_s$ for some $e \ge 0$. From $C = E' \cdot C^p$ we get $C^p = E'^p \cdot C^{p^2}$, so $C = E' \cdot C^{p^2}$, and by induction $C = E' \cdot C^{p^e} \subseteq E_s$. So $C | E'$ is separable. In particular $W$ is separable over $D_0$.

(iv) A root over $D_0$. The conjugates of $W$ over $D_0$ in $\Omega$ are finitely many. Choose a real number $\Lambda > \delta$ with $\Lambda \ge \nu(W - W'')$ for each conjugate $W'' \ne W$. By Lemma 4.5.8 there is $P \in B[X]$ with $\nu(W' - P(W)) > \Lambda$. Let $Q = P - X$. Then $\nu(Q(W)) \ge \min(\nu(P(W) - W'), \nu(W' - W)) > \delta$. If $Q$ is not constant, Lemma 4.5.2 with $c = 0$ and Volume 9, Lemma 4.5.7, part 2, give $\beta_i(Q) + i\delta > \nu(Q(W)) > \delta$ for each $i \ge 1$. For $i = 1$ this says $\nu(P^{[1]}(W) - 1) > 0$, so $\beta_1(P) = 0$. For $i \ge 2$, $Q^{[i]} = P^{[i]}$, so $\beta_i(P) + (i - 1)\delta > 0$. If $Q$ is constant, then $P^{[1]} = 1$ and $P^{[i]} = 0$ for $i \ge 2$, and the same holds. Now choose $a \in B$ with $\gamma = \nu(W - a)$ so close to $\delta$ that Lemma 4.5.6 gives $\nu(P^{[i]}(a)) = \beta_i(P)$ for each $i \ge 1$ with $P^{[i]} \ne 0$, and that $\beta_i(P) + (i - 1)\gamma > 0$ for each $i \ge 2$ with $P^{[i]} \ne 0$. This is possible by Lemma 4.5.2, because there are finitely many conditions and $\gamma$ can be as close to $\delta$ as we want. Then $\gamma < \delta$. Since $L | B$ is immediate, $\gamma \in \Gamma_B$, so there is $b \in B$ with $\nu(b) = \gamma$. Put
$$H(Y) = \frac{P(a + bY) - W'}{b} = \sum_{i \ge 0}h_iY^i \in D_0[Y], \qquad h_0 = \frac{P(a) - W'}{b}, \quad h_i = P^{[i]}(a)b^{i-1} \ (i \ge 1).$$
Then $\nu(h_1) = 0$, and $\nu(h_i) = \beta_i(P) + (i - 1)\gamma > 0$ for $i \ge 2$ with $h_i \ne 0$. For the constant coefficient, the Taylor formula at $W$ gives $P(a) - P(W) = \sum_{i \ge 1}P^{[i]}(W)(a - W)^i$. The term $i = 1$ has the value $\beta_1(P) + \gamma = \gamma$, and a term $i \ge 2$ has the value $\gamma + (\beta_i(P) + (i - 1)\gamma) > \gamma$. So $\nu(P(a) - P(W)) = \gamma$. Since $\nu(P(W) - W') > \Lambda > \delta > \gamma$, we get $\nu(P(a) - W') = \gamma$ and $\nu(h_0) = 0$.

So $H$ has coefficients of value at least $0$, its residue is $\bar H = \bar h_0 + \bar h_1Y$ with $\bar h_0 \ne 0 \ne \bar h_1$, and $H$ is not constant. Write $H = h_d\prod_{i=1}^d(Y - Y_i)$ in $\Omega[Y]$, with $d = \deg H$. Let $I$ be the set of the indices $i$ with $\nu(Y_i) \ge 0$. For $i \notin I$ write $Y - Y_i = -Y_i(1 - Y/Y_i)$. Then
$$H = u\prod_{i \notin I}(1 - Y/Y_i)\prod_{i \in I}(Y - Y_i), \qquad u = h_d\prod_{i \notin I}(-Y_i).$$
For a polynomial put $|\sum_jc_jY^j| = \min_j\nu(c_j)$. By the Gauss lemma for valuations, this is additive under products. Each factor of the two products has $|\cdot| = 0$, and $|H| = 0$. So $\nu(u) = 0$. We reduce modulo the maximal ideal. Each factor $1 - Y/Y_i$ has the residue $1$. So $\bar H = \bar u\prod_{i \in I}(Y - \bar Y_i)$. This has the degree $1$, so $I$ has exactly one element. Call the root $Y_1$. So $Y_1$ is the only root of $H$ with a value at least $0$, and it is a simple root of $H$. Let $\tau$ be a field embedding of $D_0(Y_1)$ into $\Omega$ over $D_0$. Then $\tau(Y_1)$ is a root of $H$. The field $D_0$ is henselian, so $\nu \circ \tau = \nu$ on $D_0(Y_1)$ (fact (b)), and $\nu(\tau(Y_1)) = \nu(Y_1) \ge 0$. So $\tau(Y_1) = Y_1$. So $Y_1$ is purely inseparable over $D_0$. It is a simple root of $H \in D_0[Y]$, so it is separable over $D_0$. So $Y_1 \in D_0$. Put $W_1 = a + bY_1 \in D_0$. Then $P(W_1) = W'$.

We compute $\nu(W - W_1)$. Put $Y_W = (W - a)/b$, so $\nu(Y_W) = 0$ and $H(Y_W) = (P(W) - W')/b$. For $i \notin I$, $\nu(Y_W/Y_i) > 0$, so $\nu(1 - Y_W/Y_i) = 0$. So $\nu(Y_W - Y_1) = \nu(H(Y_W)) = \nu(P(W) - W') - \gamma$. Since $W - W_1 = b(Y_W - Y_1)$, we get $\nu(W - W_1) = \nu(P(W) - W') > \Lambda$.

(v) The end. The element $W$ is separable over the henselian field $D_0$ by (iii), and $W_1 \in D_0$ has $\nu(W - W_1) > \Lambda \ge \nu(W - W'')$ for each conjugate $W'' \ne W$ of $W$ over $D_0$. Krasner's lemma (fact (c)) gives $D_0(W) \subseteq D_0(W_1) = D_0$. So $W \in D_0$. The field $D_0$ is henselian and contains $B(W)$, so it contains $B(W)^h = L$ (Lemma 3.52.1, part 1). So $L = D_0 = B(W')^h$. With (i), $W'$ is a coordinate of $L$ over $B$. $\square$

Lemma 4.5.18 and Lemma 4.5.9 have the same conclusion. Lemma 4.5.18 has no hypothesis on $m$, but for $m = 1$ it is empty, because there is no coordinate (Remark 4.6.7). So it can replace Lemma 4.5.9 in each use, and the uses of Lemma 4.5.9 then no longer depend on Theorem 3.52.6 and Lemma 3.52.12. This text keeps both proofs.

### What this section does not prove

- Local uniformization in characteristic $p$ in dimension 4 or more is open in general. This section does not prove it.
- The chapter treats one class of valuations: rank one, residue field $k$, and a value group $\mathbb{Z}^{n-1}$ of rational rank $n - 1$, where $n$ is the transcendence degree.
- Local uniformization does not give resolution of singularities (Section 2.9). This section proves nothing on resolution.
- This section does not prove Theorem 4.4.4. It quotes it from Section 4.4. It does not prove the standard facts (St2) to (St4) and (St6).
- It does not treat purely inseparable steps, value groups that are not finitely generated, valuations of rank two or more, or residue fields other than $k$.

### Status

- Lemmas 4.5.1, 4.5.4, 4.5.5 and 4.5.8 are elementary. Lemma 4.5.2 is known (Volume 5, Lemma 4.5.7), Lemma 4.5.6 is known in substance (Volume 5, Lemma 4.5.9), and Lemma 4.5.16 is known (ramification theory). We give the proofs.
- Lemmas 4.5.3, 4.5.7, 4.5.9, 4.5.10, 4.5.11 and 4.5.18 and Propositions 4.5.12 and 4.5.14 are results of this project. We do not claim that the lemmas are new. The proofs are new, and they are not yet in a journal.
- Reading status: each step of the proof was read line by line by two readers of the project who did not write it; they found no false step; they found missing lines, and these lines are in this text; the text as one whole then had a new line by line check by two readers of the project, each on one half of the chapter; they found no false step; they found hypotheses that did not agree with their use, missing lines and one statement with too little credit to Kuhlmann and Vlahu, and these repairs are in this text; an outside expert has not read the proof; it is not in a journal. Until an outside reading, the reader must treat Theorem 4.1.1 as a claim with a written proof and not as an accepted theorem.
- The chapter ends, in the case of a finite distance, with Theorem 3.47.2, part 3, for a field $E' = k(x', t')$ in case (b) at level 0, with a bounded plateau when $V \in F$ (Section 4.6). This case is not covered by [KK09, Theorem 1.5]. Theorem 3.58.7 gives a second proof of the property M in this case (Remark 3.58.10), and [KK09, Lemma 3.9] treats the step in another language. So the first route of Section 4.6 depends on Theorem 3.47.2, and through it on Sections 3.45 and 3.46. These sections had one line by line check inside the project, with no gap found, and no outside reading. The second route (Theorem 4.6.15 and Proposition 4.6.16) does not use Theorem 3.47.2 (Remark 4.6.17).
- The proofs of Theorem 3.52.6 and Lemma 3.52.12, used in Lemma 4.5.9, were read line by line in the project, with no fault found.
- Lemmas 4.5.16 and 4.5.18 and Remark 4.5.17 were added after the checks above. Their author checked them line by line. Lemma 4.5.18 then had a line by line check by a second reader of the project, who did not write it. The repairs from this check are in this text. Lemma 4.5.16 and Remark 4.5.17 have not had a second reader yet. The step of Lemma 4.5.18 that needs the most care is part (iv): the value of the constant coefficient $h_0$, and the root $Y_1$ of a polynomial that need not be monic.
- The second proofs of Lemmas 4.5.3 and 4.5.6, with Proposition 4.2.41, were added after the checks above. Their author checked them line by line. No second reader has checked them yet.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The embedding into a field of Hahn series in Proposition 4.5.12 is the method of Section 3.54. The idea that one defect step can be written again over the same base with a new generator, and the question of henselian rationality behind it, are due to F.-V. Kuhlmann. Lemma 4.5.10 and Lemma 4.5.11 are standard arguments with Krasner's lemma and with Taylor expansions at a limit of a sequence of transcendental type. Lemma 4.5.16 is the usual proof of (St1) through the ramification character. Lemma 4.5.18 uses the same tools as Lemma 4.5.10, together with a derivation that is continuous for $\nu$.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, in Lemma 4.5.3 of this section, through Volume 5, Corollary 4.5.6. The second proofs of Lemmas 4.5.3 and 4.5.6, with Proposition 4.2.41, do not use it. The uniqueness of the extension generated by a limit of transcendental type (his Theorem 2) is used in the form of Lemma 3.54.2, parts 2 and 3, where the handbook gives a proof.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, in Lemma 4.5.3 of this section, through Volume 5, Corollary 4.5.6 (the henselization of a monomial field is defectless and algebraically maximal). The second proofs of Lemmas 4.5.3 and 4.5.6 use it through Lemma 4.2.40, in Proposition 4.2.41.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations and Krasner's lemma (facts (a), (b) and (c) of Section 3.45). The standard facts (St1) to (St6) are in the textbooks of valuation theory, for example Endler, Valuation Theory, and Engler and Prestel, Valued Fields; the section numbers there were not compared.
