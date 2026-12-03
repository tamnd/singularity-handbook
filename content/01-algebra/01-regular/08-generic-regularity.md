---
title: Generic regularity
nodes: [SG0000002R, SG0000002S, SG0000002T, SG0000002V, SG00000035, SG00000036, SG0000000K, SG0000000C]
sources: [Mat, AM69, Nag62, EGA4-7, Stacks, Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Generic regularity

Section 1.7 reduced the openness of the regular locus of a variety to one property: each domain $D$ of finite type over the field $k$ must have a nonempty open set of regular points. In this section we prove this property when $k$ has characteristic $0$, and then when $k$ is perfect. The method is classical. We write $D$, up to a localization, as a hypersurface $A[X]/(F)$ over a polynomial ring $A$, and then we use the Jacobian criterion for a hypersurface. As a corollary, the regular locus of an algebra of finite type over a field of characteristic $0$ is open (Theorem 1.8.10). The same method works over a perfect field, with a separating transcendence basis in place of the normalization lemma (Theorems 1.8.16 and 1.8.17).

*Why generic regularity.* A resolution works on the singular locus of a variety. Generic regularity shows that the singular locus of an integral variety is a proper closed subset, so it has a smaller dimension than the variety. The Jacobian criterion of this section is also the practical tool to compute singular loci, and the examples of this chapter and of Volume 4 use it. Theorem 1.8.23 and Theorem 1.8.25 compare regular and smooth varieties. Volume 2 works on smooth varieties over a field of characteristic $0$ (Volume 2, Section 2.1), and by Theorem 1.8.25 these are the regular varieties. Section 1.9 removes the hypothesis that the field is perfect, and Section 6.2 studies the derivations of an imperfect field that Example 1.8.19 uses.

A ring $A$ is *regular* when it is Noetherian and $A_\mathfrak{p}$ is a regular local ring for each prime $\mathfrak{p}$ of $A$. By Corollary 1.6.9, it is sufficient to examine the maximal ideals. A *derivation* of $A$ is an additive map $\partial : A \to A$ with $\partial(ab) = a \, \partial b + b \, \partial a$ for all $a, b \in A$.

### The Jacobian criterion for a hypersurface

**Lemma 1.8.1.** Let $\partial$ be a derivation of $A$ and let $I$ be an ideal of $A$. If $x \in I^2$, then $\partial x \in I$.

Lean: `Singularity.Algebra.derivation_mem_of_mem_sq`

*Proof.* The ideal $I^2$ is generated as an additive group by the products $ab$ with $a \in I$ and $b \in I$, and their multiples by elements of $A$. For $a, b \in I$ and $r \in A$ we have $\partial(rab) = ra \, \partial b + rb \, \partial a + ab \, \partial r$, and each term is in $I$. Since $\partial$ is additive, the claim follows. $\square$

**Proposition 1.8.2.** Let $A$ be a Noetherian ring, let $\mathfrak{q}$ be a prime ideal of $A$ such that $A_\mathfrak{q}$ is regular, and let $F \in \mathfrak{q}$. Let $\partial$ be a derivation of $A$ with $\partial F \notin \mathfrak{q}$. Then $A_\mathfrak{q}/F A_\mathfrak{q}$ is a regular local ring.

Lean: `Singularity.Algebra.isRegularLocalRing_quotient_of_derivation`

*Proof.* Let $\mathfrak{m} = \mathfrak{q} A_\mathfrak{q}$. By Proposition 1.2.6, it is sufficient to show that $F/1 \notin \mathfrak{m}^2$. Assume that $F/1 \in \mathfrak{m}^2 = \mathfrak{q}^2 A_\mathfrak{q}$. Then there is $s \notin \mathfrak{q}$ with $sF \in \mathfrak{q}^2$. By Lemma 1.8.1, $\partial(sF) = s \, \partial F + F \, \partial s$ is in $\mathfrak{q}$. Since $F \in \mathfrak{q}$, we get $s \, \partial F \in \mathfrak{q}$. This is a contradiction, because $s \notin \mathfrak{q}$, $\partial F \notin \mathfrak{q}$ and $\mathfrak{q}$ is prime. $\square$

**Corollary 1.8.3.** Let $A$ be a regular ring, let $F \in A$ and let $\partial$ be a derivation of $A$. Then the open set $D(\overline{\partial F})$ of $\operatorname{Spec} A/(F)$ is in $\operatorname{Reg}(A/(F))$.

Node: SG0000002R · Lean: `Singularity.Algebra.regularLocus_quotient_of_derivation`

*Proof.* A prime of $A/(F)$ has the form $\mathfrak{q}/(F)$ for a prime $\mathfrak{q} \supseteq (F)$ of $A$. If $\overline{\partial F} \notin \mathfrak{q}/(F)$, then $\partial F \notin \mathfrak{q}$. The proof of Lemma 1.7.6 does not use that $\mathfrak{p}$ is prime, so it gives $(A/(F))_{\mathfrak{q}/(F)} \cong A_\mathfrak{q}/F A_\mathfrak{q}$. This ring is regular by Proposition 1.8.2. $\square$

We use Corollary 1.8.3 in one case. Let $B$ be a regular ring and let $F \in B[X]$. The ring $B[X]$ is regular [Mat, Section 19], and $\partial = d/dX$ is a derivation of $B[X]$. Thus $D(\overline{F'})$ is in $\operatorname{Reg}(B[X]/(F))$, where $F'$ is the derivative of $F$. In Lean this is `Singularity.Algebra.regularLocus_adjoinRoot`.

### A conductor

**Lemma 1.8.4.** Let $R \subseteq S$ be rings and let $c \in R$ with $cS \subseteq R$. Let $P$ be a prime of $S$ with $c \notin P$, and let $\mathfrak{p} = P \cap R$. Then the natural map $R_\mathfrak{p} \to S_P$ is an isomorphism. In particular, if $\mathfrak{p} \in \operatorname{Reg}(R)$, then $P \in \operatorname{Reg}(S)$.

Lean: `Singularity.Algebra.isLocalization_atPrime_of_conductor`, `Singularity.Algebra.mem_regularLocus_of_conductor`

*Proof.* An element of $R \setminus \mathfrak{p}$ is not in $P$, so its image in $S_P$ is a unit. Thus the map exists. Let $s/t \in S_P$ with $t \notin P$. Then $cs$ and $ct$ are in $R$, and $ct \notin P$ because $P$ is prime. Thus $ct \notin \mathfrak{p}$, and $s/t = cs/ct$ is in the image. Let $r/u \in R_\mathfrak{p}$ map to $0$. Then $vr = 0$ in $S$ for some $v \notin P$. The element $cv$ is in $R \setminus \mathfrak{p}$, and $(cv) r = 0$. Thus $r/u = 0$ in $R_\mathfrak{p}$. $\square$

In the rest of the section, $A \subseteq D$ is an extension of domains, $D$ is a finite $A$-module and $A$ is integrally closed. We write $L$ for the fraction field of $A$ and $K$ for the fraction field of $D$. The extension $K/L$ is finite, because a set of generators of $D$ over $A$ spans $K$ over $L$.

**Lemma 1.8.5.** Assume that $K/L$ is separable. Then there is $z \in D$ with $K = L(z)$.

Lean: a step in the proof of `Singularity.Algebra.exists_ne_zero_basicOpen_subset_regularLocus`

*Proof.* By the theorem of the primitive element, $K = L(\alpha)$ for some $\alpha \in K$. Write $\alpha = y/t$ with $y, t \in D$ and $t \neq 0$. The element $t$ is integral over $A$. Take an equation $t^m + a_{m-1} t^{m-1} + \dots + a_0 = 0$ with $a_i \in A$ and $m$ as small as possible. Then $a_0 \neq 0$, because $D$ is a domain and $m$ is minimal. Thus $a = a_0$ is a nonzero element of $A$ of the form $a = ut$ with $u \in D$. Let $z = uy$. Then $z = a\alpha$, and $a$ is a nonzero element of $L$, so $L(z) = L(\alpha) = K$. $\square$

**Lemma 1.8.6.** Let $z \in D$ with $K = L(z)$. Then there is $c \neq 0$ in $A$ with $cD \subseteq A[z]$.

Lean: `Singularity.Algebra.exists_conductor`

*Proof.* Let $d \in D$. Since $z$ is algebraic over $L$, we have $L(z) = L[z]$. Thus $d = p(z)$ for a polynomial $p \in L[X]$. Take $b \neq 0$ in $A$ such that $bp$ has coefficients in $A$. Then $bd = (bp)(z)$ is in $A[z]$. Let $d_1, \dots, d_n$ generate $D$ as an $A$-module, and take $b_i \neq 0$ with $b_i d_i \in A[z]$. Let $c = b_1 \cdots b_n$. Then $c \neq 0$ and $c d_i \in A[z]$ for each $i$. Since $A[z]$ is an $A$-module, $cD \subseteq A[z]$. $\square$

**Lemma 1.8.7.** Let $z \in D$ with $K = L(z)$, and let $F$ be the minimal polynomial of $z$ over $L$. Then $F$ has coefficients in $A$, and $A[X]/(F) \cong A[z]$ by $X \mapsto z$. If $K/L$ is separable, then $F'(z) \neq 0$.

Lean: a step in the proof of `Singularity.Algebra.exists_ne_zero_basicOpen_subset_regularLocus`

*Proof.* Since $A$ is integrally closed and $z$ is integral over $A$, the polynomial $F$ has coefficients in $A$ [AM69, Proposition 5.15]. The map $A[X] \to A[z]$ is surjective. Let $g \in A[X]$ with $g(z) = 0$. Since $F$ is monic, we can divide in $A[X]$: $g = qF + r$ with $\deg r < \deg F$. Then $r(z) = 0$, and $r = 0$ by the minimality of $F$ over $L$. Thus the kernel is $(F)$. If $K/L$ is separable, then $F$ is separable, so $F$ and $F'$ have no common root and $F'(z) \neq 0$. $\square$

### Generic regularity

**Theorem 1.8.8.** Let $A \subseteq D$ be as above. Assume that $A$ is a regular ring and that $L$ has characteristic $0$. Then there is $f \neq 0$ in $D$ with $D(f) \subseteq \operatorname{Reg}(D)$.

Lean: `Singularity.Algebra.exists_ne_zero_basicOpen_subset_regularLocus`

*Proof.* Since $L$ has characteristic $0$, the extension $K/L$ is separable. Take $z$ as in Lemma 1.8.5, $c$ as in Lemma 1.8.6 and $F$ as in Lemma 1.8.7. Let $f = c F'(z)$. Then $f \neq 0$, because $D$ is a domain.

Let $P$ be a prime of $D$ with $f \notin P$. Then $c \notin P$ and $F'(z) \notin P$. By Lemma 1.8.4 with $R = A[z]$ and $S = D$, it is sufficient to show that $P \cap A[z]$ is in $\operatorname{Reg}(A[z])$. Under the isomorphism $A[z] \cong A[X]/(F)$ of Lemma 1.8.7, the prime $P \cap A[z]$ does not contain the image of $F'$. By Corollary 1.8.3, applied to the regular ring $A[X]$ and the derivation $d/dX$, this prime is in the regular locus. $\square$

**Theorem 1.8.9.** Let $k$ be a field of characteristic $0$ and let $D$ be a domain of finite type over $k$. Then there is $f \neq 0$ in $D$ with $D(f) \subseteq \operatorname{Reg}(D)$.

Node: SG0000002S · Lean: `Singularity.Algebra.exists_ne_zero_basicOpen_subset_regularLocus_of_field`

*Proof.* By the normalization lemma of Noether [AM69, Chapter 5, Exercise 16], [Stacks, Tag 00OY], there are elements $x_1, \dots, x_s$ of $D$ that are algebraically independent over $k$ such that $D$ is a finite module over $A = k[x_1, \dots, x_s]$. The ring $A$ is a polynomial ring over a field. Thus it is regular [Mat, Section 19], [Stacks, Tag 00OQ], and it is integrally closed, because it is a unique factorization domain. Its fraction field contains $k$, so it has characteristic $0$. Theorem 1.8.8 completes the proof. $\square$

**Theorem 1.8.10.** Let $k$ be a field of characteristic $0$ and let $R$ be an algebra of finite type over $k$. Then $\operatorname{Reg}(R)$ is open in $\operatorname{Spec} R$.

Node: SG0000002T · Lean: `Singularity.Algebra.isOpen_regularLocus_of_charZero`

*Proof.* The ring $R$ is Noetherian by the basis theorem of Hilbert. Let $\mathfrak{p}$ be a prime of $R$. Then $R/\mathfrak{p}$ is a domain of finite type over $k$. By Theorem 1.8.9, there is $f \neq 0$ in $R/\mathfrak{p}$ with $D(f) \subseteq \operatorname{Reg}(R/\mathfrak{p})$. The set $D(f)$ is open, and it contains the zero ideal because $f \neq 0$. Thus Theorem 1.7.7 applies. $\square$

**Example 1.8.11.** We use the method on the cuspidal cubic $D = k[x, y]/(y^2 - x^3)$ of Example 1.7.8, with $k$ of characteristic $0$. Let $A = k[x]$. Then $D = A[y]$, so we can take $z = y$ and $c = 1$. The minimal polynomial of $y$ is $F = Y^2 - x^3$, and $F'(y) = 2y$. Thus $f = 2y$. Since $2$ is a unit, $D(f) = D(y)$. A prime contains $y$ if and only if it contains $x$, because $y^2 = x^3$. Thus $D(f) = D(x)$, and this is the full regular locus, by Example 1.7.8. If $k$ has characteristic $2$, then $F' = 2Y = 0$ and the method gives nothing. In this case the extension $k(x, y)/k(x)$ is not separable, because $y/x$ is a square root of $x$.

### The regular locus of a scheme

**Theorem 1.8.12.** Let $k$ be a field of characteristic $0$ and let $X$ be a scheme that is locally of finite type over $k$. Then the regular locus of $X$ is open in $X$.

Node: SG0000002V · Lean: `Singularity.regularLocus_isOpen_of_charZero`

*Proof.* Let $x$ be a regular point of $X$, and let $U$ be an affine open set that contains $x$. Let $R = \Gamma(U, \mathcal{O}_X)$. Then $R$ is of finite type over $k$, and $U \cong \operatorname{Spec} R$. For $y \in U$ with prime $\mathfrak{p}_y$ of $R$, the local ring $\mathcal{O}_{X, y}$ is isomorphic to $R_{\mathfrak{p}_y}$. Thus $y$ is a regular point of $X$ if and only if $\mathfrak{p}_y \in \operatorname{Reg}(R)$. By Theorem 1.8.10, $\operatorname{Reg}(R)$ is open, so the set of the regular points of $U$ is open in $U$. Since $U$ is open in $X$, this set is an open neighbourhood of $x$ in the regular locus. $\square$

In Lean, the isomorphism $\mathcal{O}_{X, y} \cong R_{\mathfrak{p}_y}$ is `AlgebraicGeometry.IsAffineOpen.isLocalization_stalk`, and the comparison of the two regular loci is `Singularity.mem_regularLocus_iff_of_isAffineOpen`.

### Perfect fields

The proof of Theorem 1.8.8 uses only one property of characteristic $0$: the extension $K/L$ is separable. So the proof gives the next result with no change.

**Theorem 1.8.13.** Let $A \subseteq D$ be as above, with $A$ a regular ring, and assume that $K/L$ is separable. Then there is $f \neq 0$ in $D$ with $D(f) \subseteq \operatorname{Reg}(D)$.

Lean: `Singularity.Algebra.exists_ne_zero_basicOpen_subset_regularLocus_of_isSeparable`

Over a perfect field of characteristic $p$, the normalization lemma does not always give a separable extension $K/L$. We use a separating transcendence basis in its place, and for this we must first localize $D$. The next two lemmas let us do this.

**Lemma 1.8.14.** Let $A$ be a regular ring and let $S$ be a multiplicative subset of $A$. Then $S^{-1}A$ is a regular ring.

Lean: `Singularity.Algebra.isRegularRing_of_isLocalization`

*Proof.* The ring $S^{-1}A$ is Noetherian [AM69, Proposition 7.3]. Each prime of $S^{-1}A$ is $S^{-1}\mathfrak{p}$ for a prime $\mathfrak{p}$ of $A$ with $\mathfrak{p} \cap S = \emptyset$ [AM69, Proposition 3.11], and the local ring of $S^{-1}A$ at $S^{-1}\mathfrak{p}$ is isomorphic to $A_\mathfrak{p}$. This ring is regular, because $A$ is regular. $\square$

**Lemma 1.8.15.** Let $D$ be a domain, let $h \neq 0$ in $D$, and assume that there is $g \neq 0$ in $D_h$ with $D(g) \subseteq \operatorname{Reg}(D_h)$. Then there is $f \neq 0$ in $D$ with $D(f) \subseteq \operatorname{Reg}(D)$.

Lean: `Singularity.Algebra.exists_ne_zero_basicOpen_subset_regularLocus_of_away`

*Proof.* Write $g = a/h^m$ with $a \in D$. Then $a \neq 0$, and we let $f = ah$. Then $f \neq 0$, because $D$ is a domain. Let $P$ be a prime of $D$ with $f \notin P$. Then $h \notin P$, so $PD_h$ is a prime of $D_h$, and $D_P$ is isomorphic to the local ring of $D_h$ at $PD_h$. Also $a \notin P$, so $g \notin PD_h$. Thus $PD_h \in \operatorname{Reg}(D_h)$, and $D_P$ is regular. $\square$

**Theorem 1.8.16.** Let $k$ be a perfect field and let $D$ be a domain of finite type over $k$. Then there is $f \neq 0$ in $D$ with $D(f) \subseteq \operatorname{Reg}(D)$.

Node: SG00000035 · Lean: `Singularity.Algebra.exists_ne_zero_basicOpen_subset_regularLocus_of_perfectField`

*Proof.* The fraction field $K$ of $D$ is a finitely generated extension of $k$. Since $k$ is perfect, $K$ has a separating transcendence basis $t_1, \dots, t_s$ over $k$: the $t_i$ are algebraically independent over $k$, and $K$ is a finite separable extension of $k(t_1, \dots, t_s)$ [Mat, Section 26], [Stacks, Tag 030W]. Write $t_i = a_i/b$ with $a_i, b \in D$ and $b \neq 0$. By Lemma 1.8.15 it is sufficient to prove the theorem for $D_b$, which has the same fraction field and contains the $t_i$. So we can assume that $t_i \in D$.

Let $A_0 = k[t_1, \dots, t_s] \subseteq D$. It is a polynomial ring, because the $t_i$ are algebraically independent. Let $d_1, \dots, d_m$ generate $D$ as an algebra over $k$. Each $d_j$ is algebraic over $k(t_1, \dots, t_s)$, so after we clear the denominators, it satisfies an equation $c_j d_j^{n_j} + (\text{lower terms}) = 0$ with coefficients in $A_0$ and $c_j \neq 0$. Let $c = c_1 \cdots c_m$ and $A = (A_0)_c$. Then each $d_j$ is integral over $A$, so $D_c = A[d_1, \dots, d_m]$ is a finite $A$-module [AM69, Corollary 5.2]. The ring $A$ is regular by Lemma 1.8.14, because $A_0$ is regular [Stacks, Tag 00OQ]. It is integrally closed, because it is a localization of a unique factorization domain [AM69, Proposition 5.12]. The fraction field of $A$ is $L = k(t_1, \dots, t_s)$, and the fraction field of $D_c$ is $K$, so $K/L$ is separable. Theorem 1.8.13 gives $g \neq 0$ in $D_c$ with $D(g) \subseteq \operatorname{Reg}(D_c)$, and Lemma 1.8.15 completes the proof. $\square$

**Theorem 1.8.17.** Let $k$ be a perfect field.

1. Let $R$ be an algebra of finite type over $k$. Then $\operatorname{Reg}(R)$ is open in $\operatorname{Spec} R$.
2. Let $X$ be a scheme that is locally of finite type over $k$. Then the regular locus of $X$ is open in $X$.

Node: SG00000036 · Lean: `Singularity.regularLocus_isOpen_of_perfectField`, `Singularity.Algebra.isOpen_regularLocus_of_perfectField`

*Proof.* The proofs of Theorems 1.8.10 and 1.8.12 apply with no change, with Theorem 1.8.16 in place of Theorem 1.8.9. $\square$

A field of characteristic $0$ is perfect, so Theorem 1.8.17 contains Theorems 1.8.10 and 1.8.12. In the Lean library, `Singularity.regularLocus_isOpen_of_charZero` and `Singularity.regularLocus_isOpen_of_perfectField` are now corollaries of `Singularity.regularLocus_isOpen_of_field`, the case of an arbitrary field (Theorem 1.9.5).

**Remark 1.8.18 (imperfect fields).** Let $k$ be an imperfect field of characteristic $p$, and let $t \in k$ have no $p$-th root in $k$. The ring $D = k[x]/(x^p - t)$ is a field, so it is regular. But the extension $D/k$ is not separable, and the derivative of $x^p - t$ is $0$. So the method of this section gives nothing for $D$, even though $D$ is regular. Example 6.2.7 gives a regular curve over such a field that is not smooth. The regular locus of an algebra of finite type over an imperfect field is still open, because such an algebra is excellent [EGA4-7, Section 7.8], [Mat, Section 32]. Section 1.9 gives a proof that does not use the theory of excellent rings. It uses the descent of regularity along flat local homomorphisms [Mat, Theorem 23.7], [Stacks, Tag 00OF] and a finite purely inseparable extension of $k$, and it is in the Lean library.

Proposition 1.8.2 asks for a derivation of $A$, not for a $k$-linear derivation. Over an imperfect field this difference matters. A derivation that moves the constants can detect regularity where all the $k$-linear derivations fail. The next example shows this.

**Example 1.8.19 (the Jacobian criterion over $\mathbb{F}_p(t)$).** Let $p$ be an odd prime, let $k = \mathbb{F}_p(t)$, let $P = k[x, y]$, let $f = y^2 - x^p + t$ and let $A = P/(f)$. This is the curve of Example 6.2.7.

First we use the $k$-linear derivations $\partial/\partial x$ and $\partial/\partial y$. They give
$$\frac{\partial f}{\partial x} = -p x^{p-1} = 0, \qquad \frac{\partial f}{\partial y} = 2y.$$
Let $\mathfrak{n} = (x^p - t, y)$. This ideal is maximal, because $P/\mathfrak{n} = k[x]/(x^p - t)$ is a field, and it contains $f$. Both partial derivatives are in $\mathfrak{n}$. So the $k$-linear derivations do not show that $A$ is regular at $\mathfrak{n}$. In fact, no $k$-linear derivation $\partial$ of $P$ does, because $\partial f = (\partial y) \cdot 2y - (\partial x) \cdot p x^{p-1} = 2y \, \partial y$ is in $\mathfrak{n}$.

Now let $\partial_t$ be the derivation of $P$ that differentiates the coefficients with respect to $t$. That is, $\partial_t$ is the unique derivation of $P$ with $\partial_t x = \partial_t y = 0$ that extends the derivation $d/dt$ of $\mathbb{F}_p(t)$. It is a derivation of $P$, but it is not $k$-linear. It gives $\partial_t f = 1$. The ring $P$ is regular [Stacks, Tag 00OQ], so Corollary 1.8.3 shows that $D(1) = \operatorname{Spec} A$ is in $\operatorname{Reg}(A)$. Thus $A$ is regular. This is a second proof of the regularity in Example 6.2.7, and it is shorter than the first one.

The derivation $\partial_t$ does not survive a base change. Let $k' = k(a)$ with $a^p = t$. Each derivation $\partial$ of $k'[x, y]$ satisfies $\partial t = \partial(a^p) = p a^{p-1} \, \partial a = 0$. Over $k'$ we have $f = y^2 - (x - a)^p$, and $f$ is in the square of the maximal ideal $(x - a, y)$, because $p \ge 3$. So $A \otimes_k k'$ is not regular at this point, by Proposition 1.2.10. The derivation $\partial_t$ exists over $k$ because $t$ is not a $p$-th power in $k$, and this is the reason why the regularity of $A$ is not stable under the extension of the base field. Section 6.2 describes all the derivations of $k$ with the $p$-bases of $k$.

Lean: `Singularity.Algebra.isRegularRing_example_1_8_19`, `Singularity.Algebra.derivation_example_1_8_19_mem`, `Singularity.Algebra.pderiv_zero_example_1_8_19`, `Singularity.Algebra.example_1_8_19_baseChange_mem` (the derivation steps), `Singularity.Algebra.isMaximal_example_1_8_19`, `Singularity.Algebra.mem_span_example_1_8_19` (the maximality of $\mathfrak{n}$ and $f \in \mathfrak{n}$), `Singularity.Algebra.not_isRegularLocalRing_localization_example_1_8_19_baseChange` (the failure of regularity after base change).

### The Jacobian criterion for several equations

Proposition 1.8.2 has a form for several equations. The derivations must be compatible with the earlier equations, so that they descend to the quotients.

**Lemma 1.8.20.** Let $\partial$ be a derivation of $A$, and let $I$ be an ideal of $A$ with $\partial I \subseteq I$. Then there is a unique derivation $\bar\partial$ of $A/I$ with $\bar\partial \bar a = \overline{\partial a}$ for each $a \in A$. If $I = (S)$ for a set $S$, it is sufficient that $\partial s \in I$ for each $s \in S$.

Lean: `Singularity.Algebra.quotientDerivation`, `Singularity.Algebra.derivation_mem_span_of_forall`

*Proof.* If $a - b \in I$, then $\partial a - \partial b = \partial(a - b) \in I$. Thus $\bar\partial$ is well defined, and it is a derivation because $\partial$ is a derivation. For $I = (S)$, an element of $I$ is a sum $\sum r_j s_j$ with $r_j \in A$ and $s_j \in S$, and $\partial(r_j s_j) = r_j \, \partial s_j + s_j \, \partial r_j$ is in $I$. $\square$

**Proposition 1.8.21.** Let $A$ be a Noetherian ring, let $\mathfrak{q}$ be a prime ideal of $A$ such that $A_\mathfrak{q}$ is regular, and let $F_1, \dots, F_r \in \mathfrak{q}$. Let $\partial_1, \dots, \partial_r$ be derivations of $A$ with $\partial_i F_j = 0$ for $j < i$ and $\partial_i F_i \notin \mathfrak{q}$. Then $A_\mathfrak{q}/(F_1, \dots, F_r) A_\mathfrak{q}$ is a regular local ring.

Lean: `Singularity.Algebra.isRegularLocalRing_quotient_of_derivations`, `Singularity.Algebra.mem_regularLocus_quotient_of_derivations`

*Proof.* We use induction on $r$. For $r = 0$ there is nothing to prove. Let $r \ge 1$ and let $B = A/(F_1)$, with the prime $\bar{\mathfrak{q}} = \mathfrak{q}/(F_1)$. By Proposition 1.8.2 and Lemma 1.7.6, the ring $B_{\bar{\mathfrak{q}}} \cong A_\mathfrak{q}/F_1 A_\mathfrak{q}$ is regular. For $i \ge 2$ we have $\partial_i F_1 = 0$, so $\partial_i$ descends to a derivation $\bar\partial_i$ of $B$ by Lemma 1.8.20. The elements $\bar F_2, \dots, \bar F_r$ and the derivations $\bar\partial_2, \dots, \bar\partial_r$ satisfy the hypotheses in $B$. By induction, $B_{\bar{\mathfrak{q}}}/(\bar F_2, \dots, \bar F_r)$ is regular. This ring is isomorphic to $A_\mathfrak{q}/(F_1, \dots, F_r) A_\mathfrak{q}$. $\square$

**Corollary 1.8.22.** Let $k$ be a field, let $P = k[X_1, \dots, X_n]$, and let $F_1, \dots, F_r \in P$. Let $J$ be an $r \times r$ minor of the Jacobian matrix $(\partial F_i / \partial X_j)$. Then the open set $D(\bar J)$ of $\operatorname{Spec} P/(F_1, \dots, F_r)$ is in $\operatorname{Reg}(P/(F_1, \dots, F_r))$.

Node: SG0000000G · Lean: `Singularity.Algebra.regularLocus_quotient_of_jacobian`

*Proof.* Let $M$ be the $r \times r$ submatrix with $\det M = J$, with columns for the variables $X_{e(1)}, \dots, X_{e(r)}$. Let $\operatorname{adj} M$ be its adjugate, and let $\partial_i = \sum_l (\operatorname{adj} M)_{l i} \, \partial / \partial X_{e(l)}$. Then $\partial_i F_j$ is the entry $(j, i)$ of $M \operatorname{adj} M = J \cdot 1$. So $\partial_i F_j = 0$ for $j \ne i$ and $\partial_i F_i = J$. The ring $P$ is regular [Stacks, Tag 00OQ]. Let $\mathfrak{q} \supseteq (F_1, \dots, F_r)$ be a prime of $P$ with $J \notin \mathfrak{q}$. Proposition 1.8.21 and Lemma 1.7.6 show that $\mathfrak{q}/(F_1, \dots, F_r)$ is in the regular locus. $\square$

The corollary holds over each field, and the field need not be perfect. It gives the regularity of each smooth algebra over a field.

**Theorem 1.8.23.** Let $k$ be a field and let $S$ be a smooth $k$-algebra. Then $S$ is a regular ring. Let $X$ be a scheme with a smooth morphism $X \to \operatorname{Spec} k$. Then each local ring $\mathcal{O}_{X, x}$ is regular.

Node: SG0000000F · Lean: `Singularity.Algebra.isRegularRing_of_smooth`, `Singularity.regularLocus_eq_univ_of_smooth`

*Proof.* First assume that $S$ has a submersive presentation. That is, $S \cong P/(F_1, \dots, F_r)$ with $P = k[X_1, \dots, X_n]$, and for some variables $X_{e(1)}, \dots, X_{e(r)}$ the minor $J = \det(\partial F_i / \partial X_{e(j)})$ is a unit in $S$. A unit is in no prime ideal, so $D(\bar J) = \operatorname{Spec} S$, and $S$ is regular by Corollary 1.8.22. Now let $S$ be smooth, and let $\mathfrak{p}$ be a prime of $S$. There is $f \notin \mathfrak{p}$ such that $S_f$ has a submersive presentation. This is the local structure of smooth algebras, and in Mathlib it is `Algebra.IsSmoothAt.exists_notMem_isStandardSmooth`. Then $S_f$ is regular, and $S_\mathfrak{p}$ is a localization of $S_f$ at a prime ideal. Thus $S_\mathfrak{p}$ is regular. For the scheme $X$, let $U$ be an affine open set with $x \in U$. The ring $\mathcal{O}_X(U)$ is a smooth $k$-algebra, and $\mathcal{O}_{X, x}$ is its localization at the prime of $x$. $\square$

The converse needs a perfect field. Over an imperfect field it fails, as Remark 1.8.18 shows. The proof of the converse uses a property of ideals with a regular quotient.

**Lemma 1.8.24.** Let $P$ be a regular local ring with maximal ideal $\mathfrak{m}$, and let $I$ be an ideal of $P$ such that $P/I$ is a regular local ring. Then $I \cap \mathfrak{m}^2 \subseteq \mathfrak{m} I$.

Node: SG0000000F · Lean: `Singularity.Algebra.inf_maximalIdeal_sq_le_mul`

*Proof.* We use induction on $\dim P$. First assume that $I \subseteq \mathfrak{m}^2$. Then $\mathfrak{m}$ and $\mathfrak{m}/I$ have the same images in $\mathfrak{m}/\mathfrak{m}^2$, so a minimal set of generators of $\mathfrak{m}/I$ lifts to a set of generators of $\mathfrak{m}$ by Nakayama's lemma [Stacks, Tag 00DV]. Thus $\dim P \le \dim P/I$. If $I$ contains an element $x \ne 0$, then $x$ is not a zero divisor because $P$ is a domain, and $\dim P/I \le \dim P/(x) = \dim P - 1$. This is a contradiction, so $I = 0$ and the claim is clear. Now assume that $x \in I$ and $x \notin \mathfrak{m}^2$. Then $P' = P/(x)$ is a regular local ring of dimension $\dim P - 1$ by Proposition 1.2.6 [Mat, Theorem 14.2], with maximal ideal $\mathfrak{m}' = \mathfrak{m}/(x)$. Also $P'/IP' = P/I$. By induction, $IP' \cap \mathfrak{m}'^2 \subseteq \mathfrak{m}' IP'$. Let $z \in I \cap \mathfrak{m}^2$. Then $z = y + ax$ with $y \in \mathfrak{m} I$ and $a \in P$. Thus $ax = z - y \in \mathfrak{m}^2$. If $a$ is a unit, then $x \in \mathfrak{m}^2$, which is false. So $a \in \mathfrak{m}$, and $ax \in \mathfrak{m} I$. Thus $z \in \mathfrak{m} I$. $\square$

Lemma 1.8.24 says that a minimal set of generators of $I$ is part of a regular system of parameters of $P$. This is the form of [Mat, Theorem 14.2] that we need.

**Theorem 1.8.25.** Let $k$ be a perfect field and let $S$ be a $k$-algebra of finite type. If $S$ is a regular ring, then $S$ is smooth over $k$. Thus $S$ is smooth over $k$ if and only if $S$ is a regular ring.

Node: SG0000000F · Lean: `Singularity.Algebra.smooth_of_isRegularRing`, `Singularity.Algebra.smooth_iff_isRegularRing`

*Proof.* It is sufficient to show that $S$ is smooth at each prime $\mathfrak{p}$ of $S$. Write $S = A/I$ with $A = k[X_1, \dots, X_n]$, and let $\mathfrak{q}$ be the inverse image of $\mathfrak{p}$ in $A$. Put $P = A_\mathfrak{q}$, with maximal ideal $\mathfrak{m}$, and let $\kappa$ be the residue field of $S_\mathfrak{p}$. The map $P \to S_\mathfrak{p}$ is surjective with kernel $I_\mathfrak{q}$. The ring $P$ is regular, because $A$ is a regular ring [Stacks, Tag 00OQ]. It is formally smooth over $k$, and $\Omega_{P/k}$ is free. The field $\kappa$ is a finitely generated extension of the perfect field $k$, so it is separable over $k$ and formally smooth over $k$. The cotangent criterion for formal smoothness applies to a surjection from $P$ onto a local ring with a formally smooth residue field. In Mathlib it is `Algebra.FormallySmooth.iff_injective_cotangentComplexBaseChange_residueField`. First apply it to $P \to \kappa$, with kernel $\mathfrak{m}$. Because $\kappa$ is formally smooth, the map $\kappa \otimes \mathfrak{m} \to \kappa \otimes \Omega_{P/k}$ is injective. The ring $S_\mathfrak{p}$ is regular, so Lemma 1.8.24 gives $I_\mathfrak{q} \cap \mathfrak{m}^2 \subseteq \mathfrak{m} I_\mathfrak{q}$. Thus the map $\kappa \otimes I_\mathfrak{q} \to \kappa \otimes \mathfrak{m}$ is injective. The composite $\kappa \otimes I_\mathfrak{q} \to \kappa \otimes \Omega_{P/k}$ is therefore injective, and the criterion for $P \to S_\mathfrak{p}$ shows that $S_\mathfrak{p}$ is formally smooth over $k$. Since $S$ is of finite presentation over $k$, $S$ is smooth at $\mathfrak{p}$. The converse direction is Theorem 1.8.23. $\square$

The proof of Lemma 1.8.24 and the first half of the proof of Theorem 1.8.25 work over any base ring. In Lean this is `Singularity.Algebra.formallySmooth_of_isRegularLocalRing`. The perfect field is used only to make $\kappa$ formally smooth over $k$. The scheme form follows. Let $X$ be a scheme that is locally of finite type over a perfect field $k$, and assume that each local ring of $X$ is regular. Smoothness is local on $X$, so it is sufficient to show that $\mathcal{O}_X(V)$ is smooth over $k$ for each affine open set $V$. Each prime of $\mathcal{O}_X(V)$ comes from a point of $V$, so $\mathcal{O}_X(V)$ is a regular ring, and Theorem 1.8.25 applies. In Lean this is `Singularity.smooth_of_regularLocus_eq_univ`, and with Theorem 1.8.23 it gives `Singularity.smooth_iff_regularLocus_eq_univ`.

**Example 1.8.26.** Theorem 1.8.25 is false without the hypothesis that $k$ is perfect. Let $p$ be a prime, let $k = \mathbb{F}_p(t)$ and let $f = X^p - t \in k[X]$. By Example 6.1.4, $t$ is not a $p$-th power in $k$. Then $f$ is irreducible. Indeed, let $L$ be a field that contains $k$ and a root $b$ of $f$. Then $f = (X - b)^p$ in $L[X]$. A monic factor of $f$ in $k[X]$ of degree $d$ with $0 < d < p$ is $(X - b)^d$, and its coefficient at $X^{d-1}$ is $-db$. Since $d$ is a unit in $k$, this gives $b \in k$ and $t = b^p$, which is false. Thus $k' = k[X]/(f)$ is a field. Let $s \in k'$ be the class of $X$, and let $S = k'[Y]$.

The ring $S$ is of finite type over $k$, because $s$ and $Y$ generate it. It is a principal ideal domain and not a field. Thus $\dim S = 1$, and the local ring of $S$ at each nonzero prime is a discrete valuation ring. So $S$ is a regular ring. But $S$ is not smooth over $k$. Assume that $S$ is formally smooth over $k$. Let $B = k[X]/(f^2)$ and let $I = fB$. Then $I^2 = 0$ and $B/I = k'$. The map $S \to k'$ with $Y \mapsto 0$ is a map of $k$-algebras $S \to B/I$, so it lifts to a map of $k$-algebras $\psi : S \to B$. The element $\psi(s)$ maps to $s$ in $B/I$, so $\psi(s)$ is the class of $X + cf$ for some $c \in k[X]$. Since $s^p = t$, we have $(X + cf)^p - t \in (f^2)$ in $k[X]$. In characteristic $p$, $(X + cf)^p - t = f + c^p f^p$. Since $p \ge 2$, this gives $f \in (f^2)$. This is false, because $f$ is not zero and not a unit. $\square$

The geometric form is the affine line over $k'$, a regular curve over $k$ that is not smooth over $k$. In the proof of Theorem 1.8.25, the perfect field is used only to make the residue field $\kappa$ formally smooth over $k$. Here the residue field $k'$ of each closed point $Y - a$ with $a \in k'$ is not formally smooth over $k$. The argument above with $k'$ in place of $S$ proves this fact.

Node: SG0000000C · Lean: `Singularity.exists_regular_not_smooth`

### Worked examples

**Example 1.8.27 (the cusp in positive characteristic).** Let $k$ be a perfect field of characteristic $p > 0$, and let $D = k[x, y]/(y^2 - x^3)$, the cusp of Example 1.7.8. By Example 1.7.8, $\operatorname{Reg}(D) = D(x)$. We follow the proof of Theorem 1.8.16. It chooses a separating transcendence basis of $K = k(x, y)$ over $k$, and the right choice depends on $p$.

1. Let $p \ne 2$. Take $t_1 = x$, $A = k[x]$ and $z = y$. Then $D = A[y]$, so $c = 1$. The minimal polynomial of $y$ over $k(x)$ is $F = Y^2 - x^3$, and $F' = 2Y$. So $K/k(x)$ is separable, and $f = 2y$. Since $2$ is a unit, $D(f) = D(y)$. A prime contains $y$ if and only if it contains $x$, so $D(f) = D(x)$. This works also for $p = 3$, although then $x$ is not separable over $k(y)$, because the minimal polynomial $X^3 - y^2$ of $x$ over $k(y)$ has derivative $3X^2 = 0$.
2. Let $p = 2$. Then $t_1 = x$ fails, as Example 1.8.11 shows. Take $t_1 = y$ and $A = k[y]$. Then $D = A[x]$, and $x$ is a root of the monic polynomial $F = X^3 - y^2 \in A[X]$. The polynomial $F$ is irreducible over $k(y)$. Indeed, it has degree $3$, so a factorization has a factor of degree $1$, and $F$ then has a root $r \in k(y)$. Then $r^3 = y^2$, and the order of $y$ in the two sides gives $3 \operatorname{ord}_y(r) = 2$, which is impossible. So $F$ is the minimal polynomial of $x$, $D \cong A[X]/(F)$ and $c = 1$. In characteristic $2$ we have $F' = 3X^2 = X^2$, so $F'(x) = x^2 \ne 0$, and $K/k(y)$ is separable. Thus $f = x^2$ and $D(f) = D(x)$.

In both cases the method finds the full regular locus.

**Example 1.8.28 (the Jacobian criterion with two equations).** Let $k$ be a field of any characteristic, let $P = k[x, y, z]$, let $F_1 = z$ and $F_2 = y^2 - x^3$. Then $P/(F_1, F_2) \cong k[x, y]/(y^2 - x^3)$ is the cusp of Example 1.7.8, embedded in $\mathbb{A}^3_k$. The Jacobian matrix has the rows $(0, 0, 1)$ and $(-3x^2, 2y, 0)$, with the columns for $x$, $y$ and $z$. Its $2 \times 2$ minors are
$$J_{xy} = 0 \cdot 2y - 0 \cdot (-3x^2) = 0, \qquad J_{xz} = 0 \cdot 0 - 1 \cdot (-3x^2) = 3x^2, \qquad J_{yz} = 0 \cdot 0 - 1 \cdot 2y = -2y.$$
By Corollary 1.8.22, $D(\bar J_{xz}) \cup D(\bar J_{yz})$ is in the regular locus. If $p \ne 2, 3$, this set is $D(x) \cup D(y) = D(x)$. If $p = 3$, then $J_{xz} = 0$, and the set is $D(y) = D(x)$. If $p = 2$, then $J_{yz} = 0$, and the set is $D(x^2) = D(x)$. So in each characteristic Corollary 1.8.22 gives the full regular locus $D(x)$.

Now let $S = k[x, y]/(xy - 1)$. For $F = xy - 1$ we have $\partial F/\partial y = x$, and $x$ is a unit in $S$ with inverse $y$. So $S$ has a submersive presentation with $r = 1$, and $S$ is smooth over $k$ and regular by Theorem 1.8.23. In the same way, let $k$ have characteristic different from $2$ and let $S = k[x, y]/(x^2 + y^2 - 1)$. The two minors are $2x$ and $2y$, and $x \cdot 2x + y \cdot 2y = 2$ in $S$. So no prime of $S$ contains both minors, and $D(2x) \cup D(2y) = \operatorname{Spec} S$. By Corollary 1.8.22, $S$ is regular.

**Example 1.8.29 (a smooth algebra over a perfect field).** Let $k = \mathbb{F}_3$, let $f = x^2 + 1 \in k[x]$ and let $S = k[x]/(f)$. The squares in $\mathbb{F}_3$ are $0$ and $1$, so $-1$ is not a square, and $f$ is irreducible. Thus $S \cong \mathbb{F}_9$ is a field, and it is a regular ring. Theorem 1.8.25 says that $S$ is smooth over $k$, and we can see this directly. We have $f' = 2x$, and in $S$
$$x \cdot 2x = 2x^2 = 2 \cdot (-1) = -2 = 1.$$
So $f'$ is a unit of $S$ with inverse $x$, and $S$ has a submersive presentation. In general, let $k$ be a perfect field of characteristic $p$ and let $f \in k[x]$ be irreducible. If $f' = 0$, then $f = g(x^p)$, and since each coefficient of $g$ is a $p$-th power, $f = h^p$ for some $h \in k[x]$. This contradicts the irreducibility of $f$. So $f' \ne 0$ and $\deg f' < \deg f$. Since $f$ is irreducible, $f$ and $f'$ have no common factor, so $f'$ is a unit in $k[x]/(f)$. In Example 1.8.26 the field is not perfect, $f = X^p - t$ and $f' = 0$.

### The Lean proof

The results of this section are in `Singularity/Algebra/Jacobian.lean`, `Singularity/Algebra/JacobianSeveral.lean`, `Singularity/Algebra/SmoothRegular.lean`, `Singularity/Scheme/SmoothRegular.lean`, `Singularity/Algebra/RegularSmooth.lean`, `Singularity/Scheme/RegularSmooth.lean`, `Singularity/Algebra/RegularNotSmooth.lean`, `Singularity/Algebra/GenericRegular.lean`, `Singularity/Algebra/GenericRegularPerfect.lean` and `Singularity/Scheme/RegularLocus.lean`. In Lean, $D$ is a ring with an algebra structure over $A$, and the condition $A \subseteq D$ is the class `FaithfulSMul A D`. The fraction fields are `FractionRing A` and `FractionRing D`, with the algebra structure `FractionRing.liftAlgebra`.

The proof of Theorem 1.8.8 uses these Mathlib results: `Field.exists_primitive_element` for the primitive element, `Ideal.under_ne_bot_of_algebraic_mem` for the element $a$ of Lemma 1.8.5, `IsLocalization.integerNormalization_spec` to clear the denominators in Lemma 1.8.6, `minpoly.isIntegrallyClosed_eq_field_fractions` for Lemma 1.8.7 and `minpoly.equivAdjoin` for the isomorphism $A[X]/(F) \cong A[z]$. Theorem 1.8.9 uses `exists_finite_inj_algHom_of_fg` for the normalization lemma and `MvPolynomial.isRegularRing_of_isRegularRing` for the regularity of $A$. The derivation $d/dX$ is `Polynomial.derivative'`. The proof of Theorem 1.8.16 uses `exists_isTranscendenceBasis_and_isSeparable_of_perfectField` of Mathlib for the separating transcendence basis. All the theorems of this section use only the three standard axioms of Lean.

### Notes and references

The Jacobian criterion in the form of Proposition 1.8.2 is in [Mat, Section 30], where Matsumura uses derivations to give criteria for regularity. The reduction to a hypersurface by a primitive element and a conductor is the classical proof that a variety in characteristic $0$ is smooth on a dense open set. Nagata used the criterion of Section 1.7 to prove that the regular locus is open for many rings [Nag62], and Grothendieck proved it for each algebra of finite type over a field, over $\mathbb{Z}$ or over a complete Noetherian local ring, because these rings are excellent [EGA4-7, Section 7.8], [Stacks, Tag 07QS]. The Stacks project proves that a smooth algebra over a field is regular in [Stacks, Tag 00TT], and that smoothness and regularity agree at a prime with a separable residue field in [Stacks, Tag 00TV]. Over a perfect field each residue field is separable, so [Stacks, Tag 00TV] contains Theorem 1.8.25.

### Exercises

1. Let $k$ be a field of characteristic different from $2$, and let $A = k[x, y, z]/(x^2 + y^2 + z^2)$. Show that $\operatorname{Reg}(A)$ is the complement of the point $(x, y, z)$. Hint: by Corollary 1.8.22 with the minors $2x$, $2y$ and $2z$, the set $D(x) \cup D(y) \cup D(z)$ is in $\operatorname{Reg}(A)$. At the origin, $x^2 + y^2 + z^2$ is in the square of the maximal ideal, so Proposition 1.2.10 applies.
2. Let $k$ be a perfect field of characteristic $p \ge 3$, and let $D = k[x, y]/(y^2 - x^p)$. Show that $\operatorname{Reg}(D) = D(y) = D(x)$. Compare this with Example 1.8.19, where the curve $y^2 - x^p + t$ over $\mathbb{F}_p(t)$ is regular at each point. Hint: $\partial/\partial y$ gives $2y$. A prime contains $y$ if and only if it contains $x$. At $(x, y)$ the polynomial $y^2 - x^p$ is in $(x, y)^2$. Over $k(a)$ with $a^p = t$, the curve of Example 1.8.19 becomes $y^2 - (x - a)^p = 0$, which is of the form of this exercise after the change of variable $x \mapsto x - a$.
3. Show that the hypothesis $c \notin P$ in Lemma 1.8.4 is necessary. Let $k$ be a field, let $R = k[t^2, t^3] \subseteq S = k[t]$, let $c = t^2$ and let $P = tS$. Show that $cS \subseteq R$, that $c \in P$, and that $R_\mathfrak{p}$ is not isomorphic to $S_P$ for $\mathfrak{p} = P \cap R$. Hint: $R \cong k[x, y]/(y^2 - x^3)$ with $x = t^2$ and $y = t^3$, and $\mathfrak{p} = (t^2, t^3)$. By Example 1.7.8, $R_\mathfrak{p}$ is not regular, but $S_P$ is a discrete valuation ring.
