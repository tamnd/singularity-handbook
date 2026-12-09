---
title: Complete local rings
nodes: [SG0V10030S, SG0000000P, SG0V10030T, SG0V10030V]
sources: [Coh46, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Complete local rings

Local computations in this book take place in completions. A complete regular local ring containing a field is a power series ring over a copy of its residue field, a coefficient field. When the residue field is perfect this copy is unique. When it is imperfect there are many, they are parametrized by lifts of a $p$-basis of the residue field, and none of them need contain the ground field $k$. This is why the later chapters, in particular Chapter 18, work with ring homomorphisms of complete local rings rather than with homomorphisms of $k$-algebras.

**Definition 3.5.1 (coefficient field).** Let $(A, \mathfrak m, \kappa)$ be a complete Noetherian local ring. A *coefficient field* of $A$ is a subring $C \subseteq A$ that is a field and such that the composite $C \to A \to \kappa$ is bijective.

Node: SG0V10030S · Lean: `Singularity.Algebra.IsCoefficientField`

For a field $k$, the subfield $k \subseteq k[[x_1, \dots, x_n]]$ of constants is a coefficient field. In $A = \mathbb F_p(t)[[x]]$ the constants $\mathbb F_p(t)$ form one coefficient field; another is the image of the ring map $\mathbb F_p(t) \to A$, $f(t) \mapsto f(t + x)$, which is well defined because a nonzero polynomial $g(t + x)$ has constant term $g(t) \ne 0$ and is a unit of $A$. This second field contains $t + x$ and, as Example 3.5.5 shows, not $t$. A non-example is $\mathbb F_p(t^p) \subseteq A$: it is a field, but it maps onto the proper subfield $\mathbb F_p(t^p)$ of $\kappa = \mathbb F_p(t)$.

**Theorem 3.5.2 (Cohen [Coh46], [Mat, Theorem 28.3]).** Let $(A, \mathfrak m, \kappa)$ be a complete Noetherian local ring containing a field.

(a) $A$ has a coefficient field. If $C$ is a coefficient field and $\mathfrak m = (x_1, \dots, x_m)$, the map $C[[X_1, \dots, X_m]] \to A$, $X_i \mapsto x_i$, is surjective; so $A$ is a quotient of $\kappa[[X_1, \dots, X_m]]$.

(b) If $A$ is regular of dimension $m$ and $x_1, \dots, x_m$ is a regular system of parameters, this map is an isomorphism for every coefficient field $C$, and $A \cong \kappa[[X_1, \dots, X_m]]$.

Node: SG0000000P · Lean: `Singularity.cohen_structure`

Theorem 3.5.2 is A.1.3 of Appendix A. In characteristic $p$ the existence part of (a) is Theorem 3.5.3(a) below, which also describes all coefficient fields.

**Theorem 3.5.3 (coefficient fields through lifts).** Let $(A, \mathfrak m, \kappa)$ be a complete Noetherian local ring of characteristic $p$, let $B$ be a $p$-basis of $\kappa$, and let $\beta \colon B \to A$ be a family of lifts, that is $\beta(b) + \mathfrak m = b$ for all $b \in B$.

(a) There is a unique coefficient field $C(\beta)$ of $A$ containing $\beta(B)$.

(b) The map $\beta \mapsto C(\beta)$ is a bijection from the set of families of lifts of $B$ to the set of coefficient fields of $A$.

(c) If $\kappa$ is perfect, $A$ has exactly one coefficient field.

(d) Let $A$ be regular with regular system of parameters $u_1, \dots, u_N$, let $C, C'$ be coefficient fields and $\sigma \colon C \to C'$ the isomorphism with $\sigma(c) + \mathfrak m = c + \mathfrak m$. Then
$$\sum_\gamma c_\gamma u^\gamma \longmapsto \sum_\gamma\sigma(c_\gamma)u^\gamma\qquad(c_\gamma \in C)$$
is a ring automorphism of $A$ that fixes $u_1, \dots, u_N$, maps $C$ onto $C'$, and induces the identity on $\kappa$.

Node: SG0V10030T · Lean: in parts, below

Lean: for a $p$-basis of any cardinality, and for $A$ complete and separated for the $\mathfrak m$-adic topology. Part (a) is `Singularity.IsPBasisSet.existsUnique_isCoefficientField`, and part (b) is the bijection `Singularity.IsPBasisSet.coefficientFieldEquiv`, with `Singularity.IsPBasisSet.mem_coefficientFieldEquiv`. The forms for a finite $p$-basis are `Singularity.IsRingPBasis.existsUnique_isCoefficientField` and `Singularity.IsRingPBasis.coefficientFieldEquiv`. Part (c) is Volume 1, Theorem 4.4.4: a coefficient field exists by `Singularity.Algebra.exists_ringHom_residue_section_of_perfectRing` and is unique by `Singularity.Algebra.IsCoefficientField.eq`. Part (d) is `Singularity.Algebra.exists_ringEquiv_coefficientField_change`.

*Proof.* (a) We construct ring maps $s_j \colon \kappa \to A/\mathfrak m^j$ for $j \ge 1$, compatible under the projections, with $s_1 = \mathrm{id}_\kappa$ and $s_j(b) = \beta(b) + \mathfrak m^j$. Given $s_j$, apply Lemma 3.2.11 to the ring $A/\mathfrak m^{j+1}$, the ideal $\mathfrak m^j/\mathfrak m^{j+1}$, whose square is zero, the map $\varphi_0 = s_j$ and the lifts $\beta(b) + \mathfrak m^{j+1}$. It gives a unique ring map $s_{j+1}$ lifting $s_j$ with $s_{j+1}(b) = \beta(b) + \mathfrak m^{j+1}$. Since $A$ is complete, the $s_j$ define a ring map $s \colon \kappa \to \varprojlim A/\mathfrak m^j = A$ with $s(x) + \mathfrak m = x$ and $s(b) = \beta(b)$. Being a ring map out of a field, $s$ is injective, and $C(\beta) = s(\kappa)$ is a coefficient field containing $\beta(B)$.

Let $C'$ be a coefficient field with $\beta(B) \subseteq C'$, and let $s' \colon \kappa \to C' \subseteq A$ be the inverse of the bijection $C' \to \kappa$. Then $s'$ is a ring map with $s'(x) + \mathfrak m = x$, and $s'(b) = \beta(b)$, because $\beta(b) \in C'$ reduces to $b$. By induction on $j$ and the uniqueness in Lemma 3.2.11, $s' \bmod \mathfrak m^j = s_j$ for all $j$. So $s' = s$ and $C' = C(\beta)$.

(b) For a coefficient field $C$ let $\beta_C(b)$ be the unique element of $C$ reducing to $b$. Then $\beta_C$ is a family of lifts and $C(\beta_C) = C$ by the uniqueness in (a). Conversely $\beta_{C(\beta)} = \beta$, since $\beta(b) \in C(\beta)$ reduces to $b$ and $C(\beta) \to \kappa$ is injective. So the two maps are inverse to each other.

(c) If $\kappa$ is perfect, $B = \emptyset$ by Theorem 3.2.3, there is exactly one family of lifts, and (b) gives exactly one coefficient field.

(d) By Theorem 3.5.2(b), the maps $C[[X]] \to A$ and $C'[[X]] \to A$, $X_i \mapsto u_i$, are isomorphisms. The map $C[[X]] \to C'[[X]]$ applying $\sigma$ to the coefficients is a ring isomorphism. The composite $A \cong C[[X]] \to C'[[X]] \cong A$ is the map in the statement, so it is a ring automorphism of $A$; it fixes the $u_i$ and maps $C$ onto $C'$. An element $\sum c_\gamma u^\gamma$ reduces to $c_0 + \mathfrak m$, and its image reduces to $\sigma(c_0) + \mathfrak m = c_0 + \mathfrak m$, so the induced map on $\kappa$ is the identity. $\square$

The construction is the same as that of the Taylor map in Theorem 3.3.5, with $K[[T]]$ replaced by $A$. If $A = \kappa[[X]]$ and $\kappa$ has finite $p$-basis $B$, the coefficient field $C(\beta)$ for $\beta(b) = b + X_b$ is the image of the absolute Taylor map $T_B$ of Definition 3.3.2. Part (c) recovers, for a perfect residue field, the classical fact that the coefficient field is unique.

The ground field of a scheme need not lie in any coefficient field of a completed local ring. The following example is the smallest instance: a closed point of the affine line over $k = \mathbb F_p(s)$ whose residue field is inseparable over $k$.

**Proposition 3.5.4 (the ground field need not lie in a coefficient field).** Let $k = \mathbb F_p(s)$, $\pi = y^p - s \in k[y]$ and $R = k[y]_{(\pi)}$. Then $R$ is a discrete valuation ring with uniformizer $\pi$ and residue field $\kappa = k(\bar y) = \mathbb F_p(\bar y)$, and no coefficient field of $\hat R$ contains $k$.

Node: SG0V10030V · Lean: in parts, below

Lean: $R$ is a discrete valuation ring by `Singularity.Algebra.isDiscreteValuationRing_groundLocalRing`, with uniformizer $\pi$ by `Singularity.Algebra.maximalIdeal_groundLocalRing`, and no coefficient field of $\hat R$ contains $k$ by `Singularity.Algebra.not_forall_mem_coefficientField_groundCompletion`. Its proof, `Singularity.Algebra.not_mem_coefficientField_of_eq_pow_sub`, uses the square of the maximal ideal of $\hat R$ in place of the valuation $v$. The residue field is isomorphic to $\mathbb F_p(t)$ by `Singularity.Algebra.residueFieldGroundEquiv`, built from `Singularity.Algebra.groundResidueHom_bijective`; it sends $\bar y$ to $t$ by `Singularity.Algebra.residueFieldGroundEquiv_residue_X` and $c \in k$ to $c^p$ by `Singularity.Algebra.residueFieldGroundEquiv_residue_C`, so $\kappa = k(\bar y) = \mathbb F_p(\bar y)$.

*Proof.* Since $s \notin k^p$, the polynomial $T^p - s$ is irreducible over $k$ by Proposition 3.1.4(b). So $(\pi)$ is a nonzero prime ideal of the principal ideal domain $k[y]$, and $R$ is a discrete valuation ring with uniformizer $\pi$. Its residue field is $k[y]/(\pi) = k(\bar y)$, and $s = \bar y^p$ there, so $\kappa = \mathbb F_p(s, \bar y) = \mathbb F_p(\bar y)$. The completion $\hat R$ is a complete discrete valuation ring with the same uniformizer and residue field; let $v$ be its normalized valuation, so $v(\pi) = 1$.

Suppose $C$ is a coefficient field of $\hat R$ with $k \subseteq C$. Let $c \in C$ be the element reducing to $\bar y$. Then $c^p \in C$ reduces to $\bar y^p = \bar s$, and so does $s \in k \subseteq C$. Since $C \to \kappa$ is injective, $c^p = s$. Hence in $\hat R$
$$\pi = y^p - s = y^p - c^p = (y - c)^p.$$
Since $\pi \ne 0$, $v(\pi) = p\,v(y - c)$ is divisible by $p$, contradicting $v(\pi) = 1$. $\square$

Coefficient fields of $\hat R$ exist by Theorem 3.5.3. For example $\kappa$ has the $p$-basis $\{\bar y\}$, and $C(\beta)$ for $\beta(\bar y) = y$ contains $y$ and $y^p = s + \pi$, but not $s$.

**Example 3.5.5 (a moved coefficient field).** Let $A = \mathbb F_p(t)[[x]]$, with residue field $\kappa = \mathbb F_p(t)$ and $p$-basis $\{t\}$. For the lift $\beta(t) = t$ the coefficient field $C(\beta)$ is the field of constants $\mathbb F_p(t)$. Consider the lift $\beta(t) = t + x$. The map
$$\theta \colon \mathbb F_p(t) \to A,\qquad f(t) \mapsto f(t + x) = \sum_{i \ge 0}D^{(i)}f(t)\,x^i,$$
is the Taylor map of Example 3.3.10 followed by the substitution $X \mapsto x$. It is a ring map with $\theta(f) \equiv f \pmod x$ and $\theta(t) = t + x$, so its image is a coefficient field containing $\beta(t)$, and by Theorem 3.5.3(a) it is $C(\beta)$. For instance
$$\theta(t^{-1}) = \sum_{i \ge 0}(-1)^it^{-1-i}x^i,\qquad \theta(t^{p+1}) = t^{p+1} + t^px + tx^p + x^{p+1}.$$
The element $t$ is not in $C(\beta)$. Suppose $t = g(t + x)$ for some $g \in \mathbb F_p(t)$. The constant terms give $g(t) = t$, so $g$ is the identity and $g(t + x) = t + x$; the coefficients of $x$ give $0 = 1$, a contradiction. So $C(\beta)$ does not contain the constants, although it maps isomorphically onto the same residue field.

The isomorphism $\sigma \colon \mathbb F_p(t) \to C(\beta)$ compatible with reduction is $\theta$, and with $u = x$ the automorphism of Theorem 3.5.3(d) is
$$\sum_ic_i(t)\,x^i \longmapsto \sum_ic_i(t + x)\,x^i.$$
It fixes $x$, sends $t$ to $t + x$, and its inverse sends $t$ to $t - x$. It is a ring automorphism of $A$ that is not $\mathbb F_p(t)$-linear for the constant coefficient field. This is the phenomenon that leads Chapter 18 to use ring homomorphisms of complete local rings rather than homomorphisms of $k$-algebras.
