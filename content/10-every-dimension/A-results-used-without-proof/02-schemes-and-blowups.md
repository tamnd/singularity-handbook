---
title: Schemes, morphisms and blowups
nodes: []
sources: [Har, Liu, EGA2, EGA4, Stacks, Con07, RG71]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Schemes, morphisms and blowups

The entries of this section are general facts about morphisms of schemes and about blowups. Chapter II of Hartshorne [Har] is a prerequisite, and its results cited by number are listed in Section A.8; the valuative criteria are listed here as well, because the book states them as Theorem 4.2.3 in a slightly more general form.

**A.2.1 (valuative criteria).** Let $f \colon Y \to X$ be a morphism of finite type of Noetherian schemes, $\mathcal O$ a valuation ring with fraction field $L$, and suppose that morphisms $\operatorname{Spec} L \to Y$ and $\operatorname{Spec}\mathcal O \to X$ form a commutative square with $f$. If $f$ is separated, there is at most one morphism $\operatorname{Spec}\mathcal O \to Y$ that makes both triangles commute; if $f$ is proper, there is exactly one. In particular, if $X$ is a model of a function field $K/k$ and $v$ a valuation of $K$ trivial on $k$, then $v$ has at most one centre on $X$ when $X$ is separated over $k$, and exactly one when $X$ is proper over $k$.

*Reference:* [Har, Theorems II.4.3 and II.4.7]; for centres, [Har, Exercise II.4.5]. *Used in:* Theorem 4.2.3; Sections 1.5, 1.6, 2.1, 4.2, 4.3, 6.2, 7.1, 7.3, 22.1 and 22.2.

**A.2.2 (projective birational morphisms are blowups).** Let $X$ be an integral scheme that is quasi-projective over a Noetherian ring, $Y$ an integral scheme and $f \colon Y \to X$ a projective birational morphism. Then there is a coherent ideal $J \neq 0$ on $X$ with $Y \cong \operatorname{Bl}_J X$ over $X$. In particular a composite of blowups of such schemes is a blowup.

*Reference:* [Liu, Section 8.1]; for varieties over an algebraically closed field, [Har, Theorem II.7.17]. *Used in:* Proposition 6.1.9; Sections 1.2, 1.3, 6.1, 6.2, 8.2 and 22.2.

**A.2.3 (finite and projective morphisms).** A finite morphism is projective. A composite of projective morphisms with quasi-compact target is projective.

*Reference:* [[EGA2, (6.1.11)]]{.unproved latex-cmd="hbwarn"} and [[EGA2, 5.5.5(ii)]]{.unproved latex-cmd="hbwarn"}. *Used in:* Sections 6.2 and 8.2.

**A.2.4 (Veronese subrings).** Let $S = \bigoplus_{d \ge 0}S_d$ be a graded ring and $e \ge 1$. Then $\operatorname{Proj}S \cong \operatorname{Proj}S^{(e)}$, where $S^{(e)} = \bigoplus_{d \ge 0}S_{de}$.

*Reference:* [[EGA2, 2.4.7]]{.unproved latex-cmd="hbwarn"}. *Used in:* Section 12.2.

**A.2.5 (proper and quasi-finite morphisms are finite).** A morphism of locally Noetherian schemes that is proper and quasi-finite is finite.

*Reference:* [[EGA4, Théorème 8.11.1]]{.unproved latex-cmd="hbwarn"}. *Used in:* Section 22.1.

**A.2.6 (blowing up a product of ideals).** Let $I$ and $J$ be coherent ideals on a Noetherian scheme $X$, and $p \colon \operatorname{Bl}_I X \to X$ the blowup of $I$. Then $\operatorname{Bl}_{IJ} X$ is isomorphic over $X$ to the blowup of $J\mathcal O_{\operatorname{Bl}_IX}$ on $\operatorname{Bl}_I X$.

*Reference:* [[Stacks, Tag 080A]]{.unproved latex-cmd="hbwarn"}. *Used in:* Sections 2.1 and 2.5.

**A.2.7 (Nagata's compactification theorem).** Let $S$ be a quasi-compact and quasi-separated scheme. Every separated morphism of finite type $U \to S$ factors as an open immersion $U \to \bar U$ followed by a proper morphism $\bar U \to S$. In particular every separated scheme of finite type over a field $k$ is an open subscheme of a scheme proper over $k$.

*Reference:* [Con07, Theorem 4.1]. *Used in:* Section 25.1.

**A.2.8 (flattening by blowing up).** Let $X$ be a Noetherian integral scheme and $q \colon X' \to X$ a proper birational morphism. Then there is a coherent ideal $I \neq 0$ on $X$ such that the blowup $\operatorname{Bl}_I X \to X$ factors through $q$.

*Reference:* [RG71]. *Used in:* Section 25.2, in the discussion of an open problem.

**A.2.9 (a criterion for separatedness).** Let $X$ be a scheme over a ring $A$ covered by affine open sets $U_i = \operatorname{Spec}B_i$ such that every $U_i \cap U_j$ is affine and the map $B_i \otimes_AB_j \to \mathcal O(U_i \cap U_j)$ is surjective. Then $X$ is separated over $A$.

*Reference:* [[Stacks, Tag 01KP]]{.unproved latex-cmd="hbwarn"}. *Used in:* the construction of the toric variety $X_\Sigma$ of a fan; Section 6.4.

**A.2.10 (the valuative criterion with discrete valuation rings).** Let $f \colon X \to Y$ be a morphism of finite type of Noetherian schemes with $X$ separated, and $U \subseteq X$ an open subscheme with dense image. Suppose that for every discrete valuation ring $R$ with fraction field $K$, every morphism $\operatorname{Spec}K \to U$ and every morphism $\operatorname{Spec}R \to Y$ that agree on $\operatorname{Spec}K$, there is a morphism $\operatorname{Spec}R \to X$ over $Y$ extending the given one. Then $f$ is proper.

*Reference:* [[Stacks, Tag 0CM3]]{.unproved latex-cmd="hbwarn"}; compare A.2.1. *Used in:* Theorem 6.4.5; Section 6.4.
