---
title: Completion
nodes: []
sources: [AM69, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Completion

In this section $R$ is a ring and $I$ is an ideal of $R$. The completion of $R$ with respect to $I$ is the ring of the compatible systems of residues modulo the powers of $I$. For $R = k[x]$ and $I = (x)$ it is the ring $k[[x]]$ of formal power series, and for $R = \mathbb{Z}$ and $I = (p)$ it is the ring $\mathbb{Z}_p$ of $p$-adic integers. The main results are that, for a Noetherian ring, completion is exact on finitely generated modules (Proposition 4.2.5), the completion is flat (Theorem 4.2.7), and the completion is Noetherian (Theorem 4.2.9).

*Why completion.* A singular point of a variety has a local ring, and the completion of this ring is a ring of formal power series modulo the equations of the variety (Section 4.3). In the completion we can do the computations of analysis without any question of convergence. We can take the square root of a unit, solve an implicit equation by the lemma of Hensel (Section 4.4) and change the coordinates by power series. So the completion shows the formal branches of a singularity, which the local ring does not show (Example 4.3.5). The structure theorem of Cohen (Section 4.4) says that a complete regular local ring that contains a field is a ring of power series. The methods of resolution use this form to write the equations of a singularity in coordinates. This section gives the general construction and the three properties of completion that make this passage possible: it is exact, it is flat and it keeps the Noetherian property.

### Inverse limits

An *inverse system* of abelian groups is a sequence of groups $A_1, A_2, \dots$ with homomorphisms $\theta_n : A_{n+1} \to A_n$. Its *inverse limit* is the group
$$\varprojlim A_n = \{(a_n) \in \textstyle\prod_n A_n : \theta_n(a_{n+1}) = a_n \text{ for each } n\}.$$
A map of inverse systems $(A_n) \to (B_n)$ is a sequence of homomorphisms $A_n \to B_n$ that commute with the maps $\theta_n$. It gives a homomorphism of the inverse limits. If the groups are rings or modules and the maps respect this structure, then the limit is a ring or a module.

**Definition 4.2.1.** Let $M$ be an $R$-module. The *$I$-adic completion* of $M$ is
$$\hat{M} = \varprojlim M / I^n M,$$
for the natural maps $M/I^{n+1} M \to M/I^n M$. The map $M \to \hat{M}$ sends $x$ to the system of its classes. Its kernel is $\bigcap_n I^n M$. The module $M$ is *complete* if this map is bijective. The completion $\hat{R}$ is a ring, and $\hat{M}$ is an $\hat{R}$-module.

In topological terms, the sets $x + I^n M$ are a basis of a topology on $M$, the $I$-adic topology. The map $M \to \hat{M}$ is injective if and only if this topology is Hausdorff, and $\hat{M}$ is the completion of $M$ for this topology in the sense of Cauchy sequences [AM69, Chapter 10]. We use only the algebraic definition.

**Example 4.2.2 (power series).** Let $S = R[X_1, \dots, X_r]$ and $J = (X_1, \dots, X_r)$. The ideal $J^n$ is spanned over $R$ by the monomials of degree at least $n$, so $S/J^n$ is the free $R$-module on the monomials of degree less than $n$. An element of $\varprojlim S/J^n$ is a sequence of polynomials $f_n$ of degree less than $n$ such that $f_{n+1}$ and $f_n$ have the same terms of degree less than $n$. This is the same as a formal power series. The product of the limit is the product of power series. Thus $\hat{S} = R[[X_1, \dots, X_r]]$. In the same way, the kernel of $R[[X_1, \dots, X_r]] \to S/J^n$ is the set of the power series with no term of degree less than $n$. Such a series is a sum $\sum_{|\alpha| = n} X^\alpha g_\alpha$ over the finitely many monomials of degree $n$, so the kernel is $J^n R[[X_1, \dots, X_r]]$. Thus $R[[X_1, \dots, X_r]]$ is complete for its $J$-adic topology. For $R = \mathbb{Z}$ and $I = (p)$, the completion is the ring $\mathbb{Z}_p = \varprojlim \mathbb{Z}/p^n$ of $p$-adic integers.

### Two lemmas on limits

**Lemma 4.2.3.** Let $0 \to (A_n) \to (B_n) \to (C_n) \to 0$ be maps of inverse systems such that each sequence $0 \to A_n \to B_n \to C_n \to 0$ is exact. Assume that each map $A_{n+1} \to A_n$ is surjective. Then the sequence $0 \to \varprojlim A_n \to \varprojlim B_n \to \varprojlim C_n \to 0$ is exact.

Lean: `Singularity.Algebra.injOn_invLimMap`, `Singularity.Algebra.exists_invLim_of_invLimMap_eq_zero`, `Singularity.Algebra.surjOn_invLimMap` (the limit is the set of the compatible families)

*Proof.* Exactness at the first two places follows from the definition of the limit as a subgroup of a product. We prove that $\varprojlim B_n \to \varprojlim C_n$ is surjective. Let $(c_n)$ be in $\varprojlim C_n$. We choose $b_n \in B_n$ with image $c_n$ and $\theta_n(b_{n+1}) = b_n$, by induction on $n$. Choose any $b_1$ over $c_1$. Assume that $b_n$ is chosen, and choose any $b' \in B_{n+1}$ over $c_{n+1}$. Then $\theta_n(b') - b_n$ maps to $\theta_n(c_{n+1}) - c_n = 0$ in $C_n$, so it is the image of some $a \in A_n$. Since $A_{n+1} \to A_n$ is surjective, $a$ is the image of some $a' \in A_{n+1}$. Let $b_{n+1} = b' - a'$, where we view $a'$ in $B_{n+1}$. Then $b_{n+1}$ maps to $c_{n+1}$, and $\theta_n(b_{n+1}) = \theta_n(b') - a = b_n$. $\square$

**Lemma 4.2.4.** Let $M$ be an $R$-module, and let $(M_n)$ and $(M'_n)$ be descending chains of submodules of $M$. Assume that $M'_n \subseteq M_n$ for each $n$, and that there is $c$ with $M_{n+c} \subseteq M'_n$ for each $n$. Then the natural map $\varprojlim M/M'_n \to \varprojlim M/M_n$ is bijective.

Lean: `Singularity.Algebra.bijOn_chainLimitMap` (the limit is the set of the compatible families)

*Proof.* Let $(x_n)$ be in $\varprojlim M/M'_n$ with image $0$. Fix $n$. The element $x_{n+c}$ has a representative $y \in M$, and the image of $x_{n+c}$ in $M/M_{n+c}$ is $0$, so $y \in M_{n+c} \subseteq M'_n$. Since $x_n$ is the class of $y$ in $M/M'_n$, we get $x_n = 0$. Thus the map is injective. Let $(y_n)$ be in $\varprojlim M/M_n$. Since $M_{n+c} \subseteq M'_n$, there is a natural map $M/M_{n+c} \to M/M'_n$. Let $x_n$ be the image of $y_{n+c}$. The elements $x_n$ are compatible, because the elements $y_n$ are. The composite map $M/M_{n+c} \to M/M'_n \to M/M_n$ is the natural map, so $x_n$ maps to $y_n$. Thus the map is surjective. $\square$

### Exactness

**Proposition 4.2.5.** Let $R$ be a Noetherian ring, let $I$ be an ideal and let $0 \to N \to M \to P \to 0$ be an exact sequence of finitely generated $R$-modules. Then the sequence of $I$-adic completions $0 \to \hat{N} \to \hat{M} \to \hat{P} \to 0$ is exact.

Lean: `Singularity.Algebra.adicCompletion_shortExact`

*Proof.* We view $N$ as a submodule of $M$, so that $P = M/N$. For each $n$ the sequence
$$0 \to N/(I^n M \cap N) \to M/I^n M \to P/I^n P \to 0$$
is exact, because $I^n P$ is the image of $I^n M$ in $P$. The maps $N/(I^{n+1}M \cap N) \to N/(I^n M \cap N)$ are surjective. By Lemma 4.2.3, the sequence of limits is exact. It remains to identify $\varprojlim N/(I^n M \cap N)$ with $\hat{N}$. By Corollary 4.1.6 there is $c$ with $I^{n+c} M \cap N \subseteq I^n N \subseteq I^n M \cap N$ for each $n$. Apply Lemma 4.2.4 to the chains $M'_n = I^n N$ and $M_n = I^n M \cap N$ of $N$. It gives that the natural map $\hat{N} \to \varprojlim N/(I^n M \cap N)$ is bijective. $\square$

The proof uses the Artin-Rees lemma in an essential way. In general the filtration $(I^n M \cap N)$ of $N$ is not the $I$-adic filtration of $N$, and the proof needs that both filtrations give the same limit.

**Theorem 4.2.6.** Let $R$ be a Noetherian ring, let $I$ be an ideal and let $M$ be a finitely generated $R$-module. Then the natural map $\hat{R} \otimes_R M \to \hat{M}$ is an isomorphism of $\hat{R}$-modules.

Lean: `Singularity.Algebra.exists_tensorProduct_equiv_adicCompletion`

*Proof.* For each $R$-module $M$, the map $\hat{R} \otimes_R M \to \hat{M}$ sends $a \otimes x$ to $a \cdot \hat{x}$, where $\hat{x}$ is the image of $x$ in $\hat{M}$. It is natural in $M$. For $M = R^n$ it is an isomorphism, because the completion of a finite direct sum is the direct sum of the completions. Now let $M$ be finitely generated, and take an exact sequence $0 \to K \to R^n \to M \to 0$. The module $K$ is finitely generated, because $R$ is Noetherian. Take a surjection $R^m \to K$. By Proposition 4.2.5, applied to the two short exact sequences, the sequence $\hat{R}^m \to \hat{R}^n \to \hat{M} \to 0$ is exact. The tensor product is right exact, so the sequence $\hat{R}^m \to \hat{R}^n \to \hat{R} \otimes_R M \to 0$ is exact. The natural maps give a map between the two sequences, and it is an isomorphism on the first two terms. Thus it is an isomorphism on the cokernels. $\square$

**Theorem 4.2.7.** Let $R$ be a Noetherian ring and let $I$ be an ideal. Then $\hat{R}$ is a flat $R$-module.

Lean: `Singularity.Algebra.flat_adicCompletion`

*Proof.* By [AM69, Proposition 2.19], it is sufficient to show that for each injective map $N \to M$ of finitely generated $R$-modules, the map $\hat{R} \otimes_R N \to \hat{R} \otimes_R M$ is injective. By Theorem 4.2.6 this map is the map $\hat{N} \to \hat{M}$, and it is injective by Proposition 4.2.5. $\square$

### The completion as a ring

**Proposition 4.2.8.** Let $R$ be a Noetherian ring, let $I$ be an ideal and let $\hat{R}$ be the $I$-adic completion. Then:

1. For each $n$, the kernel of the projection $\hat{R} \to R/I^n$ is $I^n \hat{R}$, so $\hat{R}/I^n \hat{R} \cong R/I^n$.
2. $(I\hat{R})^n = I^n \hat{R}$, and $\hat{R}$ is complete for its $I\hat{R}$-adic topology.
3. The ideal $I\hat{R}$ is contained in the Jacobson radical of $\hat{R}$.

Lean: `Singularity.Algebra.ker_evalₐ_eq_map_pow`, `Singularity.Algebra.adicCompletionQuotientPowAlgEquiv`, `Singularity.Algebra.map_pow_adicCompletion`, `Singularity.Algebra.isAdicComplete_map_adicCompletion`, `Singularity.Algebra.map_le_jacobson_adicCompletion` (for a finitely generated ideal, which covers the Noetherian case).

*Proof.* For 1, apply Proposition 4.2.5 to the sequence $0 \to I^n \to R \to R/I^n \to 0$. The module $R/I^n$ is killed by $I^k$ for $k \ge n$, so its completion is $R/I^n$, and the map $\hat{R} \to R/I^n$ is the projection to the $n$-th term. Its kernel is the image of the completion of $I^n$. By Theorem 4.2.6, this image is the image of $\hat{R} \otimes_R I^n \to \hat{R}$, and this is $I^n \hat{R}$.

For 2, the ideal $(I\hat{R})^n$ is generated by the products of $n$ elements of $I$, so it is $I^n \hat{R}$. By 1, the map $\hat{R} \to \varprojlim \hat{R}/I^n\hat{R} = \varprojlim R/I^n$ is the identity of $\hat{R}$, so $\hat{R}$ is complete.

For 3, let $x \in I\hat{R}$. We show that $1 - x$ is a unit. Let $s_n$ be the class of $1 + x + \dots + x^{n-1}$ in $\hat{R}/I^n\hat{R}$. Since $x^n \in I^n \hat{R}$, the classes $s_n$ are compatible, and by 2 they define an element $s \in \hat{R}$. For each $n$, $(1 - x)s \equiv 1 - x^n \equiv 1$ modulo $I^n \hat{R}$. By 2, $\bigcap_n I^n \hat{R} = 0$, so $(1 - x)s = 1$. Since $1 - xy$ is a unit for each $y \in \hat{R}$, the element $x$ is in the Jacobson radical [AM69, Proposition 1.9]. $\square$

**Theorem 4.2.9.** Let $R$ be a Noetherian ring and let $I$ be an ideal. Then the $I$-adic completion $\hat{R}$ is Noetherian. More exactly, if $a_1, \dots, a_r$ generate $I$, then $\hat{R}$ is a quotient of the ring of power series $R[[X_1, \dots, X_r]]$.

Lean: `Singularity.Algebra.exists_surjective_mvPowerSeries_adicCompletion`, `Singularity.Algebra.isNoetherianRing_adicCompletion`

*Proof.* Let $S = R[X_1, \dots, X_r]$, let $J = (X_1, \dots, X_r)$, and let $\psi : S \to R$ be the map of $R$-algebras with $\psi(X_i) = a_i$. Then $\psi(J^n) = I^n$. So $\psi$ gives surjective maps $S/J^n \to R/I^n$, and the kernel of $S/J^n \to R/I^n$ is $\psi^{-1}(I^n)/J^n$. Since $\psi(J^n) = I^n$, we have $\psi^{-1}(I^n) = \ker \psi + J^n$. Thus the kernel is $K_n = (\ker \psi + J^n)/J^n$, and the map $K_{n+1} \to K_n$ is surjective, because the image of $\ker \psi$ in $K_n$ is all of $K_n$. By Lemma 4.2.3, the map $\hat{S} \to \hat{R}$ is surjective. By Example 4.2.2, $\hat{S} = R[[X_1, \dots, X_r]]$. This ring is Noetherian by the basis theorem of Hilbert for power series [Mat, Section 3]. Thus $\hat{R}$ is Noetherian. $\square$

### Worked examples

**Example 4.2.10 ($p$-adic expansions).** By Example 4.2.2, an element of $\mathbb{Z}_3 = \varprojlim \mathbb{Z}/3^n$ is a compatible system of residues. Each residue modulo $3^n$ has a unique representative $a_0 + a_1 3 + \dots + a_{n-1}3^{n-1}$ with digits $a_i \in \{0, 1, 2\}$, and compatibility says that the digits do not change with $n$. So an element of $\mathbb{Z}_3$ is a series $\sum_{i \ge 0} a_i 3^i$.

*The inverse of $2$.* The residue $2$ is a unit modulo $3^n$, since $2$ is prime to $3$. Its inverses modulo $3, 9, 27, 81$ are $2, 5, 14, 41$: indeed $2 \cdot 2 = 1 + 3$, $2 \cdot 5 = 1 + 9$, $2 \cdot 14 = 1 + 27$ and $2 \cdot 41 = 1 + 81$. In general the inverse modulo $3^n$ is $(3^n + 1)/2 = 2 + 3 + 3^2 + \dots + 3^{n-1}$. Thus
$$\frac{1}{2} = 2 + 3 + 3^2 + 3^3 + \dots \quad \text{in } \mathbb{Z}_3.$$
*The element $-1$.* Since $3^n - 1 = 2(1 + 3 + \dots + 3^{n-1})$, we get $-1 = \sum_{i \ge 0} 2 \cdot 3^i$. The map $\mathbb{Z} \to \mathbb{Z}_3$ is injective by Corollary 4.1.9, but $\mathbb{Z}_3$ is much larger than $\mathbb{Z}$: it is uncountable, because the digits are arbitrary.

**Example 4.2.11 (completion kills the part away from $I$).** Let $k$ be a field, let $R = k[x]$, let $I = (x)$ and let $M = k[x]/(x^2(x - 1))$.

*Directly.* For $n \ge 2$ the greatest common divisor of $x^2(x - 1)$ and $x^n$ is $x^2$, so $M/I^n M = k[x]/(x^2(x - 1), x^n) = k[x]/(x^2)$. The maps of the inverse system are the identity for $n \ge 2$. Thus $\hat{M} = k[x]/(x^2)$, a vector space of dimension $2$, while $\dim_k M = 3$.

*By Theorem 4.2.6.* We have $\hat{R} = k[[x]]$ and $\hat{M} = k[[x]] \otimes_R M = k[[x]]/(x^2(x - 1))$. In $k[[x]]$ the element $x - 1$ is a unit, with inverse $-(1 + x + x^2 + \dots)$. So $\hat{M} = k[[x]]/(x^2) = k[x]/(x^2)$, as before.

*By Proposition 4.2.5.* The sequence $0 \to N \to M \to k[x]/(x^2) \to 0$ with $N = (x^2)/(x^2(x - 1)) \cong k[x]/(x - 1)$ is exact. By Example 4.1.13, $I^n N = N$ for each $n$, so $\hat{N} = 0$. The exact sequence of completions is $0 \to 0 \to \hat{M} \to k[x]/(x^2) \to 0$. Geometrically, $M$ lives on the two points $x = 0$ and $x = 1$ of the line, and the completion at $(x)$ keeps only the part at $x = 0$.

**Example 4.2.12 (a flat completion that is not faithfully flat).** Let $R = k[x]$ and $I = (x)$. By Theorem 4.2.7, $\hat{R} = k[[x]]$ is flat over $R$. But $k[[x]] \otimes_R k[x]/(x - 1) = k[[x]]/(x - 1) = 0$, since $x - 1$ is a unit of $k[[x]]$. So $k[[x]]$ is not faithfully flat over $k[x]$. Proposition 4.3.2 shows that this cannot happen for the completion of a local ring at its maximal ideal.

**Example 4.2.13 (the generators of $I$ in Theorem 4.2.9).** Let $R = k[x]$ and $I = (x^2)$, with the generator $a_1 = x^2$. The ideal $I^n = (x^{2n})$, so an element of $\hat{R} = \varprojlim k[x]/(x^{2n})$ is a sequence of polynomials $f_n$ of degree less than $2n$, such that $f_{n+1}$ and $f_n$ have the same terms of degree less than $2n$. As in Example 4.2.2 this is a power series, and $\hat{R} = k[[x]]$. The map of Theorem 4.2.9 is the map $k[x][[X]] \to k[[x]]$ with $X \mapsto x^2$, that is, $\sum_j f_j(x) X^j \mapsto \sum_j f_j(x) x^{2j}$. It is surjective, as the theorem says: for $g = \sum_i c_i x^i$ the series $\sum_j (c_{2j} + c_{2j+1}x) X^j$ maps to $g$. Its kernel contains $X - x^2$.

### Notes and references

Our treatment follows [AM69, Chapter 10]. Lemma 4.2.3 is [AM69, Proposition 10.2], Proposition 4.2.5 is [AM69, Proposition 10.12], Theorem 4.2.6 is [AM69, Proposition 10.13], Theorem 4.2.7 is [AM69, Proposition 10.14], and Proposition 4.2.8 is part of [AM69, Proposition 10.15]. Atiyah and Macdonald prove Theorem 4.2.9 with the associated graded ring [AM69, Theorem 10.26]. Matsumura gives the proof with power series in [Mat, Section 8]. In the Stacks project, the exactness of completion on finitely generated modules and the formula $\hat{M} = M \otimes_R \hat{R}$ are [Stacks, Tag 00MA], the flatness of $\hat{R}$ is [Stacks, Tag 00MB], and the Noetherian property of $\hat{R}$ is [Stacks, Tag 0316]. The ring $R[[x_1, \dots, x_n]]$ is Noetherian when $R$ is [Stacks, Tag 0306]. The completion of a ring that is not Noetherian need not be complete, and completion need not be exact for modules that are not finitely generated. We use the results only for Noetherian rings and finitely generated modules.

### Exercises

1. Show that the $(6)$-adic completion of $\mathbb{Z}$ is $\mathbb{Z}_2 \times \mathbb{Z}_3$. Deduce that the completion of a domain need not be a domain. Hint: by the Chinese remainder theorem, $\mathbb{Z}/6^n \cong \mathbb{Z}/2^n \times \mathbb{Z}/3^n$, and these isomorphisms are compatible with the maps of the inverse systems.
2. Show that an element $\sum_i a_i p^i$ of $\mathbb{Z}_p$ is a unit if and only if $a_0 \ne 0$. Show that $1/2 = 3 + 2 \cdot 5 + 2 \cdot 5^2 + 2 \cdot 5^3 + \dots$ in $\mathbb{Z}_5$. Hint: for the first claim use part 3 of Proposition 4.2.8 and [AM69, Proposition 1.9]. For the second claim check that $2(3 + 2 \cdot 5 + \dots + 2 \cdot 5^{n-1}) = 5^n + 1$, as in Example 4.2.10.
3. Let $(M_n)$ be a descending chain of submodules of $M$, and let $n_1 < n_2 < \dots$ be integers. Show that the natural map $\varprojlim M/M_n \to \varprojlim_j M/M_{n_j}$ is bijective. Deduce that the $I$-adic completion of a Noetherian ring depends only on the radical of $I$. Hint: for the first claim, an element of the second limit determines the class modulo $M_n$ for $n \le n_j$. For the second claim, a Noetherian ring has $(\sqrt{I})^m \subseteq I$ for some $m$, so $(\sqrt{I})^{mn} \subseteq I^n \subseteq (\sqrt{I})^n$.
4. Let $R = k[x, y]$ and $I = (x)$. Show that $\hat{R} = k[y][[x]]$, and that $\hat{R}$ is not a local ring. Hint: apply Example 4.2.2 with $k[y]$ in place of $R$. The ideals $(x, y)$ and $(x, y - 1)$ of $\hat{R}$ are distinct, and the quotient of $\hat{R}$ by each of them is $k$.
