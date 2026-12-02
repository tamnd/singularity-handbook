---
title: The theorems
nodes: [SG0000001D, SG0000001V, SG0000001F, SG0000001C]
sources: [Abh56s, Abh66, Cut09, CP08, CP09, CP19, Zar40, Zar44, Lip78, CJS20, Kol20, BMP20, Hau10, Cos87, Moh96, Hir64, Nag62, EGA4-7, dJ96, Tem13, Nar83, AM69]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The theorems

In this section we state the theorems on the resolution of threefolds in characteristic $p > 0$, in the order in which they were proved. We prove nothing here. The proofs are long. The proof of Abhyankar fills a book and several papers, and each of the papers of Cossart and Piltant is long too. The later sections of this volume explain the main ideas of the proofs, and they prove the steps that fit in a textbook.

*Motivation.* In characteristic 0 each variety has a resolution, by the theorem of Hironaka [Hir64]. Many results use a resolution: the computation of cohomology, the definition of invariants of singularities, and the construction of regular models are examples. In characteristic $p > 0$ the proof of Hironaka does not work. The main reason is the failure of maximal contact, which Section 1.2 explains. In characteristic 0 the points of maximal multiplicity of a hypersurface lie, near each of them, in a regular hypersurface, and this hypersurface lowers the dimension of the problem by one. In characteristic 2 the threefold $x^2 + y z^3 + z w^3 + y^7 w = 0$ of Narasimhan [Nar83] has a curve of points of multiplicity 2 through the origin, and no regular hypersurface germ at the origin contains this curve (Example 1.2.8). So the dimensions in which resolution is known in characteristic $p$ are a basic limit for many methods. At present this limit is dimension 3. Resolution of varieties of dimension 4 in characteristic $p$ is open. This section states what is known in dimension 3, and it says which hypotheses each theorem needs.

The three theorems below have different strengths. The theorem of Abhyankar is the first result, with conditions on $p$ and on the variety. The theorems of Cossart and Piltant remove these conditions, and the last one also treats arithmetic schemes. The theorem on local uniformization is the local statement from which the others come. A reader who wants only the statements can read this section and Section 4.2. A reader who wants the proofs should continue with Section 1.2, which gives the plan of each proof.

### Resolution

We use the definition of a resolution of Volume 0, Definition 2.1.5. A *resolution* of a scheme $X$ is a proper morphism $\pi \colon Y \to X$ with $Y$ regular, which is an isomorphism over the regular locus $\operatorname{Reg}(X)$, such that $\pi^{-1}(\operatorname{Reg}(X))$ is dense in $Y$. For a prime $p$ and $n \ge 0$, the statement $\mathrm{Res}(p, n)$ of Volume 0, Definition 2.2.1, says that each variety of dimension at most $n$ over a field of characteristic $p$ has a resolution. A *threefold* is a variety of dimension 3.

*The words of the statements.* We collect the other definitions that the theorems of this chapter use, with the place where each one is made precise.

1. *Varieties.* A *variety* over a field $k$ is a reduced scheme with a separated morphism of finite type to $\operatorname{Spec} k$ (Volume 0, Definition 2.1.4). It need not be irreducible. Its dimension is the dimension of the topological space.
2. *Regular and singular points.* A point $x$ of a locally Noetherian scheme $X$ is *regular* if the local ring $\mathcal{O}_{X,x}$ is a regular local ring, that is, $\dim_\kappa \mathfrak{m}/\mathfrak{m}^2 = \dim \mathcal{O}_{X,x}$ (Volume 1, Definition 1.2.1). The set of regular points is the regular locus $\operatorname{Reg}(X)$ (Volume 0, Definition 2.1.2), and its complement is the singular locus $\operatorname{Sing}(X)$.
3. *Quasi-excellent schemes.* A Noetherian ring is *quasi-excellent* if it is a G-ring and J-2 (Volume 1, Definition 5.2.7), and a scheme is quasi-excellent if it has an open cover by spectra of quasi-excellent rings (Volume 1, Definition 5.3.1). Each ring of finite type over a field, over $\mathbb{Z}$ or over a complete Noetherian local ring is excellent (Volume 1, Corollary 5.2.9). So each variety is quasi-excellent.
4. *Strict normal crossings.* A divisor on a regular scheme has *strict normal crossings* if its components are regular and, at each point, the local equations of the components through the point are part of a regular system of parameters (Volume 4, Definition 3.1.2, where the same notion is called simple normal crossings).
5. *Multiplicity of a hypersurface.* Let $Z$ be a regular scheme, let $X = V(h)$ be a hypersurface, and let $x \in X$. The *multiplicity* of $X$ at $x$ is the order $\operatorname{ord}_x h$, the largest $e$ with $h \in \mathfrak{m}_x^e$ in $\mathcal{O}_{Z,x}$ (Volume 1, Definition 3.2.1). Section 1.2 says why this agrees with the Samuel multiplicity. For $m \ge 1$ the *locus of multiplicity $m$* is the set of points $x$ with $\operatorname{ord}_x h \ge m$. If $m$ is the multiplicity at a point $x_0$, the *equimultiple locus* of $X$ at $x_0$ is the set of points near $x_0$ where the multiplicity is $m$.
6. *Permissible centers.* A closed subscheme $Y \subseteq X$ is *permissible* if $Y$ is regular and $X$ is normally flat along $Y$ (Volume 4, Definition 3.1.1). For the hypersurfaces of Theorem 1.2.6 Cossart and Piltant use this form: an integral closed subscheme $Y$ with generic point $y$ is *Hironaka-permissible at* $x \in Y$ if $Y$ is regular at $x$ and the multiplicity of $X$ at $y$ equals the multiplicity at $x$ [CP19, Definition 2.20]. A *local Hironaka-permissible blowup* is the localization of the blowup in such a center at a point of the exceptional divisor [CP19, Section 2.2].
7. *The $p$-degree of a field.* For a field $k$ of characteristic $p$, the set $k^p$ of $p$th powers is a subfield, and $[k : k^p]$ is the degree of $k$ over it. It is 1 if and only if $k$ is perfect. It is $p^n$ for a field finitely generated of transcendence degree $n$ over a perfect field (Volume 1, Proposition 6.2.5). Exercise 1 gives a field with $[k : k^p] = \infty$.

The resolution of curves is classical: the normalization of a curve is regular (Volume 1, Theorem 2.5.6). The resolution of surfaces is Theorem 2.2.1 of Volume 4, the theorem of Lipman [Lip78]. Before Lipman, Abhyankar had proved the resolution of algebraic surfaces in characteristic $p$, through the local uniformization of surfaces [Abh56s]. In dimension 3 the first result is again due to Abhyankar.

### The theorem of Abhyankar

**Theorem 1.1.1 (Abhyankar).** Let $k$ be an algebraically closed field of characteristic $p$ with $p \ne 2, 3, 5$, and let $V$ be a projective variety of dimension 3 over $k$. Then there are a nonsingular projective variety $W$ and a birational morphism $\varphi \colon W \to V$ that is an isomorphism over the nonsingular locus of $V$.

Lean: none yet

The proof is in the book [Abh66] on the embedded resolution of surfaces and in several papers of Abhyankar [Cut09]. We state the theorem in the form of [Cut09, Theorem 1.1], which keeps the hypotheses of Abhyankar. Cutkosky writes that the proof of Abhyankar has 508 pages. The hardest part is the embedded resolution of surfaces in a nonsingular threefold, which Section 1.2 states as Theorem 1.2.2.

Cutkosky gave a new proof of Theorem 1.1.1 in [Cut09]. His proof is much shorter than the proof of Abhyankar. Cutkosky writes that it could have been written in 1967, as it uses only methods known at that time. For the embedded resolution of surfaces it follows the algorithm of Levi, with the invariant of Hironaka and the weak transform of an ideal instead of the strict transform. Section 1.2 gives the plan.

*Remark (the hypotheses of Theorem 1.1.1).* The proofs of [Abh66] and [Cut09] are written under these hypotheses, and each hypothesis has a visible role in the plan of Section 1.2.

1. *The condition on $p$.* The field has characteristic $p \ge 7$. Theorem 1.2.1 gives a projective model whose points have multiplicity at most $3! = 6$, and Step 3 of Section 1.2 resolves a point of multiplicity $m$ only when $m < p$. So the method needs $6 < p$. For $p \in \{2, 3, 5\}$ a point of multiplicity $m$ with $p \le m \le 6$ can remain on the model of Theorem 1.2.1. Then $m! = 0$ in $k$, and Proposition 1.2.5 does not apply. For $m = p$ Example 2.3.5 shows that no regular hypersurface can replace it.
2. *The field.* The field is algebraically closed. The constructions of Theorem 1.2.1 use projections from points and general linear subspaces of a projective space, and the local arguments of Step 3 use rational points and the Jacobian criterion over a perfect field. Theorem 1.1.2 shows that the result holds over each field, but its proof is different.
3. *Projectivity.* The variety is projective, because Theorem 1.2.1 works with an embedding in a projective space, and the patching of Step 4 works with projective models, as in the method of Zariski. For a variety that is not projective, Theorem 1.1.3 gives a resolution, and by the lemma of Chow each variety is birational to a projective one.

The conclusion of Theorem 1.1.1 does not say that $\varphi$ is a sequence of blowups in regular centers, and it does not give an embedded resolution.

### The theorems of Cossart and Piltant

Cossart and Piltant removed the conditions on $p$ and on the field. Their first two papers [CP08, CP09] treat threefolds over a field $k$ of characteristic $p > 0$ with $[k : k^p] < \infty$. A perfect field has this property, and so does a finitely generated extension of a perfect field. For such a field they prove the resolution of each quasi-projective threefold [CP09]. Their third paper [CP19] removes the condition on the field, and it also treats the arithmetic case.

**Theorem 1.1.2 (Cossart-Piltant).** Let $p$ be a prime. Each variety of dimension at most 3 over a field of characteristic $p$ has a resolution. That is, $\mathrm{Res}(p, 3)$ holds for each $p$.

Node: SG0000001D · Lean: `Singularity.ResolutionInDim` (the statement only)

For a quasi-projective variety over a field $k$ with $[k : k^p] < \infty$, the theorem is the main result of [CP08, CP09]. The statement is the Theorem on page 1839 of [CP09], and [CP19, Section 1] cites it in this form. The first paper [CP08] reduces the resolution of threefolds to local uniformization on Artin-Schreier and purely inseparable coverings of regular threefolds, as its title says. The second paper [CP09] proves this local uniformization. Two steps of [CP08] that [CP19] reuses are the principalization of ideal sheaves on a regular threefold [CP08, Proposition 4.2], which [CP19, Proposition 4.4] extends to each regular excellent scheme of dimension 3, and the descent of local uniformization from the Henselization of a finitely generated algebra of dimension 3 [CP08, Proposition 9.1], which [CP19, Section 4.1] adapts to complete local domains. For an arbitrary field of characteristic $p$, it is a case of the next theorem, since a variety is quasi-excellent.

**Theorem 1.1.3 (Cossart-Piltant).** Let $X$ be a reduced separated Noetherian scheme that is quasi-excellent and has dimension at most 3. Then there is a proper birational morphism $\pi \colon X' \to X$ with these properties.

1. $X'$ is regular.
2. $\pi$ induces an isomorphism $\pi^{-1}(\operatorname{Reg} X) \to \operatorname{Reg} X$.
3. $\pi^{-1}(\operatorname{Sing} X)$ is a strict normal crossings divisor on $X'$.

If a finite affine cover $X = U_1 \cup \dots \cup U_n$ is given, then one can choose $\pi$ such that each $\pi^{-1}(U_i) \to U_i$ is projective.

Node: SG0000001V · Lean: `Singularity.resolution_quasiExcellent_three` (planned, no Lean statement yet)

This is [CP19, Theorem 1.1]. The theorem makes no hypothesis on the characteristic. It covers varieties over each field, and also schemes of mixed characteristic, for example schemes of finite type over $\mathbb{Z}$ or over an excellent discrete valuation ring of mixed characteristic. A morphism with properties 1 and 2 is a resolution in the sense of Volume 0, because $\pi$ is birational and $X$ is reduced.

*Remark (the hypotheses of Theorem 1.1.3).* We explain why each hypothesis is there.

1. *Reduced.* A regular scheme is reduced. If $X$ is not reduced, a morphism from a regular scheme factors through $X_{\mathrm{red}}$, so it cannot be an isomorphism over a dense open subset of $X$ unless $X$ is reduced there. One resolves $X_{\mathrm{red}}$ instead.
2. *Quasi-excellent.* This hypothesis is necessary in a precise sense. Let $X$ be integral, and let $\pi \colon X' \to X$ be proper and birational with $X'$ regular. Then $X'$ is normal and integral, and $\pi_* \mathcal{O}_{X'}$ is a coherent sheaf of $\mathcal{O}_X$-algebras, because $\pi$ is proper. Its sections over an affine open set $U$ are the ring $\mathcal{O}_{X'}(\pi^{-1} U)$, which is integrally closed in the function field and contains $\mathcal{O}_X(U)$. So it contains the integral closure of $\mathcal{O}_X(U)$, and the integral closure is a submodule of a finite module over a Noetherian ring. Thus the normalization of $X$ is finite over $X$. Nagata gives Noetherian local domains whose normalization is not finite [Nag62], and for them no such $\pi$ exists. Grothendieck shows more: if each integral scheme that is finite over $X$ has a resolution, then $X$ is quasi-excellent [EGA4-7, Section 7.9].
3. *Separated and Noetherian.* These are the standard finiteness conditions. The proof works with finite affine covers, and the statement on the projective morphisms $\pi^{-1}(U_i) \to U_i$ refers to such a cover.
4. *Dimension at most 3.* The proof uses dimension 3 at many places (Chapter 4). In dimension 4 the statement is open, also for varieties over an algebraically closed field.

The theorem gives more than a resolution: by property 3 the exceptional locus is a strict normal crossings divisor. This is what one needs for applications to regular models, as in Corollary 1.1.5.

Two consequences are stated in [CP19].

**Corollary 1.1.4.** Let $A$ be a reduced complete Noetherian local ring of dimension 3. Then $\operatorname{Spec} A$ has a projective resolution $\pi$ such that $\pi^{-1}(\operatorname{Sing} \operatorname{Spec} A)$ is a strict normal crossings divisor.

Lean: none yet

**Corollary 1.1.5.** Let $\mathcal{O}$ be an excellent Dedekind domain with fraction field $F$, and let $\Sigma$ be a regular projective surface over $F$. Then there is a proper flat $\mathcal{O}$-scheme $\mathcal{X}$ with generic fiber $\Sigma$ such that $\mathcal{X}$ is regular.

Lean: `Singularity.flat_of_injective_algebraMap` (the flatness step, on an affine piece). The rest is not in Lean yet.

These are [CP19, Corollary 1.2] and [CP19, Corollary 1.3]. Corollary 1.1.4 follows because a complete local ring is excellent. Corollary 1.1.5 follows because a projective model of $\Sigma$ over $\mathcal{O}$ is quasi-excellent of dimension 3.

*Proof sketch of the corollaries.* For Corollary 1.1.4, the scheme $X = \operatorname{Spec} A$ is affine, so we may take the cover with one set $U_1 = X$. Theorem 1.1.3 gives $\pi$ with $\pi$ projective, $X'$ regular and $\pi^{-1}(\operatorname{Sing} X)$ a strict normal crossings divisor. For Corollary 1.1.5, choose a projective embedding of $\Sigma$ in $\mathbb{P}^N_F$, and let $\mathcal{X}_0$ be the closure of $\Sigma$ in $\mathbb{P}^N_{\mathcal{O}}$. It is integral, projective and flat over $\mathcal{O}$, because it has no component in a closed fiber. It has dimension $1 + 2 = 3$, and it is of finite type over the excellent ring $\mathcal{O}$, so it is excellent. Theorem 1.1.3 with a finite affine cover gives a regular $\mathcal{X}$ with a projective morphism to $\mathcal{X}_0$ over each set of the cover. Since $\Sigma$ is regular, $\pi$ is an isomorphism over $\Sigma$, so the generic fiber is $\Sigma$. A morphism $\mathcal{X} \to \mathcal{X}_0$ that is projective over each set of an affine cover is proper, so $\mathcal{X}$ is proper over $\mathcal{O}$. It is flat, since $\mathcal{X}$ is integral and dominates $\operatorname{Spec} \mathcal{O}$ and $\mathcal{O}$ is a Dedekind domain.

### The method of Zariski

The proof of Cossart and Piltant follows the method that Zariski used in characteristic 0 for surfaces and threefolds [Zar40, Zar44]. First one proves local uniformization along each valuation. Then one patches the local solutions. Volume 3, Chapter 4 defines local uniformization and explains the first part of the patching.

**Theorem 1.1.6 (Cossart-Piltant).** Let $K$ be a function field of transcendence degree 3 over a field $k$ of characteristic $p > 0$. Each valuation of $K$ over $k$ has local uniformization.

Node: SG0000001F · Lean: `Singularity.localUniformization_three` (the statement only)

This is Theorem 4.1.5 of Volume 3 and Theorem 2.1.5 of Volume 9. Chapter 2 of this volume explains how Cossart and Piltant reduce it to two kinds of equations of degree $p$, and Chapter 3 gives the invariants that they use for these equations.

### What is not in these theorems

Theorem 1.1.3 is not an embedded resolution. The morphism $\pi$ is not built as a sequence of blowups in regular centers along which the strict transforms are normally flat [CP19, Remark 1.4]. The embedded resolution of a threefold in a regular fourfold by such a sequence is open in characteristic $p$. Cossart and Piltant see the local Theorem 1.2.6, which uses only Hironaka-permissible blowups, as evidence that such a resolution may exist for threefolds, and they also point to [Cos87, Moh96] [CP19, Section 1]. Cutkosky calls it the most fundamental problem of resolution in positive characteristic [Cut09]. Kollár and Witaszek construct resolutions with an ample exceptional divisor in dimension 3 [Kol20]. Bhatt, Ma, Patakfalvi, Schwede, Tucker, Waldron and Witaszek prove the existence of projective log resolutions for reduced schemes of dimension 3 that are quasi-projective over a Noetherian quasi-excellent affine scheme [BMP20, Proposition 2.14]. Both results use the theorems of Cossart and Piltant. Neither result is an embedded resolution by a sequence of blowups in regular centers. Volume 9, Section 2.1 states these facts, and Chapter 4 of this volume explains why the methods stop in dimension 3.

For surfaces the embedded problem is solved: the theorem of Cossart, Jannsen and Saito gives a canonical embedded resolution of each excellent surface in a regular excellent scheme (Theorem 3.1.4 of Volume 4). In the numbering of arXiv:0905.2191v2, [CJS20, Theorem 0.1] resolves each reduced excellent Noetherian scheme of dimension at most 2 by a canonical sequence of blowups in permissible centers, [CJS20, Theorem 0.2] is the embedded form, and [CJS20, Theorem 0.3] is the embedded form with a boundary divisor.

Node: SG0000001C · Lean: `Singularity.EmbeddedResolutionSurface` (the statement only)

The proof in [CP19] uses the embedded resolution of surfaces of [CJS20] at several places. For example, [CP19, Proposition 4.3] is a special case of [CJS20, Theorem 0.3] with an empty boundary.

### Dimension four and higher

*Remark (the open problem).* None of the theorems of this section says anything about dimension 4. In characteristic $p > 0$ these problems are open in dimension at least 4: the resolution of varieties, the local uniformization of function fields of transcendence degree at least 4, and the embedded resolution of threefolds in regular schemes of dimension 4 by blowups in regular centers. Volume 9, Chapter 2, states them as conjectures. Weaker results hold in each dimension. The theorem of de Jong gives regular alterations [dJ96], and the theorem of Temkin gives local uniformization after a finite purely inseparable extension of the function field [Tem13]. Neither result gives a birational resolution. Volume 5, Chapter 5, describes the programs that aim at dimension 4, and it marks for each program what is proved and what is only announced. Chapter 4 of this volume explains where the proofs of this volume use dimension 3.

*Remark (the hypotheses of Theorem 1.1.6).* The function field $K$ is finitely generated over $k$, and the valuations are trivial on $k$. The field $k$ need not be perfect, and $[k : k^p]$ need not be finite. The papers [CP08, CP09] assume $[k : k^p] < \infty$, and [CP19] removes this assumption. The residue field of a valuation can be transcendental over $k$, and it need not be perfect even if $k$ is perfect. Imperfect residue fields cause technical problems in [CP19] (Section 4.1).

### Exercises

1. (The $p$-degree.) Let $p$ be a prime. Show that $[\mathbb{F}_p(t) : \mathbb{F}_p(t)^p] = p$, with the basis $1, t, \dots, t^{p-1}$. Then let $k = \mathbb{F}_p(t_1, t_2, \dots)$ be the field of rational functions in countably many variables, and show that $[k : k^p] = \infty$. So the papers [CP08, CP09] do not cover varieties over $k$, while [CP19] does. Hint: $\mathbb{F}_p(t)^p = \mathbb{F}_p(t^p)$, and $t$ is a root of $X^p - t^p$, which is $(X - t)^p$ over $\mathbb{F}_p(t)$; an irreducible factor over $\mathbb{F}_p(t^p)$ is $(X - t)^j$ with $0 < j \le p$, and its coefficient $-j t$ of $X^{j-1}$ lies in $\mathbb{F}_p(t^p)$ only if $j = p$. For the second part, fix $n$ and suppose that the $p^n$ monomials $t_1^{a_1} \cdots t_n^{a_n}$ with $0 \le a_i < p$ satisfy a linear relation with coefficients in $k^p$, not all zero. The coefficients are $p$th powers of finitely many elements of $k$, so they lie in $K_N^p$ for $K_N = \mathbb{F}_p(t_1, \dots, t_N)$ and some $N \ge n$. By Volume 1, Proposition 6.2.5, $[K_N : K_N^p] = p^N$, and $K_N$ is spanned over $K_N^p$ by the $p^N$ monomials in $t_1, \dots, t_N$ with exponents less than $p$. So these monomials are a basis, and the relation is impossible. Hence $[k : k^p] \ge p^n$ for each $n$. Volume 1, Example 5.3.7, uses this field for the example of Nagata.
2. (The Frobenius pullback of a smooth curve.) Let $k$ be a perfect field of characteristic $p$, and let $h \in k[x, y]$ be a polynomial such that $C = V(h) \subseteq \mathbb{A}^2_k$ is a smooth curve: $h$ is not constant, and $h$, $\partial h/\partial x$ and $\partial h/\partial y$ have no common zero over an algebraic closure $\bar k$. Let $\Phi \colon \mathbb{A}^2_k \to \mathbb{A}^2_k$ be the morphism given by the $k$-algebra map $\varphi$ with $\varphi(x) = x^p$ and $\varphi(y) = y^p$. (a) Let $h^{(1/p)}$ be the polynomial that one gets from $h$ when one replaces each coefficient $c$ by $c^{1/p}$. Show that $\varphi(h) = (h^{(1/p)})^p$. (b) Show that the scheme $\Phi^{-1}(C) = V(\varphi(h))$ is not reduced, that its reduction $V(h^{(1/p)})$ is a smooth curve, and that $\operatorname{ord}_a \varphi(h) = p$ at each closed point $a$ of $\Phi^{-1}(C)$. So the locus of multiplicity $p$ is the whole curve, and no blowup can make $\Phi^{-1}(C)$ regular, since a regular scheme is reduced. (c) Show that $Z^p - \varphi(h) \in k[x, y][Z]$ is not reduced, and that $Z^p - h$ is reduced. This is why Theorem 1.2.6 asks that $h$ is reduced, and why Theorem 1.1.3 asks that $X$ is reduced. Hint: in characteristic $p$ the map $u \mapsto u^p$ is additive, so $(h^{(1/p)})^p$ is the sum of the terms $c \, x^{p a} y^{p b}$. For (b), the map $\tau$ of $k[x, y]$ that takes each coefficient to its $p$th root is a ring automorphism, because $k$ is perfect, and it commutes with $\partial/\partial x$ and $\partial/\partial y$. Over $\bar k$ one has $\tau(u)(b)^p = u(b_1^p, b_2^p)$ for each $u$ and each point $b = (b_1, b_2)$. So the common zeros of $h^{(1/p)}$ and its partial derivatives are the points $b$ with $(b_1^p, b_2^p)$ a common zero of $h$ and its partial derivatives, and there are none. At a point of $V(h^{(1/p)})$ the order of $h^{(1/p)}$ is 1, and the order of a $p$th power is $p$ times the order, because the graded ring of a regular local ring is a polynomial ring, hence a domain. For (c), $Z^p - \varphi(h) = (Z - h^{(1/p)})^p$. If $h = u^p$ with $u$ in the fraction field $K$ of $k[x, y]$, then $u \in k[x, y]$, since $k[x, y]$ is integrally closed, and then both partial derivatives of $h$ vanish, which contradicts smoothness at a point of $C$. So $Z^p - h$ is irreducible over $K$, by the argument of Exercise 1: over an algebraic closure it is $(Z - \alpha)^p$ with $\alpha^p = h$, and a monic factor $(Z - \alpha)^j$ with $0 < j < p$ over $K$ would give $j \alpha \in K$. Then $k[x, y][Z]/(Z^p - h)$ is a free $k[x, y]$-module that embeds in the field $K[Z]/(Z^p - h)$.

### Notes and references

The survey of Hauser [Hau10] explains the problem in characteristic $p$ and gives the history up to 2010. The book [Abh66] has a second edition of 1998. The introduction of [Cut09] compares the proof of Abhyankar with the methods of characteristic 0. The introduction of [CP19] explains the three papers of Cossart and Piltant and their relation to the work of Hironaka.
