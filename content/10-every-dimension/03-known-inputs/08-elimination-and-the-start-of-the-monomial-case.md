---
title: "Elimination and the start of the monomial case"
nodes: []
sources: [BV10, Vil07, Vil08, KM16, Kaw07, KM10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Elimination and the start of the monomial case

This section states the known input G3.12: the reduction to the monomial case in every dimension, by the elimination of Villamayor and by Step 1 of the program of Kawanoue and Matsuki. The book cites it and does not prove it. In Lean, G3.12 is the field `monomialCase` of the structure `Singularity.General.KnownInputs` (tamnd/singularity-lean#1260). It is a named proposition, `Singularity.General.MonomialCaseReduction`, with a follow-up issue for the statement: tamnd/singularity-lean#1252. No node of the map treats G3.12 yet.

### Elimination

Let $V$ be a smooth variety over a perfect field. Villamayor works with differential Rees algebras on $V$: graded subalgebras $\mathcal{G} = \bigoplus_s I_s W^s$ of $\mathcal{O}_V[W]$ that are closed under differential operators. The singular locus $\operatorname{Sing} \mathcal{G}$ is the set of points where each $I_s$ has order at least $s$. For a smooth projection $\beta \colon V \to V'$ of relative dimension 1 that is transversal to $\mathcal{G}$, there is an elimination algebra $\mathcal{R}_{\mathcal{G}, \beta}$ on $V'$. It is built from the symmetric functions of the roots of a universal polynomial. It satisfies $\beta(\operatorname{Sing} \mathcal{G}) = \operatorname{Sing} \mathcal{R}_{\mathcal{G}, \beta}$, and it commutes with permissible transformations [Vil07], [Vil08]. In characteristic 0 it is the coefficient ideal. In characteristic $p$ it plays the role of the coefficient ideal, but it does not determine $\mathcal{G}$.

**Theorem 3.8.1 (G3.12, reduction to the monomial case by elimination).** In every dimension and every characteristic, a sequence of permissible transformations reduces each simple differential Rees algebra $\mathcal{G}$ to the monomial case: along the top locus, the elimination algebra is a monomial in the exceptional divisors times a power of $W$, that is $\mathcal{R} = M W^s$.

Lean: part of the named proposition `Singularity.General.MonomialCaseReduction` (#1252).

Status: known (cited). The reference is Bravo and Villamayor [BV10, Theorem 10.1]. The function that drives the reduction is upper semicontinuous, and it stratifies the locus of highest multiplicity.

### Step 1 of Kawanoue and Matsuki

Kawanoue and Matsuki work with idealistic filtrations: sets of pairs $(f, a)$ of a function $f$ and a level $a \in \mathbb{Q}$, closed under the obvious operations, under Hasse-Schmidt differential operators and under radicals [Kaw07], [KM10]. Their program has two steps. Step 1 reduces the general case to the monomial case. Step 2 treats the monomial case.

**Theorem 3.8.2 (G3.12, Step 1 of Kawanoue and Matsuki).** Step 1 of the program of Kawanoue and Matsuki, the reduction of the resolution of an idealistic filtration to the monomial case, holds in every dimension.

Lean: part of the named proposition `Singularity.General.MonomialCaseReduction` (#1252).

Status: known (cited). The references are Kawanoue and Matsuki [KM16], arXiv 1205.4556 and arXiv 1507.05195. The abstract of 1507.05195 says: "While we have established Step 1 in arbitrary dimension, Step 2 becomes very subtle and difficult in positive characteristic." The book cites the theorem as the abstract states it. Step 2 is done in dimension 3, in a local form, in 1205.4556.

### What remains: the monomial case

After Theorems 3.8.1 and 3.8.2, what remains in dimension $n$ is the monomial case. In the language of Villamayor it is the passage from the monomial case to the strong monomial case, where $\mathcal{G}$ itself, and not only its elimination algebra, is a monomial along the top locus. The strong monomial case gives a resolution by a combinatorial argument. The passage is known only for schemes of dimension 2, and in dimension 3 in a local form. In characteristic 0 the monomial case is the end of the algorithm. In characteristic $p$ the difference between $\mathcal{G}$ and $M W^s$ is a purely inseparable problem of the type $z^{p^e} + g$, with $g$ controlled by $M$. For $e = 1$ it is close to the problem of Cossart for $z^p + g$. Chapter 10 starts here.

### Use in the tree

- Theorems 3.8.1 and 3.8.2 are the start of target G10.5: the open part of the invariant route is the monomial case.

### Notes and references

- [BV10] A. Bravo and O. Villamayor, Singularities in positive characteristic, stratification and simplification of the singular locus, Adv. Math. 224 (2010) 1349 to 1418, arXiv 0807.4308. Used: Theorem 10.1.
- [Vil07] O. Villamayor, Hypersurface singularities in positive characteristic, Adv. Math. 213 (2007), arXiv math/0606796.
- [Vil08] O. Villamayor, Elimination with applications to singularities in positive characteristic, Publ. RIMS 44 (2008), arXiv 0712.3733.
- [Kaw07] H. Kawanoue, Toward resolution of singularities over a field of positive characteristic, Part I, Publ. RIMS 43 (2007), arXiv math/0607009.
- [KM10] H. Kawanoue and K. Matsuki, Toward resolution of singularities over a field of positive characteristic, Part II, arXiv math/0612008.
- [KM16] H. Kawanoue and K. Matsuki, Resolution of singularities of an idealistic filtration in dimension 3 after Benito-Villamayor, arXiv 1205.4556, and A new strategy for resolution of singularities in the monomial case in positive characteristic, arXiv 1507.05195.
