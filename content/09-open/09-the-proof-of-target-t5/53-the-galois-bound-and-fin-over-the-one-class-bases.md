---
title: "The Galois bound and FIN over the one-class bases"
nodes: []
sources: [Ax70, EP, Kap42, Kuh10b, Kuh10c]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Galois bound and FIN over the one-class bases

Section 9.44 found a separable defect over every one-class base. For the members of regime (A) of Theorem 9.44.6 the field $A(B) = B^{ac} \cap F^h$ contains $h(B)(\theta)$, so $[A(B) : h(B)] \ge p$ (Remark 9.44.10). That remark asks for a bound on this degree, since FIN at $B$ cannot come from the separable algebraic maximality of $h(B)$. Section 9.44 also left open whether data with $\tau = 2$ and a center $\mu\theta$ exist (Corollary 9.44.9), and what the corrected form of Question 9.34.13 means.

This section gives three answers. First, a Galois argument bounds $A(K)$ by any intermediate field $L'$ that is as close to $z$ as all of $K^{ac}$ (Theorem 9.53.2). It uses neither [Ax70] nor [Kuh10c]. For the members of Theorem 9.44.6 it gives $A(B) = h(B)(\theta)$ exactly. Second, FIN at $B$ for all data over a base $B$ is a property of $h(B)$ alone: it holds if and only if $h(B)$ has no infinite immediate separable algebraic extension (Theorem 9.53.5). Over the one-class bases this follows from a defect property of the single field $E = h(B)(Z)$, and then $[A(B) : h(B)] \le p$ (Corollary 9.53.7). Third, under a hypothesis of generic coefficients, data with $\tau(F^\sharp) = 2$ and a center $\mu\theta$ exist (Theorem 9.53.18). They have property M, so they are not in (O2) (Theorem 9.53.19).

The section also proves that the property asked for in Question 9.34.13 is the algebraic maximality of $E$ (Proposition 9.53.22), and it studies the Artin-Schreier roots of Theorem 9.44.2 over $E$. For E2 and E8 every root $\theta^{(t)}$ with $t = cu^\gamma$ becomes ramified over $E$ (Proposition 9.53.8). As a side result, the density of $U^{sep}$ in $U^{ac}$ has an elementary proof, so Lemma 9.17.8, part 2, and the results of Section 9.17 that use it no longer depend on [Ax70].

The section has five parts. Part A proves the Galois bound. Part B makes FIN a property of the base and moves it to $E$. Part C studies the Artin-Schreier roots over $E$ and the purely inseparable extensions of $E$. Part D builds the data with $\tau = 2$. Part E describes the property of Question 9.34.13. The section refers to earlier sections only by number.

### Setting

We use the Setting of Section 9.44. The field $k$ is algebraically closed of characteristic $p$. The group $\Gamma \subseteq \mathbb{R}$ is free of rank $r \ge 2$, with a basis $g_1, \dots, g_r$ of positive elements. We put $K_0 = k(u^{g_1}, \dots, u^{g_r})$, $H = k((u^\Gamma))$ and $\mathbb{M} = k((u^{\mathbb{Q}\Gamma}))$, with the valuation $\nu$ given by the least exponent. The field $\mathbb{M}$ is algebraically closed [Kap42] and complete, and its residue field is $k$. A *monomial* of $K_0$ is an element $u^\gamma$ with $\gamma \in \Gamma$. We write $\varphi(X) = X^p - X$. Distances, $\hat F$ and $h(F)$ are as in Section 9.44. For a subfield $F \subseteq \mathbb{M}$ we write $F^{ac}$ and $F^{sep}$ for the algebraic closure and the separable closure of $F$ in $\mathbb{M}$.

The one-class settings (S1), (S2) and (S3), the series $Y = \sum_nc_nu^{e_n}$, the element $Z = \sum_n\zeta_nu^{f_n}$ with $\zeta_n = c_n^{1/p}$ (with $n > n_0$ in (S3)), and the relation (44.1) are those of Section 9.44. The exponents $f_n$ increase strictly to $D = \operatorname{dist}(Z, L)$, which is $g/p$ in (S1), $0$ in (S2) and $\lambda'$ in (S3) (Corollary 9.44.3). In (S1), $f_n = (g - \delta_n)/p$, where the $\delta_n > 0$ decrease to $0$. We put
$$B = K_0(Y), \qquad L = h(B), \qquad E = L(Z).$$
The field $E$ is henselian, since it is algebraic over $L$. It lies in $H$, and $E = h(K_0(Z))$: it is henselian, it contains $K_0(Z)$ because $Y = (Z^p - a_1)/a_0$, and it lies in $h(K_0(Z))$. Since $D$ is not attained, $E/L$ is immediate of degree $p$ (Lemma 9.33.20). So $\nu(E^\times) = \nu(L^\times) = \Gamma$.

The general frame of Part A. Let $K$ be a field with $K_0 \subseteq K \subseteq \mathbb{M}$, and let $z \in \mathbb{M}$ be transcendental over $K$. Put $F^\sharp = K(z)$, let $F^h$ be its henselization in $\mathbb{M}$, and put
$$L = h(K) \subseteq F^h, \qquad A(K) = K^{ac} \cap F^h, \qquad \Lambda^{ac} = \operatorname{dist}(z, K^{ac}).$$
FIN at $K$ means $[A(K) : L] < \infty$. For a generalized Hahn datum $(Y, z)$ (Definition 9.37.1) we take $K = B$. Then $L$ is the field $L$ above, $F^\sharp$ is the sharp field of the datum, and $A(B)$ is the field of Section 9.44. For data of T5-R we take $K = U$ and $t_1$ in the role of $z$, as in Sections 9.16 and 9.17.

Ramification and defect. All subfields of $\mathbb{M}$ that contain $k$ have the residue field $k$. For a finite extension $L_2/L_1$ of subfields of $\mathbb{M}$ that contain $K_0$ we put
$$e(L_2/L_1) = [\nu(L_2^\times) : \nu(L_1^\times)], \qquad d(L_2/L_1) = \frac{[L_2 : L_1]}{e(L_2/L_1)}.$$
The number $e$ is the *ramification index* and $d$ is the *defect*. The fundamental inequality gives $e(L_2/L_1) \le [L_2 : L_1]$, so $d \ge 1$. Degrees and indices of groups are multiplicative in towers, so $e$ and $d$ are multiplicative in towers. The extension is *immediate* if and only if $e = 1$, that is $d = [L_2 : L_1]$. It is *ramified* if $e > 1$, and *defectless* if $d = 1$. If $L_1$ is henselian, then $d$ is a power of $p$ by the theorem of Ostrowski, but we do not need this. If $L_2 = L_1(\eta)$ with $\eta^p \in L_1$ and $[L_2 : L_1] = p$, then $e(L_2/L_1)$ is $1$ or $p$. Indeed, every $y = \sum_ia_i\eta^i \in L_2$ has $y^p = \sum_ia_i^p\eta^{ip} \in L_1$, so the quotient $\nu(L_2^\times)/\nu(L_1^\times)$ is killed by $p$, and its order is at most $p$.

Maximality. A henselian field $N \subseteq \mathbb{M}$ is *algebraically maximal* if it has no proper immediate algebraic extension, and *separable-algebraically maximal* if it has no proper immediate separable algebraic extension, as in Section 9.48. It is *separably defectless* if $d(N'/N) = 1$ for every finite separable extension $N'/N$ inside $\mathbb{M}$. Every algebraic extension of $N$ embeds into $\mathbb{M}$ over $N$, since $\mathbb{M}$ is algebraically closed, and by (U) below the embedding preserves the valuation. So it suffices to consider extensions inside $\mathbb{M}$.

The property P. Over a one-class base, the corrected form of Question 9.34.13 (What stays open, item 1, of Section 9.44) asks for the following property.

- (P) Every proper immediate algebraic extension $L' \subseteq \mathbb{M}$ of $L$ becomes trivial or ramified over $E$.

Here *trivial* means $L'E = E$, that is $L' \subseteq E$, and *ramified* means that $L'E/E$ is not immediate. The *separable part* of P is the same property for the separable extensions $L'$ only.

We use these standard facts.

- (U) A henselian valuation has a unique extension to an algebraic closure. So if $N \subseteq \mathbb{M}$ is henselian, every automorphism of $N^{ac}$ over $N$ preserves $\nu$.
- (C) The extensions of a valuation to a normal algebraic extension are conjugate under its automorphism group [EP, Theorem 3.2.15].
- (D) The henselization $F^h$ is the fixed field, in the separable closure of $F^\sharp$ in $\mathbb{M}$, of the decomposition group $\{g : \nu \circ g = \nu\}$ [EP, Section 5.2].
- (PE) Let $a$ and $s$ be separable algebraic over an infinite field $N$. Then $N(a + \pi s) = N(a, s)$ for all $\pi \in N$ outside a finite set, namely the values $(a' - a)/(s - s')$ for conjugates $a'$ of $a$ and $s' \ne s$ of $s$.
- (PI) Let $E_1/L_1$ be a finite purely inseparable extension with $E_1^p \subseteq L_1$. Then $L' \mapsto L'E_1$ and $E' \mapsto E' \cap L_1^{sep}$ are inverse bijections between the finite separable extensions of $L_1$ and of $E_1$ inside $\mathbb{M}$. They preserve degrees, and for a Galois extension $L'/L_1$ the restriction $\operatorname{Gal}(L'E_1/E_1) \to \operatorname{Gal}(L'/L_1)$ is an isomorphism. For the key step, let $y \in E'$ with $E'/E_1$ finite separable. Then $y^p$ is separable over $E_1^p \subseteq L_1$, so $y^p \in E' \cap L_1^{sep}$, and $y$ is purely inseparable and separable over $(E' \cap L_1^{sep})E_1$. So $E' = (E' \cap L_1^{sep})E_1$. Separable and purely inseparable extensions are linearly disjoint, which gives the degrees.
- (F) If $L_1/B_1$ is separable algebraic, then $L_1 = B_1L_1^p$. Indeed, each $a \in L_1$ is separable over $B_1(a^p)$ and purely inseparable over it, so $a \in B_1(a^p)$. If $L_2/L_1$ is finite, then $[L_2^{1/p} : L_2] = [L_1^{1/p} : L_1]$. Indeed, the Frobenius map gives $[L_2^{1/p} : L_1^{1/p}] = [L_2 : L_1]$, and we compute $[L_2^{1/p} : L_1]$ along the two towers through $L_2$ and through $L_1^{1/p}$.

We use these results of other sections by number.

- Definition 3.58.2.
- Lemma 9.2.2, Lemma 9.5.27 (Krasner's lemma over a henselian field) and Lemma 9.6.1.
- Definition 9.8.1, Lemma 9.8.2, Theorem 9.8.4, Lemma 9.8.5 and Question 9.8.24.
- Lemma 9.9.1 and Example 9.9.11.
- Proposition 9.16.15 and Corollary 9.16.16.
- Lemma 9.17.8, Proposition 9.17.9 and Theorem 9.17.15.
- Remark 9.19.1 and Corollary 9.19.6.
- Definition 9.25.3.
- Lemma 9.33.20, Example 9.33.38 and Proposition 9.33.40.
- Question 9.34.13.
- Definition 9.37.1, Theorem 9.37.5 and Exercise 3 of Section 9.37.
- Theorem 9.39.17.
- Theorem 9.44.2, Corollary 9.44.3, Examples 9.44.4 and 9.44.7, Theorems 9.44.6 and 9.44.8, Corollary 9.44.9 and Remark 9.44.10.
- Example 9.46.8.
- Propositions 9.48.1 and 9.48.4.

### Part A. The Galois bound

The field $A(K)$ consists of the elements of $F^h$ that are algebraic over $K$. An automorphism of $K^{ac}$ over $L$ that does not move the distances to $z$ extends to a decomposition element of $F^h$, so it fixes $A(K)$. The point is to find many such automorphisms. If some field $L'$ between $L$ and $K^{ac}$ comes as close to $z$ as all of $K^{ac}$, then every automorphism that fixes $L'$ keeps the distances. The first lemma supplies the strict inequality that makes this work.

**Lemma 9.53.1 (the distance to $K^{ac}$ is not attained).** Let $K_0 \subseteq K \subseteq \mathbb{M}$, and let $y \in \mathbb{M} \setminus K^{ac}$. Then $\operatorname{dist}(y, K^{ac})$ is not attained. If it is finite, then $\nu(y - c) < \operatorname{dist}(y, K^{ac})$ for every $c \in K^{ac}$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them. It is the residue argument of Lemma 9.17.8, part 1, with no hypothesis on a datum.

This statement is not in Lean.

*Proof.* If the distance is infinite, it is not attained, since $y \notin K^{ac}$. Let $\delta = \operatorname{dist}(y, K^{ac})$ be finite, and suppose that $\nu(y - c) = \delta$ for some $c \in K^{ac}$. The field $K_0^{ac} \subseteq K^{ac}$ contains $u^{\gamma/n}$ for $\gamma \in \Gamma$ and $n \ge 1$, so $\nu(K^{ac}) = \mathbb{Q}\Gamma = \nu(\mathbb{M}^\times)$. Choose $e \in K^{ac}$ with $\nu(e) = \delta$. Then $(y - c)/e$ has the value $0$, and its residue is some $\xi \in k^\times$. Since $k \subseteq K_0$, the element $c + \xi e$ lies in $K^{ac}$, and $\nu(y - c - \xi e) = \delta + \nu((y - c)/e - \xi) > \delta$. This contradicts the definition of $\delta$. $\square$

**Theorem 9.53.2 (the Galois bound).** In the frame of Part A, $A(K)$ is separable over $K$. Let $L'$ be a field with $L \subseteq L' \subseteq K^{ac}$ and $\operatorname{dist}(z, L') = \Lambda^{ac}$, where both sides may be infinite. Put $L'_s = L' \cap L^{sep}$. Then
$$A(K) \subseteq L'_s \subseteq L'.$$

Status: a result of this project from the round 32 research notes, checked by the referee report on them. The separability is Proposition 9.48.1, part 1. It uses neither [Ax70] nor [Kuh10c].

This statement is not in Lean.

*Proof.* Separability. Proposition 9.48.1, part 1, with $B = K$ and $\Omega = \mathbb{M}$, says that every element of $F^h$ that is algebraic over $K$ is separable over $K$. So $A(K) \subseteq K^{sep} = L^{sep}$, because $L/K$ is separable algebraic. The field $L'_s$ lies between $L$ and $L^{sep}$, so it is the fixed field of $\operatorname{Gal}(L^{sep}/L'_s)$. It suffices to show that every $\sigma \in \operatorname{Gal}(L^{sep}/L'_s)$ fixes $A(K)$ pointwise.

Step 1 ($\sigma$ on $L^{ac}$). The extension $L^{ac}/L^{sep}$ is purely inseparable, so $\sigma$ extends in a unique way to an automorphism of $L^{ac} = K^{ac}$, which we again call $\sigma$. By (U), $\nu \circ \sigma = \nu$ on $L^{ac}$, since $L$ is henselian. The automorphism $\sigma$ fixes $L'$. Indeed, for $a \in L'$ some power $a^{p^m}$ lies in $L^{sep} \cap L' = L'_s$, so $\sigma(a)^{p^m} = a^{p^m}$, and $\sigma(a) = a$.

Step 2 ($\sigma$ does not move the distances to $z$). We show that $\nu(z - \sigma c) = \nu(z - c)$ for every $c \in L^{ac}$. Put $\rho = \nu(z - c)$. It is finite, since $z$ is transcendental over $K$, and $\rho < \Lambda^{ac}$ by Lemma 9.53.1. Since $\operatorname{dist}(z, L') = \Lambda^{ac} > \rho$, there is $a \in L'$ with $\nu(z - a) > \rho$. Then $\nu(c - a) = \rho$, and $\nu(\sigma c - a) = \nu(\sigma(c - a)) = \rho$ by Step 1. Hence $\nu(z - \sigma c) = \nu((z - a) + (a - \sigma c)) = \rho$.

Step 3 (extension to $L^{ac}(z)$). The element $z$ is transcendental over $L^{ac}$, so $\sigma$ extends to an automorphism $\tilde\sigma$ of $L^{ac}(z)$ with $\tilde\sigma(z) = z$. We show that $\tilde\sigma$ preserves $\nu$. A nonzero polynomial over the algebraically closed field $L^{ac}$ factors as $f = a\prod_i(X - c_i)$, so
$$\nu(f(z)) = \nu(a) + \sum_i\nu(z - c_i) = \nu(\sigma a) + \sum_i\nu(z - \sigma c_i) = \nu((\sigma f)(z))$$
by Steps 1 and 2. Quotients follow. Since $\sigma$ fixes $L \supseteq K$, the map $\tilde\sigma$ fixes $K(z) = F^\sharp$.

Step 4 (a decomposition element). Let $\Omega$ be the algebraic closure of $L^{ac}(z)$ in $\mathbb{M}$. It contains $F^h$, which is algebraic over $F^\sharp$. Extend $\tilde\sigma$ to an automorphism $\hat\sigma$ of $\Omega$. Then $\nu \circ \hat\sigma$ and $\nu$ are two extensions to $\Omega$ of the restriction of $\nu$ to $L^{ac}(z)$, by Step 3. The extension $\Omega/L^{ac}(z)$ is normal, so (C) gives $\rho' \in \operatorname{Aut}(\Omega/L^{ac}(z))$ with $\nu \circ \hat\sigma = \nu \circ \rho'$. Put $g = \hat\sigma \circ \rho'^{-1}$. Then $\nu \circ g = \nu$, and $g = \tilde\sigma$ on $L^{ac}(z)$. So $g$ fixes $F^\sharp$ and preserves $\nu$, and it maps the separable closure of $F^\sharp$ in $\Omega$ onto itself. By (D), $g$ fixes $F^h$.

Step 5. Let $b \in A(K)$. Then $b \in L^{sep} \cap F^h$, so $\sigma(b) = g(b) = b$. $\square$

**Corollary 9.53.3 (criteria for FIN).** In the frame of Part A:

1. If $\operatorname{dist}(z, L') = \Lambda^{ac}$ for some finite extension $L'$ of $L$ inside $K^{ac}$, then FIN holds at $K$, and $[A(K) : L] \le [L' : L]$.
2. Let $L \subseteq L' \subseteq K^{ac}$. If $z$ has transcendental type over $L'$, or if $z$ lies in the completion of $L'$, then $\operatorname{dist}(z, L') = \Lambda^{ac}$.
3. Let FIN fail at $K$. Then for every finite extension $L'$ of $L$ inside $K^{ac}$, $\operatorname{dist}(z, L') < \Lambda^{ac}$, and $z$ is not in the completion of $L'$. If also $F^\sharp$ is immediate over $K_0$ and $L' \subseteq A(K)$, then $z$ has algebraic type over $L'$.
4. For the members $z = \mu\theta + x$ of Theorem 9.44.6, $A(B) = L(\theta)$. So $[A(B) : h(B)] = p$, and FIN holds at $B$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them, after a repair, which we apply: part 3 asks that $F^\sharp$ be immediate over $K_0$ for the claim on the algebraic type. This holds for generalized Hahn data and for data of T5-R.

This statement is not in Lean.

*Proof.* (1) This is Theorem 9.53.2 together with $[L'_s : L] \le [L' : L]$.

(2) If $\operatorname{dist}(z, L') = \infty$, for example if $z$ lies in the completion of $L'$, then $\operatorname{dist}(z, L') \ge \Lambda^{ac}$. Otherwise $\lambda = \operatorname{dist}(z, L')$ is finite and the type is transcendental. Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$, gives $\nu(z - c) < \lambda$ for every $c \in \mathbb{M}$ algebraic over $L'$, that is for every $c \in L'^{ac} = K^{ac}$. So $\Lambda^{ac} \le \lambda$. The reverse inequality holds because $L' \subseteq K^{ac}$.

(3) The first claim is the contrapositive of part 1. If $z$ lay in the completion of $L'$, then $\operatorname{dist}(z, L') = \infty \ge \Lambda^{ac}$, against the first claim. For the last claim, $F^h$ is immediate over $F^\sharp$, so it is immediate over $K_0$. The fields $L'$ and $L'(z)$ lie between $K_0$ and $F^h$, so $L'(z)/L'$ is immediate, and $z \notin L'$. By Lemma 9.2.2, part 1, $\nu(z - L')$ has no largest element. So the approximation type of $z$ over $L'$ is transcendental or algebraic (Definition 3.58.2). The distance $\operatorname{dist}(z, L')$ is smaller than $\Lambda^{ac}$, so by part 2 the type is not transcendental.

(4) Here $x$ lies in $\hat K_0$ (step (a) of the proof of Theorem 9.44.6), so $z - \mu\theta$ lies in the completion of $L(\theta)$. So $\operatorname{dist}(z, L(\theta)) = \infty = \Lambda^{ac}$, and Theorem 9.53.2 with $K = B$ and $L' = L(\theta)$ gives $A(B) \subseteq L(\theta)$. Conversely, $\theta \in A(B)$ by Theorem 9.44.6, part 3, and $[L(\theta) : L] = p$ by Theorem 9.44.2, part 4. $\square$

For the E2 member of Example 9.44.7, part 4 gives $A(B) = L(\theta)$ of degree $2$ over $h(B)$. This agrees with Example 9.46.8, which shows (C) and M for these members.

**Remark 9.53.4 (purity without [Kuh10c]).** Take data of T5-R, with $K = U$ and $t_1$ in the role of $z$. Then $F^\sharp = F$, $L = N(U)$, and $\Lambda^{ac} = \delta^{ac}$. Lemma 9.17.8, part 1, replaces Lemma 9.53.1 for the non-attainment of $\delta^{ac}$, and the proof of Theorem 9.53.2 goes through unchanged. Let $K'$ be a finite extension of $N(U)$ inside $U^{ac}$. If $t_1$ has transcendental type over $K'$, or lies in $\hat{K'}$, then Corollary 9.53.3, part 2, gives $\operatorname{dist}(t_1, K') = \delta^{ac}$, and Theorem 9.53.2 gives $[A(U) : N(U)] \le [K' : N(U)]$. This is Proposition 9.16.15 in the case $Y = t_1$. If also $K' \subseteq A(U)$, then $A(U) \subseteq K' \cap N(U)^{sep} = K'$, so $A(U) = K'$. This is Corollary 9.16.16, part 2. So these two statements hold without [Kuh10c, Lemma 3.7].

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

### Part B. FIN as a property of the base

The Galois bound shows that $A(B)$ is an immediate separable algebraic extension of $L = h(B)$. The next theorem shows that every such extension occurs, for a suitable datum. So FIN at $B$ for all data over $B$ depends only on $L$. We then move the question from $L$ to the single field $E = L(Z)$.

**Theorem 9.53.5 (FIN at $B$ for all data).** Let $B = K_0(Y)$ with $Y$ as in Definition 9.37.1, part 1, and $L = h(B)$. Then
$$\sup_{(Y, z)}[A(B) : h(B)] = \sup\{[L' : L] : L' \subseteq \mathbb{M} \text{ a finite immediate separable extension of } L\},$$
where the left supremum runs over all generalized Hahn data $(Y, z)$, and both sides are infinite if $L$ has an infinite immediate separable algebraic extension. FIN holds at $B$ for every generalized Hahn datum over $B$ if and only if $L$ has no infinite immediate separable algebraic extension. All data built in the proof have $\tau(F^\sharp) \le 1$, so they are not in (O2).

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The inequality $\le$ and the direction "if". By Theorem 9.53.2, $A(B)$ is a separable algebraic extension of $L$. It is immediate, since $L \subseteq A(B) \subseteq F^h$ and $F^h$ is immediate over $K_0$ for a generalized Hahn datum. If it is finite, it is one of the extensions on the right. If it is infinite, then $L$ has an infinite immediate separable algebraic extension, and both sides are infinite. If $L$ has no such extension, then $A(B)$ is finite for every datum.

The inequality $\ge$ and the direction "only if". Let $L = L_0 \subsetneq L_1 \subsetneq L_2 \subsetneq \cdots$ be a chain, finite or infinite, of finite immediate separable extensions of $L$ inside $\mathbb{M}$. An infinite immediate separable algebraic extension of $L$ embeds into $\mathbb{M}$ over $L$, the embedding preserves $\nu$ by (U), and the image contains such an infinite chain. So it suffices to build a datum over $B$ with $L_J \subseteq A(B)$ for every $J$ of the chain.

For a separable $a \in \mathbb{M}$ algebraic over $L$ put $\kappa(a) = \max\nu(a - a')$ over the conjugates $a' \ne a$ of $a$ over $L$, with $\kappa(a) = -\infty$ if $a \in L$. It is finite, since $a$ is separable. Choose $s_J \in L_J$ with $L_J = L_{J-1}(s_J)$, and fix a positive $\gamma_0 \in \Gamma$. We build $a_0 = 0$ and $a_J = a_{J-1} + \pi_Js_J$ with $\pi_J = u^{m_J\gamma_0}$ by induction on $J$, with these two properties.

- $L(a_J) = L_J$. By induction, $L(a_{J-1}) = L_{J-1}$, so $L(a_{J-1}, s_J) = L_J$. The elements $u^{m\gamma_0}$ are pairwise different, so by (PE) only finitely many $m_J$ fail.
- $\nu(\pi_Js_J) > \max(\kappa(a_{J-1}), \nu(\pi_{J-1}s_{J-1}), J, 0)$. This holds for all large $m_J$.

The values $\nu(\pi_Js_J)$ increase strictly to infinity, so $s = \sum_J\pi_Js_J$ exists in the complete field $\mathbb{M}$. It lies in the completion of $L_\infty = \bigcup_JL_J$. The field $K_0(Y, s)$ has finite transcendence degree over $k$. By the paragraph after Proposition 9.33.40, as used in Theorem 9.44.6, there is $x \in \hat K_0$ with $\nu(x) > 0$ that is transcendental over $K_0(Y, s)$. Let $x_N \in K_0$ be partial sums of $x$ with $\nu(x - x_N) \to \infty$. Put $z = x + s$.

The datum. We have $\nu(z) \ge \min(\nu(x), \nu(\pi_1s_1)) > 0$. If $z$ were algebraic over $B$, then $x = z - s$ would be algebraic over $K_0(Y, s)$. So $Y$ and $z$ are algebraically independent over $K_0$. Both $x$ and $s$ lie in the completion of $L_\infty$, which is immediate over $L_\infty$. The field $L_\infty$ is immediate over $L$, and $L$ is immediate over $K_0$. So $K_0(Y, z)$ is immediate over $K_0$, and $(Y, z)$ is a generalized Hahn datum.

The inclusion $L_J \subseteq A(B)$. Fix $J$. The tail $z - a_J = x + \sum_{j > J}\pi_js_j$, and the values of the summands $\pi_js_j$ increase strictly, so $\nu(\sum_{j > J}\pi_js_j) = \nu(\pi_{J+1}s_{J+1}) > \kappa(a_J)$. Choose $N$ with $\nu(x - x_N) > \kappa(a_J)$. Then $y = z - x_N$ lies in $F^\sharp \subseteq F^h$, and $\nu(y - a_J) > \kappa(a_J)$. Lemma 9.5.27, with $\Omega = \mathbb{M}$, the henselian field $F^h$, the subfield $L \subseteq F^h$, the minimal polynomial of $a_J$ over $L$ and this $y$, gives $a_J \in F^h$. Hence $L_J = L(a_J) \subseteq B^{ac} \cap F^h = A(B)$.

The invariant $\tau$. The element $s$ lies in the completion of $B^{ac}$, and $x \in \hat K_0$. So $z \in \operatorname{cl}(Y)$, and $F^\sharp \subseteq \operatorname{cl}(Y)$ by Lemma 9.8.2, part 1. So $\tau(F^\sharp) \le 1$ (Definition 9.8.1).

The suprema. If the right side is a finite number $n_0$, the left side is at most $n_0$ by the first paragraph. For each finite $L'$ on the right, the chain $L \subsetneq L'$ gives a datum with $[A(B) : L] \ge [L' : L]$. If $L$ has an infinite immediate separable algebraic extension, the infinite chain gives a datum with $A(B)$ infinite over $L$. $\square$

So FIN at $B$, over all data with the base $B$, is the absence of an infinite immediate separable algebraic extension of $h(B)$. The data of the proof have $\tau \le 1$. Restricted to the fields of (O2), FIN could hold even if such an extension exists. Theorem 9.53.5 does not decide this.

**Proposition 9.53.6 (transfer to a purely inseparable step).** Let $L \subseteq \mathbb{M}$ be a henselian field that contains $K_0$, and let $E = L(\eta)$ with $\eta^p \in L$, $\eta \notin L$ and $E/L$ immediate. Let $L'/L$ be a finite separable extension inside $\mathbb{M}$, and put $e' = e(L'E/L')$. Then:

1. $[L'E : L'] = p$, $[L'E : E] = [L' : L]$, and $e'$ is $1$ or $p$.
2. $d(L'/L) = e'\,d(L'E/E)$.
3. If $L'/L$ is immediate, then $e(L'E/E) = e'$. So $L'E/E$ is immediate if $e' = 1$, and ramified of index $p$ if $e' = p$.
4. Under the bijection (PI), the finite separable immediate extensions $E'/E$ correspond to the finite separable immediate extensions $L'/L$ with $e' = 1$. The correspondence preserves degrees and Galois groups. In particular, $E$ has an immediate Artin-Schreier extension if and only if $L$ has an immediate Artin-Schreier extension $L'$ with $L'E/E$ immediate.

In the one-class settings, $\eta = Z$ satisfies the hypotheses: $D$ is not attained, so $E/L$ is immediate by Lemma 9.33.20.

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The element $\eta$ is purely inseparable over $L$ and not in $L$, and $L'$ is separable over $L$, so $\eta \notin L'$. Hence $[L'(\eta) : L'] = p$ and $L'E = L'(\eta)$. The extensions $L'/L$ and $E/L$ are linearly disjoint, so $[L'E : E] = [L' : L]$. By the Setting, $e'$ is $1$ or $p$.

(2) We compute $d(L'E/L)$ along the two towers. Through $L'$ it is $d(L'E/L')\,d(L'/L) = (p/e')\,d(L'/L)$. Through $E$ it is $d(L'E/E)\,d(E/L) = p\,d(L'E/E)$, since $E/L$ is immediate of degree $p$. We compare the two.

(3) If $L'/L$ is immediate, then $e(L'E/L) = e'\,e(L'/L) = e'$. Also $e(L'E/L) = e(L'E/E)\,e(E/L) = e(L'E/E)$.

(4) Let $E'/E$ be finite separable and immediate. Then $E'/L$ is immediate, so $L' = E' \cap L^{sep}$ is immediate over $L$, and $e' = e(E'/L') = 1$. Conversely, if $L'/L$ is immediate with $e' = 1$, part 3 shows that $L'E/E$ is immediate. Degrees and Galois groups correspond by (PI). A cyclic extension of degree $p$ in characteristic $p$ is an Artin-Schreier extension. $\square$

**Corollary 9.53.7 (FIN and the field $E$).** In the one-class settings, with $E = L(Z)$:

1. Every finite immediate separable extension $L'/L$ has $[L' : L] \le p\,d(L'E/E)$.
2. If $E$ is separably defectless, then every finite immediate separable extension of $L$ has degree $1$ or $p$. Then $[A(B) : h(B)] \le p$ for every generalized Hahn datum over $B$. In particular FIN holds at $B$ for every datum.
3. If FIN fails at $B$ for some datum, then $E$ has finite separable extensions of arbitrarily large defect.
4. $E$ is separable-algebraically maximal if and only if every proper finite immediate separable extension $L'/L$ has $L'E/E$ ramified, that is $e(L'E/L') = p$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them, with the wording after it that the report asks for.

This statement is not in Lean.

*Proof.* (1) For immediate $L'$, $d(L'/L) = [L' : L]$, and $e' \le p$ in Proposition 9.53.6, part 2.

(2) By part 1 every finite immediate separable $L'/L$ has degree at most $p$. The extension $A(B)/L$ is separable, algebraic and immediate (proof of Theorem 9.53.5). If $[A(B) : L] > p$, then finitely many elements of $A(B)$ generate a finite subextension of degree larger than $p$, which is impossible.

(3) By Theorem 9.53.5, $L$ has an infinite immediate separable algebraic extension. Its finite subextensions $L'$ have unbounded degrees, and $d(L'E/E) \ge [L' : L]/p$ by part 1. The fields $L'E$ are finite separable extensions of $E$ by (PI).

(4) This is Proposition 9.53.6, part 4. No proper finite separable immediate $E'/E$ exists if and only if no proper finite separable immediate $L'/L$ has $e' = 1$. An infinite immediate separable algebraic extension contains a proper finite one, which is again immediate. $\square$

So over the one-class bases FIN at $B$ for all data follows from the separable defectlessness of the single field $E = L(Z) = h(K_0(Z))$, with the bound $[A(B) : h(B)] \le p$, and a failure of FIN forces finite separable extensions of $E$ with unbounded defect. This is not an equivalence. It answers the request of Remark 9.44.10 to bound the degree, under a hypothesis on $E$.

### Part C. The Artin-Schreier roots over $E$

Theorem 9.44.2 gives a whole family of Artin-Schreier defect extensions $L(\theta^{(t)})/L$, one for each admissible $t$. Can the family be stacked into a tower of defects, or does $Z$ destroy it? This part shows that for E2 and E8 every member with $t = cu^\gamma$ becomes ramified over $E$, and that two members generate the same field or a ramified compositum. It then studies the purely inseparable extensions of $E$, which are the other source of defect over $E$.

For $t \in L^\times$ with (44.2) for $\eta = Z$ we write $\theta^{(t)} = tZ + \theta_1^{(t)}$ for the element $\theta$ of Theorem 9.44.2, with $\theta_1^{(t)}$ a root of $X^p - X - tZ$, and $w = \nu(t) + \nu(Z)$. In (S1) we consider the condition
$$f_2 - f_1 \notin p\Gamma. \tag{53.1}$$

**Proposition 9.53.8 (the roots become ramified over $E$).** Take (S1) with (53.1). Let $t = cu^\gamma$ with $c \in k^\times$ and $\gamma \in \Gamma$ satisfy (44.2) for $\eta = Z$, and let $\theta = \theta^{(t)}$ and $w = \gamma + f_1$. Then:

1. $E(\theta)/E$ is ramified of degree $p$. This holds also when $w \in p\Gamma$.
2. $L(\theta)(Z)/L(\theta)$ is ramified of degree $p$, and $\operatorname{dist}(Z, L(\theta))$ is attained. So Theorem 9.44.2 does not apply again with $\eta = Z$ over $L(\theta)$.

The condition (53.1) holds for E2 and E8 (Example 9.53.9). The proposition supplements Theorem 9.44.2, part 5, which needs $w \notin p\Gamma$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them, after a repair, which we apply: the statement is made for $t = cu^\gamma$ only, and not for every $t$ of Theorem 9.44.2.

This statement is not in Lean.

*Proof.* (1) In (S1), $\nu(Z) = f_1$. The element $tZ$ lies in $E$, so $E(\theta) = E(\theta_1)$ with $\varphi(\theta_1) = tZ$, where $\theta_1 = \theta_1^{(t)}$. The degree is at most $p$.

Case $w \notin p\Gamma$. By Theorem 9.44.2, part 1, $\nu(\theta_1) = w/p$, which is not in $\Gamma = \nu(E^\times)$. So $E(\theta_1)/E$ is ramified, and its degree is $p$.

Case $w \in p\Gamma$. The leading term of $tZ$ is $c\zeta_1u^w = \omega^p$ with $\omega = (c\zeta_1)^{1/p}u^{w/p}$, and $\omega \in K_0$, since $k$ is perfect and $w/p \in \Gamma$. Put $\theta'_1 = \theta_1 - \omega \in E(\theta)$. Then
$$\varphi(\theta'_1) = tZ - \omega^p + \omega = \sum_{n \ge 2}c\zeta_nu^{\gamma + f_n} + \omega.$$
The sum has the value $e_2 = w + (f_2 - f_1)$, and $\omega$ has the value $w/p$. We claim that $e_2 < w/p$. The condition (44.2) reads $(p - 1)\gamma \le f_1 - g$, so
$$(p - 1)w \le pf_1 - g = -\delta_1 < -\delta_1 + \delta_2.$$
Since $f_1 - f_2 = (\delta_2 - \delta_1)/p$, the inequality $(p - 1)w < \delta_2 - \delta_1$ is equivalent to $e_2 < w/p$. So $\nu(\varphi(\theta'_1)) = e_2 < w/p < 0$, and $\nu(\theta'_1) = e_2/p$, as in the proof of Theorem 9.44.2, part 1. Since $w \in p\Gamma$ and $f_2 - f_1 \notin p\Gamma$, we have $e_2 \notin p\Gamma$. So $e_2/p \notin \Gamma$, and $E(\theta)/E$ is ramified of degree $p$.

(2) Apply Proposition 9.53.6, part 2, with $L' = L(\theta)$. Here $d(L(\theta)/L) = p$, since $L(\theta)/L$ is immediate of degree $p$ (Theorem 9.44.2, part 4), and $d(L(\theta)E/E) = 1$ by part 1. So $e' = p$, and $L(\theta)(Z)/L(\theta)$ is ramified of degree $p$. By Lemma 9.33.20, $\nu(Z - L(\theta))$ has a largest element. $\square$

**Example 9.53.9 (the classes of $f_n$ for E2 and E8).** Use the sequences of Example 9.33.38 in the setting (S1) with $g = 1$, as in Example 9.44.4. Here $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ is a ring, so $p\Gamma$ is an ideal of it. We write $(a, b)$ for the class of $a + b\sqrt2$ modulo $p\Gamma$.

1. E2: $p = 2$, $\delta_n = \beta^n$ with $\beta = 3 - 2\sqrt2$, and $f_n = (1 - \beta^n)/2$. Then $f_1 = -1 + \sqrt2$, in the class $(1, 1)$. With $\beta^2 = 17 - 12\sqrt2$ we get $f_2 = -8 + 6\sqrt2$, in the class $(0, 0)$. So (53.1) holds. More generally, $f_{n+2} - f_n = \beta^n(1 - \beta^2)/2 = \beta^n(-8 + 6\sqrt2) \in 2\Gamma$, so the classes alternate between $(1, 1)$ and $(0, 0)$.
2. E8: $p = 3$, $\delta_n = \beta^n$ with $\beta = 577 - 408\sqrt2$, and $f_n = (1 - \beta^n)/3$. Then $f_1 = -192 + 136\sqrt2$, in the class $(0, 1)$, and $f_{n+1} - f_n = \beta^n(1 - \beta)/3 = \beta^nf_1$. Since $577 \equiv 1$ and $408 \equiv 0$ modulo $3$, $\beta \equiv 1$ modulo $3\Gamma$, so $f_{n+1} - f_n \equiv f_1$ modulo $3\Gamma$. So the classes run through $(0, 1)$, $(0, 2)$, $(0, 0)$ periodically, and (53.1) holds. Explicitly, $f_2 = f_1(1 + \beta) = -221952 + 156944\sqrt2$.
3. For $t = u^{-1}$, $w = \sqrt2 - 2$ for E2 and $w = -193 + 136\sqrt2$ for E8. Neither lies in $p\Gamma$ (Example 9.44.4).
4. An instance with $w \in 2\Gamma$ for E2: $t = u^{-1-\sqrt2}$. Here $(p - 1)\nu(t) = -1 - \sqrt2 \le \sqrt2 - 2 = f_1 - g$, so (44.2) holds, and $w = -1 - \sqrt2 + (-1 + \sqrt2) = -2 \in 2\Gamma$. Then $e_2 = w + f_2 - f_1 = -9 + 5\sqrt2$, which is about $-1.93$, so $e_2 < w/2 = -1$, and $e_2 \notin 2\Gamma$. By Proposition 9.53.8, $E(\theta^{(t)})/E$ is ramified of degree $2$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them. The report checks the values by hand and with exact arithmetic.

This statement is not in Lean.

*Proof.* For E2, $f_1 = (1 - 3 + 2\sqrt2)/2$ and $f_2 = (1 - 17 + 12\sqrt2)/2$. The element $\beta^n$ lies in $\Gamma$, and $-8 + 6\sqrt2 \in 2\Gamma$, so their product lies in $2\Gamma$. For E8, $f_1 = (1 - 577 + 408\sqrt2)/3$. Then $\beta^nf_1 \equiv f_1$ modulo $3\Gamma$, so $f_n \equiv nf_1$ modulo $3\Gamma$, which gives the period $(0, 1)$, $(0, 2)$, $(0, 0)$. The product $f_1(1 + \beta) = (-192 + 136\sqrt2)(578 - 408\sqrt2)$ has the rational part $-192 \cdot 578 - 2 \cdot 136 \cdot 408 = -221952$ and the coefficient $192 \cdot 408 + 136 \cdot 578 = 156944$ at $\sqrt2$. The digit sums $21$ and $29$ show the class $(0, 2)$. Part 3 is in Example 9.44.4. For part 4, $f_2 - f_1 = -7 + 5\sqrt2$, and $5\sqrt2 < 7.08$. $\square$

**Proposition 9.53.10 (two roots of the family).** In any one-class setting, let $t \in L^\times$ satisfy (44.2) for $\eta = Z$, with $\theta = \theta^{(t)}$ and $w$ as above. Let $c \in L^\times$ be such that $ct$ also satisfies (44.2), and put $\theta' = \theta^{(ct)}$ and $v_c = \nu(c - c^p) + w$. Then
$$\theta' = c\theta + \rho, \qquad \varphi(\rho) = (c - c^p)\theta,$$
where $\rho = \theta_1^{(ct)} - c\theta_1^{(t)}$. Hence:

1. If $v_c > 0$, then $L(\theta') = L(\theta)$.
2. If $v_c < 0$ and $v_c \notin p\Gamma$, then $L(\theta, \theta')/L$ has degree $p^2$ and ramification index $p$. In particular it is not immediate.

For E2 and E8 with $t = u^{-1}$, case 2 applies to every $c \in k \setminus \mathbb{F}_p$, where $v_c = w$, and to every monomial $c = u^\gamma$ with $\gamma < 0$, where $v_c = p\gamma + w$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Write $\theta_1 = \theta_1^{(t)}$ and $\theta'_1 = \theta_1^{(ct)}$. Then $\theta_1^p = \theta_1 + tZ$ and $\theta_1'^p = \theta'_1 + ctZ$. So
$$\varphi(\rho) = (\theta'_1 + ctZ) - c^p(\theta_1 + tZ) - \theta'_1 + c\theta_1 = (c - c^p)(tZ + \theta_1) = (c - c^p)\theta,$$
and $\theta' = ctZ + \theta'_1 = c(tZ + \theta_1) + \rho = c\theta + \rho$. So $L(\theta, \theta') = L_1(\rho)$ with $L_1 = L(\theta)$. The field $L_1$ is henselian and immediate over $L$, so $\nu(L_1^\times) = \Gamma$. By Theorem 9.44.2, part 1, $\nu(tZ) = w < w/p = \nu(\theta_1)$, so $\nu(\theta) = w$, and $\nu((c - c^p)\theta) = v_c$.

(1) If $v_c > 0$, the polynomial $X^p - X - (c - c^p)\theta$ has the reduction $X^p - X$, which has $p$ simple roots in $k$. By Hensel's lemma over $L_1$ it has a root in $L_1$. Its roots differ by elements of $\mathbb{F}_p$, so $\rho \in L_1$, and $\theta' \in L(\theta)$. Both fields have degree $p$ over $L$, so they are equal.

(2) If $v_c < 0$, then $\nu(\rho) = v_c/p$, as in the proof of Theorem 9.44.2, part 1. This value is not in $\Gamma = \nu(L_1^\times)$. So $L_1(\rho)/L_1$ is ramified, of degree $p$ and index $p$, and $[L(\theta, \theta') : L] = p^2$.

For E2 and E8 with $t = u^{-1}$, $w \notin p\Gamma$ by Example 9.53.9, part 3. If $c \in k \setminus \mathbb{F}_p$, then $c - c^p \in k^\times$, so $v_c = w < 0$, and $\nu(ct) = \nu(t)$, so $ct$ satisfies (44.2). If $c = u^\gamma$ with $\gamma < 0$, then $\nu(c - c^p) = p\gamma$, so $v_c = p\gamma + w < 0$ and $v_c \notin p\Gamma$. Here $\nu(ct) < \nu(t)$, so $ct$ satisfies (44.2). $\square$

The next lemma decides when a $p$-th root of an element of $E$ gives an immediate extension. It splits the element by the classes of its exponents modulo $p\Gamma$.

**Lemma 9.53.11 (immediate purely inseparable steps of $E$).** Let $E' \subseteq H$ be a henselian field with $\nu(E'^\times) = \Gamma$, for example $E$. For $a \in H$ and a class $j \in \Gamma/p\Gamma$, let $a_j$ be the sum of the terms of $a$ whose exponents lie in $j$, so $a = \sum_ja_j$. Let $a \in E' \setminus E'^p$, and put
$$d_0 = \operatorname{dist}(a_0, E'^p) = \sup\nu(a_0 - E'^p), \qquad m = \min_{j \ne 0}\nu(a_j),$$
with $m = \infty$ if $a = a_0$. Then $E'(a^{1/p})/E'$ is immediate if and only if $d_0 \le m$ and $d_0$ is not attained. In that case $\operatorname{dist}(a^{1/p}, E') = d_0/p$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* We have $a^{1/p} = \sum_ja_j^{1/p}$, and $a_j^{1/p}$ has its support in the coset $j/p + \Gamma$ of $\Gamma$ in $\frac1p\Gamma$. These cosets are pairwise different, and only the coset of $j = 0$ is $\Gamma$. Let $c \in E' \subseteq H$. The supports of $a_0^{1/p} - c$ and of the $a_j^{1/p}$ with $j \ne 0$ are disjoint, so
$$\nu(a^{1/p} - c) = \min(\nu(a_0^{1/p} - c), m/p) = \min(\nu(a_0 - c^p), m)/p.$$
As $c$ runs through $E'$, the values $\nu(a_0 - c^p)$ run through $\nu(a_0 - E'^p)$, with the supremum $d_0$. If $d_0 > m$, or if $d_0 = m$ and it is attained, then the value $m/p$ is the largest element of $\nu(a^{1/p} - E')$. If $d_0 \le m$ and $d_0$ is not attained, then $\nu(a^{1/p} - E') = \frac1p\nu(a_0 - E'^p)$, which has no largest element and has the supremum $d_0/p$. Since $a \notin E'^p$, the extension $E'(a^{1/p})/E'$ has degree $p$, and Lemma 9.33.20 finishes the proof. $\square$

**Example 9.53.12 (the element $Z$ itself).** For E2 take $a = Z \in E$. The element $Z^{1/2}$ has the exponent $f_1/2 \notin \Gamma$, so $Z \notin E^2$. By Example 9.53.9, $a_0 = \sum_{n \text{ even}}\zeta_nu^{f_n}$ and $a_{(1,1)} = \sum_{n \text{ odd}}\zeta_nu^{f_n}$, so $m = f_1 = \sqrt2 - 1$. For even $n$, $f_n \in 2\Gamma$, so the partial sums of $\sum_{n \text{ even}}\zeta_n^{1/2}u^{f_n/2}$ lie in $K_0$. Their squares approximate $a_0$ up to the values $f_n$, so $d_0 \ge D = \frac12 > m$. By Lemma 9.53.11, $E(Z^{1/2})/E$ is not immediate. Indeed $\nu(a_{(1,1)}^{1/2}) = f_1/2 \notin \Gamma$. For E8 the same argument with the classes $(0, 1)$, $(0, 2)$, $(0, 0)$ gives $d_0 \ge \frac13 > f_1$, since $f_1 = -192 + 136\sqrt2$ is about $0.33304$. So the most obvious candidate fails the criterion. The same holds for $a = cZ$ with $c$ a monomial of $K_0$: then $m$ is the value of the first component outside $p\Gamma$, which is below the limit of the exponents, while $d_0$ is at least that limit.

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

**Proposition 9.53.13 (an inseparable defect of $E$ gives a separable defect of $L$ that survives over $E$).** In a one-class setting, let $\eta' \in \mathbb{M}$ satisfy $\eta'^p \in E$, with $\operatorname{dist}(\eta', E)$ finite and not attained. Then:

1. $E$ has an immediate Artin-Schreier extension $E(\theta_E)$ of degree $p$.
2. $L' = E(\theta_E) \cap L^{sep}$ is an immediate Artin-Schreier extension of $L$ of degree $p$, with $L'E = E(\theta_E)$ immediate over $E$. So the separable part of P fails.
3. $E$ is not separable-algebraically maximal, and not algebraically maximal.

Status: a result of this project from the round 32 research notes, checked by the referee report on them, with the title that the report asks for.

This statement is not in Lean.

*Proof.* The field $E$ is henselian, it lies in $\mathbb{M}$, and $\nu(E^\times) = \Gamma$ is unbounded below. So Theorem 9.44.2 applies over $E$, with $\eta'$ in place of $\eta$ and a monomial $t$ of $K_0$ with (44.2). This gives part 1. Part 2 is Proposition 9.53.6, part 4, and $L' \not\subseteq E$, since $L'E \ne E$. Part 3 follows from part 1. $\square$

Proposition 9.48.4 is the same argument at the second level, with $N_2$ in place of $E$.

**Proposition 9.53.14 (the exponent one inseparable part).** In any one-class setting, let $L'$ be a field with $L \subseteq L' \subseteq L^{1/p}$ and $L' \not\subseteq E$. Then $L'E/E$ is defectless and proper, so it is ramified. In particular, for every $\eta'$ with $\eta'^p \in L$ and $\eta' \notin E$, the extension $E(\eta')/E$ is ramified of degree $p$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The field $B = K_0(Y)$ is purely transcendental of transcendence degree $r + 1$ over the perfect field $k$, with the transcendence basis $u^{g_1}, \dots, u^{g_r}, Y$. So $[B^{1/p} : B] = p^{r+1}$. The extension $L/B$ is separable algebraic, so $L = BL^p$ by (F), and $L^{1/p} = B^{1/p}L$. Separable and purely inseparable extensions are linearly disjoint, so $[L^{1/p} : L] = [B^{1/p} : B] = p^{r+1}$. The field $L^{1/p}$ contains the $u^{g_i/p}$, so $\nu((L^{1/p})^\times) = \frac1p\Gamma$, and $e(L^{1/p}/L) = p^r$. So $d(L^{1/p}/L) = p$.

Now $E \subseteq L'E \subseteq L^{1/p}$, since $Z^p \in L$. By multiplicativity, $d(L^{1/p}/L) = d(L^{1/p}/L'E)\,d(L'E/L)$, so $d(L'E/L) \le p$. Also $d(L'E/L) = d(L'E/E)\,d(E/L) = p\,d(L'E/E)$. So $d(L'E/E) = 1$. Since $L' \not\subseteq E$, $L'E \ne E$, and a proper defectless extension with residue degree $1$ has $e > 1$. For $\eta' \notin E$ with $\eta'^p \in L$, the extension $E(\eta')/E$ has degree $p$. $\square$

**Remark 9.53.15 (where the inseparable defect of $E$ sits).** In any one-class setting, $d(E^{1/p}/E) = p$. The extension $L^{1/p}/E$ is defectless, and $E^{1/p}/L^{1/p}$ is immediate of degree $p$. So $E$ is not inseparably defectless, but its inseparable defect appears only after the defectless and ramified extension $L^{1/p}/E$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The extension $E/L$ is finite, so $[E^{1/p} : E] = [L^{1/p} : L] = p^{r+1}$ by (F). Also $\nu((E^{1/p})^\times) = \frac1p\Gamma$, so $d(E^{1/p}/E) = p$. By the proof of Proposition 9.53.14, $p = d(L^{1/p}/L) = d(L^{1/p}/E)\,d(E/L) = p\,d(L^{1/p}/E)$, so $d(L^{1/p}/E) = 1$. Then $p = d(E^{1/p}/E) = d(E^{1/p}/L^{1/p})\,d(L^{1/p}/E)$ gives $d(E^{1/p}/L^{1/p}) = p$. The Frobenius map gives $[E^{1/p} : L^{1/p}] = [E : L] = p$, so $E^{1/p}/L^{1/p}$ is immediate of degree $p$. $\square$

This does not give an immediate extension of $E$ itself. It only says that every tower of degree $p$ steps from $E$ to $E^{1/p}$ has exactly one immediate step. Whether that step can be the first one is item 2 of What stays open.

### Part D. Data with $\tau = 2$ and a separable center

Corollary 9.44.9 describes data with $\tau(F^\sharp) = 2$ and a center $z = \mu\theta + w'$ inside $F^h$, but Section 9.44 did not know whether such data exist. The difficulty is to make $\tau = 2$: the second summand $w'$ must be far from $\operatorname{cl}(Y)$, and $Y$ must be far from $\operatorname{cl}(w')$. Coefficients that are algebraically independent make both distances visible through Lemma 9.9.1.

**Definition 9.53.16 (the hypothesis (Gen)).** Let $\alpha_1, \alpha_2, \dots$ be elements of $k^\times$. The hypothesis *(Gen)* says that the coefficients $c_n$ of $Y$, for all $n \ge 1$, including $n \le n_0$ in (S3), and the elements $\alpha_n$ together form a set that is algebraically independent over $\mathbb{F}_p$.

Status: a definition of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

(Gen) needs $\operatorname{trdeg}(k/\mathbb{F}_p) = \infty$. For example, let $k$ be the algebraic closure of $\mathbb{F}_p(c_n, \alpha_n : n \ge 1)$ with independent indeterminates $c_n$ and $\alpha_n$. Example 9.44.4 allows any $c_n \in k^\times$, so E2 and E8 with such generic $c_n$ satisfy (Gen). The literal E2 and E8 with $c_n = 1$ do not.

**Remark 9.53.17 (the coefficient lemma for every $p$).** Section 9.9 states Lemma 9.9.1 for $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $K_0 = k(u_1, u_2)$. The proof uses only [Kap42] and the fact that the generators of $K_0$ have the coefficient $1$. So Lemma 9.9.1 holds for every $p$ and every $\Gamma$ of the Setting, with $G = \mathbb{Q}\Gamma$, $\mathbb{F}_p$ in place of $\mathbb{F}_2$, and $K_0 = k(u^{g_1}, \dots, u^{g_r})$. Here $k_S$ is the algebraic closure in $k$ of the field generated over $\mathbb{F}_p$ by the coefficients of the elements of $S$. Example 9.9.11 already uses this for $p = 3$ and rational rank one. Part 3 may be applied to a subsequence of $(e_n)$ with the same limit.

Status: a result of this project from the round 32 research notes, checked by the referee report on them. It is a reading of the proof of Lemma 9.9.1.

This statement is not in Lean.

**Theorem 9.53.18 (data with $\tau = 2$ and a separable center).** Take a one-class setting, with $\lambda \le 0$ in (S3), whose coefficients satisfy (Gen). Let $t$, $\theta$, $w$ and $\mu$ be as in Theorem 9.44.6: $t$ is a monomial of $K_0$ with (44.2) for $\eta = Z$, $\theta = tZ + \theta_1$, $w = \nu(t) + \nu(Z) < 0$, and $\mu$ is a monomial of $K_0$ with $\nu(\mu) > -w$. Put $\Lambda_\theta = \nu(\mu) + \nu(t) + D$. Let $l_1 < l_2 < \cdots$ be elements of $\Gamma$ with the limit $\Lambda_w < \infty$ and $l_1 > \nu(\mu)$, and put
$$w' = \sum_n\alpha_nu^{l_n} \in H, \qquad z = \mu\theta + w'.$$
Then:

1. $(Y, z)$ is a generalized Hahn datum, and $\nu(z) = \nu(\mu) + w > 0$.
2. $\operatorname{dist}(z, B) = \Lambda_\theta$, it is not attained, and the datum is in regime (A).
3. $\mu\theta \in F^h$. So $\theta \in A(B) \setminus h(B)$, side 1 of (G2) fails, and (G3) fails.
4. $\tau(F^\sharp) = \tau(F^\flat) = 2$.

For E2 and E8 with generic $c_n$ one can take $t = u^{-1}$ and $\mu = u$, as in Example 9.44.7, and $l_n = 2 - \delta_n$. These $l_n$ lie in $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, increase strictly to $\Lambda_w = 2$, and $l_1 = 2 - \beta > 1 = \nu(\mu)$. With $c_n = \alpha_n = 1$ this instance degenerates: $w' = u^2Y \in B$ (Remark 9.67.11). Over a countable field such as $\overline{\mathbb{F}}_p$, Theorem 9.67.10 gives data of this form without (Gen), with $\alpha_n$ in a two-element set, for which parts 1 to 3 hold and part 4 is open.

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Let $k_Y$ and $k_{w'}$ be the algebraic closures in $k$ of $\mathbb{F}_p(c_n : n \ge 1)$ and of $\mathbb{F}_p(\alpha_n : n \ge 1)$. By (Gen), the $\alpha_n$ are algebraically independent over $k_Y$, and the $c_n$, hence the $\zeta_n = c_n^{1/p}$, are algebraically independent over $k_{w'}$. We use Lemma 9.9.1 in the form of Remark 9.53.17, with $S = \{Y\}$ and with $S = \{w'\}$.

(i) $w'$ against $B^{ac}$. Lemma 9.9.1, part 3, with $S = \{Y\}$, the element $w'$ and the exponents $l_n$, gives $\nu(w' - a) < \Lambda_w$ for every $a \in K_0(Y)^{ac} = B^{ac}$. It also gives that $w'$ is transcendental over $B$ and $w' \notin \operatorname{cl}(Y)$. The partial sums $w'_N = \sum_{n \le N}\alpha_nu^{l_n}$ lie in $K_0$, with $\nu(w' - w'_N) = l_{N+1}$ increasing to $\Lambda_w$. So $\operatorname{dist}(w', B^{ac}) = \operatorname{dist}(w', K_0) = \Lambda_w$.

(ii) $Y$ against $w'$. Lemma 9.9.1, part 3, with $S = \{w'\}$, the element $Y$ and its exponents $e_n$, which increase to $\lambda \le 0$, gives $Y \notin \operatorname{cl}(w')$, because the $c_n$ are algebraically independent over $k_{w'}$.

(1) Values. By Theorem 9.44.2, part 1, $\nu(\theta) = w$, so $\nu(\mu\theta) = \nu(\mu) + w > 0$. Also $\nu(w') = l_1 > \nu(\mu) > \nu(\mu) + w$. So $\nu(z) = \nu(\mu) + w > 0$. Independence. The element $\mu\theta$ lies in $B^{ac}$, and $w'$ is transcendental over $B$ by (i). So $z$ is transcendental over $B$, and $Y$ and $z$ are algebraically independent over $K_0$. Immediacy. Put $L_1 = L(\theta)$. It is immediate over $L$ (Theorem 9.44.2, part 4), and $L$ is immediate over $K_0$. The field $F^\sharp = K_0(Y, z)$ lies in $L_1(w')$, since $\mu\theta \in L_1$. So it suffices to show that $L_1(w')/L_1$ is immediate. Let $f \in L_1[X]$ be nonzero, and write $f = b\prod_i(X - b_i)$ with $b_i \in L_1^{ac} = B^{ac}$. By (i), $\nu(w' - b_i) < \Lambda_w$ for each $i$. Choose $N$ with $l_{N+1} > \max_i\nu(w' - b_i)$. Then $w' - b_i = (w'_N - b_i)(1 + \epsilon_i)$ with $\epsilon_i = (w' - w'_N)/(w'_N - b_i)$, where $\nu(w'_N - b_i) = \nu(w' - b_i)$, so $\nu(\epsilon_i) > 0$. Hence
$$f(w') = f(w'_N)\prod_i(1 + \epsilon_i),$$
with $f(w'_N) \in L_1$ and a product of value $0$ and residue $1$. Applying this to a numerator and a denominator, every nonzero $y \in L_1(w')$ has the form $y = c(1 + \epsilon)$ with $c \in L_1$ and $\nu(\epsilon) > 0$. So $\nu(y) = \nu(c) \in \nu(L_1^\times)$, and if $\nu(y) = 0$, then $y$ and $c$ have the same residue. So $L_1(w')/L_1$ is immediate. The exponents of $Y$ increase strictly to $\lambda \le 0$. So $(Y, z)$ is a generalized Hahn datum (Definition 9.37.1).

(2) By step (c) of the proof of Theorem 9.44.6, $\nu(\mu\theta - c) < \Lambda_\theta$ for every $c \in B$, and $\operatorname{dist}(\mu\theta, B) = \Lambda_\theta$ is not attained. By Theorem 9.44.2, part 1, $\nu(t) + D \le w/p < 0$, so $\Lambda_\theta < \nu(\mu) < l_1 = \nu(w')$. Hence $\nu(z - c) = \nu(\mu\theta - c)$ for every $c \in B$, which gives the claim on the distance. The type of $z$ over $B$ is algebraic, by the argument of step (e) of the proof of Theorem 9.44.6. The element $\mu\theta$ is algebraic over $B$ with $\nu(z - \mu\theta) = l_1 > \Lambda_\theta$, so the type is not transcendental (Lemma 9.6.1, part 1). The field $B(z)$ is immediate over $B$, so $\nu(z - B)$ has no largest element (Lemma 9.2.2, part 1). The distance is finite, so $z$ is not dense over $B$. So the datum is in regime (A).

(3) This is Corollary 9.44.9, part 3. The element $\mu\theta$ is a root of $P(X) = \mu^p\varphi(X/\mu)$ over $B$, whose root differences have the value $\nu(\mu)$, and $\nu(z - \mu\theta) = l_1 > \nu(\mu)$. So Lemma 9.5.27 gives $\mu\theta \in F^h$. Also $\nu(w') > \Lambda_\theta = \operatorname{dist}(\mu\theta, B)$.

(4) By Lemma 9.8.5 with $(s_1, s_2) = (Y, z)$, $\tau(F^\sharp) \le 1$ if and only if $z \in \operatorname{cl}(Y)$ or $Y \in \operatorname{cl}(z)$. We exclude both. The closure $\operatorname{cl}(Y)$ is a field that contains $B^{ac}$, hence $\mu\theta$. So $z \in \operatorname{cl}(Y)$ would give $w' = z - \mu\theta \in \operatorname{cl}(Y)$, against (i). Suppose $Y \in \operatorname{cl}(z)$. The field $\operatorname{cl}(z)$ is algebraically closed (Lemma 9.8.2, part 1) and contains $K_0(Y)$, so it contains $\theta$ and $\mu\theta$, hence $w' = z - \mu\theta$. So $Y$ and $w'$ both lie in $\operatorname{cl}(z)$. Theorem 9.8.4 with $(s_1, s_2) = (Y, w')$ and $u = z$ gives $Y \in \operatorname{cl}(w')$ or $w' \in \operatorname{cl}(Y)$. Both are excluded by (ii) and (i). So $\tau(F^\sharp) = 2$, and Theorem 9.37.5, part 2, gives $\tau(F^\flat) = \tau(F^\sharp)$.

For the instance, $t = u^{-1}$ satisfies (44.2) (Example 9.44.4), and $\nu(\mu) = 1 > -w$, where $-w = 2 - \sqrt2$ for E2 and $-w = 193 - 136\sqrt2$, about $0.667$, for E8. Also $\delta_n = \beta^n \in \Gamma$ decreases strictly to $0$, and $\beta < 1$. $\square$

**Theorem 9.53.19 (these data have M).** For the data of Theorem 9.53.18:

1. $A(B) = L(\theta)$, so $[A(B) : h(B)] = p$, and FIN holds at $B$.
2. $\Lambda^* = \operatorname{dist}(\mu\theta, K_0) = \Lambda_\theta$.
3. The conditions (a) and (b) of Corollary 9.44.9, part 2, hold with $w'$ in place of $w$. Hence property M holds for $F^\sharp$ and for $F^\flat$, and neither field lies in (O2).

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The element $\mu\theta$ lies in $L(\theta)$ and in $B^{ac}$. Translation by it gives $\operatorname{dist}(z, L(\theta)) = \operatorname{dist}(w', L(\theta))$ and $\Lambda^{ac} = \operatorname{dist}(w', B^{ac}) = \Lambda_w$, by step (i) of the proof of Theorem 9.53.18. The partial sums $w'_N \in K_0$ give $\operatorname{dist}(w', L(\theta)) \ge \Lambda_w$, and $L(\theta) \subseteq B^{ac}$ gives the reverse inequality. So $\operatorname{dist}(z, L(\theta)) = \Lambda^{ac}$, and Theorem 9.53.2 with $K = B$ and $L' = L(\theta)$ gives $A(B) \subseteq L(\theta)$. Conversely, $\theta \in A(B)$ by Theorem 9.53.18, part 3, and $[L(\theta) : L] = p$.

(2) Since $K_0 \subseteq B$, $\operatorname{dist}(\mu\theta, K_0) \le \operatorname{dist}(\mu\theta, B) = \Lambda_\theta$. For the other direction, write $\mu\theta = \mu tZ + \mu\theta_1$, where $\nu(\mu\theta_1) = \nu(\mu) + w/p \ge \Lambda_\theta$ by Theorem 9.44.2, part 1. The elements $s_N = \mu t\sum_{n \le N}\zeta_nu^{f_n}$, with $n > n_0$ in (S3), lie in $K_0$, and $\nu(\mu tZ - s_N) = \nu(\mu t) + f_{N+1}$, which increases to $\nu(\mu t) + D = \Lambda_\theta$. So $\nu(\mu\theta - s_N) \ge \nu(\mu t) + f_{N+1}$, and the supremum is at least $\Lambda_\theta$.

(3) Condition (a): $\nu(w') = l_1 > \nu(\mu) > \Lambda_\theta = \Lambda^*$. Condition (b): put $e'_n = \nu(\mu t) + f_n$. These exponents increase to $\Lambda_\theta < \infty$. The monomials $\mu$ and $t$ have the coefficient $1$, so the coefficient of $\mu tZ$ at $e'_n$ is $\zeta_n$. The support of $\mu\theta_1$ lies in $[\nu(\mu) + w/p, \infty)$, above every $e'_n < \Lambda_\theta$. So the coefficient of $\mu\theta$ at $e'_n$ is $\zeta_n$, and these coefficients are algebraically independent over $k_{w'}$. Lemma 9.9.1, part 3, with $S = \{w'\}$, gives $\nu(\mu\theta - a) < \Lambda_\theta = \Lambda^*$ for every $a \in K_0(w')^{ac}$, which is (b). By Corollary 9.44.9, part 2, M($F^\sharp$) holds. Since $\tau(F^\sharp) = 2$, Theorem 9.37.5, part 4, gives M($F^\flat$). The class (O2) consists of the fields of cell 4 with $\tau = 2$ on which M fails (Remark 9.19.1), so neither field lies in (O2). $\square$

So the question of Corollary 9.44.9 has this answer. Under (Gen) data with $\tau = 2$ and a center $\mu\theta$ exist. Side 1 of (G2) and (G3) fail for them, and they have property M, so they are not in (O2). They agree with Corollary 9.44.9, part 4, and they do not touch statement (b) of Corollary 9.19.6. FIN holds at $B$ for them, with $[A(B) : h(B)] = p$. These are the first members of regime (A) with $\tau = 2$ whose centers lie in $F^h$.

The cell of these fields is decided in Section 9.61: $F^\sharp$ and $F^\flat$ lie in cell 3, through the pairs $(z, Y)$ and $(\zeta, t_2)$ (Corollary 9.61.12, part 3).

**Proposition 9.53.20 (the shape of an (O2) member with a separable center).** Let $(Y, z)$ be a generalized Hahn datum whose sharp field lies in (O2), and let $z = b + w$ with $b \in F^h$ and $Y \in h(K_0(b))$. Put $\Lambda^* = \operatorname{dist}(b, K_0)$. Then:

1. $z$ does not have transcendental type over $K_0(w)$.
2. $w$ does not have transcendental type over $K_0(z)$.
3. (a) or (b) of Theorem 9.39.17, part 4, fails for $b$: $\nu(w) < \Lambda^*$, or $\nu(b - a) \ge \Lambda^*$ for some $a \in K_0(w)^{ac}$.
4. Also let $b = \mu\theta$ with $t$, $\theta$ and $\mu$ as in Theorem 9.44.6, and $\nu(w) > \nu(\mu)$. Then (a) holds, so (b) fails, and $\operatorname{trdeg}(k_w(c_n : n \ge 1)/k_w) < \infty$.

Status: a result of this project from the round 32 research notes, checked by the referee report on them, with the sharpening in part 4 that the report adds.

This statement is not in Lean.

*Proof.* (1) to (3). The hypothesis (H$'_\gamma$) of Theorem 9.44.8 holds with $q = 1$ and $\gamma = b$, so parts 1 to 4 of Theorem 9.39.17 are available for $b$. Each of the three conditions, $z$ of transcendental type over $K_0(w)$, $w$ of transcendental type over $K_0(z)$, and (a) together with (b), gives M($F^\sharp$), as in the proof of Corollary 9.44.9, part 2. In (O2), M fails. So none of the three conditions holds.

(4) Part 2 of Theorem 9.53.19 does not use (Gen), so $\Lambda^* = \Lambda_\theta < \nu(\mu) < \nu(w)$, and (a) holds. So (b) fails. Suppose that $\operatorname{trdeg}(k_w(c_n : n \ge 1)/k_w) = \infty$. Only finitely many $c_n$ are left out in (S3), and a transcendence basis can be chosen among the generators, so some infinite set of the $\zeta_n$ with $n > n_0$ is algebraically independent over $k_w$. As in the proof of Theorem 9.53.19, part 3, the coefficients of $\mu\theta$ at the corresponding exponents $e'_n$ are these $\zeta_n$. Lemma 9.9.1, part 3, applied to this subsequence, gives (b). This is a contradiction. $\square$

In Theorem 9.53.18 the generic coefficients force (b) through Lemma 9.9.1. So by part 4, an (O2) member with a center $\mu\theta$ needs algebraic relations between the coefficients of $Y$ and of $w$. Section 9.67 sharpens this. Condition (b) fails in part 3 always (Proposition 9.67.4, part 5). In part 4, the conclusions $\operatorname{dist}(Y, K_0(w)^{ac}) > \lambda$ and the bound on the transcendence degree hold without $\nu(w) > \nu(\mu)$, and that hypothesis is needed only for (a) (Corollary 9.67.8, part 1).

**Remark 9.53.21 (coefficients in the algebraic closure of $\mathbb{F}_p$).** The proof of Theorem 9.53.18 uses (Gen) twice. The first use, $w' \notin \operatorname{cl}(Y)$, needs only that the $\alpha_n$ are algebraically independent over $k_Y$. The second use, $Y \notin \operatorname{cl}(w')$, is a question of exchange for the closure operator $\operatorname{cl}$ of Section 9.8. Question 9.8.24 is about the relation "algebraic over $L_u$" and does not decide it. Let the $c_n$ lie in the algebraic closure $\overline{\mathbb{F}}_p$ of $\mathbb{F}_p$, and let $\sigma$ be an automorphism of $k$ over $\overline{\mathbb{F}}_p$. Applied to the coefficients, $\sigma$ gives an automorphism of $\mathbb{M}$ that preserves $\nu$. It maps $K_0$ onto itself, fixes $Y$, and maps $\operatorname{cl}(w')$ onto $\operatorname{cl}(\sigma w')$. So if $Y \in \operatorname{cl}(w')$, then $Y \in \operatorname{cl}(\sigma w')$ for every $\sigma$, that is, $Y$ lies in the intersection of the closures $\operatorname{cl}(\sigma w')$. For $k = \overline{\mathbb{F}}_p$ the automorphism argument is empty.

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The map $\sigma$ acts on each coefficient and keeps the supports, so it is a ring automorphism of $\mathbb{M}$ that preserves $\nu$. It fixes each $u^{g_i}$, maps $k$ onto $k$, and fixes the series with coefficients in $\overline{\mathbb{F}}_p$, such as $Y$. Field operations, algebraic closure in $\mathbb{M}$ and topological closure commute with it. $\square$

### Part E. What the property P is

Question 9.34.13, in its corrected form, asks for the property P of the Setting. Section 9.44 stated it in the language of independent Artin-Schreier defects. This part shows that P is a maximality property of the single field $E$, and that only one direction of the link with independent defects is known.

**Proposition 9.53.22 (what P is).** In any one-class setting:

1. P holds if and only if $E$ is algebraically maximal.
2. The separable part of P holds if and only if $E$ is separable-algebraically maximal. It also holds if and only if no proper finite immediate separable extension $L'/L$ has $e(L'E/L') = 1$.
3. If the separable part of P fails, then some proper finite immediate separable extension $L'/L$ has $L'E/E$ immediate. If $L$ has an independent Artin-Schreier defect extension $L(\vartheta)/L$ in the sense of Definition 9.25.3, then $L(\vartheta)E/E$ is immediate, so the separable part of P fails. The converse is open.
4. The purely inseparable part of P holds at the exponent one: no $L'$ with $L \subsetneq L' \subseteq L^{1/p}$ and $L' \not\subseteq E$ has $L'E/E$ immediate (Proposition 9.53.14).
5. The extension $L(\theta^{(t)})$ becomes ramified over $E$, so it satisfies the condition of P, in two cases: (a) for every $t \in L^\times$ with (44.2) when $w \notin p\Gamma$ (Theorem 9.44.2, part 5); (b) in (S1) with (53.1), in particular for E2 and E8, for every $t = cu^\gamma$ with $c \in k^\times$, $\gamma \in \Gamma$ and (44.2) (Proposition 9.53.8).

Status: a result of this project from the round 32 research notes, checked by the referee report on them, after two repairs, which we apply: part 3 states only the direction "an independent defect makes the separable part of P fail", with the proof of the report, and part 5 is restricted to the two cases proved.

This statement is not in Lean.

*Proof.* (1) Let $E$ be algebraically maximal, and let $L'$ be a proper immediate algebraic extension of $L$ with $L' \not\subseteq E$. Then $L'E$ is a proper algebraic extension of $E$, so it is not immediate, and P holds. Conversely, let $E'$ be a proper immediate algebraic extension of $E$ inside $\mathbb{M}$. Then $E'/L$ is immediate, because $E/L$ is. So $L' = E'$ is a proper immediate algebraic extension of $L$ with $L'E = E' \ne E$ and $L'E/E$ immediate, and P fails.

(2) Let $E$ be separable-algebraically maximal, and let $L'$ be a proper immediate separable algebraic extension of $L$ with $L' \not\subseteq E$. Then $L'E$ is a proper separable algebraic extension of $E$, so it is not immediate. Conversely, let $E'$ be a proper immediate separable algebraic extension of $E$, and replace it by a proper finite subextension. By (PI), $L' = E' \cap L^{sep}$ has $L'E = E'$. The field $L'$ lies in $E'$, which is immediate over $L$, so $L'$ is immediate over $L$, and $L' \not\subseteq E$. So the separable part of P fails. The second statement is Corollary 9.53.7, part 4.

(3) If the separable part of P fails through $L'$, pick $y \in L' \setminus E$. Then $L(y)$ is a proper finite immediate separable extension of $L$, $L(y) \not\subseteq E$, and $L(y)E \subseteq L'E$ is immediate over $E$. Now let $L(\vartheta)/L$ be an immediate Artin-Schreier extension of degree $p$ with $\varphi(\vartheta) = a \in L$ and $\operatorname{dist}(\vartheta, L) = 0$, not attained. The element $\vartheta$ is separable of degree $p$ over $L$, and $E/L$ is purely inseparable, so $\vartheta \notin E$. Then $X^p - X - a$ has no root in $E$, since its roots are the $\vartheta + i$ with $i \in \mathbb{F}_p$. So it is irreducible over $E$ (Exercise 3 of Section 9.37), and $[E(\vartheta) : E] = p$. We have $\operatorname{dist}(\vartheta, E) \ge \operatorname{dist}(\vartheta, L) = 0$. Suppose that some $c \in E$ has $\nu(\vartheta - c) \ge 0$. If $\nu(\vartheta - c) = 0$, let $\xi \in k$ be the residue of $\vartheta - c$, and replace $c$ by $c + \xi \in E$. So we may assume that $\nu(\vartheta - c) > 0$. Then $\vartheta - c$ is a root of $X^p - X - b$ with $b = \varphi(\vartheta - c) = a - \varphi(c) \in E$ and $\nu(b) = \nu(\vartheta - c) > 0$. By Hensel's lemma over the henselian field $E$, this polynomial has a root $\rho \in E$ with $\nu(\rho) > 0$. The other roots $\rho + i$ with $i \ne 0$ have the value $0$, so $\vartheta - c = \rho \in E$. This contradicts $\vartheta \notin E$. So $\nu(\vartheta - E)$ consists of negative values with the supremum $0$, and it has no largest element. By Lemma 9.33.20, $E(\vartheta)/E$ is immediate. Since $L(\vartheta) \not\subseteq E$, the separable part of P fails.

(4) This restates Proposition 9.53.14.

(5) Case (a) is Theorem 9.44.2, part 5, with $\eta = Z$ and $\nu(L^\times) = \Gamma$: then $L(Z, \theta)/L(Z)$ is ramified of degree $p$. Case (b) is Proposition 9.53.8, part 1. $\square$

The extensions $L(\theta^{(t)})/L$ of Theorem 9.44.2 are dependent in the sense of Definition 9.25.3, since their distance $\nu(t) + D$ is negative (the paragraph after Theorem 9.44.2). Part 5 shows that some of them die over $E$. Part 3 shows that independent ones would survive. A dependent defect of $L$ with no relation to $Z$ might also survive over $E$; nothing is known about this.

**Proposition 9.53.23 (the two halves of P are linked).** If $E$ has an immediate purely inseparable extension $E(\eta')/E$ of degree $p$ with $\eta'^p \in E$ and $\eta' \notin \hat E$, then the separable part of P fails. Then $E$ is neither separable-algebraically maximal nor algebraically maximal.

Status: a result of this project from the round 32 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Lemma 9.33.20, $\operatorname{dist}(\eta', E)$ is not attained. It is finite, because $\eta' \notin \hat E$. Proposition 9.53.13 applies. $\square$

So the decision of P comes down to two questions about the single field $E = h(K_0(Z))$: whether it has an immediate purely inseparable extension of degree $p$, and whether it is separable-algebraically maximal. A negative answer to the second question for E2 or E8 needs a separable defect of $L$ that is not of the form $L(\theta^{(t)})$ of part 5.

### What stays open

1. Does $L$ have an immediate separable algebraic extension of degree $p^2$, or one of infinite degree, for E2 or E8? By Theorem 9.53.5, an infinite one exists if and only if FIN at $B$ fails for some datum over $B$. No infinite tower of dependent Artin-Schreier defects inside $F^h$ is known, and none is excluded. A datum of (O2) with a center $\mu\theta \in F^h$ would give, relative to Lemma 2.6.11, a finite immediate separable extension of $L$ of degree at least $p^2$ (Corollary 9.67.6).
2. Does $E = L(Z)$ have an immediate purely inseparable extension of degree $p$? By Lemma 9.53.11 this happens if and only if some $a \in E$ has $d_0 \le m$ with $d_0$ not attained. By Remark 9.53.15, $E^{1/p}/E$ has defect $p$, but the immediate step may lie above a ramified one. Example 9.53.12 excludes $a = cZ$ with $c$ a monomial, for E2 and E8. Settled for E2 and E8, and for every (S1) base that satisfies (SEP) and the condition (H2-bc) of Section 9.129: $E$ is algebraically maximal (Theorem 9.129.3 and Corollary 9.129.5), so it has no such extension.
3. Do data as in Corollary 9.44.9, with $\tau(F^\sharp) = 2$ and a center $\mu\theta$, exist when the $c_n$ lie in $\overline{\mathbb{F}}_p$, for example for the literal E2 and E8? By Remark 9.53.21 one would need $Y$ outside the intersection of the closures $\operatorname{cl}(\sigma w')$. Is $Y$ outside $\operatorname{cl}(\emptyset)$, and is $\operatorname{cl}(w') \cap \operatorname{cl}(w'')$ equal to $\operatorname{cl}(\emptyset)$ for two conjugate elements $w'$, $w''$ with generic $\alpha_n$? Remark 9.67.13 answers the first question: $Y \notin \operatorname{cl}(\emptyset)$. Over $\overline{\mathbb{F}}_p$, Theorem 9.67.10 gives uncountably many data with a center $\mu\theta \in F^h$ and parts 1 to 3 of Theorem 9.53.18, and they satisfy M when $\tau = 2$. For them, $\tau = 2$ is the statement $Y \notin \operatorname{cl}(z_\alpha)$, a question of exchange for $\operatorname{cl}$.
4. Is $E$ separable-algebraically maximal? Is $E$ algebraically maximal? The extensions of Proposition 9.53.22, part 5, and their composita in the cases of Proposition 9.53.10 become ramified over $E$. By Proposition 9.53.23, a positive answer to the first question excludes an immediate purely inseparable extension $E(\eta')/E$ of degree $p$ with $\eta' \notin \hat E$. Settled for E2 and E8, and for every (S1) base that satisfies (SEP) and the condition (H2-bc) of Section 9.129: $E$ is algebraically maximal (Theorem 9.129.3 and Corollary 9.129.5).
5. FIN on (O2). Theorem 9.53.5 is about all data over a base, and the data of its proof have $\tau \le 1$.
6. Whether some member of regime (A) lies in (O2).

### Exercises

1. Show that the defect $d$ of the Setting is multiplicative in towers and at least $1$. *Hint:* the degree and the index of the value groups are both multiplicative, and $e \le [L_2 : L_1]$ when the residue degree is $1$.
2. Let $N$ be a field of characteristic $p$, let $\eta \notin N$ with $\eta^p \in N$, and let $N'/N$ be finite separable. Show that $[N'(\eta) : N'] = p$. *Hint:* an element of $N'$ that is purely inseparable over $N$ lies in $N$.
3. Prove (PE). *Hint:* for $\pi \ne (a' - a)/(s - s')$, the element $a + \pi s$ has $[N(a, s) : N]$ distinct conjugates.
4. For E2, compute $f_3$ and check that it lies in the class $(1, 1)$. *Hint:* $f_3 - f_1 = \beta(-8 + 6\sqrt2) = -48 + 34\sqrt2$.
5. In Example 9.53.9, part 4, compute $\nu(\theta'_1)$ and check that it is not in $\Gamma$. *Hint:* $\nu(\theta'_1) = e_2/2 = (-9 + 5\sqrt2)/2$.
6. Check the identity $\varphi(\rho) = (c - c^p)\theta$ of Proposition 9.53.10 for $p = 2$ and $c \in \mathbb{F}_4 \setminus \mathbb{F}_2$, and decide which case of the proposition applies. *Hint:* $c - c^2 = 1$ for such $c$, so $v_c = w$.
7. Let $k'$ be a field, and let $C$ be an infinite set of elements of an extension of $k'$ with $\operatorname{trdeg}(k'(C)/k') = \infty$. Show that $C$ contains an infinite subset that is algebraically independent over $k'$. Explain how this is used in Proposition 9.53.20, part 4. *Hint:* a transcendence basis can be chosen inside $C$.
8. Let $U$ be a field with a nontrivial valuation, let $a \in U^{ac}$ with $a^p \in U^{sep}$, and let $\epsilon \in U$ with $\nu(\epsilon) > (p - 1)\nu(a)$. Show that every root $y$ of $X^p - \epsilon X - a^p$ has $\nu(y) = \nu(a)$ and $\nu(y - a) = (\nu(\epsilon) + \nu(a))/p$. *Hint:* compare the values of $y^p$, $\epsilon y$ and $a^p$, and use $(y - a)^p = \epsilon y$.

### What this section does not prove

1. It does not prove that (O2) is empty, and it does not find a field of (O2). Target T5 stays open.
2. It does not decide FIN at $B$ for all data over the bases E2 and E8, and it does not prove FIN on (O2).
3. It does not decide whether $L(Z)$ is algebraically maximal or separable-algebraically maximal, and it does not decide whether an immediate separable defect of $L$ that survives over $L(Z)$ comes from an independent Artin-Schreier defect. Section 9.129 decides the first question for E2 and E8, and for every (S1) base that satisfies (SEP) and the condition (H2-bc) of Section 9.129: $L(Z)$ is algebraically maximal (Theorem 9.129.3).
4. It does not find data with $\tau = 2$ and a center $\mu\theta$ when the $c_n$ lie in $\overline{\mathbb{F}}_p$, and it does not find a member of regime (A) in (O2).
5. It does not treat the roots $\theta^{(t)}$ of Theorem 9.44.2 with $w \in p\Gamma$ outside (S1) with (53.1), or with $t$ not of the form $cu^\gamma$.
6. It does not reprove the theorem of Ax, Sen and Tate (Theorem 9.17.15).

### The next step

The section reduces FIN over the one-class bases to the field $E = L(Z)$, and it shows that the data with $\tau = 2$ built so far all have M. Three steps are in order. First, decide item 2 of What stays open for E2: find an element of $E$ that satisfies the criterion of Lemma 9.53.11, or show that none exists. By Proposition 9.53.23 a positive answer also decides that $E$ is not separable-algebraically maximal. Second, for FIN on (O2), look for a finite extension $L'$ of $h(B)$ with $\operatorname{dist}(z, L') = \Lambda^{ac}$, which is enough by Theorem 9.53.2. Third, attack the exchange problem of Remark 9.53.21 for E2 with coefficients in $\overline{\mathbb{F}}_2$.

### Status

- Lemmas 9.53.1 and 9.53.11, Theorems 9.53.2, 9.53.5, 9.53.18 and 9.53.19, Corollaries 9.53.3 and 9.53.7, Propositions 9.53.6, 9.53.8, 9.53.10, 9.53.13, 9.53.14, 9.53.20, 9.53.22 and 9.53.23, Examples 9.53.9 and 9.53.12, Definition 9.53.16 and Remarks 9.53.4, 9.53.15, 9.53.17 and 9.53.21 are results of this project from the round 32 research notes. The referee report on those notes checked them and found no wrong mathematical statement.
- The section applies every repair of the report: the immediacy hypothesis in Corollary 9.53.3, part 3; the restriction of Proposition 9.53.8 to $t = cu^\gamma$; the title of Proposition 9.53.13; the one direction in Proposition 9.53.22, part 3, with the proof of the report; the restriction of Proposition 9.53.22, part 5, and of item 4 of What stays open; the wording after Corollary 9.53.7 and the sharpening in Proposition 9.53.20, part 4. The report also corrects a list of changed sections in the notes, which does not affect any statement here.
- The notes claimed that the Galois bound removes [Ax70] from part 2 of Proposition 9.17.9, and that the equality there still needs [Ax70]. The report found a gap in that route and showed that the density of $U^{sep}$ in $U^{ac}$ has an elementary proof. Section 9.17 now uses that proof in Lemma 9.17.8, part 2. The claim of the notes is left out, and Remark 9.53.4 has no sentence on Proposition 9.17.9.
- The notes include a script that rechecks the arithmetic of Example 9.53.9. The report reran these checks with an independent script and exact arithmetic. No proof rests on them, and the scripts are left out.
- The heuristic remarks of the notes are left out: a positive answer to the separable half of item 4 of What stays open, and a positive answer to item 3 for generic $\alpha_n$. These questions appear in What stays open.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea for FIN and one for the data. For FIN, an automorphism of $K^{ac}$ that fixes a field as close to $z$ as all of $K^{ac}$ keeps every distance to $z$, so it extends to a decomposition element, and it fixes $A(K)$. Combined with Krasner's lemma, which puts every immediate separable extension of $h(B)$ into some $A(B)$, this makes FIN a property of the base. For the data, generic coefficients make the two directions of the exchange problem visible through Lemma 9.9.1. The analysis of P uses only defect counting in towers and Hensel's lemma.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Theorem 9.53.2 and Remark 9.53.4 avoid it, and Section 9.17 now proves the density of $U^{sep}$ in $U^{ac}$ without it.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Theorem 3.2.15, the conjugacy of the extensions of a valuation to a normal extension, and Section 5.2, the henselization as the fixed field of the decomposition group, in Theorem 9.53.2.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the algebraic closedness of $\mathbb{M}$ and of the fields $\mathbb{M}_{k'}$, through Lemma 9.9.1 in Remark 9.53.17.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used as background only: the notion of an independent defect, through Definition 9.25.3, in Proposition 9.53.22.
- [Kuh10c] F.-V. Kuhlmann, Value groups, residue fields and bad places of rational function fields, Trans. Amer. Math. Soc. 356 (2004), arXiv 1003.5685. Not used. Remark 9.53.4 proves the case $Y = t_1$ of Proposition 9.16.15 and Corollary 9.16.16, part 2, without its Lemma 3.7.
